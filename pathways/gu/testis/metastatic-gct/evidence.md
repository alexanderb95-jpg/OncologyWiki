# Testis → Metastatic germ-cell tumor

Last reviewed: 2026-10-21
Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor. Earlier scope: 2026-10-21 diagnostic/staging/workup, testing and practical-prescribing additions; prior audited trial readouts retained.
Next review: 2027-01-19
Owner: GU clinic
Purpose: Decision support for stage IIC/III or systemic germ-cell tumor requiring first-line chemotherapy
Status: current — treatment is IGCCCG-directed and should be coordinated by an experienced germ-cell tumor team

## Diagnosis

#### Disease-state definition

| Population | Definition | Boundary |
|---|---|---|
| Metastatic seminoma or NSGCT | Use prechemotherapy AFP, hCG, LDH, primary site, and nonpulmonary visceral metastases for IGCCCG classification[^1][^2]. | Do not use pre-orchiectomy markers alone[^1][^5]. |
| Good-risk NSGCT | Testis/retroperitoneal primary, no nonpulmonary visceral metastases, and AFP/hCG/LDH below IGCCCG intermediate thresholds[^1]. | Stage IIA/B marker-negative low-volume disease follows a separate RPLND/radiotherapy/chemotherapy decision pathway[^5]. |
| Intermediate-/poor-risk NSGCT or intermediate-risk seminoma | Match exact IGCCCG group and organ burden[^1][^2]. | No poor-prognosis IGCCCG seminoma category exists[^2]. |

## Staging and risk classification

Anatomic stage uses TNM plus the post-orchiectomy/prechemotherapy serum-marker S category; EAU 2026 uses UICC ninth edition (2025). Do not substitute stage alone for the IGCCCG group used to select systemic treatment. [^11]

| IGCCCG group | Criteria immediately before chemotherapy |
|---|---|
| Good-risk NSGCT | Testis/retroperitoneal primary, no nonpulmonary visceral metastases, AFP <1,000 ng/mL, hCG <5,000 IU/L and LDH <1.5×ULN; all required. [^11] |
| Intermediate-risk NSGCT | Testis/retroperitoneal primary and no nonpulmonary visceral metastases, with AFP 1,000–10,000 ng/mL, hCG 5,000–50,000 IU/L or LDH 1.5–10×ULN. [^11] |
| Poor-risk NSGCT | Any mediastinal primary, nonpulmonary visceral metastasis, AFP >10,000 ng/mL, hCG >50,000 IU/L or LDH >10×ULN. [^11] |
| Seminoma | AFP must be normal. Good risk: no nonpulmonary visceral metastases; intermediate risk: such metastases present. No poor-risk category. [^11] |

Assign the highest-risk feature; intermediate risk requires that no poor-risk criterion is present.[^11]

## Workup

| Investigation | Timing / decision affected |
|---|---|
| Histology, testicular examination and ultrasound | Confirm seminoma versus NSGCT/mixed histology; significant AFP elevation with reported seminoma requires review for a nonseminomatous component. Bilateral ultrasound assesses the primary/contralateral testis. [^12] |
| AFP, hCG and LDH | Before and after orchiectomy, accounting for half-lives (AFP 5–7 days; hCG 1–3 days), and immediately before chemotherapy for IGCCCG assignment. Normal markers do not exclude disease or teratoma. [^12][^11] |
| Staging imaging | Contrast CT chest/abdomen/pelvis; abdominal/pelvic MRI if CT contrast is unsuitable. Brain MRI for neurologic symptoms, multiple lung metastases, high hCG or poor-risk disease. Do not use routine PET or bone scan for initial staging. [^12] |
| Treatment fitness and fertility | Before chemotherapy: CBC, electrolytes/renal function, liver tests, calcium/magnesium; hearing/neuropathy review and baseline pulmonary assessment including DLCO if bleomycin planned. Discuss sperm banking before treatment. [^13][^12] |

## Commercial tests

| Assay / clinical question | Use in this setting | Evidence and limits |
|---|---|---|
| Standard serum AFP, hCG and LDH assays | Diagnosis, stage/risk assessment and response/relapse evaluation; document laboratory units, ULN and marker trajectory. [^12][^11] | No branded commercial panel is required by the cited EAU pathway. Marker-negative disease and teratoma remain possible; investigate a discordant or stable borderline result before escalation. [^12][^11] |
| miR-371a-3p / commercial miRNA testing | Promising detection of viable seminoma and nonseminomatous GCT; use within validation/research pathways rather than to independently omit established imaging, chemotherapy or residual-mass surgery. [^12] | EAU identifies unresolved laboratory standardization, availability and prognostic validation; teratoma does not express this marker. A negative result cannot exclude teratoma. [^12] |

