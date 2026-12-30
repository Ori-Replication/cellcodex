# Respiratory Complexes, Carbon Oxidation and Mitochondrial Carriers

## Identify the limiting reaction

Distinguish failure to **oxidize reducing equivalents, convert the proton gradient into ATP, process oxidative carbon substrates or exchange metabolites across the inner membrane**. The decisive question is which of these functions remains limiting after alternative electron donors, carbon sources, transporters and glycolytic ATP production are taken into account.

| Primary lesion | Proximal limitation | Response to investigate |
|---|---|---|
| Respiratory-chain subunit or dedicated assembly factor | Electron transfer and regeneration of oxidized cofactors | Selective metabolic adaptation, cross-complex respiratory repression and reduced biosynthetic investment |
| ATP synthase or obligatory phosphorylation substrate supply | Conversion of proton motive force into usable ATP | Energetic adaptation, with secondary redox limitation if respiratory backpressure develops |
| Shared oxidative dehydrogenase | Simultaneous restriction of several carbon-processing routes | Potentially systemic remodeling, including reversal of the usual adaptive serine–folate response |
| Substrate-specific enzyme or selective carrier | Availability of a particular substrate, counter-substrate or compartmental metabolite pool | Often buffered or target-specific; potentially severe when an indispensable biosynthetic product becomes unavailable |

Classify dedicated respiratory assembly factors with the complex they assemble. For upstream defects in mitochondrial gene expression, precursor import or Fe–S supply, use `m01_mt_expression`, `m02_mt_import` or `m37_metal_homeostasis`, respectively. Secondary respiratory insufficiency does not erase those lesions’ distinct primary consequences.

## Electron-transfer failure

### Locate the block relative to the ubiquinone pool

| Block | What becomes limiting | What remains possible |
|---|---|---|
| **Complex I** | Matrix NADH oxidation; a rising NADH/NAD⁺ ratio can inhibit NAD⁺-dependent oxidative reactions | Complex II and other ubiquinone-linked donors can sustain some downstream proton pumping without directly restoring matrix NADH oxidation. |
| **Complex II** (`SDHA`–`SDHD`) | Succinate oxidation to fumarate and electron entry from succinate into ubiquinone | Other electron donors remain available. Complex II does not itself pump protons. Succinate accumulation can alter metabolite-sensitive signaling, but does not establish a hypoxia-like RNA response. |
| **Complex III** (including `UQCRFS1`, `CYC1`) | Oxidation of the shared ubiquinol pool and electron transfer to cytochrome c | Multiple upstream donors become constrained together. Switching from NADH-linked to succinate-linked oxidation cannot bypass the block. |
| **Complex IV** | Terminal transfer of electrons from cytochrome c to oxygen | Residual oxidase capacity determines how far electron accumulation extends upstream. Severe loss can resemble a consequential complex III defect. |

For assembly defects, estimate how much catalytically competent enzyme remains. Failure to assemble an indispensable catalytic module can phenocopy structural depletion; partial loss of an accessory function may leave considerable respiratory reserve.

**Glycolytic ATP rescue does not establish biosynthetic rescue.** Impaired NAD⁺ regeneration can restrict oxidative TCA flux and oxaloacetate-derived aspartate production. An excessively reduced ubiquinone pool also limits dihydroorotate dehydrogenase activity and thus de novo pyrimidine synthesis. Either shortage can constrain proliferation despite adequate ATP. Reduced enzyme flux through this route does not itself predict `DHODH` RNA repression.

### A selective, repression-weighted respiratory response

A useful reference pattern for consequential electron-transfer defects, particularly complex III dependencies, is a moderate response of roughly **70–180 detected changes**. This describes a regime with residual biosynthetic capacity, not a default count for respiratory targets. Severe aspartate or nucleotide limitation can propagate much further; substantial residual activity can yield little detectable response.

