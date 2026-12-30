# Sequence-Specific Transcription Factors and Lineage Regulons

## Reconstruct the expressed regulon

Transcription-factor depletion removes a regulatory input at particular promoters and enhancers. The relevant regulon consists of genes whose transcription depends on that input **in the recipient cell**, given its accessible regulatory elements, active partners and alternative sources of transcriptional support. Neither genomic binding-site counts nor annotated target counts estimate the size of the depletion response.

Distinguish three sources of directional evidence:

- **Promoter or enhancer dependence:** loss of required activation favors **DOWN**; relief of active repression favors **UP**. Assign signs by locus when the factor recruits different partners at different sites.
- **Regulatory propagation:** identify affected transcription factors, reinforcing regulatory circuits and limiting physiological effectors. Loss of an activator that sustains a repressor can produce substantial indirect induction.
- **Convergence on a cellular state:** an adaptive response can dominate the endpoint without revealing the depleted factor's biochemical function. A reproducible RNA decrease establishes positive dependence at the endpoint, not necessarily direct promoter activation.

### Establish regulatory competence

| Regulatory feature | Prediction consequence |
|---|---|
| Nuclear activity requires a ligand, processing event, stress signal or lineage-specific partner | Restrict the regulon to contexts in which that requirement is satisfied. Detectable factor RNA alone is insufficient. |
| Paralogs recognize overlapping motifs | Prioritize sites requiring a distinctive partner, motif arrangement or activation domain. Shared sites may remain functional without induction of a substitute. |
| The factor competes with another regulator at the same element | Determine whether depletion permits replacement by an activator, a repressor or a functionally equivalent factor. |
| A coregulator lacks autonomous sequence recognition | Reconstruct the regulons of its active DNA-binding partners rather than transferring its best-characterized tissue-specific function. |
| The factor maintains a regulatory hierarchy or multiple limiting physiological functions | Allow extensive propagation beyond occupied loci, even when basal factor RNA is modest. |
| The annotated program is transient or developmentally restricted | Look for an independent endogenous role before predicting the developmental regulon. |

Apply the uncapped scale calibration in Core §1. For this class, **the number of independently maintained regulatory programs and the consequences of losing their outputs** are more informative than motif prevalence. A ubiquitous promoter-binding factor can have a focal phenotype, whereas a low-abundance regulator can produce a systemic response.

General initiation and Mediator belong to `m23_pol_ii`, chromatin-complex functions to `m26_chromatin`, dedicated late-cycle transcriptional control to `m36_mitosis` and upstream receptor or mechanosensitive signaling to `m38_surface_signaling`.

## GC-box regulation: constitutive activation versus repression

SP/KLF-family factors can recognize overlapping GC-rich sequences while recruiting different regulatory machinery. At a shared promoter, loss of basal activation and release from competitive repression predict different outcomes.

### SP1-like constitutive activation

Favor a **focal to moderate, DOWN-biased** response when alternative GC-box binders and adjacent promoter elements preserve most basal transcription. Prioritize selective losses across otherwise distinct functions.

| Dependent function | Preferred DOWN candidates |
|---|---|
| Growth and replication competence | `CDK4`, `PCNA`, `MCM5`; conditionally `ZWINT` |
| Pentose-phosphate and redox maintenance | `G6PD`, `TXN` |
| Metabolic and mitochondrial support in metabolically active hepatic cells | `GLUD1`, `MRPS11`, `HSPD1`, `PHGDH` |

Loss of basal antioxidant transcription can lower `TXN` and `G6PD` even as oxidative vulnerability increases. A competing `[MOD-REDOX]` response requires evidence of compensatory recruitment.

Selective dependence of `CDK4`, `PCNA` and `MCM5` does not establish contraction of `[MOD-E2F-REP]` or `[MOD-G2M]`. Likewise, hepatic GC-box dependence does not by itself establish coordinated sterol repression or increased production of differentiated secretory proteins.

