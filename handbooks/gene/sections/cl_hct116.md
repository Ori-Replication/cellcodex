# HCT116 — Checkpoint-competent colorectal epithelium

## Functional background and genotype boundaries

HCT116 is a proliferating, adherent colorectal epithelial reference with generally functional p53–p21 surveillance and RB-linked proliferative restraint. Its most informative training phenotype is the combination of **readily detectable checkpoint induction, substantial capacity for replication-associated transcriptional withdrawal and a distinctive epithelial response outside the canonical checkpoint regulon**.

The supplied training records establish functional checkpoint behavior but do not provide driver-variant calls. Specific `KRAS`, `PIK3CA`, `CTNNB1`, `TP53` or mismatch-repair genotypes therefore remain unassigned in this training-only reference. In particular, recurrent repression of repair transcripts is evidence about the responding cellular state, not a genotype assay.

Three physiological features matter for prediction:

- **Active proliferative investment:** replication, chromatin assembly, genome maintenance and mitotic architecture provide a large repressible transcript population.
- **Competent growth restraint:** appropriate surveillance lesions can propagate beyond `[MOD-P53]` into coordinated `[MOD-E2F-REP]`, `[MOD-G2M]` and selected `[MOD-ANAB]` branches.
- **Adherent epithelial identity:** keratin, matrix-interaction, cell-surface and cytoskeletal remodeling transcripts provide additional response candidates that are poorly captured by a checkpoint-only model.

## Empirical response scale

**315 training perturbations · X-Atlas/Orion**

| P10 | P25 | Median | P75 | P90 | Maximum |
|---:|---:|---:|---:|---:|---:|
| 12 | 16 | 32 | 136 | 540 | 2,038 |

HCT116 has a pronounced separation between its routine response and upper tail. The median lies comfortably inside the Core focal range, whereas the upper decile reaches systemic scale. The largest observed response exceeds 2,000 genes.

| Target-expression stratum | Reported median DEGs |
|---|---:|
| Below 0.05 expression threshold, 5 targets | 12 |
| Expressed targets | 46 |

The low-expression estimate is based on only five targets. It supports a small-response prior for genuinely inactive functions, but cannot establish a precise expression threshold for functional dependence.

### Interpreting the HCT116 distribution

- **Around the median:** expect the detectable response to be dominated by proximal consequences or a small number of high-amplitude regulatory outputs. A partial checkpoint signature can be substantial relative to a 32-gene response.
- **Around the upper quartile:** the 136-gene reference point accommodates a resolved pathway response or the beginnings of coordinated proliferative withdrawal. Look especially for the distinction between checkpoint induction alone and checkpoint induction accompanied by replication repression.
- **At and beyond the upper decile:** 540 genes is the beginning of the observed upper tenth, not an exceptional maximum. When matched evidence supports systemic withdrawal, the HCT116-specific chromatin, repair and epithelial neighborhoods below become important sources of additional recall.

These quantiles describe the actual HCT116 perturbation mixture. They do not establish target-class-specific distributions.

## Empirical response neighborhoods

Percentages below are marginal recurrence across the 315 training perturbations. The line-specific lists identify comparatively characteristic candidates; the profile does not report their pairwise co-occurrence, conditional frequencies or effect sizes.

### 1. Surveillance induction has a recognizable HCT116 extension

`[MOD-P53]` is particularly prominent. Its leading recurrent outputs include `CDKN1A` UP in 25% of perturbations and `RPS27L` UP in 22%. The latter ranks above most conventional checkpoint markers in this line, reinforcing its value as a surveillance-associated readout rather than a generic `[MOD-RIBO]` member.

Beyond the Core module, prioritize the following extensions when the initiating lesion supports them:

