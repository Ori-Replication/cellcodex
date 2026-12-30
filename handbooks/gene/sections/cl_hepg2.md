# HepG2 — Training Cell Line Reference (Replogle-Nadig)

## 1. Functional identity and driver-state boundaries

HepG2 is the training reference for **checkpoint-responsive, proliferating hepatic epithelium with substantial differentiated metabolic and secretory investment**. Its most informative response architecture combines strong proliferative withdrawal with selective maintenance or recruitment of organelle, trafficking and metabolic functions.

| Biological axis | HepG2 interpretation | Prediction consequence |
|---|---|---|
| TP53 surveillance | Generally functional p53 response, with frequent induction of multiple checkpoint outputs in training. | Strong reference for `[MOD-P53]` propagation after appropriate nucleolar, replication or damage lesions. |
| RB/E2F and late-cycle control | Extensive recurrent loss of replication and mitotic transcription is consistent with effective downstream growth restraint. | Sustained checkpoint responses can propagate deeply through `[MOD-E2F-REP]` and `[MOD-G2M]`, including chromatin and structural extensions. |
| Hepatic differentiation | Substantial lipid, redox, mitochondrial and specialized metabolic investment. | Metabolic compensation and differentiated-function loss can coexist with general `[MOD-ANAB]` contraction. |
| Secretory physiology | Substantial dependence on ER client maturation, membrane supply and intracellular transport. | ER and trafficking lesions can extend beyond `[MOD-ER-UPR]` into cargo routing, endosomal recovery and lysosomal maintenance. |
| Adherent epithelial organization | Expressed attachment, membrane-associated and cytoskeletal programs. | Structural remodeling can remain active while proliferation-associated structural transcripts decline. |

**Driver-genotype evidence boundary:** The supplied training records characterize functional checkpoint behavior but contain no variant-level driver annotations. They do not establish specific oncogenic alleles, copy-number alterations or the exact genotype of individual checkpoint components. Use the supported functional phenotype rather than assigning unverified driver mutations or interpreting recurrent transcriptional responses as genotype calls.

## 2. HepG2-specific response-scale calibration

**525 training perturbations** on Replogle-Nadig.

| DEG statistic | Total responding genes |
|---|---:|
| P10 | 29 |
| P25 | 112 |
| Median | 583 |
| P75 | 1,188 |
| P90 | 1,757 |
| Maximum | 3,194 |

HepG2 has a broader typical response than the pooled Replogle-Nadig reference in Core §1.3: its median is **583 versus 307**, and its upper quartile starts at **1,188 versus 969**. Its training maximum also establishes the platform's observed upper extreme.

- **Lower tail:** Approximately one quarter of perturbations remain around 112 DEGs or fewer. Hepatic metabolic complexity does not eliminate selective or buffered responses.
- **Central range:** The median already lies in the Core broad/systemic range. A consequential lesion that combines proliferative withdrawal with organelle adaptation can readily extend beyond the primary pathway.
- **Upper tail:** The upper decile begins at 1,757 DEGs. Comparable severe perturbations warrant examining extended chromatin, RNA-maintenance, structural and metabolic responses rather than concentrating recall exclusively in canonical checkpoint genes.

**Expression calibration:** No training target was classified as unexpressed at the supplied `<0.05` threshold. Consequently, HepG2 provides no empirical estimate for the response of unexpressed targets. The separately reported expressed-target median is 567 DEGs; retain it as reported rather than substituting it for the all-perturbation median of 583.

## 3. Dominant empirical response architecture

### 3.1 Proliferative contraction is the strongest recurrent directional feature

The 40 most recurrent DOWN genes occur in **58–72%** of training perturbations, compared with **37–53%** for the 40 most recurrent UP genes. This asymmetry concerns recurrence across perturbations, not the UP:DOWN ratio of an individual experiment.

The recurrent DOWN profile spans four connected layers:

1. `[MOD-E2F-REP]` — licensing, replisome function and nucleotide supply.
2. Replication-coupled chromatin assembly, methylation and nuclear organization.
3. `[MOD-G2M]` — late-cycle regulation, segregation and division machinery.
4. Proliferation-associated structural and biosynthetic investment.

The depth of the chromatin component is particularly informative: `NASP` is DOWN in 70% of runs, while the noncanonical extensions `HMGB1` and `DEK` are DOWN in 59% and 58%, respectively. HepG2 withdrawal frequently extends well beyond conventional cell-cycle markers.

