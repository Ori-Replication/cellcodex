# SSU Processome, 18S Processing and Pre-40S Maturation

## Identify the interrupted maturation step

The defining lesion is **failure to convert available pre-rRNA into translation-competent 40S subunits**. The bottleneck can lie in U3-dependent precursor organization, establishment of the mature 18S boundaries, folding of the small-subunit body and head, acquisition of export competence or release of the last assembly factors in the cytoplasm.

These defects converge on reduced productive 40S supply but differ in the RNA intermediates retained, the assembly factors sequestered and the opportunities for compensation.

| Maturation transition | Dedicated factors and functional landmarks | Consequence of failure |
|---|---|---|
| Early processome recruitment | `UTP15`, `UTP4`, `WDR43`, `NOL11` and associated organizers establish a processing-competent particle on the nascent precursor. | Defective coordination of precursor folding and cleavage; substantial nucleolar stress can develop despite continued precursor production. |
| U3-guided folding and cleavage | `RRP9`, `PDCD11`, `UTP24`, `BMS1`, `RCL1`, `KRR1`, `NOC4L`, `RBM19` and associated modules organize the future 40S body and platform. | Accumulation or degradation of improperly processed intermediates, reduced 18S production and increased demand for RNA surveillance. |
| Processome remodeling and pre-40S formation | `UTP14A`–`DHX37`-dependent U3 displacement, release of early factors and maturation involving `BUD23`, `DIMT1` and other 18S-associated enzymes. | Failure to complete essential RNA conformational changes or establish the correct assembly state. Loss of an enzyme's structural contribution can differ from loss of its catalytic activity alone. |
| Nuclear maturation and export competence | `RRP12`, `BYSL`, `LTV1`, `TSR1`, `RIOK2`, `PNO1` and associated factors stabilize immature particles and support progression toward cytoplasmic maturation. | Nuclear retention, abnormal particle delivery or depletion of recyclable assembly factors. |
| Head remodeling, final cleavage and release | `LTV1` and `BYSL` disengagement, `RIOK2`-dependent progression, `PNO1` organization of the 18S 3′ region, `NOB1` cleavage and `RIOK1`-dependent terminal remodeling. | Persistent immature particles and delayed factor recycling despite substantial prior assembly. |

U3 base-pairing organizes the nascent 18S region while preventing premature formation of mature intramolecular contacts. Its displacement is therefore as important as its recruitment. Alternative orders of early spacer removal in human cells converge on pre-18S intermediates including 21S and 18S-E. The latter retains an ITS1 extension that must be removed to establish the mature 18S 3′ end. An early processome defect and a terminal `NOB1` defect can thus produce similar mature-subunit deficits while affecting very different RNA species.

Cleavage competence depends on particle architecture. `UTP24` supplies a conserved catalytic contribution to early processing, whereas the `BMS1`–`RCL1` module couples a GTP-dependent assembly transition to processing competence. Do not assign independent nuclease activity to every cleavage dependency. Likewise, the RIO kinases participate in nucleotide-dependent maturation and release rather than a generic kinase-signaling pathway.

Route primary precursor deprivation to `m13_pol_i`, shared snoRNP machinery to `m14_snornp`, dedicated LSU maturation and 5S RNP surveillance to `m16_pre60s`, and structural RPS insufficiency or `TSR2`-dependent delivery to `m17_rps`.

## Resolve the characteristic expression imbalance

A particularly informative pre-40S phenotype is **selected nonstructural assembly and maintenance transcripts UP alongside structural ribosome and translation-capacity transcripts DOWN**. This mismatch can arise because cells continue investing in particle production while an obligatory maturation step prevents productive output.

Resolve three branches separately:

- **Assembly imbalance:** Continued precursor and protein delivery generates incomplete particles, unincorporated proteins and demand for surveillance or selective disposal. A late recycling defect can recruit upstream nucleolar machinery as strongly as an early processing defect.
- **Translation-capacity contraction:** Reduced replenishment of mature 40S particles can suppress the structural and elongation arms of `[MOD-RIBO]` and growth-dependent branches of `[MOD-ANAB]`. This differs from downstream translation inhibition accompanied by relative enrichment of ribosomal transcripts.
- **Nucleolar surveillance:** When the RPL5–RPL11–5S rRNA surveillance connection remains functional, impaired assembly can inhibit MDM2 through the available 5S RNP and engage `[MOD-P53]`. Resolve subsequent `[MOD-E2F-REP]` and `[MOD-G2M]` contraction from checkpoint execution and phase occupancy. Neither surveillance nor assembly imbalance requires `RPL5` or `RPL11` RNA induction.

