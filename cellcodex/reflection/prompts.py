"""Minimalist prompt templates for CellCodex.

Design philosophy:
- Keep every prompt concise so frontier reasoning models have full room to think and organize.
- Clean forward prompt gives only the perturbation target and cell line (no hardcoded genotype or top-200 list).
- Reflection uses 0-10 integer confidence, exposes perturbed cell count (n_cells_perturb), enforces
  cell-line attribution discipline, and targets forward-usable insights rather than post-hoc DEG interpretation.
- Consolidation enforces strict forward-prediction perspective, bans raw training target lookup tables/logs,
  actively merges/prunes duplicates to keep a compact high-density textbook (~8k-12k words), and lets the
  model choose its own section structure freely.
"""

from __future__ import annotations

from typing import Any


# ---------------------------------------------------------------------------
# 1. Forward Inference: Clean Minimalist Prompt & Textbook Injection
# ---------------------------------------------------------------------------

CLEAN_GENE_SYSTEM_PROMPT = (
    "You are an expert in single-cell functional genomics and CRISPRi perturbation biology.\n\n"
    "Given a CRISPRi single-gene knockdown target in a specific human cell line, predict the "
    "direction-specific differentially expressed protein-coding genes (DEGs) ranked by expected "
    "decreasing |log2FC|.\n\n"
    "Strict output constraints:\n"
    "- Include ONLY official human protein-coding HGNC gene symbols (uppercase).\n"
    "- Do NOT include the knocked-down target gene itself in either list.\n"
    "- Do NOT repeat any gene within a list, and NEVER place the same gene in both upregulated and downregulated.\n"
    "- Optimize for directional F1: balance precision and recall according to the expected scale of the perturbation response.\n"
    "- End your response with a SINGLE fenced ```json``` block containing strictly:\n"
    '  {"upregulated": ["GENE1", ...], "downregulated": ["GENE2", ...]}'
)


CLEAN_DRUG_SYSTEM_PROMPT = (
    "You are an expert in molecular pharmacology, cancer systems biology, and single-cell perturbation transcriptomics.\n\n"
    "Given a small-molecule drug treatment (with dose) in a specific human cancer cell line, predict the "
    "direction-specific differentially expressed protein-coding genes (DEGs) relative to DMSO control, ranked by "
    "expected decreasing |log2FC|.\n\n"
    "Strict output constraints:\n"
    "- Include ONLY official human protein-coding HGNC gene symbols (uppercase).\n"
    "- Do NOT repeat any gene within a list, and NEVER place the same gene in both upregulated and downregulated.\n"
    "- Optimize for directional F1: balance precision and recall according to the expected scale of the perturbation response.\n"
    "- End your response with a SINGLE fenced ```json``` block containing strictly:\n"
    '  {"upregulated": ["GENE1", ...], "downregulated": ["GENE2", ...]}'
)


def build_clean_forward_messages(row: dict[str, Any]) -> list[dict[str, str]]:
    """Build minimalist forward prompt without hardcoded cell-line genotype or top-200 detectability list."""
    modality = str(row.get("modality") or "gene_crispri")
    cl = str(row.get("cell_line") or "").strip()
    if modality == "gene_crispri":
        tg = str(row.get("gene_target") or "").strip().upper()
        assay = str(row.get("assay_source") or "single-cell CRISPRi Perturb-seq").strip()
        user_msg = (
            "Task: Predict differentially expressed protein-coding genes (upregulated and downregulated) "
            f"after CRISPRi knockdown of `{tg}` in `{cl}` cells ({assay}).\n\n"
            f"Perturbed target gene (CRISPRi knockdown): {tg}\n\n"
            "Instructions:\n"
            "- Predict the directional gene expression shifts.\n"
            f"- Exclude the target gene itself (`{tg}`).\n"
            "- Order genes in each list from highest to lowest expected |log2FC|.\n"
            "- Provide your final answer as ONE ```json``` code block with keys `upregulated` and `downregulated`."
        )
        return [
            {"role": "system", "content": CLEAN_GENE_SYSTEM_PROMPT},
            {"role": "user", "content": user_msg},
        ]
    drug = str(row.get("drug_name") or row.get("gene_target") or "").strip()
    dose = row.get("dose", "")
    dose_unit = str(row.get("dose_unit") or "uM").strip()
    assay = str(row.get("assay_source") or "Tahoe-100M single-cell drug perturbation atlas").strip()
    dose_str = f" ({dose} {dose_unit})" if dose != "" and dose is not None else ""
    user_msg = (
        "Task: Predict differentially expressed protein-coding genes (upregulated and downregulated) "
        f"after small-molecule drug treatment with `{drug}{dose_str}` in `{cl}` cells relative to DMSO control ({assay}).\n\n"
        f"Small-molecule drug perturbation: {drug}{dose_str}\n\n"
        "Instructions:\n"
        "- Predict the directional gene expression shifts.\n"
        "- Order genes in each list from highest to lowest expected |log2FC|.\n"
        "- Provide your final answer as ONE ```json``` code block with keys `upregulated` and `downregulated`."
    )
    return [
        {"role": "system", "content": CLEAN_DRUG_SYSTEM_PROMPT},
        {"role": "user", "content": user_msg},
    ]


