# Mitotic Entry, Spindle Checkpoint, Chromosome Segregation and Exit

## The interrupted transition determines transcript polarity

A cell can fail to divide because it never produced the mitotic machinery, could not assemble a bipolar spindle, entered anaphase prematurely, failed to destroy mitotic regulators or completed nuclear division without separating its cytoplasm. These failures have different RNA consequences.

Identify **the first interrupted transition, whether the cell can progress beyond it, and which surviving populations contribute to measured RNA**. Much of the mitotic transcriptional program is established before chromosome condensation. Transcription is substantially attenuated during mitosis, so prolonged prometaphase need not produce the same RNA enrichment as prolonged G2. Cells that slip out of mitosis or survive an abnormal division can dominate the subsequent adaptive response.

| Interrupted operation | Likely cellular consequence | Directional starting point |
|---|---|---|
| Activating late-cycle promoter complexes | Inadequate production of mitotic machinery | Selective **DOWN** within `[MOD-G2M]` |
| G2-to-M kinase activation | Delayed entry despite accumulated mitotic machinery | Retained or enriched premitotic RNA |
| Chromosome congression | Persistent misalignment despite substantial spindle assembly | Often focal; selective loss of subsequent-cycle transcripts |
| Spindle nucleation or organization | Defective geometry, prolonged mitosis or abnormal exit | Adaptive remodeling in survivors; possible reduction in nucleolar investment |
| Mitotic dynein–dynactin support | Defective pole focusing, chromosome movement or checkpoint silencing | Selective postmitotic surveillance in competent cells |
| Spindle-checkpoint enforcement | Premature anaphase and heterogeneous daughter-cell fates | Selective postmitotic restraint rather than sustained mitotic enrichment |
| Core APC/C-dependent substrate destruction | Failure of anaphase onset or mitotic exit | Selective **UP** within `[MOD-G2M]` when late-cycle cells accumulate |
| Central-spindle organization or cytokinesis | Failed separation after anaphase onset | Cytoskeletal and recycling responses; variable proliferative re-entry |
| Durable withdrawal after abnormal division | Loss of subsequent proliferative cycles | Coordinated contraction of `[MOD-E2F-REP]` and `[MOD-G2M]` when supported |

A severe mechanical phenotype can remain transcriptionally focal. Conversely, extensive remodeling of surviving populations can make an indispensable spindle or segregation defect systemic. Use Core §1 for scale calibration; the transition-specific patterns below identify where to expand.

## Late-cycle transcription versus mitotic entry

### MYB–MuvB and FOXM1-dependent promoter activation

The MuvB core changes regulatory partners across the cell cycle. In DREAM, it participates in repression with pocket proteins and repressive E2F machinery. During proliferative progression, complexes involving B-MYB (`MYBL2`) and subsequently FOXM1 activate late-cycle genes, many through promoters containing cell-cycle genes homology region (CHR) elements.

Loss of an **activation-specific** function favors coherent repression across physically unrelated components of the division machinery. Within `[MOD-G2M]`, prioritize the following selective pattern:

- **DOWN — chromosome organization and segregation:** `CENPF`, `TOP2A`, `PTTG1`.
- **DOWN — spindle organization:** `NUSAP1`, `DLGAP5`, `ASPM`.
- **DOWN — passenger and motor functions:** `AURKB`, `KIF23`, `KIF4A`, `KIF18B`.
- **Extended DOWN when supported:** `MKI67`, `CDCA3`, `CDCA2`, `NCAPD2`, `PRR11`.

This pattern can be strongly DOWN-biased without a generalized loss of cycling. `FOXM1` RNA can remain unchanged when recruitment or activation of FOXM1-dependent transcription fails. Likewise, selective `KIF18B` repression does not establish `KIF18A` repression, and loss of `NCAPD2` does not establish coordinated repression of every condensin subunit.

**Shared MuvB components require separate arbitration.** Their depletion can compromise both DREAM-mediated repression and late-cycle activation. Resolve the two promoter classes independently rather than applying an activation-loss signature to the entire complex.