Some promoters can become more active through altered competition or loss of corepressor recruitment. Require locus-specific support for these increases; replacement at shared sites does not require `SP3` RNA induction.

### SP5-like Wnt-inducible repression

An SP5-like factor can compete with constitutive activators and restrain selected GC-rich promoters downstream of canonical Wnt signaling. Its depletion removes one transcriptional output of Wnt signaling, not the entire feedback system.

Favor a **focal, mixed-direction** response:

| Direction | Candidates and conditions |
|---|---|
| **UP** | `BCL9` when transcriptional-coactivator compensation is supported |
| **DOWN** | `ZYX`, `DBN1`, `CD99` when adhesion or actin organization depends on the regulator |
| **DOWN** | `RPL27A`, `RPL21`, `QARS1` when modest biosynthetic attenuation accompanies the structural response |
| **UP**, context-restricted | `URGCP`, `CDH12`, `PRPF40B`, `ARL17A`, `ERCC3`, `CENPP` with specific regulatory or archive support |

Do not infer coordinated induction of canonical Wnt targets such as `AXIN2`, `NKD1`, `MYC` and `CCND1`. Their dependence on the depleted factor can differ even within an active Wnt circuit. In HEK293T, possible `CDKN1A` derepression is particularly weak evidence for subsequent RB-dependent proliferative withdrawal.

## NF-Y: CCAAT-dependent promoter architecture

NF-YB and NF-YC form a histone-fold dimer; NF-YA supplies essential CCAAT recognition. The assembled heterotrimer bends DNA and helps establish promoter configurations that support initiation and cooperation with neighboring factors. Loss of a required subunit can compromise several transcriptional programs without causing general initiation failure.

The most informative dependencies are **combinations of promoter elements**:

- **NF-Y and SREBPs:** basal and regulated expression of selected cholesterol- and fatty-acid-synthesis genes.
- **NF-Y and ATF6:** transcription through appropriately configured ER stress response elements, including support for folding capacity.
- **NF-Y at growth-associated promoters:** selective maintenance of DNA synthesis, nucleotide metabolism and proliferative competence.

In secretory, lipogenic hepatocyte-derived cells, simultaneous engagement of these programs supports an **extended, often UP-dominant response** of roughly 300–500 genes, potentially broader with substantial adaptive remodeling. The DOWN arm identifies lost transcriptional support; the UP arm can reflect compensation for the resulting metabolic and secretory imbalance.

### Resolve basal losses and adaptive gains separately

| Functional arm | Favor DOWN | Favor UP |
|---|---|---|
| Sterol and fatty-acid metabolism | `HMGCS1`, `HMGCR`, `DHCR24`, `FASN`, `SCD`, `FADS1` | `MVD` can rise despite repression elsewhere in sterol synthesis |
| Replication and growth-associated transcription | `RRM2`, `PCLAF`, `CKS2`, `DTYMK`, `HMGB2`, `HMGN2`, `TMPO` | Selected exceptions include `MYBL2`, `GINS2`, `CDKN3`, `KIF2C`, `CEP55`, `CENPM` |
| Serine and one-carbon metabolism | `PHGDH`, `PSAT1`, `MTHFD2` | `SLC2A1` with compensatory glucose uptake |
| ER folding and processing | `P4HB`, `CALR`, `PPIB`; extend to `RCN1`, `CNPY3`, `WBP1` | `CRELD2`, `SDF2L1`, `HSPA13`, `PDIA6`, `PRDX4` |
| ER targeting, translocation and membrane adaptation | — | `SSR2`, `TRAM1`, `SRPRB`; extend to `SSR1`, `SUCO`, `SLC35B1`, `COPZ1`, `FAM8A1`, `PREB` |
| Selective translation and stress remodeling | `RPSA`, `RPL13`, `RPLP0`, `RPS24` | `SAT1`, `HSPB1`, `IER3`, `GLRX`, `TUBB2A` |

When another NF-Y subunit is depleted, allow **`NFYB` UP** as partner compensation. Increased abundance of one partner transcript does not restore an intact DNA-binding complex.

