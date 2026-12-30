# RNA Polymerase III and Pre-tRNA Maturation

**Identify which RNA species is becoming limiting and at what stage it loses competence.** Failure to synthesize a precursor, remove its extensions, ligate its exons, install its terminal CCA or modify its decoding elements can all restrict translation. They differ in substrate coverage, persistence of the existing mature pool and potential to impair ribosome production independently of translation.

The central distinction is between **the abundance of competent tRNA molecules and the fraction of those molecules carrying an amino acid**. For each tRNA species, usable charged supply depends on both. A maturation defect can substantially shrink the competent pool while leaving the surviving molecules efficiently charged. It therefore does not automatically generate the uncharged-tRNA signal characteristic of cytosolic aminoacylation failure (`m20_charging`).

Two further distinctions determine the measured response:

- **Reduced input versus failed processing.** Existing mature tRNAs and assembled ribosomes can buffer reduced transcription. Continued transcription into a processing bottleneck instead generates defective intermediates that compete for maturation machinery or undergo surveillance and degradation.
- **Universal versus selective substrate requirements.** Terminal CCA addition affects nearly the entire tRNA repertoire. Intron removal and many modifications affect subsets whose importance depends on isoacceptor redundancy, codon demand and residual enzyme activity.

Most initiating RNA species here are poorly represented in conventional polyadenylated mRNA measurements. The informative readouts are often changes in translation maintenance, ribosome production, stress adaptation and proliferation rather than the deficient small RNAs themselves.

## 1. Pol III initiation and productive transcription

### Promoter architecture determines substrate coverage

| Promoter class | Recruitment mechanism | Principal vulnerability |
|---|---|---|
| **Type 1** | `GTF3A` (TFIIIA) recognizes the internal 5S control region and recruits TFIIIC, followed by BRF1-containing TFIIIB. | Preferential loss of 5S rRNA synthesis after TFIIIA depletion, without obligatory general tRNA deprivation. |
| **Type 2** | TFIIIC recognizes internal A and B boxes and positions the BRF1–TBP–BDP1 initiation complex upstream. | Canonical tRNA genes and related internally promoted transcription units. |
| **Type 3** | SNAPc recognizes upstream promoter elements and supports recruitment of BRF2-containing TFIIIB. | U6, U6atac, 7SK and other externally promoted small RNAs; processing or transcription-regulatory effects may outweigh tRNA limitation. |

TFIIIB establishes a stable platform for repeated initiation. The `POLR3C`–`POLR3F`–`POLR3G`/`POLR3GL` subcomplex supports polymerase recruitment and initiation. Alternative RPC7 paralogs can partially buffer one another when appropriately expressed. By contrast, the large catalytic subunits `POLR3A` and `POLR3B` support transcription across promoter classes. For subunits shared with other nuclear polymerases, use `m23_pol_ii` to resolve the wider transcriptional lesion.

**Loss of `MAF1` has different regulatory polarity.** Removing this growth-responsive Pol III repressor can permit increased small-RNA transcription. Mature tRNA abundance need not rise proportionally if processing capacity, quality control or demand becomes limiting.

### Buffered structural Pol III insufficiency

Partial loss of broadly required Pol III machinery can produce a **focal, DOWN-weighted response**, with roughly 10–50 detectable mRNA changes as a working reference for a buffered lesion.

Prioritize selective decreases in replication commitment (`MCM2`, `CDC45`, `TIPIN`) and translation or RNA maturation (`EIF5`, `WDR3`). These changes can occur without extensive `[MOD-E2F-REP]` or `[MOD-G2M]` contraction. In K562, substantial proliferative transcription can persist despite reduced small-RNA production.

The non-tRNA products of Pol III provide additional routes of propagation, each with a distinct prerequisite:

- **5S rRNA:** inadequate synthesis can restrict large-subunit production. Distinguish shortage of 5S RNA from failed incorporation of an available 5S RNP into pre-60S particles (`m16_pre60s`). Availability of the surveillance RNP also matters for `[MOD-P53]`.
- **7SL RNA:** a consequential shortage can impair signal-recognition-particle function (`m04_er_entry`), but does not establish compensatory induction of ER-entry machinery.
- **U6 and U6atac:** impaired spliceosomal RNA supply can create selective major- or minor-intron processing defects without coordinated induction of spliceosome genes.
- **7SK RNA:** altered sequestration of P-TEFb can affect Pol II pause release (`m24_elongation`); general Pol III impairment alone does not establish this downstream state.

