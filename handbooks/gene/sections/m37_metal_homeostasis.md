# Iron–Sulfur Cofactors, Iron Utilization and Metal Buffering

## 1. Identify the unavailable metal species and the responding sensor

Metal homeostasis depends on chemical form, compartment and accessibility. Mitochondrial iron can accumulate while cytosolic iron–sulfur (Fe–S) proteins lack functional clusters. Ferritin can retain substantial iron while metabolic clients experience iron restriction. Loss of a zinc-binding reservoir can leave regulatory zinc concentrations nearly unchanged.

| Proximal lesion | First functional consequence | RNA response to investigate |
|---|---|---|
| Mitochondrial Fe–S synthesis failure | Insufficient clusters for mitochondrial clients and potentially insufficient substrate for extramitochondrial maturation | Cofactor-supply adaptation and responses specific to the affected client classes |
| Fe–S export or cytosolic maturation failure | Defective cytosolic and nuclear metalloproteins despite potentially preserved mitochondrial cluster synthesis | Selective iron–redox adaptation and altered replication-associated expression |
| Iron mobilization, utilization or heme synthesis failure | Mismatch between accessible iron, porphyrin supply and metalloprotein demand | Iron-responsive RNA stabilization or heme-sensitive feedback, according to the limiting substrate |
| Metallothionein or specialized metal-buffer loss | Altered capacity to bind, release or redistribute exchangeable metal | Metal-responsive transcription if the relevant sensor experiences a sustained change |

**Distinguish an unavailable cofactor, an inaccessible metal reservoir and an activated sensor.** Cofactor loss identifies vulnerable clients; reservoir dysfunction changes metal availability; sensor activation establishes a regulatory response. Even then, the response may alter translation or protein turnover rather than measured RNA.

Route primary respiratory-chain defects to `m03_mt_energy`, general mitochondrial import failure to `m02_mt_import`, transferrin internalization defects to `m08_cargo_sorting` and receptor-signaling lesions to `m38_surface_signaling`.

## 2. Mitochondrial Fe–S synthesis and client delivery

### Common assembly machinery

`NFS1` mobilizes sulfur from cysteine in a complex supported by `LYRM4` and the acyl carrier protein `NDUFAB1`. `ISCU` provides the initial assembly scaffold, `FXN` promotes productive assembly, and the `FDXR`–`FDX2` electron-transfer system supplies reducing equivalents.

Consequential depletion at this stage can compromise both mitochondrial clients and the supply of sulfur-containing substrate required for extramitochondrial maturation. Iron import may continue despite defective incorporation, allowing mitochondrial iron accumulation to coexist with cytosolic iron-deficiency sensing.

Resolve three branches separately:

- **Assembly and redox adaptation:** consider `ISCU` and `GLRX2` UP when compensatory recruitment is supported. Resolve `FDXR` through its additional checkpoint regulation (§3).
- **Extramitochondrial client failure:** investigate nuclear replication and repair consequences when the lesion reaches cytosolic Fe–S assembly.
- **Mitochondrial metabolic limitation:** identify the affected respiratory and biosynthetic clients before extending into `m03_mt_energy` or `[MOD-ANAB]`. Loss of cluster synthesis does not directly establish depletion of mitochondrially encoded RNA.

A common assembly defect can propagate broadly through several client classes. Compensatory transcription of the remaining assembly machinery, however, is not a necessary consequence of reduced cluster production.

### Transfer, conversion and selective delivery

| Machinery | Principal restriction | Distinctive consequence |
|---|---|---|
| `GLRX5` and associated transfer machinery | Transfer of newly formed clusters to downstream acceptors | Can couple mitochondrial Fe–S insufficiency to disturbed iron sensing and heme synthesis |
| `ISCA1`, `ISCA2`, `IBA57` | Maturation of mitochondrial [4Fe–4S] proteins | Prioritize affected mitochondrial clients over a generalized Fe–S deficiency response |
| `NFU1`, `BOLA3` | Late delivery to selected clients, prominently including lipoyl synthase | Investigate a shared lipoylation-dependent metabolic bottleneck |
| Dedicated client-delivery factors | Maturation of a restricted metalloprotein or complex | Response breadth depends on the metabolic leverage of that client |

