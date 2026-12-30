# 20S/26S Proteasome Execution and NFE2L1 Recovery

The central predictive variable is **residual capacity to convert engaged protein substrates into peptides**. A cell can retain substrate recognition while losing the ability to remove ubiquitin chains, unfold proteins, translocate them into the core or hydrolyze them. An essential 19S ATPase defect can therefore resemble catalytic 20S failure more closely than loss of a partially redundant receptor on the same regulatory particle.

**Loss of productive degradation capacity → accumulation of undegraded substrates and reduced NFE2L1 turnover → compensatory proteasome production and alternative clearance → conditional withdrawal from proliferation and biomass production.**

Resolve three consequences separately:

- **Proteasome recovery:** Coordinated induction of constitutive 20S and 19S machinery when NFE2L1 activation remains competent.
- **Substrate burden:** Ubiquitin replenishment, extraction, sequestration, alternative disposal and selective proteotoxic protection.
- **Demand reduction:** Contraction of proliferative, nucleolar and anabolic investment. After severe execution failure, this can account for substantially more responsive transcripts than proteasome recovery itself.

Upstream substrate tagging, ligase specificity and cullin regulation belong to `m12_ubiquitin`; ER-specific recognition and retrotranslocation to `m06_er_quality`; defective chaperonin-mediated client folding to `m10_cytoskeletal_folding`. The distinguishing lesion here is impaired degradation **at the proteasome** or failure of its dedicated recovery pathway.

## Locate the execution bottleneck

The constitutive 20S core contains four stacked heptameric rings arranged α–β–β–α. The outer α rings gate entry; the inner β rings enclose the proteolytic chamber. One or two 19S regulatory particles couple substrate recognition and ATP-dependent processing to this chamber.

| Impaired machinery | Immediate consequence | Predictive distinction |
|---|---|---|
| `PSMA1`–`PSMA7` | Defective α-ring assembly, stability, gating or regulatory-particle docking | Loss of mature cores can compromise both free 20S and capped 26S activity. |
| `PSMB1`–`PSMB7` | Defective β-ring construction, maturation or catalysis | Subunit depletion can compromise the entire chamber rather than one cleavage activity. |
| `POMP`, `PSMG1`–`PSMG4` | Inefficient assembly of mature 20S particles | Existing mature cores can buffer an assembly defect until replacement becomes limiting. |
| `PSMC1`–`PSMC6` | Impaired engagement, ATP-dependent unfolding, gate opening or translocation | An obligatory motor defect can reproduce the full core-insufficiency response. |
| `PSMD14` | Failed translocation-coupled ubiquitin-chain removal | Shared execution bottleneck even when recognition and core catalysis remain possible. |
| Structural 19S base or lid components | Reduced particle integrity, coupling or productive 26S assembly | Severity depends on residual holocomplex function, not the absence of a catalytic domain. |
| `PSMD4`, `ADRM1` and other recognition interfaces | Reduced capture or delivery of particular ubiquitinated substrates | Alternative receptors and shuttles can preserve substantial throughput. Check for additional structural functions before assuming redundancy. |

### Core assembly versus selective catalytic loss

The principal constitutive catalytic subunits are `PSMB6` (β1, caspase-like), `PSMB7` (β2, trypsin-like) and `PSMB5` (β5, chymotrypsin-like). Precursor maturation exposes their catalytic N-terminal threonines.

Selective inhibition of one activity can leave substantial residual cleavage capacity. CRISPRi depletion of the corresponding structural subunit can instead impair ring assembly and reduce the supply of all three active sites. Conversely, depletion of a noncatalytic β subunit can be severe if it prevents chamber formation. **Do not rank core-subunit leverage by catalytic activity alone.**

### Recognition versus mechanical commitment

The 19S particle recognizes substrates through overlapping interfaces, including `PSMD4`/RPN10, `ADRM1`/RPN13 and `PSMD2`/RPN1, and through interactions with substrate shuttles. Productive degradation additionally requires capture of an accessible initiation region by the heterohexameric PSMC motor. Receptor overlap cannot substitute for a defective shared motor.

