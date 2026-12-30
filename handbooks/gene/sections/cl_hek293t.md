# HEK293T — Training Cell-Line Reference (X-Atlas/Orion)

## Functional identity and driver context

HEK293T is the training reference for a **rapidly proliferating, adherent, virally transformed cell state with compromised canonical p53 and RB control**. Its most informative biological distinction is the partial uncoupling of essential-machinery dysfunction from conventional checkpoint-mediated transcriptional withdrawal.

The supplied training context establishes functional impairment through viral transforming activities, rather than a specific endogenous driver-mutation inventory. Model the resulting regulatory state without assigning unsupported driver alleles or treating the affected genes as genetically absent.

| Functional axis | HEK293T interpretation | Prediction consequence |
|---|---|---|
| p53 surveillance | Canonical function compromised by transformation | Substantially weaken the default recruitment of `[MOD-P53]` following nucleolar or replication stress. |
| RB-dependent transcriptional restraint | Canonical control compromised | Weaken propagation from stress through CDK inhibition into coordinated `[MOD-E2F-REP]` and `[MOD-G2M]` repression. |
| Proliferative physiology | Rapidly cycling transformed population | Retain sensitivity to disruption of replication, mitosis, translation and other growth-supporting machinery even when conventional checkpoint outputs are weak. |
| Attachment and cellular organization | Adherent transformed cells | Consider the locally recurrent adhesion, extracellular organization and signaling transcripts described below when the perturbation affects their supporting processes. |
| Differentiated identity | Training recurrence includes numerous developmental and neural-associated annotations | Use these as empirical transcript-level evidence, not as proof of mature neuronal or renal physiology. |

**The characteristic HEK293T distinction is weakened checkpoint coupling, not resistance to molecular dysfunction.** A consequential lesion can substantially impair growth and remodel RNA abundance without reproducing the checkpoint-linked transcriptional architecture of a surveillance-competent epithelial reference.

## Empirical response envelope

The HEK293T training set contains **228 perturbations**.

| P10 | P25 | Median | P75 | P90 | Maximum |
|---:|---:|---:|---:|---:|---:|
| 11 | 14 | 28 | 70 | 200 | 1,151 |

The distribution is concentrated at small responses, with a substantial but relatively sparse upper tail.

| Observed total DEG scale | HEK293T-specific calibration |
|---|---|
| **~10–30** | Central territory for weakly propagated or narrowly resolved perturbations. A biologically meaningful response can remain this small. |
| **~30–70** | Above-median but still within the central distribution. Appropriate for a resolved proximal response with limited secondary remodeling. |
| **~70–200** | Upper-quartile territory. Look for a demonstrable regulon, significant machinery limitation or a coherent change in cellular state. |
| **~200–500** | Approximately upper-decile territory or beyond. Requires stronger evidence of propagation than the same count would in the broader training platform. |
| **~500–1,151** | Exceptional observed territory. Preserve extensive coverage for genuinely systemic lesions rather than shrinking them toward the line median. |

HEK293T is narrower in its upper distribution than the pooled X-Atlas/Orion reference in Core §1.3: **P75 is 70 rather than 99, and P90 is 200 rather than 377**. The difference matters most when deciding whether a recognizable proximal response also warrants an extensive secondary tail. These figures describe the sampled perturbation mixture, not a biological ceiling.

### Target-expression stratification: limited calibration value

Seven training targets fall below the supplied expression threshold of 0.05. The profile reports median DEG counts of 45 for this group and 51 for expressed targets.

These subgroup medians are not arithmetically compatible with the overall median of 28 if they represent an exhaustive partition of the same 228 observations under the same DEG definition. The low-expression group is also very small. **Use the overall quantiles for scale calibration and do not derive an expression-dependent response multiplier or silence threshold from these subgroup summaries.**

## HEK293T recurrent repression landscape

The strongest local empirical signal is a collection of recurrent **DOWN** transcripts. No recurrent UP genes are reported in either supplied recurrence table. This makes the local profile more useful for identifying candidate repression neighborhoods than for constructing an induction prior.

