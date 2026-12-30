#!/usr/bin/env python3
"""Run and evaluate CellCodex on the 400-perturbation Tahoe-100M chemical benchmark."""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cellcodex.agent_runner import build_agent_instructions, run_single_agent_query
from cellcodex.api_client import make_async_openai_client, resolve_default_model
from cellcodex.archive_engine import DrugArchiveEngine
from cellcodex.data_utils import load_jsonl, sample_key
from cellcodex.handbook_store import HandbookStore
from scripts.evaluate_predictions import DRUG_SUITES, evaluate_drug, format_drug_report, load_preds_map


async def run_suite(
    rows: list[dict[str, Any]],
    *,
    suite_name: str,
    archive: DrugArchiveEngine,
    handbook: HandbookStore,
    instructions: str,
    pred_path: Path,
    model_name: str,
    reasoning_effort: str | None,
    concurrency: int,
    max_turns: int,
) -> dict[str, dict[str, Any]]:
    pred_path.parent.mkdir(parents=True, exist_ok=True)
    existing = load_preds_map(pred_path)
    todo = [r for r in rows if sample_key(r) not in existing]
    print(f"[Drug400/{suite_name}] {len(existing)}/{len(rows)} cached, {len(todo)} to run (concurrency={concurrency})", flush=True)
    if not todo:
        return existing

    client, http_client = make_async_openai_client()
    sem = asyncio.Semaphore(concurrency)
    write_lock = asyncio.Lock()
    done = 0
    t0 = time.time()

    async def _worker(r: dict[str, Any]) -> None:
        nonlocal done
        async with sem:
            rec = await run_single_agent_query(
                r,
                modality="drug_tahoe100m",
                archive=archive,
                handbook=handbook,
                instructions=instructions,
                openai_client=client,
                model_name=model_name,
                reasoning_effort=reasoning_effort,
                max_turns=max_turns,
            )
        async with write_lock:
            if rec.get("api_ok"):
                existing[rec["sample_key"]] = rec
            with pred_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            done += 1
            if done % 5 == 0 or done == len(todo) or not rec["api_ok"]:
                n_pred = len(rec["pred_up"]) + len(rec["pred_down"])
                elapsed = (time.time() - t0) / 60.0
                print(
                    f"  [{suite_name}] {done:3d}/{len(todo)} ({elapsed:5.1f}m) | "
                    f"{rec['cell_line']}|{rec['drug_name'][:18]:18s} ok={rec['api_ok']} rounds={rec['n_turns']} "
                    f"pred={n_pred:4d} ({rec['latency_sec']:.1f}s)",
                    flush=True,
                )

    try:
        await asyncio.gather(*[_worker(r) for r in todo])
    finally:
        await http_client.aclose()
    return existing


def main() -> None:
    ap = argparse.ArgumentParser(description="Run CellCodex on the 400-perturbation Tahoe-100M drug benchmark.")
    ap.add_argument("--suites", type=str, default=",".join(DRUG_SUITES), help="Comma-separated suites to run")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "results/drug400")
    ap.add_argument("--handbook-dir", type=Path, default=ROOT / "handbooks/drug")
    ap.add_argument("--archive-path", type=Path, default=ROOT / "data/archives/drug_train_n1744.npz")
    ap.add_argument("--model", type=str, default=resolve_default_model())
    ap.add_argument("--reasoning-effort", type=str, default="medium")
    ap.add_argument("--concurrency", type=int, default=4)
    ap.add_argument("--max-turns", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="Optional cap on queries per suite for smoke tests")
    ap.add_argument("--eval-only", action="store_true", help="Skip inference and evaluate existing predictions")
    args = ap.parse_args()

    suites = [s.strip() for s in args.suites.split(",") if s.strip()]
    if not args.eval_only:
        archive = DrugArchiveEngine("1744", archive_path=args.archive_path)
        handbook = HandbookStore(args.handbook_dir)
        instructions = build_agent_instructions(modality="drug_tahoe100m", handbook=handbook, archive=archive)
        print(f"[Drug400] System prompt: {len(instructions):,} chars (~{len(instructions) // 4:,} tokens)", flush=True)
        for s in suites:
            rows = load_jsonl(ROOT / "data/drug_benchmark" / f"{s}.jsonl")
            if args.limit > 0:
                rows = rows[: args.limit]
            asyncio.run(
                run_suite(
                    rows,
                    suite_name=s,
                    archive=archive,
                    handbook=handbook,
                    instructions=instructions,
                    pred_path=args.out_dir / f"{s}_preds.jsonl",
                    model_name=args.model,
                    reasoning_effort=args.reasoning_effort or None,
                    concurrency=args.concurrency,
                    max_turns=args.max_turns,
                )
            )

    res = evaluate_drug(ROOT / "data/drug_benchmark", args.out_dir, ROOT / "data/metadata/drug_deg_freq.json")
    md = format_drug_report(res)
    print("\n" + md)
    (args.out_dir / "report.md").write_text(md, encoding="utf-8")


if __name__ == "__main__":
    main()
