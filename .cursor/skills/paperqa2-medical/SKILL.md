---
name: paperqa2-medical
description: Uses PaperQA2 as an optional companion workflow for deep full-text medical literature synthesis with strict claim verification. Use when medical evidence tasks require multi-paper full-text extraction, contradiction checks, or deeper methods/results parsing beyond standard PubMed/PMC retrieval.
disable-model-invocation: true
---

# PaperQA2 Medical Companion

## Purpose

Use this skill as an **opt-in companion** to `medical-evidence-search`, not as a replacement.

Primary goal: improve recall and synthesis from full-text literature while preserving medical-grade source verification.

## Activation Criteria

Use this skill only when one or more are true:

1. The question requires claim-level details usually outside abstracts (methods, subgroup analyses, adverse event granularity).
2. Multiple full-text papers must be synthesized quickly with explicit claim traceability.
3. The user asks for contradictions/disagreements across studies.
4. Baseline PubMed/PMC retrieval is insufficient despite good-faith full-text attempts.

If none apply, stay in baseline `medical-evidence-search`.

## Required Guardrails

1. **PubMed/PMC first:** Start with the baseline skill process before invoking this companion.
2. **No citation laundering:** Never present a claim from PaperQA2 without checking it in retrievable source text.
3. **Quote-level verification for key claims:** Keep direct quotes (or near-verbatim excerpts) for central findings.
4. **Explicit uncertainty:** If a claim cannot be verified in source text, state: `Not found in available sources`.
5. **Clinical hierarchy remains:** Prioritize guidelines, meta-analyses/systematic reviews, RCTs, then observational evidence.

## Fallback Logic

1. If PubMed search returns no useful papers, broaden with MeSH/synonyms and rerun baseline search.
2. If PubMed papers exist but no full text is available in PMC, attempt alternate retrievable routes (e.g., Europe PMC or open-access mirrors when available).
3. If full text remains unavailable, keep abstract-level claims clearly labeled as limited evidence.
4. If PaperQA2 extraction and source text disagree, source text wins.
5. If disagreement cannot be resolved, report both interpretations and mark uncertainty explicitly.

## Workflow

1. Run baseline retrieval from `medical-evidence-search` (PubMed query + PMC full-text attempts).
2. Use PaperQA2 to assist with broad full-text extraction and candidate evidence mapping.
3. Build a claim ledger:
   - claim
   - supporting paper identifier (DOI/PMID)
   - quoted source text
   - quote location (section heading or paragraph marker when available)
   - verification status (`verified` or `not verified`)
4. Discard unverified claims.
5. Draft final answer using only verified claims, with standard medical citation format.
6. If evidence conflicts, present both sides and cite each source.

## Output Requirements

- Include DOI/PMID whenever available.
- Note when full text was unavailable and only abstract-level evidence was used.
- Distinguish evidence strength (guideline/meta-analysis/RCT/observational).
- Prefer concise, publication-ready summaries; use summary tables when multiple studies are compared.

## Rollback / Removal

This companion is intentionally removable.

- To disable immediately: do not invoke `paperqa2-medical`; use `medical-evidence-search` only.
- To remove fully: delete this folder (`~/.cursor/skills/paperqa2-medical/`).
- Removal does not break baseline behavior because `medical-evidence-search` remains complete on its own.