**Lipoyl synthase (`LIAS`)** requires Fe–S clusters to support protein lipoylation. A late delivery defect can consequently impair several lipoate-dependent enzyme systems. The resulting RNA response may reflect restricted oxidative carbon metabolism rather than increased iron acquisition. Do not transfer the nuclear replication response of cytosolic maturation defects unless extramitochondrial cluster supply is also compromised.

**`GLRX5` deficiency** can restrict erythroid heme synthesis at two distinct steps: increased iron-regulatory protein activity can inhibit `ALAS2` translation, while inadequate cluster supply can destabilize ferrochelatase. Neither mechanism requires repression of the corresponding enzyme transcript.

## 3. Mitochondrial export and cytosolic Fe–S assembly

### Identify the affected maturation branch

`ABCB7` supports export of a sulfur-containing substrate required by the cytosolic iron–sulfur assembly (CIA) system. Its function should not be equated with bulk iron export or presumed transport of intact mature clusters. Export failure can compromise cytosolic and nuclear clients while leaving considerable mitochondrial cluster-building capacity intact.

| CIA branch | Relevant machinery | Client implications |
|---|---|---|
| Early electron transfer and scaffold loading | `NDOR1`, `CIAPIN1`, `NUBP1`, `NUBP2`; trafficking contributions from `GLRX3`, `BOLA2` | Potentially affects several extramitochondrial client classes |
| Late recognition and delivery | `CIAO1`–`CIAO2B`–`MMS19` targeting machinery | Maturation of numerous cytosolic and nuclear Fe–S proteins, including DNA-metabolism clients |
| Specialized iron-regulatory targeting | `CIAO2A`-associated machinery | Can disproportionately affect cytosolic aconitase/IRP1 maturation and iron sensing |

Nuclear clients include `PRIM2`, replicative DNA polymerase machinery, `DNA2` and `ERCC2`. Loss of cluster occupancy can impair replication and repair without reducing the RNAs encoding these proteins. The more informative downstream RNA changes often concern **replication commitment and replication-coupled histone demand**.

### Recognize the compact export/CIA response

When export or shared CIA impairment produces selective replication withdrawal with limited metabolic remodeling, a compact response of roughly **40–90 detected changes** is plausible. This is a focal-to-moderate response pattern, not a pathway-wide size estimate. A specialized targeting defect may be much quieter; a shared dependency affecting multiple active client classes can propagate substantially further under Core §1.

| Direction | Priority candidates | Conditions |
|---|---|---|
| **UP** | `ISCU`, `GLRX2` | Compensatory cluster-supply and glutaredoxin-associated adaptation |
| **UP** | `FDXR`, `TP53I3`; potentially `ZMAT3` | Competent, engaged `[MOD-P53]` |
| **DOWN** | `MCM4`, `MCM3`, `SLBP`, `DCTPP1`, `NASP` | Reduced replication commitment, nucleotide handling and replication-coupled histone investment |
| **DOWN** | `STMN1`, `TUBA1B`, `TUBA1C` | Accompanying contraction of proliferation-associated structural expression |

The MCM proteins are **secondary readouts**, not direct Fe–S clients. Persistent S-phase occupancy can preserve replication-associated RNA despite impaired DNA synthesis. Resolve `[MOD-E2F-REP]` and `[MOD-G2M]` separately; the compact pattern does not require comprehensive mitotic repression. For the distinction between fork impairment and damage surveillance, see `m34_replisome` and `m35_genome_repair`.

