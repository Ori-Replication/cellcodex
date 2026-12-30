# Replogle–Nadig CRISPRi Perturb-seq

## 1. The defining feature: deeply resolved downstream responses

The Replogle–Nadig training archive contains 1,306 perturbations across HepG2 and K562. Its essential-gene screen context makes it particularly informative about the **extended transcriptional consequences of machinery failure**, including responses well beyond the directly affected pathway.

Use the empirical distribution in Core §1.3. Three landmarks matter operationally:

- **307 DEGs is the median.** A response that would be relatively large on X-Atlas is ordinary within this archive.
- **969 DEGs marks the upper quartile.** Responses approaching a thousand genes are a substantial component of the training distribution, not exceptional outliers.
- **1,616 DEGs marks the upper decile.** Strongly propagating lesions can extend considerably beyond the conventional broad-response range, reaching 3,194 observed DEGs.

Conversely, the lower quartile ends at 60 DEGs. The platform resolves both highly selective perturbations and extensive cellular remodeling.

### Working interpretation for core machinery

For consequential depletion of an obligatory component, **300–1,500+ detectable changes is a realistic working range**. Where within or beyond that range the prediction belongs depends particularly on how much of the response extends into secondary cellular investment.

| Replogle–Nadig response architecture | Breadth implication |
|---|---|
| Selective loss of a client class or buffered assembly function | The lower training quartile remains plausible, even within an essential-gene screen. |
| Substantial primary regulon with limited redistribution of cellular state | Hundreds of responders can be explained by the affected machinery and its immediate adaptations alone. |
| Primary dysfunction plus coordinated changes in proliferation, biosynthesis or proteostasis | Several hundred to approximately 1,500 responders are plausible; secondary programs can account for much of the detectable membership. |
| Pervasive RNA consequences or extensive remodeling across several independently supported programs | Investigate the 1,500–3,000+ tail using comparable Replogle–Nadig records. |

The distinctive prediction risk here is **underestimating the number of measurable members within an already correctly identified response**. A mechanistically accurate account of ribosome failure, for example, can still miss most of the response if it represents proliferative withdrawal only through a few checkpoint and replication landmarks.

## 2. Read the platform backdrop asymmetrically

The pooled training recurrence profile has a recognizable structure: **DOWN is concentrated in coordinated proliferation and growth-associated investment; UP is distributed across several adaptive programs.**

The strongest recurrent DOWN transcript appears in 45% of training perturbations, versus 39% for the strongest UP transcript. At rank 40, recurrence remains 32% for DOWN but falls to 22% for UP. These marginal frequencies describe the pooled screen, not the fraction of genes that change together in any individual experiment.

### 2.1 DOWN: a deeply sampled proliferative neighborhood

The recurrent DOWN backdrop spans substantially more than DNA replication and canonical mitosis.

| Training backdrop | Recurrent frequency landmarks | Implication for a compatible broad response |
|---|---|---|
| `[MOD-E2F-REP]` | Leading nucleotide and replication readouts reach 42–43%; licensing, chromatin maintenance and replisome members remain prominent at 32–38%. | Investigate coordinated loss across replication-associated functions, including chromatin supply and nucleotide demand. |
| `[MOD-G2M]` | Late-cycle and extended proliferative-architecture members reach 37–40%; numerous structural members remain recurrent above 30%. | Nuclear organization, microtubule investment and chromosome-associated transcription can contribute substantial additional recall beyond spindle regulators. |
| `[MOD-ANAB]` | The leading lipid-associated DOWN readout reaches 45%, the highest frequency in either direction. | Examine growth-linked lipid investment alongside proliferative contraction, without treating one frequent lipid-associated transcript as evidence for the entire metabolic module. |
| `[MOD-ER-UPR]` maintenance contraction | Prominent ER-maintenance readouts recur at 34–37% DOWN. | Reduced secretory investment deserves explicit consideration in broad growth-suppressing responses, even when the initiating lesion lies outside the ER. |

A useful platform-specific extension is `DCTPP1` (33% DOWN), a nucleotide-pool maintenance candidate worth checking alongside a demonstrated nucleotide and replication contraction. `POLR3K` and `CCDC85B` (both 32% DOWN) illustrate a different category: recurrent peripheral transcripts whose inclusion benefits particularly from matched archive evidence rather than extrapolation from their annotations.

