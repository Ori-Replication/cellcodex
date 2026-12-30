# Promoter Pausing, Productive Elongation and FACT

## Identify the limiting step between initiation and transcript completion

An initiated RNA polymerase II (Pol II) is not yet a committed source of full-length RNA. It must establish a stable early elongation complex, escape promoter-proximal pausing, acquire processivity and traverse successive nucleosomes while maintaining an environment compatible with RNA maturation.

The decisive distinction is between **polymerase residence time, productive flux and probability of completion**. For a gene \(g\), approximate the rate of full-length transcript production as

\[
J_g \approx I_g\,p_{\mathrm{escape},g}\,p_{\mathrm{complete},g},
\]

where \(I_g\) is the arrival rate of early transcription complexes, \(p_{\mathrm{escape},g}\) is their probability of entering productive elongation, and \(p_{\mathrm{complete},g}\) is their conditional probability of completing the transcription unit.

This distinction resolves several otherwise misleading observations:

- **Loss of pausing need not increase output.** Removing a restraint can facilitate escape or destabilize the early complex required for productive transcription.
- **Increased Pol II occupancy need not indicate increased synthesis.** Slower transit increases residence time even when productive flux falls.
- **Reduced velocity is not equivalent to reduced processivity.** Delayed completion and irreversible failure impose different penalties on transcript production.
- **Gene length is a susceptibility modifier, not a directional rule.** Long transcription units encounter more opportunities for arrest, but transcriptional demand, nucleosome organization, cofactor dependence and RNA turnover can outweigh length.

Use the following distinctions to select archive neighbors and establish a working scale under Core §1. The response patterns describe informative training phenotypes, not fixed properties of every complex member.

| Limiting function | Characteristic response | Most discriminating RNA evidence |
|---|---|---|
| NELF-dependent pause stabilization | Moderate, bidirectional | Selective immediate-early induction alongside housekeeping losses |
| DSIF-dependent productive transit | Moderate, often DOWN-biased | Preferential loss of structural cytosolic ribosomal transcripts |
| Elongation-rate facilitation | Moderate to extended, often strongly DOWN-biased | Replication and nucleotide-demand contraction with comparatively limited housekeeping loss |
| Structural PAF1-complex integrity | Potentially broad to extreme, predominantly DOWN | Distributed loss of RNA-processing, nucleolar, anabolic and mitochondrial-support transcripts |
| FACT-dependent nucleosome transit | Potentially broad to extreme, strongly DOWN-biased | MYC-associated biosynthetic and replication contraction with mixed structural ribosomal polarity |

Consequential PAF1C and FACT lesions can support **1,000–1,900+ detectable changes** in compatible training conditions. Conversely, partial depletion of an accessory elongation factor can remain focal. Distinguish disruption of a shared structural interface from loss of one recruitment or regulatory interaction.

Route preinitiation and Mediator defects to `m23_pol_ii`, Integrator-dependent attenuation to `m25_integrator`, independent chromatin remodeling to `m26_chromatin` and cleavage-coupled termination to `m30_cleavage`.

## The promoter-proximal checkpoint: NELF versus DSIF

Shortly after initiation, Pol II encounters a promoter-proximal checkpoint stabilized by negative elongation factor (NELF) and DRB sensitivity-inducing factor (DSIF). The paused complex preserves an early transcription-competent population while productive elongation properties are acquired.

P-TEFb, containing CDK9 and a cyclin T partner, phosphorylates components of this machinery. Phosphorylation promotes NELF dissociation and converts DSIF into a positive elongation factor that remains associated with transcribing Pol II.

**NELF loss destabilizes the checkpoint; DSIF loss compromises both the checkpoint and the downstream elongation complex.** Their shared promoter occupancy is therefore a poor basis for transferring complete responses.

### NELF loss: selective derepression and loss of promoter competence

The NELF complex comprises `NELFA`, `NELFB`, `NELFCD` and the RNA-binding subunit `NELFE`. Its disruption creates two competing effects:

1. **Relief of a rate-limiting pause.** Where early complexes remain competent, reduced pause stability can increase productive escape and RNA output.
2. **Loss of a productive paused reservoir.** Where persistent early occupancy supports promoter competence, destabilization can impair productive entry or shift arrest to a downstream nucleosomal barrier.

The characteristic mixed response combines a restricted induction cohort with losses among growth-supporting and constitutive transcripts.