In poly(A)-captured data, reduced rRNA production alone does not explain relative enrichment of maintained mRNAs. Distinguish selective assembly compensation from compositional effects caused by contraction of abundant growth-associated mRNAs.

### Processome-associated directional anchors

The following distinctions refine the Core modules, particularly in extensive K562 responses.

| Branch | Preferred direction when recruited | Discriminating exceptions |
|---|---|---|
| Pre-18S assembly | **UP:** `NOC4L`, `KRR1`, `BUD23`, `METTL5`; extend through `RBM19`, `LTV1`, `DIMT1`, `PNO1`, `TSR3`, `CMSS1`, `PDCD2L`. | Checkpoint-dominant withdrawal can instead reduce individual assembly factors, notably `NOC4L`. |
| Translation machinery | **UP:** `EIF5`. **DOWN:** `EIF3F`, `EIF3H`, `EIF3L`, `EIF4B`, `TPT1` and supported structural and elongation components of `[MOD-RIBO]`. | `EEF2`, `EEF1D`, `PABPC1`, `BTF3` and `UBA52` need not fall together. |
| RNA surveillance and adaptation | **UP:** `ZNF598`, `UPF3B`, `MAGOH`, `SNW1`, `STRAP`, `ZFR`, `DHX36`, `DUS1L`, `RPUSD1`. | `RNF10` can decrease despite `ZNF598` induction. Neither sign alone establishes the extent of ribosome collisions. |
| Cross-subunit maintenance | **UP:** `EBNA1BP2`, `GNL2`, `WDR12`, with additional LSU assembly factors in extensive responses. | `FBL` can decrease even when `NOP58` increases. Cross-subunit compensation does not relocate the primary lesion to the LSU. |
| Stress and metabolic allocation | **UP:** `IFRD1`, `BTG1`, `DDIT3` in compatible responses. **DOWN:** `PSAT1` when growth-associated serine demand contracts. | Selective `EIF2AK4` or `EIF2B3` induction does not establish a complete `[MOD-ISR]`. Retain `PSAT1` repression unless independent evidence favors adaptive serine synthesis. |

Central U3 organizers and the `AATF`–`NGDN`–`NOL10` early processing complex can affect several transitions simultaneously. In extensive responses, look beyond the proximal assembly factors for coherent extensions:

- **Broader ribosome production UP:** `UTP4`, `WDR43`, `RRP9`, `GTPBP4`, `RPF2`, `EIF6`, `RPF1`, `DDX27`, `NMD3`, `ZNHIT6`, `DDX50`, `GNL3`, `RRS1`, `LYAR`.
- **RNA processing and surveillance UP:** `EXOSC1`, `EXOSC8`, `ZCCHC7`, `UPF3A`, `MAGOHB`, `RP9`, `PPIE`, `CCDC174`, `SF3B2`, `SNRPA1`, `PDCD7`.
- **Translation support and RNA modification UP:** `POLR3C`, `POLR3D`, `TRIT1`, `YRDC`, `EIF1B`, `PAIP1`, `EIF4ENIF1`.
- **Selective disposal and trafficking UP:** `WAC`, `UBE2L6`, `UBE2J2`, `PSME2`, `COPS6`, `KCMF1`, `NBR1`, `ATG3`, `ATG10`, `ATG101`, `VPS37A`, `SCARB2`, `SCFD1`, `KTN1`.
- **Genome maintenance UP for compatible multifunctional lesions:** `RAD50`, `RPAIN`, `RFC2`, `ERCC1`, `TOPBP1`.

These extensions can coexist with **DOWN** `HSPA8`, `HSPA5` and `HSP90B1` as nascent-client demand falls. Resolve `[MOD-CYTO-FOLD]`, `[MOD-ER-UPR]` and `[MOD-STRESS-AUTO]` independently; increased disposal investment is compatible with reduced folding demand.

