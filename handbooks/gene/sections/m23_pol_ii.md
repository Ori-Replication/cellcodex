# RNA Polymerase II Assembly, General Initiation and Mediator

## Identify the limiting initiation interface

Three distinct defects can reduce productive transcription at a promoter:

1. **Polymerase supply:** Defective assembly, stabilization or nuclear delivery reduces the pool of initiation-competent RNA polymerase II (Pol II). Shared subunits can additionally restrict Pol I and Pol III output.
2. **Promoter competence:** Defective core-promoter recognition, preinitiation-complex (PIC) stabilization or DNA opening changes which promoters initiate successfully.
3. **Regulatory coupling:** Mediator disruption reduces the effectiveness of particular activator inputs or destabilizes the common scaffold through which many regulatory programs recruit Pol II.

**The affected interface predicts response breadth better than the number of genes nominally dependent on the factor.** Partial TBP depletion can be focal despite its responsibilities across all three nuclear polymerases. Conversely, loss of a critical TFIID or Mediator scaffold can propagate through hundreds or thousands of transcripts.

| Limiting interface | Characteristic response | Most informative distinction |
|---|---|---|
| Shared polymerase core (`POLR2H`) | Broad, mixed, unusually target-specific | Nucleolar dysfunction superimposed on polymerase insufficiency |
| Polymerase availability and PIC access (`RPAP2`) | Broad to extreme, context-dependent | Reduced enzyme supply versus relief of an initiation constraint |
| Partial TBP depletion | Focal, approximately balanced | Selective translation and nucleotide-metabolism losses |
| TFIIA stabilization | Bidirectional, sometimes UP-dominant | Structural ribosome repression alongside selective respiratory increases |
| TFIIE-dependent opening | Moderate, nearly balanced | RNA maturation and nuclear transport sensitivity |
| Regulatory TFIID interface | Broad, DOWN-biased | Distributed constitutive and mitochondrial maintenance losses |
| Structural TFIID assembly | Mixed, usually DOWN-biased | Cytosolic translation and proliferation losses with relative mitochondrial preservation |
| Indispensable Mediator head scaffold | Broad, predominantly DOWN | Coordinated growth, nucleolar, replication and anabolic contraction |
| Mediator middle and tail interfaces | Selective to systemic | Subunit-specific regulatory dependencies and context-dependent polarity |

### Interpreting RNA abundance after initiation failure

Reduced initiation first affects transcripts that require continuous replenishment. Loss of short-lived growth regulators can then suppress biosynthetic programs whose own promoters remain competent. Conversely, persistent RNA can become relatively enriched as newly synthesized nuclear RNA declines.

Two distinctions are especially useful here:

- **Mitochondrial-genome versus nuclear-encoded mitochondrial RNA.** The mitochondrial genome is transcribed independently of nuclear Pol II. Relative enrichment of `MT-CO` or `MT-ND` transcripts can coexist with declining nuclear transcription of mitochondrial import, translation and respiratory machinery.
- **Ribosome production versus structural ribosomal RNA abundance.** Restriction of nucleolar output does not determine the sign of cytosolic `RPL` and `RPS` mRNAs. Resolve `[MOD-RIBO]` from the affected initiation interface and the accompanying growth response.

The interface-specific ranges below describe working phenotypes under partial depletion, not limits on other subunits or experimental conditions. Apply Core §§1–2 for uncapped scale calibration and evidence transfer.

## Polymerase assembly and nuclear availability

### Pol II-selective structural and assembly defects

`POLR2A` and `POLR2B` form the principal catalytic framework. `POLR2C` and `POLR2J` contribute to the assembly platform; `POLR2D` and `POLR2G` form the stalk. A small structural subunit can limit assembly of the entire enzyme rather than remove only a peripheral activity.

The R2TP/prefoldin-like machinery, GPN-family GTPases and RPAP proteins support polymerase biogenesis and delivery. Their depletion can restrict nuclear Pol II despite preserved or increased `POLR2A` RNA. Preexisting nuclear enzyme can buffer a defect in new assembly.