TEXTBOOK_INJECTION_HEADER = (
    "\n\nBelow is a reference document synthesized from past cellular perturbation experiments. "
    "Combine your own biological knowledge with this reference when reasoning rather than copying it "
    "mechanically—judge independently for the specific perturbed target and cell line.\n\n"
    "---\n"
)

TEXTBOOK_INJECTION_FOOTER = "\n---"


def inject_textbook_into_messages(
    messages: list[dict[str, str]],
    textbook: str | None,
) -> list[dict[str, str]]:
    """Return a copy of messages with `textbook` appended to the system prompt (if non-empty)."""
    out = [{"role": m["role"], "content": m["content"]} for m in messages]
    if not textbook or not textbook.strip():
        return out
    block = f"{TEXTBOOK_INJECTION_HEADER}{textbook.strip()}{TEXTBOOK_INJECTION_FOOTER}"
    if out and out[0]["role"] == "system":
        out[0]["content"] = out[0]["content"] + block
    else:
        out.insert(0, {"role": "system", "content": block.strip()})
    return out


# ---------------------------------------------------------------------------
# 2. Gene-Batched Reflection 
# ---------------------------------------------------------------------------

REFLECT_SYSTEM_PROMPT = """You are an expert in single-cell perturbation biology. You will receive a cellular perturbation prediction comparison containing perturbation details (including perturbed cell count), a brief summary of the model's prior reasoning, and a comparison against experimental ground truth:
- Hits: correctly predicted genes with the right direction.
- Misses: missed ground-truth genes (including specific genes plus sampled common background genes; parentheses show training-set DEG frequency).
- Errors: direction flips and false positives (parentheses show training-set DEG frequency).

Reflect on this comparison:
1. Hits: Summarize the reasoning logic that worked.
2. Misses: Reflect on why these genes were missed (both specific response genes and why certain common background genes were activated here). If you are confident, give a mechanistic explanation; if you cannot reasonably explain them, abstain rather than forcing an explanation. Note: you are not limited to retrieving established human knowledge—if you have a sound biological basis to propose a plausible mechanism or theory not yet established in the literature, you may propose it. Give each explanation an integer confidence score from 0 to 10.
3. Errors: Reflect on why these predictions were wrong (including direction flips, over-extrapolation, why certain common background genes were NOT activated here, partial knockdown or cell-line-specific redundancy, off-target effects of unexpressed genes / pseudogenes, or experimental noise—note that a small perturbed cell count on an essential target often reflects genuine growth-arrest survivorship rather than noise, so judge by DEG coherence before dismissing). Give each negative explanation an integer confidence score from 0 to 10.

Writing principles:
- If a response involves cell-line specificity, explain it in terms of the cell-line context (e.g., driver mutations, lineage traits). If cell-line background plays little role here, do NOT tie the explanation to the cell line so that it remains generalizable.
- Your insights serve a forward predictor that receives ONLY the perturbed target and cell line (it never sees observed DEGs or historical DEG frequencies). State clear directional conditions, scoped false-positive exclusions, or when to restrain output (including outputting very few genes or an empty list); do NOT turn single-cell-line partial-knockdown exceptions into unconditional universal bans, and do NOT force unexpressed/pseudogene off-target noise into general biological laws.

Output ONLY a single JSON object with this exact schema:
{
  "entries": [
    {
      "sample_ids": ["S01"],
      "type": "hit | miss | error",
      "explanation": "Distill a generalizable mechanism or principle.",
      "confidence": 8
    }
  ],
  "abstained": [
    {
      "sample_id": "S01",
      "genes": ["GENE1"],
      "reason": "Brief reason"
    }
  ]
}"""


