"""Add chemCPA (Compositional Perturbation Autoencoder for Small-Molecule Drugs + Dose) to Drug SOTA Suite.

Faithful to Lotfollahi et al. / Hetzel et al. (chemCPA):
  - Basal cell-state encoder E_basal(log1p(ctrl)) -> z_basal
  - Drug-structure encoder E_drug(MorganFP + TargetESM + MoA) modulated by nonlinear Hill/MLP dose scaler -> dz_drug
  - Compositional latent addition z_pert = z_basal + dz_drug
  - Shared gene decoder predicting perturbed log1p expression + calibrated DE logits
Evaluated on both `full` (1,744) and `matched` (160) drug regimes with exact zero-leakage protocol.
"""

from __future__ import annotations

import gc
import json
import os
from pathlib import Path
import sys
import time
from typing import Any

os.environ.setdefault("OMP_NUM_THREADS", "4")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from baselines.models import RMSNorm, pie_de_loss, pie_lfc_and_dir_loss
from baselines.run_benchmarks import (
    CACHE_DIR,
    RESULTS_DIR,
    calibrate_threshold_on_val,
    compute_rank_scores,
    evaluate_predictions,
    scores_to_deg_lists,
    write_master_leaderboard,
)
from cellcodex.data_utils import load_gene_freq


