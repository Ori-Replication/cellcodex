# Endocytosis, Endosomal Recycling and Motor-Directed Cargo Transport

The decisive variable is **which cargo loses productive access to its destination**. Impaired transferrin internalization can produce selective iron and heme stress; failed endosomal retrieval can deplete several classes of surface receptors; loss of a specialized motor adaptor can redistribute an organelle without appreciably changing RNA abundance. At high secretory load, disruption of actin-dependent delivery can instead compromise multiple cargo streams and recruit extensive secretory compensation.

## 1. Locate the transport bottleneck

For a cycling surface receptor, distinguish surface abundance, ligand occupancy, internalization, intracellular cargo processing and receptor return. A receptor can accumulate at the plasma membrane while delivering less nutrient, or disappear from the surface through failed retrieval despite normal transcription and initial internalization.

| Proximal lesion | Limiting consequence | Response-scale and polarity prior |
|---|---|---|
| AP-2-dependent cargo capture | Reduced entry of selected surface cargo into clathrin-coated vesicles | Moderate, often UP-biased when transferrin-dependent iron acquisition becomes limiting |
| Cargo-selective endosomal retrieval | Failed return or inappropriate degradation of particular receptors or transporters | Silent to focal unless the affected cargo sustains a major cellular requirement |
| Shared retromer–retriever machinery | Simultaneous misrouting of multiple cargo classes | Moderate, potentially strongly DOWN-biased, with selective sterol and trafficking compensation |
| Specialized motor–cargo coupling | Impaired positioning, capture or terminal delivery of particular vesicles or organelles | Silent to focal; limited structural compensation |
| Actin-dependent delivery supporting substantial secretory flux | Cargo congestion across multiple secretory compartments | Moderate to systemic when sustained; secretory machinery UP alongside metabolic contraction |

Apply the uncapped scales in Core §1.2. The key distinction is between **loss of localization and loss of physiologically important flux**. Even extensive cargo redistribution can remain transcriptionally quiet if alternative routes preserve nutrient supply, signaling and secretion.

## 2. AP-2-dependent internalization and transferrin-limited iron acquisition

AP-2 couples recognition of cytosolic cargo-sorting signals to clathrin-coated pit formation. Loss of an obligatory AP-2 component can reduce productive transferrin entry despite maintained or increased surface transferrin receptor. In an iron-demanding erythroid-like background such as K562, repeated uptake cycles are particularly important for sustaining heme production.

**Reduced transferrin entry → restricted intracellular iron → iron-responsive RNA stabilization and, if heme becomes limiting, selective translational stress.**

### Primary and adaptive responders

| Direction | Priority candidates | Interpretation |
|---|---|---|
| **UP** | `TFRC` | Iron-regulatory protein binding to 3′-UTR iron-responsive elements stabilizes the transcript. More receptor RNA is compatible with continued uptake failure. |
| **UP** | `ALAS1` | Reduced heme availability can relieve feedback restraint on heme synthesis. |
| **UP** | `DDIT4`, `ATF5`, `PHGDH`, `PSPH`, `PPP1R15A` | Selective stress adaptation when heme restriction engages a competent HRI–eIF2α response. |
| **DOWN** | `FTL` | Context-specific ferritin RNA decrease; much of the canonical iron-dependent regulation of ferritin occurs at translation. |
| **DOWN** | `NOP56` | Selective withdrawal from nucleolar investment. |

The heme-sensitive branch can favor `PHGDH` and `PSPH` **UP** despite reduced growth demand. Use `[MOD-ISR]` to resolve its extent; iron restriction alone does not establish comprehensive amino-acid starvation.

When compatible evidence supports sustained impairment, additional candidates include:

- **UP:** `MAP1LC3B`, `VAMP7` for selective recycling and membrane-handling adaptation; `MXI1` for growth restraint.
- **DOWN:** `NDUFA5`, `COQ3`, `AFG3L2` for mitochondrial attenuation; `RRP1B`, `GAR1`, `DHX15` for reduced RNA maturation; `GCLM` as a selective redox-associated decrease.

