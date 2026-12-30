# PANC-1 — Training Cell-Line Reference

## 1. Cellular identity and pharmacological dependencies

**Poorly differentiated pancreatic carcinoma with persistent oncogenic RAS signaling, substantial epithelial–mesenchymal plasticity and adaptable mechanical and metabolic workloads.**

PANC-1 should be modeled as an invasive, stress-adaptable carcinoma rather than a differentiated pancreatic secretory cell. Its retained identity includes extracellular interactions, matrix organization, protrusive migration, receptor–cytoskeleton coupling and metabolic survival. Pharmacological perturbation can substantially reorganize these functions while leaving appreciable proliferative capacity intact.

| Genotype | Pharmacological consequence | Directional implication |
|---|---|---|
| **KRAS G12D** | Constitutive RAS signaling can buffer withdrawal of individual receptor inputs. | Receptor inhibition may alter adhesion, trafficking and selected feedback transcripts without complete `[DMOD-ERK]` attenuation. Direct downstream inhibition provides stronger evidence for coordinated ERK-output loss. |
| **TP53 R273H** | Defective canonical p53 transcriptional competence. | Downweight coordinated `[DMOD-TP53]` induction. Preserve p53-independent stress, replication-checkpoint and cytotoxic responses; prioritize ↑ GADD45B when supported. |
| **Disrupted CDKN2A** | Weakened endogenous G1 checkpoint restraint. | Do not infer durable `[DMOD-E2F]` withdrawal from partial mitogenic attenuation. Effective CDK inhibition can still suppress cycling when downstream RB control is functional. |

**Central inference:** distinguish loss of a particular growth-supporting input from collapse of the entire oncogenic state. PANC-1 can reduce invasion, extracellular investment or anabolic expenditure while continuing replication, RNA processing and organelle maintenance.

---

## 2. Tahoe-100M empirical calibration — training only

### 2.1 Response breadth

| Statistic | DEGs |
|---|---:|
| Training drugs | 218 |
| 25th percentile | 408 |
| Median | **591** |
| 75th percentile | 822 |
| 90th percentile | 1,094 |

The central half of observed PANC-1 responses spans **408–822 DEGs**. Its median is below the pan-Tahoe median, but an ordinary active perturbation still produces several hundred directional changes. Responses exceeding 1,000 genes are empirically well within the supported distribution.

- **Buffered receptor or auxiliary signaling perturbation:** consider selective mechanical, trafficking, metabolic and recurrent backdrop responses even when broad ERK or cell-cycle repression is absent.
- **Effective pathway or physiological dependency:** recover the full associated transcriptional program, including PANC-1-specific extracellular and metabolic consequences.
- **Substantial genotoxic, proteostatic, transcriptional or multikinase disruption:** allow extensive remodeling beyond the upper quartile and 90th percentile when supported.

These quantiles calibrate breadth; they are neither quotas nor ceilings. The absence of canonical p53 activation is not evidence for a narrow transcriptional response.

### 2.2 Cell-line-enriched recurrent responders

The training profile identifies **81 directionally recurrent features** meeting the enrichment criterion of at least 20% recurrence in PANC-1 and less than 10% globally. The supplied ranked extract enumerates 29 upward and 35 downward responders. The remaining qualifying features are not individually specified here.

Percentages below are observed directional recurrence frequencies across the 218 training drugs, not compound-conditional probabilities. These responders complement `[DMOD-TAHOE]` and provide evidence that would often be missed by nominal-target reasoning alone.

#### Recurrently increased transcripts

| Recurrence | Transcripts ↑ |
|---:|---|
| 33% | HAPLN3 |
| 31% | ZNF593 |
| 27% | HSD17B10, SYNM |
| 26% | SAMD11, QPCTL |
| 25% | APOE, IPO4, GTF3C6 |
| 24% | EFEMP2, KLF5, TWNK |
| 23% | CAMKK1, G0S2 |
| 22% | METRN, ZNF692, ASPHD1, MCM2 |
| 21% | CSTF2, TIMM13, BOLA3, HMOX1, CCDC9B, THYN1, CCNP, BEGAIN, MICOS13 |
| 20% | POLR3GL, CCDC200 |