### 3.2 Checkpoint induction is frequent but less universal than growth withdrawal

`[MOD-P53]` has strong empirical support across several output classes. `MDM2` is UP in 52% of perturbations, with the additional checkpoint-associated oxidoreductase `TP53I3` UP in 38%.

The difference between checkpoint and replication recurrence is consequential. For example, `MCM3` repression occurs in 70% of runs versus 52% for `MDM2` induction. From these marginal frequencies alone, approximately **at least 18%** of runs must contain the former without the latter. Thus, the HepG2 archive supports substantial replication withdrawal even outside the subset with detectable induction of this particular checkpoint readout.

For strong nucleolar lesions, HepG2 is especially informative about the combination of `[MOD-P53]` UP with replication, chromatin and late-cycle DOWN. For general biosynthetic failure, the contraction can be more reproducible than the precise upstream checkpoint signature.

### 3.3 Recycling and structural adaptation form a second recurrent UP axis

`[MOD-STRESS-AUTO]` is prominent across selective cargo handling, lysosomal function, ubiquitin-linked adaptation and trafficking. HepG2 also shows unusually frequent induction of structural and regulatory transcripts outside the canonical module vocabulary:

| Empirical neighborhood | Recurrent UP observations | Interpretation |
|---|---|---|
| Cytoskeletal and membrane organization | `DST` 53%, `RHOC` 50%, `SPTBN1` 46%, `MXRA7` 45%, `EHBP1` 39% | Attachment-associated remodeling and membrane–cytoskeleton organization can persist during growth withdrawal. |
| Regulatory and RNA-associated adaptation | `PNRC1` 52%, `FAM50A` 40%, `MBNL2` 39% | Useful empirical extensions when matched perturbations show coordinated regulatory remodeling. |
| Survival and stress accommodation | `BCL2L1` 49%, `CYSTM1` 41% | Compatible with adaptation among surviving cells; distinct from obligatory apoptotic commitment. |
| Redox, cofactor and metabolic maintenance | `ISCU` 43%, `GLRX` 42%, `GOT1` 39%, `POR` 37% | Candidate extensions for iron–sulfur maintenance, thiol handling, transamination or microsomal metabolism, according to the lesion. |

The structural split is especially characteristic. `DST` induction (53%) and `TUBA1B` repression (72%) must overlap in roughly at least one quarter of training perturbations, allowing for rounding. A single prediction can therefore legitimately contain **attachment-associated remodeling UP and proliferation-associated cytoskeletal investment DOWN**.

Other frequent observations, including `ISG15` UP (38%) and `POLD4` UP (37%), illustrate why the recurrent backdrop cannot be interpreted as a single unified program. The former does not establish a general interferon response; the latter can diverge from the dominant replication-contraction pattern.

## 4. HepG2-enriched response neighborhoods

The following candidates come from the supplied cell-line-specific recurrence profile. Percentages describe marginal frequency in HepG2, not differential enrichment effect sizes or measured within-module co-occurrence. The neighborhoods organize those observations by plausible function for archive-guided expansion.

### 4.1 UP — membrane routing, recycling and organelle maintenance

| Neighborhood | HepG2-enriched candidates (% UP) | Most informative context |
|---|---|---|
| ER–Golgi cargo routing and membrane contacts | `RAB1A` 30%, `CLN8` 28%, `VAPA` 26% | Secretory transport disruption, lysosomal enzyme delivery and membrane-contact remodeling. |
| Endosomal sorting and recycling | `PLEKHB2` 29%, `RNASEK` 28%, `DENND4A` 26%, `CHMP3` 25%, `RAB5C` 24% | Endosomal traffic, cargo recovery and membrane turnover. |
| Lysosomal capacity and acidification | `[MOD-STRESS-AUTO]` lysosomal branch, especially `LAMP1` 34%; additional `ATP6V0D1` 27% | Sustained disposal demand or compensatory endolysosomal maintenance. |
| Actomyosin and membrane-associated remodeling | `MYL12B` 34%, `NINJ1` 32%, `TWF2` 27%, `PPP1R16A` 26%, `PLEKHA1` 23% | Perturbations affecting cell architecture, membrane integrity or attachment-associated organization. |
| Mitochondrial energy and fatty-acid utilization | `HADHB` 30%, `NDUFS4` 29%, `COX6A1` 27% | Selective maintenance of fatty-acid oxidation or respiratory capacity despite reduced proliferative demand. |
| Specialized transport and detoxification | `SLC23A2` 25%, `EPHX1` 24% | Ascorbate transport or microsomal detoxification when relevant to hepatic substrate and redox handling. |
| Regulatory adaptation | `KDM6B` 27%, `NFIL3` 26%, `PDPK1` 26%, `SMAD5` 24%, `EI24` 22% | Matched evidence for chromatin, survival, differentiation or stress-associated regulatory remodeling. |