## K562: the structural-40S-like discovery neighborhood

An early platform-assembly factor, a later head-remodeling factor and a less fully characterized nuclear protein converge unusually closely on structural small-subunit insufficiency in K562.

| Depleted factor | Detected changes in K562 | Interpretation |
|---|---:|---|
| `KRR1` | ~1,469 | Early SSU platform organization has extensive downstream leverage. |
| `LTV1` | ~1,722 | A late head-assembly defect can rival or exceed early processome failure. |
| `DNTTIP2` | ~1,828 | Strong empirical SSU-associated phenotype despite incomplete mechanistic assignment. |

For all three, `RPS12` depletion was the closest established reference profile, with response cosine similarities of approximately 0.66–0.67. Concordance with `TSR2` and structural 40S perturbations including `RPS19`, `RPS7` and `RPS15A` strengthens the functional association. Use `m17_rps` as a complementary source of empirical neighbors.

**For `DNTTIP2`, transfer the observed SSU-associated phenotype without asserting direct particle binding, a specific U3 cleavage function or an export reaction.** Its empirical neighborhood overrides a weak accessory-factor prior in K562, not the need to establish the mechanism or leverage in another cellular state.

### Shared response architecture

Expect extensive, often UP-skewed remodeling without canonical p53 induction. Alongside the processome-associated anchors, prioritize:

- **Assembly and RNA handling UP:** `PNO1`, `TSR3`, `DDX50`, `ZNHIT6`, `BOP1`, `RPF1`, `RPF2`, `NMD3`, `SDAD1`, `EXOSC8`, `EXOSC10`, `UPF3B`, `PAIP1`, `PQBP1`.
- **Selective disposal and transport UP:** `STUB1`, `UBE2D2`, `UBE2L6`, `NUB1`, `KTN1`, `SCFD1`, `KIF5B`, with the supported cargo-handling branch of `[MOD-STRESS-AUTO]`.
- **Nuclear-encoded mitochondrial maintenance UP:** `NDUFAF8`, `TIMMDC1`, `COX19`, `NDUFB9`.
- **Concentrated negative arm:** selected structural and elongation transcripts from `[MOD-RIBO]`, particularly `EEF1A1`, `EEF1B2`, `EEF1G`, together with `TPT1`, `RRM2`, `PCLAF`, `PHGDH`, `PSAT1` and `SHMT2` where supported.

K562-specific increases in `TMEM14C`, `SLC25A37` and `HMBS` can reflect heme-associated demand without establishing erythroid differentiation. Selected mitochondrial-genome transcripts such as `MT-ND4L`, `MT-ND2` and `MT-ATP6` can decline despite increased nuclear-encoded maintenance.

### Target-specific discriminators

| Perturbation | Additional preferred UP in K562 | Additional preferred DOWN in K562 |
|---|---|---|
| `KRR1` | `PACC1`, `ERCC8`, `ZMYM3`, `KAT2A`, `FKBP15`, `RAD51D`, `HGH1`, `HAUS3`, `SLC25A32`, `USP45`, `ZBED4`, `PCBD2` | `BICD2`, `CCAR2`, `HJURP`, `INCENP`, `SPC24`, `TNFRSF1A`, `TBK1`, `RPL18`, `RPL29`, `RPL23A`, `RPS28`, `RPL41` |
| `LTV1` | `TMEM80`, `PRMT6`, `BCR`, `TBC1D31`, `RNF31`, `PPP3CC`, `ST3GAL3`, `HAUS3`, `TIGD5`, `MTERF3`, `TMEM129`, `HGH1` | `VCPIP1`, `NPAT`, `PHF20`, `PIGW`, `TMEM131L`, `UNKL`, `FAM177A1`, `TUBGCP4`, `INCENP`, `HJURP`, `STT3A`, `PIK3CB` |
| `DNTTIP2` | `PACC1`, `ZNF248`, `PHF13`, `PPP3CC`, `MLLT1`, `ZMYM3`, `FKBP15`, `CAMK2G`, `TIGD5`, `ZNF766`, `HSF2`, `MTFR2` | `CLDND1`, `SPAG5`, `PIF1`, `TPST2`, `INCENP`, `WDR6`, `RPL19`, `PIK3CB`, `SPC24`, `RNF10`, `NCAPG2`, `RPS28` |

