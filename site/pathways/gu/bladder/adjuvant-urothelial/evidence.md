# Bladder / urothelial → Adjuvant urothelial

Last reviewed: 2026-10-21
Next review: 2027-01-19
Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor. Earlier scope: 2026-10-21 diagnosis/staging/workup, commercial tests, practical prescribing and monitoring additions; unchanged legacy efficacy claims retain their prior audit scope.
Owner: GU clinic
Purpose: Disease → setting page for adjuvant urothelial-carcinoma decisions after radical surgery
Status: expanded clinical reference — independent specialist and editorial review required before publication

## Diagnosis

Adjuvant urothelial treatment is systemic therapy after radical resection, without radiographically evident recurrence. Pathologic stage, prior neoadjuvant exposure and, for the MRD strategy, ctDNA status define the specific risk group; ctDNA positivity alone is not radiographic metastatic disease.[^13][^16][^9]

### Clinical boundaries
- Post-cystectomy (or appropriately selected post-nephroureterectomy) with high-risk pathologic features (CheckMate 274: ypT2–T4a and/or ypN+ after neoadjuvant cisplatin, or pT3–T4a and/or pN+ without neoadjuvant chemo — exact eligibility in the protocol/label; restage from source if needed)[^1].
- Note neoadjuvant / perioperative exposure: prior EV+pembro or durvalumab changes adjuvant counseling (overlap, cumulative neuropathy, irAE)[^3][^4].
- Cisplatin eligibility, residual disease, margins, histology/variant, surgical recovery, and ctDNA MRD status if considering IMvigor011-path atezolizumab[^5][^6].

## Staging and risk classification

Use the 2025 UICC TNM, 9th edition, as presented in EAU 2026; distinguish clinical cTNM from postoperative pTNM and post-neoadjuvant ypTNM.[^22]

| Anatomic group | Definition / decision boundary[^22] |
|---|---|
| T2 | Muscularis-propria invasion; T2a inner half, T2b outer half.[^22] |
| T3 | Perivesical tissue invasion; T3a microscopic, T3b macroscopic.[^22] |
| T4 | T4a adjacent prostate stroma/seminal vesicles/uterus/vagina; T4b pelvic or abdominal wall.[^22] |
| Regional nodes / metastases | N1 single true-pelvic node; N2 multiple true-pelvic nodes; N3 common iliac nodes. M1a nonregional nodes; M1b other distant sites.[^22] |

Adjuvant eligibility is defined by final stage, margins, prior systemic exposure and the selected trial/label; radiographic recurrence moves the decision to recurrent/metastatic treatment.[^17][^18]

## Workup

| Assessment | When / why | Decision consequence |
|---|---|---|
| Pathology / local assessment | Review TURBT with detrusor muscle, grade, CIS, lymphovascular invasion and subtype; expert GU review for variant histology. | Establish muscle invasion and whether conventional-UC evidence applies.[^22] |
| Anatomic staging | CT chest/abdomen/pelvis including urographic evaluation; MRI when needed for local extent or contrast limitations. | Separate local/regional M0 disease from distant spread; document sites before therapy.[^22] |
| Conditional imaging | Bone imaging for suspicious symptoms/findings; brain imaging for neurologic symptoms. | Routine bone/brain screening is not required for otherwise asymptomatic conventional MIBC; small-cell disease has a separate staging approach.[^22] |
| Treatment fitness | ECOG, frailty/comorbidity, renal function, hearing, neuropathy, cardiac status; CBC, chemistry/electrolytes and hepatic tests before systemic therapy. | Select cisplatin, ADC/ICI or local therapy; address obstruction and reassess renal function when relevant.[^22][^20] |
| Postoperative reconciliation | Review cystectomy stage/nodes/margins, recovery, prior regimen and current imaging; if choosing MRD-directed atezolizumab, serial plasma testing starts ≥6 weeks after cystectomy. | Distinguish recurrence-free adjuvant candidates from radiographic relapse; do not add untested sequential ICIs.[^18] |


## Commercial tests

| Test / assay | Indication, specimen and timing | Evidence and management consequence | Limitations |
|---|---|---|---|
| Signatera CDx, tumor-informed plasma MRD | FFPE tumor plus matched blood to construct the assay; serial plasma beginning ≥6 weeks after cystectomy, every 6 weeks for 9 months and final test at 1 year. | FDA-authorized selector for adjuvant atezolizumab after cystectomy when ctDNA MRD-positive; a positive result prompts imaging confirmation of no radiographic recurrence.[^19][^18] | Negative does not exclude MRD; continue serial testing. Not a germline assay, standalone diagnosis, or validated reason to omit cystectomy/chemoradiation. Contraindicated after allogeneic marrow transplant.[^19] |
| Commercial molecular subtyping / DDR panels | Tumor tissue; generally research or trial enrollment in localized disease. | Basal/luminal subtype and DNA-repair alterations have response associations; routine omission of definitive local therapy or selection of one perioperative regimen is not established.[^22] | Association with response is not proof of benefit from assay-directed treatment; do not substitute a branded classifier for stage/fitness-based planning.[^22] |
| PD-L1 IHC | Use only when the exact drug/jurisdiction requires it. | US nivolumab adjuvant and EV/pembrolizumab perioperative indications do not require PD-L1 positivity.[^17][^23] | European PD-L1 restrictions differ; no universal predictive cutoff across assays/settings.[^22] |