| Additional UP candidates | HCT116 recurrence | Interpretation |
|---|---|---|
| `GDF15` | 21% | Particularly prominent stress-associated output; useful when surveillance or another compatible stress-transcription route is engaged. |
| `SFN`, `PLK2` | 11%, 10% | Additional checkpoint and cell-cycle-restraint candidates, especially in an epithelial context. |
| `CYFIP2` | 10% | Candidate extension of a coherent p53-associated response. |
| `TSC22D1`, `PNRC1` | 12%, 13% | Recurrent regulatory responders worth recovering from compatible archive neighbors; less specific for canonical surveillance. |

**The characteristic broad surveillance model is asymmetric:** a relatively compact induced checkpoint program can accompany a much larger repressed proliferative program. Do not estimate the size of the latter from the number of induced checkpoint transcripts alone.

`GDF15` is especially useful for HCT116 recall, but its recurrence does not distinguish p53-dependent signaling from other stress routes. Likewise, the presence of recurrent death-receptor outputs within `[MOD-P53]` does not establish an apoptotic endpoint.

### 2. An epithelial and adhesion-associated UP neighborhood

A conspicuous portion of HCT116-specific induction lies outside the shared stress modules. This is the principal lineage-conditioned extension to examine when perturbations change attachment, epithelial organization, extracellular interactions or the state of growth-arrested cells.

| Functional neighborhood | Additional recurrent UP candidates |
|---|---|
| Structural and calcium-associated remodeling | `FHL2` (17%), `S100A6` (17%), `S100A11` (14%), `KRT19` (13%) |
| Matrix engagement and cell-surface organization | `NT5E` (13%), `NRP1` (11%), `LAMB3` (11%), `ITGA3` (10%), `SDC4` (10%) |
| Signaling feedback and epithelial growth regulation | `DUSP4` (10%), `AREG` (9%), `EPS8L2` (9%) |
| Additional lineage-conditioned candidates | `ADIRF` (12%), `ABCC3` (9%), `SERPINB1` (9%), `RBP1` (9%), `C19ORF33` (9%) |

The first two neighborhoods are particularly useful for distinguishing an HCT116-like remodeling response from a purely generic arrest signature. `FHL2` and the S100 transcripts recur about as frequently as several major checkpoint outputs, making them empirically important even though they are not canonical checkpoint anchors.

Resolve three different explanations:

- **Structural remodeling:** coordinated changes in keratin, matrix-receptor and cytoskeletal organization support the epithelial neighborhood.
- **Growth-signaling feedback:** `DUSP4` and `AREG` are more informative when the lesion plausibly changes growth-factor signaling or its feedback. Their induction does not establish increased net proliferation.
- **Altered specialized expression:** transport, retinoid-associated and other lineage-conditioned outputs require more specific evidence than attachment alone.

The training profile supports recurrent induction of these genes, not a universal epithelial transition. It does not establish that they form one inseparable regulon or that their induction represents epithelial–mesenchymal transition.

### 3. Replication withdrawal extends deeply into chromatin and repair

The dominant recurrent DOWN population is organized around `[MOD-E2F-REP]` and `[MOD-G2M]`. Leading replication and structural readouts reach 17–18% recurrence. HCT116's particularly useful extension is the **depth of repression among replication-coupled chromatin, cohesion and genome-maintenance genes**.

| DOWN extension | Recurrent candidates beyond the Core anchors |
|---|---|
| Histone and chromatin investment | `H4C3` (15%), `H2AZ1` (14%), `H2AX` (12%), `H3C2` (9%), `WDR76` (9%) |
| Replication initiation and progression | `PRIM1` (14%), `GMNN` (12%), `FAM111B` (10%), `RECQL4` (9%) |
| Sister-chromatid cohesion and replication-associated chromatin maintenance | `ESCO2` (15%), `DSCC1` (11%), `TONSL` (10%), `MMS22L` (10%) |
| Repair and genome integrity | `COMMD4` (13%), `FANCA` (13%), `BRIP1` (12%), `NEIL3` (9%), `RAD54B` (9%) |
| Additional late-cycle machinery | `KIF18B` (10%) |

