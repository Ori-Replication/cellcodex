# Pre-60S Assembly, 5S RNP Surveillance and Late Maturation

## 1. Identify the stalled particle

**Loss of a pre-60S assembly factor → defective 5.8S/28S maturation, failed 5S RNP incorporation or retained assembly factors → reduced supply of translation-competent 60S subunits → precursor surveillance, compensatory assembly or checkpoint-mediated withdrawal.**

The decisive question is what remains available after the block. A malformed RNA scaffold, an unused but intact 5S RNP and a nearly mature particle retaining an anti-association factor all restrict ribosome supply, but they expose different substrates to quality control and engage different regulatory responses.

| Interrupted transition | Representative factors | Proximal consequence | Directional implication |
|---|---|---|---|
| Early scaffold organization and precursor processing | `RPF1`, `BRIX1`, `PWP1`, `NIFK`, PeBoW | Defective intermediates accumulate or are discarded despite continued precursor production. | High potential for either extensive assembly compensation or checkpoint-dominant contraction. |
| ITS2 cleavage and end maturation | `LAS1L`, `NOL9` | Failure to separate or correctly process the future 5.8S and 28S products. | Prioritize precursor handling and surveillance over structural ribosomal-protein feedback. |
| RNA remodeling and snoRNA release | `DDX24`, `DDX27`, `DDX51` | Failure to establish a productive RNA conformation or release a bound RNA. | Distinguish central processing dependencies from localized duplex-resolution defects. |
| 5S RNP recruitment | `RPF2`, `RRS1` | Defective central-protuberance assembly; unused 5S RNP may remain available. | Assess the checkpoint-active RNP pool separately from the severity of 60S deficiency. |
| ATP-dependent factor extraction and processing | `MDN1`, `NVL` | Retained factors, impaired recycling or disrupted access to RNA-processing machinery. | Mechanical trapping can be comparatively focal; exosome-coupled processing failure can be systemic. |
| Nuclear remodeling and export licensing | `NLE1`, `GTPBP4`, `GNL2`, `NMD3` | Failure to attain or export a sufficiently mature particle. | Late nuclear defects can have leverage comparable to early processing failure. |
| Cytoplasmic maturation and subunit joining | `LSG1`, `SBDS`, `EFL1`, `EIF6` | Export factors or anti-association factors are not properly recycled, or their assembly functions are lost. | Reduced productive joining can drive extensive arrest without broad nucleolar compensation. |

A low-abundance factor recycled through successive particle cohorts can have considerable leverage. Conversely, an essential mechanical transition can yield relatively few detectable RNA changes when residual capacity persists or checkpoint amplification is weak.

Distinguish these lesions from common precursor deprivation (`m13_pol_i`), shared snoRNP dysfunction (`m14_snornp`), dedicated SSU maturation (`m15_pre40s`) and structural LSU protein insufficiency (`m18_rpl`).

## 2. Establish the processing and surveillance mechanism

### 5.8S–28S scaffold formation

The 32S precursor contains the future 5.8S and 28S sequences separated by ITS2. LAS1L-mediated cleavage within ITS2 generates a 12S precursor of 5.8S rRNA and a downstream 28S precursor. NOL9-dependent phosphorylation prepares the downstream product for exonucleolytic processing. Maturation of the extended 5.8S 3′ end requires coordinated remodeling and exosome-dependent trimming.

Many strong processing defects originate in **particle architecture rather than nuclease loss**. The PeBoW complex (`PES1`, `BOP1`, `WDR12`) supports productive 32S processing; `NIFK` contributes through RNA binding. Early scaffolds such as `RPF1`, `BRIX1` and `PWP1` establish conformations needed for subsequent reactions. Loss of these interfaces can prevent cleavage or productive folding even with intact catalytic machinery.

Continued precursor synthesis under these conditions creates demand for disposal and factor recycling. Whether the corresponding machinery rises at the RNA level depends on whether compensation remains active or growth-dependent nuclear investment contracts.

For direct exosome-core depletion and the resulting stabilization of normally discarded RNA substrates, use `m31_exosome`. An abnormal pre-60S substrate does not itself establish impaired exosome activity.

