# mRNA 3′-End Cleavage, Polyadenylation and Torpedo Termination

## One cleavage reaction, two RNA fates

Conventional pre-mRNA cleavage generates two products with distinct requirements:

- **Upstream product:** the newly exposed 3′ hydroxyl accepts a poly(A) tail, supporting maturation, export and persistence of the mRNA.
- **Downstream product:** the exposed 5′ monophosphate permits processive 5′→3′ degradation by XRN2 toward the elongating RNA polymerase II, contributing to transcription termination and polymerase release.

**Identify which product fails to acquire its normal fate.** Impaired site recognition, catalytic cleavage failure and defective downstream degradation can all produce transcriptional readthrough, but only the first two directly compromise formation of the mature upstream end.

| Interrupted step | Primary molecular consequence | Gene-level prediction |
|---|---|---|
| Polyadenylation-signal recognition | Site bypass and redistribution among alternative ends | Mixed, potentially broad and transcript-specific |
| Auxiliary site selection | Altered competition between proximal and distal sites | Often stronger at the isoform level than at total gene abundance |
| CPSF3-mediated cleavage | Loss of mature upstream ends and downstream termination substrates | Broad, strongly DOWN-dominated when catalytic capacity becomes limiting |
| Shared conventional/histone processing scaffold | Defective cleavage assembly across two major substrate classes | Potentially systemic, with extensive secondary growth effects |
| Poly(A)-tail synthesis or extension | Inadequate maturation of successfully cleaved upstream products | Selective to broad mature-RNA depletion |
| XRN2-mediated degradation | Persistence of downstream RNA and delayed polymerase release | Often focal and DOWN-skewed despite widespread boundary defects |

Keep **productive mature RNA, assay-recoverable RNA and transcriptional readthrough** separate. Extended transcripts can accumulate while correctly processed mRNA declines. Conversely, extensive termination defects can leave mature upstream abundance largely intact.

## Conventional polyadenylation-site recognition

The canonical `AAUAAA` hexamer, variants such as `AUUAAA`, upstream auxiliary elements and downstream U- or GU-rich sequences cooperate to position cleavage, typically 10–30 nucleotides downstream of the recognition hexamer.

| Assembly | Functional contribution | Consequence of partial depletion |
|---|---|---|
| **mPSF** — `CPSF1`, `CPSF4`, `WDR33`, `FIP1L1` | CPSF4 and WDR33 contact the recognition hexamer; CPSF1 organizes the assembly; FIP1L1 engages RNA and recruits poly(A) polymerase. | Reduced recognition or productive assembly at susceptible sites, potentially affecting both proximal and distal ends. |
| **CstF** — `CSTF1`, `CSTF2` or `CSTF2T`, `CSTF3` | Recognizes downstream sequence features and stabilizes site assembly. | Preferential loss of sites dependent on downstream contacts, conditioned on paralog availability. |
| **CFIm** — `NUDT21` with `CPSF6` or `CPSF7` | Recognizes upstream UGUA elements and regulates alternative polyadenylation. | `NUDT21` or `CPSF6` depletion often favors proximal sites and 3′-UTR shortening where CFIm normally supports distal processing. `CPSF7` need not reproduce this phenotype. |
| **CFIIm** — `PCF11`, `CLP1` | Supports cleavage and couples processing to transcription; PCF11 additionally promotes termination. | Reduced PCF11 activity often favors distal-site use and extended transcription, with termination defects beyond altered site choice. |

### Resolve the fate of each bypassed site

- **A competent alternative end remains:** substantial isoform redistribution may leave total gene abundance unchanged.
- **The bypassed site prematurely truncated transcription:** greater access to downstream exons can increase recovery of full-length RNA.
- **The bypassed site was the principal productive end:** failed rescue favors extended transcripts and depletion of mature RNA.
- **Multiple alternative ends require the same limiting factor:** buffering progressively fails, approaching the consequences of catalytic blockade.

Neither shortening nor lengthening of a 3′ UTR establishes an RNA sign. Determine whether the altered region contains stabilizing or destabilizing elements and whether the resulting isoforms are efficiently processed and recovered. For premature cleavage caused specifically by loss of U1 telescripting, see `m27_splice_selection`.

### CPSF4: broad regulatory redistribution in HEK293T