#### Recurrently decreased transcripts

| Recurrence | Transcripts ↓ |
|---:|---|
| 44% | B3GNT7, CNTNAP3 |
| 39% | SLC29A1 |
| 38% | DNAH11, FCGBP |
| 37% | GRIN2A |
| 36% | TPRG1L |
| 35% | PLCH2 |
| 34% | GM2A |
| 33% | CTNNA2, FBXO27, ITGB3, IGIP |
| 30% | VWA1, ELFN2 |
| 29% | SFRP1, TM4SF18 |
| 28% | ZNF571, MATCAP2 |
| 27% | EHD2 |
| 26% | ZNF184, FAM43A, ZMAT1, ITGBL1 |
| 25% | THSD7A, ZNF385D, BACH2, ZNF43, PCK2 |
| 24% | CDC42EP1 |
| 23% | NALCN, ZNF626, HOXC4, IL31RA, ZP3 |

### 2.3 Interpreting the recurrent backdrop

Several features materially alter the mechanistic prior for PANC-1:

- **Selective extracellular remodeling:** ↑ HAPLN3, EFEMP2 and SYNM can accompany ↓ ITGB3, ITGBL1, VWA1, THSD7A and CDC42EP1. Reduced invasive investment need not produce uniform repression of extracellular or structural genes.
- **Mitochondrial maintenance:** ↑ HSD17B10, TWNK, TIMM13, BOLA3 and MICOS13 support consideration of compensatory organelle investment, even when respiratory demand or selected mitochondrial transcripts decline.
- **RNA and nuclear machinery:** ↑ ZNF593, IPO4, GTF3C6, ZNF692, CSTF2 and POLR3GL warrant consideration during continued nuclear maintenance and biosynthetic adaptation. Do not automatically suppress these genes because growth slows.
- **Residual cycling:** ↑ MCM2 is a noteworthy exception to a generic growth-withdrawal prediction. Its recurrence strengthens the case for distinguishing continued S-phase investment from durable replication withdrawal.
- **Transport and metabolic redistribution:** ↓ SLC29A1 and PCK2 are useful line-enriched priors. Evaluate nucleoside salvage demand and nutrient stress before assigning their final directions.
- **Oxidative adaptation:** ↑ HMOX1 provides additional support when the compound creates electrophilic, redox or organelle stress, but does not independently establish a complete antioxidant program.

Retain empirically strong responders such as B3GNT7, CNTNAP3, DNAH11 and FCGBP even when their connection to the nominal drug target is indirect. Conversely, these marginal recurrence frequencies do not establish that the listed genes always respond together.

---

## 3. PANC-1 lineage-identity suppression `[DMOD-LINEAGE]`

### Empirical suppression anchors

| Transcript | Training recurrence ↓ | Interpretation |
|---|---:|---|
| GRIN2A | **37%** | Recurrent signaling-associated identity marker |
| FBXO27 | **33%** | Recurrent line-associated regulatory responder |
| ZNF546 | **28%** | Lineage-associated transcriptional suppression anchor |
| THSD7A | **25%** | Extracellular and adhesion-associated remodeling |
| NALCN | **23%** | Membrane signaling and ion-handling-associated identity marker |

These are empirical PANC-1 suppression markers, not a claim that every gene is a canonical pancreatic differentiation marker. ZNF546 belongs to the supplied lineage-suppression profile even though it is not enumerated in the ranked cell-line-enriched recurrent extract.

The broader identity-loss prior extends particularly well to **adhesion, extracellular organization, guidance, membrane specialization and protrusive motility**. Consider the recurrent decreases of ITGB3, VWA1, ITGBL1, EHD2, CTNNA2 and CDC42EP1 when compatible with the perturbation.

