# Tahoe-100M Assay Platform Reference

**CellCodex v5 Drug Handbook — Empirical Platform Calibration**

Tahoe-100M measures a broad cellular response to pharmacological perturbation. Its training archive contains both reproducible compound-associated transcriptional changes and exceptionally strong cell-line-conditioned responses to chemically diverse treatments. These signals overlap in the observed differential-expression profiles but answer different pharmacological questions.

The central platform distinction is:

> **Raw directional recurrence describes what frequently happens to the treated cell. Source-cell-line-centered excess describes what happens disproportionately under a particular drug or mechanism.**

The archive supports both forms of inference. Centering improves pharmacological discrimination; the uncentered response remains essential for reconstructing the full observed phenotype.

---

## 1. Empirical assay geometry

| Archive property | Observed value |
|---|---:|
| Training perturbations | 1,744 |
| Unique compounds | 218 |
| Cancer cell lines | 8 |
| Compound–cell-line combinations | 218 × 8 |
| Concentration levels | 3 |
| Median directional DEGs | 707 |
| Mean directional DEGs | 789.4 |
| Maximum directional DEGs | 5,848 |

The eight training lines are **A-172, A498, BT-474, HCT15, HepG2/C3A, LOX-IMVI, PANC-1, and SW480**.

The archive is balanced in compound–cell-line coverage but strongly imbalanced in concentration. A compound appearing across all eight lines does not imply that all eight observations were collected at the same exposure. Likewise, the three concentration levels do not constitute a complete three-point titration for every compound–line combination.

Three distinct empirical axes are available:

| Axis | Comparison | Information recovered |
|---|---|---|
| Compound conservation | Same drug across lines | Conserved pharmacological response |
| Cellular recurrence | Different drugs within one line | Stable cellular backdrop and identity withdrawal |
| Exposure dependence | Same drug across available dose strata | Concentration-sensitive conservation and remodeling |

These axes should remain distinguishable when interpreting archive evidence. In particular, recurrence across drugs within one cell line is not equivalent to conservation of the same drug across cell lines.

---

## 2. Tahoe response breadth: the 600–1,100+ DEG envelope

### 2.1 Observed distribution

| Percentile | Directional DEGs | Platform interpretation |
|---|---:|---|
| P10 | 407 | Lower-response tail |
| P25 | 546 | Lower quartile boundary |
| P50 | **707** | Typical central response |
| P75 | 941 | Upper quartile boundary |
| P90 | 1,169 | Entry into the broad-response tail |
| Maximum | 5,848 | Exceptional remodeling |

The interquartile width is **395 genes**. The mean exceeds the median by 82.4 genes, consistent with a substantial right-hand tail of unusually extensive perturbations.

The practical **600–1,100+ DEG envelope** describes ordinary to relatively broad active responses. It is an operational interpretation of the measured distribution, not a separately measured percentile interval. The exact central 50% spans 546–941 genes.

A 400-gene response lies approximately at the lower decile boundary. A 700-gene response is close to the training median. A 1,000-gene response exceeds the upper quartile but remains below the 90th percentile. Responses above 1,169 genes are therefore substantial but not exceptional outliers by definition.

### 2.2 Why the observed response is broad

Tahoe breadth includes several overlapping sources of differential expression:

- Compound-characteristic transcriptional outputs and feedback.
- Cell-state redistribution affecting replication, mitosis, and biosynthesis.
- Recurrent stress and RNA-maintenance responses shared across pharmacological classes.
- Mitochondrial-encoded and nuclear-encoded transcript remodeling.
- Withdrawal of specialized cellular functions and lineage-associated expression.
- Cell-line-specific recurrent transcripts without an obvious textbook connection to the nominal drug target.

The last two categories materially extend the response beyond a conventional pathway signature. A pharmacologically accurate collection of several dozen proximal effectors can therefore describe the drug well while accounting for only a small portion of the measured Tahoe phenotype.

### 2.3 Interpreting breadth relative to the archive

| Approximate breadth | Relationship to Tahoe distribution |
|---|---|
| <400 | Unusually restricted response; below approximately P10 |
| 400–550 | Lower-response region |
| 550–950 | Central platform range |
| 950–1,170 | Broad but regularly observed response |
| 1,170–1,500 | Upper-tail remodeling |
| 1,500–3,000+ | Extensive response requiring substantial supporting evidence |
| >3,000 | Exceptional breadth, empirically possible |

The observed maximum is approximately **8.3× the median**. A single universal breadth ceiling is consequently inconsistent with the training distribution.

No drug-class-specific or dose-specific DEG quantiles are established by these pooled statistics. The platform distribution calibrates the scale of the response, not its precise size for an individual pharmacological context.

---

## 3. Concentration structure and the Dose Concordance Law

### 3.1 Exposure distribution

| Dose | Records | Archive share | Relative to 0.5 µM |
|---|---:|---:|---:|
| 0.05 µM | 40 | 2.3% | 0.1× |
| **0.5 µM** | **1,219** | **69.9%** | **1×** |
| 5.0 µM | 485 | 27.8% | 10× |

Adjacent concentration levels differ tenfold; the lowest and highest differ one hundredfold.

The archive is dominated by **0.5 µM** observations. Consequently, unstratified recurrence statistics primarily reflect the composition of the intermediate-exposure archive, with substantial contributions from 5.0 µM and relatively little representation of 0.05 µM.

