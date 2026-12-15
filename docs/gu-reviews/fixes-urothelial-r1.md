# Round-1 fixes: urothelial and rare-GU chapters (author, 2026-12-14)

Sources: `rounds/urothelial-specialist-r1.json`, `rounds/rare-supportive-specialist-r1.json` (penile entry) and `rounds/uro-kidney-supportive-editor-r1.json` (my chapters). Every algorithm change restates content the chapter already has, with the chapter's own citations, except the urethra TMB correction, which is a source-verified clinical correction. The 2026-12-14 changelog line in each chapter now reads "Added the treatment-algorithm figure (EP-016), restating the sequencing table, and revised it after round-1 independent review; merged the duplicate sequencing section without changing clinical text." The urethra line adds a sentence on the TMB correction. Each source-audit `review_scope` has one extra sentence for this round. `build_wiki.py` passes. `check_chapter_draft.py` shows only the errors that were there before this pass (see the end of this file).

## Major findings

- URO-SP-adj-1: fixed. Under "No perioperative ICI, high-risk disease" a new branch "No neoadjuvant platinum, cisplatin-eligible" leads to "Gemcitabine–cisplatin ×4, guideline-supported[^20][^22]".
- URO-SP-tmt-1: fixed. The suitable branch now reads "Favorable: solitary cT2–T3a, no extensive CIS, no/unilateral hydronephrosis, good bladder function", from Clinical boundaries [^1]. A new branch "Unfavorable features, or not suitable" leads to "Reconsider TMT; discuss the cystectomy pathway[^1]". The label runs past 8 words because it keeps every selection criterion.
- URO-SP-muc-1: fixed. A new first-line branch "EV + pembrolizumab not used, platinum-eligible" leads to "Gemcitabine + cisplatin or carboplatin, 4–6 cycles → No progression: avelumab maintenance {JAVELIN Bladder 100}[^3][^46][^47][^48]". This replaces the old stand-alone avelumab branch.
- URO-SP-var-1: fixed. The decision is now "? High risk after cystectomy", with three branches:
  - No neoadjuvant therapy, cisplatin-eligible: adjuvant cisplatin combination.
  - No neoadjuvant therapy, platinum declined or unsuitable: adjuvant nivolumab if predominant UC histology.
  - ypT2–T4a or ypN+ after neoadjuvant cisplatin: adjuvant nivolumab if predominant UC histology.
  - Both nivolumab nodes are labelled {CheckMate 274}[^5][^19].
- URO-SP-ure-1: fixed.
  - (1) Algorithm: the branch is now "MSI-H/dMMR or TMB ≥13 mut/Mb, FDA-authorized test", leading to "Pembrolizumab ≤24 months after prior treatment, no satisfactory alternative (tissue-agnostic label)[^6][^10]".
  - (2) Commercial tests row: TMB "≥10" became "≥13 mutations/Mb", citing [^6][^10]. The matching source-audit claim `handbook-20261021-24` has the same corrected text, now cites `keytruda-dailymed-20261214`, and is marked author-source-checked-review-pending.
  - New source 10: KEYTRUDA, DailyMed setid 9333c79b-d487-4538-a9f0-71b91a02b287, Sections 1.8 and 1.18. I read it myself on 2026-12-14. It gives TMB-H ≥13 mut/Mb and MSI-H/dMMR, each by an FDA-authorized test, after prior treatment with no satisfactory alternative.
  - The DailyMed page I saw shows "Revised 10/2026, updated October 16, 2026", not the 2026-11-02 date you gave. Both dates are recorded in the ledger location.
  - The correction is in the changelog and `review_scope`. I did not touch the header "Last reviewed/Review scope" lines, because the brief protects the status block. Alex or the reviewer should decide whether the header scope line needs updating.
  - I left [^6] (the Merck PDF read 2026-10-21) and its retrieval date unchanged, because I did not re-read that PDF. The new label is a separate source.
- ALG-SP-penile-1: fixed. The branch is now "MSI-H/dMMR or TMB ≥13 mut/Mb, FDA-authorized test", leading to "Pembrolizumab ≤24 months if no satisfactory alternative (tissue-agnostic label)[^6][^9]". The penile chapter text already said ≥13, so no clinical-text correction was needed there.

## Minor findings

