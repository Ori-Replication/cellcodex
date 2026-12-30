# BT-474 — HER2-amplified, hormone-responsive luminal breast carcinoma

## 1. Pharmacological identity

**BT-474 combines amplified HER2 signaling, ER+/PR+ luminal differentiation, altered PI3K signaling, and dysfunctional TP53 E285K.** Its transcriptional response depends on which of these systems a compound actually disengages, which remain capable of compensation, and whether the cell continues investing in differentiated epithelial products.

Three partially separable dependencies determine most of the response:

| Dependency | Supported cellular functions | Consequence of effective withdrawal |
|---|---|---|
| HER2–RAS–MAPK | Mitogenic transcription, growth-factor feedback, epithelial signaling | Reduced ERK output with potential HER-family and endocrine compensation |
| PI3K–AKT–mTOR | Survival, nutrient acquisition, lipid synthesis, translation, secretory throughput | Selective FOXO feedback and potentially extensive anabolic, replication, and trafficking repression |
| Estrogen/progesterone receptor and luminal transcription | Hormone-responsive growth, differentiated epithelial identity, specialized secretory products | Selective endocrine-target loss or broader luminal attenuation, depending on residual growth-factor support |

These dependencies are interconnected but not interchangeable. HER2 inhibition need not eliminate PI3K activity; MEK inhibition can increase hormone-associated transcription; PI3Kα inhibition need not produce a generalized estrogen response. Conversely, direct steroid-receptor stimulation can increase selected growth outputs while suppressing receptor transcripts and established luminal markers.

**The central BT-474 distinction is between loss of proliferative signaling, loss of anabolic support, and loss of differentiated identity.** Predict each separately before combining them.

---

## 2. Empirical Tahoe-100M training calibration

### 2.1 Response breadth

The following calibration is specific to **218 BT-474 training perturbations**.

| Statistic | DEGs |
|---|---:|
| 25th percentile | 537 |
| Median | **676** |
| 75th percentile | 893 |
| 90th percentile | 1,093 |

The central half of observed responses spans **537–893 DEGs**. BT-474 therefore commonly undergoes substantial transcriptional remodeling even when its most recognizable pharmacological signature is relatively compact.

- **Buffered or weakly engaged perturbations:** A response below the central range is plausible, especially when HER2, PI3K, and endocrine signaling preserve overlapping functions. Retain supported epithelial and secretory backdrop changes.
- **Ordinary active perturbations:** Use the line-specific interquartile range as a breadth reference. Examine differentiated products, anabolic investment, trafficking, and recurrent responders in addition to proximal target effects.
- **Effective dependency disruption:** Deep HER2/PI3K suppression, strong steroid stimulation, sustained genotoxic stress, or disruption of essential biosynthetic machinery can recruit substantially broader programs. The upper decile begins around 1,093 DEGs; this is not an upper bound.

Response breadth should follow effective engagement and the number of affected functions, not a fixed gene allocation. A predominantly downward response is particularly plausible when growth-supported synthesis and differentiated secretory investment contract together.

### 2.2 Cell-line-specific directional recurrence

The training profile identifies **165 cell-line-specific recurrent responders** using the enrichment criterion of at least 20% recurrence in BT-474 and less than 10% global recurrence. The supplied leading directional responders are recorded below.

Percentages denote observed directional recurrence across the BT-474 training drugs, not conditional probabilities for a new compound. These enriched responders complement `[DMOD-TAHOE]`; they do not replace compound-specific evidence.

#### Recurrently increased transcripts

| Recurrence | BT-474-enriched ↑ responders |
|---|---|
| 36–32% | MUC19 (36%), CTNND2 (33%), PDCD4 (33%), FBXL7 (33%), SOX6 (32%), SERPINB7 (32%), PLAU (32%) |
| 31–29% | MREG (31%), MYRIP (30%), UBE2QL1 (29%), ATP2C2 (29%), STXBP5L (29%) |
| 28–24% | ABCA5 (28%), SNPH (26%), EPS8L1 (24%), PDLIM3 (24%), RAB24 (24%) |
| 23–22% | IPO4 (23%), BDKRB2 (23%), PSTPIP2 (23%), BMP6 (23%), NXPH1 (22%), SLC5A6 (22%), LONRF2 (22%) |
| 21–20% | ATP7B (21%), EGLN2 (21%), BDH1 (21%), IFNAR2 (21%), LIMK2 (20%), CASP4 (20%), ACSL3 (20%), CCDC88A (20%), ANOS1 (20%) |

