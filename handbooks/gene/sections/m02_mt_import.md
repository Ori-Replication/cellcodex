# Mitochondrial Protein Import, Membrane Organization and Proteostasis

## Identify the interrupted step in mitochondrial protein biogenesis

Most mitochondrial proteins are synthesized in the cytosol, delivered to the outer membrane, translocated or inserted into the appropriate compartment, and processed into functional proteins. The predictive distinction is **which precursor classes lose access to their destination, where unproductive intermediates accumulate, and whether the lesion compromises the membrane environment required for further import**.

| Interrupted step | Proximal consequence | Characteristic response |
|---|---|---|
| Selective precursor delivery or receptor recognition | Particular clients fail to reach the outer membrane | Focal mitochondrial RNA loss or selective stress adaptation |
| TOM conducting pore | Reduced passage of multiple precursor classes | Can remain surprisingly compact, with approximately 10–40 detected changes in buffered cases |
| Shared TIM23 translocase or matrix import motor | Matrix protein deprivation coupled to precursor accumulation and impaired folding | Potentially systemic, often with extensive biosynthetic repression |
| Common precursor cleavage | Imported proteins remain improperly matured | Substantial matrix proteotoxicity, adaptive transcription and secondary growth contraction |
| Substrate-selective translocase accessory or local intermembrane-space maintenance | Restricted client instability or compartmental stress | Often a mixed response of approximately 50–160 genes unless the defect propagates |
| Prohibitin scaffold or consequential phospholipid-transfer defect | Loss of the membrane environment supporting insertion, assembly and turnover | Broad bidirectional remodeling, reaching approximately 900–2,000+ genes in responsive training contexts |

The compact and broad regimes reflect observed dependencies, not intrinsic limits on particular complexes. A partially depleted conducting pore can retain sufficient throughput, whereas loss of a shared chaperone can compromise both newly imported and resident proteins.

Route primary mitochondrial RNA-expression defects to `m01_mt_expression` and direct respiratory or metabolite-carrier defects to `m03_mt_energy`. Here, mitochondrial RNA depletion and respiratory insufficiency are potential **consequences of failed protein delivery or membrane maintenance**.

## Precursor delivery and outer-membrane entry

### TOM recognition and passage

`TOMM20` and `TOMM22` participate in recognizing amphipathic presequences. `TOMM70` preferentially assists delivery of hydrophobic, internally targeted precursors bound to cytosolic chaperones. `TOMM40` provides the principal outer-membrane channel. Subsequent routes diverge toward the TIM23 presequence pathway, small TIM–TIM22 carrier insertion, intermembrane-space oxidative folding or outer-membrane assembly.

Overlapping recognition routes, residual channel capacity and precursor turnover can limit the nuclear response even when mitochondrial protein delivery is impaired. In this compact regime, the most conspicuous consequence can be selective loss of mitochondrially encoded RNA, consistent with diminished support for organelle gene expression.

| Response | Candidate RNA changes in the compact regime |
|---|---|
| **DOWN — mitochondrial RNA** | `MT-CO1`, `MT-CO3`, `MT-CYB`, `MT-ATP6`, `MT-ND3`, `MT-ND4`, `MT-ND4L`, `MT-ND5`, `MT-ND6` |
| **UP — selective growth restraint** | `EIF4EBP1` particularly with receptor-level stress; `DDIT4` with more consequential channel impairment |
| **DOWN — broader pore impairment** | `MT-CO2`, `MT-ND2`, `NDUFA10`, `CAD` |

This pattern need not extend to nuclear respiratory genes, mitoribosome production or proliferative withdrawal. `STMN1` and `PRIM1` can even increase. Distinguish measurable mitochondrial RNA loss from reduced import of the corresponding nuclear-encoded machinery: the latter does not establish repression of its own transcripts.

Recruit `[MOD-CYTO-FOLD]` only if unimported precursors impose a substantial cytosolic folding burden. Neither cytosolic heat shock nor induction of matrix chaperones is necessary for the compact TOM phenotype.

### TTC1: a qualified targeting association

