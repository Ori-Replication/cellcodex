# Tri-snRNP Assembly, Spliceosome Activation and Catalysis

## Productive splicing as the limiting step

After intron recognition, productive splicing requires delivery of the U4/U6.U5 tri-snRNP, formation of the catalytic RNA architecture, two successive transesterification reactions and release of the ligated product. Failure at an obligatory transition reduces the supply of mature, export-competent mRNA.

The central distinction is between **insufficient competent particles**, **failure to activate an assembled particle** and **failure to complete exon ligation**. These lesions can all cause extensive RNA loss, but they have distinguishable expression neighborhoods and different balances between induction and repression.

Three consequences determine measured RNA direction:

- **Reduced mature transcript supply.** Intron retention, nuclear detention and degradation favor DOWN. Repeated processing requirements can increase vulnerability, but intron number and transcript length alone poorly predict sensitivity.
- **Accumulation of alternative RNA products.** Altered splice-site use, disrupted autoregulatory splicing and changes in RNA stability can increase measured abundance of selected processing factors. Retained precursors may also contribute to assay counts. Neither effect establishes increased production of functional protein.
- **Secondary loss of biosynthetic investment.** Replication, nucleotide synthesis and mitochondrial maintenance frequently contract in severe lesions, extending repression beyond direct splice substrates.

Obligatory components used across successive rounds of splicing can generate systemic responses involving thousands of transcripts. Conversely, a regulatory scaffold can alter many isoforms with little detectable change in total gene-level abundance. Calibrate breadth by the fraction of productive splicing capacity lost, using Core §§1–2.

For initial splice-site recognition, snRNP biogenesis and sequence-selective exon regulation, see `m27_splice_selection`. For degradation of aberrantly processed transcripts, see `m32_rna_fate`.

## Locate the blocked transition

| Transition | Molecular requirement | Consequence of failure |
|---|---|---|
| U6 stabilization and U4/U6 reassembly | Nuclear LSm2–8 ring, `SART3`-assisted recycling and U4/U6 duplex formation | Insufficient reusable U6-containing particles |
| U4/U6.U5 assembly | `PRPF3`, `PRPF4`, `PRPF31`, `SNU13`, `PPIH` and U5-associated interfaces involving `PRPF6` and `PRPF8` | Failure to deliver catalytic RNA and exon-positioning machinery together |
| Pre-B → B | `DDX23`-mediated 5′ splice-site handoff, phosphorylation-dependent integration and B-complex stabilization | Persistence of an incompletely integrated particle |
| B → activated B | `SNRNP200`-mediated U4/U6 unwinding, U4 release and stabilization of rearranged U6 | Failure to establish the U2/U6 catalytic architecture |
| Catalytic activation and branching | `DHX16`-dependent branch-region remodeling and recruitment of first-step factors | Failure to expose and position the branch nucleophile |
| Remodeling for exon ligation | `DHX38`-dependent rearrangement, `SLU7`, `PRPF18` and productive 3′ splice-site docking | Accumulation of partially reacted intermediates without ligated exons |
| Product release and recycling | `DHX8` and subsequent disassembly machinery | Impaired release of mature RNA and reduced reuse of spliceosomal components |

U4 initially sequesters U6 sequences needed for catalysis. Its removal permits U6 to engage U2 and the intron in an RNA-based catalytic center. U5 loop I retains and aligns the exons, while PRPF8 provides a central scaffold for the reacting RNA.

The branch adenosine 2′ hydroxyl attacks the 5′ splice site, forming a lariat intermediate and exposing the upstream exon's 3′ hydroxyl. After remodeling, that hydroxyl attacks the 3′ splice site to ligate the exons. ATP hydrolysis drives rearrangement, substrate checking and progression between states rather than supplying the chemical energy of transesterification. A remodeling defect can therefore prevent productive splicing despite correct initial substrate recognition.

## Shared consequences of severe major-spliceosome failure

Substantial loss of productive splicing often produces a **DOWN-dominated response with selective RNA-processing induction**. The strongest recurring features are more informative than a uniform prediction for all spliceosomal proteins.

