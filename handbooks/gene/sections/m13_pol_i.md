# RNA Polymerase I, rDNA Transcription and Nucleolar Scaffolds

## Identify the limiting step: precursor supply or maturation

RNA polymerase I (Pol I) produces the common **47S pre-rRNA precursor** containing the sequences of 18S, 5.8S and 28S rRNA. Sustained loss of productive transcription restricts substrate supply to **both ribosomal subunits**. The separately transcribed 5S rRNA remains available unless its own production or stability is compromised.

The defining causal chain is:

**Loss of productive rDNA transcription → reduced 47S supply → imbalance between nascent rRNA, ribosomal proteins and 5S RNP availability → nucleolar surveillance and altered ribosome-production demand → checkpoint-dependent or checkpoint-independent remodeling.**

Distinguish this from a maturation defect in which precursor continues to arrive but cannot be processed, assembled or exported efficiently. Both lesions can restrict mature ribosome production and produce similar proliferative consequences. They need not recruit the same RNA-processing response.

| Primary lesion | Immediate consequence | Predictive implication |
|---|---|---|
| Loss of transcriptionally competent rDNA | Fewer productive repeats | Severity depends on remaining active-template capacity. |
| Defective promoter recognition or Pol I recruitment | Fewer productive initiation events | Potentially severe common precursor deprivation despite an intact polymerase pool. |
| Defective promoter escape or processivity | Initiated complexes fail to produce complete transcripts efficiently | Substantial precursor restriction can coexist with retained polymerase occupancy. |
| Partial loss of transcription–processing coordination | Less efficient coupling of synthesis to nascent-RNA handling | Selective surveillance and reduced growth investment may dominate. |
| Defective maturation with continued transcription | Processing intermediates accumulate, destabilize or become misrouted | Resolve the affected modification or subunit-specific processing step rather than assuming precursor deprivation. |

Route shared snoRNP machinery to `m14_snornp`, dedicated SSU and LSU maturation to `m15_pre40s` and `m16_pre60s`, 5S synthesis to `m19_pol_iii_trna`, and shared nuclear polymerase subunits to `m23_pol_ii`.

## From rDNA engagement to completed 47S production

A useful approximation for productive precursor flux is:

\[
J_{\mathrm{47S}}\approx N_{\mathrm{active}}\times k_{\mathrm{initiation}}\times P_{\mathrm{completion}},
\]

where the terms represent active rDNA repeats, initiation frequency per active repeat and the probability that an initiated polymerase completes transcription. Identify which term the perturbation restricts and whether the others can compensate.

### Template competence and promoter recognition

**`UBTF`** maintains transcription-permissive rDNA architecture and contributes to promoter organization. The promoter-selectivity complex **SL1**, containing TBP and the Pol I-associated factors `TAF1A`, `TAF1B`, `TAF1C` and `TAF1D`, establishes promoter recognition and supports recruitment of initiation-competent polymerase.

An architectural lesion that leaves enough active repeats and initiation capacity can be buffered. Loss of an obligatory promoter interface can impair repeated initiation across much of the active rDNA population. Do not infer mild consequences from an architectural annotation alone.

### RRN3-dependent recruitment

**`RRN3` (TIF-IA)** associates with recruitment-competent Pol I and connects the enzyme to promoter-bound SL1 through interactions involving the Pol I stalk. This interface allows growth signals to regulate rRNA synthesis without requiring coordinated changes in polymerase-subunit RNA.

Treat substantial RRN3 depletion as a high-leverage recruitment defect. An abundant pool of otherwise functional polymerase cannot efficiently compensate if it cannot repeatedly engage promoters in an initiation-competent state. The expected deprivation affects both subunits, not one processing branch.

### Polymerase integrity, promoter escape and processivity

`POLR1A` and `POLR1B` form the central catalytic architecture. Smaller Pol I-specific subunits can be equally consequential when they support indispensable assembly, initiation or elongation interfaces.

**`POLR1E` (PAF53)** acts in the Pol I-specific PAF49–PAF53 heterodimer, supporting efficient initiation and productive transcription. Its depletion can substantially restrict completed precursor output and converge on the response to RRN3 depletion despite interrupting a different molecular interface.

