# Limited-stage small-cell lung cancer

Last reviewed: 2026-12-13
Next review: 2027-03-13
Owner: Alex
Purpose: Specialist decision support for curative-intent limited-stage SCLC, from staging through consolidation, CNS strategy, surveillance and relapse handoff
Status: Approved 2026-12-14 by separate AI disease-specialist and journal-editor review agents (not human specialist sign-off); remaining minor findings are listed in the chapter review record. NCCN reconciliation is pending licensed human review. Source-access limits are stated in Guideline references and in each Sources entry.

## Disease-state definition

This chapter covers newly diagnosed SCLC that is TNM stage I–III (any T, any N, M0) and whose disease can be encompassed in a definitive (radical) thoracic radiation field. That wording is the ADRIATIC protocol's own definition of limited stage. CONVERT applied the older Veterans Administration Lung Study Group definition with the same field-based test. ESMO states that TNM carries more prognostic information than the limited/extensive split and should be recorded. [^1][^5][^8]

- In scope: cT1–2N0 disease considered for resection, medically inoperable node-negative disease, and node-positive M0 disease treated with chemoradiation, followed by consolidation, CNS strategy and surveillance. [^1][^2][^3]
- Out of scope: M0 disease too extensive for a tolerable radiation plan, which is managed on the extensive-stage pathway; malignant pleural or pericardial effusion (excluded from CONVERT); and relapse after curative-intent therapy, which hands off to the [relapsed SCLC chapter](../relapsed-refractory/evidence.md). [^1][^8]
- Keep the clinical definition separate from trial eligibility. ADRIATIC additionally required ECOG 0–1, no progression after concurrent chemoradiation and medical inoperability for stage I–II disease. LU005 allowed ECOG 0–2. [^5][^15]

## Diagnosis

Confirm SCLC histologically or cytologically. Record pure versus combined histology: ADRIATIC excluded mixed SCLC/NSCLC, so durvalumab evidence does not directly cover combined histology. ESMO advises attention to autoimmune paraneoplastic neurologic syndromes at presentation, which also matters before immunotherapy. [^1][^5]

## Staging and risk classification

- Stage by TNM 8th edition and record stage group, nodal stations and whether the planned volume is radiation-feasible. [^1]
- ADRIATIC stratified by stage I/II versus III and by PCI receipt. Its enrolled population was 87% stage III, 3.6% stage I and 9% stage II, so early-stage applicability is thin. [^3][^5]
- CONVERT capped adverse biochemical factors (raised alkaline phosphatase, low sodium, raised LDH) at one. Record these as prognostic context, not as a treatment-selection rule. [^8]
- Brain metastasis risk differs by stage. ASTRO describes a relatively low brain-metastasis risk and no established PCI survival benefit in stage I, and strongly recommends PCI for stage II–III patients under 70 with ECOG 0–2 who respond to chemoradiation, with shared decision-making for older or frailer patients and those at higher neurocognitive risk. [^2]

## Workup

- History, examination, CBC, chemistry including sodium, LDH and liver tests, and pulmonary function tests before definitive treatment of non-metastatic disease. [^1]
- Contrast CT of chest and abdomen and brain imaging, preferably MRI, for localized disease. ESMO lists FDG-PET as optional for staging but recommended for radiation planning; any PET finding that changes treatment intent needs pathologic confirmation. Add bone scintigraphy if PET was not done. [^1]
- Contemporary trials staged with PET-CT and brain MRI: LU005 required PET-CT, contrast CT and contrast brain MRI before registration, and the Scandinavian 60-Gy trial required both. [^13][^15]
- Surgical candidates (cT1–2N0) need pathologic mediastinal staging before resection. [^1]
- Before durvalumab, confirm these ADRIATIC eligibility items: (1) concurrent (not sequential) platinum-based CRT, with dates, cycles, platinum, RT dose and fractions; (2) restaging showing no progression; (3) brain MRI or CT without brain metastases before study entry (the protocol schedule also placed this scan after CRT and before any PCI); (4) no unresolved grade ≥2 CRT toxicity; (5) exclusions: history of grade ≥2 pneumonitis, autoimmune disease, active infection (TB, HBV, HCV, HIV) and immunosuppressants. Separately, ASTRO recommends MRI restaging after chemoradiation before the PCI decision. [^2][^5]

## Commercial tests

| Test | Specimen and timing | Decision consequence | Limits |
|---|---|---|---|
| Diagnostic histology and immunohistochemistry | Tissue or cell block at diagnosis | Establishes SCLC and identifies combined histology | Combined SCLC/NSCLC was excluded from ADRIATIC. [^1][^5] |
| PD-L1, TMB, NGS or ctDNA | Not required | The durvalumab LS-SCLC indication contains no biomarker requirement. Do not delay CRT or consolidation for a biomarker. | No retrieved LS-SCLC randomized evidence validates a biomarker for selecting or omitting chemoradiation, PCI or durvalumab. [^3][^4] |

## Treatment selection and sequencing

