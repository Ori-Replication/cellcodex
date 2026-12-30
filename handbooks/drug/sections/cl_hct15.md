# HCT15 — Colorectal carcinoma

**Training-line reference · Tahoe-100M · 218 training drugs**

HCT15 combines constitutive RAS and PI3K signaling with dysregulated intestinal Wnt output, impaired canonical TP53 responses and potentially substantial drug efflux. Its characteristic response is often **selective loss of growth-supported and colorectal epithelial functions despite persistence of survival signaling, replication-associated transcription or structural maintenance**.

## 1. Empirical response breadth

| HCT15 training statistic | DEGs |
|---|---:|
| 25th percentile | 594 |
| Median | **756** |
| 75th percentile | 958 |
| 90th percentile | 1,142 |

The central half of observed perturbations spans approximately **600–960 DEGs**. HCT15 therefore warrants broad coverage even when the recognizable proximal pharmacology is relatively compact. Its training median is modestly above the Core platform median.

- **Buffered or exposure-limited perturbations:** A narrower response is plausible, particularly for susceptible efflux substrates and inhibitors acting upstream of constitutive drivers. Still assess the recurrent HCT15 backdrop.
- **Ordinary active perturbations:** Several hundred directional changes are expected. Recover selective epithelial, RNA-handling, metabolic and proliferative remodeling beyond the nominal target.
- **Strong downstream or essential-machinery disruption:** Responses exceeding 1,100 DEGs are empirically credible. Extend through all coherent secondary programs when supported; the observed P90 is not a ceiling.

These are training-derived calibration points, not prediction quotas. Distinguish reduced pharmacological engagement from a substantial but predominantly adaptive response.

## 2. Genotype, exposure and effective dependency

| Cellular feature | Pharmacological implication |
|---|---|
| Activated **KRAS** | Upstream receptor inhibition may leave substantial ERK output intact. Direct MEK/ERK blockade is more persuasive evidence for coordinated loss of ERK-dependent transcription. |
| Activated **PIK3CA** | Parallel AKT–mTOR signaling can preserve nutrient acquisition, lipogenesis, survival and residual cycling during MAPK attenuation. |
| **APC-associated Wnt dysregulation** | Stabilized β-catenin does not make individual Wnt outputs transcriptionally invariant. Cofactor availability, replication state and metabolic support remain important. |
| Dysfunctional **TP53** | Downweight coordinated canonical p53 transcription. Retain replication checkpoints, stress adaptation and selective damage-responsive genes. |
| **ABCB1-mediated efflux** | Susceptible compounds may achieve weaker intracellular engagement than nominal concentration suggests. Apply this selectively according to substrate pharmacology. |
| Relatively weak prostanoid dependence | Cyclooxygenase inhibition alone provides limited evidence for broad prostanoid-dependent inflammatory or mitogenic withdrawal. |

### Receptor inhibition versus downstream blockade

Do not translate target engagement at an upstream receptor into automatic shutdown of `[DMOD-ERK]` and `[DMOD-AKT]`. In HCT15, receptor-associated adhesion, trafficking, ligand feedback and RNA handling can change substantially while constitutive downstream signaling persists.

Conversely, effective simultaneous disruption of MAPK and PI3K-supported growth removes an important compensatory route. This strengthens the case for coordinated withdrawal of replication, anabolic investment and epithelial workload rather than isolated pathway feedback.

## 3. HCT15-specific pharmacological response programs

### 3.1 Mitogenic restraint and direct MEK inhibition

Partial growth restraint favors **↓ EGR1, FOSB, PHLDA1, AREG, CCND1, DHFR, SRM**. This combination links reduced trophic transcription to selective nucleotide and polyamine investment without requiring complete cell-cycle exit.

Effective direct MEK inhibition strengthens `[DMOD-ERK]` attenuation and particularly supports **↓ SERPINE2, PKM** in addition to the shared ERK-feedback program. Consider **↑ CDX2, ELF3** as selective recovery of intestinal or epithelial transcriptional identity. Their induction does not establish terminal differentiation.

Persistent PI3K signaling can preserve nutrient transport and fatty-acid synthesis despite convincing ERK inhibition. Do not automatically recruit the full downward `[DMOD-LIPID]` or `[DMOD-E2F]` response from loss of ERK feedback alone.

