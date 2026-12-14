# Bladder / urothelial → Metastatic urothelial carcinoma

Last reviewed: 2026-10-27
Next review: 2027-01-25
Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor. Earlier scope: 2026-10-27 ESMO 2026 additions and paired counseling only. Earlier scopes remain in the source ledger, including existing VOLGA where applicable. Unchanged clinical content is not recertified.
Owner: GU clinic
Purpose: Disease → setting page for locally advanced or metastatic urothelial carcinoma
Status: expanded clinical reference — independent specialist and editorial review required before publication

## Diagnosis

Advanced urothelial carcinoma here means unresectable locally advanced disease being managed with systemic therapy or distant metastatic disease, arising in bladder or another urothelial site. For bladder TNM, M1a denotes nonregional nodes beyond the common iliacs and M1b other distant metastases. Regional node-positive M0 disease is not automatically M1. The first-line, maintenance and post-treatment populations below are separate clinical states; eligibility criteria such as cisplatin fitness or a 12-month perioperative relapse interval belong to the specific trial, not the definition of metastatic disease.[^1][^2][^27]

### Clinical boundaries
- Unresectable locally advanced or metastatic urothelial carcinoma[^10][^11].
- Record cisplatin eligibility, prior perioperative/adjuvant IO or EV, sites (liver), neuropathy, glycemic status, FGFR3, HER2 IHC, PD-L1 (less central for EV+pembro)[^1][^7][^8][^10].

## Staging and risk classification

Use the 2025 UICC TNM, 9th edition, as presented in EAU 2026; distinguish clinical cTNM from postoperative pTNM and post-neoadjuvant ypTNM.[^48]

| Anatomic group | Definition / decision boundary[^48] |
|---|---|
| T2 | Muscularis-propria invasion; T2a inner half, T2b outer half.[^48] |
| T3 | Perivesical tissue invasion; T3a microscopic, T3b macroscopic.[^48] |
| T4 | T4a adjacent prostate stroma/seminal vesicles/uterus/vagina; T4b pelvic or abdominal wall.[^48] |
| Regional nodes / metastases | N1 single true-pelvic node; N2 multiple true-pelvic nodes; N3 common iliac nodes. M1a nonregional nodes; M1b other distant sites.[^48] |

Resectability, renal function and ECOG status determine treatment eligibility; they are not TNM categories.[^48]

## Workup

| Assessment | When / why | Decision consequence |
|---|---|---|
| Pathology / local assessment | Review TURBT with detrusor muscle, grade, CIS, lymphovascular invasion and subtype; expert GU review for variant histology. | Establish muscle invasion and whether conventional-UC evidence applies.[^48] |
| Anatomic staging | CT chest/abdomen/pelvis including urographic evaluation; MRI when needed for local extent or contrast limitations. | Separate local/regional M0 disease from distant spread; document sites before therapy.[^48] |
| Conditional imaging | Bone imaging for suspicious symptoms/findings; brain imaging for neurologic symptoms. | Routine bone/brain screening is not required for otherwise asymptomatic conventional MIBC; small-cell disease has a separate staging approach.[^48] |
| Treatment fitness | ECOG, frailty/comorbidity, renal function, hearing, neuropathy, cardiac status; CBC, chemistry/electrolytes and hepatic tests before systemic therapy. | Select cisplatin, ADC/ICI or local therapy; address obstruction and reassess renal function when relevant.[^48][^46] |
| Prior exposure and target selection | Record every prior EV, platinum and ICI course, last dose, response, residual toxicity and reason for stopping; obtain FGFR3 testing and HER2 IHC before later-line selection. | A label-eligible drug is not automatically evidence-supported rechallenge after the same agent.[^48][^44][^45] |


## Commercial tests

| Test / assay | Indication, specimen and timing | Evidence and management consequence | Limitations |
|---|---|---|---|
| therascreen FGFR RGQ RT-PCR Kit / indication-matched tissue testing | Tumor tissue, ideally early in metastatic workup; verify the reported variant against susceptible FGFR3 alterations and the current CDx listing. | Selects erdafitinib after progression on ≥1 systemic line; do not use before PD-(L)1 in an eligible patient who has not received it.[^44][^50] | A broad-panel FGFR2 result or FGFR3 variant of uncertain significance is not equivalent to the current susceptible-FGFR3 indication; targeted panels do not cover every alteration.[^44][^50] |
| HER2 IHC | Tumor tissue with explicit assay/scoring and IHC category. | IHC3+ supports the tumor-agnostic T-DXd pathway after prior systemic therapy when no satisfactory alternative exists.[^45] | No FDA-approved pan-solid-tumor IHC3+ companion test was available in the retrieved label. IHC2+, ERBB2 amplification alone and HER2 mutation alone do not meet this UC indication.[^45] |
| PD-L1 IHC / Nectin-4 assays | Do not delay EV/pembrolizumab to obtain a test not required by its label. | Neither is a mandated selector for US EV/pembrolizumab; Nectin-4 predictive assays remain investigational.[^40][^48] | PD-L1 assays/cutoffs are setting- and jurisdiction-specific; a negative assay does not establish ICI futility.[^48] |
| Plasma MRD assays | Distinguish molecular surveillance from actionable metastatic tissue testing. | Signatera CDx clinical utility here is established in the separate post-cystectomy MRD-adjuvant setting.[^51] | No validated ctDNA stopping rule for EV/pembrolizumab is supplied by that approval; maintain clinical/radiographic assessment.[^51][^40] |


## Treatment selection and sequencing

```algorithm
title: Locally advanced or metastatic urothelial carcinoma
? First line, untreated la/mUC
  - EV + pembrolizumab eligible
    EV + pembrolizumab (pembrolizumab ≤2 years); check neuropathy, glucose {EV-302}[^1][^7][^28]
  - Cisplatin-eligible, EV + pembrolizumab not used
    Nivolumab + GC up to 6 cycles -> Nivolumab maintenance, 2 years total {CheckMate 901}[^2][^31]
  - EV + pembrolizumab not used, platinum-eligible
    Gemcitabine + cisplatin or carboplatin, 4–6 cycles -> No progression: avelumab maintenance {JAVELIN Bladder 100}[^3][^46][^47][^48]
  - Not eligible for any platinum, EV + pembrolizumab unsuitable
    Pembrolizumab up to 24 months (on label)[^41]
? Subsequent therapy, matched to prior therapy and biomarkers
  - After platinum + PD-(L)1, no prior EV
    EV monotherapy {EV-301}[^4]
  - After platinum, no prior PD-1
    Pembrolizumab, maximum 24 months {KEYNOTE-045}[^11][^35][^41]
  - Susceptible FGFR3 alteration, after ≥1 systemic line
    Erdafitinib; after PD-(L)1 when eligible {THOR}[^5][^8]
  - HER2 IHC 3+, prior therapy, no satisfactory alternative
    T-DXd (accelerated tumor-agnostic label) or HER2 ADC trial[^11][^45]
  - Progression after EV + pembrolizumab
    Reassess FGFR3, HER2, trials; no established sequence[^1][^5][^8]
```

| Clinical context | Option | Key inclusion | Typical course |
|---|---|---|---|
| Untreated la/mUC | EV plus pembrolizumab[^1] | Assess neuropathy, glucose, organ function, and prior perioperative exposure[^7]. | EV days 1 and 8 plus pembrolizumab every 3 weeks in EV-302[^1]. |
| Cisplatin-eligible untreated la/mUC not using EV plus pembrolizumab | Nivolumab plus GC[^2] | CheckMate 901-type cisplatin fitness[^2]. | GC induction then nivolumab maintenance per trial[^2]. |
| No progression after platinum | Avelumab maintenance[^3] | JAVELIN Bladder 100 population[^3]. | Continue until progression or unacceptable toxicity[^3]. |
| Subsequent therapy | EV, biomarker-directed therapy, trial, or supportive care[^4][^5][^10] | Match prior therapy and FGFR/HER2 status[^5][^8]. | Regimen-specific[^7][^8]. |
- FGFR3-altered after ≥1 line including PD-(L)1: erdafitinib (THOR cohort 1)[^5]. Do not use erdafitinib in PD-(L)1-naive eligible patients (FDA limitation; THOR cohort 2 OS HR 1.18 vs pembro)[^8].
- HER2-expressing: discuss T-DXd / other HER2 ADCs as trial or label-permitted tumor-agnostic options; RC48-C016 is not a verified US SOC in this pack[^10][^11].
- After platinum, pembrolizumab vs chemo (KEYNOTE-045) if no prior PD-1[^10][^11].

### Sequencing across lines

