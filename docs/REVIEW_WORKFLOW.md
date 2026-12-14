# Independent clinical and editorial review

Alex authorized specialist and journal-editor AI reviews followed by automatic publication on 2026-10-21. These are separate agent executions, not human specialist credentials or a guarantee of error-free content. Keep user-facing pages concise; detailed source reconciliation belongs in the audit.

## Author and reviewer responsibilities

1. The coordinator assigns an author and a separate disease-and-indication specialist. Use a focused brief for each setting: diagnosis/confirmation, stage/risk, workup, assay applicability, treatment eligibility, current US regulatory status, doses/components, duration, monitoring/modifications, outcomes and major omissions. An agent that authored a chapter cannot approve that chapter under either review role.
2. The author reads the existing chapter and required skills/rules, retrieves and reads primary supporting text, edits canonical evidence/phrase/audit files, and supplies exact sources and access limitations. Search snippets and prior agent summaries are discovery aids, not claim verification.
3. The disease specialist independently reads the final chapter, paired phrase, supporting primary passages and ledger. Recheck numerical thresholds and setting/prior-treatment boundaries. Record errors, conflicts and major omissions. Ask the author/coordinator to correct them; do not approve unsupported important claims.
4. A separate journal-editor execution reviews the chapter for concise specialist utility. Remove repetition, generic filler and irrelevant detail only when clinical meaning is preserved. Retain major information, named comparators, distinctions between label/guideline/trial schedules, source limits and actionable monitoring. Send proposed edits to the author/coordinator rather than silently changing an approved version.
5. Integrate fixes and repeat affected reviews. Both final approvals must refer to the same final content hash. Any evidence.md, dotphrase.md or source-audit.json change invalidates both approvals. Presentation code alone does not. No reviewer may merely refresh a hash without reading the changed content.
6. The coordinator runs the gate, builds, publishes the same registered Site, and refreshes/reads back the evidence database. Only then mark proposals incorporated and notify Alex. Source-access failures, unsupported claims and unresolved consequential findings are disclosed and either resolved or held; no fabricated approvals or evidence.

## Durable records

Each clinical chapter has review.json beside evidence.md. Before replacing an existing record, append it to review-history.json. The current schema is:

```json
{
  "author_ids": ["actual-author-agent-id"],
  "reviews": [
    {
      "role": "disease-specialist",
      "reviewer_id": "actual-independent-agent-id",
      "status": "approved",
      "content_hash": "SHA256 returned by content_hash(chapter_directory)",
      "reviewed_at": "ISO8601 timestamp with timezone",
      "scope": "Exact portions and source text reviewed; state legacy exclusions",
      "checks": ["Actual checks performed"],
      "findings": [
        {"id":"stable-id","severity":"major","status":"resolved","resolution":"What changed and supporting source"}
      ]
    },
    {
      "role": "journal-editor",
      "reviewer_id": "different-independent-agent-id",
      "status": "approved",
      "content_hash": "same final hash",
      "reviewed_at": "ISO8601 timestamp with timezone",
      "scope": "Exact editorial scope",
      "checks": ["Concision", "Decision-changing information retained"],
      "findings": []
    }
  ]
}
```

Use status changes-requested or access-limited while unresolved. Findings have severity critical, major or minor and status open, resolved or dismissed-with-evidence (the latter requires a source-supported resolution). A material claim that cannot be verified is not a minor issue. A truthful narrow source-access caveat can be retained only when the remaining published guidance is supported and the specialist explicitly accepts that boundary. Reviewer identity comes from an actual execution, never an invented expert persona.

`scripts/validate_reviews.py` calculates the hash and blocks missing/self/stale/failed reviews, unresolved major findings and missing core sections. Both `scripts/build_handbook_site.py` and the Sites package prebuild run this gate. Local `build_wiki.py` may render draft content for inspection; that is not publication approval. Exported chapter/coverage records expose independent_review separately from claim-level source verification. Existing legacy claims are not automatically recertified.

## Cloud execution

Reuse the linked hourly implementation, daily retrieval and weekly accuracy schedules. Each cloud implementation run must first verify that its execution environment can launch separate author, disease-specialist and journal-editor tasks and retrieve their results. A prompt claiming a role is not independent execution. If separate reviewers are unavailable, record a partial verification run with the blocker and leave the published clinical content unchanged; notify Alex. Do not disable the gate or reuse stale local approvals.

Use the existing handbook_record_run verification kind. Put reviewer identity, chapter ID, final hash, scope, checks and findings in checked_sources entries and describe the outcome in summary; this preserves the API contract. The canonical review.json is the publication attestation. Record source-access failures in failures. Do not include private proposal text in public run receipts.

For daily retrieval include new approvals/indications, withdrawals and material label changes. Weekly reviews rotate across disease types and indications, prioritizing consequential prescribing and diagnostic claims. Scheduled configuration alone is not evidence that independent cloud execution succeeded. Report that capability as verified only after a real cloud review has run and its record is read back.

## Preference-aware review

Every new author/reviewer execution reads docs/EDITORIAL_PREFERENCES.md and .cursor/skills/handbook-feedback/SKILL.md. The specialist checks applicability and evidence; the editor checks applicable active preferences without deleting consequential qualifications. Each newly performed review adds preferences_revision and preferences_sha256 (SHA-256 of the exact preference file bytes), and applicable EP IDs in checks. Preserve existing review records without retroactive attestations. A preference-only update does not invalidate historical clinical approval or certify untouched content. If preferences change during an active review, reassess their relevance and record the revision actually read before final approval. Clinical edits still invalidate both final content-hash approvals.

## Related-evidence completeness

For each reviewed GU setting, check EP-008 against its clinical decisions. Search related foundational studies, updated follow-up, meta-analyses and contrary findings. Cover duration, sequencing, diagnostic utility and de-escalation when applicable. Distinguish studies already discussed in chapter text from missing structured readouts. Record search scope, checked sources, additions, exclusions and unresolved access limits. Do not claim handbook-wide completion from a limited chapter review or add a study solely because it is recent.

## Landmark interpretation and NCCN reference coverage

Apply EP-012 and EP-013. Key evidence tables must include a concise cited takeaway and applicability limit, not just a publication citation. Use the applicable NCCN disease-state section as a reference checklist. Record exact guideline version/date, section/pages, bibliography access and each relevant reference with its handbook section and source-verification status in data/nccn-reference-coverage.json. Include relevant cited studies in their appropriate section; document references outside the chapter scope rather than silently omitting them. Read the cited primary source before adding a claim. Unavailable guideline text or bibliography is access-limited, not a passed completeness audit. A generic NCCN URL, guideline mention or old review cannot establish coverage. Do not bypass authentication. Keep the independent publication gates.

## Conference highlights

Apply EP-014 during existing retrieval and implementation runs. Search UroToday ESMO GU conference coverage for discovery and retain coverage links, then retrieve the primary meeting abstract and any concurrent publication before writing claims. Maintain data/conference-highlights.json as an original concise newsletter outside clinical chapters, with meeting/year, population and comparator, reported outcomes, treatment duration where relevant, interpretation, limitations and chapter links. Put decision-relevant evidence in the corresponding chapter, not only in the newsletter. Never convert a conference label into regulatory approval or a guideline recommendation. Track inaccessible reports as research tasks. Avoid copying article prose or figures. The conference source-audit and content require independent specialist/editor final-hash approval through the same publication gate. Existing schedules remain in use; no-op runs remain quiet.