The HEK293T `CPSF4` training perturbation produced **726 differentially expressed genes, including 623 uncommon responders**. Its broad, bidirectional response is an important counterexample to treating disruption of an essential 3′-end factor as uniform maturation failure.

| Direction | Target-specific empirical priorities |
|---|---|
| **UP** | `MGAM`, `MSH4`, `AGBL3`, `CDPF1`, `SDHAF4`, `COX18`, `BCL2L2`, `TCTN1`, `DYNLT2B`, `PINK1`, `PCSK1N`, `CDKL3` |
| **DOWN** | `SNX25`, `STON2`, `EML5`, `PHLPP2`, `GNG7`, `SLC19A2`, `CACNG8`, `ITGA4`, `CCDC134`, `RUNX1T1`, `ARID3A`, `KAT2B` |

The selective mitochondrial increases, including `SDHAF4`, `COX18` and `PINK1`, coexist with heterogeneous regulatory and differentiated-function changes. The negative arm includes trafficking, signaling, adhesion and transcriptional regulators. Preserve this heterogeneity: neither mitochondrial biogenesis nor a single coherent growth-withdrawal program explains the observed response.

These are empirical gene-level priorities, not established direct CPSF4 substrates. Site redistribution, differential isoform stability and downstream regulatory changes can all contribute. The HEK293T response shows little directional resemblance to `CPSF3` depletion in HepG2; both the interrupted step and cellular context differ. **Retain breadth through individually supported responders rather than substituting the catalytic-cleavage repression pattern.**

## Catalytic cleavage versus poly(A)-tail synthesis

### Shared endonuclease assembly

The mammalian cleavage factor module, **mCF**, contains `CPSF3` (CPSF73), `CPSF2` (CPSF100) and `SYMPK` (symplekin). CPSF3 supplies endonuclease activity; CPSF2 is a catalytically inactive structural partner; symplekin coordinates assembly. Recognition factors and activating cofactors, including RBBP6 in conventional processing, position and activate CPSF3.

Under severe catalytic limitation, an alternative conventional site offers little rescue because it requires the same nuclease. Three consequences follow together:

1. Mature upstream 3′ ends become limiting.
2. Polymerase-associated transcripts extend beyond normal processing boundaries.
3. The downstream 5′ end required for torpedo degradation is not generated at the expected position.

This is **primary cleavage failure with secondary termination failure**, not a primary XRN2 defect. Place `CPSF2` near this regime when its depletion substantially compromises nuclease assembly. Distinguish the shared cleavage machinery from cofactors with more restricted substrate requirements.

### Polyadenylation after successful cleavage

Nuclear poly(A) polymerases, principally `PAPOLA` and `PAPOLG`, initiate tail synthesis. PABPN1 binding to the growing tail promotes processive extension and contributes to tail-length control.

When tail synthesis is limiting, downstream degradation and termination can remain functional. Favor reduced recovery or persistence of inadequately polyadenylated upstream products **without requiring widespread readthrough**. Distinguish failure of initial addition from failure of extension, and assess residual polymerase activity and paralog substitution.

`PABPN1` depletion can additionally increase use of normally suppressed proximal sites. A tail-associated lesion can therefore combine mature-RNA depletion with alternative-end redistribution. It does not automatically reproduce the histone-processing consequences of shared nuclease failure.

## Replication-dependent histone 3′-end formation

Replication-dependent histone pre-mRNAs normally mature without a conventional poly(A) tail. SLBP binds an upstream stem-loop, while U7 snRNA base-pairs with the histone downstream element. The specialized U7 snRNP contains LSM10 and LSM11; the LSM11–FLASH (`CASP8AP2`) interface recruits the histone cleavage complex.

The machinery shares **CPSF3, CPSF2 and SYMPK** with conventional processing. CPSF3 cleaves between the stem-loop and downstream recognition element and can also participate in 5′→3′ degradation of the downstream histone cleavage product. Do not impose the conventional XRN2 model unchanged on this reaction.

| Lesion | Histone-specific interpretation |
|---|---|
| SLBP, U7-associated factors or FLASH recruitment interface | Defective histone end formation, extended precursors, possible use of downstream polyadenylation sites and secondary replication stress. |
| Conventional hexamer recognition | U7-directed cleavage can remain functional despite impaired conventional mRNA processing. |
| Shared nuclease or scaffold | Concurrent loss of conventional mRNA maturation and productive replication-dependent histone supply can constrain chromatin assembly and reinforce replication restriction. |

