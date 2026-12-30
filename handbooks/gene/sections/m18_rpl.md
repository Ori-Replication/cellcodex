# Structural 60S Insufficiency and Large-Subunit Stoichiometry

Depletion of a structural cytosolic large-subunit protein can leave rRNA synthesis and the supply of other ribosomal proteins relatively intact while limiting the production of functional 60S particles. Incomplete particles undergo surveillance, unincorporated proteins require disposal, and the balance between available 40S and 60S subunits shifts. A stalk defect can instead leave substantial numbers of assembled particles unable to sustain productive elongation.

Resolve three consequences separately: **loss of productive translation capacity, redistribution of ribosome assembly and maintenance investment, and transmission of nucleolar stress to the cell-cycle machinery**. The first two can be profound even when the third is impaired. Structural 60S depletion can alter more than 2,000 transcripts in either HepG2 or K562 while driving opposite changes in the same replication and kinetochore genes.

For nonstructural 60S maturation and 5S RNP recruitment, see `m16_pre60s`; for structural 40S insufficiency, see `m17_rps`. Mitochondrial ribosomal proteins belong to `m01_mt_expression`.

## Identify the structural and surveillance defect

### Structural proteins limiting productive assembly

For essential proteins such as `RPL4`, `RPL6`, `RPL7`, `RPL8`, `RPL14`, `RPL17`, `RPL23`, `RPL23A`, `RPL31`, `RPL32`, `RPL35A` and `RPL36`, establish how strongly depletion restricts productive particle formation. Incorporation stage, local rRNA contacts and the stability of incomplete intermediates influence how much assembly and disposal stress accompanies the translation deficit.

The informative scale variable is **replacement of functional ribosomes relative to cellular demand**. Existing ribosomes can buffer a slow decline in new particle production. Conversely, a relatively low-abundance structural transcript such as `RPL31` can become limiting enough to produce extensive remodeling. High baseline `RPL10` RNA does not predict a larger response.

### RPL5 and RPL11: loss of the surveillance signal itself

When assembly fails elsewhere in the large subunit, a non-incorporated pool of **RPL5–RPL11–5S rRNA complexes** can inhibit MDM2 and stabilize p53. Depleting `RPL5` or `RPL11` impairs both 60S production and formation or availability of the complex that communicates the defect.

For either target, retain the productive-subunit deficit and assess disposal and growth consequences, but **downgrade `[MOD-P53]` and the inference of synchronized replication and late-cycle repression** even in a TP53-wild-type cell. Residual signaling, alternative p53 inputs and p53-independent arrest remain possible. Loss of this surveillance route does not reproduce every feature of TP53 deficiency.

Conversely, surveillance after depletion of another RPL can operate through redistribution of existing 5S RNPs without increasing `RPL5` or `RPL11` RNA.

Other reported RPL–MDM2 interactions do not establish equivalent dependencies. `RPL6` and `RPL23` depletion retain strong checkpoint-associated responses in HepG2. `RPL26` can support stress-dependent translation of TP53 mRNA, so selected p53 outputs may weaken after its depletion, but the primary lesion remains structural 60S insufficiency. For defects in the machinery that UFMylates ER-bound ribosomes, see `m04_er_entry`.

### RPLP0 versus the acidic stalk proteins

`RPLP0` anchors the RPLP1–RPLP2 heterodimers that recruit translational GTPases. Loss of stalk function can therefore impair elongation more severely than mature particle counts suggest.

- **`RPLP0`:** HepG2 depletion produced approximately 2,300 detected changes, with deep `[MOD-G2M]` repression extending through `PBK`, `CIT`, `PRR11` and `KIF15`, alongside `DTL`, `MND1` and `BRCA2` loss. The induced neighborhood was less typical of structural RPL depletion; useful positives include `PRKD2`, `EIF5A2`, `ELK3`, `USP38`, `ARID5A`, `RNF113A`, `BCR`, `MAP2K5`, `NDEL1` and `GKAP1`.
- **`RPLP1` or `RPLP2`:** Assess residual stalk occupancy, heterodimer stability and factor-dependent translation. When impaired function of assembled particles dominates, give less weight to nucleolar surveillance than after a demonstrated assembly blockade. Loss of one acidic component need not phenocopy loss of the anchor.

