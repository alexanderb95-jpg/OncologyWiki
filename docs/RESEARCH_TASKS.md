# Requested evidence tasks

These are research requests, not verified clinical conclusions or editorial preferences. Status transitions: pending retrieval → evidence reviewed → incorporated, or held/excluded with a reason. Record source-access limits, chapter targets, source ledger and published revision before marking incorporated. Deduplicate by source identifier and clinical question. Do not expose private proposal text.

| ID | Status | Requested | Source / question | Target chapters | Completion requirement |
|---|---|---|---|---|---|
| RT-001 | incorporated | 2026-10-22 | SWITCH, DOI 10.1038/s41416-018-0123-9 | mCRPC | Steroid-switch selection, outcomes, duration and limitations; related evidence. |
| RT-002 | incorporated | 2026-10-22 | Sequencing trial PMID 31727538 | mCRPC | Verify sequencing endpoints and applicability after modern prior ARPI exposure. |
| RT-003 | incorporated | 2026-10-22 | CONDOR, OSPREY, SPOTLIGHT, LIGHTHOUSE; PSMA PET at PSA <0.5 | Localized workup, BCR, salvage RT | Separate initial staging from recurrence; verify PSA strata, diagnostic endpoints, clinical utility and negative-scan implications. |
| RT-004 | incorporated | 2026-10-22 | Definitive-RT MARCAP and PCS IV PMID 29980331 | Localized intermediate/high risk | Verify duration comparisons and design; distinguish no superiority from formal noninferiority; include related duration trials. |
| RT-005 | incorporated | 2026-10-22 | Roy, ASCO GU 2025 RT versus RP strategy comparison and later publication | Localized high risk | Verify exact publication, latest readout, treatment strategies, 8-year distant metastasis and confounding. |

All five tasks have been implemented in the canonical chapter text, paired phrases and claim-to-source ledgers on 2026-10-26. Independent specialist and editorial reviews cover the final revision. Published as Site version 16, source commit abd30834daf38bb0c3781c3f9b55604af57b6575. Live database synchronization is tracked in verification run oct26-studies-no-figures-v16. Primary abstract-only access and inaccessible MARCAP correction limits remain explicit in the chapter ledgers.

## RT-006 — Cross-GU related evidence

Status: inventory complete; broader primary-source search pending. Requested 2026-10-26. Apply EP-008 to all GU settings, not only prostate examples. Track each chapter in docs/RELATED_EVIDENCE_COVERAGE.md. Include decision-relevant landmark studies, updated follow-up, meta-analyses, contradictory findings, duration, sequencing, diagnostic utility and de-escalation evidence where applicable. Completion requires documented search scope, source ledgers, independent final-hash reviews for clinical changes, publication and database synchronization. Existing v16 requested-study additions do not complete this broader task.

## RT-007 — ESMO 2026 GU conference highlights

Status: first three-report issue published in Site version 19 with synchronized evidence database. Expanded 21-report issue independently reviewed and published by Site version 21 on 2026-10-27, with database synchronization confirmed in run esmo-expanded-conference-highlights-v21-20261027. See data/conference-coverage.json for the broader GU survey, inclusions, exclusions and access gaps. Hosted daily, weekly and hourly task prompts updated and read back on 2026-10-27 to maintain newsletter and chapters together. Requested 2026-10-27. Seed article is UroToday ESMO 2026 DASL-HiCaP/ANZUP1801, article 172748. Retrieve original abstract LBA4 and related decision-relevant GU readouts, including VOLGA LBA2 and PE-PE LBA88 where primary text is accessible. Target a standalone Conference Highlights newsletter plus relevant disease-state research sections. Automated UroToday retrieval returned HTTP 403 on 2026-10-27 and 2026-10-28. Article text was successfully accessed and read through Chrome on 2026-10-28. Retain it as secondary coverage alongside the primary ESMO abstract. Distinguish interim/congress findings, journal publication, regulatory status, and treatment recommendation. Completion requires claim ledgers, independent final-hash specialist/editor approvals, deployment and database synchronization.

## RT-008 — Comprehensive lung reference

Status: all 20 chapters and the lung conference item approved locally and synced to the Site checkout on 2026-12-14; hosted publication and evidence-database refresh pending (Sites publishing tools unavailable in the authoring session). Requested 2026-12-13. Add 20 NSCLC, SCLC and shared-testing chapters with deeper sequencing, dedicated molecular chapters and decision-linked landmark evidence, plus lung conference highlights. Track reviewed batches in data/lung-implementation.json. Completion requires primary-source and eligibility review, independent specialist/editor approvals, guideline-reference scope disclosure, hosted publication and database synchronization. Existing GU and sarcoma work remains outside this request.
