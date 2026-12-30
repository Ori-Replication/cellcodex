# SRP Targeting, ER Translocation and UFMylation-Dependent Ribosome Rescue

## Locate the bottleneck in nascent-chain delivery

An ER-entry defect can **increase cytosolic proteotoxic stress while decreasing luminal folding demand**. Before assigning `[MOD-ER-UPR]`, distinguish three quantities:

- **Productive influx:** How many newly synthesized clients reach the lumen or achieve productive membrane insertion?
- **Cytosolic precursor burden:** How many hydrophobic nascent chains escape productive targeting and require cytosolic handling?
- **Translocon occupancy:** How many entry sites remain engaged by stalled ribosomes, incomplete chains or unresolved post-splitting intermediates?

Low productive influx can reflect either **underused channels** or **congested channels**. Continued delivery to a limiting or poorly recycled translocon makes compensatory import-machinery induction substantially more plausible than failure to capture clients upstream.

| Primary lesion | Distinguishing physical consequence | Directional RNA prior |
|---|---|---|
| Central SRP recognition failure | Clients escape capture before membrane engagement | Potentially systemic, strongly DOWN-biased ER-client and maintenance response with selective cytosolic stress UP |
| SRP-mediated pausing defect | Recognition persists but the targeting window shortens | Focal, potentially exclusively DOWN client response |
| SRP receptor docking or handover defect | Recognized intermediates fail to reach or transfer efficiently to the channel | Client loss versus selective entry-machinery reinforcement, depending on where intermediates accumulate |
| Core SEC61 impairment | Continued targeting meets insufficient conducting capacity | Broad DOWN response with a coherent SEC61/TRAP-associated UP arm |
| Accessory translocation defect | Particular signals or membrane topologies become difficult to translocate | Usually selective, governed by expressed client dependence |
| UFMylation-dependent rescue failure | Occupied ribosome–translocon interfaces recycle inefficiently | Usually moderate and UP-biased, concentrated at the rough-ER interface |

Apply Core §1 with particular attention to **ongoing client synthesis relative to residual entry capacity**. A selective targeting delay can remain nearly silent; severe recognition or channel failure in a rapidly growing, high-load cell can support well over a thousand changes. The breadth of the latter response depends heavily on secondary growth and biosynthetic contraction.

## SRP recognition failure: loss of clients before ER engagement

The signal recognition particle (SRP) captures an emerging signal peptide or signal anchor near the ribosomal exit tunnel. The methionine-rich domain of `SRP54` provides the central hydrophobic recognition surface; its GTPase domain participates in subsequent receptor engagement. The 7SL RNA scaffold and associated proteins coordinate recognition, elongation control and delivery.

Failure of `SRP54`-dependent capture has two linked consequences: hydrophobic precursors become exposed to the cytosol, and fewer clients reach the ER. In addition, failed recognition can expose selected translating client RNAs to **regulation of aberrant protein production (RAPP)-like surveillance**, favoring their destabilization. This provides a direct route to client RNA loss that is less compelling when recognition succeeds but a later targeting step fails.

### The negative ER-client response

For substantial recognition failure, favor the **contraction** branch of `[MOD-ER-UPR]`. Coordinated **DOWN** of `HSPA5`, `HSP90B1`, `CALR`, `P4HB` and multiple PDIs is particularly informative. These folding proteins are themselves ER-entry clients, and demand for their luminal functions can fall as productive influx declines.

Extend the negative arm through expressed clients sharing the interrupted route:

| Client group | Priority DOWN candidates | Extensions in a broad response |
|---|---|---|
| ER processing and maintenance | `ERO1A`, `MLEC`, `LMAN1`, `RPN1` | `P4HA1`, `MESD`, `SDF4`, `CHID1`, `MYDGF`, `SEC62`, `EMC1`, `MOGS`, `ERLIN1` |
| Early secretory transport and processing | `TMED1`, `TMED3`, `TMED7`, `TMED9`, `TMED10` | `B4GAT1`, `GNPTAB`, `GLG1`, `CHPF`, `HS2ST1`, `SLC35B2`, `SLC38A10` |
| Endolysosomal and secreted clients | `LAMP1`, `LAMP2` | `GRN`, `HYAL2`, `CD164`, `PCYOX1`, `SLC48A1` |
| Surface receptors and membrane proteins | `TFRC`, `LDLR` | `ITGAV`, `BSG`, `DAG1`, `SCARB1`, `IFNGR1`, `ADIPOR2`, `CD151`, `NRM` |

A lysosomal membrane protein and a surface receptor can decline together because of their shared route of synthesis. This does not establish lysosomal failure or coordinated repression of every receptor pathway. Likewise, the broader response combines possible substrate destabilization with secondary loss of secretory investment; not every decreasing transcript is a direct RAPP substrate.

Do not automatically extend this pattern to `CANX`, `DDOST` or all lysosomal hydrolases. **Coordinated induction of the remaining SRP, receptor and SEC61 machinery is not the default** when fewer clients reach the channel.

### Cytosolic adaptation despite luminal contraction

The characteristic compartmental split is **`HSP90AA1` and `HSP90AB1` UP with `HSP90B1` DOWN**. Favor selective `[MOD-CYTO-FOLD]` recruitment, including `ST13`, with ubiquitin and cargo-handling support from `[MOD-STRESS-AUTO]` when precursor clearance becomes limiting. A full inducible heat-shock response or proteasome-recovery program requires additional evidence.

A selective stress branch can include **UP** `TRIB3`, `CEBPB`, `EIF4EBP1`, `PHGDH`, `SHMT2`, `MTHFD2` and `SLC3A2`. `ATF4` RNA can also rise when transcriptional reinforcement is supported. This pattern need not extend to `DDIT3`, `PPP1R15A` or the full nutrient-acquisition arm of `[MOD-ISR]`. In particular, adaptive serine or one-carbon investment can persist despite substantial growth contraction.

## SRP pausing, assembly and receptor handover

### Alu-domain impairment shortens the targeting window

The SRP Alu domain, organized by `SRP9` and `SRP14` with 7SL RNA, transiently slows elongation by interacting with the ribosomal elongation-factor binding region. Loss of this pause can leave signal recognition intact. Client sensitivity then depends on the interval between signal emergence and chain completion, receptor availability and the efficiency of handover.

For a predominantly pausing defect, favor a **focal, potentially exclusively DOWN** response:

- **Highest priority:** `CALR`, `MANF`, `STT3B`.
- **Selective extensions:** `TM7SF3`, `RTN3`, `ATP2B1`, `GLB1`, `YIPF5`, `HACD3`.
- **Possible polarity exception:** `ST13` can decrease rather than reproduce its induction after severe recognition failure.

`CALR` loss alone does not justify broad luminal chaperone repression. The combination with `MANF` and `STT3B` is more consistent with selective client sensitivity than collapse of folding, glycan transfer and stress signaling together.

For `SRP19`, `SRP68` or `SRP72`, determine whether depletion primarily limits assembly of recognition-competent particles, alters targeting kinetics or compromises receptor engagement. The distinction decides whether the stronger comparison is central recognition failure or a selective delivery defect.

### Receptor docking and GTP-dependent handover

The SRP receptor comprises the cytosol-facing GTPase SRα (`SRPRA`, formerly `SRPR`) and membrane-associated SRβ (`SRPRB`). Reciprocal GTPase interactions between SRP54 and SRα coordinate membrane delivery and transfer of the nascent signal to the translocon. GTP hydrolysis permits recycling of the targeting machinery.

Resolve receptor defects by the fate of **already recognized** intermediates:

- **Failure to reach the membrane:** favor susceptible client RNA loss and, if precursors become exposed, selective cytosolic proteostasis induction. Recognition-dependent RNA destabilization is a weaker inference than after failed SRP54 capture.
- **Slow receptor recycling or inefficient handover:** favor selective reinforcement of the receptor–translocon interface when docking continues but transfer limits throughput.
- **Sufficient spare targeting capacity:** a biochemical delay can produce little detectable RNA response.

A receptor lesion does not by itself justify combining the full recognition-failure negative arm with the full channel-compensation positive arm.

## SEC61 impairment: insufficient conducting capacity

`SEC61A1` forms the principal protein-conducting pore and lateral gate; `SEC61B` and `SEC61G` are associated structural subunits. Severity depends on how far depletion reduces the supply of functional channels, not simply on membership in the complex.

When SRP delivery continues but passage or insertion becomes limiting, residual entry sites face increased demand even as fewer clients complete translocation. **Import-machinery reinforcement can coexist with declining luminal maintenance and extensive growth repression.**

### Positive arm: reinforce residual entry sites

The strongest discriminator from upstream recognition failure is coordinated **UP** of intact channel and translocon-associated components. The following neighborhoods also provide the comparison for UFMylation-dependent rescue defects.

| Functional group | Core channel impairment | UFMylation-dependent rescue failure |
|---|---|---|
| Conducting and assisting machinery | `SEC61A1`, `SEC61B`, `SEC62`, `SEC63` | `SEC61A1`, `SEC61B`, `SEC61G` |
| Translocon-associated protein complex (TRAP) | `SSR1`–`SSR4` | `SSR1`–`SSR4` |
| Insertion and stabilization | `TRAM1`, `SERP1` | `TRAM1`, `TRAM2`, `SERP1` |
| Targeting and ribosome interface | `SRPRB`, `SRP72` | `SRPRB`, `RRBP1`; extend to `LRRC59`, `MTDH`, `DNAJC1` |
| Entry-associated processing | `SPCS2`, `SPCS3`, `HM13`, `OSTC`, `DDOST` | `SPCS2`; extend to `OSTC`, `PRKCSH`, `PRDX4` |
| Selective client handling | `CANX`, `P4HB`, `PPIB`, `DNAJB9`, `SDF2L1`, `HYOU1`, `HERPUD1`, `SELENOS`, `AUP1` | `CANX`, `P4HB` |
| Early secretory support | Conditional `KDELR1`, `KDELR2`, `LMAN1` | `KDELR2`, `LMAN1` |

For substantial channel impairment, `DDIT3` is a further positive candidate. A broader entry-associated response can recruit `ALG5`, `ALG14`, `SEC11C`, `FKBP11`, `TMED2`, `SEC23B`, `COPE`, `SURF4`, `MIA3` and `SLC3A2`; `VKORC1` is a conditional hepatic extension. Induction of these processing and transport genes reflects adaptation around residual entry capacity, not evidence that glycan transfer or vesicle transport was the initial defect.

### Mixed luminal polarity

Resolve individual `[MOD-ER-UPR]` members rather than assigning the entire module one sign. Particularly informative combinations after severe channel impairment are:

- **`P4HB` UP with `PDIA4` DOWN:** selective reinforcement of folding capacity rather than uniform oxidoreductase expansion.
- **`CANX` UP with `CALR` DOWN:** membrane-associated client handling can increase while soluble luminal investment declines.
- **`HERPUD1`, `DNAJB9` and `HYOU1` UP without obligatory `HSPA5` induction:** selective stress adaptation can occur despite restricted influx.

Additional conditional **DOWN** candidates include `HSP90B1`, `CALU`, `CRELD2`, `ERO1A`, `GALNT1`, `GNPTAB`, `HYAL2`, `TAPBP` and `GRN`.

The positive import arm need not dominate the overall response. In a severe, high-load channel defect, client losses and secondary proliferative contraction can substantially outnumber compensatory increases.

## Accessory entry factors: identify the sensitive substrates

