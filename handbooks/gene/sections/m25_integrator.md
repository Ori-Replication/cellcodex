# Integrator-Mediated Attenuation and snRNA 3′ Processing

## Identify the transcriptional fate controlled by the affected subunit

Integrator couples RNA polymerase II (Pol II) transcription to nascent RNA cleavage, premature termination and productive RNA maturation. Its depletion can have opposite consequences at different substrates: **cleavage prevents transcript completion at attenuation-sensitive promoters but enables correct precursor formation at snRNA genes.** A third outcome arises when the depleted subunit also supports genome maintenance.

| Limiting function | Representative machinery | Primary consequence | Measured RNA response prior |
|---|---|---|---|
| Endonucleolytic cleavage | `INTS11`, `INTS9`, `INTS4` | Reduced cleavage-dependent termination and defective snRNA 3′-end formation | Mixed; potentially extensive **UP** where premature termination normally limits mature transcript production |
| Phosphatase-associated attenuation | `INTS6`, `INTS8`, Integrator-bound PP2A | Less opposition to phosphorylation-dependent productive transcription | Strongly **UP**-biased; several hundred responders are plausible, with broader derepression where supported |
| Auxiliary nucleic-acid recognition | `INTS10`–`INTS13`–`INTS14` | Impaired engagement or positioning at selected substrates | Usually moderate and mixed with an **UP** bias; approximately 100–200 responders in the reference pattern |
| Shared SOSS scaffolding | `INTS3` with NABP-family proteins and `INIP` | Compromised single-stranded DNA protection alongside transcriptional defects | Potentially **DOWN**-dominant across several hundred transcripts |
| Predominantly snRNA-specific recruitment or processing | Lesions disproportionately affecting snRNA loci | Extended precursors and reduced production of correctly processed snRNAs | Potentially focal or delayed mRNA response despite substantial processing failure |

For other structural subunits, identify which activity depends on the disrupted interface. Loss of substrate positioning with an intact catalytic core differs from destabilization of the cleavage or phosphatase machinery. The reference scales distinguish these outcomes; they do not bound the response (Core §1).

## Attenuation versus productive transcription

At an initiated, promoter-proximal Pol II complex, Integrator can favor premature termination over productive elongation through complementary activities:

- **Cleavage:** the metal-dependent `INTS11` endonuclease cleaves nascent RNA, supported by its catalytically inactive paralog `INTS9` and the `INTS4` scaffold.
- **Dephosphorylation:** Integrator-associated PP2A counteracts phosphorylation of Pol II and associated factors that favors productive elongation.
- **Substrate engagement:** auxiliary modules position Integrator on particular transcription complexes and nucleic-acid substrates.

At an attenuation-sensitive locus, loss of restraint can redirect initiation events that normally end prematurely into full-length RNA production. Favor **UP** where initiation is already appreciable, premature termination is frequent and downstream completion and processing remain effective. Rapid-turnover transcripts can reveal this shift particularly quickly.

Three distinctions determine which loci benefit:

1. **Initiation must already occur.** An accessible, basally transcribed developmental locus can respond without a lineage transition. A transcriptionally silent locus has little initiation to redirect.
2. **Readthrough must yield stable RNA.** Extended nascent transcription or increased polymerase occupancy can coexist with failed processing and lower mature RNA abundance.
3. **Enhancer transcription and coding-gene output are separate readouts.** Increased noncoding transcription does not establish induction of the nearest gene; loss of properly controlled termination can impair regulatory-element function.

Diverse induction can therefore arise without a single upstream mitogenic or stress signal. Conversely, attenuation failure alone supplies no reason to preferentially repress long transcripts. For primary defects in pause stability or long-range processivity, see `m24_elongation`.

## Cleavage-module loss and snRNA 3′-end formation

