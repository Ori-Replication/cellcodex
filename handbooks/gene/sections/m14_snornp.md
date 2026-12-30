# snoRNP Assembly and Guide-Directed rRNA Modification

Small nucleolar ribonucleoproteins (snoRNPs) separate **substrate recognition by a guide RNA from catalysis by a shared protein core**. Loss of an individual guide, failure to stabilize a class of guides and depletion of a catalytic core protein therefore affect different sets of rRNA substrates.

The decisive prediction question is whether **hypomodified rRNA still matures into functional ribosomes**. A modification deficit can impair ribosome performance while leaving substantial subunit production intact. A shared assembly defect can additionally disable guides required for precursor folding and processing, converting a ribosome-quality defect into a ribosome-supply bottleneck.

## Two guide-dependent modification systems

| Property | Box C/D snoRNP | Box H/ACA snoRNP |
|---|---|---|
| Principal reaction | Ribose 2′-O-methylation (Nm) | Uridine isomerization to pseudouridine (Ψ) |
| Catalytic protein | `FBL` (fibrillarin) | `DKC1` (dyskerin) |
| Other mature core proteins | `NOP56`, `NOP58`, `SNU13` | `NOP10`, `NHP2`, `GAR1` |
| Guide architecture | C/D and often internal C′/D′ motifs with adjacent antisense elements | Two hairpins separated by an H-box hinge and followed by an ACA-containing tail |
| Substrate positioning | Guide–substrate duplex fixes the target ribose relative to box D or D′ | Two guide arms expose the target uridine in a pseudouridylation pocket |
| Consequence of early assembly failure | Impaired guide protection, methylation and potentially processing-guide function | Destabilization of H/ACA RNAs and reduced pseudouridylation across multiple substrates |

Both systems modify precursors of **18S small-subunit rRNA and 5.8S/28S large-subunit rRNAs**. Assign subunit specificity from the affected guides and maturation intermediates, not from the shared core alone.

### Box C/D: positional specification of methylation

`SNU13` (15.5K, formerly NHP2L1) recognizes a kink-turn structure in the guide RNA. `NOP58` and `NOP56` organize the particle and position `FBL` for catalysis. The substrate nucleotide paired to the **fifth guide nucleotide upstream of box D or D′** receives a methyl group from S-adenosylmethionine.

Individual guide loss preferentially affects the cognate site or small set of sites. Overlapping guides and residual modification occupancy can buffer the lesion, whereas loss of modifications near decoding, catalytic or intersubunit-contact regions can disproportionately impair ribosome performance.

Distinguish loss of methyltransferase activity in an otherwise assembled particle from depletion of `FBL` itself. The latter can also compromise particle integrity and processing functions. The same distinction applies to `DKC1` in H/ACA particles.

**`SNU13` and `NHP2` are distinct proteins.** Their historical nomenclature does not imply a shared modification chemistry.

### Box H/ACA: substrate presentation and pseudouridylation

Each productive guide pocket pairs with sequences flanking a target uridine, presenting the unpaired nucleotide to `DKC1`. Pseudouridylation alters local hydrogen bonding, hydration and stacking without changing the RNA sequence. A guide with two productive pockets can affect multiple sites; disruption of one pocket need not disable the other.

`DKC1`, `NOP10` and `NHP2` establish the early catalytic and RNA-binding framework. `GAR1` supports productive substrate handling and turnover in the mature particle. Consequently, an early assembly defect can deplete multiple H/ACA RNAs, whereas defective late particle function can reduce modification efficiency despite substantial guide retention.

## Guide biogenesis and assembly dependencies

Most human modification-guide snoRNAs are intronic. Host-transcript splicing, intron debranching and trimming generate mature guide ends, while core-protein binding protects the RNA from further degradation. Independently transcribed snoRNAs use partly distinct maturation routes but likewise depend on productive particle assembly.

**Host-gene mRNA, mature snoRNA abundance and rRNA modification occupancy are separate readouts.** Failed assembly can eliminate a mature guide despite normal host transcription. Conversely, increased host mRNA does not establish increased guide supply or modification activity. Where the assay does not capture mature snoRNAs or modification states, use these molecular consequences to explain downstream RNA changes rather than substituting host-gene calls for them.

