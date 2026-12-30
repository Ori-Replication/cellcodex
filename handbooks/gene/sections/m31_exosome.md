# RNA Exosome, Nuclear Surveillance and 3′–5′ Processing

## The central distinction: destruction versus productive trimming

The RNA exosome degrades RNA from accessible 3′ ends. Depending on the substrate, recruitment route and structural barriers to further degradation, this activity either destroys the molecule or generates its functional end. **Loss of exosome function can simultaneously increase normally discarded RNA and decrease the supply of correctly matured RNA.**

| Interrupted function | Immediate consequence | Expected measured RNA effect |
|---|---|---|
| Destruction of unstable nuclear RNA | Longer survival of normally discarded transcripts | **UP**, often at heterogeneous, otherwise weakly expressed loci |
| Destruction of aberrant processing products | Accumulation of extended, prematurely terminated or improperly assembled RNA | **UP** where the accumulated species contributes to gene-level counts |
| Productive 3′ trimming | Accumulation of precursors and reduced formation of correctly ended products | Precursor **UP**; mature product potentially **DOWN**; shared-sequence counts can obscure the distinction |
| Sustained production of functional ribosomes and other RNPs | Reduced productive capacity despite excess RNA intermediates | Secondary checkpoint, proliferative and biosynthetic responses |

For a normally discarded RNA, the greatest stabilization is expected when the exosome accounts for most clearance and alternative degradation routes have little reserve. Low control abundance can therefore coexist with a large increase after depletion. An abundant, stable mRNA is not a strong stabilization candidate merely because it encounters nuclear surveillance.

For a maturation substrate, the limiting quantity is **flux into the correctly processed product**. An expanding precursor pool may fail to restore that flux if intermediates are diverted to competing disposal pathways or cannot assemble productively. Existing mature RNA and ribosome pools can buffer the functional deficit, allowing pronounced surveillance failure before a substantial growth phenotype develops.

## Architecture determines which substrates escape

The human exosome combines a largely catalytically inert nine-subunit RNA-binding core with associated nucleases. Identify whether depletion compromises the common particle, one nuclease or a particular substrate-delivery route.

| Component | Interrupted step | Consequence for prediction |
|---|---|---|
| `EXOSC4`–`EXOSC9` — RNase PH-like ring | Central RNA channel, particle integrity and nuclease positioning | Potentially broad impairment of both destruction and productive processing across multiple substrate classes |
| `EXOSC1`, `EXOSC2`, `EXOSC3` — RNA-binding cap | RNA capture, positioning at the channel entrance and cofactor interactions | Access or assembly defects potentially as consequential as ring disruption; the affected interface determines substrate coverage |
| `DIS3` | Nuclear processive 3′–5′ exonucleolysis and PIN-domain endonucleolysis | Substantial overlap with core loss, especially for unstable nuclear RNA, with residual processing through other catalytic activities |
| `EXOSC10` (RRP6) | Nuclear, prominently nucleolar, distributive 3′–5′ exonucleolysis | Greater emphasis on short 3′ extensions, terminal trimming and incompletely matured nuclear RNA |
| `MTREX` (MTR4; formerly `SKIV2L2`), `MPHOSPH6`, `C1D` | RNA remodeling, substrate delivery and coordination of nuclear nuclease access | Distinguish shared helicase-dependent delivery from more restricted positioning or nucleolar interactions |
| `DIS3L` | Predominantly cytoplasmic exosome-associated degradation | Prioritize cytoplasmic substrates rather than importing the nuclear maturation or nucleolar-surveillance phenotype of `DIS3` |

The exosome cap is the RNA-binding top of the particle, not the chemical 5′ cap of a transcript. Cap-dependent RNA sorting belongs to `m29_cap_export`.

RNA can reach catalytic sites through the central channel or through more direct access routes. Channel disruption, whole-nuclease depletion and loss of a single catalytic activity are therefore imperfect equivalents. Structural depletion can also compromise particle integrity beyond the immediate RNA-contact surface.