With compatible archive support, a somewhat wider response can include `HNRNPF`, `HNRNPA3`, `HNRNPDL` and `RBM8A` DOWN alongside reduced proliferative and RNA-processing investment. Selective `COX11` or `MT-CO1` UP may accompany mitochondrial remodeling, but neither establishes generalized copper deficiency, uniform mitochondrial RNA induction or increased respiratory output.

### Arbitrate FDXR and checkpoint transfer

`FDXR` supplies electrons to mitochondrial ferredoxins and is also a p53-responsive gene. Its induction alongside `TP53I3` is particularly informative when independent checkpoint outputs support `[MOD-P53]`. Coordinated mitochondrial metabolic contraction can instead favor `FDXR` DOWN.

- **HepG2:** give the `FDXR`–`TP53I3` branch appreciable weight when a consequential export or maturation lesion engages surveillance.
- **K562:** remove the canonical p53 induction prior. Iron utilization and erythroid heme demand may provide stronger evidence of the responding branch.
- **HEK293T:** impaired p53 and RB control weakens transfer of coordinated checkpoint induction and replication withdrawal. Evaluate the two branches independently.

These distinctions concern checkpoint execution, not the underlying requirement for Fe–S cofactors.

## 4. Iron availability, sensing and storage

### IRP–IRE regulation: distinguish RNA stabilization from translation

Cluster-containing IRP1 (`ACO1`) functions as cytosolic aconitase. Loss of its [4Fe–4S] cluster can convert it into an iron-responsive element (IRE)-binding protein. IRP2 (`IREB2`) is regulated substantially through iron- and oxygen-sensitive protein turnover involving `FBXL5`. Neither route requires induction of the regulator's RNA.

**The location of the IRE determines which regulatory effect is visible in RNA abundance.**

| Regulated transcript | Effect of increased IRP binding | RNA prediction under sustained cytosolic iron restriction |
|---|---|---|
| `TFRC` | Stabilization through 3′-UTR IREs | **UP** when IRP-mediated stabilization dominates |
| `SLC11A2` | Stabilization of susceptible 3′-IRE-containing isoforms | **Conditional UP** according to isoform usage and competing transcriptional control |
| `FTH1`, `FTL` | Translational repression through 5′-UTR IREs | No obligatory RNA decrease |
| `ALAS2` | Translational repression in erythroid cells | No obligatory RNA decrease |
| `SLC40A1` | Translational repression of IRE-containing ferroportin transcripts | No obligatory RNA decrease; isoform and lineage dependent |
| `ACO2` | Translational regulation through a 5′ IRE | No obligatory RNA decrease |

During iron repletion, reduced IRP binding can favor `TFRC` RNA destabilization and **DOWN**. Ferritin synthesis can simultaneously increase through translational derepression without increased `FTH1` or `FTL` RNA.

Two exceptions matter particularly for Fe–S lesions:

1. **Loss of cluster assembly does not guarantee functional RNA-binding IRP1.** Some CIA lesions compromise maturation or stability of the protein itself. Assess residual IRP1 and IRP2 activity before assigning an iron-restriction response.
2. **Iron demand can fall while a compartment remains iron restricted.** Reduced proliferative or erythroid investment can oppose `TFRC` stabilization. Resolve the net RNA sign without treating receptor abundance as a measure of transferrin uptake efficiency.

### Storage, mobilization and delivery

| Lesion | Likely change in availability | Directional implication |
|---|---|---|
| Impaired `NCOA4`-dependent ferritin turnover | Iron retained in storage and unavailable to active clients | Functional iron restriction and `TFRC` stabilization become plausible |
| Loss of ferritin storage capacity | Exchangeable iron can initially increase | Test for iron-replete sensing or damaging oxidation rather than assuming iron starvation |
| Impaired `PCBP1`- or `PCBP2`-dependent chaperoning | Defective delivery to ferritin or particular enzymes | Identify the deprived destination; other iron pools may remain adequate |
| Impaired ferroportin-mediated efflux | Intracellular retention where export is appreciable | Iron-replete feedback becomes plausible in cells actively using the export route |

