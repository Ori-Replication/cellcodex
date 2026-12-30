"""Self-contained HGNC protein-coding gene symbol and unambiguous alias resolver."""

from __future__ import annotations

import csv
from functools import lru_cache
import os
from pathlib import Path

_DEFAULT_HGNC = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "metadata"
    / "hgnc_protein_coding_aliases.tsv"
)


def _hgnc_path() -> Path:
    return Path(os.environ.get("HGNC_GENE_FILE", str(_DEFAULT_HGNC)))


@lru_cache(maxsize=4)
def _load_hgnc_tables(path_str: str) -> tuple[frozenset[str], frozenset[str], dict[str, str]]:
    path = Path(path_str)
    if not path.exists():
        return frozenset(), frozenset(), {}
    symbols: set[str] = set()
    upper_symbols: set[str] = set()
    alias_candidates: dict[str, set[str]] = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            sym = str(row.get("symbol", "")).strip()
            if not sym:
                continue
            sym_u = sym.upper()
            symbols.add(sym)
            upper_symbols.add(sym_u)
            for col in ("alias_symbol", "prev_symbol"):
                raw_aliases = str(row.get(col, "") or "").strip()
                if not raw_aliases:
                    continue
                for tok in raw_aliases.replace('"', "").split("|"):
                    alias = tok.strip().upper()
                    if alias and alias != sym_u:
                        alias_candidates.setdefault(alias, set()).add(sym_u)

    unambiguous_aliases = {
        alias: next(iter(targets))
        for alias, targets in alias_candidates.items()
        if len(targets) == 1 and alias not in upper_symbols
    }
    return frozenset(symbols), frozenset(upper_symbols), unambiguous_aliases


def load_hgnc_symbols() -> frozenset[str]:
    """Return official HGNC protein-coding gene symbols."""
    return _load_hgnc_tables(str(_hgnc_path()))[0]


def load_hgnc_upper_symbols() -> frozenset[str]:
    """Return uppercase official HGNC protein-coding gene symbols."""
    return _load_hgnc_tables(str(_hgnc_path()))[1]


def load_hgnc_alias_map() -> dict[str, str]:
    """Return unambiguous uppercase alias/previous-symbol -> official HGNC symbol mapping."""
    return _load_hgnc_tables(str(_hgnc_path()))[2]
