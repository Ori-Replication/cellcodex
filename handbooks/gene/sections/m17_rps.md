# Structural 40S Insufficiency and Ribosomal Protein Delivery

## The limiting step: structural client availability

**Loss of a cytosolic RPS protein or its dedicated escort → insufficient structural protein incorporation into pre-40S particles → reduced production of functional 40S subunits → impaired initiation and 80S formation → subunit imbalance, protein quality control and conditional nucleolar surveillance.**

The defining lesion is a **missing structural client**, not necessarily a failure of the machinery that processes pre-rRNA. Structural protein depletion can itself interrupt 18S maturation, but the assembly position of the missing protein determines which intermediates are affected and which other proteins fail to incorporate.

Three consequences can develop independently:

- **Subunit imbalance:** continued 60S production can leave large subunits in relative excess, favoring selective reductions in large-subunit investment.
- **Orphan-protein burden:** failure to incorporate other ribosomal proteins can increase their dependence on chaperoning and disposal.
- **Reduced translation capacity:** fewer functional small subunits limit productive initiation even when translation-factor transcripts remain abundant.

The severity of each consequence depends on residual mature ribosomes, structural protein supply and the assembly dependencies of the affected client. A nonstructural maturation defect can converge on the same downstream state without sharing the initiating mechanism.

## Distinguish the structural lesion

| Lesion | Limiting molecular event | Prediction implications |
|---|---|---|
| **Direct structural RPS depletion** | Insufficient incorporation of a required small-subunit protein. | Use assembly position, residual supply and compatible paralogs to judge severity. Selective changes in other RPS transcripts need not follow the direction of the missing protein. |
| **`RPS27A` fusion-precursor depletion** | Reduced supply of ubiquitin–eS31 precursor and therefore of the structural eS31 moiety. | Favor structural 40S insufficiency when eS31 is limiting. Loss of one ubiquitin source does not establish generalized ubiquitin depletion or induction of `UBB` and `UBC`. |
| **`FAU` fusion-precursor depletion** | Reduced supply of the FUBI–eS30 precursor. | Evaluate structural eS30 availability. FUBI is ubiquitin-like, not a source of canonical ubiquitin. |
| **`TSR2` depletion** | Defective escort and productive delivery of `RPS26` (eS26) during small-subunit assembly. | Compare with structural RPS perturbations, especially `RPS26` where available. Loss of client availability can occur without reduced `RPS26` RNA. |

`TSR2` is particularly important for response-scale calibration. Although it is not a mature ribosomal protein, failure of an obligatory client-delivery step can be as consequential as direct structural depletion. Do not assign it the response prior of a peripheral processing accessory.

For `RPS4X`, assess expressed Y-linked substitutes, particularly `RPS4Y1`, rather than assuming equivalent functional dosage across sex-chromosome configurations. For `RPS28`, a comparatively narrow response in a matched reference can reflect weaker effective limitation without changing the structural classification.

Dedicated nonstructural processing and maturation factors belong to `m15_pre40s`; structural large-subunit proteins to `m18_rpl`; mitochondrial ribosomal proteins to `m01_mt_expression`; and general ubiquitin regulation to `m12_ubiquitin`.

## Resolve the stoichiometric response

### Selective cross-subunit contraction

Apply `[MOD-RIBO]` separately to small-subunit proteins, large-subunit proteins, nucleolar assembly factors and translation capacity.

The most distinctive negative neighborhood in the K562 structural-40S training records is **`RPLP2`, `RPL19`, `RPL32` DOWN**, sometimes extended to `RPL18` and `RPL30`. Recurrence across perturbations including `RPS3`, `RPS7`, `RPS19`, `RPS24`, `RPS4X` and `RPS5` supports selective cross-subunit remodeling.

This pattern is consistent with reduced investment in large subunits that cannot be productively paired. It is neither evidence of a primary 60S lesion nor sufficient reason to repress the entire RPL family.

Translation-associated contraction can extend beyond the elongation factors in `[MOD-RIBO]` to `EIF4B`, `PABPC1` and `TPT1`. Conversely, `EIF5`, `EIF1B` or isolated structural and assembly-associated transcripts can rise despite reduced protein synthesis. Distinguish attempted maintenance and relative RNA enrichment from restoration of functional 40S output.

### Orphan-protein handling and assembly support

Failure to assemble a structural client can redirect other ribosomal proteins toward quality control. Where the archive supports increased cytosolic folding or disposal demand, extend `[MOD-CYTO-FOLD]` and `[MOD-STRESS-AUTO]` through relevant responders such as `STUB1`, `NBR1`, `ATG3` and `ZFAND2B`.

Selected assembly factors such as `KRR1`, `FCF1` or `TSR2` can also rise during attempted recovery. Their induction is a downstream response, not evidence that a processing enzyme was the primary lesion.

Two competing effects determine the folding response: **unassembled proteins increase disposal demand, while reduced nascent-protein production decreases bulk folding demand**. Cytosolic quality-control induction can therefore coexist with ER-maintenance contraction under `[MOD-ER-UPR]`. Structural 40S insufficiency alone does not establish the uncharged-tRNA or eIF2-linked signal required for `[MOD-ISR]`.

## Training evidence: two structural-40S response patterns

### K562 — recurrent induction alongside selective RPL repression

