# Ribosome Recruitment, Scanning, Elongation and Nascent-Chain Modification

**Locate the bottleneck before assigning the RNA response.** A ribosome can fail to engage an mRNA, select the wrong start site, stall during elongation, fail to release a completed chain or produce a protein lacking an essential cotranslational modification. These lesions differ in their effects on free ribosome availability, translation-dependent RNA turnover and the range of proteins affected.

Keep three quantities separate: **productive protein output, investment in translation machinery and relative abundance of translation-associated RNA**. Severe recruitment failure can reduce protein output while increasing initiation-factor and nucleolar transcripts. Conversely, loss of a modification affecting hundreds of protein substrates can leave most of the transcriptome unchanged.

## 1. Identify the limiting activity

| Limiting activity | Immediate consequence | Distinguishing RNA response |
|---|---|---|
| Central eIF3 architecture | Compromised preinitiation-complex assembly, recruitment and scanning | Potentially extensive induction of translation-support machinery alongside proliferative repression |
| Cap recognition or eIF4F assembly | Reduced recruitment of capped mRNAs | Growth-regulatory effects shaped by differential dependence on cap-mediated initiation |
| Scanning or start-site selection | Altered leader traversal, initiation context recognition or upstream ORF use | Selective regulatory and RNA-stability changes, potentially broad if general initiation fails |
| General elongation | Slower aminoacyl-tRNA delivery or translocation; fewer free ribosomes | Capacity loss with possible relative enrichment of translation-associated transcripts |
| Hypusinated eIF5A | Inefficient elongation at difficult peptide sequences and impaired termination | Selective contraction of replication licensing, chromatin maintenance, lipid synthesis and basal ER folding |
| Peptide release or ribosome recycling | Stop-site pausing or persistence of post-termination complexes | Altered translation-dependent RNA surveillance; secondary initiation limitation when severe |
| N-terminal acetylation | Altered properties of newly synthesized client proteins | Substrate-dependent remodeling, exemplified by the focal cytoskeletal response to `NAA25` depletion |

For structural ribosome insufficiency, use `m17_rps` or `m18_rpl`; for aminoacylation, `m20_charging`; for ternary-complex supply and recycling, `m21_eif2`. Nuclear cap formation belongs to `m29_cap_export`, and rescue of stalled ER-bound ribosomes to `m04_er_entry`.

## 2. eIF3 scaffolding and 43S recruitment

eIF3 organizes the 40S subunit and associated initiation factors into a recruitment-competent complex, opposes premature subunit joining and connects the scanning machinery to incoming mRNA. Loss of a central architectural component can compromise several successive initiation events even when initiator-tRNA delivery remains available.

Distinguish lesions that disrupt the integrity of the `EIF3A`–`EIF3B`–`EIF3C`-associated recruitment machinery from those that primarily alter recognition of particular mRNAs. **Substantial scaffold failure can produce a broad, UP-dominant response extending well beyond a thousand transcripts.** Its distinguishing feature is continued investment in protein-production capacity despite withdrawal from replication and mitosis.

### Recruitment and assembly compensation — UP, with subunit exceptions

Resolve the initiation-factor, nucleolar and structural branches of `[MOD-RIBO]` separately.

| Branch | Priority responders in a strong scaffold-loss response |
|---|---|
| Initiation and elongation | `EIF1`, `EIF1B`, `EIF5`, `EIF3D`, `EIF3G`, `EIF3I`, `EIF3M`, `EEF1B2`, `EEF1G` |
| Translation-associated support | `AIMP1`, `AIMP2`, `FARSA`, `YRDC` |
| Nucleolar investment and subunit maturation | `MYC`, `GNL3`, `EIF6`, `DDX10`, `PNO1`, `NOC4L`, `BUD23`, alongside the snoRNP and PeBoW branches of `[MOD-RIBO]` |
| RNA production, processing and surveillance | `POLR3C`, `RPP38`, `ZBTB8OS`, `UPF3B`, `SF3B6`, `FRA10AC1`, `SNRPB2`, `SF3B2`, `RBM8A` |
| Selected structural ribosomal transcripts | `RPL24`, `RPL27`, `RPS10` |

**`EIF3F` and `RPL31` can be DOWN** despite induction elsewhere in their respective complexes. Coordinated increases across rRNA modification and both subunit-maturation pathways support compensatory assembly investment more strongly than isolated structural ribosomal increases. Neither establishes increased mature-ribosome output.