## Treatment selection and sequencing

```algorithm
title: Adjuvant therapy after radical surgery for urothelial carcinoma
? Perioperative therapy received
  - Perioperative EV + pembrolizumab
    Complete protocol adjuvant EV + pembrolizumab {EV-303}{EV-304}[^4][^10][^11]
    No added adjuvant nivolumab by default[^1][^4]
    High-risk residual at surgery: surveillance or trial[^3][^4]
  - Perioperative durvalumab + GC
    Complete adjuvant durvalumab q4wk ×8 {NIAGARA}[^3][^12]
    High-risk residual at surgery: surveillance or trial[^3][^4]
  - No perioperative ICI, high-risk disease
    ? Choose after recovery and immune-risk review
      - No neoadjuvant platinum, cisplatin-eligible
        Gemcitabine–cisplatin ×4, guideline-supported[^20][^22]
      - High risk: ypT2+/ypN+ after NAC, or pT3+/pN+ (CheckMate 274)
        Nivolumab up to 1 year {CheckMate 274}[^1][^13]
        Or pembrolizumab 1 year; DFS benefit, off label {AMBASSADOR}[^2][^14][^21]
        Or observation[^1]
      - Post-cystectomy ctDNA MRD-positive (Signatera CDx)
        Atezolizumab up to 1 year {IMvigor011}[^16][^18][^19]
      - ctDNA negative
        Does not by itself justify withholding nivolumab[^17][^19]
      - Unselected, atezolizumab
        Not supported; negative trial {IMvigor010}[^15]
```

| Clinical context | Option | Key inclusion | Typical duration |
|---|---|---|---|
| High-risk disease after radical surgery without perioperative ICI | Nivolumab or observation[^1] | CheckMate 274-type risk and recovery[^1]. | One year in trial[^1]. |
| High-risk disease after radical surgery | Pembrolizumab or observation[^2] | AMBASSADOR DFS evidence; OS was not reported in the retrieved abstract[^2]. | One year in trial[^2]. |
| Post-cystectomy ctDNA MRD-positive disease | Atezolizumab pathway[^5] | IMvigor011/FDA companion-diagnostic setting[^18][^19]. | Up to one year in trial[^5]. |
| Prior perioperative ICI/ADC or outside evidence | Individualize surveillance or trial[^3][^4] | Avoid untested second adjuvant ICI sequencing[^3][^5]. | Individualized[^5]. |
- Observation is an option based on pathologic risk, recovery and immune risk. A negative ctDNA result does not exclude MRD and is not a validated reason by itself to withhold otherwise indicated nivolumab.[^19][^17]
- Upper-tract: CheckMate 274 enrolled MIUC including UTUC; do not invent UTUC-specific HRs — not separately reported in the retrieved abstracts[^1].

### Sequencing across lines

| Prior treatment or postoperative state | Next treatment order | Branch point / evidence boundary |
|---|---|---|
| Resectable MIBC selected for EV-303/EV-304 | Neoadjuvant EV plus pembrolizumab → cystectomy → protocol-defined adjuvant EV plus pembrolizumab[^4]. | This is one perioperative package; do not add separate adjuvant nivolumab by default after prior perioperative ICI/EV[^4][^1]. |
| Cisplatin-eligible MIBC selected for NIAGARA | Neoadjuvant durvalumab plus GC → cystectomy → adjuvant durvalumab[^3]. | NIAGARA likewise tests one perioperative package, not subsequent adjuvant-ICI switching[^3]. |
| High-risk disease after radical surgery without perioperative ICI | Adjuvant nivolumab or observation; pembrolizumab is a DFS-positive alternative in AMBASSADOR[^1][^2]. | Choose after recovery and immune-risk assessment; the trials do not establish serial PD-1/PD-L1 therapy[^1][^2]. |
| ctDNA MRD-positive after cystectomy | Atezolizumab up to one year in the IMvigor011/FDA companion-diagnostic pathway[^5]. | This is distinct from unselected IMvigor010, which was negative[^5]. |
| High-risk residual disease after perioperative EV plus pembrolizumab or NIAGARA | Surveillance or clinical trial discussion[^3][^4]. | A preferred salvage-adjuvant sequence is not established in the retrieved sources[^3][^5]. |

## Approved drugs and regimens

US regulatory status checked 2026-10-21; guideline-supported off-label regimens are identified separately. Doses below are adult starting regimens; component-specific modification rules follow.

