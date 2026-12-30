"""Three-round tool-guided virtual cell inference runner for CellCodex.

Uses an OpenAI-compatible frozen LLM inside a bounded multi-turn tool loop (at most 3 rounds)
to query the Experimental Database and Hierarchical Reference Handbook before outputting
ranked upregulated and downregulated HGNC gene lists directly via `submit_prediction`.
"""

from __future__ import annotations

import asyncio
import os
import time
from typing import Any

os.environ.setdefault("OPENAI_AGENTS_DISABLE_TRACING", "1")

from agents import (
    Agent,
    ModelSettings,
    OpenAIChatCompletionsModel,
    RunContextWrapper,
    RunHooks,
    Runner,
    function_tool,
)
from agents.agent import StopAtTools

from cellcodex.api_client import DEFAULT_MODEL, make_async_openai_client
from cellcodex.archive_engine import DrugArchiveEngine, GeneArchiveEngine
from cellcodex.handbook_store import HandbookStore
from cellcodex.metrics import parse_deg_response


class QuerySessionState:
    """Mutable per-query state shared across tool calls within a single bounded session."""

    def __init__(
        self,
        *,
        modality: str,
        cell_line: str,
        pert_name: str,
        dose: float | None,
        archive: GeneArchiveEngine | DrugArchiveEngine,
        handbook: HandbookStore,
        max_turns: int = 3,
    ) -> None:
        self.modality = modality
        self.cell_line = cell_line
        self.pert_name = pert_name
        self.dose = dose
        self.archive = archive
        self.handbook = handbook
        self.max_turns = max_turns

        self.llm_turn_idx: int = 0
        self.lookup_rounds_done: int = 0
        self.submitted: bool = False
        self.pred_up: list[str] = []
        self.pred_down: list[str] = []
        self.tool_trace: list[dict[str, Any]] = []


