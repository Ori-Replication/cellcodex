# Replication Surveillance, DNA Repair, RNA–DNA Hybrids and Telomeres

## Identify the persistent substrate and the surviving checkpoint

Distinguish **failure to recognize a lesion**, **failure to transmit a checkpoint signal**, **failure to complete repair** and **failure to protect a specialized DNA substrate**. All four can increase damage, but only some preserve the signaling route normally activated by that damage.

Three questions discriminate the resulting RNA responses:

1. **How often does the affected substrate arise?** Exposed single-stranded DNA recurs throughout S phase. A particular damaged base, recombination intermediate or critically short telomere may be much rarer. Mutation accumulation over many generations can coexist with almost no immediate transcriptional response.
2. **What can still sense the lesion?** Loss of a sensor can attenuate its own downstream response while generating substrates for another sensor. Fork collapse after ATR depletion, for example, can generate breaks capable of activating ATM-dependent surveillance.
3. **Which cycling states remain represented?** Persistent S-phase occupancy, continued progression with unrepaired lesions and durable withdrawal give different signs for `[MOD-E2F-REP]` and `[MOD-G2M]`. Establish these states separately from `[MOD-P53]` activation.

Apply the uncapped scale in Core §1. Restricted repair activities often remain silent or focal, but accessory status alone is a poor predictor: `ZSWIM7` and `RNASEH1` produced broad, distinctive training responses without a dominant canonical checkpoint signature.

## Replication-stress surveillance and checkpoint transmission

### RPA–ATR–CHK1: distinguish protection, activation and enforcement

When unwinding outpaces synthesis, RPA coats exposed single-stranded DNA, protecting it and recruiting ATR through ATRIP. DNA junctions, checkpoint-clamp assembly and activators such as TOPBP1 or ETAA1 promote ATR activity. CLSPN facilitates transmission to CHK1, encoded by `CHEK1`. The network restrains additional origin firing, protects stressed forks and limits inappropriate cell-cycle progression.

| Interrupted function | What remains or accumulates | Transcriptional implication |
|---|---|---|
| RPA-mediated physical protection | Exposed DNA, defective signaling-platform formation and secondary damage | Potentially systemic; distinguish S-phase persistence from withdrawal. Direct fork protection is covered in `m34_replisome`. |
| ATR-mediated surveillance | Stressed or collapsed forks with impaired central replication-stress signaling | Broad, DOWN-biased remodeling is plausible when alternative surveillance drives sustained withdrawal. |
| CHK1-mediated enforcement | Upstream recognition persists, but control of origin firing and cell-cycle transitions weakens | A moderate, mixed response with selective proliferation losses is a useful starting point. |
| Individual recruitment or activation routes | Reduced signaling at particular substrates, potentially with residual activation through other routes | Establish which activation route remains before borrowing the central kinase phenotype. |

### ATR: damage adaptation despite loss of the principal stress kinase

**ATR loss → unresolved replication intermediates and secondary breaks → residual damage surveillance → possible p53-linked withdrawal.** In a rapidly cycling, checkpoint-competent population, this can produce extensive `[MOD-E2F-REP]` contraction, particularly across licensing, nucleotide supply and replication-coupled chromatin maintenance. Follow with `[MOD-G2M]` DOWN when fewer cells reach later phases.

The most informative refinements are:

- **Damage adaptation UP:** Alongside supported `[MOD-P53]` outputs, prioritize `TP53I3`, `PPM1D`, `ISCU` and `RAP2B`; `XPC` and `SAT1` are conditional extensions. Coherent `MDM2`, `FDXR` and `GADD45A` induction can occur without detectable `CDKN1A` or `RRM2B` induction.
- **Chromatin duplication DOWN:** Extend a strong replication-contraction response to `SLBP`, `HAT1`, `DNAJC9` and `TLK2` where supported. `RFC1`, `TOPBP1` and `HLTF` can also fall despite increased biochemical demand for fork stabilization.
- **Selective retention:** Do not infer uniform loss of homologous recombination, Fanconi repair or lesion bypass. `PCNA`, `RFC4` and `ASF1B` are not obligatory decreases even when much of the S-phase program contracts.

