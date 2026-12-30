# Ubiquitin Substrate Selection, Neddylation and COP9 Regulation

The decisive question is **which proteins escape regulation when ubiquitin transfer fails**. Loss of a substrate receptor can stabilize a transcriptional activator, a repressor, a replication regulator or a protein with little influence on transcription. Loss of cullin activation compromises many recognition systems simultaneously, whereas defective COP9-mediated deneddylation alters their recycling and relative abundance. None of these lesions necessarily limits the proteasome's capacity to destroy appropriately tagged substrates.

A single continuously degraded transcription factor can dominate the RNA response to a widespread biochemical defect. Conversely, loss of a shared ligase component can produce few detectable changes when residual activity suffices or the affected substrates exert opposing regulatory effects.

## 1. From ubiquitin transfer to RNA direction

| Machinery | Interrupted step | Predictive consequence |
|---|---|---|
| Ubiquitin E1 enzymes `UBA1`, `UBA6` | ATP-dependent ubiquitin activation and charging of compatible E2 enzymes | `UBA1` loss can compromise extensive conjugation networks; `UBA6` has a more restricted E2 repertoire. |
| E2 conjugating enzymes | Ubiquitin transfer, chain initiation or extension | Resolve compatible E3 partners, linkage preferences and substitution by other E2s. |
| RING E3 ligases | Positioning of ubiquitin-charged E2 and substrate for direct transfer | Reduced modification of recruited substrates. |
| HECT and RBR E3 ligases | Transfer through a catalytic ubiquitin–ligase thioester intermediate | Loss of ligase-specific substrate modification and chain assembly. |
| Cullin–RING ligase (CRL) scaffolds and receptors | Assembly of modular substrate-recognition and ubiquitin-transfer complexes | Receptor loss can be highly selective; scaffold loss compromises multiple receptor-defined pathways. |
| NEDD8 machinery | Catalytic activation of CRLs by reversible cullin modification | Reduced activity across the affected cullin branches. |
| COP9 signalosome | Cullin deneddylation, receptor protection and ligase remodeling | Persistent cullin neddylation can coexist with declining activity of particular receptor complexes. |

### How much does the substrate depend on this route?

If a ligase supplies fraction \(f\) of a substrate's basal clearance and loses fraction \(p\) of its activity, a first-order steady-state approximation with unchanged synthesis gives

\[
\frac{[\mathrm{substrate}]_{\mathrm{after}}}
     {[\mathrm{substrate}]_{\mathrm{before}}}
\approx \frac{1}{1-pf}, \qquad pf<1.
\]

Include alternative clearance routes and dilution in basal clearance. The approximation illustrates two distinct determinants of sensitivity: **route dependence governs the potential fold change; substrate turnover governs how quickly it emerges**. A short-lived protein almost exclusively controlled by one ligase can accumulate rapidly after partial depletion. A documented substrate with several effective clearance routes may barely change.

Translate the protein consequence according to its regulatory function:

- **Stabilized activator:** favor UP among its accessible transcriptional targets.
- **Stabilized repressor:** favor DOWN among its active targets.
- **Stabilized signaling or proliferation inhibitor:** expect attenuation of the inhibited pathway only if the inhibitor is functional, appropriately localized and limiting.
- **Stabilized structural, trafficking or metabolic protein:** identify the resulting change in cellular function before assigning RNA signs.
- **Lost nondegradative modification:** examine altered activity, localization, complex assembly or signal propagation rather than assuming substrate accumulation.

K48-linked chains frequently support proteasomal degradation; K63-linked chains and monoubiquitination often regulate signaling, trafficking or DNA-associated transactions. These are preferences, not absolute fate assignments. In particular, depletion of a `UBE2N`-containing conjugation system can impair signaling or DNA-damage tolerance without causing generalized substrate stabilization.

Loss of a substrate-protective deubiquitinase can accelerate degradation and produce the opposite protein consequence from ligase loss. Establish that protective function first: chain editing, ubiquitin recycling and nondegradative signaling need not follow this relationship.

### Regulatory stabilization versus disposal failure

A reduced supply of tagged substrates is mechanistically different from failure to destroy tagged substrates. Distinguish two easily confused recovery programs:

- **NFE2L1-dependent recovery:** coordinated induction of constitutive proteasome core and regulatory-particle genes supports proteasome insufficiency; see `m11_proteasome`.
- **NFE2L2/NRF2-dependent adaptation:** selective antioxidant and detoxification induction can follow impaired KEAP1–CUL3 substrate control even without primary oxidative injury.