| Response | Directional evidence and expansion neighborhood |
|---|---|
| **UP — RNA-processing adaptation** | Prioritize `RBM39`, `SAP18`, `PRPF3`, `RSRC2`, `RBM22`, `SON`, `SYF2`, `SF3B4`, `PRPF38B`, `PRPF39`, `ACIN1`, `SRRM1`, `CCNL1`. Extend where supported to `BCLAF1`, `BUD31`, `C9orf78`, `SMNDC1`, `SNW1`, `SREK1`, `USPL1`, `SARNP`, `RBM33`, `POLDIP3`. |
| **UP — associated adaptation** | `CCNB1IP1`, `EIF4A2`, `DAZAP2`, `PFDN1`, `SAT1`, with selective recruitment of `MED15`, `MED10`, `TAF7`, `DAD1`, `LAMTOR3`, `MTF2`, `PDRG1`, `SZRD1`, `TMBIM6`, `DGUOK`, `ATP6V0C`, `WDR83OS`. |
| **DOWN — replication and nucleotide demand** | `[MOD-E2F-REP]` and the nucleotide branch of `[MOD-ANAB]`. Particularly informative additional losses include `PRIM1`, `LIG1`, `CENPS`, `PRKDC`, `NTHL1`, `RNASEH2C`, `DDX1`, `SAC3D1`. |
| **DOWN — RNA maturation and biosynthetic support** | `PSMG4`, `BOP1`, `COMTD1`, `CSE1L`, `MYH10`, `TAF15`, with `HDLBP`, `THOC6`, `RBM3`, `NPM3`, `TAF9`, `EXOSC8`, `APEH`, `FUOM`, `GAMT`, `NT5DC2`, `PDXK`, `ABHD14B`, `ARL2` in compatible responses. |
| **DOWN — nuclear-encoded mitochondrial maintenance** | `MRPS16`, `MRPS25`, `TIMMDC1`, `ATP5F1D`, extending selectively to `NDUFS7`, `NDUFV1`, `MTCH2`, `SLC25A11`, `CISD3`, `ATP5MC1`, `NME4`. |

Several sign distinctions recur across this machinery:

- **Replication repression transfers more reliably than generalized mitotic repression.** Resolve `[MOD-G2M]` separately; selected cohesion and chromosome-associated transcripts can increase.
- **Nucleolar adaptation is internally mixed.** `TAF1D` can rise while `BOP1` falls. Neither establishes the direction of the cytosolic ribosomal families in `[MOD-RIBO]`.
- **Mitochondrial maintenance losses do not imply compensatory induction of mitochondrial-genome transcripts.** Their measured abundance can remain unchanged or decline.
- **Stress induction depends on the transition.** The `DDIT3`–`PPP1R15A` combination is more characteristic of some handoff and exon-ligation defects than of spliceosome failure generally. Resolve `[MOD-ISR]`, `[MOD-P53]` and reversible readouts such as `CBX5` using Core §5.

Processing-factor induction is an empirical RNA-abundance pattern. It can reflect altered RNA fate as well as transcriptional compensation, and it need not encompass every component of the affected particle.

## U6-associated LSm machinery and the PRPF assembly neighborhood

### Separate U6 support from cytoplasmic RNA turnover

The nuclear LSm2–8 ring binds the uridine-rich 3′ end of U6 snRNA, supports its stability and facilitates U4/U6 assembly and recycling. Its depletion can progressively restrict the number of competent tri-snRNPs available for productive splicing.

`LSM2` through `LSM7` also participate in the cytoplasmic LSm1–7 RNA-turnover complex. Use the distinguishing subunit and functional neighbors to resolve this dual membership:

- `LSM8` favors the nuclear U6-associated mechanism.
- `LSM1` favors cytoplasmic turnover and decapping-associated functions (`m32_rna_fate`).
- For shared subunits, concordance with U4/U6-associated PRPF perturbations supports an assembly defect; concordance with dedicated decay factors supports stabilization of turnover substrates. Both mechanisms can contribute.

The U4/U6 protein network includes PRPF3, PRPF4, PRPF31, SNU13 and the cyclophilin PPIH. PRPF6 helps connect U4/U6 to U5. Losses at these different interfaces can converge on the same limiting product: a competent tri-snRNP.

### HepG2: LSM6–PRPF31–PRPF4–PRPF3

HepG2 `LSM6`, `PRPF3` and `PRPF31` depletion each produced approximately **1,570–1,830 detected changes**. Their reciprocal similarities, together with `PRPF4`, establish a strong assembly-specific neighborhood.

The most informative pairwise anchors are:

| Perturbation pair | Shared UP | Shared DOWN |
|---|---|---|
| `LSM6`–`PRPF31` | `SF3A2`, `SNIP1`, `PUS3` | `DMAC2L` |
| `LSM6`–`PRPF3` | — | `ZDHHC16` |
| `PRPF3`–`PRPF31` | — | `ATP13A1` |

