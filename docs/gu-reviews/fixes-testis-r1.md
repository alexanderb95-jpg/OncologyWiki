# Testis round-1 fixes (author, 2026-12-14)

Scope: the six testis algorithms, their 2026-12-14 changelog lines and `algo-1` claims. No other clinical text changed. `source-audit.json` files are now rebuilt from HEAD with text-level insertion, so each diff shows only the `algo-1` claim and the review_scope sentence. This reverts the whitespace reflow in survivorship. `build_wiki.py` passes. `check_chapter_draft.py` shows only the failures that were there before this pass (Disease-state definition heading level, no Epic phrase section, uncited sources).

## stage-I-gct
- ALG-SP-s1-1 (major): fixed. Removed {AH 01/94} from the RPLND node. The branch now reads "NSGCT, chemotherapy contraindicated or teratoma with somatic-type malignancy" leading to "Specialist-center nerve-sparing RPLND -> Surveillance or pathology-directed care", cited [^4][^5].
- ALG-SP-s1-2 / ED-s1-1: fixed. The root is now "Orchiectomy; conventional staging negative", followed by a "? Markers after orchiectomy" gate. Rising or persistent markers lead to "Not stage I; reassess as stage IS". Normalized markers lead to the histology decision.
- ALG-SP-s1-3: fixed. The carboplatin node now says "(vs RT; no OS gain vs surveillance)".

## stage-is-ii
- ED-s2-1: fixed. The algorithm is now one tree. The three chemotherapy entry points (stage IS with the contralateral tumor excluded, marker-positive NSGCT that is not for primary RPLND, and seminoma IIA/B) share one branch that leads into the IGCCCG decision. Each regimen chains to "Restage -> Histology-specific residual-mass pathway". The leading "Or" is gone, because RT and RPLND are now labelled branches under "alternative to chemotherapy".
- ALG-SP-s2-1: fixed. The SEMS node adds "higher salvage need".
- ALG-SP-s2-2: fixed. It now reads "Expert nerve-sparing RPLND".
- ALG-SP-s2-3: fixed. The duplicated seminoma chemotherapy node was removed; seminoma IIA/B now enters the shared IGCCCG branch.
- ED-s2-2: not changed. These are missing spaces in pre-existing table text, outside this pass; the editor said to fix them in a separate presentation-only pass.

## metastatic-gct
- ALG-SP-mgct-1: fixed. The marker-decline decision now sits under "BEP × 4" and is labelled "Poor-risk NSGCT: marker decline after BEP cycle 1". Branches: "Favorable decline -> Complete BEP × 4" and "Unfavorable decline -> Germ-cell center; consider marker-directed intensification (OS not significant) {GETUG-13}". The bleomycin alternatives are now labelled branches instead of stacked actions.
- ALG-SP-mgct-2: not changed. The algorithm already matches the chapter. EP × 4 as an equal good-risk alternative would need a sourced chapter update, so it is logged as a currency gap.
- ED-mgct-1: fixed. "After chemotherapy: response assessment -> Residual-mass management" is now a top-level line.
- ED-mgct-2: fixed. It now reads "BEP × 3, fixed course".

## residual-mass
- ALG-SP-rm-1 / ED-rm-1: fixed. The first branch is "Rising markers after first line -> Salvage systemic pathway; resectable exceptions by expert team". The seminoma branch is now "progression without hCG rise -> Biopsy if feasible -> Salvage assessment".
- ALG-SP-rm-2: fixed. PET is no longer drawn as a chain step. It now has "PET negative -> Reassuring; surveillance" and "PET positive, no mass growth -> Repeat PET in about 6 weeks" branches. (The chain had shown a caveat as if it were a next step.)
- ED-rm-2: not changed. Pre-existing table spacing, for a presentation-only pass.
- Note: the tree now has 27 nodes, above the 25-node aim, because of the added PET branches.

## relapsed-refractory
- ALG-SP-rr-1 (major): fixed. The late-relapse branch now splits into "Rapidly rising hCG -> Induction salvage chemotherapy -> Surgery", "Resectable -> Complete surgery" and "Unresectable -> Biopsy; treat by current histology", all cited [^1].
- ALG-SP-rr-2 / ED-rr-1: fixed. The label is now {TIP long-term cohort}, the Landmark row name, and it sits on a TIP-only node ([^3][^6]). VIP or selected GIP is a separate node cited [^1].
- ALG-SP-rr-3: fixed. It now reads "Trial; gemcitabine/oxaliplatin-based; resect if completely feasible".
- ED-rr-2: fixed. Residual resection is now chained after each salvage regimen instead of drawn as a parallel sibling.
- ED-rr-3: not changed. Pre-existing table spacing, for a presentation-only pass.

## survivorship
- ALG-SP-surv-1: fixed. Stage I seminoma is split. "On surveillance -> Markers + MRI (experienced center) or CT, EAU schedule {TRISST}". "After carboplatin or RT -> Markers + MRI or CT, EAU schedule", with no trial label.
- ALG-SP-surv-2 / ED-surv-1: fixed. The changelog now says the figure restates "the care-component table and the EAU follow-up schedules". The whitespace reflow of `source-audit.json` is reverted.
- ED-surv-2: fixed. It now reads "Handoff to primary care; end of scans is not discharge". Prevention, fertility and handoff are now top-level lines instead of children of the treatment summary, so they no longer render as next steps.
