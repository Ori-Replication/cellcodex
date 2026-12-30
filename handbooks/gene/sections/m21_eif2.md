# eIF2 Ternary-Complex Supply and eIF2B Nucleotide Exchange

**Distinguish loss of the initiator-tRNA carrier from loss of its recycling activity.** Both restrict the supply of eIF2–GTP–Met-tRNAᵢ ternary complexes without requiring primary activation of an eIF2α kinase. Their sustained transcriptional consequences differ in the training archive:

- **Direct eIF2 depletion:** extensive compensatory induction, particularly of translation machinery, RNA maintenance and trafficking transcripts, alongside severe proliferative repression.
- **eIF2B depletion:** a more DOWN-weighted response, with selective nutrient adaptation and stress transcription amid extensive contraction of proliferative, RNA-production and metabolic infrastructure.

The critical variable is **residual ternary-complex flux**. Partial restriction can favor translation of adaptive regulators even as bulk initiation declines. Near-exhaustion of carrier or exchange capacity can compromise adaptive translation itself. Neither growth arrest nor response breadth directly measures ISR competence.

## Carrier abundance versus nucleotide exchange

### eIF2: stoichiometric initiator-tRNA delivery

Functional eIF2 contains one copy each of three noninterchangeable subunits.

| Gene | Subunit | Limitation after depletion |
|---|---|---|
| `EIF2S1` | eIF2α | Fewer intact carriers and less substrate for Ser51 phosphorylation; loss of a regulatory interface with eIF2B. |
| `EIF2S2` | eIF2β | Impaired heterotrimer function and productive interactions with initiation and exchange factors. |
| `EIF2S3` | eIF2γ | Loss of the GTPase core providing the nucleotide-binding pocket and major initiator-tRNA contacts. |

GTP-bound eIF2 binds methionylated initiator tRNA and delivers it to the initiating ribosome. Following GTP hydrolysis and release, GDP-bound eIF2 must undergo nucleotide exchange before another productive cycle. Depleting an obligatory constituent limits the number of carriers available to cycle; excess partner subunits cannot replace it.

**`EIF2S1` depletion is not equivalent to eIF2α dephosphorylation.** Reduced absolute phospho-eIF2α abundance can coexist with profound initiation restriction because the functional heterotrimer pool has contracted. Conversely, a high phosphorylated fraction of the residual pool does not establish phosphorylation as the principal limitation.

### eIF2B: regeneration of usable carrier

eIF2B accelerates GDP release from eIF2, permitting GTP rebinding and subsequent initiator-tRNA loading. The mammalian decamer contains two copies of each of five subunits.

| Gene | Subunit | Principal contribution |
|---|---|---|
| `EIF2B1` | α | Regulatory core assembly and recognition of inhibitory phosphorylated eIF2. |
| `EIF2B2` | β | Regulatory core organization, substrate engagement and higher-order assembly. |
| `EIF2B3` | γ | Integrity and function of the catalytic arm, including association with eIF2Bε. |
| `EIF2B4` | δ | Regulatory core organization and coupling of eIF2 recognition to exchange. |
| `EIF2B5` | ε | Catalytic exchange activity; its C-terminal domain promotes nucleotide release from eIF2γ. |

The α₂β₂δ₂ regulatory core and paired γε catalytic arms cooperate in efficient exchange. **Regulatory does not mean dispensable.** `EIF2B2` depletion can disrupt productive holoenzyme assembly, while `EIF2B3` depletion can compromise the catalytic arm despite retention of the principal catalytic subunit. Residual subcomplexes may retain exchange activity, making functional restriction nonlinear with transcript depletion.

Exchange failure leaves too little GTP-loaded carrier available even when total eIF2 and charged initiator tRNA remain abundant.

### Distinguishing direct depletion from regulated inhibition

| Lesion | Proximal limitation | What dephosphorylation can accomplish |
|---|---|---|
| eIF2 depletion | Too few competent carrier molecules. | Relieve any superimposed inhibition, but not replace missing carrier. |
| eIF2B depletion | Insufficient productive exchange machinery. | Improve use of residual machinery, but not reconstruct missing holoenzyme. |
| Kinase-mediated eIF2α phosphorylation | Phosphorylated eIF2 engages eIF2B in an inhibitory binding mode, restricting exchange for the remaining substrate pool. | Relieve the initiating inhibition when carrier and exchange capacity remain intact. |