A buffered production defect supplies little basis for `[MOD-ISR]` induction or compensatory `[MOD-RIBO]` expansion. Reconsider breadth when mature RNA reserves become limiting or multiple small-RNA-dependent processes demonstrably fail.

## 2. Transcript cleavage, termination and recycling

Because Pol III repeatedly transcribes short genes, productive output depends on recovery from backtracking, termination at oligo(dT) signals and rapid reinitiation as well as initial recruitment.

`POLR3K` (RPC10, the C11 homolog) supports intrinsic transcript cleavage and recovery of arrested polymerase complexes. Its functions are coupled to termination and recycling involving the `POLR3D`–`POLR3E` subcomplex. This kinetic bottleneck can produce a different mRNA response from reduced structural polymerase capacity.

For a **`POLR3K`-like response**, favor focal to low-moderate adaptive induction, roughly 30–70 detectable changes in the reference pattern.

| Branch | Supported UP candidates |
|---|---|
| Restricted stress and metabolic adaptation | `ATF4`, `PHGDH`, `PSAT1`, `EIF4EBP1` |
| Translation maintenance and redox buffering | `EIF1`, `EDF1`, `TRMT112`, `TXN` |
| Selected structural ribosomal proteins | `RPL8`, `RPS17` |
| ER entry and cotranslational processing | `SEC61G`, `SPCS2`, `OSTC` |
| Selective mitochondrial maintenance | `COX14`, `NDUFAB1` |

**`RPL8` and `RPS17` UP distinguish this pattern from the coordinated structural RP decreases seen in some nuclear pre-tRNA processing defects.** The restricted `ATF4`–`PHGDH`–`PSAT1` response likewise need not progress to sustained `[MOD-ISR]` feedback or broad amino-acid acquisition. Here `ATF4` RNA induction is an empirical candidate, not a deduction from preferential ATF4 translation.

**Local `SNRNP25` exception:** Where the perturbed locus can also affect neighboring `SNRNP25`, consider `SNRNP25` DOWN with `SNRNP48` and `SF3B6` UP. A local minor-spliceosome lesion, potentially compounded by reduced U6atac supply, is more specific than generalized spliceosome failure. Require locus-level evidence before transferring this pattern.

## 3. Nuclear precursor-end maturation and the RNase P/MRP intersection

### Determine which precursor ends remain unprocessed

- **Nuclear RNase P**, containing the catalytic RNA `RPPH1`, removes the 5′ leader. Its protein components support particle assembly, substrate recognition and cleavage.
- **RNase Z**, principally `ELAC2` in human pre-tRNA maturation, removes the 3′ trailer to expose the acceptor end for CCA addition. `ELAC2` also processes mitochondrial substrates; assess the mitochondrial contribution separately (`m01_mt_expression`).

A cleavage defect can increase leader- or trailer-containing intermediates while reducing mature products. Efficient surveillance can instead eliminate the defective intermediates. Neither outcome necessarily creates an excess of intact, uncharged tRNAs.

### Shared RNase P/MRP components create a second bottleneck

RNase MRP contains a distinct catalytic RNA, `RMRP`, but shares protein constituents with nuclear RNase P, including `POP1`, `POP5`, `POP7`, `RPP30`, `RPP38` and `RPP40`. Its nucleolar functions include pre-rRNA processing associated with formation of the mature 5.8S rRNA end.

Depletion of a shared protein can therefore restrict **both mature tRNA supply and productive ribosome biogenesis**. Weight the two contributions according to the subunit's role and residual particle stability. RPP-family membership alone establishes neither equivalent impairment of both particles nor disruption of the distinct mitochondrial RNase P machinery.

### Predominantly pre-tRNA-processing phenotype

When nuclear precursor maturation dominates, a moderate, mixed response of roughly 50–200 detectable changes is a useful reference. The distinguishing pattern is **`POP1` UP with coordinated cytosolic structural RP repression**, often without a sustained ISR.

| Direction | Discriminating candidates |
|---|---|
| **UP — processing compensation** | `POP1`; conditionally `WDR3` |
| **DOWN — structural `[MOD-RIBO]` branch** | `RPL15`, `RPL29`, `RPL3`, `RPL7A`, `RPL13`, `RPL23`; `RPS11`, `RPS3`, `RPS4X`, `RPS25`, `RPS9`, `RPS8`, `RPS6` |
| **DOWN — associated investment** | `EEF1G`, `TUBA1B`, `TUBB`; conditionally `LAS1L`, `PCLAF`, `AURKB`, `TUBB4B` |
| **Conditional DOWN** | `ATF4`, `HSPA5`; `TFRC` in the K562 reference |
| **Conditional UP** | `RAD51`, `TLK2`; selective mitochondrial responders `NDUFA11`, `NDUFA6`, `MRPL52` |

