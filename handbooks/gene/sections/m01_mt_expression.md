# Mitochondrial Genome Expression and Translation

Mitochondrial genome expression supplies the 13 mtDNA-encoded polypeptides required for respiratory complexes I, III, IV and V. Loss of this capacity can produce three fundamentally different RNA phenotypes: **template or transcript deprivation, defective RNA maturation, and translational failure with preserved RNA production**.

Locate the earliest compromised step before assigning mitochondrial RNA direction. A polymerase, a precursor-cleavage enzyme and a mitoribosomal protein can all limit respiratory protein synthesis while producing sharply different measured RNA responses.

## Distinguishing the primary lesions

Human mtDNA encodes 13 proteins, 22 tRNAs and two rRNAs. Long, strand-specific polycistronic transcripts undergo cleavage, modification and stabilization to generate functional RNA molecules. Twelve protein-coding genes reside on the heavy strand; **`MT-ND6` is the sole light-strand protein-coding gene**. `MT-RNR1` and `MT-RNR2` supply the 12S and 16S rRNAs of the 28S and 39S mitoribosomal subunits, respectively.

| Limiting step | Primary mitochondrial RNA phenotype | Characteristic response scale and polarity |
|---|---|---|
| Template maintenance or transcription initiation | Coordinated depletion across much of the coding genome once RNA supply becomes limiting | Often focal and mitochondrial-dominated; persistent polymerase failure can recruit nuclear compensation |
| Transcription elongation | Extensive depletion with possible promoter-proximal escape | Focal to moderate; predominantly inductive nuclear component |
| Noncanonical precursor-junction release | Selective depletion interspersed with precursor accumulation | Usually focal, with restricted metabolic adaptation |
| Shared mitochondrial tRNA excision | Mixed coding-region polarity despite widespread maturation defects | Often moderate and repression-weighted when growth is affected |
| Mitochondrial tRNA charging or decoding | Preserved or selectively increased mitochondrial RNA | Often minimal to focal |
| 39S assembly or peptide synthesis | Message retention, accumulation or selective destabilization | Variable metabolic compensation and biosynthetic contraction |
| 28S assembly or mRNA engagement | Selective message loss, sometimes accompanied by accumulation elsewhere | Often compact and induction-weighted; stronger dependencies can propagate substantially |

These distinctions are more informative than membership in a respiratory complex. For a given coding region, measured RNA can include mature messages, incompletely processed precursors and degradation intermediates. **Loss of functional mature RNA can coexist with increased gene-level counts.** Conversely, loss of ribosome engagement can destabilize selected messages despite continued transcription.

Calibrate breadth using Core §1. Pre-existing mtDNA, mature RNA, assembled mitoribosomes and respiratory proteins can delay different stages of the response. A consequential mitochondrial lesion can remain transcriptionally focal, but sustained failure of a shared dependency can propagate well beyond the mitochondrial coding genome.

## mtDNA maintenance and transcription

### Nucleoid packaging and template availability

`TFAM` packages and protects mtDNA and participates in promoter-dependent initiation. `POLG` and `POLG2` support genome replication, `TWNK` unwinds the template, and `SSBP1` stabilizes exposed single-stranded DNA.

When depletion substantially reduces the number or accessibility of intact templates, favor **coordinated DOWN across the heavy-strand coding genes**, including `MT-CO1`. Extend to `MT-ND6` when whole-genome template loss compromises both strands.

Distinguish three routes to impaired genome function:

- **Template depletion:** Existing genomes initially remain transcriptionally competent after replication becomes inefficient. Progressive loss or dilution through cell division strengthens the prediction of widespread mtRNA depletion.
- **Altered nucleoid organization:** `TFAM` depletion can impair both packaging and initiation. The net RNA effect depends on the balance between residual promoter activity, DNA accessibility and genome maintenance.
- **Loss of sequence integrity:** Mutation or deletion accumulation can impair selected respiratory products without immediately reducing transcription across the remaining genome.

