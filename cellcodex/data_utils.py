"""Data loading, empirical frequency metadata, and stratified splitting helpers."""

from __future__ import annotations

import gzip
import json
from pathlib import Path
import random
from typing import Any


def repo_root() -> Path:
    """Return the root directory of the CellCodex repository."""
    return Path(__file__).resolve().parents[1]


def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    p = Path(path)
    if str(p).endswith(".gz"):
        with gzip.open(p, "rt", encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    with p.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def save_jsonl(rows: list[dict[str, Any]], path: str | Path) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def load_gene_freq(path: str | Path) -> tuple[dict[str, float], int]:
    obj = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(obj, dict) and "gene_freq" in obj:
        return {k.upper(): float(v) for k, v in obj["gene_freq"].items()}, int(
            obj.get("n_unique_perturbations") or 3000
        )
    return {k.upper(): float(v) for k, v in obj.items()}, 3000


def sample_key(row: dict[str, Any]) -> str:
    cl = str(row.get("cell_line") or "").strip()
    mod = str(row.get("modality") or "")
    if mod in ("drug_small_molecule", "drug_tahoe100m") or (row.get("drug_name") and not row.get("gene_target")):
        dn = str(row.get("drug_name") or row.get("gene_target") or "").strip()
        dose = row.get("dose", "")
        return f"{cl}||{dn}||{dose}"
    tg = str(row.get("gene_target") or "").strip().upper()
    return f"{cl}||{tg}"


def stratified_sample(
    rows: list[dict[str, Any]],
    n: int,
    *,
    strata_keys: tuple[str, ...],
    seed: int = 42,
    unique_by_target: bool = True,
    exclude_keys: set[str] | None = None,
) -> list[dict[str, Any]]:
    """Deterministically sample `n` rows proportionally across strata."""
    rng = random.Random(seed)
    excl = exclude_keys or set()
    pool = [r for r in rows if sample_key(r) not in excl]

    buckets: dict[tuple[str, ...], list[dict[str, Any]]] = {}
    for r in pool:
        k = tuple(str(r.get(sk) or "") for sk in strata_keys)
        buckets.setdefault(k, []).append(r)

    for k in buckets:
        buckets[k].sort(key=sample_key)
        rng.shuffle(buckets[k])

    sorted_keys = sorted(buckets.keys(), key=lambda k: (-len(buckets[k]), k))
    picked: list[dict[str, Any]] = []
    seen_targets: set[str] = set()
    seen_keys: set[str] = set()

    total_pool = len(pool)
    if total_pool == 0 or n <= 0:
        return []
    quotas = {k: max(1, int(round(n * len(buckets[k]) / total_pool))) for k in sorted_keys}

    for k in sorted_keys:
        if len(picked) >= n:
            break
        q = quotas[k]
        taken = 0
        for r in buckets[k]:
            if len(picked) >= n or taken >= q:
                break
            sk = sample_key(r)
            tg = str(r.get("gene_target") or r.get("drug_name") or "").upper()
            if sk in seen_keys:
                continue
            if unique_by_target and tg in seen_targets:
                continue
            picked.append(r)
            seen_keys.add(sk)
            seen_targets.add(tg)
            taken += 1

    while len(picked) < min(n, total_pool):
        progressed = False
        for k in sorted_keys:
            if len(picked) >= n:
                break
            for r in buckets[k]:
                sk = sample_key(r)
                tg = str(r.get("gene_target") or r.get("drug_name") or "").upper()
                if sk in seen_keys:
                    continue
                if unique_by_target and tg in seen_targets:
                    continue
                picked.append(r)
                seen_keys.add(sk)
                seen_targets.add(tg)
                progressed = True
                break
        if not progressed:
            break

    return picked