```algorithm
title: Limited-stage SCLC
? Stage and fitness
  - cT1–2N0 after pathologic mediastinal staging, operable
    Lobectomy + nodal dissection -> Adjuvant chemotherapy; add RT if N2 or R1–R2[^1][^2]
  - Stage I–II N0, medically inoperable
    SBRT or conventional RT ± chemotherapy[^2]
  - Stage I–III, fit for concurrent treatment
    Platinum–etoposide x4 + thoracic RT from cycle 1 or 2 {Intergroup 0096}{CONVERT}[^1][^2][^7][^8]
      ? After concurrent CRT
        - No progression, ECOG 0–1
          Durvalumab up to 24 months (on label) {ADRIATIC}[^3][^5]
        - Sequential CRT only
          Durvalumab off label; individualize[^3][^5]
        - Progression
          Restage; see relapsed SCLC chapter[^1][^5]
      ? Response, brain MRI negative
        - Stage II–III
          PCI 25 Gy/10 or MRI surveillance (shared decision) {MAVERICK}[^2][^16][^20]
        - Stage I
          PCI not routine[^2]
? Not supported outside a trial
  - Immunotherapy during CRT
    Concurrent atezolizumab with CRT {LU005}[^15]
```

| Branch point | Decision | Evidence boundary |
|---|---|---|
| cT1–2N0 after pathologic mediastinal staging, operable | Discuss lobectomy with systematic nodal dissection, aiming for R0. Sublobar resection is not recommended. Give adjuvant chemotherapy. Add thoracic RT, preferably concurrent, for unexpected N2 or R1–R2 resection. | ESMO grades surgery III,B. Support is observational: a National Cancer Database series of 954 R0-resected pT1–2N0M0 patients reported 47% 5-year OS, and adjuvant chemotherapy with or without PCI was associated with better survival. No randomized trial establishes surgery over CRT. ADRIATIC did not enroll resected patients. [^1][^2] |
| Stage I–II node-negative, medically inoperable | SBRT or conventionally fractionated RT, with chemotherapy before or after if tolerable | ASTRO recommendation from nonrandomized data. Durvalumab after SBRT is outside the label and ADRIATIC, which required concurrent CRT. [^2][^3][^5] |
| Stage I–III, fit for concurrent treatment | Platinum–etoposide, usually 4 cycles, with thoracic RT starting with cycle 1 or 2 | ASTRO strong recommendation for early RT. Do not delay chemotherapy to make RT start with cycle 1. [^1][^2] |
| No progression after concurrent platinum CRT | Discuss durvalumab 1,500 mg every 4 weeks for up to 24 months | FDA-labeled. ADRIATIC started treatment 1–42 days after CRT and PCI, required ECOG 0–1 and allowed 60–66 Gy daily or 45 Gy twice daily. Durvalumab after other RT schedules (70 Gy daily, 60 Gy or 54 Gy twice daily) or after a longer gap is not directly tested. [^3][^5] |
| Sequential CRT only (no overlap) | Individualize | ADRIATIC excluded sequential CRT and the label specifies concurrent CRT, so durvalumab here is off-label extrapolation. [^3][^5] |
| ECOG 2 | Concurrent CRT can still be discussed | CONVERT admitted ECOG 2 only when due to disease, not comorbidity. LU005 allowed ECOG 0–2 but under 5% enrolled with ECOG 2. ADRIATIC required ECOG 0–1. [^5][^8][^15] |
| Responding stage II–III after CRT, brain MRI negative | Discuss PCI (25 Gy in 10 fractions) versus MRI surveillance. Discuss hippocampal avoidance if PCI is chosen. | PCI survival data predate MRI staging. MAVERICK (congress-only) suggests MRI surveillance alone is reasonable, pending final OS. Durvalumab benefit was consistent with or without PCI in exploratory ADRIATIC subgroups. [^2][^6][^16][^20] |
| Stage I after definitive treatment | PCI not routinely recommended; shared decision | ASTRO conditional recommendation against routine PCI in stage I. [^2] |
| Older age, frailty, neurocognitive risk | Shared PCI-versus-MRI decision | ASTRO and ESMO both frame this as shared decision-making. [^1][^2] |
| Progression during or after CRT, or on durvalumab | Restage including brain MRI and move to the [relapsed SCLC chapter](../relapsed-refractory/evidence.md) | ADRIATIC excluded progression on CRT. See relapse handoff below. [^1][^5] |
| Concurrent immunotherapy with CRT | Not recommended outside trials | LU005: concurrent plus adjuvant atezolizumab did not improve OS. KEYLYNK-013 (concurrent pembrolizumab) has no reported results. [^15][^25] |

## Approved drugs and regimens

