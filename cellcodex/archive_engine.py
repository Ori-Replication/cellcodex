"""Quantitative Experimental Database engine for CellCodex (genetic CRISPRi and chemical Tahoe-100M).

Indexes training perturbation screens without fitting learned parameters:
  - Stores signed differential expression vectors, log2FC profiles, and training backdrops.
  - Excludes unseen test cell lines (RPE1, Jurkat, A549, HT-29) by construction.
  - Applies exact source-cell-line centering and dose alignment inside cross-line chemical peer retrieval.
  - Loads from compact lossless sparse `.npz` archives (default, no PyTorch required) or `.pt` tensor caches.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import math
from pathlib import Path
import re
from typing import Any

import numpy as np

from cellcodex.data_utils import repo_root
from cellcodex.hgnc import load_hgnc_alias_map

PLATFORM_BY_CL = {
    "HCT116": "X-Atlas/Orion",
    "HEK293T": "X-Atlas/Orion",
    "HepG2": "Replogle-Nadig",
    "K562": "Replogle-Nadig",
    "RPE1": "Replogle-Nadig",
    "Jurkat": "Replogle-Nadig",
}

GENE_TRAIN_CLS = ("HCT116", "HEK293T", "HepG2", "K562")


def build_bidirectional_alias_to_set(target_set: set[str], hgnc_alias: dict[str, str]) -> dict[str, str]:
    """Map any HGNC previous/alias symbol or official symbol to the exact uppercase symbol in `target_set`."""
    off_to_aliases: dict[str, list[str]] = defaultdict(list)
    for alias, official in hgnc_alias.items():
        off_to_aliases[official].append(alias)

    mapping: dict[str, str] = {}
    for g in target_set:
        mapping[g] = g
    for alias, official in hgnc_alias.items():
        if alias not in mapping and official in target_set:
            mapping[alias] = official
    for official, aliases in off_to_aliases.items():
        if official not in mapping:
            hits = [a for a in aliases if a in target_set]
            if len(hits) == 1:
                mapping[official] = hits[0]
    for alias, official in hgnc_alias.items():
        if alias not in mapping and official in mapping:
            mapping[alias] = mapping[official]
    return mapping


def _format_alpha_directory(names: list[str]) -> str:
    """Format an alphabetically grouped index of training targets or compounds."""
    by_letter: dict[str, list[str]] = defaultdict(list)
    for nm in sorted(names, key=lambda s: s.upper()):
        first = nm[0].upper() if nm else "#"
        key = first if ("A" <= first <= "Z") else "0-9/#"
        by_letter[key].append(nm)
    lines: list[str] = []
    for k in sorted(by_letter.keys(), key=lambda x: (x == "0-9/#", x)):
        lines.append(f"- **{k}** ({len(by_letter[k])}): {', '.join(by_letter[k])}")
    return "\n".join(lines)


def _format_tiered_gene_list(
    genes: list[tuple[str, float, float]],
    n_obs: int,
    *,
    is_freq_mode: bool = False,
) -> list[str]:
    """Group `(gene_label, support_val, abs_lfc)` into support or magnitude tiers."""
    if not genes:
        return ["  (none)"]

    if is_freq_mode:
        bands = [
            (">=50%", lambda s, l: s >= 0.50),
            ("40-49%", lambda s, l: 0.40 <= s < 0.50),
            ("30-39%", lambda s, l: 0.30 <= s < 0.40),
            ("20-29%", lambda s, l: 0.20 <= s < 0.30),
            ("15-19%", lambda s, l: 0.15 <= s < 0.20),
            ("10-14%", lambda s, l: 0.10 <= s < 0.15),
            ("5-9%", lambda s, l: 0.05 <= s < 0.10),
        ]
    elif n_obs == 1:
        bands = [
            ("Strong |log2FC| >= 1.5", lambda s, l: l >= 1.5),
            ("Moderate |log2FC| 0.8-1.5", lambda s, l: 0.8 <= l < 1.5),
            ("Mild |log2FC| < 0.8", lambda s, l: l < 0.8),
        ]
    elif n_obs == 2:
        bands = [
            ("2/2 consistent", lambda s, l: s >= 0.99),
            ("1/2 strong (|log2FC| >= 1.0)", lambda s, l: s < 0.99 and l >= 1.0),
            ("1/2 mild (|log2FC| < 1.0)", lambda s, l: s < 0.99 and l < 1.0),
        ]
    else:
        bands = [
            (f"100% ({n_obs}/{n_obs})", lambda s, l: s >= 0.999),
            ("70-99%", lambda s, l: 0.70 <= s < 0.999),
            ("50-69%", lambda s, l: 0.50 <= s < 0.70),
            ("30-49%", lambda s, l: 0.30 <= s < 0.50),
            ("<30%", lambda s, l: s < 0.30),
        ]

    lines: list[str] = []
    for label, pred in bands:
        grp = [g for g, s, l in genes if pred(s, l)]
        if grp:
            lines.append(f"  - **[{label}]** ({len(grp)}): {', '.join(grp)}")
    return lines or ["  (none)"]


def _load_sparse_npz(path: Path) -> tuple[np.ndarray, np.ndarray, Any]:
    npz = np.load(path, allow_pickle=True)
    n_rows = int(npz["n_rows"])
    n_genes = int(npz["n_genes"])
    Y = np.zeros((n_rows, n_genes), dtype=np.int8)
    LFC = np.zeros((n_rows, n_genes), dtype=np.float32)
    nz_r = npz["nz_r"]
    nz_c = npz["nz_c"]
    Y[nz_r, nz_c] = npz["nz_sign"].astype(np.int8)
    LFC[nz_r, nz_c] = npz["nz_lfc"].astype(np.float32)
    return Y, LFC, npz


# ==============================================================================
# 1. Genetic Experimental Database (CRISPRi)
# ==============================================================================

class GeneArchiveEngine:
    """Training-only Experimental Database for CRISPRi genetic perturbations."""

    def __init__(self, scale_n: str = "1849", archive_path: str | Path | None = None) -> None:
        assert scale_n in ("240", "600", "1849"), f"Unsupported scale_n={scale_n}"
        self.scale_n = scale_n
        src_path = Path(archive_path) if archive_path is not None else (
            repo_root() / "data" / "archives" / "gene_train_n1849.npz"
        )
        if not src_path.exists():
            raise FileNotFoundError(f"Genetic training archive not found: {src_path}")

        if src_path.suffix == ".npz":
            self.Y_all, self.LFC_all, npz = _load_sparse_npz(src_path)
            self.vocab: list[str] = [str(g).strip().upper() for g in npz["vocab"].tolist()]
            self.train_targets: list[str] = [str(t).strip().upper() for t in npz["train_targets"].tolist()]
            self.train_cls: list[str] = [str(c).strip() for c in npz["train_cls"].tolist()]
            self.is_seed240: np.ndarray = npz["is_seed240"].astype(bool)
            ctrl_cls = [str(c).strip() for c in npz["train_ctrl_cls"].tolist()]
            ctrl_mat = npz["train_ctrl_mean"].astype(np.float32)
            raw_train_ctrl = {cl: ctrl_mat[i].copy() for i, cl in enumerate(ctrl_cls)}
        else:
            import torch

            D = torch.load(src_path, map_location="cpu", weights_only=False)
            self.vocab = [str(g).strip().upper() for g in D["vocab"]]
            self.Y_all = D["train_de_sign"].numpy().astype(np.int8)
            self.LFC_all = D["train_lfc"].numpy().astype(np.float32)
            self.train_targets = [str(t).strip().upper() for t in D["train_targets"]]
            self.train_cls = [str(c).strip() for c in D["train_cls"]]
            self.is_seed240 = D["train_is_tierA240"].numpy().astype(bool)
            cl2i = dict(D["cl2i"])
            ctrl_raw = D["ctrl_mean"].numpy().astype(np.float32)
            raw_train_ctrl = {cl: ctrl_raw[cl2i[cl]].copy() for cl in set(self.train_cls) if cl in cl2i}

        self.V = len(self.vocab)
        self.g2i: dict[str, int] = {g: i for i, g in enumerate(self.vocab)}

        if scale_n == "240":
            self.active_idx = np.where(self.is_seed240)[0]
        elif scale_n == "600":
            seed_i = np.where(self.is_seed240)[0]
            rem_i = np.where(~self.is_seed240)[0]
            rng = np.random.default_rng(42)
            extra = rng.choice(rem_i, size=600 - len(seed_i), replace=False)
            self.active_idx = np.sort(np.concatenate([seed_i, extra]))
        else:
            self.active_idx = np.arange(len(self.train_targets), dtype=np.int64)

        self.N = len(self.active_idx)
        self.train_cl_names: list[str] = sorted({self.train_cls[i] for i in self.active_idx})
        self.train_cl_set: set[str] = set(self.train_cl_names)

        # Retain baseline expression strictly for training cell lines only.
        self.train_ctrl_mean: dict[str, np.ndarray] = {
            cl: raw_train_ctrl[cl].copy() for cl in self.train_cl_names if cl in raw_train_ctrl
        }

        self.by_target: dict[str, list[int]] = defaultdict(list)
        self.by_cl: dict[str, list[int]] = defaultdict(list)
        for i in self.active_idx:
            ii = int(i)
            self.by_target[self.train_targets[ii]].append(ii)
            self.by_cl[self.train_cls[ii]].append(ii)

        self.unique_targets_az: list[str] = sorted(self.by_target.keys())
        self.directory_markdown: str = _format_alpha_directory(self.unique_targets_az)

        hgnc_alias = load_hgnc_alias_map()
        self.alias_to_train_target: dict[str, str] = build_bidirectional_alias_to_set(
            set(self.unique_targets_az), hgnc_alias
        )

        Y_act = self.Y_all[self.active_idx]
        self.f_up = (Y_act > 0).mean(axis=0).astype(np.float64)
        self.f_dn = (Y_act < 0).mean(axis=0).astype(np.float64)
        self.f_any = np.clip(self.f_up + self.f_dn, 1e-6, 1.0)

        self.cl_stats: dict[str, dict[str, Any]] = {}
        for cl, idxs in self.by_cl.items():
            Yc = self.Y_all[idxs]
            Lc = self.LFC_all[idxs]
            degs = np.abs(Yc).sum(axis=1)
            self.cl_stats[cl] = {
                "n": len(idxs),
                "f_up": (Yc > 0).mean(axis=0).astype(np.float64),
                "f_dn": (Yc < 0).mean(axis=0).astype(np.float64),
                "mean_abs_lfc": (np.abs(Lc) * (Yc != 0)).sum(axis=0) / np.maximum((Yc != 0).sum(axis=0), 1),
                "med_deg": int(np.median(degs)),
                "p25_deg": int(np.percentile(degs, 25)),
                "p75_deg": int(np.percentile(degs, 75)),
            }

        self.platform_stats: dict[str, dict[str, Any]] = {}
        for plat in ("X-Atlas/Orion", "Replogle-Nadig"):
            p_idxs = [int(i) for i in self.active_idx if PLATFORM_BY_CL.get(self.train_cls[i]) == plat]
            if not p_idxs:
                continue
            Yp = self.Y_all[p_idxs]
            Lp = self.LFC_all[p_idxs]
            degs = np.abs(Yp).sum(axis=1)
            self.platform_stats[plat] = {
                "n": len(p_idxs),
                "cls": sorted({self.train_cls[i] for i in p_idxs}),
                "f_up": (Yp > 0).mean(axis=0).astype(np.float64),
                "f_dn": (Yp < 0).mean(axis=0).astype(np.float64),
                "mean_abs_lfc": (np.abs(Lp) * (Yp != 0)).sum(axis=0) / np.maximum((Yp != 0).sum(axis=0), 1),
                "med_deg": int(np.median(degs)),
                "p25_deg": int(np.percentile(degs, 25)),
                "p75_deg": int(np.percentile(degs, 75)),
            }

    def resolve_target_name(self, name: str) -> tuple[str | None, str | None]:
        """Resolve a gene symbol or HGNC alias to an active training target symbol."""
        g = str(name or "").strip().upper()
        if not g:
            return None, None
        if g in self.by_target:
            return g, None
        mapped = self.alias_to_train_target.get(g)
        if mapped and mapped in self.by_target:
            return mapped, f"{g}->{mapped}"
        return None, None

    def _safe_rows_for_target(self, target: str, exclude_cl: str, exclude_target: str) -> list[int]:
        ex_t = exclude_target.strip().upper()
        return [
            i for i in self.by_target.get(target, [])
            if not (self.train_cls[i] == exclude_cl and self.train_targets[i] == ex_t)
        ]

    def _summarize_rows_uncapped(
        self,
        idxs: list[int],
        *,
        exclude_gene: str,
        title: str,
        subtitle_lines: list[str],
        min_support_override: int | None = None,
    ) -> str:
        """Build tiered consensus summary across selected training knockdown screens."""
        if not idxs:
            return f"### {title}\n- No matching training records found."

        ex_g = exclude_gene.strip().upper()
        ex_idx = self.g2i.get(ex_g, -1)
        n_obs = len(idxs)
        Ym = self.Y_all[idxs]
        Lm = self.LFC_all[idxs]

        k_up = (Ym > 0).sum(axis=0)
        k_dn = (Ym < 0).sum(axis=0)
        mean_lfc_up = (np.abs(Lm) * (Ym > 0)).sum(axis=0) / np.maximum(k_up, 1)
        mean_lfc_dn = (np.abs(Lm) * (Ym < 0)).sum(axis=0) / np.maximum(k_dn, 1)

        pair_cos_str = ""
        if n_obs >= 2:
            Yf = Ym.astype(np.float32)
            norms = np.maximum(np.linalg.norm(Yf, axis=1, keepdims=True), 1e-6)
            S = (Yf / norms) @ (Yf / norms).T
            vals = [float(S[a, b]) for a in range(n_obs) for b in range(a + 1, n_obs)]
            mean_c = float(np.mean(vals))
            lbl = "HIGH" if mean_c >= 0.20 else ("MODERATE" if mean_c >= 0.08 else "LOW/MIXED")
            pair_cos_str = f"- **Pairwise Sign Coherence across Selected Runs:** {mean_c:+.2f} ({lbl})"

        contested_mask = (k_up >= 1) & (k_dn >= 1) & (
            np.minimum(k_up, k_dn) >= np.maximum(1, 0.25 * np.maximum(k_up, k_dn))
        )
        if ex_idx >= 0:
            contested_mask[ex_idx] = False
        c_idx = np.where(contested_mask)[0]
        c_idx = c_idx[np.argsort(-(k_up[c_idx] + k_dn[c_idx]))]
        contested_strs = [f"{self.vocab[j]}(+{int(k_up[j])}/-{int(k_dn[j])})" for j in c_idx[:30]]

        min_k = min_support_override if min_support_override is not None else (
            1 if n_obs <= 2 else max(2, math.ceil(0.30 * n_obs))
        )

        def _collect_dir(is_up: bool) -> tuple[list[tuple[str, float, float]], list[str]]:
            kd = k_up if is_up else k_dn
            ko = k_dn if is_up else k_up
            ml = mean_lfc_up if is_up else mean_lfc_dn
            f_bg = self.f_up if is_up else self.f_dn

            cand = (kd >= min_k) & (kd > ko * 1.5) & (~contested_mask)
            if ex_idx >= 0:
                cand[ex_idx] = False
            ci = np.where(cand)[0]
            if len(ci) == 0:
                return [], []

            frac = kd[ci] / float(n_obs)
            order = ci[np.lexsort((-ml[ci], -frac))]
            items = [
                (
                    f"{self.vocab[int(j)]}*" if self.f_any[int(j)] < 0.12 else self.vocab[int(j)],
                    float(kd[int(j)]) / float(n_obs),
                    float(ml[int(j)]),
                )
                for j in order
            ]

            spec_min_k = 1 if n_obs <= 3 else 2
            scand = (self.f_any < 0.12) & (kd >= spec_min_k) & (kd > ko * 1.5) & (~contested_mask)
            if ex_idx >= 0:
                scand[ex_idx] = False
            si = np.where(scand)[0]
            if len(si) == 0:
                return items, []
            p_dom = kd[si] / float(n_obs)
            lift = p_dom * np.log((p_dom + 1e-3) / (f_bg[si] + 5e-3)) * (1.0 + 0.3 * np.log1p(ml[si]))
            s_order = si[np.argsort(-lift)]
            spec_highlights = [
                f"{self.vocab[int(j)]}({int(kd[int(j)])}/{n_obs})" if n_obs > 1 else self.vocab[int(j)]
                for j in s_order[:60]
            ]
            return items, spec_highlights

        up_items, up_spec = _collect_dir(True)
        dn_items, dn_spec = _collect_dir(False)

        degs = [int(np.abs(self.Y_all[i]).sum()) for i in idxs]
        lines = [f"### {title}"]
        lines.extend(subtitle_lines)
        lines.append(
            f"- **Empirical DEG Scale across {n_obs} Run(s):** median {int(np.median(degs))} DEGs "
            f"(min {min(degs)}, max {max(degs)}; total passing consensus: {len(up_items)} UP / {len(dn_items)} DOWN; "
            "`*` marks rare genes with global training freq < 12%)."
        )
        if pair_cos_str:
            lines.append(pair_cos_str)
        lines.append("- **UPREGULATED Consensus (uncapped, sorted by support & |log2FC|):**")
        lines.extend(_format_tiered_gene_list(up_items, n_obs))
        lines.append("- **DOWNREGULATED Consensus (uncapped, sorted by support & |log2FC|):**")
        lines.extend(_format_tiered_gene_list(dn_items, n_obs))
        if up_spec:
            lines.append(f"- **Top Rare/Specific UP Highlights (global freq < 12%):** {', '.join(up_spec)}")
        if dn_spec:
            lines.append(f"- **Top Rare/Specific DOWN Highlights (global freq < 12%):** {', '.join(dn_spec)}")
        if contested_strs:
            lines.append(f"- **Contested / Sign-Conflict Genes across Runs (resolve biologically):** {', '.join(contested_strs)}")
        return "\n".join(lines)

    def build_tier0_opening(self, query_cl: str, query_target: str) -> tuple[str, dict[str, Any]]:
        """Attach cross-cell-line records for the queried target if present in the training database."""
        tg_raw = query_target.strip().upper()
        resolved, alias_note = self.resolve_target_name(tg_raw)
        t0_idxs = self._safe_rows_for_target(resolved, query_cl, tg_raw) if resolved else []

        meta: dict[str, Any] = {
            "has_tier0": len(t0_idxs) > 0,
            "n_tier0": len(t0_idxs),
            "tier0_cls": [self.train_cls[i] for i in t0_idxs],
            "resolved_target": resolved,
            "alias_note": alias_note,
            "query_cl_is_train": query_cl in self.train_cl_set,
        }

        lines: list[str] = []
        if query_cl in self.train_ctrl_mean:
            cm = self.train_ctrl_mean[query_cl]
            if tg_raw in self.g2i:
                val = float(cm[self.g2i[tg_raw]])
                pos_vals = cm[cm > 0]
                pct = float((pos_vals <= val).mean() * 100.0) if (val > 0 and len(pos_vals) > 0) else 0.0
                if val <= 0:
                    lines.append(
                        f"- **Training-CL Baseline Expression Note (`{query_cl}`):** `{tg_raw}` is UNDETECTED "
                        f"(`ctrl_mean = 0`) in unperturbed `{query_cl}` training controls (strong signal for minimal/silent direct effect)."
                    )
                else:
                    lines.append(
                        f"- **Training-CL Baseline Expression Note (`{query_cl}`):** `{tg_raw}` is expressed in "
                        f"`{query_cl}` (`ctrl_mean = {val:.3f}`, {pct:.0f}th percentile among expressed genes)."
                    )

        if not t0_idxs:
            lines.append(
                f"### Cross-Cell-Line Database Check (`{tg_raw}`)\n"
                f"- **0 direct training records found** for `{tg_raw}` in the N={self.N} training database "
                "(this is an **unseen target**). Use your biological knowledge and the training target index "
                "to query any similar or mechanistically informative targets/backdrops you need."
            )
            return "\n".join(lines), meta

        run_desc = ", ".join(
            f"{self.train_cls[i]} [{PLATFORM_BY_CL.get(self.train_cls[i])}: {int(np.abs(self.Y_all[i]).sum())} DEGs "
            f"({int((self.Y_all[i] > 0).sum())}+/{int((self.Y_all[i] < 0).sum())}-)]"
            for i in t0_idxs
        )
        sub = [f"- **Matched Same-Target Training Runs:** {run_desc}"]
        if alias_note:
            sub.append(f"- **HGNC Alias Alignment:** `{alias_note}`")

        block = self._summarize_rows_uncapped(
            t0_idxs,
            exclude_gene=tg_raw,
            title=f"Same-Target Cross-Cell-Line Records (`{tg_raw}`, {len(t0_idxs)} training run(s))",
            subtitle_lines=sub,
            min_support_override=1,
        )
        lines.append(block)
        return "\n".join(lines), meta

    def query_similar_experiments(
        self,
        names: list[str],
        *,
        exclude_cl: str,
        exclude_target: str,
    ) -> str:
        """Aggregate LLM-selected training targets into a tiered consensus summary."""
        ex_t = exclude_target.strip().upper()
        matched_targets: list[str] = []
        alias_notes: list[str] = []
        not_found: list[str] = []
        seen_t: set[str] = set()
        idxs: list[int] = []

        for raw in names:
            res, anote = self.resolve_target_name(raw)
            if not res:
                if str(raw).strip():
                    not_found.append(str(raw).strip().upper())
                continue
            if res == ex_t or res in seen_t:
                continue
            rows = self._safe_rows_for_target(res, exclude_cl, ex_t)
            if not rows:
                not_found.append(str(raw).strip().upper())
                continue
            seen_t.add(res)
            matched_targets.append(res)
            if anote:
                alias_notes.append(anote)
            idxs.extend(rows)

        if not idxs:
            return (
                f"No matching training database records found for requested genes: {', '.join(names)}. "
                "Please check exact symbols against the training target index."
            )

        per_run = ", ".join(
            f"{self.train_targets[i]}({self.train_cls[i]}:{int(np.abs(self.Y_all[i]).sum())}g)"
            for i in idxs
        )
        sub = [f"- **Aggregated Training Runs ({len(idxs)} runs across {len(matched_targets)} targets):** {per_run}"]
        if alias_notes:
            sub.append(f"- **HGNC Alias Resolved:** {', '.join(alias_notes)}")
        if not_found:
            sub.append(f"- **Not in Training Database (ignored):** {', '.join(not_found)}")

        return self._summarize_rows_uncapped(
            idxs,
            exclude_gene=ex_t,
            title=f"Aggregated Experimental Records ({len(matched_targets)} selected targets / {len(idxs)} runs)",
            subtitle_lines=sub,
        )

    def query_individual_experiments(
        self,
        names: list[str],
        *,
        exclude_cl: str,
        exclude_target: str,
        purpose: str = "",
    ) -> str:
        """Inspect individual training targets separately without averaging."""
        ex_t = exclude_target.strip().upper()
        sections: list[str] = []
        if purpose:
            sections.append(f"**Query Purpose:** {purpose}")

        not_found: list[str] = []
        seen: set[str] = set()
        for raw in names:
            res, anote = self.resolve_target_name(raw)
            if not res or res in seen:
                if not res and str(raw).strip():
                    not_found.append(str(raw).strip().upper())
                continue
            rows = self._safe_rows_for_target(res, exclude_cl, ex_t)
            if not rows:
                not_found.append(str(raw).strip().upper())
                continue
            seen.add(res)
            for idx in rows:
                cl_i = self.train_cls[idx]
                plat_i = PLATFORM_BY_CL.get(cl_i, "")
                title = f"Individual Record: `{res}` in `{cl_i}` ({plat_i})" + (f" [alias {anote}]" if anote else "")
                sections.append(
                    self._summarize_rows_uncapped(
                        [idx],
                        exclude_gene=ex_t,
                        title=title,
                        subtitle_lines=[],
                        min_support_override=1,
                    )
                )

        if not_found:
            sections.append(f"- **Not in Training Database:** {', '.join(not_found)}")
        return "\n\n".join(sections) if sections else "No matching individual training records found."

    def query_backdrop(self, scope: str) -> str:
        """Return empirical DEG frequency backdrop for a training cell line or platform."""
        raw = str(scope or "").strip()
        key_low = raw.lower().replace("_", "-").replace(" ", "")

        chosen_label = ""
        st: dict[str, Any] | None = None
        min_thr = 0.15

        for cl in self.train_cl_names:
            if key_low == cl.lower():
                chosen_label = f"Training Cell Line `{cl}` ({PLATFORM_BY_CL.get(cl, '')})"
                st = self.cl_stats[cl]
                min_thr = 0.05 if cl in ("HCT116", "HEK293T") else 0.15
                break
        if st is None:
            if "replogle" in key_low or "nadig" in key_low:
                chosen_label = "Platform `Replogle-Nadig` (Training CLs: HepG2 + K562)"
                st = self.platform_stats.get("Replogle-Nadig")
                min_thr = 0.15
            elif "xatlas" in key_low or "x-atlas" in key_low or "orion" in key_low:
                chosen_label = "Platform `X-Atlas/Orion` (Training CLs: HCT116 + HEK293T)"
                st = self.platform_stats.get("X-Atlas/Orion")
                min_thr = 0.05

        if st is None:
            avail = ", ".join(self.train_cl_names + ["Replogle-Nadig", "X-Atlas/Orion"])
            return (
                f"Scope `{raw}` is not a training cell line or training platform (unseen cell lines have no "
                f"training backdrop by design). Available training scopes: {avail}."
            )

        fu, fd, ml = st["f_up"], st["f_dn"], st["mean_abs_lfc"]

        def _extract(f_dom: np.ndarray, f_opp: np.ndarray) -> list[tuple[str, float, float]]:
            cand = (f_dom >= min_thr) & (f_dom > 1.8 * f_opp)
            ci = np.where(cand)[0]
            order = ci[np.lexsort((-ml[ci], -f_dom[ci]))]
            return [
                (
                    f"{self.vocab[int(j)]}*" if self.f_any[int(j)] < 0.10 else self.vocab[int(j)],
                    float(f_dom[int(j)]),
                    float(ml[int(j)]),
                )
                for j in order
            ]

        up_b = _extract(fu, fd)
        dn_b = _extract(fd, fu)
        lines = [
            f"### Empirical Perturbation Backdrop — {chosen_label}",
            f"- **Training Basis:** N={st['n']} perturbations | Median DEG scale: {st['med_deg']} (IQR {st['p25_deg']}–{st['p75_deg']}).",
            f"- **Completeness Note:** Full frequency table (threshold >= {int(min_thr*100)}%, directional ratio > 1.8x; `*` denotes global pan-training freq < 10%, i.e. cell-line/platform-specific recurrent responders).",
            f"- **Recurrent Backdrop UP ({len(up_b)} genes):**",
        ]
        lines.extend(_format_tiered_gene_list(up_b, st["n"], is_freq_mode=True))
        lines.append(f"- **Recurrent Backdrop DOWN ({len(dn_b)} genes):**")
        lines.extend(_format_tiered_gene_list(dn_b, st["n"], is_freq_mode=True))
        return "\n".join(lines)


# ==============================================================================
# 2. Chemical Experimental Database (Tahoe-100M)
# ==============================================================================

def _norm_drug_key(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(name or "").strip().lower())


class DrugArchiveEngine:
    """Training-only Experimental Database for Tahoe-100M small-molecule perturbations."""

    def __init__(self, scale_n: str = "1744", archive_path: str | Path | None = None) -> None:
        assert scale_n in ("160", "1744"), f"Unsupported scale_n={scale_n}"
        self.scale_n = scale_n
        src_path = Path(archive_path) if archive_path is not None else (
            repo_root() / "data" / "archives" / "drug_train_n1744.npz"
        )
        if not src_path.exists():
            raise FileNotFoundError(f"Chemical training archive not found: {src_path}")

        if src_path.suffix == ".npz":
            self.Y_all, self.LFC_all, npz = _load_sparse_npz(src_path)
            self.vocab: list[str] = [str(g).strip().upper() for g in npz["vocab"].tolist()]
            self.train_drugs: list[str] = [str(x).strip() for x in npz["train_drugs"].tolist()]
            self.train_cls: list[str] = [str(c).strip() for c in npz["train_cls"].tolist()]
            self.train_doses: list[float] = [float(x) for x in npz["train_doses"].tolist()]
            self.is_seed160: np.ndarray = npz["is_seed160"].astype(bool)
        else:
            import torch

            D = torch.load(src_path, map_location="cpu", weights_only=False)
            self.vocab = [str(g).strip().upper() for g in D["vocab"]]
            self.Y_all = D["train_de_sign"].numpy().astype(np.int8)
            self.LFC_all = D["train_lfc"].numpy().astype(np.float32)
            self.train_drugs = [str(x).strip() for x in D["train_drugs"]]
            self.train_cls = [str(c).strip() for c in D["train_cls"]]
            self.train_doses = [float(x) for x in D["train_doses"]]
            self.is_seed160 = D["train_is_tierA160"].numpy().astype(bool)

        self.V = len(self.vocab)
        self.g2i: dict[str, int] = {g: i for i, g in enumerate(self.vocab)}

        if scale_n == "160":
            self.active_idx = np.where(self.is_seed160)[0]
        else:
            self.active_idx = np.arange(len(self.train_drugs), dtype=np.int64)
        self.N = len(self.active_idx)

        self.train_cl_names: list[str] = sorted({self.train_cls[i] for i in self.active_idx})
        self.train_cl_set: set[str] = set(self.train_cl_names)

        self.by_drug_exact_low: dict[str, list[int]] = defaultdict(list)
        self.by_drug_fuzzy: dict[str, list[str]] = defaultdict(list)
        self.canonical_name_by_low: dict[str, str] = {}
        self.by_cl: dict[str, list[int]] = defaultdict(list)

        for i in self.active_idx:
            ii = int(i)
            dn = self.train_drugs[ii]
            dl = dn.lower()
            self.by_drug_exact_low[dl].append(ii)
            self.canonical_name_by_low.setdefault(dl, dn)
            self.by_cl[self.train_cls[ii]].append(ii)

        self.unique_drugs_az: list[str] = sorted(self.canonical_name_by_low.values(), key=lambda s: s.lower())
        self.directory_markdown: str = _format_alpha_directory(self.unique_drugs_az)

        for dn in self.unique_drugs_az:
            fk = _norm_drug_key(dn)
            if fk:
                self.by_drug_fuzzy[fk].append(dn)

        Y_act = self.Y_all[self.active_idx]
        self.f_up = (Y_act > 0).mean(axis=0).astype(np.float64)
        self.f_dn = (Y_act < 0).mean(axis=0).astype(np.float64)
        self.f_any = np.clip(self.f_up + self.f_dn, 1e-6, 1.0)

        self.cl_stats: dict[str, dict[str, Any]] = {}
        for cl, idxs in self.by_cl.items():
            Yc = self.Y_all[idxs]
            Lc = self.LFC_all[idxs]
            degs = np.abs(Yc).sum(axis=1)
            self.cl_stats[cl] = {
                "n": len(idxs),
                "f_up": (Yc > 0).mean(axis=0).astype(np.float64),
                "f_dn": (Yc < 0).mean(axis=0).astype(np.float64),
                "mean_abs_lfc": (np.abs(Lc) * (Yc != 0)).sum(axis=0) / np.maximum((Yc != 0).sum(axis=0), 1),
                "med_deg": int(np.median(degs)),
                "p25_deg": int(np.percentile(degs, 25)),
                "p75_deg": int(np.percentile(degs, 75)),
            }

        degs_all = np.abs(Y_act).sum(axis=1)
        self.pan_stats: dict[str, Any] = {
            "n": self.N,
            "f_up": self.f_up,
            "f_dn": self.f_dn,
            "mean_abs_lfc": (np.abs(self.LFC_all[self.active_idx]) * (Y_act != 0)).sum(axis=0)
            / np.maximum((Y_act != 0).sum(axis=0), 1),
            "med_deg": int(np.median(degs_all)),
            "p25_deg": int(np.percentile(degs_all, 25)),
            "p75_deg": int(np.percentile(degs_all, 75)),
        }

    def resolve_drug_name(self, name: str, *, exact_only: bool = False) -> str | None:
        """Resolve a drug name to its canonical training name (`exact_only=True` for cross-line checks)."""
        raw = str(name or "").strip()
        if not raw:
            return None
        dl = raw.lower()
        if dl in self.canonical_name_by_low:
            return self.canonical_name_by_low[dl]
        if exact_only:
            return None
        fk = _norm_drug_key(raw)
        cands = self.by_drug_fuzzy.get(fk) or []
        if len(cands) == 1:
            return cands[0]
        return None

    def _safe_rows_for_drug(self, canon_drug: str, exclude_cl: str, exclude_drug: str) -> list[int]:
        ex_dl = exclude_drug.strip().lower()
        return [
            i for i in self.by_drug_exact_low.get(canon_drug.lower(), [])
            if not (self.train_cls[i] == exclude_cl and self.train_drugs[i].strip().lower() == ex_dl)
        ]

    def _summarize_drug_rows_uncapped(
        self,
        idxs: list[int],
        *,
        query_dose: float | None,
        title: str,
        subtitle_lines: list[str],
        min_support_override: int | None = None,
    ) -> str:
        """Build tiered consensus summary with source-cell-line-centered excess and dose alignment."""
        if not idxs:
            return f"### {title}\n- No matching training records found."

        n_obs = len(idxs)
        Ym = self.Y_all[idxs]
        Lm = self.LFC_all[idxs]
        k_up = (Ym > 0).sum(axis=0)
        k_dn = (Ym < 0).sum(axis=0)
        ml_up = (np.abs(Lm) * (Ym > 0)).sum(axis=0) / np.maximum(k_up, 1)
        ml_dn = (np.abs(Lm) * (Ym < 0)).sum(axis=0) / np.maximum(k_dn, 1)

        bg_up_rows = np.stack([self.cl_stats[self.train_cls[i]]["f_up"] for i in idxs], axis=0)
        bg_dn_rows = np.stack([self.cl_stats[self.train_cls[i]]["f_dn"] for i in idxs], axis=0)
        excess_up = ((Ym > 0).astype(np.float64) - bg_up_rows).mean(axis=0)
        excess_dn = ((Ym < 0).astype(np.float64) - bg_dn_rows).mean(axis=0)

        same_dose_idxs: list[int] = []
        if query_dose is not None:
            same_dose_idxs = [i for i in idxs if abs(self.train_doses[i] - float(query_dose)) < 1e-6]

        contested_mask = (k_up >= 1) & (k_dn >= 1) & (
            np.minimum(k_up, k_dn) >= np.maximum(1, 0.30 * np.maximum(k_up, k_dn))
        )
        c_idx = np.where(contested_mask)[0]
        c_idx = c_idx[np.argsort(-(k_up[c_idx] + k_dn[c_idx]))]
        contested_strs = [f"{self.vocab[j]}(+{int(k_up[j])}/-{int(k_dn[j])})" for j in c_idx[:25]]

        min_k = min_support_override if min_support_override is not None else (
            1 if n_obs <= 2 else max(2, math.ceil(0.30 * n_obs))
        )

        def _collect_dir(is_up: bool) -> tuple[list[tuple[str, float, float]], list[str]]:
            kd = k_up if is_up else k_dn
            ko = k_dn if is_up else k_up
            ml = ml_up if is_up else ml_dn
            exc = excess_up if is_up else excess_dn

            cand = (kd >= min_k) & (kd > ko * 1.5) & (~contested_mask)
            ci = np.where(cand)[0]
            items: list[tuple[str, float, float]] = []
            if len(ci) > 0:
                frac = kd[ci] / float(n_obs)
                order = ci[np.lexsort((-ml[ci], -frac))]
                items = [
                    (
                        f"{self.vocab[int(j)]}*" if exc[int(j)] >= 0.18 else self.vocab[int(j)],
                        float(kd[int(j)]) / float(n_obs),
                        float(ml[int(j)]),
                    )
                    for j in order
                ]

            spec_min_k = 1 if n_obs <= 2 else max(2, math.ceil(0.25 * n_obs))
            scand = (kd >= spec_min_k) & (kd > ko * 1.8) & (~contested_mask) & (exc >= 0.18)
            si = np.where(scand)[0]
            if len(si) == 0:
                return items, []
            score = exc[si] * (1.0 + 0.30 * np.log1p(ml[si]))
            s_order = si[np.argsort(-score)]
            spec_strs = [
                f"{self.vocab[int(j)]}(+{int(round(100 * exc[int(j)]))}%)"
                for j in s_order[:120]
            ]
            return items, spec_strs

        up_items, up_spec = _collect_dir(True)
        dn_items, dn_spec = _collect_dir(False)

        degs = [int(np.abs(self.Y_all[i]).sum()) for i in idxs]
        lines = [f"### {title}"]
        lines.extend(subtitle_lines)
        lines.append(
            f"- **Empirical DEG Scale across {n_obs} Run(s):** median {int(np.median(degs))} DEGs "
            f"(min {min(degs)}, max {max(degs)}; total passing consensus: {len(up_items)} UP / {len(dn_items)} DOWN; "
            "`*` marks genes enriched >= +18% ABOVE each source cell line's own backdrop)."
        )
        if query_dose is not None:
            dose_cnt = Counter(self.train_doses[i] for i in idxs)
            d_summary = ", ".join(f"{d:g} uM x{c}" for d, c in sorted(dose_cnt.items()))
            lines.append(
                f"- **Dose Alignment (query={query_dose:g} uM):** {len(same_dose_idxs)}/{n_obs} runs match exact dose "
                f"(database doses: {d_summary}; note: same-dose cross-CL concordance is ~2.2x stronger than cross-dose)."
            )

        if same_dose_idxs and len(same_dose_idxs) < n_obs:
            Ysd = self.Y_all[same_dose_idxs]
            Lsd = self.LFC_all[same_dose_idxs]
            n_sd = len(same_dose_idxs)
            bgu_sd = np.stack([self.cl_stats[self.train_cls[i]]["f_up"] for i in same_dose_idxs], axis=0)
            bgd_sd = np.stack([self.cl_stats[self.train_cls[i]]["f_dn"] for i in same_dose_idxs], axis=0)
            eu_sd = ((Ysd > 0).astype(np.float64) - bgu_sd).mean(axis=0)
            ed_sd = ((Ysd < 0).astype(np.float64) - bgd_sd).mean(axis=0)
            ku_sd, kd_sd = (Ysd > 0).sum(0), (Ysd < 0).sum(0)
            mlu_sd = (np.abs(Lsd) * (Ysd > 0)).sum(0) / np.maximum(ku_sd, 1)
            mld_sd = (np.abs(Lsd) * (Ysd < 0)).sum(0) / np.maximum(kd_sd, 1)
            mk_sd = 1 if n_sd <= 2 else max(2, math.ceil(0.35 * n_sd))
            sd_u = np.where((ku_sd >= mk_sd) & (ku_sd > kd_sd * 1.8) & (eu_sd >= 0.20))[0]
            sd_u = sd_u[np.argsort(-(eu_sd[sd_u] * (1 + 0.3 * np.log1p(mlu_sd[sd_u]))))][:60]
            sd_d = np.where((kd_sd >= mk_sd) & (kd_sd > ku_sd * 1.8) & (ed_sd >= 0.20))[0]
            sd_d = sd_d[np.argsort(-(ed_sd[sd_d] * (1 + 0.3 * np.log1p(mld_sd[sd_d]))))][:60]
            if len(sd_u) or len(sd_d):
                lines.append(
                    f"- **Same-Dose ({query_dose:g} uM, n={n_sd}) Specific Excess UP:** "
                    f"{', '.join(self.vocab[int(j)] for j in sd_u) or '(none)'}"
                )
                lines.append(
                    f"- **Same-Dose ({query_dose:g} uM, n={n_sd}) Specific Excess DOWN:** "
                    f"{', '.join(self.vocab[int(j)] for j in sd_d) or '(none)'}"
                )

        lines.append("- **True Drug/MoA-Specific Excess UP (strictly ABOVE each source CL's own backdrop):**")
        lines.append(f"  {', '.join(up_spec) or '(none)'}")
        lines.append("- **True Drug/MoA-Specific Excess DOWN (strictly ABOVE each source CL's own backdrop):**")
        lines.append(f"  {', '.join(dn_spec) or '(none)'}")
        lines.append("- **Full Consensus UP (uncapped, sorted by support & |log2FC|):**")
        lines.extend(_format_tiered_gene_list(up_items, n_obs))
        lines.append("- **Full Consensus DOWN (uncapped, sorted by support & |log2FC|):**")
        lines.extend(_format_tiered_gene_list(dn_items, n_obs))
        if contested_strs:
            lines.append(f"- **Contested / Sign-Conflict Genes across Runs:** {', '.join(contested_strs)}")
        return "\n".join(lines)

    def build_tier0_opening(self, query_cl: str, query_drug: str, query_dose: float | None) -> tuple[str, dict[str, Any]]:
        """Attach exact same-drug cross-cell-line training records if present."""
        qd = query_drug.strip()
        canon = self.resolve_drug_name(qd, exact_only=True)
        t0_idxs = self._safe_rows_for_drug(canon, query_cl, qd) if canon else []

        meta = {
            "has_tier0": len(t0_idxs) > 0,
            "n_tier0": len(t0_idxs),
            "tier0_cls": [self.train_cls[i] for i in t0_idxs],
            "query_cl_is_train": query_cl in self.train_cl_set,
        }

        if not t0_idxs:
            txt = (
                f"### Cross-Cell-Line Database Check (`{qd}`)\n"
                f"- **0 direct training records found** for exact drug `{qd}` in the N={self.N} training database "
                "(this is an **unseen drug**). Use your pharmacology knowledge and the training drug index "
                "to query any similar-MoA drugs, contrastive drugs, or training cell-line backdrops you need."
            )
            return txt, meta

        run_desc = ", ".join(
            f"{self.train_cls[i]}@{self.train_doses[i]:g}uM({int(np.abs(self.Y_all[i]).sum())}g)"
            for i in t0_idxs
        )
        block = self._summarize_drug_rows_uncapped(
            t0_idxs,
            query_dose=query_dose,
            title=f"Same-Drug Cross-Cell-Line Records (`{canon}`, {len(t0_idxs)} training CL run(s))",
            subtitle_lines=[f"- **Observed Training Runs:** {run_desc}"],
        )
        return block, meta

    def query_similar_experiments(
        self,
        names: list[str],
        *,
        exclude_cl: str,
        exclude_drug: str,
        query_dose: float | None = None,
    ) -> str:
        ex_dl = exclude_drug.strip().lower()
        matched_drugs: list[str] = []
        not_found: list[str] = []
        seen: set[str] = set()
        idxs: list[int] = []

        for raw in names:
            canon = self.resolve_drug_name(raw, exact_only=False)
            if not canon:
                if str(raw).strip():
                    not_found.append(str(raw).strip())
                continue
            if canon.lower() == ex_dl or canon.lower() in seen:
                continue
            rows = self._safe_rows_for_drug(canon, exclude_cl, exclude_drug)
            if not rows:
                not_found.append(str(raw).strip())
                continue
            seen.add(canon.lower())
            matched_drugs.append(canon)
            idxs.extend(rows)

        if not idxs:
            return (
                f"No matching training database records found for requested drugs: {', '.join(names)}. "
                "Check exact drug names in the training drug index."
            )

        same_cl_idxs = [i for i in idxs if self.train_cls[i] == exclude_cl]
        drug_desc = ", ".join(
            f"{dn}({len([i for i in idxs if self.train_drugs[i] == dn])} CLs)" for dn in matched_drugs
        )
        sub = [f"- **Aggregated Peer Drugs ({len(matched_drugs)} drugs / {len(idxs)} profiles):** {drug_desc}"]
        if same_cl_idxs:
            sd_str = ", ".join(
                f"{self.train_drugs[i]}@{self.train_doses[i]:g}uM({int(np.abs(self.Y_all[i]).sum())}g)"
                for i in same_cl_idxs
            )
            sub.append(f"- **Same-CL (`{exclude_cl}`) Peer Runs Included:** {sd_str}")
        if not_found:
            sub.append(f"- **Not in Training Database (ignored):** {', '.join(not_found)}")

        same_cl_block = ""
        if same_cl_idxs:
            same_cl_block = (
                self._summarize_drug_rows_uncapped(
                    same_cl_idxs,
                    query_dose=query_dose,
                    title=f"SAME-CELL-LINE (`{exclude_cl}`) Peer Subset ({len(same_cl_idxs)} run(s))",
                    subtitle_lines=[
                        f"- **Runs in `{exclude_cl}`:** "
                        + ", ".join(
                            f"{self.train_drugs[i]}@{self.train_doses[i]:g}uM({int(np.abs(self.Y_all[i]).sum())}g)"
                            for i in same_cl_idxs
                        )
                    ],
                )
                + "\n\n---\n\n"
            )

        pan_block = self._summarize_drug_rows_uncapped(
            idxs,
            query_dose=query_dose,
            title=f"All-CL Aggregated Peer Drug Records ({len(matched_drugs)} drugs / {len(idxs)} runs)",
            subtitle_lines=sub,
        )
        return same_cl_block + pan_block

    def query_individual_experiments(
        self,
        names: list[str],
        *,
        exclude_cl: str,
        exclude_drug: str,
        query_dose: float | None = None,
        purpose: str = "",
        cell_lines: list[str] | None = None,
    ) -> str:
        sections: list[str] = []
        if purpose:
            sections.append(f"**Query Purpose:** {purpose}")
        cl_filter = {c.strip().lower() for c in (cell_lines or []) if c.strip()}
        not_found: list[str] = []
        seen: set[str] = set()

        for raw in names:
            canon = self.resolve_drug_name(raw, exact_only=False)
            if not canon or canon.lower() in seen:
                if not canon and str(raw).strip():
                    not_found.append(str(raw).strip())
                continue
            rows = self._safe_rows_for_drug(canon, exclude_cl, exclude_drug)
            if cl_filter:
                sub_rows = [i for i in rows if self.train_cls[i].lower() in cl_filter]
                if sub_rows:
                    rows = sub_rows
            if not rows:
                not_found.append(str(raw).strip())
                continue
            seen.add(canon.lower())
            run_desc = ", ".join(
                f"{self.train_cls[i]}@{self.train_doses[i]:g}uM({int(np.abs(self.Y_all[i]).sum())}g)"
                for i in rows
            )
            sections.append(
                self._summarize_drug_rows_uncapped(
                    rows,
                    query_dose=query_dose,
                    title=f"Individual Drug Record: `{canon}` ({len(rows)} run(s))",
                    subtitle_lines=[f"- **Runs:** {run_desc}"],
                )
            )

        if not_found:
            sections.append(f"- **Not in Training Database:** {', '.join(not_found)}")
        return "\n\n".join(sections) if sections else "No matching individual drug records found."

    def query_backdrop(self, scope: str) -> str:
        """Return empirical drug-response DEG frequency backdrop for a training cell line or Pan-Tahoe."""
        raw = str(scope or "").strip()
        key_low = raw.lower().replace("_", "-").replace(" ", "")

        chosen_label = ""
        st: dict[str, Any] | None = None
        min_thr = 0.15

        for cl in self.train_cl_names:
            if key_low == cl.lower().replace(" ", ""):
                chosen_label = f"Training Cell Line `{cl}` (Tahoe-100M)"
                st = self.cl_stats[cl]
                break
        if st is None and ("pan" in key_low or "tahoe" in key_low or "all" in key_low):
            chosen_label = f"Pan-Tahoe Across All {len(self.train_cl_names)} Training Cell Lines"
            st = self.pan_stats

        if st is None:
            avail = ", ".join(self.train_cl_names + ["Pan-Tahoe"])
            return (
                f"Scope `{raw}` is not a training cell line (unseen test cell lines such as A549 and HT-29 have no "
                "training backdrop by design — select homologous training cell line(s) or Pan-Tahoe). "
                f"Available training scopes: {avail}."
            )

        fu, fd, ml = st["f_up"], st["f_dn"], st["mean_abs_lfc"]

        def _extract(f_dom: np.ndarray, f_opp: np.ndarray) -> list[tuple[str, float, float]]:
            cand = (f_dom >= min_thr) & (f_dom > 1.8 * f_opp)
            ci = np.where(cand)[0]
            order = ci[np.lexsort((-ml[ci], -f_dom[ci]))]
            return [
                (
                    f"{self.vocab[int(j)]}*" if self.f_any[int(j)] < 0.10 else self.vocab[int(j)],
                    float(f_dom[int(j)]),
                    float(ml[int(j)]),
                )
                for j in order
            ]

        up_b = _extract(fu, fd)
        dn_b = _extract(fd, fu)
        lines = [
            f"### Empirical Drug-Response Backdrop — {chosen_label}",
            f"- **Training Basis:** N={st['n']} drug profiles | Median DEG scale: {st['med_deg']} (IQR {st['p25_deg']}–{st['p75_deg']}).",
            f"- **Completeness Note:** Full frequency table (threshold >= {int(min_thr*100)}%, directional ratio > 1.8x; `*` marks cell-line-specific recurrent genes with global pan-Tahoe freq < 10%).",
            f"- **Recurrent Backdrop UP ({len(up_b)} genes):**",
        ]
        lines.extend(_format_tiered_gene_list(up_b, st["n"], is_freq_mode=True))
        lines.append(f"- **Recurrent Backdrop DOWN ({len(dn_b)} genes):**")
        lines.extend(_format_tiered_gene_list(dn_b, st["n"], is_freq_mode=True))
        return "\n".join(lines)