A packaging or maintenance defect can remain almost entirely mitochondrial at the RNA level. Nuclear respiratory compensation is not required to explain coordinated loss of mitochondrial messages.

### Promoter recognition and RNA polymerase activity

`POLRMT` synthesizes mitochondrial RNA, with `TFAM` and `TFB2M` supporting promoter engagement, DNA opening and productive initiation. `POLRMT` also contributes to replication-primer formation, so sustained catalytic failure can combine immediate transcript deprivation with subsequent template depletion.

**Substantial loss of polymerase activity on both strands provides the strongest basis for predicting all 13 mitochondrial protein-coding transcripts DOWN.** `MT-RNR1` and `MT-RNR2` are also exposed to reduced synthesis, but their measured response depends on assay capture and persistence of assembled particles.

Persistent polymerase failure can recruit selective serine and one-carbon adaptation even in the absence of a comprehensive `[MOD-ISR]` response. `NDUFAF3` and `TMEM242` are additional candidate increases where respiratory assembly compensation is supported; `MCM10` can decrease with emerging replication restraint. Neither branch requires coordinated remodeling of its entire parent pathway.

### Elongation and processivity

`TEFM` promotes processive elongation by `POLRMT` across sequence and RNA-structure barriers. Failure of elongation can spare initiation while reducing the probability that polymerase reaches more distal coding regions.

The heavy-strand coding order provides a positional prior:

`MT-ND1` → `MT-ND2` → `MT-CO1` → `MT-CO2` → `MT-ATP8`/`MT-ATP6` → `MT-CO3` → `MT-ND3` → `MT-ND4L`/`MT-ND4` → `MT-ND5` → `MT-CYB`

For consequential processivity loss:

- **Prioritize DOWN** across distal and intermediate coding regions, extending toward `MT-ND2` as impairment becomes more extensive.
- **Allow relative escape of `MT-ND1`**, which lies comparatively close to the heavy-strand promoters.
- Evaluate `MT-ND6` independently. Its depletion reflects impaired productive light-strand transcription, not its position in the heavy-strand series.

This is not a required monotonic gradient of mature RNA fold changes. Processing kinetics and message half-lives can obscure genomic distance.

The nuclear response can be modest and predominantly inductive despite extensive mitochondrial repression. Beyond the preferred metabolic responders below, compatible elongation-defect evidence supports selective increases in `SLC25A4`, `SLC25A5`, `SLC7A1`, `SLC38A2`, `FARS2` or `PGLS`, and occasional `GRPEL1` repression. This combination does not establish generalized carrier, synthetase or mitochondrial chaperone induction.

## Polycistronic RNA maturation and stability

### Shared tRNA excision

Many mitochondrial mRNAs and rRNAs are separated by embedded tRNAs. Excision of these structures releases neighboring RNA species, coupling tRNA maturation to production of functional messages and ribosomal RNAs.

Mitochondrial RNase P comprises `TRMT10C`, `HSD17B10` and the catalytic nuclease `PRORP`, which together support precursor-tRNA 5′ cleavage. Mitochondrial `ELAC2` activity processes tRNA 3′ ends.

A shared excision defect can limit respiratory protein synthesis twice: by preventing release of adjacent mRNAs or rRNAs and by reducing the supply of translation-competent tRNAs. For multifunctional `HSD17B10`, retain this RNA-processing mechanism when RNase P integrity is compromised rather than interpreting the lesion solely through its metabolic activity.

A useful **shared-excision response pattern** is:

| Direction | Priority coding regions | Interpretation |
|---|---|---|
| **DOWN** | `MT-CO2`, `MT-ND1`, `MT-ND4`, `MT-CYB` | Reduced release or stability of correctly processed RNA |
| **UP** | `MT-ATP6`, `MT-ATP8` | Relative preservation or accumulation of RNA containing the bicistronic ATP8/ATP6 unit |
| **Conditional UP** | `MT-ND2`, `MT-ND4L` | Precursor accumulation or altered regional stability |