The upward backdrop includes selective epithelial remodeling, vesicular and organelle maintenance, regulatory adaptation, and metabolic redistribution. It should not be interpreted as a single coordinated activation pathway.

Particularly informative exceptions:

- **↑ MUC19** can coexist with substantial suppression of other mucins. Mucin-family membership is insufficient to assign a shared direction.
- **↑ CTNND2, EPS8L1, PDLIM3, LIMK2** can support selective structural remodeling even when growth-associated adhesion declines.
- **↑ SERPINB7** is reinforced by epithelial injury pharmacology and deserves greater priority in that setting.
- **↑ ATP2C2** is compatible with retained or adaptive luminal function, but effective PI3Kα blockade can reverse this tendency.
- **↑ PDCD4** should be considered as a recurrent transcript-level response independently of the better-known post-translational regulation of PDCD4 protein.
- **↑ IFNAR2 or CASP4** alone does not establish a complete interferon or inflammatory death program.

#### Recurrently decreased transcripts

| Recurrence | BT-474-enriched ↓ responders |
|---|---|
| 72–69% | MUC5AC (72%), SYTL5 (72%), MGP (72%), CEACAM6 (70%), FSTL4 (69%) |
| 62–61% | RARRES1 (62%), AGR2 (62%), MYH7B (61%), GDF5 (61%), HCLS1 (61%), P2RY6 (61%) |
| 57–50% | PLXNA4 (57%), BMPR1B (56%), RHOH (55%), GARIN1A (55%), MUC5B (50%) |
| 47–43% | GUCY1A1 (47%), HAP1 (47%), THSD7B (47%), SLC28A3 (44%), KRT86 (44%), IL1RAPL2 (43%), CEACAM5 (43%) |
| 41–40% | ZMAT4 (41%), NMB (41%), ARHGAP6 (41%), MAPK4 (41%), ALDH3B2 (40%) |
| 39–37% | SLC6A11 (39%), PYGM (39%), SLC15A2 (39%), PDE2A (39%), ZNF43 (38%), ST8SIA6 (37%), ZNF93 (37%) |

The downward backdrop is considerably stronger at its leading edge than the upward backdrop. **MUC5AC, SYTL5, MGP, CEACAM6, and FSTL4** each decrease in approximately seven out of ten training perturbations. These deserve explicit consideration even when the nominal mechanism does not directly implicate luminal transcription.

The recurrent decreases extend beyond familiar breast epithelial markers. Do not discard **MYH7B, GDF5, HCLS1, P2RY6, PLXNA4, BMPR1B, RHOH, or GARIN1A** simply because they are not conventional pharmacological readouts. Their empirical enrichment is valuable for recovering the BT-474 response beyond textbook pathway effectors.

### 2.3 Lineage-suppressed markers `[DMOD-LINEAGE]`

The training profile separately identifies the following recurrent lineage-associated decreases. Functional groupings are interpretive; not every member is a canonical breast-lineage marker.

| Vulnerable identity component | Observed ↓ recurrence |
|---|---|
| Differentiated epithelial and secretory identity | CEACAM6 (70%), RARRES1 (62%), AGR2 (62%), KRT86 (44%) |
| Lineage-associated signaling and surface specialization | IL1RAPL2 (43%), ST8SIA6 (37%), TTC6 (33%), CATSPERB (29%) |
| Luminal regulatory and hormone-associated state | INPP4B (36%), PBX1 (35%), IGFBP5 (21%), TRPS1 (21%) |
| Specialized metabolic investment | ACSS2 (35%), FADS2 (33%) |
| Context-sensitive epithelial response | S100A9 (25%) |

