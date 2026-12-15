# RCC → Metastatic RCC

Last reviewed: 2026-10-21
Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor. Earlier scope: 2026-10-21 diagnostic/staging/workup, testing and practical-prescribing additions; prior audited trial readouts retained.
Next review: 2027-01-19
Owner: GU clinic
Purpose: Disease → setting page for metastatic RCC systemic-therapy decisions
Status: clinic-ready — 1L IO/IO vs IO/TKI by IMDC; no head-to-head among doublets in this pack


## Diagnosis
- Metastatic RCC; record histology (clear vs non-clear), sarcomatoid, IMDC risk (KPS, time from diagnosis to systemic therapy, hemoglobin, calcium, neutrophils, platelets), prior nephrectomy, prior adjuvant PD-1 and any prior belzutifan exposure.[^6][^7][^11]

### Disease-state definition

Metastatic RCC means renal cell carcinoma with distant metastasis (M1, any T/any N), whether synchronous with the renal primary or recurrent after prior local therapy. Stage IV also includes T4 M0 disease, so stage IV alone does not establish metastatic disease. Unresectable locally advanced M0 RCC may meet an advanced-RCC trial definition but is a distinct clinical setting. Record histology, metastatic sites/burden, symptoms, tempo, IMDC risk and prior systemic/adjuvant exposure; most landmark estimates below apply to tumors with a clear-cell component. Oligometastatic disease has no universal RCC definition; common research definitions use 1–5 lesions and also require all sites to be safely treatable.[^20]

## Staging and risk classification

| Classification | Practical use |
|---|---|
| Anatomic stage | EAU 2026 Table 4.1 uses the 2017 TNM system (AJCC eighth edition): record T category (including venous extension), nodes and M status. T4 M0 is stage IV but is not distant metastatic disease. [^29] |
| Metastatic prognosis: IMDC | Six factors: KPS <80%; diagnosis-to-systemic-treatment interval <1 year; hemoglobin below laboratory LLN; corrected calcium, neutrophils or platelets above laboratory ULN. Favorable = 0, intermediate = 1–2, poor = 3–6. Use for prognosis and regimen eligibility, not as a molecular test. [^29] |
| After complete resection | Use pathological stage/grade and validated recurrence models (Leibovich for clear-cell RCC); adjuvant trial eligibility is a separate decision. [^29] |

## Workup

| Investigation | When / decision affected |
|---|---|
| Pathology | Confirm RCC histology before systemic treatment when no previous pathological diagnosis exists; review atypical/non-clear-cell morphology with GU pathology. [^29] |
| Cross-sectional staging | Contrast-enhanced multiphasic abdominal CT and chest CT; MRI when venous thrombus extent is unclear or CT contrast cannot be used. Map all sites before a local-treatment-only decision. [^29] |
| Brain / skeletal assessment | Offer brain CT/MRI when considering systemic treatment or cytoreductive nephrectomy in metastatic disease. Investigate focal bone or neurologic symptoms; routine bone scan/FDG-PET is not standard primary staging. [^29] |
| Pretreatment baseline | Record performance status, CBC, renal function, corrected calcium and treatment history. Add drug-specific BP, urine protein, liver/thyroid tests, oxygenation and cardiac assessment as below. [^29][^30] |

## Commercial tests

| Test / clinical question | Appropriate use and management consequence | Limitations |
|---|---|---|
| Commercial hereditary RCC multigene panel | Refer for genetic assessment at age ≤46 years, bilateral/multifocal tumors, relevant family history or suggestive histology; syndrome-directed germline testing can change surveillance and family counseling. Use the laboratory's validated panel/version and record genes and specimen. [^29] | A tumor-only alteration is not proof of a germline variant; genetic counseling and appropriate germline confirmation are separate steps. [^29] |
| Tumor molecular profiling / expression signatures | Histology-directed testing can clarify a molecularly defined tumor and support trial matching. [^29] | EAU does not recommend routine molecular-marker testing for RCC prognosis or selection among usual metastatic regimens; an exploratory signature should not choose an IO/TKI doublet or replace clinical risk assessment. [^29] |
| PD-L1 assay | The RCC regimens below do not require a positive PD-L1 companion test. [^30][^31] | Do not apply positivity cutoffs from another cancer to RCC treatment selection. [^30][^31] |

## Treatment selection and sequencing

```algorithm
title: Advanced and metastatic RCC
? Histology
  - Non-clear-cell or atypical clinical context
    Trial or individualized systemic approach[^6][^7]
  - Clear-cell
    ? Line of therapy and prior exposure
      - First line, IMDC intermediate/poor, durable-response priority
        Nivolumab + ipilimumab ×4 -> Nivolumab maintenance {CheckMate 214}[^1][^31]
      - First line, any IMDC risk, response needed, TKI-suitable
        Pembrolizumab ≤2 y + axitinib {KEYNOTE-426}[^2][^30][^35]
        Nivolumab ≤2 y + cabozantinib {CheckMate 9ER}[^3][^31][^32]
        Pembrolizumab ≤2 y + lenvatinib {CLEAR}[^4][^30][^33]
      - After PD-(L)1 (prior VEGFR not required), incl. early post-adjuvant PD-1
        Belzutifan + lenvatinib; PFS gain, OS not significant; after adjuvant belzutifan unproven {LITESPARK-011}[^10][^11]
      - After PD-(L)1 and antiangiogenic therapy
        Belzutifan (PFS/ORR gain, OS not significant), or other agent matched to prior exposure {LITESPARK-005}[^5][^17][^34]
      - After VEGFR therapy only (historical setting)
        Nivolumab {CheckMate 025}[^18]
    Consider CN or MDT; does not replace systemic therapy[^20]
? Not supported as default
  - Cabozantinib added to nivolumab + ipilimumab
    No OS gain, more grade 3/4 TRAE {COSMIC-313}[^7][^16]
  - Nivolumab added to tivozanib after ICI
    No PFS gain {TiNivo-2}[^7][^19]
```

| Clinical context | Option | Key inclusion | Typical course |
|---|---|---|---|
| IMDC intermediate/poor risk, durability/complete-response priority | Nivolumab plus ipilimumab[^1] | Clear-cell advanced RCC and immune-therapy candidacy[^1]. | Induction followed by nivolumab maintenance in CheckMate 214[^1]. |
| Any IMDC risk with need for response and an acceptable TKI partner | PD-1/VEGFR combination[^2][^3][^4] | Balance disease burden, organ function, hypertension, and toxicity profile[^6][^7]. | Regimen-specific continuous TKI plus PD-1 schedule[^2][^3][^4]. |
| After PD-(L)1, with a clear-cell component | Belzutifan plus lenvatinib.[^10][^11] | LITESPARK-011; includes early post-adjuvant PD1 recurrence; prior VEGFR therapy is not required by this combination indication.[^10][^11] | Belzutifan 120 mg plus lenvatinib 20 mg orally daily until progression/toxicity.[^10][^11] |
| After ICI and antiangiogenic therapy | Belzutifan or other sequence matched to prior exposure[^5] | LITESPARK-005 population and local label[^5]. | Regimen-specific[^5]. |
| Non-clear-cell or atypical clinical context | Trial or individualized systemic approach[^6][^7] | Do not apply clear-cell trial effect estimates unchanged[^6][^7]. | Individualized[^6]. |
- Do not add cabo to nivo/ipi as default (COSMIC-313: no OS gain, more grade 3/4 TRAE)[^6][^7].
- Later line after VEGFR and ICI: belzutifan vs everolimus (LITESPARK-005) improved PFS/ORR not OS[^5]. Nivo vs everolimus (CheckMate 025) is historical post-VEGFR[^6]. TiNivo-2: adding nivo to tivozanib after ICI did not improve PFS[^6][^7].
- Consider cytoreductive nephrectomy (CN) and metastasis-directed therapy (MDT) through the setting-specific discussion below; they do not replace systemic treatment for all metastatic disease.[^20]