### 3.2 Selective colorectal Wnt and progenitor withdrawal

APC-associated pathway activation permits substantial variation among individual Wnt-associated transcripts. Distinguish loss of transcriptional output from restoration of normal upstream Wnt control.

| Cellular state | HCT15 directional priorities |
|---|---|
| Selective loss of Wnt-associated feedback | ↓ RNF43, ZNRF3, AXIN2 where supported |
| Sustained replication stress with reduced progenitor investment | ↓ AXIN2, ZNRF3, MYC, CCND1, TNS4, TCF7L2, BMP4 |
| Deeper disruption of intestinal progenitor maintenance | Additional ↓ LGR5, WNT2B, TRABD2B, PTK7 |
| Selective epithelial recovery during mitogenic withdrawal | Possible ↑ CDX2, ELF3 despite declining growth-associated Wnt outputs |

The recurrent decreases of **RNF43** and **ZNRF3** are especially useful HCT15 anchors. Both participate in negative regulation of Wnt receptor availability, but their transcript loss can accompany diminished Wnt-associated transcription. Do not interpret their decrease alone as proof of increased or decreased net β-catenin activity.

### 3.3 Replication injury without a full TP53 response

HCT15 can sustain substantial checkpoint and stress transcription despite dysfunctional TP53. Prioritize **↑ GADD45B** during effective genotoxic or replication-associated injury. Depending on the insult, additional **↑ GADD45A, DDB2, SESN2, PPP1R15A, CXCL8** can be supported without invoking a complete `[DMOD-TP53]` response.

**Resolve phase occupancy before assigning replication genes.**

- **Fork stalling or S/G2 accumulation:** Favor `[DMOD-FORK]`, with **↑ MYBL2** particularly informative in HCT15. Replication machinery and nucleotide-supply transcripts may persist or increase even while MYC, CCND1 and Wnt-associated progenitor outputs decline.
- **Reduced S-phase entry:** Sustained mitogenic or checkpoint-mediated withdrawal strengthens `[DMOD-E2F]`; the recurrent HCT15 decrease of **GART** becomes especially relevant alongside reduced DHFR and other nucleotide investments.
- **Late-cycle depletion versus arrest:** Recruit downward `[DMOD-G2M]` only when the actively cycling population contracts. Spindle arrest or delayed progression can preserve late-cycle transcription.

A combined pattern of **↑ MYBL2, GADD45B, PPP1R15A** with **↓ MYC, CCND1, AXIN2, ZNRF3** is biologically coherent under replication stress: proliferative signaling and intestinal progenitor identity can weaken while cells accumulate after S-phase entry.

### 3.4 Epithelial identity loss versus structural reinforcement

HCT15 frequently reduces specialized epithelial signaling and differentiated functions, but this need not entail wholesale loss of epithelial architecture.

**Structural reinforcement** can favor **↑ PLEC, PPL, EVPL, SPTAN1, ST14** with **↓ VIM**. This is a selective `[DMOD-CORTEX]` response rather than evidence for uniform induction of all epithelial markers.

**Regenerative or compensatory signaling** can add **↑ AREG, JUNB, ITGB1, NECTIN2, KRT18, S100A11**. Resolve AREG explicitly: reduced trophic signaling favors its decrease, whereas regenerative feedback can reverse that direction.

The empirical combination of recurrent **↓ CLDN2** and **↑ CGN** illustrates why junctional transcripts should not receive a single collective direction. Loss of a specialized barrier component can coexist with reinforcement of surviving junctional structures. Similarly, reduced TNS4 or FAT1 does not require suppression of every adhesion scaffold.

## 4. Training-only recurrent directional profile

The HCT15 archive identifies **116 cell-line-specific recurrent responders** meeting the supplied enrichment criterion: directional recurrence in at least 20% of HCT15 training perturbations and below 10% globally. The tables below reproduce the supplied leading responders, not the complete set of 116.

Percentages are marginal directional frequencies across the **218 training drugs**. They are not compound-conditioned probabilities, effect sizes or evidence that the listed genes must occur together.

### 4.1 Recurrent increases — HCT15-enriched