Use these markers to distinguish **loss of specialized cellular work** from generic growth arrest. The particularly frequent decreases in CEACAM6, RARRES1, and AGR2 make substantial differentiated-product withdrawal plausible without requiring coordinated loss of ESR1, PGR, GATA3, and every other luminal regulator.

Overlap between these markers and the enriched downward responders represents the same training evidence viewed through two biological classifications. Do not count overlapping frequencies as independent observations.

---

## 3. Resolve HER2, MAPK, and PI3K pharmacology

### 3.1 HER2-family blockade and MAPK withdrawal

HER2 amplification makes productive receptor blockade materially different from inhibition of an auxiliary kinase. Establish whether the compound actually suppresses HER2-supported downstream signaling at the specified concentration.

Effective attenuation recruits `[DMOD-ERK]`, potentially with **↓ TNFRSF12A** and loss of growth-associated epithelial outputs. Sustained suppression can relieve negative feedback on HER-family receptors and restore relative dependence on endocrine signaling.

**MEK inhibition particularly favors compensatory increases in:**

↑ ERBB3, ERBB4, PGR, PRLR, FOXA1, PBX1, BCAS3, FKBP4, PREX1.

When HER2-supported growth is effectively withdrawn, additional candidates include:

↑ ESR1, GREB1, ANKRD30A, MDM2.

This is an important exception to the recurrent luminal-suppression backdrop. **↑ PBX1 or PGR can be more appropriate than their usual downward tendency when MAPK withdrawal permits endocrine compensation.**

Residual PI3K signaling or compensatory ↑ NRG1 can preserve survival and cycling. Do not automatically extend ERK-feedback loss into complete `[DMOD-E2F]` and `[DMOD-G2M]` repression. Conversely, inhibition that effectively removes both HER2-driven MAPK and PI3K support warrants broader assessment of replication, anabolism, and secretion.

Receptor inhibition does not itself imply ↓ ERBB2 mRNA. Compensatory receptor transcription and decreased downstream activity can coexist.

### 3.2 PI3Kα inhibition: selective FOXO feedback, broad downward remodeling

The defining PI3Kα response is not necessarily an estrogen-receptor rebound. Prioritize `[DMOD-AKT]` with a BT-474-selective feedback pattern:

**↑ ERBB3, INSR, PIK3IP1, CCNG2, GABARAPL1, TNFSF10.**

These responses can accompany substantial repression of growth-supported functions:

- **Replication and nucleotide demand:** engage `[DMOD-E2F]` when S-phase entry declines.
- **Nutrient acquisition and anabolic investment:** assess `[DMOD-LIPID]` and `[DMOD-RIBOSOME]` according to effective growth withdrawal.
- **Secretory throughput:** assess `[DMOD-SECRETORY]` alongside differentiated epithelial cargo.
- **Selective endocrine and luminal outputs:** possible ↓ IGFBP4, SCUBE2, RARA, ATP2C2, INPP4B.

The last group is especially useful for distinguishing direct PI3Kα inhibition from a predominantly MAPK-directed perturbation. **ERBB3 induction is shared feedback; the accompanying directions of PGR, PBX1, GREB1, ATP2C2, and the anabolic machinery provide discrimination.**

Declining glycolytic flux does not establish widespread transcriptional loss of glycolytic enzymes. Likewise, AKT inhibition does not establish increased transcription of every FOXO-regulated gene.

### 3.3 Auxiliary kinase and cooperating cytokine withdrawal

Selective inhibition of a secondary kinase can leave HER2-supported ERK activity substantially intact despite:

↓ JUNB, CCND1, DHFR.

Where a cooperating cytokine or trophic signal is effectively removed, consider extension to:

↓ MYC, EGR1, AREG, IRS1, PHLDA1, FASN, CDH3, ITGA2, ITGB6.

Compensation can favor:

↑ ERBB2, ELF3, SPINT2.

This combination represents selective mitogenic and adhesion remodeling rather than complete loss of epithelial identity. With credible androgen-receptor compensation, consider ↑ TMPRSS2, NKX3-1, MAK; do not infer this branch from kinase inhibition alone.

