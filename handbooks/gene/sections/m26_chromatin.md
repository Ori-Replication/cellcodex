# Chromatin Remodeling, Histone Modification and Chromatin Coactivation

Chromatin regulators determine which DNA substrates remain accessible, how nucleosomes are positioned and which regulatory complexes can sustain transcription. Their depletion can simultaneously reduce expression at actively maintained promoters, release restraint at other loci and impair access to replication substrates.

**Predict breadth from the distribution of chromatin dependence and polarity from the regulatory state maintained at each locus.** Loss of constitutive promoter acetylation can depress hundreds of otherwise unrelated housekeeping transcripts. Loss of an accessory recruitment interface can spare most of the transcriptome. A bifunctional scaffold can generate extensive induction and repression without generalized transcriptional failure.

## 1. Identify the chromatin dependency

| Perturbed operation | Limiting consequence | Characteristic response architecture |
|---|---|---|
| Replication-coupled ATP-dependent remodeling | Impaired chromatin organization at replication and growth-associated substrates | Moderate to extended, DOWN-biased across replication, RNA metabolism and biosynthesis |
| Constitutive NSL promoter acetylation | Distributed loss of permissive promoter chromatin | Broad, overwhelmingly DOWN, including infrequent housekeeping responders |
| Accessory TIP60/MRG-family recruitment | Selective loss or redistribution of chromatin-complex activity | Focal to moderate, mixed or UP-dominant |
| Activator-dependent SAGA scaffolding | Reduced coactivation at selected responsive loci | Focal, DOWN-biased when alternative coactivation remains available |
| Menin-dependent chromatin regulation | Loss of both activating and restraining interactions | Potentially extensive, with strongly locus-specific opposing directions |

Distinguish **catalysis, structural integrity and recruitment**. Loss of a targeting interface need not eliminate the corresponding histone modification genome-wide. Conversely, depletion of a shared catalytic or structural component can disrupt several complexes with different substrate distributions.

For histone-modifying machinery, resolve the maintained state before assigning a sign:

- **Activating acetylation:** Favor DOWN at promoters or enhancers requiring continuous acetylation-dependent accessibility or reader recruitment.
- **Activating methylation:** Loss of H3K4-associated machinery favors DOWN at dependent active or developmentally maintained loci. Alternative methyltransferases and recruitment routes can preserve other marked loci.
- **Repressive methylation:** Loss of H3K27- or H3K9-associated repression favors UP only where activating inputs are available. Persistent DNA methylation or alternative repressive mechanisms can prevent derepression.
- **Deacetylation and demethylation:** Resolve the actual substrate and complex. An eraser can remove an activating or repressive mark, sustain an active regulatory cycle, or provide a structural function independent of catalysis.

The predictive unit is the **dependent locus class**, not every gene bearing a particular histone mark. Increased accessibility alone does not establish transcriptional induction.

For general preinitiation-complex or Mediator defects, use `m23_pol_ii`; for FACT-mediated nucleosome traversal, use `m24_elongation`. Sequence-specific activator and repressor regulons belong to `m39_transcription_factors`.

## 2. ATP-dependent remodeling at replication and growth-associated chromatin

ATP-dependent remodelers reposition nucleosomes, regulate spacing, displace histones or exchange histone variants. Determine whether the relevant activity maintains accessible chromatin, enforces restrictive positioning or reorganizes nucleosomes during DNA replication.

For a remodeler with **coupled replication and growth-chromatin functions**, a useful reference pattern is approximately **200–350 DEGs with a moderate DOWN bias**. Its distinguishing feature is coordinated loss across selected replication, nucleolar, RNA-processing, translation and mitochondrial functions rather than complete cell-cycle withdrawal.

| Dependency | Priority DOWN candidates |
|---|---|
| Growth and nucleolar activity | `MYC`, `NOLC1`, `DKC1`, `PAK1IP1` |
| Replication and chromosome maintenance | `MCM2`, `PRIM1`, `POLE2`, `CDC34`, `CENPA`, `CENPX`, `MND1` |
| Cytosolic translation | `RPS24`, `RPS17`, `RPL22`, `RPL21`, `RPL7A`, `RPL7L1`, `EEF1G`, `EIF2B5` |
| RNA maturation and modification | `EXOSC8`, `SNRNP40`, `DDX23`, `LSM7`, `LSM4`, `PPIL1`, `CCNL2`, `MTREX`, `GTF3C6`, `TYW3`, `URM1` |
| Biosynthetic support | `PAICS`, `TFRC`, `SLC19A1` |
| Mitochondrial translation and import | `MRPS27`, `MRPL42`, `MRPL50`, `MRPL40`, `MRPL22`, `PMPCB`, `TIMM22`, `TOMM7` |
| Respiratory and metabolic maintenance | `NDUFA6`, `NDUFS4`, `NDUFC1`, `SDHB`, `TMEM242`, `ISCU`, `SUCLG2` |

