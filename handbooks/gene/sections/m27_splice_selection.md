# snRNP Biogenesis, Splice-Site Recognition and Exon Selection

## From particle availability to productive RNA

Early spliceosomal defects can limit the supply of functional small nuclear ribonucleoprotein particles (snRNPs), compromise recognition of thousands of introns or alter a restricted set of regulatory exons. The decisive question for gene-level prediction is **whether the altered processing decision changes the yield of stable, measurable RNA**.

Three quantities distinguish these lesions:

- **Effective particle supply.** Reduced snRNP assembly limits replenishment rather than immediately disabling mature particles. Existing reserves, particle turnover and demand for new assembly determine when recognition becomes limiting.
- **Recognition probability.** Splice sites compete through their sequence, neighboring branchpoints, regulatory motifs, RNA structure and transcriptional timing. Partial factor depletion preferentially exposes sites operating near their recognition threshold.
- **Productive transcript yield.** Exon skipping, intron retention or alternative splice-site use matters most for total abundance when it displaces a stable transcript with an unstable or incompletely processed product. Exchange between viable coding isoforms can have little gene-level effect.

| Limiting step | Response prior | Most informative discriminator |
|---|---|---|
| SMN/Gemin-dependent assembly | Silent/focal to moderate | Persistence of mature particles; additional scaffold functions |
| Partial U1 recognition or telescripting | Moderate, often DOWN-skewed | Premature intronic cleavage in susceptible long transcription units |
| Broad polypyrimidine-tract recognition | Broad, potentially balanced | Weak 3′ sites, failed exon definition and selective loss of other splicing regulators |
| Essential SF3 architecture | Broad to extreme | Disrupted branch-region recognition across many transcription units |
| Minor-spliceosome recognition | Moderate, often strongly DOWN-skewed | Restricted primary substrates with disproportionate growth consequences |
| Multifunctional growth-promoting SR protein | Broad, potentially UP-dominated | Regulatory exon changes combined with other RNA-control functions |
| Sequence-selective exon regulator | Moderate to extended, sometimes broader | Productive versus unproductive exon choice and paralog feedback |
| Accessory U2 recruitment or cochaperoning | Often silent/focal | Altered processing kinetics with preserved constitutive recognition |

These priors distinguish effective lesions, not fixed response sizes. In particular, the exceptional SF3B responses below are relevant to uncapped calibration under Core §1.

For defective snRNA 3′-end formation, see `m25_integrator`; for tri-snRNP integration, activation and catalysis, see `m28_splice_catalysis`. Use `m32_rna_fate` to resolve downstream degradation of aberrantly spliced products.

## SMN/Gemin-dependent snRNP biogenesis

### Assembly failure is a supply-side lesion

The Sm-class spliceosomal snRNAs acquire a heteroheptameric core containing `SNRPB`, `SNRPD1`–`SNRPD3`, `SNRPE`, `SNRPF` and `SNRPG`. PRMT5-associated machinery prepares Sm proteins for incorporation. SMN and `GEMIN2` organize assembly intermediates; `GEMIN5` participates in snRNA recognition, while additional Gemins support complex integrity and substrate transfer. Sm-ring completion enables subsequent maturation, nuclear accumulation and acquisition of particle-specific proteins.

Reduced assembly can leave substantial mature snRNP activity intact. A nearly unchanged transcriptome is therefore compatible with impaired biogenesis. Prolonged depletion or rapid proliferation can exhaust reserves, and individual particle species need not become limiting together. Minor-spliceosome particles can be particularly vulnerable without producing the substrate specificity of an isolated U11/U12 defect.

### Distinguish dedicated assembly factors from multifunctional scaffolds

For a **buffered assembly defect**, prioritize selective feedback such as `SNRPA1` and `RBM39` **UP**. Isolated `MAD2L1` and `DTYMK` decreases can accompany a modest growth effect without establishing broad `[MOD-G2M]` or `[MOD-E2F-REP]` contraction.

For **STRAP/UNRIP-associated dysfunction**, the interaction with `CSDE1` adds a cytoplasmic RNA-regulatory mechanism. Prioritize `PABPC1` **DOWN** where disruption of its autoregulatory control is supported, with possible `PPIE` **UP**. `DHFR` and `DDX18` decreases become more plausible when growth-supporting scaffold functions are also impaired. The `PABPC1` effect does not extend automatically to `PABPC4` or `EIF4G3`.