Other things being equal, common-particle disruption exposes more substrate classes than a single catalytic branch, and a selective recruitment defect exposes fewer still. **Shared delivery factors are an important exception:** loss of MTREX can interrupt several recruitment pathways at once.

## Nuclear substrate recruitment

### NEXT: short-lived nuclear transcription products

The nuclear exosome targeting complex, **NEXT**, combines MTREX with `ZCCHC8` and `RBM7`. It preferentially recruits short-lived nuclear RNAs, including promoter-upstream transcripts, enhancer-derived RNAs and short or prematurely terminated transcription products.

Loss of a NEXT-specific component can produce substantial unstable-RNA accumulation with relatively little conventional protein-coding differential expression. Increased upstream, antisense or intragenic signal does not establish activation of the corresponding productive gene. Distinguish failure to destroy a prematurely terminated product from failure to generate its 3′ end (`m25_integrator`, `m30_cleavage`).

A selective zinc-knuckle surveillance perturbation in HCT116 illustrates a narrower, DOWN-skewed regime, roughly **60–130 changed genes**. Its restricted `[MOD-P53]` response and partial `[MOD-E2F-REP]`/`[MOD-G2M]` contraction coexist with `CYFIP2`, `FOSL1` and `TSC22D1` increases and selective decreases in `PSMB1`, `PSMB4`, `PSMD2`, `POMP` and `IDI1`. Additional MAPK-regulatory activity can contribute to this pattern; it is not a general NEXT signature.

### PAXT: polyadenylated nuclear RNA

The poly(A) exosome targeting connection, **PAXT**, links `ZFC3H1`, MTREX and nuclear poly(A)-binding protein `PABPN1` with associated factors including `ZC3H3`, `RBM26` and `RBM27`. Relevant substrates include retained or incompletely processed transcripts, unstable long noncoding RNAs and aberrant polyadenylated products.

Polyadenylation does not establish productive maturation. A retained PAXT substrate can increase conspicuously in poly(A)-selected measurements without contributing more RNA to the cytoplasmic translation pool.

**`RBM27` depletion in HCT116** produced approximately **360 changed genes**, a substantial but comparatively weak response with much less resemblance to ring or `DIS3` depletion than the shared surveillance annotation suggests.

- **UP:** `FAM200A`, `DUSP2`, `MDFI`, `PDK2`, `TSTD3`, `LYSET`, `H2AC25`, `OSBPL5`, `CDKL3`, `KCNN4`, `CNFN`, `NOL3`.
- **DOWN:** `TTC39C`, `AGTPBP1`, `MORC4`, `PALS1`, `NEK9`, `CD47`, `CCDC50`, `NAALADL2`, `ATAD2B`, `PON2`, `NCKAP1`, `IGF2BP2`.

`FAM200A` provides a limited connection to the `EXOSC8` response. Preserve the remaining adaptor-specific neighborhood rather than scaling down a common-ring signature. Neither `DUSP2` induction nor an isolated histone-transcript increase establishes a broader MAPK or histone program. Residual recruitment through other factors can preserve much of bulk exosome function.

### Nucleolar recruitment and productive 3′ trimming

Mammalian TRAMP-like activities involving `ZCCHC7`, `TENT4B` (PAPD5) and MTREX couple RNA-end remodeling and oligoadenylation to processing or disposal. Short added tails can provide accessible degradation entry points rather than the protection associated with a mature cytoplasmic poly(A) tail.

The **5.8S rRNA precursor** is especially informative. Exosome-dependent removal of downstream internal transcribed spacer sequence contributes to formation of its mature 3′ end. DIS3-dependent processing and EXOSC10-dependent trimming make overlapping but distinguishable contributions. Failure predicts enrichment of extended pre-5.8S species, potentially accompanied by reduced delivery of correctly matured RNA into functional 60S particles.

Selected snoRNA and other small nuclear RNA precursors present the same distinction: extended forms can accumulate while functional RNA production falls. A terminal-trimming defect may be pronounced at RNA ends yet modest in conventional mRNA measurements.