For a consequential Pol II-selective supply defect, favor distributed losses among continuously replenished transcripts, followed by contraction of dependent growth and housekeeping programs. Distinguish this from the coordinated loss of activator-dependent transcription characteristic of an indispensable Mediator head lesion.

### Shared nuclear polymerase subunits: `POLR2H`

`POLR2E`, `POLR2F`, `POLR2H`, `POLR2K` and `POLR2L` encode subunits shared by all three nuclear RNA polymerases. A deficit can simultaneously restrict mRNA synthesis, production of the common pre-rRNA precursor and supply of Pol III products needed for translation. Resolve the polymerase-specific consequences through `m13_pol_i` and `m19_pol_iii_trna`.

**HCT116 `POLR2H` (RPB8) depletion produced approximately 1,360 differentially expressed genes**, including an unusually large component of infrequently responsive transcripts. Its resemblance to `POLR1E`, `RRN3` and `UTP15` perturbations supports a substantial nucleolar component, but the overlap is incomplete.

| HCT116 direction | Distinctive `POLR2H` responders |
|---|---|
| **UP — epithelial, extracellular and signaling** | `CYSRT1`, `PGF`, `TUFT1`, `ACER2`, `HHAT`, `EFNB1`, `EPPK1`, `CD82`, `IRF6` |
| **UP — additional selective outputs** | `ATOSA`, `DNHD1`, `LRP2BP` |
| **DOWN — nuclear maintenance and proliferation-associated** | `WDR76`, `H3C4`, `ARHGAP19`, `ZGRF1`, `H2AC11` |
| **DOWN — additional selective outputs** | `C11orf98`, `LHPP`, `MTRFR`, `KRTCAP3`, `SMIM11`, `NR2F1`, `CSKMT` |

Preserve the coexistence of epithelial and signaling increases with selective chromatin and maintenance losses. The histone observations do not establish family-wide repression. Likewise, the nucleolar overlap warrants assessment of `[MOD-P53]` and `[MOD-RIBO]` but establishes neither complete checkpoint activation nor uniform structural ribosome repression.

### `RPAP2`: polymerase delivery versus initiation restraint

RPAP2 supports Pol II biogenesis and nuclear availability, yet RPAP2-bound polymerase is structurally constrained against productive PIC assembly. Its occupancy interferes with downstream DNA and initiation-factor engagement. Depletion therefore creates competing effects:

- Reduced assembly or delivery can decrease the supply of competent enzyme.
- Removal of an initiation constraint can facilitate PIC access for residual polymerase.

The net response cannot be inferred from a uniformly positive initiation role or from proposed CTD phosphatase activity.

`RPAP2` depletion produced approximately **1,345 responsive genes in K562** and **1,653 in HepG2**, with roughly 50 polarity reversals. A conspicuous subset involves chromosome segregation and cytokinesis.

| K562 | HepG2 | `RPAP2` reversal subset |
|---|---|---|
| **UP** | **DOWN** | `TROAP`, `ANLN`, `CDCA2`, `SGO2`, `PRC1` |
| **UP** | **DOWN** | `CASP8AP2`, `TEAD1`, `JARID2`, `SCAF8`, `SIN3A` |
| **DOWN** | **UP** | `NELFCD`, `AAMP` |

In K562, retain the selected division-associated increases despite extensive transcriptional disturbance. In HepG2, favor their loss. Resolve the remainder of `[MOD-G2M]` independently; the reversal does not extend automatically to every late-cycle transcript or to other polymerase assembly factors. Preserve the opposite `NELFCD` and `AAMP` polarity separately.

## Core-promoter recognition and PIC formation

TFIID recognizes promoter features and positions TBP; TFIIA stabilizes promoter-bound TBP; TFIIB helps position Pol II relative to the start site; TFIIF stabilizes polymerase engagement; TFIIE recruits and regulates TFIIH. TFIIH supplies XPB-dependent promoter opening and CDK7-dependent phosphorylation during the transition out of initiation.

Promoters differ in their dependence on these steps. Preassembled intermediates, alternative start sites and residual factor availability can buffer particular defects. A TATA-less promoter can still depend on TBP through TFIID-mediated recruitment.

