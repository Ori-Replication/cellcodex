"""Modular chapter-routed textbook library (CellCodex).

Solves the 38k-token flat-textbook context bottleneck while scaling indefinitely:
- Always includes core chapters (`00_core.md`, `01_cell_context.md`: ~4-5k tokens).
- Stores specialized pathway/mechanism domains in `chapters/ch01.md ... chNN.md`.
- Routes batches of 50 targets/drugs per tiny LLM call (pure world knowledge, zero leakage)
  to select the top-k (default 3) relevant pathway chapters per query -> keeps inference
  context crisp at ~10k-14k textbook tokens (saving ~40% input tokens and preventing dilution).
- Updates only touched chapters in parallel at `max` effort, each strictly under 50k tokens.
"""

from __future__ import annotations

from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import math
from pathlib import Path
import re
from typing import Any

from cellcodex.api_client import QuotaExhaustedError, call_chat_completion
from cellcodex.reflection.consolidator import format_kb_entry
from cellcodex.reflection.prompts import (
    CHAPTER_ROUTER_SYSTEM_PROMPT,
    CHAPTER_UPDATE_SYSTEM_PROMPT,
)

_JSON_FENCE_RE = re.compile(r"```(?:json)?\s*([\s\S]*?)```", re.IGNORECASE)
_TOKEN_RE = re.compile(r"[A-Za-z0-9_+-]{2,}")
_GENE_SYMBOL_RE = re.compile(r"\b[A-Z][A-Z0-9-]{1,12}\b")


def _extract_summary(chapter_text: str, max_chars: int = 260) -> str:
    """Build a compact 1-2 sentence TOC summary from a chapter's subheadings / first paragraph."""
    h3s = [l.lstrip("#").strip() for l in chapter_text.splitlines() if l.startswith("### ")]
    if h3s:
        s = "; ".join(h3s[:6])
        return s[:max_chars]
    paras = [l.strip() for l in chapter_text.splitlines() if l.strip() and not l.startswith("#") and not l.startswith("|")]
    return (" ".join(paras[:2]))[:max_chars]