## Treatment selection and sequencing

```algorithm
title: Metastatic testicular germ cell tumor, first line
IGCCCG risk from prechemotherapy AFP, hCG, LDH and sites[^1][^2]
  ? IGCCCG group
    - Good-risk seminoma or NSGCT
      - Bleomycin usable
        BEP × 3, fixed course {EORTC/MRC}[^3][^5]
      - Bleomycin contraindicated
        EP × 4[^5]
    - Intermediate-risk seminoma or intermediate/poor-risk NSGCT
      - Bleomycin usable
        BEP × 4[^1][^5]
          ? Poor-risk NSGCT: marker decline after BEP cycle 1
            - Favorable decline
              Complete BEP × 4[^4]
            - Unfavorable decline
              Germ-cell center; consider marker-directed intensification (OS not significant) {GETUG-13}[^4]
      - Bleomycin contraindicated
        VIP × 4 + primary G-CSF, expert center[^5]
After chemotherapy: response assessment -> Residual-mass management[^3][^5]
```

| Clinical context | Option | Key inclusion | Typical course |
|---|---|---|---|
| Good-risk seminoma or NSGCT | BEP ×3, a fixed three-cycle course (standard 21-day cycles; approximately 9 weeks including recovery)[^3][^5] | Cisplatin-based first-line treatment[^3][^5]. | Three cycles[^3]. |
| Good-risk disease with bleomycin contraindication | EP ×4[^5] | Bleomycin cannot be used[^5]. | Four cycles[^5]. |
| Intermediate-risk seminoma or intermediate-/poor-risk NSGCT | BEP ×4[^1][^5] | IGCCCG risk group[^1]. | Four cycles[^5]. |
| Bleomycin contraindication in intermediate-/poor-risk disease | VIP ×4 with primary G-CSF[^5] | Expert-center management[^5]. | Four cycles[^5]. |
| Poor-risk NSGCT with unfavorable marker decline after cycle 1 | Germ-cell center referral and consideration of marker-directed intensification[^4] | GETUG-13 selected population[^4]. | Protocol-driven[^4]. |

### Sequencing across lines

| IGCCCG setting or response branch | Treatment order | Evidence boundary |
|---|---|---|
| Good-risk seminoma or NSGCT | BEP ×3 → response assessment and residual-mass management[^3][^5]. | The cited randomized BEP cycle trial is a good-prognosis population[^3]. |
| Good-risk disease with bleomycin contraindication | EP ×4 → response assessment and residual-mass management[^5]. | Do not substitute EP without explicitly documenting the bleomycin contraindication[^5]. |
| Intermediate-risk seminoma or intermediate-/poor-risk NSGCT | BEP ×4 → response assessment and residual-mass management[^1][^5]. | No poor-prognosis seminoma group exists[^2]. |
| Bleomycin contraindication in intermediate-/poor-risk disease | VIP ×4 with primary G-CSF → response assessment[^5]. | Use an expert germ-cell center; this is not simply an extra drug added to BEP[^5]. |
| Poor-risk NSGCT with unfavorable marker decline after cycle 1 | Refer to a germ-cell center for the GETUG-13-style marker-directed intensification discussion[^4]. | The randomized signal applies only to the selected unfavorable-decline population; it does not establish universal first-line intensification[^4]. |

## Approved drugs and regimens

### Guideline-supported curative combinations

These are named clinical protocols, not claims that FDA has approved each combination as a distinct product. Choose one complete schedule; do not mix component days from different protocols. [^13][^14]

