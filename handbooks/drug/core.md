# CellCodex v5 — Drug Perturbation Core Volume

## 1. Prediction mandate

Predict **directional transcript abundance changes relative to unperturbed cells of the same cell line** following small-molecule treatment.

- **↑** Increased transcript abundance.
- **↓** Decreased transcript abundance.

Reason forward from the compound, dose, and cellular context:

**Molecular action → effective target engagement → signaling and functional dependencies → cellular adaptation or injury → transcription, RNA processing, RNA stability, and cell-state redistribution → directional differential expression.**

An inhibited protein need not have decreased mRNA. An activated transcription factor need not have increased mRNA. Enzyme inhibition can induce compensatory transcription of the inhibited pathway. Protein degradation, phosphorylation, nuclear translocation, altered metabolic flux, and organelle dysfunction require a transcriptional consequence before becoming directional gene predictions.

When exposure duration is unspecified, favor sustained responses compatible with the training platform, while retaining early-response genes supported by compound pharmacology or archive recurrence.

### 1.1 The two-component prediction principle

Every prediction must consider two legitimate, complementary components.

**Component A — Drug/MoA-specific transcriptional cascade**

The compound's distinguishing effects: proximal transcriptional outputs, pathway feedback, target-dependent physiology, characteristic stress responses, and downstream remodeling. These provide the strongest pharmacological discrimination and deserve the highest ranks whenever the target dependency is genuinely engaged in the queried cell line.

**Component B — Cell-line drug-response backdrop and lineage-identity suppression**

The recurrent directional responses of the cell line across chemically diverse perturbations: stress adaptation, diminished proliferative and biosynthetic investment, altered organelle maintenance, and preferential loss of highly expressed lineage-defining functions.

Component B is a genuine contributor to predictive recall, not disposable noise. Its members can remain informative even when they are not canonical effectors of the nominal drug target.

Combine both components into one coherent prediction. Drug-specific mechanisms can reinforce, weaken, or reverse backdrop tendencies.

> **Do not mistake mechanistic specificity for exhaustive coverage. A strong prediction identifies what distinguishes the drug and what reliably happens to the treated cell.**

---

## 2. Tahoe-100M empirical calibration

The empirical foundation is **1,744 training perturbations: 218 unique drugs across eight cancer cell lines** — A-172, A498, BT-474, HCT15, HepG2/C3A, LOX-IMVI, PANC-1, and SW480.

### 2.1 True response breadth

| Training statistic | Differentially expressed genes |
|---|---:|
| 10th percentile | 407 |
| 25th percentile | 546 |
| Median | **707** |
| Mean | 789.4 |
| 75th percentile | 941 |
| 90th percentile | 1,169 |
| Observed maximum | 5,848 |

The ordinary Tahoe drug response is already broad. The central half of training perturbations spans approximately **550–950 DEGs**.

These are empirical calibration points, not output quotas.

| Effective perturbation | Breadth interpretation |
|---|---|
| Weak, poorly engaged, buffered, or context-inactive | **Nominal target silence does NOT silence the Tahoe cell-line backdrop!** In training cell lines, even drugs with weak nominal-target engagement still routinely shift **~600–1,000 DEGs** driven by the cell line's recurrent drug-response backdrop (`query_backdrop` >=20% tiers). Scale down speculative MoA-specific genes, **NEVER prune away the cell line's high-recurrence empirical backdrop (`>=20%`) down to 200 genes** unless direct archive evidence proves the drug actively reverses it. |
| Ordinary active pharmacology | Several hundred genes through approximately 1,000 are entirely normal. |
| Substantial pathway or cell-state disruption | Approximately 800–1,500+ genes may be supported by multiple interacting programs. |
| Potent cytotoxic, epigenetic, transcriptional, translational, kinase, or steroid perturbation | **1,500–3,000+ genes** can be appropriate when pharmacology and archive evidence support extensive remodeling. |
| Exceptional systemic disruption | Remain uncapped; use the full extent of supported directional evidence. |

**Never treat 200–450 genes as a completion threshold.** A prediction at that scale may contain an excellent mechanistic core while still omitting most of the actual response.

When evidence supports 600–1,100+ directional genes, recover them. When evidence supports substantially more, continue. Conversely, do not manufacture weak predictions merely to reach the median.

Breadth depends on effective exposure, target expression, target essentiality, dependency, paralog buffering, collateral pharmacology, cell-state redistribution, and the number of affected cellular compartments.

### 2.2 Dose Concordance Law

Training dose distribution:

| Concentration | Training records |
|---|---:|
| 0.05 µM | 40 |
| 0.5 µM | 1,219 |
| 5.0 µM | 485 |

For the same drug across cell lines:

| Dose relationship | Mean centered cosine concordance |
|---|---:|
| Same dose | **0.2378** |
| Different dose | **0.1060** |

**Same-dose cross-cell-line concordance is approximately 2.24× stronger than cross-dose concordance.**

Treat dose matching as a major determinant of archive transfer, including for unseen cell lines.

- Prefer same-compound, same-dose records when establishing the conserved pharmacological signature.
- Within matched-dose evidence, favor cell lines sharing relevant dependencies, driver states, differentiation programs, and physiological workloads.
- Use cross-dose records to identify mechanism continuity, potency transitions, and exposure-sensitive secondary programs.
- Do not assume that a tenfold concentration change simply scales the number of genes while preserving their identities and directions.
- At lower exposure, selective target engagement and compensatory feedback may dominate. At higher exposure, additional targets, membrane effects, proteotoxicity, metabolic injury, or generalized transcriptional contraction may emerge.
- A potent low-dose compound can produce a stronger response than a weak high-dose compound. Interpret concentration relative to pharmacology.
- When dose is unavailable, favor effects conserved across exposures and avoid automatically importing high-exposure injury programs.

The measured ratio is an empirical transfer prior, not a mandatory numerical weighting coefficient. Same-dose agreement is stronger on average, not universal.

### 2.3 Evidence hierarchy

Integrate evidence according to the question being answered.

| Evidence | Primary use |
|---|---|
| Same drug, same dose, multiple training lines | Conserved drug-specific direction and probable response breadth |
| Same drug, same dose, biologically analogous line | Context-dependent pharmacology and downstream program selection |
| Same drug, different dose | Exposure dependence, conserved mechanism, secondary pharmacology |
| Same target or pharmacological class | Mechanistic effectors, feedback, characteristic liabilities |
| Diverse drugs in the target training line | Recurrent line-specific directional backdrop |
| Diverse drugs in analogous training lines | Transferable lineage and physiological response principles |
| Pan-Tahoe recurrence | Broad directional priors and overlooked-response recovery |
| General cancer biology | Unseen-line inference, expression plausibility, dependency and direction resolution |

Repeated directional agreement across informative records is stronger than an isolated extreme response. An isolated finding can nevertheless be decisive when it follows directly from a distinctive dependency.

Distinguish **conservation across lines** from **recurrence within a line**. The former informs drug transfer; the latter informs the cellular backdrop.

---

## 3. Recurrent cellular response and lineage transfer