def build_reflection_user_prompt(batch_id: str, sample_cards: list[str]) -> str:
    if len(sample_cards) == 1:
        header = f"Below is perturbation comparison {batch_id}. Please reflect and return the JSON object.\n\n"
    else:
        header = (
            f"Below is Batch {batch_id} ({len(sample_cards)} perturbation prediction comparisons). "
            "Please reflect and return the JSON object.\n\n"
        )
    return header + "\n\n".join(sample_cards)


# ---------------------------------------------------------------------------
# 3. Knowledge Base Consolidation (v2: Strict Forward Perspective & 2-Stage)
# ---------------------------------------------------------------------------

CONSOLIDATE_SYSTEM_PROMPT = """You will receive a collection of high-confidence notes or topical digests accumulated from reflections on cellular perturbation predictions (along with the previous edition of the reference document, if provided).

Organize this material into a clear, logical, readable, high-density document—like a textbook or reference guide for forward prediction of virtual-cell perturbation responses (optimized for directional F1):
- Strict forward-prediction perspective: the reader at inference time sees ONLY the perturbed target and the cell line—it NEVER sees observed DEGs or historical DEG frequency tables. Do NOT write post-hoc interpretation tables (e.g., "observing gene X change does not prove mechanism Y") or guides on reading historical DEG frequencies. Focus directly on forward-usable principles, rich representative downstream gene modules, directional decision criteria, and concrete false-positive exclusions.
- Distill generalizable principles and ban training telemetry: do NOT record isolated gene-to-gene effects, and do NOT include lists of individual training target names, per-target DEG-count tables, training prediction-error logs, or single-sample anecdotes. When a module can shift in opposite directions across regimes, state the concrete discriminating condition rather than vague "can increase or decrease depending on context" hedging.
- Preserve realistic macro response-scale calibration for directional F1 (without naming specific training targets): in single-cell Perturb-seq, perturbation breadth spans two orders of magnitude—narrow/localized or weakly expressed targets typically shift ~10–50 genes (where concise, mechanism-proximal output avoids false positives), moderate perturbations shift ~50–200 genes, and broad core-machinery perturbations (ribosome biogenesis, translation, proteasome, core Pol II/Mediator/splicing, replication/mitosis, central organelle maintenance) routinely remodel 300–1,500+ genes. For broad perturbations, explicitly guide full recall across all triggered primary and co-regulated secondary/background modules (often 200–400+ predicted genes) rather than overly timid short lists that crush F1 recall; for clearly inactive/unexpressed or peripheral targets, keep predictions tight.
- Integrate positive mechanisms, missed-gene patterns (including when common background genes are activated or stay silent, with concrete HGNC gene modules), and common prediction pitfalls (discarding low-cell-count or pseudogene off-target noise).
- Document cell-line characteristics in transferable terms: abstract cell-line traits into generalizable biological axes (e.g., TP53/RB status, lineage metabolism) and clearly state scope boundaries so single-line or partial-knockdown quirks are never turned into unconditional universal bans.
- Merge and prune rather than appending: if a previous edition is provided, actively consolidate, revise, and prune redundant prose while preserving rich downstream gene-module coverage. Keep each core concept in a single clear location and avoid multi-pass end-of-document recaps (target roughly 10,000–14,000 words, high gene-module density).
- Decide the section structure, presentation, and level of detail yourself. Output only the complete organized document."""


CONSOLIDATE_BATCH_SYSTEM_PROMPT = """You will receive one clustered batch of high-confidence reflection notes from cellular perturbation experiments.

Synthesize these notes into a clear, logical, high-density topical digest for forward prediction of virtual-cell perturbation responses (optimized for directional F1):
- Strict forward-prediction perspective: the downstream reader sees ONLY the perturbed target and cell line (never observed DEGs or historical DEG frequencies). Convert post-hoc observations into forward-usable rules, rich representative downstream HGNC gene modules, clear directional criteria, and concrete false-positive exclusions.
- Distill generalizable principles rather than isolated gene-to-gene effects: do NOT preserve per-target DEG-count tables, training prediction-error logs, or single-sample target anecdotes. Where opposing directions occur, state the separating condition rather than vague hedging.
- Preserve macro response-scale guidance (broad core-machinery perturbations remodel 300–1,500+ genes and warrant full module expansion for F1 recall, whereas localized/inactive targets warrant concise proximal lists) and integrate positive mechanisms, missed-gene patterns (including when common background genes activate or stay silent), concrete false-positive exclusions, and transferable cell-line traits with explicit scope boundaries; discard low-cell-count or off-target noise.
- Merge duplicates, resolve contradictions, and retain concrete downstream gene lists rather than collapsing them into vague pathway names. Output only the organized digest text."""