Two distinctions prevent overprediction:

- Assembly failure does not establish coordinated transcriptional replacement of Sm proteins, U1-specific proteins or SF3 components.
- SMN participation in U7 particle assembly does not by itself predict increased histone RNA. Resolve evidence for defective histone end formation through `m30_cleavage`.

## U1 recognition and telescripting

U1 snRNA base-pairs with the 5′ splice site. U1-specific proteins, including `SNRNP70`, `SNRPA` and `SNRPC`, support particle function and connect donor recognition to other processing decisions.

U1 engagement has two separable outputs:

1. **Donor recognition and exon definition.** Loss can redirect donor usage or cause exon skipping while transcription continues.
2. **Telescripting.** U1 suppresses premature cleavage and polyadenylation at susceptible intronic sites. Loss of protection can eliminate downstream transcript sequence even when the remaining splice sites are competent.

Telescripting vulnerability depends on the balance between available U1, accessible U1-binding sites and competing cleavage signals. Long transcription units present more opportunities for premature cleavage, but **length alone does not establish susceptibility**.

### Partial U1 impairment

For depletion of a U1-associated recognition protein with additional polyadenylation-control functions, favor a moderate, predominantly DOWN response over complete U1 inactivation.

Prioritize loss of full-length RNA from exceptionally long, expressed transcription units such as `FHIT`, `IMMP2L`, `WWOX` and `NAALADL2`. Reduced downstream relative to upstream exon coverage provides stronger evidence for premature cleavage than genomic length. Whether the truncated products contribute appreciably to measured gene-level RNA determines how strongly to favor DOWN.

Additional candidates for a compatible partial-U1 phenotype include:

| Direction | Candidates | Interpretation |
|---|---|---|
| **UP** | `PNISR` | Selective RNA-processing response |
| **DOWN** | `PRIM1`, `POLE2`, `TIPIN` | Limited replication-associated contraction |
| **DOWN** | `UTP14A`, `DIMT1`, `MRPS25`, `MRPL50`, `YBEY` | Reduced nucleolar or mitochondrial biosynthetic investment |
| **DOWN** | `HSPD1`, `HSPE1` | Coordinated mitochondrial chaperone loss, supported by shared promoter architecture |

`PRPF3` can decrease in this setting, unlike its induction in some severe recognition defects. Broad `RBM39`/`SON`/`SRRM1` feedback is not characteristic of partial U1 loss. Arbitrate `TRIAP1` against `[MOD-P53]` before assigning it to mitochondrial contraction.

## Branchpoint recognition and commitment to the 3′ splice site

### Initial recognition versus stable U2 engagement

The major intron's branch region, polypyrimidine tract and terminal AG contribute distinct recognition signals.

- `SF1` initially engages the branchpoint region.
- `U2AF2` binds the polypyrimidine tract.
- `U2AF1` contributes recognition of the terminal AG and neighboring sequence, particularly where other recognition signals are weak.
- U2 recruitment replaces the initial branchpoint-recognition arrangement with a U2 snRNA–branch-region duplex that leaves the branch adenosine bulged.
- SF3 complexes stabilize this configuration and organize adjacent intronic RNA into a functional prespliceosome.

In mammalian transcripts with long introns and short internal exons, recognition frequently begins **across the exon**. U2AF occupancy at the upstream acceptor and U1 occupancy at the downstream donor reinforce one another. A defective downstream donor can therefore cause failure of the upstream acceptor and skipping of the entire exon.

| Substrate architecture | Consequence of weakened recognition |
|---|---|
| Short or interrupted polypyrimidine tract | Greater dependence on cooperative U2AF binding and exon enhancers |
| Poorly matched or inaccessible branch region | Reduced U2 engagement; alternative branchpoint use where available |
| Multiple competing acceptors | Redistribution toward the site retaining the strongest combined recognition support |
| Weak acceptor paired with weak downstream donor | Increased risk of failed exon definition and exon skipping |
| Weak constitutive exon without a productive bypass | Increased risk of reduced mature RNA |
| Redundant branchpoints or viable alternative splice sites | Greater potential for isoform redistribution without abundance loss |