| Starting point or prior exposure | Next treatment order | Branch point / evidence boundary |
|---|---|---|
| Untreated la/mUC | EV plus pembrolizumab is the default sequence in this page for many patients[^1]. | Record baseline neuropathy, glycemic status, and prior perioperative EV or immune-checkpoint inhibitor before starting[^7]. |
| Untreated cisplatin-eligible disease when EV plus pembrolizumab is not used | Nivolumab plus GC induction → nivolumab maintenance[^2]. | CheckMate 901 is a cisplatin-eligible regimen; it is not the platinum-induction → avelumab sequence[^2][^3]. |
| Platinum induction without progression | Start avelumab maintenance rather than observation alone[^3]. | Applies after 4–6 cycles of gemcitabine plus cisplatin or carboplatin in JAVELIN Bladder 100[^3]. |
| Progression after platinum plus PD-(L)1 without prior EV | EV monotherapy[^4]. | EV-301 directly studied this post-platinum, post-PD-(L)1 setting[^4]. |
| Progression after EV plus pembrolizumab | Reassess FGFR3/HER2 and trial eligibility; use a biomarker-matched or non-cross-resistant option when its own label criteria are met[^5][^8][^10]. | A preferred post-EV plus pembrolizumab sequence is not established by a randomized phase 3 trial in this source set; do not assume EV monotherapy is evidence-based after EV-containing first line[^1][^10]. |
| FGFR3-altered disease after PD-(L)1 | Erdafitinib[^5]. | THOR cohort 1 supports this after prior PD-(L)1; it does not support substituting erdafitinib for an eligible first PD-1 pathway[^5][^8]. |

## Approved drugs and regimens

US regulatory status checked 2026-10-21; guideline-supported off-label regimens are identified separately. Doses below are adult starting regimens; component-specific modification rules follow.

| Regimen | Exact setting / role | Dose, route, schedule and total duration | Administration and restrictions |
|---|---|---|---|
| EV + pembrolizumab | US FDA: adult locally advanced/metastatic UC; pivotal first-line evidence excludes prior EV/ICI | EV 1.25 mg/kg IV over 30 min (max 125 mg), days 1, 8 q21d + pembrolizumab 200 mg IV q3wk or 400 mg q6wk; EV until progression/unacceptable toxicity; pembrolizumab up to 24 months | Give EV before pembrolizumab; no PD-L1 requirement; baseline neuropathy, diabetes and hepatic status can change choice[^40][^41] |
| Nivolumab + gemcitabine/cisplatin | US FDA: first-line unresectable/metastatic UC; cisplatin-fit population | Nivolumab 360 mg IV q3wk + gemcitabine 1000 mg/m² IV days 1, 8 + cisplatin 70 mg/m² IV day 1; Up to6 induction cycles; then nivolumab240 mg q2wk or 480 mg q4wk; total nivolumab≤2 years or progression/toxicity | Nivolumab before chemotherapy; a planned nivolumab-maintenance sequence, not avelumab after nivolumab[^42] |
| Avelumab maintenance | US FDA: la/mUC without progression after first-line platinum chemotherapy | 800 mg IV over 60 min q2wk; Until progression/unacceptable toxicity; no fixed2-year cap | Antihistamine + acetaminophen before first 4 infusions; subsequent premedication guided by reactions[^43] |
| EV monotherapy | US FDA: prior PD-(L)1 and platinum, OR cisplatin-ineligible after ≥1 prior line; does not establish EV rechallenge | 1.25 mg/kg IV (max 125 mg) days 1, 8, 15 q28d; Until progression/unacceptable toxicity | Different schedule from combination EV; residual neuropathy may preclude it[^40] |
| Pembrolizumab monotherapy | US FDA: any-platinum-ineligible la/mUC, or progression during/after platinum or within 12 months of perioperative platinum | 200 mg IV q3wk or 400 mg IV q6wk; Until progression/toxicity, maximum 24 months | Not a proven ICI-rechallenge strategy after perioperative or metastatic pembrolizumab; no PD-L1 condition in these US indications[^41] |
| Erdafitinib | US FDA: susceptible FGFR3 la/mUC progressing after ≥1 systemic line; PD-(L)1-naïve eligible patients should first receive PD-(L)1 therapy | 8 mg orally daily, potentially 9 mg after days 14–21 assessment; Until progression or unacceptable toxicity | Swallow whole, with/without food; FDA-approved CDx selection; no extra dose after vomiting; ocular/phosphate actions below[^44] |
| Trastuzumab deruxtecan | US FDA accelerated tumor-agnostic: unresectable/metastatic HER2 IHC3+ solid tumor after prior systemic therapy, no satisfactory alternative | 5.4 mg/kg IV q3wk; Until progression or unacceptable toxicity | Initial infusion 90 min, subsequent 30 min if tolerated; prophylactic antiemetics; do not substitute gastric 6.4 mg/kg dosing or expand to IHC2+ UC[^45] |
| Other FDA-labeled post-platinum ICIs | Nivolumab or avelumab: la/mUC progressing during/after platinum or within 12 months of perioperative platinum; distinguish from avelumab maintenance | Nivolumab 240 mg IV q2wk or 480 mg q4wk (30-minute infusion); avelumab 800 mg IV q2wk (60-minute infusion); until progression/unacceptable toxicity | These labels do not establish routine ICI rechallenge after PD-(L)1. Avelumab antihistamine/acetaminophen before first 4 infusions; use component-specific immune/infusion monitoring.[^42][^43] |

### Guideline-supported chemotherapy / investigational alternatives

| Regimen | Exact setting / role | Dose, route, schedule and total duration | Administration and restrictions |
|---|---|---|---|
| Gemcitabine–cisplatin | Guideline-supported platinum option when fit; after EV/P evidence is nonrandomized | Gemcitabine 1000 mg/m² IV days 1, 8 + cisplatin 70 mg/m² IV day 1 q21d; Finite course, usually 4–6 cycles in advanced-UC pathways; reassess each cycle rather than continue indefinitely | Cisplatin hydration/antiemetics; assess GFR, hearing, neuropathy and cardiac fitness; use protocol-specific renal modifications[^46] |
| Gemcitabine–carboplatin | Guideline-supported off-label combination for cisplatin-unfit advanced UC; post-EV/P evidence is nonrandomized | Gemcitabine 1000 mg/m² IV days 1, 8 + carboplatin AUC 5 IV day 1 every 21 days; Usually up to 6 cycles; earlier stop for progression/toxicity | Calculate carboplatin by renal function; antiemetic prophylaxis; do not infer equivalence to cisplatin or use as equivalent curative NAC[^47][^48] |
| Docetaxel | Guideline-supported off-label later-line UC when preferred options/trials are unsuitable | 75 mg/m² IV over 60 min every 21 days; Until progression/unacceptable toxicity | Dexamethasone 8 mg orally twice daily for 3 days starting day before; consider lower initial dose for frailty; hepatic dysfunction and neuropathy may preclude use[^49][^48] |

Sacituzumab govitecan is not an active US UC indication after its withdrawal; clinical trials remain important after EV/P.[^48]



## Counseling, toxicity, and monitoring

### Prescribing checks and actions