The 40 low-dose observations provide much less aggregate evidence than either other stratum. Absence of a response from this small stratum is correspondingly weak evidence of biological absence.

### 3.2 Measured cross-cell-line concordance

For comparisons involving the same compound across different cell lines:

| Exposure relationship | Mean centered cosine concordance |
|---|---:|
| Same dose | **0.2378** |
| Different dose | **0.1060** |
| Absolute difference | 0.1318 |
| Same-dose advantage | **2.24×** |

**Dose Concordance Law:**

`0.2378 / 0.1060 ≈ 2.24`

Matching the exposure more than doubles average centered cross-cell-line concordance in the supplied training statistics.

The cross-dose mean retains approximately 44.6% of the same-dose mean. Dose mismatch therefore substantially reduces average signature similarity without eliminating pharmacological continuity.

Two qualifications are important:

1. The absolute same-dose concordance remains modest. A value of 0.2378 is not evidence that the entire response is conserved across lines.
2. Centered cosine similarity is not a fraction of shared DEGs, a directional accuracy rate, or a probability that an individual gene will reproduce.

The empirical advantage concerns the similarity of response profiles after centering. It does not establish a universal 2.24× gene-ranking multiplier.

### 3.3 Dose scaling changes signature composition

The following exposure interpretations describe plausible pharmacological regimes rather than measured dose-stratified DEG distributions.

| Exposure | Characteristic interpretation | Principal archive caution |
|---|---|---|
| **0.05 µM / 50 nM** | High-affinity engagement, selective dependencies, proximal transcriptional output, sensitive feedback | Sparse evidence; potent drugs can nevertheless produce extensive remodeling |
| **0.5 µM / 500 nM** | Dominant empirical reference exposure; substantial representation of both target-dependent and adaptive responses | Most pooled recurrence estimates are influenced heavily by this stratum |
| **5.0 µM / 5,000 nM** | Greater opportunity for additional target engagement, secondary pharmacology, compartmental accumulation, or injury | Broad high-exposure programs need not persist at lower concentrations |

A tenfold concentration increase may produce any of several response geometries:

- **Conservation:** the same directional core remains recognizable.
- **Recruitment:** additional downstream or secondary-target programs emerge.
- **Saturation:** a strongly engaged primary mechanism changes little despite increased concentration.
- **Transition:** adaptation gives way to injury, withdrawal, or a different dominant cell state.
- **Reversal:** low-exposure compensation is replaced by high-exposure failure of the compensated function.

These alternatives explain why cross-dose evidence is most informative when it is partitioned into conserved and exposure-sensitive components rather than treated as a uniformly weaker copy of the matched-dose response.

### 3.4 What the archive cannot establish from concentration alone

The three nominal concentrations do not establish equivalent target occupancy across compounds. Nor do the pooled counts demonstrate that the median DEG count increases monotonically with dose.

Compound selection, potency, cell-line sensitivity, and exposure assignment can all influence apparent concentration effects. In particular, if the same compound was observed at different concentrations in different lines, dose and cellular context are partially confounded. Such observations support exposure-sensitive hypotheses but do not by themselves establish a within-line dose–response curve.

---

## 4. Pan-Tahoe directional recurrence atlas `[DMOD-TAHOE]`

### 4.1 Meaning of a recurrent responder

A pan-Tahoe recurrence percentage is the fraction of the complete training archive in which a transcript was called differentially expressed in the indicated direction.

For gene `g` and direction `s`:

`Rpan(g,s) = number of perturbations calling g in direction s / 1,744`

The supplied percentages are rounded. They measure **directional detection recurrence**, not mean fold change, expression abundance, target specificity, or universality across all eight lines.

A pooled frequency can result from moderately frequent responses in many lines, exceptionally frequent responses in a subset of lines, or a combination of both. The line-conditioned distribution must be examined separately before assigning a pan-cellular interpretation.

### 4.2 Extended upward recurrence atlas

The following 50 transcripts are the supplied recurrent upward responders across the complete archive.

| Frequency | Recurrently increased transcripts |
|---:|---|
| 66% | PPP1R15A |
| 61% | TMA7 |
| 47% | TNKS1BP1 |
| 46% | HSPA8 |
| 43% | MT-ND6 |
| 40% | NFE2L1, GPX4 |
| 39% | CCDC9 |
| 38% | GADD45B |
| 37% | CAMLG, DHX38 |
| 36% | MYL6, CDK5RAP3, NDUFC1 |
| 35% | DDIT4, SPAG5 |
| 34% | H1-4 |
| 33% | COX6C, PLEC |
| 32% | MAFF, MYH9, CASC3, UQCRB, EHBP1L1 |
| 31% | CCN1, ARRDC3, EIF4H, ELMO2 |
| 30% | ELF3, BCAP31, PPP1R9B |
| 29% | MAT2A, H1-2, AREG, SDE2 |
| 28% | PEX3, SART1, SUPT5H, DBN1, SET, CLU |
| 27% | ANKZF1, NCL, ATP5MK, PSMA7, CEP250, FBXO7, FAM50A |
| 26% | FZR1, ATP5F1E |

### 4.3 Extended downward recurrence atlas

The following 50 transcripts are the supplied recurrent downward responders.