### Sequencing across lines

| Starting point or prior exposure | Next treatment order | Branch point / evidence boundary |
|---|---|---|
| Untreated IMDC intermediate/poor-risk ccRCC, priority on durable response | Nivolumab plus ipilimumab induction → nivolumab maintenance[^1]. | This is an IO/IO pathway; it is not a direct comparison with each PD-1/VEGFR doublet[^1][^6]. |
| Untreated ccRCC, need for response or acceptable VEGFR partner | Start pembrolizumab/axitinib, nivolumab/cabozantinib, or pembrolizumab/lenvatinib[^2][^3][^4]. | Select for disease burden, hypertension/proteinuria, liver function, and immune risk; no head-to-head doublet trial in this page identifies a universal preferred regimen[^6][^7]. |
| Progression after both PD-1/PD-L1 and antiangiogenic therapy | Belzutifan[^5]. | LITESPARK-005 directly studied this exposure sequence; its OS endpoint was not statistically significant at the reported analysis[^5]. |
| Progression after IO/IO without prior VEGFR therapy | A VEGFR-containing option includes belzutifan/lenvatinib under the current US indication.[^10][^11] | The older LITESPARK-005 belzutifan-monotherapy population required prior ICI and antiangiogenic therapy; do not apply that requirement to the newer combination.[^5][^10][^11] |
| Considering nivolumab/ipilimumab/cabozantinib | Do not add cabozantinib to IO/IO as default[^6][^7]. | COSMIC-313 improved PFS but not OS and increased grade 3/4 treatment-related AEs[^6][^7]. |

### After PD-1 therapy

As of September 2026, belzutifan/lenvatinib is US-approved after PD-(L)1 for advanced RCC with a clear-cell component. LITESPARK-011 allowed recurrence within six months of adjuvant PD1. It improved PFS versus cabozantinib, while final OS was not statistically significant; no separately validated outcome after prior adjuvant belzutifan is established here.[^10][^11]

## Approved drugs and regimens

### US FDA-labeled systemic options used in this chapter

| Regimen / setting | Dose, route, schedule and total course | Prescribing points |
|---|---|---|
| Nivolumab/ipilimumab: first-line intermediate/poor-risk advanced RCC | Nivolumab 3 mg/kg IV + ipilimumab 1 mg/kg IV every 3 weeks ×4; then nivolumab 240 mg IV every 2 weeks or 480 mg every 4 weeks until progression/unacceptable toxicity. [^31] | Confirm immune fitness; no routine ICI dose reduction. Do not substitute a two-year 9ER cap for the IO/IO maintenance label. [^31] |
| Pembrolizumab/axitinib: first-line advanced RCC | Pembrolizumab 200 mg IV every 3 weeks or 400 mg every 6 weeks, up to 24 months; axitinib 5 mg orally twice daily until progression/unacceptable toxicity. [^30][^35] | Axitinib with/without food; reduce 5→3→2 mg twice daily for toxicity. Avoid strong CYP3A4/5 inhibitors/inducers where possible; approximately halve starting dose with Child–Pugh B impairment. [^35] |
| Nivolumab/cabozantinib: first-line advanced RCC | Nivolumab 240 mg IV every 2 weeks or 480 mg every 4 weeks, up to 2 years; cabozantinib 40 mg orally daily until progression/unacceptable toxicity. [^32][^31] | Cabozantinib empty stomach (≥1 hour before or ≥2 hours after food); adjust for strong CYP3A4 interactions and moderate hepatic impairment; avoid severe hepatic impairment. [^32] |
| Pembrolizumab/lenvatinib: first-line advanced RCC | Pembrolizumab as above, up to 24 months; lenvatinib 20 mg orally daily with/without food until progression/unacceptable toxicity; lenvatinib can continue after the ICI cap. [^30][^33] | RCC starting dose is 10 mg daily with severe renal impairment (CrCl <30 mL/min) or severe hepatic impairment (Child–Pugh C). Review QT-prolonging drugs/electrolytes. [^33] |
| Belzutifan/lenvatinib: advanced RCC with a clear-cell component after PD-(L)1 | Belzutifan 120 mg + lenvatinib 20 mg orally daily until progression/unacceptable toxicity, no fixed cap. [^34][^33] | The September 2026 combination indication does not require prior VEGFR treatment. Prior adjuvant belzutifan exposure remains an evidence gap. [^34] |
| Belzutifan alone: advanced RCC with a clear-cell component after PD-(L)1 and a VEGF-TKI | 120 mg orally daily until progression/unacceptable toxicity. [^34] | Both prior exposures are required for this monotherapy indication; anemia/hypoxia precautions below. [^34] |
| Cabozantinib alone: advanced RCC | 60 mg orally daily until progression/unacceptable toxicity. [^32] | Active option when an unused VEGFR agent is appropriate; label eligibility is broader than individual clear-cell trial populations. [^32] |
| Lenvatinib/everolimus: advanced RCC after one prior antiangiogenic therapy | Lenvatinib 18 mg + everolimus 5 mg orally daily until progression/unacceptable toxicity. [^33] | Distinct from lenvatinib 20 mg combinations; apply both products' interaction/organ-function and stomatitis/pneumonitis monitoring requirements. [^33] |

## Counseling, toxicity, and monitoring

### Practical baseline checks and component-specific actions

| Component | Baseline / on-treatment checks | Hold, stop, and patient counseling |
|---|---|---|
| Pembrolizumab or nivolumab (± ipilimumab) | Liver enzymes, creatinine and thyroid function at baseline and periodically; symptom review throughout treatment and after stopping. [^30][^31] | No dose reduction for the ICI. Withhold for grade 2 pneumonitis; permanently stop for grade 3–4 pneumonitis. Other organ events use their own label thresholds; severe/recurrent immune events can require permanent cessation and corticosteroids. Report new dyspnea, persistent diarrhea, jaundice, severe rash or marked fatigue promptly; endocrine replacement may be lifelong. [^30][^31] |
| Axitinib with pembrolizumab | Control BP first; BP, urine protein, thyroid and liver tests during therapy. SBP >160 or DBP >105 mmHg: hold until <150/100, then reduce. [^35] | With ALT/AST ≥3 to <10×ULN and bilirubin <2×ULN, hold both agents until grade 0–1; consider corticosteroids and carefully sequenced rechallenge. ALT/AST ≥10×ULN, or >3×ULN with bilirubin ≥2×ULN: permanently stop both. Persistent diarrhea needs attribution to TKI versus immune colitis. [^35] |
| Cabozantinib | BP, liver tests, urine protein, thyroid function and diarrhea/skin assessment; liver tests need particular attention with nivolumab. [^32] | Hold for intolerable grade 2 or grade 3–4 toxicity, restart after recovery at the next dose level (60→40→20 mg monotherapy; 40→20→20 mg every other day with nivolumab). Grade 2–4 diarrhea requires a hold until ≤grade 1. Permanently stop for nephrotic syndrome or hypertensive crisis. Hold ≥3 weeks before elective surgery and ≥2 weeks after major surgery until healed. [^32] |
| Lenvatinib | Control BP first; check after 1 week, every 2 weeks for the first 2 months, then at least monthly. Liver tests before therapy, every 2 weeks for 2 months, then monthly; thyroid tests at least monthly; urine protein, renal function and electrolytes periodically. Consider baseline LVEF and reassess with heart-failure symptoms. [^33] | Hold for grade 3 hypertension despite optimal therapy or proteinuria ≥2 g/24 h; resume reduced after recovery. Stop for grade 4 hypertension/nephrotic syndrome. RCC starting dose is 20 mg daily with pembrolizumab/belzutifan or 18 mg daily with everolimus; reductions are 14→10→8 mg daily. New edema, dyspnea, severe headache, chest pain, bleeding or dehydration needs prompt assessment. Hold ≥1 week before elective surgery and ≥2 weeks after major surgery until healed. [^33] |
| Belzutifan | CBC and oxygen saturation before and periodically during treatment. [^34] | Advanced-disease Hb <8 g/dL or transfusion indication: hold until Hb ≥8; adjuvant Hb <9 g/dL: hold until Hb ≥9. Resting O2 saturation <88% or urgent intervention: hold; life-threatening/recurrent symptomatic hypoxia: stop. Dose reductions 120→80→40 mg daily. Discuss anemia/hypoxia, embryo-fetal harm, reduced hormonal-contraceptive effectiveness and interactions with UGT2B17/CYP2C19 inhibitors. [^34]  With belzutifan/lenvatinib, grade 3 cardiac dysfunction requires holding both drugs until LVEF returns to baseline/grade 1, then reducing both or discontinuing according to severity/persistence; grade 4 requires permanently stopping both.[^34] |