- URO-SP-adj-2: fixed. The branch is now "High risk: ypT2+/ypN+ after NAC, or pT3+/pN+ (CheckMate 274)".
- URO-SP-adj-3 / ALG-ED-bladder-adjuvant-urothelial-1: fixed. The decision is now "? Perioperative therapy received". "High-risk residual at surgery: surveillance or trial[^3][^4]" now sits under both the EV + pembrolizumab branch and the durvalumab + GC branch.
- URO-SP-adj-4: fixed. Stubs algo-src-1 to 4 now reuse the location and access of the matching full ledger entries: CheckMate 274 → duration-20261021-13; AMBASSADOR → duration-20261021-14; NIAGARA → duration-20261021-12; PADCEV → handbook-20261021-ev, matched by URL.
- URO-SP-tmt-2: not changed. The chapter table puts fluorouracil–mitomycin under "Non-cisplatin candidate". Adding "cisplatin fitness not required" to that node would move a row-level statement onto a different node. ALG-ED-bladder-bladder-preservation-1 is addressed by the URO-SP-tmt-1 fix.
- URO-SP-muc-2 / ALG-ED-bladder-mUC-2: fixed. The branch is now "HER2 IHC 3+, prior therapy, no satisfactory alternative", leading to "T-DXd (accelerated tumor-agnostic label) or HER2 ADC trial".
- URO-SP-muc-3: fixed. A new first-line branch "Not eligible for any platinum, EV + pembrolizumab unsuitable" leads to "Pembrolizumab up to 24 months (on label)[^41]". The source is the chapter's regimen table.
- URO-SP-muc-4: partly fixed.
  - algo-src-2 (CheckMate 901) reuses duration-20261021-31.
  - algo-src-5 (THOR) reuses the post-ev-pembrolizumab entry local-3.
  - algo-src-1, 4 and 11 carry the reviewer's suggested locations, marked "not re-read by author". No matching full entry exists for those PMIDs.
- ALG-ED-bladder-mUC-1: fixed. The branch is now "EV + pembrolizumab eligible", and "check neuropathy, glucose" has moved into the action.
- ALG-ED-bladder-mUC-3: fixed. The node now reads "Erdafitinib; after PD-(L)1 when eligible". Its branch is now "Susceptible FGFR3 alteration, after ≥1 systemic line", matching the label.
- URO-SP-neo-1: not changed. GC or ddMVAC alone is not in the chapter's sequencing table, and the brief limits the algorithm to sequencing content. It stays logged as a gap in currency-gaps-urothelial.md.
- URO-SP-neo-2: fixed. NCCN stub algo-src-5 is recorded as "license-restricted, not read". Stubs algo-src-1 to 3 reuse duration-20261021-10/11/12. algo-src-6 (EAU) and 7 (AUA) still need locations, because the chapter has no full entries for them.
- ALG-ED-bladder-neoadjuvant-mibc-1: fixed. The node now reads "Alternatives, not sequential strategies".
- URO-SP-nmibc-1 / ALG-ED-bladder-nmibc-1: fixed. The node now reads "Or durvalumab 1,500 mg q4wk ×13 + full BCG (on label)", with "≥30 kg" removed.
- URO-SP-nmibc-2: fixed. The node now reads "Nogapendekin + BCG (on label since October 2026; extrapolated from CIS data)[^7]".
- ALG-ED-bladder-nmibc-2: fixed. The node now reads "Mitomycin solution (Zusduri) 75 mg weekly ×6 (on label)".
- ALG-ED-bladder-nmibc-3: not changed. This is a pre-existing structure issue outside the algorithm, and the reviewer marked it for a later presentation pass.
- URO-SP-pev-1: fixed. The node now cites [^1][^9], matching the chapter. The research task to add JAVELIN Bladder 100 (PMID 32945632) as the primary source is logged in currency-gaps-urothelial.md.
- URO-SP-pev-2: not changed. The reviewer asked for no change.
- ALG-ED-bladder-post-ev-pembrolizumab-1: fixed. The one-branch "? Avoid" decision is replaced by a root-level action, "No default rechallenge: EV-301, KEYNOTE-045 not rechallenge trials[^1]".
- URO-SP-rel-1: fixed. The second decision is now "? Any branch: label-defined options when eligible".
- URO-SP-var-2: partly fixed. "If predominant UC histology" is added to both nivolumab nodes [^19].
  - The citation part is not changed. The adjuvant-cisplatin node keeps the chapter's own [^5][^6].
  - I could not confirm from the ledger that EAU 2026 [^14] covers adjuvant chemotherapy. Its recorded locations (§§4.2, 4.9, 5.1–5.6, 6.2, 6.5, 6.8, 9) do not clearly include an adjuvant section, and adding [^14] without reading it would be unverified.
  - This leaves the node resting on CheckMate 274 (which does not support it) and NCCN (not read). It is logged as a gap for a clinical update.
- URO-SP-var-3: fixed.
  - Stubs algo-src-1 to 3 reuse duration-20261021-11/12/13.
  - algo-src-5 (CheckMate 274) reuses the adjuvant-urothelial entry duration-20261021-13.
  - algo-src-6 (NCCN) is recorded as "license-restricted, not read".
  - algo-src-9 (EAU–ESMO consensus) still needs a location.
