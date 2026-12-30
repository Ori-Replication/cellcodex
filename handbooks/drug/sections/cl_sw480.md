# SW480 — Training Cell-Line Reference

## 1. Pharmacological identity

**Colorectal adenocarcinoma · APC-deficient · KRAS G12V · TP53-dysfunctional · SMAD4-deficient**

SW480 combines constitutive oncogenic signaling with a transcriptionally responsive intestinal tumor-cell identity. Its characteristic response is often **selective loss of growth-supported and Wnt-associated outputs despite persistence of the upstream oncogenic state**. Changes in epithelial investment, progenitor-associated transcription, adhesion and stress adaptation can therefore be substantial even when neither ERK nor β-catenin signaling is comprehensively extinguished.

| Cellular determinant | Pharmacological consequence | Directional implication |
|---|---|---|
| **APC deficiency** | Stabilized β-catenin reduces dependence on extracellular Wnt initiation. Individual transcriptional outputs remain sensitive to cofactors, chromatin, metabolism and cell-cycle state. | Prioritize selective Wnt-output remodeling over indiscriminate repression of the entire pathway. |
| **KRAS G12V** | Constitutive RAS signaling can buffer receptor withdrawal and preserve downstream mitogenic activity. | Distinguish partial loss of trophic inputs from effective MEK/ERK blockade. Receptor inhibition need not produce complete `[DMOD-ERK]` or `[DMOD-E2F]` repression. |
| **Dysfunctional TP53** | Conventional damage-induced p53 transcription is unreliable, while replication checkpoints and p53-independent stress responses remain available. | Favor context-supported ↑ GADD45B over automatic recruitment of the coordinated `[DMOD-TP53]` panel. |
| **SMAD4 deficiency** | Canonical TGF-β/BMP transcriptional coupling is impaired. | Downweight broad SMAD-dependent matrix and differentiation predictions unless supported independently. |
| **BCL2L1-supported survival** | Antiapoptotic buffering can permit continued adaptation during growth inhibition or cellular injury. | Do not translate cytostatic or stress signaling automatically into extensive apoptotic transcription. Direct disruption of this survival dependency changes that assessment. |

**Central distinction:** oncogenic pathway persistence does not imply transcriptional invariance. SW480 can relinquish selected intestinal, proliferative and membrane-associated functions while retaining considerable survival signaling and residual cycling.

---

## 2. Tahoe-100M training calibration

### 2.1 Empirical response breadth

All statistics in this section derive exclusively from the **218 SW480 training-drug perturbations**.

| DEG statistic | SW480 |
|---|---:|
| Training perturbations | 218 |
| 25th percentile | 496 |
| Median | **671** |
| 75th percentile | 861 |
| 90th percentile | 1,120 |

The central half of observed SW480 responses spans **496–861 DEGs**. The median is modestly below the platform-wide reference, but an ordinary active perturbation still commonly affects several hundred transcripts.

- **Below 496 DEGs:** compatible with limited engagement, buffered upstream signaling or a selective perturbation. Do not discard reproducible SW480 backdrop genes merely because the nominal mechanism is narrow.
- **496–861 DEGs:** empirical central range. Recover the drug-specific response together with supported intestinal-state, metabolic, mechanical and stress remodeling.
- **861–1,120 DEGs:** substantial response breadth. Examine whether several cellular programs are affected simultaneously, including changes in phase occupancy and biosynthetic demand.
- **Above 1,120 DEGs:** upper-decile territory. Strong transcriptional, proteostatic, mitotic, genotoxic or multi-pathway disruption may justify substantially greater coverage. The observed P90 is not a ceiling.

These quantiles calibrate response breadth rather than prescribe gene allocations. Replace legacy narrow response-count heuristics with the measured SW480 distribution.

### 2.2 Cell-line-enriched recurrence

The training profile identifies **126 cell-line-specific recurrent responders** meeting the supplied enrichment criterion: directional recurrence in at least 20% of SW480 training perturbations with corresponding global recurrence below 10%.

These responders complement `[DMOD-TAHOE]`. They are particularly useful because multiple prominent SW480 directions would be difficult to recover from generic pharmacological reasoning alone.

The following tables reproduce the supplied ranked subsets of the enriched responders, not the complete 126-gene inventory. Percentages are observed directional recurrence frequencies across SW480 training drugs, not effect sizes, conditional drug-response probabilities or evidence of direct target engagement.