Use `m15_pre40s` and `m16_pre60s` for dedicated preribosome remodeling defects. Here the initiating lesion is loss of exosome-dependent processing or destruction, often affecting substrates well beyond preribosomes.

## HCT116: the common-exosome stabilization neighborhood

`EXOSC8` and `EXOSC9` depletion produce closely related HCT116 responses, also resembling `EXOSC6` depletion. `DIS3` shares a substantial but narrower component. The informative comparison is between **structural and catalytic disruption of the same RNA-handling apparatus**, not simply between perturbations that impair ribosome production.

| HCT116 perturbation | Approximate detected changes | Interpretation |
|---|---:|---|
| `EXOSC9` | Nearly 2,000 | Extensive common-particle failure with a large heterogeneous positive component |
| `EXOSC8` | 1,200 | Strongly overlapping ring response with distinct locus-level weighting |
| `DIS3` | 750 | Broad catalytic-branch response retaining important common-exosome increases |
| `RBM27` | 360 | More selective PAXT-associated response with limited ring resemblance |

These training observations establish that exosome disruption can reach the broad or extreme range even on X-Atlas/Orion. Much of the positive response is uncommon across unrelated perturbations. Recovering only canonical checkpoint and growth modules would miss a substantial fraction of the phenotype.

### Shared and ring-enriched increases

**`CCDC200` and `DLGAP1` are the strongest shared positive anchors across `EXOSC8`, `EXOSC9` and `DIS3` depletion.** `C1QTNF6` provides additional support, particularly for `EXOSC9` and `DIS3`.

**`WNT10A` and `ADGRF3` distinguish the ring-enriched response.** Give them substantially greater weight for `EXOSC8`/`EXOSC9` loss than for isolated `DIS3` or `RBM27` depletion. The distinction is consistent with disruption of particle architecture affecting multiple RNA-access routes; it does not establish complete independence from DIS3.

| HCT116 lesion | Additional UP weighting | DOWN weighting |
|---|---|---|
| Shared `EXOSC8`/`EXOSC9` ring disruption | `WNT10A`, `ADGRF3`, `C10orf95`, `ZNF425`, `TEX22`, `CLDND2` | `TACC2`, `RELL1`, `SNX10` |
| `EXOSC9` | `EPN3`, `C1QTNF6`, `GPR173`, `TJP3` | `GAS2L3`, `AIG1`, `TMEM51`, `CEP85`, `KIF20A`, `HDHD5`, `H3C4`, `INTS9`, `PBDC1` |
| `EXOSC8` | `PRRG2`, `LRRC37A3`, `FAM200A`, `AJM1` | `TAP2`, `SHQ1`, `KLHL2`, `CSRP1`, `TEAD4`, `WDR54`, `KIFBP`, `STEAP1`, `FAM111A` |
| `DIS3` | `C1QTNF6`, `ZBTB4`, `KIFC2`, `ZNF786`, `TMEM276`, `NR4A2`, `AGRN`, `MNT`, `MARVELD1`, `HOXB6` | `BBS7`, `TMEM209`, `TUBGCP5`, `MAP7D3`, `PBDC1`, `UACA`, `PM20D2`, `PKD2`, `E2F8`, `DNAJC15`, `AIFM2`, `PIBF1` |

The negative neighborhood is less uniformly shared. `PBDC1` links `EXOSC9` and `DIS3`, whereas `TACC2`, `RELL1` and `SNX10` favor the common ring comparison.

These are **stabilization-associated observations, not a validated direct-substrate inventory**. Recurrence across catalytic and structural lesions supports the predicted sign without identifying whether the measured species is an intact mRNA, a nonproductive isoform, a retained intermediate or a secondary transcriptional product. Preserve locus specificity: `WNT10A` does not establish canonical WNT activation, and `ADGRF3` does not establish a generalized adhesion or differentiation response.

## When processing failure becomes a checkpoint phenotype