Neither requires induction of the corresponding transcription-factor RNA. Severe loss of broadly required conjugation capacity can additionally recruit `[MOD-CYTO-FOLD]` or `[MOD-STRESS-AUTO]` if damaged material accumulates. Selective ligase loss alone provides little evidence for either program.

## 2. Cullin–RING ligases: recognition, activation and exchange

The cullin scaffold positions a receptor-containing recognition module near an RBX-family RING protein that engages the ubiquitin-charged E2. Identify the disrupted component before selecting a substrate pathway.

| Architecture | Recognition machinery | Distinguishing feature |
|---|---|---|
| CRL1/SCF | CUL1–SKP1–F-box protein | Individual F-box proteins select distinct degrons, often phosphorylation-dependent. |
| CRL2 | CUL2–elongin B/C–substrate receptor | VHL confers oxygen-dependent HIF recognition; shared components serve additional receptors. |
| CRL3 | CUL3–BTB-domain adaptor | KEAP1 controls NRF2; other adaptors regulate distinct cytoskeletal, replication or signaling substrates. |
| CRL4 | CUL4A/B–DDB1–DCAF receptor | Recognition can depend on chromatin association or substrate presentation by DNA-bound PCNA. |
| CRL5 | CUL5–elongin B/C–SOCS-box receptor | Consequences depend on active signaling substrates and the expressed receptor repertoire. |

**Establish that the degron is available.** A phosphodegron requires the relevant kinase activity, a hydroxylated degron requires functional oxygen sensing, and a PCNA-dependent degron may be presented only during DNA synthesis or repair. Expression of both ligase and substrate does not establish ongoing turnover.

For example, loss of an SCF receptor that removes a transcriptional activator can enhance its regulon, whereas loss of one that removes a CDK inhibitor can suppress proliferative commitment. Shared `CUL1` depletion need not reproduce either isolated phenotype. Likewise, defective β-catenin phosphodegron recognition has less incremental leverage where the degradation circuit is already bypassed.

### The cullin activity cycle

The NAE1–UBA3 heterodimer activates NEDD8 for transfer through NEDD8-conjugating enzymes to a conserved cullin lysine. `UBE2M` predominantly supports RBX1-associated cullins; `UBE2F` preferentially supports RBX2/RNF7-associated CUL5. DCUN1D-family factors facilitate transfer with additional paralog and cullin preferences.

Neddylation increases the conformational flexibility and catalytic efficiency of the ubiquitin-transfer module. COP9 subsequently removes NEDD8, allowing deneddylated cullins to participate in CAND1-dependent receptor exchange.

| Interrupted step | Immediate consequence | Sustained consequence |
|---|---|---|
| NEDD8 activation or transfer | Fewer catalytically activated CRLs | Reduced turnover through affected cullin branches |
| COP9 deneddylation | Persistence of neddylated complexes | Impaired remodeling and possible receptor depletion through excessive autoubiquitination |
| CAND1-dependent exchange | Restricted redistribution of available scaffolds | Some receptor complexes remain favored at the expense of others |
| Individual receptor recruitment | Loss of recognition for a restricted substrate set | Selective substrate effects and altered competition for shared ligase components |

**NEDD8 activation failure and COP9 failure are not transcriptional mirror images.** Both can eventually impair turnover of selected substrates, but the distribution of active ligases and surviving receptors differs.

## 3. NEDD8 activation failure and KEAP1–CUL3 control of NRF2

KEAP1 recruits NRF2, encoded by `NFE2L2`, to CUL3 for continuous ubiquitination. Impaired cullin activation can allow newly synthesized NRF2 to escape degradation, accumulate in the nucleus and activate antioxidant-response elements with small MAF partners. This mechanism does not require increased oxidant production.

Partial depletion of common NEDD8-activating machinery in an NRF2-responsive epithelial background can therefore produce a **focal, strongly UP-biased response** even though many CRLs are affected. Direct `KEAP1` loss provides a more substrate-specific route. In contrast, a lesion restricted to `UBE2F`–CUL5 has a substantially weaker connection to NRF2 stabilization.

### Prioritize the NRF2-responsive subset of `[MOD-REDOX]`