| Regimen / issue | Baseline and on-treatment checks | Hold, modify, stop and counseling |
|---|---|---|
| EV: skin, neuropathy and glucose | Check skin and sensory/motor symptoms before dosing; closely monitor glucose in diabetes/risk states. Review concurrent dual P-gp/strong CYP3A4 inhibitors. Avoid moderate/severe hepatic impairment. | Hold EV if glucose >250 mg/dL until ≤250. Grade 2 neuropathy: hold to ≤1; resume same dose first occurrence, reduce on recurrence. Grade ≥3: permanently stop. Suspected SJS/TEN: immediately hold and obtain specialist assessment; confirmed SJS/TEN, grade 4 or recurrent grade 3 skin toxicity: permanently stop. Dose levels 1.25→1→0.75→0.5 mg/kg (caps 125→100→75→50 mg). Counsel that neuropathy may persist.[^40] |
| EV: pulmonary/ocular symptoms | Ask about cough/dyspnea and visual change; consider lubricating drops for dry eye. | Hold grade 2 pneumonitis to ≤1; permanently stop grade ≥3. New respiratory symptoms require urgent assessment because EV and pembrolizumab can both cause pneumonitis; component attribution must be assessed.[^40] |
| PD-1/PD-L1 component | Liver enzymes, creatinine and thyroid function at baseline and periodically; review bowel, respiratory, endocrine, skin and neurologic symptoms at each treatment encounter. | No dose reduction. Hold grade 2 pneumonitis; permanently stop grade 3–4. Pembrolizumab also requires permanent discontinuation for recurrent grade 2 pneumonitis.[^41] For other agents, use their own recurrence/restart table. Other organ events use the agent-specific table; endocrine replacement can be lasting. New dyspnea, persistent diarrhea, jaundice, severe weakness, chest pain or confusion requires urgent evaluation, including after treatment ends.[^41][^42] |
| Gemcitabine–cisplatin | CBC, creatinine/eGFR, electrolytes including Mg/Ca/phosphate and hepatic tests at baseline and before each treatment; assess hearing and neuropathy. Give hydration and multi-agent antiemetics; review nephrotoxic/ototoxic co-medications. | Protocol example: delay for ANC 0.5–<1.0×10⁹/L or platelets 50–<75×10⁹/L; more severe cytopenia/febrile neutropenia prompts recovery, dose review and possible G-CSF. If day 8 cannot be delivered, omit rather than shift it. Renal decline, grade ≥2 neuropathy or hearing change requires cisplatin reassessment. Fever, oliguria, uncontrolled vomiting or bleeding needs urgent contact; discuss fertility before treatment. These are eviQ protocol rules, not universal FDA thresholds.[^46] |
| Erdafitinib | Phosphate baseline, days 14–21 and monthly; ophthalmology monthly for 4 months then every 3 months and urgently for symptoms (visual acuity, slit lamp, fundoscopy, OCT). Dry-eye prophylaxis as needed; review CYP2C9/CYP3A4 interactions and phosphate-raising agents. | Increase 8→9 mg only if phosphate <9 mg/dL, no ocular disorder and no grade ≥2 AE. Restrict phosphate 600–800 mg/day; binder/dose actions per label. Phosphate 9–10: hold, check weekly, resume below 7; >10: hold then reduce; persistent ≥10 for >2 weeks: stop. Any CSR/RPED: hold and obtain ophthalmic evaluation within 2 weeks. If improving within 14 days, restart at the same dose; otherwise hold until improving, then consider the next lower dose. Monitor every 1–2 weeks for a month after restart. Consider permanent discontinuation if recurrent or not improving after 4 weeks; grade 4 toxicity requires permanent discontinuation. Avoid doubling missed/vomited doses.[^44] |
| Trastuzumab deruxtecan | CBC before each dose; baseline and periodic LVEF; assess pulmonary symptoms every encounter. Highly emetogenic: prophylactic antiemetics. More frequent ILD monitoring with moderate renal impairment; severe renal/hepatic dosing is not established. | Suspected ILD: interrupt and investigate promptly. Grade 1: hold to resolution; reduce if recovery takes >28 days. Grade ≥2 ILD: permanently stop and promptly start corticosteroids. Grade 3 neutropenia: hold to ≤2; grade 4/febrile neutropenia: hold then reduce. Dose 5.4→4.4→3.2 mg/kg; no re-escalation. New cough, fever or dyspnea merits urgent contact; confirmed symptomatic heart failure requires discontinuation.[^45] |
| Carboplatin/gemcitabine or docetaxel | CBC before each treatment; renal/hepatic tests before each cycle. Carboplatin dose follows renal estimate; docetaxel requires edema, neuropathy and steroid-adherence review. | Protocols hold for ANC 0.5–<1×10⁹/L; more severe cytopenia/febrile neutropenia requires dose/G-CSF review. Omit day 8 gemcitabine if it cannot be delivered. Docetaxel grade 2 neuropathy: reduce; grade 3–4: omit. Moderate/severe hepatic dysfunction: omit docetaxel. Fever, bleeding or infusion reaction requires urgent assessment.[^47][^49] |
| Avelumab infusion reactions | Observe during/after infusion; first 4-dose antihistamine/acetaminophen premedication. | Grade 1–2: interrupt/slow; grade 3–4: permanently stop. Continue immune-toxicity monitoring even on maintenance.[^43] |


### Evidence and counseling

| Regimen and comparator | Trial-level safety outcomes | Counseling focus |
|---|---|---|
| EV plus pembrolizumab versus platinum chemotherapy, EV-302 | Grade ≥3 treatment-related AEs 55.9% vs 69.5%[^1]. | Report progressive neuropathy, rash, visual symptoms, hyperglycemia symptoms, cough/dyspnea, diarrhea, or endocrine symptoms promptly[^1][^7]. |
| Nivolumab plus GC versus GC, CheckMate 901 | Grade ≥3 treatment-related AEs 61.8% vs 51.7%; discontinuation 21.1% vs 17.4%[^2]. | Review cytopenias, infection, renal function, neuropathy, and immune toxicity[^2]. |
| Avelumab maintenance plus BSC, JAVELIN Bladder 100 | Long-term treatment-related-AE discontinuation 10.2%; no new safety signal with ≥2 years of follow-up[^3]. | Report new diarrhea, abdominal pain, cough/dyspnea, rash, jaundice, or endocrine symptoms promptly[^3]. |
| EV monotherapy versus chemotherapy, EV-301 | Grade ≥3 treatment-related AEs 52.4% vs 50.5%[^4]. | Report progressive neuropathy, rash, visual symptoms, or hyperglycemia symptoms promptly[^4][^7]. |
| Erdafitinib versus chemotherapy, THOR cohort 1 | Grade 3–4 treatment-related AEs 45.9% vs 46.4%[^5]. | Review hyperphosphatemia, nail/skin, and ocular symptoms; prompt ophthalmology assessment for visual change[^5][^6]. |
| Sacituzumab govitecan versus chemotherapy, TROPiCS-04 — historical/withdrawn US UC indication | Grade ≥3 treatment-related AEs 67% vs 35%; primary OS endpoint not met[^9]. | Urgent contact for fever/infection, severe diarrhea, dehydration, or marked fatigue[^9]. |
| Pembrolizumab or a tumor-agnostic HER2-directed agent, when an individual indication applies | This page does not contain a comparable urothelial trial safety table for each later-line use[^10][^11]. | Follow the selected agent's label and trial protocol; report immune-toxicity symptoms or new cough/dyspnea promptly[^10][^11]. |

### On-treatment monitoring

| SOC/option regimen | Hallmark monitoring toxicity and published rate | Patient action / clinic response |
|---|---|---|
| EV plus pembrolizumab | EV-302 current label, EV+pembrolizumab versus gemcitabine/platinum: neuropathy 67% vs 14% (grade 3–4 8% vs 0%); rash 68% vs 15% (grade 3–4 15% vs 0%); increased glucose 66% vs 54% (grade 3–4 14% vs 5%); dry eye 24% vs 2.1% (grade 3–4 0% in both arms). Glucose is a laboratory abnormality; do not equate it to a clinical hyperglycemia-event rate[^7]. Trial-level grade ≥3 TRAEs 55.9% vs 69.5% with platinum chemotherapy[^1]. | Check sensory and motor symptoms, skin, glucose, and visual symptoms at each treatment review. New or worsening numbness/weakness, thirst/polyuria, rash, or vision change should prompt contact before the next dose[^7]. |
| Nivolumab plus GC | CheckMate 901: anemia 57.2%, grade ≥3 22.0%; neutropenia 30.6%, grade ≥3 18.8%; decreased neutrophils 24.7%, grade ≥3 14.5%; one treatment-related grade-5 sepsis[^2]. | Check CBC and renal function and review fever, neuropathy, hearing change, and immune-mediated diarrhea, dyspnea, hepatitis, or endocrinopathy; fever, dyspnea, or severe diarrhea needs urgent assessment[^2]. |
| Avelumab maintenance | JAVELIN Bladder 100: infusion reaction 10.2%, grade ≥3 0.9%; long-term treatment-related-AE discontinuation 10.2%[^3]. | Premedicate during the first four infusions per label and review thyroid, hepatic, renal, pulmonary, and bowel symptoms during and after treatment; new cough/dyspnea, persistent diarrhea/abdominal pain, jaundice, or marked fatigue should prompt urgent contact[^3]. |
| EV monotherapy | EV-301: peripheral neuropathy 48.0%, grade ≥3 7.4%; hyperglycemia 6.8%, grade ≥3 4.4%; skin reactions 47.3%, grade ≥3 14.9%[^4]. | Monitor sensory symptoms, glucose, and skin from the first cycles; hold and assess for progressive neuropathy, severe rash/blistering, or symptomatic hyperglycemia[^4][^7]. |
| Erdafitinib | THOR cohort 1: hyperphosphatemia 80.0%, grade 3–4 5.2%; central serous retinopathy 17.0%, grade 3–4 2.2%[^5]. | Check phosphate on days 14–21 then monthly; arrange scheduled ophthalmic monitoring and hold treatment for visual change[^5][^6]. |
| Sacituzumab govitecan — historical/withdrawn US UC indication | TROPiCS-04 reported grade ≥3 treatment-related AEs 67%; this page's retrieved primary source did not provide a named rate for neutropenia or diarrhea[^9]. | Check CBC and review bowel symptoms; fever, infection symptoms, severe diarrhea, or dehydration needs urgent contact[^9]. |
| Pembrolizumab after platinum if PD-1–naive | KEYNOTE-045: pruritus 19.5%, grade 3–5 3.1%; hypothyroidism 7.1%, no grade 3–5 event; grade 3–5 pneumonitis 2.3% and colitis 1.1%[^10][^11]. | Check liver enzymes, creatinine, and thyroid function; report diarrhea/abdominal pain, cough/dyspnea, jaundice, rash, or endocrine symptoms promptly[^10][^11]. |
| Tumor-agnostic HER2-directed agent, when an individual indication applies | No urothelial-specific safety rate was retrieved for every tumor-agnostic option listed here[^10][^11]. | Use the selected agent's label-specific monitoring and report its designated serious symptoms promptly[^10][^11]. |

## Surveillance and treatment de-escalation