A particularly useful HepG2 distinction is **secretory production versus cargo recovery**. A lesion that reduces secretory output can still recruit endosomal sorting and lysosomal maintenance. Conversely, induction of the trafficking extensions above does not establish increased ER folding capacity. Resolve these candidates alongside, but independently from, `[MOD-ER-UPR]`.

### 4.2 DOWN — genome maintenance, RNA machinery and nuclear investment

| Neighborhood | HepG2-enriched candidates (% DOWN) | Most informative context |
|---|---|---|
| Centrosomal and division-associated organization | `TEDC1` 39%, `CEP192` 27% | Sustained loss of division-associated structural investment beyond `[MOD-G2M]`. |
| Cohesion and chromosome architecture | `RAD21` 34%, `PDS5B` 25% | Extended contraction of chromosome maintenance and segregation demand. |
| Replication-associated repair and DNA maintenance | `RBBP8` 31%, `MRE11` 30%, `RPA1` 30%, `APEX1` 29%, `XRCC5` 29%, `MDC1` 26% | Broad loss of proliferative genome-maintenance investment, including lesions with active damage signaling. |
| Histone handling and chromatin regulation | `NAP1L1` 30%, `CASP8AP2` 29%, `SUZ12` 29%, `BCL7C` 29%, `HMGXB4` 27% | Deep chromatin contraction accompanying replication withdrawal or altered nuclear biosynthesis. |
| RNA processing and nuclear RNA maintenance | `NUDT21` 33%, `ILF2` 31%, `SRSF1` 30%, `LSM8` 30%, `HNRNPA0` 26%, `EXOSC6` 25% | Extended loss of RNA-processing investment during broad growth or transcriptional contraction. |
| Mitochondrial transport and assembly | `SLC25A10` 36%, `FOXRED1` 27% | Selective decline in mitochondrial substrate transport or respiratory assembly investment. |
| ER and glycan-associated maintenance | `EMC9` 26%, `B4GAT1` 24% | Reduced membrane-protein maturation or differentiated glycan-associated investment. |

Two particularly frequent HepG2-enriched DOWN observations, `RTKN2` (41%) and `NRM` (37%), are useful archive comparison markers. Their recurrence is stronger than that of many mechanistically interpretable extensions, but the supplied data do not establish a common upstream regulator for them.

The DNA-maintenance neighborhood is a high-value extension for severe HepG2 withdrawal. Its repression is compatible with active surveillance: increased damage recognition at the protein-signaling level need not preserve transcriptional investment in the full repair apparatus.

## 5. Hepatic sign conflicts and lesion-specific interpretation

### Ribosome and nucleolar failure

HepG2 provides a strong example of checkpoint-responsive ribosome failure progressing into broad nuclear and proliferative contraction. After resolving `[MOD-RIBO]` and `[MOD-P53]`, examine the extended repair, cohesion, chromatin and RNA-maintenance neighborhoods in §4.2. These are important sources of additional DOWN recall when matched severe lesions exhibit sustained withdrawal.

The training `RPL6` comparison in Core §2.4 is the principal polarity control: HepG2 exhibits replication and mitotic repression where the contrasting checkpoint-impaired reference exhibits induction, despite nearly identical total DEG counts. The hepatic reference also supports a different checkpoint-associated mitochondrial and sterol response in that comparison.

### ER, glycosylation and trafficking failure

Hepatic secretory demand makes the relationship between `[MOD-ER-UPR]` and `[MOD-STRESS-AUTO]` especially informative. Distinguish three observable response components:

- **Luminal adaptation:** increased folding and disposal capacity when secretory clients accumulate.
- **Cargo-routing adaptation:** the HepG2-enriched ER–Golgi, endosomal and lysosomal extensions in §4.1.
- **Loss of differentiated production:** declining secretory or membrane-maintenance investment, potentially including the ER-associated DOWN extensions in §4.2.

