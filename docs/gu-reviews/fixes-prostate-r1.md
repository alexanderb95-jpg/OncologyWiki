# Prostate round-1 fixes (2026-12-14)

The author's responses to `rounds/prostate-specialist-r1.json` and the prostate entries in `rounds/prostate-testis-editor-r1.json`. All algorithm changes restate content and citations already in each chapter. In every prostate chapter the 2026-12-14 changelog line was rewritten to describe all edits and moved to the top of the Changelog (newest first). `algo-1` text and source_ids were regenerated with a revision note, and `review_scope` was extended. `build_wiki.py` passes. `check_chapter_draft.py` shows only the failures that were already there before this pass.

## Major findings
- PR-SP-mcrpc-1: fixed. Enzalutamide + radium-223 {PEACE-3} moved to its own branch, "First-line mCRPC with bone metastases"; radium-223 alone stays under the symptomatic bone-predominant branch.
- PR-SP-oligo-1: fixed. Branch now reads "Asymptomatic, ≤3 lesions, prioritizing ADT deferral" (STOMP/ORIOLE limit from the staging text), with citations unchanged.
- ED-lhr-1: fixed. The negation is now a complete action under a separate "? Not supported in high-risk disease" decision: "Do not shorten ADT to 6 months {EORTC 22961}[^1][^18]".