Because eIF2B is less abundant than eIF2, phosphorylation of a fraction of the carrier pool can substantially restrict recycling. Direct eIF2B depletion instead reduces productive exchange capacity itself.

An ATF4-associated response to either depletion does not establish upstream kinase activation, tRNA undercharging or mitochondrial stress. Route primary uncharged-tRNA sensing to `m20_charging`, mitochondrial precursor stress to `m02_mt_import`, and downstream ribosome recruitment, scanning and elongation defects to `m22_translation`.

## The window for adaptive translation

After translation of the permissive upstream open reading frame in `ATF4` mRNA, the scanning ribosome must reacquire ternary complex. Rapid reacquisition favors initiation at an inhibitory upstream ORF overlapping the ATF4 coding region. Delayed reacquisition can bypass that inhibitory start while still permitting initiation at the ATF4 coding sequence.

This creates a nonmonotonic relationship between initiation restriction and adaptive output:

| Residual capacity | Expected consequence |
|---|---|
| **Largely preserved** | Spare carrier or exchange capacity buffers the lesion; little adaptive transcription may be detectable. |
| **Substantially restricted but functional** | Preferential ATF4 translation becomes favorable. Recruit `[MOD-ISR]` alongside independently supported growth contraction. |
| **Severely exhausted** | Reacquisition may become too slow even for productive ATF4 initiation. Extensive repression can persist without proportionately stronger ISR induction. |

For both target families, prioritize coherent `TRIB3`, `DDIT3`, `PPP1R15A` and `CEBPB` induction over isolated `ATF4` RNA elevation. `IFRD1` is particularly informative in exchange restriction because reduced initiation can also increase its transcript stability through uORF-dependent regulation.

`PPP1R15A` induction recruits phosphatase-mediated feedback against eIF2α phosphorylation. It neither identifies phosphorylation as the original lesion nor guarantees recovery from structural depletion.

Direct ternary-complex restriction does not establish a comprehensive starvation response. In particular, require additional evidence for `ASNS`, `CHAC1`, `ATF3`, `CTH`, `FGF21`, `GDF15` or broad aminoacyl-tRNA synthetase induction.

## Direct eIF2 depletion: compensation despite growth contraction

Strong `EIF2S1` and `EIF2S3` perturbations in K562 and HepG2 produced extensive responses involving both directions. Recover the compensatory component rather than allowing the pronounced `[MOD-E2F-REP]`, `[MOD-G2M]` and lipid-associated `[MOD-ANAB]` contraction to dominate the prediction. Severe `EIF2S2` insufficiency shares the carrier bottleneck, but the precise signed exceptions established for the other subunits are not established for `EIF2S2`.

### Translation and RNA maintenance

Favor the **UP or relative-enrichment branch of `[MOD-RIBO]`** when carrier supply limits initiation downstream of ribosome production. Particularly useful candidates include `EIF3A`, `EIF3D`, `EIF3K`, `RACK1`, `EEF1B2`, `RPLP1`, `RPL13`, `RPL19`, `RPS12` and `RPS18`. `RPS15`, `RPL7A`, `RPL23A` and `RPL22` can instead decrease.

RNA production and surveillance show substantial internal divergence:

| Direction | Carrier-associated candidates |
|---|---|
| **UP — selective assembly and maturation** | `UTP4`, `IMP4`, `PAK1IP1`, `NOP58`, `DKC1`, `NOP10`, `WDR43`, `NOC4L`, `KRR1`, `LTV1`, `BYSL` |
| **UP — RNA handling and translation support** | `EIF4G3`, `TPT1`, `EXOSC5`, `EXOSC8`, `RBM39` |
| **DOWN — competing loss of growth-associated RNA investment** | `NPM1`, `NCL`, `FBL`, `IMP3`, `EXOSC6`, `EXOSC7`, `CAPRIN1`, `IGF2BP1`, `POLR2A` |

`DDX10` is a major exception to any common assembly-factor direction: it rises in HepG2 and falls in K562 after either `EIF2S1` or `EIF2S3` depletion.

### Selective maintenance and metabolic adaptation

**ER and trafficking:** Selected `[MOD-ER-UPR]` and `[MOD-STRESS-AUTO]` outputs can rise despite reduced constitutive folding demand. Favor `GFPT1`, `DNAJC10`, `HSPA5`, `HYOU1`, `SEL1L`, `SSR3`, `SSR4`, `SRP19`, `SRP54` and `SRP72` UP where this branch is evident. `CALR`, `HSP90B1`, `VCP` and `MLEC` can simultaneously fall. Extended trafficking and client-handling candidates include `AAK1`, `RAB10`, `RALA`, `TRAPPC12`, `CLCN3`, `PFDN1`, `PFDN2`, `PFDN6`, `ATG12`, `TAX1BP1`, `RNF185` and `NUB1` UP.

