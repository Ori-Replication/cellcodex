# CellCodex v5 — Core Volume

## 0. Prediction Contract

Predict **signed changes in measured RNA abundance relative to the matched cell-line control following CRISPRi knockdown**. The objective is directional gene-level F1: recover the genes that respond and assign their correct signs.

Begin every prediction with a causal chain:

**Loss of target function → limiting molecular step → accumulating substrate or missing product → competent regulatory response → altered cellular state → directional RNA changes.**

Distinguish three layers of consequence:

- **Primary:** direct effects on RNA synthesis, processing, stability, substrate availability, client maturation or pathway output.
- **Adaptive:** feedback, compensation, surveillance and pathway-specific attempts to restore function.
- **Secondary:** changes in proliferation, biosynthetic investment, metabolic demand, differentiation and population composition.

Use the routed mechanistic chapters to establish the interrupted step and resolve its specific consequences. Use the shared modules in this volume to complete downstream responses, including those outside the routed chapters. **Integrate mechanisms; never concatenate signatures.** Two chapters describing the same stress constitute one explanation, not two independent reasons to expand.

The prediction concerns measured RNA, not protein abundance, enzyme activity, phosphorylation, pathway flux or absolute RNA molecules per cell. These quantities can move in different directions.

**Always exclude the knocked-down target gene itself from both `upregulated` and `downregulated`.**

---

## 1. Response-Scale Calibration for Directional F1

### 1.1 Establish molecular leverage before choosing breadth

CRISPRi reduces transcription rather than instantaneously removing all functional protein. The response depends on residual capacity, turnover, functional demand and the time available for downstream states to develop.

Evaluate four questions in order:

1. **Is the function active here?** Assess target expression, relevant isoform, compartment, expressed clients, substrate availability and lineage-specific demand. A specialized regulator without expressed substrates may produce almost no response. Unknown expression is not evidence of absence, particularly for ubiquitous low-abundance regulators.
2. **How much functional capacity remains?** Distinguish an obligatory catalytic step, structural component or shared assembly interface from an accessory regulator or client selector. Account for paralog substitution, salvage, alternative routes, protein persistence and reserve capacity.
3. **What is the propagation mechanism?** Identify direct RNA consequences, competent sensors, regulatory feedback, shared biosynthetic bottlenecks and potential redistribution across cell-cycle phases. One limiting product can affect thousands of transcripts; hundreds of physical interactions need not affect any.
4. **How much of the response is detectable?** Condition on assay platform, cellular coverage, baseline expression, effect size, perturbation efficacy and the empirical behavior of mechanistically comparable training perturbations.

Long-term essentiality is not equivalent to immediate transcriptional leverage. Conversely, partial depletion of a shared rate-limiting component can cause a disproportionately large response.

### 1.2 Choose an uncapped working scale

| Scale | Total distinct genes, both directions | Mechanistic criteria | Prediction strategy |
|---|---:|---|---|
| **Silent / focal** | **~0–60** | Inactive or weakly used function, buffered peripheral component, specialized cargo, narrow substrate class or substantial residual capacity. | Allow empty or near-empty predictions. Recover specific direct consequences and selective feedback. |
| **Moderate / pathway-specific** | **~60–250** | Expressed dependency with partial buffering, restricted organelle dysfunction, discrete regulon or checkpoint response without widespread cellular remodeling. | Complete the primary response and its strongest supported secondary branches. |
| **Extended / multibranch** | **~250–500** | Substantial machinery impairment with several coherent downstream programs, but incomplete systemic propagation or limited assay sensitivity. | Recover coordinated pathway members beyond landmark genes and resolve competing secondary states. |
| **Broad / systemic** | **~500–1,500+** | Nonredundant disruption of core machinery, pervasive RNA consequences, major biosynthetic failure, widespread proteostasis remodeling or strong proliferative redistribution. | Recover the full supported cascade across primary, adaptive, secondary and empirically co-regulated modules. |
| **Extreme** | **1,500–3,000+ when supported** | Extensive same-target or closely matched evidence for system-wide remodeling under compatible biological and assay conditions. | Pursue full directional recall across the supported expression landscape. Do not truncate at an inherited handbook threshold. |

These are **working ranges, not quotas, minimums, output budgets or hard ceilings**. Transitions are continuous. The extreme range is an observed possibility, not a separate required phenotype.

Broad responses are particularly plausible after consequential disruption of:

- Core ribosomal proteins, rRNA production and ribosome assembly.
- Translation initiation, elongation and shared translation capacity.
- Splicing, RNA maturation, export and surveillance.
- RNA polymerase II, general transcription machinery and central Mediator functions.
- Proteasome function and shared protein-quality-control machinery.
- DNA replication, chromosome segregation and indispensable mitotic machinery.
- ER translocation, folding, glycosylation, essential vesicular trafficking and organelle maintenance.

Membership in one of these systems is insufficient by itself. An accessory subunit, specialized substrate selector or weakly expressed paralog may remain focal.

**When mechanism and archive evidence support a broad cascade, do not stop at 250–400 genes.** A prediction containing only canonical pathway markers can have excellent apparent specificity while missing most of the true response.

### 1.3 Empirical assay-platform envelopes

The following statistics describe **1,849 training perturbations**, not universal biological constants.

| Platform | Training references | N | P10 | P25 | Median | P75 | P90 | Maximum | Mean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| X-Atlas/Orion | HCT116, HEK293T | 543 | 11 | 15 | 30 | 99 | 377 | 2,038 | 133.5 |
| Replogle-Nadig | HepG2, K562 | 1,306 | 21 | 60 | 307 | 969 | 1,616 | 3,194 | 597.9 |

**X-Atlas/Orion:** A narrow baseline envelope with a substantial upper tail. Many responses are focal, but consequential core-machinery failures can produce hundreds or thousands of detectable changes. Do not impose a narrow-platform ceiling on a strongly supported severe lesion.

**Replogle-Nadig:** A substantially broader observed envelope. The upper quartile begins near 1,000 genes, and the upper decile exceeds 1,600. Deeply resolved essential-machinery cascades can legitimately require **500–1,500+ directional predictions**, sometimes considerably more. Truly silent, buffered and selective perturbations remain small.