| Regimen | Dose and schedule | Duration, status and constraints |
|---|---|---|
| Cisplatin–etoposide | Cisplatin 75 mg/m² IV day 1 plus etoposide 100 mg/m² IV days 1–3 every 21 days (CONVERT, Scandinavian trial). Split option: cisplatin 25 mg/m² plus etoposide 100 mg/m² days 1–3. ESMO dose ranges: cisplatin 60–80 mg/m², etoposide 100–120 mg/m², avoiding reductions in cycles 1–2. | Usually 4 cycles; ADRIATIC barred more than 4. Etoposide is FDA-labeled first-line for SCLC in combination; the cisplatin label does not list SCLC. Cisplatin is dose-limited by cumulative nephrotoxicity and causes ototoxicity, so hydrate and check renal function and hearing. [^1][^5][^8][^12][^27][^28] |
| Carboplatin–etoposide | Carboplatin AUC 5–6 (Calvert formula) day 1 plus etoposide 100 mg/m² days 1–3 every 21 days (Scandinavian trial) | Off-label platinum use; ESMO lists it as an alternative when cisplatin is unsuitable. In ADRIATIC, 34% received carboplatin, with an exploratory OS HR of 0.56 for durvalumab in that subgroup. [^1][^3][^6][^12][^29] |
| Thoracic RT, reference | 45 Gy in 30 fractions of 1.5 Gy twice daily, at least 6 hours apart, over 3 weeks | ASTRO reference schedule. Start with cycle 1 or 2. [^2][^7] |
| Thoracic RT, once daily | 60–70 Gy once daily (CONVERT 66 Gy/33; CALGB 70 Gy/35) | ASTRO-acceptable alternative. Once-daily was not superior in two phase III trials, and neither was an equivalence trial. [^2][^8][^10] |
| Thoracic RT, high-dose twice daily | 60 Gy/40 twice daily (Scandinavian phase II); 54 Gy SIB/30 twice daily (Chinese phase III, age ≤70) | Single-trial positive results. Not ADRIATIC-specified schedules. Discuss with radiation oncology as evidence-emerging options. [^12][^13][^14] |
| Durvalumab consolidation | 1,500 mg IV every 4 weeks at ≥30 kg; 20 mg/kg every 4 weeks below 30 kg. 60-minute infusion through a 0.2–0.22 µm in-line filter. | FDA indication: adult LS-SCLC not progressed after concurrent platinum-based CRT. Continue until progression, unacceptable toxicity or a maximum of 24 months. No dose reductions. ADRIATIC required body weight >30 kg. [^3][^5] |
| PCI | 25 Gy in 10 daily fractions | Standard dose per ESMO and ASTRO. In ADRIATIC, PCI had to be completed 1–42 days before the first durvalumab dose. [^1][^2][^5] |

The lurbinectedin monotherapy accelerated approval was withdrawn on 30 September 2026. It is not a current FDA option for relapse after LS-SCLC treatment. [^30]

## Counseling, toxicity, and monitoring

- Durvalumab after CRT, ADRIATIC: median OS 55.9 months versus 33.4 months with placebo (HR 0.73; label 95% CI 0.57–0.93). Median PFS 16.6 versus 9.2 months (HR 0.76; label 95% CI 0.61–0.95). The NEJM report used alpha-adjusted intervals (98.321% CI 0.54–0.98 for OS; 97.195% CI 0.59–0.98 for PFS). Medians are measured from randomization after CRT, in patients without progression. [^3][^4]
- Concurrent CRT is the curative backbone. In CONVERT, median OS was 30 months with 45 Gy twice daily versus 25 months with 66 Gy once daily. Discuss early esophagitis, neutropenia and long-term swallowing and pulmonary effects. [^8][^9]

| Treatment | Source-reported toxicity, with comparator | Counseling |
|---|---|---|
| Concurrent cisplatin–etoposide with RT (CONVERT) | Grade 3 esophagitis 18% with twice-daily versus 19% with once-daily RT. Grade 3–4 neutropenia 74% versus 65%; grade 4 neutropenia 49% versus 38%. Late grade 3 esophagitis in 7 once-daily patients (4 with stricture or fistula) versus none twice daily at about 6.5 years. | Painful swallowing, inability to drink, fever or breathlessness needs prompt contact. Hearing, kidney and nerve effects from cisplatin can persist. [^8][^9][^28] |
| Durvalumab (ADRIATIC label, 262 versus 265) | Pneumonitis, all versus placebo. Grouped term (Table 11; pneumonitis, immune-mediated lung disease, ILD, radiation pneumonitis and lung radiation fibrosis): any grade 38% versus 30%, grade 3–4 3.1% versus 2.6%. §5.1 pneumonitis (including radiation pneumonitis, CRT within 42 days): 14% (37/262) versus 6% (16/265); of the 37 durvalumab cases, 49% stopped permanently and all needed systemic corticosteroids. Endocrine and skin: hypothyroidism 17% versus 4.9%, hyperthyroidism 12% versus 1.9%, rash 18% versus 11%. Overall (NEJM): grade 3–4 AEs 24.4% versus 24.2%; stopped for AEs 16.4% versus 10.6% (label 16%, 9% for pneumonitis); fatal AEs 2.7% versus 1.9%. | New cough or breathlessness, diarrhea, jaundice, rash, palpitations, thirst or marked fatigue needs prompt assessment. Endocrine effects may be permanent. Use effective contraception and avoid breastfeeding during treatment and for 3 months after the last dose. [^3][^4] |
| PCI versus hippocampal-avoidance PCI (NRG-CC003) | Grade ≥3 toxicity 31.4% with standard PCI versus 30.7% with HA-PCI | Fatigue, hair loss and memory or thinking changes. [^18] |
| MRI surveillance alone versus MRI plus PCI (MAVERICK, congress-only) | Grade 3–5 adverse events 0.8% versus 7.9% (secondary coverage; one report labels these treatment-related) | Surveillance requires reliable MRI access and prompt treatment of detected metastases. [^20] |
| Concurrent atezolizumab with CRT (LU005, negative) | Grade 3–4 immune-related AEs 17.8% versus 6.6% with CRT alone. Grade 5 AEs 9.1% versus 1.6%; reporting windows differed by arm (90 versus 30 days after treatment). | Not a standard regimen. [^15] |

