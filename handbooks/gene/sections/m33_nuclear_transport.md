# Nuclear Pores, Karyopherin Cycling and Nuclear-Envelope Interfaces

## Identify the limiting transport step

Nuclear pore complexes (NPCs) provide a selective permeability barrier, a route for receptor-mediated transport and a structural interface with chromatin and the mitotic apparatus. **Distinguish loss of physical transport capacity from loss of cargo selectivity, receptor recycling or nuclear-envelope organization.** These lesions differ substantially in both response breadth and polarity.

The immediate phenotype is often **mislocalization rather than altered abundance**. Nuclear retention of an RNA need not reduce its measured whole-cell abundance. Cytoplasmic retention of a transcription factor can alter its nuclear regulon without changing the factor's own RNA. Establish which regulatory activity, RNA stability mechanism or proliferative function becomes limiting.

| Limiting function | Training-informed response scale | Distinguishing expression pattern |
|---|---:|---|
| Selective Y-complex scaffold impairment | ~70–150 genes | Partial replication and chromatin-maintenance repression |
| Major outer-ring scaffold disruption | ~300–550+ genes | Coordinated replication, chromosome-maintenance and anabolic contraction |
| Nuclear basket dysfunction | ~100–200 genes | Selective proliferation loss with pronounced hepatic lipid and oxidative remodeling |
| Importin-α recycling through `CSE1L` | ~2,000 genes in both K562 and HepG2 | Extensive licensing, chromatin-inheritance, nucleotide and biosynthetic repression |
| `XPO5`-dependent pre-miRNA export | ~10–40 genes | Predominantly UP; selective relief of post-transcriptional repression |
| Prelamin A-associated `NARF` perturbation | 463 genes in HEK293T | Distinctive mixed response without an established pore defect |

These are reference patterns, not severity thresholds. In particular, `NARF` does not belong on a continuum of NPC disruption. Apply Core §§1–3 when transferring scale or individual responders.

For defects in mRNP export licensing *before* pore passage, use `m29_cap_export`. For preribosome-specific export competence, use `m15_pre40s` or `m16_pre60s`.

## Physical pore architecture and selective permeability

### Scaffold capacity versus channel function

Outer-ring Y-complex assemblies, inner-ring scaffolds and membrane-associated nucleoporins maintain pore geometry and support pore insertion and reconstruction. Phenylalanine–glycine (FG) repeat domains form a selective barrier that transport receptors traverse through transient interactions.

The central channel, including the `NUP62`–`NUP58`–`NUP54` assembly, supports translocation without specifying the transcriptional identities of transported cargoes. Distinguish three consequences:

- **Reduced facilitated transport:** import-dependent regulators lose nuclear access; export-dependent cargoes can accumulate in the nucleus.
- **Increased passive permeability:** compartmental enrichment can dissipate even while receptor-mediated transport persists.
- **Reduced functional pore number:** multiple pathways compete for limited capacity, particularly during rapid growth and postmitotic nuclear reconstruction.

A channel or docking-interface defect need not reproduce the outer-ring proliferative response. Conversely, a scaffold lesion can impair proliferation through mitotic organization or nuclear reconstruction even when the remaining pores retain substantial transport activity.

### Outer-ring Y-complex failure

The Y-complex, also called the NUP107–160 complex, forms repeated architectural units of the NPC outer rings. Several constituents also participate in kinetochore-associated processes during mitosis. The degree to which these functions fail together distinguishes selective scaffold impairment from broader structural disruption.

The characteristic **DOWN** combination is `MCM3`, `UHRF1`, `DNMT1`, `CDCA7` and `STMN1`, linking replication competence to chromatin inheritance and proliferative state. `MDN1` and `TKT` extend the contraction into ribosome production and carbon allocation. In a lipogenic hepatic background, prioritize `FASN`, `ACSL3` and `SLC2A1` DOWN.

| Response feature | Selective scaffold impairment | Major scaffold disruption |
|---|---|---|
| Replication and chromatin | Partial `[MOD-E2F-REP]` contraction; additional `E2F1`, `EHMT1`, `EHMT2` DOWN | Coordinated licensing, origin-firing, nucleotide and chromatin-assembly repression within `[MOD-E2F-REP]`; extend to `POLE3`, `NSMCE1`, `DEK` DOWN |
| Chromosome organization | Limited evidence for broad `[MOD-G2M]` contraction | Selected `[MOD-G2M]` repression with `SMC1A`, `CETN2` and `CDK4` DOWN |
| Nuclear and RNA metabolism | `HEATR1` DOWN; `NCBP2` UP | `HMGB1`, `YBX1`, `HNRNPU`, `PPM1G`, `TCEA1`, `TSR3`, `METTL1`, `TSEN15` DOWN |
| Hepatic metabolism | Fatty-acid investment can fall without coordinated sterol loss | Broader `[MOD-ANAB]` contraction across precursor supply, desaturation and selected sterol enzymes; `AGPAT2`, `PCYT2` DOWN |
| Additional responders | `HSPB1`, `MXD4` UP; `SAT1`, `KLF6` can fall | `JUNB` UP; `MAN1A1`, `ALG14`, `COA3`, `MRPL58` can fall |