Platform statistics jointly reflect coverage, perturbation composition, cell-line biology, experimental design and differential-expression ascertainment. The training lines are not crossed factorially between platforms. **Do not attribute the entire difference to sequencing depth, multiply counts by a fixed platform ratio or infer an individual response from the global median.**

Use the platform as a detectability prior; condition the prior on molecular leverage and relevant archive evidence.

### 1.4 Expand by evidence, not by list length

Build the prediction in descending confidence:

1. **Target-specific drivers:** established direct consequences and reproducible same-target responders.
2. **Primary regulons:** expressed pathway members, linked substrates and mechanistically coherent compensatory responses.
3. **Secondary modules:** supported checkpoint, proliferative, folding, metabolic and recycling responses from Section 4.
4. **Extended co-regulation:** additional expressed members of demonstrated programs, supported by matched archive runs and empirical training backdrops.
5. **Conditional peripheral members:** include only when their direction survives cell-state and competing-mechanism checks.

Rank the strongest target-specific drivers first within each direction. Do not bury them beneath hundreds of generic stress or proliferation genes.

For directional F1, an omission loses recall; a reversed sign introduces both a false positive and a false negative. Recovering a complete, directionally coherent regulon is generally more valuable than adding disconnected plausible genes. A broad response warrants deeper coverage **within supported mechanisms**, not indiscriminate relaxation of the evidence standard.

**Breadth and polarity are independent.** Loss of RNA degradation can produce extensive induction without arrest. Failure of growth-supporting transcription can be overwhelmingly repressive. Relative enrichment of stable RNA can accompany reduced absolute biosynthesis. Never enforce equal UP and DOWN counts.

---

## 2. Left-Page Evidence Integration

The experimental archive is evidence about observed responses, not a library of signatures to paste. Use it to estimate molecular leverage, pathway competence, scale, sign and membership separately.

### 2.1 Evidence hierarchy

| Evidence | Highest-value use | Principal limitation |
|---|---|---|
| **Tier-0: same target, same cell line and comparable assay** | Direct empirical anchor for response scale, polarity and transcript membership. | Differences in efficacy, duration, coverage and replicate quality. |
| **Tier-0: same target, different cell line** | Conserved proximal consequences, recurrent responders, candidate modules and plausible severity. | Checkpoint status, lineage, basal demand, phase occupancy and assay envelope can change the response. |
| **Mechanistically similar targets queried from the archive** | Recover the interrupted step's characteristic regulon, severity distribution and extended co-regulated membership. | Functional proximity matters more than pathway-name similarity. |
| **Contrastive or antagonist controls** | Separate competing causal explanations and identify feedback direction. | Opposite perturbations need not produce symmetric RNA responses. |
| **Empirical training backdrops** | Establish cell-line/platform recurrence, generic stress tendencies and expected detectability. | Frequent responders are not necessarily relevant to the current lesion. |
| **Mechanistic knowledge** | Explain observed patterns, resolve disagreements and extend beyond archive coverage. | Biological plausibility alone does not establish differential expression. |

Prefer relevant, convergent evidence over a larger number of loosely related observations. A highly comparable same-target run can outweigh numerous broad pathway neighbors. A closely matched functional neighbor can be more informative for a particular secondary module than a same-target run in an incompatible cellular state.

### 2.2 Query functional neighbors deliberately

When selecting similar targets, distinguish:

- **Same obligatory step:** equivalent catalytic requirements, shared core assembly interfaces or comparable structural dependencies.
- **Same bottleneck, different entry point:** distinct lesions causing accumulation of the same substrate or deprivation of the same product.
- **Same downstream response:** different primary lesions activating a common sensor or transcriptional program.
- **Same domain, different mechanism:** useful contrast, not presumptive positive evidence.

For example, failure of ER client translocation and failure of luminal client folding both affect secretion, but they can drive opposite ER-maintenance responses. Loss of an RNA nuclease and loss of an RNA maturation factor can affect overlapping substrates with opposite signs.

Seek informative contrasts: obligatory versus accessory subunits, synthesis versus degradation, activator versus inhibitor, client delivery versus client disposal, early versus late assembly defects.

**Do not invert an entire antagonist signature.** Reverse only the branch controlled by a demonstrably opposing regulatory relationship. Shared downstream stress can move in the same direction after both perturbations.

### 2.3 Extract consensus at three resolutions

For every useful archive record, separate:

1. **Scale:** How many genes respond, and how strongly does the perturbation propagate?
2. **Module state:** Which programs are induced, repressed, maintained or redistributed?
3. **Gene-level evidence:** Which individual transcripts recur with consistent signs in compatible contexts?

Transfer these resolutions independently. A reference can establish broad severity without establishing the correct mitotic polarity. Another can establish checkpoint polarity without providing the appropriate assay-scale estimate.

When several records are available:

- Identify the recurrent signed core and the modules explaining it.
- Separate stable proximal effects from variable state-dependent tails.
- Test whether recurrent genes are enriched among relevant perturbations rather than merely frequent across unrelated training runs.
- Discount evidence duplicated across closely correlated targets or repeated descriptions of the same experiment.
- Treat missing archive genes as weak negative evidence when coverage is limited; stronger negative evidence requires comparable sensitivity and repeated absence.
- Preserve genuine target-specific exceptions rather than forcing every complex member into a family consensus.

### 2.4 Cross-cell-line transfer: strong conditional signs, weak whole-signature identity

Observed shared-target comparisons in training:

| Reference transfer A → B | Shared targets | Median DEG ratio B/A | Mean sign agreement on overlap | Mean cosine |
|---|---:|---:|---:|---:|
| HCT116 → HEK293T | 23 | 1.13 | 98.0% | 0.135 |
| HCT116 → HepG2 | 51 | 2.00 | 96.9% | 0.062 |
| HCT116 → K562 | 87 | 1.56 | 94.8% | 0.079 |
| HEK293T → K562 | 16 | 2.65 | 94.4% | 0.123 |
| HepG2 → K562 | 318 | 0.70 | 92.3% | 0.059 |

Two facts coexist:

- **Genes detected in both responses frequently retain their signs.** Recurrent same-target overlap is valuable positive evidence.
- **Whole-response similarity is low.** High conditional sign agreement does not imply that most genes transfer, that response sizes match or that the disputed minority is negligible.

The DEG ratios are descriptive medians, not scaling factors. The probability that a gene responds in the new context must be assessed separately from its sign conditional on responding.