| Phase | Imaging / labs | Stop, hold, or de-escalate | Re-escalation / next line |
|---|---|---|---|
| On first-line EV plus pembrolizumab or platinum–ICI[^7][^10][^11] | Cross-sectional imaging every 9–12 weeks during active treatment; CBC, CMP, glucose, and neuropathy assessment on EV; immune-symptom review each cycle[^7][^10][^11]. | EV-302: EV until progression/unacceptable toxicity; pembrolizumab up to 2 years. Hold EV for grade 2 neuropathy; permanently discontinue for grade ≥3. Hold EV for glucose >250 mg/dL; manage immune events separately. See EV+pembrolizumab de-escalation below[^7][^26]. | Progression → EV monotherapy if post-platinum/post-PD-(L)1 without prior EV; FGFR/HER2-directed therapy; trial; supportive care[^4][^5][^10]. |
| Avelumab maintenance after platinum without progression (JAVELIN)[^3][^10] | Imaging every 12 weeks while on avelumab maintenance[^3][^10]. | Continue until confirmed progression, unacceptable toxicity, withdrawal, or other discontinuation criteria; JAVELIN did not impose a 2-year maximum[^3]. | Progression → second-line options per sequencing table[^4][^5][^10]. |

- EAU/NCCN recommend cross-sectional imaging for metastatic urothelial carcinoma on treatment and at progression; cystoscopy is not central for metastatic disease but remains relevant for bladder-primary local symptoms[^10][^11].

## EV + pembrolizumab de-escalation

For patients with responding or stable unresectable/metastatic UC, distinguish toxicity-driven EV modification, elective EV withdrawal with pembrolizumab continuation, and a break from both drugs. EV-302 used EV until progression or unacceptable toxicity and pembrolizumab for up to 2 years; it did not establish a fixed EV induction duration. No randomized comparison proving survival equivalence of an elective de-escalation strategy was identified in this search. The outcome studies below are retrospective; prospective trials remain ongoing[^7][^20][^21][^23][^24][^25].

| Situation | Practical approach | Evidence boundary |
|---|---|---|
| EV toxicity while cancer remains controlled | Use label-directed holds and dose reductions. For grade 2 neuropathy, withhold until grade ≤1; first occurrence may resume at the same dose, recurrence resumes one dose level lower. Grade ≥3 neuropathy requires permanent EV discontinuation. EV levels: 1.25 → 1.0 → 0.75 → 0.5 mg/kg, with respective caps 125 → 100 → 75 → 50 mg[^7]. | Established toxicity management. A necessary hold is different from elective response-adapted withdrawal; do not delay a safety intervention to preserve dose intensity[^7][^26]. |
| Stop EV for an EV-attributable adverse effect; continue pembrolizumab | Consider pembrolizumab alone if it remains tolerated and the adverse effect is attributable to EV. Pembrolizumab is held or discontinued for its own toxicity, rather than dose-reduced. Severe or uncertain overlapping toxicity may require holding both drugs while evaluating attribution[^26]. | Expert AE-management guidance supports modifying the implicated component. This does not prove that planned pembrolizumab maintenance after a predefined EV course preserves the combination's benefit[^20][^25][^26]. |
| Deep response with cumulative neuropathy, fatigue, or treatment burden | Discuss EV withdrawal with pembrolizumab continuation, preferably on a prospective trial; an off-trial decision should document response, toxicity, goals and the uncertainty about long-term disease control[^20][^25][^26]. | Retrospective experience supports feasibility in selected patients, with selection and survivorship bias. Neither CR nor a particular number of cycles is a validated universal stopping rule[^20][^21]. |
| Elective break from both EV and pembrolizumab | Consider only through an individualized discussion or trial, with a documented imaging and restart plan. Do not interpret an EV-free interval as necessarily free of all anticancer therapy[^20][^24]. | Patients in the EV+pembrolizumab discontinuation cohort could continue pembrolizumab. These data cannot establish the safety of stopping both drugs; ctDNA response is being tested as a selection tool[^20][^24]. |
| Reaching the pembrolizumab duration limit | Distinguish completion of pembrolizumab at up to 2 years from an EV stopping decision; EV had no corresponding fixed 2-year cap in EV-302[^7]. | Optimal EV duration and routine treatment beyond the pembrolizumab cap were not compared by randomized duration assignment[^7][^25]. |

### Evidence supporting individualized discussion

| Study and population | Reported findings | Interpretation and limitations |
|---|---|---|
| Li et al., 2026; single-center retrospective EV or EV+pembrolizumab cohort, 147 patients; 73 stopped EV for ≥8 consecutive weeks because of toxicity and/or CR/PR[^20] | At 1 year after EV discontinuation, the reported proportions alive and treatment-free were 41.9% in the EV cohort and 68.9% in the EV+pembrolizumab cohort. Ongoing pembrolizumab was permitted. Among 23 patients restarting EV at progression, PR occurred in 21.7%, SD in 30.4%, and PD in 47.8%[^20]. | Nonrandomized, selected discontinuers; no continuing-EV control. “Treatment-free” could include continued pembrolizumab. Rechallenge sometimes worked but did not reliably recover control. Primary abstract only; full-text access failed[^20]. |
| Rives et al., 2026; retrospective EV ± pembrolizumab, N=152: standard dose 47, on-treatment reduction 72, upfront reduction 33[^21] | At the 4-month landmark, on-treatment reduction versus standard dose was associated with PFS HR 0.49 (P=.027), with no statistically significant OS difference (HR 0.60, P=.106). Confidence intervals were not provided in the retrieved abstract[^21]. | Supports the feasibility of toxicity-driven reductions, not a causal survival advantage or noninferiority. Mixed EV monotherapy/combination population; baseline imbalance and treatment-duration confounding; abstract only[^21]. |
| Sayed et al., 2026; multicenter first-line EV+pembrolizumab, N=60; median follow-up 10.3 months[^22] | EV reduction 37/60 (61.7%); hold/delay 26/60 (43.3%); permanent EV-only discontinuation 16/60 (26.7%), pembrolizumab-only 5/60 (8.3%), both 2/60 (3.3%)[^22]. | Describes how often modification is needed in routine care; no randomized duration comparator. Small retrospective cohort and short follow-up; full text, section 5.2/Table 2. Does not validate elective upfront reduction[^22]. |

### Monitoring after elective EV withdrawal or a treatment break

- Clinical interpretation: document the last response assessment, residual disease sites, exact agent(s) stopped, toxicity grade/recovery, patient preference, planned scan date and criteria for reconsidering systemic treatment. This operational checklist is not a trial-validated stopping algorithm[^20][^25][^26].
- Do not assume a break permits less surveillance. One prospective pembrolizumab-maintenance protocol uses imaging every 12 weeks; that is a study schedule, not a validated universal off-treatment interval. Individualize earlier assessment for symptoms or concerning disease kinetics[^25].
- At progression, reassess toxicity recovery, prior benefit, biomarkers and trials. EV reintroduction is a possibility rather than an assured rescue; persistent grade ≥3 EV neuropathy is incompatible with label-directed rechallenge[^7][^20][^25].
- A ctDNA fall or clearance alone is not a validated routine instruction to stop EV or both agents in metastatic disease; see CT-READ below[^24].

## Landmark evidence

Planned treatment duration is a protocol maximum or stopping rule, not median exposure. DOR is measured among responders and does not equal PFS or time on treatment; readouts with different cutoffs are labeled separately. Cross-trial DOR comparisons are descriptive.

