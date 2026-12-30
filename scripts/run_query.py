#!/usr/bin/env python3
"""Run CellCodex on a single genetic (CRISPRi) or chemical (Tahoe-100M) perturbation query.

Examples:
    python scripts/run_query.py --modality gene --cell-line Jurkat --target TMEM258
    python scripts/run_query.py --modality drug --cell-line HT-29 --drug Panobinostat --dose 5.0
"""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cellcodex.agent_runner import build_agent_instructions, run_single_agent_query
from cellcodex.api_client import make_async_openai_client, resolve_default_model
from cellcodex.archive_engine import DrugArchiveEngine, GeneArchiveEngine
from cellcodex.handbook_store import HandbookStore


async def _run(args: argparse.Namespace) -> dict:
    is_gene = args.modality == "gene"
    modality = "gene_crispri" if is_gene else "drug_tahoe100m"
    archive = GeneArchiveEngine("1849") if is_gene else DrugArchiveEngine("1744")
    handbook = HandbookStore(ROOT / "handbooks" / ("gene" if is_gene else "drug"))
    instructions = build_agent_instructions(modality=modality, handbook=handbook, archive=archive)

    if is_gene:
        if not args.target:
            raise SystemExit("--target is required when --modality=gene")
        row = {
            "modality": "gene_crispri",
            "cell_line": args.cell_line,
            "gene_target": args.target.strip().upper(),
            "assay_source": args.assay or "single-cell CRISPRi Perturb-seq",
        }
    else:
        if not args.drug:
            raise SystemExit("--drug is required when --modality=drug")
        row = {
            "modality": "drug_small_molecule",
            "cell_line": args.cell_line,
            "drug_name": args.drug.strip(),
            "dose": args.dose,
            "assay_source": args.assay or "Tahoe-100M single-cell drug screen",
        }

    client, http_client = make_async_openai_client()
    try:
        return await run_single_agent_query(
            row,
            modality=modality,
            archive=archive,
            handbook=handbook,
            instructions=instructions,
            openai_client=client,
            model_name=args.model,
            reasoning_effort=args.reasoning_effort or None,
            max_turns=args.max_turns,
        )
    finally:
        await http_client.aclose()


def main() -> None:
    ap = argparse.ArgumentParser(description="Run CellCodex on a single perturbation query.")
    ap.add_argument("--modality", choices=("gene", "drug"), required=True)
    ap.add_argument("--cell-line", required=True, help="Target human cell line (e.g., Jurkat, RPE1, HT-29, A549)")
    ap.add_argument("--target", type=str, default="", help="CRISPRi target HGNC gene symbol (for --modality gene)")
    ap.add_argument("--drug", type=str, default="", help="Small-molecule compound name (for --modality drug)")
    ap.add_argument("--dose", type=float, default=5.0, help="Compound concentration in uM (for --modality drug)")
    ap.add_argument("--assay", type=str, default="", help="Optional assay platform description")
    ap.add_argument("--model", type=str, default=resolve_default_model(), help="OpenAI-compatible model name")
    ap.add_argument("--reasoning-effort", type=str, default="medium", help="Optional reasoning_effort (low/medium/high or empty)")
    ap.add_argument("--max-turns", type=int, default=3, help="Maximum tool-use rounds (default: 3)")
    ap.add_argument("--output", type=str, default="", help="Optional JSON output path")
    args = ap.parse_args()

    res = asyncio.run(_run(args))
    print(f"Status: ok={res['api_ok']} | rounds={res['n_turns']} | latency={res['latency_sec']:.1f}s")
    print(f"Predicted DEGs: {len(res['pred_up'])} upregulated, {len(res['pred_down'])} downregulated")
    print("Tool trace:")
    for step in res.get("tool_trace", []):
        print(f"  - {step}")
    print(f"Top 15 Upregulated  : {', '.join(res['pred_up'][:15])}")
    print(f"Top 15 Downregulated: {', '.join(res['pred_down'][:15])}")
    if args.output:
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Saved full result to {out_p}")


if __name__ == "__main__":
    main()