Broad perturbations can contain more than a hundred genuine polarity reversals even when total response magnitudes are similar. In training, `RPL6` knockdown produced 2,401 detected changes in K562 and 2,425 in HepG2, with 128 sign flips. Several replication and mitotic genes—including `NDC80`, `RAD51AP1`, `CHEK1` and `BRCA1`—were UP in K562 and DOWN in HepG2. `FDXR` and `DHCR24` showed the opposite polarity. Related ribosomal and nucleolar perturbations exhibited recurrent differences of the same kind.

**Transfer conserved effects first. Reconstruct variable modules from the recipient cell's biology.** Similar response size does not establish similar response direction.

---

## 3. Transferable Cell-State Principles

Infer unfamiliar cell lines through independent biological axes. Do not assign a new cell the complete response profile of its nearest named training reference.

### 3.1 Construct a functional state model

| Axis | Questions | Consequences for prediction |
|---|---|---|
| **Target and client expression** | Are the target, relevant isoforms, substrates and downstream effectors expressed? | Determines whether the lesion has leverage and which genes can respond. |
| **TP53 checkpoint competence** | Is p53 function retained, impaired, inhibited or absent? Can the lesion activate its surveillance route? | Governs `[MOD-P53]`; does not independently determine all growth or damage responses. |
| **RB/E2F and DREAM control** | Can CDK inhibition restrain E2F and late cell-cycle transcription? Are alternative arrest mechanisms available? | Determines whether checkpoint signaling propagates into `[MOD-E2F-REP]` and `[MOD-G2M]`. |
| **Cycling fraction and phase distribution** | Is the population actively dividing, quiescent, differentiating or enriched in a particular phase? Which transition is interrupted? | Determines the size and sign of replication and mitotic modules. |
| **Lineage and attachment** | Adherent epithelial, suspension hematopoietic or another identity? Which adhesion, differentiation and lineage programs are present? | Gates extracellular matrix, junctional, cytoskeletal, receptor and specialized lineage responses. |
| **Secretory and organelle load** | How much protein enters the ER? How strongly are membrane synthesis, trafficking, mitochondrial function and quality control used? | Determines sensitivity to organelle lesions and available compensatory responses. |
| **Metabolic demand** | Which nutrient sources, biosynthetic routes, cofactors, salvage pathways and differentiated outputs dominate? | Determines whether a metabolic defect is buffered, compensated or propagated. |
| **Assay environment** | What platform, coverage, perturbation efficacy and empirical response envelope apply? | Determines detectable breadth independently of biological direction. |

### 3.2 Training references are boundary examples

| Training reference | Relevant biological boundaries | Transferable lesson |
|---|---|---|
| **HCT116** | Generally functional p53–p21 and RB-linked arrest; proliferating adherent colorectal epithelium. | Competent checkpoint induction can accompany extensive replication, chromatin and anabolic repression. The narrower observed platform envelope is not an intrinsic limit on epithelial responses. |
| **HEK293T** | Viral transforming activities compromise canonical p53 and RB control; rapidly proliferating adherent transformed cells. | Favor proximal effects and checkpoint-independent responses when canonical surveillance is impaired. Functional inhibition is not equivalent to gene absence. |
| **HepG2** | Generally p53-responsive adherent hepatic epithelium with substantial secretory, lipid, redox and differentiated metabolic investment. | Strong secretory and metabolic demand can amplify relevant dependencies. Checkpoint, recycling and metabolic remodeling can coexist in broad responses. |
| **K562** | Functionally p53-deficient, rapidly proliferating suspension myeloid/erythroid lineage with substantial translation, iron and heme-associated demand. | Broad responses remain possible without canonical p53 induction. Phase redistribution, proteostasis and metabolic adaptation can dominate. Erythroid programs are lineage-specific, not universal suspension features. |

These are reference conditions, not unconditional signatures. Verify the relevant functional state whenever better evidence is available.

### 3.3 Keep the axes independent

**Checkpoint competence is not checkpoint activation.** Functional p53 permits an appropriate response; it does not guarantee one. A p53-deficient cell can still suppress replication, arrest, experience mitotic failure or activate an ISR.

**TP53 status is not RB status.** Separate upstream surveillance, CDK inhibition, RB/E2F restraint and DREAM-mediated repression. One branch can remain functional while another is impaired.

**Division rate is not phase occupancy.** Slower net growth can result from G1 withdrawal, prolonged S phase, G2 accumulation, mitotic arrest or selective loss of particular populations. These states do not produce identical RNA signatures.

**Basal load determines sensitivity, not direction.** Heavy secretion increases ER dependency; whether folding transcripts rise or fall depends on client accumulation versus reduced delivery. High translation demand increases sensitivity to ribosome failure without fixing the sign of ribosomal transcripts.

**Attachment is not lineage.** Suspension physiology does not imply erythroid metabolism, and epithelial attachment does not imply hepatic export. Transfer only the expressed, mechanistically relevant features.

**Assay depth is not a cell-intrinsic property.** Borrow checkpoint behavior, lineage programs, metabolic dependencies and response-scale calibration from whichever references best match each axis.

For an unfamiliar cell, assemble a composite model rather than choosing a single nearest neighbor. When a boundary is uncertain, preserve effects shared across plausible states and narrow only the predictions contingent on that uncertainty.

---

## 4. Canonical Shared Response Modules

These modules are the **single source of truth for recurring downstream programs**. Domain chapters should identify the initiating mechanism, specify which modules are engaged and describe exceptions rather than reproduce their gene lists.

A module is a conditional directional program, not a mandatory block. Its listed genes are representative anchors and expansion neighborhoods, **not an exhaustive vocabulary or an automatic inclusion set**. Recover additional expressed members from archive evidence and established co-regulation when warranted.

Modules may be primary for one perturbation and secondary for another. A selective lesion can activate a single module without systemic collapse; a broad lesion can engage several modules with different signs.

### [MOD-P53] — Canonical p53–p21 surveillance

**Trigger:** Appropriate DNA damage, replication stress, nucleolar/ribosomal surveillance or another established p53-stabilizing mechanism in a functionally competent cell.

**Canonical direction: UP**