For JAK-directed pharmacology, cytokine-supported **↓ SERPINA3** is plausible in the appropriate luminal signaling context. Extend into `[DMOD-IFN]` only when tonic interferon dependence is supported.

### 3.4 Partial downstream inhibition versus deep growth withdrawal

S6K- or MNK-selective inhibition can affect a subset of growth-supported functions without reproducing direct PI3Kα, pan-AKT, or combined pathway blockade.

When anabolism declines, consider:

↓ FASN, ACACA, SCD, HMGCS1, SCARB1, MUC5AC, MUC6, AGR2, SEC24D.

If cellular proliferation also slows, selective extensions include ↓ RFC3, TRIP13, EZH2 or ↓ STIL, POLQ. Residual endocrine signaling can support **↑ TFF3** despite reduced biosynthetic throughput.

Preserved HER2 activity and post-translational SREBP processing can maintain major lipogenic enzymes even when SREBF1 transcript abundance falls. Resolve `[DMOD-LIPID]` from the effective metabolic state rather than from a single transcription-factor transcript.

---

## 4. Endocrine regulation and luminal identity

### 4.1 Endocrine attenuation is not identical to secretory withdrawal

When estrogen-associated signaling or luminal maintenance is effectively disrupted, prioritize:

**↓ GREB1, PGR, ESR1, PRSS23, TRPS1, INPP4B, CD24, CXADR.**

Broader differentiation loss can extend to:

↓ GATA3, AGR2, MUCL1, CRABP2, KRT7, EPPK1, DSC2, SCNN1A.

Compensatory ↑ IER2 and AREG can accompany this repression. These increases need not indicate successful restoration of the original proliferative state.

With severe energetic stress or deeper luminal collapse, additional candidates include:

↓ PRLR, PBX1, ELAPOR1, ERBB4, CEACAM6; ↑ TIGAR, GABARAPL1.

The depth of luminal loss should follow pharmacology. Recurrent ↓ CEACAM6 or AGR2 alone is insufficient evidence to predict ↓ ESR1, PGR, and GATA3. Conversely, clear endocrine antagonism can justify loss of hormone-responsive targets even if the broader epithelial architecture remains intact.

### 4.2 Strong progestin stimulation

Productive progesterone-receptor stimulation can generate a broad mixed-direction response. Prioritize direct and early receptor-associated outputs:

↑ DUSP1, ERRFI1, TGFA.

Depending on receptor engagement, growth-factor cross-talk, and phase redistribution, consider ↑ MYC, DTL, CDC20. Additional steroid-responsive epithelial, survival, and structural remodeling can accompany these changes.

A strong progestin response can simultaneously favor:

**↓ ESR1, PGR, GATA3, TRPS1, INPP4B, ZNF703, PBX1, CEACAM6.**

This is a critical receptor-agonism exception: **loss of receptor or luminal-regulator transcripts does not establish receptor antagonism.** Direct receptor-driven transcription, feedback-mediated receptor downregulation, and lineage remodeling can operate simultaneously.

### 4.3 Distinguishing endocrine rebound from lineage collapse

| Dominant state | Directionally informative BT-474 pattern |
|---|---|
| MAPK withdrawal with endocrine compensation | ↑ PGR, PRLR, FOXA1, PBX1, ERBB4; potentially ↑ ESR1, GREB1 |
| Direct PI3Kα inhibition | ↑ ERBB3, INSR, PIK3IP1, CCNG2 with possible ↓ ATP2C2, SCUBE2, INPP4B |
| Endocrine or luminal attenuation | ↓ GREB1, PGR, PRSS23, TRPS1, INPP4B; deeper loss reaches GATA3 and differentiated epithelial products |
| Strong progestin agonism | ↑ DUSP1, ERRFI1, TGFA despite ↓ ESR1, PGR, GATA3, PBX1 |
| Selective differentiated-product withdrawal | ↓ MUC5AC, AGR2, CEACAM6 with potentially retained endocrine regulators |