| Branch | Preferred direction and responders |
|---|---|
| Immediate-early and adaptive transcription | **UP:** `JUND`, `IER2`, `IER3`, `BTG1` |
| Selective trafficking and RNA regulation | **UP:** `CD63`, `CPEB4`, `RAB11FIP1`, `ATP6AP2`, `COPE`, `SEC23B` |
| Selective iron and stress-associated readouts | **UP:** `FTL`; conditional `NFE2L2`, `FDXR` |
| Growth and metabolism | **DOWN:** `ODC1`, `PHGDH`, `IMPDH2` |
| Translation and protein maintenance | **DOWN:** `RPS2`, `RPL11`, `RPL12`, `RPL23`, `RPL22L1`, `PABPC1`, `EIF4B`, `HSPA8` |
| Additional RNA and translation support | **DOWN:** `RRP9`, `TMA16`, `EIF2A` where supported |

The coexistence of `JUND`/`IER` induction with `ODC1` and translation-factor repression is more informative than a uniform shift of growth-responsive genes. `ODC1` loss does not require `MYC` loss, and these selective decreases need not extend into `[MOD-E2F-REP]` or `[MOD-G2M]`.

Likewise, `FTL` can rise without `FTH1` or `HMOX1`. A supported `FDXR` increase can occur outside canonical p53 activation; it is not sufficient evidence for `[MOD-P53]`. The restricted induction cohort does not establish comprehensive AP-1, recycling or `[MOD-REDOX]` activation.

**Replication-dependent histones are a processing exception.** NELF contributes to the organization and processing of these transcripts. Aberrant 3′ ends or acquisition of poly(A) tails can alter capture without a corresponding increase in correctly processed histone RNA. Require gene-level evidence before predicting coordinated histone induction, even in poly(A)-capture assays.

### DSIF loss: positive elongation support becomes limiting

DSIF consists of `SUPT4H1` and `SUPT5H`, the mammalian SPT4–SPT5 heterodimer. SUPT5H contacts Pol II and the nucleic acids of the elongation complex. After pause release, phosphorylated SUPT5H stabilizes productive transit and recruits additional elongation-associated machinery.

Loss of this interface can weaken pausing, but impaired productive transit can outweigh derepression. In the moderate DSIF-like training phenotype, the most informative feature is **structural cytosolic ribosomal RNA loss disproportionate to nucleolar machinery loss**.

| Cohort | Higher-priority DOWN | Additional DOWN |
|---|---|---|
| Large-subunit proteins | `RPL22L1`, `RPL12`, `RPL9`, `RPL21`, `RPL37A`, `RPL6`, `RPL13`, `RPL37`, `RPL5` | `RPL18A`, `RPL19`, `RPL36A` |
| Small-subunit proteins | `RPS18`, `RPS6`, `RPS7` | `RPS17` |
| Nucleotide and metabolic support | `PAICS` | `CTPS1`, `ENO1` |
| RNA and translation machinery | — | `SNRPD1`, `SNRPD2`, `EIF4A1`, `CNBP` |
| Proliferation-associated maintenance | — | `CHAF1B`, `SPC24`, `AURKA`, `PTMA` |

Resolve the structural branch of `[MOD-RIBO]` separately from ribosome assembly. The DSIF-associated `RPS18`/`RPS6`/`RPL9`/`RPL21` neighborhood is particularly useful for distinguishing this phenotype from NELF loss. `RPL12` and `RPL22L1` are shared vulnerabilities.

The positive arm is narrower: favor `BTG1` and `CPEB4` **UP**, with selective `MT-CYB` enrichment where supported. In an erythroid-competent state, `SLC25A37` and `BNIP3L` can also increase.

Do not inherit the NELF-associated `JUND`/`IER2`/`IER3` response, trafficking induction or `PABPC1`/`EIF4B` repression solely from the shared checkpoint mechanism. Conversely, an independently supported severe loss of the productive DSIF interface can extend well beyond the moderate reference phenotype.

## Elongation velocity, arrest recovery and time-sensitive transcription

ELL-family factors reduce transient Pol II pausing. Super-elongation complexes couple elongation facilitation to P-TEFb through AFF-family scaffolds and associated partners. TFIIS-family proteins instead facilitate recovery of backtracked polymerases by stimulating nascent-RNA cleavage within the Pol II active center.