`TTC1` is a tetratricopeptide-repeat cochaperone implicated in the targeting and biogenesis of selected mitochondrial membrane proteins. Treat it as a **precursor-delivery-associated factor**, not a constitutive TOM or TIM subunit. Its broader cochaperone functions leave room for mitochondrial-independent effects.

In **HCT116**, `TTC1` depletion affects approximately 230 genes and partially resembles `TIMM44` and `PRELID1` depletion, with substantially weaker overall convergence than the shared import–membrane lesions.

- **UP:** `SPRR2D`, `GRAMD1B`, `CHAC1`, `ALDH2`, `ATP2C2`, `MAP1B`, `OSMR`, `SLFN5`, `ELL2`, `NR1D1`, `PABPC1L`, `SESN2`.
- **DOWN:** `ADAM19`, `MANBA`, `BCAS4`, `HOXA7`, `CSTF2`, `HOXB7`, `BDNF`, `ERCC3`, `NHERF1`, `DHRS4`, `TUBB3`, `FANCB`.

`SPRR2D` and `SLFN5` induction with `BDNF` repression connects this response to the HCT116 import–membrane neighborhood. `CHAC1` and `SESN2` support selective stress adaptation. The full `LCN2`–`SPRR2D`–`SLPI` combination and extensive matrix-motor-associated repression are not required.

## Presequence translocation and the matrix import motor

### Shared TIM23–motor failure

The inner-membrane electrical potential favors entry of positively charged presequences through TIM23. The matrix-facing import motor uses ATP-dependent chaperone cycling to sustain productive translocation.

`TIMM44` couples the motor to the translocase. `HSPA9`, the mitochondrial Hsp70, binds emerging polypeptides; J-domain regulators including `DNAJC19` and `DNAJC15` modulate ATP hydrolysis, while GRPEL-family nucleotide-exchange factors support substrate release and renewed cycling. TIMM17 paralogs and alternative regulators can provide partial buffering.

A consequential motor lesion creates two simultaneous deficits: **fewer functional proteins reach the matrix, and the capacity to handle incoming or incompletely folded proteins becomes limiting**. Unlike a selective receptor defect, this can impair multiple mitochondrial pathways while generating a substantial adaptive response outside the organelle.

| Branch | Directional evidence for shared translocation failure |
|---|---|
| Stress and metabolic adaptation | **UP:** `[MOD-ISR]`, particularly `DDIT3`, `DDIT4`, `TRIB3` and the serine–mitochondrial one-carbon branch. `ATF5` and `HSPA9` can rise with sustained organelle proteostasis demand when their respective functions remain available. |
| Mitochondrial RNA | **DOWN:** `MT-CO1`, `MT-CO2`, `MT-CO3`, `MT-CYB`, `MT-ATP6`, `MT-ND2`, `MT-ND4`, `MT-ND4L`; additionally `MT-ND6` in broader responses. |
| Nuclear mitochondrial capacity | **DOWN:** `NDUFS5`, `SDHD`, `UQCRQ`, `ATP5PF`, `ATP5MC3`; extend where coherent to `NDUFAF8`, `UQCR11`, `ATP5F1D`, `ATP5MF`, `TIMM17A`, `TFB2M`, `MRPL14`, `AURKAIP1`, `CLUH`, `PRELID1`. |
| Proliferative withdrawal | **DOWN:** `[MOD-E2F-REP]` and `[MOD-G2M]` when supported, with additional candidates `CDC25A`, `LIG1`, `PTTG1`, `KPNA2`, `DSN1`, `CETN2`, `POC1A`, `ARHGAP11A`, `LMNB2`. |
| Nucleolar and RNA-handling investment | **DOWN:** the production arm of `[MOD-RIBO]`, including `UBTF`, `GNL3`, `BMS1`, `NSUN2`; broader contraction can involve `GTF3C5`, `TSR2`, `POP7`, `SURF6`, `POLR2F`, `DDX1`, `EXOSC7`, `SRSF7`, `DHX15`, `PRMT5`, `YBX1`. |
| Growth-associated folding and carbon metabolism | **DOWN:** `CCT3`, `CCT7`, `LDHA`, `ENO1`, `TPI1` when biosynthetic demand contracts. |