**Nutrient adaptation:** Give particular weight to `SLC7A1`, `SLC38A1`, `SLC7A11`, `SLC3A2`, `SLC1A5`, `PSAT1`, `MTHFD2` and `MTHFD1L` UP. **`PHGDH` can decrease despite `PSAT1` induction**; neither `PSPH` nor `SHMT2` is obligatory. Extensive adaptation can also recruit `PYCR1` and the glutathione/thioredoxin branch of `[MOD-REDOX]`.

**Lipid and mitochondrial investment:** Sterol and fatty-acid synthesis frequently contract. Additional DOWN candidates include `DBI`, `TMEM97`, `SCARB1`, `DGAT1`, `CYB5R3`, `ACADSB`, `PRELID1`, `COX11` and `NDUFC2`. Selected `HADHA`, `HADHB`, `HSPA9`, `MRPS10`, `MRPS16`, `MRPS22`, `TIMM9` and `TIMM44` increases argue against uniform mitochondrial repression. Resolve `GLUD1` by target and lineage.

**Checkpoint:** In HepG2, severe carrier insufficiency can recruit a selective `[MOD-P53]` branch, including `GADD45A`, `MDM2`, `TP53I3`, `RRM2B`, `TRIAP1`, `PMAIP1` and `AEN` UP. This does not require corresponding induction of `CDKN1A`, `FDXR`, `RPS27L` or the complete apoptotic branch. The canonical p53 induction prior does not transfer to K562.

## eIF2B insufficiency: selective adaptation amid broader repression

Consequential exchange-factor depletion in the matched training records favors a **broad, DOWN-weighted response**. Compared with direct carrier loss, give more weight to coordinated withdrawal from RNA production and metabolic infrastructure, less to wholesale assembly-factor compensation, and greater consideration to a coherent serine/one-carbon adaptive branch.

### Adaptive output under residual exchange activity

| Branch | Directional emphasis |
|---|---|
| **ISR and growth restraint** | Extend supported `[MOD-ISR]` induction to `ATF5`, `CEBPG`, `DDIT4`, `EIF4EBP1`, `IFRD1`, `BTG1`, `EIF1` and `EIF1B`. |
| **Nutrient acquisition** | Favor `SLC7A1`, `SLC38A1`, `SLC7A11`, `SLC3A2` and `SLC7A5` UP. `SLC38A2` is particularly relevant in K562; `SLC1A5` in HepG2. |
| **Serine and one-carbon metabolism** | `PHGDH`, `PSAT1`, `SHMT2`, `MTHFD2` and `MTHFD1L` can rise together. Strengthen `PSPH` UP in the K562 adaptive branch. In HepG2, `SHMT1` can fall while `SHMT2` rises. |
| **Selective maintenance and feedback** | Consider `KDM6B`, `ZFAND3`, `EDF1`, `GFPT1`, `HSPA13`, `PDCD4`, `LONP1` and `HSPA9` UP alongside supported ER quality-control and recycling responses. K562 can additionally recruit `SQSTM1`, `XBP1` and `RTN4`. |
| **Translation machinery** | Selected `RACK1`, `RPS8`, `RPS14`, `RPS3A`, `RPS6`, `RPL9`, `RPL15`, `RPL32`, `RPL36A`, `PABPC1`, `EIF3D`, `EEF1B2` and `EEF2` increases can persist despite reduced nucleolar investment. `RPS26` can decline. |

Total `XBP1` RNA induction and production of the transcriptionally active spliced isoform are separate observations. The `EIF2B5` comparison below establishes a specific total-RNA reversal.

### Extending the repressed program

When exchange insufficiency produces sustained proliferative withdrawal, recover `[MOD-E2F-REP]`, `[MOD-G2M]` and the contracting branches of `[MOD-ANAB]` in depth. The following extensions help distinguish this state from an isolated ISR.