HEK293T illustrates a useful boundary: compromised RB-family control weakens the case for extending selective late-cycle promoter failure into generalized `[MOD-E2F-REP]` contraction.

### Cyclin B–CDK1 activation

Cyclin B–CDK1 accumulates before entry but remains restrained by inhibitory phosphorylation maintained by WEE1 and PKMYT1. CDC25 phosphatases remove the inhibitory phosphates; reinforcing feedback promotes rapid commitment to mitosis. AURKA–BORA-dependent PLK1 activation helps coordinate entry with centrosome maturation.

The relevant distinction is **whether the cell failed to produce the machinery or failed to activate machinery already present**.

- Insufficient CDK1 activation can retain cells in G2 with substantial late-cycle RNA.
- Loss of inhibitory control can permit premature entry without increased mitotic transcription.
- Loss of CDK1 activity after entry can impair maintenance of mitotic architecture or permit inappropriate exit.

Neither kinase activity nor its inhibition establishes the RNA direction of the interacting regulators. A G2 delay also precedes the attachment-dependent spindle checkpoint; do not infer checkpoint engagement from delayed entry alone. For an entry delay initiated by replication or damage surveillance, resolve the upstream lesion in `m34_replisome` or `m35_genome_repair`.

## Centrosomes and spindle assembly

### Identify the missing physical capability

| Machinery | Interrupted operation | Consequence for progression |
|---|---|---|
| `PCNT`, `CDK5RAP2`, `CEP192`, γ-tubulin ring complexes | Pericentriolar organization or microtubule nucleation | Delayed chromosome capture and poorly organized spindle formation |
| `KIF11` and opposing spindle forces | Pole separation or maintenance of bipolarity | Monopolar or incompletely separated spindle |
| Mitotic dynein–dynactin and `NUMA1` | Minus-end collection and pole focusing | Splayed poles and abnormal segregation geometry |
| HAUS/augmin machinery | Amplification of microtubules within the spindle | Sparse spindle, unstable attachments and impaired chromosome movement |
| `TPX2`, `TACC3`, `CKAP5` and associated factors | Chromosome-associated spindle assembly, microtubule growth or stabilization | Defective spindle organization despite residual nucleation |

Centrosomal and chromosome-associated assembly pathways can partially compensate for one another. Pole clustering can permit an initially multipolar spindle to progress, sometimes with erroneous attachments. Establish whether residual assembly permits anaphase before predicting sustained mitotic accumulation.

These are defects in organizing available microtubules. Failure to produce folding-competent tubulin heterodimers belongs to `m10_cytoskeletal_folding`.

### Adaptive remodeling after substantial spindle-assembly failure

When disruption of an essential spindle scaffold permits abnormal mitotic progression and survival, the response can be moderate to broad and predominantly induced. A useful empirical pattern combines **increased lysosomal processing with reduced nucleolar and RNA-production investment**.

| Branch | Priority directional evidence | Conditional extension |
|---|---|---|
| Lysosomal and membrane handling | **UP:** `PSAP`, `GRN`, `FUCA1`, `TPP1`, `CTSB`, `ATP6AP2` | **UP:** `RAB5B`, `RRAGC` |
| Adaptive signaling and protein handling | **UP:** `JUN` | **UP:** `DNAJC3`, `CREB3L2`, `RNF5` |
| Nuclear maintenance | — | **UP:** `RNF168`, `POLD4`, `TOPORS` |
| Nucleolar and RNA-production investment | **DOWN:** `WDR75`, `HEATR1`, `WDR43`, `RRP1`, `PELP1`, `HNRNPDL` | **DOWN:** `USP39`, `DDX54` |
| Mitochondrial organization and expression | — | **DOWN:** `OPA1`, `CRLS1`, `MTX2`, `POLRMT` |

