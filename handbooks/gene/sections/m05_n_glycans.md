# Dolichol Supply, N-Glycan Assembly and Oligosaccharyltransferase

## The defining lesion: insufficient glycosylation of incoming clients

**Loss of carrier supply, glycan assembly or transfer capacity → fewer usable glycan donors or missed acceptor sites → underglycosylated ER clients → impaired maturation → selective recruitment of luminal folding and glycoprotein-surveillance machinery.**

The decisive distinction is that **client entry into the ER can remain intact while glycosylation fails**. Incoming proteins continue to consume luminal folding resources. When unresolved clients accumulate, favor selective induction within `[MOD-ER-UPR]` rather than the ER-maintenance contraction possible after impaired client delivery (`m04_er_entry`).

Identify the first limiting step:

| Limitation | Immediate consequence | Principal determinant of severity |
|---|---|---|
| Dolichol phosphate availability | Restricted initiation and lipid-linked monosaccharide supply | Existing carrier reserves, recycling and competing uses |
| Nucleotide-sugar availability | Insufficient substrate for particular glycan additions | Residual synthesis, salvage and other demands on the sugar pool |
| Lipid-linked oligosaccharide assembly | Too few committed chains or accumulation of incomplete donors | Residual transferability and sequestration of carrier in intermediates |
| Oligosaccharyltransferase activity | Missed acceptor sites despite available donors | Affected OST complex, sequon accessibility and alternative transfer opportunities |

Glycan occupancy, client protein stability and client RNA abundance are distinct readouts. Defective glycosylation does not itself predict repression of secretory-client transcripts.

## Dolichol supply and carrier recycling

The `DHDDS`–`NUS1` cis-prenyltransferase complex elongates farnesyl diphosphate with isopentenyl diphosphate units to produce long-chain polyprenyl diphosphates. Subsequent processing yields polyprenol. `DHRSX` participates in the alcohol–aldehyde conversions and `SRD5A3` in the saturating reduction that produces dolichal en route to dolichol. `DOLK` phosphorylates dolichol to establish the usable dolichol phosphate (Dol-P) pool.

Dol-P supports three coupled reactions:

- **Chain initiation:** acceptance of GlcNAc-1-phosphate to form the first dolichol-pyrophosphate-linked intermediate.
- **Luminal mannosylation:** formation of Dol-P-mannose from GDP-mannose.
- **Luminal glucosylation:** formation of Dol-P-glucose from UDP-glucose.

Transfer of the assembled glycan releases dolichol pyrophosphate. `DOLPP1`-mediated dephosphorylation helps recycle the carrier. Pre-existing Dol-P and efficient recycling can therefore buffer partial suppression of de novo synthesis until ongoing demand depletes the available pool.

**Carrier depletion can restrict all three reactions simultaneously**, as well as dolichol-dependent processes outside N-glycosylation. Its response can extend beyond that of a single glycosyltransferase defect. Conversely, the use of mevalonate-derived substrates does not establish sterol depletion or justify coordinated lipid-synthesis induction under `[MOD-ANAB]`.

### HEK293T `DHDDS`: extended, mixed remodeling

The HEK293T `DHDDS` perturbation produced approximately **390 differentially expressed genes**—an extended response in the Core calibration and a substantial departure from the focal responses typical of many individual glycosylation lesions.

**`DERL3` UP is the most informative quality-control observation.** Accompanying `CCPG1` induction is consistent with recruitment of ER-selective recycling machinery, while `SESN2` supports a wider stress response. Together they favor selective adaptation to ER burden without establishing comprehensive ER-associated degradation (ERAD), chaperone or translocon expansion.

| Direction | HEK293T `DHDDS` responders | Interpretation |
|---|---|---|
| **UP** | `DERL3`, `CCPG1`, `SESN2` | Quality-control recruitment and stress adaptation |
| **UP** | `SLC66A1`, `PLPP5`, `RGS16`, `WARS1`, `APOC1` | Additional metabolic, signaling and homeostatic responses |
| **UP** | `CALCB`, `NXPH4`, `EOLA2`, `MSTO1` | Context-specific extensions |
| **DOWN** | `ZNF81`, `VWDE`, `HYCC2`, `SYDE2`, `KALRN`, `PRKAA2`, `PNPLA3` | Heterogeneous decreases without a single obligatory repressed pathway |
| **DOWN** | `SAMD11`, `DZIP1`, `ANKRD52`, `KCTD1`, `USF3` | Lower-priority context-specific decreases |

