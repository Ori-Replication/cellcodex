"""Unified, Leak-Free SOTA Virtual Cell Baseline Trainer & Evaluator (GPU Accelerated).

Trains and evaluates 8 representative perturbation models on our exact zero-leakage splits:
  1. Systema-PerturbedMean  (Nature Biotech 2025 null floor)
  2. Prompt-Ridge           (One-hot [target, cell_line] Ridge with intercept)
  3. Linear-BioEmb-Ridge    (Nature Methods 2025 linear model + ESM2/GO or MorganFP+dose + Ctrl PCA)
  4. scVI-BioEmb-Latent     (NB-VAE + continuous bio-embedding latent shift)
  5. TxPert-KG-GAT          (Nature Biotech 2026 / GEARS-style cross-CL GO+ESM2 Graph Attention, Gene track)
  6. VCC-Residual-MLP       (Arc VCC 2025 #2 + PerturBench DecoderOnly FiLM Residual MLP)
  7. STATE-ST-Canonical     (Accelerated Arc Institute STATE, Cell 2026 — 8-layer bidirectional Set Transformer + OT Energy Distance)
  8. STATE-ST-DEHead        (Accelerated STATE-ST co-trained with direct DEG calibration head)
  9. PIE-PerceiverIO        (Arc Institute PIE, Oct 2026 — Perceiver IO + leak-free LOO evidence + multi-task DE/LFC/Dir loss)

Supports both training budgets:
  - `full`    : Full denoised training set (1,849 gene / 1,744 drug — 0% overlap with test)
  - `matched` : Exact CellCodex Tier A training perturbations (240 gene / 160 drug)

Evaluates EVERY model under identical CellCodex metrics (`Dir-F1`, `Dir-IDF-F1`, `SpecF1`,
`P@20`, `Dir-Acc`, `AvgLen`, `K=22 F1/IDF`, and per-quadrant breakdowns), calibrating adaptive
thresholds strictly on held-out validation (`val_hct116_120` / `drug_val`).
"""

from __future__ import annotations

import argparse
import gc
import json
import math
import os
from pathlib import Path
import sys
import time
from typing import Any

os.environ.setdefault("OMP_NUM_THREADS", "4")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
os.environ.setdefault("MKL_NUM_THREADS", "4")

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from baselines.models import (
    FastPiePerceiverIO,
    FastStateTransition,
    NBVAELatentShift,
    TxPertKGGAT,
    VCCResidualMLP,
    pie_de_loss,
    pie_lfc_and_dir_loss,
    sample_pseudo_cell_sets,
    vectorized_energy_distance,
)
from cellcodex.data_utils import load_gene_freq, sample_key
from cellcodex.metrics import _interleave_top_k, aggregate_metrics, parse_gt_json, score_single_prediction

CACHE_DIR = ROOT / "baselines" / "cache"
RESULTS_DIR = ROOT / "baselines" / "results"


# ---------------------------------------------------------------------------
# Fast Exact Threshold Calibration (Val Only!) & Evaluation Harness
# ---------------------------------------------------------------------------

def scores_to_deg_lists(
    rank_scores: np.ndarray,      # (N, G) non-negative ranking strength
    signed_lfc: np.ndarray,       # (N, G) signed direction
    vocab: list[str],
    rows: list[dict[str, Any]],
    *,
    tau: float,
    is_gene: bool,
    max_genes: int = 1200,
    fixed_k_per_dir: int | None = None,
) -> list[tuple[list[str], list[str]]]:
    """Convert dense per-gene scores into ranked `(up, down)` official HGNC gene lists."""
    preds: list[tuple[list[str], list[str]]] = []
    for i, r in enumerate(rows):
        tgt = str(r.get("gene_target") or "").strip().upper() if is_gene else ""
        rs = rank_scores[i]
        lf = signed_lfc[i]

        if fixed_k_per_dir is not None:
            up_mask = lf > 0
            dn_mask = lf < 0
            up_idx = np.where(up_mask)[0]
            dn_idx = np.where(dn_mask)[0]
            if len(up_idx):
                k_u = min(fixed_k_per_dir + 2, len(up_idx))
                top_u = up_idx[np.argpartition(-rs[up_idx], k_u - 1)[:k_u]]
                top_u = top_u[np.argsort(-rs[top_u])]
                u = [vocab[j] for j in top_u if vocab[j] != tgt][:fixed_k_per_dir]
            else:
                u = []
            if len(dn_idx):
                k_d = min(fixed_k_per_dir + 2, len(dn_idx))
                top_d = dn_idx[np.argpartition(-rs[dn_idx], k_d - 1)[:k_d]]
                top_d = top_d[np.argsort(-rs[top_d])]
                d = [vocab[j] for j in top_d if vocab[j] != tgt][:fixed_k_per_dir]
            else:
                d = []
            preds.append((u, d))
            continue

        sel = np.where(rs >= tau)[0]
        if len(sel) > max_genes:
            sel = sel[np.argpartition(-rs[sel], max_genes - 1)[:max_genes]]
        if len(sel):
            sel = sel[np.argsort(-rs[sel])]
        u, d = [], []
        for j in sel:
            g = vocab[j]
            if g == tgt:
                continue
            if lf[j] > 0:
                u.append(g)
            elif lf[j] < 0:
                d.append(g)
        preds.append((u, d))
    return preds


def evaluate_predictions(
    preds: list[tuple[list[str], list[str]]],
    rows: list[dict[str, Any]],
    gene_freq: dict[str, float],
    n_ref_docs: int,
    *,
    is_gene: bool,
) -> tuple[dict[str, Any], dict[str, Any], list[dict[str, Any]]]:
    """Compute exact CellCodex adaptive + K=22 metrics."""
    recs: list[dict[str, Any]] = []
    recs_k22: list[dict[str, Any]] = []
    for r, (u, d) in zip(rows, preds):
        gu, gd = parse_gt_json(r["ground_truth_json"])
        tg = str(r.get("gene_target") or "").strip().upper() if is_gene else None
        m = score_single_prediction(u, d, gu, gd, gene_freq, target_gene=tg, n_ref_docs=n_ref_docs)
        top22 = _interleave_top_k(u, d, k=22)
        m22 = score_single_prediction(
            [g for g, dr in top22 if dr == "up"],
            [g for g, dr in top22 if dr == "down"],
            gu,
            gd,
            gene_freq,
            target_gene=tg,
            n_ref_docs=n_ref_docs,
        )
        rec = {
            "sample_key": sample_key(r),
            "cell_line": r["cell_line"],
            "gene_target": r.get("gene_target") or r.get("drug_name", ""),
            "generalization_quadrant": r.get("generalization_quadrant", "all"),
            "size_bucket": r.get("size_bucket", ""),
            "api_ok": True,
            "parse_ok": True,
            "pred_up": u,
            "pred_down": d,
            "metrics": m,
        }
        recs.append(rec)
        recs_k22.append({"parse_ok": True, "generalization_quadrant": rec["generalization_quadrant"], "metrics": m22})
    return aggregate_metrics(recs), aggregate_metrics(recs_k22), recs