### Protein targeting, folding and selective clearance — predominantly UP

A severe recruitment defect can recruit machinery for handling nascent proteins despite reduced total nascent-chain flux. Look for coordinated induction across:

- **Signal recognition and translocation:** `SRP54`, `SRP68`, `SRP72`, `SSR1`–`SSR4`, `SEC61A1`, `SEC61G`, `SEC62`, `SEC63`, `TRAM1`, `SERP1`.
- **Secretory support:** `SEC23B`, `DNAJC10`, `UBXN1`.
- **Cytosolic client folding and assembly:** `CCT2`, `CCT4`, `CCT6A`, `CCT7`, `PFDN2`, `PFDN6`, `CDC37`, with selected `[MOD-CYTO-FOLD]` responders.
- **Selective disposal and trafficking:** the cargo-handling branch of `[MOD-STRESS-AUTO]`, with `GABARAP`, `AAK1`, `RAB10`, `DST`, `LGALS1`, `EMP3` and `DCBLD2` where supported.

This combination does not require a full luminal `[MOD-ER-UPR]`, acute heat shock or generalized lysosome biogenesis. **`CTSD`, `CTSB`, `NPC2`, `HEXB` and `TPP1` can fall** while selective cargo-clearance transcripts rise.

### Proliferative withdrawal and metabolic inversion

When scaffold failure causes sustained withdrawal, favor **DOWN** across `[MOD-E2F-REP]` and `[MOD-G2M]`, including replication-coupled chromatin maintenance. Additional supported decreases can include `ATAD5`, `POLE`, `CASP8AP2`, `ID1`, `TACC1` and `DIAPH1`. Extend to `ACTB`, `ACTG1`, `FLNA` and `TPM4` only with accompanying structural remodeling.

In checkpoint-competent contexts such as HepG2, a partial `[MOD-P53]` response can include `GADD45A`, `TP53I3`, `RRM2B`, `TRIAP1` and `AEN` without obligatory `CDKN1A` or `MDM2` induction. Assess the severe-damage branch separately.

The most discriminating metabolic pattern is **stress-transcription induction alongside reduced amino-acid and one-carbon investment**:

- **UP:** `ATF4` RNA when supported, together with `DDIT3`, `TRIB3`, `PPP1R15A`, `CEBPB` and `CEBPG`.
- **DOWN despite that induction:** `PHGDH`, `PSAT1`, `PSPH`, `SHMT2`, `MTHFD2`, `SLC7A11` and `SLC7A5`.

Here, growth-dependent `[MOD-ANAB]` contraction can outweigh the usual nutrient-acquisition branch of `[MOD-ISR]`. Altered initiation and upstream ORF use do not identify a particular upstream stress kinase. Do not complete a starvation response from the stress-transcription branch alone.

In lipogenic hepatic cells, assess both sterol and fatty-acid contraction, extending beyond the Core anchors to `ERG28`, `DBI` and `CYB5R3`. Selected mitochondrial losses can include `ETFB`, `ACADSB`, `PRELID1` and several mitochondrially encoded respiratory transcripts without general mitochondrial-expression failure. Redox defenses can also decline: `NFE2L2`, `NQO1`, `GSR`, `PRDX1`, `SOD2`, `BLVRB` and `GSTO1` are candidates for DOWN rather than automatic `[MOD-REDOX]` induction.

### Peripheral and transcript-selective eIF3 functions

Some eIF3 interactions activate translation of specific mRNAs; others restrain it. `EIF3D`, for example, supports specialized cap recognition in addition to its participation in eIF3. Where substantial core-complex function persists, favor a narrower response centered on affected regulatory clients and their downstream targets.

Reserve the combined nucleolar induction, targeting compensation, metabolic inversion and extensive proliferative repression for lesions that substantially impair general recruitment. An individual eIF3 subunit's membership in the complex is insufficient evidence for that combination.

## 3. Cap recognition, scanning and start-site selection

### Cytosolic eIF4F-dependent recruitment

The relevant defect is failure to **use an existing cap** for productive initiation, not failure to synthesize or methylate it.