### NOP58-specific chaperoning

Newly synthesized `NOP58` requires assisted maturation before productive incorporation into box C/D particles. The HSP90-associated R2TP machinery comprises `RUVBL1`, `RUVBL2`, `RPAP3` and `PIH1D1`. **`NOPCHAP1` (C12orf45)** facilitates the interaction of `NOP58` with the RUVBL assembly machinery. `NUFIP1`, `ZNHIT3` and `ZNHIT6` participate in the broader network of transient box C/D assembly intermediates.

The relevant causal chain is:

**Loss of NOPCHAP1 → reduced supply of assembly-competent NOP58 → defective box C/D particle formation and guide protection → impaired methylation and potentially processing-guide deployment → reduced maturation-competent preribosome supply.**

This gives `NOPCHAP1` depletion a stronger route to extensive maturation failure than loss of an isolated methylation guide. It does not require `NOP58` mRNA repression. Conversely, shared R2TP components serve multiple clients; establish the contribution of box C/D assembly before attributing their broader phenotypes to `NOP58` insufficiency.

### H/ACA protection and assembly-factor exchange

`SHQ1` protects unassembled dyskerin and restricts premature RNA interactions. Subsequent assembly involves the `DKC1`–`NOP10`–`NHP2` framework and transient assembly factor `NAF1`. Replacement of `NAF1` by `GAR1` establishes the mature particle.

This sequence distinguishes impaired dyskerin stabilization, defective initial guide capture and impaired mature-particle turnover. Favor widespread guide destabilization most strongly for lesions affecting the early protective framework.

The H/ACA core also stabilizes telomerase RNA. Acute H/ACA insufficiency does not establish telomere exhaustion. Prioritize immediate RNA-maturation consequences unless independent evidence supports a consequential telomere defect (`m35_genome_repair`).

## From modification loss to response breadth

Existing mature ribosomes retain their installed modifications. The burden of an acute lesion therefore depends on how rapidly newly synthesized, affected particles replace the pre-existing pool, as well as on residual snoRNP activity and the importance of the affected sites.

| Functional outcome | Evidence favoring this interpretation | Prediction implications |
|---|---|---|
| **Site-selective hypomodification** | Individual guide loss, overlapping guide activity or substantial residual occupancy | Minimal to focal response unless the affected site has exceptional functional importance. |
| **Quality-limited ribosome production** | Reduced modification across multiple sites with preserved precursor processing and subunit output | Selective adaptation or surveillance; extensive proliferative withdrawal is a weak default. |
| **Maturation-limited ribosome production** | Destabilization of processing guides, defective precursor folding, increased discard of intermediates or reduced mature subunit supply | Potentially broad nucleolar surveillance and growth remodeling, calibrated to the actual supply deficit. |

The number of affected modification sites is less informative than the survival of functional processing particles and the ability of hypomodified precursors to complete maturation.

When subunit production becomes limiting, assess the **5S RNP–MDM2 surveillance connection** described in `m16_pre60s`. A competent connection can recruit `[MOD-P53]`; subsequent withdrawal can recruit `[MOD-E2F-REP]`, `[MOD-G2M]` and selected branches of `[MOD-ANAB]`. Resolve `[MOD-RIBO]` separately: impaired snoRNP function does not establish coordinated repression of snoRNP-core transcripts or structural ribosomal genes.

## Directional patterns and target-specific exceptions

### NOPCHAP1 depletion: mixed surveillance and growth withdrawal

Substantial NOP58 chaperoning failure in a proliferating, checkpoint-competent background can produce a broad mixed response. The distinctive pattern combines nucleolar surveillance, selective stress adaptation and declining replication and mitotic investment.

| Branch | Directional interpretation |
|---|---|
| Nucleolar surveillance | **UP:** `[MOD-P53]`, with `MDM2`, `ZMAT3`, `TP53I3`, `FDXR` and `RPS27L` particularly informative in this pattern. |
| Selective stress adaptation | **UP:** `DDIT3`, `TRIB3` and `PSPH`; consider `PPP1R15A` with sustained stress feedback. |
| Proliferative withdrawal | **DOWN:** `[MOD-E2F-REP]` and `[MOD-G2M]` when both phases contract. Supported extensions beyond the Core anchors include `ORC3`, `SLBP`, `BARD1` and `POC1A`. |
| Growth-associated carbon metabolism | **DOWN:** `PHGDH`, `SHMT2` and `MTHFD2` when proliferative one-carbon demand declines. |

