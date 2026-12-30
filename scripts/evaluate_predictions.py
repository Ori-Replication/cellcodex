#!/usr/bin/env python3
"""Evaluate CellCodex predictions across all 960 held-out perturbations (560 gene + 400 drug).

Reproduces every CellCodex benchmark metric and tool-use telemetry statistic reported in the paper
directly from the saved prediction JSONL files in `results/gene560/` and `results/drug400/`.
"""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cellcodex.data_utils import load_gene_freq, load_jsonl, sample_key
from cellcodex.metrics import evaluate_suite

GENE_SUITES = ("test_hct116_160", "ood_rpe1_200", "ood_jurkat_200")
DRUG_SUITES = ("drug_unseen_200", "drug_ood_cl_200")


def load_preds_map(path: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    if not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        sk = r.get("sample_key") or sample_key(r)
        if r.get("api_ok", True):
            out[sk] = r
    return out


def summarize_telemetry(records: list[dict[str, Any]]) -> dict[str, Any]:
    n = max(len(records), 1)
    turns = [int(r.get("n_turns") or 0) for r in records]
    tool_counts: Counter[str] = Counter()
    for r in records:
        for t in r.get("tool_trace", []):
            name = str(t.get("tool") or "")
            if name and name != "submit_prediction" and not name.endswith("_blocked_final_turn"):
                tool_counts[name] += 1
    total_lookups = sum(tool_counts.values())
    return {
        "n_queries": len(records),
        "mean_rounds": float(np.mean(turns)) if turns else 0.0,
        "early_stop_pct": float(100.0 * sum(1 for x in turns if x <= 2) / n),
        "mean_lookups": float(total_lookups / n),
        "by_tool_mean": {k: float(v / n) for k, v in sorted(tool_counts.items())},
    }


def evaluate_gene(gene_data_dir: Path, gene_pred_dir: Path, gene_freq_path: Path) -> dict[str, Any]:
    gene_freq, _ = load_gene_freq(gene_freq_path)
    per_suite: dict[str, Any] = {}
    capped_size_corrs: list[float] = []
    all_pred_recs: list[dict[str, Any]] = []

    for s in GENE_SUITES:
        rows = load_jsonl(gene_data_dir / f"{s}.jsonl")
        pm = load_preds_map(gene_pred_dir / f"{s}_preds.jsonl")
        all_pred_recs.extend(pm[sample_key(r)] for r in rows if sample_key(r) in pm)
        per_suite[s] = evaluate_suite(rows, pm, gene_freq, is_gene=True)
        capped = evaluate_suite(rows, pm, gene_freq, is_gene=True, max_genes_cap=1200)
        capped_size_corrs.append(capped["size_corr"])

    macro = {
        k: float(np.mean([per_suite[s][k] for s in GENE_SUITES]))
        for k in ("dir_f1", "idf_f1", "spec_f1", "true_spec_f1", "p20", "dir_acc", "n_pred", "cent_pds", "size_corr")
    }
    macro["size_corr_cap1200"] = float(np.mean(capped_size_corrs))
    for uk in ("dir_f1", "spec_f1", "true_spec_f1", "p20", "cent_pds"):
        macro[f"unseen_{uk}"] = float(np.mean([per_suite[s]["unseen"][uk] for s in GENE_SUITES]))

    return {
        "macro": macro,
        "per_suite": per_suite,
        "telemetry": summarize_telemetry(all_pred_recs),
    }


def evaluate_drug(drug_data_dir: Path, drug_pred_dir: Path, drug_freq_path: Path) -> dict[str, Any]:
    drug_freq, _ = load_gene_freq(drug_freq_path)
    per_suite: dict[str, Any] = {}
    capped_size_corrs: list[float] = []
    all_pred_recs: list[dict[str, Any]] = []

    for s in DRUG_SUITES:
        rows = load_jsonl(drug_data_dir / f"{s}.jsonl")
        pm = load_preds_map(drug_pred_dir / f"{s}_preds.jsonl")
        all_pred_recs.extend(pm[sample_key(r)] for r in rows if sample_key(r) in pm)
        per_suite[s] = evaluate_suite(rows, pm, drug_freq, is_gene=False)
        capped = evaluate_suite(rows, pm, drug_freq, is_gene=False, max_genes_cap=1200)
        capped_size_corrs.append(capped["size_corr"])

    macro = {
        k: float(np.mean([per_suite[s][k] for s in DRUG_SUITES]))
        for k in ("dir_f1", "idf_f1", "spec_f1", "true_spec_f1", "p20", "dir_acc", "n_pred", "cent_pds", "size_corr")
    }
    macro["size_corr_cap1200"] = float(np.mean(capped_size_corrs))
    macro["unseen_drug_within_cl_pds"] = per_suite["drug_unseen_200"]["within_cl_cent_pds"]

    return {
        "macro": macro,
        "per_suite": per_suite,
        "telemetry": summarize_telemetry(all_pred_recs),
    }


def format_gene_report(res: dict[str, Any]) -> str:
    m = res["macro"]
    t = res["telemetry"]
    lines = [
        "# CellCodex Genetic Benchmark Report (560 Held-Out CRISPRi Perturbations)",
        "",
        "## Three-Suite Macro Summary",
        "",
        "| Suite | N | Dir-F1 | IDF-F1 | SpecF1 | P@20 | DirAcc | Cent-PDS | Size-Corr | Unseen F1 | Unseen Spec | Unseen TrueSp | Unseen P@20 | Unseen PDS |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for s in GENE_SUITES:
        d = res["per_suite"][s]
        u = d["unseen"]
        lines.append(
            f"| `{s}` | {d['n']} | {d['dir_f1']:.2f} | {d['idf_f1']:.2f} | {d['spec_f1']:.2f} | {d['p20']:.2f} | "
            f"{d['dir_acc']:.1f}% | {d['cent_pds']:.3f} | {d['size_corr']:.3f} | {u['dir_f1']:.2f} | "
            f"{u['spec_f1']:.2f} | {u['true_spec_f1']:.2f} | {u['p20']:.1f} | {u['cent_pds']:.3f} |"
        )
    lines.append(
        f"| **Macro Average** | **560** | **{m['dir_f1']:.2f}** | **{m['idf_f1']:.2f}** | **{m['spec_f1']:.2f}** | "
        f"**{m['p20']:.2f}** | **{m['dir_acc']:.1f}%** | **{m['cent_pds']:.3f}** | **{m['size_corr']:.3f}** | "
        f"**{m['unseen_dir_f1']:.2f}** | **{m['unseen_spec_f1']:.2f}** | **{m['unseen_true_spec_f1']:.2f}** | "
        f"**{m['unseen_p20']:.1f}** | **{m['unseen_cent_pds']:.3f}** |"
    )
    lines.extend(
        [
            "",
            f"- 1,200-gene capped Size-Corr (three-suite macro): **{m['size_corr_cap1200']:.3f}**",
            f"- Tool-use telemetry: mean **{t['mean_rounds']:.2f}** rounds, **{t['mean_lookups']:.2f}** retrieval calls/query, **{t['early_stop_pct']:.1f}%** early stop (<=2 rounds).",
            "",
        ]
    )
    return "\n".join(lines)


def format_drug_report(res: dict[str, Any]) -> str:
    m = res["macro"]
    t = res["telemetry"]
    lines = [
        "# CellCodex Chemical Benchmark Report (400 Held-Out Tahoe-100M Drug Screens)",
        "",
        "## Two-Suite Macro Summary",
        "",
        "| Suite | N | Dir-F1 | IDF-F1 | SpecF1 | P@20 | DirAcc | Cent-PDS | Within-CL PDS | Size-Corr | Mean Pred DEGs |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for s in DRUG_SUITES:
        d = res["per_suite"][s]
        lines.append(
            f"| `{s}` | {d['n']} | {d['dir_f1']:.2f} | {d['idf_f1']:.2f} | {d['spec_f1']:.2f} | {d['p20']:.2f} | "
            f"{d['dir_acc']:.1f}% | {d['cent_pds']:.3f} | {d['within_cl_cent_pds']:.3f} | {d['size_corr']:.3f} | {d['n_pred']:.1f} |"
        )
    lines.append(
        f"| **Macro Average** | **400** | **{m['dir_f1']:.2f}** | **{m['idf_f1']:.2f}** | **{m['spec_f1']:.2f}** | "
        f"**{m['p20']:.2f}** | **{m['dir_acc']:.1f}%** | **{m['cent_pds']:.3f}** | — | **{m['size_corr']:.3f}** | **{m['n_pred']:.1f}** |"
    )
    lines.extend(
        [
            "",
            "## Per-Cell-Line Breakdown",
            "",
            "| Cell Line | Split | Dir-F1 | SpecF1 | P@20 | Mean Pred DEGs |",
            "|---|---|---:|---:|---:|---:|",
        ]
    )
    for s, split_lbl in (("drug_unseen_200", "Unseen Drugs (Train CL)"), ("drug_ood_cl_200", "Held-Out CL")):
        for cl, cd in res["per_suite"][s]["by_cell_line"].items():
            lines.append(
                f"| `{cl}` | {split_lbl} | {cd['dir_f1']:.2f} | {cd['spec_f1']:.2f} | {cd['p20']:.1f} | {cd['n_pred']:.1f} |"
            )
    lines.extend(
        [
            "",
            f"- 1,200-gene capped Size-Corr (two-suite macro): **{m['size_corr_cap1200']:.3f}**",
            f"- Within-CL Cent-PDS on `drug_unseen_200`: **{m['unseen_drug_within_cl_pds']:.3f}**",
            f"- Tool-use telemetry: mean **{t['mean_rounds']:.2f}** rounds, **{t['mean_lookups']:.2f}** retrieval calls/query, **{t['early_stop_pct']:.1f}%** early stop (<=2 rounds).",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description="Evaluate saved CellCodex predictions across all 960 held-out perturbations.")
    ap.add_argument("--gene-pred-dir", type=Path, default=ROOT / "results/gene560")
    ap.add_argument("--drug-pred-dir", type=Path, default=ROOT / "results/drug400")
    ap.add_argument("--write-reports", action="store_true", help="Write clean markdown reports into pred directories")
    args = ap.parse_args()

    gene_res = evaluate_gene(
        ROOT / "data/gene_benchmark",
        args.gene_pred_dir,
        ROOT / "data/metadata/gene_deg_freq.json",
    )
    drug_res = evaluate_drug(
        ROOT / "data/drug_benchmark",
        args.drug_pred_dir,
        ROOT / "data/metadata/drug_deg_freq.json",
    )

    gene_md = format_gene_report(gene_res)
    drug_md = format_drug_report(drug_res)
    print(gene_md)
    print(drug_md)

    if args.write_reports:
        (args.gene_pred_dir / "report.md").write_text(gene_md, encoding="utf-8")
        (args.drug_pred_dir / "report.md").write_text(drug_md, encoding="utf-8")
        print(f"Wrote reports to {args.gene_pred_dir / 'report.md'} and {args.drug_pred_dir / 'report.md'}")


if __name__ == "__main__":
    main()