Recruitment failure generally reduces productive loading. Escape or elongation failure can instead retain promoter-proximal complexes or stalled polymerases. **Polymerase occupancy is not a substitute for completed 47S flux.**

## How precursor deprivation changes measured mRNA

### Surveillance can precede depletion of mature ribosomes

When 47S supply falls while ribosomal proteins and 5S rRNA remain available, the resulting assembly imbalance can make the **RPL5–RPL11–5S RNP** available to inhibit MDM2. This stabilizes p53 and can recruit `[MOD-P53]` without increased `RPL5` or `RPL11` RNA. See `m16_pre60s` for the surveillance interface and its assembly requirements.

Pre-existing ribosomes and mature rRNAs can persist after transcription falls. Consequently, a strong nucleolar checkpoint with only modest structural ribosomal-protein RNA changes is compatible with severe precursor restriction. Neither detectable `CDKN1A` induction nor an apoptotic branch is required to recognize a coherent checkpoint response.

Where CDK inhibition propagates through RB/E2F and DREAM, `[MOD-E2F-REP]` and `[MOD-G2M]` can become the dominant negative arms. Their contraction reflects reduced cycling and growth investment, not direct transcription of these genes by Pol I.

### Structural ribosome demand and processing workload can diverge

Resolve three components of `[MOD-RIBO]` separately:

| Component | Consequence of sustained precursor restriction |
|---|---|
| Structural ribosomal proteins and bulk translation support | Often **DOWN** as investment in new ribosomes contracts; the response can be weaker than checkpoint-associated repression. |
| Nonstructural assembly and RNA-handling factors | Selected factors can be preserved or **UP** during attempted recovery despite falling structural demand. |
| Growth-associated nucleolar machinery | Can be **DOWN** when reduced nascent substrate supply lowers processing workload and growth transcription contracts. |

The last component is particularly informative. A cell receiving fewer nascent transcripts need not expand its processing machinery. Coordinated decreases in `NCL`, `NPM1`, `NOP56` and `NOP58` are compatible with severe withdrawal from precursor production. Conversely, selective induction of an assembly factor does not establish accumulation of a particular processing intermediate.

## HCT116: POLR1E–RRN3 convergence

In parental HCT116, `POLR1E` and `RRN3` depletion provide complementary training references for consequential loss of productive Pol I transcription. The observed responses comprised approximately **834 and 635 differentially expressed genes**, respectively. Their profile similarity supports a shared precursor-deprivation mechanism across distinct steps of the transcription cycle.

The most informative shared effects extend beyond conventional proliferation markers:

| Direction | Shared responder | Interpretation |
|---|---|---|
| **DOWN** | **`CDC7`** | Reduced investment in replication-origin firing. |
| **DOWN** | **`RNASEH2A`** | Reduced replication-associated ribonucleotide surveillance and genome-maintenance demand. |
| **DOWN** | `E2F8` | Contraction of cycling-cell transcription. |
| **DOWN** | `ZGRF1` | Reduced expression of a replication-associated genome-maintenance factor. |
| **UP** | `PTCHD4` | Recurrent positive responder in this HCT116 comparison. |

**Prioritize `CDC7` and `RNASEH2A` repression for both perturbations in HCT116.** Their joint decline captures a replication-associated response that can be missed by considering only licensing factors, cyclins and spindle genes. It does not establish a primary defect in DNA replication, RNase H activity or rDNA-associated RNA–DNA hybrid removal.

### Distinguish the target-specific extensions

| Perturbation | Additional DOWN candidates | Additional UP candidates |
|---|---|---|
| `POLR1E` | `H3C4`, `H3C2`, `H2AC11`, `MSH2`, `TMEM209`, `ZDHHC13`, `CCDC150` | `GRAMD2B`, `SFXN3`, `ADAP2`, `KIAA1217`, `TMC6`, `FBXO44`, `LYSMD2`, `SLC8B1`, `TUBB4A`, `AHNAK2` |
| `RRN3` | `NEIL3`, `DEPDC1`, `CKAP2L`, `KIFBP`, `GJC1`, `PLCB3` | `ARRB1`, `PARD6G`, `PTGES`, `MARCHF2`, `COQ8A`, `TRAFD1`, `AP1G2`, `SNCG`, `RRAGB`, `SH3YL1` |