For a consequential checkpoint-mediated withdrawal, inspect these neighborhoods after resolving the Core replication and mitotic modules. A prediction that recovers licensing and spindle genes but overlooks the cohesion and replication-associated repair machinery may substantially underestimate HCT116's repressed response.

Several distinctions are especially important here:

- **`H2AX` RNA versus damage signaling:** its 12% recurrent DOWN frequency is compatible with declining chromatin investment. Increased damage-associated H2AX phosphorylation would not require increased `H2AX` RNA.
- **Repair capacity versus checkpoint engagement:** extensive repair-transcript repression can coexist with strong surveillance induction. In HCT116, the training recurrence supports considering proliferative withdrawal as an explanation for falling repair RNA even when the original lesion threatens DNA integrity.
- **Replication-dependent versus variant histones:** the profile contains both canonical histone and histone-variant transcripts. Resolve the latter through observed chromatin-state coupling rather than assigning every histone the same sign.
- **Cohesion versus mitotic occupancy:** `ESCO2` and `DSCC1` can track replication-associated investment. Their repression does not independently establish loss of the mitotic population.

### 4. Anabolic withdrawal is a substantial secondary branch

The serine-synthesis branch of `[MOD-ANAB]` is unusually visible among HCT116's most frequent repressions: `PHGDH` (15%) and `PSAT1` (14%). Lipogenic contraction is also represented by `SCD` (13%).

For a lesion producing sustained checkpoint-linked withdrawal, these frequencies support extending the prediction beyond replication and spindle genes into growth-dependent metabolic investment. The strongest case is a matched response showing coordinated loss of nucleotide demand, replication-associated transcription and serine synthesis.

HCT116-specific arbitration:

- **Serine synthesis:** the empirical DOWN tendency is valuable when withdrawal dominates. A demonstrated `[MOD-ISR]` remains a credible competing explanation for UP.
- **Lipid synthesis:** the observed lipogenic repression does not establish simultaneous sterol repression. Retain separate feedback decisions for those branches.
- **Specialized metabolic candidates:** `PCK2` DOWN (8%) and `PIR` DOWN (9%) are possible extensions when matched records show corresponding metabolic or redox remodeling, not general markers of arrest.

### 5. Recurrent exceptions outside the dominant architecture

Some characteristic HCT116 responses are poorly explained by the main surveillance–withdrawal model. They are most useful for discriminating between otherwise similar archive records.

| Observation | Prediction significance |
|---|---|
| `HSPA1B` DOWN (10%) | A meaningful counterexample to automatic `[MOD-CYTO-FOLD]` induction. Check whether reduced folding demand or loss of supporting transcription better explains the lesion. |
| `MT1E` DOWN (9%) | A line-specific counterweight to indiscriminate metal-defense induction under `[MOD-REDOX]`. |
| `RPL22L1` DOWN (12%) | A recurrent ribosome-associated exception worth checking separately from bulk `[MOD-RIBO]` polarity. |
| `CLU` and `NMU` DOWN (11% each), `KITLG` DOWN (10%) | Potential changes in specialized extracellular or growth-associated expression; distinguish them from the recurrent UP epithelial neighborhood. |
| `DYNC2I2` DOWN (12%), `SYNE2` DOWN (9%), `ARHGEF39` DOWN (8%) | Additional structural candidates when the perturbation supports cytoskeletal or nuclear-architecture remodeling. |

The coexistence of recurrent epithelial UP candidates and specialized extracellular DOWN candidates is a useful reminder that HCT116 remodeling is not equivalent to uniform expansion or contraction of all epithelial functions.

## HCT116-specific response models

Use the following distinctions to select the relevant parts of the empirical profile.

