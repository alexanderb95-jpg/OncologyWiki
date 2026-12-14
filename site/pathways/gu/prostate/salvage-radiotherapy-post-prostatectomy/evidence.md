# Prostate → Early salvage radiotherapy after prostatectomy

Last reviewed: 2026-10-27
Next review: 2027-01-25
Owner: GU clinic
Purpose: Decision support for biochemical recurrence or persistent PSA after radical prostatectomy
Status: current — early salvage radiotherapy is most effective at low PSA; systemic and nodal intensification must match trial risk boundaries

Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor. Earlier scope: 2026-10-27 DASL-HiCaP conference-abstract addition only. 2026-10-26 PSMA PET registration studies, low-PSA interpretation and diagnostic-label counseling. Generated figure displays removed, cited numerical outcomes retained. Unchanged legacy claims retain prior review status.

## Diagnosis

### Disease-state definition

Post-prostatectomy persistent or recurrent PSA prompting potentially curative postoperative RT, without established distant metastatic disease. Salvage describes treatment of suspected recurrence; trial PSA windows are eligibility criteria, not universal definitions.[^14]

## Staging and risk classification

| Population | Direct-evidence boundary | Not established by the pivotal data |
|---|---|---|
| Detectable or rising PSA after prostatectomy | Confirm PSA trajectory, pathology, testosterone, conventional/PSMA imaging when clinically appropriate, and absence of known metastases[^4][^5]. | Do not treat disparate PSA entry windows as identical populations[^1][^2]. |
| GETUG-AFU 16 population | pT2–4a, pN0/x, rising PSA 0.1–2.0 ng/mL, no clinical disease[^1]. | Node-positive, overt metastatic, or PSA-outside-window disease[^1]. |
| RTOG 9601 population | pT2 margin-positive or pT3, N0, PSA 0.2–4.0 ng/mL[^2]. | An exclusively very-low-PSA population[^2]. |

Document pT, margin status, grade group, seminal-vesicle invasion, pN and number of involved/examined nodes, then separately record postoperative PSA kinetics and imaging. Undetectable PSA/adjuvant assessment, persistent PSA and later BCR are separate states.[^15]

## Workup

| Assessment | When / purpose | Effect on management |
|---|---|---|
| PSA and pathology review[^15] | Reconcile operative pathology, PSA timing/trend, PSADT and prior ADT/testosterone recovery before assigning a recurrence branch.[^15] | Avoid classifying an isolated very early postoperative PSA as established persistence; do not delay potentially curative salvage solely to meet systemic-trial thresholds.[^15] |
| Imaging and local salvage assessment[^15] | After RP, PSMA PET/CT when PSA >0.2 ng/mL if results change management.[^15] | Map prostate-bed, regional-nodal and distant disease; negative imaging does not exclude microscopic disease or justify delaying otherwise indicated salvage.[^15] |

Before ADT, assess cardiovascular/metabolic health, medications, fracture risk/DXA, sexual function and fertility priorities. Obtain PSA/testosterone, creatinine, liver tests, glucose/HbA1c and lipids; ECG before ADT, cardiology assessment for established cardiovascular disease.[^15]

### PSMA PET at low PSA

Pylarify (piflufolastat F 18) and Posluma (flotufolastat F 18) are US-authorized PET agents for suspected recurrence based on elevated PSA.[^23][^24] CONDOR reported 36.2% detection at PSA <0.5 ng/mL. SPOTLIGHT's exploratory analysis reported 64% scan positivity (77/121) at PSA <0.5, whereas its primary report found 31% verified detection (33/105) in the corresponding evaluable subset. These are different endpoints and populations, not a head-to-head tracer comparison.[^20][^21][^22]