The ATP8/ATP6–CO3 boundary is not a conventional tRNA-punctuated junction. Its distinct maturation requirements help explain why the ATP-associated coding regions can behave differently from messages strongly dependent on canonical tRNA excision. Neither `MT-CO1` nor `MT-CO3` should be forced downward on the basis of shared tRNA-processing failure alone.

`MT-ND4L` and `MT-ND4` illustrate a measurement exception: although they share a mature bicistronic transcript, regional degradation, precursor composition and assignment of reads to overlapping coding features can yield different gene-level responses. Opposite measured signs do not establish independent transcription.

When shared excision failure becomes growth limiting, the nuclear response can be more apparent in **selective `[MOD-E2F-REP]` and `[MOD-G2M]` contraction** than in extensive stress induction. `MCM2`, `GINS2`, `RFC2`, `ZWINT`, `SMC4` and `TUBA1B` are useful anchors for this pattern. Supported extensions include `VRK1`, `SAPCD2`, `USP1`, `EZH2`, `RRP1`, `EXOSC10` and `CCDC137` repression. `MTHFD2` can increase independently of this contraction.

### Noncanonical junction release

`FASTKD5` supports maturation of precursor regions involving `MT-CO1`, the ATP8/ATP6–CO3 boundary and the `MT-ND5`–`MT-CYB` region. Loss of this function produces a substrate-selective phenotype distinct from both polymerase failure and shared RNase P impairment.

For a compatible `FASTKD5`-like lesion, prioritize:

- **DOWN:** `MT-CO1`, `MT-CO3`, `MT-CYB`, `MT-ATP6`.
- **UP:** `MT-ND2`, `MT-ND3`, `MT-ND4L`, `MT-ND4`.
- **Conditional UP:** `MT-ND5`, particularly when impaired downstream cleavage permits persistence of an upstream-containing precursor.

The defining observation is **opposite polarity among regions derived from the same primary transcript**. A cleavage-dependent downstream message can be depleted while an upstream coding region persists in a longer-lived precursor. Increased `MT-ND` counts do not establish improved complex I synthesis, and not every increased region need be a direct cleavage substrate.

`MT-ATP8` need not follow `MT-ATP6` in gene-level measurements. `MT-ND1` and `MT-CO2` are weak positive predictions for this particular lesion. Nuclear compensation can remain restricted to a few metabolic and growth-restraint transcripts without measurable proliferative withdrawal.

### Terminal maturation, stabilization and turnover

| Function | Representative machinery | Directional implication |
|---|---|---|
| Polyadenylation and completion of incomplete stop codons | `MTPAP` | Transcript-specific changes in stability, translation competence and recovery in poly(A)-dependent assays |
| mRNA stabilization and productive handling | `LRPPRC`–`SLIRP` | Loss of dependent coding transcripts despite preserved templates and nascent transcription |
| RNA degradation and precursor clearance | `PNPT1`, `SUPV3L1`-associated turnover | Accumulation of susceptible precursors or aberrant RNAs, potentially alongside loss of functional products |

For stabilization defects, rank messages by substrate dependence rather than promoter distance. For terminal-maturation defects, reduced poly(A)-dependent recovery can exaggerate a decline in total RNA molecules. Do not extend an mRNA-specific stability phenotype to mitochondrial rRNAs or tRNAs without a corresponding maturation or protection defect.

## RNA modification and mitochondrial aminoacylation

### Identify the modified substrate