- **Checkpoint and feedback:** `CDKN1A`, `MDM2`, `GADD45A`, `BTG2`, `DDB2`, `RRM2B`.
- **Stress and survival regulation:** `SESN1`, `SESN2`, `ZMAT3`, `TP53INP1`, `PHLDA3`, `TIGAR`.
- **Ribosomal and mitochondrial-associated outputs:** `RPS27L`, `FDXR`, `TRIAP1`, `AEN`.
- **Conditional severe-damage or apoptotic branch:** `BBC3`, `PMAIP1`, `BAX`, `FAS`, `TNFRSF10B`.

**Propagation:** p21-mediated CDK inhibition can activate RB/E2F restraint and DREAM repression, recruiting `[MOD-E2F-REP]` and `[MOD-G2M]` when those downstream controls are functional.

**Boundaries:**

- p53 stabilization is primarily a protein-level event; do not infer `TP53` RNA induction automatically.
- Nucleolar stress requires a functioning surveillance connection. Disruption of a surveillance component can weaken the response expected from other ribosome-biogenesis lesions.
- `CDKN1A`, `GADD45A` and related genes also have p53-independent regulation. Require coherent evidence before assigning the entire module.
- The apoptotic branch requires additional support; checkpoint activation alone does not establish commitment to cell death.
- In p53-impaired cells, remove the canonical induction prior rather than reversing the module.

### [MOD-E2F-REP] — RB/E2F, S-phase, replication and nucleotide demand

**Trigger:** Reduced G1/S entry, RB/E2F restraint, DREAM activation, sustained proliferative withdrawal or coherent loss of replication-associated transcription.

**Canonical contraction: DOWN**

- **G1/S transcription and licensing:** `E2F1`, `E2F2`, `E2F8`, `CCNE1`, `CCNE2`, `CDC6`, `CDT1`, `ORC1`, `ORC6`, `MCM2`, `MCM3`, `MCM4`, `MCM5`, `MCM6`, `MCM7`, `MCM8`, `MCM10`.
- **Origin firing and replisome:** `CDC45`, `GINS1`, `GINS2`, `GINS3`, `GINS4`, `CDC7`, `DBF4`, `PCNA`, `PCLAF`, `RFC3`, `RFC4`, `RFC5`, `FEN1`, `POLE2`, `POLD1`, `RPA2`, `TIMELESS`, `TIPIN`, `CLSPN`.
- **Nucleotide supply:** `RRM2`, `TYMS`, `TK1`, `DTYMK`, `DUT`, `DHFR`, `DTL`.
- **Replication-coupled chromatin and maintenance:** `UHRF1`, `DNMT1`, `HELLS`, `NASP`, `ASF1B`, `CHAF1A`, `CHAF1B`, `ATAD2`, `CDCA7`, `SKP2`.
- **S-phase-associated repair and genome integrity:** `BRCA1`, `BRCA2`, `RAD51`, `RAD51AP1`, `CHEK1`, `FANCI`, `FANCD2`, `UBE2T`, `MSH2`, `MSH6`, `EXO1`, `PARPBP`, `PSMC3IP`.

**Alternative states:**

- Persistent S-phase occupancy can preserve or increase replication-associated RNA despite stalled DNA synthesis.
- Derepression of E2F or loss of an inhibitory regulator can favor UP.
- Active DNA damage signaling can recruit selected repair genes while proliferation-linked repair transcripts decline.
- A replication lesion does not imply repression of every replication gene. Distinguish the interrupted enzyme from the population's transcriptional state.

`RRM2B` checkpoint induction can coexist with `RRM2` repression. Do not merge these distinct regulatory responses.

### [MOD-G2M] — G2/M transcription, spindle, chromosome segregation and cytokinesis

**Trigger:** Reduced entry into late cell-cycle phases, loss of FOXM1/MYBL2-dependent transcription, DREAM-mediated withdrawal or sustained reduction in the mitotic population.

**Canonical contraction: DOWN**

- **Late-cycle regulation:** `MYBL2`, `FOXM1`, `CCNA2`, `CCNB1`, `CCNB2`, `CDK1`, `CDC25B`, `CDC25C`, `PLK1`, `AURKA`, `AURKB`, `NEK2`, `CDC20`, `BIRC5`, `MKI67`, `CKS2`, `CDKN3`, `TOP2A`.
- **Spindle formation and motors:** `TPX2`, `ASPM`, `NUSAP1`, `DLGAP5`, `HMMR`, `KIF11`, `KIF14`, `KIF15`, `KIF18A`, `KIF20A`, `KIF20B`, `KIF23`, `KIF2C`, `TACC3`, `SPAG5`.
- **Kinetochores and segregation:** `NDC80`, `NUF2`, `SPC24`, `SPC25`, `ZWINT`, `CENPE`, `CENPF`, `CENPK`, `CENPM`, `CENPN`, `CENPW`, `BUB1`, `BUB1B`, `MAD2L1`, `TTK`, `TRIP13`, `SGO2`, `MIS18A`, `MIS18BP1`.
- **Chromosome organization and cytokinesis:** `NCAPD2`, `NCAPG`, `NCAPH`, `CDCA5`, `CDCA8`, `PRC1`, `ANLN`, `CEP55`, `ECT2`, `RACGAP1`, `DIAPH3`.
- **Extended proliferative architecture, when co-regulated:** `LMNB1`, `LBR`, `TMPO`, `TUBA1B`, `TUBA1C`, `TUBB`, `TUBB4B`, `STMN1`, `HMGB2`, `HMGB3`, `HMGN2`, `ANP32E`, `PTMA`, `CSE1L`, `RANBP1`.

**Alternative states:**

- G2 or mitotic accumulation can retain or enrich late-cycle transcripts even when division has stopped.
- Spindle failure can initially produce UP or maintenance of mitotic markers; prolonged withdrawal or depletion of mitotic cells can reverse the pattern.
- Cytoskeletal and nuclear-envelope genes also respond to attachment, differentiation and structural remodeling. Require stronger support for peripheral members.

Resolve `[MOD-E2F-REP]` and `[MOD-G2M]` independently. They often contract together, but neither requires the other.

### [MOD-ANAB] — Growth-dependent anabolic, nucleotide and lipid investment

**Trigger:** Sustained loss of biomass demand, reduced growth-supporting transcription, diminished nutrient utilization or withdrawal from proliferation.

**Canonical contraction: DOWN**