| Factor | Functional distinction | Prediction emphasis |
|---|---|---|
| `EIF4E` | Recognizes the cap and binds productive initiation scaffolds | Cap-dependent recruitment and synthesis of initiation-sensitive growth regulators |
| `EIF4G1`, `EIF4G3` | Couple cap recognition, RNA remodeling, poly(A)-associated interactions and eIF3 recruitment | General recruitment capacity, conditioned on paralog substitution |
| `EIF4A1`, `EIF4A2` | ATP-dependent RNA remodeling during recruitment and scanning | Leader sequence and structure; potentially broad effects after loss of dominant helicase activity |
| `EIF4B`, `EIF4H` | Stimulate helicase-dependent initiation | Preferential effects on demanding leaders, often narrower than core eIF4F disruption |
| `EIF4EBP` family | Restrains eIF4E availability | Depletion can free eIF4E rather than phenocopy cap-binding failure |

`EIF4G2` is a noncanonical initiation scaffold, not a presumptive substitute for `EIF4G1` or `EIF4G3`. Likewise, eIF4E-family proteins differ in their productive scaffold interactions and regulatory roles.

Stable leader structures and inhibitory upstream elements can make particular mRNAs disproportionately sensitive to reduced recruitment or remodeling. **The first detectable RNA effect may be loss of a short-lived regulator's downstream transcriptional program, not loss of the regulator's own mRNA.**

For substantial recruitment failure, assess proliferative withdrawal through `[MOD-E2F-REP]` and `[MOD-G2M]`, together with selective initiation compensation or relative `[MOD-RIBO]` enrichment. Extensive translocon induction, nucleolar activation and the metabolic inversion described for central eIF3 failure require separate evidence.

### Scanning fidelity versus initiation capacity

eIF1 and eIF1A favor an open, scanning-competent complex. Start-site recognition stabilizes a closed complex; eIF5 participates in commitment, whereas eIF5B promotes subsequent 60S joining.

- **Reduced eIF1-dependent stringency** can increase initiation at weak-context AUGs or near-cognate codons, diverting ribosomes into upstream or alternative reading frames.
- **Altered eIF1A or eIF5 activity** can change scanning kinetics and start-site commitment in a sequence-dependent manner.
- **Impaired eIF5B activity** can prevent efficient entry into elongation despite successful recruitment and start-site recognition.

For fidelity defects, prioritize transcripts with competing start sites, regulatory upstream ORFs or unusually sensitive initiation contexts. Changes in upstream ORF use can affect both main-ORF translation and translation-dependent RNA decay. The direction of ATF4 translation depends on which upstream initiation events are gained, skipped or delayed; reduced scanning accuracy alone establishes neither `[MOD-ISR]` activation nor `ATF4` RNA induction.

## 4. General elongation capacity and ribosome occupancy

`EEF1A1` and `EEF1A2` deliver aminoacyl-tRNAs to the decoding center. `EEF1B2` and `EEF1D` support nucleotide exchange within the `EEF1G`-associated machinery. `EEF2` drives translocation. By contrast, `EEF2K` inhibits eEF2 through phosphorylation; its depletion can relieve that restraint where the kinase is active.

**Elongation slowing can increase ribosome occupancy while reducing completed protein output.** If initiation continues, ribosomes remain engaged longer and the free pool shrinks. A primary elongation defect can thus acquire a secondary recruitment limitation. Initiation failure more typically reduces ribosome entry and permits runoff.

Severe depletion of an indispensable elongation activity can support a broad response combining:

- Relative enrichment or selective compensation within `[MOD-RIBO]`.
- Contraction of `[MOD-E2F-REP]` and/or `[MOD-G2M]` when the corresponding cycling populations decline.
- Secondary `[MOD-ANAB]` contraction when reduced biomass demand persists.

The nucleolar, ER-targeting and metabolic branches are less predictable than in central eIF3 failure. For eEF1A lesions, establish whether the alternative paralog supplies appreciable elongation capacity in the relevant lineage. Nontranslational functions of eEF1-complex proteins can contribute additional target-specific effects.

### Local pausing and translation-coupled RNA turnover

A localized pause on a densely initiated mRNA can generate queues and collisions. A distributed slowdown need not produce the same collision burden, particularly if initiation also declines.

Distinguish three possible RNA outcomes:

1. **Little change:** the difficult sequence reduces protein completion without appreciably altering mRNA stability.
2. **DOWN:** persistent stalling recruits translation-coupled destruction of the affected RNA.
3. **UP:** reduced productive translation impairs a decay route that normally removes the transcript.