These functions converge on productive transit but impose different kinetic constraints. For a transcription unit of length \(L\),

\[
T_{\mathrm{transit}} \approx \int_0^L \frac{dx}{v(x)},
\qquad
p_{\mathrm{complete}} \approx \exp\left[-\int_0^L h(x)\,dx\right],
\]

where \(v(x)\) is effective local velocity and \(h(x)\) is the hazard of irreversible failure per unit distance.

A velocity reduction can delay transcript delivery without proportionately decreasing steady-state output if polymerases remain competent and initiation is maintained. A rising failure hazard progressively reduces successful completion. Transcripts required within narrow cell-cycle windows can become limiting under either mechanism.

### Rate-facilitator loss with preserved global scaffold

A useful training phenotype is a **replication-centered, predominantly DOWN response** without extensive loss of constitutive expression machinery.

Within `[MOD-E2F-REP]`, prioritize the nucleotide-demand and replication-execution branches:

- **DOWN:** `RRM2`, `DTYMK`, `TK1`, `GINS2`, `CDC6`, `UHRF1`, `DNMT1`, `DTL`, `CDCA7`.
- **Additional DOWN:** `ORC6`, `POLD2`, `UBE2T`, `MLH1`, `RCC1`.
- **Selected late-cycle DOWN:** `CCNA2`, `AURKA`, `ASPM`, `ZWINT`, without assuming complete `[MOD-G2M]` contraction.

The coherence of this group supports sensitivity of tightly timed expression and its downstream maintenance requirements. It does not establish direct cofactor dependence for every affected locus. In particular, `CDC6`/`GINS2` loss does not require repression of the complete MCM family.

More selective extensions include `UTP6` and `NPM3`, together with `ATAD3A`, `MPV17`, `MRPL58`, `RHOT2` and `NIPSNAP2` **DOWN**. In a hepatic metabolic context, `LPCAT1`, `LPCAT3` and `AGPAT1` can decline as a phospholipid-maintenance branch distinct from wholesale lipogenic contraction.

**`MTHFD2` can increase despite declining replication-associated nucleotide demand.** Resolve mitochondrial one-carbon adaptation separately from `[MOD-ANAB]`. Similarly, the replication phenotype does not establish `[MOD-P53]` induction, even in a checkpoint-competent reference such as HepG2.

Do not transfer this selective phenotype to an indispensable global elongation scaffold or to severe loss of pause-release kinase activity. Those lesions can affect a much larger fraction of productive transcription.

## PAF1-associated transcription: maintaining a competent gene body

The mammalian PAF1 complex (PAF1C) includes `PAF1`, `CTR9`, `CDC73`, `LEO1` and `WDR61`, with `RTF1` contributing associated, partly separable functions. PAF1C engages the elongating Pol II–DSIF assembly and couples transit to histone H2B monoubiquitination, associated methylation states, elongation-factor interactions and RNA maturation.

Certain PAF1-associated interactions restrain pause release at particular loci. Their selective loss can increase gene-body entry. **Structural failure of PAF1C is different:** simultaneous loss of multiple positive gene-body functions can outweigh improved escape at individual promoters.

### Structural PAF1C failure: distributed housekeeping loss

A consequential scaffold lesion can produce an overwhelmingly DOWN-biased response extending well beyond a conventional proliferation arrest. Its distinguishing feature is the simultaneous loss of nucleolar machinery, RNA handling, intermediary biosynthesis and nuclear-encoded organelle maintenance.

| Dependency | Directional priorities |
|---|---|
| Nucleolar production and assembly | `[MOD-RIBO]` **DOWN**, emphasizing `NPM1`, `DDX21`, `DKC1`, `HEATR1`, `PDCD11`, `MDN1`, `GNL3`, `PPAN` |
| RNA maturation, packaging and export | **DOWN:** `DDX39A`, `ALYREF`, `SNRPD1`, `SNRPD2`, `HNRNPD`, `HNRNPA3`, `NSRP1`, `LSM6`, `NXT1` |
| Anabolic and nutrient investment | `[MOD-ANAB]` **DOWN** across purine, pyrimidine and serine/one-carbon synthesis; additional `PYCR1`, `TFRC` losses |
| Replication and chromatin inheritance | `[MOD-E2F-REP]` **DOWN**, particularly `CDC45`, `MCM2`, `MCM5`, `MCM6`, `CHAF1B`, `LIG1`, `HAT1`, `CLSPN`, `PARPBP` |
| Late-cycle transcription | Selected `[MOD-G2M]` **DOWN**, including `PLK1`, `CCNB1`, `MKI67` |