- **Serine, glycine and one-carbon metabolism:** `PHGDH`, `PSAT1`, `PSPH`, `SHMT1`, `SHMT2`, `MTHFD1`, `MTHFD2`, `MTHFD1L`.
- **De novo nucleotide metabolism:** `PPAT`, `GART`, `PFAS`, `PAICS`, `ATIC`, `CAD`, `DHODH`, `UMPS`, `CTPS1`, `IMPDH2`.
- **Fatty-acid synthesis and modification:** `ACLY`, `ACACA`, `FASN`, `SCD`, `FADS1`, `FADS2`, `ELOVL6`, `FABP5`.
- **Sterol and mevalonate investment:** `ACAT2`, `HMGCS1`, `HMGCR`, `MVK`, `MVD`, `FDPS`, `FDFT1`, `SQLE`, `LSS`, `EBP`, `DHCR7`, `DHCR24`, `TMEM97`.

**Alternative states:**

- Amino-acid limitation and `[MOD-ISR]` can induce serine synthesis despite slower growth.
- Sterol depletion can activate SREBP-dependent compensatory transcription even during broader anabolic suppression.
- Lipid accumulation, impaired lipid delivery and loss of membrane demand produce different feedback states.
- Mitochondrial one-carbon demand can diverge from cytosolic serine synthesis.
- Reduced growth does not automatically suppress all differentiated metabolic functions.

Treat each metabolic branch separately. Complete the branches actually coupled to the lesion, not the entire list by association.

### [MOD-RIBO] — Ribosome production and translation-capacity remodeling

**Trigger:** Altered ribosome assembly, ribosome supply, translation capacity, growth transcription or compensatory demand for protein synthesis.

**Direction depends on the limiting step.**

- **Cytosolic ribosome investment:** expressed `RPL` and `RPS` family members, including `RPLP0`, `RPLP1`, `RPLP2`, `RPSA`, `RPS3`, `RPS6`, `RPS8`, `RPL5`, `RPL11`, `RPL13A`, `RPL18`, `RPL23A`.
- **Nucleolar production and maturation:** `NCL`, `NPM1`, `FBL`, `NOP56`, `NOP58`, `DKC1`, `GAR1`, `TAF1D`, `RSL24D1`, `NOLC1`, `DDX21`, `BOP1`, `PES1`, `WDR12`, `UTP4`, `UTP14A`.
- **Translation-associated capacity:** `EEF1A1`, `EEF1B2`, `EEF1D`, `EEF1G`, `EEF2`, `EIF3` subunits and other expressed initiation or elongation factors with demonstrated co-regulation.

**Favor DOWN** with sustained loss of ribosome production, reduced MYC-linked growth programs or coordinated withdrawal from biosynthetic investment.

**Favor UP or relative enrichment** when translation is limited downstream of ribosome production, compensatory assembly remains active, or stable translation-associated transcripts become relatively enriched.

Respect large- versus small-subunit asymmetry, selective rRNA-processing lesions and differences between cytosolic and mitochondrial translation. Failed complex assembly or partner protein degradation does not establish corresponding partner RNA repression.

Keep `RPS27L` under its checkpoint-specific arbitration rather than treating it as an ordinary ribosomal family member.

### [MOD-ISR] — Integrated stress response and ATF4-dependent adaptation

**Trigger:** Sustained amino-acid insufficiency, impaired tRNA charging, appropriate mitochondrial stress signaling, ER stress through the relevant sensor branch, heme-related stress or another established eIF2-linked limitation.

**Canonical adaptive direction: UP**

- **Nutrient acquisition and amino-acid synthesis:** `ASNS`, `SLC7A5`, `SLC1A5`, `SLC3A2`, `SLC7A11`, `SLC38A2`, `PHGDH`, `PSAT1`, `PSPH`, `CTH`.
- **Aminoacyl-tRNA supply and compensation:** `AARS1`, `CARS1`, `GARS1`, `MARS1`, `SARS1` and other supported aminoacyl-tRNA synthetases.
- **Stress transcription and feedback:** `ATF3`, `DDIT3`, `PPP1R15A`, `TRIB3`, `CHAC1`, `CEBPB`, `CEBPG`, `DDIT4`, `SESN2`.
- **Conditional mitochondrial and one-carbon adaptation:** `SHMT2`, `MTHFD2`, `MTHFD1L` when the metabolic response remains feasible.

**Boundaries:**

- ATF4 activation commonly arises through preferential translation. `ATF4` RNA induction requires independent support.
- General translation inhibition is not synonymous with ISR activation. Loss of the machinery required for adaptive translation can impair the response.
- Aminoacyl-tRNA synthetases are not universal essential-gene markers. Include them when charging demand, nutrient signaling or coherent archive evidence supports transcriptional compensation.
- An isolated ISR does not establish ER folding expansion, cytosolic heat shock or apoptosis.
- `DDIT3` and `PPP1R15A` are stronger evidence of sustained stress signaling than a nonspecific loss of proliferation, but must still be interpreted in context.

### [MOD-CYTO-FOLD] — Cytosolic folding and heat-shock adaptation

**Trigger:** Accumulation of misfolded cytosolic proteins, impaired chaperone capacity, proteotoxic burden or a competent heat-shock response.

**Canonical adaptive direction: UP**

- **Inducible folding machinery:** `HSPA1A`, `HSPA1B`, `HSPA6`, `HSPH1`, `HSPB1`, `DNAJB1`, `DNAJB4`, `DNAJA1`, `DNAJA4`, `BAG3`.
- **Chaperone network and recovery:** `HSP90AA1`, `HSPA8`, `HSPA4`, `HSPA4L`, `STIP1`, `AHSA1`, `HSPBP1`, `DNAJC7` when coordinately recruited.
- **Protein disposal support:** `UBB`, `UBC`, `ZFAND2A`, `SQSTM1` and selective quality-control factors with appropriate evidence.

**Alternative states:** Reduced nascent-protein input, diminished growth demand or loss of transcriptional competence can suppress constitutive chaperone investment. Constitutive and inducible chaperones need not share a sign.

Distinguish cytosolic heat shock from ER luminal UPR, mitochondrial quality control and the ISR. Compartment-specific folding demand is more informative than the presence of generic stress.

### [MOD-ER-UPR] — ER folding, unfolded-protein response and secretory maintenance

**Trigger:** Unresolved ER client accumulation, impaired luminal folding, disrupted glycoprotein maturation, defective ER-associated disposal or another lesion activating competent ER stress sensors.