| Observed ↑ frequency | Transcripts |
|---|---|
| 37% | NPRL2 |
| 32% | GYS1 |
| 30% | ANO6 |
| 29% | MAGOHB |
| 28% | KIAA0513 |
| 27% | XPOT |
| 26% | DLG4 |
| 25% | PRX |
| 23% | SORBS1, ABCF3 |
| 22% | MPZL3, MSANTD3, TOP3B, INO80B, PAN2, CGN, CYB5D1, IFI27L1, PHKG1 |
| 21% | CCDC200, NPHS1, ARID3A |
| 20% | KHDC4 |

**Interpretive priorities:**

- **Nutrient sensing and carbohydrate allocation:** ↑ NPRL2, GYS1 and PHKG1 are useful HCT15-specific candidates during metabolic redistribution. NPRL2 recurrence does not by itself demonstrate mTORC1 suppression, and glycogen-related transcription does not establish the direction of net glycogen flux.
- **RNA handling and chromatin adaptation:** ↑ MAGOHB, XPOT, TOP3B, PAN2 and INO80B can extend `[DMOD-RNA]` beyond its generic anchors. In particular, the recurrent upward direction of XPOT should be weighed against the downward direction expected during genuine nuclear-export contraction.
- **Membrane and junctional remodeling:** ↑ ANO6, SORBS1, CGN and MPZL3 deserve consideration during membrane stress or epithelial reorganization. Their recurrence is not sufficient to infer a specific death mechanism.
- **Less canonical responders:** Preserve archive-supported candidates such as KIAA0513, DLG4, PRX and CCDC200 when compatible with the compound response. Do not discard them solely because they are unfamiliar colorectal pharmacology markers.

### 4.2 Recurrent decreases — HCT15-enriched

| Observed ↓ frequency | Transcripts |
|---|---|
| 66% | CADPS |
| 55% | CLDN2 |
| 46% | ONECUT3 |
| 44% | PGGHG |
| 42% | MAN1A1 |
| 41% | EREG |
| 40% | PALD1 |
| 39% | KCNH8, KIF5C |
| 38% | WDR90, TXK |
| 37% | CAPN15 |
| 36% | ZNRF3, MAP3K5 |
| 35% | IQCN, IQANK1 |
| 34% | RGS6, SH3D19, GART |
| 33% | JAG2, ACOXL, EVA1C, IZUMO1, GNAL |
| 32% | PNMA2, EHF, MST1R |
| 31% | NDUFAF6, RANBP17 |
| 30% | DYNC2I2, COBL |
| 29% | IGFL4 |
| 28% | OLR1, VSNL1, GRTP1 |

**Interpretive priorities:**

- **CADPS and CLDN2** are particularly strong empirical downward anchors. Consider them even when the nominal target has no obvious direct connection to epithelial secretion or junctional physiology.
- **ONECUT3, EHF, JAG2, MST1R and EREG** extend the response into epithelial transcriptional regulation, developmental signaling and growth-factor communication.
- **MAN1A1** provides a useful HCT15-specific link to reduced glycoprotein processing and `[DMOD-SECRETORY]`. Distinguish this from compensatory ER folding responses.
- **GART** supports reduced purine biosynthetic investment when proliferation contracts. Active replication stress or compensatory nucleotide demand can weaken this prior.
- **NDUFAF6** can support reduced respiratory assembly investment, but its decrease alone does not establish generalized `[DMOD-MITO]` repression.
- **MAP3K5** is a recurrent transcript decrease, not evidence that stress-activated kinase signaling is necessarily inactive. Resolve kinase activity and transcript abundance separately.

The supplied enriched decreases include substantially higher-frequency anchors than the enriched increases. This supports careful recovery of downward HCT15-specific responses, not an imposed ratio of decreased to increased genes.

## 5. Colorectal lineage-suppression reference `[DMOD-LINEAGE]`

The following is the supplied HCT15 lineage-suppression panel. It overlaps the enriched recurrence tables but uses a distinct selection criterion; its members need not all satisfy the global-frequency filter above.