Strong polypyrimidine tracts can reduce dependence on AG-specific recognition. Branchpoint choice can also alter which downstream AGs are favored. Consequently, `U2AF1`, `U2AF2` and SF3 depletion need not select the same vulnerable introns.

**Do not substitute altered-specificity alleles for depletion evidence.** A `U2AF1` variant that changes nucleotide preference near the AG or an `SF3B1` variant that redirects branchpoint choice can produce a selective splice pattern quite different from reduced functional capacity.

### Broad polypyrimidine-tract recognition failure

A consequential `U2AF2`-like lesion can generate a broad, approximately balanced abundance response. Loss of productive recognition coexists with regulatory exon redistribution and selective adaptation.

`DDX46` **UP** is a useful early-U2-associated candidate. The accompanying RNA-processing response can be distinctly mixed:

| Direction | Candidate neighborhood |
|---|---|
| **UP** | `ARL6IP4`, `UBB`, `CDK2AP1`, `IMPDH2`, `MTHFD2` |
| **DOWN** | `U2SURP`, `SRSF2`, `PTBP1`, `SRRM1`, `SRSF6`, `RBM25`, `HNRNPA2B1` |
| **DOWN**, with reduced nuclear and nucleolar investment | `UTP20`, `RRP1`, `NOL9`, `KPNA2`, `CSE1L` |

Two polarity exceptions are particularly informative:

- **`SRRM1` and selected SR regulators can fall rather than compensate.**
- **`IMPDH2` and `MTHFD2` can rise despite replication repression.** Resolve these separately from the contraction of `[MOD-ANAB]`.

Where `[MOD-E2F-REP]` contracts, extend beyond its canonical anchors to supported replication and chromosome-maintenance responders such as `DCTPP1`, `RFC1`, `POLE4`, `SMC4` and `SMC3`. Assess `[MOD-G2M]` independently, including `CEP192`, `CDC16` and `ENSA` where co-regulated. In adherent cells, `ACTR3`, `ARPC4`, `FLNA` and `MYH10` can accompany structural contraction.

A checkpoint-responsive hepatic context can add selective `[MOD-P53]` outputs and `SHISA5` induction; `OS9` and `SELENOT` are additional candidates if secretory proteostasis is disturbed. Known splice switches in `CDKN1B` or `MDM4` do not by themselves establish lower total RNA.

### Accessory U2 recruitment

J-domain cochaperones and restricted recruitment assistants can alter the kinetics or fidelity of U2 engagement while preserving sufficient capacity for most constitutive introns. Favor a silent/focal response when this is the limiting defect.

Isolated `PPP1R15A` **UP** or `MDN1` **DOWN** can be more credible than widespread RNA-processing feedback. `PPP1R15A` alone does not establish `[MOD-ISR]`. The crucial distinction from an essential SF3 scaffold is whether the defect slows selected recruitment events or compromises the branch-recognition interface itself.

## SF3 complexes and widespread branch-region failure

SF3A supports mature U2 architecture and prespliceosome formation. SF3B surrounds the branch-region duplex and adjacent intronic RNA. The conformationally responsive HEAT-repeat scaffold of `SF3B1`, together with `PHF5A` and neighboring subunits, accommodates the bulged branch adenosine and constrains the RNA path. `SF3B3` and `SF3B5` help maintain this architecture; ATP-dependent remodeling involving `DDX46` supports stable U2 engagement.

A severe structural lesion can compromise constitutive branch regions as well as alternative exons. Alternative branchpoint use, cryptic acceptor selection and failed exon definition can all redistribute transcriptional input toward unproductive RNA. SF3B also participates in minor-spliceosome particles, but a shared SF3B defect is primarily a **widespread recognition failure**, not a selective minor-intron lesion.

### SF3B3 and SF3B5: exceptional HepG2 responses

The HepG2 training perturbations establish that disruption of the SF3B scaffold can reach the extreme end of the Replogle-Nadig response distribution.

| Knockdown | Differentially expressed genes | Infrequently responding genes within the response |
|---|---:|---:|
| `SF3B3` | 3,194 | 2,092 |
| `SF3B5` | 2,844 | 1,781 |

