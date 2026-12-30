# Extracellular Inputs, Adhesion, Receptors and Signal Transduction

The decisive question is **which sustained cellular function depends on the depleted component under the conditions of the assay**. A receptor can be fully capable of responding to stimulation yet contribute little to basal transcription. Conversely, an extracellular protein with no intracellular catalytic activity can maintain an extensive growth program through physical attachment.

Distinguish three routes to altered RNA abundance:

- **Withdrawal of an active input:** loss of ligand availability, receptor engagement, mechanical support or sustained intracellular signaling.
- **Compensatory rewiring:** recruitment of alternative signaling regulators, structural reinforcement or extracellular remodeling.
- **Target-specific local effects:** changes at a shared regulatory locus that need not reflect the encoded protein’s signaling function.

There is no universal surface-signaling regulon. Establish which route is operating before selecting directional responders.

## Establishing functional engagement

| Dependency | Evidence for sustained input | Reasons depletion may have little effect |
|---|---|---|
| Extracellular environment | Endogenous ligand production, persistent stimulation, deposited matrix or appreciable extracellular substrate turnover | Absent agonist, transient stimulation, scarce substrate |
| Functional assembly | Compatible receptor isoforms, obligatory subunits, coreceptors and appropriate membrane localization | Incomplete complex, incompatible isoform, missing accessory machinery |
| Local dependence | Limiting ligand, indispensable structural chain, dominant local enzyme or adaptor | Alternative ligands, redundant receptors, extracellular complementation |
| Intracellular coupling | Relevant effectors remain dependent on upstream activity | Constitutively active downstream signaling, parallel inputs, effective feedback |
| Maintained cellular state | Anchorage-dependent growth, epithelial organization or sustained mitogenic and second-messenger signaling | Desensitization, transient phosphorylation changes, buffered messenger pools |

Apply Core §1 to the resulting dependency. A non-obligate peripheral relay often supports only a focal response. Loss of a limiting basement-membrane component can produce a moderate bidirectional response or propagate much further if anchorage-dependent growth collapses. Pathway size is a poor proxy for either outcome.

**Loss of signaling capacity is not necessarily loss of basal signaling.** Where basal activity does fall, distinguish pathway-induced feedback transcripts, which may decrease, from alternative signaling machinery, which may increase. Most constitutively expressed pathway components need not change.

## Extracellular ligands and modulators

### Autocrine, paracrine and matrix-retained inputs

Establish whether the depleted ligand reaches a competent receptor in an active form and contributes materially to its occupancy. Secretion into shared medium can permit complementation by neighboring cells. Local capture by matrix or cell-surface proteoglycans can instead make receptor stimulation particularly dependent on nearby production.

**FGF-family inputs.** Match the ligand to the expressed FGFR splice isoform. FGFR gene expression alone does not establish a compatible ligand-binding domain. Check heparan sulfate availability and, for specialized endocrine FGFs, the required coreceptors. Only appreciable, non-bypassed receptor input supports a prediction of reduced sustained MAPK-dependent transcription.

**Wnt-family inputs.** Separate canonical β-catenin stabilization from effects on polarity, adhesion and cytoskeletal organization. Loss of a limiting canonical ligand can favor `AXIN2` and `NKD1` **DOWN**. Alternative Wnts or ligand-independent β-catenin stabilization weaken this inference. In HCT116, activating `CTNNB1` alteration is a particular reason not to assume canonical repression after extracellular Wnt depletion.

Specialized Wnt responses can require additional machinery. WNT7-dependent signaling in its characteristic vascular context can require `RECK` and `ADGRA2` (GPR124) alongside compatible Frizzled–LRP receptors. Generic Frizzled expression does not establish this configuration.

### Presentation, sequestration and extracellular processing

The sign of a modulator lesion depends on how it changes receptor access to active ligand.

| Normal extracellular function | Consequence of depletion |
|---|---|
| Ligand presentation or productive coreceptor assembly | Reduced receptor stimulation |
| Ligand sequestration | Increased access to previously bound ligand, if it remains active |
| Matrix storage and sustained release | Possible transient release followed by diminished long-term availability |
| Proteolytic processing | Preservation of substrates normally inactivated, but loss of products normally activated or released |

Matrix association does not establish a structural attachment requirement. Likewise, reported extracellular Toll-like receptor agonism does not justify `CXCL8` or `CXCL1` **DOWN** without evidence that the factor maintains inflammatory signaling in the relevant cells. Withhold `CCN1`, `CCN2`, `SERPINE1` and `FN1` repression when neither a mechanical dependency nor a specific regulatory input is established.

