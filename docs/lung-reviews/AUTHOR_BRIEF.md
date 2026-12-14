# Lung chapter author brief

Applies to every lung chapter author execution from 2026-12-13. The coordinator assigns one chapter per author. Authors write; they never approve.

## Read first

`AGENTS.md`, `.cursor/rules/evidence-briefs.mdc`, `.cursor/rules/dot-phrases.mdc`, `docs/EDITORIAL_PREFERENCES.md` (record its revision and SHA-256), `.cursor/skills/handbook-feedback/SKILL.md`, `/Users/Alex/.codex/skills/scientific-evidence-audit/SKILL.md`, `docs/lung-reviews/specialist/COORDINATOR_NOTICES.md`. Format exemplar for structure only (not evidence): `pathways/lung/nsclc/ros1/` (approved; drafts move to `pathways/` on promotion).

## Where to write

Draft folder `drafts/lung/<disease>/<setting>/` with `evidence.md`, `dotphrase.md`, `source-audit.json`. Do not write into `pathways/`; the coordinator promotes a chapter only after both independent approvals. Do not touch GU, sarcoma, site/, or other chapters. Save retrieved full texts, labels and protocols under `/Volumes/EXTERNAL_USB/Mac-offload-20261208/Documents/ChatGPT/Clinical/work/lung-handbook-20261213/author-sources/<setting>/`, never in the repository.

## Retrieval

Read the original source before writing any claim. Earlier drafts, prior agent summaries and search snippets are discovery aids only.

- Current US labels: DailyMed SPL (`https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name=...`, then the setid's full label) and FDA oncology approval notices, withdrawn accelerated approvals list. Record label revision date.
- Publications: PubMed / PMC full text (PubMed MCP tools or E-utilities), publisher supplements and protocols when open. Do not bypass paywalls or authentication; record access limits beside the affected claim.
- Registries: `https://clinicaltrials.gov/api/v2/studies/<NCT>` including posted protocol/SAP documents. Current registry eligibility is not historical eligibility.
- NCCN text is access-limited unless the coordinator supplies it. Never call the NCCN reference audit complete.

## Content standard

Required `##` sections in this order: Disease-state definition; Diagnosis; Staging and risk classification; Workup; Commercial tests; Treatment selection and sequencing; Approved drugs and regimens; Counseling, toxicity, and monitoring (with `### On-treatment monitoring`); Surveillance and treatment de-escalation; Landmark evidence (with `### Eligibility and analyzed subsets`); Upcoming research; Epic phrase; Guideline references; Sources; Changelog. Header fields: Last reviewed, Next review (~90 days), Owner: Alex, Purpose, Status.

- Specialist medical-oncologist density (EP-001). No guideline dump, no generic filler, no scattered bold (EP-002).
- Sequencing tables by branch point: setting, histology, alteration/variant class, prior perioperative/systemic exposure, progression versus intolerance, CNS status, resistance pattern. State the evidence boundary for each branch; do not fill gaps with a speculative preferred line.
- Biomarker content: who/when to test, specimen and assay, tissue versus plasma, negative or insufficient samples, PD-L1 applicability, management consequence, resistance rebiopsy.
- Landmark tables (`<!-- .cross_trial -->` before multi-trial tables): exact population and eligibility, N and analysis denominator, comparator, regimen with component durations/caps, endpoint, follow-up, source-reported outcomes with 95% CI, DOR where relevant, major toxicity, takeaway and applicability limit. Include foundational, negative/contrary and updated evidence; never double-count cohorts across reports.
- Prescribing: exact current FDA indication (setting, prior exposure, biomarker, required companion test where stated), component dose/route/schedule, duration/caps, premedication, interactions, renal/hepatic constraints, label hold/reduce/discontinue rules, monitoring cadence. Label-supported versus guideline-supported off-label versus investigational must be explicit. Check withdrawals and indication changes (see COORDINATOR_NOTICES).
- Counseling and dotphrase: benefit with named comparator; single-arm stated as such; no ARR/NNT; no generated survival curves; mirror essential monitoring and urgent symptoms.
- Every substantive line carries adjacent `[^n]` citations to a numbered `## Sources` list. Never invent statistics; if a value is not in the retrieved source, leave it out.

## source-audit.json

Same schema as the exemplar: `sources` (id, citation_number, title, url, location, access, retrieved_at, label_published_date where relevant), `claims` (one per substantive line/table row, section, text, source_ids, exact location, verification `author-source-checked-review-pending`), `readouts`, `regimens`, `eligibility_review` (parent eligibility versus enrolled versus analyzed subset; protocol version versus enrollment period; unresolved gaps), `limitations`, `guideline_coverage` (nccn access-limited unless text read), `publication_status: held-pending-independent-review`, plus `author_execution_id`, `preferences_revision`, `preferences_sha256`.

## Finish

Run `python3 scripts/check_chapter_draft.py drafts/lung/<disease>/<setting>` until it passes. Return: chapter path, content hash, sources actually read (with access level), claims you could not verify and removed or qualified, remaining gaps. Do not claim approval.

## NCCN text (corrected 2026-12-13)

Do not use NCCN guideline PDFs or text. Their license notice prohibits use with any artificial intelligence system. An NCCN NSCLC v2.2027 and SCLC v1.2027 copy exists in clinical scratch for Alex's own licensed use only; AI authors and reviewers must not open it. Record `guideline_coverage.nccn` as `license-restricted-not-used-by-ai`. NCCN reference reconciliation stays pending a licensed human review and is never claimed complete.