## Empirical scale of structural depletion

The following Replogle–Nadig training groups establish how far structural insufficiency can propagate. Counts are approximate totals across both directions.

| Training reference | Depleted targets | Observed response |
|---|---|---|
| HepG2 | `RPL35A`, `RPL7`, `RPL23`, `RPL32`, `RPL36`, `RPL6` | ~2,350–2,650 genes; particularly coherent induced neighborhood and extensive late-cycle repression |
| K562 | `RPL6`, `RPL17`, `RPL23`, `RPL31`, `RPL36` | ~2,200–2,500 genes; frequently UP-dominant despite contraction of biosynthetic investment |
| K562 | `RPL27A`, `RPL23A` | More than 2,000 genes; prominent maintenance and trafficking responses |
| K562 | `RPL24`, `RPL26`, `RPL30`, `RPL38` | ~1,650–1,800 genes; substantial target-specific differences in induced membership |

In HepG2, `RPL4` and `RPL17` closely resemble the first group, and `RPL10A` also produces an extensive response. `RPL14`, `RPL8`, `RPL31` and `RPL10` often show less complete induction of the characteristic neighborhood despite substantial proliferative repression. Use Core §1 to calibrate breadth outside these conditions; neither a weaker induced neighborhood nor an impaired checkpoint establishes a small response.

## Ribosome economy and selective stress adaptation

In the strong structural RPL training responses, the characteristic `[MOD-RIBO]` pattern is **reduced bulk investment in mature translation machinery alongside selective increases in assembly, processing and maintenance transcripts**. This differs from the widespread relative enrichment of ribosomal transcripts sometimes seen when initiation or elongation is limited downstream of intact ribosome production.

| Branch | HepG2 evidence | K562 evidence |
|---|---|---|
| Bulk growth and translation **DOWN** | `RPL3`, `RPL12`, `RPS9`, `RPS23`, `EIF4B`, `EIF3E`, `EIF3F`, `EIF3L`, `PABPC1`; growth-linked RNA handling including `HNRNPA1`, `YBX1`, `ALYREF`, `DDX39A` | `MYC`, `ODC1`, `PTMA`, `RPL3`, `RPS9`, `EIF4B`, `EEF1A1`, `EEF2`; extensions include `EIF4G1`, `DDX3X`, `YBX1` |
| Selective assembly and surveillance **UP** | `KRR1`, `PNO1`, `SBDS`, `RPF2`, `RRS1`, `RIOK3`, `GPATCH4`, `EXOSC1`, `RBM19`, `PIN4` | `KRR1`, `EXOSC1`, `EXOSC8`, `ZCCHC7`, `NOL7`, `DDX50`, `ZNHIT3`; selected RNA-processing increases include `SRSF3`, `RP9`, `RBM22`, `FIP1L1` |
| Additional maintenance **UP** | `EIF5`, `EIF1B` and occasional structural exceptions such as `RPL27`, `RPL36` or `RPL26L1` | `DNAJC1`, `SRP9`, `CDK2AP1`; selected disposal factors including `ZFAND2B`, `GABARAPL2`, `VPS35`, `FUCA1` |

The mixed assembly response extends across subunits. For example, increases in `KRR1` and `PNO1` do not relocate the primary defect to the 40S processome. `EXOSC8` is a better positive candidate in the K562 pattern than as a general HepG2 rule.

