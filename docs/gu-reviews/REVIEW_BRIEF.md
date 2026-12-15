# GU algorithm review brief (EP-016 GU pass)

You are an independent reviewer. You did not write these changes, and you must not edit any chapter file. Work read-only in `/Users/Alex/Projects/GU-clinic-wt-gu-algo`, except for your one round file.

## What changed (and what to review)
`git diff origin/main -- pathways/gu/<disease>/<setting>/` shows the pass for each chapter:
1. A fenced `algorithm` block at the top of `## Treatment selection and sequencing`. Syntax: `? ` is a decision, `- ` is a branch, a plain line is an action, `->` chains steps, `{TRIAL}` is a trial label, `[^n]` is a chapter source. The author brief is `docs/gu-reviews/ALGORITHM_BRIEF.md`.
2. The old `## Therapy sequencing` moved, with its text unchanged, under `### Sequencing across lines`. In the reference chapters the section was renamed instead.
3. Dated update headings were retitled. Kidney only: meeting labels were added inline, and one mRCC paragraph moved from Surveillance into Treatment selection.
4. One changelog line, plus a `source-audit.json` claim `algo-1` (or `algo-2`).

The rest of each chapter was approved earlier at the prior hash. Read it as context, but do not re-review it, except where it decides whether an algorithm node is correct.

## Disease specialist: check every node
- **Fidelity:** each node restates what the chapter's sequencing table or text says, with the same citations. Nothing is added that the chapter does not source.
- **Qualifiers kept:** population, fitness/PS, cisplatin eligibility, risk group, histology, biomarker and assay, line of therapy, dose, cap or duration where it decides the branch. A dropped qualifier that changes who gets a drug is **major**.
- **Clinical correctness:** check against your knowledge of the pivotal trials and current US labels. Where you verify a label, read DailyMed Section 1 and give the setid. Do not use NCCN text, which is license-restricted for AI use.
- **Trial labels:** each `{TRIAL}` is the right trial for that node. Each `[^n]` supports the node.
- **Omissions:** no decision-changing branch is missing from the chapter's own content. Missing evidence the chapter lacks is a gap note, not a finding against the algorithm.
- **Moves:** the moved and retitled text is unchanged apart from the label.
- **Author flags to resolve:**
  - mCRPC has 39 nodes. Is that acceptable?
  - mHSPC triplet branch wording.
  - mRCC sources 1–9 have no audit entries.
  - Five urothelial chapters have stub audit entries `algo-src-<n>`.
  - post-ev-pembrolizumab: [^9] cites the EAU UTUC chapter for a JAVELIN claim.
  - Single-study labels such as "Sternschuss 2026" and "Pagliaro TIP".

## Journal editor
Check each algorithm for: concision (labels of about 8 words or fewer); readability for a fellow; consistent terminology with the chapter; restrained emphasis (EP-002); trial labels and citations placed next to their claims; and whether the merged "Sequencing across lines" reads coherently after the table. Also confirm the changelog line truthfully describes the edits. Do not delete decision-changing qualifiers.

## Output
Write one JSON array to `docs/gu-reviews/rounds/<your group>-<role>-r<round>.json`, one object per chapter, in the lung format (`docs/lung-reviews/rounds/algo-specialist-r1.json`):
- `role`, `chapter` (e.g. `gu/prostate/mHSPC`)
- `content_hash`: from `docs/gu-reviews/rounds/algo-r<round>-hashes.json`. Recompute it with `cd scripts && python3 -c "from validate_reviews import content_hash; print(content_hash('../pathways/<chapter>'))"` and say so if it differs.
- `status`: `approved` or `changes-requested`
- `scope`
- `checks`: include the applicable EP IDs
- `preferences_revision` and `preferences_sha256`: compute with `shasum -a 256 docs/EDITORIAL_PREFERENCES.md`
- `findings`: each with `id`, `severity` (critical/major/minor), `location`, `issue`, `fix`, `status` (`open`)

Any open major or critical finding means `changes-requested`. Do not write timestamps; the coordinator takes them from the file's write time. Return a short summary: chapters approved, and each major finding with its fix.