`WDR3` can rise here despite favoring DOWN in buffered structural Pol III insufficiency. `ATF4` can fall despite reduced translation output. Structural RP repression need not extend to nucleolar assembly factors, and selective replication or mitotic decreases need not indicate population-wide withdrawal.

**`RPP14` attribution:** Its shared bicistronic transcript architecture with `HTD2` complicates interpretation. That architecture alone does not establish detectable `HTD2` repression or a mitochondrial metabolic response.

### `RPP30` in HCT116: convergence with nucleolar processing defects

The HCT116 `RPP30` response extends beyond the predominantly pre-tRNA-processing pattern, with **roughly 300 detectable mRNA changes**. Its informative neighbors include the tRNA-modification factor `THUMPD1` and ribosome-production factors `NIP7`, `RRN3` and `EIF6`. Partial overlap across these distinct steps supports a combined RNA-maturation and ribosome-production interpretation.

| Direction | HCT116 `RPP30` responder neighborhood |
|---|---|
| **DOWN — replication and genome maintenance** | `FAM111B`, `FAM111A`, `NEIL3`, `MTBP`, `WDR76`, `SLF1` |
| **DOWN — growth-state and mitotic remodeling** | `KIF18B`, `MORC4`, `CTDSPL`, `NRF1`, `CCDC150`, `ETV5` |
| **UP — membrane, lipid and organelle remodeling** | `PSEN2`, `CERS4`, `REEP6`, `CHKB`, `THEM4` |
| **UP — signaling and regulatory changes** | `DRAM1`, `TAP1`, `RIPK2`, `E2F5` |
| **UP — additional context-specific responders** | `OLFM2`, `CARMIL2`, `IQANK1` |

The paired `FAM111A`/`FAM111B` decreases and the `NEIL3`–`MTBP`–`WDR76`–`SLF1` group are more discriminating than a generic expansion of replication markers. Preserve **`E2F5` UP** despite repression of proliferation-associated genes.

HCT116 checkpoint competence permits a nucleolar surveillance contribution, but `DRAM1` induction alone does not establish `[MOD-P53]`, autophagy or apoptosis. Likewise, `TAP1` and `RIPK2` induction does not establish a comprehensive interferon response. Recognize this broader phenotype even when structural RP repression is incomplete and the metabolic response of cytosolic charging failure is absent.

## 4. Intron excision and exon ligation

Only a subset of human nuclear tRNA genes contains introns. The `TSEN2`–`TSEN15`–`TSEN34`–`TSEN54` endonuclease complex cleaves these precursors, generating exon ends bearing a 2′,3′-cyclic phosphate and a 5′ hydroxyl. `RTCB` rejoins compatible ends through a guanylylation-dependent reaction supported by `DDX1`, `FAM98B`, `RTRAF` and archease. `CLP1`-associated end phosphorylation changes the availability of compatible substrates rather than performing ligation itself.

An endonuclease defect leaves intron-containing precursors uncleaved; a ligation defect leaves cleaved exons unjoined. Neither lesion directly eliminates the intronless tRNA pool.

### Restricted exon-ligation response

A selective `RTCB`-like lesion can produce **focal `[MOD-ISR]` adaptation without broad proliferative withdrawal**:

- **UP:** `ATF4`, `TRIB3`, `DDIT4`, `PHGDH`, `SLC7A5`; conditionally `PYCR1`.
- **DOWN:** the restricted sterol-synthesis sequence `FDPS`, `FDFT1`, `SQLE`.

The combination of `PHGDH` induction and selective sterol repression is more informative than assuming uniform `[MOD-ANAB]` contraction. Neither the remaining serine/one-carbon pathway nor sustained ISR feedback is obligatory.

`RTCB` also ligates the unconventional splice products generated by IRE1 cleavage of `XBP1` RNA. Under active ER stress, impaired ligation can weaken XBP1-dependent `[MOD-ER-UPR]` recruitment. Basal `RTCB` insufficiency does not establish repression of ER folding genes, and total `XBP1` RNA does not measure successful ligation.

Do not transfer the compact ligation phenotype wholesale to TSEN or accessory-factor depletion. Endonuclease destabilization and additional RNA substrates can change both severity and downstream direction.

## 5. Shared terminal-CCA addition

`TRNT1` installs C74–C75–A76 and restores incomplete or damaged CCA termini. A76 supplies the amino-acid acceptor site; the intact CCA end also participates in ribosomal interactions. The enzyme supports **both cytosolic and mitochondrial tRNAs**, including maintenance of molecules that have already completed earlier maturation steps.