**Disposal and recycling.** Orphan ribosomal proteins provide a specific reason to examine the cargo-handling and ubiquitin branches of `[MOD-STRESS-AUTO]`. Recurrent `SQSTM1`, `TAX1BP1`, `ZFAND2A` and `IFRD1` induction can extend to `NBR1`, `GABARAP` and `ATG3`. HepG2 additionally supports `ATG101`, `PSMF1`, `UBE2D2`, `RAD23A`, `AUP1`, `APPBP2`, `CLN8`, `ATP6AP1`, `SNX2` and `LAMTOR4`. Selective disposal recruitment does not establish primary proteasome failure.

**ISR versus anabolic withdrawal.** `DDIT3` induction can accompany an incomplete `[MOD-ISR]`. Even with `ATF4`-associated adaptation, `[MOD-ANAB]` contraction can drive `PHGDH`, `SHMT2` and `MTHFD2` **DOWN** in HepG2. `PSAT1` is less consistent there, and `PSPH` can rise. K562 more often supports coordinated `PHGDH`, `PSAT1` and `MTHFD2` loss. In HepG2, `SLC7A11` and `DDIT4` can also decrease. These patterns favor branch-specific arbitration over a complete amino-acid starvation response.

## HepG2: checkpoint-linked withdrawal and a distinct induced neighborhood

### Extend repression through chromosome segregation and cytokinesis

When the 5S RNP–MDM2 route activates `[MOD-P53]` and downstream RB/DREAM control remains effective, resolve both `[MOD-E2F-REP]` and `[MOD-G2M]` toward contraction. In HepG2 structural RPL responses, extensive late-cycle repression is often more reproducible than induction of any single p53 effector. Detectable `CDKN1A` induction is not required. `TP53I3` and `PPM1D` can extend the Core surveillance anchors.

The combination of `NDC80`/`NUF2`, `CDCA8`, `PBK`, `KIFC1`/`KIF15`, `CIT` and `CEP55` repression is especially informative. Recover the intervening spindle, attachment, segregation and cytokinesis machinery through `[MOD-G2M]`, with target-specific emphasis:

| Depleted targets | Distinctive DOWN evidence |
|---|---|
| `RPL7`, `RPL23`, `RPL32`, `RPL36` | Strong spindle–kinetochore–cytokinesis contraction; consider extensions such as `TROAP`, `GTSE1`, `SHCBP1`, `DEPDC1B` and `PRR11` |
| `RPL35A`, `RPL6` | `E2F1` and `RAD51AP1` loss prominent for `RPL35A`; `RPL6` couples `NDC80` and `CEP55` loss to `DTL`, `MCM10` and `RAD51AP1` repression |
| `RPL17`, `RPL14` | Deep mitotic withdrawal with replication-associated repair loss extending to `FANCA` or `BRCA2` |
| `RPL8`, `RPL10` | Relatively strong `DTL`, `ASF1B`, `CDC6` and `CLSPN` repression alongside late-cycle loss |
| `RPL31` | Pronounced `CEP55`, `RACGAP1`, `KIF14`, `CENPE` and `BUB1B` repression despite a less extensive overall response |
| `RPL10A` | Strong `AURKB`/`CDCA8`/`CENPA` and `KIF2C`/`KIFC1` contraction |

`RAD51AP1` repression is more dependable here than a blanket inference of `RAD51` loss. `POLD4` and `CCND3` can increase despite withdrawal of the principal proliferative program.

### CYB5D2/MR1/WBP1L-associated induction

The HepG2 positive response extends beyond checkpoint feedback. **`CYB5D2`, `MR1`, `WBP1L` and `CDK10`** identify a recurrent empirical neighborhood, not a demonstrated single regulon.

- `CYB5D2` is particularly favored after `RPL35A`, `RPL7`, `RPL36` or `RPL10A` depletion.
- `MR1` and `WBP1L` recur prominently with `RPL35A`, `RPL7`, `RPL23`, `RPL6` and `RPL4`; `MR1` also accompanies `RPL32` loss.
- `CDK10` frequently rises despite extensive repression of proliferative cyclin–CDK machinery. `PRKD2` is especially informative for `RPL23`, `RPL32`, `RPL17` and `RPLP0`.
- Recurrent extensions include `TIMM21`, `GLI4`, `ZHX3`, `FLYWCH1`, `EVL`, `RNF113A`, `ARID5A`, `EPN2` and `UNC119B`. In closely matched broad responses, examine `GKAP1`, `PEX11B`, `WDR20`, `TCTA`, `TMEM267`, `ZNF414`, `PPP1R37`, `R3HCC1L`, `ARAF`, `ELL`, `SLC25A12`, `ALKBH3` and `FBXO33`.