| Frequency | Recurrently decreased transcripts |
|---:|---|
| 64% | MT-ND1 |
| 61% | MT-CO3 |
| 55% | MT-ND4L |
| 50% | FASN |
| 47% | MT-ATP6 |
| 44% | WNT2B, ADAM32, DHFR, EGR1 |
| 42% | NEK11, ATN1 |
| 41% | INTS6 |
| 38% | NUP62 |
| 36% | SOX12, ANKMY1, TMSB10, ORAI2 |
| 35% | LY6E, ZNF460, PHLDA1 |
| 34% | ITPRIPL2, NABP1, ZSCAN5A, ST7L |
| 33% | CTSD, PPP1R10 |
| 32% | GEN1 |
| 31% | MT-CO2, SHISA5, TUBA1B, FGFRL1, CFAP44 |
| 30% | SLC6A8, RAB1B, ZDHHC14, IFITM1, NEK10 |
| 29% | ZNF804A, ZRANB3, CCND1, P2RY11, XAF1, PGAM1, SH3BGRL3 |
| 28% | RIGI, CTNNA3, PPDPF, LGALS3BP |
| 27% | HMGA1, WDR49 |

### 4.4 Characteristic Tahoe recurrence asymmetries

Several features of the recurrence atlas are particularly informative because they differ from simplistic expectations about generalized cellular stress.

#### A. Mitochondrial RNA is directionally partitioned

| Transcript | Recurrent direction |
|---|---:|
| MT-ND1 | ↓ 64% |
| MT-CO3 | ↓ 61% |
| MT-ND4L | ↓ 55% |
| MT-ATP6 | ↓ 47% |
| MT-CO2 | ↓ 31% |
| **MT-ND6** | **↑ 43%** |

MT-ND6 is a conspicuous exception to the dominant downward tendency among the listed mitochondrial-encoded RNAs. Its light-strand origin provides a biological reason to consider its regulation separately, although the recurrence statistics alone do not establish the responsible mechanism.

Nuclear respiratory components also appear among the recurrent upward responders: NDUFC1 (36%), COX6C (33%), UQCRB (32%), ATP5MK (27%), and ATP5F1E (26%).

Thus, the Tahoe backdrop is compatible with mitochondrial-encoded RNA loss alongside selective nuclear respiratory maintenance or compensation. `[DMOD-MTRNA]` and `[DMOD-MITO]` should remain distinct interpretations of the observed signal.

#### B. Stress adaptation is prominent but not mechanism-specific

PPP1R15A is the leading recurrent upward transcript at 66%. HSPA8 (46%), NFE2L1 (40%), GPX4 (40%), GADD45B (38%), DDIT4 (35%), and MAFF (32%) further illustrate the prevalence of adaptive and stress-associated responses.

These frequencies make the transcripts useful for reconstructing common cellular responses but reduce the discriminating value of their isolated occurrence. For example, PPP1R15A induction alone provides limited evidence that a drug is a selective inducer of `[DMOD-ISR]`; a coherent, source-centered excess across additional characteristic effectors is more informative.

#### C. RNA handling remains active during broader contraction

The upward recurrence of DHX38 (37%), CASC3 (32%), SART1 (28%), SUPT5H (28%), NCL (27%), and FAM50A (27%) contrasts with downward recurrence of INTS6 (41%) and NUP62 (38%).

The observed backdrop therefore includes selective remodeling of RNA processing, transcriptional support, and nuclear transport rather than uniform repression of every RNA-associated function.

#### D. Biosynthetic contraction is selective

FASN ↓50%, DHFR ↓44%, and CCND1 ↓29% support frequent withdrawal of anabolic or proliferative investment. However, MAT2A ↑29%, EIF4H ↑31%, SPAG5 ↑35%, H1-4 ↑34%, and H1-2 ↑29% demonstrate that individual biosynthetic and cell-cycle-associated transcripts can follow the opposite recurrent direction.

These pooled tendencies distinguish a mixed cellular response from a single universal growth-arrest signature. They do not establish that the opposing changes occur together in every perturbation.

#### E. Mechanical remodeling is bidirectional

Recurrent increases include MYL6 (36%), PLEC (33%), MYH9 (32%), CCN1 (31%), ELMO2 (31%), and DBN1 (28%). Recurrent decreases include TMSB10 (36%), TUBA1B (31%), and CTNNA3 (28%).

The platform therefore contains substantial evidence for cytoskeletal reorganization in both directions. A decrease in invasive or migratory activity can coexist with continued investment in cortical structure and mechanical maintenance. The relevant distinction is represented by `[DMOD-ACTIN]` and `[DMOD-CORTEX]`.

#### F. Unexpected recurrent genes retain empirical value

TMA7 ↑61%, TNKS1BP1 ↑47%, CCDC9 ↑39%, WNT2B ↓44%, ADAM32 ↓44%, ATN1 ↓42%, and ANKMY1 ↓36% are notable examples of frequent responders that might be omitted by a strictly canonical pharmacological interpretation.

Their recurrence is an empirical observation. A specific causal explanation should not be invented merely to justify retaining their directional evidence.

---

## 5. Source-cell-line-centered MoA excess

### 5.1 Why source-CL centering is necessary

Every archived drug response is measured in a particular cellular background. Different training lines have markedly different propensities to change individual transcripts under pharmacological stress.