| RNA branch | Higher-priority candidates in this pattern | Conditional extensions |
|---|---|---|
| Serine–one-carbon and growth adaptation | **UP:** `PHGDH`, `SHMT2`, `DDIT4` | **UP:** `PSAT1`, `MTHFD2` when their respective metabolic branches are recruited |
| Growth transcription, ribosome production and translation | **DOWN:** `MYC`, `BOP1`, `RPL26L1`, `EIF4E` | **DOWN:** `EIF5B`, `POLR3H`, `GTF3C6`, `CTU1`, `CPSF2`, `EXOSC7`, `ZCRB1` |
| Nuclear-encoded respiratory machinery | **DOWN:** `NDUFB1`, `NDUFS5`, `ATP5PF` | **DOWN:** `NDUFA6`, `NDUFAF4`; `MRPL40` and `PUSL1` if contraction extends to mitochondrial protein production |
| Mitochondrially encoded RNA | **UP:** `MT-CYB`, `MT-ND4` | Extend only with evidence of coordinated mitochondrial RNA accumulation. |

Two features distinguish this pattern from direct loss of mitochondrial gene expression:

- **Nuclear repression crosses complex boundaries.** A complex III lesion can reduce selected complex I and ATP synthase transcripts without preferential repression of complex III genes. This favors reduced respiratory investment over direct feedback from loss of assembled partners.
- **Mitochondrial and nuclear transcripts can move oppositely.** Accumulation of `MT-CYB` and `MT-ND4` can accompany declining nuclear respiratory investment. It does not demonstrate restored respiratory capacity or identify whether production, turnover or relative enrichment accounts for the increase.

Resolve `PHGDH`, `SHMT2` and `DDIT4` separately under Core §5.2. Selective metabolic adaptation does not require a full `[MOD-ISR]`. Likewise, `MYC` loss can support partial `[MOD-RIBO]` contraction without establishing proliferative withdrawal or repression of the sterol branch of `[MOD-ANAB]`.

## ATP synthase and phosphorylation capacity

Loss of the catalytic F₁ head, membrane F₀ sector, coupling stalks or an obligatory assembly factor can restrict ATP synthesis while electron-transfer complexes remain initially competent. Distinguish three physiological states:

1. **Restricted forward proton flow.** If alternative proton conductance is limited, proton motive force can initially rise and oppose further proton pumping. Oxygen consumption then falls through respiratory backpressure rather than primary electron-transfer failure.
2. **Insufficient ATP delivery.** Glycolytic reserve, matrix phosphate supply, adenine nucleotide exchange and cellular demand determine whether reduced phosphorylation becomes a cellular energy deficit.
3. **Loss of reverse ATPase support.** Under respiratory stress, ATP hydrolysis can help maintain membrane potential. An ATP synthase lesion can remove this route, producing a different membrane-potential outcome from restricted forward flow.

For an isolated phosphorylation deficit, consider `DDIT4` **UP** when transcriptional growth restraint is supported. Favor `PHGDH` and `SHMT2` **UP** only if sustained oxidative backpressure creates the corresponding metabolic demand. Recruit the cross-complex repression pattern when the limitation extends to respiratory and biosynthetic investment.

Distinguish a chiefly oligomerization-related defect from failure to assemble an active enzyme. For individual `ATP5MC` paralogs, assess remaining c-subunit supply. Neither ATP synthesis failure nor greater glycolytic reliance establishes a sign for `MT-ATP6`, `MT-ATP8`, other ATP synthase transcripts or glycolytic enzymes.

## Oxidative carbon metabolism

### `DLD`: simultaneous failure of multiple oxidative routes

`DLD` reoxidizes reduced lipoyl groups in the pyruvate, 2-oxoglutarate and branched-chain 2-oxoacid dehydrogenase complexes and participates in glycine cleavage. Its depletion can restrict **acetyl-CoA production, oxidative TCA passage, succinyl-CoA supply, branched-chain substrate oxidation and glycine-derived one-carbon metabolism together**.

This differs from a respiratory block that chiefly prevents oxidation of the NADH already produced. It also defeats bypasses available after an isolated carbon-entry defect: glutamine can supply 2-oxoglutarate but cannot restore conventional oxidative passage through a compromised 2-oxoglutarate dehydrogenase complex.

Consequential `DLD` depletion can produce **more than 1,000 detected changes**. The distinctive pattern combines sustained stress adaptation with extensive contraction of mitochondrial and growth-associated metabolism.