#### Recurrently increased transcripts

| Recurrence | SW480-enriched ↑ transcripts |
|---|---|
| 35% | ZWINT |
| 34% | PLOD2 |
| 33% | SOX2, MT1G |
| 31% | VGF |
| 30% | MSX1, FCHSD1 |
| 28% | NR3C1 |
| 26% | H1-5, RGCC, TUBB2B, NUDT16 |
| 25% | SLC26A6, HSD17B10 |
| 24% | SYP, HMGN5 |
| 23% | ZNF821 |
| 22% | ZBTB43, ZCCHC3, WFDC3, WFDC2, TWNK, ZNF160 |
| 21% | SERTAD1 |
| 20% | COPRS, AP1G2 |

**Interpretation of the upward backdrop**

- **ZWINT, H1-5, RGCC and TUBB2B:** retain as candidates when phase redistribution, residual replication, spindle perturbation or cytoskeletal adaptation is plausible. Their recurrence argues against reflexively assigning every cell-cycle or tubulin-associated transcript downward under growth inhibition.
- **SOX2, MSX1, VGF and SYP:** capture recurrent developmental and cell-state plasticity that can coexist with reduced intestinal differentiation. Their induction alone does not establish acquisition of a new mature lineage.
- **PLOD2:** a notable exception to blanket matrix repression. Selective extracellular or stress-associated remodeling can persist despite declining epithelial investment and impaired canonical SMAD signaling.
- **MT1G:** a useful SW480-enriched candidate under compatible metal, oxidative or electrophilic stress. Strengthen its rank with appropriate `[DMOD-NRF2]` evidence rather than inferring a complete antioxidant response from recurrence alone.
- **NR3C1:** recurrent receptor-transcript induction need not indicate glucocorticoid agonism. Distinguish increased receptor abundance from ligand-dependent receptor transcriptional activity.
- **FCHSD1, AP1G2, SLC26A6, HSD17B10 and TWNK:** consider selectively during membrane trafficking, transport and organelle-maintenance adaptation. Their increase need not imply restoration of the corresponding differentiated physiological functions.

#### Recurrently decreased transcripts

| Recurrence | SW480-enriched ↓ transcripts |
|---|---|
| 67% | C17ORF99 |
| 55% | ADGRG5 |
| 52% | APCDD1 |
| 50% | PIWIL4 |
| 49% | ZFPM2 |
| 47% | ANO4, ST18 |
| 45% | DKK2, C16ORF95 |
| 44% | JAG2, ANO1 |
| 43% | IL19, SLC30A10 |
| 40% | HS3ST5, GJB1 |
| 39% | FGF3 |
| 38% | FOXQ1, MYB |
| 37% | IKBKE |
| 35% | ADGRE2 |
| 34% | SP5 |
| 33% | LGR5, SDC3, SERPINI1 |
| 32% | ENTREP2, GNB1L, SIRT5, PMP22 |
| 31% | ARSG, EFCAB6, GNAL, ASPSCR1, SHISA9, CCR3, PWWP3B |

**Interpretation of the downward backdrop**

- **C17ORF99, ADGRG5, PIWIL4, ZFPM2, ANO4, ST18 and C16ORF95** are important empirical recovery candidates even when the compound has no obvious direct relationship to their annotated functions. Do not suppress their ranking solely because they lack a familiar textbook pharmacological explanation.
- **APCDD1, DKK2, SP5, FOXQ1 and LGR5** connect the empirical backdrop to selective Wnt-associated and intestinal progenitor remodeling. Their different recurrence frequencies support graded rather than all-or-none recruitment.
- **JAG2, MYB and FGF3** extend the candidate set into developmental and trophic-state withdrawal. Their decreases do not individually establish complete inhibition of Notch, MYB or FGF signaling.
- **ANO1, SLC30A10, HS3ST5, GJB1, SDC3 and PMP22** support selective loss of membrane, transport, cell-contact and extracellular-interface functions.
- **IL19, IKBKE, ADGRE2 and CCR3** provide recurrent signaling-associated decreases. Do not infer comprehensive inflammatory or interferon suppression from these markers alone.

The supplied enriched subsets contain particularly frequent downward responders. This supports deliberate recovery of the SW480 repressive backdrop, but does not establish a fixed up/down ratio for individual compounds.

---