Impaired rRNA maturation can disrupt the balance between productive ribosome assembly and ribosomal protein supply. If 5S RNP–MDM2 surveillance remains functional (`m16_pre60s`), this can recruit `[MOD-P53]` and subsequently `[MOD-E2F-REP]` and `[MOD-G2M]` contraction.

The magnitude of that cascade is **not** a proxy for the number of escaped surveillance substrates. Resolve the heterogeneous RNA accumulation and the physiological consequences of impaired maturation separately.

### HCT116: severe ring disruption

Strong ring lesions support extensive bidirectional responses. Preserve the common-exosome and ring-enriched increases even when the negative component shows pronounced proliferative withdrawal.

- **Checkpoint UP:** Complete supported `[MOD-P53]` coverage, with additional HCT116 weighting for `GDF15`, `TP53I3`, `CCNG1` and, in stronger responses, `PIDD1`.
- **Replication and division DOWN:** Extend `[MOD-E2F-REP]` and `[MOD-G2M]` through the associated fork-support, repair and chromosome-assembly neighborhoods. Useful additional candidates include `DSCC1`, `WDHD1`, `FANCA`, `BRIP1`, `RFWD3`, `POLQ`, `SLF1`, `NSMCE4A`, `CASP8AP2`, `HIRIP3`, `HJURP`, `SKA3`, `CKAP2L`, `KIF18B`, `NCAPG2`, `FBXO5` and `STIL`.
- **Selective additional effects:** `MAT2A`, `SRSF1`, `FBXO22`, `PNRC1` and `BCL2L1` can increase; `YARS1` and `DTD1` can decrease.

A substantial maturation defect does not require repression of `NPM1`, `NCL`, `FBL` or `NOP56`. Likewise, contraction of E2F-dependent output can occur without measurable loss of `E2F1`, `E2F2` or `MYC` RNA.

Several putative stress markers can instead fall, including `ATF4`, `SLC7A11`, `SLC3A2`, `HSPA1B`, `DNAJB1`, `HSPA5` and `FTL`. Do not use the severity of nuclear RNA accumulation to infer `[MOD-ISR]`, `[MOD-REDOX]`, `[MOD-CYTO-FOLD]` or `[MOD-ER-UPR]` induction.

For isolated `DIS3` depletion, retain the shared positive anchors but require evidence of sufficiently severe productive maturation failure before extending the full ring-associated checkpoint and chromatin response.

### HepG2: cap disruption with biosynthetic contraction

A consequential RNA-binding cap defect in HepG2 supports an extended to broad, **DOWN-skewed** response, approximately **450–900 or more changed genes** in the training-informed regime. This is a different balance of surveillance failure and growth withdrawal, not a smaller copy of the HCT116 ring response.

Selected RNA-handling transcripts can increase or remain relatively enriched, notably `TARDBP`, `ARGLU1`, `PNISR`, `SRSF1`, `PNN` and `MAT2A`, with `ZFC3H1` a further candidate. Selective `[MOD-P53]` induction can include `TP53I3` and `XPC` without conspicuous `CDKN1A` or `GDF15` induction.

| Supported DOWN branch | Additional HepG2 weighting |
|---|---|
| `[MOD-E2F-REP]` and `[MOD-G2M]`, including replication-coupled chromatin assembly | `SLBP`, `HAT1`, `ASF1A`, `CIT`, `FBXO5` |
| `[MOD-RIBO]` nucleolar production and selected RNA-processing capacity | `DHX33`, `NOC4L`, `RSL1D1`, `RPF2`, `SNRPF`, `SNRPB`, `SNRPA1`, `HNRNPAB`, `BCLAF1`, `SRSF2` |
| `[MOD-ANAB]` one-carbon, nucleotide and lipid investment | `ADSL`, `SRM`, `SLC25A1`, `SLC16A1`, `GFPT1` |
| `[MOD-ER-UPR]` maintenance contraction and selective mitochondrial investment | `SPCS3`, `SERP1`, `HSPA13`, `CRELD2`, `UBE2J1`, `UQCRC2`, `CYC1`, `MRPL1`, `MRPL32`, `CDK5RAP1` |