### Ordered remodeling and factor recycling

The maturation pathway distinguishes failure to **construct** an intermediate from failure to **release** a component of that intermediate.

- **MDN1** is a mechanochemical AAA-ATPase that engages the ubiquitin-like domains of assembly factors including WDR12 and NLE1 at different maturation stages. Failed extraction can trap bound factors and reduce their availability for subsequent particles.
- **NVL**, particularly its nucleolar isoform, couples ATP-dependent remodeling to pre-rRNA maturation and exosome-associated processing. Its loss can disrupt both productive assembly and RNA handling.
- **GTPBP4 and GNL2** coordinate distinct stages of nuclear particle maturation. GNL2, the Nog2-family GTPase, occupies a late nuclear intermediate whose remodeling and factor release permit acquisition of export competence.
- **NLE1**, the Rsa4-family factor, helps establish a productive nuclear assembly state. Its absence prevents that state from forming normally; MDN1 failure can instead retain NLE1 on a particle that reached it.

Do not substitute an extraction-factor perturbation for depletion of its bound client when estimating transcriptional breadth or polarity.

### The 5S RNP–MDM2 checkpoint

The assembled 5S RNP contains 5S rRNA, RPL5 and RPL11. RPF2 and RRS1 support its recruitment to the developing particle. Subsequent remodeling repositions the RNP into the mature central protuberance.

When productive incorporation is impaired but an intact nonribosomal 5S RNP remains available, the RNP can bind MDM2 and inhibit its ubiquitin-ligase activity toward p53. Stabilized p53 can then recruit `[MOD-P53]`.

**Failure to use an intact 5S RNP and failure to generate one have different surveillance consequences.**

| Lesion | Checkpoint interpretation |
|---|---|
| Precursor processing or incorporation fails while 5S RNP production continues | An available nonribosomal RNP pool can amplify p53 surveillance. |
| 5S rRNA supply, RNP formation or RNP stability is compromised | The surveillance connection itself may be weakened despite severe ribosome insufficiency. |
| A late particle retains an assembly factor or cannot join the 40S subunit | Determine whether factor sequestration or upstream assembly disruption generates a surveillance signal; failed joining alone does not specify its strength. |
| p53 function is impaired | The canonical transcriptional amplification route is unavailable, but precursor surveillance, growth restriction and phase redistribution remain possible. |

`MDM2` RNA can rise while MDM2 activity toward p53 is inhibited. Neither `RPL5` nor `RPL11` RNA induction follows from the proteins' involvement in surveillance. For their direct depletion, use `m18_rpl`; for impaired 5S transcription, use `m19_pol_iii_trna`.

## 3. Resolve checkpoint-dominant contraction versus assembly compensation

Central pre-60S lesions can produce broad responses under either regime. The distinction concerns which programs remain active, not simply the magnitude of ribosome insufficiency.

### Checkpoint-dominant processing failure

In proliferating cells with competent surveillance and downstream growth restraint, substantial PeBoW, scaffold or precursor-processing failure favors a **broad, often DOWN-heavy response**. HepG2 provides particularly strong training evidence for this architecture.

Recruit `[MOD-P53]` when the 5S RNP–MDM2 connection is available. Establish whether restraint propagates into `[MOD-E2F-REP]` and `[MOD-G2M]`. Extensive replication-associated repair and chromatin repression can coexist with active p53 feedback. In HepG2, a coherent checkpoint and withdrawal pattern need not include detectable `CDKN1A` induction.

The distinctive extensions of strong pre-60S processing failure are:

| Branch | Favored response |
|---|---|
| **Nucleolar investment** | `[MOD-RIBO]` contraction can extend to `TCOF1`, `GNL3`, `NOP16`, `NPM3` and `DDX55` DOWN. Selected `EIF6` or `KRR1` increases can coexist with this contraction. |
| **Broader nuclear RNA capacity** | Severe withdrawal can reduce `SNRNP70`, `SNRPA`, `SNRPB`, `U2SURP`, `TGS1`, `PRMT5`, `HTATSF1`, `NUP54` and `IPO4`. These are secondary nuclear-investment effects, not separate primary spliceosomal or transport lesions. |
| **Anabolic capacity** | `[MOD-ANAB]` contraction frequently includes serine, one-carbon and nucleotide investment. `MAT2A` and `BCAT1` are additional candidates. `PHGDH` and `SHMT2` can fall even with selective stress induction; `PSAT1` is less consistent. |
| **Folding and secretory investment** | Reduced nascent-client supply favors the contraction states of `[MOD-ER-UPR]` and `[MOD-CYTO-FOLD]`. PeBoW disruption particularly supports `OSTC`, `SPCS3`, `LMAN1` and `P4HB` DOWN in a compatible secretory context. |
| **Selective adaptation** | `GLRX`, `ZFAND2A`, `SQSTM1` and `BTG1` can rise alongside growth withdrawal. Severe PeBoW dysfunction can recruit `DDIT3`, `CEBPB` and `STAT3`; extensive precursor failure can additionally recruit selective recycling through `[MOD-STRESS-AUTO]`. |

A falling growth program does not require all transporters, sterol enzymes or structural ribosomal transcripts to decline. The `SLC7A5` and `DHCR24` exceptions below are especially important. Likewise, `SLC7A11` can fall under dominant growth or p53-associated restraint rather than following an assumed amino-acid-starvation response.

### Compensation-dominant processing failure

In rapidly cycling cells without canonical p53 amplification, continued ribosome demand can coexist with defective intermediates, unassembled proteins and increased recycling requirements. K562 training perturbations demonstrate that central pre-60S failure can produce **hundreds to more than a thousand changes, frequently with a strong UP bias**.

Prioritize the following branches when supported:

- **Assembly and precursor surveillance UP:** `RPF1`, `NMD3`, `DDX27`, `KRR1`, `EXOSC1` and `ZCCHC7`. Early scaffold defects can extend to `WDR74`, `LYAR`, `PWP1`, `GPATCH4` and `EXOSC8`; processing-centered defects can recruit `PAK1IP1`, `DDX50` and selected snoRNP machinery.
- **Orphan-protein handling and stress adaptation UP:** `IFRD1`, `DDIT3`, `ZFAND2A` and `BTG1`, with selective `RAD23A`, `KCMF1`, `UCHL5`, `UBE2D2`, `UFL1` and `TAX1BP1` recruitment. `IFRD1` can increase through translation-dependent changes in transcript stability. Establish `[MOD-ISR]` separately from these responses.
- **Nuclear-encoded mitochondrial maintenance UP:** `ATP5IF1`, `ISCU`, `TIMM9`, `SURF1`, `MRPL52` and `MTIF2` are useful anchors. Extensive responses can include additional mitochondrial ribosomal proteins, `QRSL1` and selected respiratory maintenance genes. This response can coexist with reduced `MT-ND2`, `MT-ND6`, `MT-ATP6` or `MT-ATP8`.
- **Residual growth restriction DOWN:** Selected replication, late-cycle, serine/one-carbon and folding-demand transcripts can decline despite the positive bias. In strongly affected cells, reductions can extend to `MYC`, `PIF1`, `TBCA`, `PGK1`, `PKM`, `ACLY` and `LDLR`.

Do not equate this mixed state with synchronized G1 withdrawal. `PRIM1`, `CIZ1`, `RAD51AP1` and individual centromere-associated transcripts can increase while other proliferative transcripts fall. Likewise, selective `RPL3` and `RPL12` repression need not extend across the entire structural ribosome program.

### When ribosome-supply feedback dominates

Some nonstructural regulators couple assembly to broader ribosome-production homeostasis. A distinctive pattern is **coordinated structural and elongation-transcript repression alongside selective maturation-factor induction**, without extensive cell-cycle withdrawal.

In a compatible p53-deficient context, this can produce an UP-biased response of roughly 200–350 changes:

- **DOWN:** `RPS4X`, `RPL6`, `RPL15`, `RPL9`, `RPL3`, `RPL23`, `RPL36AL`, `EEF1A1`, `EEF1G`, `TPT1`.
- **UP:** `GTPBP4`, `RRP9`, `DKC1`, `NOL7`, `UTP4`, `DDX50`, `EXOSC1`, `PIH1D1`, `EEF2KMT` and `SRM`. Selective mitochondrial and protein-handling adaptation can include `METTL17`, `TOMM34`, `PRELID3B`, `GLRX2`, `PSMG1`, `PSMG3` and `FAF2`.

`CDCA7` can rise in this setting despite its usual association with proliferative contraction. Reserve this architecture for demonstrated ribosome-supply feedback; it is a poor default for a discrete RNA-release or terminal licensing defect.

## 4. NIFK, WDR12 and GNL2: preserve the observed polarity reversals

These three training perturbations establish that similarly consequential pre-60S defects can produce opposite signs across a substantial subset of transcripts. Their response sizes and reversals are target-specific.

| Knockdown | K562 changes | HepG2 changes | Opposite-direction transcripts, approximately |
|---|---:|---:|---:|
| `NIFK` | 1,044 | 1,508 | 60 |
| `WDR12` | 721 | 1,041 | 46 |
| `GNL2` | 914 | 1,573 | 44 |

**Shared across all three perturbations:**

- `SAP30` **UP in K562 / DOWN in HepG2**.
- `SLC7A5` and `DHCR24` **DOWN in K562 / UP in HepG2**.

The HepG2 increases can coexist with `SLC1A5` repression and declining upstream sterol synthesis. The K562 decreases can coexist with increased expression of selected chromosome-maintenance genes. Do not resolve either combination by imposing a uniform metabolic or cell-cycle sign.

### Target-specific signed contrasts

The following are additional observed reversals, not interchangeable family signatures.

| Perturbation | K562 UP / HepG2 DOWN | K562 DOWN / HepG2 UP |
|---|---|---|
| **`NIFK` — RNA-dependent precursor maturation** | `CENPK`, `HAUS1`, `MIS18A`, `CENPM`, `ITPRID2`, `CWC27`, `CRTAP`, `FNIP2`, `ITGB3BP` | `EVL`, `B4GALT5`, `MAP3K11`, `ACOT7`, `AP1S1`, `CAMTA1`, `IDH2`, `CFLAR` |
| **`WDR12` — PeBoW organization** | `EXOSC2`, `NDC80`, `ECD`, `GPANK1`, `NIF3L1`, `KNSTRN`, `CENPA`, `TP53RK`, `RNASEH2B` | `MKNK2`, `FLNB`, `RAB1A`, `AP1S1`, `CAMTA1`, `SLC38A2`, `SH3BGRL3`, `ACADVL` |
| **`GNL2` — late nuclear remodeling** | `RAD51AP1`, `NDC80`, `CPSF7`, `TMEM237`, `GPANK1`, `MIS18A`, `CENPK`, `TERF1`, `VRK1` | `TGFBRAP1`, `TGFBR1`, `FDXR`, `LRBA`, `ATP6V0A1`, `HMOX2`, `RAB27A`, `PLEKHB2` |

**NIFK:** The `CENPK`–`MIS18A`–`CENPM` contrast supports selective retention or enrichment of chromosome-maintenance RNA in K562, not wholesale kinetochore induction. HepG2 increases in `IDH2`, `ACOT7` and `DHCR24` indicate selective metabolic maintenance rather than renewed anabolic growth.

**WDR12:** `EXOSC2` distinguishes compensatory RNA-handling investment from checkpoint-associated nuclear contraction. HepG2 increases in `RAB1A` and `AP1S1` support selective trafficking maintenance even when ER folding demand declines. The `SLC38A2` and `ACADVL` reversals are particularly useful for separating this response from the other two.

**GNL2:** A late nuclear transition can have systemic leverage because substantial assembly resources are already committed to particles that cannot progress normally toward export. `RAD51AP1` and `NDC80` are important exceptions to uniform growth-associated repression in K562. The reciprocal `FDXR` response fits p53 activation in HepG2 but directly contradicts automatic mitochondrial-maintenance induction in K562. `TGFBR1` and `TGFBRAP1` increases alone do not establish a complete TGF-β regulon.

