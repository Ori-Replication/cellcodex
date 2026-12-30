"""Gene-batched per-perturbation reflection runner with checkpointing and 0-10 integer confidence gating."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import re
import threading
from typing import Any

from cellcodex.api_client import QuotaExhaustedError, call_chat_completion
from cellcodex.reflection.prompts import REFLECT_SYSTEM_PROMPT, build_reflection_user_prompt

_JSON_FENCE_RE = re.compile(r"```(?:json)?\s*([\s\S]*?)```", re.IGNORECASE)


def parse_reflection_json(raw_text: str) -> tuple[bool, dict[str, Any]]:
    """Extract and validate reflection JSON (`entries` + `abstained`)."""
    txt = str(raw_text or "").strip()
    candidates: list[str] = []
    for m in _JSON_FENCE_RE.findall(txt):
        candidates.append(m.strip())
    start, end = txt.find("{"), txt.rfind("}")
    if start != -1 and end > start:
        candidates.append(txt[start : end + 1])

    for cand in candidates:
        try:
            obj = json.loads(cand)
        except Exception:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("entries"), list):
            entries: list[dict[str, Any]] = []
            for item in obj["entries"]:
                if not isinstance(item, dict):
                    continue
                exp = str(item.get("explanation") or "").strip()
                if not exp:
                    continue
                etype = str(item.get("type") or "miss").strip().lower()
                if etype not in ("hit", "miss", "error"):
                    etype = "miss"
                raw_conf = item.get("confidence", 0)
                try:
                    conf = int(round(float(raw_conf)))
                except Exception:
                    conf = 0
                conf = max(0, min(10, conf))
                sids = item.get("sample_ids") or []
                if isinstance(sids, str):
                    sids = [sids]
                sids = [str(s).strip() for s in sids if str(s).strip()]
                entries.append(
                    {
                        "sample_ids": sids,
                        "type": etype,
                        "explanation": exp,
                        "confidence": conf,
                    }
                )
            abstained_raw = obj.get("abstained") or []
            abstained: list[dict[str, Any]] = []
            if isinstance(abstained_raw, list):
                for a in abstained_raw:
                    if isinstance(a, dict):
                        abstained.append(
                            {
                                "sample_id": str(a.get("sample_id") or "").strip(),
                                "genes": [str(g).strip().upper() for g in (a.get("genes") or []) if str(g).strip()],
                                "reason": str(a.get("reason") or "").strip(),
                            }
                        )
            return True, {"entries": entries, "abstained": abstained}
    return False, {"entries": [], "abstained": []}


def rebalance_kb_entries(
    entries: list[dict[str, Any]],
    max_per_sample: int = 16,
) -> list[dict[str, Any]]:
    """Cap accepted KB entries per perturbation so xlarge samples cannot drown small/mid samples 10:1.

    Selects highest-confidence entries per sample while preserving type balance (hit/miss/error).
    """
    if max_per_sample <= 0 or not entries:
        return list(entries)

    by_sample: dict[tuple[Any, ...], list[dict[str, Any]]] = {}
    order_keys: list[tuple[Any, ...]] = []
    for e in entries:
        key = (
            e.get("round", 0),
            tuple(e.get("cell_lines") or []),
            tuple(e.get("targets") or []),
            tuple(e.get("sample_ids") or []),
        )
        if key not in by_sample:
            by_sample[key] = []
            order_keys.append(key)
        by_sample[key].append(e)

    balanced: list[dict[str, Any]] = []
    for key in order_keys:
        group = by_sample[key]
        if len(group) <= max_per_sample:
            balanced.extend(group)
            continue
        # Group by type and round-robin pick highest-confidence first to keep hit/miss/error balanced
        by_type: dict[str, list[dict[str, Any]]] = {"hit": [], "error": [], "miss": []}
        for item in group:
            t = item.get("type", "miss")
            by_type.setdefault(t, []).append(item)
        for t in by_type:
            by_type[t].sort(key=lambda x: (-int(x.get("confidence", 0)), -len(x.get("explanation", ""))))

        picked: list[dict[str, Any]] = []
        # Reserve up to 3 hits, then interleave error and miss by confidence
        for item in by_type["hit"][: min(3, len(by_type["hit"]))]:
            picked.append(item)
        rem_pool = by_type["hit"][min(3, len(by_type["hit"])) :] + by_type["error"] + by_type["miss"]
        # Alternate error & miss top picks first so both positive & negative lessons survive
        ei, mi = 0, 0
        errs, misses = by_type["error"], by_type["miss"]
        used_ids = {x.get("kb_id") for x in picked}
        while len(picked) < max_per_sample and (ei < len(errs) or mi < len(misses)):
            if ei < len(errs):
                if errs[ei].get("kb_id") not in used_ids:
                    picked.append(errs[ei])
                    used_ids.add(errs[ei].get("kb_id"))
                ei += 1
            if len(picked) < max_per_sample and mi < len(misses):
                if misses[mi].get("kb_id") not in used_ids:
                    picked.append(misses[mi])
                    used_ids.add(misses[mi].get("kb_id"))
                mi += 1
        if len(picked) < max_per_sample:
            for item in sorted(rem_pool, key=lambda x: -int(x.get("confidence", 0))):
                if len(picked) >= max_per_sample:
                    break
                if item.get("kb_id") not in used_ids:
                    picked.append(item)
                    used_ids.add(item.get("kb_id"))
        balanced.extend(picked[:max_per_sample])
    return balanced


def run_gene_batched_reflection(
    *,
    reflection_tasks: list[dict[str, Any]],
    round_idx: int,
    out_dir: Path,
    base_url: str,
    api_key: str,
    model: str,
    min_confidence: int = 6,
    max_entries_per_sample: int = 16,
    reasoning_effort: str | None = "high",
    max_tokens: int = 40960,
    max_workers: int = 6,
    bypass_proxy: bool = False,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Run one reflection call per gene-batch task, persist raw logs + filtered temp KB."""
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_log_path = out_dir / f"round{round_idx}_reflections_raw.jsonl"
    kb_path = out_dir / f"round{round_idx}_temp_kb.jsonl"

    done_by_tid: dict[str, dict[str, Any]] = {}
    if raw_log_path.exists():
        for line in raw_log_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            if rec.get("api_ok") and rec.get("parse_ok"):
                done_by_tid[rec["batch_id"]] = rec

    todo: list[tuple[str, dict[str, Any]]] = []
    for t in reflection_tasks:
        bid = f"R{round_idx}_{t['task_id']}"
        if bid not in done_by_tid:
            todo.append((bid, t))

    print(
        f"[reflect:R{round_idx}] total_gene_batches={len(reflection_tasks)} "
        f"cached={len(done_by_tid)} todo={len(todo)} min_conf={min_confidence}",
        flush=True,
    )

    lock = threading.Lock()
    done_cnt = len(done_by_tid)

    def _run_one(bid: str, task: dict[str, Any]) -> dict[str, Any]:
        user_prompt = build_reflection_user_prompt(bid, [task["card_text"]])
        res: dict[str, Any] = {"ok": False, "content": "", "raw_combined": "", "error": "", "usage": {}, "latency_sec": 0.0}
        parse_ok, parsed = False, {"entries": [], "abstained": []}
        for attempt in range(2):
            up = user_prompt if attempt == 0 else (
                user_prompt
                + '\n\nIMPORTANT: Output ONLY a single valid JSON object with keys "entries" and "abstained".'
            )
            res = call_chat_completion(
                base_url=base_url,
                api_key=api_key,
                model=model,
                messages=[
                    {"role": "system", "content": REFLECT_SYSTEM_PROMPT},
                    {"role": "user", "content": up},
                ],
                max_tokens=max_tokens,
                reasoning_effort=reasoning_effort,
                bypass_proxy=bypass_proxy,
            )
            parse_ok, parsed = (
                parse_reflection_json(res["content"])
                if res["ok"]
                else (False, {"entries": [], "abstained": []})
            )
            if res["ok"] and parse_ok:
                break
            if not res["ok"]:
                break
        return {
            "round": round_idx,
            "batch_id": bid,
            "sample_id": task["sample_id"],
            "cell_line": task["cell_line"],
            "target": task["target"],
            "n_miss_in_batch": task["n_miss_in_batch"],
            "api_ok": res["ok"],
            "parse_ok": parse_ok,
            "error": res["error"],
            "usage": res["usage"],
            "latency_sec": res["latency_sec"],
            "raw_content": res["raw_combined"],
            "parsed": parsed,
        }

    if todo:
        pool = ThreadPoolExecutor(max_workers=min(max_workers, len(todo)))
        try:
            futs = [pool.submit(_run_one, bid, t) for bid, t in todo]
            for fut in as_completed(futs):
                rec = fut.result()
                with lock:
                    done_cnt += 1
                    done_by_tid[rec["batch_id"]] = rec
                    with raw_log_path.open("a", encoding="utf-8") as f:
                        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    if done_cnt % 6 == 0 or done_cnt == len(reflection_tasks):
                        n_acc = sum(
                            1
                            for e in (rec.get("parsed") or {}).get("entries", [])
                            if int(e.get("confidence", 0)) >= min_confidence
                        )
                        print(
                            f"  [reflect:R{round_idx}] {done_cnt}/{len(reflection_tasks)} "
                            f"last={rec['batch_id']}({rec['cell_line']}/{rec['target']}) "
                            f"ok={rec['parse_ok']} acc={n_acc}",
                            flush=True,
                        )
        except QuotaExhaustedError:
            pool.shutdown(wait=False, cancel_futures=True)
            raise
        finally:
            pool.shutdown(wait=True)

    # Assemble filtered temporary KB in deterministic order
    accepted: list[dict[str, Any]] = []
    total_entries = 0
    total_abstained = 0
    prompt_toks = 0
    comp_toks = 0
    conf_hist: dict[str, int] = {}

    for t in reflection_tasks:
        bid = f"R{round_idx}_{t['task_id']}"
        rec = done_by_tid.get(bid)
        if not rec:
            continue
        u = rec.get("usage") or {}
        prompt_toks += int(u.get("prompt_tokens") or 0)
        comp_toks += int(u.get("completion_tokens") or 0)
        parsed = rec.get("parsed") or {}
        total_abstained += len(parsed.get("abstained") or [])
        for idx_e, entry in enumerate(parsed.get("entries") or [], 1):
            total_entries += 1
            c = int(entry.get("confidence", 0))
            conf_hist[str(c)] = conf_hist.get(str(c), 0) + 1
            if c < min_confidence:
                continue
            accepted.append(
                {
                    "kb_id": f"{bid}_E{idx_e:02d}",
                    "round": round_idx,
                    "batch_id": bid,
                    "sample_ids": [t["sample_id"]],
                    "targets": [t["target"]],
                    "cell_lines": [t["cell_line"]],
                    "type": entry["type"],
                    "confidence": c,
                    "explanation": entry["explanation"],
                }
            )

    accepted_before_cap = len(accepted)
    if max_entries_per_sample > 0:
        accepted = rebalance_kb_entries(accepted, max_per_sample=max_entries_per_sample)

    with kb_path.open("w", encoding="utf-8") as f:
        for item in accepted:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    stats = {
        "round": round_idx,
        "n_batches": len(reflection_tasks),
        "n_batches_ok": sum(1 for r in done_by_tid.values() if r.get("api_ok") and r.get("parse_ok")),
        "total_raw_entries": total_entries,
        "accepted_before_cap": accepted_before_cap,
        "accepted_kb_entries": len(accepted),
        "max_entries_per_sample": max_entries_per_sample,
        "min_confidence": min_confidence,
        "abstained_records": total_abstained,
        "confidence_histogram": dict(sorted(conf_hist.items(), key=lambda kv: int(kv[0]))),
        "prompt_tokens": prompt_toks,
        "completion_tokens": comp_toks,
    }
    return accepted, stats