Retain the checkpoint-versus-proliferation split of **`RRM2B` UP / `RRM2` DOWN**. A second informative distinction is **`MTHFD2L` potentially UP / `MTHFD2` DOWN**. Selected `CTSD` induction can likewise coexist with reduced secretory investment.

Nucleolar contraction here carries more weight than in the HCT116 ring phenotype. It still does not imply uniform repression of cytosolic ribosomal proteins, elongation factors or all lipid-synthesis branches.

### K562: ring disruption without canonical p53 surveillance

K562 ring perturbations illustrate two observed response regimes: approximately **50–150 changes** with more restricted impairment and **300–600 or more** with broader disruption. Use the affected structural interface, residual particle function and compatible training evidence to distinguish them.

Across these regimes, useful increases include `NCBP2AS2`, `MAT2A` and `PCF11`. Selective decreases in `TOP2A`, `CCNB1`, `TPX2`, `HMMR` and `PTTG1` support partial `[MOD-G2M]` contraction without establishing uniform proliferative withdrawal.

**Restricted impairment.** Additional decreases can include `CENPF`, `CCNB2`, `CKS2`, `HMGB2`, `KIF4A`, `UBE2S` and `KPNA2`, while `MCM3`, `XRCC2` and `NABP1` can increase. Preserve this mixed replication–mitosis polarity rather than imposing comprehensive `[MOD-E2F-REP]` repression.

**Broader impairment.** Expand along two distinguishable axes:

- **Selected nuclear RNA increases:** `ARGLU1`, `PNISR`, `RBM26`, `UPF3A`, `OGT`, `CSTF3`, `PNN`, `PPP1R10`, `TUG1`, `LRIF1`, `EPM2AIP1`, `POLR3H`, `RBM12B`, `LTO1`, `ENDOV`, `YBEY`, `SETD2`, `ING5`, `SLF2`, `POLD4`, `KDM5B`.
- **Reduced mitotic, RNA-handling and translation investment:** Extend the supported late-cycle contraction to selected decreases in `NUCKS1`, `NUP93`, `IPO4`, `NCBP1`, `SSB`, `DTD1`, `SRSF6`, `NMD3`, `RPF1` and `LYAR`. The cytosolic `[MOD-RIBO]` branch favors **DOWN**, including selected `RPL`/`RPS` transcripts and `EEF1D`/`EEF1G`, rather than compensatory enrichment. `HSPA4`, `HSPH1` and `DNAJB1` can also fall.

The translation-associated decreases distinguish the broader regime and should not routinely accompany the restricted response. Neither regime requires wholesale histone accumulation or erythroid differentiation; `BLVRB` can decrease.

## Interpreting the measured RNA species

Three measurement features are especially consequential for exosome predictions:

1. **RNA selection.** Poly(A)-selected measurements can emphasize retained PAXT-sensitive products while missing much of the short-lived nonpolyadenylated and pre-rRNA phenotype. A small coding-gene response can conceal extensive nuclear surveillance failure.
2. **Feature boundaries and compartment.** Reads shared by a precursor and its mature product can mask defective trimming. Nuclear measurements enrich retained intermediates; whole-cell measurements dilute them with existing mature pools. Upstream or antisense accumulation matters only where the assay assigns it to the measured gene.
3. **Relative abundance.** Extensive accumulation of normally discarded RNA can lower the measured fraction of otherwise stable transcripts. Distinguish this compositional effect from coordinated checkpoint-associated repression using Core §5.3.

Direct substrate status is strongest when increased abundance accompanies delayed clearance, characteristic 3′ extensions or aberrant nuclear species, and dependence on the expected recruitment or catalytic route. Gene-level recurrence alone supports a directional prediction, not that stronger mechanistic claim.

**Recover the escaped RNA pool and the consequences of lost productive maturation independently.** A selective adaptor can expose an unusual set of transcripts without appreciable nucleolar stress; a terminal-trimming defect can impair ribosome production without a large annotated stabilization signature; common-particle failure can do both extensively.