def split_flat_textbook_into_library(
    flat_textbook_path: Path,
    library_dir: Path,
    *,
    n_core_chapters: int = 2,
) -> dict[str, Any]:
    """Deterministically split a flat markdown textbook into a modular chapter library (0 API calls).

    Auto-detects whether chapters use `# ` (with `## ` subsections) or `## ` (with `### ` subsections).
    """
    txt = flat_textbook_path.read_text(encoding="utf-8")
    lines = txt.splitlines()

    h1_count = sum(1 for l in lines if l.startswith("# "))
    h2_count = sum(1 for l in lines if l.startswith("## "))
    use_h1 = (h1_count >= 5) and (h2_count > 18 or h1_count <= 16)
    ch_prefix = "# " if use_h1 else "## "

    preamble: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    cur_title: str | None = None
    cur_body: list[str] = []

    for line in lines:
        if line.startswith(ch_prefix):
            if cur_title is not None:
                sections.append((cur_title, cur_body))
            cur_title = line[len(ch_prefix) :].strip()
            # Normalize chapter heading to `## ` and subsections down by 1 level if splitting on `# `
            norm_line = f"## {cur_title}" if use_h1 else line
            cur_body = [norm_line]
        else:
            if cur_title is None:
                preamble.append(line)
            else:
                if use_h1 and line.startswith("##"):
                    cur_body.append("#" + line)
                else:
                    cur_body.append(line)
    if cur_title is not None:
        sections.append((cur_title, cur_body))

    # If the very first `# ` heading was just a document title banner (unnumbered & < 250 words while next is numbered), fold it into preamble!
    if use_h1 and len(sections) > n_core_chapters + 2:
        first_words = len("\n".join(sections[0][1]).split())
        if first_words < 250 and not re.match(r"^\d+[\.\s]", sections[0][0]) and re.match(r"^\d+[\.\s]", sections[1][0]):
            preamble = [f"# {sections[0][0]}"] + sections[0][1][1:] + preamble
            sections = sections[1:]

    if len(sections) <= n_core_chapters:
        raise ValueError(f"Expected >{n_core_chapters} chapters in {flat_textbook_path}, found {len(sections)}")

    library_dir.mkdir(parents=True, exist_ok=True)
    chap_dir = library_dir / "chapters"
    chap_dir.mkdir(parents=True, exist_ok=True)

    core_meta: list[dict[str, Any]] = []
    for idx, (title, body) in enumerate(sections[:n_core_chapters]):
        fname = f"{idx:02d}_{'core' if idx == 0 else 'cell_context'}.md"
        content = ("\n".join(preamble).strip() + "\n\n" if idx == 0 and preamble else "") + "\n".join(body).strip()
        (library_dir / fname).write_text(content + "\n", encoding="utf-8")
        core_meta.append(
            {
                "id": f"core{idx:02d}",
                "title": title,
                "file": fname,
                "words": len(content.split()),
                "chars": len(content),
                "summary": _extract_summary(content),
            }
        )

    chapters_meta: list[dict[str, Any]] = []
    for ci, (title, body) in enumerate(sections[n_core_chapters:], 1):
        cid = f"ch{ci:02d}"
        fname = f"chapters/{cid}.md"
        content = "\n".join(body).strip()
        (library_dir / fname).write_text(content + "\n", encoding="utf-8")
        chapters_meta.append(
            {
                "id": cid,
                "title": title,
                "file": fname,
                "words": len(content.split()),
                "chars": len(content),
                "summary": _extract_summary(content),
            }
        )

    manifest = {
        "source": str(flat_textbook_path),
        "core": core_meta,
        "chapters": chapters_meta,
    }
    (library_dir / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return manifest


class ChapterLibrary:
    """Loads a modular chapter library, caches target->chapter routes, and assembles per-target textbooks."""

    def __init__(self, library_dir: Path) -> None:
        self.library_dir = library_dir
        self.manifest = json.loads((library_dir / "manifest.json").read_text(encoding="utf-8"))
        self.core_texts: list[str] = [
            (library_dir / c["file"]).read_text(encoding="utf-8").strip() for c in self.manifest["core"]
        ]
        self.chapter_texts: dict[str, str] = {
            c["id"]: (library_dir / c["file"]).read_text(encoding="utf-8").strip() for c in self.manifest["chapters"]
        }
        self.valid_chapter_ids: list[str] = [c["id"] for c in self.manifest["chapters"]]
        self._routing_cache_path = library_dir / "routing_cache.json"
        self.routing_cache: dict[str, list[str]] = (
            json.loads(self._routing_cache_path.read_text(encoding="utf-8"))
            if self._routing_cache_path.exists()
            else {}
        )

    def toc_text(self) -> str:
        lines = []
        for c in self.manifest["chapters"]:
            lines.append(f"- `{c['id']}`: **{c['title']}** — {c['summary']}")
        return "\n".join(lines)

    def save_routing_cache(self) -> None:
        self._routing_cache_path.write_text(
            json.dumps(self.routing_cache, indent=2, ensure_ascii=False, sort_keys=True),
            encoding="utf-8",
        )

    def ensure_routes(
        self,
        targets: list[str],
        *,
        base_url: str,
        api_key: str,
        model: str,
        top_k: int = 3,
        batch_size: int = 50,
        modality: str = "gene_crispri",
        bypass_proxy: bool = False,
    ) -> dict[str, list[str]]:
        """Batch-route any uncached targets to their top-k pathway chapters (~1 call per 50 targets)."""
        norm_targets = sorted({str(t).strip() for t in targets if str(t).strip()})
        todo = [t for t in norm_targets if t not in self.routing_cache]
        if not todo:
            return self.routing_cache

        sys_prompt = CHAPTER_ROUTER_SYSTEM_PROMPT.replace("{top_k}", str(top_k))
        toc = self.toc_text()
        valid_set = set(self.valid_chapter_ids)
        default_fallback = self.valid_chapter_ids[:top_k]
        kind_label = "human genes (CRISPRi knockdown targets)" if modality == "gene_crispri" else "small-molecule drugs"

        print(
            f"[router] Routing {len(todo)} uncached targets into {len(self.valid_chapter_ids)} chapters "
            f"(top_k={top_k}, batch_size={batch_size})",
            flush=True,
        )

        for i in range(0, len(todo), batch_size):
            batch = todo[i : i + batch_size]
            user_prompt = (
                f"=== SPECIALIZED CHAPTERS (Table of Contents) ===\n{toc}\n\n"
                f"=== PERTURBATION TARGETS ({kind_label}, n={len(batch)}) ===\n"
                + json.dumps(batch, ensure_ascii=False)
                + f"\n\nReturn ONLY the JSON object mapping each exact target string to its top {top_k} chapter IDs."
            )
            res = call_chat_completion(
                base_url=base_url,
                api_key=api_key,
                model=model,
                messages=[
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=8192,
                reasoning_effort="low",
                bypass_proxy=bypass_proxy,
            )
            if not res["ok"]:
                raise RuntimeError(f"Router batch failed: {res['error']}")

            parsed = _parse_json_dict(res["content"])
            for t in batch:
                raw_ids = parsed.get(t) or parsed.get(t.upper()) or parsed.get(t.lower()) or []
                if isinstance(raw_ids, str):
                    raw_ids = [raw_ids]
                cleaned = []
                for cid in raw_ids:
                    cs = str(cid).strip()
                    if cs in valid_set and cs not in cleaned:
                        cleaned.append(cs)
                self.routing_cache[t] = cleaned[:top_k] if cleaned else list(default_fallback)
            self.save_routing_cache()

        return self.routing_cache

    def assemble_for_target(self, target: str, *, top_k: int = 3) -> str:
        """Return Core + Cell Context + Top-k routed pathway chapters for `target`."""
        t = str(target).strip()
        cids = self.routing_cache.get(t) or self.valid_chapter_ids[:top_k]
        parts = list(self.core_texts)
        for cid in cids[:top_k]:
            if cid in self.chapter_texts:
                parts.append(self.chapter_texts[cid])
        return "\n\n---\n\n".join(parts)

    def make_resolver(self, *, top_k: int = 3):
        def _resolve(row: dict[str, Any]) -> str:
            t = str(row.get("drug_name") or row.get("gene_target") or "").strip()
            return self.assemble_for_target(t, top_k=top_k)
        return _resolve


def _parse_json_dict(raw_text: str) -> dict[str, Any]:
    txt = str(raw_text or "").strip()
    cands = [m.strip() for m in _JSON_FENCE_RE.findall(txt)]
    s, e = txt.find("{"), txt.rfind("}")
    if s != -1 and e > s:
        cands.append(txt[s : e + 1])
    for c in cands:
        try:
            obj = json.loads(c)
            if isinstance(obj, dict):
                return obj
        except Exception:
            continue
    return {}


def assign_kb_entries_to_chapters(
    kb_entries: list[dict[str, Any]],
    library: ChapterLibrary,
    *,
    top_chapters_per_entry: int = 2,
) -> dict[str, list[dict[str, Any]]]:
    """Assign each KB reflection note to relevant chapters (core00/core01 + top matching pathway chapters) via TF-IDF."""
    # Build TF-IDF vectors over chapter texts (only specialized chapters)
    chap_ids = list(library.valid_chapter_ids)
    chap_toks: dict[str, Counter[str]] = {}
    df: Counter[str] = Counter()
    for cid in chap_ids:
        toks = Counter(w.lower() for w in _TOKEN_RE.findall(library.chapter_texts[cid]))
        chap_toks[cid] = toks
        for w in toks:
            df[w] += 1
    n_c = max(1, len(chap_ids))

    chap_vecs: dict[str, dict[str, float]] = {}
    for cid, toks in chap_toks.items():
        v = {w: (1.0 + math.log(tf)) * (math.log((n_c + 1.0) / (df[w] + 1.0)) + 1.0) for w, tf in toks.items()}
        nrm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        chap_vecs[cid] = {w: val / nrm for w, val in v.items()}

    buckets: dict[str, list[dict[str, Any]]] = {c["id"]: [] for c in library.manifest["core"]}
    for cid in chap_ids:
        buckets[cid] = []

    cell_line_re = re.compile(
        r"\b(TP53|RB1|K562|HepG2|HCT116|HEK293T|RPE1|Jurkat|SW480|BT-474|PANC-1|A549|HT-29|lineage|cell[- ]line|mutant|wild[- ]type)\b",
        re.I,
    )
    core_re = re.compile(
        r"\b(breadth|magnitude|scale|sparse|empty|over-?predict|under-?predict|background|generic|housekeeping|false positive|cell count|off-target|pseudogene|direction)\b",
        re.I,
    )

    for entry in kb_entries:
        txt = f"{' '.join(entry.get('targets') or [])} {entry.get('explanation') or ''}"
        # Route cell-line notes to core01, macro-scale / cross-domain calibration notes to core00
        # (Do NOT dump every raw `error` note into core00; that caused 2.5x prohibition bloat!)
        if len(library.manifest["core"]) >= 2 and cell_line_re.search(txt):
            buckets["core01"].append(entry)
        if core_re.search(txt):
            buckets["core00"].append(entry)

        # Match against pathway chapters by target route (if cached) + TF-IDF similarity
        scores: dict[str, float] = {}
        e_toks = Counter(w.lower() for w in _TOKEN_RE.findall(txt))
        e_vec = {w: (1.0 + math.log(tf)) * (math.log((n_c + 1.0) / (df.get(w, 0) + 1.0)) + 1.0) for w, tf in e_toks.items()}
        enrm = math.sqrt(sum(x * x for x in e_vec.values())) or 1.0
        e_vec = {w: val / enrm for w, val in e_vec.items()}

        cached_boost: set[str] = set()
        for tg in entry.get("targets") or []:
            if tg in library.routing_cache:
                cached_boost.update(library.routing_cache[tg][:2])

        for cid in chap_ids:
            cv = chap_vecs[cid]
            sim = sum(val * cv.get(w, 0.0) for w, val in e_vec.items())
            if cid in cached_boost:
                sim += 0.25
            scores[cid] = sim

        top_cids = sorted(chap_ids, key=lambda c: -scores[c])[:top_chapters_per_entry]
        for cid in top_cids:
            if scores[cid] > 0.03:
                buckets[cid].append(entry)

    return buckets


def select_balanced_notes_for_chapter(
    notes: list[dict[str, Any]],
    budget_chars: int,
    *,
    max_error_ratio: float = 0.35,
) -> tuple[list[str], int, int]:
    """Select chapter-update notes within `budget_chars` while capping `error` share at `<= max_error_ratio`.

    Prioritizes gene-rich `miss` and `hit` notes first so high-confidence FP-suppression `error` notes
    cannot crowd out new downstream HGNC modules or induce progressive list shrinkage.
    Returns `(formatted_blocks, n_pos_selected, n_err_selected)`.
    """
    pos_notes = [e for e in notes if e.get("type") != "error"]
    err_notes = [e for e in notes if e.get("type") == "error"]

    def _pos_rank(e: dict[str, Any]) -> tuple[int, int, int, str]:
        # Prioritize miss slightly ahead of hit at equal confidence, and gene-rich mechanistic explanations
        is_miss = 1 if e.get("type") == "miss" else 0
        n_genes = len(set(_GENE_SYMBOL_RE.findall(str(e.get("explanation") or ""))))
        return (-int(e.get("confidence", 0)), -is_miss, -min(n_genes, 40), str(e.get("kb_id", "")))

    def _err_rank(e: dict[str, Any]) -> tuple[int, str]:
        return (-int(e.get("confidence", 0)), str(e.get("kb_id", "")))

    pos_sorted = sorted(pos_notes, key=_pos_rank)
    err_sorted = sorted(err_notes, key=_err_rank)

    err_char_cap = int(budget_chars * max_error_ratio)
    pos_char_cap = budget_chars - err_char_cap

    pos_blocks: list[str] = []
    pos_used = 0
    for e in pos_sorted:
        blk = format_kb_entry(e)
        blen = len(blk) + 2
        if pos_used + blen > pos_char_cap and pos_blocks:
            break
        pos_blocks.append(blk)
        pos_used += blen

    # Cap error count so errors never exceed `max_error_ratio` of total selected notes
    if pos_blocks:
        max_err_cnt = max(1, int(math.floor(len(pos_blocks) * max_error_ratio / max(1e-6, 1.0 - max_error_ratio))))
    else:
        max_err_cnt = len(err_sorted)

    err_blocks: list[str] = []
    err_used = 0
    rem_err_budget = min(err_char_cap, max(0, budget_chars - pos_used))
    for e in err_sorted:
        if len(err_blocks) >= max_err_cnt:
            break
        blk = format_kb_entry(e)
        blen = len(blk) + 2
        if err_used + blen > rem_err_budget:
            break
        err_blocks.append(blk)
        err_used += blen

    # If error share used less than its char cap, allow extra miss/hit notes to fill remaining budget!
    rem_total = budget_chars - pos_used - err_used
    if rem_total > 0 and len(pos_blocks) < len(pos_sorted):
        for e in pos_sorted[len(pos_blocks) :]:
            blk = format_kb_entry(e)
            blen = len(blk) + 2
            if blen > rem_total:
                break
            pos_blocks.append(blk)
            pos_used += blen
            rem_total -= blen

    return pos_blocks + err_blocks, len(pos_blocks), len(err_blocks)


def update_chapter_library(
    *,
    prev_library_dir: Path,
    next_library_dir: Path,
    kb_entries: list[dict[str, Any]],
    base_url: str,
    api_key: str,
    model: str,
    max_input_chars: int = 160_000,
    max_error_ratio: float = 0.35,
    reasoning_effort: str = "max",
    max_tokens: int = 32768,
    max_workers: int = 4,
    min_notes_to_update: int = 3,
    bypass_proxy: bool = False,
) -> tuple[ChapterLibrary, dict[str, Any]]:
    """Incrementally revise each touched chapter in parallel (<50k tokens/call, `max` effort)."""
    prev_lib = ChapterLibrary(prev_library_dir)
    next_library_dir.mkdir(parents=True, exist_ok=True)
    (next_library_dir / "chapters").mkdir(parents=True, exist_ok=True)

    buckets = assign_kb_entries_to_chapters(kb_entries, prev_lib)
    all_specs = list(prev_lib.manifest["core"]) + list(prev_lib.manifest["chapters"])

    def _revise_one(spec: dict[str, Any]) -> tuple[str, dict[str, Any], int, int, bool]:
        cid = spec["id"]
        rel_file = spec["file"]
        out_file = next_library_dir / rel_file
        old_text = (prev_library_dir / rel_file).read_text(encoding="utf-8").strip()
        notes = buckets.get(cid) or []

        if out_file.exists() and out_file.read_text(encoding="utf-8").strip():
            cached_txt = out_file.read_text(encoding="utf-8").strip()
            new_spec = {
                **spec,
                "words": len(cached_txt.split()),
                "chars": len(cached_txt),
                "summary": _extract_summary(cached_txt),
            }
            return cid, new_spec, 0, 0, False

        if len(notes) < min_notes_to_update:
            out_file.write_text(old_text + "\n", encoding="utf-8")
            return cid, dict(spec), 0, 0, False

        budget = max(20_000, max_input_chars - len(old_text) - 2000)
        selected_blocks, n_pos, n_err = select_balanced_notes_for_chapter(
            notes,
            budget_chars=budget,
            max_error_ratio=max_error_ratio,
        )
        word_budget = "1,000–1,600" if cid.startswith("core") else "1,600–2,600"
        sys_prompt = CHAPTER_UPDATE_SYSTEM_PROMPT.replace("{word_budget}", word_budget)

        user_prompt = (
            f"=== EXISTING CHAPTER ({spec['title']}) ===\n{old_text}\n\n"
            f"=== NEW HIGH-CONFIDENCE REFLECTION NOTES (n={len(selected_blocks)}: "
            f"{n_pos} hit/miss, {n_err} error) ===\n"
            + "\n\n".join(selected_blocks)
        )
        res: dict[str, Any] = {"ok": False, "content": "", "error": ""}
        for outer_try in range(4):
            res = call_chat_completion(
                base_url=base_url,
                api_key=api_key,
                model=model,
                messages=[
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=max_tokens,
                reasoning_effort=reasoning_effort,
                timeout=900,
                bypass_proxy=bypass_proxy,
            )
            if res["ok"] and res["content"].strip():
                break
            if outer_try < 3:
                import time as _time
                print(f"  [chapter_update:{cid}] transient failure try {outer_try+1}/4 ({res['error'][:80]}), retrying after 30s...", flush=True)
                _time.sleep(30)
        if not res["ok"] or not res["content"].strip():
            raise RuntimeError(f"Chapter update failed for {cid}: {res['error']}")

        new_txt = res["content"].strip()
        out_file.write_text(new_txt + "\n", encoding="utf-8")
        u = res.get("usage") or {}
        pt, ct = int(u.get("prompt_tokens") or 0), int(u.get("completion_tokens") or 0)
        n_sym = len(set(_GENE_SYMBOL_RE.findall(new_txt)))
        print(
            f"  [chapter_update:{cid}] notes={len(selected_blocks)}(pos={n_pos},err={n_err}) | "
            f"{len(old_text):,} -> {len(new_txt):,} chars ({len(new_txt.split()):,} words, ~{n_sym} syms) "
            f"pt={pt} ct={ct}",
            flush=True,
        )
        new_spec = {
            **spec,
            "words": len(new_txt.split()),
            "chars": len(new_txt),
            "summary": _extract_summary(new_txt),
        }
        return cid, new_spec, pt, ct, True

    updated_specs: dict[str, dict[str, Any]] = {}
    tot_pt, tot_ct, n_updated = 0, 0, 0
    pool = ThreadPoolExecutor(max_workers=min(max_workers, len(all_specs)))
    try:
        futs = [pool.submit(_revise_one, sp) for sp in all_specs]
        for fut in as_completed(futs):
            cid, nsp, pt, ct, did_up = fut.result()
            updated_specs[cid] = nsp
            tot_pt += pt
            tot_ct += ct
            if did_up:
                n_updated += 1
    except QuotaExhaustedError:
        pool.shutdown(wait=False, cancel_futures=True)
        raise
    finally:
        pool.shutdown(wait=True)

    new_manifest = {
        "source": str(prev_library_dir),
        "core": [updated_specs[c["id"]] for c in prev_lib.manifest["core"]],
        "chapters": [updated_specs[c["id"]] for c in prev_lib.manifest["chapters"]],
    }
    (next_library_dir / "manifest.json").write_text(
        json.dumps(new_manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    # Carry over routing cache (same chapter IDs/domains)
    if prev_lib.routing_cache:
        (next_library_dir / "routing_cache.json").write_text(
            json.dumps(prev_lib.routing_cache, indent=2, ensure_ascii=False, sort_keys=True),
            encoding="utf-8",
        )
    meta = {
        "prev_library": str(prev_library_dir),
        "next_library": str(next_library_dir),
        "n_chapters_updated": n_updated,
        "total_words": sum(s["words"] for s in updated_specs.values()),
        "prompt_tokens": tot_pt,
        "completion_tokens": tot_ct,
    }
    (next_library_dir / "update_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return ChapterLibrary(next_library_dir), meta