Preserve the target-specific responders within that neighborhood:

| HepG2 lesion | Additional preferentially UP | Additional preferentially DOWN |
|---|---|---|
| **`LSM6` — U6-associated ring** | `RALGDS`, `ALG9`, `LMBR1L`, `CMTR2`, `TRAPPC13`, `FOXN2`, `USPL1`, `SUPT3H`, `RBBP5` | `OCEL1`, `TCF7`, `MGAT2`, `VSIG10`, `ALDH16A1`, `CCNQ`, `MOGS`, `SVIP`, `TAF1B`, `ACTR1B` |
| **`PRPF3` — U4/U6 stabilization** | `IKZF5`, `ZNF587`, `SNRK`, `PRH1`, `NR2C2`, `TIMM23B`, `SLC15A4`, `TLE3`, `TRAPPC10`, `FBXO3`, `NECAP1`, `PILRB` | `DTL`, `SRBD1`, `DALRD3`, `PITRM1`, `SH3GLB2`, `ZNF318`, `FAM217B`, `RPRD2`, `IFI35`, `C2orf68` |
| **`PRPF31` — U4/U6 assembly** | `DBR1`, `ELL`, `MTMR9`, `AKAP10`, `RSBN1`, `NIPAL3`, `DEDD2`, `SAV1`, `VPS37B` | `PIGU`, `PPP4R1`, `TXNDC11`, `MTFR1`, `MED11`, `XXYLT1`, `FMR1`, `COPS7A`, `TEDC1`, `DUSP22` |

`DBR1` induction after `PRPF31` depletion is compatible with altered intron-processing or recycling demand, not evidence of increased lariat production. The mixed organelle responses are also informative: `ALG9` rises while `MGAT2` and `MOGS` fall after `LSM6` depletion, and `TIMM23B` rises despite other mitochondrial maintenance losses after `PRPF3` depletion.

### K562: LSM2 follows the assembly neighborhood

K562 `LSM2` depletion produced approximately **1,850 detected changes**, aligning most closely with `LSM6`, followed by `PRPF3` and `PRPF4`. This supports a substantial U6/tri-snRNP contribution despite LSM2's additional cytoplasmic role.

- **UP:** `RAB8B`, `UBXN2B`, `OPN3`, `TAF5L`, `ATG2A`, `LMBR1L`, `TSTD2`, `NEMP1`, `ELL`, `ANKRD13D`, `KLHL20`, `IGHMBP2`.
- **DOWN:** `AMDHD2`, `PRKD3`, `GINS4`, `TBL3`, `ING1`, `NAA40`, `MAPK12`, `CYB561D2`, `CCZ1`, `DARS2`, `LIG3`, `DBNL`.

`LMBR1L` and `ELL` provide limited continuity with the HepG2 assembly responses. `GINS4`, `DARS2` and `LIG3` also connect this lesion to downstream processing failure in K562 catalytic perturbations. The latter overlap does not displace the stronger LSM–PRPF assembly relationship.

## Stable B-complex integration and activation

### PRPF4B: phosphorylation-dependent recruitment

**`PRPF4B` (PRP4 kinase) is distinct from the structural U4/U6 protein `PRPF4`.** Phosphorylation of assembly components including PRPF6 and PRPF31 facilitates stable tri-snRNP incorporation. Kinase depletion can impair integration without reproducing structural particle loss.

A consequential `PRPF4B` lesion supports a broad, selective response with a moderate DOWN bias:

- **UP — integration and processing factors:** `RBM39`, `PRPF3`, `PPIH`, `PRPF38B`, `PRPF39`, `DDX46`, `SF3B1`, `SMNDC1`. Additional candidates include `FUS`, `BCLAF1`, `NKTR`, `RBM26`, `SARNP`, `SSU72`, `TAF12`, `WTAP`.
- **DOWN — replication and nuclear maintenance:** Selective `[MOD-E2F-REP]` contraction, particularly `TYMS` and `CDC45`, alongside `CENPM`, `CTPS1`, `EXOSC8`, `ZRANB2`, `TXNL4A`, `SAFB`, `NCAPG2`, `SPC24`, `ANAPC7`, `RNASEH2C`, `IPO4`, `RPS6KB2`, `TALDO1`.
- **DOWN — mitochondrial support:** `SLC25A3`, `SLC25A11`, `NDUFAF3`, `MRPS25`, `CISD3`, `FIS1`, `TRNT1`, `PPRC1`, `NDUFV1`, `LYRM7`, `GFER`, `DNAJC19`, `HTRA2`.