The narrower positive component favors **`RPL22L1`, `MT1X` and `MT2A` UP**, with `TXNDC17` and `GSTO1` as additional candidates when supported by comparable perturbations.

**`RPL22` DOWN / `RPL22L1` UP is a particularly informative exception.** Reduced RPL22 availability can relieve negative regulation of its paralog, favoring `RPL22L1` induction despite contraction elsewhere in `[MOD-RIBO]`. Do not transfer `RPL22L1` repression from unrelated transcriptional defects into this pattern.

Several boundaries distinguish this response from adjacent mechanisms:

- Reduced `MYC` supports selective biosynthetic contraction without establishing comprehensive `[MOD-E2F-REP]` or `[MOD-ANAB]` repression.
- Restricted replication-substrate access does not establish RNA induction of `RAD50`, `TOPBP1`, `RFC2` or `ERCC1`. Separate chromatin accessibility from direct fork execution (`m34_replisome`) and damage surveillance (`m35_genome_repair`).
- The metallothionein-positive neighborhood is context-specific. Require a compatible metal-handling response or matched empirical evidence before transferring it; do not expand automatically into `[MOD-REDOX]`.

For a predominantly **enhancer-directed remodeler**, instead identify the active enhancer landscape, alternative remodeling complexes and loci normally constrained by nucleosome positioning. The replication-associated neighborhood above is not a general ATPase-depletion signature.

## 3. NSL–KAT8: distributed failure of constitutive promoter support

The nonspecific lethal complex supports transcription at a wide distribution of constitutively active promoters. NSL-associated KAT8 activity promotes H4K5/H4K8 acetylation, distinct from the predominantly H4K16-directed activity of KAT8 in other complex contexts. Establish which complex loses function before transferring an NSL response.

Consequential loss of an indispensable NSL promoter-support interface can produce an **overwhelmingly DOWN-biased cascade of roughly 700–1,200+ DEGs**. The defining feature is extensive repression of ordinary maintenance genes across unrelated cellular systems, including many infrequent responders to other perturbations. Recover this distributed component even when canonical stress and proliferation modules are weak.

**Priority DOWN:** `DCTPP1`, `RPA3`, `DDX39A`, `HNRNPDL`, `MYBBP1A`, `NDUFB8`, `MRPS21`, `MRPL36`, `HSPD1`, `HSPA8`, `IFT20`, `IFT57`, `STX17`.

Their joint decline is more informative for this mechanism than a conventional proliferation signature.

### Distributed negative component

| Promoter-dependent neighborhood | Additional DOWN candidates |
|---|---|
| Mitochondrial ribosome and RNA maintenance | `MRPL55`, `MRPL33`, `RPUSD3` |
| Mitochondrial protein homeostasis, membrane organization and metabolism | `COX16`, `TRAP1`, `CCDC51`, `TMEM160`, `NME4`, `CHCHD6`, `BOLA3`, `SLC25A4`, `ROMO1`, `HCCS`, `HADH` |
| RNA processing and nucleolar maintenance | `PRPF31`, `SF3B5`, `ESS2`, `POP7`, `WDR46`, `NHP2`, `NOP16`, `PIN4`, `USB1`, `THOC6`, `PPM1G` |
| Transcriptional and chromatin machinery | `POLR2G`, `POLR3G`, `TAF11`, `ZNHIT1`, `CBX1`, `RNF20`, `DNTTIP1` |
| Endosomal, Golgi and vesicle trafficking | `COMMD2`, `COMMD9`, `COMMD8`, `AP2S1`, `ARF5`, `GCC2`, `KDELR1`, `SLC35B4`, `STX10`, `EXOC3`, `VPS41`, `DEF8`, `STARD3NL`, `SCOC` |
| Genome and cellular maintenance | `NABP2`, `MPG`, `UBE2T`, `RTF2`, `TUBGCP2`, `CCDC124`, `HSPH1` |
| Metabolic and protein-processing support | `PMVK`, `PGGT1B`, `AHCY`, `DTD1`, `NT5C3B` |
| Stress-responsive machinery | `EIF2AK2`, `PRKRA`, `NQO1`, `HERPUD1` |