For example, ABI3BP is decreased in approximately 99% of A-172 perturbations. Observing ABI3BP ↓ in an A-172 record is therefore extremely informative about the recurrent A-172 response but, by itself, carries almost no positive evidence that the compound's particular mechanism preferentially suppresses ABI3BP.

This distinction matters whenever a drug signature is assembled from raw directional calls. Without source-line correction, frequently affected lineage transcripts can appear to be characteristic pharmacological effectors simply because they dominate the source cell's response to nearly every drug.

**Source-CL centering removes the expected response of the line from the evidence used to identify distinguishing pharmacology.** It does not remove that response from the observed phenotype.

### 5.2 Direction-specific backdrop estimation

Let:

- `c` denote a source cell line.
- `d` denote a drug.
- `g` denote a transcript.
- `s` denote either ↑ or ↓.
- `I(d,c,g,s)` equal 1 when the transcript is called in direction `s`, and 0 otherwise, for an evaluable record.

A transparent directional backdrop estimate is:

`B(c,g,s) = mean over reference drugs of I(d,c,g,s)`

This is the frequency with which the source cell line exhibits the specified directional response across its reference perturbations.

The backdrop is estimated separately for increases and decreases. A gene with substantial recurrence in both directions should not be represented solely by its unsigned frequency of differential expression.

For drug-level comparisons, a leave-one-drug-out reference avoids incorporating the focal observation into its own baseline. For class-level comparisons, a leave-one-class-out reference can reduce dilution of mechanisms that are heavily represented in the archive.

With complete directional coverage, each training line contributes 218 drug observations before exclusions. Where evaluability differs, the denominator should reflect the available reference observations rather than treating missing data as confirmed absence.

### 5.3 Directional excess for an individual record

A practical occurrence-based centered residual is:

`E(d,c,g,s) = I(d,c,g,s) − B(c,g,s)`

For an observed directional call:

`E = 1 − B`

For an absent directional call in an evaluable record:

`E = −B`

This representation measures how surprising the directional occurrence is relative to the source line's ordinary response.

| Source-line recurrence | Observed directional call | Positive occurrence excess |
|---:|---|---:|
| 99% | Present | +0.01 |
| 75% | Present | +0.25 |
| 50% | Present | +0.50 |
| 25% | Present | +0.75 |
| 5% | Present | +0.95 |

A rarely observed response receives greater occurrence excess when it appears, but rarity alone is not proof of pharmacological importance. Replication, dose agreement, effect magnitude where available, and mechanistic coherence determine whether a large excess is credible.

These equations define an operational directional-occurrence estimator. They are not a claim that the supplied centered cosine statistics were calculated with this exact encoding; the full preprocessing specification for those statistics is not supplied.

### 5.4 Empirical examples of source-line excess

The following examples use the rounded within-line frequencies as approximate reference baselines and assume the indicated downward call is present.

| Source CL | Observed response | Source recurrence | Approximate downward excess |
|---|---|---:|---:|
| A-172 | ABI3BP ↓ | 99% | +0.01 |
| LOX-IMVI | PHACTR1 ↓ | 76% | +0.24 |
| BT-474 | CEACAM6 ↓ | 70% | +0.30 |
| HCT15 | CADPS ↓ | 66% | +0.34 |
| HepG2/C3A | APOA2 ↓ | 50% | +0.50 |
| A498 | GPX3 ↓ | 49% | +0.51 |
| SW480 | FOXQ1 ↓ | 38% | +0.62 |
| PANC-1 | THSD7A ↓ | 25% | +0.75 |

The table illustrates a fundamental inversion between **backdrop reliability** and **positive occurrence excess**.

ABI3BP ↓ in A-172 has exceptionally strong backdrop support but almost no incremental occurrence information. THSD7A ↓ in PANC-1 is substantially less common and therefore contributes more potential distinguishing information when observed. This does not establish that THSD7A is a direct drug target or that it is intrinsically more reliable than ABI3BP.

### 5.5 Mechanism-of-action excess across records

For a mechanism class `M`, directional occurrence excess can be estimated within each source line:

`Excess(M,c,g,s) = R(M,c,g,s) − B(reference,c,g,s)`

Here `R(M,c,g,s)` is the directional frequency among drugs assigned to mechanism `M`, and the reference backdrop is preferably estimated from an appropriate comparison set of other mechanisms in that same line.

A cross-line mechanism estimate can then be formed from the available within-line differences:

`Excess(M,g,s) = weighted mean across c of Excess(M,c,g,s)`

The key operation is **center within the source line before aggregating across lines**. This distinguishes enrichment associated with a mechanism from enrichment caused by the cellular composition of the contributing records.

Where the archive permits, the comparison should also be conditioned on dose:

`Excess(M,c,q,g,s) = R(M,c,q,g,s) − B(reference,c,q,g,s)`

with `q` denoting concentration.

Dose-conditioned estimates require adequate reference coverage. In particular, sparse 0.05 µM strata may warrant pooling or shrinkage toward a broader source-line estimate rather than interpreting extreme small-sample frequencies literally.

### 5.6 Worked interpretation: raw frequency versus MoA enrichment

The following numbers are illustrative, not additional measured Tahoe class statistics.

