# CellCodex Genetic Benchmark Report (560 Held-Out CRISPRi Perturbations)

## Three-Suite Macro Summary

| Suite | N | Dir-F1 | IDF-F1 | SpecF1 | P@20 | DirAcc | Cent-PDS | Size-Corr | Unseen F1 | Unseen Spec | Unseen TrueSp | Unseen P@20 | Unseen PDS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `test_hct116_160` | 160 | 13.66 | 12.24 | 9.84 | 25.31 | 92.7% | 0.768 | 0.518 | 7.77 | 6.45 | 4.67 | 13.4 | 0.680 |
| `ood_rpe1_200` | 200 | 20.89 | 17.76 | 9.62 | 48.31 | 93.2% | 0.787 | 0.585 | 15.33 | 5.19 | 2.51 | 32.4 | 0.697 |
| `ood_jurkat_200` | 200 | 15.04 | 13.49 | 9.35 | 28.76 | 92.7% | 0.826 | 0.538 | 8.78 | 4.54 | 3.74 | 16.5 | 0.705 |
| **Macro Average** | **560** | **16.53** | **14.50** | **9.60** | **34.13** | **92.9%** | **0.794** | **0.547** | **10.63** | **5.39** | **3.64** | **20.8** | **0.694** |

- 1,200-gene capped Size-Corr (three-suite macro): **0.547**
- Tool-use telemetry: mean **2.96** rounds, **4.62** retrieval calls/query, **4.5%** early stop (<=2 rounds).
