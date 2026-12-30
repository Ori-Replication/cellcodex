# Amino-Acid Supply, Cytosolic tRNA Charging and GCN2 Signaling

## The limiting step: availability of charged cytosolic tRNA

Cytosolic aminoacyl-tRNA synthetases (aaRSs) maintain the translation-ready tRNA pool through the reaction:

\[
\text{amino acid}+\text{tRNA}+\text{ATP}
\rightarrow
\text{aminoacyl-tRNA}+\text{AMP}+\text{PP}_{i}
\]

A consequential charging defect depletes aminoacylated forms of the cognate tRNA and increases the uncharged fraction. Two consequences follow through distinct mechanisms:

- **Direct elongation limitation:** insufficient charged tRNA at cognate codons promotes ribosome pausing and, when demand exceeds supply sufficiently, ribosome queueing and reduced protein synthesis.
- **Regulated initiation restraint:** uncharged tRNA and ribosome-associated stress can activate GCN2, reducing initiation demand while favoring adaptive translation.

The canonical signaling chain is:

**Amino-acid insufficiency or aaRS failure → cognate tRNA undercharging → GCN2 activation → eIF2α phosphorylation → inhibition of eIF2B-mediated nucleotide exchange → reduced ternary-complex availability → preferential ATF4 translation → nutrient adaptation and growth restraint.**

The elongation defect persists if GCN2 signaling fails. Conversely, direct eIF2B impairment can recruit ATF4-dependent adaptation without a primary charging defect. This distinction determines which effects can legitimately transfer between superficially similar translation-stress profiles.

## Identify the source of undercharging

| Lesion | First limiting step | Directional implications |
|---|---|---|
| Catalytic cytosolic aaRS depletion | Aminoacylation of the cognate mature tRNA | Favor `[MOD-ISR]` when residual charging cannot meet demand; substantial secondary contraction is possible. |
| `FARSA` or `FARSB` depletion | Functional cytosolic phenylalanyl-tRNA synthetase (PheRS) capacity | Shared phenylalanine-charging defect, with subunit-dependent residual activity and response breadth. |
| Multisynthetase-complex auxiliary depletion | Organization, stability or availability of associated synthetases | Determine which charging activities actually become limiting; structural disruption need not produce generalized starvation. |
| Amino-acid importer depletion | Intracellular availability of one or more amino acids | Often buffered by alternative uptake or synthesis; can converge with catalytic aaRS failure when charging becomes substrate-limited. |
| Proofreading or editing impairment | Fidelity of aminoacylation rather than necessarily its total capacity | Misincorporation and cytosolic proteotoxicity may outweigh uncharged-tRNA signaling. |
| GCN1 or GCN2 depletion | Transmission of the undercharging signal | Attenuated adaptive signaling under nutrient stress, not restoration of charging or automatic induction of starvation genes. |

The principal severity determinant is **residual charging capacity relative to translational demand**. Consider enzyme persistence, cognate tRNA utilization, amino-acid availability, codon demand and the extent to which initiation restraint can relieve pressure on the affected elongation step. A partial defect can sustain a selective adaptive response without substantial proliferative loss; stronger depletion can produce a broad, predominantly DOWN transcriptome.

Distinguish depletion of an aaRS protein from a hypothetical editing-selective mutation. CRISPRi generally reduces all functions of the depleted protein. Prioritize impaired charging unless the target's established biochemical role or empirical response supports a different limiting step.

For deficient production or maturation of the tRNA substrate itself, use `m19_pol_iii_trna`. Mitochondria-specific aminoacylation belongs to `m01_mt_expression`; direct eIF2/eIF2B depletion belongs to `m21_eif2`.

## Cytosolic synthetases and complex dependencies

### Single-amino-acid dependencies

`DARS1` supplies cytosolic Asp-tRNA and is distinct from mitochondrial `DARS2`. Loss of `DARS1` can produce an aspartate-charging defect even when free intracellular aspartate remains available. Do not infer depletion of aspartate-dependent nucleotide substrates solely from reduced Asp-tRNA formation.

Likewise, increased amino-acid acquisition after synthetase depletion represents an attempted adaptation, not necessarily an effective biochemical rescue. Additional substrate cannot substitute for a severely depleted catalytic activity.

For dual-localized synthetases such as `KARS1` and `GARS1`, determine whether the perturbation compromises cytosolic charging, mitochondrial translation or both. Isoform usage and compartment-specific reserve capacity determine which response dominates.

### Cytosolic PheRS: `FARSA` versus `FARSB`

Cytosolic PheRS is an α₂β₂ heterotetramer. `FARSA` encodes the α subunit containing the aminoacylation catalytic site; `FARSB` encodes the β subunit, which contributes to tRNA recognition, editing and functional complex architecture.