The intersections are particularly informative:

- **All three:** `INCENP` DOWN.
- **`KRR1` and `LTV1`:** `HJURP` DOWN but `HAUS3` UP.
- **`KRR1` and `DNTTIP2`:** `PACC1`, `ZMYM3`, `FKBP15` UP with `RPS28`, `SPC24` DOWN.
- **`LTV1` and `DNTTIP2`:** `PPP3CC`, `TIGD5` UP with `PIK3CB` DOWN.

Selective centromere and chromosome-segregation transcript loss does not establish wholesale `[MOD-G2M]` contraction. Likewise, `ERCC8` and `RAD51D` induction after `KRR1` depletion argues against indiscriminate repression of genome-maintenance genes.

## HCT116: shared nucleolar stress with distinct positive responses

In HCT116, `UTP15` and `NIP7` depletion converge with perturbations affecting precursor production or other nucleolar maturation stages, including `RRN3`, `POLR1E`, `EIF6`, `NLE1` and `DDX24`. Response similarities of approximately 0.35–0.42 support a shared nucleolar stress and growth-restriction component, not equivalence of the underlying lesions.

`UTP15` depletion produced approximately **1,008** detected changes despite relatively low baseline target transcript abundance. `NIP7`, which contributes to human pre-18S processing, produced approximately **454**. Both favor **`MTBP` and `CCDC150` DOWN**, with distinct extensions into replication-associated chromatin, genome maintenance and regulatory metabolism.

| Expression branch | `UTP15` depletion | `NIP7` depletion |
|---|---|---|
| Replication, repair and cell-cycle contraction | **DOWN:** `FAM111B`, `GAS2L3`, `MUTYH`, `MTBP`, `EXO1`, `DEPDC1`, `SFR1`, `CCDC150`, `CDK2`, `GINS1` | **DOWN:** `MTBP`, `CXXC1`, `CCDC150`, `LIN52`, `RNASEH2A`, `NEIL3` |
| Additional negative specificity | **DOWN:** `H2AC12`, `PCK2` | **DOWN:** `H2AC11`, `MACROH2A2`, `APOLD1`, `ADCY3`, `CTSZ`, `ARHGEF39` |
| Selective positive remodeling | **UP:** `ALOX5AP`, `INKA2`, `SULF2`, `NBPF26`, `RASGEF1A`, `SUSD6`, `TRIM35`, `PANK1`, `ENPP4`, `RETREG1`, `PTGES`, `RIN1` | **UP:** `RARA`, `RARG`, `SPRING1`, `SLC8B1`, `ADGRF1`, `LYSMD2`, `IQCE`, `ACSS2`, `PLCD3`, `NR1D1`, `ZNF518B`, `NBPF12` |

**`UTP15`:** Coordinated loss of `MTBP`, `GINS1`, `CDK2` and `EXO1` supports substantial replication withdrawal. `ALOX5AP` and `PTGES` induction need not extend into an inflammatory program. Preserve `PCK2` repression rather than assigning a presumed stress-induced metabolic increase.

**`NIP7`:** Retain the narrower replication and chromatin component alongside the distinctive `RARA`–`RARG`–`NR1D1` and `SPRING1`–`ACSS2` increases. These do not establish retinoid-driven differentiation or complete sterol-pathway induction. `CTSZ` loss is an important exception to generalized lysosomal induction.

Retain replication-dependent histone calls where the assay reliably measures the relevant transcripts. Neither profile is adequately reconstructed from `[MOD-P53]` alone.

## K562–HepG2 reversals: replication, mitosis, FDXR and lipid metabolism

Several early processome and export factors produce opposite signs in K562 and HepG2 despite substantial responses in both. `PDCD11` is particularly instructive: nearly 1,500 transcripts can change in each background while numerous biologically informative responders reverse.

The following are **observed target-specific directional contrasts**, not a rule for all 40S perturbations.