| Regimen | Exact setting / role | Dose, route, schedule and total duration | Administration and restrictions |
|---|---|---|---|
| Nivolumab | US FDA: high-risk UC after radical resection; no PD-L1 requirement | 240 mg IV q2wk or 480 mg IV q4wk, over 30 min; Until recurrence/unacceptable toxicity, maximum 1 year | Risk/prior NAC must match adjuvant evidence; UTUC efficacy is not independently established by the all-MIUC approval[^17] |
| Atezolizumab | US FDA: post-cystectomy MIBC with ctDNA MRD by FDA-authorized test; no radiographic recurrence | 840 mg IV q2wk,1200 mg q3wk or 1680 mg q4wk; Up to1 year, stop for recurrence/unacceptable toxicity | First infusion 60 min, later30 min if tolerated. IMvigor011 used1680 mg q4wk×≤12; serial MRD window6 weeks–1 year[^18][^19] |

### Guideline-supported or trial-supported alternatives, distinct from US adjuvant approval

| Regimen | Exact setting / role | Dose, route, schedule and total duration | Administration and restrictions |
|---|---|---|---|
| Gemcitabine–cisplatin | High-risk postoperative UC without prior neoadjuvant platinum; guideline-supported | Gemcitabine 1000 mg/m² IV days 1, 8 + cisplatin 70 mg/m² IV day 1 q21d; Four 21-day cycles per selected postoperative protocol | Cisplatin hydration/antiemetics; assess GFR, hearing, neuropathy and cardiac fitness; use protocol-specific renal modifications[^20] |
| Pembrolizumab, AMBASSADOR schedule | DFS-positive adjuvant trial; standalone post-resection UC indication is not in the retrieved US KEYTRUDA label | 200 mg IV q3wk; One year in AMBASSADOR; stop for recurrence/toxicity | Discuss evidence and off-label status explicitly; do not confuse with FDA-approved perioperative EV/pembrolizumab[^21][^22] |