Use the first and fourth branches to evaluate expansion through `[MOD-STRESS-AUTO]` and the nucleolar component of `[MOD-RIBO]`. This combination does not establish increased autophagic flux, selective mitophagy or uniform respiratory repression.

In K562, `BLVRB` and `SLC25A37` can rise alongside this remodeling. Their transfer requires an expressed heme/erythroid metabolic program; the pair alone does not establish terminal differentiation.

**Spindle disorganization is not compensatory spindle transcription.** Neither induction of mitotic regulators nor repression of structural tubulin transcripts follows directly from failure to construct a spindle.

## Kinetochore attachment, congression and checkpoint signaling

### Determine whether defective attachments remain visible to the checkpoint

The outer kinetochore KMN network comprises KNL1, the MIS12 complex and the NDC80 complex. It supports microtubule attachment and recruitment of spindle-checkpoint machinery. A scaffold lesion can disrupt either function or both.

- **Unattached or monotelic configurations** expose unattached kinetochores that can sustain checkpoint signaling.
- **Syntelic attachments** connect both sisters to the same pole. Aurora B-dependent error correction can destabilize these attachments, regenerating checkpoint-active sites.
- **Merotelic attachments** connect one kinetochore to both poles. They can escape checkpoint detection and produce lagging chromosomes despite anaphase onset.

Low tension can prolong checkpoint activity through attachment turnover. It does not imply a distinct transcriptional tension-response program.

At unattached kinetochores, TTK/MPS1-dependent phosphorylation of KNL1 recruits BUB-family complexes and supports MAD1–MAD2 signaling. MAD2, BUB1B/BUBR1, BUB3 and CDC20 form the mitotic checkpoint complex (MCC), which restrains APC/C–CDC20. Productive attachment, phosphatase activity, removal of kinetochore checkpoint assemblies and MCC turnover permit anaphase.

| Lesion | MCC/APC/C consequence | Expected progression |
|---|---|---|
| Attachment failure with intact checkpoint recruitment | Continued MCC generation | Prolonged prometaphase or metaphase-like occupancy |
| Failure to clear checkpoint assemblies | Persistent APC/C inhibition despite improved attachment | Delayed checkpoint silencing |
| Failure of checkpoint recruitment or MCC formation | Insufficient APC/C inhibition | Premature anaphase |
| Loss of core APC/C activity | Checkpoint release cannot restore substrate destruction | Failed anaphase onset or exit |

An active spindle checkpoint is a biochemical state, not a `BUB1B`–`MAD2L1`–`TTK` transcriptional signature.

### Congression-motor failure

CENP-E-dependent lateral transport helps move polar chromosomes toward the equator. A motor-specific defect can leave a largely functional bipolar spindle with only a few misaligned chromosomes. Even one persistently unattached kinetochore can delay anaphase, yet the RNA response may remain focal.

For a compatible chromosome-alignment lesion, prioritize:

- **Selective DOWN:** `MCM4`, `RRM1`, `POLE`, `CHAF1A`, `CDCA4`.
- **Additional DOWN with RNA-processing contraction:** `HNRNPDL`, `DDX39B`, `SNRPA`, `SRRT`.
- **Context-dependent UP:** `BLVRB`, `PRDX5` in the K562-like adaptive neighborhood; `RRM2B` where a maintenance response is supported, including possible p53-independent regulation.

The selective decreases suggest reduced investment in a subsequent proliferative cycle, not necessarily complete `[MOD-E2F-REP]` withdrawal. `RRM1` repression and `RRM2B` induction can coexist. Do not infer transcriptional compensation by other kinesins.

### Mitotic dynein–dynactin support

Dynein–dynactin contributes to pole focusing through NUMA1, chromosome movement and checkpoint silencing through the RZZ–SPINDLY (`SPDL1`) machinery, and spindle positioning through cortical forces. Failure to remove kinetochore checkpoint components can leave cells **checkpoint-positive**, unlike failure to recruit those components initially.

