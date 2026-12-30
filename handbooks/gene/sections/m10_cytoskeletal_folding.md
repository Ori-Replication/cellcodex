# CCT/TRiC, Prefoldin and Tubulin Heterodimer Biogenesis

The defining lesion is **reduced production of correctly folded, assembly-competent cytosolic proteins**. Locate the bottleneck before predicting cytoskeletal or proliferative responses: prefoldin delivers nonnative clients, CCT/TRiC folds multiple client classes, and tubulin-specific cofactors establish and maintain the usable α/β-tubulin heterodimer pool.

A client transcript can increase while the yield of its functional protein falls. Likewise, impaired cytoskeletal function can prolong occupancy of a cycling state rather than extinguish its transcriptional program. Both distinctions are essential for interpreting CCT2 depletion.

## Locate the limiting step

| Interrupted function | Mechanistic consequence | Distinguishing RNA response |
|---|---|---|
| Obligatory CCT/TRiC ring function | Reduced folding capacity across cytoskeletal and noncytoskeletal clients | Selective cytoskeletal compensation alongside distributed losses in RNA production, biosynthesis and growth; potentially systemic |
| Canonical prefoldin delivery | Inefficient capture and transfer of nascent clients to otherwise functional chambers | Cortical and filament remodeling, often with reduced ribosome investment in shared-subunit lesions |
| Prefoldin-like complex assembly | Impaired biogenesis of large multiprotein clients, including transcription machinery | RNA-production and mitochondrial translation losses with potentially prominent checkpoint transcription |
| Post-chaperonin tubulin maturation | Insufficient polymerization-competent heterodimer despite residual tubulin production | Isoform-selective tubulin changes; extensive replication and division withdrawal possible |
| ARL2-dependent heterodimer regulation | Altered tubulin partitioning and cofactor activity, with a separate mitochondrial contribution | Potentially focal tubulin, chaperone and mitochondrial adjustments |

The breadth of a CCT lesion depends particularly on residual productive chamber capacity and demand for newly folded clients. A delivery defect can leave alternative routes into CCT available. Conversely, a tubulin-selective defect can propagate extensively through the cell cycle without compromising other CCT clients.

## CCT/TRiC insufficiency: simultaneous client failure

Each of the two opposing CCT rings contains eight distinct subunit positions: `TCP1`, `CCT2`, `CCT3`, `CCT4`, `CCT5`, `CCT6A` or `CCT6B`, `CCT7` and `CCT8`. Subunit-specific contacts and ATP-driven chamber closure, remodeling and release support productive folding of actin, tubulin, numerous WD-repeat proteins and other regulatory-complex clients.

Loss of an obligatory ring component can therefore restrict several growth-supporting systems simultaneously. **Cytoskeletal remodeling may dominate the strongest increases while declining biosynthetic investment accounts for most of the response.**

### Selective cytoskeletal compensation

Altered actin folding changes the balance among nascent, soluble and filamentous actin. The resulting changes in actin-sensitive transcription and cortical organization depend on the existing cellular architecture.

| Training reference | Prioritize UP | Distinguishing exceptions |
|---|---|---|
| K562 | `ACTB`, `ACTG1`, `TPM4`, `MYH9`, `LIMA1`, `ZYX`, `PDLIM7`, `CAPZB`; extend to `WDR1`, `VASP`, `RHOC`, `MAPRE1` | `MARCKSL1` and `MACF1` can fall despite increased contractile investment. `TUBA1C` can fall without compensatory `TUBA1A` induction. |
| HepG2 | `ZYX`, `VASP`, `PDLIM7`, `TUBA1A`, `TUBB2A`; extend to `DSTN`, `TPM1`, `FLNB`, `SPTBN1`, `RHOC`, `CDC42`, `ACTN1`, `ABRACL`, `ILK` | Selective tubulin induction can coexist with extensive proliferative withdrawal. `TUBA1B` need not decline. |

Actin-sensitive transcription and tubulin autoregulation are different mechanisms. Do not infer the sign of either family from the other.

### Folding adaptation is not a uniform heat-shock response

A characteristic selective positive arm includes `DNAJB6`, `PPP1R15A` and `JUN`, with `BTG1` particularly plausible in K562. Supporting candidates include `HSBP1`, `IER2` and `IER3`. Conversely, `FKBP4`, `BAG1` and `BAG2` can decrease as constitutive client maturation contracts.

Expand `[MOD-CYTO-FOLD]` only to the extent supported by cytosolic folding burden and coordinated chaperone recruitment. General chaperones cannot necessarily replace CCT-specific folding reactions, and the remaining CCT subunits need not increase. `PPP1R15A` alone does not establish a sustained `[MOD-ISR]`.