**Preserve the `PSPH` UP versus `PHGDH` DOWN split when this pattern is supported.** Selective stress recruitment of `PSPH` can coexist with declining growth-associated serine and one-carbon investment. Neither sign establishes the direction of `PSAT1`.

Additional branches require evidence of the corresponding change in workload:

- **Ribosomal investment:** Selective `RPL14`, `RPL7A`, `RPL31`, `RPS2`, `RPS23` and `RPSA` **DOWN** can accompany broader biosynthetic withdrawal. This does not require uniform structural ribosomal repression or decreases in `NOP16` and `PPAN`.
- **ER maintenance:** `STT3A`, `OSTC` and `CALR` **DOWN** are plausible when reduced nascent-client supply recruits the contraction state of `[MOD-ER-UPR]`.
- **Stress severity:** `BAX` **UP** requires support for the damage or apoptotic-priming branch beyond ordinary checkpoint activation.

`DDIT3` and `TRIB3` induction alone does not justify completing the nutrient-acquisition arm of `[MOD-ISR]`. Likewise, NOP58 chaperoning failure supplies no independent basis for `HSPA9` induction, respiratory-chain repression or wholesale lipid-biosynthetic contraction.

### H/ACA insufficiency: selective surveillance with retained subunit output

When partial H/ACA insufficiency primarily reduces pseudouridylation and substantial preribosome maturation persists, favor a **focal response**, potentially limited to a few dozen detected transcripts. The following pattern is more informative for this regime than a complete nucleolar-arrest signature:

| Branch | Selective directional candidates |
|---|---|
| Competent surveillance | **UP:** `MDM2`, `RPS27L`, `FDXR` |
| Additional maintenance response | **UP:** `ISCU` where independently supported; `JUND` and `KLF6` are conditional extensions. |
| Replication-associated chromatin | **DOWN:** `PCLAF`, `CDCA7`, `UHRF1`, `MCM5`, `HELLS` |
| Mitotic and cytoskeletal investment | **DOWN:** `BIRC5`, `TUBA1B`, `TUBA1C`, `TUBB` when the corresponding population or structural program contracts. |

Selective `MDM2` and `RPS27L` induction need not extend to the full `[MOD-P53]` regulon. Similarly, `MCM5` and `PCLAF` repression can precede or occur without coordinated loss of licensing and nucleotide-supply transcripts. Expand the replication-associated chromatin and nuclear-architecture branches only when their contraction is coherent.

`FDXR` and `ISCU` induction does not establish generalized mitochondrial import, translation or respiratory compensation. In particular, resolve `FDXR` through its checkpoint association before invoking a mitochondrial mechanism.

**Focality is conditional on retained maturation capacity, not an intrinsic property of H/ACA proteins.** Severe early-core destabilization that substantially reduces mature subunit supply warrants reassessment under the maturation-limited regime, without a class-specific ceiling. In a p53-impaired context, retain the underlying guide and maturation lesion but reconstruct growth and stress consequences independently of canonical surveillance.

## Mechanistic boundaries

Route by the first interrupted function:

- **Shared guide construction, stabilization or modification activity:** this section, including NOP58-specific chaperoning.
- **Production of the common 47S precursor:** `m13_pol_i`.
- **Dedicated U3 deployment and small-subunit precursor cleavage:** `m15_pre40s`.
- **Dedicated U8 release, large-subunit remodeling and 5S RNP surveillance:** `m16_pre60s`.
- **Spliceosomal snRNP biogenesis and early splice-site recognition:** `m27_splice_selection`.

A shared box C/D assembly lesion can compromise both U3 and U8 function. In that case, use the relevant maturation chapters to resolve downstream bottlenecks without reclassifying the initiating defect as two independent processing lesions. Conversely, altered expression of `FBL`, `NOP58`, `DKC1` or other snoRNP components during unrelated ribosome stress is not evidence that guide assembly itself is the primary lesion.