<!-- .cross_trial -->
| Trial | Population | Intervention arm | Control arm | Key outcomes (both arms) | Key HR | Takeaway / interpretation and evidence status |
|-------|------------|------------------|-------------|--------------------------|--------|-----------------|
| EV-302 / KEYNOTE-A39 | Untreated la/mUC; N=886[^1] | EV 1.25 mg/kg d1, 8 q21d until progression/unacceptable toxicity, no fixed maximum; pembrolizumab 200 mg q3wk up to 2 years or earlier progression/toxicity[^28] | Gemcitabine + cisplatin or carboplatin q21d up to 6 cycles (~18 weeks), or earlier progression/toxicity[^28] | Primary: PFS 12.5 vs 6.3 mo; OS 31.5 vs 16.1 mo; grade ≥3 TRAE 55.9% vs 69.5%[^1]. Latest OS readout (2025-10-06): 33.6 vs 15.9 mo; 42-mo OS 44.0% vs 24.6%[^30]. Median DOR 23.3 (95% CI 17.8–NE) vs 7.0 (6.2–9.0) mo among responders at separate 2024-08-08 cutoff[^29] | Primary PFS HR 0.45 (0.38–0.54); OS HR 0.47 (0.38–0.58)[^1]. Latest OS HR 0.53 (0.45–0.63)[^30] | First-line EV/pembrolizumab improved OS/PFS versus platinum chemotherapy.[^1] Primary NEJM report[^1]; newer OS and DOR are congress abstracts with distinct cutoffs[^29][^30] |
| CheckMate 901 | Cisplatin-eligible untreated unresectable/metastatic UC; N=608[^2] | Nivo 360 mg + GC q3wk up to 6 cycles (~18 weeks) → nivo 480 mg q4wk; nivolumab maximum 2 years total, earlier progression/toxicity/withdrawal[^31] | GC q3wk up to 6 cycles (~18 weeks)[^31] | OS 21.7 vs 18.9 mo; PFS 7.9 vs 7.6 mo; 12-mo PFS 34.2% vs 21.8%; ORR 57.6% vs 43.1%[^2]. Median DOR 9.5 (95% CI 7.6–15.1) vs 7.3 (5.7–8.9) mo; separately, median duration of CR 37.1 vs 13.2 mo[^31]. | OS HR 0.78 (0.63–0.96); PFS HR 0.72 (0.59–0.88)[^2] | Supports nivolumab with cisplatin/gemcitabine in cisplatin-eligible disease. Not a comparison with EV/pembrolizumab.[^2] van der Heijden 2023 NEJM PMID 37870949[^2] |
| JAVELIN Bladder 100 — original analysis | Unresectable la/mUC without PD after 4–6 cycles gemcitabine-platinum; N=700[^19] | After 4–6 platinum cycles and 4–10-week interval: avelumab + BSC until confirmed progression, unacceptable toxicity or withdrawal; no fixed 2-year cap[^32] | BSC alone after the same chemotherapy/interval; no maintenance anticancer drug[^32] | 1-y OS 71.3% vs 58.4%; median OS 21.4 vs 14.3 mo; median PFS 3.7 vs 2.0 mo[^19]. Median DOR at later cutoff is shown in the separate long-term row[^32]. | OS HR 0.69 (95% CI 0.56–0.86)[^19] | Supports switch-maintenance avelumab after platinum without progression, not treatment of platinum-progressive disease.[^19] Original 2020 NEJM report; PMID 32945632; abstract verified[^19] |
| JAVELIN Bladder 100 — long-term update | Same randomized population; N=700; cutoff 2021-06-04[^3] | After 4–6 platinum cycles and 4–10-week interval: avelumab + BSC until confirmed progression, unacceptable toxicity or withdrawal; no fixed 2-year cap[^32] | BSC alone after the same chemotherapy/interval; no maintenance anticancer drug[^32] | Median OS 23.8 vs 15.0 mo; 2-y OS 49.8% vs 38.4%; median follow-up 38.0 vs 39.6 mo[^3]. Among maintenance-phase responders, median DOR 28.4 (95% CI 15.9–42.3; n=50) vs 26.9 (4.4–NE; n=14) mo; these responses are assessed after maintenance randomization, not chemotherapy induction[^32]. | OS HR 0.76 (95% CI 0.63–0.91)[^3] | Longer follow-up supports the maintenance OS benefit in platinum nonprogressors. Do not merge readout-specific estimates.[^3] 2023 JCO update; PMID 37071838; full text, Results/Fig 1A[^3] |
| EV-301 | After platinum + PD-(L)1; N=608[^4] | EV 1.25 mg/kg d1, 8, 15 q28d until progression or discontinuation criteria; no fixed course[^33] | Docetaxel, paclitaxel or vinflunine q21d until progression/discontinuation; no fixed course[^33] | Primary 2021 analysis: OS 12.88 vs 8.97 mo; PFS 5.55 vs 3.71 mo; median DOR among responders 7.39 vs 8.11 mo[^33] | OS HR 0.70 (0.56–0.89); PFS HR 0.62 (0.51–0.75)[^4] | Supports EV after platinum and PD-(L)1 therapy. Does not establish EV benefit after first-line EV/pembrolizumab.[^33] Primary numbers anchored to 2021 full text[^33]; 2023 long-term report retained as separate source[^4] |
| THOR cohort 1 NCT03390504 | FGFR3-altered after PD-(L)1; N=266[^5] | Erdafitinib 8 mg daily with pharmacodynamic escalation to 9 mg on day 14, until progression/intolerable toxicity; no fixed cap[^34] | Docetaxel or vinflunine q3wk until progression/intolerable toxicity; no fixed cap[^34] | OS 12.1 vs 7.8 mo; PFS 5.6 vs 2.7 mo[^5]. Later fully enrolled cohort (N=278; cutoff 2024-04-15): investigator-assessed median DOR 4.9 (95% CI 3.8–6.9) vs 5.6 (2.8–6.0) mo. This DOR readout has a different denominator from the original N=266 OS/PFS analysis[^34]. | OS HR 0.64 (0.47–0.88); PFS HR 0.58 (0.44–0.78)[^5] | Supports erdafitinib in susceptible FGFR3-altered disease after PD-(L)1. Do not assume a post-EV/pembrolizumab-specific randomized effect.[^5][^8] Loriot 2023 NEJM PMID 37870920[^5]; FDA Balversa[^8] |
| KEYNOTE-045 | After platinum; N=542[^35] | Pembrolizumab 200 mg q3wk up to 2 years; earlier progression/toxicity. CR stopping permitted after ≥24 weeks and ≥2 doses beyond CR[^35] | Paclitaxel, docetaxel or vinflunine q3wk until progression/toxicity; no 2-year cap[^35] | Primary: OS 10.3 vs 7.4 mo; no PFS benefit[^35]. Five-year follow-up median DOR 29.7 vs 4.4 mo[^36] | OS HR 0.73 (0.59–0.91); PFS HR 0.98 (0.81–1.19)[^35] | Supports pembrolizumab in PD-1–naive post-platinum disease. OS benefit occurred without PFS improvement.[^35][^36] Randomized primary full text and five-year abstract read[^35][^36]; PD-1–naive post-platinum applicability |
| TROPiCS-04 NCT04527991 | After platinum + CPI; N=711[^9] | Sacituzumab govitecan 10 mg/kg d1, 8 q21d until progression/toxicity/withdrawal or other stopping criterion; no fixed maximum[^38] | Paclitaxel, docetaxel or vinflunine q21d with the same stopping framework; no fixed maximum[^38] | OS 10.3 vs 9.0 mo; PFS 4.2 vs 3.6 mo; ORR 23% vs 14%; grade ≥3 TRAE 67% vs 35%[^9]. BICR median DOR 7.2 (95% CI 6.3–8.4) vs 6.5 (5.2–8.3) mo[^37]. | OS HR 0.86 (0.73–1.02), P=0.087 — primary not met[^9] | Primary OS endpoint was not met despite higher response. Response alone does not establish survival benefit.[^9] 2025 Ann Oncol PMID 39934055[^9] |
| RC48-C016 | Untreated HER2 IHC 1+/2+/3+ unresectable la/mUC; N=484[^39] | Disitamab vedotin 2 mg/kg + toripalimab 3 mg/kg q2wk, no set maximum; stop for progression, unacceptable toxicity, withdrawal or other protocol criterion. One component could continue if the other stopped[^39] | Gemcitabine + cisplatin or carboplatin q3wk, maximum 6 cycles (~18 weeks), or earlier stopping criterion[^39] | PFS 13.1 vs 6.5 mo; OS 31.5 vs 16.9 mo; ORR 76.1% vs 50.2%; BIRC median DOR 14.6 (95% CI 11.3–18.7) vs 5.6 (5.3–5.8) mo; cutoff 2025-03-31[^39] | PFS HR 0.36 (0.28–0.46); OS HR 0.54 (0.41–0.73)[^39] | Positive HER2-selected trial versus chemotherapy. It does not establish superiority to EV/pembrolizumab or US approval.[^39] NEJM primary full text.[^39] |

## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| FGFR3 (companion diagnostic) | Selects erdafitinib for susceptible FGFR3-altered la/mUC after ≥1 systemic line; not recommended before PD-(L)1 in an eligible patient who has not received it[^8] | Broader FGFR panels / earlier-line trials[^5][^10] | Offers a labeled oral targeted option after PD-(L)1[^5][^8]. | Do not substitute erdafitinib for an eligible first PD-1 pathway (FDA limitation; THOR cohort 2)[^8]. |
| HER2 IHC | Informs discussion of HER2-directed ADC / trial options; RC48-C016 used IHC 1+/2+/3+[^10][^11] | Disitamab vedotin plus PD-1 programs (SGNDV-001; RC48-C016)[^10][^13][^18] | Positive IHC prompts biomarker-matched or trial counseling after or instead of unlabeled sequencing[^10][^11]. | RC48-C016 is not a verified US first-line SOC in this pack; bladder-only T-DXd rates not in sources[^10][^11]. |
| PD-L1 | Not the selector for EV plus pembrolizumab 1L in EV-302 as reported here[^1] | Historical platinum–avelumab and other ICI enrichment contexts[^3][^10] | Does not gate first-line EV plus pembrolizumab on this page[^1]. | Less central once EV plus pembrolizumab is chosen[^1][^10]. |
| Nectin-4 context | Target of enfortumab vedotin; not used as a clinic assay to start EV plus pembrolizumab in EV-302[^1][^7] | Next-generation Nectin-4 ADCs after enfortumab exposure (e.g., NEXUS-01)[^16][^17] | No pretreatment Nectin-4 assay required for labeled EV use on this page[^1][^7]. | Expression assays are not decision tools for SOC EV plus pembrolizumab here[^1][^7]. |
| NGS / TMB / MSI | NGS for FGFR and other trial targets when tissue/liquid testing is obtained[^5][^10] | TMB/MSI-high tumor-agnostic ICI pathways when criteria are met[^10][^11] | Can open trial or labeled biomarker-matched options beyond FGFR[^5][^10]. | TMB/MSI cutoffs and urothelial-specific rates are not detailed as practice selectors on this page[^10][^11]. |