Do not substitute a mature pancreatic acinar enzyme, endocrine hormone or extensive differentiated secretory program for the retained PANC-1 phenotype. Likewise, decreased migration does not establish complete mesenchymal-to-epithelial transition. Mechanical withdrawal, cortical reinforcement and selective matrix production may coexist.

---

## 4. Pharmacological response specialization

The following are **conditional mechanistic predictions**, distinct from the measured training recurrence frequencies above.

### 4.1 Receptor withdrawal versus oncogenic ERK persistence

KRAS G12D weakens the inference that blocking one upstream receptor extinguishes downstream mitogenic output. Analyze the affected receptor's contributions to adhesion, SRC-family signaling, PI3K survival and receptor trafficking independently of its ability to sustain ERK.

**Eph-pathway inhibition** favors a selective response:

- ↓ SPRY4, ERRFI1, PHLDA1.
- Compensatory ↑ ILK, KANK2, CTNNAL1.

This combination is compatible with reduced receptor-supported signaling and reorganization of integrin–cytoskeleton coupling rather than complete growth arrest.

**Broader RTK/SRC blockade** can extend the response to:

- ↓ CCN1, CCN2, ITGA2, EGR1, IER3.
- ↑ SEPTIN6, ANK1, TJP2 as structural or junctional adaptations.

Recruit `[DMOD-ACTIN]` and `[DMOD-CORTEX]` selectively. Stronger suppression of mechanotransduction and motility can occur without equivalent suppression of DNA replication.

**Direct MEK/ERK inhibition or effective KRAS G12D engagement** provides stronger grounds for coordinated `[DMOD-ERK]` attenuation, including loss of ERK-dependent feedback and FOSL1-supported invasive transcription. Extend to `[DMOD-E2F]`, `[DMOD-LIPID]` and biosynthetic contraction only when the resulting state supports sustained growth withdrawal.

Do not transfer the pharmacology of an allele-selective KRAS inhibitor to PANC-1 without matching its activity to G12D.

### 4.2 Mechanical injury, invasion and structural repair

PANC-1 has a particularly informative distinction between **dynamic migration machinery** and **structural preservation**.

| Effective state | PANC-1 directional candidates |
|---|---|
| Reduced protrusion and actin turnover | ↓ WASF2, FSCN1, ACTG1, TMSB10; possible ↑ PLEC, SYNM |
| Endothelin-supported motility withdrawal | ↓ VIM, LGALS1, IGFBP2, HMGA1, CD151 |
| Cytoskeletal injury with inflammatory adaptation | ↓ FOSL1 with ↑ CXCL8, CCL2, NFKBIA, GADD45B |
| Sustained genotoxic restraint of migration | ↓ TRIO, AFAP1, SEPTIN9, FLNA, NAV2, L1CAM, COL18A1, COL11A1, SEMA4B, MYOF, F2RL1 |

The recurrent ↑ SYNM and ↓ ITGB3, ITGBL1, CDC42EP1 provide empirical support for separating repair from invasion. Selective reinforcement of the surviving cortex can accompany reduced protrusion, focal-adhesion turnover and extracellular engagement.

When cytoskeletal injury activates `[DMOD-NFKB]`, inflammatory induction should not be mistaken for recovery of ERK-dependent growth signaling. Conversely, simple receptor-dependent motility withdrawal does not require an inflammatory response.

### 4.3 Adrenergic and EGFR cross-talk

Productive adrenergic coupling to EGFR-associated signaling can favor **↑ AREG and DUSP6**, indicating ligand-associated remodeling and ERK feedback rather than uniform receptor withdrawal.

A more extensive pro-remodeling state can add ↑ CXCL8, CCN1, LAMC2, INHBA, SOX4 and COL6A1.

This is an important potential reversal of the usual mechanical-contraction prior. In particular, CCN1 and LAMC2 can increase during productive receptor cross-talk despite their association with declining invasive output under RTK/SRC inhibition.