### CHEK1: incomplete enforcement and selective withdrawal

CHK1 depletion can permit inappropriate progression despite impaired DNA synthesis. Compared with severe ATR failure, favor a less uniform loss of cycling transcripts unless the observed state supports broader withdrawal.

| Branch | Distinctive directional evidence |
|---|---|
| Damage adaptation | **UP** `TP53I3`, `ISCU`, `NINJ1`, `BTG3`, `RAP2B` alongside supported `[MOD-P53]` outputs, including `RRM2B`. Favor `BTG3` over `BTG2` in this pattern. |
| Selective S-phase contraction | **DOWN** `PCLAF`, `GINS2`, `MCM3`, `MCM5`, `MCM7`, `CDT1`, `CLSPN`, `DUT`, `BRCA1`, `PRIM1`, `TOPBP1`. Selected MCM losses do not establish family-wide repression. |
| Later cycling states and chromatin | **DOWN** `CCNA2`, `CENPF`, `ZWINT`, `MAD2L1`, with `CKS1B`, `SMC2`, `HAUS6`, `EML4` and `CDK4` as supporting extensions. |
| Secondary adaptation | **UP** `ATM`, `SLC48A1`, `LAMTOR4`, `CREBRF` and selected recycling outputs from `[MOD-STRESS-AUTO]` when that branch is evident. |
| Sustained biosynthetic contraction | **DOWN** `HNRNPC`, `HNRNPA2B1`, `SRSF2`, `RSL1D1`, `ABCE1`, `EIF2B2`, `MDN1` alongside supported `[MOD-ANAB]` losses; `IGF2BP1` is an additional HepG2 candidate. |

CHK1-dependent phosphorylation or degradation of cell-cycle regulators does not establish `CDC25A` or `CDC25C` RNA direction. Selective S-phase losses likewise need not extend to `RRM2`, `TYMS`, `PCNA`, cyclin B genes or mitotic kinases.

### RPA loss as a surveillance contrast

Loss of the protective coat compromises both the substrate and the platform for signaling. The damage burden can exceed that of an individual kinase defect, with responses exceeding 1,000 genes plausible. For the primary fork lesion, see `m34_replisome`; the key surveillance distinction is between two downstream states.

**Checkpoint-competent withdrawal.** `[MOD-P53]` UP can accompany extensive `[MOD-E2F-REP]`, `[MOD-G2M]`, `[MOD-ANAB]` and `[MOD-RIBO]` contraction. Particularly informative is **`RRM2` DOWN with `RRM2B` UP**: proliferative nucleotide demand falls while damage-responsive nucleotide provision rises. `PCNA` can be preserved or induced despite widespread S-phase repression. `POLH`, `EI24`, `NINJ1` and `PPM1D` are additional damage-associated candidates. In deeply resolved responses, look beyond chromatin duplication to coordinated losses in RNA processing, protein assembly and organelle biogenesis.

**Persistent abnormal S phase.** In K562, severe loss of single-strand protection can yield an extensive, DOWN-biased response with **`E2F1`, `PCLAF` and `DHFR` UP**. Concurrent decreases in `CCNB1`, `CCNB2`, `CDC20`, `CKS2` and `BUB1B` support reduced late-cycle representation; `DBF4` and `CTPS1` can fall despite the retained S-phase outputs. Nucleolar contraction can extend to `DCAF13`, `WDR3`, `BMS1`, `WDR43` and `PPAN`. This combination supports neither wholesale E2F activation nor uniform loss of replication transcription.

## DNA-break recognition and end joining

Ku binding protects DNA ends and favors classical nonhomologous end joining. The MRE11–RAD50–NBN complex supports break recognition, ATM activation and, with appropriate partners, initiation of resection. Resection generates single-stranded DNA that can recruit ATR signaling and support homologous recombination when a suitable template is available.

- **Recognition failure** can leave more unrepaired ends but weaken the signal generated at those ends.
- **End-protection failure** can redirect processing toward resection or alternative joining.
- **Ligation failure** can leave recognized, processed ends unresolved while upstream surveillance remains active.