Where multiple trajectories are plausible, use compound selectivity and exposure-matched evidence to resolve them rather than combining incompatible endocrine states.

---

## 5. Secretory workload, epithelial injury, and structural adaptation

### 5.1 Differentiated-product withdrawal

BT-474 invests in specialized mucin production, epithelial surface identity, glycoprotein maturation, and associated export machinery. This workload provides a major route from otherwise unrelated pharmacological perturbations to recurrent differential expression.

The most useful empirical cargo and identity anchors are:

**↓ MUC5AC (72%), CEACAM6 (70%), AGR2 (62%), MUC5B (50%), CEACAM5 (43%).**

Assess these alongside the strongly recurrent ↓ SYTL5, MGP, FSTL4, RARRES1 and the broader lineage-suppression profile. Where anabolic demand falls, extend through `[DMOD-SECRETORY]`; where secretory proteins accumulate or folding is impaired, assess `[DMOD-ERFOLD]` independently.

Three outcomes are particularly important:

1. **Reduced cargo production:** differentiated mucins and epithelial products fall together with selected export and processing machinery.
2. **Persistent cargo burden with defective processing:** adaptive folding and quality-control transcription rises despite impaired productive secretion.
3. **Mixed remodeling:** differentiated products fall while stress-induced folding, recovery, or vesicular maintenance increases.

Thus ↓ AGR2 and MUC5AC can coexist with induction of ER quality-control machinery. The recurrent ↑ MUC19, MYRIP, STXBP5L, ABCA5, or RAB24 backdrop also argues against imposing a uniform direction across every secretory or trafficking transcript.

### 5.2 Epithelial injury and repair

Direct epithelial injury can favor:

↓ SREBF1, MUC6, TRPS1, RBM47, IGF1R, PRKCE.

A protective or reparative response can favor:

↑ S100A6, S100A10, S100A11, S100A14, S100A8, S100A9, SLPI, SERPINB4, SERPINB7.

Use `[DMOD-CORTEX]` and `[DMOD-ACTIN]` selectively. Reduced growth-associated adhesion or motility can coexist with continued investment in structural repair. The empirical ↑ SERPINB7 (32%) prior strengthens the injury-associated interpretation.

**S100A9 is directionally conditional:** the training lineage profile records ↓ S100A9 in 25% of perturbations, whereas a coherent epithelial injury response supports ↑ S100A9. Prefer the injury-associated increase when aligned with direct pharmacology and coordinated protective outputs; otherwise retain the downward lineage prior or omit it if evidence is balanced.

Preserved HER2 signaling can sustain major epithelial markers despite selective surface, adhesion, or secretory changes. Do not interpret isolated mucin loss or selective adhesion repression as complete epithelial-to-mesenchymal transition.

---

## 6. DNA damage, replication stress, and mitotic perturbation

### 6.1 TP53 E285K: attenuated canonical response, not absent damage transcription

BT-474 carries dysfunctional TP53 E285K. Downweight an indiscriminate `[DMOD-TP53]` response, particularly for weak genotoxicity, isolated spindle disruption, or nonspecific growth inhibition.

**Strong topoisomerase II poisoning is an important exception.** A focused damage-associated response can still support:

↑ CDKN1A, MDM2, GADD45A, GADD45B, BTG2, DDB2, XPC, TP53INP1, PPM1D.

With sufficiently severe or sustained injury, consider additional ↑ BBC3, TNFRSF10B, PHLDA3, EI24, SUSD6.

These are conditional BT-474 damage-response candidates, not evidence that wild-type p53 function has been restored. Evaluate damage-dependent, residual, and p53-independent transcriptional mechanisms without requiring a complete canonical panel.

Substantial nucleolar, metabolic, and epithelial repression can accompany this response even when late-cycle transcripts remain expressed. Use `[DMOD-RNA]`, `[DMOD-RIBOSOME]`, and `[DMOD-LINEAGE]` according to the affected workloads.

### 6.2 Distinguish failure of S-phase entry from late-cycle accumulation

MYC or CCND1 loss is not sufficient to determine phase occupancy.