| Functional layer | Additional DOWN candidates |
|---|---|
| Replication-associated transcription and chromatin | `TFDP1`, `SLBP`, `PHF19` |
| Spindle, centrosome and nuclear organization | `PBK`, `KIF4A`, `NUDC`, `CETN2`, `POC1A`, `DEPDC1B`, `LMNB2`, `KPNA2` |
| RNA processing and production | `DDX39A`, `SNRPD1`, `SNRPD2`, `SNRPB`, `LSM6`, `SNRPC`, `SRSF2`, `RBM14`, `GTF3C5`, `GTF3C6`, `NOP10` |
| Carbon utilization and lipid handling | `ADI1`, `PGAM1`, `DBI`, `LDHA`, `TPI1`, `PGK1`, `MPC1`, `MPC2` |
| Mitochondrial infrastructure | `NDUFS5`, `ATP5MC3`, `UQCR10`, `PRELID1`, `MRPL14`, `MRPL50`, `MRPS5`, `MRPS7`, `MRPS24`, `TFB2M` |

In a pronounced **MYC-low K562 state**, favor contraction of the nucleolar branch of `[MOD-RIBO]`, extending to `GNL3`, `DIMT1`, `DHX37`, `RRP15`, `GRWD1`, `PPAN`, `EXOSC7` and `IPO7` DOWN. Selected structural ribosomal transcripts can still rise. Reduced constitutive chaperone investment is also more credible in this state.

In **HepG2**, extensive lipid contraction can include `SREBF1`, `NSDHL`, `IDI1` and `ACSL4` DOWN beyond the shared anabolic anchors. Reduced basal secretory investment can lower `CALR`, `HSP90B1`, `PDIA4`, `PDIA6`, `DAD1`, `MLEC` and `TMED3` despite selective quality-control induction.

## HCT116 `EIF2B3`: an extreme exchange-factor response

The HCT116 `EIF2B3` perturbation produced **2,038 differentially expressed genes, including 1,328 infrequently responsive genes**. This is an extreme X-Atlas/Orion observation, not merely a stronger instance of common ISR and proliferation programs. Recover the extensive context-specific component alongside the shared machinery response.

| Direction | Discriminating HCT116 responders |
|---|---|
| **UP — epithelial defense and signaling** | `LCN2`, `SLPI`, `SPRR2D`, `IL20RB`, `BTC` |
| **UP — additional context-specific outputs** | `STK32A`, `HKDC1`, `LURAP1L`, `CFAP74`, `ERICH2`, `PIP5KL1`, `SLC22A15` |
| **DOWN — signaling and structural remodeling** | `BMP4`, `S100A4`, `EVA1C`, `HDHD5`, `NHERF1`, `TUBD1`, `OBSL1`, `HTR7` |
| **DOWN — growth and metabolic investment** | `PHB1`, `GAS2L3`, `GINS1`, `L2HGDH` |

`LCN2` and `SLPI` anchor the secreted defensive response; `SPRR2D` and `BTC` support broader epithelial-state remodeling. `HKDC1` distinguishes the metabolic response from routine amino-acid acquisition. Preserve the opposing `BMP4`, `S100A4` and `NHERF1` decreases rather than assigning epithelial signaling and adhesion a uniform sign.

The broader pattern resembles HCT116 `PHB1`, `PRELID1` and `DARS1` perturbations more closely than `EIF6` depletion. This supports convergence of distinct biosynthetic limitations on a common adaptive state, not a mitochondrial or tRNA-charging function for eIF2Bγ. `PHB1` itself can decrease as a secondary consequence.

Use `m02_mt_import` and `m20_charging` for these empirical contrasts. Neither the exceptional breadth nor the complete `LCN2`–`SPRR2D`–`SLPI` neighborhood should be presumed for other eIF2B subunits or cellular contexts.

## K562 versus HepG2: five matched divergence records

All five matched depletion records show extensive remodeling in both lines, with more detected changes in HepG2 in each comparison. The differences include genuine polarity reversals, not simply differences in response amplitude.

**K562-high** means UP relative to the K562 control and DOWN relative to the HepG2 control. **HepG2-high** means the reverse. These labels describe perturbation responses, not basal expression. The final two columns give selected examples from each record, not exhaustive reversal lists.

