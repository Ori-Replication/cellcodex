# Lysosomal Acidification, Nutrient Sensing and mTORC1 Recruitment

The lysosome supports growth through two separable functions: **making internalized substrates metabolically accessible** and **signaling nutrient sufficiency to the growth machinery**. Failure of the first can induce cholesterol synthesis despite intracellular lipid accumulation. Failure of the second preferentially reduces investment in ribosome production and, with sustained signaling withdrawal, mitochondrial and anabolic capacity.

The V-ATPase participates in both functions. Its depletion is therefore not transcriptionally equivalent to loss of the Ragulator scaffold.

| Training context | Approximate response scale | Distinguishing directional pattern |
|---|---:|---|
| K562 — V-ATPase membrane-sector impairment | Focal, ~10–40 genes | Overwhelmingly **UP**: compact sterol rescue and iron acquisition |
| HepG2 — V-ATPase catalytic-sector impairment | Moderate to extended, ~180–280 genes | Mixed: extensive lipid compensation **UP** alongside distributed biosynthetic contraction **DOWN** |
| K562 — Ragulator impairment | Focal, ~15–40 genes | Predominantly **DOWN**: ribosome maturation and nucleotide supply, with selective lysosomal feedback |
| HEK293T — Ragulator impairment | Focal to moderate, ~50–100 genes | Strongly **DOWN**: nucleolar and mitochondrial biosynthesis, with little lysosomal induction |

These training contrasts do not isolate pump sector from cellular background. Transfer the distinction between **substrate-access failure and nutrient-signaling withdrawal**, not a fixed response size or polarity assigned to a particular sector. Use Core §§1–3 to recalibrate breadth against residual function, substrate demand and comparable archive records.

## 1. V-ATPase failure: identify the inaccessible substrate

The V-ATPase couples ATP hydrolysis in its cytosolic **V₁ sector** to proton translocation through its membrane-embedded **V₀ sector**. The V₁ catalytic head drives rotation of a central stalk and the V₀ proteolipid ring against subunit a. Peripheral stalks stabilize the stationary components.

Loss of the V₀ ring component `ATP6V0C`, the V₁ catalytic subunit `ATP6V1A` or an indispensable assembly interface can compromise acidification. Residual assembled pump, counterion conductance and proton leak determine how far luminal pH shifts. Failure of one sector does not establish transcriptional compensation by the other.

### Cholesterol: ER availability governs the feedback sign

Lipoprotein-derived cholesteryl esters must undergo hydrolysis by lysosomal acid lipase (`LIPA`) before free cholesterol can be mobilized through the NPC2–NPC1 system. Impaired acidification can restrict hydrolysis and subsequent delivery to the ER.

**Reduced ER-accessible cholesterol → SCAP-dependent SREBP2 processing → increased mevalonate and sterol-synthesis transcription.**

Lysosomal lipid accumulation is compatible with this response. Neither increased total cellular cholesterol nor unchanged `SREBF2` RNA rules it out. The sterol branch of `[MOD-ANAB]` can therefore move **UP** while other anabolic branches contract.

The competing mechanism is loss of growth-dependent lipogenic investment. `NSDHL` illustrates the distinction particularly well: it can rise during hepatic acidification failure but fall during sustained Ragulator-dependent withdrawal.

### Iron: defective release rather than defective uptake

Acidification of transferrin-containing endosomes supports iron release from transferrin. A fall in available iron can increase iron-regulatory protein binding to the iron-responsive elements of `TFRC` RNA, stabilizing the transcript. **`TFRC` UP** is consequently a plausible companion to sterol rescue, particularly under high erythroid iron demand.

Ferritin regulation is substantially translational; this mechanism does not require `FTL` or `FTH1` RNA repression. Nor does isolated `TFRC` induction establish hypoxia, heme stress or `[MOD-ISR]`.

For failure of transferrin internalization rather than acid-dependent iron release, use `m08_cargo_sorting`. For downstream iron utilization and cofactor availability, use `m37_metal_homeostasis`.

### Hydrolases and nutrient recovery

Elevated luminal pH can impair acid hydrolase maturation or activity and reduce recovery of usable metabolites even when extracellular nutrients remain plentiful. The resulting nutrient deficit depends on how strongly the cell relies on lysosomal recycling. **Impaired substrate clearance need not recruit lysosomal biogenesis.** Evaluate the lysosomal branch of `[MOD-STRESS-AUTO]` separately from the acidification defect itself.

## 2. Two training patterns after pump impairment

### K562: compact sterol rescue

The K562 V₀-associated response is distinguished by induction across several positions in cholesterol synthesis, with very little accompanying repression.

| Process | Preferred **UP** responders |
|---|---|
| Early mevalonate synthesis and isoprenoid interconversion | `ACAT2`, `HMGCS1`, `IDI1` |
| Commitment to sterol synthesis and squalene oxidation | `FDFT1`, `SQLE` |
| Cholesterol homeostasis | `TMEM97` |
| Iron acquisition | `TFRC` |

`TM7SF2` is a candidate when induction extends into downstream sterol processing. `CDC20` can decrease as an isolated proliferation-associated adjustment without establishing `[MOD-G2M]` contraction.

