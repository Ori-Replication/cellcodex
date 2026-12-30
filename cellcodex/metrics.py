"""Evaluation metrics and DEG JSON parser implementing Section 4.2 of the CellCodex paper.

Includes:
  - Dir-F1, IDF-F1 (w_g = 1 / log2(2 + 50 * f_g)), SpecF1, True-SpecF1
  - Interleaved directional P@20 and DirAcc
  - Mean-centered cosine Perturbation Discrimination Score (Cent-PDS) and Within-CL Cent-PDS
  - Response-size Spearman rank correlation (Size-Corr)
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
import math
import re
from typing import Any

import numpy as np
from scipy.stats import rankdata, spearmanr

from cellcodex.data_utils import sample_key

_JSON_FENCE_RE = re.compile(r"```(?:json)?\s*([\s\S]*?)```", re.IGNORECASE)
_THINK_CLOSE_RE = re.compile(r"</think>", re.IGNORECASE)
_THINK_BLOCK_RE = re.compile(r"<think>([\s\S]*?)</think>", re.IGNORECASE)


def _dedup_norm(items: Any) -> list[str]:
    if not isinstance(items, list):
        return []
    seen: set[str] = set()
    out: list[str] = []
    for raw in items:
        if not isinstance(raw, str):
            continue
        g = raw.strip().upper()
        if not g or g in seen:
            continue
        seen.add(g)
        out.append(g)
    return out


def _is_valid_deg_dict(obj: Any) -> bool:
    if not isinstance(obj, dict):
        return False
    if "upregulated" not in obj or "downregulated" not in obj:
        return False
    up, dn = obj.get("upregulated"), obj.get("downregulated")
    if not isinstance(up, list) or not isinstance(dn, list):
        return False
    return all(isinstance(x, str) for x in up) and all(isinstance(x, str) for x in dn)


def parse_deg_response(raw_text: str) -> dict[str, Any]:
    """Parse optional reasoning trace and final ```json {"upregulated": [...], "downregulated": [...]}```."""
    text = str(raw_text or "")
    think_match = _THINK_BLOCK_RE.search(text)
    thinking_text = think_match.group(1).strip() if think_match else ""

    close_matches = list(_THINK_CLOSE_RE.finditer(text))
    answer_text = text[close_matches[-1].end():].strip() if close_matches else text.strip()
    if not thinking_text and answer_text:
        m_fence = _JSON_FENCE_RE.search(answer_text)
        if m_fence:
            thinking_text = answer_text[:m_fence.start()].strip()

    def _try_extract(blob: str) -> dict[str, Any] | None:
        fences = _JSON_FENCE_RE.findall(blob)
        for cand in reversed(fences):
            try:
                obj = json.loads(cand.strip())
                if _is_valid_deg_dict(obj):
                    return obj
            except Exception:
                continue
        idx = blob.rfind("{")
        while idx != -1:
            end = blob.rfind("}")
            if end > idx:
                try:
                    obj = json.loads(blob[idx : end + 1])
                    if _is_valid_deg_dict(obj):
                        return obj
                except Exception:
                    pass
            idx = blob.rfind("{", 0, idx)
        return None

    parsed = _try_extract(answer_text) or _try_extract(text)
    if parsed is None:
        return {
            "parse_ok": False,
            "upregulated": [],
            "downregulated": [],
            "thinking_text": thinking_text,
        }
    return {
        "parse_ok": True,
        "upregulated": _dedup_norm(parsed["upregulated"]),
        "downregulated": _dedup_norm(parsed["downregulated"]),
        "thinking_text": thinking_text,
    }


def parse_gt_json(gt_raw: str | dict[str, Any]) -> tuple[list[str], list[str]]:
    obj = json.loads(gt_raw) if isinstance(gt_raw, str) else gt_raw
    up = _dedup_norm(obj.get("upregulated", []))
    up_set = set(up)
    dn = [g for g in _dedup_norm(obj.get("downregulated", [])) if g not in up_set]
    return up, dn


def _interleave_top_k(up_list: list[str], dn_list: list[str], k: int = 20) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for i in range(max(len(up_list), len(dn_list))):
        if i < len(up_list) and up_list[i] not in seen:
            out.append((up_list[i], "up"))
            seen.add(up_list[i])
            if len(out) >= k:
                break
        if i < len(dn_list) and dn_list[i] not in seen:
            out.append((dn_list[i], "down"))
            seen.add(dn_list[i])
            if len(out) >= k:
                break
    return out


def gene_idf_weight(gene: str, gene_freq: dict[str, float]) -> float:
    """Inverse-frequency weight w_g = 1 / log2(2 + 50 * f_g)."""
    return 1.0 / math.log2(2.0 + 50.0 * float(gene_freq.get(str(gene).strip().upper(), 0.0)))


def score_single_prediction(
    pred_up: list[str],
    pred_down: list[str],
    gt_up: list[str],
    gt_down: list[str],
    gene_freq: dict[str, float],
    *,
    target_gene: str | None = None,
    spec_freq_thresh: float = 0.10,
    n_ref_docs: int = 3000,
) -> dict[str, float]:
    """Compute per-perturbation directional metrics (values in [0, 1])."""
    del n_ref_docs
    tg = str(target_gene).strip().upper() if target_gene else ""

    pu_raw = [g for g in _dedup_norm(pred_up) if g != tg]
    pd_raw = [g for g in _dedup_norm(pred_down) if g != tg]
    conflicts = set(pu_raw) & set(pd_raw)
    pu_list = [g for g in pu_raw if g not in conflicts]
    pd_list = [g for g in pd_raw if g not in conflicts]

    gu_list = [g for g in _dedup_norm(gt_up) if g != tg]
    gu_set = set(gu_list)
    gd_list = [g for g in _dedup_norm(gt_down) if g != tg and g not in gu_set]
    gd_set = set(gd_list)

    pu_set, pd_set = set(pu_list), set(pd_list)
    pred_all = pu_set | pd_set
    gt_all = gu_set | gd_set
    pred_size = len(pred_all)
    gt_size = len(gt_all)

    tp_up = pu_set & gu_set
    tp_dn = pd_set & gd_set
    tp = len(tp_up) + len(tp_dn)
    opp = len((pu_set & gd_set) | (pd_set & gu_set))
    dir_f1 = (2.0 * tp / (pred_size + gt_size)) if (pred_size + gt_size) > 0 else 0.0
    dir_acc = (tp / (tp + opp)) if (tp + opp) > 0 else float("nan")

    w_tp = sum(gene_idf_weight(g, gene_freq) for g in tp_up) + sum(gene_idf_weight(g, gene_freq) for g in tp_dn)
    w_pred = sum(gene_idf_weight(g, gene_freq) for g in pu_set) + sum(gene_idf_weight(g, gene_freq) for g in pd_set)
    w_gt = sum(gene_idf_weight(g, gene_freq) for g in gu_set) + sum(gene_idf_weight(g, gene_freq) for g in gd_set)
    dir_idf_f1 = (2.0 * w_tp / (w_pred + w_gt)) if (w_pred + w_gt) > 0 else 0.0

    pu_spec = {g for g in pu_set if gene_freq.get(g, 0.0) < spec_freq_thresh}
    pd_spec = {g for g in pd_set if gene_freq.get(g, 0.0) < spec_freq_thresh}
    gu_spec = {g for g in gu_set if gene_freq.get(g, 0.0) < spec_freq_thresh}
    gd_spec = {g for g in gd_set if gene_freq.get(g, 0.0) < spec_freq_thresh}
    tp_spec = len(pu_spec & gu_spec) + len(pd_spec & gd_spec)
    p_spec_sz = len(pu_spec) + len(pd_spec)
    g_spec_sz = len(gu_spec) + len(gd_spec)
    spec_f1 = (2.0 * tp_spec / (p_spec_sz + g_spec_sz)) if (p_spec_sz + g_spec_sz > 0 and g_spec_sz > 0) else 0.0

    top20 = _interleave_top_k(pu_list, pd_list, k=20)
    tp20_dir = sum(1 for g, d in top20 if (d == "up" and g in gu_set) or (d == "down" and g in gd_set))
    tp20_undir = sum(1 for g, _ in top20 if g in gt_all)
    p_at_20 = (tp20_dir / len(top20)) if top20 else 0.0
    undir_p_at_20 = (tp20_undir / len(top20)) if top20 else 0.0

    freq_bias = (sum(gene_freq.get(g, 0.0) for g in pred_all) / pred_size) if pred_size > 0 else 0.0

    return {
        "dir_idf_f1": float(dir_idf_f1),
        "spec_f1": float(spec_f1),
        "p_at_20": float(p_at_20),
        "dir_p_at_20": float(p_at_20),
        "undir_p_at_20": float(undir_p_at_20),
        "dir_f1": float(dir_f1),
        "dir_acc": float(dir_acc),
        "tp": float(tp),
        "n_pred": float(pred_size),
        "n_gt": float(gt_size),
        "freq_bias": float(freq_bias),
    }


def compute_centered_pds(pred_vecs: list[dict[str, float]], gt_vecs: list[dict[str, float]]) -> float:
    """Mean-centered cosine Perturbation Discrimination Score with unbiased midranks (0.500 = chance)."""
    n = len(gt_vecs)
    if n < 2:
        return 0.5
    vocab = sorted({g for d in pred_vecs for g in d} | {g for d in gt_vecs for g in d})
    if not vocab:
        return 0.5
    g2i = {g: i for i, g in enumerate(vocab)}
    P = np.zeros((n, len(vocab)), dtype=np.float32)
    G = np.zeros((n, len(vocab)), dtype=np.float32)
    for i in range(n):
        for g, v in pred_vecs[i].items():
            P[i, g2i[g]] = v
        for g, v in gt_vecs[i].items():
            G[i, g2i[g]] = v
    Pc = P - P.mean(axis=0, keepdims=True)
    Gc = G - G.mean(axis=0, keepdims=True)
    Pn = Pc / np.maximum(np.linalg.norm(Pc, axis=1, keepdims=True), 1e-8)
    Gn = Gc / np.maximum(np.linalg.norm(Gc, axis=1, keepdims=True), 1e-8)
    S = Pn @ Gn.T
    scores = []
    for i in range(n):
        ranks = rankdata(S[i], method="average")
        scores.append((ranks[i] - 1.0) / (n - 1.0))
    return float(np.mean(scores))


def compute_within_cl_centered_pds(
    rows: list[dict[str, Any]],
    pred_vecs: list[dict[str, float]],
    gt_vecs: list[dict[str, float]],
) -> float:
    """Macro average of Cent-PDS computed separately within each cell line (eliminates cross-CL confounding)."""
    by_cl: dict[str, list[int]] = defaultdict(list)
    for idx, r in enumerate(rows):
        by_cl[str(r.get("cell_line") or "").strip()].append(idx)
    vals = []
    for idxs in by_cl.values():
        if len(idxs) >= 2:
            vals.append(compute_centered_pds([pred_vecs[i] for i in idxs], [gt_vecs[i] for i in idxs]))
    return float(np.mean(vals)) if vals else 0.5


def compute_suite_cl_freq(rows: list[dict[str, Any]]) -> dict[str, float]:
    """Compute within-suite empirical DEG frequency per gene for True-SpecF1."""
    cnt: Counter[str] = Counter()
    for r in rows:
        gu, gd = parse_gt_json(r["ground_truth_json"])
        for g in set(gu) | set(gd):
            cnt[g] += 1
    n = max(len(rows), 1)
    return {g: c / n for g, c in cnt.items()}


def evaluate_suite(
    rows: list[dict[str, Any]],
    preds_map: dict[str, dict[str, Any]],
    gene_freq: dict[str, float],
    *,
    is_gene: bool,
    cl_freq: dict[str, float] | None = None,
    max_genes_cap: int | None = None,
) -> dict[str, Any]:
    """Evaluate a complete suite of perturbations and return all paper metrics + breakdowns."""
    cf = cl_freq if cl_freq is not None else compute_suite_cl_freq(rows)
    f1s, idfs, sfs, tsfs, p20s, dacs, lens, gt_lens = [], [], [], [], [], [], [], []
    pvecs, gvecs = [], []
    unseen_idx: list[int] = []
    seen_idx: list[int] = []
    by_quad: dict[str, dict[str, list[float]]] = {}
    by_cl: dict[str, dict[str, list[float]]] = {}

    for idx, r in enumerate(rows):
        sk = sample_key(r)
        rec = preds_map.get(sk) or {}
        pu = list(rec.get("pred_up") or [])
        pd = list(rec.get("pred_down") or [])
        if max_genes_cap is not None and (len(pu) + len(pd)) > max_genes_cap:
            inter = _interleave_top_k(pu, pd, k=max_genes_cap)
            pu = [g for g, d in inter if d == "up"]
            pd = [g for g, d in inter if d == "down"]

        gu, gd = parse_gt_json(r["ground_truth_json"])
        tg = str(r.get("gene_target") or "").strip().upper() if is_gene else None
        m = score_single_prediction(pu, pd, gu, gd, gene_freq, target_gene=tg)

        f1s.append(m["dir_f1"] * 100.0)
        idfs.append(m["dir_idf_f1"] * 100.0)
        sfs.append(m["spec_f1"] * 100.0)
        p20s.append(m["p_at_20"] * 100.0)
        lens.append(float(m["n_pred"]))
        gt_lens.append(float(m["n_gt"]))
        if not math.isnan(m["dir_acc"]):
            dacs.append(m["dir_acc"] * 100.0)

        pu_s = {g for g in _dedup_norm(pu) if not tg or g != tg}
        pd_s = {g for g in _dedup_norm(pd) if (not tg or g != tg) and g not in pu_s}
        gu_s = {g for g in gu if not tg or g != tg}
        gd_s = {g for g in gd if (not tg or g != tg) and g not in gu_s}

        pu_t = {g for g in pu_s if gene_freq.get(g, 0.0) < 0.10 and cf.get(g, 0.0) < 0.10}
        pd_t = {g for g in pd_s if gene_freq.get(g, 0.0) < 0.10 and cf.get(g, 0.0) < 0.10}
        gu_t = {g for g in gu_s if gene_freq.get(g, 0.0) < 0.10 and cf.get(g, 0.0) < 0.10}
        gd_t = {g for g in gd_s if gene_freq.get(g, 0.0) < 0.10 and cf.get(g, 0.0) < 0.10}
        den_t = len(pu_t) + len(pd_t) + len(gu_t) + len(gd_t)
        tsf = 200.0 * (len(pu_t & gu_t) + len(pd_t & gd_t)) / den_t if (den_t > 0 and len(gu_t) + len(gd_t) > 0) else 0.0
        tsfs.append(tsf)

        pv = {g: 1.0 for g in pu_s}
        pv.update({g: -1.0 for g in pd_s})
        gv = {g: 1.0 for g in gu_s}
        gv.update({g: -1.0 for g in gd_s})
        pvecs.append(pv)
        gvecs.append(gv)

        split = str(r.get("gene_split") or "")
        if "unseen" in split:
            unseen_idx.append(idx)
        else:
            seen_idx.append(idx)

        q = str(r.get("generalization_quadrant") or "all")
        qd = by_quad.setdefault(q, {"dir_f1": [], "spec_f1": [], "true_spec_f1": [], "p20": [], "dir_acc": [], "n_pred": []})
        qd["dir_f1"].append(f1s[-1])
        qd["spec_f1"].append(sfs[-1])
        qd["true_spec_f1"].append(tsf)
        qd["p20"].append(p20s[-1])
        if not math.isnan(m["dir_acc"]):
            qd["dir_acc"].append(m["dir_acc"] * 100.0)
        qd["n_pred"].append(lens[-1])

        cl = str(r.get("cell_line") or "").strip()
        cd = by_cl.setdefault(cl, {"dir_f1": [], "spec_f1": [], "p20": [], "n_pred": []})
        cd["dir_f1"].append(f1s[-1])
        cd["spec_f1"].append(sfs[-1])
        cd["p20"].append(p20s[-1])
        cd["n_pred"].append(lens[-1])

    size_corr = float(spearmanr(lens, gt_lens).statistic) if len(set(lens)) > 1 and len(set(gt_lens)) > 1 else 0.0
    if math.isnan(size_corr):
        size_corr = 0.0

    def _subset_summary(idxs: list[int]) -> dict[str, float]:
        if not idxs:
            return {}
        return {
            "n": len(idxs),
            "dir_f1": float(np.mean([f1s[i] for i in idxs])),
            "spec_f1": float(np.mean([sfs[i] for i in idxs])),
            "true_spec_f1": float(np.mean([tsfs[i] for i in idxs])),
            "p20": float(np.mean([p20s[i] for i in idxs])),
            "cent_pds": float(compute_centered_pds([pvecs[i] for i in idxs], [gvecs[i] for i in idxs])),
        }

    return {
        "n": len(rows),
        "dir_f1": float(np.mean(f1s)),
        "idf_f1": float(np.mean(idfs)),
        "spec_f1": float(np.mean(sfs)),
        "true_spec_f1": float(np.mean(tsfs)),
        "p20": float(np.mean(p20s)),
        "dir_acc": float(np.mean(dacs)) if dacs else 0.0,
        "n_pred": float(np.mean(lens)),
        "cent_pds": float(compute_centered_pds(pvecs, gvecs)),
        "within_cl_cent_pds": float(compute_within_cl_centered_pds(rows, pvecs, gvecs)),
        "size_corr": size_corr,
        "seen": _subset_summary(seen_idx),
        "unseen": _subset_summary(unseen_idx),
        "by_quadrant": {q: {k: (float(np.mean(v)) if v else 0.0) for k, v in qd.items()} for q, qd in sorted(by_quad.items())},
        "by_cell_line": {cl: {k: (float(np.mean(v)) if v else 0.0) for k, v in cd.items()} for cl, cd in sorted(by_cl.items())},
    }


def aggregate_metrics(per_sample: list[dict[str, Any]]) -> dict[str, Any]:
    """Aggregate per-sample metric dicts (overall + by generalization_quadrant)."""
    if not per_sample:
        return {"n": 0}
    keys = [
        "dir_idf_f1",
        "spec_f1",
        "p_at_20",
        "dir_p_at_20",
        "undir_p_at_20",
        "dir_f1",
        "dir_acc",
        "tp",
        "n_pred",
        "n_gt",
        "freq_bias",
    ]

    def _agg(rows: list[dict[str, Any]]) -> dict[str, float]:
        out: dict[str, float] = {"n": len(rows)}
        out["parse_ok_rate"] = float(np.mean([1.0 if r.get("parse_ok") else 0.0 for r in rows]))
        for k in keys:
            vals = [float(r["metrics"][k]) for r in rows if not math.isnan(float(r["metrics"][k]))]
            out[k] = float(np.mean(vals)) if vals else 0.0
        for k in ("dir_idf_f1", "spec_f1", "p_at_20", "dir_p_at_20", "undir_p_at_20", "dir_f1", "dir_acc"):
            out[f"{k}_x100"] = round(out[k] * 100.0, 2)
        return out

    summary: dict[str, Any] = {"overall": _agg(per_sample)}
    by_quad: dict[str, list[dict[str, Any]]] = {}
    for r in per_sample:
        q = str(r.get("generalization_quadrant") or "unknown")
        by_quad.setdefault(q, []).append(r)
    if len(by_quad) > 1 or "unknown" not in by_quad:
        summary["by_quadrant"] = {q: _agg(rs) for q, rs in sorted(by_quad.items())}
    return summary