## 3. SW480 lineage-identity suppression `[DMOD-LINEAGE]`

The vulnerable SW480 identity comprises intestinal tumor-state transcription, Wnt-associated differentiation, epithelial membrane specialization, adhesion and developmental signaling. Its withdrawal is not equivalent to suppression of a fully mature normal-colon program.

### 3.1 Empirical lineage-suppressed markers

| Transcript | Training recurrence | SW480 interpretation |
|---|---:|---|
| APCDD1 | **52% ↓** | Principal recurrent Wnt-associated identity anchor; sensitive to selective transcriptional withdrawal. |
| PCDH9 | **45% ↓** | Cell-contact and adhesion-associated identity loss. |
| ANO1 | **44% ↓** | Epithelial channel and membrane-specialization withdrawal. |
| HS3ST5 | **40% ↓** | Reduced investment in extracellular glycan modification and signaling interfaces. |
| FOXQ1 | **38% ↓** | Remodeling of colorectal tumor identity and differentiation-associated transcription. |
| GRIK2 | **31% ↓** | Recurrent line-specific receptor-associated identity marker. |
| SHISA9 | **31% ↓** | Selective loss of a retained membrane/receptor-associated program. |
| DACH1 | **25% ↓** | Developmental transcriptional-state remodeling. |
| SNTB1 | **23% ↓** | Membrane-associated structural and signaling specialization. |
| KCNH8 | **20% ↓** | Reduced specialized ion-channel expression. |

These ten empirical markers include both recognizable colorectal regulatory outputs and less conventional line-specific responders. Their value is the measured vulnerability of the expressed SW480 state, not an assertion that every marker is a canonical intestinal differentiation gene.

### 3.2 Functional extension and competing states

When epithelial investment contracts, extend the empirical anchors selectively toward **↓ ESRP1, PKP3, TFF3, B3GNT3, ITGB4**. Remodeling may additionally favor **↑ VIM, DSTN**, particularly when junctional organization and actin dynamics change.

Resolve `[DMOD-ACTIN]` and `[DMOD-CORTEX]` separately:

- Reduced epithelial attachment, specialized transport or migration supports loss of selected adhesion and membrane-associated transcripts.
- Surviving cells can maintain or reinforce cortical structures despite reduced differentiated epithelial output.
- ↑ VIM or DSTN alone does not establish a complete epithelial-to-mesenchymal transition.
- SMAD4 deficiency weakens the rationale for wholesale canonical TGF-β-dependent matrix repression. Recurrent ↑ PLOD2 further supports allowing individual matrix-associated exceptions.

A differentiation-promoting or directly transcriptionally activating compound can preserve or reverse individual lineage directions. Strong compound-specific evidence takes precedence over the empirical withdrawal prior.

---

## 4. Selective Wnt and colorectal progenitor remodeling

### 4.1 APC loss does not lock every Wnt target in place

Constitutive β-catenin stabilization makes simple extracellular ligand withdrawal an unreliable explanation for comprehensive Wnt repression. Nevertheless, transcriptional cooperation with TCF/LEF factors, chromatin regulators, metabolic state and cell-cycle machinery remains perturbable.

Accordingly, predict the **specific branch of Wnt-associated transcription affected**, rather than treating pathway activity as binary.

| Effective cellular state | Preferred SW480 directions | Interpretation |
|---|---|---|
| Partial trophic withdrawal | ↓ EGR1, FOS, JUNB, IER3 | Reduced immediate growth-factor-supported transcription can occur without complete KRAS–ERK shutdown. |
| Selective Wnt-output attenuation | ↓ SP5, APCDD1, EPHB2, CCND1, S100A4; sometimes ↓ NOTUM | Loss of selected β-catenin-associated and growth-supported outputs without obligatory loss of the entire progenitor program. |
| Mitotic disruption with Wnt-state remodeling | ↓ SP5, APCDD1, AXIN2, SMOC2, PROX1; potentially ↓ CDK8 | Wnt-associated transcription can decline during abnormal division even when mitotic transcripts remain abundant. |
| Deeper progenitor or metabolic contraction | ↓ MYC, LGR5, LGR6, FOXQ1, GPX2, PYCR1; potentially ↓ IFITM3 | Broader loss of self-renewal-associated, metabolic and tumor-state investment. |

