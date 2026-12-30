#!/usr/bin/env python3
"""Stage-1 Iterative Predict -> Diagnose -> Reflect -> Consolidate runner.

Executes sequential rounds of 40 disjoint training perturbations (6 rounds = 240 targets on genetics;
4 rounds = 160 drug profiles on Tahoe-100M):
  1. Forward prediction using only the current handbook chapters.
  2. Ground-truth audit (hits, misses, false positives, sign flips).
  3. Per-perturbation batched reflection with 0-10 confidence gating.
  4. Chapter consolidation / modular chapter updates to build the foundational chapters.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cellcodex.api_client import QuotaExhaustedError, resolve_api_credentials, resolve_default_model
from cellcodex.data_utils import load_gene_freq, load_jsonl, sample_key
from cellcodex.metrics import parse_gt_json
from cellcodex.reflection.chapter_library import (
    ChapterLibrary,
    split_flat_textbook_into_library,
    update_chapter_library,
)
from cellcodex.reflection.consolidator import consolidate_textbook
from cellcodex.reflection.diagnostics import build_perturbation_reflection_tasks
from cellcodex.reflection.pipeline import run_forward_inference
from cellcodex.reflection.reflector import run_gene_batched_reflection


def run_reflection_rounds(
    *,
    modality: str,
    n_rounds: int,
    data_dir: Path,
    freq_path: Path,
    out_dir: Path,
    base_url: str,
    api_key: str,
    model: str,
    min_confidence: int = 7,
    forward_effort: str = "high",
    reflect_effort: str = "high",
    consolidate_effort: str = "high",
    max_workers: int = 4,
    top_k_chapters: int = 3,
) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    gene_freq, n_ref_docs = load_gene_freq(freq_path)
    library: ChapterLibrary | None = None
    flat_textbook: str | None = None

    for r_idx in range(1, n_rounds + 1):
        train_path = data_dir / f"train_r{r_idx}_40.jsonl"
        if not train_path.exists():
            raise FileNotFoundError(f"Training split missing: {train_path}")
        train_rows = load_jsonl(train_path)
        print(f"\n=== [{modality}] Stage-1 Reflection Round {r_idx}/{n_rounds} ({len(train_rows)} screens) ===", flush=True)

        # 1. Forward prediction using current handbook state
        resolver = None
        if library is not None:
            route_map = library.route_rows(
                train_rows,
                cache_path=out_dir / f"round{r_idx}_routes.json",
                base_url=base_url,
                api_key=api_key,
                model=model,
                top_k=top_k_chapters,
            )
            resolver = lambda row, _rm=route_map, _lib=library: _lib.assemble_context_for_row(row, _rm)

        preds, fwd_metrics = run_forward_inference(
            rows=train_rows,
            gene_freq=gene_freq,
            n_ref_docs=n_ref_docs,
            out_path=out_dir / f"round{r_idx}_forward_preds.jsonl",
            base_url=base_url,
            api_key=api_key,
            model=model,
            textbook=None if resolver is not None else flat_textbook,
            textbook_resolver=resolver,
            prompt_mode="clean",
            reasoning_effort=forward_effort or None,
            max_workers=max_workers,
            label=f"{modality}_r{r_idx}",
        )
        print(f"  [Round {r_idx} Forward] Dir-F1={fwd_metrics['overall']['dir_f1_x100']:.2f}, SpecF1={fwd_metrics['overall']['spec_f1_x100']:.2f}", flush=True)

        # 2. Diagnose errors and build per-perturbation reflection tasks
        pred_by_key = {p["sample_key"]: p for p in preds}
        tasks: list[dict[str, Any]] = []
        for idx_s, row in enumerate(train_rows, 1):
            pr = pred_by_key.get(sample_key(row))
            if not pr:
                continue
            gu, gd = parse_gt_json(row["ground_truth_json"])
            tasks.extend(
                build_perturbation_reflection_tasks(
                    sample_id=f"S{idx_s:02d}",
                    row=row,
                    pred_up=pr["pred_up"],
                    pred_down=pr["pred_down"],
                    gt_up=gu,
                    gt_down=gd,
                    thinking_text=pr.get("thinking_text", ""),
                    gene_freq=gene_freq,
                    small_chunk=25,
                    max_chunk=50,
                    bg_ratio=0.35,
                )
            )
        (out_dir / f"round{r_idx}_diagnostics.json").write_text(
            json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8"
        )

        # 3. Generate per-perturbation reflections
        accepted, r_stats = run_gene_batched_reflection(
            reflection_tasks=tasks,
            round_idx=r_idx,
            out_dir=out_dir,
            base_url=base_url,
            api_key=api_key,
            model=model,
            min_confidence=min_confidence,
            reasoning_effort=reflect_effort or None,
            max_workers=max_workers,
            max_entries_per_sample=0,
        )
        print(f"  [Round {r_idx} Reflect] Accepted {len(accepted)} reflections ({r_stats})", flush=True)

        # 4. Consolidate reflections into foundational chapters
        if r_idx == 1:
            tb_path = out_dir / "textbook_r1.md"
            if not tb_path.exists():
                tb_text, _ = consolidate_textbook(
                    accepted_entries=accepted,
                    prev_textbook=None,
                    round_idx=1,
                    out_dir=out_dir,
                    base_url=base_url,
                    api_key=api_key,
                    model=model,
                    reasoning_effort=consolidate_effort or None,
                    max_workers=max_workers,
                )
                tb_path.write_text(tb_text, encoding="utf-8")
            flat_textbook = tb_path.read_text(encoding="utf-8")
            lib_dir = out_dir / "library_r1"
            if not (lib_dir / "manifest.json").exists():
                split_flat_textbook_into_library(tb_path, lib_dir, n_core_chapters=2)
            library = ChapterLibrary(lib_dir)
        else:
            next_lib_dir = out_dir / f"library_r{r_idx}"
            if not (next_lib_dir / "manifest.json").exists():
                assert library is not None
                update_chapter_library(
                    prev_library=library,
                    new_entries=accepted,
                    round_idx=r_idx,
                    out_library_dir=next_lib_dir,
                    work_dir=out_dir / f"work_r{r_idx}",
                    base_url=base_url,
                    api_key=api_key,
                    model=model,
                    reasoning_effort=consolidate_effort or None,
                    max_workers=max_workers,
                )
            library = ChapterLibrary(next_lib_dir)

    final_dir = out_dir / f"library_r{n_rounds}"
    print(f"\nStage-1 reflection complete! Foundational chapter library saved to {final_dir}", flush=True)
    return final_dir


def main() -> None:
    ap = argparse.ArgumentParser(description="Run Stage-1 iterative Predict-Diagnose-Reflect handbook compilation.")
    ap.add_argument("--modality", choices=("gene", "drug"), required=True)
    ap.add_argument("--rounds", type=int, default=0, help="Number of rounds (default: 6 for gene, 4 for drug)")
    ap.add_argument("--out-dir", type=Path, default=None, help="Output directory (default: work/reflection_<modality>)")
    ap.add_argument("--model", type=str, default=resolve_default_model())
    ap.add_argument("--min-confidence", type=int, default=7)
    ap.add_argument("--max-workers", type=int, default=4)
    ap.add_argument("--effort", type=str, default="high")
    args = ap.parse_args()

    is_gene = args.modality == "gene"
    n_rounds = args.rounds or (6 if is_gene else 4)
    data_dir = ROOT / "data" / ("gene_benchmark" if is_gene else "drug_benchmark")
    freq_path = ROOT / "data/metadata" / ("gene_deg_freq.json" if is_gene else "drug_deg_freq.json")
    out_dir = args.out_dir or (ROOT / "work" / f"reflection_{args.modality}")
    base_url, api_key = resolve_api_credentials()

    try:
        run_reflection_rounds(
            modality=args.modality,
            n_rounds=n_rounds,
            data_dir=data_dir,
            freq_path=freq_path,
            out_dir=out_dir,
            base_url=base_url,
            api_key=api_key,
            model=args.model,
            min_confidence=args.min_confidence,
            forward_effort=args.effort,
            reflect_effort=args.effort,
            consolidate_effort=args.effort,
            max_workers=args.max_workers,
        )
    except QuotaExhaustedError as e:
        print(f"[Stopped cleanly on API quota exhaustion] {e}", flush=True)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
