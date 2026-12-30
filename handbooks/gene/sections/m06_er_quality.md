# ER Folding, Calcium, Bilayer Stress and ER-Associated Disposal

Resolve three variables independently: **unresolved client burden, ER membrane composition and stress-sensor competence**. A lesion can increase the physical burden on the ER while weakening its transcriptional response, or substantially alter membrane composition without overloading soluble folding machinery.

Use `[MOD-ER-UPR]` for the shared folding, disposal and maintenance programs. This section determines which portions to recruit, when their direction reverses and when a different response dominates.

## 1. Locate the imbalance

For each affected client class, compare the rate at which unresolved substrates enter the folding cycle with the capacity to mature or dispose of them:

\[
\frac{dU}{dt}
=
J_{\mathrm{unresolved}}
-
J_{\mathrm{productive\ folding}}
-
J_{\mathrm{disposal}}
\]

The relevant pool \(U\) consists of intermediates that persist long enough to occupy limiting chaperones or engage surveillance. A relatively small population of difficult substrates can consume disproportionate folding capacity.

| Primary imbalance | Directional prediction |
|---|---|
| Continued client supply with reduced folding capacity | **UP** surviving luminal folding routes appropriate to the affected clients. |
| Defective clients retained before or during ER-associated degradation (ERAD) | **UP** selective recognition and disposal machinery; add folding compensation if clients continue to occupy chaperones. |
| Reduced client synthesis or delivery with relatively preserved folding capacity | **DOWN** selected ER-maintenance transcripts, or little change. |
| Impaired sensor activation despite persistent clients | Attenuated adaptive induction; **DOWN** only where a previously active source of transcriptional support is lost. |
| Altered bilayer composition with relatively intact luminal folding | Potentially extensive lipid compensation and selective stress induction without soluble chaperone expansion. |
| Failed delivery of substantially extracted or aberrant membrane proteins | Selective clearance adaptation, potentially accompanied by biosynthetic contraction rather than a conventional luminal UPR. |

**Reduced secretory output does not distinguish overload from reduced demand.** Failure to mature an unchanged incoming client population favors overload. Reduced production of those clients can instead lower maintenance demand. For primary defects in client entry, glycan construction or ER–Golgi transport, establish the upstream flux change in `m04_er_entry`, `m05_n_glycans` or `m07_er_golgi`, respectively.

Under Core §1, a buffered accessory oxidoreductase, narrowly used chaperone or partial calcium-pump defect can remain silent or focal. Loss of a broadly required folding activity under sustained secretory load can propagate much further. Shared lipid-elongation or multisubstrate disposal defects can support systemic responses when membrane production, proteostasis and growth become jointly constrained. **Client breadth and residual capacity matter more than the number of ER factors physically associated with the target.**

## 2. Determine which sensors can report the lesion

| Branch | Required signaling event | Informative RNA response |
|---|---|---|
| IRE1α–XBP1 (`ERN1`) | IRE1 RNase activity generates spliced `XBP1` RNA. | Folding and ERAD recruitment within `[MOD-ER-UPR]`; `DNAJB9` with `EDEM1` and `ERLEC1` supports a disposal-associated response. |
| ATF6 | Luminal-domain remodeling permits Golgi transit and proteolytic release of the active transcription factor. | Reinforcement of luminal maintenance, including the `HSPA5`–`HSP90B1`–`PDIA4` neighborhood and `MANF`. |
| PERK–eIF2α–ATF4 (`EIF2AK3`) | eIF2α phosphorylation limits general initiation while permitting preferential translation of adaptive regulators. | `[MOD-ISR]` when sustained and translationally feasible; this branch can operate without extensive folding induction. |

The branches overlap. `HERPUD1` **UP** is compatible with limited calcium or bilayer stress and does not uniquely identify IRE1–XBP1 activation or a complete ERAD response. Apply Core §5 to total `XBP1` and `ATF4` RNA; neither splicing nor preferential translation establishes gene-level induction. Likewise, increased `ATF6` or `CREB3` RNA is not evidence of productive proteolytic activation.

**Separate IRE1-dependent RNA decay from XBP1-mediated adaptation.** Consider `BLOC1S1` **DOWN** only with evidence for regulated IRE1-dependent decay of susceptible transcripts. A modest folding response or a lesion affecting ER calcium is insufficient.

When adaptive transcription is weak, distinguish:

- **Little burden generated:** residual pump activity or redundant folding routes preserve maturation.
- **Less maintenance required:** fewer clients enter or remain in the folding cycle.
- **Defective reporting:** unresolved clients persist, but a required sensor-processing step is impaired.

The last explanation is particularly important for oxidoreductases. A factor can support both client disulfide exchange and the conformational transitions required for stress signaling.

## 3. Luminal folding and disulfide homeostasis

