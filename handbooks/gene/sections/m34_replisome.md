# Origin Licensing, DNA Replication and Fork Execution

## Identify the interrupted transition and the surviving S-phase state

**Reduced DNA synthesis does not establish reduced replication-associated RNA.** A population that fails to enter S phase loses a different set of transcripts from one that accumulates in S phase with inefficient forks. A third outcome is progressive depletion of cycling cells after widespread fork destabilization.

| Interrupted step | Immediate limitation | Distinguishing RNA behavior |
|---|---|---|
| Partial origin licensing | Fewer dormant origins available to rescue slow replication | Often focal; little obligatory change in replication transcripts |
| Substantial origin recognition or loading failure | Too few initiation-competent origins | Selective `RRM2` loss and `BTG1` induction can precede broader withdrawal |
| Origin firing or active helicase progression | Licensed origins fail to activate, or established forks stall | Damage adaptation can coexist with incomplete suppression of S-phase transcription |
| Priming, clamp loading or polymerase progression | Inefficient extension despite continued initiation or unwinding | Selected E2F outputs can persist or rise while anabolic investment falls |
| Essential single-stranded DNA protection | Exposed DNA exceeds protective binding capacity across many forks | Extensive withdrawal or a split response retaining selected S-phase transcripts despite broad contraction |
| Isolated dNTP interconversion | Imbalance in a particular nucleotide pool | Often minimal unless substrate limitation propagates to active forks |

Resolve `[MOD-E2F-REP]` and `[MOD-G2M]` against the blocked transition. **Coordinated loss of licensing, initiation, nucleotide supply and replication-coupled chromatin transcripts** supports failure to enter or sustain S phase. **Retention or induction of selected E2F outputs alongside declining late-cycle and biosynthetic transcripts** favors persistent but unproductive S phase. These patterns support a population-state inference; neither directly measures fork progression.

Use `m35_genome_repair` for primary defects in checkpoint transmission, repair or telomere protection, and `m36_mitosis` for direct defects in mitotic execution.

## Origin recognition and helicase licensing

During G1, the origin recognition complex provides a platform for CDC6- and CDT1-dependent loading of inactive MCM2–7 double hexamers around double-stranded DNA. Cells normally license more origins than they fire. Partial depletion of a loading factor can therefore exhaust **dormant-origin reserve** before it appreciably restricts ordinary S-phase entry. The defect becomes more consequential when neighboring forks slow and alternative initiation sites are needed.

A buffered licensing lesion may have few detectable downstream effects. More substantial disruption of origin recognition can produce a moderate to broad, predominantly induced response even without coordinated loss of S-phase transcription.

- **Favor UP:** `BTG1` as a growth-restraint response. In K562, `SLC25A37` and `BLVRB` form a recurrent erythroid-lineage metabolic response; this pair alone does not establish globin induction or erythroid differentiation.
- **Favor DOWN:** `RRM2` when restricted initiation reduces proliferative dNTP demand. This can be more selective than contraction of `[MOD-E2F-REP]`; `TYMS`, `TK1` and `DHFR` need not follow.
- **When the response extends:** `RMI2` can rise with persistent replication intermediates. A redox-maintenance branch can include `IDH2`, `MTHFD2L`, `MSRB2` and `PRXL2A` UP, with `MAP1LC3B` UP if recycling is recruited. Reduced nucleolar investment can include `POLR1B`, `HEATR1`, `UTP20` and `GRWD1` DOWN. `TRIB3` can also fall rather than joining an induced `[MOD-ISR]`.

The quantity of chromatin-loaded MCM is not read out by the abundance of MCM transcripts. Reserve broad licensing and initiation gene repression for evidence of transcriptional withdrawal.

## Origin firing and active helicase progression

DDK and S-phase CDK activities promote recruitment of CDC45 and GINS to loaded MCM2–7, establishing the active CDC45–MCM–GINS (CMG) helicase. Distinguish two lesions:

- **Activation failure:** licensed origins remain available but cannot initiate productive unwinding.
- **Active CMG failure:** forks that have already initiated lose unwinding capacity, potentially prolonging S-phase residence.