`RPL10`, `RPL8`, `RPL14` and `RPL31` may retain only subsets of these extensions. An `MR1`/`WBP1L` response remains informative without prominent `CYB5D2`; `MR1` induction alone does not establish antigen-presentation or interferon activation.

### Secretory workload and membrane investment

Reduced productive translation can lower ER client influx even as cytosolic disposal demand increases. In HepG2, favor the **maintenance-contraction** branch of `[MOD-ER-UPR]` when luminal workload falls. Beyond the Core chaperones, supported decreases include `PPIB`, `CALU`, `RCN1`, `ERO1A`, `PRDX4`, `TMX4`, `OSTC`, `SPCS3`, `LMAN1`, `NUCB1`, `CNPY3`, `MESD` and `SURF4`. Selected targeting and quality-control transcripts such as `CREB3`, `TMEM147`, `EMC7` and `SEC61G` can instead rise.

Fatty-acid and sterol investment commonly contract through `[MOD-ANAB]`, with `SREBF1`, `IDI1`, `MSMO1`, `SC5D` and `LDLR` as additional DOWN candidates. **`DHCR24` rises after `RPL6` or `RPL26` depletion in HepG2** despite this broader tendency.

Interphase organization can also diverge from the spindle: `EVL`, `RHOC`, `LIMA1`, `ARPC2`, `KIF1C`, `RAB8A`, `RAB27A`, `SYS1` and `NAPA` are plausible increases alongside mitotic kinesin repression.

## K562: distributed maintenance without canonical p53 surveillance

### VPS50-associated induction

The strongest `VPS50`-associated responses follow `RPL27A`, `RPL30`, `RPL24`, `RPL23A` or `RPL38` depletion. The neighborhood combines trafficking, RNA handling and other maintenance functions. It is distinct from the HepG2 induced pattern even where individual transcripts overlap.

| Depleted targets | Favored UP | Favored DOWN |
|---|---|---|
| `RPL24`, `RPL30` | `VPS50`, `VPS52`, `TTI2` | `JRK`, `UBE3C`, `SNUPN`, `CDK16` |
| `RPL27A` | `VPS50`, `HELQ`, `FKTN`, `WBP1L`, `EPN2`, `WASHC1` | `KMT2D`, `GEN1`, `SCAF1`, `BRAT1`, `LIG3` |
| `RPL38` | `VPS50`, `PEX11B`, `ARSK`, `ATG4C`, `TTC33`, `DNAJC17`, `MTFR2`, `MSL3` | Check the recurrent negative neighborhood below rather than assuming the complete `RPL24`/`RPL30` pattern |
| `RPL23A` | `VPS50`, `PEX11B`, `ARSK`, `ATPAF2`, `DDX59`, `GPKOW`, `PPP2R3B`, `FBXL5`, `ARNT` | `PIAS2`, `VMA21`, `STK26`, `CNOT9`, `PIK3CB`, `EP400`, `ARID2` |
| `RPL26` | `ATG4C`, `SLC38A6`, `SNAPC3`, `MTFR2`, `EFHC1`, `PIP4K2B`, `ELMOD3`, `EXT2`, `CHAC2`, `TBC1D13`, `SNX8` | `NPAT`, `WDR6`, `ARID2`, `DCAF1`, `VHL`, `PAXIP1`, `RBMXL1`, `DOT1L` |