| Depleted target | Total DEGs, K562 / HepG2 | Sign reversals | K562 UP / HepG2 DOWN | K562 DOWN / HepG2 UP |
|---|---:|---:|---|---|
| `EIF2S1` | 1,932 / 2,268 | 129 | `SLC48A1`, `NET1`, `FUCA1`, `CAMK2N1`, `NFKBIA`, **`DPYSL2`**, `AP2A2`, `DNAJC4`, `GLUD1`, `OSTF1` | **`DDX10`**, **`SLC35F2`**, `BTG3`, `SNX9`, `AK2`, `LUC7L`, `IVNS1ABP`, `KXD1`, `TDG`, `THUMPD1` |
| `EIF2S3` | 1,179 / 1,960 | 58 | `DNAJC4`, **`DPYSL2`**, `CPD`, `SLC2A4RG`, `FGFR1`, `NET1`, `CKLF`, `NQO1`, `MSI2`, `THYN1` | **`DDX10`**, `BTG3`, `GTF3C4`, `DESI1`, `ZNF148`, `CUEDC2`, `CTNNAL1`, `UCP2`, `NAA20`, `YRDC` |
| `EIF2B5` | 1,200 / 1,760 | 51 | `SLC2A4RG`, `EIF4EBP2`, `FGFR1`, `AIFM1`, **`CREB3L2`**, `XBP1`, `RNASET2`, `CTSC`, `CKLF`, `NUCB1` | **`SLC35F2`**, **`DDX10`**, `INTS7`, `CTU1`, `UCP2`, `ZNF598`, `CYCS`, `IDH3A`, `HDDC2`, `AK2` |
| `EIF2B3` | 908 / 1,754 | 43 | `RMI2`, `R3HDM2`, `HAUS4`, `AIFM1`, `GCAT`, `PPDPF`, **`DPYSL2`**, `NUDT4`, `RNASET2`, `MYH9` | **`DDX10`**, `METTL2A`, `TRMT1`, `TSSC4`, `CYCS`, `CCNC`, `TXNDC9`, `SLC2A1`, `ATG101`, `PRELID3B` |
| `EIF2B2` | 1,212 / 1,839 | 43 | **`DPYSL2`**, `RILPL2`, **`CREB3L2`**, `GCAT`, `CPD`, `GNPTAB`, `IDH2`, `FGFR1`, `SLC2A4RG`, `PPDPF` | `ME2`, `TOP1`, **`SLC35F2`**, `DERL1`, `AK2`, `ESRRA`, `RPP38`, `UTP4`, `CYCS`, `UBE2M` |

### Recurrent exceptions that override broader module tendencies

**K562-high `DPYSL2` and `CREB3L2` are recurrent but nonidentical signals.** `DPYSL2` reverses after `EIF2S1`, `EIF2S3`, `EIF2B3` and `EIF2B2` depletion. `CREB3L2` reverses after `EIF2B5` and `EIF2B2` depletion. Its association with `XBP1` induction after `EIF2B5` loss supports selective secretory adaptation in K562 despite growth contraction.

**HepG2-high `DDX10` and `SLC35F2` distinguish the opposing response.** `DDX10` reverses after `EIF2S1`, `EIF2S3`, `EIF2B5` and `EIF2B3` depletion. Its direction overrides both generalized assembly-factor induction after carrier loss and generalized nucleolar repression after exchange failure. `SLC35F2` reverses after `EIF2S1`, `EIF2B5` and `EIF2B2` depletion. `UTP4` and `RPP38` provide additional HepG2-high RNA-production exceptions specifically after `EIF2B2` loss.

Several narrower recurrences further refine the prediction:

- **Carrier depletion:** `DNAJC4` and `NET1` are K562-high, whereas `BTG3` is HepG2-high, after both `EIF2S1` and `EIF2S3` loss. `GLUD1` is K562-high specifically in the `EIF2S1` comparison.
- **Exchange-factor depletion:** `CYCS` is HepG2-high across all three matched eIF2B perturbations. `AIFM1` and `RNASET2` are K562-high after `EIF2B5` and `EIF2B3` loss; `GCAT` and `PPDPF` are K562-high after `EIF2B3` and `EIF2B2` loss.
- **Across the carrier–exchange boundary:** `FGFR1` and `SLC2A4RG` are K562-high after `EIF2S3`, `EIF2B5` and `EIF2B2` depletion. `AK2` is HepG2-high after `EIF2S1`, `EIF2B5` and `EIF2B2` depletion; `UCP2` is HepG2-high after `EIF2S3` and `EIF2B5` depletion.

The matched records establish that carrier and exchange defects can produce **systemic or extreme responses without a common mitochondrial, lysosomal, secretory or nucleolar polarity**. For transfer beyond these records, preserve the distinction between carrier abundance and recycling capacity, assess whether adaptive translation remains feasible, and reconstruct the balance of compensation and contraction from the recipient cell’s functional state. The recurrent reversals are evidence for specific target–context interactions, not universal lineage markers.