| Regimen and comparator | Trial-level safety outcomes | Counseling focus |
|---|---|---|
| Nivolumab plus ipilimumab versus sunitinib, CheckMate 214 | Discontinuation for treatment-related AEs 22% vs 12%[^1]. | Promptly report diarrhea, abdominal pain, cough/dyspnea, rash, jaundice, fatigue, or endocrine symptoms; immune effects can persist[^1]. |
| Nivolumab plus cabozantinib versus sunitinib, CheckMate 9ER | Grade ≥3 AEs 75.3% vs 70.6%[^3]. | Review hypertension, diarrhea, hand-foot/skin changes, hepatic symptoms, proteinuria, and immune toxicity[^3]. |
| Lenvatinib plus pembrolizumab versus sunitinib, CLEAR | Grade ≥3 AEs 82.4% vs 71.8%[^4]. | Review hypertension, diarrhea, fatigue, hepatic symptoms, and immune toxicity; dose holds are common management tools[^4]. |
| Belzutifan versus everolimus, LITESPARK-005 | Grade ≥3 any-cause AEs 61.8% vs 62.5%[^5]. | Review anemia/hypoxia symptoms and urgent dyspnea; use regimen-specific monitoring[^5]. |

### On-treatment monitoring

| SOC/option regimen | Hallmark monitoring toxicity and available rate | Patient action / clinic response |
|---|---|---|
| Nivolumab plus ipilimumab | CheckMate 214: diarrhea 27%, grade 3–4 4%; hypothyroidism 16%, grade 3–4 <1%; increased lipase 16%, grade 3–4 10%; grade 3–4 treatment-related AEs 46% vs 63%[^1]. | Review bowel, lung, liver, skin, and endocrine symptoms before each infusion. Persistent diarrhea/abdominal pain, cough/dyspnea, jaundice, severe rash, or marked fatigue needs prompt contact; immune effects can persist and may require corticosteroids or hormone replacement[^1]. |
| Pembrolizumab plus axitinib | KEYNOTE-426: hypertension 44.5%, grade 3–5 22.1%; ALT increase 26.8%, grade 3–5 13.3%; diarrhea 54.3%, grade 3–5 9.1%; proteinuria 17.5%, grade 3–5 2.8%[^2]. | Check blood pressure and liver tests and review diarrhea, hand-foot/skin effects, proteinuria, and immune symptoms; severe headache/chest symptoms, jaundice, persistent diarrhea, or dyspnea needs prompt contact[^2]. |
| Nivolumab plus cabozantinib | CheckMate 9ER: diarrhea 63.8%, grade ≥3 6.9%; hypertension 34.7%, grade ≥3 12.5%; hand-foot syndrome 40.0%, grade ≥3 7.5%; ALT increase 28.1%, grade ≥3 5.3%[^3]. | Monitor blood pressure, renal protein loss, diarrhea, hand-foot/skin changes, liver tests, thyroid function, and immune symptoms; severe diarrhea, bleeding, chest symptoms, jaundice, or dyspnea needs prompt contact[^3]. |
| Pembrolizumab plus lenvatinib | CLEAR: hypertension 55.4%, grade ≥3 27.6%; diarrhea 61.4%, grade ≥3 9.7%; proteinuria 29.5%, grade ≥3 7.7%; hypothyroidism 47.2%, grade ≥3 1.4%[^4]. | Monitor blood pressure, renal protein loss, diarrhea, hand-foot/skin changes, liver tests, thyroid function, and immune symptoms; severe diarrhea, bleeding, chest symptoms, jaundice, or dyspnea needs prompt contact[^4]. |
| Belzutifan | LITESPARK-005 label treatment-arm rates (single-arm label rates for named events; no paired everolimus % in the retained label row): decreased hemoglobin 88%, grade 3–4 29%; hypoxia 15%, grade 3–4 10%[^5]. LITESPARK-005 trial: grade ≥3 any-cause AEs 61.8% vs 62.5% with everolimus; discontinuation 5.9% vs 14.7% with everolimus[^5]. | Check CBC and oxygen saturation; new fatigue, lightheadedness, palpitations, or shortness of breath should prompt contact and marked breathing difficulty needs urgent assessment[^5].  |

### Belzutifan/lenvatinib monitoring addition

| Issue | Same-setting label rates versus cabozantinib | Action |
|---|---|---|
| Hypoxia | 16% vs 0%; grade 3–4 12% vs 0%.[^11] | Check oxygen saturation; resting saturation <88% or urgent intervention requires a hold until resolved, then reduced dose/discontinuation by severity. Life-threatening or recurrent symptomatic hypoxia requires discontinuation.[^11] |
| Decreased hemoglobin | Laboratory table: 87% vs 50%, grade 3–4 17% vs 7%.[^11] | CBC before and periodically during therapy; metastatic belzutifan hold at Hb<8 g/dL or transfusion indication, until Hb≥8 g/dL.[^11] |
| Hypertension / proteinuria | Hypertension 60% vs 58%, grade 3–4 33% vs 30%; proteinuria 38% vs 20%, grade 3–4 10% vs 3.5%.[^11] | BP, urine protein and renal testing; manage lenvatinib dose by current label. Assess new edema, severe headache, chest symptoms or dyspnea.[^11] |
| Regimen-level safety | Serious adverse reactions 54%; belzutifan discontinued for adverse reactions in 17%—treatment-arm label rates without a paired cabozantinib rate in the cited narrative.[^11] | Discuss the additional cardiac-dysfunction warning, anemia/hypoxia and separate component holds; do not equate these percentages with discontinuation of both drugs.[^11] |

## Surveillance and treatment de-escalation

### Response-assessment imaging schedule

