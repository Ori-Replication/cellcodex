# X-Atlas/Orion CRISPRi Perturb-seq

## 1. A focal center with a long response tail

X-Atlas/Orion training contains 543 perturbations across HCT116 and HEK293T. Its defining predictive feature is the concentration of relatively small responses alongside a minority of extensively remodeled transcriptomes.

| Detected changes per perturbation | X-Atlas/Orion | Replogle-Nadig | Replogle-Nadig / X-Atlas |
|---|---:|---:|---:|
| P10 | 11 | 21 | 1.9× |
| P25 | 15 | 60 | 4.0× |
| Median | 30 | 307 | 10.2× |
| P75 | 99 | 969 | 9.8× |
| P90 | 377 | 1,616 | 4.3× |
| Maximum | 2,038 | 3,194 | 1.6× |
| Mean | 133.5 | 597.9 | 4.5× |

The ratios compare marginal training distributions, **not matched perturbations**. Three contrasts matter for prediction:

- **The typical X-Atlas response is genuinely small in measured space.** Approximately three quarters of training perturbations have fewer than 100 detected changes. A 100-gene prediction already represents roughly upper-quartile breadth, not a conservative default.
- **The mean is a poor starting point.** At more than four times the median, it reflects substantial influence from the upper tail. Starting near 130 genes systematically overstates the center of this platform's distribution.
- **The upper tail is much less compressed than the center.** The X-Atlas P90 exceeds the Replogle-Nadig median, and the observed maximum exceeds 2,000. A mechanism capable of extensive remodeling should be evaluated against the upper tail rather than compressed toward 30 genes.

Use Core §1.2 for biological scale categories. On X-Atlas, the key additional decision is whether the lesion has sufficient evidence to leave the densely populated focal region.

## 2. Distinguish silence from a focal detectable response

The lower end of the X-Atlas distribution makes target activity especially consequential. Distinguish four situations before interpreting a small archive response.

| Target or reference condition | X-Atlas interpretation | Prediction consequence |
|---|---|---|
| Convincingly absent target transcription, with no relevant expressed isoform or residual functional pool | CRISPRi has little active transcription to suppress and little on-target function to remove. | Favor biological silence, potentially no downstream calls. |
| Target undetected in sparse RNA observations but known to serve an active cellular function | Detection failure remains plausible, particularly for low-copy regulators. | Retain the mechanistic hypothesis; seek independent expression and functional evidence. |
| Expressed target with restricted clients, substantial redundancy or low pathway demand | A real molecular defect may remain confined to a small response neighborhood. | Concentrate on the discriminating substrates, feedback outputs and closest functional consequences. |
| Normally consequential target with an unexpectedly weak X-Atlas reference | Partial perturbation, persistent protein, biological buffering and limited ascertainment remain competing explanations. | Compare same-step X-Atlas references before concluding that the pathway is inactive. |

**An unexpressed target is different from an unexpressed responder.** The former can collapse the entire causal hypothesis. The latter removes an individual candidate or a lineage-restricted branch while leaving the rest of the response intact. Low basal expression of an inducible responder is also compatible with substantial induction.

The training P10 of 11 is not a detection floor or evidence that inactive targets should produce approximately eleven predictions. The supplied distribution does not establish the prevalence of genuinely null perturbations.

## 3. What focal specificity means on this platform

For an X-Atlas response near the training median, the most valuable distinction is often **which small part of a pathway becomes measurable**, rather than which additional pathways could eventually respond.

| Mechanistic interpretation | Focal X-Atlas emphasis | Evidence that warrants broader recovery |
|---|---|---|
| Selective transcriptional regulator | Expressed direct regulon and specific feedback relationships. | Same-regulon perturbations show extensive coherent target loss or derepression. |
| Restricted processing or turnover defect | Substrates with the clearest dependence on the interrupted step. | Multiple substrate classes consistently respond to equivalent lesions. |
| Partial organelle dysfunction | The particular client class, sensor output or compensatory branch exposed by the defect. | Matched references recruit broader compartment maintenance or secondary remodeling. |
| Weak proliferative impairment | The affected phase or restricted growth-dependent neighborhood. | Comparable runs show coordinated extension across `[MOD-E2F-REP]`, `[MOD-G2M]` or `[MOD-ANAB]`. |
| Obligatory shared machinery failure | Evaluate the full primary consequence even when the global platform median is small. | Severe same-target or same-step references support a large substrate response or multibranch cascade. |

