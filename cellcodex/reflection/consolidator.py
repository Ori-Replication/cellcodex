"""Entity-clustered, 2-stage (~50k-token budgeted) knowledge base consolidator .

Behavior:
- Clusters reflection notes by entity & biological similarity so related pathways stay together.
- Caps EVERY consolidation prompt at `max_input_chars` (default 160,000 chars ~= 40k-48k tokens,
  right around 50k tokens with system prompt) so no single call is overloaded with excessive context.
- Level-1 (Map): Runs clustered batch digest synthesis in parallel with disk caching (`max` reasoning effort).
- Level-2 (Reduce): Merges all Level-1 digests (+ previous textbook if provided) into the final textbook.
  If the combined digests themselves still exceed `max_input_chars`, recursively reduces them in
  ~50k-token chunks before the final master synthesis.
"""

from __future__ import annotations

from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import math
from pathlib import Path
import re
from typing import Any

from cellcodex.api_client import QuotaExhaustedError, call_chat_completion
from cellcodex.reflection.prompts import (
    CONSOLIDATE_BATCH_SYSTEM_PROMPT,
    CONSOLIDATE_SYSTEM_PROMPT,
    build_consolidation_user_prompt,
)

_TOKEN_RE = re.compile(r"[A-Za-z0-9_+-]{2,}")
_STOPWORDS = frozenset({
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "were",
    "not", "but", "into", "when", "where", "which", "they", "their", "these",
    "those", "can", "may", "will", "also", "such", "than", "more", "most",
    "gene", "genes", "cell", "cells", "line", "knockdown", "perturbation",
    "expression", "upregulated", "downregulated", "response", "pathway",
})


def format_kb_entry(entry: dict[str, Any]) -> str:
    targets = ", ".join(entry.get("targets") or [])
    cls = ", ".join(entry.get("cell_lines") or [])
    etype = entry.get("type", "note")
    conf = entry.get("confidence", 0)
    return (
        f"[{entry.get('kb_id', '')} | {etype} | conf={conf}/10 | "
        f"targets: {targets} | cell_lines: {cls}]\n{entry['explanation'].strip()}"
    )


def _tokenize_entry(entry: dict[str, Any]) -> Counter[str]:
    counts: Counter[str] = Counter()
    for t in entry.get("targets") or []:
        tok = str(t).strip().upper()
        if tok:
            counts[f"ENT:{tok}"] += 3
            if len(tok) >= 3:
                counts[f"PFX:{tok[:3]}"] += 2
    for cl in entry.get("cell_lines") or []:
        tok = str(cl).strip().upper()
        if tok:
            counts[f"CL:{tok}"] += 1
    for w in _TOKEN_RE.findall(str(entry.get("explanation") or "").lower()):
        if w not in _STOPWORDS:
            counts[w] += 1
    return counts


def cluster_kb_entries(entries: list[dict[str, Any]]) -> list[list[dict[str, Any]]]:
    """Deterministic entity-aware clustering via TF-IDF cosine greedy grouping."""
    if len(entries) <= 1:
        return [list(entries)] if entries else []

    tok_docs = [_tokenize_entry(e) for e in entries]
    df: Counter[str] = Counter()
    for td in tok_docs:
        for k in td:
            df[k] += 1
    n_docs = len(entries)

    vecs: list[dict[str, float]] = []
    for td in tok_docs:
        v: dict[str, float] = {}
        norm2 = 0.0
        for k, tf in td.items():
            w = (1.0 + math.log(tf)) * (math.log((n_docs + 1.0) / (df[k] + 1.0)) + 1.0)
            v[k] = w
            norm2 += w * w
        norm = math.sqrt(norm2) or 1.0
        vecs.append({k: val / norm for k, val in v.items()})

    def _cos(a: dict[str, float], b: dict[str, float]) -> float:
        if len(a) > len(b):
            a, b = b, a
        return sum(val * b.get(k, 0.0) for k, val in a.items())

    clusters_idx: list[list[int]] = []
    centroids: list[dict[str, float]] = []
    for i, v in enumerate(vecs):
        best_c = -1
        best_sim = 0.18
        for ci, cvec in enumerate(centroids):
            sim = _cos(v, cvec)
            if sim > best_sim:
                best_sim = sim
                best_c = ci
        if best_c == -1:
            clusters_idx.append([i])
            centroids.append(dict(v))
        else:
            clusters_idx[best_c].append(i)
            cvec = centroids[best_c]
            k_n = len(clusters_idx[best_c])
            for tok, val in v.items():
                cvec[tok] = cvec.get(tok, 0.0) + val
            if k_n % 4 == 0:
                nrm = math.sqrt(sum(x * x for x in cvec.values())) or 1.0
                centroids[best_c] = {tok: val / nrm for tok, val in cvec.items()}

    clusters_idx.sort(key=lambda idxs: (-len(idxs), idxs[0]))
    return [[entries[i] for i in idxs] for idxs in clusters_idx]