| Phase | Imaging cadence | Stop, hold, or de-escalate | Re-escalation / next line |
|---|---|---|---|
| Active first-line IO ± TKI (response assessment)[^6][^7] | Cross-sectional imaging every 8–12 weeks while assessing response; CBC, CMP, TSH, blood pressure, urine protein; immune and TKI toxicity review each cycle[^6][^7]. | Use component-specific stopping rules: nivo/ipi induction completes four doses then nivolumab maintenance; pembrolizumab is capped at 35 cycles in KEYNOTE-426/CLEAR and nivolumab at two years in CheckMate 9ER, while the TKI can continue. Earlier progression/toxicity can stop either component.[^12][^13][^14][^15] Hold TKI for hypertension, hand-foot, or hepatic toxicity; hold IO for immune events[^2][^3][^4]. | Progression after ICI and VEGFR → belzutifan (LITESPARK-005 population) or trial; avoid default nivo/ipi/cabo (COSMIC-313 no OS gain)[^5][^6]. |
| Prolonged response / durable disease control[^6][^7] | After prolonged response, extend imaging intervals beyond 8–12 weeks when clinically appropriate per EAU/NCCN follow-up frameworks[^6][^7]. | Treatment breaks are not trial-established for IO/TKI doublets; individualize only with shared decision[^6][^7]. | Confirmed progression → next-line sequencing[^5][^6]. |

- After local therapy, use disease-site and treatment-specific restaging. A treatment-free interval after MDT is distinct from stopping an effective IO/TKI doublet without an evidence-based plan.[^20][^23][^24]

## Landmark evidence

### Systemic therapy readouts

| Trial / analysis | Population and comparison | Planned treatment course | Key outcomes | Takeaway / interpretation |
|---|---|---|---|---|
| LITESPARK-012, phase III, ESMO 2026 3586O and concurrent publication.[^36][^37] | Untreated advanced ccRCC, N=1,688. Pembrolizumab/lenvatinib plus belzutifan (n=560) or quavonlimab (n=562) versus pembrolizumab/lenvatinib (n=566).[^36] | Pembrolizumab 400 mg IV every 6 weeks + lenvatinib 20 mg orally daily, with belzutifan 120 mg daily or coformulated quavonlimab 25 mg/pembrolizumab 400 mg every 6 weeks. Until progression/toxicity/withdrawal. Pembrolizumab or coformulation capped at 18 cycles, approximately 2 years.[^36][^37] | At 43.6-month median follow-up, median PFS was 20.8, 20.7 and 23.7 months, respectively. PFS HRs versus doublet were 1.08 (95% CI 0.93–1.26) and 1.07 (0.92–1.25). OS HRs were 1.04 (0.87–1.25) and 1.12 (0.94–1.35). Any-cause AE discontinuation of any drug was 51.6%, 51.4% and 36.2%. DOR was not reported in the retrieved abstracts.[^36][^37] | Neither triplet improved PFS or OS. More treatment discontinuation argues against routine intensification. This first-line result is distinct from post-PD-(L)1 LITESPARK-011.[^36][^37] |
| LITESPARK-011, final analysis, ESMO 2026 3587O and concurrent publication.[^38][^39] | Advanced ccRCC after anti-PD-(L)1, N=747. Belzutifan/lenvatinib (n=371) versus cabozantinib (n=376).[^38] | Belzutifan 120 mg + lenvatinib 20 mg orally daily versus cabozantinib 60 mg orally daily, until progression or unacceptable adverse events. No fixed course.[^39] | At 38.8-month median follow-up, median PFS 14.8 vs 10.8 months, HR 0.74 (95% CI 0.62–0.88). ORR 53.1% vs 40.2%, median DOR 22.0 vs 11.9 months. Median OS 33.7 vs 28.6 months, HR 0.85 (0.70–1.03). One-sided P=.04689 did not cross the prespecified .0223 boundary. Grade ≥3 treatment-emergent AEs 85.4% vs 83.0%.[^38][^39] | Sustained PFS/response benefit, without statistically significant final OS benefit. PFS and ORR had met significance previously and were not formally retested. Keep these final-analysis estimates separate from earlier FDA PFS estimates.[^38][^39][^10] |

### Early-phase research

| Trial / population | Treatment course | Key outcomes | Takeaway / interpretation |
|---|---|---|---|
| XmAb819, ENPP3×CD3 bispecific, phase I, ESMO 2026 3588O. Advanced ccRCC after ≥1 ICI and ≥1 VEGFR-TKI. IV safety population N=101, median 3 previous lines.[^40] | Weekly priming, then every 2 weeks from cycle 2 until progression/toxicity. Dose-escalation program, not an established prescribing dose.[^40] | In 60 target-dose recipients with ≥1 postbaseline scan, ORR 27% including confirmed and unconfirmed responses. Grade ≥3 treatment-related AEs 61% in all 101 IV recipients. Median DOR not reported. Fifteen of 16 responders remained on treatment, with median follow-up 21 weeks among ongoing responders.[^40] | Investigational signal, not comparative efficacy. Selected response-evaluable denominator and short follow-up preclude a durable-benefit conclusion. Responder follow-up is not DOR. CRS is a monitored study toxicity, but its incidence was not given in the abstract.[^40] |


How to read duration: planned course/caps are shown separately for each treatment component and comparator. Duration of response (DOR) is measured among responders; it is not time on treatment (TOT), PFS, or the expected duration for every patient. “Not reached/not estimable” reflects an immature estimate, not absence of relapse. Follow-up analyses below are labeled separately from the original efficacy readout; cross-trial DOR does not rank regimens.[^12][^13][^14][^15][^16][^17][^18][^19]