### Boundaries of the iron-entry phenotype

- `ALAS1` induction does not establish `ALAS2` induction or loss of erythroid transcription. Heme limitation can affect globin translation without repressing `HBG1`, `HBG2`, `HBA1`, `HBA2` or `AHSP`.
- Do not extend `FTL` repression to `FTH1` by symmetry. Recruitment of `SLC11A2`, `SLC25A37` or `HMOX1` requires evidence for the corresponding iron-handling or heme-turnover response. For intracellular utilization defects, see `m37_metal_homeostasis`.
- Selective iron stress can remain predominantly compensatory without a HIF-driven glycolytic program, extensive `[MOD-REDOX]` induction or proliferative withdrawal.

**Transferrin dependence does not establish equivalent LDL-cholesterol deprivation.** Receptors differ in sorting signals, accessory adaptors and alternative uptake routes. Intracellular stores can also buffer reduced lipid entry. A broad SREBP2 response requires evidence that accessible cholesterol has become limiting.

## 3. Endosomal retrieval: distinguish cargo selectors from shared machinery

Retrieval machinery rescues selected internalized cargo from onward passage toward degradation and concentrates it into export domains. Identify the disrupted sorting assembly before estimating how many cargo streams are affected.

| Machinery | Components and partners | Functional distinction |
|---|---|---|
| Retromer | `VPS35`, `VPS26A` or `VPS26B`, `VPS29` | Supports endosomal retrieval through cargo-selective partners, including SNX27 for surface recycling of particular membrane proteins. |
| Retriever | `VPS35L`, `VPS26C`, `VPS29` | Cooperates with SNX17 and other Commander components to maintain selected surface cargo, including integrins. |
| Shared endosomal organization | WASH-dependent actin assembly and associated machinery | Organizes sorting domains and facilitates export of cargo through multiple retrieval routes. |

**`VPS29` is shared by retromer and retriever.** Its depletion can compromise both systems. A complex-specific subunit or cargo-binding adaptor need not reproduce this breadth.

### 3.1 Cargo-selective recycling failure

Determine what the cell loses when the affected cargo fails to return to its functional compartment.

| Affected cargo | Consequence to establish before assigning RNA direction |
|---|---|
| Nutrient transporter | Does reduced surface residence lower substrate acquisition enough to engage intracellular nutrient sensing? |
| Growth-factor receptor | Is sustained signaling lost, prolonged from an endosomal compartment or bypassed by receptor-independent signaling? |
| Integrin or adhesion receptor | Does altered receptor turnover disrupt an active attachment-dependent growth or mechanosensitive program? |
| Cholesterol-handling membrane protein | Does redistribution lower the cholesterol pool accessible to the relevant sensor? |
| Specialized membrane cargo | Does mislocalization compromise a required cellular output, or primarily change protein distribution? |

Reduced surface receptor abundance alone cannot distinguish attenuated signaling from prolonged endosomal signaling. Likewise, increased lysosomal delivery of a receptor does not imply decreased RNA encoding that receptor.

When a restricted trafficking lesion modestly lowers biosynthetic demand, `EEF1G` and `EEF1B2` **DOWN** are conditional candidates. This pair does not establish generalized `[MOD-RIBO]` contraction. For amino-acid transporter recycling defects, require actual nutrient limitation before recruiting `[MOD-ISR]`; see `m20_charging` for the downstream sensing mechanism.

### 3.2 Shared retromer–retriever failure

When multiple retrieval routes are compromised, prioritize a **DOWN-biased response involving nucleolar and mitochondrial biosynthetic investment**, with a smaller positive arm involving sterol synthesis and alternative membrane traffic.