Even the leading individual transcript occurs in only 12% of perturbations. The following neighborhoods organize marginal recurrence by biological annotation; the supplied frequencies do not establish that their members were jointly repressed in the same experiments.

### Developmental and transcriptional identity

| Recurrent DOWN | Frequency |
|---|---:|
| `AUTS2`, `DACH1` | 11% |
| `MECOM` | 9% |
| `KLF12`, `TSHZ2` | 7% |

This is a particularly useful HEK293T-specific candidate neighborhood for perturbations affecting transcriptional maintenance, chromatin regulation or sustained changes in cellular identity. `AUTS2` and `DACH1` are among the strongest line-specific recurrent readouts.

A coordinated decline in these transcripts can support a developmental-regulatory interpretation of a broader repression response. It does not independently establish differentiation or loss of proliferation.

### Guidance, recognition and cell–cell organization

| Recurrent DOWN | Frequency |
|---|---:|
| `SLIT2` | 11% |
| `EFNA5` | 9% |
| `MDGA2` | 8% |
| `ROBO1`, `NLGN1`, `NRXN3`, `SDK1`, `ADGRL3`, `ADGRB3` | 7% |

This neighborhood is one of the clearest distinguishing features of the supplied HEK293T backdrop.

- `SLIT2` and `ROBO1` provide a functionally related ligand–receptor pair to inspect when guidance or extracellular signaling is affected.
- `NLGN1`, `NRXN3` and `MDGA2` form a useful recognition-associated candidate group.
- `SDK1`, `ADGRL3` and `ADGRB3` extend the neighborhood toward cell-surface organization and adhesion-associated signaling.

For lesions affecting membrane-protein production, extracellular communication or maintenance of the underlying transcriptional state, these genes warrant examination beyond conventional epithelial adhesion markers. Their neural-associated annotations do **not** justify importing a mature synaptic transmission program.

### Extracellular organization and glycoconjugate biology

| Recurrent DOWN | Frequency |
|---|---:|
| `LARGE1` | 9% |
| `GPC6` | 8% |
| `COL25A1`, `EXT1`, `DTNA` | 7% |

This group can help resolve a local structural or cell-surface maintenance response following perturbation of glycosylation, extracellular organization, membrane-associated scaffolding or the transcriptional programs supporting these processes.

`EXT1` and `GPC6` are particularly useful candidates when heparan-sulfate biology is relevant. `LARGE1` points to a distinct glycosylation function; its recurrence does not establish that all glycoconjugate pathways move together.

### Receptor, second-messenger and structural signaling

| Recurrent DOWN | Frequency |
|---|---:|
| `LRP1B`, `PDE4D` | 9% |
| `ERBB4`, `KCNQ5`, `PRKG1` | 8% |
| `SIK3`, `TRIO`, `GRIP1` | 7% |

These are candidates for broader changes in receptor maintenance, cyclic-nucleotide signaling, membrane excitability or cytoskeletal regulation. They represent several distinct signaling systems rather than one validated regulon.

The combination of this neighborhood with the guidance and recognition transcripts can support a HEK293T-specific loss of cell-surface signaling investment when compatible archive records show that pattern. An isolated signaling-enzyme perturbation need not recreate the broader neighborhood.

### Additional local candidates

`TTC28` and `FTO` each appear at 7% in the line-specific DOWN profile. Retain them as target-dependent empirical candidates rather than assigning them to an artificial common pathway.

Several recurrent HEK293T transcripts, including `AUTS2`, `LRP1B`, `NRXN3` and `PDE4D`, are associated with large genomic loci. For transcription-elongation or RNA-maturation lesions, examine whether the archive supports a transcript-architecture-dependent explanation for their repression. The recurrence table alone does not establish length sensitivity, and apparent developmental coherence should not obscure a possible shared RNA-production vulnerability.

## Reversible readouts and non-specific recurrence

The overall HEK293T recurrence table contains additional signals that are not equally informative about the cell line's distinctive biology.