**Canonical adaptive direction: UP**

- **ER chaperones and folding:** `HSPA5`, `HSP90B1`, `CALR`, `CANX`, `HYOU1`, `DNAJB9`, `DNAJC3`, `DNAJC10`, `SDF2L1`, `MANF`, `PDIA3`, `PDIA4`, `PDIA6`, `P4HB`.
- **ER quality control and disposal:** `EDEM1`, `EDEM2`, `HERPUD1`, `SEL1L`, `SYVN1`, `DERL1`, `DERL2`, `OS9`, `ERLEC1`, `VCP`.
- **Secretory expansion and trafficking support:** `SEC61A1`, `SEC61B`, `SEC63`, `SSR1`, `SSR3`, `SRPRB`, `COPB1` and additional appropriately co-regulated secretory machinery.

**Alternative state: ER-maintenance contraction, DOWN**

Reduced client synthesis, impaired delivery into the ER, diminished secretory identity or broad loss of biosynthetic demand can lower ER chaperone, translocation and maintenance transcripts, including `CALR`, `HSP90B1`, `SDF2L1`, `HSPA5` and selected quality-control genes.

Determine whether the lesion **increases unresolved luminal load or decreases client entry**. These are not interchangeable mechanisms.

`XBP1` splicing does not establish increased total `XBP1` RNA. ATF6 cleavage and PERK signaling likewise do not automatically predict increased sensor transcripts. The PERK-associated ISR can remain engaged without full ER expansion.

### [MOD-STRESS-AUTO] — Broad stress, growth adaptation and recycling

**Trigger:** Sustained resource limitation, severe essential-machinery dysfunction, damaged material accumulation, altered nutrient signaling or demonstrable recruitment of cellular recycling programs.

**Common adaptive direction: UP, by supported branch**

- **Growth restraint and adaptive transcription:** `BTG1`, `BTG2`, `GADD45A`, `GADD45B`, `JUN`, `JUNB`, `CEBPB`, `IFRD1`, `CPEB4`, `SAT1`, `DDIT4`.
- **Autophagy and selective cargo handling:** `SQSTM1`, `MAP1LC3B`, `GABARAPL1`, `WIPI1`, `ATG4B`, `ATG9A`, `ATG13`, `SH3GLB1`, `TAX1BP1`, `OPTN`.
- **Lysosomal and endolysosomal remodeling:** `PSAP`, `LAMP1`, `LAMP2`, `CTSB`, `CTSD`, `CTSL`, `CTSA`, `GAA`, `GBA1`, `MCOLN1`, `ATP6V0B`, `ATP6V1H`, `RNASET2`, `NEU1`.
- **Conditional ubiquitin, turnover and trafficking adaptation:** `UBE2H`, `ZFAND2A`, `ZFAND3`, `TMEM59`, `VPS28`, `BLOC1S2`, `AAK1`, `RNF114`, `RNF181`.

**Boundaries:**

- Increased autophagic flux does not require increased autophagy-gene RNA. Blocked degradation can accumulate proteins without transcriptional induction.
- Lysosomal stress can induce compensatory biogenesis while selected hydrolases fall because their production or differentiated program is impaired.
- Immediate-early transcription, chronic adaptation, senescence and apoptosis are distinct states.
- Do not append interferon, inflammatory or apoptotic programs solely because the lesion is severe. Require an appropriate trigger and functional signaling route.

### [MOD-REDOX] — Oxidative defense and reducing-equivalent adaptation

**Trigger:** Specific electrophilic, redox, glutathione, lipid-peroxidation or metal-buffering demand with a competent adaptive response.

**Canonical adaptive direction: UP**

- **Glutathione and detoxification:** `GCLC`, `GCLM`, `GSR`, `SLC7A11`, `NQO1`, `HMOX1`, `TXNRD1`, `SRXN1`, `GSTA4`, `GSTP1`.
- **Reducing-equivalent supply:** `G6PD`, `PGD`, `PGLS`, `ME1`, `IDH1` and selected compartment-appropriate metabolic responders.
- **Conditional metal handling:** `MT1` family members, `MT2A`, `FTH1`, `FTL` when supported by the actual metal or redox imbalance.

**Alternative states:** Loss of differentiated detoxification, reduced anabolic demand or compartment-specific metabolic failure can suppress individual members.

Reactive oxygen species are a possible consequence of many lesions, not sufficient evidence for a transcriptional antioxidant program. Separate cytosolic, mitochondrial, iron-related and metal-specific regulation.

---

## 5. Cross-Domain Sign Arbitration

### 5.1 Precedence of evidence

Resolve competing signs **per transcript**, not by assigning the entire cell a single stress state.

Apply the following order, subject to the quality and compatibility of the evidence:

1. **Comparable direct empirical evidence:** reproducible same-target observations under matching functional conditions.
2. **Specific RNA consequence:** altered production, maturation, export, degradation or stability of an established substrate.
3. **Competent regulatory response:** an identified sensor, transcription factor or feedback loop with independent evidence of activation.
4. **Coherent demand or population effect:** altered growth, differentiation, organelle investment or phase composition.
5. **General cell-line or platform tendency:** a weak tiebreaker, never sufficient evidence alone.

A routed chapter's specific mechanistic exception takes precedence over a generic module tendency when its prerequisites are met.

Do not use a reversible gene as the sole evidence for the program invoked to determine its own sign. Establish the program from independent markers, causal knowledge or compatible archive observations.

**Absence of induction is not evidence of repression.** A disabled sensor removes one route to UP; a separate mechanism is required to justify DOWN.

When two credible opposing mechanisms remain comparably strong, omit the gene rather than assign a speculative sign.

### 5.2 Dual-control registry