**The two responses are not strictly nested.** Selective `MCM3` repression does not establish loss of the entire licensing or nucleotide program. Conversely, major scaffold disruption can reduce numerous E2F- and lipogenesis-dependent outputs without reducing `E2F1` or `SREBF1` RNA. The selective `EHMT1`/`EHMT2`, `HSPB1`, `MXD4` and `NCBP2` responses are not obligatory features of the broader lesion.

Neither scaffold pattern alone establishes `[MOD-P53]`, even in checkpoint-competent HepG2. A direct mitotic defect should be evaluated at the affected transition rather than inferred from scaffold membership alone (see `m36_mitosis`).

## Nuclear basket dysfunction and hepatic metabolic remodeling

Basket-associated proteins such as `TPR`, `NUP153` and `NUP50` contribute in different proportions to receptor interactions, cargo release, RNA handling and peripheral nuclear organization. Their depletion can disturb transport–chromatin coupling without eliminating the central permeability barrier.

The distinguishing HepG2 pattern is **selective proliferative contraction accompanied by a disproportionately extensive metabolic decline**. Prioritize `MCM3`, `STMN1`, `DNMT1`, `HELLS` and `TYMS` DOWN without automatically extending to the full `[MOD-E2F-REP]` program.

| Metabolic branch | High-priority DOWN responders |
|---|---|
| Carbon supply, fatty-acid activation and desaturation | `TKT`, `ACSL3`, `SCD`, `FADS1`, `CYB5R3`, `SLC25A1`, `IDH1` |
| Sterol synthesis | `HMGCS1`, `HMGCR`, `DHCR24`, `EBP` |
| Fatty-acid oxidation and utilization | `ACAA2`, `ECH1`, `HSD17B4`, `HADHA` |
| Oxidative metabolism and mitochondrial support | `GLUD1`, `HIBADH`, `COX17`, `UQCRQ`, `ISCA2`, `IMMT`, `MPC2` |

Concurrent loss of lipid synthesis and oxidation is consistent with reduced metabolic throughput. It need not reflect a switch from synthesis to catabolism. `FASN` and `SLC2A1` need not fall with the desaturation and sterol enzymes, while `RNF145` can rise despite declining sterol synthesis. `PSAT1` favors DOWN alongside `SHMT1` and `ODC1` in this metabolic state.

The narrower **UP** arm includes `HSPB1`, `MT2A` and `FDXR`, with selective increases in `KPNA6`, `PRPF3`, `MBNL2` and `SYF2`. `XPC` is a conditional positive candidate where surveillance is active. These observations support individual adaptive responses rather than wholesale induction of importins, RNA-processing machinery or `[MOD-P53]`.

Compared with outer-ring impairment, give less weight to `UHRF1`/`CDCA7`, `EHMT1`/`EHMT2`, `HEATR1` and `MDN1` repression unless there is additional evidence of structural failure. Transfer the extensive lipid and oxidation response primarily to cells with comparable metabolic investment.

## Karyopherin cycling and transport directionality

The nuclear Ran–GTP gradient gives receptor-mediated transport its directionality. Chromatin-associated `RCC1` promotes nuclear Ran–GTP formation; cytoplasmic RanGAP and Ran-binding cofactors promote hydrolysis. NTF2 returns Ran–GDP to the nucleus.

In classical import, an importin-α adaptor recognizes the cargo's nuclear localization signal and associates with importin-β1 (`KPNB1`). After pore passage, nuclear Ran–GTP promotes importin-β1 dissociation, and factors including `NUP50` facilitate cargo release from importin-α. Receptor reuse requires a separate return cycle.

| Interrupted step | Consequence for prediction |
|---|---|
| Individual importin-α paralog or specialized import receptor | Prioritize expressed cargo classes lacking effective alternative receptors. Direct importin-β-family routes can remain functional without importin-α. |
| Shared receptor or Ran-cycle function | Multiple transport pathways can fail. Gradient disruption can compromise both import and export, with different consequences for each regulator. |
| Protein export through receptors such as `XPO1` | Increased nuclear residence can strengthen either activation or repression, depending on the retained cargo. |
| Importin-α recycling | Cytoplasmic adaptor availability falls across repeated rounds of classical import, amplifying a seemingly narrow export defect. |