### 3.1 Match compensation to the affected clients

| Limiting activity | Client consequence and compensatory route |
|---|---|
| `HSPA5` (BiP/GRP78) and ER J-domain cofactors | Impaired binding, retention or release of exposed polypeptide regions. Broad client involvement can recruit multiple surviving folding routes; a client-selective cofactor need not reproduce BiP depletion. |
| `HSP90B1` (GRP94) | Defective maturation of selected secreted and membrane proteins. Establish dependence on those clients before inferring widespread overload. |
| `CALR`–`CANX` lectin cycle and `PDIA3` (ERp57) | Impaired retention or disulfide rearrangement of glycoprotein intermediates. Favor reinforcement of surviving lectin-associated functions over indiscriminate PDI-family induction. |
| `P4HB`, `PDIA4` and related disulfide isomerases | Client-dependent loss of thiol exchange, bond correction or chaperoning. Assess whether other PDIs can accept the affected substrates. |
| `PPIB` and related prolyl isomerases | Slower maturation of substrates dependent on proline isomerization. The expressed substrate repertoire determines whether the effect extends beyond those clients. |

For a selective chaperone deficit with continued client influx, favor a **focal, predominantly UP** response within `[MOD-ER-UPR]`. Prioritize intact alternatives among `HSPA5`, `PDIA4`, `CALR`, `SDF2L1`, `MANF` and `DNAJC3`. `PPIB` and `PDIA3` are useful extensions when more substrate is expected to pass through the corresponding folding routes.

Recruit `HYOU1`, `DNAJB11`, `CRELD2` or a substantial disposal arm when the affected client spectrum or persistence of intermediates warrants it. ER-resident HSP90 demand does not establish a cytosolic folding burden for `[MOD-CYTO-FOLD]`.

### 3.2 Distinguish bond formation, correction and release

Productive oxidative folding requires both formation of native disulfides and correction of incorrect pairings. A more oxidizing lumen can hinder maturation when reduction or rearrangement is limiting.

- **Oxidative regeneration:** `ERO1A` helps reoxidize folding catalysts; `PRDX4` couples peroxide reduction to disulfide transfer. Alternative oxidative routes can buffer partial loss. Increased `PDIA3` or `PDIA4` does not by itself predict induction of either oxidative pathway.
- **Disulfide correction:** Increased demand for isomerization can recruit surviving PDIs without a shortage of oxidative equivalents. Resolve lectin-associated substrates separately from broader thiol-exchange demand.
- **Reductive release:** `DNAJC10` (ERdj5) can reduce disulfide-constrained intermediates, facilitating further folding attempts or disposal. Its loss can therefore create an ERAD preparation defect rather than a simple deficiency in bond formation.

Local disruption of disulfide exchange warrants `[MOD-REDOX]` only if it creates a supported demand for cellular antioxidant or reducing-equivalent adaptation.

### 3.3 PDIA5 and the ATF6-processing exception

`PDIA5` can support disulfide remodeling required for productive ATF6 activation. Partial depletion may leave bulk client folding largely buffered while diminishing the ability to reinforce luminal maintenance.

Favor a **silent or focal** response when this accessory function dominates. `MANF` **DOWN** is a selective candidate where loss of ATF6-dependent transcriptional support is credible. This decrease can coexist with a genuine folding defect; it need not indicate reduced client burden.

Do not substitute a conventional positive chaperone signature for the impaired branch. Recruit IRE1- or PERK-associated outputs only if the residual lesion can engage those pathways independently.

## 4. ER calcium replenishment

The widely expressed SERCA2b isoform encoded by `ATP2A2` replenishes luminal calcium against constitutive leakage and regulated release. Reduced store filling can impair calcium-dependent chaperone interactions and prolong client residence in the ER.

**Partial loss of replenishment capacity is not equivalent to sustained store depletion.** Residual transport, alternative pump activity and luminal buffering can preserve much of the folding environment. Acute, strong pharmacological SERCA inhibition is therefore a poor default model for partial CRISPRi depletion.

For a limited replenishment defect, particularly under appreciable hepatic or other secretory demand, favor a **focal, UP-dominated** response:

| Priority | Candidate increases | Interpretation |
|---|---|---|
| Higher | `HSPA5`, `HERPUD1`, `MANF`, `PDIA3`, `PDIA4` | Selective reinforcement of calcium-sensitive folding and surveillance. |
| Conditional | `NUCB2`, `SEC61G` | Additional calcium-associated or ER membrane adaptation. |

In this narrow pattern, `NUCB2` is a more specific candidate than broad recruitment of calcium-binding proteins such as `RCN1` and `CALU`. The paired PDI response favors client handling rather than increased oxidative regeneration.

