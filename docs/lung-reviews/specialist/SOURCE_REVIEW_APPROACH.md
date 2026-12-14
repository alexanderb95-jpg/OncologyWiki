# Independent source-first lung review

Reviewer execution 01a27219-6eca-77b2-9c7b-bb1e39fe0f8e. This is an AI specialist review, not human credentialing. No approval exists yet.

## Source access and current status

Use FDA Drugs@FDA latest approval history and full USPI for each product. FDA oncology notices locate changes but are not a complete label history. Reconcile the FDA withdrawn, ongoing and converted accelerated approval lists. Inspect current indications, diagnostic requirements, dose tables, component caps, interactions, organ constraints, monitoring, holds and discontinuation rules. Archive source URL, revision, section/page and retrieval date. DailyMed is an additional route for current structured labels.

Use PubMed citation identity and PMC rights-eligible full text. Read original publisher article and linked supplementary appendix/protocol/SAP where available. Registry API v2, posted study documents and record history provide protocol and contemporaneous amendment routes. Current registry eligibility alone cannot establish historical enrolled eligibility. FDA multidisciplinary reviews provide an additional original regulatory analysis route when papers are inaccessible. Do not bypass paywalls or authentication.

## Eligibility and subset review

Independently extract diagnostic/histologic definition, stage system/version, disease origin, age, fitness/ECOG, organ restrictions, prior drugs/lines, washouts, CNS disease/steroids, autoimmune/ILD restrictions, study regimen and specimen timing. Map parent enrollment, randomized population, biomarker subset, efficacy and safety sets and endpoint-specific denominator. Check protocol amendment dates against enrollment. Preserve actual treatment history separately from permitted history.

## Item-level review

Enumerate every clinical line and table cell in evidence.md and dotphrase.md before consulting the author ledger. Extract each source passage independently, then compare the draft, quantities, endpoints, CIs, comparator, time origin, follow-up and inference boundary. Examine current sequencing, efficacy, toxicity, surveillance, commercial assay applicability and decision-changing omissions. Review the author ledger only to reconcile coverage and access gaps after extraction.

Dedicated checks cover molecular sequencing for common/uncommon EGFR and exon 20, ALK, ROS1, RET, MET exon 14 versus amplification versus protein overexpression, BRAF, KRAS G12C, HER2 mutation versus IHC, NTRK and NRG1. Check resistance testing, CNS relevance, prior exposure and histologic transformation. Non-driver checks cover histology, PD-L1, molecular testing before IO, chemotherapy fitness, first-line combination/component duration, maintenance and post-chemoimmunotherapy options. SCLC checks cover concurrent versus sequential CRT, consolidation, maintenance induction backbone, relapse interval, re-challenge and bispecific step-up monitoring. These are review domains, not claims of established treatment preference.

## Findings, boundaries and freeze

Report a stable finding ID, exact chapter/line/item, proposed claim, extracted source facts and locations, discrepancy or missing qualification, severity and actionable correction. Distinguish unavailable fulltext/protocol from evidence supported by accessible label or published source. Source access limitations do not automatically invalidate narrower supported guidance. No inaccessible material is called inspected.

Read all final evidence.md, dotphrase.md and source-audit.json bytes after coordinator freeze. Compute content_hash using scripts.validate_reviews.content_hash with scripts on sys.path and bytecode disabled. Record actual reviewer ID, exact preference revision/SHA256, actual checks and chapter status approved or changes-requested. Changes require substantive delta review, never a blind hash refresh. No final attestation before freeze and complete material-claim coverage. Coordinator assembles review.json.

## Applicable preferences

Apply EP-001 through EP-007, EP-009 through EP-012 and EP-015 within their stated scopes. EP-008/013/014 are GU-scoped. Lung guideline bibliography completeness remains an explicit access-limited review domain unless exact current version and bibliography are retrieved. No GU-wide completeness attestation is implied. Shared writing preference selection revision 161 was read. No new preference or project decisions were written.
