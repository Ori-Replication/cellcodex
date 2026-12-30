# LOX-IMVI — Training Cell-Line Reference

**Lineage:** Melanoma · **Driver:** BRAF V600E · **Dominant response axes:** MAPK dependence, neural-crest-associated identity, guidance and adhesion remodeling, adaptive stress.

LOX-IMVI combines constitutive RAF–MEK–ERK signaling with a particularly recurrent loss of developmental, membrane-associated and structural transcripts under pharmacological perturbation. Its response should not be modeled as either a generic proliferating cancer cell or a uniformly differentiated pigment-producing melanocyte.

**The central prediction distinction is between loss of specialized cellular identity and loss of proliferative competence.** LOX-IMVI can substantially remodel guidance, adhesion, signaling and cellular maintenance while retaining appreciable MAPK-driven cycling.

## 1. Empirical response scale

All recurrence frequencies and DEG statistics in this section derive exclusively from the **218 LOX-IMVI Tahoe-100M training perturbations**.

| Training statistic | LOX-IMVI |
|---|---:|
| Training drugs | 218 |
| DEG 25th percentile | 618 |
| Median DEGs | **788** |
| DEG 75th percentile | 1,004 |
| DEG 90th percentile | 1,214 |
| Line-enriched directional responders | **202** |

The central half of observed responses spans **618–1,004 DEGs**. An ordinary active perturbation can therefore support extensive directional remodeling even without complete proliferative arrest. Responses exceeding 1,200 DEGs are compatible with the observed upper tail; the 90th percentile is not a ceiling.

Use this distribution to audit coverage rather than impose a gene quota. In particular, a relatively narrow target-specific signature can coexist with hundreds of supported changes in developmental identity, membrane organization, RNA handling and cellular workload.

The 202 line-enriched responders satisfy both of the following empirical criteria:

- Directional recurrence in at least 20% of LOX-IMVI training perturbations.
- Corresponding global directional recurrence below 10%.

These genes provide information beyond `[DMOD-TAHOE]`. The ranked subsets below are the supplied leading responders, not the complete set of 202. Percentages represent observed directional recurrence across training drugs, not fold changes, baseline expression, drug-conditional probabilities or evidence of direct target engagement.

## 2. Genotype and pharmacological dependencies

### 2.1 BRAF V600E: distinguish receptor withdrawal from driver inhibition

Constitutive BRAF V600E activity can sustain downstream ERK signaling when an upstream receptor or cooperating kinase is inhibited. The magnitude of a receptor-directed response therefore depends on which functions actually require that receptor, rather than on the nominal position of the target in a growth-signaling diagram.

| Effective pharmacology | LOX-IMVI interpretation |
|---|---|
| Selective upstream receptor antagonism | ERK output and cycling can persist. Favor selective trophic, adhesion, trafficking or stress responses over automatic MAPK collapse. |
| Receptor antagonism with stress-associated rebound | Consider ↑ EGR1, FOS, JUND, DUSP1, HES1 despite inhibition of the nominal receptor. |
| Effective mutant-BRAF, MEK or ERK blockade | Prioritize sustained `[DMOD-ERK]` attenuation, including loss of pathway-induced negative feedback and ERK-dependent transcription. |
| Simultaneous disruption of MAPK and parallel survival inputs | Broader growth, metabolic, proliferative and lineage withdrawal becomes more plausible when compensatory signaling is effectively removed. |
| Selective inhibition of an auxiliary MAPK-related branch | Do not assume equivalent inhibition of the BRAF–MEK–ERK transcriptional program. |

Under effective driver blockade, **↓ DUSP6, SPRY4, ETV4, ETV5 and FOSL1** can help distinguish loss of sustained ERK output from a nonspecific immediate-early fluctuation. Select the remaining `[DMOD-ERK]` outputs according to engagement and observed archive concordance.

Conversely, receptor inhibition can produce substantial transcriptional effects without overcoming the constitutive driver. Reduced receptor-dependent motility, nutrient support or membrane organization remains plausible even when ERK-mediated proliferation is relatively preserved.

### 2.2 Resolve immediate-early direction independently of cycling

LOX-IMVI supports two pharmacologically distinct immediate-early configurations:

- **Partial trophic withdrawal:** ↓ EGR1, CCND1 with residual BRAF-supported cycling.
- **Stress-associated rebound:** ↑ EGR1, FOS, JUND, DUSP1, HES1 following receptor antagonism or compensatory signaling.