For transfer beyond these training contexts, reconstruct phase occupancy, checkpoint competence and transport or lipid demand independently. The observed reversals identify which transcripts require renewed arbitration.

## 5. Specialized processing and remodeling defects

### NVL: exosome-coupled nucleolar remodeling

A consequential NVL-like defect can produce a broad, predominantly DOWN response in a checkpoint-competent cell. Its distinctive feature is **contraction of RNA-handling capacity despite the accumulation of abnormal processing substrates**.

Combine the checkpoint-dominant architecture in Section 3 with:

- **DOWN:** `DDX24`, `DHX33`, `EXOSC8`, `EXOSC9`. Extend through `HNRNPF`, `HNRNPA0`, `SFPQ`, `SRRM1`, `TRA2B`, `CPSF6`, `PNN`, `LUC7L3`, `LSM6`, `WBP11` and `TGS1` when nuclear RNA investment contracts coherently.
- **UP:** Selective `EIF6`, `KRR1`, `GLRX`, `ZFAND2A` and `SQSTM1` adaptation. `ISG15`, `FBXO22` and `UFM1` are additional candidates; `CES2` can increase in an appropriate hepatic context.

`EXOSC8` is a useful discriminator. Favor UP when precursor surveillance is being expanded, but DOWN when the NVL-associated lesion produces extensive growth-dependent RNA-processing contraction. An isolated `ISG15` increase does not establish interferon activation.

### PELP1–TEX10–WDR18: maturation coupled to nuclear coregulation

The PELP1–TEX10–WDR18 complex participates in nucleolar maturation and is regulated by SUMO cycling involving SENP3. A multifunctional member with independent chromatin-coregulator activity can affect nuclear transcription beyond the consequences of impaired 60S output.

In a checkpoint-dominant response, assess additional repression of RNA-binding and processing factors such as `RSL1D1`, `FKBP3`, `KHDRBS1`, `HNRNPD`, `PCBP1`, `EWSR1`, `YBX1`, `ELAVL1`, `WDR33` and `THOC5`. Where the coregulatory defect is substantial, `ACTL6A`, `SAP18`, `PIN1`, `SUZ12`, `HDAC1`, `SUMO2` and `UBE2I` are conditional negative extensions.

Selective increases can include `CLCN7`, `CLN8`, `PSPH` and `SLC25A4`, with `ACSL4` and `PNPLA2` in compatible hepatic lipid remodeling. Neither selective SUMO-machinery repression nor increased lipid mobilization establishes a global SUMO shutdown or ferroptosis response.

### DDX51: U8 release and 28S end maturation

DDX51 promotes release of U8 snoRNA from pre-rRNA during productive 28S end maturation. This is a dedicated LSU remodeling defect, distinct from loss of shared snoRNA modification machinery.

A p53-deficient reference pattern is comparatively contained and UP-biased, approximately 100–250 changes.

- **UP:** `GTPBP4`, `NMD3`, `DDX56`, `BTG1`, `PPP1R15A`. Selective compensation can extend to `NOP58`, `DKC1`, `WDR43`, `KRR1`, `HEATR3`, `CWC27`, `RP9` and `TSSC4`. Mitochondrial maintenance can include `ERAL1`, `MRPS22`, `MRPS35`, `MRPL46`, `MRPL47`, `TIMM9`, `SURF1` and `LYRM7`.
- **DOWN:** `RPL3`, `RPL12`, `RSL24D1`, `FEN1`, `HMGB2`, `TUBA1C`, `TUBB4B`, `PHGDH` and `SLC1A5`, alongside reduced folding demand.

`SRP68`, `SRPRB` and `DNAJC1` can rise despite declining ER chaperone investment. This localized transition does not ordinarily justify comprehensive replication withdrawal or obligatory PeBoW induction.

### MDN1: mechanical extraction

In a p53-deficient context, an MDN1-like extraction defect can yield a compact response of roughly 30–80 changes despite the importance of the physical transition.