<!-- .cross_trial -->
| Trial | Population | Intervention arm | Control arm | Key outcomes (both arms) | Key HR | Takeaway / interpretation and evidence status |
|-------|------------|------------------|-------------|--------------------------|--------|-----------------|
| CheckMate 214 NCT02231749 | Untreated cc aRCC; N=1096; int/poor n=425 vs 422[^1] | Nivo 3 mg/kg + ipi 1 mg/kg q3wk ×4 → nivo[^1] Nivolumab maintenance until progression/unacceptable toxicity; no fixed cap specified in the retrieved eight-year report.[^12] | Sunitinib 50 mg 4 wk on / 2 wk off[^1] Repeat 6-week cycles until progression/unacceptable toxicity.[^12] | Int/poor: 18-mo OS 75% vs 60%; median OS NR vs 26.0 mo; ORR 42% vs 27%; CR 9% vs 1%; PFS 11.6 vs 8.4 mo. 9.3-y ITT OS 31.4% vs 19.5% at 108 mo[^1] Eight-year readout: median DOR 76.2 vs 25.1 months (ITT responders); intermediate/poor-risk responders 82.8 vs 19.8 months.[^12] | Int/poor OS HR 0.63 (primary); 9.3-y ITT OS HR 0.71 (0.62–0.82); favorable OS HR 0.80 (0.59–1.09)[^1] | Supports first-line IO/IO for intermediate/poor-risk ccRCC. No direct comparison with IO/TKI doublets.[^1][^6] Motzer 2018 NEJM PMID 29562145[^1] |
| KEYNOTE-426 NCT02853331 | Untreated cc aRCC; N=861[^2] | Pembro 200 mg q3wk + axitinib 5 mg BID[^2] Pembrolizumab up to 35 cycles (~2 years); axitinib continuous until progression/toxicity or other protocol stopping decision; one component may continue if the other stops for toxicity.[^13] | Sunitinib 50 mg 4/2[^2] Repeat 6-week cycles until stopping criterion.[^13] | 12-mo OS 89.9% vs 78.3%; PFS 15.1 vs 11.1 mo; ORR 59.3% vs 35.7%. ≥5 y ORR 60.6% vs 39.6%[^2] Five-year readout: median DOR 23.6 vs 15.3 months; ongoing response at 60 months 26.0% vs 14.4%.[^13] | OS HR 0.53 (0.38–0.74) interim; ≥5 y OS HR 0.84 (0.71–0.99); PFS HR 0.69 (0.59–0.81)[^2] | OS/PFS benefit versus sunitinib supports an IO/TKI option. Does not rank IO/TKI doublets.[^2][^6] Rini 2019 NEJM PMID 30779529[^2] |
| CheckMate 9ER | Untreated cc aRCC; N=651[^3] | Nivo 240 mg q2wk + cabo 40 mg daily[^3] Nivolumab maximum 2 years; cabozantinib until progression/unacceptable toxicity.[^14] | Sunitinib 50 mg 4/2[^3] Repeat 6-week cycles until progression/unacceptable toxicity.[^14] | PFS 16.6 vs 8.3 mo; 12-mo OS 85.7% vs 75.6%; ORR 55.7% vs 27.1%; grade ≥3 AE 75.3% vs 70.6%[^3] Final 5.6-year follow-up: response ongoing at 60 months 22.0% vs 10.0%; median DOR not available in retrieved final abstract (not classified as not reported in the full paper).[^14] | PFS HR 0.51 (0.41–0.64); OS HR 0.60 (98.89% CI 0.40–0.89)[^3] | OS/PFS benefit versus sunitinib supports an IO/TKI option. Balance response need against TKI and immune toxicity.[^3][^6] Choueiri 2021 NEJM PMID 33657295[^3] |
| CLEAR | Untreated aRCC; N=1069 (3-arm)[^4] | Lenvatinib 20 mg daily + pembro 200 mg q3wk[^4] Pembrolizumab up to 35 cycles (~2 years); lenvatinib may continue thereafter; earlier progression/toxicity can end treatment.[^15] | Sunitinib 50 mg 4/2 (also lenvatinib 18 mg + everolimus arm)[^4] Repeat 6-week cycles; no fixed total cap for sunitinib specified in the retrieved final report.[^15] | PFS 23.9 vs 9.2 mo; grade ≥3 AE 82.4% vs 71.8%. Lenvatinib+everolimus OS not improved[^4] Final prespecified OS-analysis report (cutoff July 2022): median DOR 26.7 vs 14.7 months; median actual treatment duration 22.6 vs 7.8 months (a separate endpoint).[^15] | PFS HR 0.39 (0.32–0.49); OS HR 0.66 (0.49–0.88) vs sunitinib[^4] | OS/PFS benefit versus sunitinib with substantial toxicity. Not a head-to-head comparison with other IO/TKI doublets.[^4][^6] Motzer 2021 NEJM PMID 33616314[^4] |
| COSMIC-313 | Untreated IMDC int/poor ccRCC; N=855[^6] | Cabo 40 mg + nivo + ipi[^6] Nivolumab 3 mg/kg + ipilimumab 1 mg/kg q3wk ×4, then nivolumab 480 mg q4wk (maximum 2 years); cabozantinib until loss of clinical benefit/intolerable toxicity.[^16] | Placebo + nivo + ipi[^6] Same IO induction/maintenance and nivolumab cap; placebo follows the cabozantinib stopping rule.[^16] | Primary 12-mo PFS 57% vs 49%; final PFS 16.6 vs 11.2 mo; grade 3/4 TRAE 75% vs 43% at final[^6] Final report: median DOR 31.1 months vs not estimable; this does not establish superior durability for the triplet.[^16] | Primary PFS HR 0.73 (0.57–0.94); final PFS HR 0.82 (0.69–0.98); OS HR 1.02 (0.85–1.23)[^6] | PFS improvement without OS gain and greater toxicity does not support routinely adding cabozantinib to IO/IO.[^6][^7] Choueiri 2023 NEJM; final Ann Oncol — landscape row; practice point per guideline[^6][^7] |
| LITESPARK-005 | ccRCC after ICI + antiangiogenic; N=746[^5] | Belzutifan 120 mg daily[^5] Until progression/unacceptable toxicity, no fixed maximum.[^11] | Everolimus 10 mg daily[^5] Until progression/unacceptable toxicity, no fixed maximum.[^11] | Median PFS 5.6 vs 5.6 mo; 18-mo PFS 24.0% vs 8.3%; ORR 21.9% vs 3.5%; OS 21.4 vs 18.1 mo[^5] Final ESMO 2024 congress analysis (April 2024 cutoff): median DOR 19.3 vs 13.7 months; actual median treatment duration 7.6 vs 3.9 months. Separate from the earlier label analysis above.[^17] | OS HR 0.88 (0.73–1.07), NS[^5] | Post-ICI/antiangiogenic option with PFS/response benefit, without a demonstrated OS advantage.[^5] FDA Welireg label / LITESPARK-005 labeled population[^5] |
| LITESPARK-011; N=747 | Advanced ccRCC after PD-(L)1, including early post-adjuvant PD1 relapse.[^10] | Belzutifan 120 mg + lenvatinib 20 mg daily.[^10] Both daily until progression/unacceptable toxicity, no fixed maximum.[^11] | Cabozantinib.[^10] 60 mg orally daily until progression/unacceptable toxicity, no fixed maximum.[^11] | PFS 14.6 vs 10.6 months; ORR 53% vs 40%; final OS 33.7 vs 28.6 months.[^10] Earlier ASCO GU 2026 congress IA2 (April 9, 2025 cutoff): median DOR 23.0 vs 12.3 months among 195 vs 151 responders, combination vs cabozantinib; congress-level evidence.[^28] Current label response-duration landmark: 122/195 combination responders (63%) maintained response ≥12 months; this cited label passage does not supply paired comparator DOR or a median.[^11] | PFS HR 0.74 (95% CI 0.61–0.89); final OS HR 0.85 (0.70–1.03), not significant.[^10] | Post-PD-(L)1 combination option. PFS improved versus cabozantinib, but final OS was not significant.[^10][^11] FDA approval September 24, 2026; current label.[^10][^11] |
| CheckMate 025 NCT01668784 | ccRCC after 1–2 antiangiogenic; N=821[^6] | Nivo 3 mg/kg q2wk[^6] Until progression/toxicity/withdrawal; selected treatment beyond progression allowed with clinical benefit.[^18] | Everolimus 10 mg daily[^6] Until progression/toxicity/withdrawal; no fixed total cap.[^18] | OS 25.0 vs 19.6 mo; ORR 25% vs 5%; PFS 4.6 vs 4.4 mo[^6] Long-term follow-up (median 72 months): median DOR 18.2 vs 14.0 months.[^18] | OS HR 0.73 (98.5% CI 0.57–0.93); PFS HR 0.88 (0.75–1.03) NS[^6] | OS benefit in the historical post-VEGFR setting does not establish benefit from ICI rechallenge.[^6][^7] Historical post-VEGFR pathway per guideline framing[^6][^7] |
| TiNivo-2 NCT04987203 | aRCC after 1–2 lines including ICI; N=343[^6] | Tivozanib 0.89 mg + nivo 480 mg q4wk[^6] Tivozanib days 1–21 every 28 days until progression/toxicity; nivolumab maximum 2 years.[^19] | Tivozanib 1.34 mg[^6] Days 1–21 every 28 days until progression/toxicity.[^19] | PFS 5.7 vs 7.4 mo[^6] Median DOR 15.8 vs not reached months, immature at median 12-month follow-up; not evidence of superiority. Actual median treatment duration 6.3 vs 7.4 months.[^19] | PFS HR 1.10 (0.84–1.43)[^6] | Adding nivolumab after prior ICI did not improve PFS. Routine ICI rechallenge is not supported.[^6][^7] |