The mitochondrial RNA pattern differs from the compact outer-membrane phenotype: `MT-ND1`, `MT-ND3`, `MT-ND5` and `MT-ATP8` need not decline with the stronger motor-associated markers. Increased reliance on glycolysis can coexist with decreased glycolytic-enzyme RNA if overall biomass production falls.

Within `[MOD-ISR]`, `PHGDH`, `PSAT1`, `SHMT2` and `MTHFD2` can rise together without obligatory recruitment of `PSPH`, `SLC7A5`, `ATF3` or `GDF15`. Do not infer compensatory `SLC25A4` or `SLC25A5` induction from impaired mitochondrial energy supply alone.

### HSPA9: joint failure of import and resident-protein folding

`HSPA9` depletion removes both an import-motor function and a chaperone for proteins already inside the matrix. The second defect distinguishes it from motor-coupling lesions for which increased `HSPA9` expression remains a plausible adaptation.

In **K562**, the approximately 2,000-gene `HSPA9` response most closely resembles `PHB2` loss among the relevant mitochondrial perturbations, with additional substantial resemblance to `DNAJC19` depletion and to stress states following `EIF2S1` or `EIF2B4` impairment.

Beyond the shared motor response, K562 supports:

- **UP:** `ATF5`, `EDEM1`, `PTPN9`, `PLEKHO1`, `CMTR2`, `GDI1`, `PLXNA1`, `HLCS`, `HSDL1`, `TLE4`, `IRF1`, `MRTFB`.
- **DOWN:** `CDC25A`, `BAP1`, `EDC4`, `ZW10`, `PIGW`, `DGCR8`, `FANCM`, `PPP2R1A`, `GTF3C4`, `TEX10`, `DCAF1`, `CENPO`.

`ATF5` induction helps distinguish sustained mitochondrial proteostasis demand from compact outer-membrane dysfunction. `EDEM1` induction suggests recruitment of additional quality-control machinery but does not independently establish `[MOD-ER-UPR]`. The extensive RNA-handling and genome-maintenance response is particularly sensitive to cell context; see the K562–HepG2 reversals below.

### ROMO1: selective translocase-associated dysfunction

`ROMO1` contributes to human TIM23 organization and efficient import of particular substrates, notably the inner-membrane protease `YME1L1`. Impaired delivery of such clients can alter local proteostasis and membrane remodeling without equivalently restricting all matrix-directed precursors.

In **HEK293T**, `ROMO1` depletion supports a comparatively compact response of approximately 100 genes.

| Direction | Empirical neighborhood |
|---|---|
| **UP — stress and metabolic adaptation** | `CHAC1`, `ALDH1L2`, `GPT2`, `ASS1`, `SESN2`, `STC2`, `PCK2` |
| **UP — additional context-specific outputs** | `GYPC`, `DDR2`, `TSC22D3`, `SERPINF1`, `PTPN13` |
| **DOWN** | `PDE9A`, `NPAS1`, `HSPA1B`, `INSIG1`, `GAL`, `POLR1C`, `AKAP8`, `GTPBP8`, `ELOA`, `BCKDK`, `RNH1`, `TOMM34` |

The `CHAC1`–`SESN2` response accompanied by `ALDH1L2`, `GPT2`, `ASS1` and `PCK2` is more informative here than a full matrix-motor signature. `HSPA1B` can decrease. Neither the historical ROS association of ROMO1 nor its translocase membership establishes generalized `[MOD-REDOX]`, broad mitochondrial RNA depletion or extensive mitotic repression.

## Precursor cleavage and local protein quality control

### Common versus substrate-selective maturation

The mitochondrial processing peptidase, comprising `PMPCA` and catalytic `PMPCB`, removes targeting sequences from many imported precursors. Subsequent processing by enzymes such as `MIPEP` or `XPNPEP3` generates mature N termini for more restricted substrate classes.

**Failure of common first cleavage leaves proteins inside the organelle but unable to mature normally.** This distinguishes it from failed delivery and increases the weight of matrix chaperoning and disposal responses. A secondary peptidase defect warrants comparable breadth only if its client set creates a shared functional bottleneck.

