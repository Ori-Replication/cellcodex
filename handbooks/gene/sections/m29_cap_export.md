# Nuclear Capping, Cap-Binding Complex and TREX Export Licensing

A nascent Pol II transcript must acquire a protected 5′ end, recruit the appropriate cap-binding machinery and assemble a messenger ribonucleoprotein particle (mRNP) competent for export. **Making the cap, interpreting the cap and licensing the mRNP for export are separable functions.** Their disruption produces different substrate preferences, response scales and directional patterns.

| Interrupted step | Immediate defect | Distinctive RNA consequence |
|---|---|---|
| Guanosine-cap installation | Loss of the protective 5′–5′ linkage on newly synthesized RNA | Buffered depletion can produce a surprisingly focal response with selective relative enrichment. |
| Cap-guanosine N7 methylation | Inefficient recognition of an otherwise guanylylated 5′ end | Defective productive maturation and cap-dependent sorting across susceptible substrates. |
| Cap-proximal ribose methylation | Altered recognition of the first or second transcribed nucleotide | Potentially substantial functional defects with sparse changes in steady-state RNA. |
| Nuclear cap recognition and CBC–ARS2 routing | Incorrect partitioning of capped RNA among processing pathways | Bidirectional, substrate-selective changes, including enrichment of particular histone transcripts. |
| Central THO/TREX assembly | Impaired RNA packaging and export-adaptor recruitment | Potentially extensive RNA losses alongside selective accumulation of processing-intensive transcripts. |
| Accessory assembly or export-adaptor function | Reduced licensing efficiency for dependent mRNP populations | Cargo-selective retention or depletion, conditioned on alternative recruitment routes. |
| Shared export-receptor loading | Failure to establish receptor-bound, transport-competent mRNPs | Reduced cytoplasmic supply, potentially widespread despite limited initial whole-cell changes. |

## 1. Establishing the nuclear 5′ cap

### Initial cap installation: `RNGTT`

The bifunctional mammalian capping enzyme RNGTT is recruited early in transcription through interactions favored by the Ser5-phosphorylated Pol II C-terminal domain. It removes the terminal phosphate from nascent 5′-triphosphate RNA and transfers GMP through a covalent enzyme–guanylate intermediate, generating **GpppN**.

Loss of this reaction deprives newly synthesized RNA of both a protective structure and the substrate for subsequent cap modification. Residual capping activity and persistence of previously matured RNA can nevertheless preserve much of the measured transcript pool.

For a **buffered `RNGTT` perturbation**, the focal, UP-skewed profile of approximately 10–25 responding genes provides a useful reference:

- **Priority UP:** `SH3BGRL3`, `LGALS1`, `RNASET2`, `RPA3`.
- **Additional UP:** `IDH2`, `GSTK1`, `ATP5PD`.

Selective preservation or relative enrichment is a plausible explanation for these increases. The metabolic candidates are nuclear encoded and do not establish mitochondrial-genome induction. There is no comparably reliable shared DOWN program in this profile.

Do not substitute a productive-elongation failure signature (`m24_elongation`) for a buffered capping defect. In particular, preferential depletion of short-lived growth transcripts or widespread replication-associated repression requires evidence that productive RNA supply has actually become limiting.

### Cap-guanosine methylation: `RNMT`–`RAMAC`

RNMT, stimulated by its activating subunit RAMAC (RAM/FAM103A1), methylates the cap guanosine at N7 to generate **m⁷GpppN**. The underlying 5′–5′ linkage can remain intact while canonical cap recognition becomes inefficient.

The principal consequence is therefore defective recruitment of cap-dependent maturation and sorting machinery. Assess how much N7-methyltransferase activity remains and which transcript populations depend most strongly on efficient cap recognition.

Neither the focal `RNGTT` responder set nor the substrate preferences of direct CBC–ARS2 depletion are established defaults for `RNMT` or `RAMAC`. Loss of the recognition mark and loss of a particular protein that interprets it interrupt different molecular interactions.

### Cap-proximal ribose methylation: `CMTR1` and `CMTR2`