## Basement-membrane attachment and mechanosensitive maintenance

### Structural laminin dependence

A limiting laminin chain can impair heterotrimer assembly and deposition, reducing productive engagement of integrins or other attachment receptors. Loss of that physical interface can simultaneously disturb force transmission, epithelial organization and anchorage-supported proliferation.

Determine which heterotrimer the cells actually use. Alternative laminin chains, exogenous coating and previously deposited matrix can preserve attachment despite reduced new synthesis. Hemidesmosomal dependence requires compatible laminin and receptor composition; it is not a general property of all laminin-containing matrices.

When anchorage is genuinely compromised in an adherent epithelium, distinguish the following response branches:

| Consequence | Directional candidates | Conditions for extension |
|---|---|---|
| Compensatory pericellular remodeling | `F3`, `PLAU` **UP** | Evidence of active remodeling rather than loss of matrix production alone |
| Structural reinforcement | `KRT19`, `FHL2` **UP** | `BCAR3`, `RHOD`, `CDC42EP3` **UP** with adhesion and actin reorganization |
| Weakening of the attachment-associated epithelial state | `CRIP1` **DOWN** | `BMPR1A`, `ID1`, `ID2` **DOWN** if BMP-responsive signaling also weakens |
| Reduced anchorage-supported replication | `PCLAF`, `ATAD2`, `FANCA`, `MMS22L` **DOWN** | Expand through `[MOD-E2F-REP]` with declining replication commitment; consider `H2AZ1` and `SAE1` when co-regulated |
| Attachment-related stress | Conditional `[MOD-P53]` **UP**, particularly `PHLDA3`, `TIGAR`, `RPS27L` | Require competent surveillance and substantial stress; `SERPINB5` can accompany the epithelial response |

Structural reinforcement can increase precisely because attachment has weakened. Replication-associated transcription can decline without complete arrest, extensive cell death or obligatory `[MOD-G2M]` contraction.

**Failed matrix assembly does not establish matrix-transcript repression.** Loss of a heterotrimer partner can prevent deposition without decreasing `LAMA5` or `LAMC1` RNA. Nor does laminin disruption alone establish loss of collagen maturation through `FKBP10` and `P3H4`, or repression of `DST`, `FRMD5` and `GPC6`.

Do not transfer this response to suspension cells on the strength of individual matrix-binding receptors. The relevant dependency is physical use of the affected substrate.

### Altered force transmission without wholesale attachment failure

Focal adhesion signaling integrates receptor engagement, spreading, actomyosin tension and junctional restraint through FAK/SRC-associated pathways and Rho-family GTPases. Loss of a force-transmitting component can reduce tension; loss of a restraint on contractility can increase it or redistribute force between adhesions and junctions. Assign `CCN1` and `CCN2` direction only after resolving the resulting sustained YAP/TAZ-associated transcriptional state.

A specialized protein can retain a **nonmuscle role in epithelial mechanical maintenance** without being required for basement-membrane assembly. A distinct, often focal response is then plausible:

- `KRT8` and `KRT18` **DOWN together** when maintenance of the epithelial intermediate-filament system weakens.
- `S100A14` and `CST6` **DOWN** if epithelial differentiation-state maintenance also declines.

This pattern can also follow depletion of a receptor or membrane protein with an established role in maintaining that epithelial state. It differs from compensatory `KRT19` induction after structural attachment failure. Neither pattern establishes an epithelial–mesenchymal transition or its reversal.

## Surface receptors and extracellular signal processing

### GPCRs and other ligand-dependent receptors

Identify the occupied receptor, coupled transducer and local effector pool. For receptors with appreciable tonic activity, the following are **proximal biochemical consequences**, not predetermined RNA signs.

| Coupling | Consequence of receptor depletion | What can preserve or redirect output |
|---|---|---|
| Gs | Reduced receptor-driven adenylyl cyclase stimulation | Other Gs inputs and phosphodiesterase adaptation |
| Gi/o | Relief of inhibition of susceptible adenylyl cyclases; loss of Gβγ-dependent inputs | Limited basal cyclase activity or simultaneous weakening of other effector branches |
| Gq/11 | Reduced receptor-driven phospholipase C activity, IP3 production and DAG signaling | Other receptors, calcium-store dynamics and PKC feedback |
| G12/13 | Reduced receptor-dependent Rho activation | Integrin engagement and alternative GTPase regulators |