| Depleted factor | Approximate sign reversals | K562 **UP** / HepG2 **DOWN** | K562 **DOWN** / HepG2 **UP** |
|---|---:|---|---|
| `PDCD11` | 120 | `SLC25A38`, `GTF3C5`, `SAP30`, `JADE1`, `NUP54`, `INTS13`, `EXOSC9`, `NOL12`, `MIS18BP1`, `ASF1B` | `MT2A`, `PIK3R2`, `FDXR`, `KIAA0232`, `GOT1`, `DHCR24`, `HMGCS1`, `OST4` |
| `UTP15` | 105 | `DIAPH3`, `SAP30`, `VRK1`, `RNF115`, `NFE2L3`, `HAUS1`, `NUFIP1`, `ARMC1`, `CLSPN`, `CENPN` | `FDXR`, `HSPA4L`, `DHCR24`, `CTSA`, `PLEKHB2`, `BCAP31`, `ATP1A1`, `IDH2` |
| `NOL11` | 99 | `NDC80`, `FGFR1`, `DIAPH3`, `RAD51AP1`, `TMEM237`, `E2F1`, `ORC6`, `CHEK1`, `CCNA2`, `MCM8` | `B4GALT5`, `FDXR`, `PELO`, `MSRB1`, `AP1S1`, `FLNB`, `PLEKHB2`, `IDH2`, `DHCR24`, `SH3BGRL3` |
| `RCL1` | 48 | `CENPK`, `RECQL`, `FANCI`, `RBBP8`, `ORC6`, `MIS18A`, `OSGEP`, `GTPBP3`, `RFC2`, `PUS1` | `GOT1`, `SLC38A2`, `DHCR24`, `MAP1LC3B` |
| `RRP12` | 46 | `NUF2`, `USP13`, `RAD51AP1`, `ORC6`, `RFC2`, `ZCCHC3`, `FOXM1`, `CENPK`, `NGDN`, `VRK1` | `FDXR`, `CTSA`, `DHCR24` |

### Replication and mitosis

`ORC6` favors K562 UP/HepG2 DOWN after `NOL11`, `RCL1` and `RRP12` depletion. `RFC2` follows this pattern for `RCL1` and `RRP12`; `RAD51AP1` does so for `NOL11` and `RRP12`.

- **`NOL11`** provides particularly strong evidence for retained or enriched K562 replication-associated transcription, including `E2F1`, `CHEK1`, `CCNA2` and `MCM8`.
- **`RRP12`** supports K562 induction of `FOXM1`, `NUF2` and `CENPK` despite reduced delivery of productive small subunits.
- **`UTP15` and `RCL1`** respectively support K562 increases in `HAUS1` and `MIS18A`, transcripts that can decline in more limited checkpoint-associated processing defects.

These signs can reflect phase redistribution, retained replication programs or selective genome-maintenance requirements. They do not imply faster division. They are compatible with loss of other proliferation-associated transcripts elsewhere in the SSU pathway.

### FDXR and metabolic allocation

**`FDXR` DOWN in K562 and UP in HepG2** is supported after `PDCD11`, `UTP15`, `NOL11` and `RRP12` depletion. Competent p53 signaling provides a rationale for HepG2 induction. The K562 decrease is independently observed, not inferred from p53 deficiency. Do not automatically extend this pair to `RCL1`.

**`DHCR24` DOWN in K562 and UP in HepG2** is the most consistent lipid-related reversal, occurring for all five factors. `PDCD11` additionally supports the same direction for `HMGCS1`. These observations override a simple expectation of sterol repression during HepG2 proliferative withdrawal without establishing induction of every SREBP target.

Other metabolic distinctions remain target-specific:

- `GOT1` reverses after `PDCD11` and `RCL1` depletion.
- `IDH2` reverses after `UTP15` and `NOL11` depletion.
- `SLC38A2` reverses after `RCL1` depletion.

### Turnover and trafficking

`CTSA` reverses for `UTP15` and `RRP12`, `PLEKHB2` for `UTP15` and `NOL11`, and `MAP1LC3B` for `RCL1`. Extensive positive maintenance remodeling in K562 therefore does not imply induction of each lysosomal or autophagy-associated transcript.

When transferring these observations beyond the training references, reconstruct checkpoint execution, phase occupancy, sterol feedback and organelle demand separately. The recurrence of a reversal identifies a sensitive regulatory decision, not a transferable cell-line label.