| Branch | Directional evidence for a severe `DLD`-like response |
|---|---|
| Stress and nutrient adaptation | `[MOD-ISR]` **UP**, particularly `DDIT3`, `CEBPB`, `PPP1R15A` and `SLC38A2`, with `ATF5` **UP** |
| Organelle quality control and recycling | `BNIP3L` **UP** with supported `[MOD-STRESS-AUTO]` branches, including `MAP1LC3B` and `LAMP2` |
| Serine and folate metabolism | `PHGDH`, `PSAT1`, `MTHFD2` **DOWN**; `MTHFD2L` can be **UP** |
| Replication and biosynthetic capacity | `RRM2`, `DNA2`, `CSE1L` **DOWN**; assess `[MOD-E2F-REP]` and `[MOD-RIBO]` contraction, including `LAS1L`, `MDN1`, `EIF2S2` and `CDC123` |
| Respiratory and mitochondrial investment | **DOWN:** `NDUFAB1`, `NDUFS3`, `ATP5MC3`, `SLC25A3`, `COX7C`; possible extension to `IDH2`, `VDAC1`, `VDAC3`, `MYO19` and `PRDX3` |
| Mitochondrial translation | **DOWN:** `MRPS15`, `MRPL12`, `MRPL27` when organelle protein-production capacity contracts |
| Extended RNA and protein-production machinery | **DOWN:** `SRSF7`, `SSB`, `GTF2A2`, `SRP9`, `SEC11A` when supported by broader biosynthetic withdrawal |

### The serine–folate polarity switch

**Strong stress signaling can coexist with `PHGDH`, `PSAT1` and `MTHFD2` repression.** In a restricted electron-transfer defect, serine synthesis and mitochondrial one-carbon metabolism may remain available for adaptation. With several carbon-processing routes compromised and proliferative demand falling, loss of growth-associated transcription can outweigh `[MOD-ISR]` induction at these loci. Preserve the possible `MTHFD2L` increase independently of `MTHFD2`; do not assign `PSPH` or `SHMT2` by association.

Other informative exceptions in this regime include:

- **Sterols:** `IDI1` and `MSMO1` can rise despite broader `[MOD-ANAB]` contraction.
- **Redox defense:** `GPX4` induction can coexist with `PRDX3` repression as mitochondrial investment falls. Resolve `[MOD-REDOX]` by compartment and defense requirement.
- **Glycolysis:** `PGAM1` can fall even when glycolysis supplies a larger fraction of cellular ATP.
- **Heme:** Evaluate `ALAS1` induction when altered succinyl-CoA supply and heme feedback support it. High heme demand increases the relevance of this branch but does not establish erythroid differentiation. For iron and heme utilization, see `m37_metal_homeostasis`.

### Substrate-specific oxidation and shared electron delivery

Do not transfer the full `DLD` response to an enzyme serving only one of its client pathways.

| Restricted reaction | Consequence and discriminating bypass |
|---|---|
| Pyruvate dehydrogenase (`PDHA1`, `PDHB`, `DLAT`) | Glucose-derived acetyl-CoA falls, but pyruvate carboxylation remains possible. Alternative acetyl-CoA sources and glutamine metabolism can buffer biosynthetic demand. |
| 2-Oxoglutarate dehydrogenase (`OGDH`, `DLST`) | Oxidative TCA passage and succinyl-CoA production become limiting. Assess downstream intermediate and heme supply even if carbon entry upstream remains abundant. |
| Branched-chain 2-oxoacid dehydrogenase | Dependence follows branched-chain substrate use and upstream metabolite accumulation. Impaired oxidation is not equivalent to amino-acid starvation or a requirement for `BCAT1` induction. |
| Individual fatty-acid oxidation enzymes | Identify the affected chain lengths and reaction products. Partially oxidized intermediates may accumulate even when other fuels sustain ATP production. |
| `ETFA`, `ETFB`, `ETFDH` | Several flavoprotein dehydrogenases lose electron delivery to ubiquinone. This is broader than an individual acyl-CoA dehydrogenase defect but leaves other ubiquinone entry routes and downstream oxidation available. |