For patients already on perioperative EV/pembrolizumab or NIAGARA, complete that regimen’s planned adjuvant component when appropriate; do not automatically switch to a second adjuvant ICI. See the [perioperative regimen table](../neoadjuvant-mibc/evidence.md#approved-drugs-and-regimens).[^23][^24]


## Counseling, toxicity, and monitoring

### Prescribing checks and actions

| Regimen / issue | Baseline and on-treatment checks | Hold, modify, stop and counseling |
|---|---|---|
| PD-1/PD-L1 component | Liver enzymes, creatinine and thyroid function at baseline and periodically; review bowel, respiratory, endocrine, skin and neurologic symptoms at each treatment encounter. | No dose reduction. Hold grade 2 pneumonitis; permanently stop grade 3–4. Pembrolizumab also requires permanent discontinuation for recurrent grade 2 pneumonitis.[^21] For other agents, use their own recurrence/restart table. Other organ events use the agent-specific table; endocrine replacement can be lasting. New dyspnea, persistent diarrhea, jaundice, severe weakness, chest pain or confusion requires urgent evaluation, including after treatment ends.[^17][^18][^21] |
| Gemcitabine–cisplatin | CBC, creatinine/eGFR, electrolytes including Mg/Ca/phosphate and hepatic tests at baseline and before each treatment; assess hearing and neuropathy. Give hydration and multi-agent antiemetics; review nephrotoxic/ototoxic co-medications. | Protocol example: delay for ANC 0.5–<1.0×10⁹/L or platelets 50–<75×10⁹/L; more severe cytopenia/febrile neutropenia prompts recovery, dose review and possible G-CSF. If day 8 cannot be delivered, omit rather than shift it. Renal decline, grade ≥2 neuropathy or hearing change requires cisplatin reassessment. Fever, oliguria, uncontrolled vomiting or bleeding needs urgent contact; discuss fertility before treatment. These are eviQ protocol rules, not universal FDA thresholds.[^20] |
| MRD-directed atezolizumab | Continue radiographic assessment; confirm disease-free imaging before treatment. Monitor immune toxicity as above. | A negative ctDNA test during therapy is not a label-defined early-stop rule; complete the planned course unless recurrence/toxicity. A positive result does not by itself define M1 disease.[^18][^19] |


### Evidence and counseling

| Regimen and comparator | Trial-level safety outcomes | Counseling focus |
|---|---|---|
| Nivolumab versus placebo, CheckMate 274 | Grade ≥3 treatment-related AEs 17.9% vs 7.2%[^1]. | Promptly report cough/dyspnea, diarrhea, abdominal pain, rash, jaundice, fatigue, or endocrine symptoms; immune toxicity may require a hold, corticosteroids, or hormone replacement[^1]. |
| Pembrolizumab versus observation, AMBASSADOR | Grade ≥3 AEs 50.6% vs 31.6%[^2]. | Use the same immune-toxicity counseling; coordinate with recovery after radical surgery[^2]. |
| Perioperative EV plus pembrolizumab | Grade ≥3 AEs 71.3% vs 45.9% with RC+PLND alone in EV-303 and 75.7% vs 67.2% with neoadjuvant GC followed by RC in EV-304[^4]. | Report rash, neuropathy, visual symptoms, thirst/polyuria, or immune symptoms promptly[^4]. |
| Perioperative durvalumab plus GC | Grade 3–4 treatment-related AEs 40.6% vs 40.9% with neoadjuvant GC followed by RC in NIAGARA[^3]. | Review fever/infection, cytopenias, renal and neuropathy symptoms, and immune toxicity[^3]. |

### On-treatment monitoring

| SOC/option regimen | Hallmark monitoring toxicity and available rate | Patient action / clinic response |
|---|---|---|
| Nivolumab, pembrolizumab, or atezolizumab adjuvant pathway | CheckMate 274 nivolumab: grade ≥3 treatment-related AEs 17.9% vs 7.2% with placebo[^1]. AMBASSADOR pembrolizumab: grade ≥3 AEs 50.6% vs 31.6% with observation[^2]. A comparable IMvigor011 named immune-event rate was not retrieved[^5]. | Before each dose, review bowel, lung, liver, thyroid/adrenal, and skin symptoms. Persistent diarrhea/abdominal pain, cough/dyspnea, jaundice, marked fatigue, or palpitations needs prompt contact; immune events may require holding treatment, corticosteroids, or lasting hormone replacement[^1][^2]. |
| Perioperative EV plus pembrolizumab | EV-303 FDA-label treatment-arm rates (single-arm label rates; no paired comparator % in the retained label table): rash 54%, grade 3–4 7%; neuropathy 39%, grade 3–4 3%; increased glucose 72%, grade 3–4 12%[^4]. EV-304: rash 63%, grade 3–4 12%; neuropathy 43%, grade 3–4 3%; hyperglycemia 20%, grade 3–4 7%[^4]. Trial-level grade ≥3 AEs 71.3% vs 45.9% with RC+PLND alone (EV-303) and 75.7% vs 67.2% with neoadjuvant GC (EV-304)[^4]. | Monitor cumulative neuropathy, glucose symptoms, skin, vision, renal function, and immune toxicity before postoperative doses; new numbness/weakness, thirst/polyuria, rash, vision change, dyspnea, or persistent diarrhea requires prompt assessment[^4]. |
| Perioperative durvalumab plus GC | NIAGARA grade 3–4 treatment-related AEs 40.6% vs 40.9% with neoadjuvant GC alone; a comparable named monitoring rate was not extracted[^3]. | Monitor CBC, renal function, electrolytes, neuropathy/hearing, and immune symptoms; fever, infection symptoms, reduced urine output, dyspnea, or severe diarrhea needs urgent assessment[^3]. |

## Surveillance and treatment de-escalation

### Post-cystectomy imaging schedule (EAU practice framework)

| Time after cystectomy | Chest/abdomen/pelvis CT (incl. upper tract when indicated)[^6] | Notes[^6] |
|---|---|---|
| Every 6 months through 36 months[^6] | CT[^6] | Panel framework; intensify upper-tract monitoring if multifocal disease, CIS, or positive ureteral margins[^6] |
| Annually thereafter through ~60 months[^6] | CT[^6] | Consider stopping routine CT after 5 years in majority of patients without ongoing high-risk features[^6] |

| Phase | Monitoring cadence | Stop, hold, or de-escalate | Re-escalation / next line |
|---|---|---|---|
| Adjuvant nivolumab or pembrolizumab ×1 year | Labs and immune-symptom review each cycle; ctDNA serial testing if using IMvigor011 pathway[^1][^2][^5]. | Complete the planned one-year course unless recurrence or toxicity; organ-specific hold/stop rules are in the prescribing table[^1][^2]. ctDNA-negative patients should not receive unselected adjuvant atezolizumab (IMvigor010 negative)[^5]. | New ctDNA positivity → confirm no radiographic recurrence and assess MRD-directed eligibility; radiographic recurrence → recurrent/metastatic treatment; avoid untested second adjuvant ICI after perioperative EV/pembro or NIAGARA[^3][^4][^5]. |
| ctDNA MRD-positive adjuvant atezolizumab | ctDNA per companion-diagnostic schedule; immune monitoring[^5]. | Stop at 1 year or progression; hold for immune toxicity[^5]. | Progression → mUC systemic options[^5][^6]. |

- Prior perioperative EV plus pembrolizumab or NIAGARA completes the intended adjuvant component; separate CheckMate 274-style adjuvant ICI is not the default[^3][^4].
- Observation remains reasonable when risk is lower, recovery is poor, or prior perioperative ICI makes adjuvant PD-1 inappropriate; imaging follows the EAU schedule above[^1][^5][^6].


Published DFS landmarks only at 36, 48, and 60 months (nivolumab 45.1%, 41.2%, 36.4% vs placebo 35.3%, 33.0%, 30.9%)[^8].

## Landmark evidence

These rows mix perioperative (changes adjuvant need) and true adjuvant trials. Indirect comparison only[^5].

<!-- .cross_trial -->
| Trial | Population | Intervention arm | Control arm | Key outcomes (both arms) | Key HR | Takeaway / interpretation and evidence status |
|-------|------------|------------------|-------------|--------------------------|--------|-----------------|
| EV-303 / KEYNOTE-905 NCT03924895 | Cisplatin-ineligible or declined MIBC; RC+PLND candidates; N=344[^4] | EV+pembrolizumab q3wk ×3 → RC+PLND → EV ×6 and pembrolizumab ×14; total EV 9, pembrolizumab 17 cycles (~1 year of dosing plus surgery interval).[^10] | RC+PLND alone[^4] | 2-y EFS 74.7% vs 39.4%; 2-y OS 79.7% vs 63.1%; pCR 57.1% vs 8.6%; grade ≥3 AE 71.3% vs 45.9%[^4]. DOR not applicable: EFS/pCR perioperative endpoints.[^10] | EFS HR 0.40 (0.28–0.57); OS HR 0.50 (0.33–0.74)[^4] | Tests a complete perioperative strategy. Do not extrapolate its effect to adjuvant-only EV/pembrolizumab.[^4] Vulsteke 2026 NEJM; FDA Padcev label cisplatin-ineligible[^4] |
| EV-304 / KEYNOTE-B15 NCT04700124 | Cisplatin-eligible MIBC; N=808[^4] | EV+pembrolizumab q3wk ×4 → RC+PLND → EV ×5 and pembrolizumab ×13; total EV 9, pembrolizumab 17 cycles (~1 year of dosing plus surgery interval).[^11] | GC q3wk ×4 (12-week course) → RC; no adjuvant systemic component.[^11] | Median EFS NR vs 48.5 mo; 2-y EFS 79.4% vs 66.2%; 2-y OS 86.9% vs 81.3%; pCR 55.8% vs 32.5%; grade ≥3 AE 75.7% vs 67.2%[^4]. DOR not applicable: EFS/pCR endpoints.[^11] | EFS HR 0.53 (0.41–0.70); OS HR 0.65 (0.48–0.89)[^4] | Positive perioperative comparison against neoadjuvant GC. It does not justify switching to a separate adjuvant ICI.[^4] FDA Padcev label / EV-304 labeled perioperative use[^4] |
| NIAGARA NCT03732677 | Cisplatin-eligible MIBC; N=533 vs 530[^3] | Neoadjuvant durvalumab + GC q3wk ×4 (12 weeks) → RC → adjuvant durvalumab q4wk ×8 (32 weeks); total 12 durvalumab doses separated by surgery.[^12] | Neoadjuvant GC q3wk ×4 (12 weeks) → RC; no adjuvant systemic component.[^12] | 24-mo EFS 67.8% vs 59.8%; 24-mo OS 82.2% vs 75.2%; TRAE grade 3–4 40.6% vs 40.9%; RC 88.0% vs 83.2%. pCR % not in NEJM abstract; FDA summary: pCR not statistically different[^3]. DOR not applicable; total planned durvalumab is 12 doses (4 neoadjuvant + 8 adjuvant), separated by surgery.[^12] | EFS HR 0.68 (0.56–0.82); OS HR 0.75 (0.59–0.93)[^3] | Tests neoadjuvant and adjuvant durvalumab as one package, not the independent effect of each component.[^3] Powles 2024 NEJM PMID 39282910[^3] |
| CheckMate 274 | High-risk MIUC after radical surgery; N=709[^1] | Nivolumab 240 mg q2wk for up to 1 year; earlier stop for recurrence/discontinuation, including toxicity.[^13] | Placebo q2wk for up to 1 year, with the same recurrence/discontinuation boundary.[^13] | Primary median DFS 20.8 vs 10.8 mo[^1]. At ≥5-y minimum follow-up: median DFS 21.9 vs 11.0 mo (not a 5-y DFS %); DFS landmarks 45.1%/41.2%/36.4% vs 35.3%/33.0%/30.9% at 36/48/60 mo; median OS 75.0 vs 50.1 mo[^8]. DOR not applicable after complete resection; DFS is the relevant recurrence endpoint.[^13] | DFS HR 0.70 (98.22% CI 0.55–0.90) primary[^1]; 5-y DFS HR 0.74 (0.61–0.90); OS HR 0.83 (0.67–1.02)[^8] | Supports adjuvant nivolumab for trial-defined high-risk disease. Updated OS confidence interval includes no effect.[^1][^8] Bajorin 2021 NEJM PMID 34077643[^1]; Galsky 2026 Ann Oncol PMID 41110694[^8] |
| AMBASSADOR A031501 NCT03244384 | High-risk MIUC after radical surgery; N=702[^2] | Pembrolizumab 200 mg q3wk for 1 year (18 cycles); earlier discontinuation for recurrence/toxicity.[^14] | Observation[^2] | Median DFS 29.6 vs 14.2 mo; grade ≥3 AE 50.6% vs 31.6%. OS not in abstract[^2]. DOR not applicable in this disease-free postoperative setting.[^14] | DFS HR 0.73 (0.59–0.90)[^2] | DFS-positive adjuvant alternative. OS was not available in the retrieved abstract. Standalone adjuvant use is off-label in the retrieved US label.[^2][^21][^22] 2025 NEJM PMID 39282902[^2] |
| IMvigor010 NCT02450331 | High-risk MIUC after radical surgery; N=809[^5] | Atezolizumab 1, 200 mg q3wk ×16 or 1 year, whichever occurs first; earlier recurrence, unacceptable toxicity, withdrawal or study termination.[^15] | Observation[^5] | Median DFS 19.4 vs 16.6 months with observation; primary endpoint not met. DOR not applicable after radical resection.[^15] | DFS HR 0.89 (95% CI 0.74–1.08); P=0.24.[^15] | Negative unselected adjuvant trial. Do not transfer MRD-selected IMvigor011 benefit to all postoperative patients.[^5][^15] Unselected; do not use — guideline/practice boundary[^5] |
| IMvigor011 NCT04660344 | Post-cystectomy MIBC with ctDNA MRD+ (serial); N=250 (2:1)[^5] | Atezolizumab q4wk for up to 1 year after ctDNA conversion.[^16] | Placebo q4wk for up to 1 year.[^16] | Median DFS 9.9 vs 4.8 mo; median OS 32.8 vs 21.1 mo[^5]. DOR not applicable: no radiographic disease at randomization.[^16] | DFS HR 0.64 (0.47–0.87); OS HR 0.59 (0.39–0.90)[^5] | Supports the ctDNA MRD-positive post-cystectomy pathway. A negative assay does not exclude MRD.[^5][^18][^19] FDA 15 May 2026; companion Signatera CDx — practice framing per guideline[^5] |

## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| PD-L1 | Not required for CheckMate 274 ITT DFS benefit[^1] | Larger DFS effect in PD-L1 ≥1% subgroup (primary DFS HR 0.55; 5-y DFS HR 0.58)[^1][^8] | Do not withhold nivolumab solely for PD-L1-negative disease based on ITT[^1]. | Subgroup enrichment is not a registration selector for adjuvant nivolumab[^1][^8]. |
| ctDNA MRD (Signatera) | Companion diagnostic selecting adjuvant atezolizumab after cystectomy (IMvigor011 / FDA)[^5] | CheckMate 274 5-year exploratory baseline ctDNA correlates with recurrence risk[^8] | Serial testing until positive or end of the recommended 12-month window selects the atezolizumab pathway[^5]. | Exploratory CheckMate 274 ctDNA is not the registration companion for nivolumab[^1][^8]. |
| Nectin-4 | Not an adjuvant IO selector in these trials[^1][^5] | Perioperative EV plus pembrolizumab context on neoadjuvant/mUC pages[^4] | No change to classic adjuvant IO choice on this page[^1][^5]. | Not used to select adjuvant nivolumab, pembrolizumab, or atezolizumab[^1][^5]. |
| HER2 | Not an adjuvant IO selector[^1][^5] | Metastatic / tumor-agnostic HER2 context elsewhere[^5] | No adjuvant decision change on this page[^1][^5]. | No validated adjuvant assay role here[^1][^5]. |
| FGFR | Not an adjuvant IO selector[^1][^5] | Metastatic FGFR3 / erdafitinib pathway[^5] | No adjuvant decision change on this page[^1][^5]. | Adjuvant setting does not use FGFR to select IO[^1][^5]. |

## Upcoming research

Field direction: perioperative EV plus pembrolizumab and NIAGARA are reshaping who still needs classic adjuvant IO, while ctDNA MRD (IMvigor011) adds a biomarker branch; residual disease after perioperative therapy and dual EV/IO then MRD-positive pathways remain open questions[^3][^4][^5].

| Program or question | Why it may change care | Evidence status |
|---|---|---|
| AMBASSADOR overall survival | Clarifies whether adjuvant pembrolizumab DFS benefit translates to mature OS versus observation[^2]. | Peer-reviewed DFS report; OS follow-up pending in this pack[^2]. |
| High-risk yp residual disease after perioperative EV plus pembrolizumab or NIAGARA | Defines adjuvant or next systemic options when pathologic residual disease persists[^3][^4]. | Not answered in retrieved sources; treat as a care-changing evidence gap[^3][^4]. |
| Perioperative EV plus pembrolizumab then later ctDNA MRD positivity | Sequencing when both pathways apply[^4][^5]. | Not defined in retrieved sources[^4][^5]. |


## Guideline references

- [NCCN Bladder Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1417)
- [EAU Muscle-invasive and metastatic bladder cancer guideline](https://uroweb.org/guidelines/muscle-invasive-and-metastatic-bladder-cancer)
- [ESMO bladder cancer guideline](https://www.esmo.org/guidelines/esmo-clinical-practice-guideline-bladder-cancer)

## Sources

1. [Bajorin et al. (2021). CheckMate 274. *New England Journal of Medicine*. PMID: 34077643](https://pubmed.ncbi.nlm.nih.gov/34077643/)
2. [Apolo et al. (2025). AMBASSADOR. *New England Journal of Medicine*. PMID: 39282902](https://pubmed.ncbi.nlm.nih.gov/39282902/)
3. [Powles et al. (2024). NIAGARA. *New England Journal of Medicine*. PMID: 39282910](https://pubmed.ncbi.nlm.nih.gov/39282910/)
4. [FDA Padcev label, revised 2026](https://astellas.us/docs/padcev_label.pdf)
5. [NCCN Bladder Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1417)
6. [EAU Muscle-invasive and metastatic bladder cancer guideline](https://uroweb.org/guidelines/muscle-invasive-and-metastatic-bladder-cancer)
7. [ESMO bladder cancer guideline](https://www.esmo.org/guidelines/esmo-clinical-practice-guideline-bladder-cancer)
8. [Galsky et al. (2026). CheckMate 274 5-year efficacy and ctDNA. *Annals of Oncology*. PMID: 41110694](https://pubmed.ncbi.nlm.nih.gov/41110694/)

9. [NCI PDQ: Bladder Cancer Treatment, health-professional version](https://www.cancer.gov/types/bladder/hp/bladder-treatment-pdq). Access: full text; supporting location: Stage information, TNM tables and treatment-by-stage sections. Retrieved 2026-10-21.

10. [Perioperative Enfortumab Vedotin and Pembrolizumab in Bladder Cancer.](https://pubmed.ncbi.nlm.nih.gov/41707170/). PMID: 41707170. DOI: 10.1056/NEJMoa2511674. Access: abstract-only; supporting location: Abstract Methods. Retrieved 2026-10-21.

11. [Enfortumab Vedotin and Pembrolizumab in Cisplatin-Eligible Bladder Cancer.](https://pubmed.ncbi.nlm.nih.gov/42485627/). PMID: 42485627. DOI: 10.1056/NEJMoa2601486. Access: abstract-only; supporting location: Abstract Methods. Retrieved 2026-10-21.

12. [Perioperative Durvalumab with Neoadjuvant Chemotherapy in Operable Bladder Cancer.](https://pubmed.ncbi.nlm.nih.gov/39282910/). PMID: 39282910. DOI: 10.1056/NEJMoa2408154. Access: abstract-only; supporting location: Abstract Methods. Retrieved 2026-10-21.

13. [Adjuvant Nivolumab versus Placebo in Muscle-Invasive Urothelial Carcinoma.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8215888/). PMID: 34077643. DOI: 10.1056/NEJMoa2034442. Access: full-text via PMC efetch; supporting location: Methods: Trial design and treatments. Retrieved 2026-10-21.

14. [Adjuvant Pembrolizumab versus Observation in Muscle-Invasive Urothelial Carcinoma.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11698643/). PMID: 39282902. DOI: 10.1056/NEJMoa2401726. Access: PMC BioC full-text; supporting location: Methods: treatment. Retrieved 2026-10-21.

15. [Adjuvant atezolizumab versus observation in muscle-invasive urothelial carcinoma (IMvigor010): a multicentre, open-label, randomised, phase 3 trial.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8495594/). PMID: 33721560. Access: PMC full text via NCBI XML; supporting location: Abstract Methods. Retrieved 2026-10-21.

16. [ctDNA-Guided Adjuvant Atezolizumab in Muscle-Invasive Bladder Cancer.](https://pubmed.ncbi.nlm.nih.gov/41124204/). PMID: 41124204. Access: abstract-only; supporting location: Abstract Methods. Retrieved 2026-10-21.


17. [OPDIVO US prescribing information, current retrieved label](https://packageinserts.bms.com/pi/pi_opdivo.pdf). Full source text read 2026-10-21; supporting location: §§1.10,2.1–2.3,5.1,14 urothelial studies; adjuvant and cisplatin/gemcitabine schedules.

18. [TECENTRIQ US prescribing information, current2026 label](https://www.gene.com/download/pdf/tecentriq_prescribing.pdf). Full source text read 2026-10-21; supporting location: §§1.6,2.1–2.3,5.1,14.6 IMvigor011; serial MRD selection and one-year adjuvant course.

19. [Signatera CDx FDA technical document, P260004](https://www.accessdata.fda.gov/cdrh_docs/pdf26/P260004D.pdf). Full source text read 2026-10-21; supporting location: §§1–5.2, pp1–4: intended use, contraindication, limitations, specimens, serial schedule and result interpretation.

20. [eviQ4036 perioperative gemcitabine/cisplatin protocol](https://www.eviq.org.au/medical-oncology/urogenital/bladder-and-urothelial/4036-bladder-urothelial-neoadjuvant-adjuvant-cispl). Full source text read 2026-10-21; supporting location: Treatment schedule, clinical information, dose modifications and POUT evidence; operational protocol, not US regulatory source.

21. [KEYTRUDA US prescribing information, July2026](https://www.merck.com/product/usa/pi_circulars/k/keytruda/keytruda_pi.pdf). Full source text read 2026-10-21; supporting location: §§1.7,2.2–2.3,5.1,14.7; UC/NMIBC and perioperative MIBC dosing, immune-toxicity table.

22. [EAU 2026 MIBC full guideline](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-Guidelines-on-Muscle-invasive-and-Metastatic-Bladder-Cancer-2026_2026-03-30-080305_dfon.pdf). Full source text read 2026-10-21; supporting location: §§4.2,4.9,5.1–5.6,6.2,6.5,6.8,9; printed pp11–20,22–29,42–44,49–57.

23. [PADCEV US prescribing information, July2026](https://astellas.us/docs/padcev_label.pdf). Full source text read 2026-10-21; supporting location: §§1,2.1–2.2 Tables1–4,5.1–5.5,7.1,8.6,14; setting-specific schedules and toxicity actions.

24. [IMFINZI US prescribing information, May2026 bladder indications](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3&type=display). Full source text read 2026-10-21; supporting location: §§1,2,5.1,14 POTOMAC/NIAGARA: regimen, selection, response assessments.

## Changelog

- 2026-10-26: Presentation update. Made takeaway/interpretation explicit in landmark evidence tables, retaining cited outcomes, applicability limits and clinical review dates.

- 2026-10-26: Removed generated outcome figures at the owner’s request. Numerical evidence and source citations remain in tables. Presentation-only change, clinical review dates unchanged.

- 2026-10-21: Added source-verified staging, workup, commercial-test interpretation, operational regimens and component-specific monitoring; retained prior efficacy tables and response-duration readouts. Review scope is these additions and explicit corrections; unchanged legacy claims are not recertified.

- 2026-10-21: Added disease-state definition and audited every landmark row for planned treatment duration/stopping rules and response durability. Distinguished DOR, duration of CR, disease-free endpoints and observed exposure; unresolved primary-text gaps remain explicit. Unchanged legacy claims were not recertified.
- 2026-09-22: Replaced surveillance with EAU post-cystectomy CT every 6 months ×3 years then annual through ~60 months; added CheckMate 274 DFS landmark figure and Source #8; clarified median DFS vs landmark % in the landmark table; expanded Biomarkers to five-column table; mirrored EAU cadence in paired dotphrase.
- 2026-09-22: Renamed Upcoming trial results to Upcoming research; reframed for ongoing trials and field direction.
- 2026-09-22: Named placebo/observation/GC/surgery comparators in monitoring rates and labeled EV FDA rates as single-arm; mirrored comparator-named counseling in the paired dotphrase.
- 2026-09-22: Added line-level source superscripts ([^n]) linked to numbered Sources.
- 2026-09-22: Added Surveillance and treatment de-escalation section; strengthened quantified benefit counseling in dotphrase.
- 2026-09-21: Added EV-303 and EV-304 FDA-label neuropathy, glucose, and rash monitoring rates to the perioperative row.
- 2026-09-21: Added treatment sequencing and regimen-level on-treatment monitoring, including the IMvigor011 safety-reporting boundary.
- 2026-09-21: Renamed the prospective-evidence section to Upcoming trial results.
- 2026-09-21: Removed Bottom line; added a compact Guidelines table and disease → setting page framing. No treatment recommendations or trial statistics changed.
- 2026-09-21: filled EV-304 FDA approval (10 Jul 2026 — all MIBC cystectomy candidates); added IMvigor011 / Signatera ctDNA MRD adjuvant atezolizumab (FDA 15 May 2026) and clarified IMvigor010 remains negative for unselected adjuvant atezo
- 2026-09-14: expanded from stub; landscape table includes EV-303, EV-304 (now published), NIAGARA, CheckMate 274 5-year, AMBASSADOR, IMvigor010; perioperative SOC explicitly changes adjuvant counseling
- 2026-09-14: initial stub

- 2026-10-21: Independent specialist review clarified agent-specific pneumonitis recurrence and, where applicable, erdafitinib ocular restart/discontinuation rules.

- 2026-10-21: Retained pembrolizumab’s recurrent-grade-2 pneumonitis rule with its own label citation.

- 2026-10-21: Journal-editor review removed repeated adjuvant selection bullets and clarified earlier stopping for recurrence or toxicity.

- 2026-10-21: Journal-editor review restored named comparators beside perioperative toxicity rates.

- 2026-10-21: Corrected the grammar of the paired adjuvant stopping instruction without changing its meaning.

- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and revised it after round-1 independent review; merged the duplicate sequencing section without changing clinical text. Independent review pending.
