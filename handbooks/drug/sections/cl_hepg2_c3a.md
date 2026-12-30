# HepG2/C3A — Differentiated hepatic synthesis and metabolic allocation

## 1. Pharmacological identity

HepG2/C3A retains substantial hepatocyte-like investment in plasma-protein synthesis, lipoprotein assembly, intermediary metabolism and secretory processing. These workloads provide numerous transcriptional routes through which pharmacological perturbation can alter the cell even when the nominal drug target has limited influence over proliferation.

The defining prediction problem is **which hepatic functions are withdrawn, which are preserved, and which are selectively induced**. A treated cell can reduce albumin production, alter apolipoprotein composition, increase acute-phase products and recruit metabolic defenses simultaneously.

| Cellular feature | Pharmacological consequence |
|---|---|
| Retained differentiated hepatic transcription | Secreted proteins, transporters and metabolic enzymes provide informative downstream readouts beyond canonical growth signaling. |
| Substantial ER and Golgi workload | Perturbations of translation, folding, glycosylation and microtubule-dependent transport can remodel hepatic cargo as well as processing machinery. |
| Lipoprotein synthesis and lipid allocation | Fatty-acid synthesis, sterol synthesis, neutral-lipid storage and lipoprotein export require separate directional decisions. |
| Functional TP53 response | Effective genotoxicity can recruit coordinated damage transcription, checkpoint adaptation and subsequent proliferative withdrawal. |
| Hepatic receptor and xenobiotic responsiveness | Productive steroid, adrenergic, AhR and metal-sensing inputs can selectively induce differentiated functions despite broader cellular stress. |

Treat this as a differentiated **cancer-cell** context, not an intact adult liver. Do not assume normal hepatic enzyme abundance, complete prodrug activation, mature transporter activity or physiological endocrine feedback. Establish whether the relevant receptor, metabolic conversion and extracellular substrates plausibly operate in monoculture.

## 2. Tahoe-100M training calibration

### 2.1 Response breadth

**Training foundation: 218 drug perturbations in HepG2/C3A.**

| Training statistic | DEGs |
|---|---:|
| 25th percentile | 544 |
| Median | **663** |
| 75th percentile | 870 |
| 90th percentile | 999 |

The ordinary central response spans approximately **540–870 DEGs**. HepG2/C3A has a somewhat lower central response breadth than the pooled training distribution, but its typical response still extends well beyond a compact target-pathway signature.

- **Weak or buffered engagement:** a narrower response is plausible, particularly where the pharmacology requires missing physiological inputs. Retain supported hepatic and recurrent cellular responses.
- **Ordinary active pharmacology:** examine differentiated cargo, metabolic redistribution and secretory processing in addition to the compound-specific mechanism.
- **Approximately 1,000 DEGs and above:** this reaches the upper training decile. Extensive responses are appropriate when multiple hepatic workloads, regulatory programs or essential cellular systems are effectively perturbed.

These figures are calibration points, not quotas or upper limits. The empirical distribution supersedes older assumptions that several dozen genes ordinarily capture a substantial lineage dependency.

### 2.2 Cell-line-enriched recurrent responders

The training profile identifies **144 recurrent responders** meeting the supplied enrichment criterion: recurrence of at least 20% in HepG2/C3A and less than 10% globally. The following are the leading 35 responders supplied for each direction, not the complete set of 144.

Percentages are directional frequencies across the 218 training drugs. They quantify recurrence, not effect size, conditional drug-response probability or evidence that the genes necessarily change together.

#### Recurrent increases

| Frequency band | Observed ↑ transcripts |
|---|---|
| ≥40% | **FGA (52%)**, **DHRS2 (50%)**, **APOB (46%)** |
| 35–39% | CYP4F3 (39%), DHX35 (36%) |
| 30–34% | IGFBP1 (34%), AGFG2 (33%), C1ORF115 (32%), HSD17B2 (32%), CKAP5 (32%), GATA4 (32%), APOC3 (30%) |
| 27–29% | MTM1 (29%), ALDH5A1 (29%), RPP30 (28%), PDZD8 (27%), LRP4 (27%), IFNLR1 (27%) |
| 25–26% | PPP4R1 (26%), RCN2 (26%), HNRNPM (26%), STAP2 (25%), APOA1 (25%), ORM2 (25%) |
| 22–24% | MTTP (24%), RHEX (24%), TFDP2 (24%), CSF3 (23%), NFKB1 (23%), ARHGAP17 (23%), ZBTB17 (23%), HLF (23%), LSG1 (22%), SNRNP48 (22%), FAM98B (22%) |