For MCM2–7 perturbations, consider both loading and active-fork requirements. Loss of dormant-origin reserve, failure to fire and interruption of established forks need not produce the same response.

In p53-competent cells, consequential active-helicase impairment can elicit a moderate, mixed response with **selective surveillance induction and greater contraction of growth machinery than of the replisome itself**.

| Direction | Informative readouts |
|---|---|
| **UP** | `[MOD-P53]` outputs, particularly `MDM2`, `ZMAT3`, `FDXR` and `RRM2B`, with `TP53I3`, `XPC` and `ISCU` as additional candidates |
| **DOWN** | `TYMS` and `DCTPP1`; selected structural and chromatin transcripts such as `STMN1`, `TUBA1B`, `HMGB2` and `ANP32E`; `NCL` and `WDR36` with declining nucleolar investment |

A broader induced response can include `IKBIP`, `CTSD` and `PNRC1`, with `CES2` and `CPT2` in a compatible hepatic context. On the repressed side, extend `[MOD-RIBO]` through maturation factors such as `GTPBP4`, `LTV1`, `EMG1`, `LYAR`, `MRTO4` and `DDX18` when supported. RNA-processing transcripts including `SNRPD1`, `RNPS1`, `SRSF7`, `SRSF2` and `HNRNPR` can decline alongside them.

`RRM2B` and `XPC` induction can coexist with `APEX1` repression. Inducible maintenance functions and constitutive growth-associated nuclear functions can diverge even within the same broad repair annotation. Neither reciprocal `RRM2` loss nor a complete p53–p21 withdrawal response is required.

## Priming, clamp loading and processive synthesis

Polymerase α–primase generates RNA–DNA primers. Polymerase ε supports most leading-strand synthesis, while polymerase δ performs most lagging-strand extension. Repeated lagging-strand initiation makes primer production, clamp loading and polymerase recycling continuing requirements throughout S phase.

Canonical RFC uses ATP to load the PCNA ring at primer–template junctions. PCNA supports processivity and coordinates successive transactions on nascent DNA. Loss of primase, RFC, PCNA or an essential polymerase function can therefore impair extension while origins continue to fire and helicases continue to unwind DNA.

The key severity transition is **uncoupling of unwinding from synthesis**. As exposed single-stranded DNA accumulates, protection by RPA becomes increasingly limiting. Move from a selective processivity response toward the widespread fork-destabilization regime below only when the extent of uncoupling supports it. For shared RFC subunits, also consider whether alternative clamp-loader functions contribute to the phenotype.

### Canonical clamp-loader failure

In K562, consequential clamp-loader disruption can produce a broad, UP-biased response while productive synthesis declines.

**Informative UP combination:** `TUG1`, `BTG1`, `SQSTM1`, `E2F1` and `RRM2`, with the lineage-conditioned `SLC25A37`–`BLVRB` pair. `TUG1` is particularly relevant to replication-associated RNA–DNA hybrid management. `IDH2`, `GSTM3`, `IER3` and `EAPP` are additional candidates.

**RRM2 can reverse relative to origin-recognition failure.** Fewer effective initiation events can lower dNTP demand, whereas cells continuing to attempt synthesis at inefficient forks can retain or increase nucleotide-production machinery.

The accompanying DOWN response often concentrates outside the replisome:

| Contracting function | Informative transcripts |
|---|---|
| Nucleolar production and RNA processing | `DCAF13`, `WDR36`, `RRP15`, `GNL2`, `HNRNPDL`; extend through `RPF1`, `DDX10`, `RIOK1`, `MAK16`, `ZNHIT6`, `DDX39A` |
| Translation and protein maturation | `EIF4E`, `EIF5A`, `NAA15` |
| Amino-acid acquisition and biosynthesis | `SLC7A5`, `SLC38A1`, `PSAT1` |
| Mitochondrial protein handling and respiratory assembly | `TIMM17A`, `MTX2`, `UQCC3` |

The transporter and `PSAT1` decreases favor declining anabolic demand over a primary amino-acid deprivation response. Retained `E2F1` and `RRM2` argue against assigning uniform repression to the remaining RFC subunits, replication-coupled chromatin machinery or other S-phase transcripts.

