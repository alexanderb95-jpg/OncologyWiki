# GU treatment-algorithm brief (EP-016, GU pass)

Alex asked for every handbook section to open with an updated treatment algorithm: a decision tree with regimens, and the supporting trial named under each regimen. The lung chapters already have them (see any `pathways/lung/nsclc/*/evidence.md`, e.g. `unresectable-stage-iii`), and this pass gives the GU chapters the same thing. The goal is a reference manual an oncology fellow can learn the disease from.

Work only in `/Users/Alex/Projects/GU-clinic-wt-gu-algo`, and only in your assigned chapters. Read `docs/EDITORIAL_PREFERENCES.md` (especially EP-001, EP-005, EP-006, EP-016) and `.cursor/skills/handbook-feedback/SKILL.md` first.

## Where it goes

- Put the algorithm first under `## Treatment selection and sequencing`, above the existing table. Keep the table.
- **Merge the duplicate section.** Where a chapter also has `## Therapy sequencing`, move that section's text, unchanged, to the end of `## Treatment selection and sequencing`, under a `### Sequencing across lines` subheading. Demote its own `###` subheadings to `####`. Do not reword it.
- **Chapters without `## Treatment selection and sequencing`** (prostate/commercial-tests and the three supportive chapters): rename `## Therapy sequencing` to `## Treatment selection and sequencing` and put the algorithm at its top. For these chapters the tree is a testing or management decision tree: who to test, which test, and what result changes management. Use trial labels only where the chapter cites a trial.
- **Dated update headings.** Rename headings such as "September 2026 post-PD1 update", "ESMO 2026 systemic therapy updates" or "PEACE-1 long-term survival (ESMO 2026)" to a topical name ("After PD-1 therapy", "Systemic therapy readouts"). Put the meeting/year label in the first sentence if it is not already there, e.g. "At ESMO 2026, …". Move the subsection to the section where it belongs topically if it is plainly misplaced (for example, monitoring text under Landmark evidence), otherwise leave it in place. Body text stays unchanged except for that label. `## Upcoming research` may keep meeting/year labels in its headings, because there the label is the point.
- Do not change any other clinical text. Do not add evidence.

## Syntax (the build fails closed on errors)

````
```algorithm
title: Metastatic hormone-sensitive prostate cancer
ADT for all, continued throughout[^4]
  ? Add-on therapy
    - Fit, high volume, docetaxel planned
      Docetaxel + darolutamide {ARASENS}[^7]
    - Any volume
      Abiraterone {LATITUDE}{STAMPEDE}[^8]
```
````

- One node per line. Indent children by exactly two spaces per level.
- `? text` is a decision. `- text` is a branch label, a short condition. A plain line is an action.
- `A -> B` chains actions in sequence.
- `{TRIAL}` adds a red trial label. The name must appear (case, spaces and hyphens ignored, whole name) in that chapter's `## Landmark evidence` or `## Sources`. Use `{A}{B}` for co-supporting trials.
- `[^n]` cites the chapter's existing numbered source. Every regimen node needs one.
- Keep labels short, at most about 8 words. Aim for 8–25 nodes. Prefer one algorithm per chapter. A second is allowed only when the chapter has two separate decision problems (e.g. NMIBC BCG-naive vs BCG-unresponsive).

## Content rules (non-negotiable)

- Restate only what that chapter's sequencing table and text already say, with the same citations. Do not add a drug, indication, duration, threshold or trial the chapter does not support. If the algorithm needs something the chapter lacks, list it under "Gaps" in your report; do not add it.
- Carry the chapter's qualifiers into labels: population, PS/fitness, cisplatin eligibility, risk group, histology, biomarker and assay, volume definition, line of therapy, planned duration or cap. Qualifier loss is the commonest error in this handbook, and in the lung pass the reviewer rejected a node that dropped a biomarker cut-off.
- Keep the chapter's label-status wording (on label, off label, accelerated approval) where it decides the branch.
- Do not use NCCN text. It is license-restricted for AI use.

## Records for each chapter

- In `evidence.md`, append one `## Changelog` line: `- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table; merged the duplicate sequencing section and retitled dated update headings without changing clinical text. Independent review pending.` Mention only the edits you actually made.
- In `source-audit.json`, add one claim per algorithm (ids `algo-1`, `algo-2`), section "Treatment selection and sequencing", file "evidence.md", text = the title plus a summary of the nodes, source_ids = every source the algorithm cites, location = "Algorithm restates sequencing table rows; see cited source locations", and verification "author-source-checked-review-pending". Append one sentence to `review_scope` describing this pass. Keep the JSON valid.
- Do not edit `review.json`, `review-history.json`, the status line near the top of the chapter, `dotphrase.md`, or files outside your chapters. Do not commit.
- In `docs/gu-reviews/currency-gaps-<your group>.md`, list evidence you believe is newer than the chapter (e.g. a later readout or approval not reflected). Give the citation, or say it is unverified. These go to Alex's research tasks; do not put them in the chapter.

## Check before reporting

Run `python3 scripts/build_wiki.py` from the worktree. It must finish without an error, and it validates trial labels and citations. Then run `python3 scripts/check_chapter_draft.py pathways/gu/<disease>/<setting>` for each chapter.

Report, for each chapter: the algorithm text, the sections you merged or retitled, any gaps, and confirmation that both checks passed. Treat your own reading of each chapter and source as the authority, not this brief.