Accessory factors often determine **which** clients fail rather than how much total conducting capacity remains. Distinguish signal recognition, channel opening, insertion and cleavage even when all occur at the same entry site.

| Factor or complex | Interrupted step | Consequence for RNA prediction |
|---|---|---|
| TRAP (`SSR1`–`SSR4`) | Assists SEC61 opening for signals that activate the channel inefficiently on their own | Prioritize expressed clients with suitable signal-sequence dependencies. Recognition can succeed despite failed gating. |
| `SEC62`–`SEC63` | Assists entry of selected precursors, including suitable short substrates and clients with inefficient targeting signals; the SEC63 luminal J domain recruits BiP-dependent assistance | Favor selective client loss or focal entry adaptation while substantial cotranslational import remains intact. |
| TRAM proteins and `SERP1` | Support particular insertion intermediates and membrane-protein stability at the entry site | Resolve sensitivity by signal-anchor properties, transmembrane-segment hydrophobicity, charge and topology. |
| Signal peptidase components including `SPCS2`, `SPCS3`, `SEC11C` | Cleave signal peptides after initial delivery | A successfully delivered chain can remain improperly tethered or processed. Favor substrate-selective consequences unless retained intermediates obstruct further entry. |

TRAP dependence can reflect signal hydrophobicity, helix-forming propensity and surrounding sequence context. Membrane proteins whose targeting information emerges near termination may use alternative delivery routes. Neither a common mature destination nor a single sensitive client establishes shared dependence across the secretory proteome.

Escalate toward the core-channel phenotype when an accessory lesion destabilizes the functional entry site or restricts a substantial fraction of ongoing client synthesis. **Induction of all four SSR genes during channel compensation does not predict a reciprocal systemic phenotype after depletion of any one SSR subunit.**

For primary glycan-transfer failure after successful entry, use `m05_n_glycans`; for unresolved luminal folding or ER-associated disposal, use `m06_er_quality`.

## UFMylation-dependent rescue of ER-bound ribosomes

### The limiting resource is a recyclable entry site

A ribosome arrested during translocation can retain an incomplete product in SEC61. Even after ribosome splitting, a large subunit bearing peptidyl-tRNA can remain associated with the channel. Resolving this intermediate requires coordination between ribosome release, incomplete-chain handling and recovery of the entry site.

UFMylation of the exposed C-terminal region of RPL26/uL24 near the nascent-chain exit site promotes resolution of ER-associated large-subunit intermediates. Failure of this cycle can restrict available translocons despite intact SRP recognition and intrinsic SEC61 conducting activity.

| Component | Relevant function |
|---|---|
| `UFM1` | Covalent modifier |
| `UBA5`, `UFC1` | E1-like activation and E2-like conjugation, respectively |
| `UFL1` | Central component of the UFM1 ligase complex |
| `DDRGK1`/UFBP1 | ER membrane scaffold positioning the ligase machinery |
| `CDK5RAP3`/C53 | Ligase-complex partner involved in substrate handling and regulation |
| `UFSP1`, `UFSP2` | Proteases with distinct contributions to modifier maturation and conjugate turnover |
| `ODR4` | Supports ER association and function of UFSP2 |
| `RPL26` | Ribosomal modification substrate at the exit-site interface |

**Loss of RPL26 modification is not loss of structural RPL26.** Route direct `RPL26` depletion to `m18_rpl`; general cytosolic translation defects belong to `m22_translation`. Neither structural ribosome insufficiency nor a general `[MOD-RIBO]` response follows automatically from impaired UFMylation.

### Conjugation and ligase-scaffold defects

Favor a **moderate, UP-biased rough-ER response** when effective conjugation or ER-localized ligase function is lost. Use the rescue column of the entry-site table above. The most discriminating extension beyond shared SEC61/TRAP induction is **`TRAM2`, `RRBP1` and `LRRC59` UP**, supported by `MTDH` and `DNAJC1` when ribosome-interface remodeling is extensive.