#### Recurrent decreases

| Frequency band | Observed ↓ transcripts |
|---|---|
| ≥50% | **TMEM236 (56%)**, **SCN9A (54%)**, **MLIP (53%)**, **SCN1A (52%)**, **APOA2 (50%)** |
| 40–49% | KIF26B (48%), MTCP1 (44%), MAB21L3 (43%), RAB42 (41%), HSH2D (41%) |
| 35–39% | CKMT2 (39%), UBXN11 (39%), ANGPTL2 (39%), COTL1 (38%), VNN1 (38%), VCAN (37%), ABHD3 (36%), ATF7IP2 (36%), TNFAIP8 (35%), IL11 (35%), CXCL16 (35%) |
| 32–34% | SHROOM4 (34%), MFSD11 (33%), PLA2G2A (33%), MATN3 (33%), TAGLN (33%), MVB12A (33%), GMDS (32%) |
| 29–31% | CORO2B (31%), ARG2 (31%), MAPK13 (31%), SLC51A (30%), DOK6 (30%), C6ORF62 (29%), ERGIC1 (29%) |

### 2.3 Lineage-suppression anchors `[DMOD-LINEAGE]`

Use the following independently supplied marker panel to recover preferential losses of the established HepG2/C3A state. It overlaps the enriched recurrence table but is not restricted to the same enrichment filter.

| Recurrence | Observed ↓ markers |
|---|---|
| ≥50% | **FERMT1 (59%), ENKUR (56%), SCN9A (54%), APOA2 (50%)** |
| 35–49% | ATP10A (41%), EHBP1 (38%) |
| 30–34% | PLA2G2A (33%), GMDS (32%), DOK6 (30%), RAB3B (30%) |
| 22–29% | NPAS2 (28%), SOX5 (25%), MBNL3 (24%), LYZ (23%), FILIP1L (22%) |

Not every member is a canonical hepatocyte marker. FERMT1, ENKUR and SCN9A are particularly useful empirical anchors precisely because a prediction built exclusively from classical liver physiology could overlook them.

**Do not count overlapping entries twice.** A gene appearing in both recurrence and lineage panels receives convergent support for one directional prediction.

## 3. Interpreting the recurrent backdrop

The characteristic HepG2/C3A backdrop is not uniform dedifferentiation. Three distinctions materially improve directional selection.

### 3.1 Hepatic cargo is selectively redistributed

The strong recurrence of ↑FGA and ↑APOB contrasts with ↓APOA2. Additional upward support for APOC3, APOA1, MTTP and ORM2 reinforces the importance of resolving individual secretory products rather than applying a single direction to hepatic synthesis.

- **FGA:** a high-priority recurrent increase. Consider it even when a compound is not an obvious inflammatory agonist. Do not automatically extend its sign to FGB or FGG.
- **APOB:** its 46% upward recurrence argues against routine repression whenever growth slows. Give greater weight to ↓APOB when reduced cargo production, lipid availability or sustained synthetic failure specifically supports that direction.
- **APOA2:** its 50% downward recurrence makes it a useful identity-loss anchor, including during selective preservation or induction of other apolipoproteins.
- **MTTP:** recurrent induction can support investment in lipoprotein assembly, but neither ↑MTTP nor ↑APOB establishes increased secretion or successful particle export.

### 3.2 Metabolic adaptation extends beyond textbook stress genes

**DHRS2 (50% ↑)** is a particularly valuable HepG2/C3A response candidate during cytostatic and metabolic stress. IGFBP1, CYP4F3, HSD17B2 and ALDH5A1 provide additional evidence for a line-enriched adaptive repertoire.

Do not require a complete canonical stress program before considering these genes. Conversely, isolated ↑DHRS2 does not establish TP53 activation, and isolated ↑CYP4F3 does not establish AhR agonism.

### 3.3 Retain empirically strong noncanonical responders

Recurrent decreases in TMEM236, MLIP, SCN1A, KIF26B and MTCP1 and increases in DHX35, AGFG2, C1ORF115 and CKAP5 deserve consideration even when the compound lacks an obvious direct connection to their annotated functions.

Their recurrence supports inclusion in the cellular backdrop, not an invented drug-target mechanism. In particular, ↓SCN9A or ↓SCN1A does not by itself demonstrate sodium-channel antagonism, and ↑CKAP5 does not establish mitotic accumulation.

## 4. Hepatic synthesis, processing and export

### 4.1 Reduced differentiated throughput

Sustained withdrawal of growth support, energetic limitation, impaired protein production or loss of differentiated transcription can reduce multiple hepatic workloads.