| Gene | Source-line background ↓ | MoA-class frequency ↓ | MoA excess | Interpretation |
|---|---:|---:|---:|---|
| A | 90% | 95% | +5 pp | Strong backdrop, little occurrence enrichment |
| B | 10% | 75% | +65 pp | Strong candidate mechanism-associated response |
| C | 45% | 45% | 0 pp | No class enrichment in occurrence |
| D | 70% | 20% | −50 pp | Mechanism-associated preservation relative to backdrop |
| E | 5% | 20% | +15 pp | Possible selective response requiring replication |

`pp` denotes percentage points.

Gene A has the highest raw class frequency, but gene B provides the strongest positive discrimination. Gene D is also pharmacologically informative because the mechanism appears to prevent an otherwise common decrease.

A negative downward excess does **not** establish upregulation. It may reflect preservation, reduced detection, or a genuine opposite-direction response. The upward channel must be examined independently.

### 5.7 Three interpretations of a recurrent transcript

| Raw recurrence | Centered MoA excess | Interpretation |
|---|---|---|
| High | Near zero | Established cellular backdrop |
| High | Positive and reproducible | Backdrop reinforced by the mechanism |
| Low | Positive and reproducible | Distinguishing pharmacological candidate |
| High | Negative | Mechanism-associated attenuation of the usual response |
| Low | Near zero | Limited evidence of either contribution |

The informative signal is not restricted to rare transcripts. A common stress-associated gene can still be a useful pharmacological discriminator if a mechanism produces a reproducible excess relative to the source line's already elevated baseline.

### 5.8 Occurrence excess versus expression-magnitude excess

The supplied recurrence frequencies support occurrence-based calculations. If continuous signed differential-expression measurements are available, an additional centered quantity can be defined:

`Residual effect(d,c,g) = signed effect(d,c,g) − mean reference signed effect(c,g)`

A transcript that is frequently decreased can still display an unusually large drug-associated decrease. Binary occurrence centering has limited ability to detect this additional severity when the baseline frequency is already close to 100%.

ABI3BP in A-172 illustrates this ceiling effect: its downward occurrence offers little remaining dynamic range, even though its expression magnitude could still differ substantially among drugs.

Occurrence excess and continuous-effect excess should therefore be interpreted as complementary statistics when both are available. The supplied recurrence tables alone do not establish compound-specific effect magnitudes.

---

## 6. Lineage-Identity Suppression `[DMOD-LINEAGE]`

### 6.1 The empirical platform principle

Across all eight training lines, pharmacological perturbation recurrently decreases transcripts associated with differentiated cellular functions, established signaling states, extracellular interactions, specialized metabolism, or structural identity.

The affected genes differ substantially among lines. The shared phenomenon is the preferential vulnerability of the cell's established specialized programs rather than expression loss of one universal marker panel.

**Lineage-Identity Suppression is a program-level regularity with line-specific gene implementation.**

The observed decreases include both recognizable lineage-associated genes and other highly recurrent cell-line-conditioned responders. Inclusion in the empirical tables does not imply that every transcript is a canonical lineage marker or that its decrease is caused directly by loss of differentiation.

### 6.2 Comparative strength of the supplied anchors

| Cell line | Strongest supplied recurrent decrease | Frequency | Characteristic biological context |
|---|---|---:|---|
| A-172 | ABI3BP | 99% | Glial matrix and extracellular organization |
| A498 | GPX3 | 49% | Renal epithelial and metabolic specialization |
| BT-474 | CEACAM6 | 70% | Luminal epithelial and secretory identity |
| HCT15 | CADPS | 66% | Colorectal epithelial signaling and differentiation |
| HepG2/C3A | FERMT1 | 59% | Hepatocyte-like synthesis, transport, and cellular organization |
| LOX-IMVI | PHACTR1 | 76% | Melanoma structural and developmental programs |
| PANC-1 | GRIN2A | 37% | Poorly differentiated pancreatic cellular state |
| SW480 | APCDD1 | 52% | Intestinal differentiation and Wnt-associated identity |

The range between the strongest supplied anchors is 37–99%. This heterogeneity is itself important. A-172 displays near-universal repression of one particular transcript, whereas the supplied PANC-1 anchors are distributed across substantially lower recurrence frequencies.

The strength of a single anchor does not quantify the total strength of identity suppression across the transcriptome. The inventories below are empirical examples, not exhaustive lineage modules.

---

### 6.3 A-172 — glial matrix, guidance, and extracellular identity

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 99% | ABI3BP |
| 72% | FLT1 |
| 71% | SUCNR1, IL7R |
| 70% | DIRAS3 |
| 62% | LRRC17 |
| 58% | DGKG |
| 56% | PLXNA2 |
| 53% | CYTH3 |
| 52% | FMN2 |
| 39% | PXDN, SAMD9L |
| 35% | DCLK2 |
| 30% | COL5A1 |
| 23% | PODXL |

**Platform fingerprint.** A-172 contains the most extreme individual backdrop anchor in the supplied examples. ABI3BP ↓99% is accompanied by recurrent losses involving matrix organization, receptor-associated signaling, guidance, and structural regulation.

The combination of ABI3BP, PXDN, COL5A1, and PODXL supports an extracellular-organization component. PLXNA2 and DCLK2 extend the fingerprint toward guidance-associated identity. FLT1 and SUCNR1 illustrate the vulnerability of established receptor-associated outputs.