### On-treatment monitoring

| Phase | Checks | Hold and escalation |
|---|---|---|
| Platinum–etoposide with RT | CBC, creatinine, electrolytes and liver tests before each cycle. Monitor hearing, neuropathy, hydration, swallowing and weight during RT. | Cisplatin renal toxicity first appears in the second week after a dose. Use the treating protocol's count and organ-function rules. Keep RT continuous where safe. [^1][^28] |
| Durvalumab | Liver enzymes, creatinine and thyroid function at baseline and periodically. Symptom review before each dose; chest imaging for new respiratory symptoms. | Grade 2 pneumonitis: withhold and resume only after improvement to grade 0–1 on a corticosteroid taper. Grade 3–4 pneumonitis or grade 2–4 myocarditis: permanently discontinue. Permanently discontinue if no resolution within 12 weeks or prednisone cannot be tapered to 10 mg/day or less. No dose reduction. [^3] |
| CNS | Brain MRI after CRT and before PCI (ASTRO). Without PCI, follow the MRI schedule under Surveillance. | New headache, focal deficit, seizure or confusion needs urgent imaging. [^1][^2][^5] |

## Surveillance and treatment de-escalation

| Phase | Schedule | Notes |
|---|---|---|
| After curative-intent treatment | CT every 3–6 months for 2 years, then less often | ESMO V,C. Trial imaging (ADRIATIC every 8 weeks for 72 weeks, then every 12 weeks to 96 weeks) was a study schedule, not a guideline. [^1][^3] |
| No PCI | Brain MRI every 3 months in year 1, then every 6 months | ESMO II,C. MAVERICK used MRI every 3 months in year 1 and every 6 months in year 2. [^1][^20] |
| Long term | Consider annual low-dose CT after regular follow-up ends | ESMO cites an increased relative risk of second primaries, including NSCLC. ESMO V,C. [^1] |
| Durvalumab stopping | Stop at 24 months, or earlier for progression or unacceptable toxicity | No retrieved evidence supports extending beyond 24 months or biomarker-guided early stopping. [^3][^4] |

Relapse handoff: restage with CT and brain MRI and confirm relapse pathologically when that would change management. Record the date of the last platinum dose and the last durvalumab dose separately. ESMO defines platinum sensitivity as a treatment-free interval of 3 months or more, resistance as under 3 months, and refractory disease as no response or progression on first-line chemotherapy. That definition predates consolidation immunotherapy and does not say how consolidation durvalumab is counted. Hand off to the [relapsed SCLC chapter](../relapsed-refractory/evidence.md). [^1][^30]

## Landmark evidence