In HepG2, selective `SQSTM1` and `UBC` induction can accompany **decreased** ER-maintenance investment. Resolve `[MOD-STRESS-AUTO]` and `[MOD-ER-UPR]` separately rather than treating cytosolic folding failure as generalized organelle stress.

## CCT2: a verified cross-line polarity reversal

CCT2 knockdown produced approximately **973 detected changes in K562 and 1,288 in HepG2**, with **46 shared responders reversing direction**. The most informative reversal is **`KIFC1`, `ASF1B` and `CEP55` UP in K562 but DOWN in HepG2**.

| CCT2-dependent responders | K562 | HepG2 |
|---|---|---|
| `KIFC1`, `ASF1B`, `CEP55` | **UP** | **DOWN** |
| `KIF4A`, `CENPS`, `PSMC3IP`, `PRC1` | UP | DOWN |
| `MAPK3`, `FAM8A1`, `GGH` | UP | DOWN |
| `SOX4`, `ZNF195`, `UBL4A`, `ZNF581`, `EMP3` | DOWN | UP |
| `C1GALT1`, `GAK`, `STX7`, `TRAF4`, `YBX3` | DOWN | UP |

The first two groups distinguish retention of selected cycling-state transcripts from coordinated proliferative withdrawal. The remaining reversals extend beyond a simple phase shift; preserve them as context-specific CCT2 evidence rather than assigning them to every chaperonin lesion.

**CCT2 depletion is not direct spindle-component depletion.** Increased `KIFC1` RNA does not demonstrate increased functional motor capacity, and decreased `CEP55` does not identify cytokinesis as the primary failure. Direct spindle, centrosomal and mitotic execution defects belong to `m36_mitosis`.

### K562: distributed repression with retained cycling-state expression

In rapidly cycling, p53-deficient K562, prioritize `RRM2`, `CDCA7`, `PTMA`, `UBE2T`, `CCNA2`, `SLC7A1`, `GAPDH`, `EXOSC8` and `MYBBP1A` **DOWN** alongside the actin-remodeling response.

Resolve `[MOD-E2F-REP]` and `[MOD-G2M]` selectively: **`BIRC5` and `TK1` can rise even while `RRM2` and `CCNA2` fall.** Reduced replication capacity can coexist with continued entry into, or accumulation in, selected cycling states.

For systemic CCT failure, extend the negative response beyond conventional proliferation markers:

| Branch | Additional DOWN candidates |
|---|---|
| Chromatin and nuclear organization | `MCMBP`, `RBBP4`, `CHRAC1`, `ACTL6A`, `HDGF`, `NUP133` |
| Ribosome maturation and RNA processing | `NOB1`, `PDCD11`, `HNRNPDL`, `HNRNPF`, `DDX39A`, `ZFC3H1`, `PABPN1`, `GEMIN5` |
| Translation and RNA modification | `THUMPD1`, `TRMT11`, `EIF2B5`, `EIF4G1`, `PABPC1`, `EEF1E1`, `RPL12`, `RPL41`, `RPS26` |
| Polyamine and metabolic investment | `ODC1`, `AMD1`, `SLC38A1`, `NAMPT`, `PCYT2` |
| Mitochondrial maintenance | `PTCD3`, `MRPL41`, `NDUFC1`, `TOMM7`, `GRSF1`, `MICOS10`, `MTCH2`, `ATP5MC3`, `PPIF`, `LETM1` |

`OAZ2` can rise opposite `ODC1`. The distributed negative response does not require wholesale `[MOD-RIBO]` repression or loss of `MYC`, `NPM1` and `NCL`.

### HepG2: checkpoint engagement and biosynthetic withdrawal

Severe CCT insufficiency in HepG2 favors a strongly DOWN-dominant systemic response. The most informative `[MOD-P53]` increases include `MDM2`, `ZMAT3`, `RPS27L`, `FDXR` and `GADD45A`, with additional support from `TP53I3` and `SAT1`.

When checkpoint engagement propagates into withdrawal, recover `[MOD-E2F-REP]` and `[MOD-G2M]` extensively, including replication-coupled chromatin maintenance. Additional negative candidates include `POC1A`, `ANAPC5`, `CETN2`, `MND1` and `SUZ12`.

The HepG2 response also extends into several distinct biosynthetic branches:

- **Anabolic contraction:** Favor `[MOD-ANAB]` DOWN across nucleotide, serine, fatty-acid and sterol investment, particularly `PAICS`, `PHGDH`, `PSAT1`, `FASN`, `SCD`, `FADS1` and `HMGCS1`. Additional candidates include `AGPAT2`, `HACD2`, `SOAT1`, `GALE` and `TPI1`. `MTHFD2` and `ACLY` are less dependable negatives.
- **Secretory maintenance:** Reduced client production can favor the DOWN state of `[MOD-ER-UPR]`, extending to `SLC35B1`, `MAN1A1`, `SURF4`, `PREB`, `MLEC`, `SPCS2`, `CREB3L2` and `MGAT5`.
- **RNA and mitochondrial capacity:** Look for coordinated decreases in `BRIX1`, `PPAN`, `HNRNPF`, `U2SURP`, `SRSF4`, `SNRPB`, `RAVER1`, `LUC7L2`, `NUDT21` and selected mitochondrial genes such as `MRPL23`, `MRPL22`, `MRPS12`, `MRPS25`, `OXA1L`, `NDUFC1`, `COQ9` and `CS`.

Transfer the checkpoint, phase and differentiated metabolic branches independently. The CCT2 comparison establishes that similarly broad folding defects need not produce the same proliferative polarity.

## Prefoldin: client delivery versus complex assembly

### Canonical prefoldin

The canonical heterohexamer comprises `PFDN1`, `PFDN2`, `VBP1` (PFDN3), `PFDN4`, `PFDN5` and `PFDN6`. Its substrate-binding extensions stabilize nonnative clients, particularly actin and tubulin, for transfer to CCT. `PFDN2` and `PFDN6` also participate in prefoldin-like assembly machinery, making a combined delivery and complex-biogenesis phenotype plausible.

For consequential shared-subunit depletion, look for **cortical remodeling UP alongside ribosome production DOWN**:

- **Cortical organization UP:** `TPM4`, `LIMA1`, `FLNA`, `CFL1`, `MARCKSL1`, `MACF1`, `TUBA1A`. Increased `MARCKSL1` and `MACF1` contrast with their possible decline during severe CCT insufficiency. Structural `ACTB` and `ACTG1` induction is less dependable.
- **Growth and client support DOWN:** `ODC1`, `SLC7A1`, `GAPDH`, `FKBP4`, `BAG1`, `EXOSC8`.
- **Ribosome production DOWN:** Within `[MOD-RIBO]`, prioritize `RPS26`, `RPS12`, `RPSA`, `RPLP0`, `RPL31`, `RPS17`, `NPM1`, `DDX21` and `NOP16`. Extend to `UTP18`, `MCRS1`, `RRP8` and `NOC3L` when maturation investment also declines.
- **Mitochondrial capacity DOWN:** `C1QBP`, `MRPL30`, `MRPL54`, `MRPS15`, `TOMM20`, `ATP5MC3`, `PDHA1` when jointly supported.

`POLR2A` can increase while `POLR1A` and `POLR3K` decrease. Other selective increases include `DYNC1LI2` and `ATF5`, with `EIF2AK1` plausible under substantial erythroid demand.

A delivery defect can delay division without extinguishing cycling-state transcription. `MKI67`, `NEK2`, `CENPC`, `BRCA1` and `BRCA2` can rise. In K562, neither focal-adhesion reinforcement nor the full CCT-associated `DNAJB6`–`PPP1R15A`–`JUN` response is a reliable default for this branch.

### Prefoldin-like machinery and nuclear complex biogenesis

The unconventional prefoldin-like module includes `URI1`, `UXT`, `PDRG1` and shared components `PFDN2` and `PFDN6`. In association with R2TP and other PAQosome components, it supports assembly and stabilization of large protein complexes, including nuclear RNA polymerase machinery.

The distinguishing pattern is **prominent RNA-assembly and mitochondrial translation losses with comparatively little cortical compensation**. For a noncanonical cofactor with nuclear assembly and centrosome-associated functions, prioritize:

| Direction | Response |
|---|---|
| UP | Supported checkpoint outputs from `[MOD-P53]`, especially `CDKN1A`, `DDB2`, `MDM2`, `ZMAT3` and `BTG2`, with `PIDD1` and `YPEL3` |
| DOWN | `NPM1`, `NOP16`, `EIF4A1`, `RPLP0`, `EXOSC8`, `EXOSC5`, `WDR18`, `EIF3K`, `ODC1`; extend to `POLR1G`, `NHP2`, `CCDC86`, `LSM7`, `WDR77` |
| DOWN | `MRPS21`, `MRPS7`, `MRPL54`, `ATP5MC1`; extend to `MRPS2`, `MRPS24`, `MRPL24`, `MRPL41`, `TUFM`, `PDF`, `HSPE1` with coordinated mitochondrial contraction |

In HEK293T, **`CDKN1A` induction can be uncoupled from population-wide mitotic withdrawal**. Despite compromised canonical p53 and RB control, a subset of checkpoint-associated transcripts can increase while `BUB1`, `TROAP` and `ANLN` also rise. Preserve this mixed state where supported rather than imposing `[MOD-G2M]` repression or inferring intact canonical surveillance from `CDKN1A` alone.