ATM–CHK2 signaling is particularly relevant to double-strand breaks; ATR–CHK1 becomes important as single-stranded intermediates emerge. Loss of `ATM` or `CHEK2` therefore establishes neither complete p53 inactivity nor the proliferative shutdown seen after severe replication-stress failure.

### Ku-dependent classical end joining

The XRCC6–XRCC5 heterodimer binds DNA ends and recruits DNA-PKcs (`PRKDC`). Processing and XRCC4–LIG4-dependent ligation complete joining. Ku depletion affects a wider range of end-protection events than loss of a specialized processing enzyme.

Persistent endogenous lesions after Ku disruption can produce a **broad response with substantial changes in both directions even without functional p53**. In the K562 reference pattern:

- **UP:** `BTG1`, `DDIT3` and `SLC3A2`, with `ZFAND2A`, `DNAJC2`, `PFDN6`, `ATG101`, `TMEM59`, `VAC14` and `YIPF3` supporting selective stress, quality-control and trafficking adaptation.
- **DOWN:** Selected `[MOD-E2F-REP]` and `[MOD-G2M]` outputs, notably `RRM2`, `PCLAF`, `MCM2`, `MKI67`, `CENPF`, `CCNB1` and `NUSAP1`. Broader maintenance losses can include `KNTC1`, `SEPTIN9`, `TFRC`, `NUP153`, `NUP214`, `RANBP2`, `IPO7`, `EIF3B` and `ATP2C1`.

Inducible quality-control responses can coexist with **`HSPA8`, `CALR` and `PDIA6` DOWN**, consistent with reduced constitutive folding investment. `DDIT3` induction alone does not establish full `[MOD-ISR]` recruitment. Do not transfer the Ku pattern wholesale to DNA-PK signaling, end-processing or ligation defects.

## Homologous recombination and associated complexes

### Predict from the intermediate that accumulates

Following resection, RPA initially protects single-stranded DNA. BRCA1-associated functions facilitate appropriate processing, PALB2–BRCA2 supports RAD51 loading, and RAD51 paralogs and accessory complexes regulate filament assembly and stability. Strand invasion, repair synthesis and dissolution or resolution of joint molecules impose distinct downstream requirements.

| Defective activity | Likely persistent substrate | Forward implication |
|---|---|---|
| Break recognition or initiation of resection | Unprocessed or poorly signaled ends | An extensive ATR response is less certain if little single-stranded substrate forms. |
| RAD51 loading or filament stabilization | RPA-coated single-stranded DNA and unresolved gaps | Continued replication-stress signaling is plausible if upstream recognition survives. |
| Protection of challenged forks | Exposed or degraded nascent DNA and secondary breaks | High replication demand can amplify damage adaptation. |
| Dissolution or resolution | Joint molecules or incomplete repair products | Delayed consequences may dominate the immediate RNA response. |
| Accessory recombination functions | Substrate-specific defects in intermediate handling | Determine breadth empirically; accessory status does not establish buffering. |

The Fanconi anemia network coordinates crosslink processing with incision, lesion bypass and homologous recombination. FANCD2–FANCI monoubiquitination is a key activation event, not evidence for RNA induction. `FANCD2` and `BRCA1` can decline with `[MOD-E2F-REP]` even as unresolved substrates increase. Likewise, defects in BLM-associated dissolution or structure-selective nucleases leave different intermediates from failure to load RAD51.

### ZSWIM7: broad accessory-recombination response in HEK293T

ZSWIM7 (SWS1) participates with SWSAP1 in a mammalian Shu-related complex supporting productive RAD51 filament behavior. Its primary defect concerns recombination intermediates, not central checkpoint transmission or chromosome-end capping.

HEK293T `ZSWIM7` knockdown produced **528 differentially expressed genes, including 506 uncommon responders**. Preserve this breadth despite impaired p53/RB control. The strongest distinguishing evidence is the mixed, target-specific response rather than a generic BRCA–RAD51 or checkpoint program.