The joint induction of `HMGCS1`, `ACAT2`, `IDI1`, `FDFT1` and `SQLE` is more informative here than complete coverage of the SREBP2 regulon. Do not automatically fill in `LDLR`, `HMGCR`, `FDPS`, `MSMO1`, `DHCR7` or `DHCR24`. Extensive hydrolase induction, ribosome-production withdrawal and mitochondrial repression are likewise poor defaults for this compact phenotype.

### HepG2: lipid compensation despite reduced growth investment

The HepG2 V₁-associated response extends beyond sterol rescue into fatty-acid synthesis and membrane-lipid remodeling. Its defining feature is **coordinated lipid-gene induction alongside selective loss of growth-supporting transcription**.

| Positive branch | Preferred **UP** responders |
|---|---|
| Cholesterol acquisition and early mevalonate synthesis | `LDLR`, `ACAT2`, `HMGCS1`, `HMGCR` |
| Isoprenoid supply and entry into sterol synthesis | `MVD`, `IDI1`, `FDPS`, `FDFT1`, `SQLE` |
| Downstream sterol processing | `MSMO1`, `NSDHL`, `EBP`, `SC5D`, `DHCR7`, `DHCR24`, `ERG28` |
| Acetyl-CoA supply, fatty-acid synthesis and desaturation | `ACLY`, `FASN`, `SCD`, `FADS1` |
| Lipid synthesis and phospholipid remodeling | `LPIN1`, `LPCAT1` |
| Iron acquisition and lysosomal substrate handling | `TFRC`, `NPC2`, `PSAP`, `TPP1`, `NEU1` |

The joint increase in `ACLY`, `FASN`, `SCD` and `FADS1` distinguishes this allocation from generalized hepatic growth shutdown. It is a separate positive branch, not an obligatory consequence of SREBP2 activation. Even extensive sterol compensation need not include `SREBF2`, `INSIG1`, `MVK`, `LSS`, `CYP51A1` or `PCSK9`.

**Resolve the negative arm selectively:**

- **Replication and division:** `[MOD-E2F-REP]` and `[MOD-G2M]` contraction can involve `TYMS`, `PCNA`, `GINS2`, `BIRC5`, `CDC20`, `PTTG1` and `ZWINT` without comprehensive loss of origin licensing.
- **Polyamines and precursor metabolism:** favor `ODC1`, `SRM`, `MTHFD1` and `PSAT1` **DOWN** despite the positive lipid arm of `[MOD-ANAB]`.
- **Ribosome production and RNA maturation:** selective `[MOD-RIBO]` contraction can extend through `MYBBP1A`, `RIOK1`, `LYAR`, `POLR1B` and `PDCD2L`, with additional decreases in `ABCE1`, `EIF4E`, `SNRPD1–3` and `PPM1G`.
- **Mitochondrial investment:** compatible decreases span respiration (`SDHB`, `COX5A`, `ATP5MC1`) and mitochondrial gene expression (`MRPL12`, `MRPL13`, `MRPS16`, `RMND1`, `SLIRP`).

These decreases do not establish loss of differentiated hepatic secretion. Repression of albumin, apolipoprotein or fibrinogen transcripts requires separate evidence.

Limited organelle adaptation can include `ATP6V0C` and `GABARAP` induction after catalytic-sector depletion. `P4HA1`, `EGLN1` and `BNIP3L` can also rise, consistent with altered iron-sensitive oxygen signaling, without a broad hypoxic or glycolytic response. `TRIB3` and `SLC38A2` induction can coexist with `PSAT1` repression; this is not sufficient evidence to assign the full `[MOD-ISR]` program.

## 3. Ragulator failure: distinguish recruitment from activation

Ragulator (`LAMTOR1`–`LAMTOR5`) anchors Rag GTPase heterodimers to the lysosomal membrane. Lipid-modified LAMTOR1 provides membrane attachment, while the assembled complex supports Rag localization and nucleotide-state regulation.

The canonical recruitment sequence separates two requirements for mTORC1 signaling:

1. Luminal and cytosolic nutrient inputs regulate Rag nucleotide loading. The V-ATPase and lysosomal nutrient sensor SLC38A9 contribute to communication between the lumen and Ragulator–Rag machinery.
2. Under amino-acid sufficiency, **RagA/B–GTP paired with RagC/D–GDP** binds RPTOR and recruits mTORC1 to the lysosomal surface.
3. Membrane-associated RHEB-GTP stimulates mTORC1 kinase activity, integrating growth-factor and energy-dependent inputs with nutrient-dependent localization.

Preserved growth-factor signaling cannot fully substitute for loss of Rag-dependent recruitment. Conversely, lysosomal recruitment alone does not ensure activation when RHEB-GTP is limiting.

Structural Ragulator loss can therefore reduce nutrient-responsive mTORC1 signaling **without primary proton-pump failure, luminal alkalinization or ER cholesterol deprivation**. Favor reduced biosynthetic investment over sterol rescue unless substrate-access failure is independently supported.