For direct polymerase assembly and initiation defects, see `m23_pol_ii`. Here the proximal failure is maturation of multiprotein clients.

## Post-chaperonin tubulin maturation

### Heterodimer availability and tubulin RNA autoregulation

CCT-mediated folding is necessary but insufficient to establish a usable α/β-tubulin pool. `TBCB` and `TBCE` predominantly handle α-tubulin intermediates; `TBCA` and `TBCD` predominantly handle β-tubulin intermediates. TBCD and TBCE cooperate with the regulatory GTPase ARL2 in a dynamic assembly that engages TBCC during nucleotide-dependent heterodimer maturation and remodeling.

These cofactors also regulate the recycling and partitioning of existing heterodimers. Distinguish **free subunits, soluble heterodimers and polymerized tubulin**: a shortage of functional heterodimer need not imply low total tubulin or an excess of the soluble species that triggers RNA decay.

Increased accessible soluble tubulin, as after microtubule depolymerization, can promote TTC5-dependent recognition of nascent tubulin on translating ribosomes and destabilization of tubulin mRNAs. A folding or assembly defect need not recreate that state. Proliferation-linked transcription can also change independently of autoregulation.

Predict tubulin isoforms individually. Neither universal replacement-driven induction nor universal autoregulatory repression follows from loss of functional microtubules.

### Defective α-tubulin handling

In checkpoint-competent, proliferating HepG2, impaired post-chaperonin α-tubulin handling can produce an extended, strongly DOWN-dominant response. The dominant consequence is withdrawal from replication and division, with much less evidence for multisubstrate failure than after core CCT depletion.

- **Checkpoint UP:** `MDM2` and `ZMAT3` are the leading anchors.
- **Microtubule-associated DOWN:** `TUBA1B`, `MAP4` and `SVBP` distinguish this response from generic proliferative withdrawal.
- **Replication and division DOWN:** Prioritize the `RRM2`–`TYMS` and `CCNA2`–`CDK1`–`CCNB1` branches of `[MOD-E2F-REP]` and `[MOD-G2M]`, together with `TOP2A`, `CDC20`, `BIRC5`, `CENPF`, `NUSAP1` and `MYBL2`. Additional candidates include `CDK5RAP2`, `HAUS6`, `ANAPC7` and `USP1`.

An informative secondary exception is **selective splicing-factor induction**: `PRPF3`, `DDX46`, `BUD31`, `RBM39` and `PRPF39` can rise while `DDX39A`, `SNRPA`, `HNRNPH1` and `PABPC4` fall. Further negative extensions include `TLN1` and `DBNL` in cytoskeletal organization; `NOP14`, `UTP6`, `DHPS` and `BZW2` in protein-production capacity; and `DGAT1` and `PCYT2` in hepatic lipid handling.

Substantial mitotic repression here does not require `TK1`, `MKI67`, `TPX2`, `AURKB` or `UBE2C` to fall. Broad actin compensation and alternative chaperone recruitment are weaker expectations than for CCT chamber failure.

### ARL2: heterodimer regulation with a mitochondrial contribution

ARL2 couples nucleotide state to TBCD-associated cofactor activity and heterodimer partitioning. It also contributes to mitochondrial morphology and energy maintenance. The resulting response can be much narrower than loss of either an obligatory CCT component or a limiting α-tubulin maturation step.

For the focal, predominantly negative suspension-cell response, prioritize:

- **DOWN:** `TUBB`, `MTHFD2`, `SRM`, `PHB2`, `TIMM10`; possible selective extension to `MCM10` and `HELLS`.
- **UP:** `HSP90AA1`, `HSPH1`, `STMN1`.

`STMN1` is a particularly important exception to proliferation-based sign assignment. Stathmin regulates soluble tubulin availability and microtubule dynamics, so its transcript can increase while selected replication-associated genes decline. `TUBB` loss likewise does not establish parallel decreases in `TUBA1B`, `TUBA1C` or `TUBB4B`.

Keep the mitochondrial contribution distinct from generalized mitochondrial stress, and do not expand these selective changes into wholesale `[MOD-E2F-REP]` or `[MOD-G2M]` contraction without evidence of broader withdrawal.

## Distinguishing maturation failure from downstream cytoskeletal defects

The decisive routing question is **what becomes unavailable first**. Loss of productive folding chambers affects multiple client classes; failed prefoldin delivery biases which clients reach those chambers; tubulin-cofactor failure limits usable heterodimers even when other CCT clients mature normally.

If the primary defect instead prevents movement of defined cargo along existing filaments, use `m08_cargo_sorting`. If it blocks terminal proteasomal destruction of defective clients, use `m11_proteasome`. If it directly compromises spindle construction, attachment or mitotic progression, use `m36_mitosis`. A shared downstream division phenotype does not make these lesions mechanistically interchangeable.
