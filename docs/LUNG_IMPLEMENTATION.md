# Lung cancer reference implementation

Requested 13 December 2026. Scope is adult NSCLC and SCLC. The target is 20 clinical chapters with dedicated molecular pathways, detailed sequencing, source-linked landmark evidence, paired counseling and a separate conference area.

## Publication standard

Publish complete reviewed chapter groups through the existing Site. Each chapter requires original-source and eligibility review plus independent specialist and editorial approvals of the final content hash. Source access limits remain beside affected claims. The guideline-reference audit remains incomplete until the applicable version and bibliography are reconciled.

## Coverage

The machine-readable manifest is `data/lung-implementation.json`. A chapter is published only after deployment and database readback. Building draft HTML does not establish clinical verification.

## Boundaries

Preserve GU clinical content, sarcoma structure, existing URLs, Site identity and sharing settings. This request does not add a monitoring schedule.

## Progress log

- 2026-12-13 (Claude Code coordinator session). Unreviewed drafts moved from `pathways/lung/` to `drafts/lung/` so the fail-closed gate keeps passing for published content; the gate itself is unchanged. All 20 lung chapters are listed as `planned` in `data/handbook-structure.json` and render as "in preparation" until promoted. Author and reviewer briefs: `docs/lung-reviews/AUTHOR_BRIEF.md`, `docs/lung-reviews/REVIEW_BRIEF.md`. Per-chapter state lives in `data/lung-implementation.json` `chapter_status`. Publishing to the existing Site needs the native ChatGPT Sites deploy tools, which this session lacks.
- 2026-12-13 22:30. lung/sclc/limited-stage approved by independent specialist and editor on hash 47efe060… and promoted to `pathways/`; gate passes for 36 clinical chapters. Not deployed (publishing tools unavailable in this session). NCCN PDFs carry an AI-use prohibition: not used for authoring or review; reconciliation pending licensed human review. Review round records are in `docs/lung-reviews/rounds/`.

### 2026-12-13 (late): ROS1, BRAF, stage III promoted locally

- `lung/nsclc/ros1` was approved at `8d302b45…` by the disease specialist and the journal editor after three specialist rounds and two editor rounds. The major findings were the first-line prior-chemotherapy labelling and mixed grade ≥3 event definitions. One optional minor is still open: the wording for the entrectinib dataset in the dotphrase.
- `lung/nsclc/braf` was approved at `56999e51…`. The major findings were binimetinib permanent discontinuation, the LVEF thresholds including the dabrafenib absolute-decrease wording, and the sequencing after chemo-IO. One editorial minor is still open: completeness of the changelog.
- `lung/nsclc/unresectable-stage-iii` was approved at `432a6247…`. The major findings were the ALK label status, the RTOG 9410 dose (63 Gy, per the corrected abstract and erratum), and the cisplatin–etoposide schedule. Two retrieval gaps are accepted and stay open: how unresectability is determined, and pneumonitis with osimertinib after durvalumab.
- The review gate passes for 39 clinical chapters, and build_wiki builds 44 articles. None of this is deployed: publishing is blocked in this session, because the Sites deploy tools are unavailable.
- Authoring is in progress for the diagnosis/staging reference, ES-SCLC, EGFR and ALK. No more than 4 agents run at once.

### 2026-12-14: ALK promoted locally

- `lung/nsclc/alk` approved at `b2219713…`. Specialist major: lorlatinib statin choice and inducer interactions. Reviewer error INC-559, logged and dismissed with evidence: PROFILE 1014 84% crossover is supported by Xalkori §14.1. Open items: the lorlatinib phase 2 erratum (PMID 30614467) has not been read by AI because of a publisher bot challenge, and needs a human with institutional access; the ALK-positive chemo-IO subgroup gap is stated explicitly.
- Gate passes for 40 clinical chapters; build_wiki builds 45 articles. Not deployed.
- In progress: ES-SCLC final-hash confirmation (`0ac374b7…`), EGFR specialist delta, diagnosis reference author revising after editor r1 (3 major).

### 2026-12-14: Extensive-stage SCLC promoted locally