CMTR1 methylates the 2′ hydroxyl of the first transcribed nucleotide, establishing cap 1 on an N7-methylated transcript. CMTR2 modifies the second nucleotide to yield cap 2. These reactions preserve the guanosine cap and are distinct from methylation of the cap-adjacent adenosine base or internal RNA modifications (`m32_rna_fate`).

For **`CMTR1` depletion**, a focal, mixed response of approximately 10–25 genes is a useful reference. The most informative selective predictions are **`RPL13A` and `RPS20` DOWN**. Their behavior does not establish contraction of `[MOD-RIBO]` and should not be transferred automatically to `CMTR2`.

Cap-1 deficiency can increase susceptibility to innate-immune restriction in an appropriate cellular environment. Altered recognition or translation of the affected RNA is distinct from induction of interferon transcription. In the absence of evidence for an active signaling response, retain the focal cap-modification interpretation.

## 2. Nuclear cap recognition and CBC–ARS2 substrate routing

### The cap as an assembly site

The canonical nuclear cap-binding complex (CBC) comprises **NCBP2/CBP20**, which directly recognizes the methylated cap, and **NCBP1/CBP80**, which stabilizes high-affinity binding and provides a protein-interaction scaffold. **SRRT/ARS2** associates with the CBC to organize alternative processing and sorting decisions.

The relevant routing branches include:

- Recruitment of maturation and export machinery to conventional mRNA precursors.
- Coordination of replication-dependent histone RNA maturation through interactions with FLASH/CASP8AP2 and associated processing machinery.
- Specialized trafficking of capped small-RNA precursors through partners such as PHAX.
- Recruitment of surveillance-associated adaptors such as ZC3H18 to RNAs that fail productive maturation.

Loss of NCBP2 compromises recognition at the cap itself. Loss of SRRT can preserve cap binding while disrupting the choice or timing of downstream interactions. Both lesions can reduce productive maturation of some substrates while increasing recovery of others.

For defects in histone RNA cleavage itself, see `m30_cleavage`; for destruction of surveillance substrates, see `m31_exosome`.

### HCT116: broad but substrate-selective CBC–ARS2 responses

HCT116 training perturbations support approximately **870 responding genes after `NCBP2` depletion and 980 after `SRRT` depletion**. These are substantial bidirectional responses even within the predominantly focal X-Atlas/Orion envelope. Much of their breadth comes from individually selective responders rather than a uniform growth or stress program.

The strongest common evidence is **selected histone-transcript enrichment, `CNBD2` UP and `GPC1` DOWN**. The histone paralogs and many additional responders differ between the two perturbations.

| Direction | `NCBP2` depletion | `SRRT` depletion |
|---|---|---|
| **Histone RNA UP** | `H2BC11`, `H2BC21`, `H2BC12` | `H2AC25` |
| **Shared UP** | `CNBD2` | `CNBD2` |
| **Shared DOWN** | `GPC1` | `GPC1` |
| Priority UP | `KLRC2`, `LAMA2`, `TEX14`, `SLC22A5`, `C1S` | `CLDND2`, `TK2`, `WWC3`, `VARS2`, `KHDC1L` |
| Additional UP | `GALNS`, `KCTD6`, `ADAT3` | `CDC42EP2`, `MGLL`, `GRB7`, `LNX2`, `TAF6L` |
| Priority DOWN | `SKAP1`, `ASS1`, `M1AP`, `MROH1`, `SH3YL1` | `LHPP`, `REEP6`, `RBM47`, `SAMD12`, `ITFG2` |
| Additional DOWN | `ALPK1`, `SLC17A5`, `TOX2`, `ST3GAL6`, `FGGY`, `WDR89` | `ZNF804A`, `SNX10`, `ZDHHC13`, `PPIC`, `ENOX2`, `STEAP1` |

The shared changes support a common routing defect without establishing that every responder is a direct CBC substrate. Preserve the distinction between the H2B-enriched `NCBP2` profile and the H2A-associated `SRRT` profile.

#### Why histone RNA can rise without increased replication