### TBP: broad biochemical responsibility, focal partial-depletion phenotype

TBP participates in distinct promoter-recognition complexes for all three nuclear polymerases. The buffered partial-depletion phenotype is nevertheless **focal, approximately 10–50 genes**, with a relatively balanced directional mixture.

- **DOWN:** `IMPDH2`, `G6PD`, `RPS3`, `RPS5`, `RPS6`, `RPL23A`, `RPL22L1`, `EEF1D`, `TPT1`.
- **Selective nucleolar DOWN:** `DDX50`.
- **UP:** `SNRPA1`, `SNRPC`, `FAM32A`, consistent with selective RNA-processing compensation or preservation.

The conjunction of nucleotide-metabolism and translation losses is more informative than a generalized transcriptional stress signature. In HepG2, major differentiated outputs such as `ALB`, `AFP`, `APOA1` and fibrinogen transcripts can remain comparatively intact. Broader `[MOD-ANAB]`, `[MOD-P53]` or proliferative responses require evidence that depletion has exceeded this buffered regime.

### TFIIA: failure to stabilize promoter-bound TBP

The `GTF2A1`- and `GTF2A2`-encoded components stabilize the TBP–DNA complex. Differential dependence on this stabilization step can yield a more extensive phenotype than partial TBP depletion: **approximately 200–350 genes**, strongly bidirectional and sometimes UP-dominant.

| Direction | Sensitive branch and distinguishing responders |
|---|---|
| **DOWN** | Structural `[MOD-RIBO]`, particularly `RPS5`, `RPS12`, `RPS18`, `RPS4X`, `RPL10`, `RPL28`, `RPL7A`, `RPL22L1` |
| **DOWN** | RNA and translation support: `GAR1`, `EIF4A1`, `EEF1D`, `TPT1`, `TAF1D`, `AK6`, `TMA16`, `UTP14A`, `EIF1AD` |
| **DOWN** | Selected growth and metabolic outputs: `MCM7`, `AURKA`, `CDC20`, `HMGN2`, `HMGA1`, `IMPDH2`, `GNPNAT1`, `SLC3A2` |
| **DOWN** | Mitochondrial import and maintenance: `HSPD1`, `MRPL48`, `TOMM20`, `TIMM22`, `SLC25A5` |
| **UP** | Adaptive outputs: `BTG1`, `HSPB1`, `UBB`, `JUND` |
| **UP** | Selected respiratory and redox transcripts: `NDUFV3`, `NDUFB1`, `UQCR11`, `ATP5PD`, `NDUFB5`, `TXNRD2` |

**Preserve the mitochondrial split.** Declining `TOMM20` and `TIMM22` do not imply general respiratory-chain repression. In erythroid-competent K562, additional increases can include `SLC25A37`, `BLVRB` and `EIF2AK1`. The last observation alone does not establish `[MOD-ISR]`.

### TFIIB and TFIIF: positioning versus recruitment

`GTF2B`-encoded TFIIB bridges promoter-bound machinery and Pol II, contributes to start-site selection and supports initial RNA synthesis. TFIIF (`GTF2F1`, `GTF2F2`) stabilizes polymerase engagement and limits inappropriate DNA interactions.

Distinguish two outcomes:

- **Recruitment failure** reduces productive initiation, particularly at promoters with high replenishment demand. A sufficiently severe defect can propagate into distributed housekeeping losses.
- **Start-site redistribution** changes which initiation sites are used without necessarily changing total gene-level RNA. Genes with alternative usable promoters may retain substantial expression.

Neither mechanism by itself establishes the structural TFIID or Mediator-head phenotype. For consequences dominated by polymerase behavior after initiation, consult `m24_elongation`.

### TFIIE and TFIIH: promoter opening

TFIIE (`GTF2E1`, `GTF2E2`) supports TFIIH recruitment and productive promoter opening. The partial TFIIE phenotype is typically **moderate, approximately 80–180 genes**, and nearly balanced. RNA maturation and nuclear transport losses distinguish it from TFIIA depletion.