The weak transcriptional resemblance to direct OST disruption through `DAD1` argues against treating carrier limitation as a more severe version of transfer failure. For `NUS1`, `DOLK`, `SRD5A3` or individual `ALG` perturbations, reassess carrier depletion and client burden before transferring either the scale or the less mechanistically specific responders.

## Nucleotide sugars versus lipid-linked monosaccharide donors

| Cytosolic pool | Principal supply route | Requirement in N-glycan assembly |
|---|---|---|
| GDP-mannose | `MPI` interconverts fructose-6-phosphate and mannose-6-phosphate; `PMM2` supplies mannose-1-phosphate; `GMPPB` synthesizes GDP-mannose under `GMPPA`-mediated regulation | Direct cytosolic mannose additions and Dol-P-mannose synthesis |
| UDP-GlcNAc | Hexosamine synthesis through `GFPT1`/`GFPT2`, `GNPNAT1`, `PGM3` and `UAP1`, supplemented by salvage | Both reducing-end GlcNAc residues |
| UDP-glucose | `UGP2` utilization of glucose-1-phosphate | Dol-P-glucose synthesis for terminal glucosylation |

GDP-mannose shortage can impair mannosylation on **both faces of the ER membrane**. Distinguish loss of catalytic supply through `GMPPB` from loss of its feedback regulator `GMPPA`; the latter can increase GDP-mannose availability rather than deplete it.

Adequate cytosolic sugar pools do not guarantee luminal donor availability. The `DPM1`–`DPM2`–`DPM3` complex synthesizes Dol-P-mannose, `ALG5` synthesizes Dol-P-glucose, and `MPDU1` supports productive utilization of these lipid-linked monosaccharides. Defects here can selectively restrict luminal completion despite continued cytosolic assembly.

For a predominantly GDP-mannose-limited phenotype, the most useful prediction is often a small, almost exclusively UP folding response. Central hexosamine-pathway lesions require separate consideration of other UDP-GlcNAc-dependent functions; their broader consequences need not arise from ER glycosylation.

## Lipid-linked oligosaccharide construction

The canonical mammalian donor is **Glc₃Man₉GlcNAc₂–PP–dolichol**. The blocked reaction determines whether the cell lacks committed chains, accumulates intermediates or retains substantial transfer of truncated glycans.

| Stage | Ordered machinery | Consequence of interruption |
|---|---|---|
| Cytosolic initiation | `DPAGT1` transfers GlcNAc-1-phosphate to Dol-P; `ALG13`–`ALG14` adds the second GlcNAc | `DPAGT1` loss reduces chain initiation; subsequent blockade leaves an initiated but incomplete intermediate |
| Cytosolic mannosylation | `ALG1` adds one mannose, `ALG2` two and `ALG11` two | Restricted production of Man₅GlcNAc₂–PP–dolichol |
| Transbilayer delivery | `RFT1` is implicated in making the intermediate available on the luminal face | Functional luminal substrate shortage despite cytosolic precursor production |
| Luminal mannosylation | `ALG3` → `ALG9` → `ALG12` → `ALG9`, using Dol-P-mannose | Incomplete mannose branches and reduced supply of Man₉GlcNAc₂ |
| Luminal glucosylation | `ALG6` → `ALG8` → `ALG10`-family activity, using Dol-P-glucose | Reduced supply of the fully glucosylated donor favored by OST |

A downstream block can trap part of the carrier pool in accumulated intermediates, secondarily limiting new assembly cycles. Conversely, some incomplete donors remain transferable. Distinguish **reduced occupancy** (sites receive no glycan) from **altered composition** (occupied sites receive truncated glycans); both can occur together.

Early assembly failure particularly favors recruitment of processing machinery alongside soluble folding factors. For isolated late mannosylation or glucosylation defects, give that processing response less weight when residual transfer preserves occupancy. The position of an enzyme in the `ALG` sequence alone does not rank transcriptional severity.