| Affected workload | Conditional directional candidates |
|---|---|
| Plasma-protein and secretory output | ↓ALB, A2M, AGT, FGL1, SERPINF1 |
| Coagulation and complement production | ↓FGG, C3, C5 when synthetic withdrawal dominates inflammatory or steroid induction |
| Hepatic transport and differentiated RNA/metabolic regulation | ↓SLC47A1, SLC39A14, A1CF, GLUL |
| Broader differentiated-state contraction | ↓TTR, APOH, FABP1, PCK1 |
| Fatty-acid utilization and intermediary metabolism | ↓ACOX1, ABHD5, OAT, ACADSB |

These are mechanistic extensions, not additional measured recurrence percentages. Include ↓APOB where the evidence favors genuine contraction of lipoprotein substrate supply and cargo synthesis over the frequent upward backdrop.

The depth of hepatic withdrawal should reflect the breadth of affected functions. Selective loss of a few plasma proteins does not establish complete loss of hepatocyte-like identity or require ↓HNF4A.

### 4.2 Secretory demand versus secretory damage

Resolve `[DMOD-SECRETORY]` and `[DMOD-ERFOLD]` independently.

- **Reduced cargo demand:** declining production of differentiated products can reduce translocation, glycosylation, vesicle loading and Golgi investment. The recurrent downward tendencies of ERGIC1, GMDS and MVB12A provide additional candidates where compatible.
- **Persistent cargo production with impaired processing:** ER quality-control adaptation can increase while export becomes less effective. Consider ↑RCN2 and context-dependent induction of DNAJB11, YOD1, TM7SF3 or SLC39A14 alongside the appropriate folding response.
- **Severe processing injury:** accumulated secretory stress can eventually suppress differentiated cargo while retaining compensatory folding and `[DMOD-ISR]` outputs.

SLC39A14 is directionally informative: loss of differentiated hepatic throughput can favor its decrease, whereas an adaptive ER-stress response can support its increase. Resolve the dominant mechanism rather than assigning both signs.

### 4.3 Microtubule-dependent hepatic trafficking

Microtubule disruption has consequences beyond phase redistribution in a cell that continuously processes and exports hepatic products.

When secretory organization deteriorates, consider **↓AFP, RAB1B, SURF4, TRAPPC8, VPS54, MAN1A1, TPST1, TXNDC5**. Structural adaptation and metabolic restraint can support **↑KRT18, NES, IGFBP1**.

Resolve these changes separately from `[DMOD-TUBULIN]` and `[DMOD-G2M]`. A compound can disrupt polarized transport and differentiated cargo processing even when mitotic gene abundance is preserved by accumulation of arrested cells. Likewise, compensatory `[DMOD-CORTEX]` activity need not indicate restored secretory function.

## 5. Lipid and intermediary metabolic allocation

### 5.1 Distinguish synthesis, storage and export

Systemic dyslipidemia associated with a drug does not necessarily predict hepatocyte-autonomous induction of lipogenesis. Interpret the compound's direct effect on the cultured cell rather than importing circulating lipid changes.

| Dominant state | HepG2/C3A directional interpretation |
|---|---|
| Reduced growth-supported anabolism | ↓FASN, HMGCS1, HMGCR, MSMO1 where both fatty-acid and sterol investment contract. |
| Selective reduction of lipid synthesis and export | ↑APOA1 can coexist with ↓APOB, ABCA1, ACLY; avoid uniform apolipoprotein repression. |
| Redistribution toward lipoprotein assembly | ↑APOB with ↓APOA2, APOE, AMBP, PLIN2 is plausible; ↑MTTP strengthens the assembly interpretation when independently supported. |
| Reduced accessible cholesterol | Apply the compensatory branch of `[DMOD-LIPID]`; direct sterol synthesis inhibition may reverse the usual downward sterol-enzyme tendency. |
| Broad hepatic metabolic withdrawal | Extend repression into FABP1, ACOX1, ABHD5, ACADSB and supported hepatic substrate-utilization genes. |

Distinguish **APOB transcript abundance from apoB protein fate**. Impaired lipidation or increased intracellular degradation can reduce exported apoB without requiring ↓APOB mRNA.

### 5.2 Carbon allocation and mitochondrial workload

Reduced nutrient-supported growth can favor ↓PCK1 when metabolism is redirected away from differentiated gluconeogenic functions. This is not a universal response to energetic stress: hormonally supported fasting-like transcription can reverse it.