At Pol II-transcribed snRNA genes, promoter architecture, the Pol II C-terminal domain phosphorylation state and the downstream **3′ box** support specialized processing. Integrator cleaves upstream of the 3′ box to generate a precursor for subsequent end refinement. Relevant substrates include U1, U2, U4, U5 and the minor-spliceosome snRNAs U11, U12 and U4atac. Pol III-derived U6 and U6atac do not use this route.

| RNA species or readout | Expected consequence of impaired cleavage |
|---|---|
| 3′-extended precursors and downstream readthrough products | **UP** where detectable and sufficiently stable |
| Newly synthesized, correctly cleaved precursors | **DOWN** in production |
| Mature functional snRNA pool | Conditionally **DOWN** after depletion or dilution of pre-existing molecules |
| Total RNA assigned to the locus | Indeterminate when precursor accumulation competes with mature-product loss |

Aberrant precursors can be degraded or acquire noncanonical 3′ tails. Their enhanced recovery in a poly(A)-sensitive assay can coincide with **less** functional snRNA production. Conversely, stable, predominantly nonpolyadenylated mature snRNAs can buffer spliceosomal function while the primary processing defect remains poorly represented in measured RNA.

For `INTS4`, `INTS9` or `INTS11` depletion, adjudicate two effects separately:

- **Early attenuation relief:** favor increased mature RNA at susceptible promoters where completion remains productive.
- **Delayed snRNA limitation:** as functional pools decline, susceptible pre-mRNAs can undergo inefficient splicing, intron retention or loss of stable mature product. Favor a selective **DOWN** component where transcript architecture and the limiting snRNA support it.

Neither effect requires coordinated induction of snRNP protein genes. A cleavage lesion need not reproduce the phosphatase-loss response, particularly when it also compromises productive RNA maturation. For downstream snRNP assembly and splice-site susceptibility, see `m27_splice_selection`; for conventional mRNA cleavage and polyadenylation, see `m30_cleavage`.

## Phosphatase-associated attenuation loss: diverse induction

`INTS6` or `INTS8` depletion can impair PP2A recruitment or function within Integrator, allowing more initiated complexes to enter productive transcription. This is the strongest **UP** prior among the branches considered here. Apply it more cautiously to broadly deployed PP2A subunits whose non-Integrator functions may dominate.

### Priority response neighborhoods

| Direction | Interpretation | Candidates |
|---|---|---|
| **UP** | Inducible transcription and regulatory amplification | `JUNB`, `JUND`, `GADD45B`, `DUSP1`, `ATF3`, `IER2`, `RHOB`, `IER5` |
| **UP** | Growth regulation and transcriptional feedback | `CDKN1A`, `BTG1`, `SERTAD1`, `ID2`, `HEXIM1` |
| **UP** | Selective homeostatic and recycling responses | `MT1X`, `TXNIP`, `CEBPB`, `SQSTM1`, `MAP1LC3B`, `NEU1` |
| **DOWN** | Restricted mitochondrial adjustment | `PDHB`, `CYC1`, `UQCC2`, `MRPS21`, `SFXN2`, `MACROD1` |

`HEXIM1` **UP** is particularly informative: increased expression of a negative regulator of P-TEFb in the 7SK complex is consistent with feedback against excessive productive escape. `JUNB` and `JUND` induction can alter AP-1 composition without recapitulating a complete mitogen response. These neighborhoods can contain both attenuation-sensitive transcripts and secondary responders; membership does not establish direct cleavage.

### Extend through accessible loci