Structural perturbations including `RPS3`, `RPS5`, `RPS6`, `RPS7`, `RPS11`, `RPS15A`, `RPS18`, `RPS19`, `RPS24`, `RPS28` and `RPS4X` provide a useful reference for substantial 40S insufficiency without functional canonical p53 surveillance.

| Direction | Recurrent neighborhood | Interpretation |
|---|---|---|
| **UP** | `TMEM80`, `PPP2R3B` | Distinctive empirical anchors of the K562 structural-40S response. |
| **UP, target-dependent** | `SUGP1`, `PACC1`, `ZXDC`, `MRNIP`, `MIOS`, `WASHC5`, `DVL2`, `KAT2A` | Additional recurrent partners; recover according to matched perturbations. |
| **DOWN** | `RPLP2`, `RPL19`, `RPL32`; sometimes `RPL18`, `RPL30` | Selective opposing-subunit contraction. |

The coexistence of **`TMEM80`/`PPP2R3B` induction and selective RPL repression** is more informative than either pattern alone. These induced genes are empirical responders, not established direct sensors of missing RPS proteins. Their recurrence also helps identify convergent nonstructural SSU defects in `m15_pre40s`.

K562 records can show extensive positive responses alongside a comparatively compact negative core. Neither p53 deficiency nor selective retention of cycling transcripts implies a mild structural lesion.

### HepG2 — broad structural and client-delivery convergence

`RPS13`, `RPS27A` and `TSR2` perturbations provide evidence that direct structural insufficiency and failed client delivery can converge on extensive surveillance, proliferative contraction and metabolic remodeling.

- **Surveillance:** assess `[MOD-P53]` through the 5S RNP–MDM2 connection described in `m16_pre60s`. `TP53I3` and `PPM1D` can extend the checkpoint response. A prominent `CDKN1A` signal is not obligatory, and participation of the 5S RNP does not require induction of `RPL5` or `RPL11`.
- **Proliferative contraction:** when supported, recover `[MOD-E2F-REP]` and `[MOD-G2M]` extensively. `POLE`, `PBK`, `CIT` and `KIFC1` are useful extensions alongside the Core replication and spindle anchors.
- **Target-specific induction:** `SRF`, `NEK9`, `POLR2M`, `PHF13`, `DNAJC14`, `ETV6`, `FCF1` and `FTSJ1` occur as positive modifiers across these references. Their membership varies by target; they do not define a universal structural-40S regulon.

These records support **hundreds to thousands of directional changes** when structural supply is strongly limiting and the assay resolves the downstream cascade. Use the structural convergence to estimate leverage, then recover the target-specific response rather than limiting coverage to the shared intersection.

## Verified polarity divergences

Shared-target comparisons between K562 and HepG2 establish that the same structural deficit can produce opposing replication, mitotic and metabolic RNA changes. The following are observed reversal neighborhoods across structural RPS perturbations, not a claim that every member reverses for every target.

| Readout | K562 direction in divergent records | HepG2 direction in divergent records | Arbitration |
|---|---|---|---|
| `RAD51AP1`, `CHEK1`, `ORC6` | UP | DOWN | Persistent S-phase representation or replication-associated transcription versus checkpoint-linked withdrawal. |
| `NUF2`, `CENPK`, `DSN1`, `NCAPD3`, `MIS18A` | UP | DOWN | Retained late-cycle or chromosome-associated transcription versus reduced mitotic entry. |
| `FDXR` | DOWN | UP | Mitochondrial investment versus competent p53-linked induction. |
| `GOT1`, `ACADVL` | DOWN | UP | Context-dependent recruitment or contraction of distinct metabolic functions. |

### Mixed cell-cycle polarity is biologically plausible

In K562, positive replication or kinetochore neighborhoods can coexist with decreases in `NDC80`, `KIFC1`, `DLGAP5`, `INCENP` or `SPAG5` in particular structural RPS responses. Preserve these target-specific splits rather than assigning a single sign to all chromosome-segregation genes.

In a checkpoint-competent population, establish whether nucleolar surveillance actually propagates into RB/E2F restraint and late-cycle withdrawal. In a checkpoint-impaired population, determine whether S-phase or G2/M occupancy is retained, enriched or depleted. **Preserved cycling RNA does not demonstrate preserved ribosome function.**

### Metabolic divergence extends beyond p53

`FDXR` has a specific checkpoint-linked route to induction. `GOT1`, a cytosolic aspartate aminotransferase, and `ACADVL`, a mitochondrial fatty-acid oxidation enzyme, require separate metabolic explanations. Their observed co-directionality with `FDXR` in some records does not make them interchangeable p53 markers.

Structural RPS insufficiency can also separate serine synthesis from mitochondrial one-carbon investment. `PHGDH`, `SHMT2` and `MTHFD2` can decline with reduced biosynthetic demand while `PSPH` rises; `PSAT1` need not follow either pattern. Resolve these branches through `[MOD-ANAB]` and `[MOD-ISR]` rather than forcing a uniform serine-pathway sign.

For cross-line transfer, retain the evidence for **structural client limitation and selective subunit imbalance** first. Reconstruct surveillance, phase occupancy and metabolic demand independently, giving particular weight to matched `RPS15A` and `RPS27A` records where their cell-cycle or metabolic modifiers depart from the broader structural consensus.