Require plausible receptor expression, coupling and endogenous signaling conditions. Adrenergic pharmacology alone does not establish EGFR transactivation, and systemic cardiovascular effects should not be imported into carcinoma monoculture.

### 4.4 Redox disruption and invasive-state attenuation

Effective redox perturbation can produce a characteristic combination of antioxidant adaptation and selective loss of growth-supported mechanical functions:

- **Antioxidant response:** ↑ NQO1, with the recurrent ↑ HMOX1 prior providing additional support where appropriate.
- **Mitogenic and receptor-associated outputs:** ↓ EGR1, SPRY4, PHLDA1.
- **Mechanical and extracellular investment:** ↓ CCN2, ITGA2, HSPG2, THSD4, THSD7A.
- **Cytoskeletal and migratory organization:** ↓ AHNAK, TPM1, DOCK1, DOCK5, RHOC, DBNL.

Use `[DMOD-NRF2]` when the chemistry and effective injury support it; use `[DMOD-ACTIN]` for the accompanying loss of invasive investment. THSD7A is especially informative because its mechanistic direction agrees with the training lineage-suppression prior.

**Do not equate this pattern with wholesale mesenchymal reversal.** Antioxidant adaptation can coexist with retained mesenchymal identity, continued cycling and selective reinforcement of structural machinery. DOCK5 also illustrates why a PANC-1-specific redox response can override its potential upward role in generic cortical repair.

### 4.5 Mitochondrial demand, nutrient redistribution and survival

Resolve respiratory workload separately from the need to maintain mitochondrial integrity.

**Reduced respiratory investment** favors:

↓ NDUFS8, LYRM2, CYC1, COX6A1, ATP5MJ, ATP5PO.

**Nutrient redistribution with compensatory mitochondrial maintenance** instead favors:

↑ TXNIP, TFAM, COX20, NDUFB4, COX7A2, ATP5PB.

The latter interpretation is reinforced by recurrent ↑ HSD17B10, TWNK, TIMM13, BOLA3 and MICOS13. These genes are useful candidates when surviving cells continue to invest in mitochondrial genome maintenance, protein import, cofactor handling or inner-membrane organization.

Apply `[DMOD-MITO]` and `[DMOD-MTRNA]` independently. Loss of mitochondrial-encoded RNA does not preclude increased nuclear mitochondrial maintenance. Conversely, direct respiratory inhibition does not automatically justify predicting suppression of every respiratory-chain transcript.

**Autophagic recovery and nutrient scavenging:** consider ↑ NUPR1 and ATG16L1 when energetic stress or impaired nutrient acquisition supports transcriptional adaptation through `[DMOD-TRAFFIC]`. Acute changes in autophagic flux alone are insufficient evidence for broad autophagy-gene induction.

Interpret TXNIP according to nutrient sensing and glucose handling rather than as a universal mitochondrial stress marker. Similarly, the recurrent ↓ PCK2 prior can be overridden by a well-supported requirement for compensatory carbon utilization.

### 4.6 DNA damage, replication stress and abnormal division

TP53 R273H changes the expected transcriptional response to genotoxicity without eliminating susceptibility to DNA damage.

**Prioritize ↑ GADD45B** over a presumed coordinated wild-type p53 response. Damage-associated metabolic restraint or integrated stress can additionally support selected `[DMOD-ISR]` outputs. Individual p53-associated transcripts may still change through alternative regulators; require compound-specific evidence rather than importing the entire canonical panel.

Resolve the predominant cell-state redistribution:

- **Replication stress after S-phase entry:** prioritize `[DMOD-FORK]`. Continued replication machinery investment is plausible, especially given the recurrent ↑ MCM2 tendency.
- **Durable restriction of S-phase entry:** recruit `[DMOD-E2F]`; sustained RB-mediated repression can override ↑ MCM2 and reinforce ↓ SLC29A1.
- **Spindle arrest:** retain the possibility of preserved mitotic transcripts. Evaluate `[DMOD-TUBULIN]` separately from mitotic occupancy.
- **Failed division or abnormal mitotic exit:** defective checkpoint restraint can permit continued biosynthetic, mitochondrial and cortical investment rather than immediate global arrest.
- **Prolonged cycling-cell depletion:** extend into `[DMOD-G2M]` and the PANC-1-specific genotoxic suppression of migration and extracellular organization.