The informative combination is **`DDIT3` UP with `HSPA5`, `SDF2L1`, `HSPA8` and `HSPH1` DOWN**. `LTV1`, `EMG1` and `GPATCH4` can increase selectively; `UBE2S` can decrease. `IMPDH2` may rise rather than follow the anabolic contraction seen in extensive early assembly arrest.

Retention of WDR12 or NLE1 does not predict induction of either transcript. Favor this compact architecture over generalized maturation, degradation or mitochondrial compensation when the lesion chiefly traps mechanical intermediates and there is little evidence of downstream amplification.

### RRS1: failure to recruit the 5S RNP

An RRS1-like defect can produce both an abortive pre-60S particle and a pool of unused 5S RNP. In a p53-deficient background, an isolated recruitment defect supports a moderate, UP-biased response of approximately 50–200 changes, centered on surveillance and disposal rather than terminal licensing.

- **UP:** `DDIT3`, `PPP1R15A`, `ZFAND2A`, `NOP58`, `CCDC86`, `EXOSC1`, `EXOSC8` and selectively `RAD23A`. Additional maintenance candidates include `MRPS22`, `MRPS18C`, `MRPL52`, `QRSL1`, `TIMM9`, `STX7` and `UVRAG`.
- **DOWN:** `RPL3`, `RPL12`, `CCNB1`, `NCAPG`, `TUBA1C`, `HSPA5`, `HSP90AA1`, `XBP1` and `SDF2L1`, with `HSPA4` and `ORC3` as secondary candidates.

Prefer the observed selective stress response over obligatory transcriptional induction of ATF4 or initiation factors. Increased `EXOSC1` and `EXOSC8` likewise do not imply wholesale exosome expansion.

Where an intact unused 5S RNP can engage MDM2, reassess the entire response under checkpoint activation. Strong withdrawal can reverse RNA-processing and metabolic signs rather than merely add `[MOD-P53]` to the p53-deficient pattern.

### Auxiliary nucleolar organizers

For an accessory organizer with partial assembly leverage, a relatively balanced response of roughly 50–150 changes is plausible. `KRR1`, `PUM3`, `ZCCHC7`, `DDIT3` and `IFRD1` are selective positive candidates; `PCLAF`, `TOP2A`, `NCAPG`, `HMGB2` and ER-maintenance transcripts can decline.

A weakly established peripheral association warrants still greater restraint. Limited repression of growth-associated transcripts can be sufficient without a detectable induced program. Distinguish an auxiliary organizer from an obligatory but low-abundance remodeling factor before using this narrower reference.

## 6. HCT116: NLE1 and DDX24 are distinct broad assembly dependencies

HCT116 training responses to `NLE1` and `DDX24` depletion demonstrate extensive checkpoint-coupled remodeling at different stages of 60S biogenesis. Both share an empirical neighborhood with `EIF6` loss, but their target-specific responders differ substantially.

| Knockdown | Approximate changes | Profile similarity to `EIF6` knockdown |
|---|---:|---:|
| `NLE1` | 1,150 | 0.51 |
| `DDX24` | 725 | 0.46 |

Their mutual profile similarity is approximately 0.43. This supports a shared assembly-insufficiency component without making the three perturbations interchangeable. Both responses are broad despite the predominantly focal X-Atlas/Orion envelope.

### NLE1: replication maintenance and cytokinesis

Loss of NLE1 prevents establishment of a productive nuclear remodeling intermediate. The HCT116 response extends especially strongly into replication initiation, fork-associated maintenance, chromosome integrity and cytokinesis.

| Direction | Distinctive HCT116 responders | Additional candidates |
|---|---|---|
| **UP** | `ALOX5AP`, `CD82`, `SUSD6`, `TMEM40`, `SULF2`, `HRH1` | `PRKAB1`, `SKIC2`, `TXK`, `CEP170B`, `AVPI1`, `CEBPD` |
| **DOWN** | `FAM111B`, `RAD54B`, `GAS2L3`, `FANCB`, `CDC7`, `WDR76`, `MUTYH` | `TIFA`, `PRAME`, `MBOAT2`, `GEMIN4`, `WDR54` |