**Both subunits can be obligatory for effective Phe-tRNA charging.** Treat `FARSB` neither as an inert scaffold nor as an editing-only perturbation. Its depletion can compromise the entire charging reaction. Conversely, shared PheRS dependence does not establish identical residual activity, stress amplitude or secondary transcriptional effects after depletion of the two subunits.

`FARSA` and `FARSB` are therefore especially informative functional neighbors for one another. Use their shared response to establish the PheRS-associated program and retain their individual empirical exceptions.

### Multisynthetase complex

The mammalian multisynthetase complex (MSC) organizes `DARS1`, `IARS1`, `KARS1`, `LARS1`, `MARS1`, `QARS1`, `RARS1` and bifunctional `EPRS1`, together with the auxiliary proteins `AIMP1`, `AIMP2` and `EEF1E1` (AIMP3).

Distinguish three mechanisms:

- **Loss of an individual catalytic activity:** Start with the affected cognate tRNA pool. MSC membership does not establish simultaneous failure of every associated synthetase. `EPRS1` is an important exception to a strictly single-amino-acid model because it supplies both glutamyl- and prolyl-tRNA synthetase activities.
- **Loss of an organizing interface:** An auxiliary protein can affect several synthetases through destabilization or mislocalization. Expand beyond one charging activity only when the affected partners and functional consequences support it.
- **Loss of a noncanonical regulatory function:** MSC-associated proteins also participate in signaling and other regulatory processes. An auxiliary perturbation with preserved charging capacity may exhibit little GCN2-dependent adaptation.

An unrelated synthetase cannot replace the missing cognate reaction. Collateral aaRS induction is most credible as part of `[MOD-ISR]`, not as stoichiometric replacement within the MSC. Individual synthetase transcripts can instead decline during growth contraction; `RARS1` repression in a `FARSA` context is one such empirical exception.

## Amino-acid import and intracellular supply

For transporter perturbations, determine which intracellular pool becomes limiting **before** invoking charging failure. Transporter expression alone does not establish net uptake, particularly for obligate exchangers.

| Transport system | Proximal consequence of impairment | Distinctive response to evaluate |
|---|---|---|
| `SLC7A5`–`SLC3A2` (LAT1/CD98) | Reduced exchange-mediated acquisition of large neutral amino acids, including leucine and phenylalanine | Essential-amino-acid limitation, nutrient-signaling restraint and potentially cognate undercharging. `SLC3A2` loss can affect additional light-chain partners. |
| `SLC38A1`, `SLC38A2` | Reduced sodium-coupled neutral-amino-acid uptake | Alternative neutral-amino-acid transport and secondary limitation of intracellular exchange substrates. |
| `SLC1A5` | Altered neutral-amino-acid exchange and glutamine availability | Nitrogen supply, anaplerosis and exchange-supported essential-amino-acid uptake can be affected independently of direct charging stress. |
| `SLC7A1` | Reduced cationic amino-acid uptake | Prioritize arginine or other cationic-amino-acid dependence according to extracellular supply and alternative uptake. |
| `SLC7A11`–`SLC3A2` (system xᶜ⁻) | Reduced cystine import coupled to glutamate export | Distinguish cysteine limitation for charging from glutathione depletion and `[MOD-REDOX]` recruitment. |

Three states are particularly important:

1. **Buffered supply restriction:** Alternative transporters, intracellular synthesis or protein recycling preserve charging. The response may remain focal despite measurable loss of transport activity.
2. **Nutrient-signaling restriction without substantial undercharging:** Reduced amino-acid availability can diminish mTORC1-supported investment before the translation-ready tRNA pool becomes limiting. Do not infer a full GCN2 response from this state. See `m09_lysosome` for lysosomal nutrient-sensing machinery.
3. **Sustained substrate-limited charging:** Intracellular amino-acid availability falls below the requirement for effective aminoacylation. A transporter lesion can then generate strong `[MOD-ISR]` and, in highly dependent cells, systemic growth contraction.

A compact supply response may include `TRIB3`, `DDIT4`, `SLC7A1` and selected serine or one-carbon enzymes without extensive replication or mitotic repression. Recruitment of alternative transporters should reflect the missing substrate and a feasible transport route. For example, increased expression of a light-chain transporter may have little restorative value if its required heavy chain is limiting.

`SLC7A11` is a particularly reversible readout: its induction can accompany amino-acid adaptation or oxidative defense, while its depletion can initiate a cysteine-specific redox deficit. Neither observation alone establishes generalized neutral-amino-acid starvation.

## GCN2 competence and adaptive translation