def _clean_symbol_list(raw_list: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for x in raw_list or []:
        g = str(x or "").strip().upper()
        if g and g not in seen:
            seen.add(g)
            out.append(g)
    return out


def _turn_budget_note(st: QuerySessionState) -> str:
    rem = max(0, st.max_turns - st.llm_turn_idx)
    if rem <= 1:
        return (
            f"\n\n[ROUND {st.llm_turn_idx}/{st.max_turns} COMPLETE — FINAL ROUND NEXT]: "
            "Your retrieval rounds are finished. On your next turn, do not call any lookup tools — "
            "synthesize all evidence and call `submit_prediction(upregulated, downregulated)` directly."
        )
    return (
        f"\n\n[ROUND {st.llm_turn_idx}/{st.max_turns} COMPLETE — {rem} round(s) remaining]: "
        "If your evidence is sufficient, call `submit_prediction` now; otherwise you may run "
        "at most one focused follow-up lookup batch before submitting on the final round."
    )


def build_agent_instructions(
    *,
    modality: str,
    handbook: HandbookStore,
    archive: GeneArchiveEngine | DrugArchiveEngine,
) -> str:
    """Build static system instructions shared across all queries of a modality."""
    is_gene = modality == "gene_crispri"
    entity = (
        "gene target (CRISPRi knockdown)"
        if is_gene
        else "small-molecule drug perturbation (Tahoe-100M, relative to DMSO)"
    )
    train_cls_str = ", ".join(archive.train_cl_names)
    backdrop_examples = (
        f"training cell lines ({train_cls_str}) or training platforms (`X-Atlas/Orion`, `Replogle-Nadig`)"
        if is_gene
        else f"training cell lines ({train_cls_str}) or `Pan-Tahoe`"
    )

    rules = [
        f"You are a single-cell functional genomics and perturbation biology research agent predicting "
        f"direction-specific differentially expressed protein-coding genes (DEGs) for a {entity} in a specified human cell line.",
        "",
        "## Three-Round Retrieval and Prediction Workflow",
        "- You have **at most 3 rounds** to investigate and call **`submit_prediction(upregulated, downregulated)`**.",
        "- **Parallel tool calls are encouraged.** On Round 1, launch all relevant lookups in parallel "
        "(opening relevant handbook sections covering mechanisms, platform, and reference training cell lines, "
        "querying similar or contrastive experiments from the Experimental Database, and optionally loading a training backdrop).",
        "- Every lookup is optional. If cross-cell-line records attached to the query already provide sufficient evidence, "
        "you may submit early. Otherwise, you may perform one focused follow-up lookup on Round 2.",
        "- **On Round 3 (Final Round)**, call `submit_prediction(upregulated, downregulated)` directly.",
        "",
        "## Available Tools",
        "1. `read_handbook_sections(section_ids)`: Opens the full text of any requested handbook sections "
        "(mechanistic sections, assay platform sections, and training cell-line sections).",
        "2. `search_handbook(queries)`: Compact rarity-weighted keyword search (up to 3 specific terms -> at most 5 brief snippets "
        "with `section_id`). Use sparingly for specific genes, complexes, drugs, or exceptions; use the Table of Contents and "
        "`read_handbook_sections` for broader pathway context.",
        "3. `query_similar_experiments(names)`: Aggregates selected in-database training targets/drugs into tiered consensus "
        "UP/DOWN gene lists"
        + (
            "."
            if is_gene
            else " (displaying the same-cell-line peer subset first when available, together with source-cell-line-centered drug-specific excess and dose alignment)."
        ),
        "4. `query_individual_experiments(names, purpose)`: Inspects individual training targets or drugs separately without "
        "averaging — useful for antagonists, upstream/downstream pathway nodes, and polarity controls.",
        f"5. `query_backdrop(scope)`: Returns the empirical DEG frequency backdrop for any {backdrop_examples}. "
        "For unseen test cell lines, infer lineage, driver genotypes, and biology from cellular biology and choose the most "
        "homologous training cell line(s) or platform backdrop as reference.",
        "6. `submit_prediction(upregulated, downregulated)`: Submits your final ranked protein-coding HGNC gene lists "
        + (
            "(ordered highest to lowest expected |log2FC|; rank highest-confidence target-specific drivers first). "
            "Never include the knocked-down target gene itself. "
            if is_gene
            else "(ordered from highest to lowest probability of true response in this cell line — rank strongly confirmed same-CL MoA drivers and high-recurrence cell-line backdrop anchors at the top; combine drug-specific effectors with the target or homologous cell-line backdrop). "
        )
        + "No duplicates; never place the same gene in both lists. Optimize for Directional F1: remain concise (~0-60 genes) "
        "for silent or focal lesions, and expand fully (including 500-1,200+ genes when genuinely supported by biology and "
        "database evidence) for broad core-machinery cascades and Tahoe-100M drug perturbations.",
        "",
        "---",
        "",
        handbook.core_text,
        "",
        "---",
        "",
        handbook.toc_markdown,
        "",
        "---",
        "",
        f"## Experimental Database Index ({len(archive.unique_targets_az) if is_gene else len(archive.unique_drugs_az)} "
        f"{'unique CRISPRi targets' if is_gene else 'unique Tahoe-100M drugs'} across training cell lines: {train_cls_str})",
        "Every entry below has experimental DEG records in the training database that you may query via "
        "`query_similar_experiments` or `query_individual_experiments`:",
        "",
        archive.directory_markdown,
    ]
    return "\n".join(rules)


def build_query_user_message(
    row: dict[str, Any],
    *,
    modality: str,
    archive: GeneArchiveEngine | DrugArchiveEngine,
) -> tuple[str, dict[str, Any]]:
    """Build per-query opening user prompt with cross-cell-line training records attached when present."""
    cl = str(row["cell_line"]).strip()
    if modality == "gene_crispri":
        tg = str(row["gene_target"]).strip().upper()
        assay = str(row.get("assay_source") or "single-cell CRISPRi Perturb-seq").strip()
        t0_block, t0_meta = archive.build_tier0_opening(cl, tg)  # type: ignore[arg-type]
        cl_note = (
            f"`{cl}` is one of the training cell lines (its cell-line section and training backdrop are available via tools)."
            if t0_meta["query_cl_is_train"]
            else f"`{cl}` is an UNSEEN cell line (not in the training set). Deduce its biological identity, checkpoint status, "
            "lineage programs, and closest homologous training cell line(s) from your biological knowledge."
        )
        msg = (
            "# Perturbation Prediction Query\n"
            f"- **Cell Line:** `{cl}` — {cl_note}\n"
            f"- **Assay Platform:** {assay}\n"
            f"- **CRISPRi Knockdown Target:** `{tg}`\n\n"
            f"{t0_block}\n\n"
            "Begin Round 1/3: decide which handbook sections and/or Experimental Database lookups you need "
            "(call multiple tools in parallel in one turn, or skip any you do not need), and submit your final ranked "
            "`upregulated` and `downregulated` protein-coding HGNC gene lists via `submit_prediction` within 3 rounds."
        )
        return msg, t0_meta

    dn = str(row["drug_name"]).strip()
    dose = float(row["dose"]) if row.get("dose") not in (None, "") else None
    dose_str = f"{dose:g} uM" if dose is not None else "unspecified dose"
    t0_block, t0_meta = archive.build_tier0_opening(cl, dn, dose)  # type: ignore[arg-type]
    cl_note = (
        f"`{cl}` is one of the 8 training cell lines (its cell-line section and empirical drug-response backdrop are available via tools)."
        if t0_meta["query_cl_is_train"]
        else f"`{cl}` is an UNSEEN cancer cell line (not in the training set). Deduce its tissue lineage, oncogenic drivers, "
        "characteristic lineage-identity genes (subject to lineage-identity suppression under drug stress), and closest "
        "homologous training cell-line analog(s) from cancer biology."
    )
    msg = (
        "# Small-Molecule Perturbation Prediction Query (Tahoe-100M)\n"
        f"- **Cell Line:** `{cl}` — {cl_note}\n"
        f"- **Drug & Dose:** `{dn}` at `{dose_str}` (relative to DMSO control)\n\n"
        f"{t0_block}\n\n"
        "Begin Round 1/3: decide which handbook sections (mechanisms, Tahoe-100M platform, training cell lines) "
        "and/or Experimental Database lookups (similar-MoA drugs, contrastive drugs, training CL/Pan-Tahoe backdrops) you need "
        "(call multiple tools in parallel in one turn, or skip any you do not need), and submit your final ranked "
        "`upregulated` and `downregulated` protein-coding HGNC gene lists via `submit_prediction` within 3 rounds."
    )
    return msg, t0_meta


def create_cellcodex_tools(modality: str) -> list[Any]:
    """Create the six tool functions (5 retrieval tools + `submit_prediction`) for the CellCodex agent."""

    def _guard_final_turn(st: QuerySessionState, tool_name: str) -> str | None:
        if st.llm_turn_idx >= st.max_turns:
            st.tool_trace.append({"tool": f"{tool_name}_blocked_final_turn", "turn": st.llm_turn_idx})
            return (
                f"[FINAL ROUND {st.llm_turn_idx}/{st.max_turns}]: Lookup budget is exhausted. "
                "Do not call any more lookup tools — immediately call `submit_prediction(upregulated, downregulated)` now."
            )
        return None

    @function_tool
    def read_handbook_sections(ctx: RunContextWrapper[QuerySessionState], section_ids: list[str]) -> str:
        """Open and read the full text of any number of handbook sections listed in the Table of Contents."""
        st = ctx.context
        blk = _guard_final_turn(st, "read_handbook_sections")
        if blk:
            return blk
        out = st.handbook.read_sections(section_ids)
        st.tool_trace.append(
            {"tool": "read_handbook_sections", "turn": st.llm_turn_idx, "args": {"section_ids": section_ids}, "out_chars": len(out)}
        )
        return out + _turn_budget_note(st)

    @function_tool
    def search_handbook(ctx: RunContextWrapper[QuerySessionState], queries: list[str]) -> str:
        """Rarity-weighted keyword snippet search across the handbook (up to 3 terms; <=5 brief snippets with section_id)."""
        st = ctx.context
        blk = _guard_final_turn(st, "search_handbook")
        if blk:
            return blk
        out = st.handbook.search_handbook(queries)
        st.tool_trace.append(
            {"tool": "search_handbook", "turn": st.llm_turn_idx, "args": {"queries": queries}, "out_chars": len(out)}
        )
        return out + _turn_budget_note(st)

    @function_tool
    def query_similar_experiments(ctx: RunContextWrapper[QuerySessionState], names: list[str]) -> str:
        """Aggregate experimental DEG records across selected in-database targets or drugs into tiered consensus lists."""
        st = ctx.context
        blk = _guard_final_turn(st, "query_similar_experiments")
        if blk:
            return blk
        if modality == "gene_crispri":
            out = st.archive.query_similar_experiments(names, exclude_cl=st.cell_line, exclude_target=st.pert_name)  # type: ignore[call-arg]
        else:
            out = st.archive.query_similar_experiments(names, exclude_cl=st.cell_line, exclude_drug=st.pert_name, query_dose=st.dose)  # type: ignore[call-arg]
        st.tool_trace.append(
            {"tool": "query_similar_experiments", "turn": st.llm_turn_idx, "args": {"names": names}, "out_chars": len(out)}
        )
        return out + _turn_budget_note(st)

    @function_tool
    def query_individual_experiments(
        ctx: RunContextWrapper[QuerySessionState],
        names: list[str],
        purpose: str = "",
    ) -> str:
        """Inspect individual training targets or drugs separately without averaging (for antagonists or pathway controls)."""
        st = ctx.context
        blk = _guard_final_turn(st, "query_individual_experiments")
        if blk:
            return blk
        if modality == "gene_crispri":
            out = st.archive.query_individual_experiments(names, exclude_cl=st.cell_line, exclude_target=st.pert_name, purpose=purpose)  # type: ignore[call-arg]
        else:
            out = st.archive.query_individual_experiments(names, exclude_cl=st.cell_line, exclude_drug=st.pert_name, query_dose=st.dose, purpose=purpose)  # type: ignore[call-arg]
        st.tool_trace.append(
            {"tool": "query_individual_experiments", "turn": st.llm_turn_idx, "args": {"names": names, "purpose": purpose}, "out_chars": len(out)}
        )
        return out + _turn_budget_note(st)

    @function_tool
    def query_backdrop(ctx: RunContextWrapper[QuerySessionState], scope: str) -> str:
        """Load the empirical DEG frequency backdrop for a training cell line or platform."""
        st = ctx.context
        blk = _guard_final_turn(st, "query_backdrop")
        if blk:
            return blk
        out = st.archive.query_backdrop(scope)
        st.tool_trace.append(
            {"tool": "query_backdrop", "turn": st.llm_turn_idx, "args": {"scope": scope}, "out_chars": len(out)}
        )
        return out + _turn_budget_note(st)

    @function_tool
    def submit_prediction(
        ctx: RunContextWrapper[QuerySessionState],
        upregulated: list[str],
        downregulated: list[str],
    ) -> str:
        """Submit final ranked upregulated and downregulated human protein-coding HGNC gene symbols."""
        st = ctx.context
        up_c = _clean_symbol_list(upregulated)
        dn_c = _clean_symbol_list(downregulated)

        tg_u = st.pert_name.strip().upper()
        if st.modality == "gene_crispri":
            up_c = [g for g in up_c if g != tg_u]
            dn_c = [g for g in dn_c if g != tg_u]
        overlap = set(up_c) & set(dn_c)
        if overlap:
            up_rank = {g: i for i, g in enumerate(up_c)}
            dn_rank = {g: i for i, g in enumerate(dn_c)}
            for g in overlap:
                if up_rank[g] <= dn_rank[g]:
                    dn_c = [x for x in dn_c if x != g]
                else:
                    up_c = [x for x in up_c if x != g]

        st.pred_up = up_c
        st.pred_down = dn_c
        st.submitted = True
        st.tool_trace.append(
            {
                "tool": "submit_prediction",
                "n_up": len(up_c),
                "n_down": len(dn_c),
                "n_overlap_resolved": len(overlap),
            }
        )
        return f"SUBMITTED_OK: accepted {len(up_c)} upregulated and {len(dn_c)} downregulated genes."

    return [
        read_handbook_sections,
        search_handbook,
        query_similar_experiments,
        query_individual_experiments,
        query_backdrop,
        submit_prediction,
    ]


async def run_single_agent_query(
    row: dict[str, Any],
    *,
    modality: str,
    archive: GeneArchiveEngine | DrugArchiveEngine,
    handbook: HandbookStore,
    instructions: str,
    openai_client: Any,
    model_name: str = DEFAULT_MODEL,
    reasoning_effort: str | None = "high",
    max_turns: int = 3,
    max_retries: int = 5,
    max_tokens: int = 32768,
) -> dict[str, Any]:
    """Run one bounded multi-turn CellCodex inference episode and return predictions + tool trace."""
    cl = str(row["cell_line"]).strip()
    pert = str(row["gene_target"]).strip().upper() if modality == "gene_crispri" else str(row["drug_name"]).strip()
    dose = None if modality == "gene_crispri" else (float(row["dose"]) if row.get("dose") not in (None, "") else None)
    sk = f"{cl}||{pert}" if modality == "gene_crispri" else f"{cl}||{pert}||{row.get('dose', '')}"

    user_msg, t0_meta = build_query_user_message(row, modality=modality, archive=archive)
    tools = create_cellcodex_tools(modality)

    class TurnBudgetHooks(RunHooks):
        async def on_llm_start(
            self, context: RunContextWrapper[QuerySessionState], agent: Agent, system_prompt: Any, input_items: Any
        ) -> None:
            context.context.llm_turn_idx += 1

        async def on_llm_end(
            self, context: RunContextWrapper[QuerySessionState], agent: Agent, response: Any
        ) -> None:
            if not context.context.submitted:
                context.context.lookup_rounds_done += 1

    model = OpenAIChatCompletionsModel(model=model_name, openai_client=openai_client)

    t0 = time.time()
    last_err = ""
    n_timeout = 0
    for attempt in range(max_retries):
        eff_now = "medium" if (n_timeout >= 1 and reasoning_effort == "high") else reasoning_effort
        extra_now = {"reasoning_effort": eff_now} if eff_now else None
        agent = Agent(
            name=f"CellCodex_{modality}",
            instructions=instructions,
            model=model,
            tools=tools,
            tool_use_behavior=StopAtTools(stop_at_tool_names=["submit_prediction"]),
            model_settings=ModelSettings(
                max_tokens=max_tokens,
                parallel_tool_calls=True,
                extra_body=extra_now,
            ),
        )
        st = QuerySessionState(
            modality=modality,
            cell_line=cl,
            pert_name=pert,
            dose=dose,
            archive=archive,
            handbook=handbook,
            max_turns=max_turns,
        )
        try:
            async def _drain_stream() -> Any:
                streamed = Runner.run_streamed(
                    agent,
                    user_msg,
                    context=st,
                    hooks=TurnBudgetHooks(),
                    max_turns=max_turns + 2,
                )
                async for _event in streamed.stream_events():
                    pass
                return streamed

            res = await asyncio.wait_for(_drain_stream(), timeout=540.0)
            usage_totals = {"input_tokens": 0, "output_tokens": 0, "total_tokens": 0, "requests": 0}
            for rr in getattr(res, "raw_responses", []) or []:
                u = getattr(rr, "usage", None)
                if u is not None:
                    usage_totals["input_tokens"] += int(getattr(u, "input_tokens", 0) or 0)
                    usage_totals["output_tokens"] += int(getattr(u, "output_tokens", 0) or 0)
                    usage_totals["total_tokens"] += int(getattr(u, "total_tokens", 0) or 0)
                    usage_totals["requests"] += int(getattr(u, "requests", 1) or 1)

            if not st.submitted and res.final_output:
                parsed = parse_deg_response(str(res.final_output))
                if parsed.get("parse_ok"):
                    st.pred_up = _clean_symbol_list(parsed.get("upregulated") or [])
                    st.pred_down = _clean_symbol_list(parsed.get("downregulated") or [])
                    if modality == "gene_crispri":
                        st.pred_up = [g for g in st.pred_up if g != pert]
                        st.pred_down = [g for g in st.pred_down if g != pert]
                    st.submitted = True

            if not st.submitted:
                raise RuntimeError(f"Agent finished {st.llm_turn_idx} turns without calling submit_prediction.")

            return {
                "sample_key": sk,
                "modality": modality,
                "cell_line": cl,
                "gene_target": pert if modality == "gene_crispri" else "",
                "drug_name": pert if modality != "gene_crispri" else "",
                "dose": dose,
                "generalization_quadrant": row.get("generalization_quadrant", ""),
                "api_ok": True,
                "parse_ok": True,
                "pred_up": st.pred_up,
                "pred_down": st.pred_down,
                "n_turns": st.llm_turn_idx,
                "tier0_meta": t0_meta,
                "tool_trace": st.tool_trace,
                "usage": usage_totals,
                "latency_sec": round(time.time() - t0, 2),
                "error": "",
            }
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
            is_rate = ("503" in last_err) or ("429" in last_err)
            is_to = any(c in last_err for c in ("502", "524", "Timeout", "timeout"))
            if is_to:
                n_timeout += 1
            print(f"    [retry {attempt + 1}/{max_retries} eff={eff_now}] {sk}: {last_err[:110]}", flush=True)
            wait_s = (
                min(20.0 + 10.0 * attempt, 50.0)
                if is_rate
                else (min(8.0 * (2**attempt), 40.0) if is_to else min(3.0 * (2**attempt), 20.0))
            )
            await asyncio.sleep(wait_s)

    return {
        "sample_key": sk,
        "modality": modality,
        "cell_line": cl,
        "gene_target": pert if modality == "gene_crispri" else "",
        "drug_name": pert if modality != "gene_crispri" else "",
        "dose": dose,
        "generalization_quadrant": row.get("generalization_quadrant", ""),
        "api_ok": False,
        "parse_ok": False,
        "pred_up": [],
        "pred_down": [],
        "n_turns": 0,
        "tier0_meta": t0_meta,
        "tool_trace": [],
        "usage": {},
        "latency_sec": round(time.time() - t0, 2),
        "error": last_err,
    }


__all__ = [
    "QuerySessionState",
    "build_agent_instructions",
    "build_query_user_message",
    "create_cellcodex_tools",
    "make_async_openai_client",
    "run_single_agent_query",
]