| Cellular outcome | BT-474 interpretation |
|---|---|
| Sustained pre-S-phase growth withdrawal | Recruit `[DMOD-E2F]`; extend to `[DMOD-G2M]` as late-cycle cells are depleted |
| Replication stress after S-phase entry | Recruit `[DMOD-FORK]`; preserve supported replication and repair investment rather than forcing uniform repression |
| S/G2 checkpoint accumulation | **↑ TTK** can be appropriate, with retained replication, chromatin, or chromosome-maintenance transcription |
| Acute spindle arrest | Retained mitotic transcription is plausible; evaluate `[DMOD-TUBULIN]` independently |
| Prolonged arrest or cycling-cell depletion | Broader late-cycle repression becomes more credible, together with metabolic and differentiated-state remodeling |

During sustained S/G2 accumulation, selected maintenance or repair candidates such as WDHD1, CDC7, POLD3, MSH2, DNMT1, EXO1, HELLS, or SIVA1 may be retained or induced where supported. Do not combine this state indiscriminately with complete replication shutdown.

**TTK is a useful direction discriminator:** late-cycle checkpoint enrichment can support ↑ TTK, whereas durable depletion of mitotic cells supports ↓ TTK.

### 6.3 Genotoxic adaptation versus prolonged taxane arrest

The two states can produce distinct endocrine and secretory outcomes despite sharing growth inhibition.

**Genotoxic adaptation** can preserve or increase:

↑ ESR1, GREB1, ERBB4, ATP2C2, TIGAR, CAT.

Concurrently consider:

↓ TFF1, AGR2, MUC5AC, CEACAM5, CEACAM6.

This pattern reflects selective preservation of hormone-associated or metabolic adaptation alongside differentiated cargo withdrawal. It is not internally contradictory.

**Prolonged taxane arrest** instead favors:

↓ GREB1, PRLR, PBX1, TOX3, ERBB2, total XBP1; potentially ↑ TFF1.

Where respiratory compensation is supported, recruit `[DMOD-MITO]` with particular attention to ↑ ESRRA, NDUFC2, CYC1, ATP5PD, ATP5MJ. Resolve mitochondrial-encoded RNA separately through `[DMOD-MTRNA]`.

Total XBP1 reduction does not establish the direction of XBP1 splicing. Likewise, taxane-associated ↓ ERBB2 or PBX1 should not be generalized to all genotoxic or mitotic perturbations.

---

## 7. BT-474 directional conflict resolution

The following genes are especially informative because established pharmacological states can reverse their recurrent or otherwise expected directions.

| Transcript or group | Favor ↑ or retention when | Favor ↓ when |
|---|---|---|
| ERBB2 | Compensatory receptor transcription follows withdrawal of cooperating signals | Prolonged taxane-associated or deep luminal disruption |
| ERBB3 | MEK or PI3K inhibition relieves receptor feedback | Require independent evidence of receptor-program loss; do not infer from kinase inhibition |
| ESR1, GREB1 | Endocrine compensation or selective genotoxic adaptation | Effective endocrine attenuation or deep luminal loss; GREB1 also falls during prolonged taxane arrest |
| PGR, PBX1 | MAPK withdrawal restores hormone-associated transcription | Strong progestin feedback or broader luminal attenuation; PBX1 also falls during sustained energetic or taxane stress |
| ATP2C2 | Retained luminal adaptation, genotoxic compensation, or its 29% recurrent upward tendency | Effective PI3Kα blockade with suppression of associated luminal outputs |
| INPP4B | Retention of the luminal program | PI3Kα-associated remodeling, endocrine attenuation, or progestin-driven identity changes |
| MUC19 versus MUC5AC/MUC5B | Selective ↑ MUC19 is empirically recurrent | MUC5AC and MUC5B frequently decline with differentiated cargo withdrawal |
| AGR2, CEACAM6 | Preserve where direct differentiation or compound-specific evidence supports maintenance | Strong recurrent secretory and epithelial withdrawal, including genotoxic adaptation |
| S100A9 | Coherent epithelial injury and protective remodeling | Lineage-associated suppression without injury-specific induction |
| SREBF1 and lipogenic enzymes | Residual HER2 and SREBP processing preserve downstream synthesis | Deep PI3K-dependent anabolic withdrawal; SREBF1 can fall earlier than its downstream enzymes |
| TTK | Late-cycle checkpoint accumulation | Sustained depletion of mitotic cells |
| TFF1 | Selected prolonged taxane responses | Genotoxic secretory remodeling or effective estrogen-output withdrawal |
| MDM2 | Focused strong DNA-damage response or selected HER2-withdrawal compensation | Do not assign a direction from TP53 genotype alone |