Replication-dependent histone transcripts are unusual capped Pol II products whose normal mature forms lack a conventional poly(A) tail. Defective maturation can change their nuclear residence, stability or recovery as alternative RNA species. In poly(A)-sensitive assays, increased recovery of aberrantly polyadenylated histone RNA is one plausible contributor. Gene-level measurements alone cannot identify the accumulated species.

**Histone RNA UP does not establish increased S-phase entry or increased histone protein supply.** Preserve selective histone enrichment even when independent evidence favors contraction of `[MOD-E2F-REP]`. Conversely, do not infer replication or mitotic activation from the histone signal, or extend it indiscriminately across histone families.

Interpret `GPC1` repression with similar specificity. It is a valuable shared negative responder in HCT116, not evidence of wholesale glypican or extracellular-matrix repression. Likewise, `LAMA2` and `C1S` enrichment after `NCBP2` loss does not establish generalized matrix remodeling, and `TK2` or `VARS2` enrichment after `SRRT` loss does not establish mitochondrial biogenesis.

### Extending the CBC model

**`NCBP1`:** Expect potential overlap with `NCBP2` because both are required for canonical CBC function. Loss of the larger interaction scaffold can additionally disrupt partner recruitment. Use the shared CBC–ARS2 observations as candidates while allowing different histone paralogs and peripheral responders.

**`NCBP3` and accessory routes:** Establish which mRNP populations rely on the affected interaction and how much canonical CBC activity remains. A selective defect in an alternative cap-associated route need not reproduce the broad `NCBP2` response.

## 3. THO/TREX assembly and export competence

The mammalian THO complex comprises `THOC1`, `THOC2`, `THOC3`, `THOC5`, `THOC6` and `THOC7`. The extended THOC2 scaffold organizes much of the assembly. Other components contribute to structural integrity, adaptor interactions and recruitment to particular transcript populations.

Within TREX, the ATP-dependent helicase DDX39B/UAP56, its related factor DDX39A/URH49 and adaptors including ALYREF/THOC4 coordinate RNA remodeling and packaging. ALYREF, THOC5 and other adaptors promote productive engagement of the **NXF1–NXT1** export receptor. Cap-associated interactions and processing history influence recruitment, but an intact cap alone does not confer export competence.

Three properties help identify sensitive transcripts:

- **Assembly burden:** Long, extensively processed RNAs can undergo prolonged nuclear residence when packaging is inefficient.
- **Adaptor dependence:** Intron-containing and intron-poor transcripts can rely on different recruitment routes. A lesion in one route may expose a restricted cargo population.
- **Replenishment demand:** Short-lived messages supporting continuous growth or biosynthesis can decline rapidly when productive cytoplasmic delivery falls.

The balance between retention and depletion depends strongly on which THO/TREX operation is interrupted.

### Extended scaffold failure: the `THOC2`-like profile

A consequential loss of the principal structural backbone supports a **broad, usually DOWN-skewed response**, with approximately 600–1,500 or more changes in a strongly resolved profile. The distinctive combination is selective enrichment of RNA-handling and processing-intensive transcripts alongside substantial replication and biosynthetic losses.

#### Selective RNA accumulation

| Candidate class | Favor UP |
|---|---|
| RNA processing and mRNP regulation | `SRSF6`, `SRSF10`, `RBM39`, `PNISR`, `BCLAF1`, `SON`, `DDX39A`, `PPIH`, `SRRT`, `ACIN1`, `UHMK1`, `CPEB4` |
| Long, extensively processed transcripts | `SPEN`, `ZNF292`, `HIVEP1`, `ANKRD11`, `REV3L`, `ASH1L`, `APC`, `CHD2` |
| Additional processing-intensive candidates | `SETD2`, `TRIP11`, `RBBP6`, `BOD1L1`, `GOLGA4`, `RESF1`, `ZNF644` |

These increases can reflect prolonged nuclear residence, selective preservation or transcriptional adaptation. Apply transcript length as a positive modifier only when the lesion compromises packaging and the assay recovers retained nuclear RNA. Length alone does not determine sign.

`SRRT` enrichment downstream of a THO scaffold lesion is particularly important to distinguish from direct `SRRT` depletion. Increased recovery of an RNA-processing factor's transcript does not demonstrate restoration of its processing activity.