| Conditional **UP** branch | Candidate extensions |
|---|---|
| Small-RNA transcription and processing | `SNAPC5`, `SNRNP25`, `ZCRB1`, `RBM42` |
| Developmental and transcriptional regulation | `HOXA9`, `MAFB`, `CITED2`, `LMO4`, `DLL3` |
| Cell recognition and guidance | `PCDH9`, `SLIT2`, `SEMA3C`, `EFNB2`, `PLXNA3` |
| Neural-associated loci accessible in the HEK293T reference | `TUBB3`, `NEFM`, `NPTX2`, `HAP1`, `ATP1B2`, `NMB`, `CACNA1B`, `DLG2`, `TUBB2A` |
| Extracellular and cytoskeletal remodeling | `SERPINE2`, `TIMP3`, `CSRP2`, `MARCKSL1` |
| Cellular protection and selective redox adjustment | `FTL`, `CLU`, `SOD2`, `PRDX2`, `SELENOM` |
| Growth and chromatin regulation | `PHLDA2`, `CDKN1C`, `CDKN2B`, `H1-0`; selected late-cycle genes `CDC25B`, `SGO2`, `CENPE` |

In HEK293T, neural-associated induction need not imply neuronal differentiation. Likewise, co-induction of the regionally linked `PHLDA2` and `CDKN1C` does not establish loss of imprinting.

**Growth inhibitors and mitotic transcripts can rise together.** In HEK293T, compromised p53 and RB control weakens the link between `CDKN1A` induction and proliferative withdrawal. Establish `[MOD-P53]`, `[MOD-E2F-REP]` and `[MOD-G2M]` independently rather than overriding locus-specific increases. Selective decreases in `WDHD1`, `SRSF1`, `POP1` or `RPLP0` likewise do not establish global replication, processing or ribosome-production failure.

Keep the homeostatic response selective: `ATF3` alone does not establish `[MOD-ISR]`, `MT1X` does not predict `MT2A`, and individual recycling or protective transcripts do not establish full `[MOD-STRESS-AUTO]` or `[MOD-REDOX]` recruitment.

## Auxiliary recognition loss: selective derepression and mixed output

The `INTS10`–`INTS13`–`INTS14` module contributes to nucleic-acid engagement and substrate positioning. Its depletion can leave substantial cleavage and phosphatase activity intact at other loci. Expect a distinct combination of responses rather than a uniformly weaker version of phosphatase loss.

| Direction | Response neighborhood | Candidates |
|---|---|---|
| **UP** | Adhesion and actomyosin remodeling | `ITGAV`, `VASP`, `MYL12B`, `TMSB10`, `TUBA1A`, `LGALS1` |
| **UP** | Selective metallothionein response | `MT2A` |
| **DOWN** | Ferritin expression | `FTH1`, `FTL` |
| **DOWN** | Replication, chromatin and nuclear structure | `LIG1`, `HMGN2`, `LBR` |
| Conditional **UP** | Hepatic fatty-acid and organellar lipid handling | `ACADVL`, `ECH1`, `SCP2` |
| Lower-confidence **DOWN** | Lysosomal adjustment | `NEU1` |

**`MT2A` UP with `FTH1` and `FTL` DOWN** distinguishes this pattern from a coordinated increase in iron storage. Metallothionein and ferritin transcription report different aspects of metal handling. Both `FTL` and `NEU1` can reverse relative to phosphatase-associated attenuation loss.

In a hepatic metabolic context such as HepG2, increased mitochondrial and peroxisomal fatty-acid handling can coexist with reduced `LIG1` or `HMGN2`. Those decreases alone do not establish checkpoint activation or justify generalized oxidative-metabolism repression.

Do not import the `JUNB`–`DUSP1`–`HEXIM1` induction neighborhood, small-RNA-factor compensation or the `PDHB`–`CYC1`–`UQCC2` decreases from phosphatase loss without evidence of corresponding functional impairment. Reconsider the broader cleavage or attenuation phenotype if the auxiliary lesion substantially destabilizes that machinery.

## `INTS3` and SOSS: a DOWN-dominant scaffold exception

`INTS3` also scaffolds SOSS complexes containing `NABP1` or `NABP2` and `INIP`. These assemblies help protect exposed single-stranded DNA and support genome maintenance under replication stress. Loss of effective SOSS deployment can combine with transcriptional and processing defects to outweigh attenuation relief. The resulting response can show **extensive biosynthetic repression alongside selective compensatory induction**.