The negative arm extends `[MOD-E2F-REP]` and `[MOD-G2M]` into genome maintenance; it does not identify NLE1 as a DNA-repair enzyme. Preserve the positive surface, extracellular and signaling responses independently of the completeness of canonical p53 induction. The `ALOX5AP`–`CEBPD` component does not warrant generalized inflammatory or myeloid transcription.

### DDX24: RNA remodeling with selective signaling and membrane changes

DDX24 supports pre-rRNA processing and preribosomal RNP organization. Its regulation through MDM2-dependent nonproteolytic ubiquitination connects assembly-factor engagement to surveillance machinery, but DDX24 loss is primarily an RNA-maturation defect rather than direct removal of MDM2 feedback.

| Direction | Distinctive HCT116 responders | Additional candidates |
|---|---|---|
| **UP** | `JAG1`, `PTCHD4`, `EDEM2`, `BOLA2B`, `BCAM`, `PLCD3`, `PLCXD2` | `UPRT`, `TLE1`, `ZNF276`, `HOXB4`, `ZIM3` |
| **DOWN** | `PDE6D`, `MSTO1`, `ITPR3`, `RIC8B`, `RELL1`, `PTER`, `HEBP1` | `ATP1B1`, `SAP130`, `ADCY3`, `CD81`, `ZGRF1` |

The `JAG1`–`BCAM` positive and `ITPR3`–`RIC8B`–`ADCY3` negative components distinguish this response from NLE1-associated genome-maintenance contraction. `EDEM2` induction supports selective ER-associated quality control even when bulk folding investment declines; it does not establish a complete luminal UPR. Likewise, `MSTO1` repression does not establish generalized mitochondrial contraction.

## 7. Export, cytoplasmic maturation and final 60S licensing

### Export competence is not translation competence

Completion of nuclear remodeling permits acquisition of the NMD3-dependent export machinery. NMD3 connects the pre-60S particle to XPO1-mediated transport. Cytoplasmic maturation then removes placeholders, completes functional interfaces and returns reusable factors to the nuclear pool.

Distinguish three failure states:

1. **Failed nuclear maturation:** The particle cannot acquire export competence. Prioritize upstream precursor handling and the consequences of trapped nuclear intermediates.
2. **Failed export-factor release or recycling:** LSG1-dependent remodeling contributes to NMD3 release. Persistent sequestration can restrict subsequent particle cohorts even when individual exported particles are nearly mature.
3. **Failed terminal licensing:** Cytoplasmic 60S-like particles remain unavailable for productive joining despite substantial completion of their RNA and protein architecture.

A defect in dedicated pre-60S export competence does not establish generalized nuclear transport failure. For direct transport-receptor or pore lesions, use `m33_nuclear_transport`.

### eIF6 depletion versus eIF6 retention

eIF6 binds the intersubunit face of the developing 60S particle and prevents premature association with the 40S subunit. Its presence supports assembly, but its eventual removal is necessary for productive joining. SBDS and the GTPase EFL1 cooperate to release eIF6 during terminal maturation.

| Knockdown | Molecular state | Principal consequence |
|---|---|---|
| `EIF6` | Insufficient eIF6 availability during the assembly cycle | Loss of assembly and anti-association functions compromises productive 60S supply. |
| `SBDS` or `EFL1` | Excessive persistence of particle-bound eIF6 | Otherwise advanced particles remain unavailable for joining; recycling of eIF6 can also be impaired. |

The occupancy defects have opposite polarity. Reduced eIF6 dosage or binding affinity can improve subunit availability in a release-defective setting even though severe `EIF6` depletion is itself deleterious. Neither successful release nor impaired release requires a corresponding change in `EIF6` RNA.

### EIF6-dependent arrest in HCT116

HCT116 `EIF6` depletion supports a broad, predominantly DOWN response driven by sustained checkpoint activation and withdrawal from DNA replication and mitosis. Unlike several central precursor-processing lesions, it does not require extensive compensatory induction of RNA surveillance or orphan-protein disposal.