**Centering implication.** ABI3BP ↓ is primarily a source-line indicator in occurrence space. Its presence in multiple pharmacological classes is expected and should not be interpreted as evidence that those classes share a specific ABI3BP-directed mechanism. Conversely, preservation of this transcript is an unusual occurrence that warrants examination of the actual directional and expression evidence.

---

### 6.4 A498 — renal epithelial, extracellular, and metabolic identity

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 49% | GPX3 |
| 40% | PTH2R, MMP7 |
| 36% | KIRREL3 |
| 35% | GRIN2B |
| 34% | TSHZ2, ANPEP |
| 30% | PREX2 |
| 28% | RHEX |
| 26% | ALDH1A1 |
| 24% | ADAM12 |
| 22% | PXDN, PBX1, CADM1 |
| 21% | BNC2 |

**Platform fingerprint.** A498 shows distributed recurrence across extracellular enzymatic functions, epithelial specialization, cellular interactions, and metabolic activity. GPX3, ANPEP, MMP7, and ALDH1A1 are especially useful for recognizing this combination.

The GPX3 decrease is notable alongside the pan-Tahoe upward recurrence of GPX4. The two glutathione peroxidases occupy different physiological contexts; their empirical directions should not be merged into a uniform antioxidant-family prediction.

**Centering implication.** The strongest supplied A498 anchor occurs in approximately half of perturbations rather than approaching universality. A mechanism producing consistent GPX3 loss can consequently retain meaningful occurrence excess. The broader renal backdrop also remains distinguishable from generic hypoxia-associated transcription.

---

### 6.5 BT-474 — luminal epithelial and secretory identity

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 70% | CEACAM6 |
| 62% | RARRES1, AGR2 |
| 44% | KRT86 |
| 43% | IL1RAPL2 |
| 37% | ST8SIA6 |
| 36% | INPP4B |
| 35% | ACSS2, PBX1 |
| 33% | TTC6, FADS2 |
| 29% | CATSPERB |
| 25% | S100A9 |
| 21% | IGFBP5, TRPS1 |

**Platform fingerprint.** BT-474 exhibits a concentrated epithelial and secretory withdrawal signature. CEACAM6, AGR2, and RARRES1 are particularly recurrent, while KRT86, ST8SIA6, PBX1, and TRPS1 extend the identity-associated component. ACSS2 and FADS2 add a metabolic dimension.

The recurrence of AGR2 loss is informative because differentiated secretory investment can decline independently of acute ER quality-control activation. A BT-474 response may therefore contain reduced secretory identity alongside induction of selected stress-associated folding machinery.

**Centering implication.** CEACAM6 ↓70% and AGR2 ↓62% provide substantial background support. Their occurrence alone is insufficient to identify a specific receptor, kinase, or hormonal mechanism. Mechanism-associated preservation or coordinated induction of these normally vulnerable functions can be more discriminating than their conventional decrease.

---

### 6.6 HCT15 — colorectal signaling and epithelial differentiation

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 66% | CADPS |
| 55% | SERINC5 |
| 52% | RNF43 |
| 47% | FAT1 |
| 41% | EREG |
| 40% | PALD1 |
| 36% | ZNRF3 |
| 34% | RGS6 |
| 31% | RANBP17 |
| 27% | ARF4, PAQR5 |
| 25% | SH3BP4 |
| 21% | HOXB3 |

**Platform fingerprint.** HCT15 displays recurrent attenuation of epithelial signaling, membrane-associated functions, and Wnt-related feedback. RNF43 and ZNRF3 provide recognizable Wnt regulatory anchors, while EREG identifies a recurrent growth-factor-associated output.

CADPS and SERINC5 are among the strongest empirical HCT15 responders despite being less obvious choices for a conventional colorectal pharmacology signature. Their frequencies illustrate the importance of line-conditioned evidence beyond canonical pathway names.

**Centering implication.** RNF43 ↓52% or EREG ↓41% alone cannot establish selective Wnt or ERK inhibition. A mechanism-specific interpretation requires an excess over these appreciable baseline frequencies and concordant evidence from the relevant pharmacological program.

---

### 6.7 HepG2/C3A — hepatocyte-like synthesis, transport, and metabolism

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 59% | FERMT1 |
| 56% | ENKUR |
| 54% | SCN9A |
| 50% | APOA2 |
| 41% | ATP10A |
| 38% | EHBP1 |
| 33% | PLA2G2A |
| 32% | GMDS |
| 30% | DOK6, RAB3B |
| 28% | NPAS2 |
| 25% | SOX5 |
| 24% | MBNL3 |
| 23% | LYZ |
| 22% | FILIP1L |

**Platform fingerprint.** APOA2 ↓50% is a particularly informative anchor for withdrawal of specialized hepatocyte-like synthetic output. PLA2G2A, ATP10A, EHBP1, GMDS, and RAB3B extend the recurrent phenotype into lipid-associated physiology, membrane organization, processing, and trafficking.

FERMT1, ENKUR, and SCN9A demonstrate that the measured HepG2/C3A backdrop is broader than a conventional hepatic secreted-protein panel. Their empirical recurrence is stronger than that of several immediately recognizable lineage-associated functions.