### PCNA depletion: verified K562–HepG2 reversals

PCNA loss disrupts a shared interaction surface used repeatedly during extension and nascent-strand processing. Its response can be exceptionally broad in both training contexts while individual transcripts reverse direction.

| K562 after `PCNA` knockdown | HepG2 after `PCNA` knockdown | Transcripts |
|---|---|---|
| **UP** | **DOWN** | **`CDC25B`, `SPC25`, `FANCA`** |
| **UP** | **DOWN** | `E2F1`, `TACC3`, `KIF4A`, `WEE1`, `BRD8`, `LMO4`, `CNN2` |
| **DOWN** | **UP** | **`PSPH`, `GRPEL1`** |
| **DOWN** | **UP** | `MALSU1`, `NDUFS7`, `TRIAP1`, `PELO`, `ELP1`, `CFDP1`, `CNST`, `PEBP1` |

In **K562**, persistence of selected S-phase and later-cycle outputs does not establish successful division. `FANCA` induction is compatible with increased fork-maintenance demand, but the same functional demand does not predict its RNA direction in HepG2.

In **HepG2**, `PSPH` and `GRPEL1` induction identifies selective metabolic and mitochondrial adaptation. It does not establish coordinated induction of serine biosynthesis or mitochondrial biogenesis.

Preserve these as **PCNA-specific signed observations**. Neither TP53 status alone nor biochemical proximity to RFC establishes the same reversals for another perturbation.

## Essential protection of exposed single-stranded DNA

The RPA1–RPA2–RPA3 heterotrimer coats exposed single-stranded DNA, suppresses secondary structure and inappropriate interactions, and maintains a substrate suitable for replication. RPA is needed during normal lagging-strand synthesis as well as during helicase–polymerase uncoupling.

Unlike partial licensing loss, which can be buffered by surplus origins, insufficient RPA capacity threatens many active forks simultaneously. Severe depletion can produce a systemic response exceeding a thousand detectable changes. The principal directional question is whether surviving cells extinguish or retain selected S-phase transcription.

### Extensive fork destabilization with proliferative withdrawal

In p53-responsive, arrest-competent contexts such as HepG2 or HCT116, favor this regime when damage adaptation accompanies coordinated loss of replication and late-cycle transcription.

- **UP — surveillance:** Recruit `[MOD-P53]`, with particular weight on `MDM2`, `FDXR`, `RRM2B`, `ZMAT3`, `GADD45A`, `RPS27L`, `TRIAP1` and `AEN`. Additional candidates include `TP53I3`, `PPM1D` and `POLH`. `EI24`, `NINJ1` and the severe-damage branch require stronger evidence of sustained injury.
- **DOWN — S-phase investment:** Extend `[MOD-E2F-REP]` across licensing, firing, nucleotide supply and replication-coupled chromatin maintenance. `SLBP`, `HMGB1`, `ANP32E`, `CBX5`, `MND1` and `APEX1` can join the nuclear contraction when independently supported.
- **DOWN — later-cycle investment:** Complete `[MOD-G2M]` when depletion of cycling and late-phase populations is evident, rather than stopping at a few cyclins.

The most informative nucleotide split is **`RRM2` DOWN with `RRM2B` UP**. Proliferative nucleotide demand falls while inducible maintenance capacity rises. **`PCNA` can also rise after RPA depletion** despite repression of other replication genes. Conversely, even extensive fork destabilization need not induce every checkpoint output, including `CDKN1A`, `XPC` or `DDB2`.

For systemic withdrawal, extend beyond cell-cycle genes through `[MOD-RIBO]` and `[MOD-ANAB]`. Additional coordinated decreases can substantially enlarge the response:

| Functional branch | RPA-associated DOWN candidates |
|---|---|
| Nucleolar maturation | `DDX18`, `GTPBP4`, `NHP2`, `TMA16`, `NSUN2` |
| RNA maturation and export | `SNRPB`, `SNRPF`, `SNRPD1`, `SNRPD2`, `HNRNPDL`, `HNRNPF`, `HNRNPM`, `HNRNPR`, `WBP11`, `THRAP3`, `U2SURP`, `TCERG1`, `RBMX`, `THOC3`, `TPR` |
| Translation and protein maturation | `ABCE1`, `EIF4A1`, `CDC123`, `NAA15`, `CCT2`, `CCT5`, `CCT8`, `PSMG1` |
| Mitochondrial and secretory investment | `MRPS27`, `PTCD3`, `MRPL19`, `TIMM10`, `MTX2`, `SSBP1`, `OSTC`, `SSR3`, `DNAJC10`, `LMAN1` |