Important exceptions include **UP `TAF1D` and `UTP14A` alongside DOWN `NOP56`, `BOP1` and `TSR3`**. `PHGDH`, `HMGCS1` and `CBX5` can rise, while `MT-CO1` and `MT-CO2` can fall. The kinase's chromosome-associated functions do not establish comprehensive spindle repression, and its spliceosomal role does not imply generalized CLK or SR-protein induction.

### MFAP1-like preactivation scaffolds

Indispensable B-complex scaffolds can produce systemic, strongly DOWN-dominated responses, particularly when defective processing also compromises sister-chromatid cohesion.

The characteristic induction combines `PRPF38B`, `PRPF3`, `PRPF6`, `SON`, `SMNDC1`, `RBM39`, `RBM26`, `SRSF11`, `PNISR` and `SARNP`, with `SF3B4`, `SYF2`, `RBM22`, `JUNB` and `IER3` as additional candidates.

Prioritize extensive `[MOD-E2F-REP]` contraction across licensing, origin firing, fork progression and nucleotide supply, including `LIG1` and `IMPDH2`. Additional losses can involve:

- **Chromosome-associated functions:** `SPC24`, `KNTC1`, `CENPT`, `KIF15`, `KIF20B`, `MZT2B`, `TUBB4B`, `ANAPC7`.
- **Mitochondrial maintenance:** `MRPS7`, `MRPS18A`, `AURKAIP1`, `MTG1`, `DARS2`, `MRPS25`, `NDUFV1`, `ATP5PO`, `TBRG4`, `ABCB10`, `HSPD1`; `MT-CO3` may also decline.

A cohesion phenotype does not require repression of `FOXM1`, `PLK1`, `CDK1`, `TOP2A` or `BIRC5`. Direct chromosome-segregation defects belong to `m36_mitosis`.

### DDX23: U1 displacement and U6 handoff

DDX23, the human Prp28 homolog, promotes release of U1 from the recognized 5′ splice site and productive engagement of U6. This is a **late handoff defect**, not a failure of initial U1 recognition.

Severe `DDX23`-like defects support a particularly broad, DOWN-biased cascade with a distinctive stress component:

- **UP — processing:** `PRPF38B`, `PRPF39`, `PRPF3`, `PRPF6`, `RBM39`, `SON`, `SRRM1`, `ACIN1`, with `RSRC2`, `RBM22`, `SNW1`.
- **UP — stress:** `DDIT3`, `PPP1R15A`, `CEBPB`, with `IER2` and `IER3`. This combination supports evaluation of `[MOD-ISR]` more strongly than generic spliceosome failure does.
- **DOWN — replication and nuclear processing:** `[MOD-E2F-REP]`, particularly origin firing, DNA synthesis, `MCM6`, `MCM7` and replication-coupled chromatin maintenance, alongside `PRIM1`, `LIG1`, `PPM1G`, `THOC2`, `INTS1`, `SF3B3`, `MLH1`, `CENPS`.
- **DOWN — mitochondrial support:** `MRPL11`, `MRPL38`, `UQCRC1`, `SDHA`, `SURF1`, `IMMT`, `TXNRD2`, `SLC25A23`, `ABCB10`.

**`CDCA5`, `BIRC5` and `SHCBP1` can increase despite S-phase repression.** `HSPA8` can decrease without inducible heat shock. Neither uniform MCM repression nor induction of the entire early-recognition machinery follows from this lesion.

### U4/U6 unwinding and U5-scaffold failure

SNRNP200, the Brr2 helicase, subsequently unwinds U4/U6 under regulation by the U5-associated protein environment, including PRPF8 and EFTUD2. The activated particle must retain its reorganized RNA architecture despite release of U4-associated machinery.

Substantial loss of unwinding or central U5-scaffold function supports the severe productive-splicing prior. The `DDX23`-associated stress combination and chromosome-transcript inversions are not established consequences of every later activation defect.

## Catalytic activation and the DHX16–RBMX2–DDX41–CWC15 neighborhood

### Remodeling the branch region

Formation of the U2/U6 catalytic core is necessary but insufficient for branching. The branch adenosine must be repositioned from its protected assembly environment into the active center. DHX16, the human Prp2 homolog, drives this ATP-dependent transition with support from its G-patch partner GPKOW.