## Minor findings
- PR-SP-art-1 / ED-art-1: fixed. Action now reads "Not established: routine adjuvant ADT, ARPI or PARP inhibitor[^14]". This uses the editor's wording, matching the decision label and chapter ("not recommended" for ADT, "no routine ... established" for ARPI/PARP).
- ED-art-2: fixed. "Go to persistent-PSA/pN1 or salvage RT chapter[^1][^4][^6]"; adjuvant-RT citations reordered to [^1][^2][^3][^5][^6].
- ED-art-3, ED-mcrpc-4, ED-mhspc-4: not changed. Combining the duplicate tables and bullets would change existing text, which this pass forbids; flagged for a later presentation pass.
- PR-SP-bcr-1: fixed. EMBARK action adds "restart ≥2 post-RP / ≥5 post-RT", cited [^4] among its existing citations.
- ED-bcr-1: fixed. "Early salvage RT; ADT/pelvic RT by adverse features; no PSA wait[^1][^4]".
- ED-bcr-2: fixed. ng/mL added once in the EMBARK branch and once in the action.
- ED-bcr-3: fixed. HIFU/cryotherapy is now a sibling branch: "After RT, considering HIFU or cryotherapy" -> "Trial or prospective cohort only[^1]".
- ED-bcr-4: fixed. "Expert-center"; progression now reads as the action "Progression or new metastases: restage; measure testosterone", then "? Testosterone status", with branches noncastrate metastatic -> mHSPC and castrate -> CRPC [^1][^7].
- Enzalutamide monotherapy OS wording (coordinator example "OS advantage not shown"): fixed in biochemical-recurrence and mCRPC (Khalaf).
- ED-ct-1: fixed. "Weigh biopsy assay with risk, competing morbidity, ADT burden ...".
- ED-ct-2: fixed. Each caveat folded into its parent action; no caveat child nodes remain.
- ED-ct-3: fixed. "Prolaris or GPS for counseling; GPS no gain over PSA density/grade {PASS}".
- PR-SP-lhr-1: fixed (with ED-lhr-1).
- PR-SP-lhr-2: fixed. "Not recommended: ADT monotherapy instead of local treatment[^12]".
- ED-lhr-2: fixed. The STAMPEDE branch is nested under "Radiation selected" as a branch of "? STAMPEDE eligibility and ADT course with RT", with all qualifiers kept. The long-course and 18-month branches are labelled "Not STAMPEDE-eligible", matching the chapter's EAU sentence.
- ED-lhr-3: not changed. The ENZARAD heading is under Upcoming research, where dated labels are allowed. The Conference Highlights digest links to its own anchor, so retitling gains little and risks churn.
- ED-lli-1: fixed. Second step now "Set ADT stop date; bone/metabolic baseline".
- PR-SP-mcrpc-2 / ED-mcrpc-2: fixed. Split into "MSI-H/dMMR (tumor-agnostic criteria)" -> "Pembrolizumab[^19]" and "After standard options" -> "Trial or supportive care[^19]".
- PR-SP-mcrpc-3: fixed. "Abiraterone then enzalutamide; OS advantage not shown {Khalaf}".
- PR-SP-mcrpc-4 / ED-mcrpc-1: not changed (optional). The off-label block was kept, with shorter labels, so SWITCH, Khalaf and CONTACT-02 stay visible in the figure; both reviewers accepted the length. The PEACE-3 and pembrolizumab splits bring the total to 42 nodes.
- PR-SP-mcrpc-5: fixed. The PSMAfore branch now reads "PSMA-positive on approved PSMA PET, taxane deferral appropriate", per the chapter's PLUVICTO row [^46].
- ED-mcrpc-3: fixed. Both 177Lu-PSMA-617 nodes state "up to 6 doses" [^46], matching the chapter's regimen row.
- PR-SP-mhspc-1 / ED-mhspc-1: fixed. Parent branch: "De novo high volume (CHAARTED)/high risk (LATITUDE), docetaxel-fit; triplets tested vs ADT + docetaxel". Decision: "? Which triplet partner with docetaxel ×6". Branches: "Darolutamide (on label)" and "Abiraterone (trial/guideline basis)", the latter per the chapter's docetaxel-intensification row (added [^52], already cited in that row).
- ED-mhspc-2: fixed. "Capivasertib + abiraterone/prednisone; OS not significant"; doublet branch is now "Fit, most patients; ARPI doublet trials not head-to-head", with per-drug actions.
- PR-SP-mhspc-2: no algorithm change, as the reviewer advised; added to currency-gaps-prostate.md.
- ED-mhspc-3: not changed. Kept under the Upcoming-research exemption on purpose. Moving them to Landmark evidence would restructure readout tables beyond this pass; recorded in currency-gaps-prostate.md for Alex.
- PR-SP-nepc-1: fixed. {Aparicio} removed from frontline platinum–etoposide; node now cites [^1] with "(off label; SCLC-extrapolated)".
- ED-nepc-1: fixed. Labels are now surname only: {Aparicio}, {Corn}.
- ED-nepc-2: fixed. "Taxane–platinum, taxane chosen by prior exposure (off label)"; the adenocarcinoma-plan clause moved into the branch label.
- ED-nepc-3: fixed. Root is now "Discordant progression on ADT/ARPI -> Biopsy; AR/NE phenotype -> Molecular testing". Post-platinum reassessment is now an action with a "? Next option" decision.
- PR-SP-nmcrpc-1: fixed. Parent branch is now "PSADT ≤10 months; pelvic N1 <2 cm allowed (SPARTAN, ARAMIS)". The three agents are sibling actions, and seizure history is kept as the distinguishing qualifier (PROSPER excluded it, ARAMIS permitted it). The ARAMIS PSA/ECOG detail was removed from the algorithm rather than adding an unrecorded PROSPER/SPARTAN PSA criterion.
- PR-SP-nmcrpc-2 / ED-nm-2: fixed. The PSMA qualifier moved to the root action ("PSMA-only lesions do not bar ARPI[^20]"); it is no longer a sibling branch.
- ED-nm-1: resolved by PR-SP-nmcrpc-1; the PSA threshold no longer appears in the algorithm.
- ED-oligo-1: fixed. "Recurrence after MDT: restage all disease -> Reassess systemic therapy; repeated MDT has no OS-equivalence rule" is now an action chain.
- ED-pp-1: fixed. "? Observe or treat (EAU weak)", with "by adverse features and priorities" in both branch labels.
- ED-srt-1: fixed. "Early salvage RT by PSA ≤0.5 ng/mL; consider <0.2 if high risk[^4]".
- ED-srt-2: fixed. "PSA ≥0.7 ng/mL, GG 4–5, PSADT ≤6 mo, persistent PSA or SV invasion"; decision now "? Which trial ADT course (not interchangeable)"; SPPORT branch PSA in ng/mL. Nesting depth left as is: the decision is needed to keep the two trial courses separate.
- ED-art-4, ED-bcr-5, ED-ct-4, ED-lhr-4, ED-lli-2, ED-mcrpc-5, ED-mhspc-5, ED-nepc-4, ED-nm-3, ED-oligo-2, ED-pp-2, ED-srt-3: fixed. The 2026-12-14 line is at the top of each Changelog and describes all edits.

## Coordinator clinical correction (mCRPC)
- Pembrolizumab TMB-high: fixed. In the Approved drugs and regimens row, "TMB-high ≥10 mut/Mb" became "TMB-high ≥13 mut/Mb solid tumors as determined by an FDA-authorized test, after prior treatment with no satisfactory alternatives", citing [^49][^59].
- New source 59: KEYTRUDA DailyMed setid 9333c79b-d487-4538-a9f0-71b91a02b287, §1.18. The author also read §1.18 on 2026-12-14 and confirmed the wording. The page showed "Revised: 10/2026" and "Updated October 16, 2026", not the 2026-11-02 date reported to the author; the source record states what was seen.
- source-audit.json: new source `keytruda-dailymed-2026-tmb`; claim `handbook-final-22` (text, source_ids, location) and regimen `handbook-regimen-17` (population, source_ids) updated; review_scope sentence added; changelog line says so. dotphrase.md contains no TMB threshold and was not edited.