A useful pattern in p53-competent epithelial cells is a focal `[MOD-P53]` response with substantial preservation of mitotic transcription:

- **Priority UP:** `CDKN1A`, `RPS27L`, `SFN`, `FDXR`.
- **Conditional UP:** `TRIAP1`, `PHLDA3`, `RRM2B`, `POLH`, `PTCHD4`; `BAX` with additional support.
- **Selective DOWN:** `CDC6`, `GINS2`, potentially extending to `ATAD2`, `KPNA2`, `TONSL`.

`SFN` encodes 14-3-3σ and can reinforce cell-cycle restraint. Its induction alongside `CDKN1A` need not entail broad `[MOD-G2M]` repression, and `GADD45A` is not required for this pattern.

For multifunctional dynein–dynactin components, distinguish a mitotic dependency from defective nonmitotic cargo delivery (`m08_cargo_sorting`).

### Checkpoint bypass and premature segregation

Weakening MAD2 activation, checkpoint recruitment or MCC integrity can permit APC/C–CDC20 activation before biorientation. Cells may spend **less** time in checkpoint-dependent mitosis. Unequal chromosome inheritance and heterogeneous daughter-cell fitness then shape the RNA response.

In a p53-functional background such as HCT116, a selective postmitotic pattern can include:

- **UP:** `CDKN1A`, `GADD45A`, `RPS27L`.
- **DOWN:** `CDC20`, `CCNA2`, with `RFC5` as a further candidate.

The `CDC20` decrease is mechanistically informative: premature CDC20-dependent **activity** during the defective mitosis can be followed by lower `CDC20` **RNA** in the surviving population. This contrasts with the selective enrichment seen after core APC/C failure.

In p53-deficient cells, continued cycling of abnormal daughters can dilute both the surveillance response and late-cycle repression. A weak RNA response does not imply faithful segregation.

## APC/C activation, anaphase onset and mitotic exit

### Separate substrate destruction from physical chromosome separation

APC/C–CDC20 promotes destruction of two critical substrate classes:

- **Securin (`PTTG1`):** destruction releases separase (`ESPL1`) from inhibition, permitting cleavage of residual sister-chromatid cohesion.
- **Cyclin B:** destruction lowers CDK1 activity, relieves additional constraints on separase and permits phosphatase-driven reversal of mitotic phosphorylation.

Chromatid disjunction and exit can therefore be uncoupled. Failure of separase-mediated cohesion removal can obstruct segregation despite cyclin destruction. Conversely, persistence of cyclin B–CDK1 activity can maintain mitotic architecture after some anaphase events have begun.

As CDK activity falls, APC/C–FZR1 contributes to clearance of remaining mitotic regulators and maintenance of low CDK activity during exit and early G1. Loss of this late coactivator need not reproduce the early block caused by loss of core APC/C function.

### Structural APC/C failure: selective late-cycle enrichment

An essential APC/C structural lesion can trap cells that have already established the mitotic transcriptional program. This is a particularly important **UP exception** within `[MOD-G2M]` despite severe division failure.

| Response | Priority directional evidence |
|---|---|
| **UP — retained late-cycle representation** | `CDC20`, `CCNB1`, `CCNB2`, `PTTG1`, reinforced by `BIRC5`, `TACC3`, `CKS2` |
| **UP — compatible p53 response** | `MDM2`, `FDXR`, `BAX`; additional `AEN`, `RPS27L` when supported |
| **Conditional UP — adaptive maintenance** | `ISCU`, `HSP90AA1`, `HSPE1` |
| **Possible UP despite impaired division** | `PCNA` |
| **DOWN — lipogenic HepG2 context** | `FASN`, `DHCR7`, `AGPAT2` |
| **Additional selective DOWN** | `SRM` |

The combination of `CDC20`, `CCNB1`, `CCNB2` and `PTTG1` induction is especially useful for distinguishing retained pre-anaphase representation from checkpoint bypass or post-anaphase failure. **APC/C loss directly stabilizes substrate proteins, not their transcripts.** The RNA prediction depends on occupancy and persistence of the late-cycle expression state.