The RES complex, comprising RBMX2, BUD13 and SNIP1, associates with intron RNA and the assembled spliceosome before catalytic activation. Branch-region remodeling involves displacement or repositioning of these and other contacts. The PRPF19-associated network and factors including CWC15, RBM22 and RNF113A support activated-spliceosome organization. DDX41 also participates in spliceosomal RNA processing, although its precise contribution should not be equated with the defined ATPase reaction of DHX16.

These factors constitute an **empirical catalytic-maturation neighborhood, not a single stoichiometric complex**. Their expression similarities span establishment of a competent particle, catalytic remodeling and later reactions.

### DHX16-like first-step activation failure

Essential branch-region remodeling defects can produce a systemic, bidirectional response with modest DOWN predominance. Relative to structural assembly collapse, allow a substantial induction component, including selective nuclear and nucleolar adaptation.

- **UP — processing and remodeling:** `PRPF39`, `RBM39`, `SMNDC1`, `PRPF3`, `RBM26`, `SF3B1`, `SON`, `SRRM2`, `HNRNPDL`. Extend to `AQR`, `CLASRP`, `RSRP1`, `TCERG1`, `PNISR`, `CDK11A`, `USPL1` when supported.
- **UP — additional adaptation:** `PPP1R15A`, `WDR43`, `PES1`.
- **DOWN — replication:** `[MOD-E2F-REP]`, especially licensing, GINS-dependent initiation, `PRIM1`, `RFC4` and nucleotide supply.
- **DOWN — maturation and mitochondrial support:** `BOP1`, `NDUFB10`, `DLAT`, `ANTKMT`, `CHCHD5`, `TMEM160`, `TSPO`.

Where surveillance is engaged, selective `[MOD-P53]` recruitment can favor `GADD45A`, `ZMAT3`, `PLK2`, `PPM1D`, `PHLDA3`, `SESN1`, `SESN2`, `TRIAP1` and `AEN` without requiring `CDKN1A`, `MDM2` or `BAX`.

**`IER2`, `IER3`, `ZFP36` and `RHOB` can fall** rather than participate in an immediate-early response. This distinguishes the activation-helicase phenotype from several other severe spliceosomal lesions.

### HepG2: RBMX2 and intron-associated maturation

HepG2 `RBMX2` depletion produced approximately **1,600 detected changes** despite relatively low basal target expression. Its strongest mechanistically informative resemblance is to `DHX16`, with additional concordance with `GPKOW` and `WDR70`. The GPKOW relationship supports catalytic remodeling; WDR70 similarity is better interpreted as overlap in downstream nuclear and genome-maintenance consequences than as evidence of obligatory spliceosomal membership.

- **UP:** `QSOX2`, `SETD1A`, `MTRR`, `NUP35`, `PRDM4`, `KCTD9`, `BRMS1L`, `SNAPC1`, `ZDHHC17`, `ATG16L1`, `GABPB1`, `USPL1`.
- **DOWN:** `PDSS2`, `ATP13A1`, `FAHD2A`, `SH3GLB2`, `MCEE`, `D2HGDH`, `CAAP1`, `ROGDI`, `LMF2`, `ZDHHC16`, `TMEM177`, `TRIM14`.

`USPL1` induction and `ATP13A1`, `SH3GLB2`, `ZDHHC16` repression partially overlap HepG2 tri-snRNP responses. The combined **UP `QSOX2`–`SETD1A`–`MTRR`–`NUP35` and DOWN `PDSS2`–`FAHD2A`–`MCEE`–`D2HGDH`** pattern better distinguishes the RBMX2 branch. A generic sequence-selective RNA-binding protein signature would miss this relationship.

### Nonenzymatic catalytic cofactors

Loss of a cofactor that stabilizes a productive conformation can produce a more heavily DOWN-skewed response than loss of the remodeling ATPase itself.

- **UP:** Favor the shared processing response, particularly `RBM39`, `SON`, `PRPF3`, `SMNDC1`, `PNISR`, `RSRC2`, `RBM22`, `SRRM1`, `SNW1`, `ACIN1`, with `PPP1R15A` and `IER2`. Additional candidates include `RNPS1`, `SF3B4`, `PRPF38B`, `SREK1`, `C9orf78`, `DAZAP2`, `TAF1D`, `RPL22L1`.
- **DOWN:** Strong replication and nucleotide-synthesis contraction can extend to `LIG1`, `TOP2A`, `CDK6`, `CCNH`, `DYNC1H1`, `CNTRL`, `ADSL`, `COMTD1`, `MRPS21`, `ETFB`, `ELAC2`, `PMPCB`, `POLRMT`, `NDUFS1`, `UBA2`, `PAAF1`, `PSMD9`.