#### Replication and biosynthetic contraction

Use the Core modules for the shared contraction programs, retaining the following THO-associated emphases and extensions:

| Branch | Directional interpretation |
|---|---|
| `[MOD-E2F-REP]` | Favor DOWN across replication licensing, fork execution and nucleotide supply. `RRM2`, `MCM2`, `MCM4`, `MCM6`, `GINS2` and `GINS4` are useful anchors; consider `RFC2` and `ENSA` among additional responders. |
| `[MOD-ANAB]` | Favor DOWN in serine synthesis, mitochondrial one-carbon metabolism and de novo purine synthesis. `PRPS1` can join this contraction; lipid investment is less uniformly affected. |
| `[MOD-RIBO]` | Emphasize nucleolar production and maturation DOWN rather than wholesale structural ribosomal repression. Additional candidates include `MYBBP1A`, `NHP2`, `RRP7A`, `DIMT1`, `NOC3L` and `CCDC86`. |
| Constitutive folding capacity | `HSP90AA1`, `HSP90AB1`, `HSPA8`, `HSPA9` and `HSPD1` can decline with biosynthetic investment. This is distinct from an inducible `[MOD-CYTO-FOLD]` response. |
| Nuclear-encoded mitochondrial machinery | Favor `MRPL12`, `MRPL15`, `MRPS12`, `TUFM` and `TSFM` DOWN. Supported extensions include `MRPS14`, `TFB1M`, `RPUSD3`, `UQCRFS1`, `SDHD`, `GCDH`, `COQ4` and `LYRM2`. |

RNA-processing transcripts remain heterogeneous. Despite enrichment of selected SR proteins and mRNP regulators, **`PRPF8`, `HNRNPH2`, `HNRNPA3`, `TARDBP`, `DDX46`, `INTS13`, `SSU72` and `ZNF326` can fall**. Additional negative candidates include `PUS7`, `TRMT1L`, `EEF1AKMT4` and `XPOT`. Do not assign a common compensatory sign to the processing machinery.

#### Two important polarity exceptions

**Late-cycle transcripts can rise despite replication-associated repression.** Preserve possible UP directions for `MKI67`, `NUSAP1`, `STMN1`, `ZWINT`, `PTTG1` and `TACC3`. The `THOC2`-like profile does not require complete `[MOD-G2M]` contraction or uniform repression of all licensing factors.

**Adaptive transcripts can diverge within nominally related stress programs.** `BTG1`, `GADD45A`, `PPP1R15A`, `KLF6`, `ZFP36L1` and `SAT1` can rise while `DDIT4`, `CEBPB`, `EIF4EBP1` and `TRIB3` fall. Preserve this mixed pattern when supported rather than completing `[MOD-P53]` or `[MOD-ISR]` from isolated positive markers.

### More selective THO assembly failure: the compact WD-repeat profile

A compact WD-repeat assembly defect can leave more of the extended packaging platform functional. The corresponding reference pattern involves **a few hundred changes**, concentrated in replication-associated chromatin maintenance, mRNP machinery and nuclear-encoded mitochondrial functions. Structural class alone does not establish this profile; the decisive question is how much complex integrity and adaptor recruitment survive.

| Branch | Characteristic DOWN candidates |
|---|---|
| Fork and chromatin maintenance | `TIMELESS`, `CDC45`, `MCM5`, `LIG1`, `POLD1`, `UHRF1`, `DNMT1`, `CDCA7`, `HMGN2`, `CENPK`, `CENPT` |
| RNA processing and export | `DDX39B`, `MCM3AP`, `PNISR`, `ARGLU1`, `SUGP2` |
| Respiratory machinery | `ATP5F1B`, `ATP5ME`, `PET100`, `UQCRH`, `COX8A`, `NDUFB7` |
| Mitochondrial translation | `MRPS21`, `MRPL40`, `MRPL12` |