def pack_clusters_to_context(
    clusters: list[list[dict[str, Any]]],
    max_input_chars: int = 160_000,
) -> list[list[dict[str, Any]]]:
    """Pack entire entity clusters into batches bounded by `max_input_chars` (~40k-48k tokens)."""
    batches: list[list[dict[str, Any]]] = []
    cur_batch: list[dict[str, Any]] = []
    cur_chars = 0

    for cl in clusters:
        cl_blocks = [format_kb_entry(e) for e in cl]
        cl_chars = sum(len(b) + 2 for b in cl_blocks)

        if cur_batch and cur_chars + cl_chars > max_input_chars:
            batches.append(cur_batch)
            cur_batch = []
            cur_chars = 0

        if cl_chars <= max_input_chars:
            cur_batch.extend(cl)
            cur_chars += cl_chars
        else:
            for e, blk in zip(cl, cl_blocks):
                blen = len(blk) + 2
                if cur_batch and cur_chars + blen > max_input_chars:
                    batches.append(cur_batch)
                    cur_batch = []
                    cur_chars = 0
                cur_batch.append(e)
                cur_chars += blen

    if cur_batch:
        batches.append(cur_batch)
    return batches


def _pack_text_blocks(blocks: list[str], max_input_chars: int) -> list[list[str]]:
    groups: list[list[str]] = []
    cur: list[str] = []
    cur_len = 0
    for b in blocks:
        blen = len(b) + 2
        if cur and cur_len + blen > max_input_chars:
            groups.append(cur)
            cur = []
            cur_len = 0
        cur.append(b)
        cur_len += blen
    if cur:
        groups.append(cur)
    return groups