| Direction | Preferred outputs |
|---|---|
| **DOWN — principal** | `GAR1`, `NPM1`, `GTF3A`, `RPL22L1`, `DDX39A`, `DDX39B`, `CSE1L` |
| **DOWN — expansion** | `WDR18`, `EXOSC8`, `SRSF6`, `SNRNP48`, `GTF2H2`, `GTF3C3`, `SLC19A1` |
| **UP — selective endomembrane response** | `RALB`, `VPS41`, `TM9SF1` |

`GAR1` repression need not extend to `DKC1` and `NHP2`. The selected RNA-processing losses do not imply wholesale nucleolar or structural ribosome contraction.

For **direct TFIIH perturbations**, distinguish defective structural recruitment, XPB-dependent opening and CDK7-dependent initiation phosphorylation. Multifunctional TFIIH subunits can have substantially different leverage from TFIIE. Evaluate independently supported DNA-repair consequences through `m35_genome_repair`.

## TFIID: promoter regulation versus complex destabilization

TFIID combines promoter recognition, TBP positioning and conformational rearrangement within a multisubunit TAF architecture. Distinguish loss of a regulatory interface used across constitutive promoters from destabilization of the complex itself. The most useful discriminator is the relationship between nuclear housekeeping losses and mitochondrial RNA preservation.

### Regulatory interfaces: distributed constitutive-transcription loss

A consequential regulatory-interface defect can produce **approximately 450–800 or more changes**, strongly DOWN-biased. The breadth comes from sensitivity across multiple housekeeping systems rather than necessarily from a synchronized cell-cycle transition.

| Sensitive system | Characteristic DOWN responders |
|---|---|
| Ribosome production and translation | `RPS23`, `RPS5`, `RPSA`, `RPL10`, `RPL28`, `GAR1`, `TSR1`, `PWP1`, `IMP4`, `POP7` |
| RNA organization and export | `ALYREF`, `YBX1`, `SRRT`, `CLNS1A`, `THOC7`, `SAFB2`, `RBM14` |
| Nuclear maintenance and proliferation | `HMGN2`, `CDC6`, `TAF12`, `XRCC2`, `SPDL1`, `CENPN`, `KPNA2` |
| Metabolic and protein maintenance | `UCK2`, `PGAM1`, `HSPA8`, `HSPD1`, `AHSA1`, `STIP1`, `HSPH1` |
| Mitochondrial import and respiration | `TOMM40`, `NDUFV2`, `NDUFB5`, `NDUFS6`, `NDUFAF8`, `UQCC2`, `CMC1`, `CHCHD4`, `MTX2`, `NDUFB3`, `COQ3` |
| Mitochondrial translation and homeostasis | `MRPL48`, `MRPS33`, `TXNRD2`, `PPA2`, `LONP1` |

**Selective UP exceptions:** `JUND` and `MT-ND5`.

The combination of RNA-export, chaperone and nuclear-encoded mitochondrial losses is more diagnostic than isolated `CDC6` or `CENPN` repression. Require independent evidence before extending those observations into complete `[MOD-E2F-REP]` or `[MOD-G2M]` contraction.

### Structural assembly failure: growth losses with relative mitochondrial preservation

Destabilization of TFIID architecture can simultaneously impair translation-related transcription, replication-associated expression and mitotic competence. A representative response spans **approximately 350–650 or more genes**, usually DOWN-biased but with substantial increases.