| Direction | Response neighborhood | Priority candidates |
|---|---|---|
| **UP** | Selected RNA-processing factors | `SNRPA1`, `DDX46`, `PRPF3`, `SON`, `RBM39` |
| **UP** | Residual attenuation relief | `IER2` |
| **DOWN** | Replication and transcriptional support | `TIPIN`, `VRK1`, `GTF2H3`, `CCNH` |
| **DOWN** | Nucleolar production and maturation | `POLR1B`, `UTP20`, `PUM3` |
| **DOWN** | Nucleotide and nucleoside metabolism | `PAICS`, `CMPK1`, `DNPH1` |
| **DOWN** | Mitochondrial energy production and maintenance | `ATP5F1B`, `ATP5PO`, `COQ9`, `ME2`, `TRAP1`, `NDUFV1` |
| **DOWN** | Selected RNA maturation, export and surveillance factors | `PRPF31`, `DDX42`, `PCID2`, `EWSR1`, `RBM3`, `PCF11`, `UPF3A` |

Three contrasts help resolve the extended response:

- **RNA processing:** `PRPF3` **UP** with `PRPF31` **DOWN** illustrates divergent regulation even within closely related spliceosomal machinery. `TAF8` and `TOX4` can rise where transcriptional compensation is evident, while `DIMT1` can decline. Isolated `IER2` induction does not convert this into a broad immediate-early response.
- **Genome maintenance and biosynthesis:** selective `TEN1` and `APEX1` **UP** can coexist with `MLH1` **DOWN**. The negative metabolic arm can extend to `ACLY`, `AHCY`, `MTOR` and, conditionally, `MAT2A`. Resolve further `[MOD-ANAB]` and `[MOD-RIBO]` contraction from coordinated evidence rather than extrapolating from `PAICS` or `POLR1B` alone.
- **Mitochondrial maintenance versus capacity:** `YME1L1` and `TMEM242` can rise despite declining respiratory investment. Further **DOWN** candidates include `CHCHD1`, `RBFA`, `REXO2`, `SDHAF2`, `ACO2` and `BOLA3`. This is a broader, compositionally distinct mitochondrial response from the selective decreases following phosphatase loss.

In K562, deficient p53 function and persistent BCR::ABL1 signaling permit substantial biosynthetic contraction without canonical `[MOD-P53]` induction or uniform `[MOD-E2F-REP]` and `[MOD-G2M]` repression. Increased repair demand does not fix repair-transcript polarity. Loss of scaffold-dependent NABP protein stability or recruitment likewise prescribes neither `NABP1` nor `NABP2` RNA direction.

Reserve this exception for a demonstrated shared SOSS function. Independent repair lesions belong to `m35_genome_repair`; other Integrator subunits do not acquire a genome-maintenance phenotype merely through association with `INTS3`.

## Choosing the closest functional reference

For an incompletely characterized Integrator lesion, prioritize archive comparisons that distinguish **which transcriptional fate changed**:

- **More initiated complexes yield mature RNA:** compare with phosphatase-associated attenuation loss, emphasizing diverse induction and `HEXIM1` feedback.
- **Fewer snRNAs acquire the correct 3′ end:** compare with cleavage-module lesions, separating precursor recovery from delayed mature-product limitation.
- **Only selected substrates lose Integrator engagement:** compare with auxiliary recognition defects, retaining the `MT2A`–ferritin polarity split and context-dependent lipid response.
- **Genome-maintenance capacity falls alongside transcriptional disruption:** compare with the `INTS3` scaffold exception, preserving mixed processing-factor signs and selective mitochondrial compensation.

When effects coexist, weigh their timing and the RNA species captured. Early promoter derepression can remain visible after snRNA limitation or biosynthetic withdrawal has begun to depress other transcripts. The resulting mixed signature need not represent an intermediate degree of attenuation loss.
