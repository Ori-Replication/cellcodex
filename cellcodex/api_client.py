"""OpenAI-compatible API client with SSE streaming, retries, quota detection, and AsyncOpenAI helper."""

from __future__ import annotations

import json
import os
from pathlib import Path
import random
import time
from typing import Any
import urllib.error
import urllib.request

DEFAULT_BASE_URL = "https://api.openai.com/v1"
DEFAULT_MODEL = "gpt-6.3-astra"


def load_env_file(env_path: Path | None = None) -> dict[str, str]:
    """Read key=value pairs from a local .env file without mutating os.environ."""
    candidates: list[Path] = []
    if env_path is not None:
        candidates.append(Path(env_path))
    else:
        candidates.append(Path.cwd() / ".env")
        candidates.append(Path(__file__).resolve().parents[1] / ".env")

    env: dict[str, str] = {}
    for p in candidates:
        if not p.exists():
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("export "):
                s = s[len("export "):].strip()
            if "=" not in s:
                continue
            k, v = s.split("=", 1)
            env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
        break
    return env


class QuotaExhaustedError(RuntimeError):
    """Raised immediately when the API key runs out of balance or quota."""


_QUOTA_PATTERNS = (
    "insufficient_quota",
    "exceeded your current quota",
    "out of credit",
    "insufficient balance",
    "balance is insufficient",
    "not enough quota",
    "quota exceeded",
    "payment required",
)


def _is_quota_error(http_code: int, err_body: str) -> bool:
    if http_code == 402:
        return True
    low = err_body.lower()
    if any(p in low for p in _QUOTA_PATTERNS):
        return True
    if http_code == 403 and any(tok in low for tok in ("quota", "balance", "credit", "billing")):
        return True
    return False


def resolve_api_credentials(
    *,
    env_path: Path | None = None,
    api_key_env: str = "OPENAI_API_KEY",
    base_url_env: str = "OPENAI_BASE_URL",
) -> tuple[str, str]:
    """Resolve OpenAI-compatible (base_url, api_key) from environment variables or .env."""
    env = load_env_file(env_path)
    base_url = (
        os.environ.get(base_url_env)
        or os.environ.get("CELLCODEX_BASE_URL")
        or env.get(base_url_env)
        or env.get("CELLCODEX_BASE_URL")
        or DEFAULT_BASE_URL
    ).strip()
    api_key = (
        os.environ.get(api_key_env)
        or os.environ.get("CELLCODEX_API_KEY")
        or env.get(api_key_env)
        or env.get("CELLCODEX_API_KEY")
        or ""
    ).strip()
    if not api_key:
        raise RuntimeError(
            f"Missing API key: set {api_key_env} (or CELLCODEX_API_KEY) in your environment or .env file."
        )
    if not base_url.rstrip("/").endswith("/v1") and not base_url.rstrip("/").endswith("/chat/completions"):
        base_url = base_url.rstrip("/") + "/v1"
    return base_url, api_key


def resolve_default_model(env_path: Path | None = None) -> str:
    env = load_env_file(env_path)
    return (os.environ.get("CELLCODEX_MODEL") or env.get("CELLCODEX_MODEL") or DEFAULT_MODEL).strip()


def make_async_openai_client(
    *,
    api_key: str | None = None,
    base_url: str | None = None,
    env_path: Path | None = None,
    read_timeout: float = 240.0,
    trust_env: bool = True,
) -> tuple[Any, Any]:
    """Create an (AsyncOpenAI, httpx.AsyncClient) pair configured for long reasoning runs."""
    import httpx
    from openai import AsyncOpenAI

    resolved_base, resolved_key = (
        (base_url, api_key) if (base_url and api_key) else resolve_api_credentials(env_path=env_path)
    )
    resolved_base = (base_url or resolved_base).rstrip("/")
    if not resolved_base.endswith("/v1"):
        resolved_base = resolved_base + "/v1"

    http_client = httpx.AsyncClient(
        trust_env=trust_env,
        timeout=httpx.Timeout(connect=30.0, read=read_timeout, write=60.0, pool=60.0),
    )
    client = AsyncOpenAI(
        base_url=resolved_base,
        api_key=api_key or resolved_key,
        http_client=http_client,
        max_retries=0,
    )
    return client, http_client