These neighborhoods identify candidates for recovering the extended promoter-dependent response, not independently activated organelle or stress pathways. Expand through compatible NSL perturbations rather than completing each downstream functional annotation.

### Positive exceptions and sign conflicts

The smaller positive component favors **`SQSTM1`, `SLC3A2`, `FTL` and `BTG1` UP**. Additional possible increases include `RPS15`, `RPL13`, `RPS24`, `SNRPA1`, `PRPF39`, `NFKBIA`, `PHGDH`, `NUSAP1` and `STMN1`. Distinguish genuine compensation from relative preservation during widespread promoter failure using Core §5.3.

| Mixed response | Interpretation |
|---|---|
| `HSPD1`, `HSPA8`, `TRAP1`, `HSPH1` DOWN | Loss of maintenance investment can dominate despite impaired protein homeostasis; do not substitute `[MOD-CYTO-FOLD]` induction. |
| `SQSTM1` UP / `STX17` DOWN | Cargo-adaptor expression and autophagosome-fusion machinery diverge. Neither increased flux nor comprehensive `[MOD-STRESS-AUTO]` recruitment follows. |
| `NQO1`, `HERPUD1` DOWN | Stress-responsive promoters can themselves lose support. Independent evidence is required for `[MOD-REDOX]` or `[MOD-ER-UPR]` expansion. |
| `RPA3`, `DCTPP1` DOWN with possible `NUSAP1`, `STMN1` UP | Distributed promoter failure need not entail coordinated S-phase and mitotic withdrawal. |
| `IFT20`, `IFT57` DOWN | Selective maintenance losses do not require `IFT88` repression or wholesale ciliogenesis failure. |

The broad negative component should survive even if `[MOD-E2F-REP]`, `[MOD-G2M]`, `[MOD-RIBO]` and `[MOD-ISR]` receive little independent support. This is a chromatin-dependent housekeeping phenotype, not a requirement to recruit every major secondary module.

## 4. Accessory acetyltransferase-complex interfaces

### TIP60/MRG-family organization: selective recruitment loss

TIP60-associated complexes couple histone acetylation to chromatin recognition, nucleosome organization and histone-variant dynamics. MRG-family proteins can contribute to more than one regulatory complex. Loss of an accessory interface may redistribute chromatin support while leaving substantial catalytic activity intact.

For a buffered accessory lesion, favor a **mixed, potentially UP-dominant response of roughly 40–100 DEGs**.

- **DOWN:** `CDK6`, with `SCD` as a secondary metabolic candidate.
- **UP:** `BTG1`, `TSC22D1`, with `PHGDH` as an additional candidate.
- **Positive replication exceptions:** `MCM3` and `PCNA` can increase rather than decline.

`CDK6` repression alone is insufficient to establish G1 withdrawal. In K562, persistent BCR::ABL1-driven proliferative signaling and impaired canonical p53 control make it particularly important to preserve evidence of continued replication-associated transcription.

The distributed NSL housekeeping losses are not a default consequence of altered acetyltransferase recruitment. Conversely, the limited response of an accessory MRG-family interface should not constrain predictions for an indispensable TIP60 catalytic or structural component.

### SAGA structural coactivation: restricted mitogen-responsive losses

SAGA integrates activator recruitment, histone acetylation, histone deubiquitination and structural coactivation. Its modular organization and overlapping coactivator support can preserve constitutive transcription after disruption of a particular scaffold interface.

For a buffered structural defect, favor a **focal, DOWN-biased response of roughly 10–50 DEGs**. In a KRAS–ERK-driven epithelial context, prioritize **`FOSL1` and `CCND1` DOWN**, with `H2AC12` as a lower-confidence additional loss. These loci can require sustained chromatin coactivation even when upstream mitogenic signaling remains active.

Where the affected structural protein also participates in ATG9 trafficking, consider **`GABARAPL2` UP** as a separable, interface-specific consequence. Do not extrapolate from this observation to `GABARAPL1`, `SQSTM1` or generalized autophagy induction.

In HCT116, persistent KRAS/WNT inputs can preserve `MYC` despite selective `CCND1` loss. Establish actual checkpoint engagement or proliferative withdrawal before extending this focal response into `[MOD-P53]`, `[MOD-E2F-REP]` or `[MOD-G2M]`.

## 5. Menin-dependent chromatin regulation: simultaneous loss of activation and restraint

`MEN1` encodes menin, a chromatin-associated scaffold rather than a histone-modifying enzyme. Menin supports recruitment and stabilization of KMT2A/KMT2B-containing H3K4 methylation machinery at selected loci and participates in other regulatory interactions capable of restraining transcription.