KEYNOTE-564 adjuvant (watch): pembro ×1 y vs placebo after nephrectomy; 5-y OS 87.7% vs 82.3%; OS HR 0.66 (0.48–0.90)[^6][^7]. Prior adjuvant PD-1 exposure informs metastatic sequencing[^6].

## Cytoreductive nephrectomy and metastasis-directed therapy

### Cytoreductive nephrectomy: who, and when?

For an asymptomatic synchronous primary with intermediate-risk disease requiring systemic therapy, generally start systemic treatment and reconsider deferred CN after benefit and reassessment. Do not routinely offer CN to poor-risk patients. Immediate CN remains a selected option for good performance status when systemic therapy is not immediately needed, or when oligometastases and the primary can all be completely treated. Symptoms from the renal primary require a separate local-control discussion. Modern IO-era randomized survival evidence remains pending; CARMENA and SURTIME used sunitinib.[^20][^21][^22]

| Evidence | Population / comparison | Intervention and total course | Key outcomes and duration endpoint | What it supports / limits |
|---|---|---|---|---|
| CARMENA updated analysis (2021); randomized, N=450 | Synchronous metastatic clear-cell RCC: sunitinib alone vs CN followed by sunitinib | CN is one operation; sunitinib 50 mg daily for 4 weeks on/2 off, until progression, unacceptable toxicity or withdrawal (no fixed cap), in both systemic-treatment arms.[^27] | Median OS 19.8 vs 15.6 months, sunitinib alone vs CN→sunitinib; HR 0.97 (95% CI 0.79–1.19), noninferiority maintained. DOR not supplied in this abstract and is not the principal CN decision endpoint.[^21] | Systemic therapy alone is reasonable when treatment is required; post hoc IMDC subgroups do not establish a universal surgery rule. Sunitinib-era trial, not IO-era proof.[^21] |
| SURTIME (2019); randomized, N=99 | Immediate CN→sunitinib vs deferred CN after initial sunitinib | Deferred arm: three 6-week cycles (~18 weeks), then CN if appropriate, then further sunitinib. Immediate arm: CN then systemic therapy; no fixed total course established by the retrieved report.[^22] | 28-week progression-free rate 42% immediate vs 43% deferred. Exploratory secondary median OS 15.0 vs 32.4 months (deferred vs immediate HR 0.57, 95% CI 0.34–0.95). DOR is not this timing study’s principal endpoint.[^22] | Under-accrued (planned N=458); primary endpoint changed. Supports selecting out early systemic progressors before surgery, not a confirmatory survival benefit for deferred CN.[^22] |

### MDT: distinguish delaying systemic therapy from treating oligoprogression

Restage before complete metastasectomy or ablative radiotherapy to exclude rapid or widespread progression. Discuss feasibility of treating every relevant site, performance status, disease-free interval, symptoms and systemic urgency. MDT can offer local control and, in selected patients, defer a systemic start or switch; it has not established an overall-survival advantage over contemporary systemic therapy. Limited progression on an otherwise effective regimen is a different indication from treatment-naïve oligometastatic disease. Bone/brain lesions may also warrant site-directed treatment for local control or symptoms.[^20][^23][^24]

| Evidence / setting | Population and total intervention duration | Key outcomes, including the correct duration endpoint | Interpretation |
|---|---|---|---|
| Tang et al., 2025 phase II; systemic-therapy deferral | Single-centre, single-arm; 121 enrolled/120 treated; ccRCC with 1–5 metastases, ECOG 0–2. MDT to all disease with repeat MDT for limited progression; no fixed cumulative number of courses specified in the retrieved abstract.[^23] | Median PFS 17.7 months (95% CI 14.9–22.4); systemic-therapy-free survival 34.0 months (28.3–54.1), median follow-up 36.3 months. Grade 3–4 possibly related adverse events 7% (8/120). These are PFS/STFS, not DOR.[^23] | Selected patients may defer systemic therapy; no randomized comparator or demonstrated OS noninferiority. Full-text fractionation/eligibility details were not accessible in this retrieval.[^23] |
| Hannan et al., 2022 phase II; oligoprogression during systemic therapy | Single-arm N=20; ≤3 progressing lesions comprising ≤30% of sites, on first–fourth systemic line; poor IMDC risk excluded. SAbR in 1, 3 or 5 fractions; repeat courses if further limited progression remained amenable; continue current systemic treatment with protocol-permitted short holds.[^24] | Current systemic therapy extended >6 months in 70% (14/20; 95% CI 49.9–90.1). Median from SAbR to new systemic treatment/death 11.1 months (4.5–19.3); one grade 3 GI toxicity. This is time to a systemic switch/death, not DOR.[^24] | May preserve an otherwise effective regimen in selected oligoprogression. Small, nonrandomized trial; not a substitute for changing therapy with widespread progression.[^24] |

Clinic discussion: upfront versus deferred CN; all-site MDT versus symptom-directed treatment; systemic treatment now versus monitored deferral; procedural toxicity and opportunity cost; imaging and triggers for systemic start/switch. Record the MDT decision and reassessment plan. Do not extrapolate post-metastasectomy TKI use as an adjuvant benefit; M1 NED pembrolizumab eligibility is a separate adjuvant question.[^20]

## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| Histology (clear-cell vs non-clear) | Primary frame for applying 1L doublet evidence[^6][^7] | Non-clear-cell randomized first-line landscape still thinner than clear-cell[^6][^7] | Clear-cell: use IO/IO or IO/VEGFR doublets as on this page; non-clear: trial or individualized approach without transplanting clear-cell effect sizes[^6][^7]. | Sarcomatoid features may favor IO-containing regimens but do not replace IMDC/histology counseling[^6][^7]. |
| IMDC risk | Practical 1L selector (especially for nivo/ipi intermediate/poor)[^1][^6][^7] | — | Intermediate/poor: durability/CR discussion often favors nivo/ipi; any-risk response need may favor PD-1/VEGFR[^1][^2][^3][^4]. | Does not rank IO/VEGFR doublets head-to-head[^6][^7]. |
| PD-L1 | Not the primary selector for these doublets[^1][^2] | Exploratory correlatives in 1L ICI trials[^1][^2] | Does not choose among approved doublets in routine clinic[^1][^2]. | No validated threshold for regimen selection on this page[^1][^2]. |
| Angiogenesis / T-cell expression signatures | Not used for routine regimen choice[^2] | KEYNOTE-426 exploratory: TcellinfGEP and angiogenesis signatures associated with outcomes[^2] | Does not change first-line doublet selection today[^2]. | Exploratory analyses only; no practice-ready cutoffs on this page[^2]. |
| Germline (VHL, FH, etc.) | Consider for non-clear histology or hereditary-syndrome features[^6][^9] | Broader hereditary panels when indicated[^6][^9] | Informs genetic counseling and selected targeted pathways; not required to start 1L IO doublets in sporadic ccRCC[^6][^9]. | Does not replace IMDC or histology for 1L IO selection[^6][^7]. |

## Upcoming research

Field direction: first-line IO doublets remain the core; HIF-2 (belzutifan) is moving earlier and into combinations, adjuvant pembrolizumab exposure changes relapse counseling, and non-clear-cell randomized first-line data remain thinner than clear-cell[^5][^6][^7].