**NOTUM requires independent resolution.** It may decrease with selected Wnt outputs, remain preserved or increase under a divergent feedback response. Do not force it to follow AXIN2 or SP5.

Likewise, reduced transcripts encoding extracellular Wnt modulators such as **APCDD1 and DKK2** do not by themselves establish increased functional Wnt signaling. Their own transcription can fall when the program inducing them contracts.

### 4.2 Integrating mechanism with empirical recurrence

The empirical hierarchy refines the mechanistic thresholds:

- **APCDD1 (52% ↓)** is the strongest measured Wnt-associated suppression anchor. Consider it early when specialized intestinal transcription or growth-supported identity declines.
- **DKK2 (45% ↓)** is an important additional recovery candidate that would be missed by focusing exclusively on conventional intracellular Wnt readouts.
- **SP5 (34% ↓)** is especially useful when mitotic perturbation or selective transcriptional attenuation reinforces its recurrent direction.
- **FOXQ1 (38% ↓) and LGR5 (33% ↓)** have substantial empirical support even outside a fully developed progenitor-collapse model. Retain them as individual backdrop candidates under moderate perturbation, but reserve coordinated extension across MYC, LGR6, GPX2 and PYCR1 for stronger evidence of deeper contraction.
- **SOX2 (33% ↑) and MSX1 (30% ↑)** can diverge from falling intestinal progenitor-associated transcripts. Such combinations are compatible with selective developmental reprogramming rather than uniform loss of every stemness-associated function.

Do not infer ↓ APC or ↓ CTNNB1 mRNA simply because downstream Wnt transcription has weakened.

---

## 5. KRAS-supported growth signaling and pharmacological resistance

### 5.1 Receptor inhibition versus downstream blockade

KRAS G12V reduces the reliability of predictions based on withdrawal of a single upstream receptor input. A receptor-directed compound can produce meaningful effects through adhesion, nutrient supply, parallel survival pathways or membrane trafficking while leaving substantial ERK transcription intact.

**Partial upstream withdrawal:** prioritize the SW480-sensitive immediate-early subset and selective epithelial or metabolic remodeling. Decreases in EGR1, FOS, JUNB or IER3 do not alone justify comprehensive ERK-feedback loss.

**Effective direct MEK/ERK inhibition:** recruit `[DMOD-ERK]` more strongly when coordinated feedback attenuation is pharmacologically credible. Extend into `[DMOD-E2F]`, `[DMOD-LIPID]` and `[DMOD-LINEAGE]` according to sustained growth dependence rather than KRAS genotype alone.

**PI3K–AKT–mTOR attenuation:** `[DMOD-AKT]` can contribute to reduced nutrient utilization, translation and lipid investment despite continued RAS-driven transcription. Anabolic contraction need not coincide with immediate loss of proliferating cells.

**Combined or broad pathway inhibition:** if compensatory signaling is genuinely removed, expand beyond selective immediate-early and Wnt changes into replication, biosynthesis and specialized epithelial functions. Do not infer this broader state from nominal multikinase pharmacology without evidence of effective engagement.

### 5.2 Immediate-early direction is mechanism dependent

The default partial trophic-withdrawal tendency toward ↓ EGR1, FOS, JUNB and IER3 can reverse during stress-induced transcription or impaired translation-dependent RNA decay. Under effective elongation blockade, prioritize `[DMOD-IEG]` over an unsupported inference of mitogenic rebound.

Similarly, rising stress-associated immediate-early transcripts do not rule out simultaneous loss of selected ERK-feedback or Wnt-associated outputs.

---

## 6. Damage, mitotic stress and survival-state selection

### 6.1 TP53-defective damage response

In SW480, substantial DNA damage or metabolic restraint should preferentially raise consideration of **↑ GADD45B** and compatible p53-independent stress adaptation. A coordinated wild-type `[DMOD-TP53]` signature is a weak default even for strong genotoxic compounds.

Individual checkpoint or damage-responsive transcripts can still change through alternative regulatory routes. Require compound-specific or empirical support before assigning a broad canonical p53 response. Protein stabilization of dysfunctional p53 is not evidence of restored transcriptional competence.

BCL2L1-supported survival can permit stressed cells to retain RNA processing, proteostasis, mitochondrial maintenance and selected proliferative functions. Distinguish damage exposure from irreversible apoptotic commitment.

### 6.2 Replication stress versus durable withdrawal

