# Scheduled evidence retrieval and accuracy review

The verified unattended workflow uses the private Site service API. Retrieve `/api/instructions` for endpoints, request shapes, supported access acquisition and retry rules. A Site MCP adapter also implements `handbook_read`, `handbook_record_finding` and `handbook_record_run`; use it only when its provisioned connection is available. The Site's owner-private access policy is required for the shared unattended writer; personal notes and draft versions additionally require the signed-in user's Site-scoped identity.

## Daily retrieval

Alex's display preference is recent relevant primary evidence and updated readouts first, with foundational evidence preserved. Read `/api/instructions` each run for this preference. Distinguish new publication, new follow-up, regulatory change and registry update; never treat a registry's last-update date as a clinical result or recency as proof of superiority.

Search new PubMed/PMC literature, FDA approvals and label changes, official society guidance, ClinicalTrials.gov results/status changes and relevant official congress reports across all GU disease settings. Use a rolling 14-day window to catch delayed indexing, with stable PMID/DOI/NCT identifiers to avoid duplicate findings. Do not filter by journal prestige. Separate no results, source-access failures and incomplete pagination. Read source text before proposing a clinical change; attempt PMC full text when available. Preserve original versus updated analyses and explicit source locations.

Write candidates, source-verified correction proposals, source conflicts and access limitations to the findings store. A finding is not a published clinical recommendation. Save a run receipt with query/date/source/access details and read back the saved findings and run. Maintain the dated activity log; notify Alex only for a material finding, a failure that prevents the work, or required editorial input.

## Weekly accuracy review

Prioritize consequential dose/duration/eligibility/stop rules, uncited or legacy claims, expired reviews and the oldest source checks. Rotate through every GU disease group; use `/api/runs?kind=accuracy-review` to inspect up to 200 prior run receipts and avoid repeatedly checking the same claims. Verify at least three chapters in depth per run when source access permits; record exactly which claims were checked and which were not. Confirm population, histology, line/prior exposure, intervention/control, endpoint, time point, HR/CI confidence level, safety denominator, regulator/jurisdiction and trial maturity. Match every material number to the actual primary passage, table or figure. Record conflicting source versions instead of silently choosing one. Do not classify unavailable evidence as verified.

## Publication and durable history

The website keeps canonical published chapters separate from private notes, draft versions, evidence candidates and verified correction proposals. A clinical revision is incorporated through the canonical Markdown/build workflow, with an explicit source audit and paired phrase update, before publication. The change log records actual published changes separately from source checks and candidate findings. Never change a whole chapter's review date to imply checks beyond the performed scope.

Scheduled jobs obtain fresh supported access from the linked Site; credentials are never stored in these instructions or prompts. Use stable run/finding IDs and readback after uncertain writes. Source-access or writer failures must produce a partial/failed run, not an empty successful review.

## Configured cloud schedules

Saved and confirmed enabled on 2026-10-19 in America/New_York:
- Daily retrieval at 07:00, beginning 2026-10-20; `Automation_b3a849e4be2c8191b1dd09660e0dd9a7`.
- Weekly accuracy review Mondays at 08:00, beginning 2026-10-26; `Automation_fbc30346f26881919a014517435e8963`.

These are the recorded setup settings, not a live status assertion. Read Sites `get_site` before editing schedules; reuse the linked automations instead of creating duplicates. They run in the cloud while this browser and computer are closed. Initial source intake and write/readback tests are labeled separately from actual scheduled executions.

## Cloud comment implementation agent

Hourly cloud implementation is configured through Sites, independently of the browser, computer and Codex. See `docs/CLOUD_IMPLEMENTATION.md` for authenticated proposal access, source verification, publication/readback, source reconciliation and notification rules. Read Sites get_site for the linked task’s current enabled state. The earlier local `implement-handbook-comments` heartbeat is superseded to avoid duplicate work.

The Implement edit button persists a priority request. The cloud task claims it using its current timestamp, checks primary evidence, updates canonical Markdown and paired counseling, tests/builds/publishes the same Site, refreshes the evidence database and verifies the release before marking incorporated. Alex receives a completion notification with the chapter link and summary after publication, or a request for clarification when necessary. No-op runs stay quiet. Push/email delivery follows account notification settings.