### 3.1 Pan-Tahoe directional priors `[DMOD-TAHOE]`

The following genes recur frequently across the complete training set. Percentages are observed directional recurrence frequencies, not predicted probabilities conditional on a particular drug or cell line.

| Recurrently ↑ | Frequency | Recurrently ↓ | Frequency |
|---|---:|---|---:|
| PPP1R15A | 66% | MT-ND1 | 64% |
| TMA7 | 61% | MT-CO3 | 61% |
| TNKS1BP1 | 47% | MT-ND4L | 55% |
| HSPA8 | 46% | FASN | 50% |
| MT-ND6 | 43% | MT-ATP6 | 47% |
| NFE2L1 | 40% | WNT2B | 44% |
| GPX4 | 40% | ADAM32 | 44% |
| CCDC9 | 39% | DHFR | 44% |
| GADD45B | 38% | EGR1 | 44% |
| CAMLG | 37% | NEK11 | 42% |
| DHX38 | 37% | ATN1 | 42% |
| MYL6 | 36% | INTS6 | 41% |
| CDK5RAP3 | 36% | NUP62 | 38% |
| NDUFC1 | 36% | SOX12 | 36% |
| DDIT4 | 35% | ANKMY1 | 36% |

Use these as a directional starting point, especially where mechanistic reasoning alone would overlook recurrent platform responses.

Do not indiscriminately append them to every prediction. For example:

- Translation-dependent immediate-early transcript stabilization can reverse the usual ↓ EGR1 tendency.
- Sterol or fatty-acid compensation can reverse anabolic repression.
- Replication stress with S-phase accumulation can preserve nucleotide synthesis.
- Loss of HIF activity can oppose ↑ DDIT4.
- Mitochondrial transcripts need not move together.

The most useful backdrop extends well beyond these top genes. Recover additional recurrent responders from available line-specific and pharmacological archive records.

### 3.2 Lineage-Identity Suppression Principle `[DMOD-LINEAGE]`

Across all eight training cancer lines, pharmacological perturbation recurrently suppresses genes associated with the cell's established differentiated identity, specialized physiology, extracellular interactions, and high-investment secretory or metabolic functions.

**A stressed cell often relinquishes specialized work before relinquishing basic survival machinery.**

This principle is transferable to unfamiliar cancer cell lines. The transferable feature is the preferential vulnerability of the active lineage program, not a universal list of lineage markers.

#### Empirical training-line anchors

The following are observed examples of recurrent decreases within each training line. They include lineage-associated genes and other reliable line-specific responders; not every individual gene is a canonical lineage marker.

| Training line | Biological context | Recurrently decreased transcripts |
|---|---|---|
| **A-172** | Glioma; matrix, guidance, vascular and adhesion programs | ABI3BP (99%), FLT1 (72%), SUCNR1 (71%), IL7R (71%), DIRAS3 (70%), LRRC17 (62%), DGKG (58%), PLXNA2 (56%), FMN2 (52%) |
| **A498** | Renal carcinoma; epithelial, metabolic and extracellular functions | GPX3 (49%), PTH2R (40%), MMP7 (40%), KIRREL3 (36%), PREX2 (30%), ANPEP (34%), ALDH1A1 (26%) |
| **BT-474** | Luminal breast; differentiated epithelial, secretory and hormone-associated identity | CEACAM6 (70%), RARRES1 (62%), AGR2 (62%), KRT86 (44%), IL1RAPL2 (43%), ST8SIA6 (37%), INPP4B (36%), PBX1 (35%), ACSS2 (35%) |
| **HCT15** | Colorectal; epithelial signaling, Wnt-associated feedback and differentiation | CADPS (66%), SERINC5 (55%), RNF43 (52%), FAT1 (47%), EREG (41%), PALD1 (40%), ZNRF3 (36%) |
| **HepG2/C3A** | Hepatocyte-like; specialized synthesis, transport and metabolism | FERMT1 (59%), ENKUR (56%), SCN9A (54%), APOA2 (50%), ATP10A (41%), EHBP1 (38%), RAB3B (30%), PLA2G2A (33%) |
| **LOX-IMVI** | Melanoma; neural-crest-associated, guidance and structural programs | PHACTR1 (76%), VEPH1 (65%), C2CD2 (65%), MAP3K7CL (61%), DSCAM (58%), DNER (58%), SAMD3 (56%), ANK3 (54%), NTM (53%) |
| **PANC-1** | Pancreatic carcinoma; poorly differentiated epithelial and mesenchymal remodeling | GRIN2A (37%), FBXO27 (33%), ZNF546 (28%), THSD7A (25%), NALCN (23%) |
| **SW480** | Colorectal; intestinal identity, Wnt-associated differentiation and adhesion | APCDD1 (52%), PCDH9 (45%), ANO1 (44%), HS3ST5 (40%), FOXQ1 (38%), GRIK2 (31%), DACH1 (25%) |

The magnitude and composition of recurrence differ substantially between lines. A strong recurrent marker in one line need not transfer even to another line of the same tissue origin.

#### Predicting an unseen cell line without measured baseline expression

Construct a biological prior rather than assuming the cell is an average of the training lines.

1. **Identify tissue and histological origin.** Infer the differentiated functions normally performed by that lineage.
2. **Infer the retained cancer-cell state.** Distinguish differentiated secretory, proliferative epithelial, mesenchymal, neural-crest-like, metabolically specialized, and other relevant states.
3. **Establish likely driver and suppressor dependencies.** Use established cancer biology where known; retain uncertainty about unverified genotypes and functional pathway activity.
4. **Infer plausible high-expression identity genes.** Consider lineage transcriptional outputs, characteristic secreted products, transporters, metabolic enzymes, structural proteins, receptors, extracellular matrix, and differentiation-associated signaling.
5. **Choose training analogues separately for each biological axis.** One training line may best approximate oncogenic signaling, another secretory workload, and another mechanical state.
6. **Transfer the direction of the biological program.** Substitute plausible genes of the unfamiliar lineage rather than copying the source line's marker list.
7. **Resolve direct pharmacological exceptions.** A differentiation-inducing drug, nuclear-receptor agonist, compensatory metabolic response, or selective transcriptional activator can preserve or increase identity functions despite broader stress.

Without measured baseline expression, represent expression plausibility through ranking. Favor well-established, commonly retained cancer-lineage programs over speculative markers of the corresponding normal tissue.

Do not assume that every carcinoma retains mature tissue physiology. Poorly differentiated tumors may invest more heavily in migration, extracellular interactions, developmental signaling, and stress tolerance than in mature secretory products.

### 3.3 Functional extensions of lineage suppression

These are mechanistic candidate programs, distinct from the empirical recurrence frequencies above.

**Hepatocyte-like synthesis and metabolism**

Synthetic withdrawal favors ↓ ALB, A2M, AGT, FGL1, C5, SERPINF1, GPX3, APOA2. Impaired lipid export can lower APOB despite ↑ APOA1, APOC1. Increased export can favor ↑ APOB with ↓ PLIN2.