## Obligatory early transitions: the BMS1 checkpoint-dominant phenotype

Loss of the `BMS1`-dependent GTPase transition can impair productive assembly sufficiently to generate a broad, bidirectional response in a checkpoint-competent cell. The characteristic combination is:

- **`[MOD-P53]` UP**, with `MDM2`, `RPS27L`, `TP53I3`, `FDXR`, `ZMAT3` and `RRM2B` particularly informative.
- **`[MOD-E2F-REP]` and `[MOD-G2M]` DOWN** when checkpoint signaling propagates into sustained withdrawal. The reciprocal `RRM2B` UP/`RRM2` DOWN pattern distinguishes stress-associated nucleotide maintenance from proliferative demand.
- **Nucleotide and one-carbon branches of `[MOD-ANAB]` DOWN**, with `PHGDH` repression possible without matching `PSAT1` repression.
- **Selective maintenance UP** through `KRR1`, `EIF6`, `DDIT3`, `ZFAND2A` and supported recycling machinery.

The important exception is that **`NOC4L` and `EXOSC8` can decrease**. In this state, withdrawal from growth-associated nucleolar investment can outweigh compensatory induction of individual processome or surveillance factors. `NPM1`, `FBL` and `NOP56` can fall concurrently.

A developed negative arm may extend beyond canonical proliferative anchors to `SHCBP1`, `NUMA1`, `CEP250`, `NUP107`, `RCCD1`, `CENPS` and `NSL1`. Translation and transport investment can contract through `DNAJC2`, `EIF4A1`, `EIF4A2`, `IPO5` and `XPOT`; reduced ER client demand can additionally lower `RCN1`, `SEC11A` and `TMX1` alongside the contraction branch of `[MOD-ER-UPR]`.

Selective increases in `ZFAND2B`, `SLC38A2`, `EIF2AK4`, `UBE2J2`, `TMEM129`, `GLRX5`, `FDX1`, `NDUFA11`, `NDUFB8`, `NDUFV3`, `TIMMDC1`, `UQCR11`, `COX5B` and `COX6C` can accompany this withdrawal. In HepG2, `GPAM` and `SCAP` can remain inducible. Neither the respiratory increases nor the lipid-associated exceptions establish wholesale organelle expansion.

## Export competence and terminal cytoplasmic maturation

Late maturation failure can be as consequential as early processome failure. Persistent immature particles sequester assembly factors, block their return to the nucleus and progressively reduce the supply of functional 40S subunits.

### RRP12 and LTV1: delivery versus head assembly

`RRP12` links nuclear maturation to export competence. Its depletion can combine nucleolar stress, a structural-40S-like supply deficit and strong context-dependent proliferative remodeling. Use the `RRP12` reversal record above rather than inferring universal cell-cycle contraction. Particle-specific retention does not itself predict changes across nuclear-pore or karyopherin transcripts.

`LTV1` helps maintain an intermediate head-assembly state until remodeling permits the mature arrangement of structural proteins. Its depletion can compromise assembly itself, not merely delay release from an otherwise completed particle. The extensive K562 phenotype is therefore mechanistically plausible despite its comparatively late position.

### PNO1: RNA docking and final cleavage licensing

`PNO1` organizes the immature 18S 3′ region and cooperates with `NOB1` in final cleavage. Disruption of this interface can strongly restrict proliferation without producing the extensive upstream compensation characteristic of some recycling defects.

In a checkpoint-competent colorectal background, favor a **DOWN-dominant replication, mitotic and metabolic response** with selective positive feedback:

- **UP:** `RPS27L`, `IFRD1`, `EIF5`; additional candidates include `PDCD2`, `GNL2`, `SDAD1`, `EIF3J`, `TSC22D1`, `PHLDA1`, `TNFRSF12A` and `DUSP4`. `PMAIP1` is a selective priming candidate rather than evidence of an entire apoptotic program.
- **DOWN:** The replication and nucleotide-supply branches of `[MOD-E2F-REP]`, particularly the `MCM4`–`MCM6` and `MCM10` neighborhood, with extensions through `DNA2`, `RPA1` and `ESCO2`.
- **DOWN:** Supported `[MOD-G2M]` components, with additional specificity from `PTTG1`, `CENPA`, `CDCA3`, `SKA2`, `CEP135`, `ZNF207` and `DCTN3`.
- **DOWN:** `RPS9`, `MTHFD2`, `PHGDH` and `PSAT1`, with possible loss of sterol, membrane and ER-maintenance investment through `SREBF2`, `INSIG1`, `IDI1`, `SLC25A1`, `NPC2`, `TECR` and `GPX8`.