| Functional substrate | Representative machinery | Primary consequence |
|---|---|---|
| Precursor tRNA structure and modification coupled to excision | `TRMT10C`–`HSD17B10` | Combined tRNA modification and precursor-processing defects when complex function is compromised |
| tRNA wobble-base chemistry | `GTPBP3`, `MTO1`, `TRMU` | Impaired decoding by subsets of mitochondrial tRNAs |
| Mitochondrial tRNA-Met anticodon | `NSUN3`, `ALKBH1` | Impaired recognition of mitochondrial methionine codons |
| 12S rRNA | `TFB1M`, `METTL15` | Defective 28S maturation or decoding competence |
| 16S rRNA | `MRM1`, `MRM2`, `MRM3` | Defective 39S maturation or function |

A narrow tRNA-modification defect is closer to a charging or decoding lesion than to transcriptional failure. Codon-selective slowing, impaired fidelity or loss of particular tRNAs need not reduce the corresponding mitochondrial mRNAs.

For rRNA-modifying factors, distinguish loss of the chemical modification from loss of an assembly scaffold. Depletion of a protein required for particle maturation can have substantially greater consequences than loss of its catalytic activity alone.

**Do not conflate `TFB1M` and `TFB2M`.** The former principally supports small-subunit rRNA maturation; the latter supports transcription initiation.

### Mitochondrial tRNA charging

Mitochondria-specific aminoacyl-tRNA synthetases such as `FARS2`, `DARS2` and `LARS2` supply charged tRNAs to the elongating mitoribosome. Insufficient charging limits decoding without directly removing templates, inhibiting `POLRMT` or preventing precursor cleavage.

Favor a **minimal to focal response** when residual charging capacity buffers the affected tRNA pool. Selective accumulation of `MT-CYB`, `MT-ND5` or `MT-ND4L` is compatible with continued RNA production and altered turnover of poorly translated messages. Impaired synthesis of cytochrome oxidase proteins does not itself predict `MT-CO1` or `MT-CO3` RNA depletion.

Mitochondrial undercharging is compartmentally distinct from cytosolic uncharged-tRNA sensing (`m20_charging`). A restricted `PHGDH`/`DDIT4`/`TRIB3` induction pattern can occur without generalized cytosolic synthetase compensation or amino-acid transporter recruitment. Broader adaptation becomes more plausible when loss of charging persistently restricts translation across multiple mitochondrial products.

Shared CCA addition belongs to `m19_pol_iii_trna`; dual-compartment `RNASEH1` defects require the hybrid-processing analysis in `m35_genome_repair`.

## The 55S mitoribosome

The 28S small subunit engages and decodes mitochondrial messages; the 39S large subunit catalyzes peptide-bond formation and accommodates the nascent chain. Most mitochondrial messages have very short or absent 5′ untranslated regions and rely on specialized initiation mechanisms rather than cytosolic cap-dependent scanning.

When particle assembly or function fails, distinguish two competing RNA outcomes:

- **Retention or accumulation:** Transcription and processing continue while utilization and turnover change.
- **Selective destabilization:** Loss of productive engagement or RNA-protective interactions exposes susceptible messages to degradation.

Neither outcome implies coordinated repression of nuclear `MRPL` or `MRPS` transcripts. Cytosolic `[MOD-RIBO]` is a separate response requiring evidence that the lesion has altered broader translation investment.

### 39S assembly and peptide synthesis

Structural `MRPL` proteins, `DDX28`, `GTPBP10` and the `MTERF4`–`NSUN4` assembly pathway support formation of a functional large subunit around 16S rRNA. Peptide synthesis can become limiting while the small subunit continues to encounter mitochondrial messages.

**Resolve mitochondrial message fate first.**

| Supported state | Priority changes | Conditional extensions |
|---|---|---|
| Retention or accumulation | **UP:** `MT-ND1`, `MT-ND2`, `MT-ND3`, `MT-ND4L`, `MT-CYB` | `MT-ND4`, `MT-ND5`, `MT-ATP6`, `MT-ATP8`, `MT-CO3` |
| Selective destabilization | **DOWN:** `MT-CO1`, `MT-CO2`, `MT-ND5` | Additional messages with compatible same-target or assembly-stage evidence |