Resolve whether the dominant population has failed to enter S phase, accumulated after entry, or undergone prolonged proliferative depletion.

- **Fork stress after S-phase entry:** favor `[DMOD-FORK]` over automatic genome-wide replication repression. Continued replication and repair demand can preserve machinery otherwise lost during cytostasis.
- **Sustained loss of S-phase entry:** recruit `[DMOD-E2F]` when convergent evidence supports genuine proliferative withdrawal. A decrease in MYC or CCND1 alone is insufficient.
- **Mitotic enrichment:** retained or increased kinetochore-associated transcription is plausible. **ZWINT (35% ↑)** is an unusually informative SW480-specific empirical counterweight to reflexive mitotic repression.
- **Late-cycle depletion:** recruit the downward `[DMOD-G2M]` branch when the cycling population has actually contracted. This state can override recurrent ↑ ZWINT.
- **Failed division or abnormal mitotic exit:** dysfunctional TP53 weakens the assumption of immediate durable p21-mediated arrest. Residual replication, chromatin maintenance and cortical repair can coexist with loss of intestinal and Wnt-associated transcription.

Mitotic perturbation therefore supports a particularly important SW480 combination: **↓ SP5, APCDD1, AXIN2, SMOC2 and PROX1 alongside preserved or selectively increased mitotic machinery**. This is not a directional contradiction.

### 6.3 Tubulin-specific exceptions

Resolve `[DMOD-TUBULIN]` independently from both `[DMOD-G2M]` and epithelial remodeling. **TUBB2B (26% ↑)** is an enriched SW480 backdrop candidate, but direct soluble-tubulin-dependent RNA autoregulation can supersede that tendency. Do not extend the sign of one tubulin isoform automatically to all expressed isoforms.

---

## 7. Metabolic, trafficking and stress adaptation

### 7.1 Growth-supported metabolism versus compensatory investment

SW480 can reduce biosynthetic demand while maintaining compensatory machinery required by constitutive oncogenic signaling. Assess `[DMOD-RIBOSOME]`, `[DMOD-RNA]` and `[DMOD-LIPID]` according to whether the cell is abandoning a workload or attempting to restore impaired capacity.

Deeper metabolic contraction strengthens the rationale for ↓ PYCR1 and GPX2 alongside broader progenitor-state withdrawal. Conversely, ongoing growth signaling can preserve selected ribosome-assembly, RNA-handling and organelle-maintenance functions even when immediate-early growth outputs decline.

Distinguish falling fatty-acid investment from rising sterol-deficiency feedback. A decrease in accessible intracellular cholesterol can recruit the compensatory branch of `[DMOD-LIPID]` despite general growth repression.

### 7.2 Organelle and membrane remodeling

Use recurrent **↑ FCHSD1, AP1G2, HSD17B10 and TWNK** as additional candidates during compatible trafficking or mitochondrial-maintenance responses. Consider them alongside the appropriate `[DMOD-TRAFFIC]` and `[DMOD-MITO]` branches rather than as evidence that every organelle program is induced.

Selective loss of ANO1, ANO4, GJB1 or SLC30A10 can coexist with ↑ SLC26A6. Membrane specialization and compensatory transport need not move uniformly. Similarly, mitochondrial maintenance transcripts can increase despite reduced oxidative workload or altered mitochondrial-encoded RNA abundance.

### 7.3 Stereochemical exception: (S)-crizotinib

**Distinguish (S)-crizotinib from kinase-directed (R)-crizotinib.** Do not automatically transfer the conventional kinase-inhibitor signature across enantiomers.

For (S)-crizotinib in SW480, prioritize:

1. Selective growth-associated transcriptional repression rather than assumed comprehensive KRAS–ERK shutdown.
2. Sterol-homeostatic compensation through the appropriate `[DMOD-LIPID]` branch.
3. Membrane and trafficking adaptation through `[DMOD-TRAFFIC]`.
4. Supported SW480-specific epithelial and Wnt-associated withdrawal.

Avoid simultaneously imposing a complete ERK-feedback collapse and a canonical p53-dependent DNA-damage signature without independent evidence. The compound's stereochemistry and SW480 checkpoint context materially alter the expected response.

---

## 8. SW480 directional conflict resolution