An upward immediate-early response can reflect stress, compensatory signaling or altered transcript stability rather than renewed proliferation. Interpret it against sustained ERK-feedback behavior using `[DMOD-ERK]` and `[DMOD-IEG]`.

Likewise, isolated decreases in EGR1 or CCND1 are insufficient evidence for extensive `[DMOD-E2F]` repression. Require additional evidence that S-phase entry or continued replication is actually diminished. Extend into `[DMOD-G2M]` when late-cycle cells are depleted, not merely because an early mitogenic output declines.

This distinction is especially important when the drug acts upstream of BRAF or primarily perturbs cellular mechanics, metabolism or RNA handling.

## 3. Melanoma identity and state plasticity

### 3.1 The vulnerable identity is substantially neural-crest-associated

The empirical LOX-IMVI identity-loss signature emphasizes developmental guidance, cell recognition, membrane excitability, structural scaffolding and extracellular interactions. This is a more informative starting point than assuming uniform loss of mature melanocyte pigmentation.

Apply `[DMOD-LINEAGE]` through the functions retained in this line:

- **Guidance and cell recognition:** DSCAM, NTM, LSAMP, PCDH11X and related surface-interaction programs.
- **Structural organization:** PHACTR1, ANK3 and associated membrane–cytoskeleton organization.
- **Developmental and receptor-associated signaling:** VEPH1, DNER, MAP3K7CL, PTPRD.
- **Channel and synapse-associated transcription:** GABRB1, KCNQ3, HTR4 and related specialized membrane programs.
- **Melanocytic specialization:** OCA2 provides a measured pigment-associated suppression anchor, but does not establish coordinated repression of every melanogenesis gene.

These categories describe the transcriptional phenotype, not evidence that LOX-IMVI performs mature neuronal or synaptic functions. The identity program is heterogeneous, and individual branches can diverge under selective pharmacology.

### 3.2 Empirical lineage-suppression anchors

The following is the dedicated LOX-IMVI lineage-suppressed marker set. It overlaps the globally rare, line-enriched responder set but is defined separately; do not require every lineage anchor to satisfy the global-rarity filter.

| Recurrently decreased transcript | Frequency | Interpretation for prediction |
|---|---:|---|
| PHACTR1 | 76% | Particularly strong structural and actin-associated identity anchor |
| VEPH1 | 65% | Developmental and signaling-state withdrawal |
| C2CD2 | 65% | Recurrent cellular-state and membrane-associated marker |
| MAP3K7CL | 61% | Line-associated signaling-state marker |
| DSCAM | 58% | Developmental guidance and cell recognition |
| DNER | 58% | Developmental cell-interaction program |
| SAMD3 | 56% | Strong empirical identity-associated responder |
| ANK3 | 54% | Membrane–cytoskeleton scaffolding |
| NTM | 53% | Neural-associated adhesion and recognition |
| KCNQ3 | 53% | Specialized membrane and channel program |
| RFX8 | 48% | Line-associated regulatory identity marker |
| PTCHD4 | 44% | Developmental and membrane-associated state marker |
| MME | 39% | Cell-surface proteolytic and interaction functions |
| LSAMP | 39% | Neural-associated adhesion |
| PTPRD | 39% | Receptor-associated adhesion and signaling |

**PHACTR1, VEPH1, C2CD2, MAP3K7CL, DSCAM and DNER** deserve particular attention when an active perturbation causes broad identity withdrawal. Their recurrence makes them useful even when none is a textbook downstream effector of the drug target.

The marker set is directional evidence, not a requirement for simultaneous repression. Direct differentiation, selective receptor activation or compensatory structural remodeling can preserve or reverse individual outputs.

### 3.3 Impaired motility does not require uniform mesenchymal repression

LOX-IMVI can lose specialized guidance and motility-associated transcripts while reinforcing alternative adhesion or adaptive signaling programs. Resolve `[DMOD-ACTIN]` and `[DMOD-CORTEX]` independently.

**Reduced guidance and organized dispersal** can favor:

↓ ANKS1B, SHANK1, NTNG1, PCDH11X, LRFN5, GABRB1, DSCAM, LSAMP, ANK3, NETO1.

Several of these mechanistic candidates receive independent empirical support: GABRB1 decreases in 65% of training perturbations, DSCAM in 58%, ANK3 in 54%, PCDH11X in 50% and LSAMP in 39%.