Extend a supported broad response through less conspicuous expression machinery: `BRIX1`, `EIF2S2`, `EIF2B3`, `EIF4EBP1`, `MCTS1`, `DTD1`, `GPN3`, `KPNB1`, `RPL22L1` and `RPL26L1` are additional **DOWN** candidates. Here, `EIF4EBP1` loss can reflect diminished transcriptional investment rather than activation of a translation-restraint program.

**Nuclear-encoded mitochondrial support is a particularly informative extension:**

- **Mitochondrial translation DOWN:** `MRPL3`, `MRPL57`, `MRPL15`, `MRPL28`, `MRPS15`, `MRPS33`, `MRPS16`, `MRPS18B`, `MRPS6`, `MRPS35`.
- **Protein and RNA maintenance DOWN:** `HSPA9`, `HSPD1`, `TRAP1`, `TXN2`, `GRPEL1`, `PNPT1`.
- **Respiratory assembly, import and metabolism DOWN:** `TIMMDC1`, `MTX2`, `ATP5MC2`, `ATP5MC3`, `NDUFAF4`, `NDUFV2`, `CMC1`, `COQ5`, `MPC2`, `ECI2`, `ETFB`.

These losses are compatible with impaired nuclear Pol II output without parallel repression of mitochondrial-genome transcripts or a primary mitochondrial lesion.

In extensively resolved responses, also examine distributed chromatin and cellular maintenance genes such as `PHF19`, `VRK1`, `NUCKS1`, `ZMYND8`, `SPDL1`, `CDK5RAP2`, `CEP192`, `TBCA`, `KIF2A`, `NUDCD2`, `HIKESHI`, `PSMB5` and `UBE2V2` for concordant repression.

### Selective preservation and adaptation

The smaller positive arm contains useful exceptions to the prevailing loss of expression capacity.

- **Recycling UP:** favor the `SQSTM1`/`MAP1LC3B` branch of `[MOD-STRESS-AUTO]`, with `BNIP3L`, `PSAP`, `GRN`, `ASAH1`, `NEU1`, `CSTB`.
- **Growth restraint and RNA regulation UP:** `BTG1`, `KLF6`, `ZFP36L1`, `CPEB4`, `IER2`.
- **Iron storage UP:** `FTH1`, `FTL`.
- **Selective metabolic and structural UP:** `IMPDH2`, `GLUL`, `OAT`, `RPLP1`, `RPS15`.

Preserve the following nonuniformities when supported by comparable PAF1C perturbations:

- `IMPDH2` **UP** can coexist with `PAICS`, `GART`, `ATIC` and `CAD` **DOWN**.
- `RPLP1` and `RPS15` **UP** can coexist with substantial nucleolar repression.
- `PCLAF` and `STMN1` can increase despite proliferation-associated losses. `MCM4`, `MCM7`, `UHRF1`, `DNMT1`, `AURKA` and `RRM2` need independent evidence for repression.
- `MYC` and `MYB` can remain detectable without significant loss despite extensive contraction of their associated growth programs.

In the erythroid-competent K562 reference, `SLC25A37` **UP** can accompany `CCND3` and `TMEM14C` **DOWN**. `BLVRB` can decline even as ferritin transcripts rise. Iron storage, mitochondrial iron handling and erythroid maturation are separable responses.

## FACT: histone displacement and restoration during polymerase transit

FACT (*facilitates chromatin transcription*) is the heterodimeric histone chaperone composed of `SUPT16H` and `SSRP1`. It stabilizes partially unwrapped or reorganized nucleosomes, supports displacement or repositioning of H2A–H2B dimers where necessary, and promotes histone retention and reassembly after polymerase passage.

The central operation is **reversible nucleosome reorganization**, not obligatory wholesale octamer eviction. FACT depletion creates two linked defects:

1. **Impaired forward transit.** Persistent nucleosomal barriers increase pausing, backtracking and the risk of failed productive elongation.
2. **Impaired chromatin restoration.** Defective histone retention can expose internal transcription sites and erode the chromatin organization required for repeated productive transcription.