A focal prediction should preserve **mechanistic resolution**. For example, a selective stress-sensor output can be detectable without the full associated organelle-maintenance program. A few reproducible replication-associated changes need not imply wholesale late-cycle withdrawal. Conversely, a sizeable direct regulon can be appropriate without any conventional stress signature.

The most useful archive comparison for a borderline lesion is often the difference between an obligatory component and a buffered accessory component **on X-Atlas itself**. This helps determine whether the relevant machinery typically crosses the platform's detectable propagation threshold when partially depleted.

## 4. Interpret the X-Atlas recurrence backdrop

The pooled training backdrop is strongly structured. Its leading UP responders emphasize checkpoint and stress adaptation; its leading DOWN responders emphasize replication, chromatin maintenance and proliferative architecture. These are properties of the observed perturbation mixture, not an intrinsic transcriptional response to the assay.

### 4.1 UP: checkpoint-heavy recurrence

The most recurrent UP transcript occurs in 16% of training perturbations. Several other prominent responders belong to `[MOD-P53]`, with individual recurrence around 8–14%. Interpret that concentration in light of the contrasting checkpoint competence of the two training references (Core §3.2).

Additional platform-recurrent candidates outside the shared module lists include:

- `GDF15` (13%): useful when the lesion supports a compatible stress-responsive secreted signal. Its recurrence does not distinguish checkpoint signaling from other stress routes.
- `FHL2` and `S100A6` (10% each), `S100A11` (9%): investigate when matched references support the relevant structural, calcium-associated or cellular-state remodeling. Their pooled recurrence is insufficient to establish a common regulon.
- `PNRC1` (9%): an empirical candidate for same-target or mechanistically matched confirmation rather than a general stress sentinel.

A checkpoint-impaired recipient can retain a substantial X-Atlas response while lacking much of the pooled UP backdrop. In that setting, the apparent loss of frequent markers should redirect attention toward the lesion-specific response rather than toward substitute generic stress genes.

### 4.2 DOWN: a recognizable replication and chromatin neighborhood

The leading DOWN recurrence reaches 12%, with many transcripts clustered around 8–10%. Much of this neighborhood is represented by `[MOD-E2F-REP]` and `[MOD-G2M]`. When one of these programs is established, the X-Atlas backdrop suggests several useful extensions beyond the Core anchors:

| Candidate | Training DOWN recurrence | Relevant extension |
|---|---:|---|
| `H4C3` | 10% | Replication-coupled histone production |
| `BRIP1` | 9% | Proliferation-linked genome maintenance and repair |
| `H2AZ1` | 9% | Chromatin investment and remodeling; distinguish from canonical replication-coupled histones |
| `ESCO2` | 8% | Replication-associated cohesion establishment |
| `PRIM1` | 8% | DNA synthesis and primer production |
| `FANCA` | 8% | Replication-associated genome protection |

These extensions are particularly useful when matched evidence supports coordinated loss of S-phase investment beyond the familiar licensing and nucleotide-supply genes. Their individual functions do not establish that every DNA-damage perturbation will repress them.

Two less intuitive DOWN observations deserve separate handling:

- `HSPA1B` (10%) demonstrates that the X-Atlas backdrop includes loss of heat-shock-associated RNA as well as inducible folding responses. Resolve against `[MOD-CYTO-FOLD]` rather than treating chaperone identity as an induction prior.
- `MT-CO1` (8%) is a recurrent mitochondrial-encoded readout. Seek corroborating mitochondrial RNA behavior before extending this observation to mitochondrial transcription or nuclear respiratory investment.

### 4.3 Why pooled frequency is especially misleading here

A transcript recurring in 8% of X-Atlas training perturbations could, in principle, occur entirely within the broadest decile. Even the leading 16% recurrence could be concentrated within the upper quartile. **The pooled frequencies do not establish recurrence among median-sized responses.**

Where the archive permits, compare recurrence within the same training cell line, similar response-size strata and functionally matched perturbations. A transcript repeatedly detected in small, relevant X-Atlas responses is more informative for a focal prediction than one observed predominantly in large systemic failures.

## 5. Cross-platform translation: separate matched-target evidence from marginal breadth

The approximately tenfold difference between platform medians substantially exceeds the observed median response-size differences in the available shared-target comparisons.