**Important distinction:** The prominence of `[MOD-E2F-REP]` and `[MOD-G2M]` in pooled DOWN frequencies makes their repression a common observed endpoint, not the default interpretation of every essential-gene perturbation. Replogle–Nadig also resolves large responses in which these programs are maintained or enriched. The same-target ribosomal contrast in Core §2.4 is especially relevant here.

### 2.2 UP: several partially overlapping adaptive neighborhoods

The recurrent UP profile has less of a single dominant transcriptional axis.

| Training backdrop | Recurrent frequency landmarks | Interpretation |
|---|---|---|
| `[MOD-STRESS-AUTO]` growth adaptation | Leading readouts recur at 36–39% UP. | A common component of substantial machinery perturbations; distinguish growth restraint from a specific checkpoint response. |
| `[MOD-STRESS-AUTO]` recycling and disposal | Leading lysosomal, ubiquitin-associated and cargo-handling readouts recur at 30–35% UP. | Selective recycling and turnover responses can contribute appreciable breadth without requiring uniform lysosomal expansion. |
| `[MOD-ISR]` | Prominent sustained-stress and feedback readouts recur at 26–33% UP. | The ISR is common enough to investigate carefully but insufficiently universal to explain the entire adaptive backdrop. |
| `[MOD-CYTO-FOLD]` and disposal-associated overlap | Selected quality-control readouts reach approximately 30% UP. | Determine whether the response extends into inducible folding machinery or remains restricted to handling and disposal. |

The archive also contains recurrent UP transcripts outside the shared module anchors. These are particularly useful when retrieving the extended membership of an empirically matched response:

- **Structural and signaling-associated:** `SH3BGRL3` (34%), `DST` (31%), `RHOC` (31%), `SPTBN1` (26%).
- **RNA and transcription-associated:** `PNRC1` (30%), `FAM50A` (25%), `AKAP8L` (23%), `MED10` (22%), `DRAP1` (22%).
- **Other recurrent adaptive candidates:** `POLD4` (28%), `TERF2IP` (26%), `BCL2L1` (25%), `RIOK3` (24%), `ISCU` (23%), `GLRX` (22%).

These groupings are retrieval aids, not inferred co-regulated complexes. In particular, recurrent `POLD4` induction need not track the dominant replication-DOWN backdrop. Likewise, `ISG15` appears among recurrent UP transcripts at 26%, making isolated induction relatively weak evidence for a complete interferon response in this archive.

## 3. Use recurrence to identify informative exceptions

High background prevalence changes how much information an archive hit supplies. In Replogle–Nadig, a shared growth-suppression transcript can recur across many mechanistically unrelated severe lesions. Its presence may establish response severity more readily than pathway identity.

When sufficient archive records are available, compare three groups:

1. **Mechanistically matched perturbations** affecting the same molecular bottleneck.
2. **Unrelated perturbations of comparable breadth** on Replogle–Nadig, preferably within the same training cell line.
3. **Perturbations affecting the same broad system through a different limiting step.**

Interpret signed recurrence against these backgrounds:

| Observation | Platform-specific inference |
|---|---|
| Frequent in matched lesions and equally frequent in unrelated broad responses | Likely a general severity or cellular-state correlate. Useful for completing an established secondary program. |
| Enriched among matched lesions relative to breadth-matched controls | Better candidate for the specific extended response, including transcripts absent from canonical pathway annotations. |
| Consistently opposite to the pooled platform tendency in matched lesions | Potentially informative mechanistic exception. Investigate before applying the predominant backdrop. |
| Recurrent primarily in one training cell line | Separate lineage, differentiated demand and checkpoint dependence from assay recurrence. |

Matching response breadth is especially valuable here. Comparing a thousand-DEG machinery lesion against the entire archive, including its many focal perturbations, can make ordinary components of broad responses look deceptively target-specific.

## 4. Expanding from X-Atlas/Orion evidence

### 4.1 The observed expansion is conditional, not tenfold