**Centering implication.** APOA2 loss in half of perturbations is compatible with generalized synthetic withdrawal. A compound-associated disruption of lipid export or hepatocyte-like secretion becomes more distinctive when its relevant cargo and processing responses exceed this background or diverge from its ordinary direction.

---

### 6.8 LOX-IMVI — melanoma structural and developmental identity

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 76% | PHACTR1 |
| 65% | VEPH1, C2CD2 |
| 61% | MAP3K7CL |
| 58% | DSCAM, DNER |
| 56% | SAMD3 |
| 54% | ANK3 |
| 53% | NTM, KCNQ3 |
| 48% | RFX8 |
| 44% | PTCHD4 |
| 39% | MME, LSAMP, PTPRD |

**Platform fingerprint.** LOX-IMVI has an unusually dense set of high-frequency downward anchors. Ten of the supplied transcripts recur at or above 53% downward frequency.

PHACTR1, ANK3, DSCAM, DNER, NTM, and LSAMP collectively support a structural, adhesion, and developmental-guidance component. The observed signature emphasizes retained neural-crest-associated and cellular-organization features rather than requiring a complete mature pigmentation program.

**Centering implication.** The density of frequent downward responders makes source-line correction especially important. A raw LOX-IMVI signature can appear highly coherent across unrelated compounds simply because multiple components of its established structural identity are repeatedly suppressed.

---

### 6.9 PANC-1 — poorly differentiated pancreatic cellular identity

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 37% | GRIN2A |
| 33% | FBXO27 |
| 28% | ZNF546 |
| 25% | THSD7A |
| 23% | NALCN |

**Platform fingerprint.** The supplied PANC-1 anchors are less concentrated than those of A-172, BT-474, or LOX-IMVI. GRIN2A and FBXO27 lead the available list, with THSD7A and NALCN providing additional cell-state-associated evidence.

This is consistent with a backdrop that should be interpreted through the retained poorly differentiated carcinoma state rather than presumed mature pancreatic secretory physiology. The five supplied examples do not establish the absence of additional recurrent programs.

**Centering implication.** Each supplied anchor has considerable headroom for positive occurrence excess. A repeated THSD7A decrease within a coherent mechanism class, for example, would potentially be more discriminating than its raw 25% backdrop alone suggests. Conversely, none of the supplied anchors approaches the near-obligate occurrence observed for A-172 ABI3BP.

---

### 6.10 SW480 — intestinal identity, Wnt-associated state, and adhesion

**Observed recurrent decreases**

| Frequency | Transcripts ↓ |
|---:|---|
| 52% | APCDD1 |
| 45% | PCDH9 |
| 44% | ANO1 |
| 40% | HS3ST5 |
| 38% | FOXQ1 |
| 31% | GRIK2, SHISA9 |
| 25% | DACH1 |
| 23% | SNTB1 |
| 20% | KCNH8 |

**Platform fingerprint.** APCDD1, FOXQ1, and DACH1 provide anchors for intestinal and differentiation-associated transcriptional remodeling. PCDH9, ANO1, and HS3ST5 extend the response toward adhesion, membrane physiology, and cell-surface organization.

The SW480 recurrence pattern differs substantially from HCT15 despite their shared colorectal origin. The strongest HCT15 anchors include CADPS, SERINC5, and RNF43, whereas the strongest SW480 anchors include APCDD1, PCDH9, and ANO1.

**Centering implication.** APCDD1 ↓52% is a routine SW480 observation as well as a biologically interpretable Wnt-associated output. Its presence must be evaluated relative to this background before attributing it to selective Wnt-pathway disruption.

---

## 7. Cross-line structure of identity suppression

### 7.1 Shared physiology does not imply interchangeable genes

The eight-line archive demonstrates that related biological functions can be withdrawn through substantially different transcript sets.

| Shared response dimension | Training-line examples |
|---|---|
| Extracellular and matrix organization | A-172: ABI3BP, PXDN, COL5A1; A498: MMP7, ADAM12, PXDN |
| Epithelial specialization | BT-474: CEACAM6, AGR2; A498: ANPEP, GPX3; SW480: ANO1, PCDH9 |
| Wnt-associated differentiation | HCT15: RNF43, ZNRF3; SW480: APCDD1, FOXQ1 |
| Guidance and developmental organization | A-172: PLXNA2, DCLK2; LOX-IMVI: DSCAM, DNER, NTM, LSAMP |
| Specialized synthetic investment | HepG2/C3A: APOA2, PLA2G2A; BT-474: AGR2, ACSS2, FADS2 |
| Cell-state-associated membrane functions | PANC-1: GRIN2A, NALCN; LOX-IMVI: KCNQ3; SW480: ANO1, KCNH8 |

These associations describe functional organization of the supplied recurrent decreases. They do not establish that all listed genes share a regulator or that each group is co-expressed in every record.

### 7.2 Same-tissue contrast: HCT15 versus SW480

The colorectal pair provides a particularly useful internal platform control.

| Feature | HCT15 | SW480 |
|---|---|---|
| Leading supplied decrease | CADPS 66% | APCDD1 52% |
| Wnt-associated anchors | RNF43 52%, ZNRF3 36% | APCDD1 52%, FOXQ1 38% |
| Structural or adhesion-associated response | FAT1 47% | PCDH9 45% |
| Additional distinctive responders | SERINC5 55%, EREG 41% | ANO1 44%, HS3ST5 40% |