The two profiles had a cosine similarity of approximately **0.81**, compared with approximately 0.59 for each against `POLR2I` and 0.57–0.58 against `SART1`. Their agreement supports a substantial SF3B-associated response beyond the shared consequences of broadly impaired RNA production.

| Direction | Shared high-priority HepG2 responders |
|---|---|
| **UP** | **`AMMECR1L`**, `PRDM4`, `ZNF263` |
| **DOWN** | **`ZDHHC16`**, **`ZNF771`**, `SH3GLB2` |

**`AMMECR1L` induction and `ZDHHC16`/`ZNF771` repression** are empirical discriminators of this paired response. They are neither established direct branchpoint-dependent substrates on this evidence nor universal splicing markers.

Retain additional target-associated evidence rather than collapsing the pair into a single consensus:

| Knockdown | Additional UP candidates | Additional DOWN candidates |
|---|---|---|
| `SF3B3` | `CLP1`, `ZBTB41`, `RSBN1`, `FLCN`, `CMTR2`, `MTMR9`, `MCOLN1`, `ATG2A` | `B4GALT7`, `MIF4GD`, `TRIM14`, `CUL4B`, `CHMP6`, `PIGU`, `AGBL5`, `BPHL`, `VPS54` |
| `SF3B5` | `ZNF384`, `IKZF5`, `HUS1`, `ATXN3`, `NEK7`, `IGHMBP2`, `FBXO33`, `OTUD3`, `OSGIN2` | `CARNMT1`, `TXNDC11`, `TCTN3`, `TXNRD2`, `OTUD4`, `ARRB2`, `DRG2`, `FCHSD2`, `LPCAT1` |

The large number of infrequently responding genes makes a prediction confined to recurrent stress, proliferation and spliceosome-feedback markers particularly inadequate here. For closely matched effective lesions, recover the extended signed response from the archive, including less recurrent transcripts. Do not transfer the observed magnitude or membership wholesale to SF3A depletion, partial SF3B impairment, U2AF loss or accessory U2 recruitment defects.

### Severe recognition failure without a close subunit reference

When stable branch-region capture is broadly compromised, favor a DOWN skew from loss of productive maturation unless closer evidence supports another polarity. Distinguish three accompanying branches:

- **Selective RNA-processing adaptation, UP:** `RBM39`, `SAP18`, `PRPF3`, `RSRC2`, `RBM22`, `SON`, `SYF2`, `SF3B4`, `PRPF38B`, `PRPF39`, `ACIN1`, `SRRM1`, `CCNL1`. Supported extensions include `BCLAF1`, `BUD31`, `SMNDC1`, `SNW1`, `SREK1`, `SARNP` and `POLDIP3`. The U2AF-associated `SRRM1` reversal takes precedence where applicable.
- **Replication-associated contraction, DOWN:** prioritize `[MOD-E2F-REP]` over an assumption of uniform late-cycle withdrawal. Additional candidates include `PRIM1`, `LIG1`, `CENPS`, `PRKDC`, `RNASEH2C` and `NTHL1`.
- **Distributed biosynthetic losses, DOWN:** evaluate `[MOD-RIBO]` and `[MOD-ANAB]` by branch. `BOP1` loss can coexist with `TAF1D` induction. Where nuclear-encoded mitochondrial investment also contracts, consider `MRPS16`, `MRPS25`, `TIMMDC1`, `ATP5F1D`, `NDUFS7`, `NDUFV1`, `MTCH2`, `SLC25A11`, `CISD3` and `ATP5MC1`.

Mitochondrial maintenance loss does not establish compensatory induction of mitochondrial-genome transcripts. Neither cytosolic ribosomal-protein polarity nor `CBX5` direction follows reliably from the recognition defect alone.

## U11/U12 recognition and minor-intron dependence

The minor spliceosome recognizes U12-type introns through a preassembled U11/U12 di-snRNP. U11 recognizes the donor and U12 the branch region. Recognition of these signals is strongly coupled, their motifs are unusually constrained, and the conventional major-intron polypyrimidine tract is less central. **Terminal dinucleotides do not identify the intron class:** many U12-type introns have GT–AG genomic boundaries.

`RNPC3`, `SNRNP48`, `SNRNP35`, `SNRNP25` and `PDCD7` contribute to this specialized machinery. A single limiting minor intron can compromise an otherwise normally processed gene, including a gene important for proliferation or signaling. This permits substantial secondary effects despite a restricted primary substrate set.