Increased labile iron raises susceptibility to iron-dependent oxidation. Recruitment of `[MOD-REDOX]` requires evidence that the resulting burden exceeds protective capacity. Transcriptional induction of ferritin can accompany that response, but isolated ferritin changes do not establish ferroptosis.

### Iron-dependent oxygen sensing

Oxygen-sensing prolyl hydroxylases require accessible ferrous iron, oxygen and 2-oxoglutarate. Restriction of their catalytic iron pool can stabilize HIF proteins without reduced ambient oxygen. These enzymes use **mononuclear iron, not an Fe–S cluster**.

Consider a coherent HIF response involving `NDRG1`, `P4HA1`, `EGLN1`, `VEGFA`, `SLC2A1` or `BNIP3L` only when hydroxylase substrate limitation and functional HIF signaling are credible. Mitochondrial iron redistribution after `ABCB7` or CIA impairment alone is insufficient.

## 5. Heme synthesis and utilization

### Locate the substrate deficit

Heme synthesis requires mitochondrial glycine and succinyl-CoA, porphyrin synthesis across mitochondrial and cytosolic compartments, and insertion of ferrous iron into protoporphyrin IX by ferrochelatase (`FECH`).

| Lesion | Proximal consequence |
|---|---|
| Restricted mitoferrin-dependent iron delivery | Less mitochondrial iron for ferrochelatase and other clients; cytosolic iron may remain available or increase |
| Restricted glycine or succinyl-CoA supply | Limited aminolevulinate synthesis despite potentially adequate iron |
| Porphyrin-pathway enzyme deficiency | Loss of downstream product with step-specific accumulation of upstream intermediates |
| `FECH` dysfunction | Failed terminal iron insertion; protoporphyrin IX can accumulate |
| Defective Fe–S maturation of ferrochelatase | Reduced functional enzyme abundance without obligatory `FECH` RNA repression |

Mammalian ferrochelatase contains a structural [2Fe–2S] cluster distinct from the ferrous substrate inserted into protoporphyrin IX. Defective cluster supply and defective iron delivery can therefore converge on low heme while producing different cytosolic iron-sensing states.

### Regulatory heme: ALAS1 versus HMOX1

Heme restrains the broadly expressed aminolevulinate synthase `ALAS1` through RNA-level feedback, mitochondrial precursor handling and protein turnover. It also regulates the transcriptional repressor BACH1.

| Regulatory heme state | Preferred RNA interpretation |
|---|---|
| **Low accessible heme** | Favor `ALAS1` **UP** when compensatory synthesis remains operative. BACH1 repression can persist; low heme alone does not support `HMOX1` induction. |
| **Excess accessible heme** | Relief of BACH1 repression favors `HMOX1` **UP** for heme disposal. Reinforced feedback can favor `ALAS1` **DOWN**. |
| **Oxidative injury accompanying either state** | An independently supported `[MOD-REDOX]` response can induce `HMOX1` even when regulatory heme is low. |

A porphyrin block can increase oxidative susceptibility without producing heme excess. Conversely, impaired heme degradation can increase available heme while restricting iron recycling. Resolve the heme and iron pools separately.

In hepatic cells, demand from expressed heme-dependent enzymes can make `ALAS1` feedback particularly informative. Compensatory entry into heme synthesis does not imply induction of the entire porphyrin pathway or its heme-consuming clients.

### Erythroid iron–heme coupling

In erythroid-lineage cells, `SLC25A37` supports high mitochondrial iron flux and `SLC25A38` contributes to mitochondrial glycine supply. The more broadly expressed mitoferrin `SLC25A28` can provide context-dependent buffering. In a heme-demanding reference such as K562, distinguish three regulatory layers:

1. **Iron restriction:** IRP binding limits translation of erythroid `ALAS2` through its 5′ IRE. Neither `ALAS2` RNA repression nor compensatory induction follows automatically.
2. **Heme restriction:** activation of HRI (`EIF2AK1`) can restrain globin translation and engage `[MOD-ISR]`. Assess sustained downstream transcription rather than inferring increased kinase RNA or a complete amino-acid starvation response.
3. **Altered erythroid investment:** coordinated decreases in `HBG1`, `HBG2`, `HBE1`, `AHSP`, `ALAS2` or `TFRC` require evidence of reduced erythroid differentiation or biosynthetic commitment. Globin protein production can fall while globin RNA remains abundant.

**`ALAS1` UP remains possible in an erythroid context**, particularly when metabolic substrate limitation lowers regulatory heme and the broadly expressed feedback route remains active. Do not substitute obligatory `ALAS2` induction for this response.

## 6. Metallothioneins and zinc-responsive transcription

### Buffer loss can change zinc availability in either direction

Metallothioneins bind exchangeable metals, particularly zinc and copper. Loss of an individual isoform can reduce binding capacity and raise regulatory zinc, or deplete a releasable reservoir and limit zinc delivery during demand. Other metallothioneins, transporters and intracellular sequestration can also preserve steady-state control.

Begin with a **focal, potentially near-empty response** for a buffered individual isoform. A sparse, strongly induction-biased response is possible without a universally transferable set of induced genes. Greater breadth requires evidence that the depleted isoform made a substantial contribution to an actively used metal pool.

### MTF1-dependent compensation

A sustained increase in regulatory zinc can activate `MTF1` at competent metal-response elements. Favor **`MT2A`, `MT1X`, `MT1E` and `SLC30A1` UP** where expressed and inducible. The metallothioneins restore binding capacity; `SLC30A1` promotes zinc export.

Loss of the **sensor** differs from loss of the **buffer**. Direct `MTF1` depletion can reduce basal or inducible expression of its active targets, whereas loss of a binding effector can increase their expression without changing `MTF1` RNA.

Apply these restrictions to individual isoforms:

- Physical proximity within the metallothionein cluster does not establish `MT1H` or `MT1F` repression.
- Presumed zinc excess alone is weak evidence for `SLC39A4` DOWN given its tissue distribution and substantial post-translational regulation.
- Reported growth-associated properties of an individual isoform do not determine `CDKN1A` direction.

Oxidation of metallothionein thiols can release zinc and recruit MTF1 alongside `[MOD-REDOX]`. Establish each branch independently. Increased vulnerability after buffer loss does not establish NRF2 activation; metallothionein induction alone does not establish oxidative injury, glutathione depletion or ferroptosis.

## 7. Specialized metal delivery and lineage restrictions

For a dedicated metallochaperone or carrier, identify the normal destination before inferring a change in the regulatory metal pool. Copper handling illustrates how **client deprivation and intracellular metal retention can coexist**.

| Machinery | Destination or function | Prediction boundary |
|---|---|---|
| `ATOX1` | Copper delivery to secretory-pathway copper ATPases | Selected cuproenzyme maturation can fail without whole-cell copper deprivation |
| `CCS` | Copper loading of `SOD1` | Reduced enzyme activity alone establishes neither `SOD1` RNA loss nor antioxidant transcription |
| `ATP7A`, `ATP7B` | Secretory-client metallation and copper efflux | Defects can restrict client delivery while increasing intracellular retention; hepatic `ATP7B` dependence requires retained hepatocyte-like copper handling |
| `CP`, `HEPH` | Copper-dependent ferroxidase support for iron export | Secondary iron retention is plausible only where the relevant ferroxidase and coupled export route are active |

Copper retention can recruit metallothionein transcription through a substantial buffering disturbance, including secondary zinc displacement. Loss of copper loading in one client does not by itself establish MTF1 activation or copper shortage in unrelated clients.

The same restriction applies to proteins specialized for erythroid mitochondrial iron delivery, intestinal metal absorption, hepatic export or differentiated secretion. Outside the relevant lineage, verify whether a conserved intracellular function or an expressed client remains. **Transfer the metal–client dependency, not the tissue label.**