### CSE1L: failure to regenerate the importin-α pool

`CSE1L` (CAS/exportin-2) forms a nuclear export complex with cargo-free importin-α and Ran–GTP. Cytoplasmic disassembly replenishes the importin-α pool. When recycling becomes limiting, importin-α can accumulate in the nucleus while becoming scarce for new cytoplasmic cargoes.

**This shared recycling dependency produces an exceptionally broad response: approximately 1,995 detected changes in K562 and 2,040 in HepG2.** Neither an individual `KPNA` paralog nor a cargo-selective exporter should inherit that scale merely through membership in the same transport system.

#### Dominant repression

The strongest evidence is the joint contraction of replication licensing, fork progression, chromatin inheritance and nucleotide supply. Recover `[MOD-E2F-REP]` extensively, particularly the `MCM2`–`MCM7`, `CDC6`, `ORC6`, `GINS2`, `RFC4`, `CHAF1A` and `RRM2` axis. Extend beyond the Core anchors into the following supported neighborhoods.

| Functional layer | Additional DOWN candidates |
|---|---|
| DNA synthesis and histone handling | `RFC2`, `PRIM1`, `LIG1`, `HAT1`, `SLBP` |
| Replication surveillance and chromatin-associated repair | `USP1`, `SSRP1`, `NTHL1` |
| Mitotic coordination | Selected `[MOD-G2M]` contraction, including kinetochore and spindle functions; extend to `NSL1`, `PMF1`, `PBK` |
| Carbon allocation and biosynthesis | Serine and cytosolic one-carbon branches of `[MOD-ANAB]`, with `TKT`, `ODC1` |
| Nucleolar and translation capacity | Selected `[MOD-RIBO]` contraction, with `NOP16`, `AIMP1`, `BCAT1` |
| Mitochondrial translation and maintenance | `MRPL19`, `MRPL20`, `MRPL37`, `MRPL45`, `MRPL55`, `GTPBP6`, `PNPT1`, `MTX2`, `SLC25A5`, `HSPD1` |
| Respiratory support | `NDUFAB1`, `NDUFC2`, `NDUFS3`, `COX17`, `PET117`, `ATP5MC3` |
| Secretory workload | `SDF2L1`, `OSTC`, `SEC61G` |

This pattern reflects reduced cellular production capacity, not a catalog of direct importin-α cargoes. Preserve three important limits:

- **Replication repression is more reliable than uniform late-cycle repression.** `TK1` and `GINS4` need not follow `TYMS` and `GINS2`; `CENPF`, `BIRC5`, `PRC1` and `TPX2` are less reliable negatives than the licensing machinery.
- **Cytosolic and mitochondrial one-carbon metabolism can diverge.** `SHMT1` and `MTHFD1` DOWN do not establish `SHMT2` and `MTHFD2` DOWN.
- **The hepatic basket-associated lipid program does not transfer wholesale.** Even extensive `CSE1L`-associated contraction leaves fatty-acid and sterol synthesis less consistently repressed than replication and nucleotide supply.

#### Selective induction and surveillance

Prioritize `HSPB1`, `SQSTM1`, `PPP1R15A`, `BTG1` and `TOB1` UP. Additional adaptive and structural responders include `KPNA4`, `CDC42`, `EZR`, `DST`, `DSTN`, `MYL12A`, `TUBA1A`, `MT2A`, `JUND`, `GABARAPL1` and `IKBIP`.

Two distinctions matter despite extensive growth-associated repression:

- `TUBA1A` can rise while `TUBA1B` falls.
- `KPNA2` is not a reliable default negative. Demand for available import adaptors can oppose proliferation-associated repression.

In a compatible p53-responsive state, favor the `FDXR`, `GADD45A`, `RPS27L`, `MDM2`, `ZMAT3` and `TRIAP1` subset of `[MOD-P53]`, with `RAP2B` as an additional candidate. `CDKN1A` induction is not obligatory. K562 demonstrates that extensive replication and anabolic contraction can persist without canonical p53 surveillance.

Likewise, the observed `HSPB1` and `PPP1R15A` increases are more specific evidence than a presumption of complete `[MOD-CYTO-FOLD]` or `[MOD-ISR]` activation.

#### CSE1L-specific polarity reversals

Despite similar response sizes, **82 genes reverse sign between K562 and HepG2 after `CSE1L` depletion**. The following directions are relative to each line's matched control.