`PSMD14`/RPN11 is the catalytic metallodeubiquitinase of the lid. Its removal of substrate-linked ubiquitin chains is coupled to translocation. Substantial depletion can obstruct degradation itself, not merely reduce free ubiquitin supply.

The associated deubiquitinases `USP14` and `UCHL5` instead have context-dependent effects on chain editing, substrate residence and commitment. Their loss can impair processing of particular substrates or relieve inhibitory regulation. Neither is an automatic functional equivalent of `PSMD14`.

## NFE2L1-dependent proteasome recovery

NFE2L1, often called NRF1 in the proteostasis literature, is synthesized as an ER membrane-associated precursor. After extraction into the cytosol, it ordinarily undergoes rapid proteasomal destruction. When degradation capacity falls, more precursor can escape destruction and undergo the processing required for transcriptional activity.

Recovery depends on **VCP-mediated extraction, NGLY1-mediated deglycosylation and sequence editing, and DDI2-mediated proteolytic processing**. Active NFE2L1 accumulates in the nucleus and cooperates with small MAF proteins to induce proteasome transcription.

The most informative readout is **coordinated UP across both particles**. After ATPase depletion, look for core induction; after catalytic-core depletion, look for regulatory-particle induction. Modest concordant increases across several functional groups are more informative than a large isolated increase in one subunit.

| Recovery branch | Priority UP candidates | Additional coordinated UP candidates |
|---|---|---|
| 20S α ring | `PSMA1`, `PSMA5`, `PSMA7` | `PSMA2`, `PSMA3`, `PSMA6` |
| 20S β ring | `PSMB4`, `PSMB5`, `PSMB6`, `PSMB7` | `PSMB3` |
| 19S ATPase motor | `PSMC1`, `PSMC2`, `PSMC4`, `PSMC6` | `PSMC3`, `PSMC5` |
| 19S non-ATPase machinery | `PSMD1`, `PSMD13` | `PSMD2`, `PSMD3`, `PSMD6`, `PSMD7`, `PSMD8`, `PSMD11`, `PSMD12`, `PSMD14` |
| Assembly and substrate engagement | `POMP`, `ADRM1` | `SEM1`, `ZFAND5` in compatible regulatory-particle responses |

Exclude the silenced target itself. Induction of its partners remains plausible even if the missing subunit prevents productive assembly.

### Recovery exceptions

- **Sensor activity is not sensor RNA.** Increased NFE2L1 survival and processing need not increase `NFE2L1` RNA. `NFE2L3` can decline despite active recovery.
- **A failed recovery pathway changes the prediction.** Direct loss of NFE2L1 or indispensable activation machinery can leave a substantial substrate burden with weak or absent cross-particle induction. Severe loss of transcriptional competence can also limit recovery.
- **Assembly and accessory factors need separate signs.** `PSMG1`, `PSMG3` and `UCHL5` can decrease during severe insufficiency. `PSMD5`, `PSMD9`, `PSMD10` and `PSME3` are unreliable automatic extensions. `SEM1` is more credible in a recovery-dominant regulatory-particle response than as an invariant marker of core failure.
- **Constitutive recovery is distinct from immunoproteasome conversion.** Selective `PSME1` induction can accompany regulatory-particle disruption. It does not establish interferon signaling or coordinated induction of `PSMB8`, `PSMB9` and `PSMB10`.

## Empirical distinction: shared execution failure versus buffered recognition

### HepG2: convergence of motor and catalytic failure

In HepG2, depletion of `PSMC5`/RPT6 and `PSMB5` produced approximately **2,600 differentially expressed genes each**, with transcriptome-wide cosine similarity of about **0.73**. Both responses also closely resembled `PSMA4` depletion, with additional concordance to `PSMC4` and `PSMD14` disruption.

The motor and catalytic lesions interrupt different reactions but converge on loss of productive degradation throughput. These records support an extreme, bidirectional response under comparable conditions, with extensive proliferative repression that can outweigh recovery-associated induction. They are particularly valuable functional neighbors for an obligatory assembly or processing defect whose severity is otherwise uncertain.

