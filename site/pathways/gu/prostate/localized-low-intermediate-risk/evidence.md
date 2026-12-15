# Prostate → Localized low- and intermediate-risk disease

Last reviewed: 2026-10-26
Next review: 2027-01-24
Owner: Alex / GU clinic
Purpose: Select surveillance or definitive local treatment and identify when short-course ADT adds value
Status: source-reviewed core pathway — EAU 2026, ProtecT 15-year outcomes and RTOG 0815; 2026 long-term update explicitly conference-only

Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor. Earlier scope: 2026-10-26 added definitive-RT MARCAP interpretation only.  2026-10-21 new diagnosis/staging/workup organization, commercial-test decision context, prescribing and monitoring additions; prior clinical text retained with its existing source-specific limitations. Independent review status is recorded separately; no blanket recertification of legacy outcomes.

## Diagnosis

### Disease-state definition

Newly diagnosed cT1–2 N0 M0 prostate cancer within the EAU low/favorable-intermediate/unfavorable-intermediate categories in the table below. This is a pretreatment risk classification, not castration resistance.[^16]

Use an explicitly named risk system before selecting treatment. EAU 2026 Table 4.3 uses the categories below; its definitions are not identical to every NCCN/AUA framework. Clinical T stage in this table is based on DRE, with MRI findings recorded separately.[^1]

## Staging and risk classification

| EAU 2026 category | Criteria within localized cT1–2 disease | Decision context |
|---|---|---|
| Low risk | Grade group (GG) 1 and PSA <10 ng/mL[^1] | Active surveillance (AS) is standard for suitable men with >10-year life expectancy.[^2] |
| Favorable intermediate | GG2 and PSA <10, or GG1 and PSA 10–20 ng/mL[^1] | Consider AS only for selected low-volume disease; otherwise discuss surgery or RT.[^2] |
| Unfavorable intermediate | GG2 and PSA 10–20 ng/mL, or GG3[^1] | Definitive local treatment is generally the discussion for fit men with >10-year life expectancy; GG3 should be excluded from AS protocols.[^2] |

GG4–5, PSA >20, cT3–4, nodal or metastatic disease require the corresponding higher-risk pathway. Review pattern 4 percentage, cribriform/intraductal histology, systematic versus targeted biopsy extent, MRI extent, urinary/sexual function, comorbidity and life expectancy before applying a risk label.[^1][^2]


## Workup

| Assessment | When / purpose | Effect on management |
|---|---|---|
| Biopsy and MRI[^18] | Confirm grade group, pattern 4, cribriform/intraductal features and local extent before selecting surveillance or definitive therapy.[^18] | Risk classification and surveillance suitability; targeted-core counts need separate interpretation from systematic cores.[^18] |
| Metastatic staging[^18] | No additional staging imaging for low/favorable-intermediate disease; for unfavorable-intermediate or high-risk/locally advanced disease, PSMA PET/CT if available, otherwise abdominopelvic CT/MRI plus bone scan.[^18] | Document imaging method; PET stage migration does not automatically recreate a conventional-imaging trial population.[^18] |

Before ADT, assess cardiovascular/metabolic health, medications, fracture risk/DXA, sexual function and fertility priorities. Obtain PSA/testosterone, creatinine, liver tests, glucose/HbA1c and lipids; ECG before ADT, cardiology assessment for established cardiovascular disease.[^18]