Compartmentalized cAMP, calcium-pulse timing, receptor scaffolding and desensitization can separate acute agonist responses from sustained transcriptional dependence. A Gi/o-coupled neuropeptide receptor can retain limited non-neuronal signaling without sustaining a recognizable neuronal or cAMP regulon.

For TNF-family receptors, establish ligand availability, productive receptor clustering and adaptor recruitment before inferring loss of NF-κB-associated transcription. The balance between survival and death signaling depends on the receptor complex engaged.

HEK293T's capacity to express and couple experimentally introduced receptors is not evidence that an endogenous receptor, its accessory machinery and its physiological ligand coexist. Partial neuronal-associated expression can support a particular interaction without establishing a functional neurotransmitter system.

### Ectoenzymes and purinergic tone

Trace both **persistent substrate and missing product** through the extracellular reaction sequence. Modest ectoenzyme abundance can matter when turnover continuously shapes ligand availability near the membrane.

- Loss of ATP/ADP-hydrolyzing activity can prolong nucleotide-dependent P2 receptor signaling while reducing downstream adenosine supply. Resolve ATP and ADP separately when their receptors differ.
- Loss of AMP hydrolysis more directly limits adenosine generation while permitting AMP accumulation.
- The cAMP consequence of reduced adenosine depends on the balance of active Gi/o- and Gs-coupled adenosine receptor subtypes.

Nucleotide release, sequential ectoenzyme activities and receptor expression determine whether these changes reach transcription. Altered purinergic tone alone does not justify a broad inflammatory, calcium or cAMP response.

### Ligand-gated receptor subunits

Verify compatible subunits, productive assembly, surface delivery and agonist availability. For ionotropic receptors, also resolve the electrochemical gradient. A chloride-permeable channel is not intrinsically inhibitory: the effect of opening depends on the chloride reversal potential relative to resting potential and on competing conductances.

Outside the canonical excitable lineage, a lone subunit offers little evidence for channel-dependent transcription. Where target-specific evidence supports a consequential state change, distinguish two **alternative secondary patterns**, neither of which follows directly from reduced ion flux.

**Biosynthetic investment with reduced structural processing**

- `RRN3`, `NOP2`, `RPL22L1` **UP** alongside `FKBP10`, `P3H4` **DOWN** when ribosome production increases while collagen maturation declines.
- Extend the biosynthetic branch through `[MOD-RIBO]` and `IMP4`; consider `PHF5A`, `DDX20`, `CWC15`, `CD2BP2` and `RBM42` **UP** only with coordinated RNA-processing investment.
- `CDT1`, `POLE` and `PDRG1` **UP** require additional evidence of increased replication commitment. Structural attenuation can extend to `SLIT3`, `GPC6`, `FRMD5` and `DST` **DOWN**.

**Stress-associated metabolic attenuation**

- Selected `[MOD-P53]` outputs, particularly `MDM2`, `RRM2B` and `ZMAT3`, can rise alongside `SAT1` **UP**. In HEK293T, retain supported individual responses without inferring intact p53–RB checkpoint execution.
- `CHCHD10`, `CHCHD5`, `COA4`, `SLC25A11` and `PDHA1` **DOWN** support a mitochondrial maintenance and oxidation branch. Stronger evidence can extend repression to `MRPL24`, `MRPL40`, `GRPEL1`, `UQCRC1` and `BCKDK`.
- `NDUFAF6` can increase despite broader mitochondrial attenuation, consistent with selective assembly compensation. Resolve `PHGDH`, `MGST1` and `GSTM3` separately against anabolic and redox demand.

Without evidence distinguishing these states, do not combine their responders or substitute a generic immediate-early repression signature.

## Peripheral intracellular signaling relays

### MAPK branch identity and signal duration

A peripheral kinase that contributes to sustained nuclear ERK activity can produce a focal, predominantly downward response:

- `FOSL1` **DOWN** — reduced maintenance of sustained AP-1-associated transcription.
- `DUSP5` **DOWN** — reduced induction of nuclear ERK feedback machinery.

Declining expression of a negative-feedback phosphatase is compatible with weaker pathway input. It does not imply that the initial lesion activated ERK.