## Oligosaccharyltransferase and acceptor-site access

Oligosaccharyltransferase (OST) transfers the assembled glycan en bloc to an accessible asparagine, usually in an **Asn-X-Ser/Thr** sequon where X is not proline. Membrane proximity, local folding, translation kinetics and donor composition determine whether a particular site can be modified.

| OST dependency | Transfer opportunity lost | Expected buffering |
|---|---|---|
| `STT3A` complex, including `OSTC` and `KRTCAP2` | Predominantly cotranslational modification of emerging luminal segments | `STT3B` can rescue some skipped sites while they remain accessible |
| `STT3B` complex | Modification of skipped sites, including extreme C-terminal sequons with little cotranslational opportunity | Limited for sites intrinsically poorly served by `STT3A` |
| `MAGT1` or `TUSC3` | Oxidoreductase-assisted access to selected cysteine-proximal sites in the `STT3B` complex | Depends on paralog availability and expressed client requirements |
| Shared `RPN1`, `RPN2`, `DDOST`, `DAD1`, `OST4`, `TMEM258` | Structural support for both catalytic complexes | Potentially less buffering when both transfer routes are compromised |

A shared structural defect can expose many clients to underglycosylation, whereas loss of a substrate-selective accessory function can compromise a critical client with little detectable transcriptional remodeling. Neither mechanism implies reciprocal induction of the alternate catalytic subunit or wholesale replacement of OST components. In particular, `DAD1` depletion does not establish apoptotic transcription.

## Directional discrimination among glycosylation lesions

When unresolved luminal clients accumulate, start with the **folding, disulfide-isomerase and selective quality-control branches of `[MOD-ER-UPR]`**. `PPIB` is an additional folding candidate across these lesions. The distinctions below refine that shared response rather than define mandatory gene sets.

| Primary limitation | Working polarity and scale | Most informative UP refinements |
|---|---|---|
| GDP-mannose or comparable precursor shortage | Minimal to focal; almost entirely UP | `DNAJB11`; selective `MLEC` induction when immature glycoprotein recognition is recruited. Give `CANX` and `P4HB` less weight than in direct OST failure. |
| Early lipid-linked assembly | Focal; strongly UP-biased | `P4HB`, `SSR1`, `SSR3` and, when total transcript induction is supported, `XBP1`. Conditional processing extension: `OSTC`, `RPN1`, `SPCS3`, `TRAM1`, `SEC63`, `HM13`. |
| Late precursor completion | Variable, often focal and UP-biased | Prioritize luminal folding adaptation; scale processing recruitment to the loss of transferable donor and evidence of carrier sequestration. |
| Direct OST transfer or shared structural failure | Often focal and predominantly UP | Give `CANX`, `P4HB`, `DNAJB11` higher priority. Conditional extensions: `CRELD2`, `TRAM1`, total `XBP1`. |
| Substrate-selective OST accessory loss | Potentially silent or focal | Select folding responders only when the affected client pool creates sufficient luminal burden. |

The combination of **`SSR1`/`SSR3` with `OSTC`/`RPN1` and soluble folding factors** is particularly informative for early assembly failure. It suggests compensation around the glycosylation machinery, not a primary translocation defect. When this response extends further, assess `CREB3L2`, `NUCB2`, `MYDGF`, `TTC17` and `SLC3A2` against compatible archive evidence. Direct OST failure generally gives greater weight to the folding response than to induction of processing-complex subunits.

For an ordinary focal lesion, roughly **10–50 responsive transcripts** is a useful initial expectation, with an empty DOWN arm plausible. Reassess breadth under Core §1 when carrier reserves are exhausted, multiple donor-dependent reactions fail or sustained client accumulation recruits additional programs. The HEK293T `DHDDS` response illustrates why the focal prior must remain conditional.

Finally, distinguish selective surveillance from wider stress propagation. `HERPUD1` or `DERL3` induction alone does not establish comprehensive ERAD recruitment (`m06_er_quality`). Increased total `XBP1` RNA and `XBP1` splicing are separate observations. Recruit `[MOD-ISR]` only with evidence of sustained eIF2-linked adaptation, not from incomplete glycans alone.