def calibrate_threshold_on_val(
    p_de_val: np.ndarray | None,
    lfc_val: np.ndarray,
    val_sign_true: np.ndarray,  # (N_val, G) int8 in {-1, 0, +1}
    is_gene: bool,
    val_tgt_col: np.ndarray | None = None,
) -> tuple[str, float, float]:
    """Vectorized exact Val Dir-F1 threshold sweep (STRICTLY on validation split, 0 test touch!).

    Tests score definitions:
      - If p_de_val is available: 'p_de', 'p_de_x_lfc', 'abs_lfc'
      - Otherwise: 'abs_lfc'
    Returns `(best_mode, best_tau, best_val_f1_x100)`.
    """
    candidates: list[tuple[str, np.ndarray]] = [("abs_lfc", np.abs(lfc_val))]
    if p_de_val is not None:
        candidates.insert(0, ("p_de", p_de_val))
        candidates.insert(1, ("p_de_x_lfc", p_de_val * (0.25 + np.clip(np.abs(lfc_val), 0.0, 4.0))))

    # Mask out target gene itself on genetic track
    valid_mask = np.ones_like(val_sign_true, dtype=bool)
    if is_gene and val_tgt_col is not None:
        for i, col in enumerate(val_tgt_col):
            if 0 <= col < val_sign_true.shape[1]:
                valid_mask[i, col] = False

    gt_up = (val_sign_true == 1) & valid_mask
    gt_dn = (val_sign_true == -1) & valid_mask
    n_gt = (gt_up.sum(axis=1) + gt_dn.sum(axis=1)).astype(np.float64)
    pred_up_dir = (lfc_val > 0) & valid_mask
    pred_dn_dir = (lfc_val < 0) & valid_mask
    hit_dir = (pred_up_dir & gt_up) | (pred_dn_dir & gt_dn)

    best_mode, best_tau, best_f1 = "abs_lfc", 0.5, -1.0
    for mode, sc in candidates:
        flat = sc[valid_mask]
        pos_flat = flat[flat > 1e-6]
        if len(pos_flat) == 0:
            continue
        # Sweep quantiles covering avg lengths ~10 to ~1200 genes/sample
        qs = np.unique(np.concatenate([
            np.linspace(0.85, 0.999, 25),
            np.array([0.70, 0.75, 0.80, 0.995, 0.997, 0.9985]),
        ]))
        taus = np.unique(np.quantile(pos_flat, qs))
        if mode == "p_de":
            taus = np.unique(np.concatenate([taus, np.array([0.25, 0.35, 0.45, 0.55, 0.65, 0.72, 0.78, 0.84, 0.88, 0.92, 0.95])]))
        for tau in taus:
            sel = (sc >= tau) & valid_mask & (lfc_val != 0)
            n_pred = sel.sum(axis=1).astype(np.float64)
            # Enforce generous cap matching inference (1200 genes)
            if n_pred.mean() > 1400:
                continue
            tp = (sel & hit_dir).sum(axis=1).astype(np.float64)
            denom = n_pred + n_gt
            f1 = np.where(denom > 0, 2.0 * tp / np.maximum(denom, 1.0), 0.0).mean() * 100.0
            if f1 > best_f1:
                best_f1 = float(f1)
                best_mode = mode
                best_tau = float(tau)
    return best_mode, best_tau, best_f1


def compute_rank_scores(mode: str, p_de: np.ndarray | None, lfc: np.ndarray) -> np.ndarray:
    if mode == "p_de" and p_de is not None:
        return p_de
    if mode == "p_de_x_lfc" and p_de is not None:
        return p_de * (0.25 + np.clip(np.abs(lfc), 0.0, 4.0))
    return np.abs(lfc)


# ---------------------------------------------------------------------------
# Fast Centered Dual Ridge (GPU PyTorch!)
# ---------------------------------------------------------------------------

def gpu_centered_dual_ridge(
    X_tr: np.ndarray,
    Y_tr: np.ndarray,
    X_ev: np.ndarray,
    alpha: float,
    device: torch.device,
) -> np.ndarray:
    Xtr = torch.from_numpy(X_tr).to(device=device, dtype=torch.float64)
    Xev = torch.from_numpy(X_ev).to(device=device, dtype=torch.float64)
    Ytr = torch.from_numpy(Y_tr).to(device=device, dtype=torch.float64)

    y_mean = Ytr.mean(dim=0, keepdim=True)
    Yc = Ytr - y_mean
    K_tr = Xtr @ Xtr.T
    k_row = K_tr.mean(dim=1, keepdim=True)
    k_col = K_tr.mean(dim=0, keepdim=True)
    k_all = K_tr.mean()
    Kc_tr = K_tr - k_row - k_col + k_all
    Kc_tr.diagonal().add_(float(alpha))
    coef = torch.linalg.solve(Kc_tr, Yc)

    K_ev = Xev @ Xtr.T
    Kc_ev = K_ev - K_ev.mean(dim=1, keepdim=True) - k_col + k_all
    pred = Kc_ev @ coef + y_mean
    return pred.to(torch.float32).cpu().numpy()


# ---------------------------------------------------------------------------
# Leak-Free Per-Gene Evidence Builder for PIE-PerceiverIO
# ---------------------------------------------------------------------------