| Response axis | Training-observed decreases |
|---|---|
| Specialized secretion and membrane physiology | CADPS (66%), SERINC5 (55%), ARF4 (27%) |
| Wnt-associated feedback | RNF43 (52%), ZNRF3 (36%) |
| Epithelial adhesion and structural signaling | FAT1 (47%), PALD1 (40%) |
| Growth-factor and signaling regulation | EREG (41%), RGS6 (34%), PAQR5 (27%), SH3BP4 (25%) |
| Nuclear transport and developmental regulation | RANBP17 (31%), HOXB3 (21%) |

The strongest lineage-associated decreases are **CADPS, SERINC5, RNF43, FAT1, EREG and PALD1**. Combine these with the independently enriched **CLDN2, ONECUT3, MAN1A1 and EHF** when the compound plausibly reduces epithelial specialization.

These are empirical response anchors rather than a claim that every member is a canonical marker of normal colorectal differentiation. Their value is the reproducibility of their downward direction in treated HCT15 cells.

Distinguish three separable forms of remodeling:

1. **Specialized functional withdrawal:** Reduced membrane, secretion, glycan-processing and epithelial signaling investment.
2. **Progenitor-program attenuation:** Selective loss of Wnt-associated feedback, growth-factor output and proliferative identity.
3. **Structural preservation or repair:** Maintenance or induction of cortical scaffolds and junctional organization despite the preceding losses.

A compound may engage any combination of these states. Direct differentiation-promoting pharmacology or regenerative feedback can preserve or reverse individual lineage tendencies.

## 6. Directional conflict resolution and ranking

| Competing evidence | HCT15-specific resolution |
|---|---|
| Receptor inhibition versus constitutive KRAS | Require evidence of downstream attenuation before assigning a complete ERK-withdrawal signature. Retain receptor-associated remodeling even if ERK persists. |
| MEK inhibition versus activated PIK3CA | Prioritize ERK-feedback loss and selective epithelial recovery; avoid assuming equivalent loss of nutrient transport, lipogenesis and survival transcription. |
| Replication injury versus growth arrest | Use MYBL2 and coherent S-phase occupancy to distinguish `[DMOD-FORK]` from `[DMOD-E2F]`. MYC or CCND1 loss alone is insufficient. |
| DNA damage versus dysfunctional TP53 | Prefer GADD45B and insult-specific stress responses over indiscriminate canonical p53 induction. |
| Recurrent ↓ EREG versus regenerative ligand signaling | Preserve the EREG downward prior unless direct evidence favors ligand induction. Resolve AREG independently; the two ligands need not move together. |
| Recurrent ↑ XPOT versus export impairment | Favor the line-specific upward prior during adaptive RNA handling, but reverse or omit it under persuasive direct transcription/export contraction. |
| Recurrent ↓ CLDN2 and FAT1 versus epithelial reinforcement | Permit selective junctional or cortical induction alongside loss of specialized epithelial functions. |
| Recurrent ↓ RNF43 and ZNRF3 versus constitutive Wnt activation | Interpret them as potentially labile feedback outputs; do not infer complete extinction of β-catenin signaling. |

### Prediction priorities

**Highest ranks:** Establish compound-specific engagement after accounting for ABCB1 susceptibility and KRAS/PIK3CA bypass. Favor distinctive direct feedback, phase-specific damage responses and strongly supported HCT15-dependent pharmacology.

**Next ranks:** Integrate the most reliable recurrent decreases and increases, particularly when they reinforce the inferred cellular state. CADPS, CLDN2, SERINC5, RNF43, FAT1 and ONECUT3 are important downward checks; NPRL2, GYS1, ANO6, MAGOHB and XPOT are important upward checks.

**Extended coverage:** Recover the remaining supported HCT15-enriched responders, selective Wnt and epithelial remodeling, RNA-handling adaptations, metabolic redistribution and relevant shared Core modules. Apply `[DMOD-TAHOE]` as supplementary evidence rather than replacing the line-specific archive.

Before completion, compare response breadth with the **756-DEG HCT15 training median and 594–958 interquartile range**. A compact ERK, Wnt or checkpoint signature may explain the drug while still missing much of the observed cellular response. Expand through defensible HCT15 programs without forcing contradictory states, assigning fixed gene quotas or treating recurrent directions as universal.