The replication-dependent histones in the `POLR1E` response reinforce reduced S-phase chromatin demand. The individual positive responders are empirical refinements, not evidence that complete signaling, trafficking or mitochondrial pathways must rise.

Overlap with `EIF6`, `DDX24` and other maturation-factor perturbations supports a shared consequence of inadequate ribosome production. Use those references to assess downstream growth restriction, not to infer an identical proximal substrate imbalance or processing-compensation program.

### Complete the checkpoint-dominant cascade

For a similarly consequential lesion in a checkpoint-competent cycling population, extend the shared HCT116 evidence through `[MOD-P53]`, `[MOD-E2F-REP]` and `[MOD-G2M]` where their functional connections are intact. Particularly informative extensions beyond the shared responders include:

- **Replication and chromatin contraction:** `SLBP`, replication-dependent histones, `TOPBP1`, `NEIL3` and selected chromatin-maintenance factors when S-phase demand falls.
- **Late-cycle contraction:** `CENPH`, `CEP250` and `ARHGAP11A` when supported by coherent late-cycle repression.
- **Reduced biosynthetic investment:** the relevant branches of `[MOD-ANAB]` and `[MOD-RIBO]`, including selective loss of growth-associated nucleolar capacity.

Preserve checkpoint-specific exceptions such as `RPS27L` **UP** amid declining structural ribosomal transcripts and `RRM2B` **UP** alongside `RRM2` **DOWN**.

Substantial maintenance remodeling can coexist with proliferative withdrawal. Where `[MOD-STRESS-AUTO]` is supported, investigate selective increases in ubiquitin handling (`UBE2B`, `UBE2J2`), endolysosomal maintenance (`MAN2B1`, `CLN8`, `LAMTOR4`, `CHMP1B`) and intracellular transport (`SYS1`, `ACTR1A`, `DYNLRB1`).

In HepG2, additional candidates for selective metabolic maintenance include `EPHX1`, `CES2`, `ETFA`, `ACADVL` and `HMGCL` **UP**. Increases in `COA3` or `ROMO1` can coexist with `MTFR1`, `PMPCB` or `CS` **DOWN**. This mixed response does not establish generalized mitochondrial expansion or increased hepatic secretion.

The HCT116 references demonstrate that obligatory Pol I lesions can produce broad responses even on X-Atlas/Orion. Apply Core §1 to the full supported cascade rather than treating either observed count as a ceiling.

## Polymerase impairment without canonical p53 surveillance

In K562, substantial precursor restriction can produce a distributed, sometimes UP-skewed response without canonical p53 transcription or synchronized proliferative withdrawal. The informative contrast is between **reduced structural translation investment and selective preservation or recruitment of maintenance machinery**.

| Branch | Directional candidates in the K562 reference context |
|---|---|
| Structural ribosome and translation demand | **DOWN:** `RPL3`, `RPL10A`, `RPL12`, `RPS3`, `RPS9`, `EEF1A1`, `EEF1D`, `EIF4B`. |
| Selective assembly recovery | **UP:** `KRR1`, `RPF2`; conditional extensions include `RPP30`, `CCDC86`, `ZCCHC17`, `LYAR`, `EXOSC8`. |
| Growth restraint and metabolic maintenance | **UP:** `BTG1`, `ATP5IF1`, `MPC1`; `PPP1R15A` can occur as isolated stress feedback. |
| Regulatory protein turnover | Conditional **UP:** `NEDD8`, `RBX1`, `COPS5`, `COPS8`, `UBE2M`. `RNF10` can also rise despite its association with declining structural translation in other contexts. |
| Mitochondrial maintenance | Conditional **UP:** `TIMM9`, `TIMM8B`, `TIMM17B`, `GFM1`, `MRPS22`, `MRPL37`, `COA1`, `NDUFA2`; `TFB2M` or `SLC25A6` can decrease concurrently. |
| Erythroid-associated metabolic adjustment | Conditional **UP:** `SLC25A37`, `BNIP3L`, `UROD`, `BLVRB`, `NT5C3A`, sometimes accompanied by `CCND3`. |