class LeakFreeEvidenceBank:
    """Computes exact PIE 4-feature evidence blocks `[mean, std, have, log1p(cnt)]` with strict LOO on train."""

    def __init__(
        self,
        tr_pert_ids: list[str],
        tr_cl_ids: list[int],
        tr_de: np.ndarray,   # (N_tr, G) float32 in {0, 1}
        tr_lfc: np.ndarray,  # (N_tr, G) float32
    ) -> None:
        self.G = tr_de.shape[1]
        self.p_cnt: dict[str, int] = {}
        self.p_de1: dict[str, np.ndarray] = {}
        self.p_de2: dict[str, np.ndarray] = {}
        self.p_lf1: dict[str, np.ndarray] = {}
        self.p_lf2: dict[str, np.ndarray] = {}

        self.c_cnt: dict[int, int] = {}
        self.c_de1: dict[int, np.ndarray] = {}
        self.c_de2: dict[int, np.ndarray] = {}
        self.c_lf1: dict[int, np.ndarray] = {}
        self.c_lf2: dict[int, np.ndarray] = {}

        for i, (pid, cid) in enumerate(zip(tr_pert_ids, tr_cl_ids)):
            de = tr_de[i]
            lf = tr_lfc[i]
            self.p_cnt[pid] = self.p_cnt.get(pid, 0) + 1
            if pid not in self.p_de1:
                self.p_de1[pid] = de.copy()
                self.p_de2[pid] = (de * de).copy()
                self.p_lf1[pid] = lf.copy()
                self.p_lf2[pid] = (lf * lf).copy()
            else:
                self.p_de1[pid] += de
                self.p_de2[pid] += de * de
                self.p_lf1[pid] += lf
                self.p_lf2[pid] += lf * lf

            self.c_cnt[cid] = self.c_cnt.get(cid, 0) + 1
            if cid not in self.c_de1:
                self.c_de1[cid] = de.copy()
                self.c_de2[cid] = (de * de).copy()
                self.c_lf1[cid] = lf.copy()
                self.c_lf2[cid] = (lf * lf).copy()
            else:
                self.c_de1[cid] += de
                self.c_de2[cid] += de * de
                self.c_lf1[cid] += lf
                self.c_lf2[cid] += lf * lf

    def _pack(self, s1: np.ndarray, s2: np.ndarray, cnt: int) -> np.ndarray:
        out = np.zeros((self.G, 4), dtype=np.float32)
        if cnt <= 0:
            return out
        mean = s1 / float(cnt)
        var = np.clip(s2 / float(cnt) - mean * mean, 0.0, None)
        out[:, 0] = mean
        out[:, 1] = np.sqrt(var)
        out[:, 2] = 1.0
        out[:, 3] = math.log1p(float(cnt))
        return out

    def build_train_loo(
        self,
        tr_pert_ids: list[str],
        tr_cl_ids: list[int],
        tr_de: np.ndarray,
        tr_lfc: np.ndarray,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Leave-one-out evidence for training rows (ZERO self-leakage!)."""
        N = len(tr_pert_ids)
        d_de = np.zeros((N, self.G, 4), dtype=np.float16)
        d_lf = np.zeros((N, self.G, 4), dtype=np.float16)
        c_de = np.zeros((N, self.G, 4), dtype=np.float16)
        c_lf = np.zeros((N, self.G, 4), dtype=np.float16)
        for i, (pid, cid) in enumerate(zip(tr_pert_ids, tr_cl_ids)):
            de, lf = tr_de[i], tr_lfc[i]
            pc = self.p_cnt.get(pid, 0) - 1
            if pc > 0:
                d_de[i] = self._pack(self.p_de1[pid] - de, self.p_de2[pid] - de * de, pc).astype(np.float16)
                d_lf[i] = self._pack(self.p_lf1[pid] - lf, self.p_lf2[pid] - lf * lf, pc).astype(np.float16)
            cc = self.c_cnt.get(cid, 0) - 1
            if cc > 0:
                c_de[i] = self._pack(self.c_de1[cid] - de, self.c_de2[cid] - de * de, cc).astype(np.float16)
                c_lf[i] = self._pack(self.c_lf1[cid] - lf, self.c_lf2[cid] - lf * lf, cc).astype(np.float16)
        return d_de, d_lf, c_de, c_lf

    def build_eval(
        self,
        ev_pert_ids: list[str],
        ev_cl_ids: list[int],
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        """Evidence for val/test rows strictly from training pool (`have=0` for unseen pert or unseen CL!)."""
        N = len(ev_pert_ids)
        d_de = np.zeros((N, self.G, 4), dtype=np.float16)
        d_lf = np.zeros((N, self.G, 4), dtype=np.float16)
        c_de = np.zeros((N, self.G, 4), dtype=np.float16)
        c_lf = np.zeros((N, self.G, 4), dtype=np.float16)
        # Pre-pack unique pert/cl blocks for instant lookup
        p_cache_de = {p: self._pack(self.p_de1[p], self.p_de2[p], c).astype(np.float16) for p, c in self.p_cnt.items()}
        p_cache_lf = {p: self._pack(self.p_lf1[p], self.p_lf2[p], c).astype(np.float16) for p, c in self.p_cnt.items()}
        c_cache_de = {cl: self._pack(self.c_de1[cl], self.c_de2[cl], c).astype(np.float16) for cl, c in self.c_cnt.items()}
        c_cache_lf = {cl: self._pack(self.c_lf1[cl], self.c_lf2[cl], c).astype(np.float16) for cl, c in self.c_cnt.items()}
        for i, (pid, cid) in enumerate(zip(ev_pert_ids, ev_cl_ids)):
            if pid in p_cache_de:
                d_de[i] = p_cache_de[pid]
                d_lf[i] = p_cache_lf[pid]
            if cid in c_cache_de:
                c_de[i] = c_cache_de[cid]
                c_lf[i] = c_cache_lf[cid]
        return d_de, d_lf, c_de, c_lf


# ---------------------------------------------------------------------------
# Modality Runner
# ---------------------------------------------------------------------------

def run_modality(
    modality: str,
    regime: str,
    models_to_run: list[str],
    device: torch.device,
    seed: int = 42,
) -> dict[str, Any]:
    torch.manual_seed(seed)
    np.random.seed(seed)
    is_gene = modality == "gene"

    cache_path = CACHE_DIR / ("gene_tensors.pt" if is_gene else "drug_tensors.pt")
    D = torch.load(cache_path, map_location="cpu", weights_only=False)
    vocab: list[str] = D["vocab"]
    G = len(vocab)
    v2i = {g: i for i, g in enumerate(vocab)}
    cl2i: dict[str, int] = D["cl2i"]
    ctrl_mean: np.ndarray = D["ctrl_mean"].numpy()  # (n_cl, G)
    ctrl_log1p = np.log1p(np.clip(ctrl_mean, 0.0, None)).astype(np.float32)

    freq_file = ROOT / "data/metadata" / ("gene_deg_freq.json" if is_gene else "drug_deg_freq.json")
    gene_freq, n_ref_docs = load_gene_freq(freq_file)

    # Select training indices (full vs matched CellCodex Tier A!)
    n_full = len(D["train_cls"])
    if regime == "matched":
        mask_key = "train_is_tierA240" if is_gene else "train_is_tierA160"
        tr_idx = np.where(D[mask_key].numpy())[0]
    else:
        tr_idx = np.arange(n_full)

    tr_mean = D["train_target_mean"].numpy()[tr_idx]
    tr_lfc = D["train_lfc"].numpy()[tr_idx]
    tr_sign = D["train_de_sign"].numpy()[tr_idx]
    tr_de = (tr_sign != 0).astype(np.float32)
    tr_cl = D["train_cl_idx"].numpy()[tr_idx]
    tr_cls_str = [D["train_cls"][i] for i in tr_idx]

    val_rows = D["val_rows"]
    val_sign = D["val_de_sign"].numpy()
    val_lfc_true = D["val_lfc"].numpy()
    val_cl = D["val_cl_idx"].numpy()
    val_tgt_col = (
        np.array([v2i.get(r["gene_target"].strip().upper(), -1) for r in val_rows], dtype=np.int64)
        if is_gene
        else None
    )

    eval_suites: dict[str, list[dict[str, Any]]] = D["eval_suites"]

    # Build unified perturbation feature arrays & source dicts
    if is_gene:
        sym2i = D["sym2i"]
        tgt2i = D["tgt2i"]
        gene_bio = D["gene_bio_emb"].numpy()  # (N_syms, 512) = [esm256, go256]
        esm_raw = D["tgt_esm_raw"].numpy()    # (N_tgts, 2560)
        gene_esm_low = D["gene_esm_low"].numpy()
        gene_go_low = D["gene_go_low"].numpy()

        def _gene_feats(targets_list: list[str]) -> tuple[np.ndarray, dict[str, np.ndarray], np.ndarray]:
            t_pos = np.array([tgt2i[t] for t in targets_list], dtype=np.int64)
            s_pos = np.array([sym2i[t] for t in targets_list], dtype=np.int64)
            f_esm_raw = esm_raw[t_pos]         # (N, 2560)
            f_esm_low = gene_esm_low[s_pos]    # (N, 256)
            f_go_low = gene_go_low[s_pos]      # (N, 256)
            f_comb = np.concatenate([f_esm_low, f_go_low], axis=1).astype(np.float32)  # (N, 512)
            return f_comb, {"esm2": f_esm_raw, "go": f_go_low}, t_pos

        tr_perts = [D["train_targets"][i] for i in tr_idx]
        val_perts = [r["gene_target"].strip().upper() for r in val_rows]
        tr_pfeat, tr_src, tr_tpos = _gene_feats(tr_perts)
        val_pfeat, val_src, val_tpos = _gene_feats(val_perts)
        ev_meta: dict[str, dict[str, Any]] = {}
        for sname, srows in eval_suites.items():
            ep = [r["gene_target"].strip().upper() for r in srows]
            ef, esrc, etpos = _gene_feats(ep)
            ecl = np.array([cl2i[r["cell_line"]] for r in srows], dtype=np.int64)
            ev_meta[sname] = {"perts": ep, "pfeat": ef, "src": esrc, "tpos": etpos, "cl": ecl}
        # Node features for ALL targets (for TxPert-KG-GAT)
        all_t_syms = np.array([sym2i[t] for t in D["all_targets"]], dtype=np.int64)
        all_node_feats = np.concatenate([gene_esm_low[all_t_syms], gene_go_low[all_t_syms]], axis=1).astype(np.float32)
        gene_query_emb = gene_bio[:G]  # first G symbols are exactly vocab!
    else:
        tr_perts = [D["train_drugs"][i] for i in tr_idx]
        val_perts = [str(r["drug_name"]).strip() for r in val_rows]
        tr_pfeat = D["train_pert_emb"].numpy()[tr_idx]
        val_pfeat = D["val_pert_emb"].numpy()
        d2i = D["d2i"]
        fp_raw = D["drug_fp_raw"].numpy()

        def _drug_src(perts_list: list[str], pfeat_arr: np.ndarray) -> dict[str, np.ndarray]:
            di = np.array([d2i[p] for p in perts_list], dtype=np.int64)
            return {"morgan_raw": fp_raw[di], "drug_meta": pfeat_arr}

        tr_src = _drug_src(tr_perts, tr_pfeat)
        val_src = _drug_src(val_perts, val_pfeat)
        ev_meta = {}
        for sname, srows in eval_suites.items():
            ep = [str(r["drug_name"]).strip() for r in srows]
            ef = D["eval_pert_emb"][sname].numpy()
            ecl = np.array([cl2i[r["cell_line"]] for r in srows], dtype=np.int64)
            ev_meta[sname] = {"perts": ep, "pfeat": ef, "src": _drug_src(ep, ef), "cl": ecl}
        gene_query_emb = D["gene_bio_emb"].numpy()  # (G, 512)

    # Cell-line basal expression normalized feature (for Ridge + PIE context source token)
    cl_norm = ctrl_log1p / np.maximum(np.linalg.norm(ctrl_log1p, axis=1, keepdims=True), 1e-8)
    tr_src["ctrl_ctx"] = cl_norm[tr_cl]
    val_src["ctrl_ctx"] = cl_norm[val_cl]
    for sname in eval_suites:
        ev_meta[sname]["src"]["ctrl_ctx"] = cl_norm[ev_meta[sname]["cl"]]

    print(
        f"\n================ SOTA BENCHMARKS [{modality.upper()} | {regime.upper()}] "
        f"N_tr={len(tr_idx)} N_val={len(val_rows)} G={G} ================",
        flush=True,
    )

    out_base = RESULTS_DIR / modality / regime
    out_base.mkdir(parents=True, exist_ok=True)
    summ_file = out_base / "summary.json"
    out_summary: dict[str, Any] = json.loads(summ_file.read_text(encoding="utf-8")) if summ_file.exists() else {}

    def _finish_model(
        mname: str,
        p_de_val: np.ndarray | None,
        lfc_val: np.ndarray,
        eval_preds_raw: dict[str, tuple[np.ndarray | None, np.ndarray]],
        train_sec: float,
    ) -> None:
        mode, tau, val_f1 = calibrate_threshold_on_val(p_de_val, lfc_val, val_sign, is_gene, val_tgt_col)
        print(f"  [{mname}] train={train_sec:.1f}s | val-calibrated mode={mode} tau={tau:.4f} -> val_DirF1={val_f1:.2f}", flush=True)
        msumm: dict[str, Any] = {"train_sec": round(train_sec, 1), "cal_mode": mode, "cal_tau": tau, "val_dir_f1": round(val_f1, 2), "suites": {}}
        for sname, srows in eval_suites.items():
            p_ev, l_ev = eval_preds_raw[sname]
            rk = compute_rank_scores(mode, p_ev, l_ev)
            deg_lists = scores_to_deg_lists(rk, l_ev, vocab, srows, tau=tau, is_gene=is_gene)
            agg, agg22, recs = evaluate_predictions(deg_lists, srows, gene_freq, n_ref_docs, is_gene=is_gene)
            # Also compute pure fixed K=22 (11 up + 11 down) regardless of threshold tau (so low-tau or high-tau never handicaps K=22!)
            deg_k22 = scores_to_deg_lists(rk, l_ev, vocab, srows, tau=0.0, is_gene=is_gene, fixed_k_per_dir=11)
            agg_k22_pure, _, _ = evaluate_predictions(deg_k22, srows, gene_freq, n_ref_docs, is_gene=is_gene)

            # Save JSONL predictions
            mdir = out_base / mname
            mdir.mkdir(parents=True, exist_ok=True)
            with (mdir / f"{sname}_preds.jsonl").open("w", encoding="utf-8") as f:
                for rec in recs:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")

            ov = agg["overall"]
            ov22 = agg_k22_pure["overall"]
            msumm["suites"][sname] = {
                "overall": ov,
                "k22_overall": ov22,
                "by_quadrant": agg["by_quadrant"],
            }
            print(
                f"    -> {sname:18s} | Dir-F1={ov['dir_f1_x100']:5.2f} IDF={ov['dir_idf_f1_x100']:5.2f} "
                f"Spec={ov['spec_f1_x100']:4.2f} P@20={ov['p_at_20_x100']:5.2f} "
                f"DirAcc={ov['dir_acc_x100']:5.1f}% AvgLen={ov['n_pred']:5.1f} | "
                f"K22 F1={ov22['dir_f1_x100']:4.2f} IDF={ov22['dir_idf_f1_x100']:4.2f}",
                flush=True,
            )
        out_summary[mname] = msumm
        (out_base / "summary.json").write_text(json.dumps(out_summary, indent=2, ensure_ascii=False), encoding="utf-8")
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    # =========================================================================
    # 1. Systema-PerturbedMean (Nature Biotech 2025 null floor)
    # =========================================================================
    if "systema_mean" in models_to_run:
        t0 = time.time()
        mean_sign = tr_sign.astype(np.float32).mean(axis=0, keepdims=True)
        mean_de = tr_de.mean(axis=0, keepdims=True)
        ev_raw = {
            s: (np.repeat(mean_de, len(srows), axis=0), np.repeat(mean_sign, len(srows), axis=0))
            for s, srows in eval_suites.items()
        }
        _finish_model(
            "Systema-PerturbedMean",
            np.repeat(mean_de, len(val_rows), axis=0),
            np.repeat(mean_sign, len(val_rows), axis=0),
            ev_raw,
            time.time() - t0,
        )

    # =========================================================================
    # 2. Prompt-Ridge (One-hot [pert, cell_line] Ridge with intercept)
    # =========================================================================
    if "prompt_ridge" in models_to_run:
        t0 = time.time()
        p_vocab = sorted(set(tr_perts))
        p2j = {p: j for j, p in enumerate(p_vocab)}
        n_cl = len(cl2i)
        dim_oh = len(p_vocab) + n_cl

        def _oh(perts_l: list[str], cls_a: np.ndarray) -> np.ndarray:
            X = np.zeros((len(perts_l), dim_oh), dtype=np.float32)
            for i, (p, c) in enumerate(zip(perts_l, cls_a)):
                j = p2j.get(p)
                if j is not None:
                    X[i, j] = 1.0
                X[i, len(p_vocab) + int(c)] = 1.0
            return X

        X_tr_oh = _oh(tr_perts, tr_cl)
        X_val_oh = _oh(val_perts, val_cl)
        Y_sign_f = tr_sign.astype(np.float32)
        best_a, best_vf1, best_vp = 10.0, -1.0, None
        for alpha in (2.0, 10.0, 50.0):
            vp = gpu_centered_dual_ridge(X_tr_oh, Y_sign_f, X_val_oh, alpha, device)
            _, _, vf1 = calibrate_threshold_on_val(None, vp, val_sign, is_gene, val_tgt_col)
            if vf1 > best_vf1:
                best_vf1, best_a, best_vp = vf1, alpha, vp
        ev_raw = {}
        for s, srows in eval_suites.items():
            X_ev_oh = _oh(ev_meta[s]["perts"], ev_meta[s]["cl"])
            ep = gpu_centered_dual_ridge(X_tr_oh, Y_sign_f, X_ev_oh, best_a, device)
            ev_raw[s] = (None, ep)
        _finish_model("Prompt-Ridge", None, best_vp, ev_raw, time.time() - t0)

    # =========================================================================
    # 3. Linear-BioEmb-Ridge (Nature Methods 2025 + ESM2/GO or MorganFP+dose)
    # =========================================================================
    if "linear_bio_ridge" in models_to_run:
        t0 = time.time()
        # Concatenate normalized pert bio embedding + raw ESM2/Morgan + cell-line basal expr + one-hot pert ID
        p_vocab = sorted(set(tr_perts))
        p2j = {p: j for j, p in enumerate(p_vocab)}

        def _bio_ridge_mat(perts_l: list[str], pfeat_a: np.ndarray, src_d: dict[str, np.ndarray], cls_a: np.ndarray) -> np.ndarray:
            oh = np.zeros((len(perts_l), len(p_vocab)), dtype=np.float32)
            for i, p in enumerate(perts_l):
                j = p2j.get(p)
                if j is not None:
                    oh[i, j] = 0.7
            raw_key = "esm2" if is_gene else "morgan_raw"
            return np.concatenate([pfeat_a, src_d[raw_key], cl_norm[cls_a], oh], axis=1).astype(np.float32)

        X_tr_b = _bio_ridge_mat(tr_perts, tr_pfeat, tr_src, tr_cl)
        X_val_b = _bio_ridge_mat(val_perts, val_pfeat, val_src, val_cl)
        # Jointly predict signed DEG indicator AND DE probability
        Y_sign_f = tr_sign.astype(np.float32)
        best_a, best_vf1, best_vl, best_vp = 20.0, -1.0, None, None
        for alpha in (5.0, 20.0, 80.0, 250.0):
            vl = gpu_centered_dual_ridge(X_tr_b, Y_sign_f, X_val_b, alpha, device)
            vp = np.clip(gpu_centered_dual_ridge(X_tr_b, tr_de, X_val_b, alpha, device), 0.0, 1.0)
            _, _, vf1 = calibrate_threshold_on_val(vp, vl, val_sign, is_gene, val_tgt_col)
            if vf1 > best_vf1:
                best_vf1, best_a, best_vl, best_vp = vf1, alpha, vl, vp
        ev_raw = {}
        for s in eval_suites:
            X_ev_b = _bio_ridge_mat(ev_meta[s]["perts"], ev_meta[s]["pfeat"], ev_meta[s]["src"], ev_meta[s]["cl"])
            el = gpu_centered_dual_ridge(X_tr_b, Y_sign_f, X_ev_b, best_a, device)
            ep = np.clip(gpu_centered_dual_ridge(X_tr_b, tr_de, X_ev_b, best_a, device), 0.0, 1.0)
            ev_raw[s] = (ep, el)
        _finish_model("Linear-BioEmb-Ridge", best_vp, best_vl, ev_raw, time.time() - t0)

    # =========================================================================
    # 4. scVI-BioEmb-Latent (GPU NB-VAE + Continuous BioEmb Latent Shift)
    # =========================================================================
    if "scvi_bio" in models_to_run:
        t0 = time.time()
        COUNT_SCALE = 10.0
        uniq_tr_cl = sorted(set(tr_cl.tolist()))
        X_fit = np.vstack([tr_mean, ctrl_mean[uniq_tr_cl]])
        X_fit_cnt = torch.from_numpy(np.rint(np.clip(X_fit * COUNT_SCALE, 0.0, None)).astype(np.float32)).to(device)

        vae = NBVAELatentShift(G, n_latent=64, n_hidden=512, dropout=0.1).to(device)
        opt = torch.optim.AdamW(vae.parameters(), lr=2e-3, weight_decay=1e-4)
        epochs_vae = 180 if regime == "full" else 260
        bs = 128
        vae.train()
        for ep in range(epochs_vae):
            perm = torch.randperm(X_fit_cnt.shape[0], device=device)
            kl_w = min(0.5, 0.5 * (ep + 1) / 40.0)
            for st in range(0, X_fit_cnt.shape[0], bs):
                xb = X_fit_cnt[perm[st : st + bs]]
                opt.zero_grad(set_to_none=True)
                with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    loss = vae.forward_loss(xb, kl_weight=kl_w)
                loss.backward()
                torch.nn.utils.clip_grad_norm_(vae.parameters(), 5.0)
                opt.step()

        vae.eval()
        with torch.no_grad():
            Z_tr_pert = vae.encode(torch.log1p(X_fit_cnt[: len(tr_idx)]))[0].cpu().numpy()
            X_ctrl_cnt = torch.from_numpy(np.rint(np.clip(ctrl_mean * COUNT_SCALE, 0.0, None)).astype(np.float32)).to(device)
            Z_ctrl = vae.encode(torch.log1p(X_ctrl_cnt))[0].cpu().numpy()
            lib_ctrl = X_ctrl_cnt.sum(dim=-1).clamp(min=1.0)
            mu_ctrl_dec = (vae.decode_rate(torch.from_numpy(Z_ctrl).to(device), lib_ctrl) / COUNT_SCALE).cpu().numpy()

        dZ_tr = Z_tr_pert - Z_ctrl[tr_cl]
        raw_key = "esm2" if is_gene else "morgan_raw"
        X_tr_z = np.concatenate([tr_pfeat, tr_src[raw_key], cl_norm[tr_cl]], axis=1).astype(np.float32)
        X_val_z = np.concatenate([val_pfeat, val_src[raw_key], cl_norm[val_cl]], axis=1).astype(np.float32)

        def _decode_dz(dz_hat: np.ndarray, cl_arr: np.ndarray) -> np.ndarray:
            z_p = torch.from_numpy(Z_ctrl[cl_arr] + dz_hat).to(device, dtype=torch.float32)
            lib_p = lib_ctrl[torch.from_numpy(cl_arr).to(device)]
            with torch.no_grad():
                mu_p = (vae.decode_rate(z_p, lib_p) / COUNT_SCALE).cpu().numpy()
            mu_c = mu_ctrl_dec[cl_arr]
            return np.log2((mu_p + 0.1) / (mu_c + 0.1)).astype(np.float32)

        best_a, best_vf1, best_vl = 20.0, -1.0, None
        for alpha in (5.0, 20.0, 80.0):
            dz_v = gpu_centered_dual_ridge(X_tr_z, dZ_tr, X_val_z, alpha, device)
            vl = _decode_dz(dz_v, val_cl)
            _, _, vf1 = calibrate_threshold_on_val(None, vl, val_sign, is_gene, val_tgt_col)
            if vf1 > best_vf1:
                best_vf1, best_a, best_vl = vf1, alpha, vl

        ev_raw = {}
        for s in eval_suites:
            X_ev_z = np.concatenate([ev_meta[s]["pfeat"], ev_meta[s]["src"][raw_key], cl_norm[ev_meta[s]["cl"]]], axis=1).astype(np.float32)
            dz_e = gpu_centered_dual_ridge(X_tr_z, dZ_tr, X_ev_z, best_a, device)
            ev_raw[s] = (None, _decode_dz(dz_e, ev_meta[s]["cl"]))
        del vae
        _finish_model("scVI-BioEmb-Latent", None, best_vl, ev_raw, time.time() - t0)

    # =========================================================================
    # 5. TxPert-KG-GAT (Cross-CL GO+ESM2 Graph Attention — Gene Track!)
    # =========================================================================
    if is_gene and "txpert_gat" in models_to_run:
        t0 = time.time()
        all_nf_t = torch.from_numpy(all_node_feats).to(device)
        knn_idx_t = D["tgt_knn_idx"].to(device)
        knn_wt_t = D["tgt_knn_wt"].to(device)
        ctrl_l_t = torch.from_numpy(ctrl_log1p).to(device)

        tr_tpos_t = torch.from_numpy(tr_tpos).to(device)
        tr_cl_t = torch.from_numpy(tr_cl).to(device)
        tr_de_t = torch.from_numpy(tr_de > 0.5).to(device)
        tr_lfc_t = torch.from_numpy(tr_lfc).to(device)

        val_tpos_t = torch.from_numpy(val_tpos).to(device)
        val_cl_t = torch.from_numpy(val_cl).to(device)

        model = TxPertKGGAT(G, all_nf_t.shape[1], hidden_dim=512, n_gat_layers=2, n_heads=4, dropout=0.25).to(device)
        opt = torch.optim.AdamW(model.parameters(), lr=8e-4, weight_decay=2e-2)
        epochs = 120 if regime == "full" else 180
        sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
        bs = 64

        best_val_f1 = -1.0
        best_state = None
        for ep in range(1, epochs + 1):
            model.train()
            perm = torch.randperm(len(tr_idx), device=device)
            for st in range(0, len(tr_idx), bs):
                idx = perm[st : st + bs]
                opt.zero_grad(set_to_none=True)
                with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    de_log, lfc_p = model(all_nf_t, knn_idx_t, knn_wt_t, tr_tpos_t[idx], ctrl_l_t[tr_cl_t[idx]])
                    l_de = pie_de_loss(de_log, tr_de_t[idx], cap=10.0)
                    l_lfc, l_dir = pie_lfc_and_dir_loss(lfc_p, tr_lfc_t[idx], tr_de_t[idx])
                    loss = l_de + l_lfc + l_dir
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 2.0)
                opt.step()
            sched.step()
            if ep % 15 == 0 or ep == epochs:
                model.eval()
                with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    vd, vl = model(all_nf_t, knn_idx_t, knn_wt_t, val_tpos_t, ctrl_l_t[val_cl_t])
                    vp = vd.float().softmax(dim=-1)[..., 1].cpu().numpy()
                    vl_np = vl.float().cpu().numpy()
                _, _, vf1 = calibrate_threshold_on_val(vp, vl_np, val_sign, is_gene, val_tgt_col)
                if vf1 > best_val_f1:
                    best_val_f1 = vf1
                    best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

        model.load_state_dict(best_state)
        model.eval()
        with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
            vd, vl = model(all_nf_t, knn_idx_t, knn_wt_t, val_tpos_t, ctrl_l_t[val_cl_t])
            val_p_np = vd.float().softmax(dim=-1)[..., 1].cpu().numpy()
            val_l_np = vl.float().cpu().numpy()
            ev_raw = {}
            for s in eval_suites:
                et = torch.from_numpy(ev_meta[s]["tpos"]).to(device)
                ec = torch.from_numpy(ev_meta[s]["cl"]).to(device)
                ed, el = model(all_nf_t, knn_idx_t, knn_wt_t, et, ctrl_l_t[ec])
                ev_raw[s] = (ed.float().softmax(dim=-1)[..., 1].cpu().numpy(), el.float().cpu().numpy())
        del model
        _finish_model("TxPert-KG-GAT", val_p_np, val_l_np, ev_raw, time.time() - t0)

    # =========================================================================
    # 6. VCC-Residual-MLP (Arc VCC 2025 #2 + PerturBench DecoderOnly)
    # =========================================================================
    if "vcc_mlp" in models_to_run:
        t0 = time.time()
        raw_key = "esm2" if is_gene else "morgan_raw"
        tr_x = torch.from_numpy(np.concatenate([tr_pfeat, tr_src[raw_key]], axis=1).astype(np.float32)).to(device)
        val_x = torch.from_numpy(np.concatenate([val_pfeat, val_src[raw_key]], axis=1).astype(np.float32)).to(device)
        ctrl_l_t = torch.from_numpy(ctrl_log1p).to(device)
        tr_cl_t = torch.from_numpy(tr_cl).to(device)
        val_cl_t = torch.from_numpy(val_cl).to(device)
        tr_de_t = torch.from_numpy(tr_de > 0.5).to(device)
        tr_lfc_t = torch.from_numpy(tr_lfc).to(device)

        model = VCCResidualMLP(G, tr_x.shape[1], hidden_dim=768, n_blocks=4, dropout=0.25).to(device)
        opt = torch.optim.AdamW(model.parameters(), lr=8e-4, weight_decay=2e-2)
        epochs = 120 if regime == "full" else 180
        sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
        bs = 64

        best_val_f1, best_state = -1.0, None
        for ep in range(1, epochs + 1):
            model.train()
            perm = torch.randperm(len(tr_idx), device=device)
            for st in range(0, len(tr_idx), bs):
                idx = perm[st : st + bs]
                opt.zero_grad(set_to_none=True)
                with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    de_log, lfc_p = model(ctrl_l_t[tr_cl_t[idx]], tr_x[idx])
                    loss = pie_de_loss(de_log, tr_de_t[idx], cap=10.0) + sum(pie_lfc_and_dir_loss(lfc_p, tr_lfc_t[idx], tr_de_t[idx]))
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 2.0)
                opt.step()
            sched.step()
            if ep % 15 == 0 or ep == epochs:
                model.eval()
                with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    vd, vl = model(ctrl_l_t[val_cl_t], val_x)
                    vp = vd.float().softmax(dim=-1)[..., 1].cpu().numpy()
                    vl_np = vl.float().cpu().numpy()
                _, _, vf1 = calibrate_threshold_on_val(vp, vl_np, val_sign, is_gene, val_tgt_col)
                if vf1 > best_val_f1:
                    best_val_f1 = vf1
                    best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

        model.load_state_dict(best_state)
        model.eval()
        with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
            vd, vl = model(ctrl_l_t[val_cl_t], val_x)
            val_p_np = vd.float().softmax(dim=-1)[..., 1].cpu().numpy()
            val_l_np = vl.float().cpu().numpy()
            ev_raw = {}
            for s in eval_suites:
                ex = torch.from_numpy(np.concatenate([ev_meta[s]["pfeat"], ev_meta[s]["src"][raw_key]], axis=1).astype(np.float32)).to(device)
                ec = torch.from_numpy(ev_meta[s]["cl"]).to(device)
                ed, el = model(ctrl_l_t[ec], ex)
                ev_raw[s] = (ed.float().softmax(dim=-1)[..., 1].cpu().numpy(), el.float().cpu().numpy())
        del model
        _finish_model("VCC-Residual-MLP", val_p_np, val_l_np, ev_raw, time.time() - t0)

    # =========================================================================
    # 7 & 8. Accelerated Arc Institute STATE-ST (Canonical OT + Co-Trained DEHead)
    # =========================================================================
    if "state_st" in models_to_run:
        raw_key = "esm2" if is_gene else "morgan_raw"
        tr_x = torch.from_numpy(np.concatenate([tr_pfeat, tr_src[raw_key]], axis=1).astype(np.float32)).to(device)
        val_x = torch.from_numpy(np.concatenate([val_pfeat, val_src[raw_key]], axis=1).astype(np.float32)).to(device)
        ctrl_m_t = torch.from_numpy(ctrl_mean).to(device)
        tr_m_t = torch.from_numpy(tr_mean).to(device)
        tr_cl_t = torch.from_numpy(tr_cl).to(device)
        val_cl_t = torch.from_numpy(val_cl).to(device)
        tr_de_t = torch.from_numpy(tr_de > 0.5).to(device)
        tr_lfc_t = torch.from_numpy(tr_lfc).to(device)

        S_SET = 32  # Exact Replogle STATE cell_set_len=32!

        def _predict_state(m: FastStateTransition, cl_t: torch.Tensor, x_t: torch.Tensor, use_de: bool) -> tuple[np.ndarray | None, np.ndarray]:
            m.eval()
            p_list, l_list = [], []
            with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
                for st in range(0, len(cl_t), 32):
                    cb = ctrl_m_t[cl_t[st : st + 32]]
                    xb = x_t[st : st + 32]
                    # Deterministic basal set (exact control log1p repeated + small fixed dispersion eval)
                    c_sets = torch.log1p(cb.clamp(min=0.0)).unsqueeze(1).expand(-1, S_SET, -1)
                    pred_sets, de_log = m(c_sets, xb)
                    pred_log_mean = pred_sets.float().mean(dim=1)
                    # Convert log1p back to CP10k mean -> canonical log2FC vs control
                    pred_cp = torch.expm1(pred_log_mean.clamp(max=15.0)).clamp(min=0.0)
                    lfc_est = torch.log2((pred_cp + 0.1) / (cb.float().clamp(min=0.0) + 0.1))
                    l_list.append(lfc_est.cpu().numpy())
                    if use_de:
                        p_list.append(de_log.float().softmax(dim=-1)[..., 1].cpu().numpy())
            return (np.concatenate(p_list, axis=0) if use_de else None), np.concatenate(l_list, axis=0)

        for variant_name, use_de_head in [("STATE-ST-Canonical", False), ("STATE-ST-DEHead", True)]:
            t0 = time.time()
            model = FastStateTransition(G, tr_x.shape[1], hidden_dim=512, n_layers=8, n_heads=8, dropout=0.1).to(device)
            opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-2)
            epochs = 70 if regime == "full" else 130
            sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
            bs = 24

            best_val_f1, best_state = -1.0, None
            for ep in range(1, epochs + 1):
                model.train()
                perm = torch.randperm(len(tr_idx), device=device)
                for st in range(0, len(tr_idx), bs):
                    idx = perm[st : st + bs]
                    cb = ctrl_m_t[tr_cl_t[idx]]
                    tb = tr_m_t[idx]
                    c_sets = sample_pseudo_cell_sets(cb, n_cells=S_SET, dispersion=0.25)
                    t_sets = sample_pseudo_cell_sets(tb, n_cells=S_SET, dispersion=0.25)
                    opt.zero_grad(set_to_none=True)
                    with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                        pred_sets, de_log = model(c_sets, tr_x[idx])
                        loss_ot = vectorized_energy_distance(pred_sets, t_sets)
                        # Small direct pseudobulk mean-log1p anchor (stabilizes rare gene direction)
                        loss_mean = F.huber_loss(pred_sets.mean(dim=1), torch.log1p(tb.clamp(min=0.0)), delta=0.5)
                        loss = loss_ot + 2.0 * loss_mean
                        if use_de_head:
                            pred_cp = torch.expm1(pred_sets.float().mean(dim=1).clamp(max=15.0)).clamp(min=0.0)
                            lfc_est = torch.log2((pred_cp + 0.1) / (cb.float().clamp(min=0.0) + 0.1))
                            l_de = pie_de_loss(de_log, tr_de_t[idx], cap=10.0)
                            _, l_dir = pie_lfc_and_dir_loss(lfc_est, tr_lfc_t[idx], tr_de_t[idx])
                            loss = loss + 1.5 * l_de + 0.5 * l_dir
                    loss.backward()
                    torch.nn.utils.clip_grad_norm_(model.parameters(), 2.0)
                    opt.step()
                sched.step()
                if ep % 10 == 0 or ep == epochs:
                    vp, vl = _predict_state(model, val_cl_t, val_x, use_de=use_de_head)
                    _, _, vf1 = calibrate_threshold_on_val(vp, vl, val_sign, is_gene, val_tgt_col)
                    if vf1 > best_val_f1:
                        best_val_f1 = vf1
                        best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

            model.load_state_dict(best_state)
            vp, vl = _predict_state(model, val_cl_t, val_x, use_de=use_de_head)
            ev_raw = {}
            for s in eval_suites:
                ex = torch.from_numpy(np.concatenate([ev_meta[s]["pfeat"], ev_meta[s]["src"][raw_key]], axis=1).astype(np.float32)).to(device)
                ec = torch.from_numpy(ev_meta[s]["cl"]).to(device)
                ev_raw[s] = _predict_state(model, ec, ex, use_de=use_de_head)
            del model
            _finish_model(variant_name, vp, vl, ev_raw, time.time() - t0)

    # =========================================================================
    # 9. Arc Institute PIE-PerceiverIO (Oct 2026 Direct-DEG Perceiver IO SOTA!)
    # =========================================================================
    if "pie_perceiver" in models_to_run:
        t0 = time.time()
        ev_bank = LeakFreeEvidenceBank(tr_perts, tr_cl.tolist(), tr_de, tr_lfc)
        tr_dde, tr_dlf, tr_cde, tr_clf = ev_bank.build_train_loo(tr_perts, tr_cl.tolist(), tr_de, tr_lfc)
        val_dde, val_dlf, val_cde, val_clf = ev_bank.build_eval(val_perts, val_cl.tolist())

        src_dims = {k: int(v.shape[1]) for k, v in tr_src.items()}
        tr_src_t = {k: torch.from_numpy(v).to(device) for k, v in tr_src.items()}
        val_src_t = {k: torch.from_numpy(v).to(device) for k, v in val_src.items()}
        ctrl_m_t = torch.from_numpy(ctrl_mean).to(device)
        tr_cl_t = torch.from_numpy(tr_cl).to(device)
        val_cl_t = torch.from_numpy(val_cl).to(device)
        tr_de_t = torch.from_numpy(tr_de > 0.5).to(device)
        tr_lfc_t = torch.from_numpy(tr_lfc).to(device)

        model = FastPiePerceiverIO(
            source_dims=src_dims,
            gene_query_emb=torch.from_numpy(gene_query_emb),
            d_model=256,
            n_latents=64,
            n_encoder_layers=2,
            n_processor_layers=4,
            n_decoder_layers=2,
            num_heads=8,
            ff_mult=3,
            dropout=0.15,
            response_dropout=0.50,
            chunk_size=2048,
        ).to(device)
        opt = torch.optim.AdamW(model.parameters(), lr=6e-4, weight_decay=2e-2)
        epochs = 45 if regime == "full" else 90
        sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
        bs = 16
        G_SUB = 3072  # Unbiased uniform gene subsampling per step -> 3.5x faster with identical expected gradient!

        def _predict_pie(
            m: FastPiePerceiverIO,
            src_d_t: dict[str, torch.Tensor],
            cl_t: torch.Tensor,
            dde_np: np.ndarray,
            dlf_np: np.ndarray,
            cde_np: np.ndarray,
            clf_np: np.ndarray,
        ) -> tuple[np.ndarray, np.ndarray]:
            m.eval()
            ps, ls = [], []
            N_ev = len(cl_t)
            with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
                for st in range(0, N_ev, 16):
                    ed = min(st + 16, N_ev)
                    sb = {k: v[st:ed] for k, v in src_d_t.items()}
                    de_log, lf = m(
                        sb,
                        ctrl_m_t[cl_t[st:ed]],
                        torch.from_numpy(dde_np[st:ed]).to(device=device, dtype=torch.float32),
                        torch.from_numpy(dlf_np[st:ed]).to(device=device, dtype=torch.float32),
                        torch.from_numpy(cde_np[st:ed]).to(device=device, dtype=torch.float32),
                        torch.from_numpy(clf_np[st:ed]).to(device=device, dtype=torch.float32),
                        gene_indices=None,
                    )
                    ps.append(de_log.float().softmax(dim=-1)[..., 1].cpu().numpy())
                    ls.append(lf.float().cpu().numpy())
            return np.concatenate(ps, axis=0), np.concatenate(ls, axis=0)

        best_val_f1, best_state = -1.0, None
        for ep in range(1, epochs + 1):
            model.train()
            perm = np.random.permutation(len(tr_idx))
            for st in range(0, len(tr_idx), bs):
                idx_np = perm[st : st + bs]
                idx_t = torch.from_numpy(idx_np).to(device)
                g_sub = torch.randperm(G, device=device)[:G_SUB]
                sb = {k: v[idx_t] for k, v in tr_src_t.items()}
                dde_b = torch.from_numpy(tr_dde[idx_np]).to(device=device, dtype=torch.float32)
                dlf_b = torch.from_numpy(tr_dlf[idx_np]).to(device=device, dtype=torch.float32)
                cde_b = torch.from_numpy(tr_cde[idx_np]).to(device=device, dtype=torch.float32)
                clf_b = torch.from_numpy(tr_clf[idx_np]).to(device=device, dtype=torch.float32)
                opt.zero_grad(set_to_none=True)
                with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                    de_log, lf = model(sb, ctrl_m_t[tr_cl_t[idx_t]], dde_b, dlf_b, cde_b, clf_b, gene_indices=g_sub)
                    l_de = pie_de_loss(de_log, tr_de_t[idx_t][:, g_sub], cap=10.0)
                    l_lfc, l_dir = pie_lfc_and_dir_loss(lf, tr_lfc_t[idx_t][:, g_sub], tr_de_t[idx_t][:, g_sub])
                    loss = l_de + l_lfc + l_dir
                loss.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), 2.0)
                opt.step()
            sched.step()
            if ep % 9 == 0 or ep == epochs:
                vp, vl = _predict_pie(model, val_src_t, val_cl_t, val_dde, val_dlf, val_cde, val_clf)
                _, _, vf1 = calibrate_threshold_on_val(vp, vl, val_sign, is_gene, val_tgt_col)
                if vf1 > best_val_f1:
                    best_val_f1 = vf1
                    best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

        model.load_state_dict(best_state)
        vp, vl = _predict_pie(model, val_src_t, val_cl_t, val_dde, val_dlf, val_cde, val_clf)
        ev_raw = {}
        for s in eval_suites:
            esrc_t = {k: torch.from_numpy(v).to(device) for k, v in ev_meta[s]["src"].items()}
            ecl_t = torch.from_numpy(ev_meta[s]["cl"]).to(device)
            edde, edlf, ecde, eclf = ev_bank.build_eval(ev_meta[s]["perts"], ev_meta[s]["cl"].tolist())
            ev_raw[s] = _predict_pie(model, esrc_t, ecl_t, edde, edlf, ecde, eclf)
        del model
        _finish_model("PIE-PerceiverIO", vp, vl, ev_raw, time.time() - t0)

    return out_summary


def write_master_leaderboard() -> None:
    """Combine all SOTA baseline summaries + CellCodex into one master Markdown comparison."""
    lines = ["# SOTA Virtual Cell Baselines vs. CellCodex (Zero-Leakage Unified Benchmark)", ""]
    for modality in ("gene", "drug"):
        lines.append(f"## {modality.upper()} Track")
        lines.append("")
        for regime in ("full", "matched"):
            sp = RESULTS_DIR / modality / regime / "summary.json"
            if not sp.exists():
                continue
            summ = json.loads(sp.read_text(encoding="utf-8"))
            lines.append(f"### Training Budget: `{regime}`")
            lines.append("")
            lines.append("| Suite | Model | Dir-F1 | Dir-IDF-F1 | SpecF1 | P@20 | Dir-Acc | AvgLen | K=22 F1 | K=22 IDF | Train(s) |")
            lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
            suite_names = list(next(iter(summ.values()))["suites"].keys()) if summ else []
            for sname in suite_names:
                for mname, mdata in summ.items():
                    sd = mdata["suites"][sname]
                    ov = sd["overall"]
                    k22 = sd["k22_overall"]
                    lines.append(
                        f"| {sname} | {mname} | {ov['dir_f1_x100']:.2f} | {ov['dir_idf_f1_x100']:.2f} | "
                        f"{ov['spec_f1_x100']:.2f} | {ov['p_at_20_x100']:.2f} | {ov['dir_acc_x100']:.1f}% | "
                        f"{ov['n_pred']:.1f} | {k22['dir_f1_x100']:.2f} | {k22['dir_idf_f1_x100']:.2f} | "
                        f"{mdata['train_sec']:.1f} |"
                    )
            lines.append("")
    out_md = RESULTS_DIR / "sota_leaderboard.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nMaster leaderboard written to {out_md}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modalities", type=str, default="gene,drug")
    ap.add_argument("--regimes", type=str, default="full,matched")
    ap.add_argument(
        "--models",
        type=str,
        default="systema_mean,prompt_ridge,linear_bio_ridge,scvi_bio,txpert_gat,vcc_mlp,state_st,pie_perceiver",
    )
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[SOTA Runner] device={device} ({torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'cpu'})", flush=True)
    mods = [x.strip() for x in args.modalities.split(",") if x.strip()]
    regs = [x.strip() for x in args.regimes.split(",") if x.strip()]
    m_list = [x.strip() for x in args.models.split(",") if x.strip()]

    for mod in mods:
        for reg in regs:
            run_modality(mod, reg, m_list, device=device, seed=args.seed)
            write_master_leaderboard()

    print("\n=== ALL SOTA BASELINE BENCHMARKS FINISHED CLEANLY ===", flush=True)


if __name__ == "__main__":
    main()
