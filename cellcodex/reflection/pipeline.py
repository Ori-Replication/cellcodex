"""End-to-end iterative CellCodex pipeline: Forward -> Diagnose -> Batch Reflect -> Consolidate -> Evaluate."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import threading
from typing import Any, Callable

from cellcodex.api_client import QuotaExhaustedError, call_chat_completion
from cellcodex.reflection.consolidator import consolidate_textbook
from cellcodex.data_utils import load_gene_freq, load_jsonl, sample_key
from cellcodex.reflection.diagnostics import build_perturbation_reflection_tasks
from cellcodex.metrics import aggregate_metrics, parse_deg_response, parse_gt_json, score_single_prediction
from cellcodex.reflection.prompts import build_clean_forward_messages, inject_textbook_into_messages
from cellcodex.reflection.reflector import run_gene_batched_reflection


def run_forward_inference(
    *,
    rows: list[dict[str, Any]],
    gene_freq: dict[str, float],
    n_ref_docs: int,
    out_path: Path,
    base_url: str,
    api_key: str,
    model: str,
    textbook: str | None = None,
    textbook_resolver: Callable[[dict[str, Any]], str | None] | None = None,
    prompt_mode: str = "clean",
    reasoning_effort: str | None = "high",
    max_tokens: int = 32768,
    max_workers: int = 6,
    bypass_proxy: bool = False,
    label: str = "eval",
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Run forward prediction over `rows` with checkpointing/resume and compute benchmark metrics."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cached_ok: dict[str, dict[str, Any]] = {}
    latest_any: dict[str, dict[str, Any]] = {}
    if out_path.exists():
        for line in out_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            sk = rec["sample_key"]
            latest_any[sk] = rec
            if rec.get("api_ok") and rec.get("parse_ok"):
                cached_ok[sk] = rec

    todo = [r for r in rows if sample_key(r) not in cached_ok]
    tb_desc = "routed_chapters" if textbook_resolver is not None else f"{len(textbook or '')}"
    print(
        f"[forward:{label}] total={len(rows)} cached_ok={len(cached_ok)} todo={len(todo)} "
        f"model={model} textbook={tb_desc}",
        flush=True,
    )

    lock = threading.Lock()
    done_cnt = len(cached_ok)

    def _predict_one(row: dict[str, Any]) -> dict[str, Any]:
        skey = sample_key(row)
        base_msgs = build_clean_forward_messages(row) if prompt_mode == "clean" else row["messages"]
        tb_txt = textbook_resolver(row) if textbook_resolver is not None else textbook
        msgs = inject_textbook_into_messages(base_msgs, tb_txt)

        res: dict[str, Any] = {"ok": False, "raw_combined": "", "error": "", "usage": {}, "latency_sec": 0.0}
        parsed: dict[str, Any] = {
            "parse_ok": False,
            "upregulated": [],
            "downregulated": [],
            "thinking_text": "",
        }
        max_parse_attempts = 3
        for attempt in range(max_parse_attempts):
            attempt_msgs = msgs
            attempt_max_toks = max_tokens
            if attempt > 0:
                attempt_msgs = [dict(m) for m in msgs]
                attempt_msgs[-1] = {
                    "role": attempt_msgs[-1]["role"],
                    "content": attempt_msgs[-1]["content"]
                    + '\n\nIMPORTANT: Ensure your final response ends with ONE valid fenced ```json``` block containing strictly {"upregulated": [...], "downregulated": [...]}.',
                }
                attempt_max_toks = max(max_tokens, 40960)
            res = call_chat_completion(
                base_url=base_url,
                api_key=api_key,
                model=model,
                messages=attempt_msgs,
                max_tokens=attempt_max_toks,
                reasoning_effort=reasoning_effort,
                bypass_proxy=bypass_proxy,
            )
            parsed = parse_deg_response(res["raw_combined"]) if res["ok"] else {
                "parse_ok": False,
                "upregulated": [],
                "downregulated": [],
                "thinking_text": "",
            }
            if res["ok"] and parsed["parse_ok"]:
                break
            if not res["ok"]:
                break
        gt_up, gt_down = parse_gt_json(row["ground_truth_json"])
        tg = row.get("gene_target") if row.get("modality") == "gene_crispri" else None
        if parsed["parse_ok"]:
            m = score_single_prediction(
                parsed["upregulated"],
                parsed["downregulated"],
                gt_up,
                gt_down,
                gene_freq,
                target_gene=tg,
                n_ref_docs=n_ref_docs,
            )
        else:
            m = score_single_prediction(
                [], [], gt_up, gt_down, gene_freq, target_gene=tg, n_ref_docs=n_ref_docs
            )
        return {
            "sample_key": skey,
            "modality": row.get("modality", "gene_crispri"),
            "cell_line": row.get("cell_line", ""),
            "gene_target": row.get("gene_target") or row.get("drug_name", ""),
            "generalization_quadrant": row.get("generalization_quadrant", "train"),
            "size_bucket": row.get("size_bucket", ""),
            "api_ok": res["ok"],
            "parse_ok": parsed["parse_ok"],
            "error": res["error"],
            "usage": res["usage"],
            "latency_sec": res["latency_sec"],
            "pred_up": parsed["upregulated"],
            "pred_down": parsed["downregulated"],
            "thinking_text": parsed["thinking_text"],
            "raw_content": res["raw_combined"],
            "metrics": m,
        }

    if todo:
        pool = ThreadPoolExecutor(max_workers=min(max_workers, len(todo)))
        try:
            futs = [pool.submit(_predict_one, r) for r in todo]
            for fut in as_completed(futs):
                rec = fut.result()
                with lock:
                    done_cnt += 1
                    latest_any[rec["sample_key"]] = rec
                    if rec.get("api_ok") and rec.get("parse_ok"):
                        cached_ok[rec["sample_key"]] = rec
                    with out_path.open("a", encoding="utf-8") as f:
                        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    if done_cnt % 5 == 0 or done_cnt == len(rows):
                        print(
                            f"  [forward:{label}] {done_cnt}/{len(rows)} "
                            f"last={rec['cell_line']}/{rec['gene_target']} "
                            f"ok={rec['api_ok'] and rec['parse_ok']} "
                            f"IDF={rec['metrics']['dir_idf_f1']*100:.2f} "
                            f"Spec={rec['metrics']['spec_f1']*100:.2f} "
                            f"P@20={rec['metrics']['p_at_20']*100:.1f}",
                            flush=True,
                        )
        except QuotaExhaustedError:
            pool.shutdown(wait=False, cancel_futures=True)
            raise
        finally:
            pool.shutdown(wait=True)

    ordered_recs = [
        cached_ok[sample_key(r)] if sample_key(r) in cached_ok else latest_any[sample_key(r)]
        for r in rows
        if sample_key(r) in cached_ok or sample_key(r) in latest_any
    ]
    summary = aggregate_metrics(ordered_recs)
    summary["prompt_tokens"] = sum(int((r.get("usage") or {}).get("prompt_tokens") or 0) for r in ordered_recs)
    summary["completion_tokens"] = sum(int((r.get("usage") or {}).get("completion_tokens") or 0) for r in ordered_recs)
    return ordered_recs, summary


def run_evolution_experiment(
    *,
    run_dir: Path,
    train_rounds: list[Path],
    val_sets: dict[str, Path],
    freq_path: Path,
    base_url: str,
    api_key: str,
    model: str = "gpt-6.3-astra",
    prompt_mode: str = "clean",
    small_gene_chunk: int = 25,
    max_gene_chunk: int = 50,
    min_confidence: int = 6,
    max_entries_per_sample: int = 16,
    bg_ratio: float = 0.35,
    max_input_chars: int = 160_000,
    forward_effort: str = "high",
    reflect_effort: str = "high",
    consolidate_effort: str = "max",
    max_workers: int = 6,
    bypass_proxy: bool = False,
) -> dict[str, Any]:
    """Execute Round 0 baseline + N rounds of (Train Forward -> Gene-Batched Reflect -> Consolidate -> Val Eval)."""
    run_dir.mkdir(parents=True, exist_ok=True)
    gene_freq, n_ref_docs = load_gene_freq(freq_path)
    loaded_vals = {name: load_jsonl(p) for name, p in val_sets.items()}

    report: dict[str, Any] = {
        "config": {
            "model": model,
            "prompt_mode": prompt_mode,
            "n_rounds": len(train_rounds),
            "small_gene_chunk": small_gene_chunk,
            "max_gene_chunk": max_gene_chunk,
            "min_confidence": min_confidence,
            "bg_ratio": bg_ratio,
            "max_input_chars": max_input_chars,
            "forward_effort": forward_effort,
            "reflect_effort": reflect_effort,
            "consolidate_effort": consolidate_effort,
        },
        "rounds": {},
    }

    # ---- Round 0: Zero-Shot Validation Baseline ----
    print("\n=== ROUND 0: Zero-Shot Baseline (No Textbook) ===", flush=True)
    r0_val: dict[str, Any] = {}
    for vname, vrows in loaded_vals.items():
        _, summ = run_forward_inference(
            rows=vrows,
            gene_freq=gene_freq,
            n_ref_docs=n_ref_docs,
            out_path=run_dir / f"round0_val_{vname}_preds.jsonl",
            base_url=base_url,
            api_key=api_key,
            model=model,
            textbook=None,
            prompt_mode=prompt_mode,
            reasoning_effort=forward_effort,
            max_workers=max_workers,
            bypass_proxy=bypass_proxy,
            label=f"R0/{vname}",
        )
        r0_val[vname] = summ
    report["rounds"]["round0"] = {"textbook_chars": 0, "val": r0_val}

    # ---- Iterative Evolution Rounds 1..N ----
    current_textbook: str | None = None
    for r_idx, train_path in enumerate(train_rounds, 1):
        print(f"\n=== ROUND {r_idx}: Train Forward -> Reflect -> Consolidate -> Validate ===", flush=True)
        train_rows = load_jsonl(train_path)

        # 1) Forward pass on training split using current textbook
        tr_preds, tr_summ = run_forward_inference(
            rows=train_rows,
            gene_freq=gene_freq,
            n_ref_docs=n_ref_docs,
            out_path=run_dir / f"round{r_idx}_train_preds.jsonl",
            base_url=base_url,
            api_key=api_key,
            model=model,
            textbook=current_textbook,
            prompt_mode=prompt_mode,
            reasoning_effort=forward_effort,
            max_workers=max_workers,
            bypass_proxy=bypass_proxy,
            label=f"R{r_idx}/train",
        )

        # 2) Per-perturbation gene-batched error decomposition
        pred_by_key = {p["sample_key"]: p for p in tr_preds}
        reflection_tasks: list[dict[str, Any]] = []
        for idx_s, row in enumerate(train_rows, 1):
            sk = sample_key(row)
            pr = pred_by_key.get(sk)
            if not pr:
                continue
            gt_up, gt_dn = parse_gt_json(row["ground_truth_json"])
            tasks = build_perturbation_reflection_tasks(
                sample_id=f"S{idx_s:02d}",
                row=row,
                pred_up=pr["pred_up"],
                pred_down=pr["pred_down"],
                gt_up=gt_up,
                gt_down=gt_dn,
                thinking_text=pr.get("thinking_text", ""),
                gene_freq=gene_freq,
                small_chunk=small_gene_chunk,
                max_chunk=max_gene_chunk,
                bg_ratio=bg_ratio,
            )
            reflection_tasks.extend(tasks)
        (run_dir / f"round{r_idx}_diagnostics.json").write_text(
            json.dumps(reflection_tasks, indent=2, ensure_ascii=False), encoding="utf-8"
        )

        # 3) Gene-batched reflection & 0-10 integer confidence gating
        kb_entries, refl_stats = run_gene_batched_reflection(
            reflection_tasks=reflection_tasks,
            round_idx=r_idx,
            out_dir=run_dir,
            base_url=base_url,
            api_key=api_key,
            model=model,
            min_confidence=min_confidence,
            max_entries_per_sample=max_entries_per_sample,
            reasoning_effort=reflect_effort,
            max_workers=max_workers,
            bypass_proxy=bypass_proxy,
        )
        print(
            f"  [reflect:R{r_idx}] batches={refl_stats['n_batches_ok']}/{refl_stats['n_batches']} "
            f"raw_entries={refl_stats['total_raw_entries']} accepted(conf>={min_confidence})={refl_stats['accepted_kb_entries']} "
            f"abstained={refl_stats['abstained_records']}",
            flush=True,
        )

        # 4) Consolidate temporary KB (+ previous textbook) into new textbook edition
        tb_path = run_dir / f"textbook_v{r_idx}.md"
        meta_path = run_dir / f"textbook_v{r_idx}_meta.json"
        if tb_path.exists() and meta_path.exists() and tb_path.read_text(encoding="utf-8").strip():
            new_textbook = tb_path.read_text(encoding="utf-8").strip()
            cons_meta = json.loads(meta_path.read_text(encoding="utf-8"))
            print(f"  [consolidate:R{r_idx}] loaded cached {tb_path.name} ({len(new_textbook)} chars)", flush=True)
        else:
            new_textbook, cons_meta = consolidate_textbook(
                kb_entries=kb_entries,
                round_idx=r_idx,
                out_dir=run_dir,
                base_url=base_url,
                api_key=api_key,
                model=model,
                previous_textbook=current_textbook,
                max_input_chars=max_input_chars,
                reasoning_effort=consolidate_effort,
                bypass_proxy=bypass_proxy,
            )
            print(
                f"  [consolidate:R{r_idx}] mode={cons_meta['mode']} clusters={cons_meta.get('n_clusters', 0)} "
                f"textbook_chars={len(new_textbook)}",
                flush=True,
            )
        current_textbook = new_textbook

        # 5) Evaluate updated textbook on held-out validation suites
        r_val: dict[str, Any] = {}
        for vname, vrows in loaded_vals.items():
            _, summ = run_forward_inference(
                rows=vrows,
                gene_freq=gene_freq,
                n_ref_docs=n_ref_docs,
                out_path=run_dir / f"round{r_idx}_val_{vname}_preds.jsonl",
                base_url=base_url,
                api_key=api_key,
                model=model,
                textbook=current_textbook,
                reasoning_effort=forward_effort,
                max_workers=max_workers,
                bypass_proxy=bypass_proxy,
                label=f"R{r_idx}/{vname}",
            )
            r_val[vname] = summ

        report["rounds"][f"round{r_idx}"] = {
            "textbook_path": str(tb_path),
            "textbook_chars": len(current_textbook),
            "train_forward": tr_summ,
            "reflection": refl_stats,
            "consolidation": cons_meta,
            "val": r_val,
        }

    # Write JSON & readable markdown comparison report
    (run_dir / "summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    md_report = render_markdown_report(report)
    (run_dir / "report.md").write_text(md_report, encoding="utf-8")
    print("\n" + md_report, flush=True)
    return report


def render_markdown_report(report: dict[str, Any]) -> str:
    lines = [
        "# CellCodex Pilot Evolution Report",
        "",
        f"- Model: `{report['config']['model']}`",
        f"- Gene-batch chunks: small=`{report['config']['small_gene_chunk']}`, max=`{report['config']['max_gene_chunk']}`, Confidence threshold: `>= {report['config']['min_confidence']}/10`",
        "",
        "## Validation Results (x100 scale, benchmark metrics)",
        "",
        "| Round | Val Suite | Subset | n | Dir-IDF-F1 | SpecF1 | P@20 | Dir-F1 | Dir-Acc | AvgLen | FreqBias |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for rname, rdata in report["rounds"].items():
        for vname, vsumm in (rdata.get("val") or {}).items():
            ov = vsumm.get("overall") or {}
            lines.append(
                f"| {rname} | {vname} | **overall** | {ov.get('n', 0)} | "
                f"{ov.get('dir_idf_f1_x100', 0):.2f} | {ov.get('spec_f1_x100', 0):.2f} | "
                f"{ov.get('p_at_20_x100', 0):.2f} | "
                f"{ov.get('dir_f1_x100', 0):.2f} | {ov.get('dir_acc_x100', 0):.2f} | "
                f"{ov.get('n_pred', 0):.1f} | {ov.get('freq_bias', 0):.3f} |"
            )
            for qname, qv in (vsumm.get("by_quadrant") or {}).items():
                lines.append(
                    f"| {rname} | {vname} | {qname} | {qv.get('n', 0)} | "
                    f"{qv.get('dir_idf_f1_x100', 0):.2f} | {qv.get('spec_f1_x100', 0):.2f} | "
                    f"{qv.get('p_at_20_x100', 0):.2f} | "
                    f"{qv.get('dir_f1_x100', 0):.2f} | {qv.get('dir_acc_x100', 0):.2f} | "
                    f"{qv.get('n_pred', 0):.1f} | {qv.get('freq_bias', 0):.3f} |"
                )
    return "\n".join(lines) + "\n"