`PPP1R15A` induction need not be accompanied by `DDIT3`. The balance between adaptation and RNA loss depends on which interactions remain possible in the stalled particle.

### K562: DDX41 and CWC15

K562 `DDX41` and `CWC15` depletion produced approximately **2,300 and 1,940 detected changes**, respectively. Both resemble `DHX16` and `RNF113A` perturbations and show substantial continuity with the exon-ligation factor `SLU7`.

The most informative shared anchors are **UP `ZNF263`, `MTF1`, `NECAP1` and DOWN `ERCC5`**.

| K562 lesion | Additional preferentially UP | Additional preferentially DOWN |
|---|---|---|
| **`DDX41`** | `GMEB1`, `ZNF574`, `MYNN`, `ZNF3`, `RPUSD2`, `ZNF746`, `KTI12`, `IGHMBP2`, `PPP1R15B` | `STRN`, `CCHCR1`, `SLC12A2`, `ATP2C1`, `TRRAP`, `TMEM131L`, `CYB561D2`, `LIG3`, `S100PBP`, `TRAPPC8`, `UBQLN4` |
| **`CWC15`** | `INTS4`, `FLCN`, `WARS2`, `TRIM41`, `IFT52`, `CLP1`, `BTN2A1`, `CBLL1`, `BNIP1` | `DARS2`, `GINS4`, `AMDHD2`, `CPT2`, `MED25`, `IPO8`, `PRKD3`, `DGCR8`, `SACM1L`, `OSTF1`, `SENP1` |

**DDX41:** Selective zinc-finger and other nuclear regulatory transcripts rise alongside losses in transport, genome maintenance and cellular organization. `PPP1R15B` induction is not equivalent to the `PPP1R15A`–`DDIT3` stress combination. DDX41's additional roles in innate nucleic-acid sensing and hematopoiesis do not establish interferon induction; an immune interpretation requires independent evidence of signaling engagement.

**CWC15:** `INTS4` and `CLP1` rise while `DGCR8` and `IPO8` fall, demonstrating mixed effects on RNA-processing machinery. `WARS2` rises while `DARS2` falls, arguing against a uniform mitochondrial aminoacyl-tRNA synthetase response.

The overlap with K562 `LSM2` depletion identifies common downstream processing stress:

- `DDX41` shares **UP `IGHMBP2`** and **DOWN `CYB561D2`, `LIG3`**.
- `CWC15` shares **DOWN `AMDHD2`, `PRKD3`, `GINS4`, `DARS2`**.

These shared responders are valuable for recall, but the stronger relationships remain LSM2–LSM6–PRPF3 for assembly and DDX41–CWC15–DHX16 for catalytic maturation.

## Second-step remodeling and exon ligation

After branching, DHX38, the Prp16 homolog, drives rearrangement between catalytic conformations. SLU7 and PRPF18 help position the 3′ splice site for attack by the upstream exon, particularly when branch-to-3′ splice-site geometry makes docking demanding. Failure can leave the first reaction intact while abolishing production of complete mRNA.

A severe **`SLU7`-like exon-ligation defect** can produce one of the largest DOWN-dominated spliceosomal responses, especially when accompanied by genome-stability or cohesion defects. Thousands of measured changes are plausible.