### Why lysosomal induction can remain sparse

Lysosome-associated mTORC1 contributes to phosphorylation and cytoplasmic retention of MiT/TFE transcription factors, including TFEB and TFE3. Reduced signaling can favor their nuclear activity and induction of the coordinated lysosomal expression and regulation (CLEAR) network. Rag-dependent substrate recruitment also influences this branch.

Nevertheless, the training responses below show more consistent loss of ribosome-production investment than extensive CLEAR induction. Assess MiT/TFE output from coherent lysosomal responders rather than inferring it from mTORC1 withdrawal alone. Early effects on translation can also exceed changes in RNA abundance: prioritize affected assembly and maturation factors within `[MOD-RIBO]` over blanket repression of structural `RPL` and `RPS` families.

## 4. Two training patterns after Ragulator impairment

### K562: compact withdrawal with selective feedback

| Direction | Functional interpretation | Preferred responders |
|---|---|---|
| **UP** | Late endolysosomal membrane and hydrolase adaptation | `CD63`, `CTSC` |
| **UP** | Nutrient-sensing feedback | `FNIP2` |
| **DOWN** | Growth-associated transcriptional drive | `MYC` |
| **DOWN** | RNA polymerase and ribosome maturation capacity | `POLR1C`, `RIOK2`, `DIMT1`, `GNL2` |
| **DOWN** | Nucleotide precursor supply and purine metabolism | `PRPS1`, `ADSL` |

`RAD51C` and `UBE2S` are additional negative candidates when modest proliferative adjustments accompany the biosynthetic response.

The positive arm is selective. Favor `CTSC` over generic cathepsin induction and `FNIP2` over obligatory increases in `FNIP1` or `FLCN`. `FNIP2` induction is compatible with feedback around folliculin–FNIP machinery, not proof that Ragulator function has been restored.

Likewise, `MYC` repression need not extend to `NPM1`, `NCL`, `ODC1` or broad S-phase withdrawal. This compact pattern provides little basis for inferring wholesale lipid repression or coordinated induction of Rag GTPases, pump subunits and autophagy machinery.

### HEK293T: sustained nucleolar and mitochondrial attenuation

The stronger negative allocation centers on machinery that builds cytosolic and mitochondrial ribosomes.

| Negative branch | Preferred **DOWN** responders |
|---|---|
| Nucleolar processing and ribosome assembly | `NOP16`, `BOP1`, `IMP4`, `RRP9`, `EBNA1BP2`, `MRTO4` |
| Mitochondrial ribosome production | `MRPL54`, `MRPL50`, `MRPL47`, `MRPL35`, `MRPS2` |
| Anabolic metabolism | `PSAT1`, `NSDHL` |

Supported extensions include `DDX49` for RNA maturation; `TIMM13`, `CHCHD4`, `CYCS`, `MPV17L2`, `TRMT61B` and `COX15` for mitochondrial maintenance and respiratory capacity; and `PYCR1` and `DDIT4` for metabolic and signaling adjustment.

Two sign exceptions distinguish sustained withdrawal from superficially similar nutrient stresses:

- **`PSAT1` and `DDIT4` can decrease.** Basal mTORC1 signaling supports an anabolic ATF4-dependent transcriptional component. Withdrawal of that input can reduce selected ATF4-associated transcripts without activating the eIF2-linked starvation response that would favor induction. For primary amino-acid insufficiency or charging failure, see `m20_charging`.
- **`NSDHL` can decrease.** Reduced sterol-synthetic investment can dominate when cholesterol mobilization remains adequate, in contrast to the HepG2 pump-defect response.

This pattern does not require `MYC` RNA repression or the particular maturation factors affected in K562. Conversely, mitochondrial contraction does not establish a primary mitochondrial import or translation defect. The compact `CD63`–`CTSC`–`FNIP2` feedback branch should be transferred only when independently supported.

## 5. Mixed lesions and degradation flux

When V-ATPase impairment plausibly affects both substrate recovery and nutrient signaling, use the **relative strength of the two transcriptional responses** to resolve competing signs:

- **Sterol rescue with little nucleolar repression:** substrate accessibility is the dominant constraint. Preserve the compact positive response.
- **Nucleolar and mitochondrial attenuation without sterol rescue:** sustained nutrient-signaling withdrawal is more likely to dominate. Favor selective biosynthetic repression.
- **Sterol and fatty-acid induction alongside growth-associated repression:** both constraints can operate simultaneously. Preserve positive lipid compensation while resolving nucleotide, one-carbon and ribosome-production investment independently.

Neither loss of lysosomal mTORC1 recruitment nor reduced kinase output requires `MTOR` or `RPTOR` RNA repression. Similarly, `[MOD-STRESS-AUTO]` induction reports transcriptional investment in recycling, not successful degradation.

**Autophagy initiation and terminal clearance can move in opposite directions.** Reduced mTORC1 signaling can relieve inhibition of autophagy initiation while defective acidification impairs breakdown of delivered cargo. Accumulated autophagic material is compatible with increased delivery, reduced clearance or both. Assign degradation flux only from evidence that distinguishes those processes.