Menin depletion can therefore produce three concurrent effects:

1. **DOWN at positively maintained loci** that depend on menin-associated chromatin activation.
2. **UP at formerly constrained loci** or loci gaining access to alternative cofactors.
3. **Secondary bidirectional changes** as altered regulatory and signaling proteins reshape transcriptional competence.

Neither the loss of activating methylation machinery nor the tumor-suppressor classification of menin establishes a uniform expression direction.

### HEK293T training reference: extensive locus-specific redistribution

The HEK293T `MEN1` perturbation produced approximately **375 DEGs**, with prominent contributions from infrequently responsive genes. Preserve the distinctive induced component alongside selected losses rather than approximating the response with general transcriptional impairment or replication stress.

| Direction | Priority loci | Additional context-specific outputs |
|---|---|---|
| **UP** | `CPT1C`, `IGFBP5`, `TMSB15A`, `NEFL`, `FGF13`, `GYPC` | `TUBB2B`, `SIGIRR`, `NRGN`, `GSTP1`, `IFITM1`, `F12` |
| **DOWN** | `POU6F2`, `CDKN2C`, `SUSD5`, `VAV3`, `ELOVL2`, `ALDH1A2` | `KCNG3`, `MAP7D2`, `DDAH1`, `ABCB1`, `HERC5`, `GXYLT2` |

**`CDKN2C` DOWN is a mechanistically important anchor.** Its product, p18, inhibits CDK4/6. Reduced expression is compatible with loss of menin-dependent support for an active cell-cycle inhibitory locus. Preserve this sign rather than inferring inhibitor induction from chromatin dysfunction. Loss of `CDKN2C` alone also does not establish accelerated cycling.

The positive component is equally important. **`CPT1C`, `IGFBP5` and `TMSB15A` UP** accompany induction of neuronal- or cytoskeleton-associated loci including `NEFL`, `FGF13`, `TUBB2B` and `NRGN`. Concurrent repression of `POU6F2`, `KCNG3` and `MAP7D2` argues against interpreting the response as uniform neuronal differentiation.

Other mixed pairs constrain pathway expansion:

- **`IFITM1` UP / `HERC5` DOWN:** insufficient evidence for coordinated interferon activation.
- **`GSTP1` UP / `ABCB1` DOWN:** inconsistent with a simple xenobiotic-resistance program.
- **`CPT1C` UP / `ELOVL2` DOWN:** selective metabolic changes rather than generalized lipid remodeling.
- **`IGFBP5` UP / `CDKN2C` DOWN:** growth-associated loci need not follow a common arrest or proliferation state.

These are empirical response loci, not necessarily direct menin-binding targets. Across cellular contexts, transfer the dependence on local partner availability and baseline chromatin state more readily than the complete HEK293T roster. A KMT2-associated developmental regulon, leukemia-associated HOX program or endocrine tumor-suppressor phenotype requires its own expressed regulatory context.

## 6. Choosing the correct response architecture

When chromatin perturbations share individual responders, use their **co-occurring directional pattern** to distinguish the underlying dependency.

| Discriminating combination | Favored interpretation |
|---|---|
| `MYC`, `NOLC1`, `PRIM1`, `RPL22` DOWN; `RPL22L1` UP | Replication-coupled remodeling failure with selective paralog compensation |
| `IFT20`, `IFT57`, `STX17`, `HSPA8`, `HSPD1` and diverse trafficking and mitochondrial transcripts DOWN | Distributed constitutive promoter-support failure |
| `CDK6` DOWN; `BTG1`, `TSC22D1` UP with retained or increased replication transcripts | Selective accessory TIP60/MRG-family interface loss |
| `FOSL1`, `CCND1` DOWN with preserved bulk biosynthetic expression | Restricted SAGA-dependent coactivation loss |
| `CPT1C`, `IGFBP5`, `TMSB15A`, `NEFL` UP; `CDKN2C`, `POU6F2` DOWN in HEK293T | Menin-dependent redistribution of locus-specific transcription |

The response sizes above describe particular mechanistic regimes, not limits on other complex members. Apply Core §1 to calibrate detectable breadth and Core §2 to select comparisons at the same catalytic, structural or recruitment interface.

**Expand across genes sharing the affected chromatin dependency, not across every gene sharing a downstream annotation.** Constitutive promoter failure warrants unusually deep housekeeping coverage; recruitment-interface loss warrants selectivity; bifunctional scaffold depletion requires explicit preservation of opposing locus-specific directions.