| Direction | Characteristic response |
|---|---|
| **DOWN — cytosolic translation** | Structural `[MOD-RIBO]` contraction, including `RPS3`, `RPSA`, `RPS20`, `RPS23`, `RPL11`, `RPL6`, `RPL36A`, `RPLP2`, with `EEF1D`, `EEF1A2`, `EIF3L`, `SERBP1` |
| **DOWN — replication and division** | Selected `[MOD-E2F-REP]` and `[MOD-G2M]` losses, particularly `TK1`, `MCM3`, `UHRF1`, `ORC6`, `FOXM1`, `KIF23`, `NCAPH`, accompanied by `CKS1B`, `SMC1A`, `ANP32B`, `HMGA2` |
| **DOWN — additional regulatory losses** | `HNRNPDL`, `HNRNPD`, `HNRNPR`, `ATF4`, `PSAT1` |
| **UP — mitochondrial genome** | `MT-ND4`, `MT-CO3`, `MT-ND2`, `MT-ND5` |
| **UP — selected nuclear mitochondrial genes** | `MRPL52`, `MRPL2`, `MRPS25`, `CHCHD1`, `MRPL57`, `NDUFAF3`, `CISD1`, `COX20` |
| **UP — other preserved or adaptive outputs** | `SQSTM1`, `FTL`, `JUNB`, `SAT1`, `MT1X`, `EIF4A1`, `PTMA`, `SKP1`, `TPI1` |

In **HCT116**, prioritize `GADD45A`, `RPS27L` and `FAS` UP where the checkpoint response is supported. The epithelial component can include `CLDN4`, `JUP` and `DUSP6` DOWN with `KRT19` and `ANXA2` UP.

Preserve two important internal exceptions:

- `RRM2`, `NUSAP1`, `PTTG1` and `ODC1` can rise despite losses of other growth-associated genes.
- `MRPL27`, `MRPL54` and `ATP5MC2` can decline despite relative preservation of mitochondrial-genome transcripts and selected nuclear mitochondrial genes.

Thus, neither the proliferative nor the mitochondrial branch has a uniform sign. In particular, the regulatory-interface pattern of widespread nuclear mitochondrial repression should not be imposed on a structural TFIID lesion.

## Mediator: common scaffold versus selective regulatory coupling

Mediator links transcription-factor inputs to Pol II and the PIC. The head makes extensive contacts with the polymerase and general initiation machinery; the middle organizes structural and regulatory communication; the tail provides interfaces for activator-dependent recruitment. Module membership is informative, but the decisive question is whether depletion **destabilizes the common initiation scaffold or selectively changes the effectiveness of regulatory inputs**.

### Indispensable head scaffold: coordinated growth-transcription collapse

A `MED17`-like structural lesion can compromise Pol II recruitment across many activator-dependent promoters. Loss of MYC-associated output amplifies the initial defect, coupling nucleolar, replication and anabolic contraction. A representative severe response encompasses **approximately 800–1,400 or more genes**, predominantly DOWN, with a selective upward arm involving membrane maintenance and recycling.

#### Principal downward cascade

| Branch | Directional interpretation and distinguishing outputs |
|---|---|
| Growth and nutrient acquisition | `MYC`, `ODC1`, `TFRC`, `SLC7A5`, `AMD1`, `SRM` DOWN. The nutrient-transporter loss can outweigh a generic stress-mediated induction prior. |
| Ribosome production | Strong `[MOD-RIBO]` contraction across nucleolar production and structural cytosolic ribosomes. Extend beyond canonical anchors to `HEATR1`, `SURF6`, `RPS17`, `RPS29`, `RPS21`, `RPL38`, `RPL36`, `RPL34`, `RPL14`. |
| Translation support | `RACK1`, `PABPC1`, `BTF3`, `FARSB`, `AIMP2`, `EEF1G`, `BZW2` DOWN. |
| Replication competence | `[MOD-E2F-REP]` contraction weighted toward licensing, helicase supply and origin firing, including `GMNN`. Selected late-cycle losses such as `PLK1` can accompany this branch. |
| Biosynthetic investment | `[MOD-ANAB]` contraction across de novo nucleotide synthesis, one-carbon metabolism and fatty-acid synthesis, with additional central-carbon losses including `GAPDH`, `LDHA`, `ENO1`, `TKT`. |

The extended DOWN response can reach substantially beyond conventional growth markers:

- **RNA production and maturation:** `NHP2`, `DHX37`, `RRP12`, `WDR3`, `PDCD11`, `NOB1`, `SNU13`, `AK6`, `POLR1C`, `WDR4`, `DDX39A`, `ALYREF`, `GEMIN5`, `WDR77`, `DDX1`.
- **Proteostasis and protein handling:** `HSP90AA1`, `HSP90AB1`, `HSPA8`, `HSPD1`, `HSPE1`, `STIP1`, `FKBP4`, `CCT6A`, `NAA20`, `SRP72`.
- **Nuclear-encoded mitochondrial maintenance:** `TOMM20`, `HSPA9`, `TFB2M`, `RNASEH1`, `MRPS23`, `MRPS15`, `MRPS28`, `CLUH`, `C1QBP`, `BCS1L`, `ATP5MC3`, `TRAP1`, `SCO1`, `PDSS1`, `MDH2`, `AK2`, `GCSH`, `LIAS`.

Replication licensing is more consistently affected than every other cell-cycle process. Resolve `[MOD-G2M]` separately and check `RRM2`, `PCLAF`, `TK1` and `TYMS` individually. Likewise, fatty-acid synthesis losses need not extend throughout sterol synthesis; `MSMO1` can rise.

#### Selective upward arm

| Branch | Preferred UP responders |
|---|---|
| Recycling and lysosomal maintenance | A selective `[MOD-STRESS-AUTO]` branch involving `PSAP`, `CD63`, `CTSB`, `LAMP2`, `GABARAP`, `GABARAPL1`, `BNIP3L`, `LAPTM4B`, `ASAH1`, `CST3`, `CSTB` |
| Membrane and cytoskeletal maintenance | `ITGB1`, `CFL1`, `S100A10`, `TMSB10`, `MYL6`, `MYL12A`, `TLN1`, `EPB41`, `BRK1`, `ACTR2`, `MACF1`, `BSG` |
| Nuclear and structural exceptions | `CBX5`, `STMN1` |
| Mitochondrial-genome enrichment | `MT-CO1`, `MT-CO2`, `MT-CO3`, `MT-CYB` |

The recycling branch need not include `SQSTM1`, `CTSD` or `LAMP1`. Mitochondrial-genome enrichment can accompany the extensive nuclear mitochondrial losses above.

In erythroid-competent K562, `SLC25A37` and `FTH1` can increase. Extensive growth contraction need not extinguish lineage-defining transcription or leukemia-associated signaling.

### `MED9` and `MED24`: selective regulatory remodeling in HCT116

`MED9` belongs to the middle module and `MED24` to the tail. Their HCT116 responses overlap despite this structural distinction, but most distinctive outputs remain target-specific. Both perturbations produced several hundred changes, including many infrequently responsive genes, without establishing the coordinated MYC–nucleolar–replication collapse characteristic of a severe head-scaffold lesion.

**Shared UP:** `IFI6` and `SQOR`. This pair supports selective signaling and metabolic remodeling, not a complete interferon or mitochondrial program.

| HCT116 observation | `MED9` depletion | `MED24` depletion |
|---|---|---|
| Approximate breadth | **545 genes** | **482 genes** |
| **Distinctive UP** | `PRSS22`, `GANC`, `TMEM175`, `PRKAB1`, `GBA1`, `CPPED1`, `CCN1`, `CCDC68`, `SGCB`, `ERBB3` | `MFSD6`, `ETV1`, `CAVIN3`, `ACOT11`, `MAP4K2`, `PLEKHH3`, `SAMD9`, `LIMK1`, `TBC1D8B`, `OPTN` |
| **Distinctive DOWN** | `SYN2`, `OR51B5`, `FCHO1`, `PDP1`, `MACROH2A2`, `MTUS1`, `CDCA7L`, `AP1S3`, `DUSP6`, `POLR1G`, `MPP7`, `HBG2` | `MKX`, `PROSER2`, `SLCO4A1`, `PFAS`, `TRIB1`, `OXNAD1`, `SMIM11`, `MAP3K21`, `MUTYH`, `SLC25A28`, `UNC13A`, `SLC25A19` |

**`MED9`:** Preserve the mixed membrane-handling response: `TMEM175` and `GBA1` rise while `FCHO1` and `AP1S3` fall. `ERBB3` and `CCN1` induction with `DUSP6` loss also argues against uniform repression of mitogen-responsive transcription. `POLR1G` loss is a selective connection to nuclear RNA production, not sufficient evidence of global nucleolar failure.

