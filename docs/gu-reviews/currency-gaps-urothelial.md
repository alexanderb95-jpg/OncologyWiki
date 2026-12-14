# Currency gaps: urothelial and rare-GU chapters (EP-016 algorithm pass, 2026-12-14)

Evidence that may be newer than the chapter, or chapter content the algorithm could not carry. None of this was added to the chapters. Every item below is unverified unless a citation is given; each needs primary-source retrieval before any chapter edit. For Alex's research tasks.

## Possibly newer evidence or regulatory status (all unverified)

- bladder/nmibc: US regulatory status of cretostimogene (BOND-003 cohort C) after the 2026 Lancet Oncology publication (PMID 42508433, already cited as [^16]). The chapter states that no approval is established. Check for an FDA decision after 2026-10-27.
- bladder/nmibc: KEYNOTE-676 (pembrolizumab + BCG, NCT03711032) and the later sasanlimab (CREST) regulatory path. The chapter records no results or a withdrawn filing as of October 2026. Unverified.
- bladder/neoadjuvant-mibc: VOLGA (durvalumab + EV, cisplatin-ineligible) is described in Upcoming research as published phase 3 evidence, but is not in the sequencing table, so the algorithm leaves it out. Check for any FDA or EMA indication and decide whether it belongs in the table. Sources already in chapter: [^22][^23].
- bladder/bladder-preservation: S1806 (NCT03775265) and KEYNOTE-992 (NCT04241185) primary results. Registry showed no results at the 2026-10-19 check. Unverified.
- bladder/adjuvant-urothelial: AMBASSADOR overall survival. The chapter has DFS only. Unverified.
- bladder/mUC: longer EV-302 follow-up and any US regulatory decision on disitamab vedotin + toripalimab (RC48-C016) or disitamab vedotin + pembrolizumab (SGNDV-001). Unverified.
- bladder/post-ev-pembrolizumab: NCT07043972 (gemcitabine/carboplatin after EV/P) results. Recruiting at last check. Unverified.
- utuc/neoadjuvant-node-positive: EA8192 (NCT04628767) results and the full WUTSUP-02 publication. Unverified.
- penile/advanced: InPACT (NCT02305654) results, and primary reports of HERCULES and PERICLES. Unverified.
- urethra/advanced: no newer primary evidence identified.

## Content the algorithm needed but the chapter lacks (not added)

- bladder/neoadjuvant-mibc: the sequencing table has no row for cisplatin-based neoadjuvant chemotherapy alone (GC or ddMVAC without ICI), so the algorithm shows no such branch.
- bladder/mUC: the sequencing table has no first-line branch for platinum-ineligible patients who cannot receive EV + pembrolizumab. Pembrolizumab's platinum-ineligible label appears only in the regimen table.
- bladder/nmibc: cretostimogene is not in the sequencing table, so it is not in the algorithm.
- variant-bladder/perioperative: the table names no specific small-cell regimen beyond "neuroendocrine-directed platinum-based" therapy.
- urethra/advanced and penile/advanced: no named trials support most nodes. Only the Cohen series (urethra) and the Pagliaro TIP phase 2 (penile) are named.

## Citation and ledger problems found (pre-existing, not fixed in clinical text)

- bladder/post-ev-pembrolizumab: in the former Therapy sequencing table, [^9] backs a JAVELIN avelumab-maintenance claim, but source 9 is the EAU UTUC disease-management chapter. This looks like a citation error. The algorithm cites [^1] for that node instead.
- Several chapters cite the NCCN link alone for some rows (adjuvant-urothelial IMvigor011 row [^5]; mUC KEYNOTE-045 bullet [^10]). The algorithm cites the chapter's non-NCCN sources for the same claim where available. NCCN text was not read.
- neoadjuvant-mibc, adjuvant-urothelial, mUC, variant-bladder/perioperative and utuc/adjuvant-post-nephroureterectomy: several numbered sources had no source-audit.json entry. For the sources the algorithm cites, ledger stubs (`algo-src-<n>`) were added with supporting location "not recorded; needs reviewer verification".
- All 13 chapters failed `check_chapter_draft.py` before this pass. They lack the required `## Disease-state definition` (urethra and penile have it as `####`) and `## Epic phrase` sections, and some have uncited sources or sources missing from source-audit.json.

## Added after round-1 review (2026-12-14)

- bladder/post-ev-pembrolizumab: add JAVELIN Bladder 100 (Powles 2020, NEJM, PMID 32945632) as the primary source for the "avelumab maintenance is first-line platinum in ICI-naïve patients" statement, which now cites the EAU guideline chapters [^1][^9]. Research task; not added in this pass.
- variant-bladder/perioperative: the adjuvant-cisplatin statement rests on CheckMate 274 [^5], which does not address it, and NCCN [^6], which is license-restricted. It needs a readable primary or guideline source, for example after checking whether EAU 2026 MIBC [^14] covers adjuvant chemotherapy.
- utuc/adjuvant-post-nephroureterectomy: the sequencing content does not address nivolumab for residual ypT2+/ypN+ after neoadjuvant cisplatin (CheckMate 274 population).
- urethra/advanced: TMB-H threshold corrected to ≥13 mut/Mb against KEYTRUDA DailyMed Sections 1.8 and 1.18. Older source [^6] (Merck PDF read 2026-10-21) still lists Sections 1.8 and 1.18 and was not re-read.
- Ledger stubs that still have no recorded location: neoadjuvant-mibc algo-src-6 (EAU) and algo-src-7 (AUA/ASCO); variant algo-src-9 (EAU–ESMO consensus); utuc-adjuvant algo-src-3 (AUA/SUO).
- variant-bladder/perioperative: EAU 2026 MIBC §6.5.2.a (printed p28) reports that a large NCDB analysis found an adjuvant-chemotherapy OS benefit with UC histology but none with concomitant histological subtypes. This is a candidate clinical addition for the variant chapter, not added in this pass. The adjuvant-cisplatin gap noted above is resolved by the round-2 citation to [^14].
