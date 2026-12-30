# Task-Specific Virtual Cell Baselines

This directory contains the unified, zero-leakage implementations of the nine task-specific baselines per modality evaluated in Section 4.3 of the paper:

1. **Systema-Mean** (`systema_mean`): Training perturbed-mean null baseline.
2. **Prompt-Ridge** (`prompt_ridge`): Additive ridge regression over one-hot perturbation and cell-line indicators.
3. **BioEmb-Ridge** (`linear_bio_ridge`): Ridge regression over biological perturbation descriptors (ESM-2 + GO on genetics; Morgan fingerprints + target ESM-2 + MoA + log-dose on drugs) and baseline cell-line profiles.
4. **scVI-Latent** (`scvi_bio`): Negative-binomial VAE with biological latent shifts.
5. **VCC-MLP** (`vcc_mlp`): FiLM-modulated multi-task residual MLP.
6. **TxPert-KG-GAT** (`txpert_gat`, genetic track): Two-layer graph attention network over GO and ESM-2 gene similarity graphs.
7. **chemCPA** (`run_chemcpa.py`, chemical track): Compositional chemical perturbation autoencoder with nonlinear dose scaling.
8. **Arc STATE** (`state_st`): Both `Arc STATE-Canonical` (8-layer bidirectional Set Transformer with OT Energy Distance) and `Arc STATE-DEHead` (jointly trained per-gene DE classification head).
9. **Arc PIE-PerceiverIO** (`pie_perceiver`): Perceiver IO cross-attention architecture with leave-one-out donor/context evidence and multi-task DE, Huber LFC, and directional hinge losses.

## Expected Tensor Cache

To train the neural and expression-space baselines from scratch, place pre-built tensor caches at `baselines/cache/gene_tensors.pt` and `baselines/cache/drug_tensors.pt` containing the exact zero-leakage training/validation/test splits, continuous expression profiles, baseline `ctrl_mean`, ESM-2/GO gene embeddings, and Morgan fingerprints (see Section 4.3 of the paper).

## Running Baselines

```bash
# Train and evaluate genetic and chemical baselines (full & matched budgets)
python baselines/run_benchmarks.py --modalities gene,drug --regimes full

# Train and evaluate chemCPA on the Tahoe-100M chemical track
python baselines/run_chemcpa.py
```

All baseline summary metrics across every split, quadrant, and cell line are also archived in `results/paper_data.json` for direct table and figure reproduction via `paper_repro/`.