When coherent, extend the mitochondrial decline to `NDUFS7`, `NDUFB3`, `NDUFA1`, `UQCRFS1`, `ATP5MF`, `LYRM7`, `HIGD2A`, `MTIF2`, `GFM1`, `MRPL33`, `MRPS24`, `GLRX5` and `ECI2`. These are nuclear-encoded messages. Their depletion is compatible with impaired nuclear mRNP production and reduced biosynthetic demand without a primary mitochondrial transcription defect.

Additional selective decreases can include `LSM7`, `SNRPG`, `SF3B5`, `ZRANB2`, `KRR1`, `RPL36AL`, `RPS29`, `TMA7`, `SRP9` and `CD320`.

The smaller positive branch favors **`SOD2`, `BNIP3L`, `NCOA4` and `LAMP2` UP**, with `APC` and `TRIP11` as additional candidates. Selective oxidative defense and recycling can coexist with declining respiratory investment. In K562, this combination does not independently establish erythroid differentiation or coordinated heme-synthesis induction.

### Discriminating the two THO profiles

| Readout | Extended scaffold failure | More selective assembly failure |
|---|---|---|
| `PNISR` | **UP** | **DOWN** |
| `ARGLU1`, `SUGP2` | No obligatory shared direction | Favor DOWN |
| DDX39 paralogs | `DDX39A` enrichment favored | `DDX39B` depletion favored |
| Long, processing-intensive RNAs | Substantial selective UP component | Limited enrichment |
| Replication-associated RNA | Broad loss of replication and precursor-supply programs | More selective fork and chromatin-maintenance losses |
| Mitochondrial RNA pattern | Part of widespread biosynthetic contraction | Prominent respiratory and mitochondrial translation losses |

For other THO components, use residual assembly integrity and the breadth of impaired adaptor recruitment to choose the closer reference. An intermediate phenotype can retain the mitochondrial and chromatin losses without acquiring the full long-transcript or RNA-handling enrichment of extended scaffold failure.

## 4. Export-adaptor and receptor loading

A defect in DDX39-dependent remodeling, ALYREF-mediated adaptor binding or NXF1–NXT1 recruitment can prevent productive export despite intact cap chemistry and CBC occupancy.

- **`DDX39B` and `DDX39A`:** Distinguish loss of shared remodeling capacity from paralog-selective cargo dependence. DDX39B also participates in early spliceosome assembly; where defective intron recognition is the dominant lesion, resolve that branch through `m27_splice_selection`.
- **`ALYREF` and other adaptors:** Alternative recruitment routes can maintain much of the export pool while leaving specific transcript populations underlicensed. Prioritize evidence of cargo dependence over a general THO scaffold signature.
- **`NXF1`–`NXT1` engagement:** A consequential loss of shared receptor-loading capacity can deprive the cytoplasm of a broad range of mRNAs and secondarily reduce replication and biosynthesis. Distinguish failure to load the receptor from a defect in physical passage through the nuclear pore (`m33_nuclear_transport`).

Neither HCT116 CBC-associated histone enrichment nor extensive `THOC2`-like long-transcript accumulation is obligatory at this stage. Both depend on which earlier processing or packaging decisions are disturbed.

### Resolving the measured RNA sign

The immediate consequence of failed licensing is redistribution of RNA, not necessarily loss of the whole-cell RNA pool. Where compartment-resolved evidence is available, use it to distinguish the competing mechanisms:

| Observed pattern | Interpretation |
|---|---|
| Nuclear UP, cytoplasmic DOWN | Impaired delivery or prolonged nuclear residence is strongly supported. |
| Whole-cell UP despite reduced productive output | Retained or incompletely matured RNA may accumulate faster than it is cleared. |
| Whole-cell and cytoplasmic DOWN | Failed maturation, nuclear destruction or insufficient replenishment can deplete the RNA pool; secondary demand contraction may contribute. |
| Minimal whole-cell change | Nuclear accumulation may offset cytoplasmic depletion despite a consequential export defect. |

For whole-cell predictions, the central question is **whether the affected RNA remains recoverable while awaiting export or is lost before it can replenish the cytoplasmic pool**. This distinction permits selective RNA accumulation, extensive biosynthetic repression and reduced functional mRNA delivery to coexist after the same licensing lesion.