Do not automatically extend this enrichment to `UBE2C`, `UBE2S`, Aurora kinases or other mitotic machinery. Nor is reciprocal S-phase repression required. Different surviving subpopulations can contribute late-cycle enrichment and p53-associated induction without a dominant `CDKN1A` response.

In HepG2, the selective lipid decreases support branch-specific `[MOD-ANAB]` contraction, not generalized loss of hepatic identity.

Distinguish core APC/C impairment from loss of an inhibitor, a coactivator, a substrate-recognition interface or an individual substrate. In particular, removing an APC/C inhibitor can advance anaphase rather than delay it. Non-APC/C ubiquitin ligases belong to `m12_ubiquitin`.

### Prolonged arrest versus slippage

An intact spindle checkpoint need not maintain mitosis indefinitely. Residual cyclin B turnover can eventually lower CDK1 activity below the threshold for maintaining mitosis even while attachment defects persist.

- **Checkpoint-maintained occupancy:** continued MCC signaling and sufficiently high mitotic kinase activity sustain the delay.
- **Mitotic slippage:** kinase activity falls without normal checkpoint satisfaction, yielding an abnormal interphase cell.
- **Core exit failure:** substrate destruction or another indispensable exit operation remains inadequate for normal progression.

Slippage weakens the case for sustained mitotic RNA enrichment and increases the contribution of postmitotic adaptation. A relatively complete APC/C block favors retention of the late-cycle state; partial depletion can yield mixed populations.

## Chromosome segregation and passenger redistribution

Successful chromosome separation requires condensin-dependent organization, TOP2A-mediated decatenation, cohesion release and productive spindle forces. Kinetochore-fiber shortening drives poleward chromosome movement, while interpolar microtubule sliding and cortical forces increase pole separation.

A chromatin bridge or lagging chromosome can arise **after checkpoint release**. Distinguish occupied but erroneous attachments, persistent cohesion or entanglement, and defective anaphase spindle reorganization from an unattached-kinetochore delay. None alone establishes continued APC/C inhibition.

The chromosomal passenger complex (`AURKB`, `INCENP`, `BIRC5`, `CDCA8`) changes function across this transition:

- **Before anaphase:** centromere-associated attachment correction and chromosome alignment.
- **After anaphase onset:** central-spindle organization, spatial control of cytokinesis and protection against premature abscission in the presence of persistent chromatin.

`KIF20A`/MKLP2-dependent passenger redistribution is especially important after anaphase onset. Failure of passenger transfer can permit substantial chromosome segregation while preventing completion of division. It should not automatically inherit the consequences of early Aurora B loss, which can also compromise error correction and checkpoint behavior.

For a multifunctional passenger component, establish whether residual early activity permits anaphase before selecting the dominant RNA response.

## Central spindle and cytokinesis

Falling CDK1 activity permits reorganization of spindle microtubules into the anaphase central spindle. PRC1 crosslinks antiparallel microtubules, KIF4A helps constrain overlap length, and centralspindlin (`KIF23`/MKLP1 and `RACGAP1`) couples the midzone to equatorial signaling.

ECT2 establishes a localized RHOA activity zone that promotes actomyosin contraction. ANLN helps organize and anchor the contractile ring. Furrow ingression leaves a midbody-containing intercellular bridge, followed by ESCRT-dependent abscission.

| Failed operation | Likely physical outcome |
|---|---|
| Central-spindle assembly or passenger redistribution | Defective division-plane signaling and unstable furrow initiation |
| Equatorial RHOA activation or ring assembly | Absent or poorly organized furrow |
| Furrow ingression or maintenance | Regression and binucleation |
| Midbody maturation or abscission | Persistent bridge, delayed separation or secondary regression |
| Clearance of chromatin from the division plane | Protective abscission delay or bridge-associated injury |