Aberrant internal transcription or increased local accessibility can therefore coexist with loss of properly initiated, full-length RNA. Neither establishes productive gene-level derepression.

Highly transcribed biosynthetic loci require repeated cycles of nucleosome disruption and restoration. Cycling cells incur an additional burden because FACT also supports chromatin handling during DNA replication. This creates a route to combined transcriptional and replication-associated losses without requiring a single upstream checkpoint response.

### FACT failure: MYC-associated contraction with selective recycling

Relative to structural PAF1C failure, the severe FACT training phenotype more strongly favors **`MYC` and `TFRC` DOWN together with nucleolar, nucleotide, lipid and replication contraction**.

| Branch | FACT-associated emphasis |
|---|---|
| `[MOD-E2F-REP]` | **DOWN:** licensing and chromatin inheritance, notably `MCM2`, `MCM4`, `MCM7`, `CDC45`, `UHRF1`, `DNMT1` |
| `[MOD-G2M]` | **DOWN:** `CCNA2`, `PLK1` and supported late-cycle partners; not necessarily uniform mitotic repression |
| `[MOD-RIBO]` | **DOWN:** nucleolar production, particularly `NCL`, `NPM1`, `NOP56`, `NOP58`, `DKC1`, `DDX21`, `NOLC1`, `HEATR1` |
| `[MOD-ANAB]` | **DOWN:** de novo nucleotide synthesis, serine synthesis and fatty-acid investment; associated `LDHA` loss |

The concurrence of these branches is more informative than any individual `MYC`-associated transcript. For a broad FACT response, extend beyond growth regulons into the following transcription-dependent systems:

- **RNA production and maturation DOWN:** `LYAR`, `PNO1`, `PWP1`, `AK6`, `HNRNPA2B1`, `HNRNPA3`, `HNRNPD`, `RBM39`, `CHTOP`, `DDX39A`, `ALYREF`, `CLNS1A`, `PAPOLA`, `TRA2B`, `RBMX`, `KHSRP`, `TRNT1`, `RPP40`.
- **Translation and transcription support DOWN:** `EIF4A1`, `EIF4G1`, `EIF5A`, `DHPS`, `SRM`, `EIF2S2`, `DDX3X`, `CNBP`, `POLR2I`, `POLR3K`, `GTF3A`.
- **Nuclear transport and cellular maintenance DOWN:** `KPNB1`, `CSE1L`, `RANBP1`, `CDK6`, `CDCA4`, `ANKRD17`, `PDS5A`, `SET`, `NSMCE4A`, `TBCA`, `TUBB`, `MACF1`, `CCT5`, `PSME3`, `NAA50`, `IGF2BP1`.
- **Mitochondrial support DOWN:** `MRPL57`, `MRPL3`, `HSPA9`, `HSPD1`, `HSPE1`, `ATP5MC3`, `VDAC1`, `TIMMDC1`, `MTX2`, `ATP5MC2`, `AK2`, `PPA2`, `ESRRA`, `PRDX3`.

The accompanying positive arm favors selective maintenance and resource recovery:

- **Endolysosomal and recycling UP:** `CD63`, `PSAP`, `LAMP2`, `ASAH1`, `GRN`, `GABARAPL1`, `MAP1LC3B`; additional `NEU1`, `LAMTOR5`, `COPE`, `GCC2`.
- **Adaptive regulation UP:** `BTG1`, `ZFP36L1`, `KLF6`, `IER3`, `PPP1R15A`, `HSPB1`.
- **Iron handling UP:** `FTH1`, `FTL`.
- **Selective maintenance or relative enrichment:** `TXNRD2`, `RFK`, `PNPLA8`, `TUBB2A`, `MT-CYB`.

Within `[MOD-STRESS-AUTO]`, `PSAP`, `LAMP2`, `GRN` and `ASAH1` are stronger FACT-associated candidates than `SQSTM1`, `CTSB` or `CTSD`. Isolated `PPP1R15A` and `HSPB1` induction does not establish complete `[MOD-ISR]` or `[MOD-CYTO-FOLD]` recruitment.

In an erythroid-competent context, `SLC25A37`, `BLVRB` and `BNIP3L` are additional favored increases. This pattern supports selective erythroid-associated adaptation, not necessarily terminal differentiation.