Acute-phase adaptation can raise SERPINA1. Metabolic stimulation can raise ALB, TTR, FABP1 despite ↓ C3, CP. Glycolytic reallocation favors ↓ PCK1. Nutrient-replete glucocorticoid responses can instead favor ↑ FKBP5, SREBF1, ACACA, GPAM.

**Luminal and secretory breast identity**

Identity withdrawal supports ↓ TRPS1, INPP4B, PBX1, KRT7, EPPK1, CEACAM6, AGR2, MUC5AC, DSC2. HER2 attenuation can lower TNFRSF12A.

Retained differentiation supports ANKRD30A, PRLR, PBX1, ATP2C2. Progestin or glucocorticoid signaling can induce CEBPB, S100P, BIRC3, NEDD4L, FLNA, PDLIM1, FGD4, SDC2. Selective adhesion loss can pair ↓ CDH3, ITGA2, ITGB6 with ↑ ELF3, SPINT2.

**Intestinal and colorectal identity**

Differentiation loss supports ↓ ESRP1, PKP3, TFF3, B3GNT3. Progenitor withdrawal can favor ↓ HES1 and ↑ CDKN1B. Selective Wnt attenuation in APC-altered cells can lower AXIN2, SP5, CDK8 without requiring uniform loss of every Wnt-associated transcript; NOTUM can rise independently.

**Glial and invasive matrix identity**

ERK withdrawal can suppress AVIL, HMGA2, IGF2BP2, IGFBP3, PGF, FLT1, ITGB5, CTSL. Reduced guidance favors ↓ MAP1B, DOCK3, SEMA5A, DCLK2, PLXNA2.

cAMP-associated remodeling may couple ↓ S100A10, PLAT to ↑ VEGFA, L1CAM, EFNA3, NGEF. Selective matrix reinforcement can increase MMP2, FBN1, COL1A2 even during reduced invasion.

**Renal, melanocytic, and poorly differentiated epithelial states**

Resolve the retained phenotype before extrapolating. Renal cancer may preferentially lose epithelial transport, extracellular enzymes, or specialized metabolic functions while retaining hypoxia-associated signaling. Melanoma may emphasize developmental guidance, adhesion, and neural-crest-associated programs rather than mature pigment synthesis. Poorly differentiated pancreatic carcinoma may remodel invasive and mechanical workloads without a substantial mature exocrine program.

---

## 4. Pharmacological context and dependency

### 4.1 Predict effective action, not nominal target alone

Consider:

- Biochemical target spectrum and dose-dependent selectivity.
- Target expression, pathway activity, essentiality, and residual function.
- Amplification, activating mutations, loss-of-function mutations, and bypass signaling.
- Paralogs, redundant metabolic routes, and extracellular nutrient availability.
- Compound properties including electrophilicity, nucleotide incorporation, membrane partitioning, lysosomal accumulation, and organelle accessibility.
- Whether the perturbation impairs an active dependency or a largely unused function.

A selective inhibitor of a central dependency can generate a broader response than a chemically promiscuous compound acting on buffered targets.

### 4.2 Separate pathway inhibition from downstream dependence

Training-line examples illustrate transferable reasoning:

- **LOX-IMVI:** BRAF V600E can sustain ERK output despite upstream receptor blockade.
- **HCT15 and PANC-1:** Mutant KRAS can preserve downstream signaling after receptor inhibition, while adhesion, trafficking, or RNA processing still change.
- **A-172:** PTEN deficiency can sustain AKT-mediated survival during MEK inhibition. Partial growth withdrawal and glioma-state remodeling need not imply complete arrest.
- **BT-474:** HER2 amplification and altered PI3K signaling make receptor–PI3K–AKT dependencies particularly relevant.
- **A498:** VHL deficiency and HIF isoform context can preserve hypoxia-associated outputs despite attenuation of unrelated growth pathways.

Direct downstream blockade can bypass resistance to an upstream inhibitor. Dual-pathway inhibition can remove compensatory buffering and extend repression into nutrient uptake, replication, secretion, and lineage functions.

### 4.3 Demand versus damage

The most reusable directional distinction is:

**Falling demand favors repression. Damage to machinery that remains necessary favors compensation.**

Apply this independently to each compartment.

| Perturbed function | Reduced workload | Persistent need with impaired function |
|---|---|---|
| DNA synthesis | Replication machinery ↓ | Fork protection and recovery ↑ |
| Translation | Ribosome production ↓ | Ribosome assembly and recovery ↑ |
| Protein folding | Constitutive chaperone demand ↓ | Stress-inducible chaperones ↑ |
| Secretion | ER and export capacity ↓ | ER folding and quality control ↑ |
| Respiration | Oxidative investment ↓ | Nuclear respiratory compensation ↑ |
| Lipid synthesis | Anabolic machinery ↓ | Sterol-deficiency feedback ↑ |
| Adhesion and motility | Invasive structures ↓ | Cortical repair and reinforcement ↑ |

Both columns can operate simultaneously in different branches of the same cell.

---

## 5. Shared downstream module registry

The `[DMOD-…]` identifiers below are the canonical definitions of recurring downstream programs. Pharmacological sections should reference them rather than reproduce their gene inventories.

A module defines a **conditional directional program**, not a mandatory signature or a self-contained DEG list. Its genes are representative anchors and expansion seeds. Recover additional supported members from archive evidence and coherent biological relationships.

The recurring backdrop modules `[DMOD-TAHOE]` and `[DMOD-LINEAGE]` are defined in Section 3 and apply throughout.

## 5.1 Growth signaling and cell-state redistribution

### `[DMOD-ERK]` ERK/MAPK output and feedback

ERK-driven transcription maintains immediate-early genes, feedback inhibitors, mitogenic outputs, and context-dependent adhesion programs.

**Activation or rebound:**

↑ FOS, FOSB, JUNB, EGR1, EGR2, DUSP4, DUSP5, DUSP6, SPRY2, SPRY4, ETV4, ETV5.

**Sustained attenuation:**

↓ DUSP4, DUSP5, DUSP6, SPRY2, SPRY4, SPRED2, ETV4, ETV5, CCND1, frequently EGR1, IER3, ZFP36, and sometimes HBEGF.

Feedback inhibitors can decline precisely because their inducing signal has been removed. Receptor or ligand compensation may rise despite reduced downstream output.

Stress signaling can independently raise ATF3, IER2, IER3, JUNB, ZFP36. Distinguish pathway-specific feedback from generalized immediate-early activation.

Sustained mitogen withdrawal can recruit `[DMOD-E2F]`, `[DMOD-LIPID]`, `[DMOD-ACTIN]`, and `[DMOD-LINEAGE]`.

### `[DMOD-AKT]` PI3K–AKT–mTOR growth and survival

Effective attenuation can reduce nutrient acquisition, translation initiation, lipid synthesis, growth-factor-supported survival, and secretory investment.

Potential compensatory or FOXO-associated outputs include ↑ IRS2, IGF1R, ERBB3, INSR, SESN3, BCL2L11, CDKN1B, and stress-dependent DDIT4.