For nucleoside analogues, distinguish baseline transporter-dependent drug entry from subsequent transcriptional regulation. Recurrent ↓ SLC29A1 is informative but does not prove weak initial uptake, and compensatory salvage demand can oppose its usual direction.

---

## 5. High-value directional exceptions

| Transcript or program | PANC-1 prior | Evidence that can override it |
|---|---|---|
| **MCM2** | ↑ 22%; residual cycling or S-phase investment | Durable RB–E2F withdrawal favors ↓ |
| **SLC29A1** | ↓ 39%; recurrent transport withdrawal | Compensatory nucleoside salvage can preserve or increase expression |
| **BOLA3** | ↑ 21%; mitochondrial maintenance | Sustained abandonment of oxidative investment can favor ↓ |
| **SYNM** | ↑ 27%; structural reinforcement | Extensive structural or transcriptional collapse can remove compensation |
| **THSD7A** | ↓ 25%; lineage and mechanical suppression | Specific extracellular differentiation or reinforcement may preserve expression |
| **HMOX1** | ↑ 21%; stress adaptation | Lack of relevant redox or heme signaling weakens mechanistic support |
| **CCN1** | ↓ with RTK/SRC and mechanical withdrawal | Productive adrenergic–EGFR remodeling favors ↑ |
| **DOCK5** | ↓ during redox-associated invasive contraction | Cortical repair can favor ↑ under a different mechanical injury |
| **CXCL8** | Context-dependent | Cytoskeletal injury or productive receptor cross-talk favors ↑; loss of active inflammatory or invasive signaling can favor ↓ |
| **FOSL1** | ↓ with loss of ERK-supported invasion or cytoskeletal injury | Preserved oncogenic signaling can maintain expression despite receptor inhibition |

---

## 6. PANC-1 prediction and ranking strategy

1. **Identify the effective dependency.** Determine whether the compound reaches the KRAS-driven signaling core, an upstream receptor, a mechanical signaling branch, an essential biosynthetic process or a metabolic survival dependency.
2. **Resolve signaling persistence.** Separate receptor-associated transcriptional changes from sustained ERK shutdown. Preserve plausible residual cycling and PI3K-supported survival where upstream perturbation is buffered.
3. **Select the mechanical phenotype.** Distinguish reduced invasion, extracellular withdrawal, junctional repair and inflammatory injury. Avoid assigning one direction to the entire cytoskeleton.
4. **Assess checkpoint and metabolic state independently.** TP53 dysfunction weakens canonical checkpoint transcription but does not exclude extensive replication stress, organelle adaptation or late-cycle depletion.
5. **Recover the empirical backdrop.** Evaluate the full supplied enriched responder set, particularly the high-recurrence decreases and the distinctive upward mitochondrial, structural and nuclear-maintenance signals. Add the five lineage-suppression anchors where supported.
6. **Rank by pharmacological discrimination.** Place direct drug-specific outputs and well-supported PANC-1 exceptions above nonspecific recurrence. Promote recurrent responders when their direction is independently reinforced by the mechanism.
7. **Audit breadth against 591 DEGs median, 408–822 interquartile range and 1,094 at the 90th percentile.** A short receptor-feedback signature is not a complete response if substantial mechanical, transport, metabolic or recurrent cellular remodeling remains unexplored.

**PANC-1's defining prediction principle is selective withdrawal with compensatory survival.** Loss of invasive or differentiated investment can coexist with persistent RAS output, mitochondrial maintenance, structural reinforcement and continued replication. Resolve these branches independently before concluding that treatment produces generalized arrest or uniform transcriptional contraction.
