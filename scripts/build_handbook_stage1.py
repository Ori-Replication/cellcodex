#!/usr/bin/env python3
"""CellCodex — Step 1 Handbook Builder (Core + Platform/Training-CL Volumes + Full TOC Blueprint).

Design philosophy (aligned with user's first-principles principles):
- Focus maximal reasoning intelligence (`gpt-6.3-astra`, `reasoning_effort="high"`) on the TWO highest-leverage
  foundations FIRST:
    1) Core Volume (`core.md`) + Platform Volume + Training Cell-Line Volume
    2) Full Mechanistic Table of Contents & Section Split Blueprint (`book_blueprint.json`)
- NO rigid word budgets, NO cookie-cutter templates! Trust GPT 6.3 Astra to choose the clearest natural
  organization and depth for each topic.
- ZERO unseen cell-line peeking: unseen test cell lines (RPE1, Jurkat, A549, HT-29) NEVER get cell-line
  cards or `ctrl_mean` hints — only generalizable first-principles transfer rules from training CLs.
- STOPS after generating Core, Platform/Training-CL sections, and TOC Blueprints so the user can review
  and approve quality BEFORE drafting & core-aware rewriting all mechanistic sections!
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
from pathlib import Path
import re
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
WORK_DIR = ROOT / "work/handbook_build"
ART_DIR = WORK_DIR / "artifacts"
LOG_DIR = ART_DIR / "api_logs"
BOOKS_DIR = WORK_DIR / "books"
LOG_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT))
from cellcodex.api_client import call_chat_completion, resolve_api_credentials, resolve_default_model


def extract_json_block(text: str) -> Any:
    m = re.search(r"```json\s*(\{.*?\}|\[.*?\])\s*```", text, flags=re.DOTALL)
    if m:
        try:
            return json.loads(m.group(1))
        except Exception:
            pass
    for o, c in (("{", "}"), ("[", "]")):
        s, e = text.find(o), text.rfind(c)
        if s != -1 and e > s:
            try:
                return json.loads(text[s : e + 1])
            except Exception:
                pass
    return None


def logged_call(
    tag: str,
    *,
    base_url: str,
    api_key: str,
    system_prompt: str,
    user_prompt: str,
    model: str = "gpt-6.3-astra",
    effort: str = "high",
) -> dict[str, Any]:
    """Call GPT 6.3 Astra with smart 502/524 fallback (`high` -> `medium`) and full logging."""
    efforts_to_try = [effort]
    if effort == "high":
        efforts_to_try.extend(["medium", "low"])
    elif effort == "medium":
        efforts_to_try.append("low")

    t0 = time.time()
    last_res: dict[str, Any] = {}
    used_effort = effort
    for eff in efforts_to_try:
        used_effort = eff
        for local_try in range(3):
            res = call_chat_completion(
                base_url=base_url,
                api_key=api_key,
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=32768,
                reasoning_effort=eff,
                timeout=360,
                max_retries=3,
            )
            last_res = res
            fin = str(res.get("finish_reason") or "").strip().lower()
            if res["ok"] and fin == "stop":
                break
            if res["ok"] and fin != "stop":
                print(
                    f"  [{tag}] Truncated SSE stream (finish_reason={fin!r}, chars={len(res.get('content',''))}); "
                    f"retrying ({local_try+1}/3)...",
                    flush=True,
                )
                last_res = {**res, "ok": False, "error": f"Truncated SSE stream (finish_reason={fin!r})"}
                time.sleep(3.0)
                continue
            err_s = str(res.get("error", ""))
            if ("502" in err_s or "524" in err_s or "504" in err_s) and eff != efforts_to_try[-1]:
                print(f"  [{tag}] Gateway 502/524 under effort={eff}; switching to next lower effort...", flush=True)
                break
            break
        if last_res.get("ok") and str(last_res.get("finish_reason") or "").strip().lower() == "stop":
            break

    log_rec = {
        "tag": tag,
        "model": model,
        "reasoning_effort": used_effort,
        "ok": last_res.get("ok", False),
        "latency_sec": round(time.time() - t0, 2),
        "usage": last_res.get("usage", {}),
        "error": last_res.get("error", ""),
        "finish_reason": last_res.get("finish_reason", ""),
        "system_chars": len(system_prompt),
        "user_chars": len(user_prompt),
        "content": last_res.get("content", ""),
        "reasoning": last_res.get("reasoning", ""),
    }
    (LOG_DIR / f"{tag}.json").write_text(json.dumps(log_rec, indent=2, ensure_ascii=False), encoding="utf-8")
    if not last_res.get("ok"):
        raise RuntimeError(f"[{tag}] API call failed: {last_res.get('error')}")
    print(
        f"  [{tag}] OK (effort={used_effort}) in {log_rec['latency_sec']:.1f}s | out_chars={len(last_res['content'])} | usage={last_res.get('usage')}",
        flush=True,
    )
    return last_res


# ==============================================================================
# 1. GENE HANDBOOK — STEP 1 (CORE + PLATFORM/TRAIN-CL VOLUMES + TOC BLUEPRINT)
# ==============================================================================

def build_gene_step1(base_url: str, api_key: str, *, stage1_lib_dir: Path | None = None, model: str = "gpt-6.3-astra") -> dict[str, Any]:
    out_dir = BOOKS_DIR / "gene_n1849"
    sec_dir = out_dir / "sections"
    sec_dir.mkdir(parents=True, exist_ok=True)

    mat = json.loads((ART_DIR / "gene_book_materials_n1849.json").read_text(encoding="utf-8"))
    old_core = ""
    if stage1_lib_dir is not None:
        for cand in ("00_core.md", "core.md"):
            p = stage1_lib_dir / cand
            if p.exists():
                old_core = p.read_text(encoding="utf-8").strip()
                break

    # --- 1A. Author Core Volume (`core.md`) ---
    core_p = out_dir / "core.md"
    if not core_p.exists():
        print("\n[Gene Step-1A] Authoring Core Volume (`core.md`)...", flush=True)
        sys_core = (
            "You are the Chief Editor of the CellCodex Virtual-Cell Reference Handbook for single-cell CRISPRi "
            "perturbation transcriptomics.\n\n"
            "Your job is to author the **Core Volume (`core.md`)** — the high-leverage constitutional foundation "
            "that stays permanently in the reasoning Agent's context AND serves as the single source of truth when "
            "individual mechanistic sections are later refined.\n\n"
            "Design principles:\n"
            "1. **First-Principles Clarity & High Density**: Organize the material in whatever natural structure "
            "serves forward prediction best — no rigid template or arbitrary word quota.\n"
            "2. **Single Source of Truth for Shared Downstream Modules**: Define recurring cross-domain modules "
            "(e.g., canonical p53-p21 checkpoint, RB/E2F S-phase/replication repression, G2/M mitotic spindle contraction, "
            "anabolic/lipogenic contraction, broad stress/autophagy adaptation, ISR/ATF4, cytosolic folding/UPR) cleanly "
            "HERE with clear module IDs (e.g., `[MOD-P53]`, `[MOD-E2F-REP]`, `[MOD-G2M]`, etc.) so downstream domain "
            "sections can reference them concisely instead of repeating boilerplate gene lists.\n"
            "3. **True Uncapped Response-Scale Calibration for Directional F1**: Fix the old handbook's artificial "
            "`200-450+` ceiling! Explain clearly from empirical CRISPRi physics:\n"
            "   - Silent / unexpressed / buffered peripheral targets: keep tight (~0-60 genes; even empty if silent).\n"
            "   - Moderate / pathway-specific targets: ~60-250 genes.\n"
            "   - Broad essential-machinery cascades (core ribosome, splicing, translation, proteasome, Pol II/Mediator, "
            "replication/mitosis, ER/trafficking): genuinely shift **500-1,500+ genes** (especially on deep-coverage "
            "Replogle-Nadig screens). When archive evidence and biological mechanism support a broad cascade, DO NOT "
            "stop timidly at 250-400 genes — pursue full directional recall across primary, secondary, and co-regulated "
            "platform modules while ranking highest-confidence target-specific drivers at the top.\n"
            "4. **Pure Transferable Cell-Line Principles (ZERO hardcoded unseen test cell-line cheatsheets!)**: "
            "Teach how to reason across biological axes (TP53/RB checkpoint status, adherent epithelial vs suspension "
            "hematopoietic lineage, secretory/metabolic load, cycling fraction, assay platform depth) so the Agent can "
            "infer ANY unfamiliar cell line purely from biology and compare against training cell-line references.\n"
            "5. **Sign-Reversible Readouts & Agentic Evidence Integration**: Keep and sharpen sign-arbitration rules "
            "for dual-control genes, plus concise guidance on how to synthesize Left-Page experimental archive records "
            "(Tier-0 same-target runs, LLM-queried similar targets, contrastive/antagonist controls, and empirical "
            "training backdrops) without blindly copying cross-CL artifacts.\n\n"
            "Output ONLY the clean Markdown content of `core.md`."
        )
        plat_brief = {
            k: {"n_train": v["n_train"], "train_cls": v["train_cls"], "deg_quantiles": v["deg_quantiles"]}
            for k, v in mat["platform_profiles"].items()
        }
        usr_core = (
            "Below is the previous `v3.1` Global Core together with empirical summary statistics strictly from the "
            "N=1,849 training set (4 training cell lines: HCT116, HEK293T, HepG2, K562).\n\n"
            "### Empirical Training Platform & Cross-CL Summary\n"
            f"```json\n{json.dumps({'platform_profiles': plat_brief, 'cross_cl_pairs': mat['cross_cl_pairs']}, indent=2)}\n```\n\n"
            "### Selected High-Magnitude Cross-CL Polarity Reversals in Training Data (Top 10)\n"
            f"```json\n{json.dumps(mat['cross_cl_divergences'][:10], indent=2)}\n```\n\n"
            "### Previous v3.1 Global Core (to refine, upgrade, and strip of artificial 450-gene caps and hardcoded unseen test-CL paragraphs)\n"
            f"{old_core}\n\n"
            "Write the upgraded, crystal-clear CellCodex Gene **Core Volume (`core.md`)**."
        )
        res = logged_call("gene_step1_core", base_url=base_url, api_key=api_key, system_prompt=sys_core, user_prompt=usr_core)
        core_p.write_text(res["content"].strip() + "\n", encoding="utf-8")
    core_text = core_p.read_text(encoding="utf-8").strip()

    # --- 1B. Author Platform Volume & Training Cell-Line Volume (in parallel!) ---
    plat_specs = [
        (
            "plat_xatlas",
            "platform",
            "Assay Platform: X-Atlas/Orion CRISPRi Perturb-seq",
            mat["platform_profiles"]["X-Atlas/Orion"],
            "Compare with Replogle-Nadig paired training statistics to explain assay envelope, focal specificity, unexpressed-target silence, and cross-platform translation.",
        ),
        (
            "plat_replogle",
            "platform",
            "Assay Platform: Replogle-Nadig CRISPRi Perturb-seq",
            mat["platform_profiles"]["Replogle-Nadig"],
            "Explain deep essential-gene screen breadth (300-1,500+ DEGs on core machinery), shared platform stress/proliferation backdrop, and cross-platform expansion from X-Atlas.",
        ),
    ]
    cl_specs = [
        (f"cl_{cl.lower()}", "cell_line", f"Training Cell Line: {cl} ({mat['cl_profiles'][cl]['platform']})", mat["cl_profiles"][cl], cl)
        for cl in mat["train_cls"]
    ]

    def _write_ref_section(sid: str, vol: str, title: str, data_obj: Any, extra_note: str) -> dict[str, Any]:
        fp = sec_dir / f"{sid}.md"
        meta_p = sec_dir / f"{sid}.meta.json"
        if fp.exists() and meta_p.exists():
            return json.loads(meta_p.read_text(encoding="utf-8"))
        sys_p = (
            "You are authoring a focused Reference Section for the CellCodex Gene Perturbation Handbook.\n"
            "You have the finalized **Core Volume** in context — NEVER repeat generic rules or shared module gene "
            "lists already defined in Core; reference their module IDs and focus sharply on what is specific to this "
            f"{'assay platform' if vol == 'platform' else 'training cell line'}.\n"
            "Organize naturally for maximum utility to a forward-predicting Agent (no arbitrary word limit or rigid template).\n"
            "Do NOT mention unseen test cell lines (no RPE1/Jurkat cheatsheets); keep all biological traits transferable.\n"
            "Return ONLY a ```json``` object with keys: `summary` (1 concise sentence for the Table of Contents), "
            "`keywords` (list of 6-12 concise index terms), and `markdown` (the full section body starting with `# Title`)."
        )
        usr_p = (
            f"### Finalized Core Volume (do NOT duplicate its shared lists)\n{core_text}\n\n---\n\n"
            f"### Section to Write: `{sid}` — {title}\n"
            f"Guidance: {extra_note}\n\n"
            f"### Strictly Training-Only Empirical Profile\n```json\n{json.dumps(data_obj, indent=2)}\n```\n\n"
            f"### Training Cross-CL Context\n```json\n{json.dumps(mat['cross_cl_pairs'], indent=2)}\n```\n"
        )
        res = logged_call(f"gene_step1_{sid}", base_url=base_url, api_key=api_key, system_prompt=sys_p, user_prompt=usr_p)
        parsed = extract_json_block(res["content"])
        if not isinstance(parsed, dict) or not parsed.get("markdown"):
            # Fallback if model returned raw markdown
            parsed = {"summary": title, "keywords": [sid, title], "markdown": res["content"].strip()}
        fp.write_text(str(parsed["markdown"]).strip() + "\n", encoding="utf-8")
        meta = {
            "id": sid,
            "volume": vol,
            "title": title,
            "file": f"sections/{sid}.md",
            "summary": str(parsed.get("summary") or title).strip(),
            "keywords": list(parsed.get("keywords") or []),
            "words": len(str(parsed["markdown"]).split()),
        }
        meta_p.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        return meta

    # --- 1C. Plan Unified Mechanistic Table of Contents & Section Split Blueprint ---
    bp_p = ART_DIR / "gene_book_blueprint_n1849.json"

    def _plan_gene_toc() -> dict[str, Any]:
        if bp_p.exists():
            return json.loads(bp_p.read_text(encoding="utf-8"))
        sys_toc = (
            "You are the Chief Book Architect for the CellCodex Gene Perturbation Reference Handbook.\n\n"
            "Your task is to design the **Unified Mechanistic Table of Contents & Section Split Blueprint** "
            "(Volume III: Mechanisms) that cleanly replaces BOTH the old 14 overly broad 20KB chapters AND the "
            "old ad-hoc external surprisal micro-cards!\n\n"
            "Key design principles:\n"
            "1. **Natural First-Principles Decomposition**: Split overly broad multi-topic old chapters into crisp, "
            "cohesive, single-focus mechanistic sections so an Agent using `read_handbook_sections(section_ids)` "
            "can open exactly the 2-6 relevant sections without wading through unrelated machinery. Merge redundant "
            "or sparse areas if biologically cleaner. Do NOT force an artificial section count or rigid word budget — "
            "choose whatever granularity makes the biology clearest (typically ~24-36 sharp mechanistic sections).\n"
            "2. **Strictly MECE (Mutually Exclusive, Collectively Exhaustive)**: Every section must have crystal-clear "
            "boundaries (`scope_include` and `scope_exclude`), so two sections never duplicate the same machinery.\n"
            "3. **Complete Source & New-Discovery Routing**: Map every old chapter (`ch01`..`ch14`) to the new section(s) "
            "that inherit its material, AND assign EVERY relevant new full-scale training discovery (`clean_full_scale_discoveries`) "
            "and cross-CL divergence (`cross_cl_divergences`) to its single primary owning section so zero real "
            "mechanistic insights or polarity exceptions are lost.\n"
            "4. **Aware of Core Volume**: Shared pan-domain modules live in `core.md`; Volume III sections focus on "
            "specific molecular machines, complexes, substrates, feedback loops, and genuine mechanistic exceptions.\n\n"
            "Output ONLY ONE ```json``` object with schema:\n"
            "{\n"
            '  "design_rationale": "Concise explanation of how the handbook is organized and why chapters were split/merged",\n'
            '  "sections": [\n'
            "    {\n"
            '      "id": "m01_mt_transcription_translation",\n'
            '      "title": "Concise Clear Section Title",\n'
            '      "summary": "One high-density sentence for the Agent TOC describing what this section covers and when to open it.",\n'
            '      "keywords": ["TFAM", "POLRMT", "MRPL", "mitoribosome", "..."],\n'
            '      "scope_include": "Concise 1-2 sentence scope of complexes, pathways, and target classes owned by this section.",\n'
            '      "scope_exclude": "Concise 1 sentence naming adjacent section IDs that own neighboring topics.",\n'
            '      "inherit_old_chapters": ["ch01"],\n'
            '      "assigned_discovery_targets": ["TARGET1", "TARGET2"],\n'
            '      "assigned_divergence_targets": ["TARGET3"]\n'
            "    }\n"
            "  ]\n"
            "}"
        )
        old_brief = [
            {"id": c["id"], "title": c["title"], "scope": c["scope"], "headings": c["headings"]}
            for c in mat["old_chapters"]
        ]
        disc_brief = [
            {
                "target": d["target"],
                "cl": d["cell_line"],
                "n_deg": d["n_deg"],
                "peers": d["coherent_peers"],
                "up": d["top_specific_up"][:8],
                "dn": d["top_specific_dn"][:8],
            }
            for d in mat["clean_full_scale_discoveries"]
        ]
        div_brief = [
            {
                "target": d["target"],
                "pair": f"{d['cl_a']} vs {d['cl_b']}",
                "n_flips": d["n_sign_flips"],
                "upA_dnB": d["up_in_a_down_in_b"][:6],
                "dnA_upB": d["down_in_a_up_in_b"][:6],
            }
            for d in mat["cross_cl_divergences"]
        ]
        usr_toc = (
            f"### Finalized Core Volume (for boundary alignment)\n{core_text}\n\n---\n\n"
            f"### Existing v3 Handbook 14-Chapter Structure\n```json\n{json.dumps(old_brief, indent=2)}\n```\n\n"
            f"### Clean Full-Scale (N=1,849) Expressed Training Discoveries (83 balanced across all 4 training CLs)\n"
            f"```json\n{json.dumps(disc_brief, indent=2)}\n```\n\n"
            f"### Clean Cross-CL Polarity Reversal / Divergence Cases (35)\n"
            f"```json\n{json.dumps(div_brief, indent=2)}\n```\n\n"
            "Design the cleanest, most biologically faithful Volume III Table of Contents & Section Split Blueprint as JSON."
        )
        res = logged_call("gene_step1_toc_blueprint", base_url=base_url, api_key=api_key, system_prompt=sys_toc, user_prompt=usr_toc)
        bp = extract_json_block(res["content"])
        if not isinstance(bp, dict) or not isinstance(bp.get("sections"), list):
            raise RuntimeError("Failed to parse gene_book_blueprint JSON!")
        bp_p.write_text(json.dumps(bp, indent=2, ensure_ascii=False), encoding="utf-8")
        return bp

    print("\n[Gene Step-1B/C] Generating Platform Volume, 4 Training-CL Sections, and Full TOC Blueprint in parallel...", flush=True)
    ref_metas: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {}
        for sid, vol, title, dobj, note in plat_specs:
            futs[ex.submit(_write_ref_section, sid, vol, title, dobj, note)] = sid
        for sid, vol, title, dobj, cl_name in cl_specs:
            note = f"Summarize {cl_name}'s driver genotypes, lineage physiology, empirical DEG scale, CL-specific recurrent response modules, and cross-CL transfer boundaries strictly from training data."
            futs[ex.submit(_write_ref_section, sid, vol, title, dobj, note)] = sid
        f_toc = ex.submit(_plan_gene_toc)
        for fut in as_completed(list(futs.keys())):
            ref_metas.append(fut.result())
        blueprint = f_toc.result()

    # Order reference sections cleanly: platform first, then training CLs alphabetically
    ref_metas.sort(key=lambda m: (0 if m["volume"] == "platform" else 1, m["id"]))
    step1_state = {
        "modality": "gene_crispri",
        "book_dir": str(out_dir),
        "core_words": len(core_text.split()),
        "ref_sections": ref_metas,
        "blueprint_path": str(bp_p),
        "n_planned_mech_sections": len(blueprint["sections"]),
        "design_rationale": blueprint.get("design_rationale", ""),
        "planned_sections": blueprint["sections"],
    }
    (ART_DIR / "gene_step1_state.json").write_text(json.dumps(step1_state, indent=2, ensure_ascii=False), encoding="utf-8")
    return step1_state


# ==============================================================================
# 2. DRUG HANDBOOK — STEP 1 (CORE + PLATFORM/TRAIN-CL VOLUMES + TOC BLUEPRINT)
# ==============================================================================

def build_drug_step1(base_url: str, api_key: str, *, stage1_lib_dir: Path | None = None, model: str = "gpt-6.3-astra") -> dict[str, Any]:
    out_dir = BOOKS_DIR / "drug_n1744"
    sec_dir = out_dir / "sections"
    sec_dir.mkdir(parents=True, exist_ok=True)

    mat = json.loads((ART_DIR / "drug_book_materials_n1744.json").read_text(encoding="utf-8"))
    old_core = ""
    old_cl_ctx = ""
    if stage1_lib_dir is not None:
        for cand in ("00_core.md", "core.md"):
            p = stage1_lib_dir / cand
            if p.exists():
                old_core = p.read_text(encoding="utf-8").strip()
                break
        if (stage1_lib_dir / "01_cell_context.md").exists():
            old_cl_ctx = (stage1_lib_dir / "01_cell_context.md").read_text(encoding="utf-8").strip()

    # --- 2A. Author Drug Core Volume (`core.md`) ---
    core_p = out_dir / "core.md"
    if not core_p.exists():
        print("\n[Drug Step-1A] Authoring Core Volume (`core.md`)...", flush=True)
        sys_core = (
            "You are the Chief Editor of the CellCodex Virtual-Cell Reference Handbook for Tahoe-100M "
            "small-molecule drug perturbation transcriptomics.\n\n"
            "Your job is to author the **Core Volume (`core.md`)** — the high-leverage constitutional foundation "
            "that stays permanently in the reasoning Agent's context AND serves as the single source of truth when "
            "individual pharmacological sections are later refined.\n\n"
            "Design principles:\n"
            "1. **Natural Organization, Zero Artificial Quotas**: Organize cleanly for forward prediction without rigid templates.\n"
            "2. **Single Source of Truth for Shared Downstream Modules**: Define recurring pan-pharmacology modules "
            "(e.g., RB/E2F arrest, G2/M mitotic contraction, TP53 DNA-damage response, ERK/MAPK feedback, ISR/ATF4, "
            "ER folding vs secretory contraction, cytosolic proteostasis/HSP, electrophilic NRF2/redox, sterol/lipid "
            "contraction, interferon/NF-kB, actin/adhesion contraction) with clean module IDs (`[DMOD-...]`) so "
            "downstream pharmacology sections can reference them cleanly without repeating lists.\n"
            "3. **True Uncapped Tahoe-100M Scale Calibration (Fixing the Old `200-450+` Cap!)**:\n"
            "   - In Tahoe-100M, real small-molecule perturbations shift a median of **~700 genes** (IQR ~550-950, "
            "up to 1,500-3,000+ for potent cytotoxic/epigenetic/translation/kinase/steroid agents).\n"
            "   - Predictions combine TWO legitimate components: (a) **Drug/MoA-Specific transcriptional cascade** "
            "(ranked highest at the top for P@20 and discrimination), AND (b) **Consistent Cell-Line Drug-Response "
            "Backdrop & Lineage-Identity Suppression** (cell-line-specific recurrent drug responders that shift across "
            "most treatments in that lineage unless reversed by the drug's MoA).\n"
            "   - Do NOT stop prematurely at 250-450 genes when archive evidence and pharmacology support 600-1,100+ DEGs!\n"
            "4. **Two Fundamental Empirical Laws from the 8 Training Cell Lines (Transferable to ANY Unseen Cell Line!)**:\n"
            "   - **Dose Concordance Law**: Same-dose cross-CL concordance is **~2.2x stronger** than cross-dose "
            "(`0.05 vs 0.5 vs 5.0 uM`) — always weigh dose match heavily when interpreting archive records.\n"
            "   - **Lineage-Identity Suppression Principle**: Across all 8 training cancer lines, pharmacological stress "
            "systematically **downregulates lineage-defining high-expression differentiation/secretory programs** "
            "(e.g., hepatic synthesis in hepatoma, luminal/mucin programs in luminal breast, intestinal differentiation "
            "in colorectal, glial matrix in glioblastoma). When predicting an UNFAMILIAR cancer cell line (never given "
            "any measured baseline expression), deduce its tissue of origin, driver genotypes, and hallmark lineage-"
            "identity genes purely from cancer biology, analogize to the closest training cell line(s), and include "
            "plausible lineage-identity repression alongside pan-Tahoe and MoA-specific programs!\n"
            "5. **Zero Hardcoded Unseen Test Cell-Line Cheatsheets**: Do NOT hardcode A549 or HT-29 specific gene lists "
            "in Core — keep all rules purely derived from the 8 training lines and generalizable cancer biology.\n\n"
            "Output ONLY the clean Markdown content of `core.md`."
        )
        dplat_brief = {
            k: v for k, v in mat["platform_profile"].items()
            if k not in ("pan_tahoe_recurrent_up", "pan_tahoe_recurrent_dn")
        }
        dplat_brief["pan_tahoe_top15_up"] = mat["platform_profile"]["pan_tahoe_recurrent_up"][:15]
        dplat_brief["pan_tahoe_top15_dn"] = mat["platform_profile"]["pan_tahoe_recurrent_dn"][:15]
        usr_core = (
            "Below is the previous Drug `00_core.md` + empirical Tahoe-100M training platform statistics strictly from "
            "the N=1,744 training set (218 drugs x 8 training CLs: A-172, A498, BT-474, HCT15, HepG2/C3A, LOX-IMVI, PANC-1, SW480).\n\n"
            "### Empirical Tahoe-100M Training Platform Summary\n"
            f"```json\n{json.dumps(dplat_brief, indent=2)}\n```\n\n"
            "### Previous `00_core.md` (refine, unify shared module IDs, remove the old 200-450+ output cap)\n"
            f"{old_core}\n\n"
            "Write the upgraded, crystal-clear CellCodex Drug **Core Volume (`core.md`)**."
        )
        res = logged_call("drug_step1_core", base_url=base_url, api_key=api_key, system_prompt=sys_core, user_prompt=usr_core)
        core_p.write_text(res["content"].strip() + "\n", encoding="utf-8")
    core_text = core_p.read_text(encoding="utf-8").strip()

    # --- 2B. Author Tahoe Platform Section + 8 Training Cell-Line Sections + Drug TOC Blueprint ---
    def _write_drug_plat() -> dict[str, Any]:
        sid = "plat_tahoe100m"
        fp = sec_dir / f"{sid}.md"
        meta_p = sec_dir / f"{sid}.meta.json"
        if fp.exists() and meta_p.exists():
            return json.loads(meta_p.read_text(encoding="utf-8"))
        sys_p = (
            "You are authoring the **Tahoe-100M Assay Platform Reference Section** for the CellCodex Drug Handbook.\n"
            "Core Volume is in context — do NOT duplicate generic rules. Focus on concrete Tahoe-100M platform physics "
            "(typical 600-1,100+ DEG envelope, 0.05/0.5/5.0 uM dose scaling & 2.2x same-dose concordance, pan-Tahoe "
            "recurrent responders across the 8 training lines, how source-CL-centered MoA excess separates drug-specific "
            "drivers from cell-line backdrop, and the Lineage-Identity Suppression principle across the 8 training lines).\n"
            "Do NOT mention unseen test cell lines. Return ONLY a ```json``` object with `summary`, `keywords`, `markdown`."
        )
        usr_p = (
            f"### Finalized Drug Core Volume\n{core_text}\n\n---\n\n"
            f"### Empirical Tahoe-100M Training Statistics\n```json\n{json.dumps(mat['platform_profile'], indent=2)}\n```"
        )
        res = logged_call(f"drug_step1_{sid}", base_url=base_url, api_key=api_key, system_prompt=sys_p, user_prompt=usr_p)
        parsed = extract_json_block(res["content"]) or {"summary": "Tahoe-100M platform physics and dose/backdrop rules.", "keywords": ["Tahoe-100M", "dose", "backdrop"], "markdown": res["content"].strip()}
        fp.write_text(str(parsed["markdown"]).strip() + "\n", encoding="utf-8")
        meta = {
            "id": sid,
            "volume": "platform",
            "title": "Assay Platform: Tahoe-100M Single-Cell Drug Atlas",
            "file": f"sections/{sid}.md",
            "summary": str(parsed.get("summary") or "").strip(),
            "keywords": list(parsed.get("keywords") or []),
            "words": len(str(parsed["markdown"]).split()),
        }
        meta_p.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        return meta

    def _write_drug_cl(cl: str) -> dict[str, Any]:
        slug = re.sub(r"[^a-z0-9]+", "_", cl.lower()).strip("_")
        sid = f"cl_{slug}"
        fp = sec_dir / f"{sid}.md"
        meta_p = sec_dir / f"{sid}.meta.json"
        if fp.exists() and meta_p.exists():
            return json.loads(meta_p.read_text(encoding="utf-8"))
        sys_p = (
            f"You are authoring the dedicated **Training Cell-Line Reference Section for `{cl}`** in the CellCodex Drug Handbook.\n"
            "Combine the rich pharmacological genotype/pathway insights from `01_cell_context.md` (for this cell line ONLY) "
            "with its strictly training-only empirical Tahoe-100M profile (DEG scale, cell-line-specific recurrent responders, "
            "and lineage-suppressed markers). Do NOT duplicate generic Core module lists or other cell lines.\n"
            "Return ONLY a ```json``` object with `summary`, `keywords`, `markdown`."
        )
        usr_p = (
            f"### Finalized Drug Core Volume (for module ID alignment)\n{core_text}\n\n---\n\n"
            f"### Existing `01_cell_context.md` (extract and deepen insights specific to `{cl}`)\n{old_cl_ctx}\n\n---\n\n"
            f"### Empirical Training Profile for `{cl}` (N=218 training drugs)\n"
            f"```json\n{json.dumps(mat['cl_profiles'][cl], indent=2)}\n```"
        )
        res = logged_call(f"drug_step1_{sid}", base_url=base_url, api_key=api_key, system_prompt=sys_p, user_prompt=usr_p)
        parsed = extract_json_block(res["content"]) or {"summary": f"Training cell-line reference for {cl}.", "keywords": [cl], "markdown": res["content"].strip()}
        fp.write_text(str(parsed["markdown"]).strip() + "\n", encoding="utf-8")
        meta = {
            "id": sid,
            "volume": "cell_line",
            "title": f"Training Cell Line: {cl}",
            "file": f"sections/{sid}.md",
            "summary": str(parsed.get("summary") or "").strip(),
            "keywords": list(parsed.get("keywords") or []),
            "words": len(str(parsed["markdown"]).split()),
        }
        meta_p.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        return meta

    bp_p = ART_DIR / "drug_book_blueprint_n1744.json"

    def _plan_drug_toc() -> dict[str, Any]:
        if bp_p.exists():
            return json.loads(bp_p.read_text(encoding="utf-8"))
        sys_toc = (
            "You are the Chief Book Architect for the CellCodex Drug Perturbation Reference Handbook (Tahoe-100M).\n\n"
            "Design the **Unified Pharmacological Table of Contents & Section Split Blueprint** (Volume III: Mechanisms) "
            "that cleanly integrates ALL 10 previously unused `library_r4` chapters AND ALL full-scale (`N=1,744`, 218 drugs) "
            "source-CL-centered drug signatures & CL-selective divergences — completely replacing external surprisal micro-cards!\n\n"
            "Key design principles:\n"
            "1. **Natural Pharmacological Granularity**: Split broad 20KB chapters into cohesive, sharp pharmacological "
            "sections (by drug class / molecular target family / pathway axis) so an Agent can open exactly the relevant "
            "sections in one parallel call. Do NOT force an artificial count or rigid word budget (typically ~20-30 crisp sections).\n"
            "2. **Strictly MECE Boundaries**: Each section defines explicit `scope_include` and `scope_exclude` naming "
            "neighboring section IDs so topics never overlap.\n"
            "3. **Complete Material & Discovery Assignment**: Map every old chapter (`ch01`..`ch10`) and assign every "
            "relevant full-scale drug signature and CL-selective divergence to its single owning section.\n"
            "4. **Clean Separation**: Cell-line-specific profiles belong in Volume II (`cl_*`), and shared downstream "
            "modules belong in `core.md` — Volume III focuses on pharmacological mechanisms, target classes, dose/selectivity "
            "nuances, and genuine polarity/exception rules.\n\n"
            "Output ONLY ONE ```json``` object with keys `design_rationale` and `sections` (each having `id`, `title`, "
            "`summary`, `keywords`, `scope_include`, `scope_exclude`, `inherit_old_chapters`, `assigned_signature_drugs`, "
            "`assigned_divergence_drugs`)."
        )
        old_brief = [
            {"id": c["id"], "title": c["title"], "summary": c["summary"], "headings": c["headings"]}
            for c in mat["old_chapters"]
        ]
        sig_brief = [
            {
                "drug": d["drug_name"],
                "doses": d["doses"],
                "med_deg": d["med_deg"],
                "up": d["top_excess_up"][:6],
                "dn": d["top_excess_dn"][:6],
            }
            for d in mat["clean_full_scale_drug_signatures"]
        ]
        div_brief = [
            {
                "drug": d["drug_name"],
                "high": d["high_cl_runs"],
                "low": d["low_cl_runs"],
                "up": d["top_excess_up"][:5],
                "dn": d["top_excess_dn"][:5],
            }
            for d in mat["cl_selective_drug_divergences"]
        ]
        usr_toc = (
            f"### Finalized Drug Core Volume\n{core_text}\n\n---\n\n"
            f"### Existing `library_r4` 10-Chapter Structure (previously unused in v4!)\n```json\n{json.dumps(old_brief, indent=2)}\n```\n\n"
            f"### Clean Full-Scale (N=1,744) Source-CL-Centered Drug Signatures (Top 75)\n```json\n{json.dumps(sig_brief, indent=2)}\n```\n\n"
            f"### CL-Selective Drug Divergences (Top 25)\n```json\n{json.dumps(div_brief, indent=2)}\n```\n\n"
            "Design the cleanest, most pharmacologically faithful Volume III Table of Contents & Section Split Blueprint as JSON."
        )
        res = logged_call("drug_step1_toc_blueprint", base_url=base_url, api_key=api_key, system_prompt=sys_toc, user_prompt=usr_toc)
        bp = extract_json_block(res["content"])
        if not isinstance(bp, dict) or not isinstance(bp.get("sections"), list):
            raise RuntimeError("Failed to parse drug_book_blueprint JSON!")
        bp_p.write_text(json.dumps(bp, indent=2, ensure_ascii=False), encoding="utf-8")
        return bp

    print("\n[Drug Step-1B/C] Generating Tahoe Platform Section, 8 Training-CL Sections, and Full TOC Blueprint in parallel...", flush=True)
    ref_metas: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(_write_drug_plat)] + [ex.submit(_write_drug_cl, cl) for cl in mat["train_cls"]]
        f_toc = ex.submit(_plan_drug_toc)
        for fut in as_completed(futs):
            ref_metas.append(fut.result())
        blueprint = f_toc.result()

    ref_metas.sort(key=lambda m: (0 if m["volume"] == "platform" else 1, m["id"]))
    step1_state = {
        "modality": "drug_tahoe100m",
        "book_dir": str(out_dir),
        "core_words": len(core_text.split()),
        "ref_sections": ref_metas,
        "blueprint_path": str(bp_p),
        "n_planned_mech_sections": len(blueprint["sections"]),
        "design_rationale": blueprint.get("design_rationale", ""),
        "planned_sections": blueprint["sections"],
    }
    (ART_DIR / "drug_step1_state.json").write_text(json.dumps(step1_state, indent=2, ensure_ascii=False), encoding="utf-8")
    return step1_state


def write_review_summary(g_state: dict[str, Any], d_state: dict[str, Any]) -> Path:
    lines = [
        "# CellCodex Step 1 审阅简报 — 核心章节、平台/训练细胞系卷与全书目录蓝图",
        "",
        "请重点把关以下两部分（全部基于训练集零泄漏生成，未触碰任何测试细胞系或测试标签）：",
        "1. **卷首核心章节 (`core.md`)** 及 **平台卷 / 训练细胞系卷** 的质量与逻辑严谨性；",
        "2. **Volume III 机制百科目录拆分蓝图** 的结构颗粒度、互斥性与覆盖完备性。",
        "",
        "---",
        "",
        f"## 一、基因扰动手册 (`books/gene_n1849/`)",
        f"- **Core Volume**: `{g_state['book_dir']}/core.md` ({g_state['core_words']} words)",
        f"- **Platform + Training-CL Sections ({len(g_state['ref_sections'])})**:",
    ]
    for s in g_state["ref_sections"]:
        lines.append(f"  - `{s['id']}` ({s['words']}w) — **{s['title']}**: {s['summary']}")
    lines.append(f"\n- **Planned Volume III Mechanistic Sections ({g_state['n_planned_mech_sections']})**:")
    lines.append(f"  - *Architect Rationale*: {g_state['design_rationale']}")
    for s in g_state["planned_sections"]:
        nd = len(s.get("assigned_discovery_targets") or [])
        nv = len(s.get("assigned_divergence_targets") or [])
        old = ",".join(s.get("inherit_old_chapters") or [])
        lines.append(f"  - **`{s['id']}` — {s['title']}** *(from `{old}`; +{nd} disc, +{nv} div)*: {s['summary']}")

    lines.extend([
        "",
        "---",
        "",
        f"## 二、药物扰动手册 (`books/drug_n1744/`)",
        f"- **Core Volume**: `{d_state['book_dir']}/core.md` ({d_state['core_words']} words)",
        f"- **Platform + Training-CL Sections ({len(d_state['ref_sections'])})**:",
    ])
    for s in d_state["ref_sections"]:
        lines.append(f"  - `{s['id']}` ({s['words']}w) — **{s['title']}**: {s['summary']}")
    lines.append(f"\n- **Planned Volume III Pharmacological Sections ({d_state['n_planned_mech_sections']})**:")
    lines.append(f"  - *Architect Rationale*: {d_state['design_rationale']}")
    for s in d_state["planned_sections"]:
        nd = len(s.get("assigned_signature_drugs") or [])
        nv = len(s.get("assigned_divergence_drugs") or [])
        old = ",".join(s.get("inherit_old_chapters") or [])
        lines.append(f"  - **`{s['id']}` — {s['title']}** *(from `{old}`; +{nd} sig, +{nv} div)*: {s['summary']}")

    rep_p = ART_DIR / "STEP1_REVIEW_SUMMARY.md"
    rep_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n[Step 1 COMPLETE] Review summary saved to {rep_p}", flush=True)
    return rep_p


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser(description="Compile Core Volume, Platform/Training-CL Volumes, and Handbook TOC Blueprint.")
    ap.add_argument("--modality", choices=("gene", "drug", "both"), default="both")
    ap.add_argument("--gene-stage1-lib", type=Path, default=None, help="Optional Stage-1 reflection gene library dir")
    ap.add_argument("--drug-stage1-lib", type=Path, default=None, help="Optional Stage-1 reflection drug library dir")
    ap.add_argument("--model", type=str, default=resolve_default_model())
    args = ap.parse_args()

    base_url, api_key = resolve_api_credentials()
    g_state = build_gene_step1(base_url, api_key, stage1_lib_dir=args.gene_stage1_lib, model=args.model) if args.modality in ("gene", "both") else None
    d_state = build_drug_step1(base_url, api_key, stage1_lib_dir=args.drug_stage1_lib, model=args.model) if args.modality in ("drug", "both") else None
    if g_state and d_state:
        write_review_summary(g_state, d_state)


if __name__ == "__main__":
    main()