Select these according to lineage and feedback competence. FOXO translocation or BIM and p27 protein stabilization does not establish increased FOXO1, BCL2L11, or CDKN1B transcripts.

mTORC1 inhibition can reduce translation or alter autophagic flux before major transcriptional changes occur. Sustained growth withdrawal recruits `[DMOD-RIBOSOME]`, `[DMOD-LIPID]`, `[DMOD-SECRETORY]`, and sometimes `[DMOD-E2F]`.

Residual MAPK activity can preserve proliferation despite substantial metabolic contraction.

### `[DMOD-E2F]` RB-mediated cell-cycle withdrawal

Use when fewer cells enter or sustain S phase because of mitogen loss, CDK inhibition, durable checkpoint signaling, or differentiation.

**↓ Replication licensing and synthesis**

E2F1, E2F2, E2F7, CDC6, CDT1, MCM2, MCM3, MCM4, MCM5, MCM6, MCM7, MCM10, GINS1, GINS2, CDC45, RFC3, PCNA, PCLAF, POLD4, DTL.

**↓ Nucleotide supply and one-carbon investment**

RRM1, RRM2, TYMS, TK1, DHFR, SHMT2, GART, CD320, DNPH1, SLC29A1 unless salvage compensation dominates.

**↓ Replication-associated chromatin assembly and repair**

H2AC6, DEK, CHAF1A, CHAF1B, ASF1B, ZRANB3, RAD51, RAD51B, NSMCE2, FANCB, GEN1, SCAPER, BARD1, RFWD3.

With durable withdrawal, extend into `[DMOD-G2M]`.

Do not infer complete E2F repression from reduced CCND1 alone. Assess RB competence, residual cycling, and whether the drug arrests cells before or after S-phase entry.

### `[DMOD-FORK]` Replication stress and S-phase accumulation

Fork stalling after entry can preserve or increase genes otherwise lost during conventional growth arrest.

**↑ Fork stabilization, replication capacity, and S-phase-associated repair**

CLSPN, BRIP1, RFWD3, RPA1, MUS81, PCNA, RRM2, DTL, MCM7, CCNA2, TIMELESS, TIPIN.

**↑ Repair in competent S/G2 cells**

BRCA1, RBBP8, FANCD2, SLF1, RAD51 where supported.

Replication-associated histones H1-2, H1-3, H1-4 can rise if DNA synthesis continues. Severe replication failure can instead destabilize replication-dependent histone transcripts.

Mitotic decreases may initially be selective. Prolonged damage can transition into `[DMOD-TP53]`, `[DMOD-E2F]`, and `[DMOD-G2M]`.

The critical distinction is **stalling after S-phase entry versus preventing S-phase entry**.

### `[DMOD-G2M]` Mitotic contraction, delay, and failed division

**Depletion of actively cycling G2/M cells favors ↓**

- Mitotic entry and regulation: BORA, CCNB1, CCNB2, CDK1, CKS2, NEK2, PLK1, MASTL, AURKA, AURKB.
- Kinetochore and spindle: NDC80, SPC25, BUB1, BUB1B, CENPE, KIF2A, KIF18A, KNTC1, NUSAP1, NCAPG.
- Chromosome segregation and cytokinesis: TOP2A, CDC20, UBE2C, RACGAP1, ANLN, CEP55, PRC1, KIF20A.

**Mitotic delay is not equivalent to mitotic contraction.**

Acute enrichment of mitotic cells can preserve SMC2, ZWINT, and other mitotic transcripts or favor ↑ NUDC, CETN3. Spindle disruption need not immediately induce widespread G2/M repression.

Cytokinesis failure without durable p21–RB arrest can permit another S phase, histone synthesis, polyploid growth, and continued investment in RNA handling, proteostasis, mitochondrial maintenance, and the cortex.

Prolonged arrest, senescence, or cycling-cell depletion favors the full downward program.

### `[DMOD-TUBULIN]` Tubulin autoregulation

Excess soluble tubulin after microtubule depolymerization promotes translation-dependent tubulin mRNA decay:

↓ TUBA1B, TUBB, and additional expressed tubulin isoforms where supported.

Polymer stabilization can deplete the soluble pool and favor:

↑ TUBA1B, TUBA1C, TUBB4B.

Resolve this proximal response separately from mitotic redistribution and generalized cytoskeletal remodeling.

### `[DMOD-TP53]` TP53-mediated damage and checkpoint transcription

Genotoxicity, nucleolar disruption, replication-associated injury, or direct p53 stabilization in a competent cell can favor:

↑ CDKN1A, GADD45A, BTG2, MDM2, FDXR, PMAIP1, BBC3, SESN1, SESN2, TIGAR, ZMAT3, TP53INP1.

Select the arrest, repair, metabolic, and apoptotic branches according to damage type and severity.

- Spindle disruption alone is weaker evidence for a complete p53 transcriptional response.
- In TP53-defective training lines such as BT-474, HCT15, PANC-1, and SW480, downweight the coordinated canonical panel.
- TP53 dysfunction does not eliminate ATR signaling, fork stress, p53-independent checkpoints, or broad cytotoxic responses.
- E2F1 can independently induce SIVA1.
- Repair-factor recruitment need not increase DDB2, XPC, or RRM2B transcripts.

Stable p53 protein does not require ↑ TP53 mRNA.

---

## 5.2 Transcription, RNA handling, and translation

### `[DMOD-RNA]` Transcription, elongation, processing, and RNA stability

**Impaired transcription**

Initiation or elongation failure preferentially depletes labile transcripts. Elongation impairment can additionally penalize long transcription units.

Export contraction supports ↓ XPOT, NXF1, NUP155 and related transport machinery.

Loss of nuclear RNA can yield apparent relative ↑ EEF1G, EIF3L, ACTG1, PKM, PGK1 after normalization. Such changes need not represent increased absolute RNA synthesis.

**Rising RNA-handling demand**

↑ Transcription and chromatin-associated machinery: SUPT6H, ELL, CTR9, MED15, SP1, RUVBL2.

↑ Splicing and spliceosome-associated factors: U2AF2, SF3B6, NONO, PRPF8, SF1, CWC25, SNW1, RBMX2, PRPF31, DHX38, CLK3, CDK11B.

↑ Maturation and surveillance: CASC3, EIF4A3, DGCR8, EWSR1, RAVER1, LENG8, EXOSC1.

Increased RNA-processing demand can coexist with falling translation. Direct processing inhibition can instead reduce production of mature transcripts despite attempted compensation.

### `[DMOD-RIBOSOME]` Ribosome biogenesis and translation capacity

**Growth-dependent biosynthetic contraction**

↓ Ribosome production: POLR3D, NOLC1, DDX21, DDX24, WDR55, WDR43, USP36, MDN1.

↓ Translation capacity and tRNA-associated machinery: EIF3K, EIF4H, EIF6, RBM3, DUS1L, AARS1, CARS1, IARS1, GARS1, TRIT1, DENR, NAA35.

Sustained disruption of eIF4F assembly can deplete labile growth regulators and secondarily suppress replication, secretion, and maintenance.