- `lung/sclc/extensive-stage` approved at `c4120c9d…` after specialist rounds 1–4 and editor rounds 1–3.
- Author-error ledger entries: INC-543–548 and INC-566–577. Examples: unsourced "not powered for survival" and "largest series"; IMpower133 PD-L1 subgroup misstatement; CASPIAN uptake figures falsely recorded as missing.
- Open, non-blocking items:
  - esclc-ed-14: source-audit location precision.
  - MAVERICK known only from secondary coverage.
  - IMpower133 registry 503 vs 403 analyzed, not reconciled.
- Gate passes for 41 clinical chapters; build_wiki builds 46 articles. Not deployed.

### 2026-12-14: Diagnosis, staging and testing reference promoted locally

- `lung/reference/diagnosis-staging-testing` approved at `1be15952…`.
- Editor majors: an Oncomine osimertinib CDx error, adjuvant stage wording misattributed to the atezolizumab and alectinib labels, and the dotphrase squamous-testing statement contradicting the evidence.
- Author-error ledger: INC-549–553 and INC-570–574, 578–580.
- Disclosed gaps:
  - CAP 2018 full text, current ASCO/CAP squamous guidance and ACCP/ESTS invasive-staging criteria not retrieved.
  - 7th-edition T2N2 grouping unverified.
  - The tepotinib label and the CDx list still disagree.

### 2026-12-14: EGFR promoted locally

- `lung/nsclc/egfr` approved at `93a59d36…`.
- Specialist major: missing warning on severe immune toxicity with osimertinib after PD-(L)1 (Schoenfeld 2019). Editor major: counseling numbers without named comparators.
- Author-error ledger: INC-562–565 and INC-581–584. Reviewer error: INC-585, a misread abstract, caught by a coordinator PubMed check.
- Gaps: most trials were read as abstracts only; registry eligibility is current text, not the enrollment-era version.

- 2026-12-14: KRAS promoted locally at 5e8371ec (specialist aa0708e1505154881, editor a7b95df097eaae4d7; author ab9f8190b79b9d8b4). Editor caught a dotphrase hepatotoxicity rule that said "hold" where both labels say permanently discontinue (INC-603); specialist self-reported the earlier miss (INC-628). Open minors: ed-kras-03 caveat placed in adjacent row; ed-kras-13 editor had no source-audit byte baseline. Gate passes for 44 clinical chapters. NCCN not used.

- 2026-12-14: RET promoted locally at 4de2b161 (specialist a2c38e4f850429783, editor aa59a9acdbf6132bb; author a0949461d64d632a8). Specialist caught four majors (missing Gavreto infection boxed warning, false "DOR not reported", unlabelled OS analysis sets, grade 4 hypersensitivity rechallenge; INC-592 to 601) and a false "date not stated" claim (INC-602). Editor items INC-629 to 635. No open findings. NCCN not used.

- 2026-12-14: NTRK promoted locally at 364e7bf9 (specialist a9791935e396833b8, editor a93d9941cf98a7403; author a0325e119e90938d5). Specialist caught a false "NSCLC results not in main text" claim and incomplete label hold rules; editor caught a residual copy of the false claim missed by author and specialist, and a misattributed population (INC-615 to 627, 640 to 643). No open findings. NCCN not used.

- 2026-12-14: MET promoted locally at bb560c74 (specialist adb415717c3046699, editor a3b91198dbc6440d6; author a9c78b0e81aadf9ec). Specialist caught a missing telisotuzumab vedotin edema hold rule (major) and 10 minors; editor 9 minors (INC-605 to 614, 636 to 639, 644). Open gaps: tepotinib label vs CDx discrepancy, GEOMETRY abstract-only, capmatinib CNS data secondhand. NCCN not used.

- 2026-12-14 — **lung/nsclc/nrg1 promoted locally** at 0597922f. Author a115145f6dfb10ea4. Specialist a0da2a4dcba274903 (4 rounds; reviewer errors INC-672, 673, 721). Editor acbd63bb52119ca65 (4 rounds; reviewer errors INC-707, 708). Author incidents INC-645–655, 675–679, 691, 704–706, 719. Open non-blocking minor: nrg1-ds-13 (landmark registry row lacks "design not stated" qualifier). Gaps: NEJM supplement and protocol unavailable (bot-check not bypassed); eNRGy1 full text unavailable; NCCN not used (license). Gate passed for 48 chapters; build_wiki ok.