These conflicts should be resolved at the individual transcript level. A marker appearing in several pathways is not grounds for assigning both directions or treating mutually incompatible programs as simultaneously complete.

---

## 8. Prediction strategy for BT-474

### 8.1 Establish the distinguishing pharmacological response

First determine whether the dominant effect is HER2 withdrawal, MAPK inhibition, PI3K-dependent growth contraction, direct steroid-receptor regulation, epithelial injury, genotoxic stress, or disruption of another essential function.

Use the most discriminating outputs to establish the leading ranks. In particular:

- **MEK/HER2 withdrawal:** distinguish receptor and endocrine compensation from actual preservation of downstream mitogenic activity.
- **PI3Kα blockade:** emphasize selective FOXO feedback and downward anabolic/secretory remodeling rather than automatically importing estrogen rebound.
- **Steroid agonism:** prioritize productive receptor outputs even when receptor and luminal-marker transcripts decline.
- **Genotoxicity:** distinguish focused damage transcription from complete wild-type p53 activation, and resolve S/G2 accumulation independently.
- **Taxanes:** distinguish acute spindle arrest from prolonged endocrine, respiratory, and proliferative remodeling.

### 8.2 Recover the BT-474-specific backdrop

Independently assess the strongest recurrent down responders, beginning with **MUC5AC, SYTL5, MGP, CEACAM6, FSTL4, RARRES1, AGR2**. Extend through the enriched profile according to compatible cell-state changes, including less familiar empirical responders that would otherwise be missed.

Review the upward backdrop separately, particularly **MUC19, CTNND2, PDCD4, FBXL7, SOX6, SERPINB7, PLAU, MREG, MYRIP, ATP2C2**. Allow coherent injury, feedback, or retained-luminal mechanisms to increase their rank.

Apply `[DMOD-LINEAGE]` to differentiated cargo, luminal regulators, specialized metabolic investment, and epithelial signaling independently. Do not require uniform loss of every component.

### 8.3 Final line-specific audit

Before completing a BT-474 prediction, verify:

1. **HER2 versus PI3K:** Has receptor withdrawal been distinguished from loss of downstream anabolic and survival signaling?
2. **Endocrine compensation:** Have ERBB3/ERBB4, PGR, PRLR, FOXA1, PBX1, ESR1, and GREB1 been resolved according to pharmacology rather than assigned a universal luminal direction?
3. **Secretory demand:** Have mucin production, AGR2-associated differentiated function, folding stress, and export capacity been assessed separately?
4. **Recurrent responders:** Have the unusually strong BT-474-specific downward priors and the selective upward backdrop been considered beyond canonical drug targets?
5. **Checkpoint state:** Has TP53 E285K been respected without excluding focused damage transcription or late-cycle accumulation?
6. **Directional exceptions:** Have ATP2C2, S100A9, TTK, TFF1, PBX1, and the contrasting mucin directions been resolved where relevant?
7. **Breadth:** Is the assembled prediction biologically consistent with the BT-474 training median of **676 DEGs**, interquartile range of **537–893**, and P90 of **1,093**, without forcing a quota or truncating a strongly supported broad response?

**The characteristic BT-474 response is selective redistribution of HER2-driven growth, PI3K-supported anabolism, hormone-responsive transcription, and specialized epithelial investment. Preserve the distinctions among these functions while recovering the substantial recurrent loss of differentiated cellular work.**