| UP | DOWN |
|---|---|
| `NKX2-5`, `NMB`, `ADISSP`, `RANGRF` | `SLC6A11`, `POT1`, `GNAL`, `ACSS3` |
| `SUPT4H1`, `LAMTOR2`, `ISCA2`, `PDLIM2` | `JAM3`, `MAP3K1`, `GPR180`, `ADD2` |
| `METRN`, `TMEM219`, `C12orf57` | `PLA2G4A`, `CENPI`, `DPF3`, `WDR17` |

**`POT1` DOWN is a secondary feature, not evidence of shelterin membership.** The HEK293T `ACD` comparison has negligible overall similarity (cosine 0.06). `CENPI` repression likewise does not establish generalized chromosome-segregation failure.

Weak similarities to `NARF` (0.28), `CPSF4` (0.25) and `MEN1` (0.25) support limited overlap in downstream remodeling, not a common repair complex or a primary RNA-processing defect.

## Lesion-specific recognition and repair polymerases

For restricted repair activities, distinguish an **unprocessed lesion** from a **toxic intermediate created by successful initiation but failed completion**.

| Repair route | Consequence of the interrupted step |
|---|---|
| Base-excision and single-strand-break repair | Loss of an initiating glycosylase leaves damaged bases; downstream failure can accumulate abasic sites, gaps or strand breaks more likely to obstruct replication. |
| Nucleotide-excision repair | Global lesion recognition and recognition at stalled transcription complexes encounter different substrates. Neither recognition defect is equivalent to persistence of an incised intermediate. |
| Mismatch repair | Loss of mismatch or insertion–deletion-loop recognition can increase mutagenesis while attenuating recognition-dependent damage responses. HCT116 mismatch-repair deficiency matters for these substrates, not as a general repair-sensitivity prior. |
| Translesion synthesis and specialized gap filling | Loss of bypass or gap filling can leave replication-blocking lesions or postreplicative gaps. Polymerase recruitment often depends on PCNA modification rather than polymerase transcription. |

Under ordinary endogenous lesion loads, overlapping substrate preferences and residual gap-filling capacity often support silent or focal predictions for individual specialized polymerases. There is no obligatory downstream marker. Reconsider breadth when a prevalent lesion lacks an alternative route, persistent gaps encounter active forks or checkpoint engagement is independently evident.

`XPC` or `POLH` induction can accompany damage adaptation without coordinated induction of excision repair or translesion polymerases. Conversely, a severe bypass defect can generate secondary fork stress without reproducing the consequences of losing ATR or RPA itself.

## RNA–DNA hybrids and RNASEH1-dependent processing

### Separate nuclear conflicts from mitochondrial primer processing

RNASEH1 cleaves the RNA strand of sufficiently extended RNA–DNA hybrids. Unlike RNase H2, it does not initiate removal of individual ribonucleotides embedded in duplex DNA. Its depletion can disrupt both nuclear and mitochondrial genome maintenance.

| Substrate | Consequence of impaired hybrid processing | Directional implications |
|---|---|---|
| Nuclear R-loops | Persistent hybrids, displaced single-stranded DNA and transcription–replication conflicts | Locus-specific changes in transcription and chromatin can produce opposing RNA signs. Fork encounters can recruit replication surveillance. |
| Mitochondrial RNA-containing replication intermediates | Defective processing of RNA primers and intermediates involved in mtDNA replication initiation | Impaired genome maintenance can provoke metabolic and organelle adaptation without uniform repression of mitochondrial transcripts. |

Nuclear leverage depends on transcriptional activity, fork encounters and alternative hybrid-resolution capacity. For evidence of secondary mitochondrial template or expression failure, consult `m01_mt_expression`; do not substitute a mitochondrial RNA-maturation phenotype for the dual-compartment lesion.

### RNASEH1: broad hybrid-processing response in HCT116

HCT116 `RNASEH1` knockdown produced **1,135 differentially expressed genes, including 997 uncommon responders**. The response is compatible with disruption of multiple substrate classes, but the RNA profile alone does not assign each change to a particular compartment.