| Regimen / indication | Components and total course | Required support / boundary |
|---|---|---|
| BEP: good-risk disease | Bleomycin 30,000 IU (30 USP units) IV/IM days 1,8,15; etoposide 100 mg/m² IV and cisplatin 20 mg/m² IV days 1–5; repeat every 21 days ×3. [^13] | Intermediate/poor-risk disease uses ×4. Cisplatin hydration, multi-day antiemetics; consider primary G-CSF to preserve dose intensity. Pulmonary/renal/hearing precautions below. [^13] |
| EP: good risk when bleomycin is contraindicated | Etoposide 100 mg/m² IV + cisplatin 20 mg/m² IV days 1–5, every 21 days ×4. [^15] | This is a four-cycle regimen, not BEP ×3 with bleomycin simply omitted. Use cisplatin hydration, antiemetics and renal/hearing/neuropathy surveillance. [^15] |
| VIP: intermediate/poor risk when bleomycin is contraindicated | Etoposide 75 mg/m² IV, ifosfamide 1,200 mg/m² IV and cisplatin 20 mg/m² IV days 1–5, every 21 days ×4. [^14] | Mesna and hydration are mandatory protocol components; primary G-CSF (eviQ pegfilgrastim 6 mg SC day 6). Monitor mental status and urine/hematuria as well as marrow/renal toxicity. [^14] |

## Counseling, toxicity, and monitoring

### Practical chemotherapy checks

| Component / issue | Checks and action | Counseling |
|---|---|---|
| Cisplatin/etoposide | CBC, electrolytes, eGFR, liver tests, calcium and magnesium at baseline and before each cycle. Use protocol hydration and multi-day antiemetics; assess fluid status. Obtain measured GFR when eGFR <60 mL/min/1.73 m² or unreliable, per protocol. [^13] | Report fever/infection immediately, inability to maintain fluids, reduced urine, tinnitus/hearing change or numbness. Cisplatin hearing loss and neuropathy can persist; avoid additional nephrotoxic medicines where possible. [^13] |
| Bleomycin | Baseline pulmonary evaluation including DLCO; check cumulative dose and new respiratory symptoms during therapy. Risk rises beyond 300,000 IU; eviQ ceiling is 400,000 IU. [^13] | New cough or breathlessness needs urgent evaluation for pulmonary injury before further bleomycin. Confirm whether orders use IU or USP units: 30,000 IU = 30 USP units, not 30 mg by weight. [^13] |
| Dose intensity / organ dysfunction | Do not automatically reduce or delay curative therapy using generic palliative thresholds. Renal/hepatic dysfunction, significant neuropathy or suspected pulmonary injury requires prompt expert GCT review and a regimen-specific decision. [^13] | Maintaining dose intensity matters, but serious toxicity must be assessed before further dosing. Discuss sperm banking, contraception and potential infertility before therapy. [^13] |

| VIP-specific issue | Monitoring and action |
|---|---|
| Ifosfamide | Mesna/hydration, urine assessment and mental-status checks; new confusion or hematuria requires immediate treatment-team assessment before further ifosfamide. Review renal function and interacting sedatives/medicines. [^14] |