<!-- .cross_trial -->
| Trial | Population and N | Intervention and planned duration | Comparator | Primary endpoint and outcomes (95% CI unless stated) | Takeaway and applicability limit |
|---|---|---|---|---|---|
| Intergroup 0096 (NEJM 1999) | 417 LS-SCLC | 4 cycles cisplatin–etoposide every 21 days plus 45 Gy twice daily over 3 weeks from cycle 1 | Same chemotherapy plus 45 Gy once daily over 5 weeks | Survival. Median 23 versus 19 months; 5-year 26% versus 16% (log-rank P=0.04). Grade 3 esophagitis 27% versus 11%. | Established 45 Gy twice daily. The once-daily control dose was low by modern standards, and techniques are dated. [^7] |
| CONVERT (Lancet Oncol 2017; 2024 update) | 547 randomized, 543 analyzed; ECOG 0–1 or disease-related ECOG 2 | 66 Gy/33 once daily with 4–6 cycles cisplatin–etoposide (number fixed per centre); RT from day 22 | 45 Gy/30 twice daily with the same chemotherapy | OS, superiority. Median 25 versus 30 months; HR 1.18 (0.95–1.45). At 81 months, HR 1.13 (0.92–1.38). | Once-daily was not superior, and equivalence was not tested. Late severe esophagitis occurred only with once-daily treatment. [^8][^9] |
| CALGB 30610/RTOG 0538 (JCO 2023) | 638 in the two continuing arms; node-positive LS-SCLC, no contralateral hilar or supraclavicular nodes, ECOG 0–2 (eligibility per 2026 report Methods); accrual 2008–2019 | 70 Gy/35 once daily from chemotherapy cycle 1 or 2 of 4 | 45 Gy twice daily | OS. HR 0.94 (0.76–1.17). Median 30.1 versus 28.5 months; 5-year 32% versus 29%. Severe AEs similar. | Supports 70 Gy once daily as an alternative, not as superior. The 61.2-Gy concomitant-boost arm (n=93) closed at interim toxicity review; mature median OS 32.3 months (2026 report) without a powered comparison. Outcome figures for the 70 Gy and 45 Gy arms are from the 2023 report only. [^10][^11] |
| Scandinavian phase II (Lancet Oncol 2021; JTO 2025) | 170 randomized; ECOG 0–2; PET-CT and MRI staged | 60 Gy/40 twice daily, starting 20–28 days after chemotherapy course 1, with 4 cycles platinum–etoposide | 45 Gy/30 twice daily | 2-year OS 74.2% versus 48.1% (OR 3.09, 1.62–5.89). Final median OS 43.5 versus 22.5 months, HR 0.68 (0.48–0.98). Grade 3–4 esophagitis 21% versus 18%. | Randomized phase II, open label. Hypothesis-strengthening, not definitive. [^12][^13] |
| Chinese phase III (Lancet Respir Med 2024) | 224; age 18–70; ECOG 0–1 | 54 Gy SIB to gross tumor in 30 twice-daily fractions, starting 0–42 days after chemotherapy course 1 | 45 Gy/30 twice daily | OS. Median 60.7 versus 39.5 months, HR 0.55 (0.37–0.72). Grade 3–4 esophagitis 13% versus 12%; pneumonitis 5% versus 6%. | Stopped early for benefit (which can overestimate effect). Single country, age limit 70, pre-immunotherapy. [^14] |
| ADRIATIC (NEJM 2024; label) | 730 randomized, 530 in the durvalumab-versus-placebo comparison; stage I–III, no progression after concurrent CRT; ECOG 0–1 | Durvalumab 1,500 mg every 4 weeks for up to 24 months | Placebo, same schedule | Dual primary OS and BICR PFS. OS HR 0.73 (label 95% CI 0.57–0.93; NEJM 98.321% CI 0.54–0.98). PFS HR 0.76 (label 95% CI 0.61–0.95; NEJM 97.195% CI 0.59–0.98). Median OS 55.9 versus 33.4 months; median PFS 16.6 versus 9.2 months. Cutoff 15 January 2024. | New standard after concurrent CRT. 200 durvalumab–tremelimumab patients are not part of this comparison. Not tested after surgery, SBRT or sequential CRT. [^3][^4] |
| ADRIATIC subgroups (JTO 2026, exploratory) | 264 versus 266 | As above | Placebo | OS HR: PCI 0.75 (0.52–1.07); no PCI 0.71 (0.51–0.99); cisplatin 0.82 (0.61–1.10); carboplatin 0.56 (0.35–0.89); once daily 0.72 (0.55–0.96); twice daily 0.68 (0.40–1.14). No significant interactions. | Benefit was consistent across subgroups. Exploratory, and individual subgroups are underpowered. [^6] |
| NRG/Alliance LU005 (JCO 2026) | 544; ECOG 0–2; registered after 1 chemotherapy cycle | CRT plus concurrent and adjuvant atezolizumab 1,200 mg every 3 weeks, up to 1 year (maximum 17 cycles) | CRT alone | OS. Median 31.1 versus 36.1 months, HR 1.03 (0.80–1.32). PFS HR 0.98 (0.79–1.22). Crossed the inefficacy boundary. | Negative. Concurrent immunotherapy with CRT is not a substitute for post-CRT consolidation. Twice-daily RT and PCI associations are exploratory. [^15] |
| PCI meta-analysis (NEJM 1999) | 987 in complete remission, 7 trials | PCI, various doses | No PCI | Survival. Relative risk of death 0.84 (0.73–0.97); 3-year OS 20.7% versus 15.3%. Brain metastasis RR 0.46. | Pre-MRI era. Foundation for PCI in responders. [^16] |
| Japanese ES-SCLC trial (Lancet Oncol 2017) | 224 extensive-stage, MRI-negative responders | PCI 25 Gy/10 plus MRI surveillance | MRI surveillance | OS. Median 11.6 versus 13.7 months, HR 1.27 (0.96–1.68); stopped for futility | Extensive stage only. Raised the MRI-era question; not LS-SCLC evidence. [^17] |
| NRG-CC003 (JCO 2025) | 393; LS or ES, chemotherapy responders, MRI-negative, Zubrod 0–2 | Hippocampal-avoidance PCI 25 Gy/10 | Standard PCI 25 Gy/10 | 12-month intracranial relapse 14.7% versus 14.8% (non-inferior). 6-month delayed-recall failure 25.5% versus 30.0%, P=0.28 (primary, not met). Any-test cognitive failure adjusted HR 0.78 (0.61–0.99, secondary). | HA preserved intracranial control. Its cognitive benefit rests on a secondary endpoint. [^18] |
| PREMER (JCO 2021) | 150; 71.3% limited disease | HA-PCI 25 Gy/10 | Standard PCI | Delayed free recall decline at 3 months 5.8% versus 23.5% (OR 5, 1.57–15.86) | Smaller trial with a positive primary memory endpoint. ESMO cites a Dutch phase III trial without a memory difference. [^1][^19] |
| MAVERICK S1827 (WCLC 2026, congress-only) | 304; 68% limited stage; MRI-negative after initial therapy | MRI surveillance alone | MRI plus PCI 25 Gy/10 | Cognitive failure-free survival HR 0.60 (90% CI 0.46–0.78). Preliminary OS HR 0.90 (90% CI 0.67–1.20) at 128 of 190 planned deaths. Brain metastasis-free survival HR 1.25 (90% CI 0.95–1.66). | Suggests MRI surveillance alone is reasonable, pending final OS. The registered primary endpoint is OS, while conference coverage presents cognitive failure-free survival as primary; OS non-inferiority is not yet shown. Not peer-reviewed; figures from secondary coverage. [^20][^21][^22] |