`MT-ND5` is particularly direction-sensitive. Do not impose a fixed partition in which complex I messages accumulate and cytochrome oxidase messages decline. A compact mitochondrial-only response remains plausible.

**Resolve nuclear adaptation and growth contraction separately.** Some large-subunit dependencies produce more pronounced nuclear metabolic compensation than mitochondrial RNA changes. Others preferentially reduce proliferative and biosynthetic investment.

When contraction is established, use `[MOD-E2F-REP]`, `[MOD-G2M]`, `[MOD-RIBO]` and `[MOD-ANAB]` for the shared programs. The following additional neighborhoods help distinguish a growth-limiting 39S response from a purely mitochondrial message defect:

| Branch | Selective DOWN candidates |
|---|---|
| Chromosome maintenance and division | `RAD51C`, `DEK`, `HMGB1`, `SKA2`, `TUBB2A`, `HAUS5` |
| Mitochondrial expression and biosynthetic support | `CHCHD1`, `SLIRP`, `MRPS24`, `TOMM5`, `TOMM6`, `NDUFAB1`, `SCO1`, `SLC25A6`, `HSPD1`, `TRAP1`, `GOT2` |
| Nuclear and nucleolar RNA production | `RRN3`, `BYSL`, `NOP16`, `PPAN`, `RRP1B`, `RPS19BP1`, `POLR3K` |
| RNA modification and cytosolic translation support | `NSUN2`, `THUMPD1`, `EIF2S2`, `YARS1`, `EPRS1` |
| Growth-associated carbon metabolism | `LDHA`, `PGAM1` |

`LDHA` and `PGAM1` can decrease with growth-associated transcription despite increased relative dependence on glycolytic ATP production. Likewise, declining mitochondrial chaperone transcripts can reflect reduced organelle investment rather than successful restoration of protein folding.

### 28S assembly and message engagement

Structural `MRPS` proteins, 12S rRNA maturation machinery and assembly factors such as `ERAL1` and `RBFA` establish a decoding-competent small subunit. Defects can compromise message recruitment or codon recognition before productive elongation begins.

**`MT-CO1` depletion is a leading candidate for selective engagement-associated destabilization.** Consider `MT-CO2` or `MT-CO3` decreases and, less consistently, `MT-ND3`. A mitochondrial response consisting of only one or a few depleted messages is plausible.

Preserved transcription can instead support accumulation of `MT-ND1`, `MT-ND2`, `MT-ND4L` or `MT-ND5`. `MT-ND6` can increase independently. Such changes can coexist with selective `MT-CO1` loss.

The nuclear component is often induction-weighted. More extensive adaptation can recruit `BCAT1` and `GCAT` alongside the metabolic response below. `LAMP2` and `GRN` are conditional candidates when organelle-quality-control demand recruits the lysosomal branch of `[MOD-STRESS-AUTO]`.

With consequential assembly failure, selective decreases in `CHCHD1`, `LARS2`, `NOL10`, `DIMT1`, `RPL22L1` and `NCAPG` can mark reduced mitochondrial translation support, nucleolar activity and proliferative capacity. These are not obligatory consequences of small-subunit loss.

### Initiation, elongation, termination and recycling

Assign translation factors according to the ribosomal state they disrupt.

| Interrupted step | Representative factors | Expected RNA consequence |
|---|---|---|
| Initiation | `MTIF2`, `MTIF3` | Closest to impaired 28S engagement; selective destabilization or retention depends on residual message binding |
| Aminoacyl-tRNA delivery, exchange and translocation | `TUFM`, `TSFM`, `GFM1` | Messages can remain ribosome-associated but poorly translated; favor preservation or selective accumulation unless destabilization is supported |
| Peptide release | `MTRF1L` | Stalled termination can restrict usable ribosomes without reducing RNA synthesis |
| Ribosome recycling | `MRRF`, `GFM2` | Failed particle reuse limits the effective ribosome pool despite continued transcript production |
| Message-selective activation | `TACO1` | Disproportionate loss of MT-CO1 protein synthesis does not establish `MT-CO1` RNA depletion or general mitoribosome failure |

