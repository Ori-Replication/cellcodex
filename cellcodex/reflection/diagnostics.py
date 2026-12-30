"""Structured prediction-vs-ground-truth diagnostics with per-perturbation gene batching.

Design:
- Each perturbation is analyzed individually (preserving full pathway context).
- Missed genes are stratified into specific (freq < 0.10) + sampled common background
  (freq >= 0.10), with training-set DEG frequency annotated on every gene.
- Adaptive gene-batching rules:
  * <= 25 missed genes: 1 batch (all missed genes)
  * 26..150 missed genes: select up to 50 missed genes -> 2 batches of <=25 genes
  * > 150 missed genes: select up to 100 missed genes -> 2 batches of <=50 genes
  No single reflection call ever exceeds 50 missed genes.
- Batch 1 carries Hits + Errors (flips & FPs) + Miss slice 1;
  Batch 2 (if present) carries Miss slice 2 with brief anchor context to avoid duplicating Hits/Errors.
"""

from __future__ import annotations

import hashlib
import random
from typing import Any

from cellcodex.metrics import _dedup_norm


def _fmt_gene(gene: str, gene_freq: dict[str, float]) -> str:
    f = float(gene_freq.get(gene, 0.0))
    return f"{gene}(f={f:.2f})"


def _sample_misses(
    genes_ordered: list[str],
    gene_freq: dict[str, float],
    *,
    max_total: int,
    bg_ratio: float,
    spec_freq_thresh: float,
    seed_key: str,
) -> tuple[list[str], int, int]:
    """Select up to `max_total` missed genes, balancing top specific and sampled background genes."""
    spec = [g for g in genes_ordered if float(gene_freq.get(g, 0.0)) < spec_freq_thresh]
    bg = [g for g in genes_ordered if float(gene_freq.get(g, 0.0)) >= spec_freq_thresh]

    if len(genes_ordered) <= max_total:
        return list(genes_ordered), len(spec), len(bg)

    bg_quota = min(len(bg), max(1, int(round(max_total * bg_ratio)))) if bg else 0
    spec_quota = min(len(spec), max_total - bg_quota)
    leftover = max_total - (spec_quota + bg_quota)
    if leftover > 0 and len(bg) > bg_quota:
        bg_quota = min(len(bg), bg_quota + leftover)
    elif leftover > 0 and len(spec) > spec_quota:
        spec_quota = min(len(spec), spec_quota + leftover)

    chosen_spec = spec[:spec_quota]

    if bg_quota <= 0:
        chosen_bg: list[str] = []
    elif len(bg) <= bg_quota:
        chosen_bg = list(bg)
    else:
        head_k = min(3, bg_quota)
        chosen_bg = list(bg[:head_k])
        rem = bg[head_k:]
        need = bg_quota - head_k
        if need > 0 and rem:
            seed_int = int(hashlib.md5(seed_key.encode("utf-8")).hexdigest()[:8], 16)
            rng = random.Random(seed_int)
            picked = rng.sample(rem, min(need, len(rem)))
            rem_idx = {g: i for i, g in enumerate(rem)}
            picked.sort(key=lambda g: rem_idx[g])
            chosen_bg.extend(picked)

    # Interleave specific and background slightly so multi-batch slices both see spec + bg
    combined: list[str] = []
    si, bi = 0, 0
    while si < len(chosen_spec) or bi < len(chosen_bg):
        for _ in range(2):
            if si < len(chosen_spec):
                combined.append(chosen_spec[si])
                si += 1
        if bi < len(chosen_bg):
            combined.append(chosen_bg[bi])
            bi += 1
    return combined, len(spec), len(bg)


def summarize_reasoning(thinking_text: str, max_chars: int = 1200) -> str:
    txt = " ".join(str(thinking_text or "").split())
    if not txt:
        return "(no reasoning trace captured)"
    if len(txt) <= max_chars:
        return txt
    head = int(max_chars * 0.65)
    tail = max_chars - head - 5
    return f"{txt[:head]} ... {txt[-tail:]}"


def _plan_miss_budget_and_chunks(
    tot_miss: int,
    *,
    small_chunk: int = 25,
    max_chunk: int = 50,
    large_threshold: int = 150,
) -> tuple[int, int]:
    """Return (total_miss_to_select, chunk_size) respecting <=50/call and ~25/call for smaller DEGs."""
    if tot_miss <= small_chunk:
        return tot_miss, max(1, small_chunk)
    if tot_miss <= large_threshold:
        # Up to 50 missed genes, split into chunks of ~25 (at most 2 batches)
        return min(tot_miss, small_chunk * 2), small_chunk
    # Large perturbations (>150 missed): up to 100 missed genes split into 2 batches of <=50
    return min(tot_miss, max_chunk * 2), max_chunk


