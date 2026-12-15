# Kidney and supportive round-1 fixes (author, 2026-12-14)

Scope: the algorithms, 2026-12-14 changelog lines and `algo-1` claims in the five kidney and three supportive chapters. In mRCC I also moved one paragraph and added ledger entries. No other clinical text changed. `source-audit.json` files are rebuilt from HEAD by text insertion, so each diff shows only the new material. `build_wiki.py` passes. `check_chapter_draft.py` shows only the failures that were there before this pass (Disease-state definition heading level, no Epic phrase section, uncited sources, missing standard sections in the supportive modules, and eight older mRCC claims with empty source_ids).

## kidney/post-adjuvant-io-relapse
- KID-SP-pair-1 (major): fixed. "After adjuvant pembrolizumab + belzutifan" is now the first branch. The early branch reads "Adjuvant pembrolizumab alone: on it or ≤6 months after", and the late branch reads ">6 months after completing pembrolizumab alone". The branches no longer overlap.
- KID-SP-pair-2: fixed. The node now reads "Clear-cell: belzutifan + lenvatinib; adjuvant-relapse subgroup not separately proven {LITESPARK-011}[^1][^4][^6]", with EAU [^1] added.
- ALG-ED-kidney-post-adjuvant-io-relapse-1: fixed, with one wording change. The node now reads "No PFS benefit: atezolizumab + cabozantinib; nivolumab + tivozanib". I wrote "No PFS benefit" rather than the suggested "no benefit", because TiNivo-2 reported PFS only and CONTACT-03's negative primary endpoints include PFS. "No PFS benefit" is true of both trials.

## kidney/mRCC
- KID-SP-mrcc-1: fixed.
  - Citations: CheckMate 025 now cites [^18] instead of the NCCN link [^6]. COSMIC-313 cites [^7][^16]. TiNivo-2 cites [^7][^19]. LITESPARK-005 cites [^5][^17][^34].
  - Non-clear-cell node: keeps [^6][^7], because the chapter has no audited primary source for it.
  - Ledger: added entries for Sources 1–9 (citation numbers, titles and URLs taken from the chapter's Sources list). Each entry is marked "not retrieved in the 2026-12-14 algorithm pass" with location "Not verified ... source-location audit pending". `algo-1` source_ids now cover every cited source.
  - Remaining gap: eight older claims (handbook-20261021-59 to -62, -68 to -71) still have empty source_ids. I did not touch them; they are outside this pass.
- KID-SP-mrcc-2: fixed. The node now reads "Belzutifan (PFS/ORR gain, OS not significant), or other agent matched to prior exposure".
- KID-SP-mrcc-3: fixed. The branch now reads "First line, any IMDC risk, response needed, TKI-suitable".
- KID-SP-mrcc-4: fixed. The branch now reads "After PD-(L)1 (prior VEGFR not required), incl. early post-adjuvant PD-1". The action reads "Belzutifan + lenvatinib; PFS gain, OS not significant; after adjuvant belzutifan unproven".
- ALG-ED-kidney-mRCC-1: fixed. "After PD-1 therapy" now sits at the end of the section, after the Sequencing across lines table.
- ALG-ED-kidney-mRCC-2: fixed. The changelog now names the inline "As of September 2026" and "ESMO 2026" labels, the paragraph move and the ledger entries.

## kidney/adjuvant-ccrcc
- KID-SP-adj-1: fixed. The branch now reads "US adult, LITESPARK-022 label risk, accepts more toxicity".
- ALG-ED-kidney-adjuvant-ccrcc-1: fixed. The changelog mentions the inline ESMO 2026 label.

## kidney/non-clear-cell
- ALG-ED-kidney-non-clear-cell-1: fixed. The first branch is now "Broad nccRCC (KEYNOTE-B61 population)", and its action adds "response varies by subtype". Chromophobe options appear only in the Chromophobe branch.
- ALG-ED-kidney-non-clear-cell-2: fixed. The branches now read "After cabozantinib alone, ICI candidate" and "After ICI + TKI or dual ICI".
- ALG-ED-kidney-non-clear-cell-3: fixed. The changelog mentions the inline ESMO 2026 labels (PAPMET2, REPRINT) and the "2026" added to the SUNNIFORECAST bullet.
- KID-SP-ncc-1: not changed. These are missing spaces in pre-existing bullet text, outside this pass. The reviewer asked for a later presentation-only pass.

## kidney/oligometastatic-locally-advanced
- KID-SP-oligo-1: fixed. The node now ends "add systemic therapy if distant disease".
- KID-SP-oligo-2: not changed. As the reviewer says, adding an active-surveillance branch would add content that is not in the sequencing table. Noted for research tasks.
- ALG-ED-kidney-oligometastatic-locally-advanced-1: fixed. The node now reads "Adjuvant eligibility: surgical M1 NED only, not SBRT NED".

## supportive/biomarker-testing
- ALG-SP-biomarker-1: fixed. UTUC now has two branches: "Suspected Lynch (personal or family history) -> Germline testing" and "No clinical suspicion -> MMR/MSI tumor screen (EAU weak) -> dMMR/MSI-H: germline pathway". (The tree is now 26 nodes.)

## supportive/bone-cardiometabolic-health
- ALG-SP-bone-1: fixed. The pre-dose action is followed by "? Renal function before first dose". eGFR <30 or dialysis leads to "CKD-MBD assessment, specialist supervision -> Denosumab -> Calcium weekly for 1 month, then monthly".
- ALG-SP-bone-2: fixed. The branch now reads "High fracture risk, ADT for nonmetastatic disease", and the action reads "Denosumab 60 mg SC q6 months (labeled)".
- ALG-SP-bone-3: fixed. Added the branch "No advanced CKD -> Denosumab -> If hypocalcemia-prone: Ca, P, Mg 10–14 days post-dose". The pre-dose action adds "calcium 1,000 mg + vitamin D ≥400 IU daily".
- Also changed: "Stopping denosumab" is now a top-level line, and the cardiology input is folded into the root line. Both had rendered as parallel next steps.

## supportive/treatment-toxicity
- ALG-SP-tox-1: fixed. The node now reads "stop if confirmed SJS/TEN, grade 4 or recurrent grade 3".
- ALG-SP-tox-2: fixed. Added "Phosphate days 14–21, then monthly; dose reassessment per label", with no numeric threshold.
- ALG-ED-supportive-treatment-toxicity-1: fixed. The node now reads "withhold for central serous retinopathy or retinal pigment epithelial detachment".
- Also changed: "Restart only per organ/agent algorithm" is now a top-level line instead of a parallel next step.