**The key exception to a uniform `[MOD-ER-UPR]` sign is loss of basal ER support alongside adaptive recruitment.** Reduced `P4HB`, `CALR` and `PPIB` can coexist with increased `CRELD2`, `SDF2L1` and translocation machinery. Residual NF-Y activity and alternative promoter inputs can preserve induction at selected loci. Resolve `HSPA5`, `HSP90B1`, `PDIA4` and `CANX` individually rather than assigning them the sign of either group.

Similarly, mixed growth-associated signs argue against completing `[MOD-E2F-REP]` or `[MOD-G2M]` by association. `SAT1` induction need not entail repression of polyamine synthesis. In cells with little lipogenic or secretory investment, retain the engaged CCAAT-dependent subset rather than transferring the full hepatic response.

## Lineage maintenance and developmental regulation

A lineage factor can sustain its own regulatory circuit, maintain differentiated effectors and repress alternative identities. Establish which of these functions is active before predicting a transition.

1. Identify expressed identity genes and cooperating regulators that require the factor at active enhancers or promoters.
2. Trace dependence into tissue-appropriate metabolic, secretory, structural or differentiation outputs.
3. Predict alternative-lineage induction only where the factor actively restrains that program **and** the machinery needed to express it is available.

Loss of an early lineage regulator can prevent terminal maturation without redirecting cell identity. Conversely, loss of a maturation-associated repressor can increase selected terminal genes while leaving the broader identity program intact.

### Training-context distinctions

| Context | Informative distinction |
|---|---|
| **K562** | Established participation in a GATA1/TAL1-associated circuit can support changes in expressed globin, heme-synthesis and erythroid membrane genes. Isolated `BLVRB` or `FTL` induction can instead reflect redox or proteostatic adaptation. |
| **HepG2** | Separate hepatic identity-factor dependence from ubiquitous promoter support. Lipogenesis, ER capacity and differentiated secretory output can change independently. |
| **HCT116** | A regulator characterized in steroid-responsive tissues may support epithelial maintenance or metabolic homeostasis through different partners. Its endocrine or antiproliferative phenotype need not transfer. |
| **HEK293T** | Expression of selected neuronal-associated or developmental genes does not establish a complete neuronal differentiation network. Evaluate the endogenous partners of the depleted regulator. |

### Mechanosensitive coregulators with epithelial functions

For a mechanosensitive transcriptional coregulator with an active nonmuscle epithelial role, favor a small, DOWN-biased response centered on **`KRT8` and `KRT18` DOWN together**. Extend to `S100A14` and `CST6` when differentiated epithelial maintenance is also impaired.

Intermediate-filament loss is more specific than a general adhesion defect. It does not establish repression of `CCN1`, `CCN2`, `SERPINE1` or `FN1`, nor does it demonstrate an epithelial–mesenchymal transition or its reversal.

### Developmentally restricted factors

Thymic and keratinocyte differentiation factors can have little endogenous output outside the relevant differentiated epithelia. Segmentation regulators may require presomitic mesodermal identity, partners such as TBX6 and appropriately patterned Notch activity. Detection of the regulator alone does not reconstruct that environment.

Where the developmental circuit is absent, favor a near-empty or focal response unless a distinct endogenous function is supported. In particular, do not transfer hematopoietic growth repression, interferon regulation or embryonic patterning into an epithelial context solely from the factor's annotation.

## Context-dependent transcriptional support and secondary homeostasis

Two distinct consequences of lost transcriptional support are amino-acid adaptation and compensatory protein disposal. Their directional combinations are more informative than a general association with stress or growth.

### Metabolic coregulator loss with integrated stress

When loss of an engaged epithelial coregulator compromises amino-acid supply or protein homeostasis, a **moderate, induction-biased** response can arise through `[MOD-ISR]`. This is an important alternative to growth derepression inferred from an antiproliferative role in another lineage.

Use the following features to distinguish this regime:

- **Stress transcription UP:** coherent `DDIT3`, `TRIB3` and `CHAC1` induction, with `STC2` and, where transcriptional reinforcement is supported, `ATF4` itself.
- **Metabolic compensation UP:** `PSAT1`, `PCK2`, `GOT1`, `MTHFD2`, `ASS1`, together with selected charging enzymes such as `SARS1`, `GARS1` and `WARS1`.
- **Contextual extensions UP:** `ERP29`, `NIBAN1`; `FTH1` with appropriate iron or redox evidence; `FGF19` only in a competent gastrointestinal epithelial program.
- **Selective proliferative losses DOWN:** `MCM4`, `TUBA1C`, `MAD2L1` when reduced proliferative commitment accompanies the metabolic response.

The **UP** signs of `PSAT1` and `MTHFD2` distinguish compensatory metabolic recruitment from the **DOWN** signs favored with loss of NF-Y-dependent metabolic support. Charging and amino-acid metabolism can increase despite declining bulk protein synthesis. `WARS1` alone does not establish interferon activation, and `FTH1` does not establish ferroptosis.

### THAP1-like proliferation support and compensatory disposal

Loss of a DNA-binding regulator linked to HCFC1-dependent growth transcription can reduce biosynthetic investment while disturbing protein homeostasis. In the K562 reference context, a characteristic moderate response combines **proteasome machinery UP with pre-rRNA processing DOWN**.

| Direction | Functional component | Discriminating candidates |
|---|---|---|
| **UP** | Proteasome and clearance | `PSMD2`, `PSMB4`, `PSMB2`, `PSMC4`, `PSMB7`, `PSMB3`, `PSMC6`, `SQSTM1`; extend to `PSMA1`, `PSMB1`, `PSMD6`, `SEM1` |
| **UP** | Substrate extraction and disposal | `VCP`, `UFD1`, `NPLOC4`; conditionally `CTSD`, `PSAP` |
| **DOWN** | Proteasome exception | **`PSMB5`** |
| **DOWN** | Growth-associated transcription | `BIRC5`, `CCNB2`, `CDK5RAP2`; prefer `CCNB2` over `CCNB1` |
| **DOWN** | Pre-rRNA processing | `PDCD11`, `PPAN`, `UTP23`, `MAK16`; conditionally `EXOSC6` |
| **DOWN** | Biosynthetic support | `FARSA`, `TRMT11`, `EIF4G2`, `CD320`; extend to `GTF3C6`, `NELFB`, `SSU72`, `CNOT7`, `RBM8A`, `INO80C` |
| **DOWN** | Partial mitochondrial attenuation | `MRPL41`, `MRPL20`, `AURKAIP1`, `MRPS23`; conditionally `NDUFB7`, `CYCS`, `ECH1` |

Preserve **`PSMB5` DOWN** against the prevailing proteasome-subunit induction. Reduced catalytic-component expression could contribute to compensatory transcription, but the RNA pattern establishes neither increased proteolytic activity nor a primary proteasome lesion (`m11_proteasome`).

K562-specific extensions include `FTL`, `BLVRB`, `MGST3` **UP** with iron and redox adaptation; `LDLR`, `FADS1` **UP** with lipid compensation; and `ANXA2`, `FLNA`, `TUBA4A`, `LGALS1` **UP** with structural remodeling. The selective growth losses do not establish full `[MOD-E2F-REP]` contraction. Retain neuronal targets such as `TOR1A` only where the corresponding regulatory context is active.

## Specialized stress and mitochondrial regulators

For a stress-responsive transcription factor, distinguish **the transcriptional support lost on depletion** from **the stress generated by losing that support**. Neither is reliably predicted by reversing the factor's activation signature.

### ATF5 depletion in K562: nuclear-transport-like convergence

ATF5 is a stress-responsive bZIP factor whose output depends on translation, dimerization partners and cellular state. Despite modest basal target RNA, K562 `ATF5` depletion produced a **broad response of approximately 1,170 DEGs**.