**Compensation despite impaired translation**

↑ Ribosome assembly: DDX18, DDX21, DDX24, DDX27, NCL, NOLC1, NOP56, NOP58, PES1, WDR43, UTP11, UTP14A, KRR1, ESF1.

↑ Maturation and export: RBM19, URB1, ZNF692, RSL1D1, NSA2, CEBPZ, UTP20, UTP3, NOB1, ZNF622.

↑ Translational recovery: RACK1, NARS1, SARS1, EEF2, EIF3I, EIF4G1, EIF5.

Do not assign uniform direction to every ribosomal protein. Distinguish ribosome assembly, mature ribosomal transcripts, initiation, elongation, and aminoacylation.

### `[DMOD-IEG]` Immediate-early response and translation-dependent RNA decay

Early translation elongation blockade can remove labile repressors and interrupt translation-dependent transcript decay.

Potentially strong ↑ FOS, FOSB, JUN, JUNB, EGR1, EGR2, EGR3, ATF3, IER2, IER3, DUSP1, ZFP36, GADD45A, GADD45B.

This response can occur despite declining protein synthesis and need not imply increased mitogenic signaling.

Loss of labile HIF protein can concurrently favor ↓ VEGFA, DDIT4, BHLHE40, KDM3A.

Resolve overlap with `[DMOD-ERK]`, `[DMOD-ISR]`, and `[DMOD-HIF]` according to the compound's proximal effects.

---

## 5.3 Proteostasis, ER function, and trafficking

### `[DMOD-ISR]` Integrated stress response and ATF4

Uncharged tRNAs, amino-acid insufficiency, ER stress, mitochondrial stress, or other effective eIF2α-kinase inputs can preferentially increase ATF4-dependent transcription.

**↑ Core adaptation**

DDIT3, PPP1R15A, ASNS, ATF3, TRIB3, STC2, DDIT4, CHAC1.

**↑ Amino-acid acquisition and synthesis**

SLC38A2, SLC7A1, SLC7A5, SLC3A2, SLC7A11, PHGDH, PSAT1, PSPH, SHMT2, CTH, and selected aminoacyl-tRNA synthetases.

**↑ Redox and recovery branches**

GCLC, GCLM, SESN2, and related stress-dependent effectors when supported.

Reduced nutrient demand can instead lower SLC38A1, SLC38A2, SLC7A1. Blocking eIF4E phosphorylation alone need not activate the ISR.

ATF4 protein induction is substantially translational; a complete response does not require ↑ ATF4 mRNA.

### `[DMOD-HSP]` Cytosolic and compartment-specific folding stress

**Inducible cytosolic heat-shock response**

↑ HSPA1A, HSPA1B, DNAJA4, DNAJB1, HSPH1, HSP90AA1, HSPB1, BAG3.

**Increased constitutive folding demand**

↑ HSPA8, HSP90AB1, selected cochaperones.

**Actin and tubulin folding**

↑ TCP1, CCT5 and supported chaperonin subunits.

**Mitochondrial folding**

↑ HSPD1, HSPE1, HSPA9 where organelle stress warrants.

Growth withdrawal can lower HSP90AA1, CCT5, and other workload-dependent chaperones even when individual inducible stress genes rise.

Do not equate cytosolic heat shock with ER folding overload.

### `[DMOD-PROTEASOME]` Proteasome impairment and recovery

Impaired proteolysis can activate NFE2L1-dependent proteasome recovery.

↑ PSMA4, PSMA5, PSMB5, PSMB6, PSMC4, PSMD11, and additional coherently induced proteasome subunits.

Protein accumulation can additionally recruit `[DMOD-HSP]`, `[DMOD-ISR]`, `[DMOD-ERFOLD]`, and selective autophagic investment.

NFE2L1 activation involves protein processing. Its transcript need not increase for the recovery program to operate.

### `[DMOD-ERFOLD]` ER folding overload and unfolded-protein adaptation

Use when unfolded secretory proteins, impaired glycosylation, ER calcium disruption, or blockage of ER quality control creates persistent folding demand.

**↑ Folding and quality control**

HSPA5, HSP90B1, DNAJB9, HERPUD1, HYOU1, DNAJC3, PDIA4, PDIA6, EDEM1, SEL1L.

**↑ Adaptive translocation and export**

SEC61G, SEC24A, selected ER-associated degradation and transport factors.

**↑ ER expansion**

XBP1, BCAP31 and associated adaptive outputs where supported.

Total XBP1 abundance does not establish XBP1 splicing. The PERK–ATF4 branch can recruit `[DMOD-ISR]` without equivalent activation of every ER program.

### `[DMOD-SECRETORY]` Secretory workload contraction

Use when the cell reduces production, processing, or export of differentiated products. Transport inhibition alone does not establish falling secretory demand.

**↓ Insertion, translocation, and glycosylation**

SEC63, SPCS1, EMC4, TRAM2, ALG2, DPM1, OSTC, RPN1, STT3A, STT3B, MAGT1, PGM3, MGAT4A, MGAT5.

**↓ ER maintenance**

HSPA5, HSP90B1, SUCO, CANX, PDIA3, ERLEC1, ERN1, DNAJC25, UFM1, CREB3L2, TMEM39A, HSPA13.

**↓ Export, retrieval, and Golgi trafficking**

MCFD2, SURF4, LMAN1, LMAN2, MIA3, SAR1A, SEC23IP, SEC24D, SEC22A, YIPF5, COPB2, NBAS, KDELR3, GOLGA3, RAB1B, ARF1, TRAPPC1, TRAPPC8, ARL5B, MON2, AP3S1.

Couple to `[DMOD-LINEAGE]` when specialized secretory products are also withdrawn.

A drug can raise ER quality-control genes while lowering differentiated cargo and selected export genes. Resolve folding demand and cargo production separately.

### `[DMOD-TRAFFIC]` Endocytosis, recycling, and lysosomal investment

**Receptor rerouting and membrane adaptation**

↑ DNM2, FHIP1A, PIK3C2B, RAB8B, RAB21, FCHSD2, USP6NL, NCKAP1.

**Recycling and degradative investment**

↑ DENND3, RAB12, GABARAP, TMEM59, with selective lysosomal and autophagy-associated expansion where transcriptionally supported.

**Reduced endolysosomal turnover**

↓ SLC2A6, SLC17A5, DNASE2, MVB12A, STAM.

Acute mTORC1 inhibition can increase autophagic flux without broad induction of autophagy transcripts. Lysosomal accumulation can impair degradation despite compensatory transcription.

---

## 5.4 Mitochondrial and metabolic remodeling

### `[DMOD-MITO]` Nuclear respiratory investment and mitochondrial maintenance

**Compensatory nuclear respiratory transcription**

↑ ESRRA, TFAM, GADD45GIP1, COX20, COX4I1, COX6C, COX6B1, COX7A2, NDUFA1, NDUFA13, NDUFB2, NDUFB3, NDUFB4, NDUFB9, NDUFC2, UQCRB, UQCRQ, ATP5PB, ATP5F1A, ATP5F1C, ATP5MJ, ATP5MK, TIMM21, ROMO1.