**Checkpoint and selective stress UP.** Within `[MOD-P53]`, give particularly strong weight to `CDKN1A` and `BTG2`, with `PPM1D` and `GDF15` as distinctive additions. `PMAIP1`, `DDIT3`, `ATF3` and `CYFIP2` are supported selective stress candidates; `TNFRSF10B`, `SAT1` and `ATG12` are possible extensions. Strong checkpoint engagement does not require a complete apoptotic branch.

**Replication and chromosome maintenance DOWN.** Extend `[MOD-E2F-REP]` through `MCMBP`, `WDHD1`, `POLD3`, `RECQL4`, `DDX11`, `DSCC1`, `MMS22L`, `BLM`, `RBBP8`, `RFWD3`, `BRIP1`, `ESCO2` and `TONSL` under sustained withdrawal.

**Mitotic progression and chromatin DOWN.** Extend `[MOD-G2M]` through `WEE1`, `CENPU`, `PKMYT1`, `PBK`, `DSN1`, `KNSTRN`, `SGO1`, `NCAPD3`, `OIP5`, `HAUS6`, `CDK5RAP2`, `PRR11` and `DEPDC1`. Replication-dependent histones including `H4C3`, `H3C2`, `H3C4`, `H2AC20` and `H1-2` can decline where reliably measured.

**Selective metabolic contraction.** `SCD` and `FASN` are stronger negative candidates than comprehensive suppression of every anabolic branch.

For this phenotype, `SQSTM1`, `ZFAND2A`, `IFRD1`, `PPP1R15A`, `KRR1` and `WDR74` are comparatively weak default inductions. `NPM1`, `NCL` and `FBL` need not decline. Isolated `RPL5` or `RPL37` increases do not establish generalized structural ribosome induction.

For `SBDS` or `EFL1` depletion, begin instead with impaired release and reduced joining. Determine whether persistent occupancy, upstream factor sequestration and surveillance reproduce the HCT116 `EIF6`-associated withdrawal state before transferring its secondary programs.

## 8. Final sign arbitration for pre-60S lesions

Apply Core §§4–5 to the shared programs, retaining these assembly-specific distinctions:

| Competing interpretations | Decisive evidence |
|---|---|
| **Precursor-surveillance expansion or RNA-capacity contraction?** | Continued assembly demand favors selective `EXOSC1`, `EXOSC8`, `ZCCHC7` and remodeling-factor induction. Severe NVL-associated withdrawal can repress `EXOSC8` and `EXOSC9`; `WDR12` loss reverses `EXOSC2` between K562 and HepG2. |
| **Nucleolar compensation or structural ribosome feedback?** | Recovery of selected processing factors can coexist with structural `RPL`/`RPS`/`EEF` repression. Require a demonstrated supply-feedback response before extending the latter across families. |
| **Orphan-protein disposal or increased folding demand?** | Defective particles can recruit `ZFAND2A`, `RAD23A` or selective disposal machinery while reduced productive translation lowers constitutive cytosolic and ER folding investment. |
| **Stress adaptation or amino-acid deprivation?** | `DDIT3`, `IFRD1` or `PPP1R15A` induction can accompany reduced serine and one-carbon investment. A pre-60S block does not directly establish uncharged-tRNA accumulation. |
| **Late maturation failure or generalized translation inhibition?** | Identify whether the missing product is an export-competent particle, a recycled factor or a joinable 60S subunit. These lesions need not reproduce downstream initiation or elongation perturbations. |
| **Checkpoint weakness or absence of assembly failure?** | Test availability of the intact 5S RNP, MDM2–p53 signaling and downstream growth restraint separately. A severe particle defect can persist when any of these surveillance links is unavailable. |

Pre-rRNA accumulation, factor occupancy, MDM2 inhibition and joining competence are molecular states, not direct predictions of the corresponding mRNA abundances. In normalized poly(A)-captured data, loss of rRNA alone is also insufficient to explain relative enrichment of maintained transcripts.

The defining prediction is the **stage-specific balance between productive particle output, precursor disposal, factor recycling and continued ribosome demand**, modified by the capacity of the 5S RNP–MDM2 checkpoint to convert that imbalance into sustained growth restraint.