| Program or theme | Why it may change care | Evidence status |
|---|---|---|
| Relapse after adjuvant pembrolizumab (KEYNOTE-564) | Changes subsequent IO/VEGFR and trial eligibility counseling[^6][^7]. | Adjuvant SOC established; relapse-path sequencing still evolving in practice[^6][^7]. |
| Earlier / combination HIF-2 (belzutifan) | Could move HIF-2 ahead of current later-line use[^5][^6]. | Later-line peer-reviewed/label evidence; earlier combinations not a 1L default in this pack[^5][^6]. |
| Non-clear-cell randomized first-line landscape | Would define histology-specific doublets[^6][^7]. | Not retrieved as a dedicated landscape on this page[^6][^7]. |
| PROBE (NCT04510597) / NORDICSUN (NCT03977571) | Test the contribution/timing of CN in an IO-based treatment era.[^25][^26] | Recruiting in registry records retrieved October 21, 2026; no efficacy results inferred.[^25][^26] |
| COSMIC-313 triplet | Triplet did not improve OS versus doublet in retrieved sources[^6][^7]. | Negative OS for the triplet; not a care-changing upgrade[^6][^7]. |



## Guideline references

- [NCCN Kidney Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1440)
- [EAU Renal Cell Carcinoma guideline](https://uroweb.org/guidelines/renal-cell-carcinoma/chapter/disease-management)
- [ESMO RCC guideline](https://doi.org/10.1016/j.annonc.2024.05.537)
- [AUA localized renal mass guideline](https://pubmed.ncbi.nlm.nih.gov/34115531/)

## Sources

1. [Motzer et al. (2018). CheckMate 214. *New England Journal of Medicine*. PMID: 29562145](https://pubmed.ncbi.nlm.nih.gov/29562145/)
2. [Rini et al. (2019). KEYNOTE-426. *New England Journal of Medicine*. PMID: 30779529](https://pubmed.ncbi.nlm.nih.gov/30779529/)
3. [Choueiri et al. (2021). CheckMate 9ER. *New England Journal of Medicine*. PMID: 33657295](https://pubmed.ncbi.nlm.nih.gov/33657295/)
4. [Motzer et al. (2021). CLEAR. *New England Journal of Medicine*. PMID: 33616314](https://pubmed.ncbi.nlm.nih.gov/33616314/)
5. [FDA Welireg label, revised 2025](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/215383s012lbl.pdf)
6. [NCCN Kidney Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1440)
7. [EAU Renal Cell Carcinoma guideline](https://uroweb.org/guidelines/renal-cell-carcinoma/chapter/disease-management)
8. [ESMO RCC guideline](https://doi.org/10.1016/j.annonc.2024.05.537)
9. [AUA localized renal mass guideline](https://pubmed.ncbi.nlm.nih.gov/34115531/)

10. [FDA September 24, 2026 belzutifan/lenvatinib approval](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-belzutifan-combination-lenvatinib-advanced-renal-cell-carcinoma-clear-cell-component). Efficacy and Safety; Recommended Dosage; retrieved 2026-10-19.
11. [WELIREG current US prescribing information](https://www.merck.com/product/usa/pi_circulars/w/welireg/welireg_pi.pdf). Full text; §§1.2,2.1–2.2,5.1–5.3,6.1/Tables8–9,14.2; retrieved 2026-10-19.

12. [Tannir et al. (2024). CheckMate 214 eight-year follow-up. Annals of Oncology. PMID 39098455](https://pmc.ncbi.nlm.nih.gov/articles/PMC11907766/). full-text; Methods: Patients and study design; Results/Figures 1–2, DOR; retrieved 2026-10-21.
13. [Rini et al. (2025). KEYNOTE-426 five-year survival and biomarker analyses. Nature Medicine. PMID 40750932](https://pmc.ncbi.nlm.nih.gov/articles/PMC12532709/). full-text; Methods: treatment/randomization; Results and Figure 2e; retrieved 2026-10-21.
14. [Motzer et al. (2026; ePub 2025). CheckMate 9ER final follow-up. Annals of Oncology. PMID 40998092](https://pubmed.ncbi.nlm.nih.gov/40998092/). abstract-only; Abstract: Methods/Results, 60-month response persistence; full text retrieval unsuccessful; retrieved 2026-10-21.
15. [Motzer et al. (2024). CLEAR final prespecified overall survival analysis. JCO. PMID 38227898](https://pmc.ncbi.nlm.nih.gov/articles/PMC11095851/). full-text; Methods; Results treatment exposure and tumor response; Figure 1C; retrieved 2026-10-21.
16. [Choueiri et al. (2026). COSMIC-313 final results. Annals of Oncology. PMID 41720427](https://pmc.ncbi.nlm.nih.gov/articles/PMC13463394/). full-text; Methods: treatment; Table 1: response duration; cutoff May 9, 2024; retrieved 2026-10-21.
17. [Rini et al. (2024). LITESPARK-005 final analysis. ESMO LBA74](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2024_abstracts/LBA74.html.pdf). conference-abstract; Results/table; cutoff April 15, 2024; congress-level evidence; retrieved 2026-10-21.
18. [Motzer et al. (2020). CheckMate 025 long-term follow-up. Cancer. PMID 32673417](https://pmc.ncbi.nlm.nih.gov/articles/PMC8415096/). full-text; Methods; Results antitumor activity/Figure 2; retrieved 2026-10-21.
19. [Choueiri et al. (2024). TiNivo-2. Lancet. PMID 39284329](https://pmc.ncbi.nlm.nih.gov/articles/PMC12208211/). full-text; Methods procedures; response table and treatment exposure; retrieved 2026-10-21.
20. [EAU Renal Cell Carcinoma Guidelines (2026)](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-Guidelines-on-Renal-Cell-Carcinoma-2026.pdf). full-text; Chapter 4 TNM; §§7.4.1–7.4.2, CN and local therapy recommendations; retrieved 2026-10-21.
21. [Méjean et al. (2021). Updated CARMENA analysis. European Urology. PMID 34187771](https://pubmed.ncbi.nlm.nih.gov/34187771/). abstract-only; Abstract: updated survival and limitations; stopping rules unavailable; retrieved 2026-10-21.
22. [Bex et al. (2019). SURTIME. JAMA Oncology. PMID 30543350](https://pmc.ncbi.nlm.nih.gov/articles/PMC6439568/). full-text; Methods trial design/treatments; Results primary and secondary outcomes; retrieved 2026-10-21.
23. [Tang et al. (2025). MDT without systemic therapy for oligometastatic ccRCC. Lancet Oncology. PMID 40915303](https://pubmed.ncbi.nlm.nih.gov/40915303/). abstract-only; Abstract Methods/Findings; full-text fractionation details inaccessible; retrieved 2026-10-21.
24. [Hannan et al. (2022). SAbR for oligoprogressive metastatic kidney cancer. European Urology Oncology. PMID 34986993](https://pmc.ncbi.nlm.nih.gov/articles/PMC9090939/). full-text; Methods eligibility/SAbR; Results primary and secondary outcomes; retrieved 2026-10-21.
25. [PROBE registry NCT04510597](https://clinicaltrials.gov/study/NCT04510597). registry; Status module and design/intervention; recruiting October 21, 2026; retrieved 2026-10-21.
26. [NORDICSUN registry NCT03977571](https://clinicaltrials.gov/study/NCT03977571). registry; Status module and design/intervention; recruiting October 21, 2026; retrieved 2026-10-21.

27. [CARMENA registry NCT00930033](https://clinicaltrials.gov/study/NCT00930033). Registry detailed description: dose, 4/2 schedule and stopping rules; retrieved 2026-10-21.
28. [Motzer et al. LITESPARK-011, ASCO GU 2026 presentation](https://www.eisaimedicalinformation.com/-/media/Files/EisaiMedicalInformation/Oncology/Congress-Materials/ASCO-GU-2026/Motzer_LS011_ASCO-GU-2026_Presented.pdf?hash=1b715df1-384d-4b8a-aaaf-bc65a9f6dd93). Slide 12: DOR, IA2 April 9, 2025 cutoff; congress-only; retrieved 2026-10-21.


29. [EAU Renal Cell Carcinoma Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-Guidelines-on-Renal-Cell-Carcinoma-2026.pdf). Full text; retrieved 2026-10-21; passages read 2026-10-21. Supporting location: Chapters 4–6: TNM, diagnostic evaluation, genetic assessment, molecular markers and Table 6.3 prognostic models; Chapter 7 treatment.
30. [KEYTRUDA US prescribing information, current October 2026](https://www.merck.com/product/usa/pi_circulars/k/keytruda/keytruda_pi.pdf). Full text; retrieved 2026-10-21; passages read 2026-10-21. Supporting location: §§1.16,2.2–2.3,5.1: RCC indications, dose/duration and immune-toxicity management.
31. [OPDIVO US prescribing information](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=f570b9c4-6846-4de2-abfa-4d0a4ae4e394). Full text; retrieved 2026-10-19; passages read 2026-10-21. Supporting location: §§1 RCC,2.2–2.3,5.1: indication, dosing, component stopping and immune-toxicity management.
32. [CABOMETYX US prescribing information](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5). Full text; retrieved 2026-10-19; passages read 2026-10-21. Supporting location: §§1.1,2.1–2.6/Tables1–4,5: RCC dosing, food/interactions, organ function and toxicity modifications.
33. [LENVIMA US prescribing information, September 2026](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=f4bedd21-efde-44c6-9d9c-b48b78d7ed1e). Full text; retrieved 2026-10-19; passages read 2026-10-21. Supporting location: §§1.2,2.3–2.6/Tables1–3,5.1–5.14: dosing, BP/liver/thyroid monitoring, proteinuria, cardiac and organ-function precautions.
34. [WELIREG US prescribing information, September 2026](https://www.merck.com/product/usa/pi_circulars/w/welireg/welireg_pi.pdf). Full text; retrieved 2026-10-19; passages read 2026-10-21. Supporting location: §§1.2,2.1–2.2/Table2,5.1–5.4,7: indication, duration, setting-specific anemia thresholds, hypoxia and interactions.
35. [INLYTA US prescribing information](https://labeling.pfizer.com/ShowLabeling.aspx?id=759). Full text; retrieved 2026-10-21; passages read 2026-10-21. Supporting location: §§1,2.1–2.4/Tables1–3,5,7: RCC eligibility, dose/schedule, combination liver-toxicity and BP rules.

36. [LITESPARK-012, ESMO 2026 abstract 3586O](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/3586O.html.pdf). conference abstract PDF; retrieved 2026-10-27. Supporting location: Methods; Results including table.
37. [Rini et al. LITESPARK-012, Annals of Oncology 2026, PMID 42927856](https://pubmed.ncbi.nlm.nih.gov/42927856/). journal abstract only; retrieved 2026-10-27. Supporting location: Abstract Participants and methods, Results and Conclusions; DOI 10.1016/j.annonc.2026.10.1281.
38. [LITESPARK-011 final analysis, ESMO 2026 abstract 3587O](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/3587O.html.pdf). conference abstract PDF; retrieved 2026-10-27. Supporting location: Methods; Results and table.
39. [Heng et al. LITESPARK-011 final analysis, Annals of Oncology 2026, PMID 42927855](https://pubmed.ncbi.nlm.nih.gov/42927855/). journal abstract only; retrieved 2026-10-27. Supporting location: Abstract Participants and methods; Results; DOI 10.1016/j.annonc.2026.10.109.
40. [Pal et al. XmAb819, ESMO 2026 abstract 3588O](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/3588O.html.pdf). conference abstract PDF; retrieved 2026-10-27. Supporting location: Methods and Results.

## Changelog

- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and revised it after round-1 review; merged the duplicate Therapy sequencing section under Sequencing across lines; moved the September 2026 post-PD1 update from Surveillance to the end of Treatment selection as After PD-1 therapy, with "As of September 2026" added to its first sentence; retitled the two ESMO 2026 Landmark evidence headings and added the ESMO 2026 label inline to the XmAb819 row; added source-audit ledger entries for Sources 1–9 (not re-verified). No clinical text changed. Independent review pending.
- 2026-10-27: Added source-verified ESMO 2026 kidney readouts, analysis-specific treatment duration and response-duration reporting, interpretation and paired counseling. Scope limited to these additions. Independent specialist/editor review pending.

- 2026-10-26: Presentation update. Made takeaway/interpretation explicit in landmark evidence tables, retaining cited outcomes, applicability limits and clinical review dates.
- 2026-10-21: Added source-verified staging, workup, commercial-testing boundaries and practical regimen/monitoring sections; reorganized diagnosis/treatment headings and updated paired counseling. Scope is these additions; unchanged legacy outcomes are not re-certified.
- 2026-10-21: Implemented Alex’s CN/MDT request with setting-specific selection, CARMENA/SURTIME and modern MDT evidence, pending IO-era trials, disease definition, and component-specific treatment duration/DOR additions. Kept access gaps and analysis dates explicit; other legacy readouts/figures retain prior scope.
- 2026-10-19: Added LITESPARK-011/current post-PD1 belzutifan-lenvatinib eligibility, PFS/final OS, dose and label safety; separated this combination from older belzutifan-monotherapy prior-VEGFR requirements. Legacy readouts were not re-audited.
- 2026-09-22: Clarified response-assessment vs prolonged-response imaging schedule; expanded Biomarkers to five-column table (histology, IMDC, PD-L1, expression signatures, germline); mirrored extended-interval language in paired dotphrase.
- 2026-09-22: Renamed Upcoming trial results to Upcoming research; reframed for ongoing trials and field direction.
- 2026-09-22: Named everolimus as the LITESPARK-005 comparator in belzutifan monitoring rates; mirrored comparator-named efficacy counseling in the paired dotphrase.
- 2026-09-22: Added line-level source superscripts ([^n]) linked to numbered Sources.
- 2026-09-22: Added Surveillance and treatment de-escalation section; strengthened quantified benefit counseling in dotphrase.
- 2026-09-21: Added trial- and label-verified named monitoring rates for every listed IO/IO, IO/VEGFR, and belzutifan regimen.
- 2026-09-21: Added therapy sequencing and regimen-level on-treatment monitoring for IO/IO, each listed IO/VEGFR doublet, and belzutifan.
- 2026-09-21: Renamed the prospective-evidence section to Upcoming trial results.
- 2026-09-21: Removed Bottom line; added a compact Guidelines table and disease → setting page framing. No treatment recommendations or trial statistics changed.
- 2026-09-21: Weekly skim — no practice-changing updates since last review.
- 2026-09-14: expanded from stub; landscape table with both-arm outcomes for 1L doublets, COSMIC-313 no OS, LITESPARK-005, TiNivo-2, KEYNOTE-564 watch
- 2026-09-14: initial stub

- 2026-10-21: Independent specialist review clarified lenvatinib starting doses and both-component cardiac-dysfunction actions.

- 2026-10-21: Independent journal editor consolidated repeated treatment-selection and cardiac-monitoring text without changing the retained rules.