**Maintenance during mitotic or organelle stress**

↑ PHB2, MICOS10, COX17, CYCS. Membrane or iron-associated stress can favor ↑ BNIP3L, CISD1.

**Reduced oxidative investment**

↓ NDUFA3, UQCR11, ETFB, MPV17, TXN2, ATP5MK, ATP5ME, MICOS10, TIMM17B, MRM2, CLUH, TOMM5, REXO2, BOLA3, LRPPRC.

Reduced hepatic substrate oxidation can additionally lower PDHX, GLUD1, MCEE.

Respiratory inhibition does not establish repression of nuclear respiratory transcripts. Determine whether the cell is attempting to restore capacity or abandoning the workload.

### `[DMOD-MTRNA]` Mitochondrial-encoded RNA

Mitochondrial RNA impairment, including that associated with some anthracycline responses, can favor:

↓ MT-ND1, MT-CO3, MT-CO1, MT-ND4L, MT-ATP6.

Differential processing, transcript stability, and changes in relative RNA composition can separate MT-ND2, MT-ATP6, and other mitochondrial transcripts from the dominant pattern.

Assess light-strand MT-ND6 independently; its recurrent upward direction in Tahoe contrasts with several frequently decreasing mitochondrial transcripts.

Nuclear respiratory compensation can coexist with mitochondrial-encoded RNA loss.

### `[DMOD-HIF]` Hypoxia signaling and glycolytic compensation

**HIF-associated transcription**

↑ ANKRD37, DDIT4, ADM, P4HA1, STC1, VEGFA, CA9, BHLHE40, KDM3A according to isoform and lineage competence.

**Glycolytic adaptation**

↑ HK2, PFKP, PDK1, PKM, PGAM1, PFKFB3, HIGD1A, SLC2A1, LDHA.

**Attenuated hypoxia-associated output**

↓ CA9, PLOD1, ANGPTL4, VEGFA, DDIT4 where the relevant inducing signal is lost.

PPAR signaling can independently induce ANGPTL4. TXNIP requires a carbohydrate-sensing or other specific regulatory rationale.

In VHL-deficient, HIF-1-deficient A498, HIF-2 activity can sustain VEGFA despite ERK attenuation. More generally, resolve HIF isoform dependence rather than copying a generic hypoxia signature.

### `[DMOD-LIPID]` Anabolic, fatty-acid, and sterol remodeling

**General anabolic contraction**

↓ SRM, G6PD, UGDH, MAT2A, SLC25A26, PANK3.

**Fatty-acid synthesis withdrawal**

↓ FASN, SCD, ACACA, ACLY, and supported lipogenic partners.

**SREBP2/sterol synthesis attenuation**

↓ SREBF2, INSIG1, HMGCS1, HMGCR, MSMO1, FDPS, LSS, SC5D, with broader repression of mevalonate and cholesterol synthesis where coherent.

**Sterol-deficiency compensation**

Reduced accessible cholesterol can instead favor ↑ INSIG1, HMGCS1, HMGCR, LDLR, CYP51A1, FDFT1, and sometimes SCD.

Lipid-stressed renal carcinoma can increase VLDLR. Lipid storage, uptake, synthesis, oxidation, and export need not share a direction.

Direct inhibition of sterol synthesis can transcriptionally increase the inhibited pathway. Separate this feedback from growth-associated repression of fatty-acid synthesis.

### `[DMOD-NRF2]` Electrophilic, oxidative, and thiol stress

Electrophilic chemistry, disrupted glutathione homeostasis, or effective oxidative injury can favor:

**↑ Antioxidant and detoxification**

MAFF, TXNRD1, GCLC, GCLM, GSR, NQO1, HMOX1, SQSTM1, OSGIN1, SRXN1.

**↑ Thiol and amino-acid support**

SLC7A11, SLC3A2, CTH, TXNDC17 where supported.

**Metal-associated branches**

Labile-metal signaling can favor ↑ MT2A, MT1X. Iron handling can favor ↑ FTL and context-dependent ferritin transcription.

Loss of AKT-supported defenses can instead favor ↓ GCLM, G6PD, CBR1, ABCC2.

Account for constitutive antioxidant pathway activity and limited inducible headroom. NRF2 protein stabilization does not require ↑ NFE2L2 mRNA.

Distinguish electrophilic stress from generic cytotoxicity. Isolated ↑ GPX4 or HMOX1 does not establish a complete NRF2 program.

---

## 5.5 Inflammation and interferon

### `[DMOD-NFKB]` Inflammatory signaling and NF-κB feedback

Activation favors:

↑ NFKBIA, TNFAIP3, TNF, CXCL2, CXCL8, CCL20, ICAM1, and context-dependent CSF1, CSF2, BIRC3.

Sustained attenuation of an active inflammatory program can lower these outputs and other lineage-expressed cytokines.

Negative feedback transcripts can rise during pathway activation. Cytokine expression depends strongly on baseline competence and competing ERK, stress, and steroid-receptor signaling.

Suppression of inflammatory cytokines does not determine interferon direction.

### `[DMOD-IFN]` Interferon signaling and antigen-processing investment

**Loss of tonic interferon**

Especially relevant to effective JAK–STAT inhibition in interferon-active cells.

↓ Signaling and sensing: STAT1, STAT2, RIGI, ZNFX1, IFI16, DDX60L, SP100, SP110, HELZ2.

↓ Effectors and feedback: IFI6, IFI27, RNF213, SAMD9, CMPK2, HERC6, GBP1, PLSCR1, PLSCR2, TRIM5, TRIM14, TRIM22, TRIM25, TRIM56, IFIT1, ISG15, LY6E, IFITM3, TAPBP, ERAP1, PARP14.

**Inducible interferon-associated response**

Postmitotic nucleic-acid sensing, selected epigenetic perturbations, or relief of RAS–MEK-associated suppression can favor:

↑ IFI6, IFIT1, IFIT3, MX1, ISG15, PARP9, APOL1.

Immune-associated remodeling can additionally favor ↑ B2M, PSMB8, IFITM1, IFI30, BTN3A2.

Require evidence of signaling competence. DNA damage, mitotic failure, or chromatin remodeling alone does not guarantee a complete interferon response.

---

## 5.6 Mechanical state and extracellular organization

### `[DMOD-ACTIN]` Actin, adhesion, motility, and matrix contraction

**↓ Actin turnover and migration**

DBN1, TWF1, ARPC1A, WASF2, TMSB10, TPM4, LASP1, ACTB, MYO1E, EHBP1, S100A6, TAGLN2, CDC42EP1, CDC42EP3, RAI14.

**↓ Invasive adhesion and signaling**

ITGB3, FLNC, SORBS3, CRK, ARL4C, MMP14, CXCR4, MMP7, CXCL8, INHBA.

**↓ Epithelial adhesion and ERK-supported motility**

ITGA6, ITGB4, VCL, ACTN1, PXN, EZR, SEPTIN10, TNS4, LAMC2.

