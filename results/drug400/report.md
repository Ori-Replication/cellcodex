# CellCodex Chemical Benchmark Report (400 Held-Out Tahoe-100M Drug Screens)

## Two-Suite Macro Summary

| Suite | N | Dir-F1 | IDF-F1 | SpecF1 | P@20 | DirAcc | Cent-PDS | Within-CL PDS | Size-Corr | Mean Pred DEGs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `drug_unseen_200` | 200 | 30.73 | 28.21 | 21.14 | 61.75 | 89.4% | 0.910 | 0.610 | 0.303 | 981.6 |
| `drug_ood_cl_200` | 200 | 24.32 | 20.16 | 8.95 | 63.48 | 90.3% | 0.788 | 0.753 | 0.275 | 750.2 |
| **Macro Average** | **400** | **27.53** | **24.18** | **15.05** | **62.61** | **89.9%** | **0.849** | — | **0.289** | **865.9** |

## Per-Cell-Line Breakdown

| Cell Line | Split | Dir-F1 | SpecF1 | P@20 | Mean Pred DEGs |
|---|---|---:|---:|---:|---:|
| `A-172` | Unseen Drugs (Train CL) | 32.43 | 24.58 | 65.6 | 1264.7 |
| `A498` | Unseen Drugs (Train CL) | 32.07 | 23.16 | 59.2 | 1007.0 |
| `BT-474` | Unseen Drugs (Train CL) | 30.09 | 21.84 | 64.0 | 899.4 |
| `HCT15` | Unseen Drugs (Train CL) | 28.59 | 17.02 | 61.2 | 1003.8 |
| `HepG2/C3A` | Unseen Drugs (Train CL) | 27.09 | 18.07 | 59.4 | 841.6 |
| `LOX-IMVI` | Unseen Drugs (Train CL) | 35.80 | 26.96 | 64.4 | 1082.0 |
| `PANC-1` | Unseen Drugs (Train CL) | 30.89 | 18.64 | 63.2 | 849.5 |
| `SW480` | Unseen Drugs (Train CL) | 28.86 | 18.87 | 57.0 | 905.1 |
| `A549` | Held-Out CL | 24.62 | 8.64 | 62.0 | 719.1 |
| `HT-29` | Held-Out CL | 24.02 | 9.28 | 65.0 | 782.0 |

- 1,200-gene capped Size-Corr (two-suite macro): **0.286**
- Within-CL Cent-PDS on `drug_unseen_200`: **0.610**
- Tool-use telemetry: mean **2.78** rounds, **4.38** retrieval calls/query, **22.0%** early stop (<=2 rounds).