Across compatible K562 records, additional positives include `TSTD2`, `MON1A`, `WASHC2C`, `BNIP1`, `PEX14`, `PUDP`, `DVL2`, `DHX57` and `CMTR1`. The recurrent negative neighborhood includes `JRK`, `SNUPN`, `RBMXL1`, `CDK16`, `UBE3C`, `BRAT1`, `LIG3`, `PNKP`, `ARID2` and `DOT1L`.

`RPL26` is a peripheral member of this group; `VPS50` induction is not compulsory. Nor does the neighborhood identify a primary endosomal sorting defect.

### Mixed replication and mitotic polarity

In K562, contraction of MYC-linked growth and `[MOD-RIBO]` can coexist with selective enrichment of replication, recombination and kinetochore transcripts. Loss of canonical p53 surveillance removes one route to coordinated withdrawal; it does not itself cause these increases.

A negative component can include `RRM2`, `CCNB1`, `PLK1`, `AURKB`, `DLGAP5` and `TUBB4B`. Resolve the rest of `[MOD-E2F-REP]` and `[MOD-G2M]` against target-specific evidence for retained or enriched phase-associated RNA. Even `FOXM1`, `NDC80`, `NUF2` or `CHEK1` can rise. Increased `BRCA1` or `RAD51AP1` can coexist with loss of `LIG3`, `PNKP`, `GEN1` or `BRAT1`; the response is not uniform repair induction.

Where erythroid iron handling is active, consider `FTH1`, `NCOA4` and `BNIP3L` **UP** with `TFRC` **DOWN**. This branch depends on lineage and iron demand, not TP53 status. `FTH1` induction does not establish parallel `FTL` induction.

## Target-resolved reversals between K562 and HepG2

`RPL6` depletion produced **2,401 detected changes in K562 and 2,425 in HepG2, with 128 sign reversals**. `NDC80`, `RAD51AP1`, `CHEK1` and `BRCA1` rose in K562 and fell in HepG2; `FDXR` and `DHCR24` did the reverse. Similar response breadth concealed different cell-cycle, checkpoint and metabolic states.

Each column below records opposing changes relative to the respective matched controls, not differences in baseline expression.

| Depleted target | **UP in K562 / DOWN in HepG2** | **DOWN in K562 / UP in HepG2** |
|---|---|---|
| `RPL6` | `NDC80`, `RAD51AP1`, `CHEK1`, `BRCA1`, `PSMC3IP`, `PARPBP`, `POC1A`, `CENPM`, `FNIP2` | `FDXR`, `DHCR24`, `EVL`, `RAB27A`, `TGFBRAP1`, `HSPA4L`, `EEA1`, `CSNK1G2`, `B4GALT5`, `MLXIP` |
| `RPL17` | `CEP55`, `NDC80`, `NUF2`, `RAD51AP1`, `RMI2`, `ORC6`, `CDKN3`, `MIS18A`, `FNIP2` | `TBK1`, `TBC1D23`, `RAB27A`, `DHX37`, `SLC35F2`, `HSPA4L`, `ZNF770`, `CAMTA1` |
| `RPL7` | `DIAPH3`, `RAD51AP1`, `FOXM1`, `BRCA1`, `ORC6`, `CDCA5`, `CHEK1`, `CENPK`, `VRK1` | `EVL`, `RAB27A`, `FDXR`, `ESRRA`, `TGFBRAP1`, `GTF2E2`, `SMURF2`, `ZNF706`, `YBX3`, `HSPH1` |
| `RPL23` | `NDC80`, `RAD51AP1`, `CDKN3`, `BRCA1`, `MIS18A`, `CENPK`, `PSMC3IP`, `CENPM`, `FNIP2` | `EVL`, `RAB27A`, `HSPA4L`, `SLC35F2`, `TBK1`, `STK26`, `MBOAT7`, `TASOR2`, `ZNF706` |
| `RPL23A` | `NEK2`, `NUF2`, `NDC80`, `BRCA1`, `CHEK1`, `SGO2`, `RAD51AP1`, `FNIP2` | `EVL`, `HSPA4L`, `EEA1`, `YBX3`, `TFRC`, `ZNF706`, `ISOC2`, `PEBP1`, `HSPH1` |
| `RPL36` | `CENPK`, `E2F1`, `ORC6`, `BRCA1`, `MCM5`, `POC1A`, `CENPM`, `VRK1` | `RAB27A`, `HSPA4L`, `FDXR`, `ATP1A1`, `ZNF706`, `TXNRD1`, `TFRC`, `YBX3`, `PEBP1` |
| `RPL14` | `SPDL1`, `CENPK`, `ORC6`, `PARPBP`, `CHEK1`, `VRK1`, `PRIM1`, `FNIP2` | `EVL`, `HSPA4L`, `FAM162A`, `RAB27A`, `SAV1`, `MAPKAPK3`, `TASOR2`, `TFRC`, `ATP1A1` |
| `RPL31` | `DIAPH3`, `FOXM1`, `NDC80`, `RAD51AP1`, `CENPK`, `PARPBP`, `ORC6`, `MIS18A` | `EVL`, `RAB27A`, `TGFBR1`, `TFRC`, `STAT3`, `SLC39A14`, `TAGLN2`, `ZNF706`, `CAMTA1`, `ATP1A1` |
| `RPL26` | `PSMC3IP`, `MIS18A`, `CENPK`, `VRK1`, `DONSON`, `RFC4`, `HAUS1` | `TBC1D23`, `DHCR24`, `YES1`, `HSPA4L`, `SLC39A14`, `SEC61A1`, `RAB4A`, `NDUFB2`, `CFLAR` |
| `RPL24` | `BRCA1`, `DIAPH3`, `POC1A`, `CHEK1`, `ORC6`, `RAD51AP1`, `CENPK`, `N4BP2` | `RAB27A`, `FAM162A`, `ZNF706`, `ANXA2`, `SLC39A4` |