**Histone RNA detection can move opposite to productive histone supply.** Poly(A)-dependent capture can preferentially recover aberrantly polyadenylated histone transcripts that are normally poorly represented. Meanwhile, declining S-phase occupancy can reduce histone transcription. Resolve these mechanisms before assigning histone signs or interpreting apparent enrichment as S-phase expansion.

Evaluate replication-independent histone variants separately; many normally use conventional polyadenylation. For histone-transcript enrichment associated with nuclear cap-dependent sorting, see `m29_cap_export`.

## Severe shared-cleavage phenotypes

Substantial `CPSF3` or `SYMPK` depletion can produce broad, predominantly DOWN responses through both direct mature-RNA loss and secondary withdrawal from proliferation and biosynthesis. Use `[MOD-E2F-REP]`, `[MOD-G2M]`, `[MOD-RIBO]` and `[MOD-ANAB]` for the shared programs. The distinctions below identify target-specific extensions and exceptions.

### CPSF3 — catalytic blockade

The HepG2 catalytic-loss phenotype supports extensive repression across replication licensing, DNA synthesis, mitosis, nucleolar investment and nucleotide production. Consequential depletion can affect hundreds to more than a thousand transcripts. Rapidly replenished mature-RNA pools are particularly vulnerable before secondary population changes fully develop.

| Branch | Additional DOWN priorities |
|---|---|
| Replication, division and nucleotide supply | `PRIM1`, `RRM1`, `LIG1`, `POLE4`, `CIT`, `POC1A`, `ADSL`, `HPRT1`, `RPE` |
| Nucleolar and RNA-processing functions | `HEATR1`, `TCOF1`, `SRSF7`, `SNRPD3`, `FUS`, `HNRNPR`, `SRRM1`, `SYNCRIP`, `SRRT`, `NCBP2`, `SNW1`, `WDR77`, `QKI`, `UPF3B`, `RRP7A` |
| Other maturation and housekeeping functions | `ELP5`, `CTU2`, `AIMP2`, `MESD`, `EMC7` |
| Selective nuclear-encoded mitochondrial functions | `MRPL3`, `MRPL24`, `MRPL30`, `MRPL43`, `MRPL50`, `PUSL1`, `SLIRP`, `COA1`, `PET117` |

**Exceptions to module completion:**

- `PCNA`, `CDC45`, `TOP2A` and `CDK1` are less reliable DOWN additions than the coherent licensing and mitotic response might suggest. `CPSF6`, `SLBP`, `NCL` and `NPM1` likewise need not decline.
- A selective `[MOD-P53]` response can include `MDM2` and `BAX` UP without comparable support for `CDKN1A`, `GADD45A`, `FDXR` or `RRM2B`. `TP53I3`, `DDIT3` and `BTG1` can fall despite severe stress.
- Nucleotide contraction provides weaker evidence for repression of serine synthesis, mitochondrial one-carbon metabolism or sterol investment than for the affected nucleotide branch itself.

In a compatible hepatic state, `HMGCL`, `CES2`, `TST` and `CAT` can be preserved or increased, with selective `[MOD-STRESS-AUTO]` recruitment involving `CTSD` and `ATP6V0E2`. The mitochondrial decreases above do not establish uniform respiratory or mitochondrial-genome repression.

### SYMPK — shared-scaffold disruption

Symplekin loss can interrupt several productive assembly interfaces across conventional and histone processing. The supported phenotype extends more deeply into growth regulation, metabolic investment and RNA maturation than an isolated termination defect. A systemic response approaching or exceeding 1,500 genes is plausible when comparable evidence supports it.

Favor coordinated `[MOD-E2F-REP]` and `[MOD-G2M]` contraction alongside reduced `MYC`, nucleolar investment and selected `[MOD-ANAB]` branches. Compared with the catalytic-loss pattern, give greater weight to **folate, glycolytic and sterol-associated repression**.