Sequence difficulty alone does not identify which outcome applies. Collision signaling also need not increase RNA expression of collision sensors or ubiquitin machinery. Failure to deliver already charged tRNA is distinct from accumulation of uncharged tRNA in `m20_charging`.

## 5. Hypusine-dependent elongation and termination

Despite its name, eIF5A acts principally during elongation and termination. `DHPS` transfers a spermidine-derived aminobutyl group to a specific eIF5A lysine, forming deoxyhypusine; `DOHH` hydroxylates that intermediate to hypusine.

Modified eIF5A promotes peptide-bond formation at difficult sequences, notably consecutive prolines and other pause-prone combinations, and facilitates termination. Loss of `EIF5A` activity or impaired hypusination therefore combines **sequence-selective pausing with a potentially distributed reduction in throughput**. Local peptide context, motif position, initiation frequency and client turnover matter more than total proline content. Pre-existing modified eIF5A can buffer depletion of a modification enzyme.

### Characteristic directional pattern

A consequential lesion can produce a broad, bidirectional response with stronger repression of replication licensing, lipid synthesis and constitutive ER folding than induction of stress machinery.

| Branch | Direction and distinguishing features |
|---|---|
| Replication licensing and chromatin inheritance | **DOWN:** prioritize the `MCM2`–`MCM7`, `CDC6`, `GINS2` and replication-coupled chromatin branches of `[MOD-E2F-REP]`, extending to `HAT1` and `SLBP`. `PCLAF`, `TYMS` and `TK1` can fall without equivalent `PCNA` or `RRM2` repression. |
| Late-cycle machinery | **Selective DOWN:** `ANAPC5` and `ANAPC7` can decline without broad `[MOD-G2M]` contraction. |
| Sterol and fatty-acid investment | **DOWN:** favor both lipid branches of `[MOD-ANAB]`, including `MSMO1` where co-regulated. |
| Basal ER folding | **DOWN:** favor the maintenance-contraction state of `[MOD-ER-UPR]`, including `CALU`. Reduced client input can outweigh the folding burden of individual difficult proteins. |
| Nutrient adaptation and initiation | **Selective UP:** `ATF4`, `SLC38A2`, `SLC7A11`, `EIF1`; additional candidates include `EIF4A2` and `UPF1`. |
| Membrane and client handling | **Selective UP:** `SSR3`, `EMC7`, `TMX2` and `RNF145` can rise despite declining basal ER chaperones. |

Extend the negative response through supported one-carbon and nucleotide branches, including `RRM1` and `DCTPP1`. Additional selective losses can involve carbon and lipid metabolism (`IDH1`, `TPI1`, `DGAT1`, `ACSL4`), mitochondrial functions (`GLUD1`, `ALDH18A1`, `PET117`, `TMEM177`, `GLRX5`, `ETHE1`, `PRDX3`) and RNA processing or transport (`PRPF6`, `PRPF8`, `THOC5`, `XPOT`). These observations do not justify uniform respiratory or spliceosomal repression.

**`DDIT4` and `EIF4EBP1` can be DOWN despite `ATF4` RNA induction.** The adaptive response can remain restricted, without the broader stress-transcription, autophagy or luminal UPR branches. `GADD45A` and `MDM2` are conditional additions where checkpoint recruitment is supported.

Loss of hypusination is not equivalent to depletion of the cellular polyamine pool. Neither `ODC1` DOWN nor `SAT1` UP follows directly from impaired eIF5A modification.

## 6. Peptide release, ribosome recycling and RNA surveillance

| Interrupted step | Immediate consequence | RNA implication |
|---|---|---|
| Stop recognition and hydrolysis by eRF1 (`ETF1`) | Prolonged stop-site occupancy, inefficient peptide release or readthrough | Altered stability of termination-sensitive RNAs and reduced protein completion |
| eRF3-assisted termination (`GSPT1`, `GSPT2`) | Less efficient release-factor function | Variable termination stress, conditioned on paralog availability |
| ATP-dependent splitting by `ABCE1` | Persistence of post-termination ribosomes and fewer free subunits | Secondary recruitment limitation, potentially extensive when recycling becomes rate-limiting |