| Component | Directional priorities |
|---|---|
| **UP — spliceosomal feedback** | `RBM39`, `SON`, `SRRM1`, `PRPF3`, `SNW1`, `SMNDC1`, `RBM22`, `RNPS1`, `SF3B4`, `SAP18`, notably `CLK1` and `CLK4` |
| **UP — stress and additional adaptation** | `DDIT3`, `PPP1R15A`, `BUD31`, `SF3B6`, `PNN`, `SNIP1`, `UHMK1`, `SNRPD2` |
| **DOWN — replication and nucleotide supply** | Extensive `[MOD-E2F-REP]` contraction, including origin firing, fork support and replication-coupled chromatin maintenance; `PRIM1`, `LIG1` and the purine, pyrimidine and one-carbon branches of `[MOD-ANAB]` |
| **DOWN — RNA processing and growth support** | `THOC2`, `SF3B3`, `ARL6IP4`, `ZRANB2`, `INTS1`, `EXOSC8`, `PRPF31`, `EIF4A3`, `DDX1`, `TAF15`, `PABPC1`, `HEATR1`, `UTP20`, `RRP1`, `IPO7`, `FKBP3`, `GSPT1`, `CCT6A`, `SLC7A5`, `SRM`, `PGLS` |
| **DOWN — division and genome maintenance** | `SMC2`, `HMMR`, `PTTG1`, `CDK6`, `HLTF`, `NUDT1`, `DNPH1`, `KIF2A`, `SEPTIN6`, `TOP2B`, `SMARCA4` |
| **DOWN — mitochondrial investment** | `MRPL17`, `MRPL27`, `MRPS15`, `AURKAIP1`, `MRPS6`, `POLRMT`, `LRPPRC`, `OXA1L`, `UQCRC1`, `MPC1`, `VDAC1`, `IMMT`, `PHB2`, `CLPP`, `HADHA`, `OPA1`, `HTRA2` |

Several exceptions distinguish late catalytic failure:

- **`PRPF3` can rise while `PRPF31` falls.** Earlier assembly components do not form a uniformly induced compensatory block.
- `CDCA5` can rise despite deficient functional cohesion.
- Aberrant processing of an SR regulator can destabilize its protein product without increasing total `SRSF3` RNA.
- `PCLAF`, `FEN1`, `DTL` and `CCNA2` are not obligatory members of the repressed branch. Similarly, `BTG1`, `ACIN1` and `PNISR` need independent support for induction.

Accumulation of defective RNA substrates does not establish transcriptional induction of downstream surveillance machinery.

## Multifunctional scaffolds, cyclophilins and phosphoregulators

### NKAP-like chromosome-associated scaffolds

NKAP combines RNA-processing functions with chromatin regulation and chromosome-associated activities. Substantial depletion can produce systemic, strongly DOWN-skewed responses in which processing failure is reinforced by genome-maintenance and structural defects.

- **UP:** `SON`, `RBM22`, `RBM39`, `PRPF3`, `RSRC2`, `SAP18`, `ATF4`, `JUN`, `IER2`, `IER3`, with `METTL16`, `RBM8A`, `RPL22L1`, `NOM1`, `TAF1D`.
- **DOWN — replication and genome maintenance:** `[MOD-E2F-REP]`, particularly `TYMS`, `MCM6`, `MCM7`, `CDC45`, `GINS2`, alongside `LIG1`, `BARD1`, `PRKDC`.
- **DOWN — chromatin and structural support:** `SMC4`, `CDK5RAP2`, `MZT2A`, `SMC6`, `CHD4`, `HUWE1`, `TTC3`, `TPR`, `MDN1`, `ARL6IP4`, `HDLBP`.
- **DOWN — mitochondrial support:** `MRPS16`, `AURKAIP1`, `NDUFA7`, `SLC25A11`, `FDX1`, `MTCH2`.
- **DOWN — trafficking and cellular architecture:** `AP2A1`, `AP2M1`, `TSG101`, `MVB12A`, `NBAS`, `YIF1B`, `PRKCSH`, `CNPY2`, `MACF1`, `SPTBN1`, `SEPTIN6`, `PKP4`, `MARCKSL1`.

`BIRC5` can rise despite the chromosome-alignment defect. In erythroid-capable K562, `FTL`, `PRDX2` and `BLVRB` can fall without establishing globin differentiation or NRF2 activation. `ATF4` and immediate-early induction need not extend to a complete ATF4–CHOP or heat-shock response.

### Spliceosomal cyclophilins

Cyclophilins participate in several spliceosomal states through protein interactions and, for some members, peptidyl-prolyl isomerization. The associated complex and additional functions determine the response. In particular, U4/U6-associated `PPIH` should not inherit the phenotype of a multifunctional growth-critical cyclophilin.

A **`PPIL2`-like lesion** combining spliceosome association with ubiquitin-dependent regulation can extend more strongly into both S phase and mitosis than the usual catalytic-splicing response.