## Upcoming research

### TROPHY-U-01 cohort 7 (ESMO 2026)

| Trial | Population | Intervention and total duration | Comparator | Endpoint | Key results | Takeaway / interpretation |
|---|---|---|---|---|---|---|
| TROPHY-U-01 cohort 7 (ESMO 2026), Phase Ib interim, 21 enrolled, 18 efficacy-evaluable[^52] | Untreated unresectable locally advanced or metastatic UC.[^52] | Sacituzumab govitecan 7.5 mg/kg + EV 1.25 mg/kg on days 1/8 and zimberelimab 360 mg day 1 q21d. Mandatory primary G-CSF from cycle 1. Total cap/stopping rules not reported in abstract.[^52] | None.[^52] | Safety, tolerability and investigator ORR.[^52] | ORR 83%, confirmed ORR 72%, with 3 CRs among 18 efficacy-evaluable patients. Grade ≥3 treatment-emergent AEs 62% of 21 patients. Any-drug discontinuation 33%. DOR, PFS and OS not reported.[^52] | Early single-arm signal, not evidence of superiority over EV/pembrolizumab. Small response-evaluable denominator and absent durability prevent treatment ranking. Investigational combination, not reinstatement of sacituzumab’s withdrawn UC indication.[^52] |


Field direction after EV plus pembrolizumab as first-line Nectin-4 ADC plus PD-1 standard: competing HER2-directed vedotin ADCs with PD-1 in biomarker-selected untreated disease, next-generation Nectin-4 ADCs with non-MMAE payloads after enfortumab exposure, and still-unsettled post-EV plus pembrolizumab sequencing (FGFR, HER2, taxane, TROP2) without a randomized preferred line in this source set[^1][^10][^13][^16].