Reduced hepatic substrate oxidation can extend into ↓PDHX, GLUD1 and MCEE. Conversely, direct respiratory injury can recruit nuclear maintenance and compensation through `[DMOD-MITO]` even as specialized oxidative functions decline. Evaluate `[DMOD-MTRNA]` separately.

Recurrent ↑ALDH5A1 and ↓ARG2, CKMT2 or VNN1 provide line-specific candidates for metabolic redistribution, but none alone establishes a coordinated change in respiratory flux, nitrogen disposal or redox state.

## 6. Genotype-aware signaling and checkpoint selection

### 6.1 TP53-competent damage response

HepG2/C3A supports a coordinated TP53 transcriptional response when damage is substantial and transcriptional capacity remains available.

- **Effective DNA damage or direct p53 stabilization:** prioritize `[DMOD-TP53]`, with particular attention to ↑CDKN1A, MDM2, GADD45A, BTG2, TP53INP1 and CCNG1. ↑RRM2B is a plausible extension during substantial damage-associated nucleotide repair demand.
- **Cytostatic metabolic restraint:** ↑CDKN1A with the strongly recurrent ↑DHRS2 can be informative without requiring the complete damage program.
- **Mitochondrial injury or severe proapoptotic stress:** ↑PMAIP1 becomes more plausible, especially with independent evidence of checkpoint engagement.

Do not infer a TP53 response solely from drug cytotoxicity, isolated DHRS2 induction or loss of hepatic products. Conversely, a pharmacologically credible p53 response need not include ↑TP53 mRNA.

### 6.2 Determine phase occupancy separately

A strong checkpoint response does not uniquely identify the direction of replication or mitotic transcripts.

- Damage that stalls cells after S-phase entry can preserve replication investment or recruit `[DMOD-FORK]` before proliferative contraction becomes dominant.
- Sustained p21-dependent withdrawal supports `[DMOD-E2F]`, followed by the contraction branch of `[DMOD-G2M]` when cycling populations are depleted.
- Spindle arrest can retain late-cycle transcripts despite hepatic secretory deterioration.

Do not automatically suppress RRM2 or MKI67 whenever differentiated hepatic genes change. Productive hormonal or mitogenic stimulation can preserve or increase these transcripts.

### 6.3 Growth signaling and differentiated metabolism

Use `[DMOD-ERK]` and `[DMOD-AKT]` according to effective pathway engagement rather than assuming uniform dependence on any single upstream receptor.

In HepG2/C3A, reduced growth signaling can be expressed strongly through lipogenesis, nutrient allocation and secretory workload even when cell-cycle withdrawal is incomplete. Effective combined growth-pathway restraint warrants a broader search across hepatic metabolism and cargo processing than selective attenuation of an auxiliary signaling branch.

Preservation of hepatic differentiation does not establish continued proliferation, and reduced proliferation does not require generalized loss of hepatic identity.

## 7. Receptor-driven exceptions to lineage withdrawal

### 7.1 Glucocorticoid agonism

Productive glucocorticoid signaling can directly support hepatic differentiated and acute-phase transcription, reversing several otherwise plausible downward predictions.

**Prioritize ↑HNF4A, ORM1, ORM2, FGA, FGB, FGG, C5, IL6R** where receptor engagement is credible. The strong upward recurrence of FGA and additional recurrence of ORM2 reinforce these candidates.

Resolve the metabolic branch from nutrient and signaling context:

- **Nutrient-replete, anabolic response:** ↑FKBP5 with ↑SREBF1, ACACA and GPAM is plausible.
- **Permissive fasting-like regulation:** ↑PCK1 and G6PC1 require compatible FOXO or cAMP-associated inputs; glucocorticoid exposure alone is insufficient to impose a complete fasting program.
- **Preserved or stimulated proliferation:** selected responses can include ↑RRM2 and MKI67 rather than generalized cell-cycle repression.

Strong steroid engagement can produce extensive remodeling without requiring generalized cellular injury.

### 7.2 Acute-phase redistribution

Inflammatory or steroid-responsive hepatic reprogramming can generate **↑ORM1, ORM2, SERPINA1 with ↓ALB**. This is compatible with a change in secretory priorities rather than complete suppression of the secretory apparatus.

Assess fibrinogen chains and complement components individually. The recurrent ↑FGA tendency can persist when other differentiated products decline. Selective metabolic stimulation can also support ↑ALB, TTR and FABP1 despite ↓C3 and CP.

Recurrent ↑NFKB1, CSF3 or IFNLR1 does not establish a complete inflammatory or interferon response. Engage `[DMOD-NFKB]` or `[DMOD-IFN]` only when the corresponding signaling input and transcriptional pattern are supported.