The common biological dimension is attenuation of established colorectal epithelial and signaling functions. The individual implementation differs. Pooling these records into a single uncentered colorectal marker list would obscure the distinction between cell-line backdrop and drug-associated regulation.

### 7.3 Similar genes can carry different levels of source information

PXDN occurs among recurrent decreases in both A-172 and A498, at 39% and 22%, respectively. PBX1 occurs in BT-474 and A498, at 35% and 22%.

For the same observed decrease, the estimated positive occurrence excess therefore differs by source line:

| Gene ↓ | Source CL | Baseline recurrence | Approximate excess when observed |
|---|---|---:|---:|
| PXDN | A-172 | 39% | +0.61 |
| PXDN | A498 | 22% | +0.78 |
| PBX1 | BT-474 | 35% | +0.65 |
| PBX1 | A498 | 22% | +0.78 |

Even when the same transcript and direction recur in multiple lines, the amount of distinguishing information supplied by that observation is not necessarily identical.

---

## 8. Joint interpretation of dose, MoA excess, and backdrop

The most informative Tahoe archive representation retains separate evidence for exposure, pharmacological enrichment, and cellular recurrence.

| Evidence pattern | Platform interpretation |
|---|---|
| Same drug, same dose, same direction, positive source-centered excess across lines | Strong conserved pharmacological candidate |
| Same drug, same dose, high raw recurrence but negligible excess | Shared backdrop or saturated occurrence; limited discrimination from presence alone |
| Same drug, different doses, reproducible positive excess | Candidate concentration-robust pharmacological core |
| Excess concentrated at 5.0 µM | Candidate high-exposure component; dose and line effects require separation |
| High source-line recurrence across unrelated mechanisms | Cellular backdrop or identity-associated response |
| High pan-Tahoe recurrence but uneven source-line recurrence | Pooled tendency potentially driven by a subset of lines |
| Common downward backdrop selectively absent under one mechanism | Candidate preservation or attenuation of identity withdrawal |
| Opposite direction with reproducible mechanism-specific support | Candidate pharmacological reversal of the usual backdrop |

### 8.1 Why raw and centered signals must coexist

Consider an ordinary A-172 perturbation containing ABI3BP ↓, PPP1R15A ↑, and a collection of less frequent drug-characteristic outputs.

- **ABI3BP ↓** has exceptional A-172 backdrop support. Its presence supplies little positive occurrence excess.
- **PPP1R15A ↑** has substantial pan-Tahoe support. Its mechanism specificity depends on source-line recurrence and enrichment of the associated response.
- **Less frequent characteristic outputs** can supply high pharmacological discrimination when their directional agreement survives source-line centering and exposure matching.

A raw-frequency-only representation would overemphasize the first two categories when identifying the drug mechanism. A centered-excess-only representation would lose reliable components of the actual cellular phenotype.

The two representations are therefore complementary:

`Observed Tahoe response = recurrent cellular component + drug-associated deviation + context-dependent variation`

This expression is a conceptual decomposition, not a claim that independently thresholded DEG lists combine through exact linear addition.

### 8.2 Avoiding double counting

Pan-Tahoe recurrence, source-line recurrence, and lineage suppression are nested or overlapping descriptions of the same archive. They are not independent experimental replications.

For example, a transcript may simultaneously be:

- A frequent pooled Tahoe responder.
- A frequent responder in one source line.
- A member of that line's vulnerable identity program.
- A downstream effector of a particular pharmacological mechanism.

The first three observations may derive largely from the same underlying records. Positive source-centered mechanism excess supplies additional information about the fourth interpretation, while repeated matched-dose observations provide evidence of conservation.

The relevant distinction is between **multiple descriptions of the same recurrence** and **independent evidence that the drug changes the recurrence pattern**.

---

## 9. Tahoe-100M quantitative reference card

| Quantity | Reference value |
|---|---:|
| Drugs | 218 |
| Training cell lines | 8 |
| Perturbations | 1,744 |
| Practical active-response envelope | **600–1,100+ DEGs** |
| P10 / P25 | 407 / 546 |
| Median / mean | **707 / 789.4** |
| P75 / P90 | 941 / 1,169 |
| Observed maximum | 5,848 |
| 0.05 µM records | 40 (2.3%) |
| 0.5 µM records | 1,219 (69.9%) |
| 5.0 µM records | 485 (27.8%) |
| Same-dose centered cosine | **0.2378** |
| Cross-dose centered cosine | **0.1060** |
| Same-dose concordance advantage | **2.24×** |
| Leading pan-Tahoe increase | PPP1R15A ↑66% |
| Leading pan-Tahoe decrease | MT-ND1 ↓64% |
| Notable mitochondrial exception | MT-ND6 ↑43% |
| Strongest supplied line-conditioned decrease | A-172 ABI3BP ↓99% |
| Directional occurrence excess | Observed directional call minus source-CL recurrence |
| Mechanism occurrence excess | Within-line MoA frequency minus within-line reference frequency |

**Platform conclusion.** Tahoe-100M combines an intrinsically broad response distribution, a measurable concentration-dependent conservation advantage, widespread directional recurrence, and distinct cell-line-conditioned identity withdrawal. The pharmacologically distinguishing signal becomes clearer after source-CL centering; the full observed response becomes recoverable only when the recurrent cellular component is retained alongside it.