| Program | Why it may change care | Evidence status |
|---|---|---|
| [SGNDV-001 / DV-001](https://clinicaltrials.gov/study/NCT05911295) (NCT05911295) | Phase 3 disitamab vedotin (HER2 ADC) plus pembrolizumab versus gemcitabine–platinum in untreated HER2 IHC ≥1+ la/mUC; dual primary BICR PFS and OS[^13][^14][^15]. | Ongoing (active, not recruiting); design manuscript peer-reviewed; efficacy results pending[^13][^14]. |
| [RC48-C016](https://pubmed.ncbi.nlm.nih.gov/41124210/) (NCT05302284) | Phase 3 disitamab vedotin plus toripalimab versus chemotherapy in untreated HER2 IHC 1+/2+/3+ la/mUC; peer-reviewed PFS/OS benefit versus chemotherapy[^18]. | Peer-reviewed (NEJM); US regulatory status as a first-line standard is not established in this pack[^10][^11][^18]. |
| [NEXUS-01](https://clinicaltrials.gov/study/NCT06465069) (NCT06465069) | Phase 1 next-generation Nectin-4 ADC LY4052031 (camptothecin/topo-I payload) in advanced UC, including post-enfortumab cohorts[^16][^17]. | Ongoing phase 1 (recruiting); early activity congress-reported (ASCO 2026 / UroToday); not practice-changing yet[^16][^17]. |
| Post–EV plus pembrolizumab sequencing | Preferred order among FGFR-directed therapy, HER2 options, taxane, and TROP2 ADC after first-line EV plus pembrolizumab[^1][^5][^9][^10]. | No randomized phase 3 preferred sequence in this source set; treat as an evidence gap[^1][^10]. |

### Prospective EV + pembrolizumab de-escalation trials

Registry status checked 2026-10-19; these are experimental strategies with no posted registry results at retrieval[^23][^24][^25].

| Trial | Strategy being tested | Status and what it can establish |
|---|---|---|
| [NCT05923190](https://clinicaltrials.gov/study/NCT05923190), Fox Chase schedule pilot | Nonrandomized phase II with EV monotherapy and EV+pembrolizumab cohorts. The current ClinicalTrials.gov combination-arm description reduces EV to day 1 every 21 days after disease control at the 9-week scan, with pembrolizumab on day 1[^23]. | Active, not recruiting; no posted results. NCI's summary additionally describes encouraging EV withdrawal after 6 cycles/18 weeks in CR/PR; the registry arm text does not fully mirror this. Confirm the active protocol rather than merging these schedules into a clinic rule[^23]. |
| [NCT07221942](https://clinicaltrials.gov/study/NCT07221942), EV+pembrolizumab induction → pembrolizumab maintenance | Single-arm phase II, planned N=97. Six 21-day induction cycles/18 weeks, then pembrolizumab maintenance for CR/PR; SD transition at patient/physician discretion. Imaging every 12 weeks during maintenance; EV may resume at progression. Primary endpoint: 18-month PFS[^25]. | Recruiting; no posted results. Direct prospective test of finite EV induction, with no randomized continuing-EV arm[^25]. |
| [NCT07183319](https://clinicaltrials.gov/study/NCT07183319), CT-READ | Single-arm phase II, planned N=30. After 24 weeks of first-line EV+pembrolizumab, patients with SD/CR/PR and ≥50% ctDNA decline transition to pembrolizumab alone. EV+pembrolizumab rechallenge is studied at radiographic progression[^24]. | Recruiting; no posted results. Tests a biomarker-selected approach; the ≥50% threshold is trial-specific, not a validated routine stopping threshold[^24]. |


## Guideline references

- [NCCN Bladder Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1417)
- [EAU Muscle-invasive and metastatic bladder cancer guideline](https://uroweb.org/guidelines/muscle-invasive-and-metastatic-bladder-cancer)
- [ESMO bladder cancer guideline](https://www.esmo.org/guidelines/esmo-clinical-practice-guideline-bladder-cancer)

## Sources

1. [Powles et al. (2024). EV-302. *New England Journal of Medicine*. PMID: 38446675](https://pubmed.ncbi.nlm.nih.gov/38446675/)
2. [van der Heijden et al. (2023). CheckMate 901. *New England Journal of Medicine*. PMID: 37870949](https://pubmed.ncbi.nlm.nih.gov/37870949/)
3. [Powles et al. (2023). JAVELIN Bladder 100 long-term follow-up. *Journal of Clinical Oncology*. PMID: 37071838; DOI: 10.1200/JCO.22.01792](https://pmc.ncbi.nlm.nih.gov/articles/PMC10306435/). Full text checked 2026-10-19: Methods, Patients and Treatment (duration); Results/Fig 1A (OS); cutoff 2021-06-04.
4. [Powles et al. (2023). EV-301 long-term outcomes. *Annals of Oncology*. PMID: 37678672](https://pubmed.ncbi.nlm.nih.gov/37678672/)
5. [Loriot et al. (2023). THOR cohort 1. *New England Journal of Medicine*. PMID: 37870920](https://pubmed.ncbi.nlm.nih.gov/37870920/)
6. [Siefker-Radtke et al. (2023). Erdafitinib adverse-event management. *European Urology Oncology*. PMID: 37101768](https://pubmed.ncbi.nlm.nih.gov/37101768/)
7. [Padcev US prescribing information, revised July 2026](https://astellas.us/docs/padcev_label.pdf). Full PDF checked 2026-10-19: section 2.1 Table 1 (la/mUC course); section 2.2 Tables 3–4 (holds/reductions); section 6.1 EV-302 Tables 9–10 (safety); section 14.3 EV-302 (component duration). Earlier FDA filename returned 404; revision verified inside the manufacturer-hosted label.
8. [Balversa US prescribing information, revised October 2025](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee). Full label checked 2026-10-19: sections 1,2.1–2.3,5.1–5.2. Current labeled selector is susceptible FGFR3, not all FGFR2/3 alterations.
9. [TROPiCS-04 (2025). *Annals of Oncology*. PMID: 39934055](https://pubmed.ncbi.nlm.nih.gov/39934055/)
10. [NCCN Bladder Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1417)
11. [EAU Muscle-invasive and metastatic bladder cancer guideline](https://uroweb.org/guidelines/muscle-invasive-and-metastatic-bladder-cancer)
12. [ESMO bladder cancer guideline](https://www.esmo.org/guidelines/esmo-clinical-practice-guideline-bladder-cancer)
13. [Galsky et al. / SGNDV-001 design (2025). *Future Oncology*. PMID: 40728126](https://pubmed.ncbi.nlm.nih.gov/40728126/)
14. [ClinicalTrials.gov NCT05911295 (SGNDV-001 / DV-001)](https://clinicaltrials.gov/study/NCT05911295)
15. [UroToday ASCO GU 2024: DV-001 design summary](https://www.urotoday.com/conference-highlights/asco-gu-2024/asco-gu-2024-bladder-cancer/149537-asco-gu-2024-phase-3-open-label-randomized-controlled-study-of-disitamab-vedotin-with-pembrolizumab-versus-chemotherapy-in-patients-with-previously-untreated-locally-advanced-or-metastatic-urothelial-carcinoma-that-expresses-her2-dv-001.html)
16. [ClinicalTrials.gov NCT06465069 (NEXUS-01)](https://clinicaltrials.gov/study/NCT06465069)
17. [UroToday ASCO 2026: NEXUS-01 initial results](https://www.urotoday.com/conference-highlights/asco-2026/asco-2026-bladder-cancer/169394-asco-2026-initial-results-from-nexus-01-a-phase-1-study-of-ly4052031-an-adc-targeting-nectin-4-in-participants-with-advanced-or-metastatic-urothelial-carcinoma.html)
18. [Sheng et al. (2025). RC48-C016. *New England Journal of Medicine*. PMID: 41124210](https://pubmed.ncbi.nlm.nih.gov/41124210/)
19. [Powles et al. (2020). Avelumab Maintenance Therapy for Advanced or Metastatic Urothelial Carcinoma. *NEJM*. PMID: 32945632; DOI: 10.1056/NEJMoa2002788](https://pubmed.ncbi.nlm.nih.gov/32945632/). Original analysis; abstract Methods/Results checked 2026-10-19. Original full text not retrieved; long-term full text verified separately.
20. [Li et al. (2026). Clinical Outcomes of Metastatic Urothelial Carcinoma Patients Discontinuing Enfortumab Vedotin Due to Toxicity and/or Clinical Response. *Clinical Genitourinary Cancer*. PMID: 42618453; DOI: 10.1016/j.clgc.2026.102631](https://pubmed.ncbi.nlm.nih.gov/42618453/). Primary abstract Methods/Results checked 2026-10-19; publisher full text HTTP 403; no PMCID in retrieved PubMed record. EV+pembrolizumab patients could continue pembrolizumab during the reported treatment-free interval. Supersedes the earlier ASCO GU abstract for the claims retained here.
21. [Rives et al. (2026). Assessing Treatment Outcomes of Patients Undergoing Enfortumab Vedotin Dose Reduction in Metastatic Bladder Cancer. *Clinical Genitourinary Cancer*. PMID: 41904052; DOI: 10.1016/j.clgc.2026.102525](https://pubmed.ncbi.nlm.nih.gov/41904052/). Primary abstract Methods/Results checked 2026-10-19; no PMCID in retrieved record; full text not retrieved. Mixed EV ± pembrolizumab retrospective cohort; landmark and time-varying analyses are distinct.
22. [Sayed et al. (2026). Toxicity, Dose Intensity, and Clinical Outcomes with First-Line Enfortumab Vedotin Plus Pembrolizumab in Advanced Urothelial Carcinoma: A Multicenter Real-World Study. *Current Oncology*. PMID: 42782889; DOI: 10.3390/curroncol33090542](https://pmc.ncbi.nlm.nih.gov/articles/PMC13605319/). Full text checked 2026-10-19: section 5.2/Table 2 (modifications), section 6 (limitations); BioC retrieval failed, PMC HTML available.
23. [ClinicalTrials.gov NCT05923190 — EV schedule de-escalation pilot](https://clinicaltrials.gov/study/NCT05923190), API v2: status, arms/interventions, outcomes; last posted update 2026-03-19, retrieved 2026-10-19. Cross-checked [NCI trial outline](https://www.cancer.gov/research/participate/clinical-trials-search/v?id=NCI-2023-05516); schedule-description discrepancy retained above. Registry has no posted results.
24. [ClinicalTrials.gov NCT07183319 — CT-READ](https://clinicaltrials.gov/study/NCT07183319), API v2: description, arms/interventions, outcomes; last posted update 2026-02-02, retrieved 2026-10-19. Cross-checked [NCI trial outline](https://www.cancer.gov/research/participate/clinical-trials-search/v?id=NCI-2026-01042). Registry has no posted results; no efficacy claim inferred.
25. [ClinicalTrials.gov NCT07221942 — pembrolizumab maintenance after EV/pembrolizumab induction](https://clinicaltrials.gov/study/NCT07221942), API v2: detailed description, arms/interventions, outcomes; last posted update 2026-02-19, retrieved 2026-10-19. Cross-checked [NCI trial outline](https://www.cancer.gov/research/participate/clinical-trials-search/v?id=NCI-2026-00833). Registry has no posted results; maintenance timing and permitted early stopping do not establish survival equivalence.
26. [Brower et al. (2024). Managing potential adverse events during treatment with enfortumab vedotin + pembrolizumab in patients with advanced urothelial cancer. *Frontiers in Oncology*. PMID: 38711854; DOI: 10.3389/fonc.2024.1326715](https://www.frontiersin.org/journals/oncology/articles/10.3389/fonc.2024.1326715/full). Full text checked 2026-10-19: “3 General management of AEs with EV + Pembro” and AE-specific management. Expert multidisciplinary recommendations, not a randomized de-escalation trial; current EV dose rules verified separately in the US label.

27. [NCI PDQ: Bladder Cancer Treatment, health-professional version](https://www.cancer.gov/types/bladder/hp/bladder-treatment-pdq). Access: full text; supporting location: Stage information, TNM tables and treatment-by-stage sections. Retrieved 2026-10-21.

28. [PADCEV US prescribing information (July 2026)](https://astellas.us/docs/padcev_label.pdf). Access: full label; supporting location: Sections 2.1 and 14.3, PDF pp 2–4 and 41: EV-302 treatment until progression/toxicity, pembrolizumab up to 2 years, platinum up to 6 cycles. Retrieved 2026-10-21.

29. [EV-302 response analysis, ASCO GU 2026 abstract 746](https://ascopubs.org/doi/10.1200/JCO.2026.44.7_suppl.746). DOI: 10.1200/JCO.2026.44.7_suppl.746. Access: indexed primary congress abstract; direct publisher returned 403; supporting location: Methods/Results; cutoff 2024-08-08, median follow-up 29.1 months; DOR among responders. Retrieved 2026-10-21.

30. [EV-302 3.5-year follow-up, ASCO 2026 abstract 4507](https://ascopubs.org/doi/10.1200/JCO.2026.44.16_suppl.4507). DOI: 10.1200/JCO.2026.44.16_suppl.4507. Access: indexed primary congress abstract; direct publisher returned 403; supporting location: Results; cutoff 2025-10-06, median follow-up 42.8 months; updated OS. Retrieved 2026-10-21.

31. [Nivolumab plus Gemcitabine-Cisplatin in Advanced Urothelial Carcinoma.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12314471/). PMID: 37870949. DOI: 10.1056/NEJMoa2309863. Access: PMC efetch full-text; supporting location: Methods, Trial Design and Treatments; Results, Table 2 and Fig S5: total nivolumab course and DOR/CR duration. Retrieved 2026-10-21.

32. [JAVELIN Bladder 100 long-term update](https://pmc.ncbi.nlm.nih.gov/articles/PMC10306435/). PMID: 37071838. DOI: 10.1200/JCO.22.01792. Access: PMC full text retrieved via NCBI XML; supporting location: Methods, Study Design; Results, investigator-assessed response and DOR; cutoff 2021-06-04. Retrieved 2026-10-21.

33. [Enfortumab Vedotin in Previously Treated Advanced Urothelial Carcinoma: EV-301 primary report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8450892/). DOI: 10.1056/NEJMoa2035807. Access: PMC full text retrieved via NCBI XML; supporting location: Methods, Trial Design and Treatment; Results, response/Fig S3; primary 2021 readout. Retrieved 2026-10-21.

34. [THOR cohort 1: efficacy and safety in the fully enrolled population](https://pmc.ncbi.nlm.nih.gov/articles/PMC13654028/). Access: PMC full text retrieved via NCBI BioC; supporting location: Methods, treatment; Results, response and DOR; N=278, cutoff 2024-04-15. Retrieved 2026-10-21.

35. [Pembrolizumab as Second-Line Therapy for Advanced Urothelial Carcinoma.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5635424/). PMID: 28212060. DOI: 10.1056/NEJMoa1613683. Access: full-text via PMC efetch; supporting location: Methods, treatment; pembrolizumab 2-year cap and CR stopping provision. Retrieved 2026-10-21.

36. [Efficacy and safety of pembrolizumab in metastatic urothelial carcinoma: results from KEYNOTE-045 and KEYNOTE-052 after up to 5 years of follow-up.](https://pubmed.ncbi.nlm.nih.gov/36494006/). PMID: 36494006. DOI: 10.1016/j.annonc.2022.11.012. Access: abstract-only; supporting location: Abstract Results, KEYNOTE-045 five-year DOR. Retrieved 2026-10-21.

37. [TROPiCS-04 primary phase III report](https://www.annalsofoncology.org/article/S0923-7534(25)00015-8/fulltext). PMID: 39934055. Access: indexed primary article Table 2; PubMed abstract read, direct full publisher page inaccessible; supporting location: Table 2: blinded independent central review DOR. Retrieved 2026-10-21.

38. [TROPiCS-04 trial registry NCT04527991](https://clinicaltrials.gov/study/NCT04527991). Access: official registry JSON retrieved; supporting location: Arms and interventions: SG day 1/8 each 21-day cycle; chemotherapy each 21-day cycle; continuation/stopping criteria. Retrieved 2026-10-21.

39. [Disitamab Vedotin plus Toripalimab in HER2-Expressing Advanced Urothelial Cancer (RC48-C016)](https://www.remegen.com/uploadfile/2025/11/17/5f20c10aba07db45ec17a4c148e5faaa691a765e468eb.pdf). PMID: 41124210. DOI: 10.1056/NEJMoa2511648. Access: journal full-text PDF hosted by trial sponsor; PubMed abstract read, no PMC link; publisher access failed; supporting location: PDF p3 Trial Design and Treatments; p8 Secondary Efficacy End Points; Table 2; cutoff 2025-03-31. Retrieved 2026-10-21.


40. [PADCEV US prescribing information, July2026](https://astellas.us/docs/padcev_label.pdf). Full source text read 2026-10-21; supporting location: §§1,2.1–2.2 Tables1–4,5.1–5.5,7.1,8.6,14; setting-specific schedules and toxicity actions.

41. [KEYTRUDA US prescribing information, July2026](https://www.merck.com/product/usa/pi_circulars/k/keytruda/keytruda_pi.pdf). Full source text read 2026-10-21; supporting location: §§1.7,2.2–2.3,5.1,14.7; UC/NMIBC and perioperative MIBC dosing, immune-toxicity table.

42. [OPDIVO US prescribing information, current retrieved label](https://packageinserts.bms.com/pi/pi_opdivo.pdf). Full source text read 2026-10-21; supporting location: §§1.10,2.1–2.3,5.1,14 urothelial studies; adjuvant and cisplatin/gemcitabine schedules.

43. [BAVENCIO US prescribing information, current retrieved label](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=5cd725a1-2fa4-408a-a651-57a7b84b2118&type=display). Full source text read 2026-10-21; supporting location: §§1.2,2.1–2.4,5.1–5.2; maintenance indication, premedication, infusion and immune toxicity.

44. [BALVERSA US prescribing information, October2025](https://www.jnjlabels.com/package-insert/product-monograph/prescribing-information/BALVERSA-pi.pdf). Full source text read 2026-10-21; supporting location: §§1,2.1–2.3 Tables1–2,5.1–5.2,7,12.3; FGFR3 selector, titration, phosphate/ocular actions.

45. [ENHERTU US prescribing information, 2026](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761139s039lbl.pdf). Full source text read 2026-10-21; supporting location: §§1.5,2.1–2.4 Tables1–3,5.1–5.3,8.6–8.7; tumor-agnostic IHC3+ indication and ILD actions.

46. [eviQ4036 perioperative gemcitabine/cisplatin protocol](https://www.eviq.org.au/medical-oncology/urogenital/bladder-and-urothelial/4036-bladder-urothelial-neoadjuvant-adjuvant-cispl). Full source text read 2026-10-21; supporting location: Treatment schedule, clinical information, dose modifications and POUT evidence; operational protocol, not US regulatory source.

47. [eviQ1446 gemcitabine/carboplatin protocol](https://www.eviq.org.au/medical-oncology/urogenital/bladder-and-urothelial/1446-bladder-urothelial-locally-advanced-or-metast). Full source text read 2026-10-21; supporting location: Treatment schedule, blood tests and modifications; Australian operational protocol, not US regulatory source.

48. [EAU 2026 MIBC full guideline](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-Guidelines-on-Muscle-invasive-and-Metastatic-Bladder-Cancer-2026_2026-03-30-080305_dfon.pdf). Full source text read 2026-10-21; supporting location: §§4.2,4.9,5.1–5.6,6.2,6.5,6.8,9; printed pp11–20,22–29,42–44,49–57.

49. [eviQ4438 docetaxel protocol](https://www.eviq.org.au/medical-oncology/urogenital/bladder-and-urothelial/4438-bladder-urothelial-recurrent-or-metastatic-do). Full source text read 2026-10-21; supporting location: Treatment schedule, steroid premedication, blood tests, hepatic/neuropathy modification table.

50. [FDA authorized companion diagnostic devices list](https://www.fda.gov/medical-devices/in-vitro-diagnostics/list-fda-authorized-companion-diagnostic-devices-in-vitro-and-imaging-tools). Full source text read 2026-10-21; supporting location: Urothelial cancer—therascreen FGFR RGQ RT-PCR Kit, FGFR3 variants and tissue specimen.

51. [Signatera CDx FDA technical document, P260004](https://www.accessdata.fda.gov/cdrh_docs/pdf26/P260004D.pdf). Full source text read 2026-10-21; supporting location: §§1–5.2, pp1–4: intended use, contraindication, limitations, specimens, serial schedule and result interpretation.

52. [TROPHY-U-01 cohort 7, ESMO 2026 4742O](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/4742O.html.pdf). Full conference abstract read 2026-10-27. Supporting location, PDF page 1 Methods, Results and Conclusions.

## Changelog

- 2026-10-27: Added TROPHY-U-01 cohort 7 ESMO 2026 evidence and paired counseling. Scoped primary-source update only.

- 2026-10-26: Presentation update. Made takeaway/interpretation explicit in landmark evidence tables, retaining cited outcomes, applicability limits and clinical review dates.

- 2026-10-21: Added source-verified staging, workup, commercial-test interpretation, operational regimens and component-specific monitoring; retained prior efficacy tables and response-duration readouts. Review scope is these additions and explicit corrections; unchanged legacy claims are not recertified.

- 2026-10-21: Added disease-state definition and audited every landmark row for planned treatment duration/stopping rules and response durability. Distinguished DOR, duration of CR, disease-free endpoints and observed exposure; unresolved primary-text gaps remain explicit. Unchanged legacy claims were not recertified.
- 2026-10-19: Added a dedicated EV+pembrolizumab de-escalation section: label-based toxicity modifications, component discontinuation versus stopping both agents, 2026 retrospective outcome data, monitoring/rechallenge limits, and three ongoing prospective trials. Added exact source locations/access labels, retained the pilot registry/NCI schedule discrepancy, updated the paired phrase and structured database. This is a scoped update, not a complete re-audit of mUC.
- 2026-10-19: Replaced inaccessible Padcev filename with the retrieved July 2026 US label; restored paired EV-302 safety rates; clarified FGFR3-only labeled selection and linked current Balversa label. Remaining legacy claims still await audit.
- 2026-10-19: Corrected the unsupported 2-year avelumab maximum in this page and paired phrase; separated original and long-term JAVELIN readouts with exact sources. Review scope limited to these claims; other content retained.
- 2026-09-22: Clarified on-treatment imaging every 9–12 weeks and avelumab maintenance imaging every 12 weeks; noted cystoscopy is not central for metastatic disease; expanded Biomarkers to five-column table.
- 2026-09-22: Renamed Upcoming trial results to Upcoming research; reframed for ongoing trials and field direction (SGNDV-001/DV-001, RC48-C016, NEXUS-01).
- 2026-09-22: Labeled EV-302 monitoring rates as single-arm label rates and restated grade ≥3 TRAEs vs platinum; mirrored comparator-named efficacy counseling in the paired dotphrase.
- 2026-09-22: Added line-level source superscripts ([^n]) linked to numbered Sources.
- 2026-09-22: Added Surveillance and treatment de-escalation section; strengthened quantified benefit counseling in dotphrase.
- 2026-09-21: Updated on-treatment monitoring with retrieved EV-302 label, CheckMate 901, JAVELIN, THOR, and KEYNOTE-045 named-event rates.
- 2026-09-21: Added therapy sequencing and regimen-level on-treatment monitoring, including trial-specific EV neuropathy, hyperglycemia, skin-reaction, and erdafitinib phosphate/ocular data.
- 2026-09-21: Renamed the prospective-evidence section to Upcoming trial results.
- 2026-09-21: Removed Bottom line; added a compact Guidelines table and disease → setting page framing. No treatment recommendations or trial statistics changed.
- 2026-09-21: Weekly skim — no practice-changing updates since last review.
- 2026-09-14: expanded from stub; EV-302 both-arm OS/PFS, CheckMate 901, JAVELIN, THOR/FDA limitation, TROPiCS-04 negative OS, RC48-C016 labeled non-US pending
- 2026-09-14: initial stub

- 2026-10-21: Independent specialist review clarified agent-specific pneumonitis recurrence and, where applicable, erdafitinib ocular restart/discontinuation rules.

- 2026-10-21: Independent specialist review added the labeled nivolumab monotherapy option with a rechallenge caveat and removed withdrawn sacituzumab from active counseling.

- 2026-10-21: Independent review completed the post-platinum ICI regulatory reference and corrected the withdrawal-source citation.

- 2026-10-21: Retained pembrolizumab’s recurrent-grade-2 pneumonitis rule with its own label citation.

- 2026-10-21: Kept the post-platinum ICI row within the approved-regimen table.

- 2026-10-21: Journal-editor review removed duplicate selection bullets and explicitly labeled retained sacituzumab safety as historical.

- 2026-10-21: Marked the retained sacituzumab safety comparison as historical after US UC withdrawal.

- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and revised it after round-1 independent review; merged the duplicate sequencing section without changing clinical text. Independent review pending.