Substantial common-processing failure can produce a strongly repression-weighted response exceeding 800 genes, with a relatively developed adaptive arm:

- **UP — maturation stress:** `HSPA9` and `LONP1`, alongside `[MOD-ISR]` stress feedback and serine–folate adaptation. Transcriptional reinforcement of `ATF4` and `EIF4EBP1` is plausible in this regime but requires evidence beyond reduced translation.
- **UP — reducing capacity and disposal:** supported branches of `[MOD-REDOX]` and `[MOD-STRESS-AUTO]`, particularly cystine/glutathione support and selective cargo handling. Additional candidates include `GFPT1`, `GHITM`, `HSPA13`, `PFDN2` and `ZFAND1`.
- **DOWN — mitochondrial capacity:** `MT-CO2`, `MT-CO3`, `MT-CYB`, `MT-ND5`, `MT-ND6`, `NDUFS5`, `NDUFA2`, `ATP5MC3`, `UQCRQ`, `MRPL14`. Broader contraction can reach `ATP5F1E`, `ATP5MF`, `UQCR10`, `COX16`, `TOMM5`, `MRPL17`, `MGME1`, `ECHS1`, `NNT`, `NME4` and `SLC25A10`.
- **DOWN — replication, division and RNA processing:** supported `[MOD-E2F-REP]` and `[MOD-G2M]` contraction, extending to `SPDL1`, `PMF1`, `DIAPH3`, `ARHGAP11A`, `PRIM2`, `RECQL`, `CENPS`, `LSM5`, `SNRPD3` and `SNRPC`.

Selected translation-associated transcripts, including `EIF1`, `EIF4G3`, `RACK1`, `RPL9`, `RPL26` and `RPL5`, can instead increase. In lipogenic HepG2 contexts, fatty-acid and sterol branches of `[MOD-ANAB]` can decline together with `DBI`, `IDI1`, `ERG28` and `ACSL4`. This is secondary loss of anabolic investment, not direct feedback from precursor cleavage.

`FDXR` can decrease with mitochondrial metabolic capacity in the absence of a stronger `[MOD-P53]` signal. Neither `ATF5` induction nor repression of `TIMM17A`, `TIMM10`, `VDAC1` and `PRELID1` is obligatory in the processing phenotype.

### Folding, degradation and membrane proteases

Distinguish the supply of nonproductive intermediates from the capacity to remove them:

- **Matrix folding:** `HSPA9` and the `HSPD1`–`HSPE1` chaperonin system act at different stages of client maturation. Loss of a shared folding function can impair numerous newly imported proteins.
- **Matrix proteolysis:** `LONP1` and the CLPXP machinery control clearance and regulated turnover. Stabilization of particular substrates can dominate over a generalized folding response.
- **Inner-membrane proteolysis:** `YME1L1` exposes its catalytic machinery to the intermembrane space, whereas `AFG3L2`-containing m-AAA complexes act from the matrix side. Their accessible substrates and effects on membrane remodeling differ.

Escalate a local quality-control lesion when impaired proteolysis or folding destabilizes shared membrane architecture or protein-biogenesis capacity. `HSPA9` and `LONP1` induction is most defensible during unresolved maturation stress; `HSPD1`, `HSPE1`, `TRAP1` and `GRPEL1` can instead decline during widespread biosynthetic contraction.

## Intermembrane-space homeostasis

Small TIM chaperones shield hydrophobic precursors in transit toward membrane insertion. The `CHCHD4`–`GFER` oxidative folding relay promotes retention and maturation of appropriate cysteine-containing substrates. Loss of either system can affect an entire precursor class, whereas defects in local membrane contacts, proteolysis or compartmental maintenance may remain much narrower.

For **local intermembrane-space dysfunction without a shared translocation bottleneck**, favor selective membrane-handling and recycling responses with possible partial mitotic contraction.

| Direction | Preferred candidates | Conditional extensions |
|---|---|---|
| **UP** | `CEBPB`, `GHITM`, `GABARAPL1`, `OSTM1`, `ATP6V1D` | `SUCO`, `REEP5`, `SARAF`, `G6PD`, `NDFIP2`, `CD63`, `ORMDL2` |
| **DOWN** | Selected `[MOD-G2M]` members, `TMPO`, `REEP4`, sometimes `MCM3` | `METTL8`, `CLPB`, `TRAP1`, `SDF2L1`, `TXNDC11`, `EXOSC8`, `GEMIN7`, `MYBBP1A`, `WDR77`, `MTA1` |