### Directional consequences

Favor a moderate, often strongly DOWN-skewed response when minor recognition is selectively impaired.

- **Recurrent growth-associated decreases:** `CDC45`, `PRIM1`, `PCLAF`, `CDT1`, `HMMR`, with `MCMBP` as an additional candidate. These are not necessarily direct minor-intron substrates.
- **Reduced amino-acid transport:** `SLC3A2` and `SLC38A2` can decrease with growth demand, without compensatory `[MOD-ISR]` activation.
- **Selective sterol compensation:** `SQLE` and `MVD` can increase when sterol-homeostatic feedback is engaged.

For individual minor-intron-containing genes such as `LZTR1`, `RABGGTA`, `DCTN3`, `WDR41`, `CCDC84`, `VPS16`, `SLC35E2A` and `SLC35E2B`, require expression of the relevant isoform and evidence that impaired processing reduces measurable RNA. Retained precursor accumulation or alternative transcript production can attenuate the expected decrease.

A few replication-associated losses do not establish complete `[MOD-E2F-REP]` and `[MOD-G2M]` contraction. Nor does selective minor-particle impairment imply compensatory induction of the remaining U11/U12 components, major-spliceosome machinery or `CLK1`/`CLK4`.

## Sequence-selective exon choice

SR proteins, SR-like factors, hnRNPs and other RNA-binding regulators influence whether basal splice signals define a productive exon, an excluded region or an alternative splice configuration. Their effects depend on motif placement, competing RNA structures, cooperative partners and the timing of transcription.

An exonic enhancer can stabilize U1 or U2-associated recognition; a silencer can mask a splice signal. Intronic binding can promote or inhibit inclusion according to its position. Related paralogs can buffer some binding sites while leaving others sensitive. Consequently, the same regulator can activate one exon and repress another.

### Convert the splice decision into a gene-level sign

| Normal role of depleted regulator | Change after loss | Gene-level prediction |
|---|---|---|
| Promotes a required coding exon | Exon skipping | **DOWN** if the replacement product is unstable and no productive bypass exists |
| Promotes a poison exon | Poison-exon exclusion | **UP** if stable productive isoforms increase |
| Suppresses a cryptic or poison exon | Aberrant exon inclusion | **DOWN** if unstable products displace productive RNA |
| Selects between viable coding exons | Isoform exchange | Often little total RNA change |
| Maintains a productive mutually exclusive arrangement | Incompatible exon combination or loss of both alternatives | **DOWN** if viable transcript production fails |
| Promotes a weak donor or acceptor | Redistribution to a competing site | Depends on the stability and productivity of the replacement |
| Controls a regulatory exon in another splicing factor | Altered regulator abundance or isoform | Potential secondary effects across that factor's regulon |

For premature-termination products, establish whether nonsense-mediated decay is available and whether the isoform is susceptible (`m32_rna_fate`). Nuclear retention and degradation can produce a different measured outcome from cytoplasmic decay. A large change in exon inclusion is not itself a large change in gene-level abundance.

### Multifunctional SR proteins: SRSF1-like growth-associated regulation

Some SR proteins combine enhancer-dependent exon recognition with functions in genome protection, RNA turnover, translation and growth signaling. Their depletion can yield a **broad, UP-dominated response** despite loss of selected productive coding exons and reduced DNA replication.

Prioritize `SRRM2`, `SQSTM1` and `CPEB4` **UP** in a compatible SRSF1-like phenotype. `DAZAP1` and `HNRNPH1` **DOWN** help distinguish mixed RNA-network remodeling from uniform spliceosome compensation.

| Supported branch | Directional refinements |
|---|---|
| Checkpoint recruitment | Selective `[MOD-P53]` induction, potentially accompanied by `GDF15` UP |
| Replication and growth contraction | `[MOD-E2F-REP]` DOWN, with `LIG1`, `PRIM1`, `RFC1`, `CCND1` and `MTHFD1` as additional candidates |
| Recycling | `[MOD-STRESS-AUTO]` UP, including possible `GABARAP` and `ATP6V0D1` recruitment |
| Mitochondrial RNA maintenance | `MRPL10`, `MTRF1L`, `HSD17B10`, `REXO2` UP |
| Epithelial MAPK feedback | `IER3`, `DUSP4`, `JUNB`, `AREG` UP where signaling remains active |
| RNA processing and biosynthetic investment | `PPIH`, `THRAP3`, `PTBP1`, `SRSF2`, `HNRNPH3`, `RRP1`, `H4C3`, `NAP1L1` DOWN |