| Apparent conflict | Preferred interpretation |
|---|---|
| APC deficiency versus ↓ APCDD1, SP5 or AXIN2 | Stabilized β-catenin does not guarantee preservation of every transcriptional output. Favor selective cofactor- and state-dependent attenuation. |
| ↓ APCDD1 and DKK2 versus their inhibitory Wnt functions | Loss of feedback-modulator transcripts does not directly establish increased pathway activity. |
| KRAS G12V versus ↓ immediate-early transcripts | Partial trophic withdrawal can coexist with residual RAS–ERK signaling. Require coordinated evidence for complete downstream attenuation. |
| ↓ LGR5 and FOXQ1 versus ↑ SOX2 and MSX1 | Intestinal identity withdrawal can coexist with alternative developmental or plasticity-associated transcription. |
| ↓ CCND1 or MYC versus ↑ ZWINT | Reduced growth transcription does not establish immediate loss of cells already in S/G2/M. |
| ↓ epithelial adhesion versus ↑ VIM, DSTN or PLOD2 | Selective structural remodeling can accompany reduced epithelial investment without complete EMT or a uniform matrix program. |
| TP53 dysfunction versus substantial genotoxic stress | Preserve p53-independent checkpoint, fork and stress responses; downweight coordinated wild-type p53 transcription. |
| Recurrent ↑ TUBB2B versus microtubule depolymerization | Resolve direct tubulin autoregulation and isoform-specific behavior before applying recurrence. |
| ↓ anabolic investment versus sterol-pathway induction | Reduced growth demand and compensatory cholesterol synthesis can operate simultaneously. |
| Recurrent ↑ MT1G versus weak oxidative pharmacology | Retain as an empirical candidate without expanding automatically into a complete NRF2 signature. |
| Recurrent ↓ IL19 or IKBKE versus interferon induction | Resolve inflammatory and interferon branches independently; these decreases do not establish global immune-signaling repression. |

---

## 9. Prediction and ranking guidance

### Highest-priority discriminators

Establish the mechanism-specific signature at the relevant exposure. In SW480, particularly informative distinctions are effective downstream ERK blockade versus receptor buffering, selective versus deep Wnt-output withdrawal, replication stress versus pre-S-phase arrest, and mitotic enrichment versus cycling-cell depletion.

Promote recurrent genes into the highest ranks when their measured direction reinforces the specific pharmacology. Examples include ↓ APCDD1 and SP5 during credible Wnt-state attenuation, ↑ ZWINT during compatible mitotic accumulation, and ↑ MT1G during appropriate metal or oxidative stress.

### Recurrent backdrop recovery

After establishing the discriminating mechanism, explicitly revisit the enriched SW480 responders. Give particular attention to the high-frequency decreases **C17ORF99, ADGRG5, APCDD1, PIWIL4, ZFPM2, ANO4, ST18, DKK2 and C16ORF95**, including those not represented in familiar pathway annotations.

Recover the complementary upward backdrop, especially **ZWINT, PLOD2, SOX2, MT1G, VGF, MSX1 and FCHSD1**, while checking for direct pharmacological opposition. Incorporate the measured lineage-suppressed markers independently of whether the compound is classified as a Wnt inhibitor.

### Final SW480 audit

- Has the prediction allowed KRAS-supported residual signaling without overlooking partial trophic withdrawal?
- Have selective Wnt decreases been distinguished from comprehensive progenitor collapse?
- Have APCDD1, DKK2, SP5, FOXQ1 and LGR5 been evaluated individually rather than assigned as an indivisible set?
- Have PCDH9, ANO1, HS3ST5 and the less conventional lineage markers been considered?
- Have the high-frequency, poorly annotated SW480 responders been recovered where directionally defensible?
- Have TP53 dysfunction, SMAD4 deficiency and antiapoptotic buffering been reflected in the selected downstream programs?
- Has phase occupancy been resolved before assigning ZWINT, replication and mitotic directions?
- Have recurrent upward exceptions been preserved where epithelial, metabolic or proliferative transcripts otherwise decline?
- Is the response breadth consistent with the **671-DEG median, 496–861 interquartile range and 1,120-DEG P90**, or is a narrower or broader response pharmacologically justified?

**SW480 prediction principle:** preserve the distinction between persistent oncogenic signaling and vulnerable transcriptional identity. Combine the drug's effective pharmacology with selective intestinal-state withdrawal, empirically enriched directional responders and the actual checkpoint or adaptive state of the surviving cells.