`CARS1`, `EIF4A3`, `MRPS14` and `DDIT4` can also decline. `RPS27L` induction alone does not establish comprehensive p53 activation, and `RPS9` repression does not establish family-wide structural ribosome loss. Avoid assuming compensatory induction of `NOB1`, `TSR1`, `LTV1` or `BUD23` merely because they participate in related maturation steps.

### RIOK2: impaired remodeling and factor recycling

A characteristic `RIOK2` phenotype in p53-deficient cells is **extensive upstream nucleolar compensation despite a downstream maturation bottleneck**. Failure to recycle assembly factors can sustain demand for particle production while reducing productive output.

- **Upstream assembly UP:** `NOC4L`, `KRR1`, `BUD23`, `UTP4`, `RRP9`, `WDR43`, `METTL5`, with broader recruitment of `DKC1`, `GAR1`, `NOP58`, `NMD3` and `RPF2`.
- **Translation adaptation and maintenance UP:** `EIF5`, `IFRD1`, `DDIT3`, `ZFAND2A`, `BTG1`, with `WDR74`, `NSUN5`, `ZNF598`, `UPF3B`, `EIF1B` and `PAIP1` as extensions.
- **Structural and elongation investment DOWN:** Include the supported `[MOD-RIBO]` contraction, with `RPS13`, `RPL10`, `RPL15` and `EEF2` useful discriminators. `FBL` can decrease despite the positive nucleolar arm.
- **Selective proliferation and anabolism DOWN:** `PCLAF`, `RRM2`, `TK1`, `MKI67`, `NUSAP1`, `CCNB1`, `AURKB`, `PHGDH`, `PSAT1`, `SHMT2`, `SLC7A5` and `ACLY` where supported.

Membrane maintenance can diverge from bulk anabolic demand: **`CHPT1` and `AGPAT1` can increase despite `ACLY` loss**. Selective nuclear-encoded maintenance candidates include `ATP5IF1`, `COA8`, `GAMT`, `PAM16`, `MPC1`, `ISCU`, `NDUFAF2`, `SDHAF3` and `TIMM9`.

Do not infer obligatory `MTHFD2`, `SLC1A5`, `FASN` or glycolytic repression. Extensive assembly compensation can occur without complete ISR, exosome, lysosomal or mitochondrial ribosome induction.

### RIOK1: terminal release and proofreading

In checkpoint-competent cells, failure of terminal nucleotide-dependent release can combine broad surveillance induction, structural translation contraction and strong proliferative withdrawal. Unlike the checkpoint-dominant `BMS1` pattern, **`DKC1`, `NOC4L` and `NOL7` can increase** despite reduced mature 40S output.

Prioritize a coherent `[MOD-P53]` response with `TP53I3`, `RPS27L`, `FDXR`, `RRM2B` and `TRIAP1`, accompanied by `IFRD1`. Strong `[MOD-E2F-REP]` and `[MOD-G2M]` contraction can extend through `TUBA1C`, `MZT1`, `CHAF1A` and `HLTF`. Structural `[MOD-RIBO]` repression can span both subunits, with `PHGDH` and `SLC3A2` marking reduced biosynthetic investment.

A distributed positive maintenance arm may include `EI24`, `NINJ1`, `ISCU`, `BLOC1S2`, `CDK2AP1`, `KLF6`, `ZNF598`, `ABCF1`, `EMC8`, `UBE2J2`, `CREB3`, `STUB1`, `RAB5C`, `ATP6V0D1`, `MFSD12`, `AP5B1` and `DNAJC5`.

Strong checkpoint output does not require detectable `CDKN1A` induction or `FOXM1` repression. Treat `GOT1`, `ORC6`, `NCAPD3`, `PRIM1`, `SMC3`, `FADS1`, `CRELD2`, `TET1` and `WDR77` as lower-confidence extensions unless the particular response resolves their variable directions.

