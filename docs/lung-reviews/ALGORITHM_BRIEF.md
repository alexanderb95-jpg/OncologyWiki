# Lung treatment-algorithm brief (EP-016)

Alex asked for each handbook section to open with an updated treatment algorithm: a flowchart with decision points, regimens, and the supporting trial named under each regimen. His example is at `/private/tmp/claude-501/-Users-Alex-Projects-GU-clinic/4f5fffa1-b963-4677-99c4-c5a4f1c0645c/images/1.png`. Use it for shape and density, not as a source. Some of its content is dated or wrong: the "Agean" spelling, "?WBRT" in limited-stage SCLC, and missing IMpower010 and PEARLS.

Work only in `/Users/Alex/Projects/GU-clinic-wt-lung`.

## Where it goes

- Put it as the first thing under `## Treatment selection and sequencing` in each chapter's `evidence.md`, above the existing table. Keep the table.
- `lung/reference/diagnosis-staging-testing` additionally holds the master lung algorithm, with the same shape as Alex's figure: SCLC versus NSCLC, then stage, then drivers and PD-L1 for stage IV. The lung home page shows this one too. Each master node must still carry a trial label and citation that exist in that chapter. Where the chapter lacks a source, add it to its `## Sources`, using the same primary publication and location as the setting chapter, and copy the matching source-audit source entry. Do not invent new evidence.

## Syntax (the build fails closed on errors)

````
```algorithm
title: Unresectable stage III NSCLC (PS 0–1)
Concurrent platinum doublet + thoracic RT 60 Gy[^10]
  ? EGFR / ALK status after CRT
    - No EGFR ex19del/L858R, no progression
      Durvalumab up to 12 months {PACIFIC}[^1]
    - EGFR ex19del or L858R
      Osimertinib until progression {LAURA}[^2]
```
````

- One node per line. Indent children by exactly two spaces per level.
- `? text` is a decision. `- text` is a branch label (a short condition). A plain line is an action.
- `A -> B` chains actions in sequence, for example `4 cycles chemo-nivolumab -> Surgery -> Nivolumab 1 year`.
- `{TRIAL}` adds a red trial label. The name must appear verbatim (case, spaces and hyphens ignored) in that chapter's `## Landmark evidence` or `## Sources`. Use several `{A}{B}` for co-supporting trials.
- `[^n]` cites the chapter's existing numbered source. Every regimen node needs one.
- Keep labels short (at most about 8 words). Aim for 8–25 nodes. Biomarker chapters: the decision is usually line of therapy, then the preferred agents with their trials, then resistance or progression.

## Content rules (non-negotiable)

- Restate only what that chapter's sequencing table and text already say, with the same citations. Do not add a drug, indication, duration, threshold or trial that the chapter does not support. If the algorithm needs something the chapter lacks, do not add it: list it under "Gaps" in your report.
- Keep the chapter's label-status wording (on label or off label) where it decides the branch, for example "durvalumab off label after sequential CRT".
- Carry the chapter's qualifiers into the labels: populations, PS, exon or variant, PD-L1 cut-off and assay where the chapter gives one.
- Compare against Alex's figure. Report each difference: what the figure shows, what the chapter supports, and the citation.
- Do not use NCCN text. It is license-restricted for AI use.

## Records for each chapter

- In `evidence.md`, append one `## Changelog` line: `- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table; no clinical content changed. Independent review pending.` If you had to add sources for the master algorithm, say so.
- In `source-audit.json`, add one claim per algorithm with id `algo-1`, section "Treatment selection and sequencing", file "evidence.md", text = the title plus a summary of the nodes, source_ids = every source the algorithm cites, location = "Algorithm restates sequencing table rows; see cited source locations", and verification "author-source-checked-review-pending". Append to `review_scope` a sentence describing this pass. Keep the JSON valid.
- Do not edit `review.json`, the line-7 status line, `dotphrase.md`, or files outside your assigned chapters.

## Check before reporting

Run `python3 scripts/build_wiki.py` from the worktree. It must finish without an error, and it validates trial labels and citations. Also run `python3 scripts/check_chapter_draft.py <chapter dir>` if it applies.

Report, for each chapter: the algorithm text, the differences from Alex's figure, the gaps, and confirmation that the build passed. Treat your own reading of each source as the authority, not this brief.