| Regimen and comparator | Trial-level safety outcomes | Selected named toxicities | Counseling focus |
|---|---|---|---|
| Dose-dense intensification versus continued BEP, [GETUG-13](https://pubmed.ncbi.nlm.nih.gov/39167741/) | Toxic death 1% in each arm[^4]. | Grade 3–4 neurotoxicity 7% vs 1%; grade 1–2 febrile neutropenia 17% vs 18%[^4]. | Urgent contact for fever, infection, new/worsening neuropathy, dyspnea, dehydration, or severe vomiting[^4]. |
| Standard BEP or VIP | No population-matched primary source with a complete named-event table was retrieved[^3][^5]. | Do not assign unverified rates[^3][^5]. | Counsel on cisplatin renal/hearing/neurologic effects, bleomycin pulmonary risk, myelosuppression, infertility, and survivorship risks[^5]. |

### On-treatment monitoring

| SOC/option regimen | Hallmark monitoring toxicity and available rate | Patient action / clinic response |
|---|---|---|
| BEP | A population-matched primary named-event table was not retrieved[^3][^5]. | Check CBC, renal function, hearing, neuropathy, pulmonary symptoms, nausea/vomiting, and fertility plan; fever, dyspnea, new/worsening numbness, reduced urine output, or uncontrolled vomiting needs urgent contact[^5]. |
| EP | A population-matched primary named-event table was not retrieved[^5]. | Check CBC, renal function, hearing, neuropathy, nausea/vomiting, and fertility plan; fever, bleeding, new/worsening numbness, reduced urine output, or uncontrolled vomiting needs urgent contact[^5]. |
| VIP with primary G-CSF | A population-matched primary named-event table was not retrieved[^5]. | Check CBC, renal function, neurologic symptoms, hemorrhagic-cystitis symptoms, nausea/vomiting, and infection risk; fever, hematuria, confusion, reduced urine output, or uncontrolled vomiting needs urgent contact[^5]. |
| GETUG-13 dose-dense intensification | Grade 3–4 neurotoxicity 7% vs 1%; grade 1–2 febrile neutropenia 17% vs 18%; toxic death 1% in each arm[^4]. | Intensify CBC, neurologic, renal, hearing, pulmonary, and infection monitoring; fever, dyspnea, new/worsening neuropathy, bleeding, or severe vomiting needs urgent assessment[^4]. |

## Surveillance and treatment de-escalation

| Phase | Monitoring cadence | Stop, hold, or de-escalate | Re-escalation / next line |
|---|---|---|---|
| During BEP/EP/VIP[^5] | Markers before each cycle; imaging after cycle 2–3 and at completion; audiometry and pulmonary function when bleomycin used[^5][^6]. | Complete planned cycles (BEP ×3/×4, EP ×4, VIP ×4); hold bleomycin for pulmonary symptoms; renal toxicity requires prompt specialist GCT reassessment using the selected protocol; avoid automatic generic cisplatin reductions in curative treatment. GETUG-13 intensification only for selected poor-risk unfavorable marker decline[^3][^4][^5]. | Incomplete marker normalization or growing masses → salvage chemotherapy or post-chemo RPLND per germ-cell center[^5]. |
| Post-chemotherapy remission (good/intermediate prognosis CR)[^5] | See EAU-style schedule below[^5]. Residual-mass PET for seminoma >3 cm; RPLND for NSGCT residual[^5][^6]. | Stop chemotherapy at protocol completion; no maintenance in standard first-line[^5]. | Relapse → expert-center [salvage assessment](../relapsed-refractory/evidence.md); choose conventional-dose or high-dose strategies by prior therapy and salvage risk, not a default repeat first-line regimen.[^5] |

#### Post-remission follow-up after good/intermediate prognosis complete remission[^5]

| Modality | Year 1 | Year 2 | Year 3 | Years 4–5 |
|---|---|---|---|---|
| Markers ± visit[^5] | 4× | 4× | 2× | 2× |
| Chest X-ray[^5] | 1–2× | 1× | 1× | 1× |
| Abdominopelvic MRI/CT[^5] | 1–2× | At 24 mo | At 36 mo | At 60 mo |
| Thorax CT[^5] | 1–2× if lung mets at diagnosis | At 24 mo if indicated | — | At 60 mo if indicated |

- Poor-prognosis disease or incomplete remission needs individualized specialist follow-up rather than this minimal CR schedule[^5].
- Use the [residual-mass chapter](../residual-mass/evidence.md): seminoma requires timing-aware PET interpretation and reassessment of positive findings; NSGCT follows surgical residual-mass assessment. Positive PET alone does not prescribe radiation.[^5]

## Landmark evidence

These curative-treatment reports emphasize PFS/OS or prognostic outcomes. Median RECIST DOR was not supplied in the retrieved trial abstracts; a PFS estimate is not relabeled as DOR. The IGCCCG row is a prognostic model, so regimen-specific DOR is not applicable.[^1][^3][^4]

<!-- .cross_trial -->
| Trial | Population | Intervention | Comparator | Primary endpoint | Clinically meaningful outcomes | Takeaway / interpretation |
|---|---|---|---|---|---|---|
| [EORTC/MRC BEP trial](https://pubmed.ncbi.nlm.nih.gov/11250991/) | Good-prognosis GCT[^3] | BEP ×3, a fixed three-cycle course (standard 21-day cycles; approximately 9 weeks including recovery)[^3][^5] | Four cisplatin/etoposide cycles, with bleomycin in cycles 1–3 only (BEP ×3 → EP ×1; approximately 12 weeks on a 21-day schedule)[^3][^5] | Progression-free survival[^3] | Projected 2-year PFS 90.4% vs 89.4%[^3]. | Similar projected two-year PFS with three versus four cycles in this good-prognosis population. Do not extrapolate to intermediate/poor-risk disease.[^3] |
| [GETUG-13](https://pubmed.ncbi.nlm.nih.gov/39167741/) | Poor-prognosis GCT with unfavorable marker decline after cycle 1[^4] | One initial BEP cycle → two 21-day T-BEP/oxaliplatin cycles → two cisplatin/ifosfamide/bleomycin cycles: five cycles total; delays/omissions follow organ function and toxicity rules[^4][^10] | One initial BEP cycle → three additional BEP cycles: four cycles total (approximately 12 weeks on a 21-day schedule)[^4][^10] | Five-year PFS[^4] | 58.9% vs 46.7%; HR 0.65 (0.44–0.97). Five-year OS 70.9% vs 61.3%; HR 0.74 (0.46–1.20)[^4]. | Selected marker-unfavorable poor-risk patients; OS was not statistically significant[^4]. |
| [IGCCCG Update Consortium](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099402/) | Contemporary metastatic NSGCT receiving first-line cisplatin/etoposide-based therapy[^1] | Prognostic cohort receiving first-line cisplatin/etoposide-based treatment; no single assigned regimen or fixed protocol duration[^1] | No randomized comparator[^1] | Five-year PFS/OS prognosis[^1] | Good/intermediate/poor-risk NSGCT 5-year OS: 96%/89%/67%[^1]. | Prognostic cohort, not regimen-comparison evidence[^1]. |

## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| AFP, hCG, LDH | IGCCCG classification and on-treatment response assessment[^1][^2] | — | Prechemotherapy values assign risk group and cycle count; serial markers guide response and post-remission surveillance[^1][^2][^5]. | Do not use pre-orchiectomy markers alone; pure seminoma should not produce AFP[^1][^2][^5]. |
| Early marker decline | Risk refinement in poor-risk NSGCT[^4] | Broader real-time decline algorithms under study[^4] | Unfavorable decline after cycle 1 in selected poor-risk patients triggers GETUG-13-style intensification discussion at a germ-cell center[^4]. | Applies only to the selected unfavorable-decline population; not universal first-line intensification[^4]. |
| FDG-PET | Selected seminoma residual-mass assessment after chemotherapy[^5] | — | Helps triage observation vs further local therapy for seminoma residual >3 cm[^5]. | Do not use for NSGCT residual disease; a single positive seminoma PET does not establish viable cancer[^5]. |
| Histology (teratoma / viable GCT) | Directs post-chemotherapy residual-mass surgery for NSGCT[^5] | — | Growing or residual NSGCT masses → RPLND for teratoma or viable GCT rather than PET-directed observation[^5]. | Residual-mass histology is post-treatment pathology, not a pretreatment IGCCCG classifier[^5]. |

## Upcoming research

Field direction: intensification of first-line BEP and randomized first-salvage high-dose versus conventional salvage remain the highest-impact ongoing experiments[^8][^9].

| Trial | Why it may change care | Evidence status |
|---|---|---|
| [P3BEP](https://clinicaltrials.gov/study/NCT02582697) | Tests accelerated versus standard BEP ×4 in intermediate-/poor-risk metastatic GCT[^8]. | Recruiting phase 3; no comparative efficacy result[^8]. |
| [TIGER](https://clinicaltrials.gov/study/NCT02375204) | Compares first-salvage TIP with TI-CE high-dose chemotherapy/autologous transplant[^9]. | Active, not recruiting; no efficacy result identified[^9]. |


## Guideline references

- [EAU Testicular Cancer guideline](https://uroweb.org/guidelines/testicular-cancer/chapter/disease-management)
- [NCCN Testicular Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1468)
- [ESMO–EURACAN guideline](https://pubmed.ncbi.nlm.nih.gov/35065204/)

## Sources

1. [Gillessen et al. (2021). IGCCCG update for NSGCT. *Journal of Clinical Oncology*.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8099402/)
2. [Beyer et al. (2021). IGCCCG update for seminoma. *Journal of Clinical Oncology*. PMID: 33729863](https://pubmed.ncbi.nlm.nih.gov/33729863/)
3. [de Wit et al. (2001). Three versus four BEP cycles. *Journal of Clinical Oncology*. PMID: 11250991](https://pubmed.ncbi.nlm.nih.gov/11250991/)
4. [Fizazi et al. (2024). GETUG-13. *Journal of Clinical Oncology*. PMID: 39167741](https://pubmed.ncbi.nlm.nih.gov/39167741/)
5. [EAU Testicular Cancer guideline](https://uroweb.org/guidelines/testicular-cancer/chapter/disease-management)
6. [NCCN Testicular Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1468)
7. [ESMO–EURACAN guideline](https://pubmed.ncbi.nlm.nih.gov/35065204/)
8. [P3BEP](https://clinicaltrials.gov/study/NCT02582697)
9. [TIGER](https://clinicaltrials.gov/study/NCT02375204)

10. [Fizazi et al. GETUG-13 primary methods, Lancet Oncology 2014; DOI 10.1016/S1470-2045(14)70490-5](https://pmc.ncbi.nlm.nih.gov/articles/PMC4400870/). full-text via NCBI PMC efetch; retrieved 2026-10-21. Supporting location: Methods: Treatment; criteria for starting/recycling chemotherapy.


11. [EAU Testicular Cancer Guidelines 2026: staging and prognosis](https://uroweb.org/guidelines/testicular-cancer/chapter/staging-amp-classification-systems). Full text; retrieved 2026-10-19; passages read 2026-10-21. Supporting location: §§4.1–4.4/Tables1–3: UICC ninth edition, stage grouping, stage I risk and IGCCCG.
12. [EAU Testicular Cancer Guidelines 2026: diagnostic evaluation](https://uroweb.org/guidelines/testicular-cancer/chapter/diagnostic-evaluation). Full text; retrieved 2026-10-19; passages read 2026-10-21. Supporting location: §§5.2–5.3,5.7: CT/MRI, tumor markers, miRNA limits, fertility and diagnostic recommendations.
13. [eviQ 320 version 9: metastatic testicular BEP](https://www.eviq.org.au/medical-oncology/urogenital/testicular/320-testicular-germ-cell-metastatic-bep-bleomycin). Full text; retrieved 2026-10-19; passages read 2026-10-21. Supporting location: Treatment schedule; Clinical information: pulmonary, renal, hearing, neuropathy, blood tests, fertility; Dose modifications.
14. [eviQ 318 version 10: metastatic testicular VIP](https://www.eviq.org.au/medical-oncology/urogenital/testicular/318-testicular-germ-cell-metastatic-vip-etoposide). Full text; retrieved 2026-10-21; passages read 2026-10-21. Supporting location: Treatment schedule; Clinical information; Dose modifications.
15. [eviQ 1617: advanced/metastatic testicular EP](https://www.eviq.org.au/medical-oncology/urogenital/testicular/1617-testicular-germ-cell-advanced-or-metastatic-e). Full text; retrieved 2026-10-21; passages read 2026-10-21. Supporting location: Treatment schedule; Clinical information; Dose modifications.

## Changelog

- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and revised it after round-1 review; merged the duplicate Therapy sequencing section under Sequencing across lines without changing clinical text. Independent review pending.
- 2026-10-26: Presentation update. Made takeaway/interpretation explicit in landmark evidence tables, retaining cited outcomes, applicability limits and clinical review dates.
- 2026-10-21: Added source-verified staging, workup, commercial-testing boundaries and practical regimen/monitoring sections; reorganized diagnosis/treatment headings and updated paired counseling. Scope is these additions; unchanged legacy outcomes are not re-certified.
- 2026-10-21: Added total chemotherapy courses, clarified DOR applicability, and corrected the de Wit four-cycle comparator to bleomycin only in the first three cycles. Scoped review; unchanged efficacy, safety and guideline content was not recertified.
- 2026-09-22: Added EAU-style post-remission CR follow-up schedule for good/intermediate prognosis; expanded Biomarkers to five-column table including teratoma histology; mirrored post-chemo cadence in paired dotphrase.
- 2026-09-22: Renamed Upcoming trial results to Upcoming research; reframed for ongoing trials and field direction.
- 2026-09-22: Named comparator arms in paired dotphrase counseling for efficacy/toxicity rates.
- 2026-09-22: Added line-level source superscripts ([^n]) linked to numbered Sources.
- 2026-09-22: Added Surveillance and treatment de-escalation section; strengthened quantified benefit counseling in dotphrase.

- 2026-09-21: Added IGCCCG-directed treatment sequencing and all-regimen on-treatment monitoring for BEP, EP, VIP, and marker-directed intensification.
- 2026-09-21: Created metastatic GCT page with IGCCCG boundaries, first-line regimens, and source-qualified toxicity counseling.

- 2026-10-21: Independent specialist review made the highest-risk-feature rule explicit for IGCCCG classification.

- 2026-10-21: Editorial consistency review clarified curative cisplatin reassessment and routed relapse/residual masses to their setting-specific pathways.