DOR is not applicable: these are curative-intent or consolidation trials with OS/PFS or cognitive endpoints. It was not reported in the retrieved sources and is not substituted with PFS. [^4][^8][^15]

### Eligibility and analyzed subsets

- ADRIATIC: protocol v5.0 (10 January 2023) is the only version retrieved. Enrollment began in September 2018, so earlier versions governed most enrollment. Per §2.1.3, the Version 4 amendment made OS a dual primary endpoint with PFS and raised the sample size from 600 to about 724. Inclusion under v5.0: stage I–III (stage I–II medically inoperable); ECOG 0–1; 4 cycles of platinum plus IV etoposide (3 permitted with disease control); 60–66 Gy daily or 45 Gy twice daily, starting by end of cycle 2 (the protocol encouraged, but did not require, mean lung dose <20 Gy and/or V20 <35% and heart V50 <25%); CR, PR or SD; CRT and optional PCI completed 1–42 days before the first dose; weight >30 kg. Exclusions: mixed histology, grade ≥2 pneumonitis history, autoimmune disease, unresolved grade ≥2 CRT toxicity, brain metastases, sequential CRT, more than 4 chemotherapy cycles, prior immunotherapy. The label describes "4 cycles" while the protocol permitted 3; 88% actually received 4. Efficacy analysis set 264 versus 266; safety set 262 versus 265. [^3][^4][^5]
- CONVERT: protocol V3 (10 June 2008) with only administrative amendments, matching the 2008–2013 enrollment. Exclusions included malignant effusions, FEV1 ≤1 L or ≤40% predicted, and TLCO ≤40%. 543 of 547 were analyzed after 4 case-report forms were not returned. [^8][^31]
- LU005: the protocol document was not retrieved. Eligibility is taken from the publication (Tx/T1–4, N0–3, M0; ECOG 0–2; PET-CT, contrast CT and brain MRI). Randomization came before CRT completion, unlike ADRIATIC. [^15]
- CALGB 30610: only the abstract was readable for the 2023 primary report (journal full text not in the PMC open subset). Eligibility (node-positive, no contralateral hilar or supraclavicular nodes, ECOG 0–2) comes from the 2026 61.2-Gy report Methods. Protocol version mapping is unverified. [^10][^11]
- Scandinavian and Chinese RT trials: abstracts only. Protocols and full eligibility not retrieved. [^12][^13][^14]
- MAVERICK: eligibility from registry and secondary coverage only. The registry lists OS as the primary outcome, which differs from the conference framing; the discrepancy is preserved. The conference abstract was not retrieved. [^20][^21][^22]

## Upcoming research

| Program | Question | Status |
|---|---|---|
| MAVERICK S1827, NCT04155034 | MRI surveillance with versus without PCI | Primary completion March 2026. Congress-only results; final OS analysis pending. [^20][^22] |
| PRIMALung (EORTC), NCT04790253 | PCI then MRI versus MRI active surveillance; OS primary | Recruiting; estimated primary completion April 2028. [^23] |
| NCT04829708 (China) | PCI versus MRI surveillance after response to CRT in LS-SCLC; OS non-inferiority | Protocol published 2026. Registry last updated 2021, so status needs confirmation. [^24] |
| KEYLYNK-013, NCT04624204 | CRT plus pembrolizumab, then pembrolizumab with or without olaparib, versus CRT plus placebo | Active, not recruiting. Estimated primary completion October 2027. No results retrieved. [^25] |
| DeLLphi-306, NCT06117774 | Tarlatamab versus placebo after CRT; PFS and OS primary | Enrolled 404; active, not recruiting. The registry arms describe tarlatamab versus placebo after chemoradiotherapy; how results apply to patients eligible for durvalumab must be judged from the published eligibility. [^26] |

## Epic phrase

See paired [clinic phrase](dotphrase.md).

## Guideline references

- ESMO 2021 SCLC guideline: staging, surgery, chemotherapy, PCI and follow-up. Its systemic-therapy content predates ADRIATIC. [^1]
- ASTRO 2020 SCLC radiation guideline: thoracic RT dose and timing, SBRT, PCI. [^2]
- Current US durvalumab prescribing information (November 2026) governs indication and prescribing statements. [^3]
- NCCN SCLC v1.2027 (07/01/26) was supplied by the coordinator, but its printed license notice prohibits use with AI or LLM tools. It was not used, and NCCN reconciliation is not done; it awaits the owner's decision. No NCCN recommendation or category appears on this page.

## Sources