Aurora B-dependent abscission delay is a late safeguard distinct from the pre-anaphase spindle checkpoint. A persistent intercellular bridge does not imply continued APC/C–CDC20 inhibition.

### Post-anaphase failure favors remodeling

A cell that reaches anaphase but fails cytokinesis has already traversed much of the mitotic proteolytic transition. For a central-spindle or passenger-redistribution lesion permitting abnormal postmitotic survival, prioritize a heterogeneous remodeling response rather than the core APC/C enrichment pattern.

- **Priority UP:** `ACTN4`, `DSTN`, `CAST`, `TSC22D1`, `PSAP`.
- **Priority DOWN:** `CDCA7`; `PTTG1` can also decrease.
- **Conditional UP:** `TRIB3`, `ATP6AP2`, `BORCS7`, `NBR1`.
- **Conditional DOWN:** `CTSC`.
- **Growth-signaling exception:** `MYC` can increase in K562 when BCR::ABL1-associated growth signaling persists despite failed division.

`ACTN4` and `DSTN` support actin-network remodeling, while `CAST` is consistent with altered control of cytoskeletal proteolysis. The organelle-handling subset supports selective `[MOD-STRESS-AUTO]` recruitment; concurrent `CTSC` repression argues against indiscriminate lysosomal induction.

`PTTG1` is particularly useful for sign arbitration. Its enrichment can accompany core APC/C failure, whereas its reduction is compatible with passage through anaphase followed by failed cell separation. Incomplete cytokinesis does not preserve securin simply because division remains unfinished.

## Postmitotic fate and directional arbitration

Prolonged mitosis can engage a surveillance pathway involving 53BP1, USP28 and p53. Abnormal chromosome inheritance, defective nuclear organization and excess centrosomes provide additional routes to subsequent restraint. After cytokinesis failure, centrosome-associated signaling and Hippo-pathway inputs can reinforce p53-dependent restriction in some contexts; other cells re-enter the cycle with increased ploidy.

**DNA content is not a substitute for phase identity.** A binucleate cell in a G1-like state, a diploid cell in G2 and a cycling polyploid cell can have overlapping DNA-content measurements but different transcriptional programs.

Resolve three distinct sources of late-cycle repression:

1. **Direct promoter failure:** selective loss of activating MYB–MuvB/FOXM1 outputs, potentially before a mechanical defect becomes apparent.
2. **Reduced late-cycle representation:** loss of selected mitotic transcripts while other cycling programs persist.
3. **Durable proliferative withdrawal:** coordinated contraction across successive cycles, supporting deeper coverage of `[MOD-E2F-REP]`, `[MOD-G2M]` and affected branches of `[MOD-ANAB]`.

A selective `CDC20`–`CCNA2` decrease after checkpoint bypass is weaker evidence for durable withdrawal than coordinated loss across independent replication and late-cycle programs.

| Reversible readout | Favor UP | Favor DOWN |
|---|---|---|
| `CDC20` | Core APC/C progression failure with late-cycle accumulation | Postmitotic restraint after checkpoint bypass |
| `PTTG1` | Retained pre-anaphase representation during APC/C impairment | Activating MYB–MuvB failure or selected post-anaphase lesions |
| `CCNB1`, `CCNB2`, `BIRC5` | Supported enrichment of cells retaining the late-cycle program | Established loss of proliferative representation |
| `CENPF`, `TOP2A` | Premitotic enrichment where independently supported | Direct late-cycle promoter failure or sustained withdrawal |
| `MYC` | Continued growth signaling in abnormal survivors | Sustained growth withdrawal |

For a new mitotic perturbation, resolve the causal sequence in order: **Was the late-cycle program produced? Could the cell enter mitosis? Could defective kinetochores signal? Could APC/C destroy its substrates? Did chromosome separation begin? Did survivors withdraw or re-enter the cycle?** The answers distinguish selective promoter repression, persistent occupancy, checkpoint bypass, slippage and post-anaphase remodeling—states that a generic division-failure signature would conflate.
