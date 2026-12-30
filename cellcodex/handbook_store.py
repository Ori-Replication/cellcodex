"""Hierarchical Reference Handbook store serving section-reading and keyword-search tools."""

from __future__ import annotations

import json
import math
from pathlib import Path
import re
from typing import Any


class HandbookStore:
    """Loads a compiled CellCodex Reference Handbook directory (Core + Volumes I-III)."""

    def __init__(self, book_dir: str | Path) -> None:
        self.book_dir = Path(book_dir)
        manifest_p = self.book_dir / "manifest.json"
        if not manifest_p.exists():
            raise FileNotFoundError(f"Handbook manifest not found: {manifest_p}")
        self.manifest: dict[str, Any] = json.loads(manifest_p.read_text(encoding="utf-8"))

        core_rel = self.manifest.get("core_file", "core.md")
        self.core_text: str = (self.book_dir / core_rel).read_text(encoding="utf-8").strip()

        self.sections: dict[str, dict[str, Any]] = {}
        self.section_order: list[str] = []
        for sec in self.manifest.get("sections", []):
            sid = str(sec["id"]).strip()
            fpath = self.book_dir / sec["file"]
            text = fpath.read_text(encoding="utf-8").strip() if fpath.exists() else ""
            self.sections[sid] = {
                "id": sid,
                "volume": str(sec.get("volume", "mechanisms")),
                "title": str(sec.get("title", sid)),
                "summary": str(sec.get("summary", "")),
                "keywords": list(sec.get("keywords") or []),
                "text": text,
                "paragraphs": [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()],
            }
            self.section_order.append(sid)

        self.toc_markdown: str = self._build_toc_markdown()

    def _build_toc_markdown(self) -> str:
        """Render hierarchical Table of Contents grouped by volume."""
        vol_titles = {
            "platform": "Volume I — Assay Platform Reference",
            "cell_line": "Volume II — Training Cell-Line Reference (Training CLs Only)",
            "mechanisms": "Volume III — Mechanistic & Pharmacological Reference Sections",
        }
        grouped: dict[str, list[dict[str, Any]]] = {"platform": [], "cell_line": [], "mechanisms": []}
        for sid in self.section_order:
            s = self.sections[sid]
            v = s["volume"] if s["volume"] in grouped else "mechanisms"
            grouped[v].append(s)

        lines: list[str] = ["## Reference Handbook Table of Contents"]
        for vk in ("platform", "cell_line", "mechanisms"):
            secs = grouped[vk]
            if not secs:
                continue
            lines.append(f"\n### {vol_titles[vk]}")
            for s in secs:
                kw = f" | Keywords: {', '.join(s['keywords'][:10])}" if s["keywords"] else ""
                lines.append(f"- **`{s['id']}` — {s['title']}**: {s['summary']}{kw}")
        return "\n".join(lines)

    def read_sections(self, section_ids: list[str]) -> str:
        """Open and return the full text of any requested handbook sections."""
        if not section_ids:
            return "No section_ids provided."
        seen: set[str] = set()
        out: list[str] = []
        missing: list[str] = []

        id_map_low = {sid.lower(): sid for sid in self.section_order}
        for raw in section_ids:
            key = str(raw or "").strip()
            if not key:
                continue
            sid = self.sections[key]["id"] if key in self.sections else id_map_low.get(key.lower())
            if not sid:
                cands = [s for s in self.section_order if key.lower() in s.lower()]
                sid = cands[0] if len(cands) == 1 else None
            if not sid:
                missing.append(key)
                continue
            if sid in seen:
                continue
            seen.add(sid)
            s = self.sections[sid]
            out.append(f"=== SECTION `{sid}`: {s['title']} ===\n\n{s['text']}")

        if missing:
            out.append(
                f"[Warning] Unrecognized section_ids ignored: {', '.join(missing)}. "
                f"Valid IDs: {', '.join(self.section_order)}"
            )
        return "\n\n---\n\n".join(out) if out else "No valid section IDs found."

    def search_handbook(
        self,
        queries: list[str],
        *,
        max_hits_total: int = 5,
        max_words_per_snippet: int = 75,
    ) -> str:
        """Rarity-weighted keyword snippet search returning <= `max_hits_total` excerpts with section IDs."""
        clean_qs = [str(q or "").strip() for q in (queries or []) if str(q or "").strip()][:3]
        if not clean_qs:
            return "No search queries provided."

        all_hits: list[tuple[float, str, str, str]] = []
        broad_warnings: list[str] = []

        for q in clean_qs:
            q_low = q.lower()
            pat = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(q) + r"(?![A-Za-z0-9_])", re.IGNORECASE)
            matched_paras: list[tuple[int, str, str, str]] = []
            for sid in self.section_order:
                s = self.sections[sid]
                for para in s["paragraphs"]:
                    if para.startswith("#") and "\n" not in para:
                        continue
                    cnt = len(pat.findall(para))
                    if cnt == 0 and len(q) >= 5 and q_low in para.lower():
                        cnt = 1
                    if cnt > 0:
                        matched_paras.append((cnt, sid, s["title"], para))

            n_match = len(matched_paras)
            if n_match == 0:
                continue
            if n_match > 15:
                broad_warnings.append(
                    f"Query `{q}` matched {n_match} paragraphs across the handbook (broad); "
                    "showing only top snippets — prefer `read_handbook_sections` from the TOC or a more specific term."
                )

            idf = math.log((len(self.section_order) * 6.0 + 1.0) / (n_match + 1.0)) + 0.5
            matched_paras.sort(key=lambda x: (-x[0], len(x[3])))
            per_sec: dict[str, int] = {}
            for cnt, sid, title, para in matched_paras:
                if per_sec.get(sid, 0) >= 1:
                    continue
                per_sec[sid] = 1
                snip = self._extract_snippet(para, q, max_words=max_words_per_snippet)
                score = idf * (1.0 + 0.35 * min(cnt, 4))
                all_hits.append((score, sid, title, f"[{q}] {snip}"))

        if not all_hits:
            return (
                f"No exact handbook matches for: {', '.join(clean_qs)}. "
                "Check the Table of Contents and call `read_handbook_sections` for broader biological context."
            )

        all_hits.sort(key=lambda x: -x[0])
        chosen: list[tuple[str, str, str]] = []
        seen_sig: set[tuple[str, str]] = set()
        for _, sid, title, snip in all_hits:
            sig = (sid, snip[:60])
            if sig in seen_sig:
                continue
            seen_sig.add(sig)
            chosen.append((sid, title, snip))
            if len(chosen) >= max_hits_total:
                break

        lines: list[str] = [
            f"### Handbook Search Results (top {len(chosen)} snippets; call `read_handbook_sections` for full context)"
        ]
        for w in broad_warnings:
            lines.append(f"- **Note:** {w}")
        for sid, title, snip in chosen:
            lines.append(f"- **`{sid}` ({title})**: {snip}")
        return "\n".join(lines)

    @staticmethod
    def _extract_snippet(para: str, query: str, max_words: int = 75) -> str:
        clean = re.sub(r"\s+", " ", para).strip()
        words = clean.split(" ")
        if len(words) <= max_words:
            return clean
        q_low = query.lower()
        hit_pos = 0
        for idx, w in enumerate(words):
            if q_low in w.lower():
                hit_pos = idx
                break
        half = max_words // 2
        start = max(0, min(hit_pos - half, len(words) - max_words))
        end = start + max_words
        prefix = "..." if start > 0 else ""
        suffix = "..." if end < len(words) else ""
        return prefix + " ".join(words[start:end]) + suffix