- **DOWN — proliferation:** Favor concurrent `[MOD-E2F-REP]` and `[MOD-G2M]` contraction when supported, with particularly informative `RRM2`, `TK1`, `MCM7`, `TOP2A`, `CENPF`, `CCNB1`, `CDK1`, `MKI67`. Additional candidates include `PRIM1`, `RPA3`, `CDC27`, `POLD2`, `SMC2`, `BCCIP`, `CETN2`, `ODC1`.
- **DOWN — RNA processing:** `SF3B2`, `SNRPD2`, `SRSF2`, `SRSF3`, `SRSF7`. Repression of several SR factors is a meaningful departure from the common processing-factor induction pattern.
- **DOWN — mitochondrial support:** `NDUFS2`, `NDUFC2`, `MRPL19`, `MRPL15`, `VDAC3`, `MTX1`, `PRDX3`.
- **UP — conditional surveillance:** Where `[MOD-P53]` is engaged, favor `GADD45A`, `MDM2`, `ZMAT3`, `TP53I3`, `FDXR`; assess `KDM4B` independently.

In HepG2, diminished lipid investment can include DOWN `SREBF1`, `DGAT1`, `BSCL2`, `ACAA2`. Adherent-cell structural remodeling can reduce `ACTB`, `ACTN1` and `TLN1` without implying loss of hepatic identity or wholesale repression of differentiated secretory products.

Neither `UBE2C` repression nor `CLK1`, `DDIT3` or `PPP1R15A` induction is obligatory for this phenotype.

### Restricted maturation scaffolds and nuclear phosphoregulation

Reversible phosphorylation governs spliceosome assembly and catalytic progression. A regulator can control localization, substrate access or timing without determining global kinase or phosphatase activity. Loss of a nuclear PP1 regulator is therefore not equivalent to loss of a core catalytic spliceosomal protein.

| Lesion | Preferentially UP | Preferentially DOWN |
|---|---|---|
| **Restricted maturation scaffold** | Isolated `PFDN1`, `DAD1` | `PRKDC`, `XRCC5`, `SYNCRIP`, `ARL6IP4`; more extensive responses can include `CLTC`, `BAZ1B`, `FASN`, `HDLBP`, `XPO1`, `EIF5B`, `BUB1` |
| **Nuclear PP1-targeting defect** | Selective `HSPB1`, `CCNG1`; `SLC25A37` and `BLVRB` in compatible erythroid states | `CLSPN`, `U2SURP`, `TXNL4A`, `PPIH`, `BOP1`, `WDR18`, `DDX52`, occasionally `POLE4` |
| **PP1 maturation intermediate** | Possible `TYMS` | Isolated `SURF6`, `MRTO4`, `EIF4G1` |

An inhibitor annotation alone does not specify net holoenzyme activity or the phosphorylation state of individual spliceosomal substrates. Nuclear PP1-targeting defects often warrant a focal, occasionally moderate gene-level prediction. Nearly empty responses remain plausible when altered phosphorylation, particle dynamics or isoform distribution dominate.

## Choosing between overlapping expression neighborhoods

| Dominant defect | Most discriminating evidence |
|---|---|
| **U6 availability or tri-snRNP integrity** | LSM–PRPF concordance; use assembly-specific pairwise responders rather than presumed stabilization of cytoplasmic decay substrates. |
| **Stable recruitment or B-complex organization** | Distinguish `PRPF4B`-dependent integration from structural `PRPF4` loss and indispensable `MFAP1`-like scaffolds. |
| **U1 displacement and U6 handoff** | Strong DOWN bias with a plausible `DDIT3`–`PPP1R15A`–`CEBPB` component and selective chromosome-transcript enrichment. |
| **Branch-region remodeling** | `DHX16`-associated bidirectional adaptation, selective nucleolar induction and replication repression; immediate-early transcripts can fall. |
| **Activated-spliceosome scaffold failure** | DHX16–RBMX2–DDX41–CWC15 neighborhood, preserving the distinct HepG2 RBMX2 and K562 DDX41/CWC15 responder sets. |
| **Exon ligation** | Extensive nucleotide, RNA-processing and mitochondrial losses alongside selective CLK induction and opposing `PRPF3`/`PRPF31` directions. |
| **Multifunctional scaffold or cyclophilin** | Additional chromosome, structural or growth effects; distinguish NKAP-like immediate-early induction from PPIL2-like SR-factor repression. |
| **Restricted phosphoregulation** | Sparse total-RNA changes despite potentially consequential alterations in splicing dynamics. |

For archive transfer, preserve the distinction between **assembly supply, catalytic competence and successful exon ligation**. Shared loss of mature RNA explains convergence across these stages; the blocked transition and remaining particle functions explain which processing factors rise, which decline and how far the response propagates.