A negative scan does not exclude microscopic recurrence. Do not withhold otherwise indicated salvage prostate-bed RT because PET/CT is negative, or wait for PSA to rise solely to make imaging more likely to be positive.[^25] See [PSMA PET tracers and pivotal trials](../commercial-tests/evidence.md#psma-pet-commercial-tracers) for CONDOR, OSPREY, SPOTLIGHT and LIGHTHOUSE, including initial-staging versus recurrence boundaries.

## Commercial tests

Source-status note: the Post-RP MMAI publication has an unread September 2026 corrigendum. Its effect estimates and treatment-interaction interpretation are withheld pending correction review; do not use this unresolved evidence to select or omit hormonal therapy.[^19]

| Test / intended use | Specimen, timing and evidence | Management impact / limitations |
|---|---|---|
| Decipher RP (22-gene) | FFPE prostatectomy tissue; refine metastatic-risk prognosis before postoperative decisions.[^9] | RTOG 9601 involved recurrent N0 disease and was underpowered for treatment interaction; it does not validate an assay-only ADT omission, pN1 observation or routine adjuvant RT policy.[^9] |
| Artera Post-RP | Digital prostatectomy histology plus clinical variables; studied retrospectively in salvage-RT cohorts.[^10] | Correction review pending. Do not use the unresolved validation to select hormonal therapy or extrapolate to undetectable-PSA adjuvant or pN1 decisions.[^19] |



### Commercial tests in a salvage consultation

Decipher RP: RTOG 9601 supports independent metastatic-risk prognosis, but hormone-treatment interactions were nonsignificant (DM P=.80; OS P=.76). The tested intervention was two years bicalutamide, so it does not prescribe a current GnRH-based duration.[^9]


Clinic interpretation: decide the RT indication, field and hormonal duration separately. A test adds context to PSA, grade, margins, SVI and morbidity; it does not replace the randomized duration evidence below or establish a universal negative-test omission policy.[^9][^10][^11]

See [Commercial tests — assay comparison and primary studies](../commercial-tests/evidence.md).

## Treatment selection and sequencing

```algorithm
title: Salvage radiotherapy after radical prostatectomy
Evaluate PSA kinetics, pathology, testosterone and imaging[^4]
  ? Staging result
    - PET-detected distant disease
      Metastatic systemic-therapy pathway[^5]
    - No distant disease
      Early salvage RT by PSA ≤0.5 ng/mL; consider <0.2 if high risk[^4]
        ? Risk features (AUA/ASTRO/SUO framing)
          - PSA ≥0.7 ng/mL, GG 4–5, PSADT ≤6 mo, persistent PSA or SV invasion
            Add ADT, at least 4–6 months; longer may be considered if high risk {GETUG-AFU 16}{RTOG 9601}[^1][^2][^4]
              ? Which trial ADT course (not interchangeable)
                - GETUG-AFU 16 course
                  Goserelin 10.8 mg ×2, 6 months total {GETUG-AFU 16}[^1]
                - RTOG 9601 course, benefit depends on entry PSA
                  Bicalutamide 150 mg daily ×24 months (off label) {RTOG 9601}[^2]
          - Selected nodal risk, SPPORT population (N0/Nx, PSA 0.1–2.0 ng/mL)
            Prostate bed + pelvic nodes + 4–6 months ADT {SPPORT}[^3]
          - Other patients
            RT ± ADT by adverse features, PSA and morbidity[^1][^2][^3]
? Progression after salvage RT
  - Distant disease
    Metastatic systemic-therapy pathway[^5]
```

| Clinical context | Option | Key inclusion | Typical duration |
|---|---|---|---|
| Biochemical recurrence after prostatectomy | Early salvage prostate-bed radiotherapy[^4] | AUA/ASTRO/SUO recommends treatment by PSA ≤0.5 ng/mL and allows consideration below 0.2 ng/mL for high-risk patients[^4]. | Field and dose individualized[^4]. |
| High-risk features with salvage radiotherapy | Add ADT[^1][^2][^4] | Higher-risk features include PSA ≥0.7 ng/mL, Grade Group 4–5, PSADT ≤6 months, persistent PSA, or seminal-vesicle involvement in guideline framing[^4]. | At least 4–6 months when used; longer duration may be considered for high risk[^1][^2][^4]. |
| Selected nodal-risk disease | Pelvic-node plus prostate-bed radiotherapy with short-course ADT[^3] | Match the SPPORT population and discuss incremental toxicity[^3]. | SPPORT used 4–6 months ADT[^3]. |

### Sequencing across lines

| Recurrence state | Treatment order | Evidence boundary |
|---|---|---|
| Rising or persistent PSA after prostatectomy | Evaluate PSA kinetics, pathology, testosterone, and imaging → early salvage prostate-bed radiotherapy at low PSA[^4]. | Early salvage is not a substitute for metastatic treatment when staging establishes distant disease[^4][^5]. |
| High-risk features with salvage radiotherapy | Add ADT to prostate-bed radiotherapy[^1][^2][^4]. | Duration should match the risk and pivotal trial boundary; GETUG-AFU 16 does not establish long-course ADT for every patient[^1]. |
| Selected nodal-risk disease | Prostate-bed plus pelvic-node radiotherapy with 4–6 months ADT[^3]. | SPPORT is a three-arm trial; it does not isolate a radiation-field effect without ADT[^3]. |
| PET-detected distant disease or progression after salvage | Move to a metastatic systemic-therapy pathway[^5]. | This page does not establish a preferred systemic sequence after salvage radiotherapy[^5]. |

## Approved drugs and regimens

| Regimen / status | Eligibility / role | Dose, route, administration | Planned duration / restrictions |
|---|---|---|---|
| Relugolix (oral ADT example) | FDA advanced-prostate indication; use as the castration backbone when ADT is indicated in this chapter. It does not independently establish a finite RT-associated duration.[^16] | 360 mg PO day 1, then 120 mg PO daily, with or without food. If interrupted >7 days, repeat loading dose. Avoid oral P-gp inhibitors; if unavoidable, give relugolix first and separate ≥6 hours. Avoid combined P-gp/strong CYP3A inducers; if unavoidable, increase relugolix to 240 mg/day while coadministered.[^16] | Duration follows the disease-setting plan below. Check adherence before interpreting testosterone escape; ESRD/dialysis and severe hepatic impairment lack established pharmacokinetic data.[^15][^16] |
| Leuprolide depot — injectable ADT | FDA advanced-prostate indication; select the formulation and disease-specific ADT course.[^17][^15] | LUPRON DEPOT 22.5 mg IM every 12 weeks (one specified formulation); other depot strengths have different intervals and are not interchangeable by splitting doses.[^17] | Finite duration with local RT when selected; continuous castration in metastatic/CRPC care. Initial agonist flare can worsen pain, urinary obstruction or spinal disease; consider an antagonist when rapid suppression is needed and monitor closely.[^17][^15] |
| Degarelix — injectable ADT | FDA advanced-prostate indication; GnRH antagonist option when ADT is indicated.[^18] | 240 mg SC as two 120-mg abdominal injections initially, then 80 mg SC every 28 days, beginning day 28.[^18] | Follow the selected disease-state duration. Injection-site reactions and QT risk need counseling; caution if CrCl <50 mL/min. In hepatic impairment, monitor testosterone monthly until castration, then consider every other month.[^18] |

### Guideline-supported salvage treatment

Select RT ± ADT by adverse features, PSA and morbidity. GETUG-AFU16 used goserelin 10.8 mg SC on RT day 1 and at 3 months (6 months total); SPPORT used 4–6 months hormonal therapy. RTOG9601 used bicalutamide 150 mg PO daily for 24 months, an off-label dose/regimen whose benefit–harm balance depends on entry PSA. These courses are not interchangeable.[^1][^2][^3]

## Counseling, toxicity, and monitoring

| Treatment | Baseline / scheduled checks | Counseling and action |
|---|---|---|
| ADT[^15] | PSA/testosterone, creatinine, liver/metabolic tests every 3–6 months; baseline glucose/HbA1c, lipids, ECG and DXA. Review cardiovascular disease, falls, mood, fatigue and sexual function. DXA at least every 2 years if no bone-protective drug.[^15] | Explain hot flushes, sexual dysfunction, bone/muscle loss and delayed testosterone recovery after finite therapy. Correct electrolytes; consider ECG/electrolyte monitoring with QT risk. New weakness, sensory loss or urinary retention requires urgent assessment; do not wait for PSA review.[^15][^16] |


| Regimen and comparator | Trial-level safety outcomes | Selected named toxicities | Counseling focus |
|---|---|---|---|
| Salvage radiotherapy plus goserelin versus radiotherapy, [GETUG-AFU 16](https://pubmed.ncbi.nlm.nih.gov/31629656/) | Late grade ≥3 GU events: 7% vs 8%[^1]. | Grade ≥2 hot flushes 8% vs none; sexual disorders 8% vs 5%[^1]. | Counsel on hot flashes, sexual effects, urinary symptoms, and treatment-related fatigue[^1]. |
| Salvage radiotherapy plus bicalutamide versus radiotherapy, [RTOG 9601](https://pmc.ncbi.nlm.nih.gov/articles/PMC5444881/) | The retrieved source set does not provide a table-wide grade ≥3 rate[^2]. | Gynecomastia 69.7% vs 10.9%[^2]. | Discuss breast symptoms, sexual effects, urinary/bowel toxicity, and prompt review of troublesome effects[^2]. |
| SPPORT intensification, [SPPORT](https://pubmed.ncbi.nlm.nih.gov/35569466/) | Acute grade ≥2 AEs 18%, 36%, and 44% across the three arms[^3]. | Grade ≥3 event values were not supplied in the retrieved abstract[^3]. | Discuss added acute urinary/bowel effects with pelvic-node treatment and ADT[^3]. |

### On-treatment monitoring

| SOC/option regimen | Hallmark monitoring toxicity and published rate | Patient action / clinic response |
|---|---|---|
| Salvage radiotherapy plus goserelin | GETUG-AFU 16: late grade ≥3 GU events 7% vs 8%; grade ≥2 hot flushes 8% vs none[^1]. | Monitor urinary/bowel symptoms, hot flashes, sexual function, fatigue, metabolic and bone effects; urinary retention, heavy bleeding, or severe bowel symptoms needs prompt contact[^1]. |
| Salvage radiotherapy plus bicalutamide | RTOG 9601: gynecomastia 69.7% vs 10.9%[^2]. | Review breast symptoms, sexual effects, urinary/bowel symptoms, and fatigue; troublesome breast pain or swelling, retention, heavy bleeding, or severe bowel symptoms needs prompt contact[^2]. |
| Prostate-bed plus pelvic-node radiotherapy with short-course ADT | SPPORT: acute grade ≥2 AEs 18%, 36%, and 44% across the three arms; the retrieved abstract did not report a comparable grade ≥3 named rate[^3]. | Monitor added acute urinary/bowel symptoms and ADT effects; severe diarrhea, retention, heavy bleeding, or dehydration needs prompt contact[^3]. |

## Surveillance and treatment de-escalation

| Phase | Monitoring cadence | Stop, hold, or de-escalate | Re-escalation / next line |
|---|---|---|---|
| Before and during salvage RT[^4] | PSA, testosterone, and imaging to exclude distant disease; treat at PSA ≤0.5 ng/mL when feasible (≤0.2 ng/mL for high-risk features per society guidance)[^4]. | Complete radiotherapy course; ADT duration matches trial (GETUG-AFU 16: two goserelin injections; RTOG 9601: 24 months bicalutamide; SPPORT: 4–6 months ADT with nodal fields)[^1][^2][^3]. | Progression after salvage → ADT intensification, metastatic systemic therapy, or repeat local assessment[^4][^5]. |
| After salvage RT ± ADT[^4] | PSA every 3–6 months; monitor ADT side effects and bone health[^4][^6]. | Stop short-course ADT at planned end; long-course bicalutamide completes 24 months unless toxicity[^1][^2][^3]. | Rising PSA with imaging-confirmed metastases → mHSPC/mCRPC pathways[^5]. |

- Pelvic-node radiotherapy plus short ADT (SPPORT) is for selected nodal-risk disease; do not extend nodal fields without trial-consistent indications[^3].




## Landmark evidence

Duration of response (DOR) is not the applicable summary endpoint for these localized, postoperative, biochemical, nonmetastatic or lesion-directed comparisons. Use the named recurrence/progression/metastasis/ADT-free endpoints below; they are not interchangeable with RECIST DOR. Planned duration is distinct from observed time on treatment.[^1][^2][^3]




### Newer evidence on adding and extending ADT

The choice to add ADT and the choice to extend it are separate questions. These trials were not selected by Decipher or Artera; use their population, PSA distribution, endpoints and morbidity when discussing a commercial result.[^11][^12][^13]

<!-- .cross_trial -->
| Readout | Population / comparison | Result | Takeaway / interpretation |
|---|---|---|---|
| MARCAP IPD meta-analysis, 2026 | Six postoperative-RT randomized trials, N=6,057; hormone therapy addition; protocol-specific finite courses, not one uniform intervention duration | OS HR 0.87 (95% CI 0.76–1.01), P=.06. OS interaction by pre-RT PSA >0.5 versus ≤0.5: P=.02; duration interaction P=.17.[^13] | Overall OS benefit not statistically established. PSA modifies the discussion; do not delay salvage RT to cross 0.5 or turn a subgroup/model threshold into a treatment prerequisite. Abstract-only extraction.[^13] |
| RADICALS-HD long versus short, 2024 | N=1,523, postoperative RT, M0, PSA <5; 24 versus 6 months total ADT; RT in both groups 52.5 Gy/20 fractions over 4 weeks or 66 Gy/33 fractions over 6.5 weeks[^11] | 10-year MFS 78.1% versus 71.9%; HR 0.773 (95% CI 0.612–0.975). Grade ≥3 toxicity 19% versus 14%.[^11] | Longer treatment improved MFS at additional morbidity; MFS includes death from any cause. Not a biomarker-selected trial.[^11] |
| RADICALS-HD short versus none, 2024 | N=1,480, postoperative RT; 6 months total ADT versus none; RT in both groups 52.5 Gy/20 fractions over 4 weeks or 66 Gy/33 fractions over 6.5 weeks[^12] | 10-year MFS 80.4% versus 79.2%; HR 0.886 (95% CI 0.688–1.140), P=.35.[^12] | No significant MFS improvement in this comparison; different case mix from the long-versus-short comparison. Do not compare their control-arm rates as if randomized together.[^12][^11] |



<!-- .cross_trial -->
| Trial | Population | Intervention and total planned duration | Comparator and total planned duration | Primary endpoint | Clinically meaningful outcomes | Takeaway / interpretation |
|---|---|---|---|---|---|---|
| [GETUG-AFU 16](https://pubmed.ncbi.nlm.nih.gov/31629656/) | pT2–4a, pN0/x, PSA 0.1–2.0, no clinical disease[^1] | Salvage radiotherapy plus two goserelin injections[^1] RT 66 Gy/33 fractions over 7 weeks; goserelin 10.8 mg at RT start and month 3 (6-month ADT course).[^1] | Salvage radiotherapy[^1] Same finite RT course without goserelin.[^1] | Progression-free survival[^1] | 120-month PFS 64% vs 49%; HR 0.54 (0.43–0.68)[^1]. | Supports adding short-course ADT to salvage RT in the studied population.[^1] Short-course ADT study; does not define long-course ADT value[^1]. |
| [RTOG 9601](https://pmc.ncbi.nlm.nih.gov/articles/PMC5444881/) | pT2 margin-positive or pT3, N0, PSA 0.2–4.0[^2] | Salvage radiotherapy plus 24 months bicalutamide[^2] RT 64.8 Gy/36 fractions; bicalutamide 150 mg/day for 24 months.[^2] | Salvage radiotherapy plus placebo[^2] Same RT plus placebo for 24 months.[^2] | Overall survival[^2] | 12-year OS 76.3% vs 71.3%; HR 0.77 (0.59–0.99)[^2]. | Long-course antiandrogen treatment benefited the overall trial population, with applicability dependent on baseline PSA and morbidity.[^2] Higher PSA window and 24-month bicalutamide strategy; not an exclusively low-PSA trial[^2]. |
| [SPPORT](https://pubmed.ncbi.nlm.nih.gov/35569466/) | pT2–3, N0/x, PSA 0.1–2.0[^3] | Pelvic-node plus prostate-bed radiotherapy plus 4–6 months ADT[^3] Prostate-bed 64.8–70.2 Gy in 1.8-Gy fractions; pelvic nodes 45 Gy; total ADT 4–6 months.[^3] | Prostate-bed radiotherapy alone[^3] Same finite prostate-bed RT alone; intermediate arm adds 4–6 months ADT.[^3] | Five-year freedom from progression[^3] | 87.4% vs 70.9%; intermediate arm with prostate-bed RT plus ADT was 81.3%[^3]. | Supports treatment intensification with short-term ADT and pelvic nodal RT in eligible salvage patients.[^3] Three-arm trial; the node-field benefit is not an isolated radiation-only comparison[^3]. |
## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| PSA and PSA doubling time | Defines recurrence kinetics and intensification risk[^4] | — | Serial PSA guides early salvage timing (treat by ≤0.5 ng/mL when feasible); PSADT ≤6 months is among high-risk features favoring ADT with salvage RT in guideline framing[^4]. | Do not substitute PSA kinetics for staging or a trial entry window[^1][^2][^4]. |
| PSMA PET | Staging and target-definition information[^4][^5] | Expanding use at low PSA before salvage[^4][^5] | Helps exclude distant disease and may refine fields when clinically appropriate[^4][^5]. | Negative imaging does not exclude microscopic disease; match treatment to clinical risk and evidence boundary[^4]. |
| Pathology | Risk assessment for ADT and field discussion[^4] | — | Grade Group, seminal-vesicle involvement, margin, and nodal status inform counseling and intensification[^4]. | Pathology alone does not replace PSA timing or imaging assessment[^4]. |
| Testosterone | Confirms castration status when ADT is used or considered[^4] | — | Document before and during salvage ± ADT; stop short-course ADT at planned end[^1][^2][^3][^4]. | Not a selector among salvage-field strategies[^4]. |

## Upcoming research

### DASL-HiCaP (ESMO 2026)

DASL-HiCaP included postoperative persistence/recurrence within 1 year, but only 15% had prior RP. Its positive combined-population result does not establish salvage-specific benefit.[^26] See the [trial table](localized-high-risk.html#dasl-hicap-esmo-2026) and [Conference Highlights](../../conference-highlights.html#dasl-hicap).

Field direction: PET-directed intensification of salvage radiotherapy and systemic therapy is the main care-changing research track after biochemical recurrence[^8].

| Trial | Why it may change care | Evidence status |
|---|---|---|
| [EA8191 / INDICATE](https://clinicaltrials.gov/study/NCT04423211) | Tests PET-directed systemic/local intensification against salvage radiotherapy plus short-term ADT after biochemical recurrence[^8]. | Recruiting phase 3; PFS primary endpoint; no outcomes reported[^8]. |

## Guideline references

- [AUA/ASTRO/SUO Salvage Therapy guideline](https://www.auanet.org/guidelines-and-quality/guidelines/salvage-therapy-for-prostate-cancer)
- [NCCN Prostate Cancer](https://www.nccn.org/guidelines/guidelines-detail?id=1459)
- [EAU Prostate Cancer treatment guideline](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment)
- [ESMO local and locoregional prostate cancer guideline](https://doi.org/10.1016/j.annonc.2025.12.009)

## Sources

1. [Carrie et al. (2019). GETUG-AFU 16. *Lancet Oncology*. PMID: 31629656](https://pubmed.ncbi.nlm.nih.gov/31629656/)
2. [Shipley et al. (2017). RTOG 9601. *New England Journal of Medicine*. PMID: 28146658](https://pmc.ncbi.nlm.nih.gov/articles/PMC5444881/)
3. [Pollack et al. (2022). SPPORT. *Lancet*. PMID: 35569466](https://pubmed.ncbi.nlm.nih.gov/35569466/)
4. [AUA/ASTRO/SUO Salvage Therapy guideline](https://www.auanet.org/guidelines-and-quality/guidelines/salvage-therapy-for-prostate-cancer)
5. [NCCN Prostate Cancer](https://www.nccn.org/guidelines/guidelines-detail?id=1459)
6. [EAU Prostate Cancer treatment guideline](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment)
7. [ESMO local and locoregional prostate cancer guideline](https://doi.org/10.1016/j.annonc.2025.12.009)
8. [EA8191 / INDICATE](https://clinicaltrials.gov/study/NCT04423211)
9. [Validation of a 22-Gene Genomic Classifier in Patients With Recurrent Prostate Cancer: An Ancillary Study of the NRG/RTOG 9601 Randomized Clinical Trial. (2021). PMID 33570548](https://pubmed.ncbi.nlm.nih.gov/33570548/); [DOI 10.1001/jamaoncol.2020.7671](https://doi.org/10.1001/jamaoncol.2020.7671); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7879385/). Methods GC analysis and power; Results interaction analysis; Discussion limitations; full-text, retrieved 2026-10-19.
10. [Development and Validation of a Multimodal Artificial Intelligence-derived Digital Pathology-based Biomarker Predicting Metastasis Among Patients with Biochemical Recurrence After Radical Prostatectomy in NRG/RTOG Trials. (2025). PMID 41436315](https://pubmed.ncbi.nlm.nih.gov/41436315/); [DOI 10.1016/j.eururo.2025.12.007](https://doi.org/10.1016/j.eururo.2025.12.007); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12774449/). Methods development/validation split; Results Figure 4 (SRT-only vs SRT+HT) and interaction P=.3; Discussion; full-text, retrieved 2026-10-19.
11. [Duration of androgen deprivation therapy with postoperative radiotherapy for prostate cancer: a comparison of long-course versus short-course androgen deprivation therapy in the RADICALS-HD randomised trial. (2024). PMID 38763153](https://pubmed.ncbi.nlm.nih.gov/38763153/); [DOI 10.1016/s0140-6736(24)00549-x](https://doi.org/10.1016/s0140-6736(24)00549-x); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7616389/). Abstract Methods/Findings; postoperative RT, MFS includes death from any cause, grade ≥3 toxicity; abstract quantitative extraction; PMC Methods also retrieved, retrieved 2026-10-19.
12. [Adding 6 months of androgen deprivation therapy to postoperative radiotherapy for prostate cancer: a comparison of short-course versus no androgen deprivation therapy in the RADICALS-HD randomised controlled trial. (2024). PMID 38763154](https://pubmed.ncbi.nlm.nih.gov/38763154/); [DOI 10.1016/s0140-6736(24)00548-8](https://doi.org/10.1016/s0140-6736(24)00548-8); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7616360/). Abstract Methods/Findings: N=1480, six months vs no ADT, MFS and grade ≥3 toxicity; abstract quantitative extraction; PMC Methods also retrieved, retrieved 2026-10-19.
13. [Hormone therapy use and duration with postoperative radiotherapy for recurrent prostate cancer: an individual patient data meta-analysis. (2026). PMID 41765025](https://pubmed.ncbi.nlm.nih.gov/41765025/); [DOI 10.1016/s0140-6736(26)00137-6](https://doi.org/10.1016/s0140-6736(26)00137-6); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13637963/). Abstract Methods/Findings: six-trial IPD analysis; OS and PSA/duration interactions; abstract-only; PMC full-text attempt unsuccessful, retrieved 2026-10-19.

14. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3 p21; §§6.3.6.a p98, 6.4.2 p101, 6.6 pp120–129, 6.7.1/6.7.4 pp130–131, 6.7.9 p140 (printed pages); official full guideline PDF; chapter webpage unavailable; retrieved 2026-10-21.

15. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3; §§5.3.3–5.3.4, 5.8.5, 6.3, 6.4.2–6.4.7, 6.6, 6.7.1–6.7.9, 7.4.3–7.4.5; exact setting-specific passages read from full PDF; primary full text; retrieved/read 2026-10-21.
16. [ORGOVYX US prescribing information](https://www.orgovyx.com/content/pdfs/orgovyx-prescribing-information.pdf). §§1–2, 5, 7, 12.3; oral ADT dosing, interruption, interactions and QT monitoring; US regulatory prescribing information, full text; retrieved/read 2026-10-21.

17. [LUPRON DEPOT US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cbc8f94e-7330-4465-05ad-16d64493a5dd). §§1, 2.2, 5.1–5.4; advanced prostate indication, 22.5-mg IM 12-week formulation, flare and metabolic/QT precautions; retrieved/read 2026-10-21.
18. [FIRMAGON US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b). §§1–2, 5, 8.6–8.7; 240-mg loading/80-mg maintenance SC, QT and renal/hepatic cautions; retrieved/read 2026-10-21.
19. [Morgan et al. (2026). Corrigendum to Post-RP MMAI validation. European Urology. PMID42816308; DOI10.1016/j.eururo.2026.02.015](https://pubmed.ncbi.nlm.nih.gov/42816308/). PubMed correction link/metadata checked; correction text unavailable after publisher/PMC/EuropePMC/BioC attempts; retrieved/read 2026-10-21.

20. [Morris et al. CONDOR (2021). Diagnostic performance of 18F-DCFPyL PET/CT in BCR.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8382991/) DOI 10.1158/1078-0432.CCR-20-4573. Results, Diagnostic performance by PSA (Figure 2); Change in intended management; Discussion limitations. full-text. Checked 2026-10-26.
21. [Jani et al. SPOTLIGHT (2023). Diagnostic performance and safety of 18F-rhPSMA-7.3 in suspected recurrence.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12721651/) DOI 10.1097/JU.0000000000003493. Results detection, verified detection (Figure 2), crPPV (Figure 3); Discussion limitations. full-text. Checked 2026-10-26.
22. [SPOTLIGHT exploratory clinical-factor analysis (2024).](https://pmc.ncbi.nlm.nih.gov/articles/PMC11298587/) DOI 10.1016/j.adro.2024.101532. Results, impact of baseline PSA, Figure 2A and Table 1. full-text. Checked 2026-10-26.
23. [Pylarify US prescribing information, revised March 2023.](https://www.pylarify.com/sites/default/files/resources/prescribing-information.pdf) Sections 1, 2.2–2.4, 5, 7 and 17. full-text. Checked 2026-10-26.
24. [Posluma US prescribing information, revised May 2023. DailyMed listing updated July 25, 2026.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=907ac4a4-a088-4826-ab50-cfc31985c9d4) Sections 1, 2.2–2.4, 5, 7 and 17. full-text. Checked 2026-10-26.
25. [AUA/ASTRO/SUO Salvage Therapy Guideline (2024).](https://www.auanet.org/documents/Guidelines/PDF/2024%20Guidelines/STPC%20Unabridged%20Final.pdf) Statements 1–3 and Statement 12 discussion, printed page 16. Official full guideline text cached 2026-10-21 and reread 2026-10-26; fresh URLs returned 403/login redirect.. Checked 2026-10-26.

26. [Niazi et al. DASL-HiCaP / ANZUP1801 (ESMO 2026), LBA4.](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/LBA4.html.pdf) NCT04136353. Primary conference abstract, page 1 Background, Methods, Results and endpoint table. Retrieved/read 2026-10-27. Full journal report not located in the targeted search.

## Changelog

- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and merged the duplicate sequencing section without changing clinical text. After round-1 independent review, made the below-0.2 ng/mL salvage wording permissive, added PSA units, spelled out seminal-vesicle invasion and reworded the trial-course decision. Independent review pending.
- 2026-10-27: Added DASL-HiCaP (ESMO 2026), with conference maturity and definitive/salvage applicability boundaries. Unchanged claims retain their earlier review scope.

- 2026-10-26: Added source-verified PSMA PET evidence and low-PSA limitations. Removed generated figure displays while retaining cited outcome tables. Review scoped to these changes.
- 2026-10-21: Reorganized into diagnostic, staging, workup and commercial-test sections; added setting-specific prescribing, regulatory boundaries, monitoring/holds and paired counseling. Newly added practical material source-checked; independent specialist/editor review required before publication. Unchanged legacy claims retain their previous audit scope.
- 2026-10-21: Added disease-state definition/reference scope and reviewed Landmark evidence planned treatment duration, stopping rules and DOR applicability; added verified responder-subset outcomes where available, with explicit source-access limits. Existing efficacy and toxicity estimates were not otherwise re-audited.
- 2026-09-22: Inserted GETUG-AFU 16 120-month PFS landmark figure; expanded Biomarkers to five-column clinic/emerging format (PSA/PSADT, PSMA PET, pathology, testosterone).
- 2026-09-22: Renamed Upcoming trial results to Upcoming research; reframed for ongoing trials and field direction.
- 2026-09-22: Named comparator arms in paired dotphrase counseling for efficacy/toxicity rates.
- 2026-09-22: Added line-level source superscripts ([^n]) linked to numbered Sources.
- 2026-09-22: Added Surveillance and treatment de-escalation section; strengthened quantified benefit counseling in dotphrase.

- 2026-09-21: Added early-salvage sequencing and radiotherapy/ADT monitoring tables.
- 2026-09-21: Created early-salvage radiotherapy page with source-verified intensification evidence and toxicity counseling.
- 2026-10-19: Expanded setting-specific commercial testing, indications, evidence boundaries and paired counseling; added 2026 postoperative IPD analysis and separate RADICALS-HD duration comparisons.


- 2026-10-21: Independent specialist review withheld Post-RP MMAI effect estimates and interaction interpretation pending access to its corrigendum; preserved prior text in audit history.

- 2026-10-21: Independent journal-editor review consolidated repeated prose and paired counseling while retaining setting-specific guidance, source limits and prescribing details.

- 2026-10-26: Reorganized landmark tables with explicit takeaway/interpretation columns. Existing clinical review scope and source-access limits retained.