## Independent specialist and journal-editor gate

The October 21, 2026 handbook revision requires independent disease-and-indication specialist plus journal-editor reviews before automatic clinical publication. Follow docs/REVIEW_WORKFLOW.md. Reuse the above schedules; do not create duplicates. Retrieval must include new approvals, changed/withdrawn indications, current label dosing and material safety changes. Weekly clinical reviews must also assess diagnosis, staging, workup, setting-specific commercial tests and practical prescribing completeness. Cloud execution must demonstrate separate reviewer tasks; if unsupported, hold publication, record the blocker and notify Alex. Local successful review does not prove cloud capability.

## Persistent preferences

Every retrieval, accuracy and implementation run reads docs/EDITORIAL_PREFERENCES.md and .cursor/skills/handbook-feedback/SKILL.md from current registered source. Use docs/RESEARCH_TASKS.md for requested studies without promoting their conclusions to facts. Record the preference revision actually read in new review attestations and verification receipts. Follow docs/CLOUD_IMPLEMENTATION.md for bounded first-run verification; preserve current schedules and quiet no-op behavior.

## Cross-GU related-evidence coverage

Apply EP-008 to every GU clinical setting during the existing daily retrieval and weekly review rotation. Use docs/RELATED_EVIDENCE_COVERAGE.md as the initial content inventory and update per-chapter progress. For each bounded chapter batch, search primary studies and related follow-up, meta-analyses and contrary findings around its treatment, duration, sequencing, diagnostic and de-escalation decisions. Record queries and dates, what was already present, source-verified additions and exclusions, and remaining access limits. A zero structured-readout count is a database-curation flag, not evidence that the chapter contains no trials. Clinical additions follow independent review and publication gates. Preserve existing schedules and notify only on publication or a material blocker.

## Landmark interpretation and NCCN reference coverage

Apply EP-012 and EP-013. Key evidence tables must include a concise cited takeaway and applicability limit, not just a publication citation. Use the applicable NCCN disease-state section as a reference checklist. Record exact guideline version/date, section/pages, bibliography access and each relevant reference with its handbook section and source-verification status in data/nccn-reference-coverage.json. Include relevant cited studies in their appropriate section; document references outside the chapter scope rather than silently omitting them. Read the cited primary source before adding a claim. Unavailable guideline text or bibliography is access-limited, not a passed completeness audit. A generic NCCN URL, guideline mention or old review cannot establish coverage. Do not bypass authentication. Keep the independent publication gates.

## Conference highlights

Apply EP-014 during existing retrieval and implementation runs. Search UroToday ESMO GU conference coverage for discovery and retain coverage links, then retrieve the primary meeting abstract and any concurrent publication before writing claims. Maintain data/conference-highlights.json as an original concise newsletter outside clinical chapters, with meeting/year, population and comparator, reported outcomes, treatment duration where relevant, interpretation, limitations and chapter links. Put decision-relevant evidence in the corresponding chapter, not only in the newsletter. Never convert a conference label into regulatory approval or a guideline recommendation. Track inaccessible reports as research tasks. Avoid copying article prose or figures. The conference source-audit and content require independent specialist/editor final-hash approval through the same publication gate. Existing schedules remain in use; no-op runs remain quiet.

## Expanded conference coverage and paired maintenance

The existing daily retrieval, weekly accuracy and hourly implementation task prompts were amended and read back in the hosted task editor on 2026-10-27. Their cadence and enabled state were preserved. Apply preference EP-014 to the full GU meeting program, including important negative trials, mature follow-up and consequential early or rare-GU reports. Use data/conference-coverage.json to track included, deferred and inaccessible reports without claiming exhaustive coverage. Deduplicate stable trial/readout identifiers. The hourly implementation task processes source-verified conference findings as well as owner proposals, updating the newsletter and relevant chapters together after independent final-hash reviews. Preserve prior analyses, meeting-year and publication distinctions, source limitations and the evidence-database synchronization gate. Notify on verified publication or a new material blocker and keep unchanged runs quiet.

Saved prompt readback confirms configuration. It does not certify a subsequent unattended run or that independent reviewer launch is available in that runtime. Each scheduled execution must record its actual capability and results and hold publication when required review cannot run.