def build_perturbation_reflection_tasks(
    *,
    sample_id: str,
    row: dict[str, Any],
    pred_up: list[str],
    pred_down: list[str],
    gt_up: list[str],
    gt_down: list[str],
    thinking_text: str,
    gene_freq: dict[str, float],
    small_chunk: int = 25,
    max_chunk: int = 50,
    bg_ratio: float = 0.35,
    spec_freq_thresh: float = 0.10,
) -> list[dict[str, Any]]:
    """Build 1 or 2 gene-batched reflection task cards for a single perturbation."""
    modality = str(row.get("modality") or "gene_crispri")
    cell_line = str(row.get("cell_line") or "")
    target = str(row.get("gene_target") or row.get("drug_name") or "").strip()
    tg_upper = target.upper() if modality == "gene_crispri" else ""

    p_up = [g for g in _dedup_norm(pred_up) if g != tg_upper]
    p_dn = [g for g in _dedup_norm(pred_down) if g != tg_upper]
    g_up_ord = [g for g in _dedup_norm(gt_up) if g != tg_upper]
    g_up_set = set(g_up_ord)
    g_dn_ord = [g for g in _dedup_norm(gt_down) if g != tg_upper and g not in g_up_set]
    g_dn_set = set(g_dn_ord)

    p_up_set, p_dn_set = set(p_up), set(p_dn)
    conflicts = p_up_set & p_dn_set
    clean_p_up = [g for g in p_up if g not in conflicts]
    clean_p_dn = [g for g in p_dn if g not in conflicts]

    hits_up = [g for g in clean_p_up if g in g_up_set]
    hits_dn = [g for g in clean_p_dn if g in g_dn_set]

    flips_up_actual_dn = [g for g in clean_p_up if g in g_dn_set]
    flips_dn_actual_up = [g for g in clean_p_dn if g in g_up_set]

    g_all_set = g_up_set | g_dn_set
    fp_up = [g for g in clean_p_up if g not in g_all_set]
    fp_dn = [g for g in clean_p_dn if g not in g_all_set]

    p_all_clean = set(clean_p_up) | set(clean_p_dn)
    miss_up_all = [g for g in g_up_ord if g not in p_all_clean]
    miss_dn_all = [g for g in g_dn_ord if g not in p_all_clean]
    tot_miss = len(miss_up_all) + len(miss_dn_all)

    sel_total, chunk_size = _plan_miss_budget_and_chunks(
        tot_miss, small_chunk=small_chunk, max_chunk=max_chunk
    )

    if tot_miss == 0:
        up_budget, dn_budget = 0, 0
    elif tot_miss <= sel_total:
        up_budget, dn_budget = len(miss_up_all), len(miss_dn_all)
    else:
        up_budget = round(sel_total * len(miss_up_all) / tot_miss)
        if miss_up_all and up_budget == 0:
            up_budget = 1
        if miss_dn_all and up_budget == sel_total:
            up_budget = sel_total - 1
        dn_budget = sel_total - up_budget

    miss_up_sel, miss_up_spec_n, miss_up_bg_n = _sample_misses(
        miss_up_all,
        gene_freq,
        max_total=up_budget,
        bg_ratio=bg_ratio,
        spec_freq_thresh=spec_freq_thresh,
        seed_key=f"{sample_id}:{cell_line}:{target}:up",
    )
    miss_dn_sel, miss_dn_spec_n, miss_dn_bg_n = _sample_misses(
        miss_dn_all,
        gene_freq,
        max_total=dn_budget,
        bg_ratio=bg_ratio,
        spec_freq_thresh=spec_freq_thresh,
        seed_key=f"{sample_id}:{cell_line}:{target}:dn",
    )

    # Combine labeled misses and split into gene batches of <= chunk_size (strictly <= max_chunk)
    labeled_misses: list[tuple[str, str]] = []
    ui, di = 0, 0
    while ui < len(miss_up_sel) or di < len(miss_dn_sel):
        if ui < len(miss_up_sel):
            labeled_misses.append((miss_up_sel[ui], "up"))
            ui += 1
        if di < len(miss_dn_sel):
            labeled_misses.append((miss_dn_sel[di], "down"))
            di += 1

    eff_chunk = min(max(1, chunk_size), max_chunk)
    n_tot_sel = len(labeled_misses)
    if n_tot_sel == 0:
        miss_chunks: list[list[tuple[str, str]]] = [[]]
    elif n_tot_sel <= eff_chunk:
        miss_chunks = [labeled_misses]
    else:
        n_parts = (n_tot_sel + eff_chunk - 1) // eff_chunk
        # Distribute evenly across n_parts so there is never a tiny 1-gene tail batch
        base_sz, rem = divmod(n_tot_sel, n_parts)
        miss_chunks = []
        pos = 0
        for p in range(n_parts):
            sz = base_sz + (1 if p < rem else 0)
            miss_chunks.append(labeled_misses[pos : pos + sz])
            pos += sz

    n_chunks = len(miss_chunks)
    n_cells = row.get("n_cells_perturb")
    cells_tag = f" | Perturbed cells: {n_cells}" if n_cells is not None else ""
    if modality == "gene_crispri":
        pert_header = f"[{sample_id}] Cell line: {cell_line} | CRISPRi knockdown target: {target}{cells_tag}"
    else:
        dose = row.get("dose", "")
        dose_unit = row.get("dose_unit", "uM")
        pert_header = f"[{sample_id}] Cell line: {cell_line} | Drug: {target} ({dose} {dose_unit}){cells_tag}"

    reasoning_summary = summarize_reasoning(thinking_text)
    h_up_s = ", ".join(_fmt_gene(g, gene_freq) for g in hits_up) or "none"
    h_dn_s = ", ".join(_fmt_gene(g, gene_freq) for g in hits_dn) or "none"
    tot_spec = miss_up_spec_n + miss_dn_spec_n
    tot_bg = miss_up_bg_n + miss_dn_bg_n

    flip_parts = []
    if flips_up_actual_dn:
        flip_parts.append(
            "pred_UP/actual_DOWN=[" + ", ".join(_fmt_gene(g, gene_freq) for g in flips_up_actual_dn) + "]"
        )
    if flips_dn_actual_up:
        flip_parts.append(
            "pred_DOWN/actual_UP=[" + ", ".join(_fmt_gene(g, gene_freq) for g in flips_dn_actual_up) + "]"
        )
    flip_str = "; ".join(flip_parts) if flip_parts else "none"
    fp_up_s = ", ".join(_fmt_gene(g, gene_freq) for g in fp_up) or "none"
    fp_dn_s = ", ".join(_fmt_gene(g, gene_freq) for g in fp_dn) or "none"

    tasks: list[dict[str, Any]] = []
    for ci, chunk in enumerate(miss_chunks, 1):
        c_up = [g for g, d in chunk if d == "up"]
        c_dn = [g for g, d in chunk if d == "down"]
        m_up_s = ", ".join(_fmt_gene(g, gene_freq) for g in c_up) or "none"
        m_dn_s = ", ".join(_fmt_gene(g, gene_freq) for g in c_dn) or "none"

        lines = [
            f"{pert_header} (Gene Batch {ci}/{n_chunks})",
            f"- Prior reasoning summary: {reasoning_summary}",
            f"- Ground-truth DEG counts: total={len(g_all_set)} (up={len(g_up_ord)}, down={len(g_dn_ord)}) | "
            f"Predicted: total={len(clean_p_up)+len(clean_p_dn)} (up={len(clean_p_up)}, down={len(clean_p_dn)})",
        ]
        if ci == 1:
            lines.append(
                f"- Hits (correct direction, n={len(hits_up)+len(hits_dn)}): UP=[{h_up_s}] | DOWN=[{h_dn_s}]"
            )
            lines.append(
                f"- Misses (batch {ci}/{n_chunks}, showing {len(chunk)} of {tot_miss} total "
                f"[{tot_spec} specific, {tot_bg} background]): UP=[{m_up_s}] | DOWN=[{m_dn_s}]"
            )
            lines.append(
                f"- Errors: Direction flips: {flip_str} | "
                f"False positives (n={len(fp_up)+len(fp_dn)}): pred_UP=[{fp_up_s}] ; pred_DOWN=[{fp_dn_s}]"
            )
        else:
            lines.append(
                f"- Note: Hits and Errors for {sample_id} were already reflected in Gene Batch 1/{n_chunks}. "
                f"Focus this reflection strictly on this second batch of missed genes."
            )
            lines.append(
                f"- Misses (batch {ci}/{n_chunks}, showing {len(chunk)} of {tot_miss} total "
                f"[{tot_spec} specific, {tot_bg} background]): UP=[{m_up_s}] | DOWN=[{m_dn_s}]"
            )

        tasks.append(
            {
                "task_id": f"{sample_id}_G{ci}",
                "sample_id": sample_id,
                "gene_batch_idx": ci,
                "gene_batch_total": n_chunks,
                "n_miss_in_batch": len(chunk),
                "modality": modality,
                "cell_line": cell_line,
                "target": target,
                "hits_count": len(hits_up) + len(hits_dn),
                "miss_total": tot_miss,
                "fp_count": len(fp_up) + len(fp_dn),
                "flip_count": len(flips_up_actual_dn) + len(flips_dn_actual_up),
                "card_text": "\n".join(lines),
            }
        )
    return tasks