Two alternative remodeling branches merit consideration:

- **AP-1-associated adaptation:** ↑ FOSL2, RNF187 during altered mechanical or motility signaling.
- **Alternative receptor and matrix-state adaptation:** ↑ AXL, SMAD3, LTBP4 when the perturbation supports a compensatory signaling or extracellular-remodeling state.

The second configuration can coexist with reduced guidance and impaired movement. Increased AXL-associated transcription is not by itself evidence that net invasive capacity has increased. Likewise, decreased motility does not require wholesale elimination of a mesenchymal-like program.

Recurrent ↑ CDH1, PATJ and DSG2 provides an additional empirical reason to consider selective junctional reinforcement rather than forcing every adhesion gene downward. These changes do not establish complete epithelial differentiation.

## 4. Line-enriched recurrent responders

### 4.1 Recurrent decreases

The supplied leading downward responders show unusually strong within-line recurrence. Their composition extends beyond recognizable melanoma markers into membrane signaling, extracellular organization and less readily characterized line-specific transcripts.

| Recurrence | Recurrently ↓ |
|---:|---|
| 79% | ZPLD1 |
| 70% | CD226 |
| 65% | VEPH1, GABRB1, MPP4 |
| 61% | MAP3K7CL |
| 59% | FSIP1 |
| 58% | ODAD2, DSCAM |
| 56% | SAMD3, SYT9, HTR4 |
| 55% | MCF2 |
| 54% | ESM1, PAPPA2, CUBN, RGS4 |
| 53% | PAPPA, KCNQ3, WNT5B |
| 52% | NMU, STAT4, KCTD12 |
| 50% | TRDMT1, PCDH11X |
| 48% | INSYN2B, ANKFN1, CORIN |
| 47% | KCNN2 |
| 46% | ECM1, OCA2 |
| 45% | ATP8A2, RBFOX1 |
| 44% | ADAMTS18, RHOJ |

**ZPLD1 and CD226 are exceptionally strong empirical downward anchors.** Their predictive value does not depend on assigning them a dominant role in melanoma pharmacology. Do not discard them merely because their functions are less familiar than those of canonical MAPK effectors.

Useful extensions of the downward backdrop include:

- **Specialized membrane signaling:** GABRB1, HTR4, RGS4, KCNQ3, KCTD12, KCNN2, ATP8A2.
- **Guidance and recognition:** DSCAM, PCDH11X, MPP4, INSYN2B, SYT9.
- **Extracellular and trophic remodeling:** ESM1, PAPPA2, PAPPA, WNT5B, ECM1, ADAMTS18.
- **Motility and signaling organization:** MCF2, RHOJ, VEPH1, MAP3K7CL.
- **Specialized state and RNA regulation:** OCA2, RBFOX1, TRDMT1.

These groupings guide biological interpretation without implying that all members are direct products of a common regulatory mechanism. A compound disrupting adhesion can reinforce several of these decreases without inducing global transcriptional failure.

### 4.2 Recurrent increases

The leading upward responders emphasize more selective adaptation than the unusually strong downward identity signature. Their recurrence is nevertheless substantial relative to their low global frequencies.

| Recurrence | Recurrently ↑ |
|---:|---|
| 41% | TPD52 |
| 38% | IL1A |
| 34% | TXNL1, PATJ |
| 33% | RAD23B, CENPC, ATP11A, MIER1 |
| 32% | CDH1, SFXN1 |
| 30% | ZNF83, SNAP25 |
| 29% | TVP23C, DSG2 |
| 28% | PPP2R2A, FIP1L1, PLAA, KIF21A |
| 27% | NPTN, YTHDC1 |
| 26% | NUFIP1, CHD1 |
| 24% | SNRPG, GDA, DYNC1LI1, MYO5B, BCAS2, LARGE1, KPNA1 |
| 23% | TRA2A, BUD23, OTUD6B, RNF114, WDR43, GATAD1 |

Interpret these increases through several partially independent adaptive branches:

- **Membrane and trafficking adaptation:** TPD52, ATP11A, SNAP25, TVP23C, KIF21A, DYNC1LI1, MYO5B. Consider alongside `[DMOD-TRAFFIC]` when receptor routing, vesicle movement or membrane organization is disturbed.
- **Junctional and surface reorganization:** PATJ, CDH1, DSG2, NPTN, LARGE1. These can rise despite loss of developmental guidance and invasive adhesion.
- **Inflammatory and redox adaptation:** IL1A, TXNL1. IL1A is a particularly useful LOX-IMVI response candidate, but its induction alone does not establish a complete `[DMOD-NFKB]` program. Similarly, TXNL1 induction does not by itself establish coordinated `[DMOD-NRF2]` activation.
- **RNA maturation and recovery:** FIP1L1, YTHDC1, NUFIP1, SNRPG, BCAS2, TRA2A. Prioritize when sustained RNA-processing capacity or compensatory maturation is plausible.
- **Nuclear, chromatin and biosynthetic maintenance:** RAD23B, MIER1, CHD1, KPNA1, BUD23, WDR43, GATAD1. Separate attempted maintenance from net proliferative activity.
- **Additional adaptive regulation:** PPP2R2A, PLAA, OTUD6B, RNF114, SFXN1 and other empirically recurrent responders can extend coverage where consistent with the pharmacology.

Recurrent ↑ CENPC does not establish mitotic enrichment, just as ↑ RAD23B does not independently establish a broad DNA-damage response. Their recurrence supports individual consideration without automatically recruiting an entire downstream module.

## 5. Distinctive stress and organelle responses

### 5.1 RNA-processing stress can attenuate signaling capacity

When transcriptional maturation, splicing or RNA processing is impaired, LOX-IMVI can show selective depletion of signaling-associated transcripts:

**↓ AKT3, RRAS2, MAP3K2, MAP4K3**

Accompanying adaptive outputs can include:

**↑ ATF3, DDIT4, GABARAPL1**

This configuration links `[DMOD-RNA]` impairment to stress restraint and selective recycling responses. It does not require direct inhibition of each encoded kinase, nor does decreased AKT3 transcript alone establish complete loss of PI3K–AKT activity.

The empirical RNA-handling increases in Section 4.2 provide a useful counterweight. Partial processing impairment can elicit attempted recovery through ↑ FIP1L1, YTHDC1, SNRPG, BCAS2 or TRA2A while individual mature signaling transcripts decline. Severe inhibition that prevents successful transcript maturation can instead override these compensatory tendencies.

Distinguish this state from pure mitogen withdrawal: a cell can retain BRAF-supported growth signals while suffering substantial loss of RNA-processing fidelity and specialized identity.

### 5.2 Mitochondrial calcium and redox adaptation

When the compound plausibly perturbs mitochondrial calcium handling, consider **↑ GLRX, BLVRB** as focused redox-adaptive candidates.

Evaluate these together with the line-enriched ↑ TXNL1 and ↑ SFXN1 tendencies where supported, but do not promote them into a universal oxidative-stress signature. Mitochondrial calcium disturbance, impaired respiration and direct electrophilic injury are distinct mechanisms.

Resolve nuclear organelle maintenance through `[DMOD-MITO]` separately from mitochondrial-encoded RNA behavior through `[DMOD-MTRNA]`. A stressed LOX-IMVI cell may invest in selected mitochondrial maintenance functions even while relinquishing extracellular or guidance programs.

### 5.3 Inflammatory adaptation and immediate-early stress

The 38% recurrence of ↑ IL1A makes inflammatory adaptation a meaningful line-specific consideration, particularly during membrane injury, altered cellular mechanics or stress-associated receptor rebound.

Assess whether IL1A is accompanied by coherent inflammatory feedback before expanding `[DMOD-NFKB]`. An isolated increase is compatible with localized injury signaling. Conversely, a drug effectively suppressing an active inflammatory pathway can override the upward recurrence prior.

Do not interpret recurrent ↓ CD226 or ↓ STAT4 as sufficient evidence for widespread suppression of immune signaling. These are measured tumor-cell transcript responses in a melanoma monoculture; their direction does not establish changes in immune-cell abundance or activity.

## 6. Pharmacology-dependent assembly guide