The simultaneous recruitment of `KRR1` and `RPF2`, associated with different subunit-assembly pathways, is compatible with attempted recovery from a shared precursor shortage. It does not establish two independent processing lesions.

Resolve three potential polarity conflicts:

- **Anabolism versus ISR:** `PHGDH`, `PSAT1` and `MTHFD2` can fall with reduced growth demand despite isolated `PPP1R15A` induction. Precursor deprivation is not itself evidence of uncharged-tRNA accumulation or a sustained `[MOD-ISR]`.
- **Folding demand versus ER stress:** `HSPA5` can decline as nascent client production falls. A Pol I lesion does not directly establish unresolved luminal load.
- **Division rate versus late-cycle occupancy:** `CENPK`, `NCAPD3`, `CENPM`, `CENPN` and `CKS1B` can remain expressed or increase. Reconstruct `[MOD-E2F-REP]` and `[MOD-G2M]` from phase and regulatory evidence rather than transferring the HCT116 negative arm.

The erythroid-associated branch requires the corresponding lineage and metabolic demand. It is neither a consequence of p53 deficiency alone nor evidence of generalized globin differentiation.

## Nucleolar scaffolds and transcription–processing coordination

Productive rDNA transcription and early nascent-RNA handling are spatially coupled near the fibrillar-center/dense-fibrillar-component interface. Nascent rRNA itself contributes to nucleolar organization, so altered nucleolar morphology can be a **cause or consequence** of reduced transcription.

**`TCOF1` (Treacle)** supports organization of rDNA transcription machinery and its coordination with nascent-RNA handling. **`NOLC1` (Nopp140)** is a highly phosphorylated organizer involved in nucleolar architecture and ribonucleoprotein trafficking. For these multifunctional factors, determine whether the dominant defect restricts transcription, impairs downstream RNA handling or affects both.

### Partial organizational failure

When a scaffold lesion reduces coordination but preserves substantial productive transcription, favor a focal response. A selective HCT116-like pattern can include:

- **DOWN — translation investment:** `RPL3`, `RPS9`, `EIF3F`, `EIF4B`, `EEF1D`.
- **UP — limited checkpoint engagement:** `CDKN1A`, `RPS27L`, `TRIAP1`.
- **Conditional DOWN — reduced growth and maintenance demand:** `FEN1`, `WDR4`, `HSPA8`, `CALR`, with a compact lipogenic adjustment involving `SREBF1`, `SCD`, `ACSL3` and `FASN` where supported.

`CKS1B` can escape the expected proliferative decline and is a lower-priority positive candidate in this setting. Limited checkpoint induction need not propagate into complete DREAM-mediated withdrawal. Likewise, reduced delivery of precursor to downstream machinery can diminish processing workload without recruiting compensatory SSU, LSU or exosome transcription.

### When to escalate a scaffold lesion

Use the obligatory precursor-deprivation model when the organizer is required to maintain active rDNA, recruit the transcription apparatus or sustain nascent-RNA synthesis across much of the nucleolus. Conversely, if transcription continues but particular intermediates accumulate, follow the corresponding processing mechanism.

The decisive evidence is **functional leverage over productive 47S output**, not scaffold nomenclature or the extent of nucleolar morphological disruption.

## Interpreting precursor and mRNA measurements

**Steady-state precursor abundance is not synthesis rate.** A spacer-containing RNA can decrease because transcription falls, turnover accelerates or early cleavage changes. It can increase because processing slows. Reduced nascent output across the transcription unit is stronger evidence of Pol I deprivation than an isolated change in one processing intermediate.

**Poly(A)-captured RNA provides an indirect readout.** The 47S precursor and mature rRNAs are not ordinary polyadenylated mRNAs. Their depletion alone does not explain widespread apparent increases in poly(A)-captured transcripts. Relative enrichment can instead arise when abundant growth-associated mRNAs contract while other transcripts persist.

For ambiguous nucleolar perturbations, resolve **completed precursor flux, residual transcription–processing coordination and surveillance competence** in that order. The HCT116 `POLR1E`–`RRN3` convergence, particularly `CDC7` and `RNASEH2A` repression, is a strong reference for consequential precursor deprivation with proliferative withdrawal. It is not a universal signature of nucleolar dysfunction.