| K562 UP / HepG2 DOWN | K562 DOWN / HepG2 UP |
|---|---|
| **`ATF5`, `PEX19`** | **`B4GALT5`, `C1GALT1`** |
| `ELMOD2`, `ANXA4`, `ICAM3` | `SMURF2`, `PIP5K1A`, `DUSP14` |
| `RXYLT1`, `ALG2`, `CREB3L2` | `MSANTD3`, `RTN4`, `RNF130` |
| `CAT`, `DDX49` | `ABI1`, `CTNNAL1` |

These are target-specific exceptions, not general lineage rules. Even within glycosylation, `RXYLT1` and `ALG2` oppose `B4GALT5` and `C1GALT1`. Reconstruct the metabolic, secretory and signaling branches separately when transferring the conserved replication phenotype.

`ATF5` is a context-sensitive downstream readout here. Its own depletion and nuclear-transport-like empirical neighborhood belong to `m39_transcription_factors`.

## XPO5: selective pre-miRNA export and buffered derepression

`XPO5` exports structured RNA substrates, notably precursor-miRNA hairpins, in a Ran–GTP-dependent complex. Reduced cytoplasmic precursor delivery can lower mature miRNA supply and relieve destabilization of endogenous target mRNAs.

The expected response is **focal and predominantly UP**. Existing Argonaute-loaded miRNAs can persist, residual export can sustain some precursor supply, and only expressed target isoforms bearing susceptible sites can respond. Translational derepression without an accompanying stability change may leave measured mRNA unchanged.

- **`SQSTM1` and `HIF1A` UP:** prioritize in compatible BCR::ABL1-positive hematopoietic contexts where endogenous miR-17-family repression is plausible.
- **`TWF1` UP:** a conditional extension where miR-30-family activity supports the relationship.

`HIF1A` RNA induction does not establish oxygen-dependent HIF-1α stabilization or a hypoxic regulon. `SQSTM1` induction does not establish increased autophagic flux.

Reported miRNA interactions alone are insufficient to predict derepression of genes such as `PTEN`, `BCL2L11` or `E2F1`. Nor does reduced precursor export imply compensatory induction of Argonaute or other silencing machinery. Keep the negative arm minimal unless there is independent evidence of proliferative withdrawal or a broader transport defect.

## Nuclear-envelope interfaces beyond the pore

A factor required for pore anchoring or insertion can cause structural transport failure. A lamin-binding factor may instead affect peripheral chromatin, nuclear mechanics or nuclear reassembly while leaving substantial pore function intact. Nuclear-envelope association alone does not establish loss of the Ran gradient, classical import failure or widespread RNA retention.

### NARF: a distinctive prelamin A-associated response

`NARF` (nuclear prelamin A recognition factor) was identified through interaction with prenylated prelamin A. This association does not establish a role in the NPC scaffold, central channel or karyopherin cycle.

In HEK293T, `NARF` perturbation produced **463 detected changes, including 422 comparatively uncommon responders** across perturbations. Standard nuclear transport and RNA-processing signatures poorly represent this mixed response. Prioritize the target-specific observations over generic pore-stress markers.

| Direction | Response neighborhood | High-priority genes |
|---|---|---|
| UP | Metabolic and redox-associated remodeling | `CBR1`, `ISYNA1`, `CMBL`, `CYB561D2` |
| UP | Transcriptional and retinoid-associated regulation | `CITED1`, `PITX1`, `CRABP2` |
| UP | Translation, signaling and cellular organization | `RPL39L`, `EEF1A2`, `RASGEF1B`, `MYG1`, `B4GALT7` |
| DOWN | Signaling and cell-surface functions | `EPHA5`, `PLPP1`, `LRFN5`, `WNT5B` |
| DOWN | Trafficking and regulatory factors | `TBC1D9`, `FHIP1A`, `ZNRF2`, `LONRF3`, `CHN1` |
| DOWN | Replication and gene regulation | `TICRR`, `BICC1`, `ZNF717` |

The rise of `RPL39L` and `EEF1A2` argues against indiscriminate translation-machinery repression. `TICRR` loss alone does not establish `[MOD-E2F-REP]` contraction, and `CITED1`, `PITX1` and `CRABP2` induction does not establish a complete differentiation or retinoid-response program.

The signed response is better established than its structural explanation. Do not infer defective prelamin A processing, generalized lamina disruption, nuclear leakage or receptor-recycling failure from these observations. Outside HEK293T, retain the distinction between a prelamin A-associated factor and a demonstrated transport component more confidently than the full expression pattern.