1. [Dingemans AC et al. Small-cell lung cancer: ESMO Clinical Practice Guidelines. Ann Oncol 2021. PMC9464246](https://pmc.ncbi.nlm.nih.gov/articles/PMC9464246/). Staging and risk assessment; limited-stage treatment (surgery, chemotherapy, RT, PCI); second-line (TFI definitions); follow-up; recommendation lists. Full text (NIH manuscript). Accessed 2026-12-13.
2. [Simone CB 2nd et al. Radiation Therapy for Small Cell Lung Cancer: An ASTRO Clinical Practice Guideline. Pract Radiat Oncol 2020. PMC10915746](https://pmc.ncbi.nlm.nih.gov/articles/PMC10915746/). Executive summary; KQ1 (dose, timing), KQ2 (SBRT), KQ3 (PCI); recommendation tables. Full text (NIH manuscript). Accessed 2026-12-13.
3. [IMFINZI (durvalumab) US prescribing information, DailyMed setid 8baba4ea-2855-42fa-9bd9-5a7548d4cec3, published Nov 27, 2026](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3). §1.2 indication; §2 dosing table and Table 4; §2.4 administration; §5.1 immune-mediated pneumonitis; §6.1 ADRIATIC and Table 11; §8.1–8.3; §14 ADRIATIC and Table 33. Full SPL. Accessed 2026-12-13.
4. [Cheng Y et al. Durvalumab after Chemoradiotherapy in Limited-Stage Small-Cell Lung Cancer. N Engl J Med 2024;391:1313-27. PMID 39268857](https://pubmed.ncbi.nlm.nih.gov/39268857/). Abstract only; full text and supplement access-limited. Accessed 2026-12-13.
5. [ADRIATIC Clinical Study Protocol v5.0, 10 January 2023 (ClinicalTrials.gov NCT03703297 document)](https://cdn.clinicaltrials.gov/large-docs/97/NCT03703297/Prot_003.pdf). §5.1 inclusion and §5.2 exclusion, pages 56–61; amendment summary. Full PDF. Accessed 2026-12-13.
6. [Senan S et al. Durvalumab Consolidation in LS-SCLC: Outcomes by Prior cCRT and PCI in ADRIATIC. J Thorac Oncol 2026;21:103703. PMID 41921748](https://pubmed.ncbi.nlm.nih.gov/41921748/). Abstract only. Accessed 2026-12-13.
7. [Turrisi AT et al. Twice-daily compared with once-daily thoracic radiotherapy in limited SCLC (Intergroup 0096). N Engl J Med 1999;340:265-71. PMID 9920950](https://pubmed.ncbi.nlm.nih.gov/9920950/). Abstract only. Accessed 2026-12-13.
8. [Faivre-Finn C et al. CONVERT. Lancet Oncol 2017;18:1116-25. PMC5555437](https://pmc.ncbi.nlm.nih.gov/articles/PMC5555437/). Methods (participants, procedures), Results, Tables (acute and late toxicity). Full text. Accessed 2026-12-13.
9. [Walls GM et al. Long-term outcomes, CONVERT. Int J Radiat Oncol Biol Phys 2024;119:1386-90. PMID 38521132](https://pubmed.ncbi.nlm.nih.gov/38521132/). Abstract only. Accessed 2026-12-13.
10. [Bogart J et al. High-Dose Once-Daily Thoracic RT in LS-SCLC: CALGB 30610/RTOG 0538. J Clin Oncol 2023;41:2394-2402. PMID 36623230](https://pubmed.ncbi.nlm.nih.gov/36623230/). Abstract; PMC record PMC10150922 returned front matter only. Accessed 2026-12-13.
11. [Bogart JA et al. Mature Outcomes of 61.2 Gy Concomitant Boost TRT: CALGB 30610/RTOG 0538. Int J Radiat Oncol Biol Phys 2026. PMC13263870](https://pmc.ncbi.nlm.nih.gov/articles/PMC13263870/). Abstract, Methods, Results. Full text (NIH manuscript). Accessed 2026-12-13.
12. [Grønberg BH et al. High-dose versus standard-dose twice-daily thoracic RT in LS-SCLC: phase 2. Lancet Oncol 2021;22:321-31. PMID 33662285](https://pubmed.ncbi.nlm.nih.gov/33662285/). Abstract only. Accessed 2026-12-13.
13. [Grønberg BH et al. Final survival, long-term toxicity and relapse patterns. J Thorac Oncol 2025;20:1108-19. PMID 40258573](https://pubmed.ncbi.nlm.nih.gov/40258573/). Abstract only. Accessed 2026-12-13.
14. [Yu J et al. High-dose hyperfractionated SIB RT versus standard-dose RT for LS-SCLC in China: phase 3. Lancet Respir Med 2024;12:799-809. PMID 39146944](https://pubmed.ncbi.nlm.nih.gov/39146944/). Abstract only. Accessed 2026-12-13.
15. [Higgins KA et al. Chemoradiation ± Atezolizumab in LS-SCLC: NRG Oncology/Alliance LU005. J Clin Oncol 2026. PMC12874332](https://pmc.ncbi.nlm.nih.gov/articles/PMC12874332/). Methods, Results, Table 1, Table 3, Appendix statistical methods. Full text (NIH manuscript). Accessed 2026-12-13.
16. [Aupérin A et al. PCI for SCLC in complete remission (meta-analysis). N Engl J Med 1999;341:476-84. PMID 10441603](https://pubmed.ncbi.nlm.nih.gov/10441603/). Abstract only. Accessed 2026-12-13.
17. [Takahashi T et al. PCI versus observation in extensive-disease SCLC. Lancet Oncol 2017;18:663-71. PMID 28343976](https://pubmed.ncbi.nlm.nih.gov/28343976/). Abstract only. Accessed 2026-12-13.
18. [Gondi V et al. Hippocampal Avoidance During PCI for SCLC: NRG-CC003. J Clin Oncol 2025. PMC12342643](https://pmc.ncbi.nlm.nih.gov/articles/PMC12342643/). Methods (eligibility, endpoints), Results. Full text (NIH manuscript). Accessed 2026-12-13.
19. [Rodríguez de Dios N et al. PREMER phase III. J Clin Oncol 2021;39:3118-27. PMID 34379442](https://pubmed.ncbi.nlm.nih.gov/34379442/). Abstract only. Accessed 2026-12-13.
20. [ASCO Post. MAVERICK trial supports brain MRI surveillance alone (WCLC 2026 abstract PL02.01), September 2026](https://ascopost.com/articles/2026/09-september/maverick-trial-supports-brain-mri-surveillance-alone-as-standard-of-care-for-sclc/). Secondary news coverage; the primary abstract was not retrieved. Accessed 2026-12-13.
21. [SWOG news release via EurekAlert, 14 September 2026](https://www.eurekalert.org/news-releases/1143955). Sponsor release; source for the 68% limited-stage proportion and endpoint definition. Accessed 2026-12-13.
22. [S1827 MAVERICK registry, NCT04155034](https://clinicaltrials.gov/study/NCT04155034). API v2 status, arms and outcomes; last update 2026-06-11. Accessed 2026-12-13.
23. [PRIMALung registry, NCT04790253](https://clinicaltrials.gov/study/NCT04790253). API v2 status and arms; last update 2026-11-27. Accessed 2026-12-13.
24. [Wei Z et al. PCI versus active MRI surveillance for LS-SCLC: phase III protocol. Respir Res 2026. PMC13589365; registry NCT04829708](https://pmc.ncbi.nlm.nih.gov/articles/PMC13589365/). Abstract and Methods. Full text. Accessed 2026-12-13.
25. [KEYLYNK-013 registry, NCT04624204](https://clinicaltrials.gov/study/NCT04624204). API v2 status and arms; last update 2026-09-24; no posted results. Accessed 2026-12-13.
26. [DeLLphi-306 registry, NCT06117774](https://clinicaltrials.gov/study/NCT06117774). API v2 status, arms and outcomes; last update 2026-04-29. Accessed 2026-12-13.
27. [Etoposide Injection USP (Accord) US label, DailyMed setid 4f850eb2-3542-43a0-90e8-bb37fa05cf15, published Nov 11, 2026](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4f850eb2-3542-43a0-90e8-bb37fa05cf15). Indications and Usage. Full SPL. Accessed 2026-12-13.
28. [Cisplatin Injection (Hikma) US label, DailyMed setid 76aea034-6d58-4390-a164-36aa09c1f101, published Nov 20, 2025](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=76aea034-6d58-4390-a164-36aa09c1f101). Indications; Adverse Reactions (nephrotoxicity, ototoxicity). Full SPL. Accessed 2026-12-13.
29. [Carboplatin Injection (Accord) US label, DailyMed setid 48aa7ef3-9f44-2a08-e054-00144ff88e88, published Nov 09, 2026](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=48aa7ef3-9f44-2a08-e054-00144ff88e88). Indications; Dosage (Calvert formula). Full SPL. Accessed 2026-12-13.
30. [FDA. Withdrawn cancer accelerated approvals](https://www.fda.gov/drugs/cancer-approvals/withdrawn-cancer-accelerated-approvals). Zepzelca row: withdrawal 9/30/2026. Accessed 2026-12-13.
31. [Faivre-Finn C et al. Protocol for the CONVERT trial. BMJ Open 2016. PMC4735219](https://pmc.ncbi.nlm.nih.gov/articles/PMC4735219/). Eligibility, interventions, protocol version statement (V3, 10 June 2008). Full text. Accessed 2026-12-13.

## Changelog

- 2026-12-14: Status line replaced in two passes after independent approval; the corrected line names separate AI review agents (not human sign-off), the approval date and the open-finding state, and points to where source-access limits are stated; review-status items in the source-audit limitations updated to the approved state; the relapse handoffs (lines 14 and 103, and the progression row at line 56) now link to the promoted relapsed SCLC chapter instead of reading "(pending)" or naming it without a link. No clinical content changed.
- 2026-12-13: Journal-editor presentation edits at hash 0eee6600 (durvalumab toxicity cell restructured, CNS monitoring row points to Surveillance, ADRIATIC PFS CIs and medians in landmark row, Workup checklist, dotphrase TFI attribution). No numbers or attributions changed; clinical review dates unchanged.
- 2026-12-13: Author resolution of 10 minor disease-specialist findings at hash af6671d7. Pneumonitis definitions, CI attribution, ADRIATIC Version 4 amendment, brain-imaging attribution, ASTRO PCI population, MAVERICK endpoint framing, CALGB eligibility, DeLLphi-306 note, NEJM placebo comparators and protocol-encouraged dosimetry. Held pending re-review of the new hash.
- 2026-12-13: Re-authored from primary sources (execution claude-author-lssclc-20261213). Added the disease-state definition, RT fractionation evidence (CALGB, Scandinavian 60 Gy, Chinese 54 Gy), ADRIATIC label and protocol detail with subgroups, LU005, MAVERICK (congress-only), HA-PCI trials and the relapse handoff. Removed unverified earlier-draft content. NCCN not used because of a license restriction. Held pending independent review.
- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table; no clinical content changed. Revised after independent specialist and editor review to restore qualifiers (pathologic staging and RT for N2 or R1–R2 added). Independent review pending.