| Readout | Favor UP | Favor DOWN or withhold |
|---|---|---|
| `PHGDH`, `PSAT1`, `PSPH` | Sustained amino-acid limitation or ATF4-driven recruitment of serine synthesis. | Reduced anabolic, nucleotide or proliferative demand. Generic mitochondrial dysfunction does not establish induction. |
| `MTHFD2`, `SHMT2` | Adaptive mitochondrial one-carbon metabolism supporting folate, amino-acid or redox demand. | Loss of proliferative one-carbon demand or mitochondrial biosynthetic contraction. Permit divergence from cytosolic serine synthesis. |
| `ATF4` | Sustained ISR with transcriptional reinforcement. | Growth-transcription loss or severe general transcriptional impairment. Withhold when only preferential translation is expected. |
| `DDIT4`, `EIF4EBP1` | Active stress-mediated transcriptional restraint of growth or translation. | Withdrawal of their supporting transcriptional programs. Reduced mTORC1 activity or altered 4E-BP phosphorylation alone establishes neither RNA sign. |
| `HSPA5`, `HSP90B1`, `CALR`, `DNAJC10`, `SDF2L1` | Accumulating ER clients and competent adaptive folding recruitment. | Reduced client entry, diminished secretory investment or coordinated ER-maintenance loss. |
| `XBP1` | Increased total transcript production supported by an active secretory response. | Reduced secretory identity or ER transcriptional investment. Splicing alone is insufficient for either sign. |
| `FDXR`, `TRIAP1`, `RPS27L` | Functional `[MOD-P53]` with supporting checkpoint outputs. | Remove automatic induction when p53 is impaired. Mitochondrial contraction can independently repress `FDXR` or `TRIAP1`; `RPS27L` requires separate evidence. |
| Cytosolic `RPL`, `RPS`, `EEF` families | Translation limitation downstream of production, compensatory maintenance or relative enrichment. | Ribosome-biogenesis failure, reduced growth transcription or coordinated translation-capacity contraction. Respect subunit-specific asymmetry. |
| `TAF1D`, `RSL24D1`, `DKC1` | Attempted nucleolar assembly recovery despite reduced mature ribosome output. | Withdrawal from ribosome production or direct loss of the supporting transcriptional program. |
| `CHEK1`, `BRCA1`, `RAD51AP1`, `ORC6`, `E2F1` | S-phase enrichment, E2F derepression or specific repair-associated induction. | RB/E2F restraint, proliferative withdrawal or loss of replication-associated transcription. Damage signaling alone does not determine RNA direction. |
| `NDC80`, `NUF2`, `CENPM`, `FOXM1`, `CDKN3` | G2/M enrichment or maintained late-cycle transcription. | Loss of mitotic entry, late-cycle transcriptional suppression or population withdrawal. |
| `DHCR24`, `HMGCS1`, `SCD`, `FASN` | Compensatory lipid or sterol synthesis in response to an appropriate deficit. | Reduced biomass demand, loss of lipogenic transcription or diminished differentiated metabolism. Resolve sterols and fatty acids separately. |
| `SLC7A11`, `PGLS`, `IDH2` | Compensatory cystine uptake or compartment-specific reducing-equivalent demand. | Contraction of transport, anabolic or mitochondrial programs. Do not treat the three as inseparable. |
| `NDUFAF8`, `MTIF2`, `MPC1` | Selective respiratory assembly, mitochondrial translation or substrate-import compensation. | Coordinated decline in the corresponding mitochondrial investment. Each represents a distinct function. |
| `HSPB1`, `HSPA4L`, `HSPH1` | Cytosolic proteotoxic burden and competent chaperone recruitment. | Reduced folding demand or transcriptional investment. Generic ER stress is insufficient. |
| `SQSTM1`, `RNASET2`, `NEU1` | Selective cargo handling or lysosomal transcriptional remodeling. | Diminished hydrolase production or loss of the corresponding maintenance program. Protein accumulation alone is not RNA induction. |
| `CBX5` | Retained nuclear investment with specific chromatin maintenance or remodeling. | Coordinated loss of replication-associated chromatin organization. DNA damage alone is insufficient. |
| `MT2A` | Explicit metal-buffering demand, altered zinc availability or coherent metal-responsive detoxification. | Loss of metal-responsive transcription or differentiated metabolic output. Neither generic oxidative stress nor arrest establishes its sign. |
| `GAMT`, `CYB5A`, `DCXR` | Branch-specific recruitment of specialized metabolism. | Loss of the corresponding differentiated metabolic function. Require substrate- and lineage-specific reasoning. |

This registry identifies recurring conflicts, not every reversible transcript. Extend the same logic to additional genes encountered in the archive.

### 5.3 Resolve transcriptional and compositional effects separately

Measured steady-state RNA reflects production, processing, decay and population composition.

- **Reduced absolute biosynthesis:** stable transcripts can become relatively enriched after a broad reduction in newly synthesized RNA.
- **RNA-processing failure:** precursor accumulation and mature transcript loss may coexist. Match the prediction to the measured RNA species.
- **RNA-degradation failure:** established substrates may accumulate without transcriptional induction.
- **Cell-cycle redistribution:** changes in the fraction of cells occupying a phase can dominate phase-specific RNA abundance.
- **Selection and adaptation:** surviving cells can express a different state from the immediate consequence of acute molecular failure.

Do not infer global repression simply because the targeted machinery supports transcription or translation. Do not infer genuine pathway induction from relative enrichment without supporting evidence.

---

## 6. Target-Specific Discipline and Cascade Assembly

### 6.1 Preserve the identity of the perturbation

The mechanistic chapters establish coverage, not a closed gene vocabulary. Supplement them when a specific biological relationship or archive observation explains a response better than a generic signature.

**Protein complexes:** Identify the affected subcomplex, obligatory interface, catalytic function and maturation stage. Destabilization of partner proteins does not imply repression of partner transcripts. Predict assembly recovery only when a transcriptional feedback route is credible.

**Paralogs and isoforms:** Confirm compatible localization, substrate specificity and expression. A functional substitute can buffer a lesion without changing its RNA abundance. Transcriptional compensation requires both feasibility and regulation.

**Metabolic branches:** Trace the immediate substrate, product, competing routes, salvage capacity and feedback. Product deprivation and substrate accumulation can recruit different programs. Expand into adjacent pathways only through a genuine shared bottleneck.

**RNA substrates:** Distinguish direct loss of synthesis or maturation from stabilization caused by impaired degradation. Different classes of substrates can move in opposite directions after the same perturbation.

**Regulatory factors:** Separate direct activated targets, direct repressed targets, indirect feedback and secondary population effects. Loss of an inhibitor can activate its downstream branch, but does not automatically reverse every signature associated with that pathway.

**Organelle lesions:** Determine whether the defect increases unresolved material, reduces delivery, impairs disposal or decreases demand. The same organelle can exhibit selective adaptive induction alongside declining bulk investment.