`REEP5` can rise with membrane-homeostasis demand while the more mitosis-associated `REEP4` falls. Partial late-cycle repression need not extend to the entire replication program.

Local intermembrane-space stress is particularly weak evidence for loss of hepatic identity in HepG2. Preserve differentiated albumin, apolipoprotein and coagulation-factor expression unless an independent secretory or lineage change supports their repression.

## Inner-membrane scaffolding and phospholipid transfer

### Prohibitin-dependent membrane proteostasis

`PHB1` and `PHB2` form an inner-membrane scaffold that organizes the local lipid and protein environment. Its disruption can alter membrane-protein stability, protease access, respiratory assembly and cristae maintenance without directly blocking precursor recognition or removing a respiratory enzyme.

Consequential prohibitin loss favors **simultaneous adaptive induction and extensive withdrawal from mitochondrial and growth-associated investment**.

| Branch | Directional emphasis |
|---|---|
| Stress and nutrient adaptation | **UP:** `[MOD-ISR]`, often including `ATF5`, `DDIT4`, `EIF4EBP1` and coordinated serine synthesis. Unlike some motor defects, `PSPH` can join `PHGDH` and `PSAT1`. |
| Reducing capacity and clearance | **UP:** supported `[MOD-REDOX]` and `[MOD-STRESS-AUTO]` branches, with `IDH1`, `GFPT1`, `FTH1`, `MAP1LC3B` and `SQSTM1` among the candidates; selectively `DNAJB9`. |
| Mitochondrial RNA | **DOWN:** `MT-CO1`, `MT-CO2`, `MT-CO3`, `MT-ATP6`, `MT-ND4`, `MT-ND4L`. |
| Mitochondrial protein-biogenesis capacity | **DOWN:** `NDUFS5`, `ATP5PF`, `ATP5MC3`, `VDAC1`, `MRPL14`, `MRPL24`, `HSPE1`, `TRAP1`, `GRPEL1`; potentially `AURKAIP1`, `RBFA`, `TBRG4`, `TIMM17A`, `PRELID1`. |
| Proliferation and nucleotide demand | **DOWN:** supported replication and late-cycle programs, with `MYC`, `CDC25A`, `RRM1`, `RFC2`, `LIG1`, `NME2`, `SKA3`, `PRR11`, `NUDC`, `PARP1` and `AHCTF1` as additional candidates. |

The one-carbon response can split by compartment: mitochondrial `SHMT2` and `MTHFD2` rise with adaptive demand while cytosolic `MTHFD1` declines with proliferation. Likewise, `MT-CYB`, `NDUFA6`, `NDUFB1` and `MRPL40` need not follow the stronger mitochondrial repression markers. `ASNS` is prominent in some HCT116 responses but is not a universal consequence of prohibitin failure.

### Ribosomal-protein RNA enrichment despite declining ribosome production

A distinctive severe-prohibitin phenotype is a split within `[MOD-RIBO]`:

| Direction | Empirical neighborhood |
|---|---|
| **UP — mature cytosolic ribosomal-protein and associated transcripts** | `RPS3A`, `RPS27`, `RPS8`, `RPS6`, `RPS12`, `RPL37`, `RPL36A`, `RPL13`, `RPLP1`, `RPL28`, `RPL37A`, `EEF1A1`, `TPT1` |
| **DOWN — ribosome assembly and translation machinery** | `PES1`, `DIMT1`, `URB1`, `SURF6`, `RUVBL2`, `EIF4A1`, `EIF4A2`, `EIF2B3`, `NSUN2`, `DOHH` |
| **DOWN — folding and RNA handling** | `HSPA8`, `CCT3`, `CCT6A`, `CCT7`, `CCT8`, `SNRPB`, `SNRPE`, `GEMIN6`, `EFTUD2`, `HNRNPA2B1`, `PABPC4`, `YBX1`, `EXOSC7` |