def _parse_sse_stream(resp: Any) -> tuple[str, str, dict[str, Any], str, bool]:
    """Read an OpenAI-compatible SSE stream and assemble (content, reasoning, usage, finish_reason, saw_done)."""
    content_parts: list[str] = []
    reasoning_parts: list[str] = []
    usage: dict[str, Any] = {}
    finish_reason = ""
    saw_done = False

    for raw_line in resp:
        line = raw_line.decode("utf-8", errors="replace").strip()
        if not line or line.startswith(":") or not line.startswith("data:"):
            continue
        data_str = line[5:].strip()
        if data_str == "[DONE]":
            saw_done = True
            break
        try:
            chunk = json.loads(data_str)
        except Exception:
            continue
        if isinstance(chunk.get("usage"), dict) and chunk["usage"]:
            usage = chunk["usage"]
        choices = chunk.get("choices") or []
        if not choices:
            continue
        c0 = choices[0] or {}
        if c0.get("finish_reason"):
            finish_reason = str(c0["finish_reason"])
        delta = c0.get("delta") or {}
        if delta.get("content"):
            content_parts.append(str(delta["content"]))
        r_piece = delta.get("reasoning_content") or delta.get("reasoning")
        if r_piece:
            reasoning_parts.append(str(r_piece))

    return "".join(content_parts), "".join(reasoning_parts), usage, finish_reason, saw_done


def call_chat_completion(
    *,
    base_url: str,
    api_key: str,
    model: str,
    messages: list[dict[str, str]],
    max_tokens: int = 32768,
    reasoning_effort: str | None = "high",
    temperature: float | None = None,
    timeout: int = 480,
    max_retries: int = 6,
    bypass_proxy: bool = False,
    stream: bool = True,
) -> dict[str, Any]:
    """Call /v1/chat/completions with SSE streaming, automatic retries, and token accounting."""
    url = base_url.rstrip("/")
    if not url.endswith("/chat/completions"):
        if not url.endswith("/v1"):
            url = f"{url}/v1"
        url = f"{url}/chat/completions"

    opener = (
        urllib.request.build_opener(urllib.request.ProxyHandler({}))
        if bypass_proxy
        else urllib.request.build_opener()
    )

    t0 = time.time()
    last_err = ""
    include_stream_opts = True

    for attempt in range(max_retries):
        payload: dict[str, Any] = {
            "model": model,
            "messages": messages,
            "max_tokens": max_tokens,
        }
        if reasoning_effort:
            payload["reasoning_effort"] = reasoning_effort
        if temperature is not None:
            payload["temperature"] = temperature
        if stream:
            payload["stream"] = True
            if include_stream_opts:
                payload["stream_options"] = {"include_usage": True}

        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "CellCodex/1.0",
            "Accept": "text/event-stream" if stream else "application/json",
        }
        try:
            req = urllib.request.Request(url, data=body, headers=headers, method="POST")
            with opener.open(req, timeout=timeout) as resp:
                if stream:
                    content, reasoning, usage, finish_reason, saw_done = _parse_sse_stream(resp)
                else:
                    data = json.loads(resp.read().decode("utf-8", errors="replace"))
                    choice = (data.get("choices") or [{}])[0]
                    msg = choice.get("message") or {}
                    content = str(msg.get("content") or "")
                    reasoning = str(msg.get("reasoning_content") or msg.get("reasoning") or "")
                    usage = data.get("usage") or {}
                    finish_reason = str(choice.get("finish_reason") or "")
                    saw_done = True

            if not content.strip():
                raise RuntimeError(
                    f"Empty content from API (saw_done={saw_done}, "
                    f"finish_reason={finish_reason!r}, reasoning_chars={len(reasoning)})"
                )

            raw_combined = content
            if reasoning and "<think>" not in content.lower():
                raw_combined = f"<think>\n{reasoning.strip()}\n</think>\n\n{content.strip()}"
            return {
                "ok": True,
                "content": content,
                "reasoning": reasoning,
                "raw_combined": raw_combined,
                "usage": usage,
                "error": "",
                "latency_sec": round(time.time() - t0, 3),
                "finish_reason": finish_reason,
            }
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="ignore")[:500]
            last_err = f"HTTP {e.code}: {err_body}"
            if _is_quota_error(e.code, err_body):
                raise QuotaExhaustedError(last_err) from e
            if e.code == 400 and stream and include_stream_opts and "stream_options" in err_body.lower():
                include_stream_opts = False
                continue
            if e.code in (400, 401, 402, 403):
                break
            time.sleep(min(2.0 * (2**attempt), 28.0) + random.uniform(0.2, 1.5))
        except QuotaExhaustedError:
            raise
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
            time.sleep(min(2.0 * (2**attempt), 28.0) + random.uniform(0.2, 1.5))

    return {
        "ok": False,
        "content": "",
        "reasoning": "",
        "raw_combined": "",
        "usage": {},
        "error": last_err,
        "latency_sec": round(time.time() - t0, 3),
        "finish_reason": "",
    }