**↓ Mechanotransduction and matrix production**

CCN1, CCN2, ANKRD1, FN1, ITGBL1, ABI3BP, HAS2, SERPINE1, FAP, ECM1, HSPG2, TNC, TIMP1, COL4A2, NID1, FSTL1, PPIB.

Select the epithelial, mesenchymal, invasive, or matrix-producing branches actually plausible for the line.

Loss of motility can coexist with reinforcement of surviving junctions.

### `[DMOD-CORTEX]` Junctional reinforcement and mechanical repair

**↑ Junctions and structural scaffolds**

ITGB1, NECTIN2, KRT18, TJP1, TACSTD2, PTPRF, PLEC, PPL, EVPL, SPTAN1, SYNE2, DOCK5.

**↑ Cortical maintenance and repair**

MYH9, MSN, FMNL2, AFDN, GSN, PIEZO1, ITGA6, NEDD9, ANXA2, S100A6, S100A10, S100A11, FLII, DBN1, BIN1, ARHGEF10L, DAPK3.

Consider this program during altered cell shape, cytokinesis failure, membrane stress, compensatory adhesion, or epithelial reinforcement.

Do not force all cytoskeletal genes downward because invasion declines. Distinguish dynamic migration machinery from structural preservation.

---

## 6. Resolving competing directional mechanisms

Shared downstream programs frequently overlap. A gene's presence in multiple modules is evidence of regulatory convergence, not permission to predict both directions.

| Conflict | Directional resolution |
|---|---|
| Growth withdrawal versus replication stress | Determine whether cells fail to enter S phase or accumulate within it. |
| Mitotic contraction versus spindle arrest | Determine whether G2/M cells are depleted, enriched, or progressing into failed division. |
| ER folding adaptation versus secretory contraction | Separate burden on folding machinery from production of secretory cargo. |
| Translation inhibition versus ribosome compensation | Separate impaired protein synthesis from transcriptional investment in recovery. |
| ERK attenuation versus immediate-early induction | Distinguish loss of mitogenic transcription from stress activation and impaired RNA decay. |
| Lipogenesis withdrawal versus sterol feedback | Separate fatty-acid demand from accessible intracellular cholesterol. |
| Respiratory injury versus mitochondrial transcription | Resolve nuclear compensation and mitochondrial-encoded RNA independently. |
| Antioxidant induction versus loss of growth-supported defenses | Weigh direct electrophilic or oxidative injury against reduced AKT and anabolic support. |
| Invasive adhesion loss versus cortical reinforcement | Separate migration and matrix production from junction and membrane repair. |
| Inflammatory suppression versus interferon activation | Evaluate NF-κB and interferon signaling independently. |
| Lineage suppression versus receptor-driven differentiation | Allow direct transcriptional induction to override the recurrent identity-loss prior. |

### 6.1 Directional precedence

When evidence conflicts, prefer the explanation that best accounts for effective pharmacology in the actual cellular state.

Generally prioritize:

1. Strong, consistent, context-relevant same-drug directional evidence.
2. Direct pharmacological transcriptional effects and well-supported feedback.
3. Cell-state redistribution and dependency-specific downstream consequences.
4. Recurrent directional responses in the target line or a closely analogous biological state.
5. Broader pan-Tahoe priors and weakly supported module extensions.

This is not an inflexible ordering. A highly recurrent line-specific response can outweigh a weak theoretical prediction from nominal target annotation.

When opposite mechanisms remain genuinely balanced, omit or substantially demote the gene rather than choosing an arbitrary sign.

### 6.2 Common inference errors

Avoid:

- Equating target inhibition with decreased target mRNA.
- Equating kinase activity with kinase transcript abundance.
- Inferring a complete pathway from a single multifunctional stress gene.
- Treating every cytotoxic response as TP53 activation.
- Treating every growth-inhibitory drug as immediate RB–E2F arrest.
- Assuming every mitochondrial transcript moves in the same direction.
- Assuming every chaperone belongs to the same stress compartment.
- Transferring normal-tissue markers without considering cancer dedifferentiation.
- Copying a training cell line's idiosyncratic gene list into an unfamiliar lineage.
- Treating normalized relative RNA enrichment as proof of increased absolute transcription.
- Restricting predictions to genes with familiar textbook pharmacological explanations.

---

## 7. Constructing a high-recall, high-precision prediction

### 7.1 Establish the drug-specific causal signature

Identify the most discriminating consequences of this compound at the specified exposure:

- Direct transcriptional outputs.
- Characteristic target-pathway feedback.
- Distinctive stress or compensatory mechanisms.
- Context-dependent dependencies that determine effective engagement.
- Reproducible same-dose archive signals.

These form the mechanistic center of the prediction.

### 7.2 Recover the cellular backdrop

Independently examine:

- Recurrent upward and downward responders of the target training line, when available — in training cell lines, include the full coherent `>=20%` (and top `15-19%` where supported) backdrop from `query_backdrop(cell_line)` unless the drug's MoA specifically opposes a gene.
- For **unseen cell lines** (where no direct line backdrop exists), query `Pan-Tahoe` as your primary empirical backdrop; ONLY additionally query a training cell line's backdrop when that training line genuinely shares the **same tissue/organ lineage** (e.g., querying colorectal training lines for a colorectal unseen line). When NO training cell line shares the same tissue origin, do NOT import organ-specific backdrop genes from unrelated organs — rely on `Pan-Tahoe` + Tier-0/peer drug records + your own biologically inferred `[DMOD-LINEAGE]` repression genes for that cancer lineage.
- `[DMOD-TAHOE]` pan-platform tendencies.
- `[DMOD-LINEAGE]` suppression of retained specialized functions.
- Changes in proliferation, biosynthetic workload, organelle investment, secretion, adhesion, and metabolism that extend beyond the nominal target.

The backdrop should complement the drug-specific signature rather than overwhelm its distinguishing features.

### 7.3 Expand through supported modules

For every strongly implicated downstream program, consider its full biological extent.

For example:

- Sustained mitogen withdrawal may extend from ERK feedback into E2F-dependent replication, G2/M contraction, nucleotide metabolism, ribosome production, lipid synthesis, adhesion, and lineage-specific functions.
- Proteasome disruption may extend from proteasome recovery into cytosolic folding, ER quality control, integrated stress, redox adaptation, trafficking, and cell-cycle redistribution.
- A transcriptional or epigenetic perturbation may remodel regulatory networks, RNA processing, differentiated identity, secretory machinery, metabolism, and immune-associated programs simultaneously.

Use archive-supported co-regulation to recover individual genes beyond the representative anchors in Core.

**A module is not exhausted when its best-known markers have been predicted.**

Expand through relevant effectors, regulators, structural components, transporters, enzymes, maturation factors, and recurrent line-specific responders. Do not substitute indiscriminate paralog enumeration for biological coverage.

### 7.4 Rank for discrimination and directional F1

Top-20 ranks directly govern **P@20** and should contain the **highest-probability true responders IN THIS SPECIFIC CELL LINE** — never speculative cross-cell-line target genes when the cell line lacks that target dependency!