GCN2 (`EIF2AK4`) integrates uncharged-tRNA availability with ribosome-associated stress, supported by GCN1. Activated GCN2 phosphorylates eIF2α (`EIF2S1`), restricting ternary-complex regeneration and favoring translation of upstream-open-reading-frame-regulated transcripts such as `ATF4`.

Use `[MOD-ISR]` for the transcriptional program, with the following charging-specific distinctions:

- **Sustained adaptation:** Coherent induction of `TRIB3`, `DDIT3` and `PPP1R15A` supports prolonged signaling. Nutrient acquisition and biosynthetic recruitment strengthen the interpretation that the response concerns amino-acid availability rather than nonspecific translational impairment.
- **Selective nutrient adaptation:** `ASNS` is especially plausible in strong `DARS1`-like responses but is not obligatory. `SLC7A1` can supplement the shared transporter neighborhood when increased cationic-amino-acid uptake is supported.
- **Growth restraint:** `DDIT4`, `EIF4EBP1`, `IFRD1` and `BTG1` can accompany sustained charging stress. Resolve their transcriptional recruitment separately from reduced translation or mTORC1 activity.
- **Signal-transmission failure:** Depleting `GCN1` or `EIF2AK4` can weaken ATF4-dependent induction when a relevant basal or induced stress is present. Repression of adaptive targets requires evidence that their control-state expression depends on this signaling. A weak response is plausible under nutrient-replete conditions.

Neither increased `EIF2AK4` or `GCN1` RNA nor increased total `ATF4` RNA is required for pathway activation. Severe elongation failure can also restrict synthesis of the adaptive machinery itself. Consequently, ISR amplitude is not a monotonic measure of charging severity.

## Directional architecture beyond the ISR

### Adaptation can coexist with biosynthetic contraction

A strong charging lesion can recruit a compact UP program while generating extensive DOWN regulation through loss of proliferative and biosynthetic investment. Resolve the following branches independently:

| Branch | Charging-specific interpretation |
|---|---|
| `[MOD-ISR]` versus `[MOD-ANAB]` | ATF4-driven `PHGDH` and `PSAT1` induction can persist despite reduced nucleotide or lipid demand. `SHMT2`, `MTHFD2` and `MTHFD1L` require separate evidence of maintained mitochondrial one-carbon adaptation. |
| `[MOD-RIBO]` | Elongation limitation occurs downstream of ribosome production. Selected structural and translation-associated RNAs can rise or become relatively enriched even as nucleolar investment declines. |
| `[MOD-E2F-REP]` and `[MOD-G2M]` | Sustained charging insufficiency can drive extensive contraction when cells withdraw from cycling. Persistent phase occupancy may preserve either program; charging failure does not directly specify an arrest phase. |
| `[MOD-CYTO-FOLD]` | Favor induction with demonstrated mistranslation or cytosolic proteotoxic burden. Reduced nascent-chain synthesis can instead lower constitutive folding demand. |
| `[MOD-ER-UPR]` | Reduced secretory client synthesis can suppress ER maintenance. Selected ER-associated stress transcripts do not establish broad luminal overload. |
| `[MOD-STRESS-AUTO]` | Nutrient recovery and selective cargo handling can be recruited even without generalized proteotoxicity. |
| `[MOD-REDOX]` | Particularly relevant to cystine, cysteine and glutathione limitation; not an obligatory consequence of every uncharged-tRNA signal. |

Charging failure does not itself establish nucleolar surveillance. Recruit `[MOD-P53]` only with evidence of an appropriate secondary trigger and a competent checkpoint response.

### Empirical extensions for substantial charging defects

The following neighborhoods extend the Core modules where comparable perturbations support them. They are useful for recovering responses that would be missed by an ATF4-centered prediction alone.

**Selective UP or relative enrichment**

- Translation-associated transcripts: `EIF1`, `RACK1`, `RPL28`, `RPL36A`, `RPS8`, `RPS14`, `RPS15A`.
- Stress and cargo handling: `HSPA13`, `ZFAND1`, `ZFAND3`, `CALCOCO2`, with selected `HERPUD1` or `SQSTM1` recruitment when the corresponding branch is active.

Individual ribosomal transcripts can diverge; `RPS26`, for example, can decline despite enrichment of other structural components. Do not reinterpret this mixed pattern as restored protein synthesis.

**Conditional DOWN during sustained growth contraction**