### 7.3 Productive α1-adrenergic stimulation

Where functional receptor coupling and the relevant intracellular response are plausible, consider **↑ASGR1, TF, FGG, ALB, TTR, FABP1**. This represents selective reinforcement of hepatic identity rather than the usual withdrawal backdrop.

Additional mitogenic coupling can support ↑ATAD2, ANLN and BUB1. Do not infer that extension from adrenergic annotation alone, or assume that systemic vascular effects reproduce themselves in hepatic monoculture.

### 7.4 AhR, xenobiotic and metal sensing

Productive AhR activation can provide a highly discriminating signature: **↑CYP1A1, CYP1A2, CYP1B1, TIPARP, AHRR**, selected according to expression and induction competence.

Distinguish this from the recurrent ↑CYP4F3 tendency. CYP4F3 is useful background evidence but is not a substitute for the characteristic AhR transcriptional response.

Effective metal sensing can favor **↑MT1G, MT2A**. Electrophilic or thiol-disrupting chemistry should be assessed separately through `[DMOD-NRF2]`. Do not infer broad xenobiotic receptor activation merely because a compound is normally metabolized by the liver.

For drugs requiring hepatic biotransformation, distinguish activity of the administered parent compound from activity dependent on a metabolite. Retained hepatic differentiation does not guarantee that a particular activating enzyme operates at physiologically sufficient abundance.

## 8. High-value directional conflicts

| Gene or program | Backdrop or withdrawal tendency | Mechanism that changes the decision |
|---|---|---|
| APOB | Strong recurrent ↑ | Genuine contraction of lipoprotein cargo synthesis or substrate provision can favor ↓. |
| APOA2 | Strong recurrent ↓ | Selective restoration of its differentiated regulatory program can outweigh the prior; induction of other apolipoproteins alone cannot. |
| FGA / FGG | FGA frequently ↑; FGG vulnerable to synthetic withdrawal | Glucocorticoid or acute-phase stimulation supports coordinated fibrinogen induction. |
| ALB / TTR | ↓ during differentiated cargo withdrawal | Productive hepatic receptor or metabolic stimulation can preserve or induce them. |
| PCK1 | ↓ during glycolytic reallocation or broad hepatic contraction | Permissive fasting-like hormonal signaling supports ↑. |
| SLC39A14 | ↓ during differentiated throughput loss | ER-stress adaptation can support ↑. |
| HMGCR / HMGCS1 | ↓ during broad anabolic contraction | Sterol depletion can recruit compensatory ↑ despite inhibited synthesis. |
| DHRS2 / CDKN1A | ↑ during cytostatic adaptation | Neither requires a complete genotoxic or apoptotic signature. |
| IGFBP1 | Recurrent ↑, enhanced plausibility during metabolic or trafficking stress | Nutrient, insulin-associated and steroid signaling determine the strength of induction. |
| ER processing machinery | ↓ when differentiated production demand falls | Persistent misfolded cargo supports increased quality control despite falling export. |

## 9. Prediction and ranking guidance

1. **Establish effective intracellular pharmacology.** Account for receptor competence, substrate availability, hepatic conversion requirements and the distinction between systemic and cell-autonomous actions.
2. **Identify the distinguishing mechanism.** Rank direct receptor outputs, characteristic metabolic feedback, genuine TP53 engagement or other compound-specific signals above nonspecific recurrence when evidence is strong.
3. **Recover the HepG2/C3A backdrop.** Explicitly reconsider ↑FGA, DHRS2, APOB, CYP4F3, IGFBP1 and ↓FERMT1, ENKUR, TMEM236, SCN9A, MLIP, SCN1A, APOA2. Extend through the less familiar recurrent responders where appropriate.
4. **Resolve hepatic allocation by function.** Evaluate plasma proteins, acute-phase products, lipoprotein composition, lipid storage, substrate oxidation, differentiated transport and secretory machinery independently.
5. **Determine whether the cell is reducing demand or compensating for damage.** Apply this especially to ER processing, lipoprotein assembly, sterol synthesis and mitochondrial maintenance.
6. **Audit breadth against the line-specific distribution.** The median is 663 DEGs and the central half spans 544–870. Recover supported secondary programs rather than stopping after a small set of recognizable hepatic markers. Do not inflate a weakly engaged response to meet these figures.

**The most characteristic HepG2/C3A prediction is often a mixed hepatic response: selective induction of adaptive and secreted products, preferential loss of particular identity-associated transcripts, and drug-dependent redistribution of metabolic and secretory investment.**