**`MED24`:** Weight the combination of `ETV1`, `CAVIN3`, `MAP4K2`, `LIMK1` and `OPTN` induction alongside selected metabolic and mitochondrial-carrier losses. `PFAS` repression need not extend through the entire purine-synthesis pathway. `IFI6` and `SAMD9` can rise without comprehensive interferon-stimulated transcription.

These observations distinguish **regulatory selectivity from small response size**. A selective Mediator lesion can affect hundreds of genes through multiple promoter-specific dependencies.

### `MED4`: middle-module disruption with context-dependent polarity

MED4 contributes to middle-module organization, including an interface with MED9. Physical proximity does not establish equivalent transcriptional consequences.

`MED4` depletion produced approximately **1,240 responsive genes in K562** and **1,790 in HepG2**, with **43 polarity reversals**. Unlike the conspicuous division-associated subset after `RPAP2` depletion, the `MED4` reversals span several unrelated cellular functions.

| K562 | HepG2 | `MED4` reversal subset |
|---|---|---|
| **UP** | **DOWN** | `ENO2`, `IFI35`, `DPYSL2`, `SMARCC2`, `RNASEH2C` |
| **UP** | **DOWN** | `AKR7A2`, `STMN1`, `PSIP1`, `PDIA4`, `ETFB` |
| **DOWN** | **UP** | `FAM3C`, `ALG3`, `ELOVL5`, `NKIRAS2`, `TBC1D23` |
| **DOWN** | **UP** | `ATAD1`, `PRPF3`, `FAM168B`, `CFDP1`, `CCNK` |

Two opposing pairs are particularly informative:

- **`PDIA4` versus `ALG3`:** ER folding and glycan-assembly transcripts move oppositely within each line. A uniform `[MOD-ER-UPR]` assignment would erase this distinction.
- **`ETFB` versus `ATAD1`:** Electron-transfer and mitochondrial protein-maintenance outputs also diverge. Neither a common mitochondrial induction nor a common contraction explains the pair.

The `MED4` and `RPAP2` records establish comparable potential for systemic remodeling, not a shared downstream signature. Preserve their reversal sets separately when evaluating regulatory or phase-dependent transfer.

## Resolving recurrent conflicts in severe initiation defects

Several transcripts recur across otherwise distinct initiation lesions. Their value lies in distinguishing the consequences of reduced transcriptional supply from superficially similar stress responses.

| Readout | Initiation-specific interpretation |
|---|---|
| `POLR2A`, `POLR2L`, `POLR3GL` | Relative enrichment or compensatory RNA increases can coexist with deficient polymerase assembly. Increased subunit RNA does not establish functional recovery. |
| `ATF4`, `HSPA8`, `HSPD1`, `HSP90AA1`, `TRAP1` | Favor DOWN when loss of transcriptional investment dominates. Require independent evidence before overriding this with `[MOD-ISR]` or `[MOD-CYTO-FOLD]` induction. |
| `RPL22L1`, `EXOSC8`, `SLC19A1` | Recurrent selective losses can precede broader housekeeping contraction. Their repression alone does not establish failure of the entire associated machinery. |
| `MRPS25`, `CLCN3` | Resolve from the specific initiation interface rather than a cross-interface mitochondrial or membrane-maintenance prior. |
| `CBX5`, `STMN1` | Relative increases are compatible with severe Mediator-head contraction; neither establishes preserved proliferative transcription. |
| `MT-CO`, `MT-ND`, `MT-CYB` transcripts | Distinguish relative mitochondrial-genome preservation from increased mitochondrial transcription or coordinated respiratory biogenesis. |

The most discriminating comparison is **which transcriptional capacity remains available**: assembled polymerase, promoter recognition, productive opening or activator coupling. That distinction separates buffered TBP depletion from TFIIA and TFIIE defects, opposing TFIID mitochondrial patterns, shared-polymerase nucleolar dysfunction and the sharply different regulatory consequences of individual Mediator lesions.