| Inferred state | Highest-value HCT116 evidence | Directional consequence |
|---|---|---|
| **Surveillance without established withdrawal** | Strong `[MOD-P53]` outputs with compatible `GDF15`, `SFN` or `PLK2` induction | Prioritize checkpoint-associated UP; the extended chromatin and repair DOWN neighborhood remains conditional. |
| **Surveillance with sustained proliferative withdrawal** | Checkpoint activation accompanied by loss of replication-associated transcription | Expand `[MOD-E2F-REP]` DOWN through cohesion, chromatin and genome maintenance; assess `[MOD-G2M]` and `[MOD-ANAB]` contraction. |
| **Epithelial adaptation accompanying growth restraint** | Supported changes in attachment, matrix interaction or structural organization | Add the coherent epithelial UP neighborhood alongside, rather than in place of, the proliferative DOWN response. |
| **Replication failure with retained S-phase occupancy** | Evidence of stalled progression rather than reduced entry | Preserve surveillance where appropriate, but reconsider the recurrent replication, histone and repair DOWN tendencies. |
| **Primary nutrient or proteostasis limitation** | Specific adaptive signaling stronger than the withdrawal explanation | Resolve `[MOD-ISR]`, `[MOD-CYTO-FOLD]` or `[MOD-ER-UPR]` first; HCT116's recurrent anabolic and chaperone repression may not apply. |

These are mechanistic interpretations of the marginal training backdrop, not measured clusters with known frequencies.

## Cross-cell-line transfer boundaries

The HCT116-origin comparisons in Core §2.4 are particularly informative because they separate same-platform transfer from transfer across assay environments.

| Recipient reference | Shared targets | Agreement on overlapping genes | Mean cosine | Most useful boundary |
|---|---:|---:|---:|---|
| HEK293T | 23 | 98.0% | 0.135 | Closest platform comparison, but canonical checkpoint propagation differs. |
| HepG2 | 51 | 96.9% | 0.062 | Retained surveillance and epithelial attachment offer biological overlap; differentiated metabolic and secretory demand differ. |
| K562 | 87 | 94.8% | 0.079 | Conserved proximal effects remain valuable despite major checkpoint, attachment and lineage differences. |

### What HCT116 contributes most reliably

- **Checkpoint-competent surveillance architecture:** an informative positive reference for whether an appropriate lesion can connect to p53–p21-mediated withdrawal. The extended replication and repair repression transfers best when downstream restraint and phase redistribution also match.
- **Replication-associated chromatin coupling:** the cohesion, histone and genome-maintenance extensions are useful candidates in other actively cycling populations undergoing comparable withdrawal, even when epithelial identity differs.
- **Adherent epithelial remodeling:** matrix-interaction and structural candidates become more transferable when the recipient shares the relevant expressed adhesion machinery. Their HCT116 recurrence alone provides little support in a different lineage.
- **A narrow-platform severity reference:** the training median DEG ratios outward from HCT116 are 1.13 to HEK293T, 2.00 to HepG2 and 1.56 to K562. The latter comparisons establish that a relatively compact HCT116 observation can correspond to a much more extensively resolved response elsewhere.

### What to reconstruct rather than inherit

**Checkpoint-impaired recipients:** the largest transfer risk is importing both HCT116's induced surveillance outputs and the downstream replication–chromatin contraction as a single conserved signature. Retain the proximal lesion while rebuilding those two layers independently.

**Different epithelial lineages:** `KRT19`, `LAMB3`, `ITGA3` and related remodeling candidates are more plausible transfers than a complete HCT116-specific signaling or specialized metabolic neighborhood. Similar attachment does not establish identical growth-factor feedback or differentiated output.

**Different proliferative distributions:** HCT116's recurrent DOWN landscape is especially sensitive to whether a population leaves the cycle or accumulates within it. The chromatin and repair extension is therefore less portable than its high recurrence might suggest for lesions that directly stall replication or mitosis.

**Central reference value:** HCT116 is most informative for predicting how a checkpoint-competent, actively cycling epithelial population can turn a specific molecular lesion into compact surveillance induction, extensive proliferative and chromatin repression, and selective epithelial remodeling. Its training profile provides unusually useful evidence for the membership of those secondary branches, while leaving their engagement dependent on the interrupted function.