| Direction | Priority candidates | Interpretation |
|---|---|---|
| **UP** | `FDFT1`, `SQLE` | Selective compensation in successive steps of committed sterol synthesis |
| **UP** | `RAB11FIP1`, `MICAL3` | Remodeling of alternative recycling and membrane-delivery machinery |
| **DOWN** | `WDR3`, `NAT10`, `DNAJC21`, `DDX27` | Reduced nucleolar maturation and ribosome-production investment |
| **DOWN** | `MRPL50`, `MRPL10`, `MRPS18C`, `MRM3` | Reduced mitochondrial translation and mitoribosome maturation |

`BTG1` **UP** and `EIF3G` **DOWN** are secondary candidates when growth restraint and translation-capacity withdrawal are evident. The nucleolar and mitochondrial groups are more informative here than extensive structural cytosolic ribosomal or mitotic gene lists.

**Selective sterol compensation.** `FDFT1` and `SQLE` can rise together when sorting defects alter cholesterol distribution without coordinated induction of upstream mevalonate synthesis, distal sterol enzymes or `LDLR`. Expand the sterol branch of `[MOD-ANAB]` only when broader feedback is supported. Defective lysosomal acidification or sterol mobilization is a distinct lesion (`m09_lysosome`).

**Missorting versus nutrient deprivation.** Even in an erythroid-like cell, shared retrieval failure does not guarantee enough loss of productive transferrin uptake to stabilize `TFRC`. Glucose-transporter redistribution likewise does not establish `TXNIP` repression. Increased delivery of missorted cargo to lysosomes is not evidence of defective acidification or transcriptional lysosome expansion under `[MOD-STRESS-AUTO]`.

Constitutive growth signaling can preserve `MYC` despite impaired receptor recycling. Selective nucleolar contraction therefore need not extend to `MYC`, `RIOK2` or `CDC20` repression.

## 4. Specialized motor-directed delivery and terminal capture

Long-range microtubule transport often hands cargo to short-range actin-dependent transport or cortical retention machinery. A specialized adaptor can determine where this handoff occurs without materially compromising the motor, filament network or other cargo streams.

### RAB27A–MYO5A coupling

Melanophilin (`MLPH`) links active cargo-associated RAB27A to MYO5A and can interact with microtubule-end machinery. Depletion can disturb the balance between microtubule-based distribution and peripheral actin-dependent capture. The relevant dependency is the **expressed cargo–adaptor–motor combination**, not the general presence of actin and myosin.

Favor a silent to focal response, potentially UP-biased. `CLASP1` and `CAMSAP1` **UP** are conditional candidates for microtubule-end organization and stabilization, with lower confidence than nutrient-responsive transcripts driven by an established substrate deficit.

- Loss of cargo recognition does not require compensatory `RAB27A` or `MYO5A` transcription.
- Interphase microtubule-end interactions do not establish spindle dysfunction or `[MOD-G2M]` repression.
- Defective cortical capture does not establish reduced global actomyosin tension or YAP/TAZ output; withhold `CCN1` and `CCN2` repression without independent evidence.
- Redistribution of a specialized organelle need not engage immediate-early transcription or `[MOD-CYTO-FOLD]`.

For failure to fold actin or tubulin rather than failure to couple cargo to an intact transport system, see `m10_cytoskeletal_folding`.

## 5. Actin-dependent delivery under high secretory load

A substantially broader response becomes plausible when a Rac-family regulator or another actin organizer supports delivery across **multiple active secretory cargo streams**. Establish this transport role independently of GTPase-family membership. Signaling-only lesions belong to `m38_surface_signaling`.

In a highly secretory background such as HepG2, persistent cargo production combined with impaired delivery can congest several compartments. Parallel regulators may preserve individual signaling functions without restoring the spatial coordination required for secretion. The resulting response can combine **secretory compensation UP with lipid and mitochondrial investment DOWN**.

### 5.1 Compensatory secretory machinery induction