The mitochondrial increases distinguish this phenotype from the mitochondrial maintenance losses accompanying some severe general-recognition defects. Recycling induction does not require `[MOD-ISR]`, and persistent KRAS or PI3K signaling can sustain metabolic investment despite checkpoint activation. Do not replace this pattern with generic `RBM39`/`SON` feedback.

### TRA2-family paralog feedback

TRA2-family SR-like factors promote inclusion of selected enhancer-rich exons, including regulatory exons that direct transcripts toward unproductive processing.

For `TRA2B` depletion, **`TRA2A` UP** is a strong mechanistic candidate where reduced poison-exon inclusion increases productive `TRA2A` RNA. In contrast, **`NASP` DOWN** is plausible when loss of productive alternative-exon recognition coincides with reduced proliferative demand.

Expect a bidirectional response that can extend beyond the directly regulated exons. Where late-cycle investment contracts, evaluate `[MOD-G2M]` with particular attention to `SPC25`, `BUB1`, `HMMR` and `DLGAP5`, plus `KNTC1` and `CNTRL`. `LYAR` and `NOC2L` can also decrease. Resolve possible `DDIT4` and `PHGDH` induction through their distinct stress and metabolic controls in Core §5.2.

Paralog induction does not guarantee rescue. Differences in binding preference, concentration and cooperative partners can preserve a subset of constitutive processing events while leaving important coding exons vulnerable.

### ZFR and productive macrohistone processing

`ZFR`-associated regulation of `MACROH2A1` illustrates the difference between selecting an isoform and maintaining a productive mutually exclusive exon arrangement.

Prioritize **`MACROH2A1` DOWN** when loss of regulation compromises viable macrohistone transcript production. Merely exchanging the macroH2A1.1 and macroH2A1.2 coding isoforms does not justify a gene-level decrease.

A compatible response is moderate and DOWN-heavy, with selective `RBM25` and `HNRNPH3` **UP**. Additional decreases can include:

- `DAZAP1`, `HNRNPDL` — RNA-regulatory network changes.
- `TK1`, `MCM8`, `PRIM2` — reduced replication-associated investment.
- `FANCA`, `RAD18`, `MRE11`, `SLF2` — selected genome-maintenance functions.
- `ETV5`, `DUSP6` — attenuation of MAPK-associated expression in a compatible KRAS-active epithelial context.

A role for ZFR in interferon restraint does not establish an active interferon-inducing stimulus. Likewise, a specific macrohistone processing defect does not establish global chromatin repression.

## Distinguishing overlapping recognition phenotypes

Replication-associated decreases such as `CDC45`, `PRIM1`, `TYMS` and `GINS2` recur across early spliceosomal lesions. They help establish propagation into a growth response but poorly distinguish the interrupted step. Give greater diagnostic weight to the following contrasts:

| Observation | Mechanism favored |
|---|---|
| Preserved constitutive processing despite reduced new particle assembly | Buffered SMN/Gemin-dependent supply defect |
| Selective downstream sequence loss in long, expressed transcription units | U1 telescripting failure |
| `DDX46` UP with `SRRM1` and selected SR regulators DOWN | Broad early 3′-site recognition impairment |
| Shared `AMMECR1L` UP and `ZDHHC16`/`ZNF771` DOWN in a closely matched HepG2 response | SF3B3/SF3B5-associated scaffold failure |
| Selective U12-type intron processing failure with secondary replication losses | Minor-spliceosome recognition defect |
| `TRA2A` UP through reduced poison-exon inclusion | TRA2-family cross-regulation |
| Loss of productive `MACROH2A1` processing | ZFR-associated exon-selection failure |

The most informative direction often belongs to the transcript whose **processing fate** changes, not the transcript most strongly associated with reduced proliferation. Preserve that distinction when extending an early-recognition prediction into its secondary cellular response.