Escalate toward extensive `[MOD-ER-UPR]` or `[MOD-ISR]` only when sustained depletion plausibly exceeds replenishment reserve. Distinguish altered cytosolic calcium signaling from impaired luminal folding: either can occur without establishing the other's transcriptional consequences.

## 5. ER-associated client recognition and disposal

### 5.1 Identify where clearance stops

ERAD selects persistently abnormal clients, prepares them for membrane passage, couples dislocation to ubiquitination and delivers extracted material onward. Luminal glycoprotein defects, abnormal transmembrane segments and exposed cytosolic domains can use different recognition factors and ligases.

| Interrupted step | Representative machinery | Expected accumulation |
|---|---|---|
| Recognition of persistently abnormal glycoproteins | `EDEM1`, `EDEM2`, `EDEM3`, `OS9`, `ERLEC1` | Retained clients whose maturation history has not been translated into effective disposal commitment. |
| Substrate preparation | `DNAJC10`, BiP-associated factors, selected PDIs | Disulfide-constrained or chaperone-bound intermediates resistant to extraction. |
| Ligase assembly and membrane dislocation | `SEL1L`, `SYVN1` (HRD1), `DERL1`, `DERL2`, `HERPUD1` | Clients stalled at recognition, membrane passage or ubiquitination interfaces. |
| ATP-dependent extraction | `VCP`, `UFD1`, `NPLOC4`, ER recruitment factors including `SELENOS` | Ubiquitinated clients that remain associated with the membrane or extraction machinery. |
| Downstream handoff | Ubiquilin-family shuttles and associated delivery factors | Extracted or aberrant hydrophobic proteins that persist or are misrouted. |

In glycoprotein ERAD, progressive glycan remodeling helps expose recognition determinants associated with prolonged residence. This is **selection for removal**, distinct from construction and transfer of the original glycan in `m05_n_glycans`.

The SEL1L–HRD1 complex is particularly important for several luminal substrate classes. Derlins participate in substrate-dependent dislocation assemblies. For multifunctional extraction factors such as `VCP`, establish how much of the phenotype is explained by ER clients before attributing the full response to ERAD.

### 5.2 Infer the adaptive response from substrate location

**Before disposal commitment:** Persistent clients continue to occupy chaperones. Favor the folding arm of `[MOD-ER-UPR]` alongside surviving recognition routes appropriate to those substrates.

**At dislocation or extraction:** Congested membrane assemblies favor local surveillance and disposal adaptation. A coherent `DNAJB9`–`EDEM1` response with recognition lectins and surviving SEL1L–HRD1 machinery is more informative than `HERPUD1` alone. Consider `DNAJC10`, `SELENOS` or `AUP1` when substrate preparation or membrane-associated handoff is specifically implicated.

**After substantial extraction:** The burden can shift toward ubiquitinated cytosolic or membrane-associated material. Luminal chaperone induction becomes less obligatory. Assess cytosolic folding and selective clearance separately; terminal proteasome impairment and NFE2L1-mediated recovery belong to `m11_proteasome`.

ERAD also controls the abundance of selected endogenous signaling proteins. Stabilization of a particular regulator can alter sensor activity or signaling duration independently of aggregate folding burden. Use that mechanism only when the affected disposal factor and regulatory substrate are linked.

### 5.3 Ubiquilin-dependent membrane-protein delivery

Ubiquilins can shield unstable hydrophobic substrates and couple ubiquitinated material to downstream delivery. Functional overlap among family members may preserve bulk clearance while leaving particular membrane-protein classes vulnerable.

A distinctive **focal-to-moderate, DOWN-biased** pattern to assess for this lesion is selective ER clearance adaptation accompanied by reduced investment in nucleolar processing and biosynthesis:

| Direction | Candidate neighborhood |
|---|---|
| **UP** | `TEX264`, `CREB3` |
| **DOWN** — pre-rRNA processing and ribosome assembly | `UTP14A`, `DIMT1`, `NOP14`, `LAS1L`, `WDR18` |
| **DOWN** — nucleotide and replication-associated maintenance | `DUT`, `CTPS1`, `MSH6` |
| **DOWN** — conditional biosynthetic extensions | `NPM3`, `RPL22L1`, `EIF2B3`, `FARSB` |

`TEX264` links this pattern to selective ER turnover through ER-phagy, but its RNA increase does not establish increased flux. `CREB3` induction likewise does not demonstrate proteolytic activation.

The nucleolar branch of `[MOD-RIBO]` is more informative here than blanket repression of mature ribosomal protein transcripts. An isolated `MSH6` decrease fits selective maintenance contraction without establishing a DNA-damage response. Preserve this pattern as a candidate for compatible handoff defects, not a family-wide ubiquilin signature.

## 6. Microsomal fatty-acid elongation and bilayer stress

### 6.1 Distinguish chain-selective from shared elongation defects