| Readout | Observed DOWN recurrence | HEK293T interpretation |
|---|---:|---|
| `MT-CO1` | 12% | Most frequent overall DOWN transcript, but absent from the supplied line-specific shortlist. Inspect mitochondrial RNA behavior separately from the developmental and adhesion neighborhoods. |
| `MT-ND6` | 7% | Additional mitochondrial-genome readout. Its marginal recurrence does not establish coordinated respiratory-chain repression. |
| `IMMP2L` | 9% | Nuclear-encoded mitochondrial processing candidate; distinguish its regulation from mitochondrial-genome RNA loss. |
| `HSPA1B` | 9% | A notable line-specific DOWN tendency despite its inducible folding role. Resolve against `[MOD-CYTO-FOLD]` rather than treating heat-shock induction as the default response to any major HEK293T lesion. |
| `ZFAND3` | 9% | Recurrent repression can compete with a proposed turnover-adaptation branch of `[MOD-STRESS-AUTO]`. Require positive evidence for adaptive induction. |
| `RAD51B` | 7% | Potential repair-associated repression, but insufficient to infer restoration of canonical RB-linked withdrawal or a complete replication-module decline. |

Other overall recurrent DOWN candidates include `NFIA`, `PTPRK`, `CCSER1`, `TMEM117`, `ANK2`, `GPHN`, `KAZN` and `KIAA1328` at 7%. Their value is primarily in extending a matching target-specific archive response, not in defining a universal HEK293T signature.

### Interpreting the empty recurrent-UP tables

Neither supplied recurrence summary identifies a recurrent UP shortlist. Consequently, there is **no empirically established HEK293T-wide induction panel** in this profile.

This finding does not establish that individual perturbations are predominantly repressive, that induction is rare within a particular mechanistic class, or that adaptive stress pathways are unavailable. The summary contains no per-perturbation UP/DOWN distribution or pathway-conditioned induction frequencies. Infer induction from the relevant lesion and compatible archive records rather than trying to mirror the recurrent DOWN backdrop.

## How the HEK293T state modifies common perturbation architectures

### Ribosome production and nucleolar dysfunction

The principal adjustment relative to a checkpoint-competent epithelial reference is to **break the presumed linkage between ribosome failure and full checkpoint-mediated withdrawal**.

- Resolve assembly and translation-capacity effects through `[MOD-RIBO]` without requiring `[MOD-P53]` as an accompanying signature.
- Treat extensive `[MOD-E2F-REP]` and `[MOD-G2M]` contraction as a separate state transition requiring support in the HEK293T-like regulatory context.
- When the primary lesion is substantial but the archive lacks coherent withdrawal, preserve the proximal response rather than filling the missing checkpoint component with unrelated recurrent DOWN genes.

### Replication and chromosome-segregation defects

Compromised RB-linked control makes a conventional G1-withdrawal explanation less reliable for this rapidly cycling reference. Replication-associated transcription may persist during a replication bottleneck, and late-cycle transcription may remain represented during a mitotic bottleneck.

The most informative HEK293T evidence is therefore the **relative behavior of `[MOD-E2F-REP]` and `[MOD-G2M]`** in mechanistically matched records. Broad repression of both remains possible through alternative growth-control mechanisms or population redistribution, but cannot be reconstructed solely from the behavior of a checkpoint-competent donor.

### General transcription, chromatin and RNA maturation

These lesions are particularly important contexts in which to inspect the recurrent developmental, guidance and receptor transcripts. A response containing several of the leading local DOWN candidates may reflect loss of their supporting transcriptional state or vulnerability of particular RNA-production steps.

Distinguish this pattern from conventional proliferative withdrawal: a decline in the HEK293T identity-associated neighborhood can occur conceptually without the coordinated checkpoint architecture represented by `[MOD-P53]`, `[MOD-E2F-REP]` and `[MOD-G2M]`. The supplied recurrence statistics do not quantify how frequently these patterns coincide.

### Protein quality control and membrane-client production

For cytosolic folding lesions, `HSPA1B` is a local sign-arbitration priority because its observed background tendency is DOWN. Evidence of a competent, actively recruited heat-shock program can still favor UP.

