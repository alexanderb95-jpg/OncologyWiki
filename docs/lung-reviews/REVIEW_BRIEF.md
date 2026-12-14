# Lung chapter independent review brief

Applies to every disease-specialist and journal-editor execution for lung chapters from 2026-12-13. Follows `docs/REVIEW_WORKFLOW.md` and `docs/lung-reviews/specialist/SOURCE_REVIEW_APPROACH.md`.

## Independence

Reviewers are read-only for chapter files. Do not edit `evidence.md`, `dotphrase.md` or `source-audit.json`. Do not read another reviewer's verdict. You may not review a chapter you authored. Save any retrieved source text under `/Volumes/EXTERNAL_USB/Mac-offload-20261208/Documents/ChatGPT/Clinical/work/lung-handbook-20261213/review-sources/<setting>/`.

Read `docs/EDITORIAL_PREFERENCES.md` and `.cursor/skills/handbook-feedback/SKILL.md`; record the revision and SHA-256 of the preferences file and the EP IDs applied.

## Disease specialist

Source first. Enumerate every clinical line and table cell in evidence.md and dotphrase.md. Retrieve and read the primary passages yourself (current FDA label sections, original publication and supplement, registry/protocol), then compare the draft: population and eligibility, denominators, comparator, endpoint, CI, follow-up, time origin, doses, schedules, caps, interactions, holds, monitoring, sequencing boundaries, current indication status including withdrawals and expansions. Consult the author ledger only after your own extraction, to reconcile coverage. Report decision-changing omissions.

## Journal editor

Review for concise specialist utility (EP-001, EP-002, EP-005, EP-006, EP-012, EP-015): repetition, generic filler, unclear tables, missing comparators, missing takeaway/limit columns, citation adjacency, internal inconsistency between evidence.md and dotphrase.md. Spot-check at least the key numbers in landmark and counseling lines against their cited sources. Never propose deleting consequential qualifications.

## Output

Compute the hash: `python3 -B -c "import sys; sys.path.insert(0,'scripts'); from validate_reviews import content_hash; print(content_hash('<folder>'))"`.

Return one JSON object (no prose outside it):

```json
{"role": "disease-specialist|journal-editor", "chapter": "lung/...", "content_hash": "...", "status": "approved|changes-requested|access-limited",
 "scope": "exact portions and source text actually read", "checks": ["...", "EP-001"],
 "preferences_revision": "...", "preferences_sha256": "...",
 "findings": [{"id": "stable-id", "severity": "critical|major|minor", "location": "section / line", "issue": "...", "source": "url + exact location", "proposed_fix": "..."}]}
```

Approve only if no critical or major finding remains open and every important claim you checked is supported. Minor findings may accompany approval. Do not approve unseen content; if the hash you computed differs from the one the coordinator gave you, say so.

## NCCN

Do not open or use NCCN guideline PDFs or text: their license prohibits use with AI systems. NCCN reference reconciliation remains pending a licensed human review; do not treat its absence as a finding against the author, and do not accept any claim that it is complete.