Selected `ISG15`, `CTSB`, `CTSD`, `GLMP` and `SLC48A1` induction can accompany this contraction. Isolated `ISG15` induction does not establish an antiviral program, and `SLC7A11` repression amid declining precursor demand does not establish ferroptosis.

### K562: persistent S-phase transcription amid broad contraction

Severe RPA insufficiency in K562 can produce a very broad, predominantly DOWN response while **`E2F1`, `PCLAF` and `DHFR` rise together**. This combination distinguishes persistent replication-associated transcription from coordinated S-phase withdrawal. It does not imply that productive forks have recovered.

| Branch | Direction and informative readouts |
|---|---|
| Later-cycle representation | **DOWN:** `CCNB1`, `CCNB2`, `CDC20`, `CKS2`, `BUB1B` |
| Selected initiation and precursor functions | **DOWN:** `DBF4`, `CTPS1`, `UMPS` despite the induced S-phase subset |
| Nucleolar production | **DOWN:** `DCAF13`, `NCL`, `WDR3`, `BMS1`, `WDR43`, `PPAN`, `GAR1`, `NLE1`, `RRP15`, `PNO1`, `AK6` |
| RNA processing and translation | **DOWN:** `DHX15`, `EXOSC2`, `EIF3A`, `EIF1AX`, `EIF4E`, `BZW2`, `POLR3G`, `BDP1`, `TRNT1` |
| Additional growth and mitochondrial investment | **DOWN:** `SLC7A1`, `PCNT`, `NUP107`, `ANP32E`, `CHRAC1`, `MRPL4`, `TIMM23`, `TMEM126B`, `TAMM41`, `GCSH` |
| Secondary adaptation | **UP:** `IER5`, `JUNB`, `IRF1`, `HLA-C` when supported |
| Interphase cytoskeletal remodeling | **UP:** `TUBA4A`, `TUBB2A`, `TMSB10`, `ACTG1` and potentially `STMN1` |

The split extends within modules. `E2F1`–`PCLAF`–`DHFR` induction does not extend automatically to licensing factors or cyclin E genes. Likewise, loss of both B-type cyclins does not establish uniform repression of spindle machinery, proliferation markers or tubulins. This differs from both the more UP-biased K562 clamp-loader response and the persistence of selected late-cycle outputs after `PCNA` depletion.

## Deoxynucleotide supply and isolated interconversion defects

A limiting dNTP can slow polymerase extension despite intact licensing, helicase activation and clamp loading. Assess the affected nucleotide species, residual conversion capacity, available salvage routes and consumption by active forks.

| Degree of limitation | Prediction |
|---|---|
| **Buffered interconversion defect** | Partial `DTYMK` loss restricts conversion of dTMP to dTDP. Residual activity, existing pools and reduced consumption can keep the RNA response minimal or focal. No downstream marker is obligatory. |
| **Substantial restriction of one dNTP pool** | Extension becomes substrate-limited while initiation may continue. Favor selective fork-persistence responses before inferring withdrawal. `KDM4B` UP is a conditional candidate under substantial thymidylate limitation in p53-functional epithelial contexts. |
| **Sustained shortage across many active forks** | If unwinding outpaces synthesis extensively, assess exposed-DNA burden and the surviving S-phase state as for other fork-execution defects. The metabolic entry point alone does not establish an RPA-loss response. |

For `DTYMK`, thymidine salvage supplies dTMP **upstream** of the impaired step; it does not by itself bypass the need for thymidylate kinase. More generally, altered pool sizes and allosteric regulation can change nucleotide flux without coordinated changes in enzyme RNA. Reserve broad surveillance and proliferative contraction for evidence that the shortage has propagated from nucleotide supply to fork stability and cell-cycle occupancy.