For membrane or secretory machinery lesions, inspect the distinctive surface-recognition and extracellular-organization neighborhoods alongside `[MOD-ER-UPR]`. HEK293T's adherent physiology supports consideration of these clients, but the training profile does not establish the differentiated secretory investment characteristic of a hepatic reference. Loss of surface-client maintenance and induction of luminal folding capacity need not have the same sign.

## Cross-cell-line transfer boundaries

Only two supplied shared-target comparisons directly involve HEK293T.

| Training comparison | Shared targets | Median DEG ratio, destination/source | Mean sign agreement on overlap | Mean cosine |
|---|---:|---:|---:|---:|
| HCT116 → HEK293T | 23 | 1.13 | 98.0% | 0.135 |
| HEK293T → K562 | 16 | 2.65 | 94.4% | 0.123 |

### HCT116 ↔ HEK293T: same-platform comparison

This is the most useful supplied comparison for separating a shared X-Atlas/Orion detection environment from divergent checkpoint physiology.

The **98.0% sign agreement on overlapping genes** supports retaining directly shared, target-linked signs. The low mean cosine indicates that this agreement does not extend to wholesale identity of the measured responses.

When using HCT116 evidence for HEK293T:

- Preserve conserved proximal effects and independently supported adaptive outputs.
- Reconsider the p53-dependent component and its downstream RB/DREAM-linked proliferative repression.
- Examine the HEK293T-specific developmental and surface-signaling candidates where relevant rather than assuming that all epithelial-associated secondary responders are shared.

The paired-target median ratio of 1.13 is also a useful corrective to the notion that HEK293T responses must always be smaller. Its relatively narrow marginal upper-tail distribution does not imply a smaller response for every matched target.

### HEK293T ↔ K562: checkpoint-impaired comparison

This pair is useful for identifying proximal consequences that remain detectable without strong canonical p53 activation. It is less suitable for transferring cell-surface identity, attachment biology, differentiated metabolic demand or absolute response breadth.

The 2.65 median ratio describes the sampled transfer **from HEK293T to K562**. The recipient also differs in assay platform and lineage. A broader K562 response can reveal candidate mechanistic branches that are weakly resolved in HEK293T, but its complete peripheral membership is not an appropriate HEK293T default.

The **94.4% conditional sign agreement** supports shared signed responders, while the 0.123 mean cosine again argues for reconstruction of context-sensitive secondary states. Shared impairment of canonical p53 signaling does not establish equivalent RB regulation or phase occupancy.

### Limits of the available comparisons

The supplied training context provides no direct HEK293T–HepG2 shared-target statistics. Do not infer a pairwise response ratio or sign-agreement estimate indirectly through the other training lines. Likewise, the small shared-target sets above do not establish mechanism-specific transfer rates.

## Compact forward-prediction profile

| Decision | HEK293T prior |
|---|---|
| Initial detectable breadth | Median 28; upper quartile begins near 70; upper decile near 200. |
| Exceptional systemic response | Supported in training through 1,151 DEGs; substantially above the customary local envelope. |
| Canonical nucleolar or DNA-damage checkpoint cascade | Attenuated prior because of viral transformation-associated functional impairment. |
| Replication and mitotic transcription | Particularly sensitive to the actual phase bottleneck and checkpoint-independent growth state. |
| Local repression candidates | Developmental regulators, guidance and recognition molecules, extracellular organization and selected receptor-signaling transcripts. |
| Most prominent individual local DOWN candidates | `SLIT2`, `AUTS2`, `DACH1` at 11% each. |
| Important reversible local readout | `HSPA1B`, recurrently DOWN at 9% despite its inducible folding function. |
| Generic recurrent induction | No shortlist established by the supplied training profile. |
| Most informative same-platform comparator | HCT116 for conserved proximal effects, with explicit checkpoint correction. |
| Most informative supplied checkpoint-impaired comparator | K562 for compatible proximal effects, with strong lineage and platform correction. |

**The transferable lesson from HEK293T is that proliferative dependence, canonical checkpoint competence and maintenance of cell-specific transcriptional identity are separable.** This reference is especially valuable for predicting responses in which the primary machinery defect is consequential but conventional checkpoint-mediated withdrawal is weak, incomplete or replaced by a different cellular-state response.