| Branch | Directional emphasis |
|---|---|
| Quinone and electrophile defense | **UP `NQO1`, `OSGIN1`, `PIR`** |
| Cystine uptake and glutathione synthesis | **UP `SLC7A11`, `GCLM`, `GCLC`** |
| Antioxidant regeneration | Favor **UP `TXNRD1`, `SRXN1`** and supported glutathione-recycling genes. |
| Reducing-equivalent supply | Favor **UP `G6PD`, `ME1`** when metabolic recruitment accompanies detoxification. |
| NRF2 feedback and iron sequestration | **UP `SQSTM1`, `FTH1`, `FTL`** when supported by the coherent NRF2 response. |

Additional candidates include **UP `ABCC3`, `AIFM2`, `TKT`, `ALDH3A2`**, reflecting conjugate export, lipid-peroxidation defense, carbon redistribution and aldehyde handling. Active PI3K-associated metabolic investment, as in HCT116, can support the metabolic extension.

Several readouts require more specific interpretation than their broad functional annotations suggest:

- `SQSTM1` induction can reinforce NRF2 activity through p62 competition for KEAP1. It does not establish generalized autophagy induction or completed degradative flux.
- Coordinated `FTH1` and `FTL` induction is compatible with NRF2-mediated adaptation without establishing iron deprivation, iron overload or ferroptosis.
- `HMOX1` remains sensitive to BACH1 repression and heme signaling. It need not rise with `NQO1` and `GCLM`.
- `SLC7A11` induction does not require `SLC3A2` induction or a parallel `[MOD-ISR]`.
- `NQO1` and `G6PD` favor UP in this regime but can fall during extensive proteasome-associated growth suppression. Conversely, isolated `GCLM` or `FTL` induction in another turnover defect does not establish the full NRF2 response.

Check for pre-existing KEAP1 dysfunction or constitutive NRF2 activation, either of which can reduce the incremental effect of further CRL impairment. Preserve a small or absent DOWN arm when the response is confined to NRF2.

### When common CRL inhibition becomes a replication lesion

Profound CRL inhibition can stabilize licensing substrates such as CDT1, permit rereplication and provoke DNA damage. This is a distinct propagation route, not an obligatory consequence of partial, sustained NEDD8-pathway depletion. Recruit `[MOD-P53]` and assess replication-state changes through `m34_replisome` and `m35_genome_repair` when licensing failure or damage is independently supported.

## 4. COP9 signalosome dysfunction

`COPS5` (CSN5/JAB1) contains the JAMM metalloprotease active site responsible for deneddylation. Its catalytic competence depends on assembly and conformational regulation within the signalosome. Other subunits support complex integrity, cullin engagement, catalytic positioning and noncatalytic restraint of ligase activity.

Distinguish **catalytic-centered impairment** from **structural destabilization** without treating them as mutually exclusive. `COPS5` depletion removes the subunit, not just its catalytic activity; loss of a structural subunit can in turn abolish deneddylation. Residual signalosome assembly and receptor stability determine how closely the responses converge.

### Catalytic-centered impairment

A useful focal to low-moderate reference pattern is **predominantly DOWN**, with selective contraction of RNA production and organellar maintenance.

| Process | Prioritized DOWN candidates |
|---|---|
| Pre-rRNA processing and ribosome production | `HEATR1`, `PDCD11`, `PDCD2`, `GTF3A`, `LAS1L`, `UTP14A` |
| RNA surveillance and processing | `DIS3`; selectively `XPO5`, `TARBP1` |
| Mitochondrial translation, import and protein maintenance | `MTIF2`, `MRPL3`, `TOMM7`, `TRAP1`, `LONP1` |
| Additional ribosome and turnover machinery | `RPL26L1`, `RPL7L1`, `PSMD7`, `UBQLN1` |

The possible decreases in `PSMD7` and the ubiquitin shuttle `UBQLN1` are particularly informative exceptions to an assumed proteasome-recovery response. RNA-associated changes can also be mixed: **UP `BUD31`, `PTBP3`** can accompany the processing decreases, and **UP `IDI1`** need not imply coordinated mevalonate induction.

Interpret this pattern as selective secondary remodeling, not a roster of direct COP9 substrates. A restricted `[MOD-RIBO]` contraction does not establish wholesale MYC-linked withdrawal, `[MOD-E2F-REP]` repression or generalized mitochondrial failure.

### Structural destabilization

For a noncatalytic integrity or scaffold lesion with substantial residual function, a **sparse, predominantly DOWN** pattern can be more informative:

- Prioritize **DOWN `HMMR`, `LMNB2`, `WDR18`, `AIMP2`**.
- Consider **DOWN `SMARCAD1`, `FASN`, `AGPAT1`** when replication-associated chromatin maintenance or membrane synthesis also weakens.

An isolated `HMMR` decrease does not establish full `[MOD-G2M]` contraction. Likewise, structural subunit membership alone does not justify transferring the catalytic-centered `HEATR1`/`PDCD11` and mitochondrial maintenance pattern. Strengthen that transfer when the lesion demonstrably compromises assembled deneddylase function and compatible records show the same downstream response.

Neither COP9 pattern requires NRF2 activation, proteasome recovery or a compensatory stress-induction arm.

## 5. Replication-associated ubiquitin adaptors

For adaptors associated with PCNA or DNA polymerase δ, distinguish two roles that can produce different consequences:

| Role | Consequence of depletion |
|---|---|
| Support of polymerase-associated transactions or fork competence | Impaired productive synthesis, potentially followed by selective contraction of S-phase transcription |
| PCNA-coupled recognition of licensing or cell-cycle substrates, exemplified by CRL4–DDB1–DTL/CDT2 | Failure to destroy DNA-associated regulatory substrates, potentially causing relicensing, rereplication or damage |

A physical PCNA association alone does not establish the second mechanism. Conversely, a demonstrated licensing-control defect should not be reduced to a generic decline in replication demand.

### Selective S-phase contraction

When loss of replication support reduces S-phase representation or replication-associated transcription, favor a **moderate, strongly DOWN-skewed** response. Concentrate `[MOD-E2F-REP]` on the clamp/loading and lagging-strand machinery (`PCNA`, `RFC4`, `FEN1`), nucleotide supply (`RRM2`, `TYMS`) and supported licensing components such as `MCM3`.

Particularly useful accompanying decreases are **`DTL`, `UBE2T`, `RAD18`**, reflecting reduced demand for replication-coupled ubiquitin regulation and damage tolerance. **DOWN `CENPW`** can accompany this pattern without widespread loss of mitotic transcription. These associations do not imply that the adaptor directly ubiquitinates the corresponding proteins or activates their genes.

Supported secondary decreases can extend beyond the replication module:

- **Mitochondrial translation and respiration:** `MRPL21`, `MRPL9`, `MRPL12`, `MRPL11`, `MRPS15`, `MRPS22`, `UQCRC1`.
- **Translation and RNA processing:** `EBNA1BP2`, `POLR3K`, `ETF1`, `DPH3`, `USP39`, `PRPF19`, `DDX23`.
- **Reduced secretory folding demand:** `SDF2L1`, `DNAJB11`, consistent with the contraction branch of `[MOD-ER-UPR]`.

This response does not require `MYC` RNA loss. If cells instead accumulate in S phase, replication transcripts may persist or rise despite impaired synthesis; resolve that alternative in `m34_replisome`. Assess `[MOD-G2M]` independently.

Some replication-associated adaptors also regulate Rho-family proteins. Altered Rho turnover can remodel the cytoskeleton without inducing actin or profilin transcripts. In K562, replication impairment alone likewise provides no evidence of erythroid differentiation.

## 6. Oxygen-dependent substrate recognition: VHL and HIF

Under oxygen-replete conditions, EGLN-family prolyl hydroxylases use oxygen, iron and 2-oxoglutarate to modify HIF-α proteins. VHL recognizes the hydroxylated substrate and recruits it to CRL2 for ubiquitination. Loss of recognition stabilizes HIF-α, permitting association with ARNT and activation of hypoxia-responsive transcription even when oxygen is available.

The strongest response requires ongoing basal degradation, expression of a compatible HIF-α isoform and accessible downstream targets. Pre-existing VHL loss, strong basal hypoxia or constitutive HIF stabilization can leave little incremental response.

### Dedicated VHL recognition failure

Prioritize a coherent induction pattern:

- **UP `VEGFA`** — angiogenic signaling.
- **UP `EGLN3`** — oxygen-sensing negative feedback.
- **UP `NDRG1`** — hypoxia-associated cellular adaptation.
- **UP `SLC2A1`** — glucose acquisition.

Extend conditionally to **UP `CA9`, `BNIP3`, `PDK1`, `HILPDA`, `ADM`** for pH regulation, mitochondrial adaptation, diversion of pyruvate from oxidation, lipid storage and paracrine signaling.