| Branch | Distinctive DOWN priorities |
|---|---|
| Genome maintenance and proliferation | `CDCA4`, `RIF1`, `RNASEH2B`, `RNASEH2C` |
| Nucleolar and RNA maturation | `NHP2`, `RUVBL2`, `WDR46`, `NIP7`, `MCRS1`, `PRMT5`, `SNRPD3`, `SRSF7`, `HNRNPA2B1`, `CPSF6`, `FUS`, `PNRC2`, `GTF3C2`, `TSEN34`, `POP7` |
| Selective translation capacity | `RPSA`, `RPL4`, `RPS27`, `EEF1D`, `DHPS` |
| Metabolic investment | `LDHA`, `PKM`, `SLC19A1`, `GMPR2`, `DNPH1`, `LDLR`, `IDI1` |
| Nuclear-encoded mitochondrial functions | `NDUFS5`, `NDUFA7`, `MRPL12`, `MRPL20`, `SLC25A6`, `FIS1`, `CYC1`, `PET117`, `COX14`, `COQ9` |

The positive arm can also be more extensive:

- **Checkpoint:** in a competent state, prioritize `[MOD-P53]` with `MDM2`, `GADD45A`, `FDXR`, `RRM2B`, `TRIAP1` and `BAX` UP, supplemented by `XPC` and `POLH`. `RRM2B` induction can coexist with strong `RRM2` repression.
- **Selective adaptation:** `SRSF5`, `SQSTM1`, `FTH1`, `ISCU`, `SLC7A5`, `COX4I1`, `COX6C` and `YBEY` can rise. Retain the mixed mitochondrial directions.
- **Hepatic functions:** `HADHA`, `HMGCL`, `CES2`, `GPAM` and `ALAS1` are additional UP candidates where the corresponding differentiated functions are active.

`TP53I3`, `CCNG1` and `IER3` can decrease even with checkpoint recruitment. `CDKN1A`, `GDF15` and `BTG2` are not obligatory increases, nor is compensatory induction of `PCF11` or `CSTF3`. Sterol contraction need not extend to `HMGCS1`, fatty-acid synthesis or serine synthesis.

The difference between `SYMPK` and `CPSF3` is an empirical regulatory distinction, not an intrinsic severity ranking. Residual cleavage capacity and demand for replication-dependent histones can change their relative breadth.

## XRN2-mediated torpedo termination

After conventional cleavage, polymerase II continues transcribing beyond the mature mRNA end. XRN2 degrades the downstream RNA toward the polymerase. Changes in elongation-complex composition and polymerase slowing facilitate release; cleavage and torpedo degradation cooperate with these changes.

With `XRN2` depletion, **initial cleavage and upstream polyadenylation can remain productive**. Expect persistence of normally short-lived downstream RNA, extension beyond ordinary termination zones and selective interference with neighboring transcription units, especially at closely spaced loci.

Three observations can coexist:

- Increased RNA coverage downstream of normal gene ends.
- Little change in mature RNA from the upstream gene.
- Decreased expression of selected neighboring or termination-sensitive genes.

Apparent increases assigned to a downstream gene can reflect read-in rather than increased initiation at its promoter. Likewise, persistent downstream RNA does not imply stabilization of the upstream mature mRNA.

For an isolated torpedo defect, the empirical starting point is a **focal, DOWN-skewed response of roughly 15–40 genes**, despite potentially extensive transcription-boundary abnormalities.

- **Priority DOWN:** `FABP5`, `RRP7A`, `UQCR10`, `UCP2`, `NDUFAF3`, `MRPL12`, `CARS2`, `ATP5F1D`.
- **Additional selective DOWN:** `RNASEH2C`, `GAMT`, `CTNNBIP1`, `TMEM141`, `TMEM230`.
- **Conditional UP:** locus-specific recovery of persistent downstream RNA or changes in transcriptional interference, supported by transcript architecture or comparable observations.

The mitochondrial representation is narrow. It does not establish respiratory collapse, and the termination defect alone provides little support for broad ribosomal repression, proliferative withdrawal, `[MOD-ISR]` or compensatory cleavage-factor induction.

## Choosing the correct mechanistic comparison

For a recognition lesion, compare factors that depend on the same sequence elements and alternative-site architecture. For a shared cleavage lesion, compare dependencies on active CPSF3 assembly and histone processing. For a termination lesion, establish whether the downstream 5′ substrate was generated before borrowing evidence from `XRN2`.

Integrator-mediated attenuation (`m25_integrator`) and exosome-directed 3′→5′ processing or destruction (`m31_exosome`) involve different substrates and cannot substitute for these comparisons.

**Readthrough is a shared molecular observation, not a gene-level directional signature.** The decisive distinction is whether productive upstream RNA is redirected to another end, lost through failed maturation or preserved despite defective downstream clearance.