A CCA-deficient tRNA is not equivalent to an intact tRNA awaiting its cognate amino acid. Nevertheless, extensive loss of functional acceptor ends can generate sustained translational stress across compartments.

### Consequential `TRNT1` insufficiency

Favor a **broad, DOWN-weighted response with a substantial adaptive arm** when terminal-end depletion is extensive. The distinguishing feature is sustained ISR feedback alongside loss of both S-phase and late-cycle transcription.

| Branch | Direction and target-specific emphasis |
|---|---|
| `[MOD-ISR]` | **UP:** prioritize `DDIT3`, `TRIB3`, `PPP1R15A` and `DDIT4`, with supported `ATF4` RNA induction and amino-acid acquisition. |
| Serine and one-carbon adaptation | **UP:** `PHGDH`, `PSAT1`, `GOT1`, `SHMT2`, `MTHFD2` can rise despite falling proliferative demand. |
| `[MOD-E2F-REP]` and `[MOD-G2M]` | **DOWN:** recover the supported licensing, nucleotide-supply, replication and mitotic branches when sustained withdrawal is evident. |
| Additional stress and recycling | **Conditional UP:** `IBTK`, `SQSTM1`, `MAP1LC3B`, `GADD45A`. |
| Sterol investment | **Conditional DOWN:** `SQLE`, `DHCR7`, `NSDHL`; resolve upstream sterol regulation separately. |

Two important exceptions distinguish this response from other broad translation lesions:

- **Mitochondrial tRNA incompetence does not imply mitochondrial mRNA depletion.** Translation of mitochondrially encoded respiratory proteins can fail without reduced transcription of their mRNAs.
- **Proliferative contraction does not require structural RP repression.** The `POP1` induction and coordinated `RPL`/`RPS` decreases associated with nuclear precursor-end defects are not defining features of `TRNT1` insufficiency.

## 6. Maturation-associated tRNA modifications

Determine whether the missing modification primarily affects **molecule survival, structural competence or decoding specificity**. Some modifications are installed on precursors; others depend on prior cleavage, intron removal or formation of the mature fold.

| Machinery | Modification | Principal vulnerability |
|---|---|---|
| `THUMPD1`–`NAT10` | N⁴-acetylcytidine, notably at C12 | Stability and function of susceptible tRNAs. The adaptor `THUMPD1` has a narrower substrate scope than `NAT10`. |
| `METTL1`–`WDR4` | m⁷G46 | Stability and abundance of susceptible tRNAs, with downstream codon-dependent translation effects. |
| `TRMT6`–`TRMT61A` | Cytosolic m¹A58 | T-loop integrity and stability, including potential sensitivity of initiator tRNA maturation. |
| `TRMT1` | N²,N²-dimethylguanosine at position 26 | Folding and functional competence of susceptible cytosolic and mitochondrial tRNAs. |
| `NSUN2` | Cytosine methylation at multiple sites | Susceptibility to cleavage, mature tRNA stability and tRNA-fragment production. |
| `ADAT2`–`ADAT3` | A34-to-I34 editing | Wobble recognition and codon coverage despite potentially preserved mature tRNA abundance. |
| PUS-family enzymes | Site- and substrate-specific pseudouridylation | Folding or decoding defects whose breadth depends on compartment and additional RNA substrates. |

**Stability-dominant defects** can resemble reduced transcription of the susceptible species even when precursor synthesis is intact. Assess whether the affected tRNAs are abundant, highly demanded or poorly buffered by alternative isoacceptors.

**Decoding-dominant defects** can leave both mature tRNA abundance and aminoacylation relatively intact. Codon-selective protein synthesis defects may precede any detectable mRNA response. A focal response is therefore compatible with a consequential decoding lesion.

**Substrate adaptors and multisubstrate enzymes are not interchangeable.** `THUMPD1` recruits `NAT10` to susceptible tRNAs; `NAT10` also modifies other RNA classes, including rRNA. The HCT116 overlap between `THUMPD1` and `RPP30` supports convergence of tRNA-quality and ribosome-production defects, not a general pre-rRNA processing role for `THUMPD1`.

For a selective modification lesion, favor focal or moderate consequences unless substrate coverage, demand or matched evidence supports wider propagation. Resolve restricted `[MOD-ISR]` adaptation against reduced `[MOD-RIBO]` investment according to the actual limitation. Dual-compartment activity broadens the potential substrate repertoire; it does not establish the `TRNT1` response or determine mitochondrial transcript polarity.