**Shared HepG2 responders beyond canonical proteasome recovery:**

| Direction | Empirical neighborhood |
|---|---|
| **UP — particularly informative** | `FBXO8`, `FBXO30`, `INO80B` |
| **UP — additional shared responders** | `WDSUB1`, `PHF1`, `AGTPBP1`, `TUBA4A`, `SLC38A6`, `NIPAL3` |
| **DOWN — accompanying repression** | `XXYLT1`, `SKI` |

These are empirical associations, not established direct NFE2L1 targets. `FBXO8` and `FBXO30` induction does not imply generalized E3-ligase induction. `INO80B` can rise during widespread contraction of replication-associated chromatin investment. Likewise, `TUBA4A` and `AGTPBP1` induction can coexist with substantial spindle and kinetochore repression.

Retain target-specific secondary preferences within this shared response:

| HepG2 perturbation | Additional UP evidence | Additional DOWN evidence |
|---|---|---|
| `PSMC5` | `SNX29`, `TLCD5`, `MLLT11` | `SPC25`, `ASF1B`, `DLGAP5`, `KIFC1`, `RBFOX2`, `ADGRA3`, `HES1`, `MYCBP`, `WDR82`, `THAP12` |
| `PSMB5` | `ETFDH`, `TRIM23`, `RNF185` | `TROAP`, `METTL1`, `E2F1`, `RMI2`, `CLSPN`, `TWNK`, `KIF15`, `KIF14`, `CARNMT1`, `NDC80` |

The differences refine gene-level membership; they do not establish opposing motor- and core-specific programs. Transfer the shared execution mechanism more readily than the hepatic metabolic or cell-cycle response.

### K562: partially compensated substrate recognition

When alternative recognition surfaces preserve substantial throughput, a K562-like response can be **UP-skewed and limited to a few hundred detectable changes**, with proteasome recovery and alternative clearance more prominent than proliferative withdrawal. Greater buffering can leave a still narrower response.

- **Recovery and handling UP:** Give particular weight to `ADRM1`, ubiquitin supply and extraction machinery. Consider `SEM1`, `PSME1`, `ZFAND5` and `MAFG` when supported.
- **Selective clearance and protection UP:** `ASAH1`, `PLD3`, `ATP6V1A`, `CHMP5`, `PICALM`, `GSR`, `MGST3` and `TALDO1` can extend the response.
- **Restricted demand reduction DOWN:** Favor the nucleolar branch of `[MOD-RIBO]` and selected amino-acid, one-carbon and nucleotide branches of `[MOD-ANAB]`. Useful additional decreases include `LYAR`, `PDCD11`, `NOP16`, `AIMP2`, `SLC19A1` and `DDIT4`.

`SKP1` can increase while `SKP2` decreases, and `TK1` can increase despite reduced biosynthetic investment. These patterns argue against automatically completing `[MOD-E2F-REP]` and `[MOD-G2M]` repression. K562's impaired canonical p53 surveillance further weakens the checkpoint-mediated withdrawal prior, but it does not protect against severe failure of an obligatory proteasome component.

## Resolve the undegraded substrate burden

### Ubiquitin supply, extraction and delivery

Accumulating conjugates can sequester ubiquitin and compete for substrate-handling machinery. Favor **UP** `UBB`, `UBC`, `VCP`, `UFD1`, `NPLOC4`, `UBQLN1`, `UBXN4` and `NSFL1C` when this burden is established.

Severe execution failure can additionally recruit `RAD23A`, `UBXN1`, `TXNL1`, `UCHL3`, `UBR4` and, more selectively, `USP5`. `RAD23B` is not an obligatory companion of `RAD23A`. Extraction and delivery transcripts can rise even when downstream degradation remains blocked.

### Alternative clearance

Use `[MOD-STRESS-AUTO]` for coordinated cargo sequestration and lysosomal remodeling. Proteasome-associated extensions include:

- **Selective cargo handling:** `CALCOCO2`, with `NBR1` conditional on broader recruitment.
- **Lysosomal maintenance and degradation:** `GRN`, `MAN2B1`, `CD63`, `ASAH1`, `CTBS`, `LAPTM4A`.
- **Acidification:** `ATP6V0A1`, `ATP6V0E1`, extending in severe responses to `ATP6V0C`, `ATP6V0D1`, `ATP6V0E2`, `ATP6V1E1` and `RNASEK`.
- **Endosomal sorting and movement:** `ARL8A`, `GGA1`, `USP8`, `RAB5C`, `RAB21`, `VPS4B`, `CHMP2B` and `TSG101` when trafficking recruitment is coherent.

Preserve selectivity: `GABARAP` need not follow `GABARAPL1`, and `CHMP2A` need not follow `CHMP2B`. Cargo-receptor protein accumulation is especially ambiguous when degradation itself is impaired.

### Cytosolic folding and integrated stress

For a substantial cytosolic backlog, prioritize the `BAG3`–`DNAJB1`–`HSPH1` branch of `[MOD-CYTO-FOLD]`, with `ST13` and `TTC1` as additional candidates. Chronic depletion need not reproduce an acute inducible HSP70 response. `HSP90AA1` and `HSPA8` can decline as productive growth slows.

Sustained stress can also recruit `[MOD-ISR]`, particularly `DDIT3`, `TRIB3` and `PPP1R15A`. Resolve amino-acid acquisition and synthesis separately: the severe execution-failure references support important exceptions to their usual ISR polarity.

### Selective protection versus NRF2 activation

NFE2L1-dependent proteasome reconstruction does not establish a comprehensive NFE2L2/NRF2 antioxidant response. A selective protective pattern can include **UP** `GLRX`, `MSRB1`, `BLVRB`, `FTL`, `GCLM` and `SOD1`. Strong lesions can additionally recruit `TXNRD1`, `CAT`, `OSER1`, `MGST3`, `CYB5R1` and `DHRS7`.

Apply `[MOD-REDOX]` with three proteasome-specific cautions:

- `NQO1`, `G6PD` and `MT2A` can be **DOWN** despite vigorous proteasome recovery.
- `FTL` induction does not require `FTH1` induction or `TFRC` repression.
- A restricted glutathione-maintenance response after receptor loss is weaker evidence for broad antioxidant synthesis than a severe execution backlog with independent redox recruitment.

## Resolve demand reduction after severe execution failure

Proteasomal destruction resets regulatory states throughout the cell cycle. Failure to remove short-lived regulators can impede licensing, checkpoint resolution, chromosome segregation or mitotic exit. **A regulator can accumulate as protein while its transcript falls.** Distinguish sustained withdrawal, as in the severe HepG2 references, from enrichment of cells at a blocked transition.

### Proliferation and surveillance

In the HepG2 motor/core convergence, recover extensive **DOWN** across `[MOD-E2F-REP]` and `[MOD-G2M]`, including replication-associated chromatin, physical spindle and chromosome-segregation machinery. Look beyond the Core anchors for supported extensions:

| Branch | Additional DOWN candidates |
|---|---|
| Replication and nucleotide maintenance | `MCMBP`, `DCTPP1`, `NUDT1`, `NME2`, `USP1`, `NOC3L`, `RMI2` |
| Mitotic execution | `TROAP`, `KIFC1`, `CENPV`, `MZT2A`, `MZT2B`, `DEPDC1B`, `PBK`, `SAPCD2`, `ANAPC11` |
| Growth-associated nuclear architecture and transport | `HMGB1`, `HMGN1`, `SET`, `HDGF`, `ACTL6A`, `LMNB2`, `KPNA2`, `KPNB1`, `RAN` |

`POLD4` and `RAD50` can rise despite replication-associated repression. `MSH2`, `PARP1` and `RECQL` are weak default decreases; `UBE2C`, `KIF20A` and the E-type cyclins are also less reliable than the coordinated withdrawal program.

When surveillance is competent, assess `[MOD-P53]` through the `MDM2`, `GADD45A`, `FDXR`, `ZMAT3` and `RRM2B` neighborhood, with `TP53I3` and `TP53I13` as additional candidates. The **`RRM2B` UP / `RRM2` DOWN** split is particularly informative here. Selective checkpoint induction can accompany extensive withdrawal without detectable `CDKN1A` induction or a coherent apoptotic response.