Relative enrichment or altered stability of mature ribosomal-protein transcripts can coexist with declining nucleolar investment and translational restraint. Preserve this split where observed rather than forcing one direction across the entire translation apparatus.

### PRELID1–TRIAP1 phosphatidic-acid transfer

The `PRELID1`–`TRIAP1` complex transfers phosphatidic acid across the intermembrane space to support inner-membrane phospholipid synthesis, including cardiolipin production. Depletion can compromise protein insertion, translocase organization, cristae architecture and the stability of membrane assemblies.

A consequential `PRELID1` dependency therefore resembles shared import or scaffold failure more closely than a narrowly isolated lipid-synthetic defect. In HCT116, its response approaches the breadth of `TIMM44` depletion and shares prominent induction with `PHB1` depletion.

Prioritize membrane-dependent proteostasis stress over obligatory induction of cardiolipin-synthesis genes, fatty-acid synthesis or sterol remodeling. Different PRELI-domain proteins can transfer different lipid substrates; their phenotypes need not match `PRELID1`. When `TRIAP1` is a downstream readout rather than the perturbation, resolve its lipid-transfer role against checkpoint-dependent regulation using Core §5.2.

## Convergence with cytosolic translation stress

A mechanistic bridge from mitochondrial dysfunction to `[MOD-ISR]` is **altered DELE1 processing or trafficking → activation of cytosolic EIF2AK1/HRI → eIF2α phosphorylation → selective translation of adaptive regulators**. OMA1-dependent DELE1 cleavage provides one route under appropriate mitochondrial stress. Impaired import can also alter the availability of DELE1 for cytosolic signaling.

This explains why mitochondrial precursor-handling and membrane lesions can resemble direct eIF2 or eIF2B perturbations without sharing the initiating defect.

- Use convergent `DDIT3`, `TRIB3`, `DDIT4` and serine–one-carbon responses to strengthen the adaptive branch. Preferential ATF4 translation does not require increased `ATF4` RNA.
- Retain mitochondrial RNA depletion, client-specific maturation defects and membrane-dependent responses as separate evidence. A secondary decline in `EIF2B3` RNA during scaffold failure does not identify direct exchange-factor impairment.
- Selective `CHAC1` or `SESN2` induction can occur without widespread growth contraction. Conversely, a shared import bottleneck can suppress hundreds of biosynthetic transcripts with only a restricted positive stress response.

Use `m21_eif2` for direct ternary-complex or nucleotide-exchange defects and `m20_charging` for aminoacylation failure. Their archive records can inform the convergent adaptation, not substitute for the mitochondrial lesion.

## HCT116: the shared import–membrane induction neighborhood

HCT116 shows strong empirical convergence across three distinct lesions: `TIMM44` motor coupling, `PRELID1` phosphatidic-acid transfer and `PHB1` inner-membrane scaffolding.

**Prioritize `LCN2`, `SPRR2D` and `SLPI` UP, followed by `ERICH2` and `CLGN` UP.** This epithelial and secretory stress neighborhood is more informative for these HCT116 perturbations than automatic completion of a generic mitochondrial chaperone or ISR signature.

| HCT116 perturbation | Detected changes | Additional preferential UP | Preferential DOWN |
|---|---:|---|---|
| **`TIMM44`** | 915 | `FGF19`, `GTPBP2`, `NIBAN1`, `CALB2`, `SLFN5`, `KCNG1`, `PXK` | `POMK`, `BMP4`, `NLRP2`, `MAGEA3`, `KARS1`, `TUBD1`, `PWP2`, `BDNF`, `DUS3L`, `ST14`, `ITPK1`, `S100A4` |
| **`PRELID1`** | 976 | `STK32A`, `LURAP1L`, `PIP5KL1`, `ABLIM3`, `CTH`, `IL20RB`, `ASNS` | `ZNF22`, `TTC39C`, `FUCA2`, `TGDS`, `CFL2`, `KARS1`, `ATP11C`, `HDHD5`, `PHB1`, `NHERF1`, `MYG1`, `GEMIN4` |
| **`PHB1`** | 1,412 | `LURAP1L`, `ASNS`, `FGF19`, `GTPBP2`, `SLFN5`, `UPP1`, `MAP1B` | `TMEM51`, `RIPOR1`, `H3C4`, `HTR7`, `CCNE1`, `BMP4`, `MYO1B`, `PKP2`, `TSPAN6`, `BDNF`, `BLTP3B`, `GJC1` |