### Structural ribosomal transcripts can escape nucleolar repression

FACT failure is a consequential exception to uniform `[MOD-RIBO]` contraction. The following mixed polarity can accompany severe loss of nucleolar assembly factors:

- **Structural transcripts DOWN:** `RPL21`, `RPL9`.
- **Structural transcripts UP:** `RPLP0`, `RPLP1`, `RPL28`, `RPS4X`, `RPS12`, `RPS5`, `RPLP2`, `UBA52`, `FAU`.

Differences in transcriptional dependence, mRNA persistence, relative preservation and compensatory regulation can separate measured ribosomal-protein RNA abundance from the capacity to assemble functional ribosomes.

Likewise, `TK1` and `IMPDH2` can increase despite broad replication and nucleotide-pathway contraction. These reversals are especially informative when distinguishing FACT failure from rate-cofactor loss.

## Discriminating overlapping elongation phenotypes

Use the following contrasts to resolve gene-level disagreements between mechanistically adjacent archive references.

| Readout | NELF loss | DSIF loss | Rate-cofactor loss | Structural PAF1C loss | FACT loss |
|---|---|---|---|---|---|
| `JUND`, `IER2`, `IER3` | Selective UP | Not characteristic | Not characteristic | `IER2` favored UP | `IER3` favored UP |
| Structural `RPL`/`RPS` | Selected DOWN | Prominent DOWN | Not defining | Selective, mixed | Markedly mixed |
| Nucleolar machinery | Limited losses | Relatively spared | Sparse losses | Extensive DOWN | Extensive DOWN |
| Replication program | Generally spared | Selected losses | Central DOWN phenotype | Extensive, nonuniform DOWN | Licensing-associated DOWN |
| `MYC` | Loss not required | Loss not required | Loss not required | Can be preserved | Favored DOWN |
| `IMPDH2` | DOWN | Not defining | Not defining | Can increase | Can increase |
| `TK1` | Not defining | Not defining | DOWN | Loss not required | Can increase |
| `SQSTM1` | Not defining | Not defining | Not defining | Favored UP | Weaker candidate |
| Ferritin transcripts | `FTL` selectively UP | Not characteristic | Not defining | `FTH1`, `FTL` UP | `FTH1`, `FTL` UP |
| Erythroid `BLVRB` | Not defining | Not defining | Not defining | Can decline | Favored UP |

For severe PAF1C- and FACT-like responses, apply Core §5.3 to distinguish relative RNA enrichment from active transcriptional compensation. Stable nuclear transcripts and independently transcribed mitochondrial RNAs can become relatively enriched as productive nuclear transcription contracts. Selective `MT-CYB` enrichment is not evidence of mitochondrial-genome-wide activation.

Additional empirical candidates for deep, compatible responses include:

- **Preserved or relatively enriched:** `LGALS1`, `OAT`, `POLR2L`, `PTMS`, `APLP2`, `CD164`, `POLR2A`, `RSRP1`, `TMSB10`, `BSDC1`, `COPA`, `PCSK7`, `PLD3`, `POLR3GL`, `SCAND1`, `TMEM59`. Preservation alone does not warrant an UP call.
- **Distributed housekeeping DOWN:** `RABGGTB`, `EXOSC8`, `GCSH`, `RAC3`, `RBM3`, `SLC39A4`, `ANTKMT`, `CCDC124`, `CCNB1IP1`, `CD320`, `COA7`, `COMTD1`, `ESD`, `FKBP4`, `FUBP1`, `MPST`, `NIPA2`, `PNPT1`, `PUS7`, `RCC1`, `SLC19A1`, `TMBIM4`, `TMX2`.

`CLCN3` and `MRPS25` lack a consistent cross-phenotype direction. For `ATF4`, `HSPA8`, `HSPD1`, `HSP90AA1` and `TRAP1`, extensive productive-transcription contraction can favor **DOWN** over generic stress-associated induction; resolve any competing adaptive mechanism individually.

The governing question is **which property of productive transcription has become limiting**. Loss of pause stability redistributes promoter competence; loss of positive DSIF support compromises productive transit; reduced elongation efficiency penalizes time-sensitive expression; structural PAF1C failure disrupts coordinated gene-body maintenance; and FACT loss compromises repeated nucleosome displacement and restoration. These distinctions determine both the breadth of transcript loss and the gene classes most likely to escape it.
