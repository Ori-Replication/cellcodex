#!/usr/bin/env python3
"""CellCodex — Step 1B Handbook Builder (Free-Form Section Drafting + Core-Aware Rewriting).

Run ONLY AFTER the user has reviewed and approved `core.md`, Platform/Training-CL sections,
and the Table of Contents Blueprints (`gene_book_blueprint_n1849.json` / `drug_book_blueprint_n1744.json`)!

Faithfully implements the user's two-stage editorial philosophy:
  Stage 2A (Free-Form Draft Author):
    - NO word budget, NO rigid template!
    - Gives GPT 6.3 Astra the inherited old chapter material + assigned full-scale training discoveries/divergences
      + this section's scope boundaries, letting it organize and write freely to whatever depth the biology deserves.
  Stage 2B (Core-Aware Rewriter):
    - Places the FULL finalized Core Volume (`core.md`) + FULL Handbook TOC (every section's scope) in context,
      and asks GPT 6.3 Astra to rewrite each drafted section cleanly:
        * Eliminating redundancy with Core (citing shared Core module IDs naturally instead of repeating boilerplate),
        * Aligning scale/polarity logic with Core (zero artificial 450-gene cap!),
        * Keeping clean boundaries relative to neighboring sections,
        * Still NO forced word limit or rigid skeleton — trusting GPT 6.3 Astra's judgment!
  Finalizes `manifest.json` so `HandbookStore` can load the complete unified handbook immediately.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
WORK_DIR = ROOT / "work/handbook_build"
ART_DIR = WORK_DIR / "artifacts"
LOG_DIR = ART_DIR / "api_logs"
BOOKS_DIR = WORK_DIR / "books"

sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'scripts'))

from cellcodex.api_client import resolve_api_credentials
from scripts.build_handbook_stage1 import logged_call


def _format_toc_overview(ref_sections: list[dict[str, Any]], planned_sections: list[dict[str, Any]]) -> str:
    lines = ["## Full Handbook Structure & Section Boundaries"]
    lines.append("### Volume I & II (Platform & Training Cell-Line Reference)")
    for s in ref_sections:
        lines.append(f"- `{s['id']}` — {s['title']}: {s['summary']}")
    lines.append("\n### Volume III (Mechanistic / Pharmacological Sections)")
    for s in planned_sections:
        lines.append(
            f"- `{s['id']}` — **{s['title']}**\n"
            f"  - Summary: {s.get('summary', '')}\n"
            f"  - Owns: {s.get('scope_include', '')}\n"
            f"  - Excludes: {s.get('scope_exclude', '')}"
        )
    return "\n".join(lines)


def build_modality_step2(
    modality: str,
    base_url: str,
    api_key: str,
    *,
    max_workers: int = 4,
) -> Path:
    is_gene = modality == "gene"
    state_p = ART_DIR / ("gene_step1_state.json" if is_gene else "drug_step1_state.json")
    bp_p = ART_DIR / ("gene_book_blueprint_n1849.json" if is_gene else "drug_book_blueprint_n1744.json")
    mat_p = ART_DIR / ("gene_book_materials_n1849.json" if is_gene else "drug_book_materials_n1744.json")

    state = json.loads(state_p.read_text(encoding="utf-8"))
    bp = json.loads(bp_p.read_text(encoding="utf-8"))
    mat = json.loads(mat_p.read_text(encoding="utf-8"))

    book_dir = Path(state["book_dir"])
    draft_dir = book_dir / "drafts"
    sec_dir = book_dir / "sections"
    draft_dir.mkdir(parents=True, exist_ok=True)
    sec_dir.mkdir(parents=True, exist_ok=True)

    core_text = (book_dir / "core.md").read_text(encoding="utf-8").strip()
    ref_sections: list[dict[str, Any]] = state["ref_sections"]
    planned_sections: list[dict[str, Any]] = bp["sections"]
    toc_overview = _format_toc_overview(ref_sections, planned_sections)

    # Index old chapter texts and discovery/divergence records
    old_ch_text: dict[str, str] = {}
    for oc in mat["old_chapters"]:
        p = Path(oc["path"])
        if p.exists():
            old_ch_text[oc["id"]] = p.read_text(encoding="utf-8").strip()

    if is_gene:
        disc_by_key = {d["target"]: d for d in mat["clean_full_scale_discoveries"]}
        div_by_key = {d["target"]: d for d in mat["cross_cl_divergences"]}
    else:
        disc_by_key = {d["drug_name"]: d for d in mat["clean_full_scale_drug_signatures"]}
        div_by_key = {d["drug_name"]: d for d in mat["cl_selective_drug_divergences"]}

    # ------------------------------------------------------------------
    # Stage 2A: Free-Form Draft Authoring (NO word budget, NO rigid template!)
    # ------------------------------------------------------------------
    def _draft_one(sec: dict[str, Any]) -> str:
        sid = sec["id"]
        dp = draft_dir / f"{sid}.md"
        if dp.exists() and dp.stat().st_size > 100:
            return sid

        inherited_blocks = []
        for cid in sec.get("inherit_old_chapters") or []:
            if cid in old_ch_text:
                inherited_blocks.append(f"#### Inherited Old Chapter `{cid}` (extract ONLY what belongs to `{sid}`!)\n{old_ch_text[cid]}")

        if is_gene:
            a_disc = [disc_by_key[t] for t in (sec.get("assigned_discovery_targets") or []) if t in disc_by_key]
            a_div = [div_by_key[t] for t in (sec.get("assigned_divergence_targets") or []) if t in div_by_key]
        else:
            a_disc = [disc_by_key[d] for d in (sec.get("assigned_signature_drugs") or []) if d in disc_by_key]
            a_div = [div_by_key[d] for d in (sec.get("assigned_divergence_drugs") or []) if d in div_by_key]

        sys_draft = (
            f"You are an expert {'molecular cell biologist' if is_gene else 'cancer pharmacologist'} drafting "
            f"Section `{sid}` ({sec['title']}) of the CellCodex Reference Handbook.\n\n"
            "Instructions:\n"
            "- Write a rich, first-principles, forward-prediction-ready mechanistic section covering ONLY the scope owned by this section.\n"
            "- Integrate both the relevant biological knowledge from the inherited old chapter(s) AND the newly assigned "
            "full-scale empirical training discoveries & polarity divergences smoothly into unified mechanistic rules and exceptions "
            "(do NOT dump raw training logs or write awkward pasted-on mini-cards!).\n"
            "- **Organize freely**: choose whatever internal structure, tables, subheadings, and natural length best fit THIS topic's "
            "biology — do NOT follow a cookie-cutter template and do NOT artificially pad or truncate.\n"
            "- Write purely from a forward-prediction perspective (do NOT reference unseen test cell lines or artificial 450-gene output caps).\n\n"
            "Output ONLY the Markdown text of this section starting with `# <Title>`."
        )
        usr_draft = (
            f"### Section Blueprint\n"
            f"- **ID:** `{sid}`\n"
            f"- **Title:** {sec['title']}\n"
            f"- **Summary:** {sec.get('summary', '')}\n"
            f"- **Scope Owned (INCLUDE):** {sec.get('scope_include', '')}\n"
            f"- **Scope Owned by Other Sections (EXCLUDE):** {sec.get('scope_exclude', '')}\n\n"
            f"### Newly Assigned Full-Scale Training Evidence ({len(a_disc)} discoveries/signatures, {len(a_div)} divergences)\n"
            f"```json\n{json.dumps({'discoveries_or_signatures': a_disc, 'divergences': a_div}, indent=2)}\n```\n\n"
            + ("\n\n---\n\n".join(inherited_blocks) if inherited_blocks else "(No inherited old chapter; author from biology + assigned evidence.)")
        )
        res = logged_call(f"{modality}_step2a_draft_{sid}", base_url=base_url, api_key=api_key, system_prompt=sys_draft, user_prompt=usr_draft)
        dp.write_text(res["content"].strip() + "\n", encoding="utf-8")
        return sid

    print(f"\n[{modality.upper()} Stage 2A] Drafting {len(planned_sections)} sections freely (workers={max_workers})...", flush=True)
    done_2a = 0
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = [ex.submit(_draft_one, s) for s in planned_sections]
        for fut in as_completed(futs):
            sid = fut.result()
            done_2a += 1
            print(f"  [{modality.upper()} 2A] {done_2a}/{len(planned_sections)} drafted `{sid}`", flush=True)

    # ------------------------------------------------------------------
    # Stage 2B: Dedicated Core-Aware Rewriter (Full Core + Full TOC in Context!)
    # ------------------------------------------------------------------
    def _rewrite_one(sec: dict[str, Any]) -> dict[str, Any]:
        sid = sec["id"]
        fp = sec_dir / f"{sid}.md"
        if not fp.exists() or fp.stat().st_size <= 100:
            draft_txt = (draft_dir / f"{sid}.md").read_text(encoding="utf-8").strip()
            sys_rw = (
                f"You are the dedicated **Core-Aware Section Editor & Rewriter** for the CellCodex "
                f"{'Gene' if is_gene else 'Drug'} Reference Handbook.\n\n"
                "You have BOTH the finalized **Core Volume (`core.md`)** AND the **Full Handbook Table of Contents & "
                "Boundaries** right in your context. Your mission is to rewrite the drafted section below into its final, "
                "publication-grade edition:\n"
                "1. **Eliminate Duplication with Core**: Wherever the draft repeats generic reasoning rules or full gene "
                "rosters of shared modules already defined in `core.md`, remove the redundant repetition and cite the Core "
                "module IDs naturally, focusing instead on what is genuinely specific, distinctive, or exceptional here.\n"
                "2. **Ensure Consistency & Clean Scope**: Align all directional, scale-calibration (NO artificial 450-gene cap!), "
                "and transfer logic with `core.md`. Trim material that clearly belongs to neighboring sections (refer to them "
                "by section ID if cross-referencing helps).\n"
                "3. **Respect Natural Length & Structure**: Do NOT enforce an arbitrary word limit or rigid template! Dense "
                "core machinery may rightly be thorough; focused topics should stay crisp and razor-sharp. Choose whatever "
                "formatting makes it fastest and clearest for a reasoning Agent to apply accurately.\n"
                "4. **Zero Unseen Test Cell-Line Cheatsheets**: Ensure all cell-line examples refer strictly to training lines "
                "or generalizable biological axes.\n\n"
                "Output ONLY the finalized Markdown text of this section starting with `# <Title>`."
            )
            usr_rw = (
                f"### Finalized Core Volume (`core.md`)\n{core_text}\n\n---\n\n"
                f"{toc_overview}\n\n---\n\n"
                f"### Target Section Being Rewritten: `{sid}` — {sec['title']}\n"
                f"- **Owns:** {sec.get('scope_include', '')}\n"
                f"- **Excludes:** {sec.get('scope_exclude', '')}\n\n"
                f"### Draft to Rewrite & Polish\n{draft_txt}\n"
            )
            res = logged_call(f"{modality}_step2b_rewrite_{sid}", base_url=base_url, api_key=api_key, system_prompt=sys_rw, user_prompt=usr_rw)
            fp.write_text(res["content"].strip() + "\n", encoding="utf-8")

        final_txt = fp.read_text(encoding="utf-8").strip()
        return {
            "id": sid,
            "volume": "mechanisms",
            "title": sec["title"],
            "file": f"sections/{sid}.md",
            "summary": sec.get("summary", ""),
            "keywords": list(sec.get("keywords") or []),
            "words": len(final_txt.split()),
        }

    print(f"\n[{modality.upper()} Stage 2B] Core-Aware Rewriting {len(planned_sections)} sections (workers={max_workers})...", flush=True)
    mech_metas_by_id: dict[str, dict[str, Any]] = {}
    done_2b = 0
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = {ex.submit(_rewrite_one, s): s["id"] for s in planned_sections}
        for fut in as_completed(futs):
            m = fut.result()
            mech_metas_by_id[m["id"]] = m
            done_2b += 1
            print(f"  [{modality.upper()} 2B] {done_2b}/{len(planned_sections)} rewritten `{m['id']}` ({m['words']}w)", flush=True)

    ordered_mech = [mech_metas_by_id[s["id"]] for s in planned_sections]
    manifest = {
        "version": "cellcodex_reference_handbook",
        "modality": state["modality"],
        "core_file": "core.md",
        "core_words": len(core_text.split()),
        "sections": ref_sections + ordered_mech,
    }
    man_p = book_dir / "manifest.json"
    man_p.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    tot_w = manifest["core_words"] + sum(s["words"] for s in manifest["sections"])
    # Quick post-compile load & unseen-CL purity check
    import re as _re
    from cellcodex.handbook_store import HandbookStore
    hs = HandbookStore(book_dir)
    forb = ["RPE1", "Jurkat"] if is_gene else ["A549", "HT-29", "HT29"]
    unseen_hits = {}
    for sid, sdata in hs.sections.items():
        for f in forb:
            c = len(_re.findall(_re.escape(f), sdata["text"], _re.I))
            if c:
                unseen_hits[f"{sid}:{f}"] = c
    print(
        f"\n[{modality.upper()} COMPLETE] Saved {man_p} | total sections={len(manifest['sections'])} | "
        f"total words={tot_w:,} | TOC chars={len(hs.toc_markdown):,} | unseen_CL_mentions={unseen_hits or 'ZERO'}",
        flush=True,
    )
    return man_p


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modality", choices=["gene", "drug", "both"], default="both")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    base_url, api_key = resolve_api_credentials()
    if args.modality in ("gene", "both"):
        build_modality_step2("gene", base_url, api_key, max_workers=args.workers)
    if args.modality in ("drug", "both"):
        build_modality_step2("drug", base_url, api_key, max_workers=args.workers)


if __name__ == "__main__":
    main()