**Highest priority (Top 1–20 & Core)**

- **When target engagement is strongly confirmed in THIS cell line** (via same-CL/same-dose Tier-0, coherent same-CL peer drugs, or established driver addiction like BRAF/HER2/GR/proteasome): place the sharpest, confirmed drug-specific drivers at the very top alongside the cell line's highest-recurrence (`>=50%`) consistent responders.
- **When target engagement is weak, unverified, or restricted to OTHER lineages** (e.g., an FGFR/JAK/receptor inhibitor in a line lacking that driver/fusion, or where same-CL peer drugs show weak MoA excess): **do NOT push speculative cross-CL MoA genes into Top 1–20 ahead of `>=45–99%` empirical cell-line backdrop genes!** Rank the cell line's highest-frequency (`>=45%`) backdrop anchors and highest-confidence conserved responses first, followed by plausible MoA genes.

**Subsequent priority**

- Coherent downstream consequences of effective target engagement.
- Strong cellular-state, workload, and `20–45%` recurrent cell-line backdrop genes.
- Reproducible stress, metabolic, mechanical, and `[DMOD-LINEAGE]` responses.

**Extended supported coverage**

- Additional archive-consistent module members.
- Full supported `15–25%` cell-line backdrop and pan-Tahoe genes so total breadth matches Tahoe's true ~650–1,100+ DEG envelope (rather than halting prematurely at 200–350 genes).
- Plausible secondary effectors supported by multiple biological relationships.

Protect **P@20** by ranking the highest-probability *in-context* responders first. Protect **directional F1** by continuing through the full supported cell-line backdrop + MoA cascade rather than truncating early.

Do not artificially balance upward and downward predictions. A strongly repressive response may remain predominantly downward; a compensatory or receptor-driven response may contain extensive induction.

### 7.5 Breadth audit before completion

Compare the assembled response with the empirical Tahoe distribution.

If the prediction remains substantially narrower than the ordinary training response, reconsider:

- Has same-dose archive evidence been fully used?
- Has the compound's secondary pharmacology been considered?
- Have full co-regulated downstream programs been recovered?
- Have line-specific recurrent responders been included?
- Has lineage-identity suppression been inferred for the actual cell state?
- Have mitochondrial, RNA-processing, secretory, metabolic, cytoskeletal, and proteostasis responses been assessed independently?
- Is apparent narrowness biologically justified, or merely a consequence of stopping after canonical markers?

For a broad prediction, perform the complementary check:

- Are additional genes supported by recurrence, pharmacology, or coherent downstream biology?
- Have mutually incompatible cell states been combined?
- Has an unrelated high-dose injury signature been imported?
- Are supposedly lineage-specific genes plausible in the target cancer state?
- Has a weak secondary mechanism been expanded beyond its evidence?

The stopping criterion is **exhaustion of defensible directional evidence**, not a predetermined gene count.

---

## 8. Editorial contract for downstream pharmacological sections

Core is the single source of truth for shared downstream programs. Individual drug and class sections should contribute what is distinctive about their pharmacology:

- Effective molecular actions and exposure-dependent target spectrum.
- Characteristic proximal genes and discriminating transcriptional signatures.
- Cellular dependencies, resistance mechanisms, and genotype-specific exceptions.
- Which shared modules are engaged, suppressed, reversed, or only partially expressed.
- Drug-specific deviations from recurrent Tahoe and lineage tendencies.
- Empirical archive observations that materially alter direction, rank, or expected breadth.

Reference shared modules by their canonical IDs. Restate individual shared genes only when their drug-specific behavior, unusual direction, or ranking importance requires emphasis.

Do not impose identical module combinations, fixed gene allocations, or repetitive section templates across pharmacological classes.

### Canonical module index

| ID | Shared biological program |
|---|---|
| `[DMOD-TAHOE]` | Pan-platform directional recurrence |
| `[DMOD-LINEAGE]` | Cellular identity and specialized physiological withdrawal |
| `[DMOD-ERK]` | ERK/MAPK transcription and feedback |
| `[DMOD-AKT]` | PI3K–AKT–mTOR growth and survival |
| `[DMOD-E2F]` | RB-mediated replication and cell-cycle withdrawal |
| `[DMOD-FORK]` | Replication stress and S-phase accumulation |
| `[DMOD-G2M]` | Mitotic contraction, delay, and failed division |
| `[DMOD-TUBULIN]` | Tubulin pool-dependent RNA autoregulation |
| `[DMOD-TP53]` | TP53-mediated damage and checkpoint transcription |
| `[DMOD-RNA]` | Transcription, RNA maturation, processing, and stability |
| `[DMOD-RIBOSOME]` | Ribosome biogenesis and translation capacity |
| `[DMOD-IEG]` | Immediate-early transcription and translation-dependent decay |
| `[DMOD-ISR]` | Integrated stress response and ATF4 |
| `[DMOD-HSP]` | Cytosolic and compartment-specific folding stress |
| `[DMOD-PROTEASOME]` | Proteasome impairment and recovery |
| `[DMOD-ERFOLD]` | ER folding overload and unfolded-protein adaptation |
| `[DMOD-SECRETORY]` | Secretory workload and export contraction |
| `[DMOD-TRAFFIC]` | Endocytosis, recycling, and lysosomal investment |
| `[DMOD-MITO]` | Nuclear respiratory investment and mitochondrial maintenance |
| `[DMOD-MTRNA]` | Mitochondrial-encoded RNA regulation |
| `[DMOD-HIF]` | Hypoxia signaling and glycolytic compensation |
| `[DMOD-LIPID]` | Anabolic, fatty-acid, and sterol remodeling |
| `[DMOD-NRF2]` | Electrophilic, oxidative, and thiol stress |
| `[DMOD-NFKB]` | Inflammatory signaling and NF-κB feedback |
| `[DMOD-IFN]` | Interferon and antigen-processing programs |
| `[DMOD-ACTIN]` | Actin, adhesion, motility, and matrix contraction |
| `[DMOD-CORTEX]` | Junctional reinforcement and mechanical repair |

---

## 9. Final directional audit

Before returning any prediction:

- Resolve the compound's effective mechanism, dose, and cellular dependencies.
- Rank the highest-probability in-context responders at the top (strongly confirmed same-CL drug drivers and >=45% cell-line backdrop anchors; do not place speculative unengaged cross-CL target genes ahead of high-recurrence same-CL backdrop).
- Incorporate the recurrent cellular backdrop and plausible lineage-identity suppression.
- Distinguish direct transcriptional regulation from protein-level activity.
- Resolve opposing module directions by dominant mechanism and cellular state.
- Recover overlooked supported members of every implicated program.
- Validate gene symbols against the applicable gene vocabulary; normalize aliases and remove duplicates.
- Assign each gene exactly one direction.
- Omit genuinely unresolved genes rather than introducing contradictory predictions.
- Check response breadth against the **707-gene training median**, the **546–941 interquartile range**, and the substantial empirically observed upper tail.

**Predict the full supported pharmacological response of the cell, not merely the textbook signature of the target.**