The pooled Replogle–Nadig median is approximately **10.2 times** the X-Atlas median. Shared-target comparisons show much smaller median differences: **1.56–2.65 times** across the available X-Atlas-to-Replogle–Nadig training transfers (Core §2.4).

This discrepancy is central to calibration. The pooled distributions describe different perturbation collections and biological contexts. Even the shared-target ratios combine platform and cell-state differences. Neither provides an isolated assay sensitivity correction.

Across those cross-platform comparisons, mean sign agreement on detected overlap is 94.4–96.9%, while mean cosine similarity is only 0.062–0.123. An X-Atlas record is therefore particularly useful as a **signed starting point**, but often incomplete as a description of the response landscape detectable on Replogle–Nadig.

### 4.2 Recover the missing breadth by response component

| X-Atlas evidence | Replogle–Nadig expansion strategy |
|---|---|
| Very few changes with a selective or buffered molecular mechanism | Retain a focal prior. Seek additional direct substrates rather than a systemic backdrop. |
| Sparse but coherent primary pathway response to an obligatory machinery lesion | Retrieve Replogle–Nadig functional neighbors to determine whether the same bottleneck commonly propagates beyond the visible X-Atlas core. |
| Clear replication or late-cycle contraction | Examine the extended neighborhoods of `[MOD-E2F-REP]` and `[MOD-G2M]`, including the structural and chromatin-associated components prominent in Replogle–Nadig. |
| Selective stress and recycling induction | Resolve which branches of `[MOD-ISR]`, `[MOD-STRESS-AUTO]` or `[MOD-CYTO-FOLD]` are represented in matched Replogle–Nadig lesions; recover their additional members separately. |
| Strong primary RNA-processing or stability phenotype | Expand first through the implicated transcript classes. A large Replogle–Nadig response may predominantly reflect additional measurable substrates rather than more stress pathways. |
| Already broad X-Atlas response with extensive downstream propagation | Consider an upper-quartile or upper-decile Replogle–Nadig response when comparable lesions support it. Investigate additional membership rather than assuming additional biological mechanisms. |

An X-Atlas record with 80 responders could correspond to a genuinely restricted response, a partially resolved multibranch response, or the visible core of an extensive machinery phenotype. Replogle–Nadig neighbors are most valuable for discriminating these possibilities.

### 4.3 Separate expansion from replacement

Cross-platform transfer can change both **how many genes are detected** and **which biological branches dominate**. Treat these as different operations.

- **Expansion:** Additional members of a conserved program become detectable. For example, an X-Atlas replication-contraction signal may extend into nucleotide supply and replication-coupled chromatin maintenance.
- **Replacement:** A checkpoint-dependent program visible in the source is weak or unavailable in the recipient, while a different adaptive or phase-associated program becomes prominent. The resulting prediction can be larger despite losing many source responders.
- **Polarity change:** A recipient population retains or accumulates late-cycle cells rather than withdrawing from proliferation. The extended Replogle–Nadig neighborhood may then amplify a direction opposite to that observed in the source.

The practical consequence is that **additional detectable breadth should be allocated after reconstructing the recipient's module states**, not before. Otherwise, the platform's extensive coverage can magnify a mistaken biological transfer across hundreds of genes.

## 5. Platform-specific stopping check

For a predicted Replogle–Nadig machinery response, identify which explanation best accounts for its final breadth:

- **Below 60 genes:** Is the restricted response supported by the molecular bottleneck or by comparable Replogle–Nadig lesions, rather than inherited solely from a sparse X-Atlas record?
- **Around 300 genes:** Has the prediction recovered the extended membership of the established programs, or merely reached the platform median with their best-known representatives?
- **Around 1,000 genes:** Does the breadth arise from demonstrable primary substrate coverage, substantial secondary remodeling, or both? Which portion is attributable only to the pooled backdrop?
- **Beyond 1,500 genes:** Do matched records support the extended directional membership, including exceptions to the dominant proliferation-DOWN tendency?

The strongest use of this archive is to recover **deep membership within the correct cellular response**. Its recurrent backdrop identifies where substantial recall often resides; its mechanistically matched perturbations establish when that breadth belongs in the prediction.