A mixed response containing the second and third components is biologically coherent. Do not interpret a loss of secretory investment as evidence that intracellular cargo handling has become less demanding.

### Lipid, mitochondrial and redox remodeling

HepG2 recurrence supports **selective mitochondrial reallocation**, not a single organelle-wide direction. The UP neighborhood includes fatty-acid oxidation and respiratory components, while the DOWN neighborhood includes a mitochondrial dicarboxylate carrier and a respiratory assembly factor. These observations come from marginal profiles; they identify competing branches to resolve rather than proving simultaneous regulation.

For hepatic metabolic lesions, distinguish:

- Growth-associated lipid synthesis within `[MOD-ANAB]` from fatty-acid utilization represented by `HADHB`.
- Respiratory maintenance from substrate transport and respiratory-complex assembly.
- `[MOD-REDOX]` recruitment from specialized microsomal handling represented by `POR` and `EPHX1`.
- Checkpoint-associated mitochondrial transcription from independently regulated metabolic capacity.

`FABP5` repression in 59% of training runs anchors the frequent loss of growth-associated lipid investment. It does not establish uniform suppression of hepatic lipid metabolism or exclude compensatory sterol synthesis.

### RNA machinery and general transcription failure

The HepG2-enriched RNA-processing DOWN neighborhood makes this line informative for distinguishing a broad decline in nuclear investment from the primary consequences of an RNA-processing lesion. In matched severe responses, coordinated reductions across processing, chromatin and replication machinery support the former interpretation. Selective substrate accumulation or maturation failure can still produce a substantial opposite-direction primary response.

## 6. Cross-cell-line transfer boundaries

The directly observed HepG2 comparisons have complementary uses (Core §2.4).

| Training comparison | Shared targets | Median DEG ratio | Sign agreement on overlap | Mean cosine |
|---|---:|---:|---:|---:|
| HCT116 → HepG2 | 51 | 2.00 | 96.9% | 0.062 |
| HepG2 → K562 | 318 | 0.70 | 92.3% | 0.059 |

### HCT116 comparison — compatible surveillance, different detectable breadth

The strongest transferable feature is the checkpoint-responsive epithelial withdrawal architecture. Conserved proximal effects and coherent `[MOD-P53]`, `[MOD-E2F-REP]` and `[MOD-G2M]` directions have considerable value across these references. HepG2 offers a deeper empirical source for extended nuclear contraction, but its hepatic trafficking, lipid utilization and specialized detoxification responses require additional lineage support. The twofold median DEG ratio combines cellular and platform differences.

### K562 comparison — same platform, contrasting secondary states

The 318 shared targets provide the largest directly observed comparison involving HepG2. Its combination of 92.3% conditional sign agreement and very low whole-response similarity is particularly useful for separating conserved molecular consequences from divergent secondary programs.

The most important HepG2-specific transfer boundaries are:

- **Checkpoint:** retain HepG2 checkpoint-linked induction only where the corresponding surveillance route is functional.
- **Phase distribution:** HepG2's highly recurrent replication and late-cycle repression can be replaced by maintenance or enrichment in a different checkpoint and population state.
- **Metabolic specialization:** hepatic lipid, redox and secretory remodeling is distinct from lineage-specific iron, heme and differentiation demand.
- **Structural adaptation:** attachment-associated cytoskeletal remodeling is more transferable to a comparable adherent state than to suspension physiology.

There is no direct HepG2–HEK293T shared-target estimate in the supplied comparison set. The checkpoint contrast is biologically informative, but its quantitative transfer behavior is not established here.

## 7. What HepG2 contributes to the reference library

HepG2 is most valuable as an empirical reference for four separable features:

1. **Broad checkpoint-responsive withdrawal** reaching beyond canonical cell-cycle transcription into DNA maintenance, chromatin, centrosomal and nuclear RNA machinery.
2. **Concurrent recycling and structural adaptation** despite extensive loss of proliferation-associated investment.
3. **High-load secretory and membrane physiology** in which luminal folding, cargo routing and differentiated production can move independently.
4. **Branch-selective hepatic metabolic remodeling** in which mitochondrial maintenance, fatty-acid utilization, microsomal handling and growth-dependent anabolism need not share a sign.

Its characteristic broad response is therefore not simply a larger generic arrest signature. The distinctive predictive information lies in which nuclear functions contract, which maintenance functions persist or rise, and how hepatic organelle demand modifies the consequences of the primary lesion.