- URO-SP-utad-1: fixed. The node now reads "Nivolumab up to 1 year (all-MIUC; CheckMate 274 risk), trial or surveillance {CheckMate 274}[^4][^10][^13]".
- URO-SP-utad-2: not changed. This is a gap note, logged in currency-gaps-urothelial.md.
- URO-SP-utad-3: fixed. algo-src-1 (POUT) reuses duration-20261021-9. algo-src-4 carries the reviewer's location, EAU section 7.2, marked "not re-read by author". algo-src-3 (AUA/SUO) has no duplicate entry and still needs a location.
- URO-SP-utloc-1: fixed. The branch is now "Biopsy-proven low-grade pyelocalyceal (OLYMPUS: 5–15 mm)". The action is now "Mitomycin gel weekly ×6 → CR at 3 months: optional monthly ×≤11 {OLYMPUS}[^1][^4][^11]".
- ALG-ED-utuc-localized-risk-adapted-1: fixed. The instillation safety check is now a root-level caution: "Before any upper-tract instillation: exclude infection, leakage, obstruction[^1]".
- URO-SP-utneo-1: fixed. The branch is now "Cisplatin-fit, high-risk localized, cN0". The GC node adds "(trial eGFR ≥55)" with [^11], and the aMVAC node adds "(trial CrCl >50)".
- ALG-ED-utuc-neoadjuvant-node-positive-1: fixed. The labels now read "Confirm pathology, stage, renal and organ fitness; book RNU" and "Consider induction platinum chemo or EV + pembrolizumab".
- ALG-ED-utuc-neoadjuvant-node-positive-2: fixed. The node now reads "RNU after EV + pembrolizumab unproven".
- URO-SP-ure-2: fixed. The second decision is now "? Relapse after prior multimodality therapy", which separates it from the first-presentation "Distant metastatic urothelial" branch.
- ALG-ED-urethra-advanced-1: fixed. The prostatic urethra branch is now its own decision, "? Invasion and BCG response", with two branches: "Ta/Tis, no stromal invasion" leads to "TURP + BCG", and "Stromal/ductal involvement, or BCG failure" leads to "Surgery discussion" [^1].
- ALG-SP-penile-2: fixed. The node now reads "Cisplatin/taxane induction, e.g. TIP ×4 q3–4 wk (phase 2) → Restage {Pagliaro TIP}".
- ALG-SP-penile-3: fixed. The node now reads "Preoperative chemoradiation/radiation or palliation; no debulking-first surgery[^1]".
- ALG-ED-penile-advanced-1: fixed. "(phase 2)" is added to the TIP node.
- ALG-ED-penile-advanced-2: fixed. The node now reads "...; no bleomycin (pulmonary toxicity)".

## Checks after the fixes

- `python3 scripts/build_wiki.py` finished without error: 60 chapters built, and all trial labels and citations validated.
- `check_chapter_draft.py` still fails on all 13 chapters, for reasons that predate this pass. These are the missing `## Disease-state definition` and `## Epic phrase` sections, uncited sources, and sources with no ledger entry. In every chapter the error list is the same as at HEAD or shorter, so these fixes added no new errors.

## Round 2

Source: `rounds/urothelial-specialist-r2.json`. Citation-only corrections. No clinical statements were added.

- URO-SP-var-2 (major): fixed. I re-read [^14], EAU 2026 MIBC full guideline (March 2026 update; PDF at the Sources URL, extracted with pdftotext), on 2026-12-14.
  - §6.5.2.a, printed p28: the adjuvant chemotherapy evidence for pT3/4 and/or pN+ disease. It notes that the NCDB analysis found an OS benefit with UC histology and none with concomitant histological subtypes.
  - §6.5.2.c, p29: the summary of evidence, LE 2a.
  - The Strong recommendation "Offer adjuvant cisplatin-based combination chemotherapy to patients with pT3/4 and/or pN+ disease if no neoadjuvant systemic therapy has been given" is printed at the top of p30, the continuation of §6.5.2.c, not on p29.
  - Algorithm: the branch is now "No neoadjuvant therapy, pT3/4 and/or pN+, cisplatin-eligible", and the node cites [^14] instead of [^5][^6].
  - Both sequencing-table rows (Treatment selection, and Sequencing across lines) now cite [^14] on the adjuvant-cisplatin clause and [^5] (CheckMate 274) on the nivolumab clause. Before, the whole cell cited [^5][^6]. The boundary column is unchanged.
  - Ledger:
    - The [^14] entry `handbook-20261021-mibc` now records the §6.5.2.a/c location.
    - The algo-1 claim text and source_ids are updated. The NCCN stub is removed from the claim's source_ids, because the algorithm no longer cites [^6].
    - The table rows have no separate ledger claims.
    - One `review_scope` sentence added.
  - The changelog line now records the citation-only correction.
  - Not added: the EAU statement that the NCDB analysis found no benefit with concomitant histological subtypes. It is a candidate clinical addition for research tasks and is listed in currency-gaps-urothelial.md.
- URO-SP-ure-3: fixed.
  - The ≥13 mutations/Mb statement in the Commercial tests row now cites [^10] alone. I did not re-read [^6].
  - Claim `handbook-20261021-24` now has citation_numbers [6, 10]: [^6] is still cited in the row's limitations cell. Its source_ids include source 10 (`keytruda-dailymed-20261214`), and its text matches the chapter.
  - The changelog line and `review_scope` record the change.
  - The header "Review scope" line is unchanged and is left to Alex.

Checks: `build_wiki.py` passes. `check_chapter_draft.py` shows only the existing errors: variant "Sources missing from source-audit.json: [4, 7, 8]" (shorter than at HEAD), plus the missing Disease-state definition and Epic phrase sections in both chapters.