The defining directional anchor is **`NUP62` DOWN**. The wider response most closely resembles depletion of central-channel nucleoporins NUP62 and NUP54, with weaker resemblance to XPO1 depletion. This empirical neighborhood is more informative for the K562 endpoint than ATF5's canonical association with mitochondrial stress.

| Response feature | DOWN | UP |
|---|---|---|
| Transport-associated asymmetry | **`NUP62`** | `KPNA5` |
| Transcriptional regulation and RNA handling | `UBR7`, `RNGTT`, `SIN3A`, `CCAR2` | `ZBTB41`, `RNF111`, `ZNF587`, `THAP6`, `ZBTB21` |
| Protein regulation and cellular maintenance | `PFN1`, `ATL2`, `GID8`, `DCAF1`, `YWHAB`, `HJURP` | `EIF5A2`, `IRGQ`, `FER` |
| Additional discriminating transcripts | `C21orf58` | `LRRC57`, `MID1IP1`, `SLC25A16` |

The `NUP62` decrease and `KPNA5` increase argue against assigning a uniform sign to transport machinery. `RNGTT`, `SIN3A`, `CCAR2` and the induced zinc-finger regulators help distinguish this response from a generic folding or amino-acid-stress program.

Treat `NUP62` as a high-confidence **expression dependency**, not a proven direct ATF5-bound promoter. Loss of nucleoporin expression could contribute to altered transport, or both perturbations could converge on a broader state of nuclear gene-expression dysfunction. The archive comparison cannot distinguish these routes.

Use `m33_nuclear_transport` for mechanistic contrasts, not to classify ATF5 as a pore constituent. Similarity to `NUP54` or `XPO1` depletion does not predict repression of either transcript, generalized nucleoporin loss or a specific cargo-retention defect. Likewise, ATF5 annotation alone does not recruit `[MOD-ISR]` or mitochondrial chaperone induction.

### ZNF746/PARIS depletion in HEK293T: selective mitochondrial derepression

ZNF746 is a zinc-finger repressor that can restrain the PGC-1α regulatory axis in appropriate contexts. In HEK293T, its depletion produced a **moderate response of approximately 210 DEGs**, with an unusually high proportion of context-specific responders.

Prioritize **`PINK1`, `COQ3` and `MRPS14` UP**. These genes represent mitochondrial damage sensing, coenzyme Q biosynthesis and mitochondrial translation, respectively. Their joint induction supports relief of selected regulatory constraints across distinct functions.

| Direction | Response component | Additional candidates |
|---|---|---|
| **UP** | Mitochondrial metabolism and membrane organization | `IDH3G`, `STOML2`, `MCUR1` |
| **UP** | Homeostasis and protein handling | `NRBF2`, `JAGN1`, `PDCL3` |
| **UP** | Nuclear gene expression | `H2AZ1`, `POLR2G`, `TXNL4A` |
| **DOWN** | Regulation and signaling | `CARD8`, `LGR4`, `INTS6L`, `RORB`, `PRDM6`, `AR`, `ZC4H2` |
| **DOWN** | Structural and cellular maintenance | `BLTP3A`, `RPGRIP1L`, `TXNDC16`, `C1orf159`, `AMOT` |

Retain the DOWN arm despite ZNF746's repressor function. Indirect regulatory propagation or partner-dependent activity can explain these decreases without assigning direct activation to the corresponding promoters.

**Selective mitochondrial derepression is not wholesale mitochondrial biogenesis.** `PINK1` RNA induction does not establish PINK1 protein stabilization, Parkin recruitment or mitophagic flux. `COQ3` and `MRPS14` induction do not establish coordinated expansion of coenzyme Q synthesis, respiratory complexes or mitoribosomes. The PARIS regulatory model alone does not require `PPARGC1A`, `NRF1`, `TFAM` or mitochondrial-genome transcripts to increase.

The strongest transferable evidence is the signed, factor-specific response at expressed loci. Whether those changes propagate into a larger organelle or lineage program depends on the recipient cell's regulatory machinery.
