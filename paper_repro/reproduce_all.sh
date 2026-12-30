#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

echo "=== 1/3 Verifying 960/960 CellCodex predictions ==="
python scripts/evaluate_predictions.py --write-reports

echo "=== 2/3 Generating all 8 EN + 8 ZH LaTeX tables ==="
python paper_repro/build_tables.py

echo "=== 3/3 Rendering all 5 vector figures (requires Playwright Chromium) ==="
python paper_repro/make_fig1_architecture.py
python paper_repro/make_fig2_benchmark_splits.py
python paper_repro/make_fig3_gene560_benchmark.py
python paper_repro/make_fig4_drug400_benchmark.py
python paper_repro/make_fig5_agent_behavior.py

echo "=== All tables and figures reproduced cleanly under paper_repro/ ==="