- RNA processing and maintenance: `HNRNPH1`, `SF3B1`, `SF3B5`, `SRSF7`, `SNRNP70`, `SNRPB`, `SNRPG`, `DHX9`, `EXOSC7`, `EXOSC10`.
- Carbon metabolism and membrane investment: `PGAM1`, `LDHA`, `TPI1`, `FH`, `PCYT2`, `MPC2`, alongside supported lipid branches of `[MOD-ANAB]`.
- Deeper withdrawal from biosynthetic machinery: `POLR1B`, `PPAN`, `SNU13`, `EIF4A1`, `EIF4G2`, together with the relevant nucleolar branch of `[MOD-RIBO]`.
- Constitutive protein maintenance: `TCP1`, `CCT3`–`CCT8`, `PSMD1`, `PSMD3`, `UFD1`, `UBE2L3`.

The last branch is especially state-dependent. Severe contraction in K562 training responses can extend into chaperonin, proteasome and nucleolar machinery. A cell retaining substantial secretory or differentiated metabolic investment may preserve or induce selected maintenance functions instead. These are secondary investment changes, not direct biochemical consequences of missing aminoacyl-tRNA.

## HCT116 reference: `DARS1`, `FARSA` and `FARSB`

The most informative shared HCT116 induction neighborhood is:

**UP: `LCN2`, `SPRR2D`, `LURAP1L`, frequently accompanied by `GTPBP2`.**

This recurrent combination links aspartyl- and phenylalanyl-tRNA charging failure in an epithelial context. It captures a response beyond the canonical ATF4 regulon and should receive substantial weight for comparable charging perturbations in cells capable of expressing the associated epithelial stress program. It is not a universal readout of GCN2 activation or evidence of an independent inflammatory response.

Preserve the additional target-weighted induction neighborhoods:

| HCT116 perturbation | Additional observed UP candidates |
|---|---|
| `DARS1` | `HKDC1`, `IL20RB`, `FGF19`, `KLF4`, `ASNS`, `GOLGA8A`, `ADGRG1`, `CLGN` |
| `FARSA` | `ROBO3`, `UPP1`, `DMGDH`, `CALB2`, `FGF19`, `CLGN`, `JDP2`, `ERN1` |
| `FARSB` | `IL20RB`, `GRB7`, `NIBAN1`, `PTPDC1`, `PABPC1L`, `HBEGF`, `UPP1`, `CCPG1` |

The overlaps provide useful intermediate-strength evidence: `UPP1` recurs across both PheRS subunits, `FGF19` and `CLGN` across `DARS1` and `FARSA`, and `IL20RB` across `DARS1` and `FARSB`. These relationships do not make the remaining subunit-specific candidates interchangeable.

Local DOWN observations include `CCNE1`, `TUBGCP5`, `CENATAC`, `PWP2` and, in a `FARSA` context, `RARS1`. Retain them according to the specific archive record and the accompanying cell-cycle, nucleolar or synthetase response.

**Scale implication:** HCT116 `DARS1` depletion can exceed 1,000 detected transcript changes, while `FARSA` and `FARSB` perturbations can reach the high hundreds. These are important upper-tail examples within X-Atlas/Orion. A prediction limited to epithelial markers and a compact ISR would miss much of the response when charging failure propagates into extensive growth and RNA-maintenance contraction. Use Core §1 and comparable records to determine breadth; the observed examples are neither quotas nor ceilings.

## Convergence with mitochondrial and eIF2B perturbations

HCT116 charging profiles can resemble responses to `PHB1`, `TIMM44` or `EIF2B3` depletion. These comparisons help identify shared adaptive and epithelial outputs, but the initiating lesions remain distinct.

| Reference neighborhood | Primary lesion | What can transfer |
|---|---|---|
| `DARS1`, `FARSA`, `FARSB` | Cognate cytosolic tRNA undercharging and direct elongation limitation | Charging-associated nutrient adaptation, recurrent epithelial responders and target-weighted secondary programs. |
| `PHB1`, `TIMM44` (`m02_mt_import`) | Mitochondrial membrane organization or precursor import failure | Compatible stress-induced transcription and epithelial remodeling, including overlap around `LCN2` and `SPRR2D`. |
| `EIF2B3` (`m21_eif2`) | Impaired eIF2 nucleotide exchange and ternary-complex regeneration | Shared adaptive translation outputs, growth restraint and compatible downstream co-regulation. |

For archive selection, prioritize the same synthetase or obligatory partner to establish charging-specific effects. Use other cytosolic aaRSs to assess the consequences of sustained elongation limitation. Mitochondrial and eIF2B records are most informative for identifying **convergent downstream programs**, not for establishing cognate undercharging, importer dependence or response magnitude.

In particular, the extreme HCT116 `EIF2B3` response does not set the expected breadth of every charging lesion, and mitochondrial convergence does not establish a primary respiratory defect. The decisive distinction is whether the cell lacks **amino-acid substrate, aminoacylation capacity, competent stress sensing or initiation-factor recycling**. Those failures can share induced transcripts while differing substantially in their direct translational consequences and the extent of secondary repression.