def build_consolidation_user_prompt(
    notes_text: str,
    previous_textbook: str | None = None,
    *,
    is_batch_digest: bool = False,
    batch_label: str = "",
) -> str:
    parts: list[str] = []
    if previous_textbook and previous_textbook.strip() and not is_batch_digest:
        parts.append(
            "=== PREVIOUS EDITION OF THE REFERENCE DOCUMENT ===\n"
            + previous_textbook.strip()
        )
    if is_batch_digest:
        title = (
            f"=== CLUSTERED REFLECTION NOTES ({batch_label}) ==="
            if batch_label
            else "=== CLUSTERED REFLECTION NOTES ==="
        )
    else:
        title = "=== NEW HIGH-CONFIDENCE REFLECTION NOTES / TOPICAL DIGESTS ==="
    parts.append(f"{title}\n{notes_text.strip()}")
    return "\n\n".join(parts)


# ---------------------------------------------------------------------------
# 4. Modular Chapter Routing & Single-Chapter Revision (v3)
# ---------------------------------------------------------------------------

CHAPTER_ROUTER_SYSTEM_PROMPT = """You are a biology reference librarian routing perturbation targets (genes or small-molecule drugs) to the most relevant topical chapters of a perturbation-prediction reference textbook.

Given a numbered Table of Contents of specialized pathway chapters and a list of perturbation targets, select the top {top_k} most biologically relevant chapter IDs for EACH target based purely on the target's known molecular function, pathway membership, or pharmacology.
- Always select between 1 and {top_k} valid chapter IDs from the provided list, ordered most relevant first.
- Output ONLY a single JSON object mapping each exact target string to a list of chapter IDs, e.g.:
  {"TARGET_A": ["ch03", "ch01", "ch07"], "TARGET_B": ["ch05", "ch02"]}"""


CHAPTER_UPDATE_SYSTEM_PROMPT = """You are revising ONE chapter of a modular forward-prediction textbook for virtual-cell perturbation responses (optimized for directional F1).

You will receive the existing chapter text and new high-confidence reflection notes relevant to this chapter's biological domain.
Update, merge, and refine this single chapter:
- Strict forward-prediction perspective: the reader sees ONLY the perturbed target and cell line (never observed DEGs or historical frequencies).
- Preserve realistic macro response-scale calibration for directional F1: perturbation breadth spans two orders of magnitude—narrow/localized or weakly expressed targets shift ~10–50 genes (keep predictions concise), moderate perturbations shift ~50–200 genes, and broad core-machinery perturbations (ribosome/translation, proteasome, Pol II/Mediator/splicing, replication/mitosis, central organelle or nucleotide maintenance) routinely remodel 300–1,500+ genes. For broad perturbations, explicitly guide full recall across all triggered primary and co-regulated secondary/background modules (often 200–450+ predicted genes) rather than overly timid short lists that crush F1 recall.
- Expand and preserve concrete HGNC gene-module coverage: actively absorb recurring co-regulated downstream gene modules (including moderate-frequency secondary effectors, spliceosome/chromatin/chaperone/metabolic/organelle-stress cohorts) from the reflection notes rather than collapsing them into vague pathway names or dropping previously established gene modules.
- Gate caveats by biological scope instead of emitting blanket bans: do NOT turn single-cell-line, partial-knockdown, or paralog-buffered exceptions into unconditional universal prohibitions; always state the discriminating biological condition (cell lineage, TP53/checkpoint competence, target essentiality, redundancy) under which a module is induced versus silent.
- Ban training telemetry: do NOT include individual training target lookup tables, per-target DEG-count tables, training error logs, or single-sample anecdotes.
- Merge duplicates, prune repetitive hedging/prohibition prose, and keep this single chapter sharp, well-organized, and high gene-density (roughly {word_budget} words).
- Start directly with the chapter's `## ` markdown heading. Output only the revised chapter text."""