### Ribosome production and anabolic investment

**Nucleolar contraction is better supported than blanket structural ribosome repression.** Within `[MOD-RIBO]`, prioritize reduced assembly investment, extending to `NOP16`, `LYAR`, `GNL3`, `NHP2`, `UTP20`, `NOP14`, `LAS1L`, `DHX33`, `NPM3`, `MYBBP1A`, `NAT10`, `RRS1` and `RRP1B` as severity warrants. In extensive withdrawal, selected structural transcripts such as `RPS2`, `RPS26`, `RPS17`, `RPSA`, `RPL7A` and `RPL35` can decline. `EIF1`, `EIF3H` and `PNRC1` can instead increase.

For `[MOD-ANAB]`, the most consequential sign conflicts are:

- **`PHGDH` and `SLC7A5` favor DOWN** in the established contraction program, even with evidence of proteotoxic stress. Require independent evidence that amino-acid adaptation outweighs declining demand before reversing them.
- **`DDIT4` and `EIF4EBP1` can also favor DOWN** rather than the induction often inferred from growth inhibition.
- Coordinated one-carbon and purine contraction can extend to `MAT2A`, `GCSH`, `ALDH18A1`, `ODC1`, `SRM` and `SMS` without requiring uniform repression of pyrimidine synthesis or the pentose-phosphate pathway.

### Hepatic lipid and mitochondrial remodeling

In lipogenic HepG2 backgrounds, severe execution failure can suppress `SREBF1` and the fatty-acid and sterol synthesis branches of `[MOD-ANAB]` while preserving or increasing other lipid functions.

| Direction | Selective remodeling |
|---|---|
| **UP — oxidation and lipid handling** | `ACADVL`, `HADHA`, `HADHB`, `ACADSB`, `ECI2`, `SCP2`, `PLIN3`, `BSCL2`; `ETFDH` is particularly supported after `PSMB5` depletion. |
| **UP — membrane lipid remodeling** | `CDS2`, `GPAM`, `AGPAT3`, `HACD3`, `MIA2` |
| **DOWN — mitochondrial production and maintenance** | Selected mitoribosomal transcripts, `MRM2`, `ELAC2`, `TFAM`, `PNPT1`, `TRAP1`, `TIMM50`, with `FOXRED1`, `SDHAF3`, `BCS1L`, `UQCC2` and `UQCC3` as respiratory-assembly candidates. |
| **UP — selected substrate utilization and respiratory components** | `MPC1`, `MPC2`, `ACO2`, `SUCLG1`, `GLUD1`, `COX7A2L`, `UQCRQ`, `COX6C`, `COX14`, `ATP5PF` |

`MRPL27`, `MRPL54` and `TOMM7` can increase despite declining mitochondrial investment elsewhere. Neither this mixed response nor reduced lipogenesis establishes loss of hepatic identity or repression of differentiated secretory output.

## Choosing the response architecture

- **Shared execution failure, recovery intact:** Prioritize cross-particle induction and substrate handling. With compatible evidence of sustained withdrawal, recover the full proliferative, nucleolar and metabolic contraction. The HepG2 `PSMC5`/`PSMB5` convergence supports thousands of changes, including **`FBXO8`, `FBXO30` and `INO80B` UP alongside extensive replication and chromosome-segregation repression**.
- **Partially buffered recognition failure:** Preserve evidence for recovery and alternative clearance while narrowing the downward program to demonstrated demand losses. Do not import the severe motor/core response solely because the receptor resides on the 19S particle.
- **Recovery-pathway failure:** Separate the burden of undegraded proteins from the missing NFE2L1 compensation. Weak proteasome induction can coexist with severe proteotoxic consequences.

The most diagnostic pattern of severe constitutive execution failure with intact recovery is **increased investment in degradation machinery coupled to decreased investment in producing and duplicating cellular biomass**. The two arms have different prerequisites and must be calibrated independently.