`UFM1` and `DDRGK1` are additional positive candidates when another conjugation or ligase component is disrupted. Reinforcement of intact modifier and scaffold partners does not imply restoration of the missing catalytic step.

Unlike severe pore impairment, defective rescue can leave growth-associated transcription largely intact. Two further distinctions matter:

- **Total `XBP1` RNA can decrease** despite positive rough-ER remodeling. Resolve total abundance separately from splicing.
- **`CANX` and `P4HB` induction can remain selective.** Clearance of an arrested translocation intermediate does not establish a large burden of mature aberrant glycoproteins. Broad ERAD recruitment, soluble chaperone expansion and `[MOD-ISR]` induction require additional evidence.

### Processing and deconjugation defects

For `UFSP1`, `UFSP2` or `ODR4`, determine the net effect on **productive modifier cycling**. Loss of processing can restrict mature UFM1 availability; loss of deconjugation can prolong the lifetime of modified ribosomal intermediates or limit modifier recycling.

Increased UFMylated RPL26 therefore need not indicate improved rescue throughput. If occupied intermediates persist, rough-ER reinforcement remains plausible even when conjugate abundance increases. Neither mechanical inversion of the conjugation-loss response nor an assumed complete phenocopy is justified.

## Secondary contraction after severe entry failure

When failed recognition or restricted conducting capacity substantially limits membrane production, receptor supply and biomass expansion, assess `[MOD-E2F-REP]` and `[MOD-G2M]` independently. Sustained withdrawal can make these the largest DOWN branches. The two severe entry lesions also have useful, distinct extensions:

| Secondary branch | Severe SRP recognition failure | Severe SEC61 impairment |
|---|---|---|
| Proliferative contraction | Extend supported DOWN programs to `PTTG1`, `BCCIP`, `CETN2`, `SMC2`, `NCAPH2`, `HAUS6` | Extend supported DOWN programs to `PTTG1`, `KPNA2`, `LIG1`, `CETN2`, `CENPS`, `RCC1` |
| Biosynthetic remodeling | Nucleolar production can decline, including `TCOF1` and `LYAR`, while `RPL39`, `RPL13`, `RPL9`, `RPL10`, `RPS6`, `RPS8` and `EIF3L` rise | Conditional DOWN of `NOP56`, `RPS26`, `DENR`, `DHX15`, `HNRNPH3`, `SNRNP200`, `ACIN1` |
| Protein handling | `PSMB5`, `PSMB6`, `PSMD14`, `POMP` and `VCP` can decline despite selective cytosolic clearance induction | Entry-site reinforcement can persist despite reduced bulk biosynthetic investment |
| Lipogenic investment | In a strongly lipogenic state such as HepG2, extend supported fatty-acid and sterol `[MOD-ANAB]` contraction to `IDI1`, `MSMO1`, `ERG28`, `SC5D`, `ACSL4`, `LPCAT3`, `ABHD12` | Conditional DOWN of `SCD`, `FASN`, `DBI`, `ACSL3` when membrane demand contracts |
| Attachment and morphology | Surface-client loss can include `ITGAV` and `DAG1` | In adherent cells, `ITGAV`, `DAG1` and `DCBLD2` loss can accompany secondary DOWN of `EZR`, `CFL1`, `PFN1`, `SPTAN1` |

Do not infer wholesale loss of hepatic cargo RNAs such as `ALB`, `APOB` or fibrinogens from high secretory load alone. Similarly, severe recognition failure can produce extensive proliferative repression without coherent `[MOD-P53]` induction; `GADD45A` can even decline.

The decisive comparison is **where unresolved workload remains**. Client loss without coordinated channel reinforcement favors failed capture. Selective client loss with preserved recognition favors a kinetic or substrate-specific defect. SEC61/TRAP induction with mixed luminal polarity and substantial growth repression favors restricted conducting capacity. The same import induction accompanied by ribosome-attachment remodeling and little growth repression favors defective entry-site recycling.