### 6.2 Assemble broad cascades explicitly

For a high-leverage lesion, assess each possible propagation route even when the corresponding domain chapter is absent from context.

| Propagation question | Relevant shared modules |
|---|---|
| Does the lesion activate competent nucleolar, replication or damage surveillance? | `[MOD-P53]` |
| Does the population lose S-phase entry or replication-associated transcription? | `[MOD-E2F-REP]` |
| Does late-cycle transcription contract, persist or accumulate? | `[MOD-G2M]` |
| Does biomass demand fall, or do specific metabolic deficits recruit compensation? | `[MOD-ANAB]` |
| Is ribosome production withdrawn, maintained or compensatorily recruited? | `[MOD-RIBO]` |
| Is there a sustained eIF2-linked adaptive response? | `[MOD-ISR]` |
| Does cytosolic folding burden increase? | `[MOD-CYTO-FOLD]` |
| Do unresolved ER clients accumulate, or does client entry decline? | `[MOD-ER-UPR]` |
| Is resource recovery, lysosomal remodeling or adaptive growth restraint recruited? | `[MOD-STRESS-AUTO]` |
| Is a specific redox or detoxification response engaged? | `[MOD-REDOX]` |

For every supported branch:

1. Establish the causal trigger and functional competence.
2. Determine its direction independently.
3. Recover high-confidence anchors.
4. Expand through expressed pathway members, regulons and coherent archive-supported tails.
5. Arbitrate overlaps against stronger direct mechanisms.
6. Reassess whether the remaining omissions represent genuine uncertainty or premature truncation.

A severe lesion need not engage every module. A response can be broad because one primary mechanism affects thousands of substrates, because several secondary modules propagate together, or both.

### 6.3 Distinguish common cascade architectures

**Ribosome-biogenesis failure:** Establish the affected assembly stage and surveillance connection. Resolve `[MOD-RIBO]` separately from `[MOD-P53]`. In a checkpoint-competent, cycling population, p21-mediated withdrawal can recruit extensive `[MOD-E2F-REP]`, `[MOD-G2M]` and `[MOD-ANAB]` contraction. In another state, replication or mitotic transcripts may be retained or enriched instead. Do not transfer their signs solely from the magnitude of ribosome failure.

**Translation limitation:** Distinguish amino-acid or charging stress from loss of general translation capacity. Assess `[MOD-ISR]`, relative enrichment of translation machinery, altered folding demand and secondary growth effects separately. Translation failure does not guarantee either ATF4 induction or ribosomal repression.

**Proteostasis failure:** Distinguish the accumulating protein compartment and disposal route. Cytosolic chaperones, ER quality control, recycling and stress adaptation can expand together or independently. Reduced production of new clients can eventually produce maintenance contraction despite persistent dysfunction.

**Transcription or RNA-processing failure:** Prioritize direct RNA consequences, including substrate-specific losses and stabilization. Evaluate compensatory machinery and relative enrichment before adding growth-dependent modules. A large predominantly DOWN response or a large predominantly UP response can both be valid.

**Replication or mitotic failure:** Identify the blocked transition and expected phase redistribution. Separate damage surveillance from the RNA abundance of replication and spindle genes. A division defect alone establishes neither `[MOD-E2F-REP]` nor `[MOD-G2M]` repression.

**ER and trafficking failure:** Establish whether cargo is synthesized, delivered, retained, misfolded, redirected or degraded. Resolve luminal UPR, membrane investment, cytosolic stress and secretory contraction as distinct branches. High basal secretion increases leverage but does not decide polarity.

### 6.4 Reject generic padding

Never append `AARS1`, `CARS1`, `ASNS` or `ATF3` merely because a perturbation is essential, stressful or associated with translation.

Likewise:

- Do not append checkpoint genes solely because the cell has intact p53.
- Do not append replication and spindle repression solely because growth is impaired.
- Do not append autophagy genes solely because damaged material accumulates.
- Do not append interferon or inflammatory genes solely because RNA metabolism is disrupted.
- Do not append apoptosis genes solely because a target is essential.
- Do not append a complete paralog family solely because one member is affected.
- Do not append highly recurrent platform genes without a plausible connection to the current response.

A frequently observed gene with a coherent causal route and compatible archive support can be an excellent prediction. Frequency alone is not that route.

---

## 7. Final Prediction Audit

Before returning the directional gene lists, perform the following checks.

### Mechanism

- What is the first limiting molecular step?
- What accumulates, disappears or becomes unavailable?
- Which response pathways are competent in this cell?
- Which consequences are direct, adaptive and secondary?
- Would the prediction materially change if the target were replaced by an unrelated perturbation in the same domain?

If the last answer is no, restore target-specific reasoning.

### Evidence and transfer

- Have the most informative Tier-0 records been used?
- Were similar targets selected by interrupted function rather than broad annotation?
- Have contrastive controls resolved competing mechanisms?
- Which archive effects are conserved, and which depend on checkpoint status, lineage, phase distribution or basal load?
- Have platform recurrence and biological specificity been distinguished?

### Breadth and recall

- Does the working scale match target activity, residual capacity, propagation and assay envelope?
- Is an apparently focal response genuinely buffered, or merely underexplored?
- For a broad lesion, are any strongly supported regulons represented by only a few sentinels?
- Have extended co-regulated members been recovered beyond the canonical module anchors?
- Is the prediction stopping because evidence has run out, or because an arbitrary count has been reached?

**Reopen a broad prediction that stops at a few hundred genes despite compatible evidence for a 500–1,500+ gene cascade.** Conversely, remove unsupported systemic branches from a focal prediction even if this leaves very few genes.

### Direction and output integrity

- Has every reversible gene been adjudicated against its competing regulatory mechanisms?
- Are UP and DOWN determined independently rather than balanced artificially?
- Are phase occupancy, transcriptional regulation and relative RNA enrichment distinguished?
- Does every included gene have a defensible directional connection?
- Are high-confidence target-specific responders ranked first?
- Are all gene symbols valid, consistently named and deduplicated?
- Are `upregulated` and `downregulated` mutually exclusive?
- Is the knocked-down target absent from both lists?

When evidence supports no downstream changes, empty lists are valid. When evidence supports thousands, recover the supported thousands.

**Be expansive within demonstrated mechanisms, conservative across unsupported ones, and precise wherever direction can reverse.**