class ChemCPAModel(nn.Module):
    """Compositional Chemical Perturbation Autoencoder (chemCPA) with nonlinear dose-response scaler."""

    def __init__(self, n_genes: int, drug_dim: int, n_latent: int = 128, n_hidden: int = 512, dropout: float = 0.2) -> None:
        super().__init__()
        self.basal_enc = nn.Sequential(
            nn.Linear(n_genes, n_hidden),
            RMSNorm(n_hidden),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(n_hidden, n_latent),
            RMSNorm(n_latent),
        )
        self.drug_enc = nn.Sequential(
            nn.Linear(drug_dim, n_hidden),
            RMSNorm(n_hidden),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(n_hidden, n_latent),
        )
        # Nonlinear Hill-like dose-response scaler conditioned on (drug_emb, dose_feats)
        self.dose_scaler = nn.Sequential(
            nn.Linear(drug_dim + 3, 128),
            nn.SiLU(),
            nn.Linear(128, n_latent),
            nn.Sigmoid(),
        )
        self.decoder = nn.Sequential(
            nn.Linear(n_latent, n_hidden),
            RMSNorm(n_hidden),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(n_hidden, n_hidden),
            RMSNorm(n_hidden),
            nn.SiLU(),
        )
        self.expr_head = nn.Linear(n_hidden, n_genes)
        self.de_head = nn.Linear(n_hidden, n_genes * 2)

    def forward(
        self,
        ctrl_log1p: torch.Tensor,
        drug_struct: torch.Tensor,  # (B, drug_dim) without dose
        dose_feats: torch.Tensor,   # (B, 3)
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        z_basal = self.basal_enc(ctrl_log1p)
        z_drug = self.drug_enc(drug_struct) * self.dose_scaler(torch.cat([drug_struct, dose_feats], dim=-1))
        z_pert = z_basal + z_drug
        h_pert = self.decoder(z_pert)
        h_ctrl = self.decoder(z_basal)
        pred_log1p = F.relu(ctrl_log1p + self.expr_head(h_pert) - self.expr_head(h_ctrl))
        lfc_pred = (pred_log1p - ctrl_log1p) / 0.693147
        de_logits = self.de_head(h_pert - h_ctrl).view(ctrl_log1p.shape[0], -1, 2)
        return pred_log1p, de_logits, lfc_pred


def run_chemcpa_for_regime(regime: str, device: torch.device, seed: int = 42) -> None:
    torch.manual_seed(seed)
    np.random.seed(seed)

    D = torch.load(CACHE_DIR / "drug_tensors.pt", map_location="cpu", weights_only=False)
    vocab: list[str] = D["vocab"]
    G = len(vocab)
    cl2i = D["cl2i"]
    ctrl_mean = D["ctrl_mean"].numpy()
    ctrl_log1p = np.log1p(np.clip(ctrl_mean, 0.0, None)).astype(np.float32)
    drug_freq, n_ref_docs = load_gene_freq(ROOT / "data/metadata/drug_deg_freq.json")

    if regime == "matched":
        tr_idx = np.where(D["train_is_tierA160"].numpy())[0]
    else:
        tr_idx = np.arange(len(D["train_cls"]))

    tr_mean = D["train_target_mean"].numpy()[tr_idx]
    tr_lfc = D["train_lfc"].numpy()[tr_idx]
    tr_de = (D["train_de_sign"].numpy()[tr_idx] != 0).astype(np.float32)
    tr_cl = D["train_cl_idx"].numpy()[tr_idx]
    tr_pfeat = D["train_pert_emb"].numpy()[tr_idx]
    fp_raw = D["drug_fp_raw"].numpy()
    tr_fp = fp_raw[D["train_drug_idx"].numpy()[tr_idx]]

    # Separate structure features vs 3 dose features (last 3 columns of pert_emb)
    tr_struct = np.concatenate([tr_pfeat[:, :-3], tr_fp], axis=1).astype(np.float32)
    tr_dose = tr_pfeat[:, -3:].astype(np.float32)

    val_rows = D["val_rows"]
    val_sign = D["val_de_sign"].numpy()
    val_cl = D["val_cl_idx"].numpy()
    val_pfeat = D["val_pert_emb"].numpy()
    val_fp = fp_raw[D["val_drug_idx"].numpy()]
    val_struct = np.concatenate([val_pfeat[:, :-3], val_fp], axis=1).astype(np.float32)
    val_dose = val_pfeat[:, -3:].astype(np.float32)

    eval_suites = D["eval_suites"]
    d2i = D["d2i"]

    ctrl_l_t = torch.from_numpy(ctrl_log1p).to(device)
    tr_cl_t = torch.from_numpy(tr_cl).to(device)
    tr_st_t = torch.from_numpy(tr_struct).to(device)
    tr_ds_t = torch.from_numpy(tr_dose).to(device)
    tr_tgt_log_t = torch.from_numpy(np.log1p(np.clip(tr_mean, 0.0, None)).astype(np.float32)).to(device)
    tr_de_t = torch.from_numpy(tr_de > 0.5).to(device)
    tr_lfc_t = torch.from_numpy(tr_lfc).to(device)

    val_cl_t = torch.from_numpy(val_cl).to(device)
    val_st_t = torch.from_numpy(val_struct).to(device)
    val_ds_t = torch.from_numpy(val_dose).to(device)

    t0 = time.time()
    model = ChemCPAModel(G, tr_struct.shape[1], n_latent=128, n_hidden=512, dropout=0.25).to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=8e-4, weight_decay=2e-2)
    epochs = 120 if regime == "full" else 180
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
    bs = 64

    best_vf1, best_state = -1.0, None
    for ep in range(1, epochs + 1):
        model.train()
        perm = torch.randperm(len(tr_idx), device=device)
        for st in range(0, len(tr_idx), bs):
            idx = perm[st : st + bs]
            opt.zero_grad(set_to_none=True)
            with torch.amp.autocast("cuda", dtype=torch.bfloat16):
                pred_log, de_log, lfc_p = model(ctrl_l_t[tr_cl_t[idx]], tr_st_t[idx], tr_ds_t[idx])
                l_rec = F.huber_loss(pred_log, tr_tgt_log_t[idx], delta=0.5)
                l_de = pie_de_loss(de_log, tr_de_t[idx], cap=10.0)
                l_lfc, l_dir = pie_lfc_and_dir_loss(lfc_p, tr_lfc_t[idx], tr_de_t[idx])
                loss = 2.0 * l_rec + l_de + l_lfc + l_dir
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 2.0)
            opt.step()
        sched.step()
        if ep % 15 == 0 or ep == epochs:
            model.eval()
            with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
                _, vd, vl = model(ctrl_l_t[val_cl_t], val_st_t, val_ds_t)
                vp = vd.float().softmax(dim=-1)[..., 1].cpu().numpy()
                vl_np = vl.float().cpu().numpy()
            _, _, vf1 = calibrate_threshold_on_val(vp, vl_np, val_sign, False, None)
            if vf1 > best_vf1:
                best_vf1 = vf1
                best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}

    model.load_state_dict(best_state)
    model.eval()
    train_sec = time.time() - t0
    with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
        _, vd, vl = model(ctrl_l_t[val_cl_t], val_st_t, val_ds_t)
        val_p = vd.float().softmax(dim=-1)[..., 1].cpu().numpy()
        val_l = vl.float().cpu().numpy()

    mode, tau, vf1 = calibrate_threshold_on_val(val_p, val_l, val_sign, False, None)
    print(f"[chemCPA | drug | {regime}] train={train_sec:.1f}s | mode={mode} tau={tau:.4f} val_DirF1={vf1:.2f}", flush=True)

    out_base = RESULTS_DIR / "drug" / regime
    summ_file = out_base / "summary.json"
    out_summary = json.loads(summ_file.read_text(encoding="utf-8")) if summ_file.exists() else {}
    msumm: dict[str, Any] = {"train_sec": round(train_sec, 1), "cal_mode": mode, "cal_tau": tau, "val_dir_f1": round(vf1, 2), "suites": {}}

    for sname, srows in eval_suites.items():
        ef = D["eval_pert_emb"][sname].numpy()
        efp = fp_raw[np.array([d2i[str(r["drug_name"]).strip()] for r in srows], dtype=np.int64)]
        est = torch.from_numpy(np.concatenate([ef[:, :-3], efp], axis=1).astype(np.float32)).to(device)
        eds = torch.from_numpy(ef[:, -3:].astype(np.float32)).to(device)
        ecl = torch.from_numpy(np.array([cl2i[r["cell_line"]] for r in srows], dtype=np.int64)).to(device)
        with torch.no_grad(), torch.amp.autocast("cuda", dtype=torch.bfloat16):
            _, ed, el = model(ctrl_l_t[ecl], est, eds)
            ep = ed.float().softmax(dim=-1)[..., 1].cpu().numpy()
            el_np = el.float().cpu().numpy()
        rk = compute_rank_scores(mode, ep, el_np)
        deg_lists = scores_to_deg_lists(rk, el_np, vocab, srows, tau=tau, is_gene=False)
        agg, _, recs = evaluate_predictions(deg_lists, srows, drug_freq, n_ref_docs, is_gene=False)
        deg_k22 = scores_to_deg_lists(rk, el_np, vocab, srows, tau=0.0, is_gene=False, fixed_k_per_dir=11)
        agg22, _, _ = evaluate_predictions(deg_k22, srows, drug_freq, n_ref_docs, is_gene=False)

        mdir = out_base / "chemCPA"
        mdir.mkdir(parents=True, exist_ok=True)
        with (mdir / f"{sname}_preds.jsonl").open("w", encoding="utf-8") as f:
            for rec in recs:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        ov, ov22 = agg["overall"], agg22["overall"]
        msumm["suites"][sname] = {"overall": ov, "k22_overall": ov22, "by_quadrant": agg["by_quadrant"]}
        print(
            f"  -> {sname:18s} | Dir-F1={ov['dir_f1_x100']:5.2f} IDF={ov['dir_idf_f1_x100']:5.2f} "
            f"Spec={ov['spec_f1_x100']:4.2f} P@20={ov['p_at_20_x100']:5.2f} DirAcc={ov['dir_acc_x100']:5.1f}% "
            f"AvgLen={ov['n_pred']:5.1f} | K22 F1={ov22['dir_f1_x100']:4.2f} IDF={ov22['dir_idf_f1_x100']:4.2f}",
            flush=True,
        )

    out_summary["chemCPA"] = msumm
    summ_file.write_text(json.dumps(out_summary, indent=2, ensure_ascii=False), encoding="utf-8")
    del model
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def main() -> None:
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    for reg in ("full", "matched"):
        run_chemcpa_for_regime(reg, dev)
    write_master_leaderboard()


if __name__ == "__main__":
    main()