| Response dimension | UP | DOWN |
|---|---|---|
| Metabolic and organelle-associated remodeling | `HSD17B8`, `CA2`, `UQCRB` | `SLC17A5`, `SERINC5` |
| Signaling, cell state and surface functions | `HLA-B`, `ID3`, `TNFRSF12A`, `AREG`, `SERPINB1` | `ADGRG6`, `PALS1`, `RASGEF1B`, `CYRIB` |
| Trafficking, structural and other distinctive outputs | `RTL8C`, `PRAME`, `TCEAL4`, `ARF1` | `CRYBG1`, `MYO5C`, `ZRANB1`, `C1orf159`, `TMEM67`, `ARMH3` |

These are empirical anchors, not established direct RNASEH1 substrates. `UQCRB` induction argues against blanket respiratory repression. `HLA-B` alone does not establish interferon activation, and `AREG` or `TNFRSF12A` induction does not establish restored proliferation. Although HCT116 permits `[MOD-P53]` activation, checkpoint markers do not capture the most discriminating features of this response.

The HCT116 `TAF8` comparison is weak (cosine 0.139). Similarities to HCT116 `RBM27` (0.28), HEK293T `NARF` (0.24) and HEK293T `CPSF4` (0.23) likewise suggest limited overlap in downstream transcriptional or RNA-associated stress.

**Keep `RNASEH1` and `ZSWIM7` separate.** Both produced broad, uncommon responses and both share weak `NARF` and `CPSF4` comparisons. Persistent hybrids can generate recombination substrates, but neither that biochemical connection nor the shared comparisons establish interchangeable transcriptional responses.

## Telomere maintenance and chromosome-end protection

The decisive distinction is **acute uncapping versus progressive attrition**. Loss of end concealment can expose many chromosome ends simultaneously. Impaired repeat addition may remain buffered by existing telomere length for many divisions. C-strand completion defects can alter overhang structure without immediately triggering population-wide arrest.

| Function and machinery | Exposed substrate or missing product | Early response prior |
|---|---|---|
| Duplex-end protection — TRF2 (`TERF2`) | Chromosome ends accessible to inappropriate ATM signaling and classical end joining | Acute uncapping can drive fusion, damage adaptation and durable withdrawal. |
| Overhang protection — `POT1` with TPP1 (`ACD`) | Single-stranded overhang accessible to RPA | Increased potential for ATR-dependent signaling if sufficient protection is lost. |
| Repeat-tract replication — TRF1 (`TERF1`) | Difficult-to-replicate telomeric DNA | Expect replication-associated stress in cycling cells when fork passage becomes limiting. |
| Shelterin organization — TIN2 (`TINF2`) | Impaired connectivity between shelterin subassemblies | Determine whether duplex protection, overhang protection or recruitment is most compromised. |
| Telomerase recruitment and processivity — TPP1 (`ACD`) | Reduced repeat extension | Often silent or focal while end protection and telomere reserve remain adequate. |
| C-strand completion — CST (`CTC1`, `STN1`, `TEN1`) | Incomplete fill-in and altered overhang maintenance | Often selective initially; reassess if persistent replication intermediates or uncapping accumulate. |

`ACD` illustrates why the affected function matters more than complex membership. Loss of telomerase recruitment alone favors delayed attrition; disruption of POT1-dependent overhang protection can generate an immediate surveillance substrate.

For partial recruitment or C-strand maintenance defects, near-empty predictions can be appropriate. `NCAPG2` DOWN is a selective chromosome-organization candidate only when proliferative impairment is independently supported. In HEK293T, compromised p53/RB control permits abnormal ends to persist without durable checkpoint-associated transcription. Telomeric difficulty alone establishes neither S-phase repression nor mitotic enrichment.

When acute uncapping is substantial, select `[MOD-P53]` and downstream cycling responses according to the **exposed end structure, surviving ATM or ATR signaling and actual population state**. Neither shortening nor uncapping automatically induces `TERT`, `TERC` or other shelterin transcripts.
