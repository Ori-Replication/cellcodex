# CellCodex: An LLM-Based Virtual Cell for Genetic and Pharmacological Perturbations

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)

Official code, compiled reference handbooks, quantitative training databases, full 960-perturbation predictions & reasoning trajectories, and paper reproduction scripts for **CellCodex: An LLM-Based Virtual Cell for Genetic and Pharmacological Perturbations** (Mutian Hong, Westlake University).

<p align="center">
  <img src="paper_repro/assets/fig1_architecture.png" alt="CellCodex Architecture Overview" width="100%">
</p>

## Overview

**CellCodex** is a training-free virtual cell built on a frozen frontier LLM (`GPT-6.3-Astra`) that predicts ranked upregulated and downregulated human protein-coding gene sets for both **CRISPRi genetic knockdowns** and **small-molecule drug treatments (Tahoe-100M)** without task-specific parameter training or baseline expression profiles ($\mu_0$) for unseen cell lines.

CellCodex decouples offline knowledge construction from bounded online inference:
1. **Offline Stage 1 — Iterative Predict–Diagnose–Reflect Compilation (`cellcodex/reflection/`, `scripts/run_reflection.py`)**: Across sequential rounds of training perturbations (6 rounds covering 240 CRISPRi targets; 4 rounds covering 160 drug profiles), the frozen LLM predicts differential expression, audits errors against ground truth, writes per-perturbation biological reflections, and consolidates them into foundational chapters.
2. **Offline Stage 2 — Experimental Database & Hierarchical Reference Handbook (`cellcodex/archive_engine.py`, `handbooks/`, `scripts/build_handbook_*.py`)**: Organizes all training screens (1,849 genetic / 1,744 chemical) into a quantitative Experimental Database (with tiered peer consensus, source-cell-line centering and dose alignment for drugs, and training-only backdrops) and expands the reflection chapters into unified hierarchical Reference Handbooks (**Core + 45 genetic sections**, 120,674 words; **Core + 41 chemical sections**, 110,967 words; zero mentions of held-out test cell lines).
3. **Online Inference — Bounded 3-Round Tool-Guided Reasoning (`cellcodex/agent_runner.py`, `scripts/run_query.py`)**: At inference time, the frozen LLM queries the database and handbook across at most 3 rounds using 5 parallelizable retrieval tools (`read_handbook_sections`, `search_handbook`, `query_similar_experiments`, `query_individual_experiments`, `query_backdrop`) and outputs ranked upregulated/downregulated HGNC gene lists directly via `submit_prediction`.

---

## Headline Benchmark Results (960 Held-Out Perturbations)

| Benchmark | Model | Unseen $\mu_0$ | Dir-F1 | SpecF1 | P@20 | DirAcc | Cent-PDS | Size-Corr |
|---|---|:---:|---:|---:|---:|---:|---:|---:|
| **Genetic (560 CRISPRi)** | GPT-6.3-Astra (Direct) | No | 6.75 | 3.74 | 13.71 | 83.2% | 0.659 | 0.273 |
| | Static Textbook ($N=240$) | No | 10.10 | 5.21 | 21.13 | 89.2% | 0.729 | 0.340 |
| | Best Retrained Baseline (BioEmb-Ridge) | Yes | 14.08 | 6.05 | 30.72 | 88.2% | 0.758 | 0.371 |
| | **CellCodex (Ours)** | **No** | **16.53** | **9.60** | **34.13** | **92.9%** | **0.794** | **0.547** |
| **Chemical (400 Tahoe-100M)** | GPT-6.3-Astra (Direct) | No | 1.53 | 0.89 | 16.01 | 71.1% | 0.544 | 0.087 |
| | Static Textbook ($N=160$) | No | 3.44 | 2.04 | 26.86 | 75.7% | 0.556 | 0.145 |
| | Arc STATE-DEHead | Yes | 23.82 | 12.16 | 48.95 | 87.9% | 0.822 | 0.147 |
| | chemCPA | Yes | 24.20 | 12.69 | 53.70 | 89.1% | 0.831 | 0.123 |
| | BioEmb-Ridge | Yes | 27.14 | 15.27 | 60.03 | 90.2% | 0.835 | 0.197 |
| | **CellCodex (Ours)** | **No** | **27.53** | **15.05** | **62.61** | **89.9%** | **0.849** | **0.289** |