Nuclear feedback, cytoplasmic phosphatase induction and immediate-early transcription have different kinetics. `DUSP6`, `ETV5`, `EGR1`, `FOS` and `JUN` need not fall with this pair; acute changes may have resolved by the depletion endpoint.

A kinase feeding MAP2K5–MAPK7 (MEK5–ERK5) or stimulus-dependent JNK signaling is not equivalent to an obligatory RAF–MEK1/2–ERK1/2 component. In HCT116, activating KRAS and PI3K signaling can further buffer loss of upstream or parallel input. `CXCL8` repression or `CDKN1A` induction requires a separate connection to inflammatory maintenance or growth restraint.

### Second-messenger production, clearance and conversion

Identify whether the target synthesizes a messenger, clears it or converts it into another active species. The concentration near the relevant effector can change differently from the bulk cellular pool.

An **IP3-consuming kinase** illustrates the ambiguity. Depletion can increase IP3 availability for calcium release while reducing signaling-active IP4 production. Alternative clearance, store depletion and refilling, channel feedback and oscillation frequency determine whether the result is sustained, transient or locally restricted.

- `RCAN1` **UP** requires sustained or appropriately repeated calcium–calcineurin–NFAT signaling.
- Possible calcium–MAPK cross-talk alone does not support `DUSP4`, `FOSL1` or `IER3` **UP**.
- Loss of a consuming enzyme need not yield the transcriptional inverse of losing a producing enzyme.

Apply the same substrate–product distinction to cyclic nucleotides and membrane phosphoinositides.

### Small-GTPase adaptors and compensatory rewiring

Exchange factors, GTPase-activating proteins (GAPs), scaffolds and membrane recruitment mechanisms control where and when a GTPase is active. Loss of a GAP-recruiting scaffold need not reproduce GAP depletion: the scaffold may also organize activating machinery or restrict both activities to a particular membrane region.

A neuronal-enriched adaptor can retain a function in HEK293T when its interacting Rac-regulatory machinery is present. For disruption of **BCR-associated Rac regulation**, a focal compensatory response can favor:

- `VAV2` **UP** when alternative Rac-regulating capacity is recruited.
- `IQSEC1` and `RALGPS1` **UP** when compensation extends to interconnected ARF- and Ral-regulatory networks.

These factors do not act interchangeably on one GTPase. Their joint induction is more consistent with redistribution of regulatory capacity across connected membrane and cytoskeletal systems than with a uniform change in Rac activity. Do not infer wholesale actin, MAPK or proliferation remodeling from this pattern.

If the established proximal defect is actin-dependent vesicle movement, receptor recycling or motor-directed cargo delivery, use `m08_cargo_sorting` rather than interpreting it as a signaling-only adaptor lesion.

## Specialized membrane proteins, transporters and local regulatory effects

A specialized membrane protein may retain a conserved interaction outside its tissue of origin even when its characteristic physiological function is absent. Distinguish three cases:

1. **Retained structural or signaling interaction.** Predict through the expressed partner and maintained function. An epithelial membrane component can support the `KRT8`–`KRT18` system independently of its specialized transport activity.
2. **Plausible but incompletely characterized transport.** Resolve the transported species, driving force, exchange partners and direction of net flux. Loss of an exchanger can conserve one substrate while limiting another. Uncertain nutrient transport is insufficient to recruit `[MOD-ISR]`.
3. **Missing specialized structure or environment.** A ciliary membrane or transition-zone association, for example, does not establish a requirement for `AURKB`, `UBE2C` or `CENPF` expression in proliferating cells. Do not replace the missing dependency with a generic membrane-stress or mitotic phenotype.

Route established amino-acid uptake defects to `m20_charging`, lysosomal nutrient sensing to `m09_lysosome` and metal handling to `m37_metal_homeostasis`. Use `m39_transcription_factors` for direct depletion of a nuclear regulon controller rather than loss of its upstream input.

### Preserve locus-specific cis effects

A documented shared promoter or local regulatory dependency can support a specific neighboring transcript decrease even when the surface protein has little detectable trans-acting function. Retain **`HDAC3` DOWN** for the relevant 5q31.3 perturbation when the shared regulatory context is established. This is a locus-specific CRISPRi effect, not evidence that receptor depletion generally represses chromatin regulators.

Proximity alone does not establish analogous repression of `IDH1`, `BORCS6` or `VAMP2`. A supported local change can constitute the principal prediction without implying that the encoded surface protein maintains a broader signaling program.