| Training comparison | Shared targets | Median DEG ratio, destination/source | Sign agreement on overlap | Mean cosine |
|---|---:|---:|---:|---:|
| HCT116 → HEK293T, within X-Atlas | 23 | 1.13 | 98.0% | 0.135 |
| HCT116 → HepG2 | 51 | 2.00 | 96.9% | 0.062 |
| HCT116 → K562 | 87 | 1.56 | 94.8% | 0.079 |
| HEK293T → K562 | 16 | 2.65 | 94.4% | 0.123 |
| HepG2 → K562, within Replogle-Nadig | 318 | 0.70 | 92.3% | 0.059 |

The cross-platform shared-target ratios occupy a much narrower range, 1.56–2.65, than the marginal median contrast of 10.2. The shared-target subsets differ across comparisons, and platform changes coincide with cell-line changes. Neither contrast identifies a pure technical sensitivity effect.

For an X-Atlas prediction, this distinction rules out two opposite mistakes:

1. **Transferring the full Replogle-Nadig response as though ascertainment were identical.** This is particularly risky for weak secondary branches detected only in very broad donor responses.
2. **Retaining only one tenth of every Replogle-Nadig signature.** This can discard extensive, reproducible consequences of the very lesions most likely to occupy the X-Atlas upper tail.

Even within X-Atlas, the 98% conditional sign agreement coexists with a mean cosine of only 0.135. Thus, changing the recipient biology alone can substantially change which responses are represented, despite strong directional conservation among shared detections.

### 5.1 Reading a Replogle-Nadig donor for an X-Atlas recipient

Partition the donor evidence by its expected visibility on X-Atlas:

| Donor observation | X-Atlas use |
|---|---|
| Same-target responder independently recovered in a compatible X-Atlas functional neighbor | Strong candidate for retention, including noncanonical transcripts. |
| Large, coherent direct substrate response with conserved substrate expression | Preserve substantial breadth even without an equally large X-Atlas exemplar. |
| Strong mechanistic response present in both Replogle-Nadig training references | Valuable evidence for a conserved branch; use X-Atlas neighbors to estimate how completely it may be detected. |
| Extended secondary neighborhood confined to a broad donor response | Prioritize members repeatedly visible in relevant X-Atlas runs; reassess the remainder against the recipient state. |
| Differentiated secretory, metabolic or lineage-specific donor program | Transfer only when the corresponding demand and expressed machinery are present. |
| Donor checkpoint or phase-dependent response | Reconstruct the affected module using recipient competence and phase occupancy, especially when it accounts for most of the donor's breadth. |

When donor effect sizes or ranks are available, use them to distinguish conspicuous responses from marginal members of a large detected tail. When only signed membership is available, recurrence across compatible perturbations and mechanistic proximity are more informative than an invented rank based on gene-list order.

### 5.2 Reading a small X-Atlas donor in the opposite direction

A short X-Atlas record can identify a highly informative signed core without delimiting the full mechanism. For transfer into a broader assay context, determine whether the small record reflects a genuinely restricted lesion or incomplete detection of a larger response. Additional Replogle-Nadig same-step records can distinguish these possibilities. A verified inactive target or absent client class remains biological evidence for restriction; a short list alone does not.

## 6. Practical calibration at the X-Atlas boundaries

Use the following landmarks as questions about the proposed response, not output targets:

- **Near 0–15 changes:** Is target inactivity established, or is a genuine narrow molecular effect being observed? Do not manufacture a lower tail of unrelated responders.
- **Near 30 changes:** Would the selected genes distinguish this lesion from another perturbation producing the same general stress? This is the platform center, where focal specificity has high value.
- **Near 100 changes:** The prediction has reached approximately the upper quartile. Identify the coherent regulon, substrate population or secondary response responsible for the expansion.
- **Near 377 changes:** The prediction has entered approximately the upper decile. Check whether matched X-Atlas machinery failures or strong conserved donor evidence support that level of propagation.
- **Beyond 1,000 changes:** Treat this as exceptional but empirically possible. Distinguish a well-supported pervasive RNA consequence from an imported collection of donor-specific secondary states. The observed maximum of 2,038 is evidence of capacity, not a ceiling.

The characteristic X-Atlas error is to mistake a frequently observed consequence of its large perturbations for a default component of its small ones. The converse error is to mistake its small median for a limit on the measurable consequences of severe machinery failure. **Resolve which part of the distribution the lesion belongs to before deciding how much of a transferred regulon to recover.**