*On the 200 unseen drugs across the 8 training cancer cell lines, CellCodex achieves **30.73 Dir-F1**, **61.75 P@20**, and **0.610 Within-CL Cent-PDS (#1)**, outperforming all neural and bio-embedding baselines across all 8/8 individual cancer lines.*

---

## Repository Structure

```text
CellCodex/
├── cellcodex/
│   ├── api_client.py                 # OpenAI-compatible HTTP SSE & AsyncOpenAI client
│   ├── hgnc.py                       # Self-contained HGNC protein-coding alias resolver
│   ├── archive_engine.py             # Quantitative Experimental Database (Gene & Drug)
│   ├── handbook_store.py             # Hierarchical Reference Handbook reader & search tools
│   ├── agent_runner.py               # Bounded 3-round tool-guided virtual cell agent
│   ├── metrics.py                    # All evaluation metrics (Section 4.2 formulas)
│   ├── data_utils.py                 # Benchmark JSONL & frequency helpers
│   └── reflection/                   # Stage-1 Predict -> Diagnose -> Reflect -> Consolidate
│       ├── prompts.py
│       ├── diagnostics.py
│       ├── reflector.py
│       ├── consolidator.py
│       ├── chapter_library.py
│       └── pipeline.py
├── handbooks/                        # Full compiled Reference Handbooks (verbatim texts)
│   ├── gene/                         # Core Volume + 45 sections (120,674 words)
│   └── drug/                         # Core Volume + 41 sections (110,967 words)
├── data/
│   ├── metadata/                     # Slim HGNC alias TSV & empirical DEG frequencies
│   ├── archives/                     # Compact lossless sparse training archives (train CLs only)
│   ├── gene_benchmark/               # 6 reflection rounds (240) + 3 test suites (560)
│   └── drug_benchmark/               # 4 reflection rounds (160) + 2 test suites (400)
├── scripts/
│   ├── run_query.py                  # Single-perturbation quickstart CLI
│   ├── run_benchmark_gene.py         # Full 560-perturbation CRISPRi runner
│   ├── run_benchmark_drug.py         # Full 400-perturbation Tahoe-100M runner
│   ├── evaluate_predictions.py       # Reproduces exact paper numbers from results/
│   ├── run_reflection.py             # Stage-1 iterative Predict-Diagnose-Reflect runner
│   ├── build_handbook_materials.py   # Stage-2a corpus discoveries & sign-reversal extractor
│   ├── build_handbook_stage1.py      # Stage-2b Core / Platform / Training-CL / TOC builder
│   └── build_handbook_stage2.py      # Stage-2c Volume III drafting & Core-aware rewriter
├── baselines/                        # Clean implementations of all 9 baselines per modality
├── results/                          # Full 960/960 predictions, trajectories & paper_data.json
└── paper_repro/                      # Reproduces all 16 LaTeX tables & 5 vector PDF figures
```

---

## Installation & API Configuration

### 1. Clone and Install Core Package

Core CellCodex inference, reflection, handbook loading, and evaluation require only lightweight dependencies (no PyTorch needed):

```bash
git clone https://github.com/Ori-Replication/cellcodex.git
cd cellcodex
pip install -e .
# or: pip install -r requirements.txt
```

### 2. Configure an OpenAI-Compatible API Endpoint

Copy `.env.example` to `.env` and fill in your API credentials:

```bash
cp .env.example .env
```

```env
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
CELLCODEX_MODEL=gpt-6.3-astra
CELLCODEX_REASONING_EFFORT=medium
```

CellCodex works with any OpenAI-compatible Chat Completions endpoint supporting tool calling (via `OPENAI_API_KEY` and `OPENAI_BASE_URL`).

---

## Quickstart

### Predict a Single Perturbation

```bash
# Unseen CRISPRi knockdown in an unseen cell line (Jurkat)
python scripts/run_query.py --modality gene --cell-line Jurkat --target TMEM258

# Small-molecule drug treatment in an unseen cancer cell line (HT-29)
python scripts/run_query.py --modality drug --cell-line HT-29 --drug Panobinostat --dose 5.0
```

### Browse the Compiled Reference Handbooks

The complete reference handbooks evaluated in the paper are directly readable in Markdown:
- **Genetic Reference Handbook** (Core + 45 sections): [`handbooks/gene/core.md`](handbooks/gene/core.md) & [`handbooks/gene/manifest.json`](handbooks/gene/manifest.json)
- **Chemical Reference Handbook** (Core + 41 sections): [`handbooks/drug/core.md`](handbooks/drug/core.md) & [`handbooks/drug/manifest.json`](handbooks/drug/manifest.json)

---

## Reproducing Paper Results, Tables, and Figures

### 1. Verify Exact Paper Metrics from Released 960/960 Predictions (No API Key Needed)

All 960 held-out predictions and complete multi-turn tool-call trajectories are stored under `results/gene560/` and `results/drug400/`:

```bash
python scripts/evaluate_predictions.py
```

### 2. Regenerate All 16 LaTeX Tables and All 5 Publication Vector Figures

```bash
# Generate all 8 EN + 8 ZH LaTeX tables from results/paper_data.json
python paper_repro/build_tables.py

# Render all 5 pure-vector PDF & 2x PNG figures (requires Playwright Chromium)
pip install playwright pypdfium2 pillow
playwright install chromium
bash paper_repro/reproduce_all.sh
```

---

## Running Full Benchmarks & Offline Knowledge Construction

### Re-run Full 960-Perturbation Inference

```bash
# Genetic benchmark (560 held-out CRISPRi screens across HCT116, RPE1, Jurkat)
python scripts/run_benchmark_gene.py --concurrency 4 --reasoning-effort high

# Chemical benchmark (400 held-out Tahoe-100M drug screens across 10 cancer lines)
python scripts/run_benchmark_drug.py --concurrency 4 --reasoning-effort medium
```

### Run Offline Reflection & Handbook Compilation from Scratch

```bash
# Stage 1: Iterative Predict -> Diagnose -> Reflect -> Consolidate
python scripts/run_reflection.py --modality gene --rounds 6
python scripts/run_reflection.py --modality drug --rounds 4

# Stage 2: Full-corpus discovery extraction, Core/TOC compilation, and Volume III synthesis
python scripts/build_handbook_materials.py \
    --gene-stage1-lib work/reflection_gene/library_r6 \
    --drug-stage1-lib work/reflection_drug/library_r4
python scripts/build_handbook_stage1.py \
    --gene-stage1-lib work/reflection_gene/library_r6 \
    --drug-stage1-lib work/reflection_drug/library_r4
python scripts/build_handbook_stage2.py --modality both --workers 4
```

### Task-Specific Baselines

See [`baselines/README.md`](baselines/README.md) for architecture details and commands to train and evaluate all nine task-specific parametric baselines per modality (`Systema-Mean`, `Prompt-Ridge`, `BioEmb-Ridge`, `scVI-Latent`, `VCC-MLP`, `TxPert-KG-GAT`, `chemCPA`, `Arc STATE-Canonical/DEHead`, and `Arc PIE-PerceiverIO`).

---

## Citation

If you find CellCodex or its compiled reference handbooks useful in your research, please cite:

```bibtex
@article{hong2026cellcodex,
  title   = {CellCodex: An LLM-Based Virtual Cell for Genetic and Pharmacological Perturbations},
  author  = {Hong, Mutian},
  year    = {2026},
  note    = {Preprint. Code: https://github.com/Ori-Replication/cellcodex}
}
```

## License

This project is released under the [MIT License](LICENSE).