Termination defects can increase measured RNA through **reduced degradation**. Evaluate premature-termination-containing isoforms, unproductive splice variants and regulatory upstream-ORF transcripts whose decay depends on the affected termination event. Readthrough, altered stop-site selection and inefficient recycling need not affect the same substrates. Use `m32_rna_fate` to resolve nonsense-mediated decay and distinguish isoform stabilization from a detectable gene-level increase.

`UPF1` induction is a candidate surveillance-feedback response, not evidence that the full UPF/SMG machinery rises. Conversely, stabilization of surveillance substrates does not require increased expression of the surveillance factors.

A release defect can remain selective. Broader translation compensation becomes plausible when unresolved complexes sequester enough ribosomes to impair new initiation. Direct release-factor or recycling-factor depletion need not reproduce the difficult-sequence elongation phenotype of eIF5A loss.

## 7. Cotranslational N-terminal acetylation

N-terminal acetyltransferases modify the exposed α-amino group of nascent proteins. Substrate recognition depends on whether the initiating methionine is retained and which residues follow it. Acetylation can stabilize a functional interaction or create a degradation signal; loss of the modification therefore has no uniform effect on client stability.

| Complex | Principal components | Typical substrates |
|---|---|---|
| NatA | Catalytic `NAA10` with auxiliary `NAA15` | Small exposed N-terminal residues after initiator-methionine removal |
| NatB | Catalytic `NAA20` with auxiliary `NAA25` | Retained methionine followed predominantly by Asp, Glu, Asn or Gln |
| NatC | `NAA30` with `NAA35` and `NAA38` | Retained methionine followed by selected hydrophobic residues |

**An acetylation defect changes the properties of the synthesized protein without necessarily reducing its synthesis.** Look for altered client interactions, assembly, localization or turnover rather than assuming general translation failure or coordinated RNA changes among substrate-encoding genes.

### `NAA25`: focal NatB-associated cytoskeletal remodeling

`NAA25` is the **auxiliary subunit of NatB**, not NatA or a general elongation factor. It supports organization and substrate engagement of the `NAA20`-containing complex. Its depletion favors a focal, predominantly DOWN response involving cytoskeletal organization and proliferative fitness.

| Direction | Priority responders |
|---|---|
| **DOWN — spindle and proliferative capacity** | `CENPF`, `MKI67`, `TPX2`, `ASPM`, `HMGB2` |
| **DOWN — tubulin and microtubule organization** | `TUBA1B`, `TUBA1C`, `TUBB`, `TUBB4B`, `TUBG1` |
| **DOWN — selective extensions** | `BARD1`, `ATAD2`, `HAT1`, `TMPO`, `EIF4G1`, `HNRNPC` |
| **UP — structural and regulatory adaptation** | `LIMA1`, `TUBA1A`, `MXD4`, `JUN` |

The divergence of **`TUBA1A` UP versus `TUBA1B` and `TUBA1C` DOWN** is more informative than uniform tubulin repression. `LIMA1` induction is particularly plausible with adherent epithelial structural remodeling.

Keep this response distinct from wholesale `[MOD-G2M]` or replication withdrawal. Even in checkpoint-competent HepG2, the focal pattern does not by itself support `[MOD-P53]`, generalized proteotoxic stress, `CCN1`/`CCN2` repression or loss of hepatic secretory identity.

Catalytic `NAA20` depletion can affect the same substrate class, but residual NatB activity may differ. NatA and NatC lesions require their own client-based analysis rather than transfer of the `NAA25` tubulin pattern.

## 8. Resolving apparent translation-machinery induction

Use the accompanying RNA changes to distinguish three explanations for increased translation-associated transcripts:

- **Compensatory investment:** coordinated initiation-factor induction and recruitment of multiple nucleolar maturation pathways, especially after eIF3 scaffold failure.
- **Altered translation-coupled turnover:** enrichment concentrated among transcripts whose upstream initiation, pausing or termination events normally influence decay.
- **Relative enrichment:** selected stable `RPL`, `RPS` or `EEF` transcripts rise against extensive loss of growth-dependent RNA, with little independent evidence of new machinery investment.

These mechanisms can coexist. **The strongest discriminator is whether the response extends beyond structural ribosomal RNA abundance into coordinated assembly, recruitment and client-handling programs.** Preserve mixed subunit signs and selective metabolic exceptions even when the overall translation-associated response is strongly positive.