For other TCA lesions, distinguish signaling from an accumulated intermediate from adaptation to a missing product. The two consequences depend on different compartmental pools and need not produce the same RNA response.

## Mitochondrial solute exchange

### Transport throughput versus pool maintenance

For each carrier, identify both sides of the exchange. A matrix import defect can simultaneously deprive the cytosol of an exported product. Conversely, failure to adjust a regulated matrix pool can leave the bulk phosphorylation cycle largely intact.

| Carrier | Transport function | Consequence of restriction |
|---|---|---|
| `SLC25A4`, `SLC25A5`, `SLC25A6` | Electrogenic exchange of matrix ATP for cytosolic ADP during oxidative phosphorylation | Can restrict ATP delivery and ADP-supported respiration. Determine how much exchange the expressed isoforms retain. |
| `SLC25A3` | Matrix inorganic phosphate supply | Can limit phosphorylation despite intact electron transfer. Distinguish this from a copper-delivery contribution to complex IV deficiency where supported. |
| `SLC25A23`, `SLC25A24`, `SLC25A25` | Regulated ATP–Mg/phosphate exchange that adjusts the matrix adenine nucleotide pool | Stimulus-dependent pool adjustment can fail while basal ATP/ADP exchange persists. |
| `MPC1`–`MPC2` | Matrix pyruvate uptake | Restricts both pyruvate oxidation and carboxylation, unlike isolated pyruvate dehydrogenase loss. |
| `SLC25A1` | Citrate exchange linking mitochondrial carbon to cytosolic acetyl-CoA supply | Can preferentially constrain lipid synthesis and other cytosolic acetyl-CoA uses without generalized respiratory failure. |
| `SLC25A12`, `SLC25A13` | Aspartate export coupled to glutamate and proton import; malate–aspartate shuttle function | Can limit cytosolic NAD⁺ regeneration and aspartate-dependent nucleotide synthesis despite adequate ATP. |
| `SLC25A11`, `SLC25A10` | Oxoglutarate–malate or dicarboxylate exchange | Resolve carbon and redox consequences from the relevant counter-substrates, compartmental demand and alternative shuttles. |

A nonredundant aspartate-export defect can justify substantial `[MOD-E2F-REP]` contraction without a cross-complex respiratory signature. Conversely, impaired citrate supply warrants separate evaluation of lipid feedback and reduced lipid investment under `[MOD-ANAB]`.

### `SLC25A23` in HEK293T: moderate breadth, focal mechanism

`SLC25A23` supports Ca²⁺-regulated adjustment of the matrix adenine nucleotide pool rather than the rapid, approximately one-for-one ATP/ADP exchange that sustains bulk oxidative phosphorylation. Existing alternative carrier capacity can therefore preserve basal respiration while regulated adjustment to demand is impaired.

The HEK293T training response contained approximately **174 detected changes, 169 of them comparatively uncommon**. Despite moderate numerical breadth, it showed little resemblance to conventional respiratory or mitochondrial-expression defects. Preserve these context-specific responders:

- **UP:** `FAM32A`, `TMEM101`.
- **DOWN:** `SYT14`, `CACNG8`, `MOB3B`, `CCDC77`, `L3MBTL4`, `PRDM16`, `BMPR1B`, `MB21D2`, `FRMPD4`, `DAB1`, `APPL2`, `COL27A1`.

These individual changes do not establish a coordinated neuronal, calcium-channel, extracellular-matrix or developmental program. Nor does this record support routinely adding `PHGDH`–`SHMT2`–`DDIT4` induction, `MT-CYB` or `MT-ND4` accumulation, `MYC` repression, cross-complex respiratory contraction or a sustained `[MOD-ISR]`.

Transfer the distinction between **regulated pool adjustment and obligatory exchange**, not the entire HEK293T responder set. A cell with little alternative ATP–Mg/phosphate transport or high stimulus-coupled demand may develop a stronger energetic phenotype. Functional buffering alone does not predict `SLC25A24` or `SLC25A25` RNA induction.