See [PSMA PET tracers and pivotal trials](../commercial-tests/evidence.md#psma-pet-commercial-tracers) for the separate initial-staging and biochemical-recurrence study summaries.

## Commercial tests

| Test / intended use | Specimen, timing and evidence | Management impact / limitations |
|---|---|---|
| Decipher biopsy (22-gene) | Pretreatment prostate tissue; selective prognostic refinement when it can change the discussion.[^18] | Adds risk information to grade/PSA/MRI; routine testing is not recommended. Prognosis does not itself prove benefit from omitting ADT.[^18] |
| Artera short-ADT predictive model | Pretreatment digital pathology + clinical variables; locked RTOG 9408 validation compared RT ±4 months ADT.[^13] | Use the specific output and validated population; ASTuTE tested decision change, not preserved survival after omission.[^14] |
| GPS / Prolaris | Diagnostic tissue risk refinement; GPS PASS and Prolaris cohorts address surveillance selection.[^10][^11] | GPS did not add prediction beyond PSA density/grade in PASS; observational selection is not proof of safe long-term de-escalation.[^10][^11] |



### Applying commercial tests to a localized case

For a patient considering AS, first reconcile grade, MRI, tumor extent and the planned surveillance protocol. If uncertainty remains and the result would change the decision, discuss Decipher, Prolaris or GPS as selective risk refinement. GPS PASS data were negative for incremental prediction beyond PSA density/grade; Prolaris selection/retention cohorts do not establish long-term oncologic safety.[^9][^10][^11]

For unfavorable-intermediate disease choosing RT, distinguish a prognostic Decipher score from Artera's short-ADT predictive output. RTOG 0126 had no ADT in either randomized arm; it cannot directly establish safe ADT omission. Artera's locked RTOG 9408 validation directly evaluated four months ADT versus none, but in an older RT/staging setting. A negative result supports a discussion of uncertainty and competing harms, not an automatic omission instruction.[^12][^13]

Recent update: ASTuTE (2026) changed final ADT decisions in 27.5% of 200 patients; its endpoint was decision change, not demonstrated preservation of MFS/OS. Current Prolaris + AI adds an undergrading output to the older CCR platform; check which component the cited evidence evaluates.[^14][^15]

See [Commercial tests — assay comparison and primary studies](../commercial-tests/evidence.md).

## Treatment selection and sequencing

```algorithm
title: Localized low- and intermediate-risk prostate cancer (EAU risk groups)
? Risk group and life expectancy
  - Asymptomatic, life expectancy <10 years
    Watchful waiting, symptom-directed[^2]
  - Low risk, life expectancy >10 years
    Active surveillance with defined biopsy, MRI, PSA plan[^2]
      ? New PSA or MRI concern on AS
        - Before changing treatment
          Repeat MRI or biopsy; PSA/MRI change alone not a trigger[^2]
  - Selected favorable intermediate, low-volume GG2, no cribriform/intraductal
    AS or definitive treatment after counseling[^2]
  - Intermediate risk, fit for definitive therapy
    ? RP or RT by urinary, sexual, bowel tradeoffs
      - Radical prostatectomy
        RP -> Persistent PSA, pN1 or BCR: postoperative pathway[^2][^6]
      - Favorable intermediate, RT selected
        RT alone, no automatic ADT; LDR brachytherapy if good urinary function[^2]
      - Unfavorable intermediate, RT selected
        RT + 4–6 months ADT; no OS gain in primary report {RTOG 0815}[^2][^4] -> Set ADT stop date; bone/metabolic baseline[^2][^6]
? Not established equivalent care
  - Focal or whole-gland ablation
    Trial or registry; equivalence to RP/RT not established[^2]
  - ADT monotherapy
    Not standard curative treatment[^2]
```

| Group | Preferred discussion | Course / eligibility boundary |
|---|---|---|
| Low risk, >10-year life expectancy | AS with a defined biopsy/MRI/PSA plan.[^2] | Treatment can be deferred while curability is retained; do not substitute unstructured PSA checks for surveillance.[^2] |
| Asymptomatic disease, <10-year life expectancy | Watchful waiting (WW), directed toward symptoms rather than repeated curative-intent surveillance procedures.[^2] | AS and WW have different purposes; reassess the plan as health status changes.[^2] |
| Selected favorable intermediate / low-volume GG2 | AS or definitive treatment after counseling.[^2] | EAU AS example: <10% pattern 4, PSA <10, ≤cT2a, low MRI extent, ≤3 GG2-positive systematic cores and ≤50% involvement/core. Exclude cribriform/intraductal histology; targeted-core counts need separate interpretation.[^2] |
| Intermediate risk, fit for definitive therapy | RP or definitive RT; urinary, sexual and bowel tradeoffs guide selection.[^2] | RT approaches include moderate hypofractionation (60 Gy/20 fractions or 70 Gy/28 fractions) or appropriate brachytherapy/SBRT. Pelvic dose/technique belongs in radiation-oncology planning.[^2] |
| Favorable intermediate receiving RT | Discuss RT alone in appropriately selected patients; low-dose-rate brachytherapy monotherapy is an option with good urinary function. EAU permits specified SBRT schedules in favorable intermediate disease without ADT in GG2.[^2] | Avoid automatically adding ADT to all favorable intermediate patients; explain the risk/RT-technique context.[^2] |
| Unfavorable intermediate receiving RT | RT plus 4–6 months ADT; selected patients with good urinary function may consider a brachytherapy boost.[^2] | RTOG 0815 tested 6 months hormonal suppression with dose-escalated RT; disease-control benefits must be weighed against added toxicity, with no demonstrated OS benefit in the primary report.[^4] |
| Focal/whole-gland ablation | Trial or registry rather than an established equivalent to RP/RT.[^2] | Long-term comparative oncologic evidence is insufficient.[^2] |

ADT monotherapy is not standard curative treatment for asymptomatic low/intermediate-risk localized disease.[^2]

### Sequencing across lines

| Branch | Next step |
|---|---|
| AS with a new PSA/MRI concern | Repeat MRI/biopsy as appropriate before changing treatment; PSA kinetics or MRI progression alone should not automatically trigger definitive treatment.[^2] |
| RP selected | Review postoperative pathology and PSA; persistent PSA, pN1 or later BCR moves to the dedicated postoperative pathway.[^2][^6] |
| RT + finite ADT selected | Set ADT start/end dates, bone/metabolic baseline and post-treatment PSA/testosterone follow-up before treatment.[^2][^6] |

## Approved drugs and regimens

| Regimen / status | Eligibility / role | Dose, route, administration | Planned duration / restrictions |
|---|---|---|---|
| Relugolix (oral ADT example) | FDA advanced-prostate indication; use as the castration backbone when ADT is indicated in this chapter. It does not independently establish a finite RT-associated duration.[^19] | 360 mg PO day 1, then 120 mg PO daily, with or without food. If interrupted >7 days, repeat loading dose. Avoid oral P-gp inhibitors; if unavoidable, give relugolix first and separate ≥6 hours. Avoid combined P-gp/strong CYP3A inducers; if unavoidable, increase relugolix to 240 mg/day while coadministered.[^19] | Duration follows the disease-setting plan below. Check adherence before interpreting testosterone escape; ESRD/dialysis and severe hepatic impairment lack established pharmacokinetic data.[^18][^19] |
| Leuprolide depot — injectable ADT | FDA advanced-prostate indication; select the formulation and disease-specific ADT course.[^20][^18] | LUPRON DEPOT 22.5 mg IM every 12 weeks (one specified formulation); other depot strengths have different intervals and are not interchangeable by splitting doses.[^20] | Finite duration with local RT when selected; continuous castration in metastatic/CRPC care. Initial agonist flare can worsen pain, urinary obstruction or spinal disease; consider an antagonist when rapid suppression is needed and monitor closely.[^20][^18] |
| Degarelix — injectable ADT | FDA advanced-prostate indication; GnRH antagonist option when ADT is indicated.[^21] | 240 mg SC as two 120-mg abdominal injections initially, then 80 mg SC every 28 days, beginning day 28.[^21] | Follow the selected disease-state duration. Injection-site reactions and QT risk need counseling; caution if CrCl <50 mL/min. In hepatic impairment, monitor testosterone monthly until castration, then consider every other month.[^21] |

### Setting-specific use

No routine systemic anticancer regimen is indicated for low-risk surveillance or favorable-intermediate disease managed without ADT. For unfavorable-intermediate disease receiving RT, guideline-based ADT is typically 4–6 months; define an end date. This is a combined-modality guideline use, not a claim that the oral ADT label separately approves each RT risk category.[^18]

## Counseling, toxicity, and monitoring

| Treatment | Baseline / scheduled checks | Counseling and action |
|---|---|---|
| ADT[^18] | PSA/testosterone, creatinine, liver/metabolic tests every 3–6 months; baseline glucose/HbA1c, lipids, ECG and DXA. Review cardiovascular disease, falls, mood, fatigue and sexual function. DXA at least every 2 years if no bone-protective drug.[^18] | Explain hot flushes, sexual dysfunction, bone/muscle loss and delayed testosterone recovery after finite therapy. Correct electrolytes; consider ECG/electrolyte monitoring with QT risk. New weakness, sensory loss or urinary retention requires urgent assessment; do not wait for PSA review.[^18][^19] |


| Strategy | Same-setting evidence | Counseling focus |
|---|---|---|
| RP or RT | The retrieved ProtecT 15-year abstract does not provide a comparable grade ≥3 toxicity table. EAU describes different urinary, sexual and bowel consequences of surgery and RT.[^2][^3] | Discuss baseline continence, erections and bowel function; durable function can matter more to the individual than small uncertain survival differences.[^2] |
| RT + 6 months ADT versus RT alone | RTOG 0815 acute grade ≥3 adverse events 12% vs 2%; late grade ≥3 events 15% vs 14%.[^4] | Added hormonal treatment increases acute burden; toxicity and comorbidity belong in the decision.[^4] |
| Patient-reported effects of ADT addition | RTOG 0815 PRO analysis found clinically meaningful hormonal/sexual declines with ADT versus RT alone; no clinically meaningful between-arm differences remained by 1 year.[^5] | A group-average recovery does not guarantee individual sexual or testosterone recovery.[^5][^6] |

### On-treatment monitoring

| Strategy / issue | Action |
|---|---|
| AS: surveillance adherence and biopsy findings | Confirm next PSA, MRI/biopsy dates; discuss distress and complications after biopsy. A missed surveillance schedule changes the feasibility of AS.[^2] |
| RP/RT: urinary, bowel and sexual function | Document baseline and reassess after treatment; escalating bleeding, retention, severe bowel symptoms or infection warrant clinical assessment. A comparable modality-specific severe-event percentage was not verified in this source set.[^2][^6] |
| ADT: metabolic and skeletal harm | BP/cardiovascular, glucose/HbA1c/lipid and bone-density review; laboratories/testosterone every 3–6 months. Address exercise and bone health; evaluate new fracture or cardiovascular symptoms promptly.[^6] |

## Surveillance and treatment de-escalation

| Strategy | Published schedule | Escalation / de-escalation trigger |
|---|---|---|
| AS | PSA at least every 6 months, DRE, repeat biopsy ± MRI every 2–3 years while life expectancy remains ≥10 years. Serial DRE is generally yearly; MRI can modify the examination strategy.[^2] | PSA-DT <3 years → MRI and repeat biopsy. Base treatment change on biopsy progression; GG3 or cribriform/intraductal disease argues against continued AS.[^2] |
| Selected stable low-risk AS | EAU permits omitting repeat biopsy in selected patients with stable MRI (PRECISE 3) and stable PSA density <0.15 when MRI is repeated before the planned biopsy; weak recommendation.[^2] | This is a defined exception, not permission to stop all surveillance or apply the rule to unfavorable intermediate disease.[^2] |
| After RP/RT | Disease-specific history and PSA every 6 months for 3 years, then annually in routine follow-up; image when the result changes management.[^6] | A new detectable/rising postoperative PSA or RT biochemical recurrence prompts the BCR pathway. Shorten review for clinical concerns.[^2][^6] |
| On ADT | Review every 3–6 months; PSA/testosterone, creatinine, liver and metabolic tests; baseline bone density.[^6] | Complete the planned finite course unless toxicity/progression changes the plan; assess testosterone recovery rather than assuming immediate recovery.[^6] |

### What MARCAP adds to the intermediate-risk decision

The definitive-RT MARCAP IPD meta-analysis included 10,853 patients from 12 randomized trials. Adding ADT improved MFS versus RT alone, HR 0.83 (95% CI 0.77–0.89). Extending neoadjuvant total duration from 3–4 to 6–9 months did not improve MFS, HR 0.95 (0.83–1.09). These pooled results do not establish routine ADT for favorable-intermediate disease or a long-course regimen for every intermediate-risk patient. Apply the setting-specific indication above and RTOG 0815 below. The high-risk duration comparisons are detailed in [Localized high-risk disease](../localized-high-risk/evidence.md#choosing-adt-duration-with-definitive-radiotherapy).[^22][^18][^4]

## Landmark evidence

Duration of response (DOR) is not the applicable summary endpoint for these localized, postoperative, biochemical, nonmetastatic or lesion-directed comparisons. Use the named recurrence/progression/metastasis/ADT-free endpoints below; they are not interchangeable with RECIST DOR. Planned duration is distinct from observed time on treatment.[^3][^4]

ProtecT's PSA-led active monitoring differs from contemporary MRI/biopsy-based AS. RTOG 0815 addresses adding short ADT to dose-escalated RT, not surgery versus RT.[^2][^3][^4]

<!-- .cross_trial -->
| Trial | Population | Intervention and total planned duration | Comparator and total planned duration | Primary endpoint | Clinically meaningful outcomes | Takeaway / interpretation |
|---|---|---|---|---|---|---|
| ProtecT, N=1,643[^3] | PSA-detected localized disease, age 50–69; more than one third intermediate/high risk on reassessment[^3] | Active monitoring (n=545), RP (n=553), RT (n=545)[^3] RP is a single procedure; RT 74 Gy/37 fractions with 3–6 months neoadjuvant/concurrent ADT; monitoring has no fixed completion date.[^17] | Three randomized strategies[^3] Same three strategies and durations.[^17] | Prostate-cancer death[^3] | At median 15 years, PC deaths 3.1% monitoring, 2.2% RP, 2.9% RT; overall P=0.53. Metastases occurred in 9.4%, 4.7% and 5.0%, respectively.[^3] | Observed event proportions over long follow-up; monitoring was not modern AS and these are not low-risk-only subgroup estimates.[^2][^3] |
| NRG/RTOG 0815, N=1,492 in primary report[^4] | Intermediate risk: T2b–c, Gleason 7 or PSA >10–20[^4] | Dose-escalated RT + 6 months ADT/antiandrogen[^4] Total ADT 6 months; RT 79.2 Gy EBRT or 45 Gy EBRT plus brachytherapy boost.[^4] | Dose-escalated RT alone[^4] Same finite RT options without ADT.[^4] | OS[^4] | Median follow-up 6.3 years: 5-year OS 91% vs 90%; HR 0.85 (95% CI 0.65–1.11), P=0.22. Distant-metastasis HR 0.25 and PSA-failure HR 0.52 favor added ADT.[^4] | Overall OS result negative; subgroup/biomarker decisions require their own evidence. Acute grade ≥3 harm increased.[^4] |
| RTOG 0815 long-term update, 2026 congress[^7] | Updated eligible analysis n=1,493, as reported in conference abstract[^7] | RT + 6 months ADT[^7] Same protocol: total ADT 6 months plus finite dose-escalated RT.[^4][^7] | RT alone[^7] Same RT without ADT.[^4][^7] | OS[^7] | Median follow-up 9.4 years: 14-year OS 58% vs 53%; HR 0.87 (95% CI 0.72–1.04), P=0.13. MFS 57% vs 50%; HR 0.83, P=0.042.[^7] | Conference-only update; retain separately from the peer-reviewed 2023 report. No significant OS benefit established.[^7] |
## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| GG, pattern 4, cribriform/intraductal morphology | Determine risk and AS suitability[^1][^2] | — | GG3 or cribriform/intraductal disease excludes AS; low-volume GG2 may qualify[^2] | MRI-targeted and systematic biopsy core counts are not equivalent tumor-volume measures.[^2] |
| PSA density / MRI / repeat biopsy | Refine AS entry and follow-up[^2] | Further biopsy de-escalation[^2] | Stable MRI + low stable density can support a selected biopsy exception[^2] | MRI or PSA change alone does not replace histologic reassessment for treatment escalation.[^2] |
| Genomic classifier | Risk refinement is being tested for treatment selection[^8] | NRG-GU010 tests genomic-risk-directed ADT omission/intensification[^8] | Trial eligibility / shared discussion[^8] | A registry design does not establish that a low score safely permits ADT omission.[^8] |

## Upcoming research

NRG-GU010 / GUIDANCE ([NCT05050084](https://clinicaltrials.gov/study/NCT05050084)) uses genomic risk in unfavorable intermediate disease to test RT alone versus RT + 6 months ADT in the lower-score cohort, and RT + ADT with versus without 6 months darolutamide in the higher-score cohort. Status was active, not recruiting on 2026-10-19. The 2026 RTOG 0815 update above is available as a conference abstract and awaits a full report for detailed subgroup and safety appraisal.[^7][^8]

## Guideline references

EAU 2026 classification Table 4.3, treatment §§6.2.1 and 6.3.1–2, and follow-up §§7.3–4 were retrieved. This page labels its EAU risk definitions explicitly; the licensed NCCN text and its categories were not retrieved.[^1][^2][^6]

## Sources

1. [EAU Prostate Cancer Guidelines 2026, Classification and staging](https://uroweb.org/guidelines/prostate-cancer/chapter/classification-and-staging-systems). Table 4.3 and DRE/MRI staging discussion; full text accessed 2026-10-19.
2. [EAU Prostate Cancer Guidelines 2026, Treatment](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment). §§6.2.1 AS, 6.2.4 focal therapy, 6.3.1–2 low/intermediate management; full text accessed 2026-10-19.
3. Hamdy FC et al. ProtecT 15-year outcomes. NEJM 2023. [PMID 36912538](https://pubmed.ncbi.nlm.nih.gov/36912538/); [DOI 10.1056/NEJMoa2214122](https://doi.org/10.1056/NEJMoa2214122). Abstract Methods/Results; abstract-only access 2026-10-19, no PMCID supplied in PubMed metadata.
4. Krauss DJ et al. RTOG 0815 primary report. JCO 2023. [PMID 37104748](https://pubmed.ncbi.nlm.nih.gov/37104748/); [DOI 10.1200/JCO.22.02390](https://doi.org/10.1200/JCO.22.02390). Abstract Methods/Results; PMC10489479 retrieval did not return usable full text and browser access showed a check page; abstract-only access 2026-10-19.
5. Movsas B et al. RTOG 0815 patient-reported outcomes. JCO 2023. [PMID 37104723](https://pubmed.ncbi.nlm.nih.gov/37104723/); [DOI 10.1200/JCO.22.02389](https://doi.org/10.1200/JCO.22.02389). Abstract Results; PMC retrieval attempted without usable full text, 2026-10-19.
6. [EAU Prostate Cancer Guidelines 2026, Follow-up](https://uroweb.org/guidelines/prostate-cancer/chapter/followup). §§7.3–7.4; full text accessed 2026-10-19.
7. Krauss DJ et al. [ASTRO 2026 abstract 106: RTOG 0815 long-term outcomes](https://amportal.astro.org/sessions/ss-02-22885/long-term-follow-up-results-for-nrg-rtog-0815-a-phase-iii-prospective-randomized-trial-of-dos-112045). Results and Conclusion, presented 2026-09-27; conference abstract, retrieved 2026-10-19.
8. [ClinicalTrials.gov NRG-GU010 / GUIDANCE, NCT05050084](https://clinicaltrials.gov/study/NCT05050084). Status, genomic-risk cohorts and arms; retrieved with Life Science Research clinicaltrials skill 2026-10-19.
9. [EAU Prostate Cancer 2026 — diagnostic evaluation](https://uroweb.org/guidelines/prostate-cancer/chapter/diagnostic-evaluation). §§5.3.3 tissue prognostic tests and 5.3.4 HRR tissue/plasma limitations; primary-web-full-text, retrieved 2026-10-19.
10. [17-Gene Genomic Prostate Score Test Results in the Canary Prostate Active Surveillance Study (PASS) Cohort. (2020). PMID 32130059](https://pubmed.ncbi.nlm.nih.gov/32130059/); [DOI 10.1200/jco.19.02267](https://doi.org/10.1200/jco.19.02267); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7213589/). Abstract Methods/Results: PASS, GPS adjusted for PSAD and grade, biopsy upgrading; abstract-only; PMC full-text attempt unsuccessful, retrieved 2026-10-19.
11. [Active surveillance selection and 3-year durability in intermediate-risk prostate cancer following genomic testing. (2025). PMID 39237680](https://pubmed.ncbi.nlm.nih.gov/39237680/); [DOI 10.1038/s41391-024-00888-y](https://doi.org/10.1038/s41391-024-00888-y); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12106071/). Results AS selection/durability; Discussion limitations; online 2024, journal issue 2025; full-text, retrieved 2026-10-19.
12. [Genomic Classifier Performance in Intermediate-Risk Prostate Cancer: Results From NRG Oncology/RTOG 0126 Randomized Phase 3 Trial. (2023). PMID 37137444](https://pubmed.ncbi.nlm.nih.gov/37137444/); [DOI 10.1016/j.ijrobp.2023.04.010](https://doi.org/10.1016/j.ijrobp.2023.04.010); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10949135/). Abstract Methods/Results: 215 quality-controlled samples; RT dose randomization without ADT; abstract-only; PMC/Europe PMC full-text attempts unsuccessful, retrieved 2026-10-19.
13. [Artificial Intelligence Predictive Model for Hormone Therapy Use in Prostate Cancer. (2023). PMID 38320143](https://pubmed.ncbi.nlm.nih.gov/38320143/); [DOI 10.1056/evidoa2300023](https://doi.org/10.1056/evidoa2300023); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11195914/). Methods; Results Short-term ADT predictive model; Figure 2; Discussion limitations; full-text, retrieved 2026-10-19.
14. [Artificial Intelligence impact on decision-making regarding short-term ADT with prostate radiotherapy: ASTuTE clinical trial interim results. (2026). PMID 42662786](https://pubmed.ncbi.nlm.nih.gov/42662786/); [DOI 10.1016/j.ctro.2026.101257](https://doi.org/10.1016/j.ctro.2026.101257); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13520630/). Results; Study endpoints and assessments; Discussion; online 10 August 2026, November issue date; full-text, retrieved 2026-10-19.
15. [Myriad Prolaris + AI report — current product information](https://myriad.com/urology/understanding-the-prolaris-report/). Molecular CCP score, combined CCR risk and separate AI pathology component; manufacturer report information; not efficacy evidence, retrieved 2026-10-19.

16. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3 p21; §§6.3.6.a p98, 6.4.2 p101, 6.6 pp120–129, 6.7.1/6.7.4 pp130–131, 6.7.9 p140 (printed pages); official full guideline PDF; chapter webpage unavailable; retrieved 2026-10-21.

17. [Hamdy et al. (2016). Ten-year ProtecT outcomes. NEJM. DOI 10.1056/NEJMoa1606220](https://www.nejm.org/doi/full/10.1056/NEJMoa1606220). Methods intervention protocol: monitoring, RP, 74 Gy/37 fractions with 3–6 months neoadjuvant/concurrent ADT; publisher-indexed primary Methods text; retrieved 2026-10-21.

18. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3; §§5.3.3–5.3.4, 5.8.5, 6.3, 6.4.2–6.4.7, 6.6, 6.7.1–6.7.9, 7.4.3–7.4.5; exact setting-specific passages read from full PDF; primary full text; retrieved/read 2026-10-21.
19. [ORGOVYX US prescribing information](https://www.orgovyx.com/content/pdfs/orgovyx-prescribing-information.pdf). §§1–2, 5, 7, 12.3; oral ADT dosing, interruption, interactions and QT monitoring; US regulatory prescribing information, full text; retrieved/read 2026-10-21.

20. [LUPRON DEPOT US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cbc8f94e-7330-4465-05ad-16d64493a5dd). §§1, 2.2, 5.1–5.4; advanced prostate indication, 22.5-mg IM 12-week formulation, flare and metabolic/QT precautions; retrieved/read 2026-10-21.
21. [FIRMAGON US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b). §§1–2, 5, 8.6–8.7; 240-mg loading/80-mg maintenance SC, QT and renal/hepatic cautions; retrieved/read 2026-10-21.

22. [Kishan et al. ADT use and duration with definitive radiotherapy. Lancet Oncology](https://doi.org/10.1016/S1470-2045(21)00705-1). [PMID 35051385](https://pubmed.ncbi.nlm.nih.gov/35051385/). Abstract Methods, Findings and Interpretation. primary PubMed abstract only. No PMCID in PubMed metadata. Publisher DOI full-text attempt inaccessible. Retrieved 2026-10-26.

## Changelog
- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and merged the duplicate sequencing section without changing clinical text. After round-1 independent review, shortened the ADT stop-date step. Independent review pending.
- 2026-10-26: Added definitive-RT MARCAP context with risk-specific applicability and paired counseling. Existing intermediate-risk treatment guidance and other evidence were not re-audited.
- 2026-10-21: Reorganized into diagnostic, staging, workup and commercial-test sections; added setting-specific prescribing, regulatory boundaries, monitoring/holds and paired counseling. Newly added practical material source-checked; independent specialist/editor review required before publication. Unchanged legacy claims retain their previous audit scope.
- 2026-10-21: Added disease-state definition/reference scope and reviewed Landmark evidence planned treatment duration, stopping rules and DOR applicability; added verified responder-subset outcomes where available, with explicit source-access limits. Existing efficacy and toxicity estimates were not otherwise re-audited.

- 2026-10-19: Added low/favorable/unfavorable intermediate-risk pathways, modern AS criteria/schedule, local-treatment and ADT choices, separate primary and conference RTOG 0815 analyses, paired counseling and ledger.
- 2026-10-19: Expanded setting-specific commercial testing, indications, evidence boundaries and paired counseling.


- 2026-10-21: Independent journal-editor review consolidated repeated prose and paired counseling while retaining setting-specific guidance, source limits and prescribing details.

- 2026-10-26: Reorganized landmark tables with explicit takeaway/interpretation columns. Existing clinical review scope and source-access limits retained.