When congestion propagates back to the ER and increases unresolved luminal load, recruit the adaptive arm of `[MOD-ER-UPR]`. The distinctive feature of this delivery phenotype is coordinated reinforcement of folding capacity, export-site organization and downstream Golgi handling.

| Functional group | Priority UP | Conditional additional UP |
|---|---|---|
| ER folding and quality control | `[MOD-ER-UPR]` folding and disposal branches, with particular attention to `DNAJC10`, `SDF2L1`, `HERPUD1` and `CALU` | `UBC` with substantial disposal demand |
| Translocation and export | `SEC61A1`, `SEC16A`, `SEC24A`, `SEC31A`, `SEC22B` | `RRBP1`, `SRP72`, `HDLBP` |
| Golgi organization and cargo handling | `ARF4`, `GOLGA2`, `GOLGA3` | `YIPF2`, `ARFGAP1`, `ACBD3`, `RABAC1`, `CCDC186`, `IFT20` |
| Glycan precursor supply | — | `GFPT1`, `GMPPA` |

Increased transport-machinery RNA can reflect an attempt to relieve congestion while transport efficiency remains impaired. `IFT20` in this neighborhood need not indicate ciliogenesis. Resolve `ATF4` RNA separately under `[MOD-ISR]`.

A terminal delivery defect that merely redistributes peripheral vesicles does not establish luminal overload. If cargo synthesis or secretory identity instead declines, the ER-maintenance branch can contract. For primary coat, tethering or fusion defects, see `m07_er_golgi`.

### 5.2 Metabolic contraction despite secretory compensation

| Branch | Priority DOWN | Conditional additional DOWN |
|---|---|---|
| Lipid anabolism | `ACAT2`, `FDFT1`, `ELOVL1` | Extend the affected lipid branches of `[MOD-ANAB]` where co-regulated |
| Mitochondrial capacity | `NDUFC2`, `NDUFB3`, `MRPL15`, `C1QBP` | `STOML2`, `MTX2`, `VDAC1`, `MRPS5`, `MRPL22`, `ATP5F1C`, `COA6`, `COA4`, `NDUFB6`, `NDUFAF6` |
| Growth commitment | `CDCA7`, `TYMS` when proliferation declines | Resolve `[MOD-E2F-REP]` and `[MOD-G2M]` independently |

This combination reflects compartment-selective investment. Increased rough-ER targeting and export capacity need not imply generalized translation induction, and mitochondrial attenuation need not imply comprehensive cell-cycle withdrawal.

## 6. Directional discriminators across trafficking lesions

| Readout | AP-2/transferrin entry failure | Shared endosomal retrieval failure | High-load actin-dependent secretory delivery failure |
|---|---|---|---|
| `TFRC` | **UP** with iron restriction | Only if productive iron uptake becomes limiting | No default change |
| `FTL` | Selective **DOWN** candidate | No default change | No default change |
| `PHGDH`, `PSPH` | **UP** with heme-sensitive stress adaptation | No default induction | Not defining |
| `FDFT1` | No default induction | **UP** with `SQLE` | **DOWN** with lipid contraction |
| `ACAT2` | No default induction | Need not rise | **DOWN** |
| ER folding and membrane export | Not primary | Not primary | Coordinated **UP** with sustained congestion |
| Nucleolar and mitochondrial investment | Selective attenuation | Prominent **DOWN** arm | Mitochondrial **DOWN** alongside secretory compensation |

The `FDFT1` reversal illustrates why cargo identity matters. Endosomal missorting can increase demand for committed sterol synthesis, whereas widespread secretory delivery failure can reduce lipid-anabolic investment even as membrane-handling machinery rises. Resolve the sign from independent evidence of altered cholesterol accessibility versus diminished lipid demand.

When the evidence establishes cargo mislocalization but no sustained nutrient deficit, loss of receptor-supported anabolism or secretory burden, retain a sparse prediction. The principal phenotype may remain a change in **where the cargo resides**, not how much RNA the cell produces.