An obligatory translation factor can have greater downstream leverage than a partially buffered structural dependency. Stalled or unavailable ribosomes nevertheless provide no direct evidence of template loss.

## Nuclear adaptation: lesion-specific directional priorities

Mitochondrial dysfunction can engage the OMA1–DELE1–HRI pathway, promoting eIF2α phosphorylation and preferential ATF4 translation. This provides a route into `[MOD-ISR]` distinct from cytosolic tRNA undercharging or direct depletion of ternary-complex machinery. The most informative RNA response is often a **selective combination of serine synthesis, mitochondrial one-carbon metabolism and growth restraint**, not the entire ISR.

Use the following induction neighborhoods to rank candidates when the corresponding adaptive response is supported:

| Primary lesion | Preferred nuclear UP candidates |
|---|---|
| Persistent mitochondrial polymerase failure | `PHGDH`, `PSAT1`, `SHMT2`, `MTHFD2`, `DDIT4`, `EIF4EBP1` |
| Transcription processivity failure | `PHGDH`, `PSPH`, `MTHFD2` |
| Noncanonical junction failure | `PHGDH`, `SHMT2`, `DDIT4` |
| Shared mitochondrial tRNA excision failure | `MTHFD2` |
| Mitochondrial aminoacylation failure | `PHGDH`, `DDIT4`, `TRIB3` |
| Adaptive 39S assembly response | `PHGDH`, `PSAT1`, `PSPH`, `SHMT2`, `MTHFD2`, `DDIT4`, `EIF4EBP1` |
| Adaptive 28S assembly response | `PHGDH`, `PSPH`, `MTHFD2`, `DDIT4`, `EIF4EBP1`; `PSAT1` and `SHMT2` with stronger coordination |

These differences are ranking evidence, not exclusive signatures. In particular, the processivity and noncanonical-junction patterns support incomplete serine-pathway recruitment, while shared excision failure can favor `MTHFD2` induction despite repression of proliferative machinery. Apply Core §5.2 where `[MOD-ISR]` competes with `[MOD-ANAB]` contraction.

Stronger mitoribosomal stress can recruit amino-acid transport, redox adaptation and sustained ISR feedback. Establish these branches independently through `[MOD-ISR]` and `[MOD-REDOX]`. `ATF4` RNA is not required for ATF4-dependent metabolic induction, and a selective `DDIT4` or `TRIB3` response does not establish terminal stress signaling.

### Training-reference distinctions

- **K562:** Large-subunit defects can support coordinated metabolic adaptation. Neither this response nor a mitochondrial elongation defect independently supports erythroid shutdown, globin repression or complete loss of S-phase transcription.
- **HepG2:** A weak small-subunit response can remain mitochondrial-dominated despite substantial basal metabolic investment. Selective `FADS1` repression after consequential shared RNA-processing failure is compatible with reduced anabolic demand, not sufficient evidence of wholesale hepatic lipid contraction.
- **HEK293T:** Large-subunit defects can yield compact mitochondrial or growth-associated responses. Selective `CDKN1A` or `BAX` induction is possible without establishing a coherent `[MOD-P53]` response.

Transfer these observations by mitochondrial dependence, adaptive signaling competence and growth state, not by cell-line identity.

For primary defects in imported protein delivery or membrane maintenance, use `m02_mt_import`; for direct respiratory execution, carbon oxidation or metabolite exchange, use `m03_mt_energy`. Their nuclear adaptations can converge with those described here, but they do not inherit the same mitochondrial RNA phenotype.

**Template deprivation reduces RNA supply; maturation failure redistributes RNA among functional and nonfunctional species; translation failure alters RNA utilization and stability.** Preserve that distinction even when all three lesions converge on the same nuclear metabolic response.