## Accessory and incompletely characterized dependencies

### Selective surveillance without processome collapse

A partially buffered pre-18S defect can produce focal surveillance without structural ribosome repression. In a checkpoint-competent cell, isolated `MDM2` induction is compatible with limited p53 feedback. `EXOSC5` induction is a plausible proximal response when defective precursor accumulation increases surveillance demand.

Selective maintenance candidates include `SELENOS`, `IBTK`, `GRN` and `CTSD`, with the latter pair supporting a limited lysosomal response. `HAUS1` and `MIS18A` can decrease in a restricted spindle or centromere response, subject to the target-specific K562 exceptions above.

Neither isolated `MDM2` nor `EXOSC5` induction warrants expansion into its entire associated program. A buffered lesion can leave both structural translation transcripts and metabolic investment largely unchanged.

### RPS19BP1/AROS: checkpoint-dominant accessory insufficiency

`RPS19BP1` supports pre-18S maturation and has additional SIRT1-associated regulatory connections. Its depletion can produce a moderate checkpoint and proliferation phenotype in p53-competent cells without extensive structural-40S compensation.

Favor selective `[MOD-P53]` induction centered on `CDKN1A`, `MDM2`, `RPS27L`, `GADD45A`, `BTG2` and `FDXR`, with `PMAIP1`, `CYFIP2` and `TSC22D1` as supported extensions.

The negative arm preferentially involves licensing, nucleotide supply, replication-coupled chromatin and selected late-cycle components of `[MOD-E2F-REP]` and `[MOD-G2M]`. In a developed response, additional decreases can include `POLQ`, `BRIP1`, `BLM`, `RMI1`, `GMNN`, `ESCO2`, `DSCC1`, `NUDT1`, `DNAJC9`, `KNTC1` and `SHCBP1`. `SHMT2`, `SCD`, `PDIA4`, `GPX8` and sometimes `SLC7A11` can decline.

The SIRT1 association does not establish a generalized sirtuin-regulatory response. Prefer the selective checkpoint arm over automatic induction of nucleolar assembly, heat-shock or nutrient-stress machinery.

### Weak SSU associations

When evidence supports only a peripheral relationship to pre-18S maturation, a limited decline in proliferation-associated transcripts may be the most defensible prediction, even in p53-competent HepG2. Look for selective decreases in `PCLAF`, `ATAD2`, `MCM3`, `MCM7`, `CDT1`, `RFC5`, `CDCA2`, `TROAP`, `KIF4A` and `MTHFD2`, with `SLBP`, `DNAJC9`, `ANP32B` or `RBL1` as possible extensions. `RBL1` RNA can decline with proliferative entry despite the inhibitory function of its protein product.

No positive module is obligatory. This conservative prior applies to **weak functional and empirical evidence**, not unfamiliar gene names. The `DNTTIP2` response in K562 illustrates how a strong structural-40S-like neighborhood can overturn it.

## Final SSU-specific discrimination

Before completing a pre-40S prediction, resolve four questions:

1. **Is the limiting event particle formation, export competence, cleavage or factor recycling?** A recycling defect can recruit upstream assembly machinery as extensively as an early organizer defect.
2. **Which arms of `[MOD-RIBO]` diverge?** Preserve assembly-factor induction alongside structural repression where supported, including `EIF5` versus selected eIF3 subunits and `FBL` versus `NOP58`.
3. **Does the particular target support withdrawal or phase-specific retention?** Apply the `PDCD11`, `UTP15`, `NOL11`, `RCL1` and `RRP12` reversal evidence before extending replication and mitotic modules.
4. **Which metabolic exceptions survive the growth response?** Resolve `FDXR`, `DHCR24`, `GOT1`, `IDH2` and individual recycling transcripts from the target-specific evidence rather than assigning one sign to mitochondrial, lipid or maintenance investment.

The most discriminating feature of pre-40S maturation failure is the mismatch between **continued investment in assembling and maintaining ribosomes, reduced supply of translation-competent small subunits, and the cell-dependent decision to maintain or withdraw from proliferation**.