A HIF-2α-dominant state need not reproduce the full HIF-1α-associated glycolytic and acid-adaptation program. Neither `HIF1A` nor `EPAS1` RNA induction is required for stabilization of the corresponding protein.

### Shared ligase components

Elongin B/C (`ELOB`, `ELOC`) and other shared CRL2 components serve recognition systems beyond VHL. Elongin-associated machinery also has functions outside this ligase. For an incompletely specified elongin-associated lesion, keep the HIF inference weaker than for direct VHL loss and allow a minimal response.

Common NEDD8 or COP9 defects can affect CRL2 biochemically without making HIF the dominant transcriptional regulator. **Do not append the HIF program to a focal NRF2 response** unless oxygen-dependent substrate control is independently implicated.

## 7. Specialized ligases and degron-processing factors

### Individual ligases and substrate adaptors

For HERC-family ligases, specialized HECT or RING proteins, BTB adaptors and other individual receptors, establish three links:

1. The substrate is normally modified through this route in the relevant cellular state.
2. The modification controls a consequential property of the substrate.
3. Loss of that control predicts a directional transcriptional output.

Binding evidence alone does not establish functional turnover. Where the substrate pool is unknown, redundant or weakly engaged, a sparse or near-empty prediction is appropriate. There is no general HERC-family or substrate-adaptor RNA signature.

Conversely, loss of a dedicated negative regulator can strongly activate a single regulon. Impaired MDM2-dependent p53 turnover, for example, can recruit `[MOD-P53]` directly in a p53-competent cell without an initiating DNA lesion. That inference depends on the specific substrate relationship, not a generic association with proliferation or tumor suppression.

### NTAQ1 and the Arg/N-degron pathway

`NTAQ1` converts exposed N-terminal glutamine to glutamate. ATE1-dependent arginylation can then generate an N-terminal arginine recognized by UBR-family N-recognins, promoting ubiquitination and turnover.

Loss of `NTAQ1` interrupts **degron generation upstream of substrate recognition**. Susceptibility requires an accessible N-terminal glutamine, often exposed by prior protein processing. The related N-terminal asparagine route uses distinct deamidation machinery and need not be affected.

Favor protein stabilization of susceptible substrates without assuming increased substrate RNA, compensatory `ATE1` or UBR-family transcription, or generalized ubiquitin-system recovery. Unless a consequential regulatory substrate is engaged, this precise biochemical lesion can remain nearly silent at the RNA level.

## 8. Response calibration by interrupted step

The following are local working priors for the indicated sustained-depletion patterns. They describe compatible response regimes, not limits on all perturbations within a machinery class. Apply Core §§1–2 for assay calibration and same-target evidence.

| Lesion and functional context | Working scale and polarity | Distinguishing evidence |
|---|---|---|
| Partial common NEDD8 activation failure with responsive NRF2 | Focal, strongly UP; approximately 10–50 genes | Coherent NRF2 defense with selective metabolic or ferritin recruitment |
| Direct KEAP1 recognition failure | UP-biased; breadth depends on basal NRF2 activity | Active KEAP1-dependent turnover before depletion |
| Catalytic-centered COP9 impairment | Focal to low-moderate, predominantly DOWN; approximately 30–70 genes | Selective RNA-production and mitochondrial maintenance contraction |
| Buffered structural COP9 destabilization | Sparse, predominantly DOWN; approximately 10–50 genes | Restricted structural, assembly and translation-support decreases |
| Replication-supporting adaptor with S-phase contraction | Focal to moderate, strongly DOWN; approximately 50–200 genes | Replication-selective repression with potentially preserved late-cycle transcription |
| Dedicated VHL recognition failure | Coherent HIF induction where competent | Basal hydroxylation-dependent turnover and responsive HIF isoform |
| Shared elongin component or specialized ligase without established regulatory substrate | Silent to focal | Evidence for a particular active receptor–substrate route |
| Extensive ubiquitin-conjugation or common CRL failure | Variable, potentially systemic | Multiple consequential substrate defects, licensing failure or independently supported proteostasis stress |

When several cullin-dependent pathways are plausible, identify which substrates are most dependent on the lost activity and which can still drive transcription. A focal NRF2 response, selective COP9-associated repression and replication-linked withdrawal are distinct outcomes of impaired ubiquitin regulation—not interchangeable fragments of a universal stress signature.