Acyl-chain length, saturation, phospholipid composition and sterol availability influence membrane thickness, packing and the accommodation of transmembrane domains. IRE1 and PERK can respond to abnormal bilayer properties without a primary increase in unfolded luminal proteins.

Microsomal elongation adds two carbons per cycle:

1. A chain-selective `ELOVL` enzyme condenses an acyl-CoA with malonyl-CoA.
2. `HSD17B12` supports reduction of the resulting 3-ketoacyl-CoA.
3. HACD-family activity dehydrates the 3-hydroxyacyl-CoA intermediate.
4. `TECR` reduces trans-2-enoyl-CoA to the elongated acyl-CoA.

Loss of a chain-selective condensation activity can restrict a particular lipid population. Loss of a shared reduction step can affect multiple routes supplying phospholipids, sphingolipids and other membrane constituents. Increased de novo synthesis or desaturation may not replace the missing elongated products, allowing strong compensatory transcription to coexist with persistent membrane dysfunction.

### 6.2 Resolve lipid polarity before applying growth-associated repression

| Mechanism | Expected lipid response |
|---|---|
| Shared elongation defect with a sensed compositional deficit and intact lipid-feedback signaling | **UP**, potentially coordinated across sterol and fatty-acid synthesis. |
| Impaired activation of sterol-synthetic transcription | Selected sterol genes **DOWN** despite membrane dysfunction, if basal transcriptional support is lost. |
| Reduced membrane demand after substantial contraction of growth or client production | Conditional **DOWN**, especially where basal lipogenic investment is high. |
| Isolated luminal chaperone or partial calcium-replenishment defect | No obligatory coordinated lipid response. |

`ACAT2`, `FDPS` and `FDFT1` are useful discriminators between sterol compensation and loss of sterol investment. Establish the state of lipid feedback independently of generic growth contraction in `[MOD-ANAB]`.

For a consequential shared elongation defect, assess a **broad, mixed response** in which coordinated lipid induction coexists with a potentially larger repressive arm.

| Positive branch | High-priority increases |
|---|---|
| Acetyl-CoA utilization and mevalonate synthesis | `ACAT2`, `HMGCS1`, `IDI1`, `FDPS` |
| Committed sterol synthesis and uptake | `FDFT1`, `SQLE`, `MSMO1`, `LDLR` |
| Fatty-acid synthesis and desaturation | `FASN`, `SCD`, `FADS1` |
| Bilayer stress and selective metabolic adaptation | `HERPUD1`, `DDIT3`, `PHGDH`, `SLC3A2`, `DDIT4` |

This combination supports recruitment of both lipid branches when SREBP-mediated compensation remains feasible. `FADS1` induction does not require `FADS2` induction; resolve `ELOVL6`, `TMEM97`, `TM7SF2` and `INSIG1` individually rather than filling out the pathway by association.

`PHGDH` and `SLC3A2` can rise through selective stress adaptation despite reduced biomass demand. Conditional extensions include `MAP1LC3B`, `CEBPB`, `EPS15`, `RAB5B`, `FAM8A1` and `ANXA2` where clearance or membrane remodeling is also evident.

**`HERPUD1` and `DDIT3` UP with coordinated lipid induction need not be accompanied by `HSPA5`, `HSP90B1`, `SDF2L1` or `MANF` UP.** Recruit soluble folding machinery when the altered bilayer also compromises client maturation.

### 6.3 Recover the selective negative arm

When altered membrane composition limits biomass accumulation, evaluate the following neighborhoods beyond the positive lipid response:

| Negative branch | Priority decreases | Conditional extensions |
|---|---|---|
| Replication and growth | `RFC3`, `CCNA2`, `CDCA7` | `BIRC5`, `CINP`, `RCC1` |
| Ribosome biogenesis and RNA maturation | `UTP20`, `WDR36`, `MDN1`, `NUFIP1`, `POP1`, `IMP3`, `GNL3`, `EBNA1BP2`, `AATF` | `NSUN2`, `TSEN2`, `PUS7`, `ELP1` |
| Mitochondrial protein handling and organization | — | `TOMM5`, `TIMM17A`, `IMMP1L`, `HSPE1`, `SCO1`, `MRPL14`, `MRPL50`, `MICOS13` |
| Additional metabolic capacity | — | `GOT2`, `PGAM1`, `GNPNAT1` |

A prominent nucleolar and RNA-maturation decline can occur without uniform repression of mature `RPL` or `RPS` transcripts. Resolve `[MOD-E2F-REP]` and `[MOD-G2M]` separately: selective loss of replication-associated investment need not extend to the entire mitotic program. The mitochondrial extensions describe secondary contraction where supported, not a primary import or respiratory lesion.

The defining contrast is **compensation for missing lipid species alongside reduced capacity to build new biomass**. Preserve both directions when supported, even if the resulting response is predominantly DOWN.