def consolidate_textbook(
    *,
    kb_entries: list[dict[str, Any]],
    round_idx: int,
    out_dir: Path,
    base_url: str,
    api_key: str,
    model: str,
    previous_textbook: str | None = None,
    max_input_chars: int = 160_000,
    reasoning_effort: str | None = "max",
    max_tokens: int = 49152,
    max_workers: int = 4,
    force_two_stage: bool = True,
    tag: str | None = None,
    bypass_proxy: bool = False,
) -> tuple[str, dict[str, Any]]:
    """Synthesize high-confidence KB entries into a cohesive textbook via 2-stage (~50k-token) consolidation."""
    out_dir.mkdir(parents=True, exist_ok=True)
    prefix = tag or f"v{round_idx}"
    textbook_path = out_dir / f"textbook_{prefix}.md"
    meta_path = out_dir / f"textbook_{prefix}_meta.json"

    if not kb_entries:
        fallback = previous_textbook or ""
        textbook_path.write_text(fallback, encoding="utf-8")
        meta = {"round": round_idx, "tag": prefix, "mode": "empty_kb_noop", "n_entries": 0}
        meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        return fallback, meta

    clusters = cluster_kb_entries(kb_entries)
    prev_len = len(previous_textbook or "")
    all_formatted = "\n\n".join(format_kb_entry(e) for cl in clusters for e in cl)

    total_prompt_toks = 0
    total_comp_toks = 0
    digest_files: list[str] = []

    need_map_reduce = (len(all_formatted) + prev_len > max_input_chars) or (
        force_two_stage and len(all_formatted) > int(max_input_chars * 0.65)
    )

    if not need_map_reduce:
        mode = "single_pass"
        user_prompt = build_consolidation_user_prompt(
            all_formatted,
            previous_textbook=previous_textbook,
            is_batch_digest=False,
        )
        res = call_chat_completion(
            base_url=base_url,
            api_key=api_key,
            model=model,
            messages=[
                {"role": "system", "content": CONSOLIDATE_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            max_tokens=max_tokens,
            reasoning_effort=reasoning_effort,
            timeout=900,
            bypass_proxy=bypass_proxy,
        )
        if not res["ok"] or not res["content"].strip():
            raise RuntimeError(f"Consolidation API failed: {res['error']}")
        textbook = res["content"].strip()
        u = res.get("usage") or {}
        total_prompt_toks += int(u.get("prompt_tokens") or 0)
        total_comp_toks += int(u.get("completion_tokens") or 0)
        n_batches = 1
        n_levels = 1
    else:
        mode = "two_stage_50k_map_reduce"
        packed = pack_clusters_to_context(clusters, max_input_chars=max_input_chars)
        n_batches = len(packed)
        print(
            f"  [consolidate:{prefix}] Level-1 Map: {len(kb_entries)} entries in {len(clusters)} clusters "
            f"-> {n_batches} batches (<= {max_input_chars:,} chars each, effort={reasoning_effort})",
            flush=True,
        )

        def _run_l1_batch(bi: int, batch: list[dict[str, Any]]) -> tuple[int, str, str, int, int]:
            df_path = out_dir / f"{prefix}_L1_digest_{bi:02d}.md"
            if df_path.exists() and df_path.read_text(encoding="utf-8").strip():
                d_txt = df_path.read_text(encoding="utf-8").strip()
                return bi, d_txt, str(df_path), 0, 0
            b_text = "\n\n".join(format_kb_entry(e) for e in batch)
            user_prompt = build_consolidation_user_prompt(
                b_text,
                is_batch_digest=True,
                batch_label=f"Level-1 Batch {bi}/{n_batches}, {len(batch)} notes",
            )
            res = call_chat_completion(
                base_url=base_url,
                api_key=api_key,
                model=model,
                messages=[
                    {"role": "system", "content": CONSOLIDATE_BATCH_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=max_tokens,
                reasoning_effort=reasoning_effort,
                timeout=900,
                bypass_proxy=bypass_proxy,
            )
            if not res["ok"] or not res["content"].strip():
                raise RuntimeError(f"Level-1 batch digest {bi} failed: {res['error']}")
            d_txt = res["content"].strip()
            df_path.write_text(d_txt, encoding="utf-8")
            u = res.get("usage") or {}
            pt = int(u.get("prompt_tokens") or 0)
            ct = int(u.get("completion_tokens") or 0)
            print(
                f"    [consolidate:{prefix}] L1 digest {bi}/{n_batches} done: "
                f"{len(b_text):,} -> {len(d_txt):,} chars (pt={pt}, ct={ct})",
                flush=True,
            )
            return bi, d_txt, str(df_path), pt, ct

        l1_results: dict[int, tuple[str, str]] = {}
        pool = ThreadPoolExecutor(max_workers=min(max_workers, n_batches))
        try:
            futs = [pool.submit(_run_l1_batch, bi, batch) for bi, batch in enumerate(packed, 1)]
            for fut in as_completed(futs):
                bi, d_txt, df_str, pt, ct = fut.result()
                l1_results[bi] = (d_txt, df_str)
                total_prompt_toks += pt
                total_comp_toks += ct
        except QuotaExhaustedError:
            pool.shutdown(wait=False, cancel_futures=True)
            raise
        finally:
            pool.shutdown(wait=True)

        current_blocks = [
            f"### Topical Digest {bi}/{n_batches}\n{l1_results[bi][0]}" for bi in range(1, n_batches + 1)
        ]
        digest_files.extend(l1_results[bi][1] for bi in range(1, n_batches + 1))

        # Recursive intermediate reduction if combined digests + previous_textbook still exceed max_input_chars
        level = 2
        while (sum(len(b) + 2 for b in current_blocks) + prev_len) > max_input_chars and len(current_blocks) > 1:
            sub_groups = _pack_text_blocks(current_blocks, max_input_chars=max_input_chars)
            if len(sub_groups) == len(current_blocks):
                # Force pairwise merge to guarantee termination
                sub_groups = [current_blocks[i : i + 2] for i in range(0, len(current_blocks), 2)]
            print(
                f"  [consolidate:{prefix}] Level-{level} Intermediate Reduce: "
                f"{len(current_blocks)} digests -> {len(sub_groups)} merged digests",
                flush=True,
            )
            next_blocks: list[str] = []
            for gi, grp in enumerate(sub_groups, 1):
                df_path = out_dir / f"{prefix}_L{level}_digest_{gi:02d}.md"
                if df_path.exists() and df_path.read_text(encoding="utf-8").strip():
                    d_txt = df_path.read_text(encoding="utf-8").strip()
                else:
                    g_text = "\n\n".join(grp)
                    up = build_consolidation_user_prompt(
                        g_text,
                        is_batch_digest=True,
                        batch_label=f"Level-{level} Group {gi}/{len(sub_groups)}",
                    )
                    res = call_chat_completion(
                        base_url=base_url,
                        api_key=api_key,
                        model=model,
                        messages=[
                            {"role": "system", "content": CONSOLIDATE_BATCH_SYSTEM_PROMPT},
                            {"role": "user", "content": up},
                        ],
                        max_tokens=max_tokens,
                        reasoning_effort=reasoning_effort,
                        timeout=900,
                        bypass_proxy=bypass_proxy,
                    )
                    if not res["ok"] or not res["content"].strip():
                        raise RuntimeError(f"Level-{level} digest {gi} failed: {res['error']}")
                    d_txt = res["content"].strip()
                    df_path.write_text(d_txt, encoding="utf-8")
                    u = res.get("usage") or {}
                    total_prompt_toks += int(u.get("prompt_tokens") or 0)
                    total_comp_toks += int(u.get("completion_tokens") or 0)
                next_blocks.append(f"### Merged Digest {gi}/{len(sub_groups)}\n{d_txt}")
                digest_files.append(str(df_path))
            current_blocks = next_blocks
            level += 1

        # Final Master Textbook Synthesis (Level-2 / final level)
        merged_digests = "\n\n".join(current_blocks)
        print(
            f"  [consolidate:{prefix}] Final Master Merge (Level-{level}): "
            f"digests={len(merged_digests):,} chars + prev={prev_len:,} chars (effort={reasoning_effort})",
            flush=True,
        )
        final_user = build_consolidation_user_prompt(
            merged_digests,
            previous_textbook=previous_textbook,
            is_batch_digest=False,
        )
        res = call_chat_completion(
            base_url=base_url,
            api_key=api_key,
            model=model,
            messages=[
                {"role": "system", "content": CONSOLIDATE_SYSTEM_PROMPT},
                {"role": "user", "content": final_user},
            ],
            max_tokens=max_tokens,
            reasoning_effort=reasoning_effort,
            timeout=900,
            bypass_proxy=bypass_proxy,
        )
        if not res["ok"] or not res["content"].strip():
            raise RuntimeError(f"Final master consolidation failed: {res['error']}")
        textbook = res["content"].strip()
        u = res.get("usage") or {}
        total_prompt_toks += int(u.get("prompt_tokens") or 0)
        total_comp_toks += int(u.get("completion_tokens") or 0)
        n_levels = level

    textbook_path.write_text(textbook, encoding="utf-8")
    meta = {
        "round": round_idx,
        "tag": prefix,
        "mode": mode,
        "reasoning_effort": reasoning_effort,
        "max_input_chars": max_input_chars,
        "n_entries": len(kb_entries),
        "n_clusters": len(clusters),
        "n_context_batches": n_batches,
        "n_levels": n_levels,
        "input_chars": len(all_formatted) + prev_len,
        "output_chars": len(textbook),
        "output_words": len(textbook.split()),
        "digest_files": digest_files,
        "prompt_tokens": total_prompt_toks,
        "completion_tokens": total_comp_toks,
    }
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    return textbook, meta