| Dominant perturbation | Prioritize in LOX-IMVI | Avoid assuming |
|---|---|---|
| Upstream receptor antagonism | Selective trophic and mechanical remodeling; possible ↑ EGR1, FOS, JUND, DUSP1, HES1; recurrent identity loss | Automatic ERK shutdown or complete arrest |
| Effective BRAF V600E–MEK–ERK inhibition | Sustained `[DMOD-ERK]` feedback loss; conditional extension into proliferation, metabolism and guidance withdrawal | That a transient immediate-early change determines sustained pathway output |
| Adhesion or motility inhibition | ↓ DSCAM, GABRB1, PCDH11X, ANK3, LSAMP and related guidance genes; possible ↑ FOSL2/RNF187 or ↑ AXL/SMAD3/LTBP4 | Uniform repression of adhesion, cortical maintenance and mesenchymal signaling |
| RNA-processing disruption | ↓ AKT3, RRAS2, MAP3K2, MAP4K3; ↑ ATF3, DDIT4, GABARAPL1; conditional RNA-maturation recovery | Direct pharmacological inhibition of every depleted signaling node |
| Mitochondrial calcium disturbance | ↑ GLRX, BLVRB; selective redox and organelle adaptation | Obligatory global antioxidant induction or uniform respiratory repression |
| Replication or mitotic disruption | Actual phase occupancy, `[DMOD-FORK]` versus `[DMOD-E2F]`, and independent assessment of late-cycle depletion | That decreased CCND1 or increased CENPC determines the complete cell-cycle state |
| Broad cellular injury or biosynthetic contraction | Strong empirical identity-loss anchors plus the specific damaged-compartment response | That all specialized functions, stress defenses and recovery machinery decline together |

## 7. Ranking and coverage priorities

### Preserve pharmacological discrimination

Rank compound-characteristic effects first. For a genuine RAF–MEK–ERK inhibitor, sustained feedback loss should generally be more informative than nonspecific identity suppression. For an RNA-processing perturbation, selective signaling-transcript depletion and associated adaptive responses can be more discriminating than an inferred receptor-signaling mechanism.

### Recover the unusually strong downward backdrop

Independently audit the highest-recurrence decreases, especially **ZPLD1, PHACTR1, CD226, VEPH1, GABRB1, MPP4, C2CD2 and MAP3K7CL**. Then examine the broader developmental, guidance, membrane and extracellular programs supported by the drug.

A gene appearing both in the lineage set and the line-enriched recurrence set has convergent support for consideration, but represents one directional prediction rather than two independent training observations.

### Preserve adaptive increases despite identity loss

Do not let the strong downward signature obscure ↑ TPD52, IL1A, TXNL1, PATJ, CDH1 and other recurrent adaptive responses. Selective maintenance of junctions, vesicle routing and RNA handling can accompany extensive loss of neural-crest-associated functions.

### Resolve characteristic directional conflicts

| Apparent conflict | Resolution |
|---|---|
| ↓ EGR1 versus ↑ EGR1 | Distinguish sustained driver withdrawal from receptor-associated stress rebound or impaired immediate-early RNA decay. |
| ↓ CCND1 versus persistent replication | Consider residual BRAF-supported cycling; require corroboration before extending `[DMOD-E2F]`. |
| ↓ DSCAM, PCDH11X, ANK3 versus ↑ CDH1, PATJ, DSG2 | Separate specialized guidance loss from selective junctional maintenance. |
| Reduced motility versus ↑ AXL, SMAD3, LTBP4 | Alternative signaling-state adaptation can accompany impaired movement. |
| RNA-processing injury versus ↑ maturation factors | Distinguish compensatory investment from successful production of mature transcripts. |
| ↓ OCA2 versus preserved melanocytic outputs | One pigment-associated decrease does not establish coordinated melanocytic dedifferentiation. |
| ↑ IL1A versus absent broad cytokine induction | Retain a supported localized inflammatory response without forcing the entire inflammatory module. |

### Final LOX-IMVI breadth audit

Before concluding a prediction, compare its supported extent with the **788-DEG median, 618–1,004 interquartile range and 1,214-DEG 90th percentile**. If coverage remains unexpectedly narrow, revisit the line-enriched responders, guidance and membrane identity, alternative adhesion states, RNA-processing adaptation and compartment-specific maintenance responses.

If coverage is unusually broad, verify that the proposed response does not combine persistent BRAF-supported cycling with unsupported complete proliferative withdrawal, or simultaneous contradictory melanoma-state programs.

**The defining LOX-IMVI prior is extensive, recurrent withdrawal of specialized developmental and structural identity superimposed on a BRAF-driven signaling state that can remain functional. Predict which functions the drug actually disables, which the cell relinquishes, and which it selectively reinforces.**