- 2026-12-14 — **lung/nsclc/her2 promoted locally** at 4c77a941. Author a0b8e7c1b9f4f89bd. Specialist a26ce8490340ac0ac (5 rounds; reviewer error INC-674). Editor a04406833aa3b2821 (3 rounds; reviewer error INC-723). Author incidents under run gu-clinic-lung-her2-author-20261214 (16 + 11 + 2 entries). Open non-blocking minor: her2-ed-14 (row-62 header registry scope). Gaps: DESTINY-Lung04 congress-only, secondary reports; supplements/protocols not read; NCCN not used (license).

- 2026-12-14 — **lung/nsclc/metastatic-first-line promoted locally** at 60d59693. Author afddf8986409fc7c5. Specialist a7a0c50959726a755 (3 rounds). Editor a0d79360a85456011 (2 rounds). Author incidents INC-692–703, 724–731. Coordinator verified Schoenfeld single-institution wording in PMC7360149 Methods. Open non-blocking minor: ed-phrase-598-wording. Gaps: many pivotal primaries abstract+label only; KEYNOTE-189/407 PD-L1 subgroup HRs figure-only (not reported); HARMONi-2 OS news-only; ESMO/ASCO not retrieved; NCCN not used (license).

- 2026-12-14 — **lung/sclc/relapsed-refractory promoted locally** at a8e3b293. Author a3d2368b8828f64ab; specialist aeb6f0b26dc9bf975; editor af6d7b51e1a6087f3. Author incidents INC-709–718, 732–741. Open non-blocking minor: IDeate-Lung02 post-tarlatamab eligibility clarification. Gaps: DeLLphi-301 NEJM full text, DeLLphi-304 protocol PDF and PRO paper not read by editor; Baize OS not in abstract; NCCN not used (license).
- 2026-12-14: promoted lung/nsclc/early-localized at 70ca429e (specialist ac7e66f7210cbc395, editor a64e62d643cd63ed3; open minors EL-SPEC-07 AJCC 7 T3N0 grouping, EL-ED-06 residual wording). validate_reviews passed for 52 chapters; build_wiki built 57 articles.
- 2026-12-14: promoted lung/nsclc/resectable-perioperative at eee437fc (specialist a486e8b3760996b5b, editor a0d1a0eabcd67224f; open minors RP-SPEC-017 ECTOP-1030 arms, ED-RP-010 optional 4.0 cm narrowing; disclosed coverage gap: medically inoperable stage II).
- 2026-12-14: promoted lung/nsclc/metastatic-subsequent-therapy at a370bf41 (specialist a3b3eb884ad553cba, editor a0be1f342a6c3ae8d; open minors SUB-SPEC-04 Pragmatica AACR CT140 not retrieved, SUB-SPEC-13 Hybreza SC dose, SUB-SPEC-18 LUNAR 68% placement, ED2 CheckMate beyond-progression note).
- 2026-12-14: promoted lung/nsclc/cns-oligometastatic-progression at 59bb8c80 (specialist aba706ba57290d4f4, editor a98ecd0fee3281458; specialist self-logged INC-822; open minor jlgk-margin-provenance, required fix in the status-line pass before deployment). All 20 lung chapters now promoted locally.
- 2026-12-14: status-line passes (author a3d2e4efb12faa7c9, three rounds) approved for all 20 lung chapters by specialist a1a096fea752122dc and editor a8ea477067f33c943; prior approvals archived in review.json prior_reviews; status lines now name AI review agents (coordinator INC-825/826). Conference lung item DeLLphi-304 approved at 7ebe5d75 (specialist a5d4a7e67a29b8803, editor a0ba1f3a93fa704a7). validate_reviews passed for 55 chapters; tests pass; synced and built to the Site checkout. Hosted deployment blocked: Sites publishing tools unavailable in this session.
- 2026-12-14: Added EP-016 treatment-algorithm figures to all 20 lung chapters plus a master algorithm on the lung home page; approved by independent AI specialist and editor reviewers after one revision round (MET c-Met cut-off and other qualifiers restored). Review timestamps corrected to file-based times (INC-835).