The pairwise overlaps discriminate related lesions:

- **`TIMM44` and `PHB1`:** `FGF19`, `GTPBP2` and `SLFN5` UP with `BMP4` and `BDNF` DOWN.
- **`PRELID1` and `PHB1`:** `LURAP1L` and `ASNS` UP; `PRELID1` additionally supports `CTH` induction.
- **`TIMM44` and `PRELID1`:** `KARS1` DOWN despite convergence with some charging-stress outputs.
- **`PRELID1` specifically:** `PHB1` can decline rather than rise compensatorily.

`PHB1` and `PRELID1` responses substantially resemble `EIF2B3` depletion, while `TIMM44` and `PHB1` also resemble compromised cytosolic aminoacylation. The shared outputs support convergent adaptation to inefficient protein biogenesis, not direct inhibition of eIF2B or proof of amino-acid starvation.

Likewise, `LCN2` and `SLPI` induction does not establish a generalized inflammatory or antimicrobial program. Retain `FGF19` and `CLGN` as context-specific outputs without inferring wholesale differentiation or secretory-lineage remodeling.

## K562 versus HepG2: HSPA9 and PHB2 polarity reversals

Both lesions produce systemic responses in the Replogle–Nadig training references, but their relative breadth and individual transcript directions differ.

| Perturbation | K562 detected changes | HepG2 detected changes | Shared transcripts with opposite signs |
|---|---:|---:|---:|
| `HSPA9` | 1,999 | 2,286 | 110 |
| `PHB2` | 2,084 | 1,305 | 55 |

| Perturbation | **UP in K562; DOWN in HepG2** | **DOWN in K562; UP in HepG2** |
|---|---|---|
| **`HSPA9`** | `RILPL2`, `IFI35`, `DPYSL2`, `FUCA1`, `NHLRC3`, `CREB3L2`, `NET1`, `CTDSP2`, `TACC1`, `ARID4A` | `DDX10`, `UTP25`, `SLC35F2`, `BTG3`, `IVNS1ABP`, `ZNF639`, `RRAS2`, `TTLL12`, `C1GALT1`, `UTP4` |
| **`PHB2`** | `DPYSL2`, `TRAM2`, `DNAJC4`, `CREB1`, `CREB3L2`, `CPD`, `NPC2`, `ZDHHC12`, `ABI2`, `PIAS1` | `KLF16`, `MORC2`, `SOX4`, `YRDC`, `HCCS`, `HDDC2`, `NAA20`, `TRMT1`, `SLC2A1`, `UTP11` |

**`DPYSL2` and `CREB3L2` are the strongest recurrent polarity anchors:** both increase in K562 and decrease in HepG2 after either lesion. Their recurrence across import-motor and scaffold failure favors a context-dependent response to severe mitochondrial proteostasis stress over a unique molecular consequence of either target.

Three branches require particular care:

- **Nucleolar investment:** `DDX10`, `UTP25` and `UTP4` after `HSPA9` depletion, and `UTP11` after `PHB2` depletion, fall in K562 but rise in HepG2. Selective nucleolar compensation can coexist with broader biosynthetic contraction.
- **Membrane and secretory maintenance:** the `PHB2`-associated reversals of `TRAM2`, `DNAJC4`, `CPD` and `NPC2` argue against assigning uniform induction to this branch simply because mitochondrial proteostasis is impaired.
- **Glucose utilization:** `SLC2A1` falls in K562 but rises in HepG2 after `PHB2` depletion. An increased energetic need for glycolysis does not settle glucose-transporter RNA polarity.

For transfer beyond these references, preserve the distinction between **shared import or membrane failure, convergent translation-stress adaptation, and context-dependent remodeling of nucleolar, secretory and metabolic investment**. The first establishes the lesion's potential leverage; the latter two determine which portions of a broad response retain their direction.