The two columns have different transfer requirements. Recurrent `ORC6`, `RAD51AP1`, `CENPK` and `NDC80` reversals warrant close examination of replication and late-cycle occupancy. `RPL17` is particularly informative because even `CEP55` and `NUF2` reverse. On the reciprocal side, `FDXR` has a direct checkpoint connection, but `EVL`, `RAB27A`, `HSPA4L`, `EEA1` and `ZNF706` cannot be assigned from TP53 status alone. Resolve `DHCR24` and `TFRC` against the specific sterol and iron contexts rather than extending their observed reversals to every RPL lesion.

## Secondary mitochondrial maintenance

Cytosolic 60S insufficiency can increase selected nuclear-encoded mitochondrial maintenance transcripts while mitochondrial-genome-derived RNAs decline. The two RNA pools need not move together.

- **Shared UP candidates:** `ISCU`, `NDUFA2`, `NDUFB5`, `COX6A1`, `MRPS22` and `FDX2`.
- **HepG2:** Additional increases include `ATP5IF1`, `NDUFAF8`, `NDUFB9`, `COQ10B`, `MPC1`, `COX6B1`, `UQCR11`, `RAB5IF`, `TMEM126A`, `COA6` and `HSCB`. `MT-ND6` and `MT-ATP6` favor **DOWN**, sometimes extending to `MT-CO1`, `MT-CO2`, `MT-CO3` and `MT-CYB`.
- **K562:** Selective increases can extend to `MRPS9`, `MRPS10`, `MRPS18A`, `MRPS18B`, `MRPS18C`, `MRPS31`, `MRPL37`, `MRPL38`, `ATP5PO`, `COX5B`, `NDUFA13`, `COQ5` and `LYRM4`. `MT-ATP6`, `MT-ATP8`, `MT-ND2` and `MT-ND4L` can fall.

This split does not establish increased respiratory flux or a primary mitochondrial translation defect. Preserve individual exceptions, notably the `RPL26`-dependent `NDUFB2` reversal. As with cytosolic ribosome maintenance, selective RNA enrichment can coexist with severe loss of productive translation.
