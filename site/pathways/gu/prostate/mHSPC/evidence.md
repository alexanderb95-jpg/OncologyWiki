# Prostate → mHSPC

Last reviewed: 2026-10-21
Next review: 2027-01-19
Owner: GU clinic
Purpose: Disease → setting page for metastatic hormone-sensitive prostate cancer
Status: Intermittent-ADT claims and citations audited against primary sources 2026-10-05; other sections retain the 2026-09-22 review. NCCN text was not retrieved in this update.

Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor. Earlier scope: 2026-10-21 new diagnosis/staging/workup organization, commercial-test decision context, prescribing and monitoring additions; prior clinical text retained with its existing source-specific limitations. Independent review status is recorded separately; no blanket recertification of legacy outcomes.

Scoped evidence update: 2026-10-27 CAPItello-281 updated survival only. Independent review recorded separately.

Scoped evidence update: 2026-10-27 PEACE-1 long-term survival only. Independent review recorded separately.

Scoped evidence update: 2026-10-28 TALAPRO-3 primary publication, FDA indication and Pfizer-hosted US prescribing information (revised 10/2026).

## Diagnosis

### Disease-state definition

Distant metastatic prostate cancer that has not developed progression in the castrate state. It includes de novo and recurrent metastatic presentations; prior ADT exposure alone does not make disease castration resistant.[^36]
- Subclassify: high vs low volume (CHAARTED-style)[^10], de novo vs recurrent, visceral disease, fitness for docetaxel, PSMA PET status, BRCA2/HRR[^4], PTEN IHC[^12], comorbidities (hepatic, cardiac, falls).

## Staging and risk classification

Record M1a nonregional nodes, M1b bone and M1c other distant sites, de novo versus metachronous presentation, and imaging modality. CHAARTED high volume is visceral metastasis or ≥4 bone metastases with ≥1 outside vertebral column/pelvis. LATITUDE high risk requires ≥2 of Gleason ≥8, ≥3 bone lesions and measurable visceral disease; volume and risk are different constructs.[^10][^7][^44]

## Workup

| Assessment | Purpose | Decision consequence |
|---|---|---|
| Histology and complete staging[^44] | Review biopsy, symptoms, conventional staging and PSMA PET when actionable; document ECOG/fitness, prior local/systemic therapy and metastatic distribution.[^44] | Select systemic doublet/triplet, prostate RT or lesion-directed discussion using the correct population.[^44] |
| Molecular / protein testing[^44] | Germline and somatic HRR/MMR testing early; BRCA2, PTEN IHC or PSMA PET selection when considering the corresponding treatment.[^44] | A generic HRR mutation, PTEN DNA alteration or prostate risk score does not substitute for the exact label biomarker.[^44] |

Before ADT, assess cardiovascular/metabolic health, medications, fracture risk/DXA, sexual function and fertility priorities. Obtain PSA/testosterone, creatinine, liver tests, glucose/HbA1c and lipids; ECG before ADT, cardiology assessment for established cardiovascular disease.[^44]

## Commercial tests

| Test / intended use | Specimen, timing and evidence | Management impact / limitations |
|---|---|---|
| Germline panel; tissue/plasma NGS | Use an accredited assay with alteration/specimen coverage matched to treatment. AKEEGA mCSPC requires BRCA2, not all HRR alterations.[^45][^44] | Hereditary implications require germline interpretation; tumor/plasma testing and prognostic classifiers answer different questions.[^44] |
| HRR testing for talazoparib + enzalutamide | FDA requires an HRR mutation detected by an FDA-authorized test. The approval notice and revised label list ATM, ATR, BRCA1, BRCA2, CDK12, CHEK2, FANCA, MLH1, MRE11A, NBN, PALB2, or RAD51C; FDA identifies FoundationOne CDx/Liquid CDx as companion diagnostics.[^58] | Confirm the exact gene, pathogenic alteration and specimen against the current authorized-test record; do not assume equal benefit across genes.[^58] |
| VENTANA PTEN (SP218) RxDx | Tumor IHC; label-defined PTEN deficiency for capivasertib/abiraterone/prednisone.[^46] | PTEN protein loss is not interchangeable with any PTEN DNA variant; confirm the exact authorized assay/threshold.[^46] |
| Artera mHSPC / Decipher | Artera mHSPC prognostic report and Decipher metastatic-STAMPEDE docetaxel analysis have distinct evidence.[^32][^33][^34] | Neither establishes safe ADT/ARPI holidays; Decipher docetaxel evidence is not a comparison against every contemporary ARPI doublet.[^32][^34] |



### Commercial tests in metastatic hormone-sensitive disease

Decipher has newer predictive evidence: the 2025 STAMPEDE transcriptomic report found a prespecified docetaxel–OS interaction (P=.039) in metastatic trial samples. The original comparison was docetaxel added to ADT; this does not directly determine whether to add docetaxel to every current ADT+ARPI doublet.[^32]

Artera's mHSPC report became commercially available in June 2026 and estimates five-year PCSM with ADT+ARPI. Its cited STAMPEDE evidence is prognostic. It does not validate a treatment holiday or identify a group safely treated without effective systemic therapy. A separate 2026 CHAI study is not the same commercial assay; its exploratory doublet/triplet analysis used nonrandomized docetaxel allocation.[^33][^34][^35]

See [Commercial tests — assay comparison and primary studies](../commercial-tests/evidence.md).

## Treatment selection and sequencing

```algorithm
title: Metastatic hormone-sensitive prostate cancer
ADT for all, continued throughout[^44]
  ? Intensification at presentation
    - Fit, most patients; ARPI doublet trials not head-to-head
      ADT + enzalutamide {ARCHES}{ENZAMET}[^8][^9]
      ADT + apalutamide {TITAN}[^6]
      ADT + darolutamide {ARANOTE}[^5]
      ADT + abiraterone/prednisone, metastatic high-risk CSPC label {LATITUDE}{STAMPEDE}[^7][^11][^51]
    - De novo high volume (CHAARTED)/high risk (LATITUDE), docetaxel-fit; triplets tested vs ADT + docetaxel
      ? Which triplet partner with docetaxel ×6
        - Darolutamide (on label)
          ADT + docetaxel ×6 + darolutamide {ARASENS}[^1][^50]
        - Abiraterone (trial/guideline basis)
          ADT + docetaxel ×6 + abiraterone/prednisone {PEACE-1}[^2][^52]
    - PSMA-positive on approved PSMA PET, radioligand candidate
      ADT + ARPI + 177Lu-PSMA-617 7.4 GBq q6wk, max 6 doses {PSMAddition}[^3][^53]
    - BRCA2-mutated, FDA-approved test
      Niraparib/abiraterone + prednisone; not other HRR genes {AMPLITUDE}[^4][^45]
    - PTEN-deficient by VENTANA PTEN SP218 IHC
      Capivasertib + abiraterone/prednisone; OS not significant {CAPItello-281}[^12][^46][^56]
    - HRR gene-mutated, FDA-authorized test
      Talazoparib + enzalutamide; OS immature {TALAPRO-3}[^58]
    - Selected low-volume or oligometastatic
      Add prostate RT or MDT with radiation oncology/urology[^2][^14]
  ? Progression with castrate testosterone
    - Continue ADT
      mCRPC pathway; record all prior ARPI, docetaxel, radioligand, PARP/AKT exposure[^13]
```

- Fit, most patients: ADT + ARPI doublet (ARANOTE, ARCHES, ENZAMET, TITAN, LATITUDE, STAMPEDE abi)[^5][^8][^9][^6][^7][^11].
- Fit, high-volume / high-risk, chemo-fit: discuss ADT + ARPI ± docetaxel. ARASENS and PEACE-1 are triplets vs ADT+docetaxel ± placebo/no abi, not vs modern doublet[^1][^2].
- PSMA+ and candidate for radioligand: ADT + ARPI + 177Lu-PSMA-617 7.4 GBq q6wk × up to 6 (PSMAddition / FDA)[^3].
- BRCA2 (FDA): ADT + Akeega (niraparib 200 mg + abiraterone 1000 mg) + prednisone 5 mg daily. Do not treat every non-BRCA2 HRR hit as equivalent (FDA exploratory non-BRCA2m rPFS HR 0.88, CI crosses 1)[^4].
- PTEN-deficient by FDA-authorized IHC (VENTANA PTEN SP218): ADT + capivasertib 400 mg BID 4 days on / 3 off + abiraterone 1000 mg + prednisone 5 mg daily (CAPItello-281 / FDA 12 Jun 2026). Updated OS numerically favors intensification but did not meet the alpha-controlled significance threshold — shared decision[^56].
- HRR gene-mutated mAPMN/S by an FDA-authorized test: talazoparib 0.5 mg daily + enzalutamide 160 mg daily with continued ADT. TALAPRO-3 improved rPFS versus placebo + enzalutamide; OS was immature and grade ≥3 anemia occurred in 51%.[^58]
- Local therapy: prostate RT / metastasis-directed therapy in selected low-volume / oligometastatic cases — coordinate with rad onc / urology. PEACE-1 RT interaction was not significant in the abi analysis; RT-specific coprimary details are not in this brief’s sources[^2][^14].

### Sequencing across lines

| Starting point or branch | Preferred order | Evidence boundary |
|---|---|---|
| Newly diagnosed or recurrent mHSPC | Start ADT plus an ARPI doublet for most fit patients[^5][^6][^7][^8][^9]. | The pivotal doublet trials are not head-to-head comparisons that select one ARPI for every patient[^13]. |
| De novo high-volume/high-risk and chemotherapy fit | Discuss ADT plus ARPI plus docetaxel rather than adding docetaxel after a doublet has failed[^1][^2]. | ARASENS and PEACE-1 tested treatment intensification at mHSPC presentation, not delayed triplet escalation[^1][^2]. |
| PSMA-positive disease eligible for radioligand | ADT plus ARPI → add 177Lu-PSMA-617 as the PSMAddition regimen[^3]. | This is an mHSPC intensification pathway; prior radioligand exposure changes future marrow and sequencing assessment[^3]. |
| BRCA2-mutated or PTEN-deficient disease | Use the specifically labeled biomarker-directed ADT combination at mHSPC presentation when appropriate[^4][^12]. | Do not generalize Akeega to non-BRCA2 HRR alterations or capivasertib to PTEN-unselected disease[^4][^12]. |
| HRR gene-mutated mAPMN/S | Consider talazoparib + enzalutamide with continued ADT when the alteration and assay match the FDA indication.[^58] | TALAPRO-3 compared against placebo + enzalutamide, not another active intensification strategy. OS is immature and benefit should not be assumed equivalent across every listed gene.[^58] |
| Progression with castrate testosterone | Continue ADT and enter the mCRPC pathway with a full record of ARPI, docetaxel, radioligand, and biomarker-directed exposure[^13]. | This page does not establish a preferred sequence after mHSPC intensification[^13]. |

## Approved drugs and regimens

| Regimen / status | Eligibility / role | Dose, route, administration | Planned duration / restrictions |
|---|---|---|---|
| Relugolix (oral ADT example) | FDA advanced-prostate indication; use as the castration backbone when ADT is indicated in this chapter.[^47] | 360 mg PO day 1, then 120 mg PO daily, with or without food. If interrupted >7 days, repeat loading dose. Avoid oral P-gp inhibitors; if unavoidable, give relugolix first and separate ≥6 hours. Avoid combined P-gp/strong CYP3A inducers; if unavoidable, increase relugolix to 240 mg/day while coadministered.[^47] | Duration follows the disease-setting plan below. Check adherence before interpreting testosterone escape; ESRD/dialysis and severe hepatic impairment lack established pharmacokinetic data.[^44][^47] |
| Enzalutamide[^48] | FDA CRPC and mCSPC; high-risk M0 BCR is a separate labeled setting.[^48] | 160 mg PO daily, with or without food. Continue GnRH therapy/prior orchiectomy in CRPC/mCSPC. Avoid strong CYP2C8 inhibitors (if unavoidable, 80 mg/day); strong CYP3A4 inducers and clinically critical CYP3A4/2C9/2C19 substrates need interaction review.[^48] | Until progression/unacceptable toxicity; BCR alone has the 36-week suspension option. No hepatic dose adjustment; severe renal impairment <30 mL/min not studied.[^48] |
| Apalutamide[^49] | FDA nmCRPC or mCSPC with ongoing ADT/prior orchiectomy.[^49] | 240 mg PO daily with/without food; severe hepatic impairment Child-Pugh C: 120 mg daily. Strong CYP3A4/CYP2C19 induction can reduce important concomitant-drug exposure.[^49] | Until progression/toxicity; no routine treatment holiday. Severe renal impairment/ESRD pharmacokinetics not established.[^49] |
| Darolutamide[^50] | FDA nmCRPC and mCSPC, with or without docetaxel; ongoing ADT/prior orchiectomy.[^50] | 600 mg PO twice daily with food. eGFR 15–29 (not dialysis) or Child-Pugh B: 300 mg twice daily. Avoid combined P-gp/strong or moderate CYP3A inducers; review BCRP/OATP substrates, including statins.[^50] | Until progression/toxicity. In the docetaxel triplet, start the first of six docetaxel cycles within 6 weeks; darolutamide can continue if docetaxel stops. ESRD/Child-Pugh C not established.[^50] |
| Abiraterone + prednisone[^51] | FDA mCRPC or metastatic high-risk CSPC; selected nonmetastatic use below is off-label.[^51] | Abiraterone 1,000 mg PO daily fasting (no food 2 hours before/1 hour after) + prednisone 5 mg daily; continue ADT. Avoid strong CYP3A4 inducers and review CYP2D6-sensitive medicines.[^51] | Until progression/toxicity in metastatic use. Child-Pugh B: 250 mg/day with intensified LFT checks; do not use Child-Pugh C. No renal dose adjustment.[^51] |
| Docetaxel-containing intensification | Fit mCSPC patients; darolutamide + docetaxel is a labeled combination. TAXOTERE’s own prostate indication is mCRPC; ADT/docetaxel and abiraterone triplet use follow trials/guidelines.[^1][^2][^52][^50] | Docetaxel 75 mg/m² IV every 3 weeks ×6 with ongoing ADT and the selected ARPI; premedication and CBC/LFT restrictions below.[^1][^2][^52] | 6 docetaxel cycles; ADT/ARPI continue to progression/toxicity. Distinguish fixed chemotherapy from indefinite endocrine components.[^1][^50] |
| Niraparib/abiraterone (AKEEGA) + prednisone | FDA deleterious/suspected deleterious BRCA2-mutated mCSPC, selected by FDA-approved test; continue ADT.[^45] | 200 mg niraparib/1,000 mg abiraterone PO daily fasting + prednisone 5 mg daily.[^45] | Until progression/toxicity. Do not extrapolate to every HRR alteration. Avoid moderate/severe hepatic impairment; severe renal impairment data limited.[^45] |
| Capivasertib + abiraterone/prednisone | FDA PTEN-deficient mAPMN/S prostate cancer using authorized tumor test; continue ADT.[^46] | Capivasertib 400 mg PO twice daily, 4 days on/3 off; abiraterone 1,000 mg PO daily fasting + prednisone 5 mg daily.[^46] | Until progression/toxicity. Avoid strong/moderate CYP3A inducers; strong/moderate inhibitors require label-directed reduction. Severe renal/hepatic impairment not studied.[^46] |
| Talazoparib + enzalutamide | FDA HRR gene-mutated mAPMN/S prostate cancer detected by an FDA-authorized test; continue GnRH therapy or prior orchiectomy.[^58] | Talazoparib 0.5 mg PO once daily + enzalutamide 160 mg PO once daily. Talazoparib reductions for toxicity are 0.35 mg, 0.25 mg, then 0.1 mg; permanently discontinue if more than 3 reductions are required. For CrCl 30–59 or 15–29 mL/min, start talazoparib 0.35 or 0.25 mg daily, respectively; hemodialysis has not been studied.[^58] | Until progression or unacceptable toxicity. For prostate cancer, P-gp inhibitor effects with enzalutamide have not been studied; monitor for increased adverse reactions and modify for toxicity rather than importing the breast-cancer fixed P-gp reduction.[^58] |
| Lutetium-177 vipivotide tetraxetan + ARPI | FDA PSMA-positive mAPMN/S disease selected with an approved PSMA PET product; continue ADT.[^53] | 7.4 GBq (200 mCi) IV every 6 weeks plus ARPI at its indicated dose.[^53] | 6 doses maximum or earlier progression/toxicity; ADT/ARPI are not capped at six radioligand doses. Evaluate marrow/renal reserve and radiation-safety suitability.[^53] |
| Leuprolide depot — injectable ADT | FDA advanced-prostate indication; select the formulation and disease-specific ADT course.[^54][^44] | LUPRON DEPOT 22.5 mg IM every 12 weeks (one specified formulation); other depot strengths have different intervals and are not interchangeable by splitting doses.[^54] | Finite duration with local RT when selected; continuous castration in metastatic/CRPC care. Initial agonist flare can worsen pain, urinary obstruction or spinal disease; consider an antagonist when rapid suppression is needed and monitor closely.[^54][^44] |
| Degarelix — injectable ADT | FDA advanced-prostate indication; GnRH antagonist option when ADT is indicated.[^55] | 240 mg SC as two 120-mg abdominal injections initially, then 80 mg SC every 28 days, beginning day 28.[^55] | Follow the selected disease-state duration. Injection-site reactions and QT risk need counseling; caution if CrCl <50 mL/min. In hepatic impairment, monitor testosterone monthly until castration, then consider every other month.[^55] |

## Counseling, toxicity, and monitoring

| Treatment | Baseline / scheduled checks | Counseling and action |
|---|---|---|
| ADT[^44] | PSA/testosterone, creatinine, liver/metabolic tests every 3–6 months; baseline glucose/HbA1c, lipids, ECG and DXA. Review cardiovascular disease, falls, mood, fatigue and sexual function. DXA at least every 2 years if no bone-protective drug.[^44] | Explain hot flushes, sexual dysfunction, bone/muscle loss and delayed testosterone recovery after finite therapy. Correct electrolytes; consider ECG/electrolyte monitoring with QT risk. New weakness, sensory loss or urinary retention requires urgent assessment; do not wait for PSA review.[^44][^47] |

### Drug-specific prescribing checks

| Treatment | Baseline / scheduled checks | Counseling and component-specific action |
|---|---|---|
| Enzalutamide[^48] | Assess BP/CV risk, fatigue/cognition, falls/fractures and seizure risks at visits; review concomitant medicines. No label-mandated fixed CBC schedule.[^48] | Grade ≥3/intolerable toxicity: hold ≥1 week or until ≤grade 2, then same dose or 120/80 mg. Permanently stop for seizure; stop for PRES or grade 3–4 ischemic heart disease. Report seizure, acute confusion/visual change, chest pain or swallowing difficulty promptly.[^48] |
| Apalutamide[^49] | Assess rash, falls/fractures, cardiovascular symptoms and thyroid dysfunction. Review interacting medicines and monitor thyroid replacement requirements.[^49] | Hold grade 3–4/intolerable toxicity; resume after ≤grade 1/baseline at same dose or 180/120 mg. Permanently stop for seizure, confirmed SCAR/grade 4 skin reaction or severe/unexplained ILD. Fever with blistering/mucosal rash or new dyspnea needs immediate assessment.[^49] |
| Darolutamide[^50] | Assess ischemic symptoms, fatigue, falls and interacting medicines; evaluate renal/hepatic function before choosing dose.[^50] | Grade ≥3/intolerable toxicity: hold or reduce to 300 mg twice daily until improvement; return to 600 mg twice daily at baseline. Do not reduce below 300 mg twice daily. Discontinue for grade 3–4 ischemic heart disease; consider discontinuation with seizure.[^50] |
| Abiraterone/prednisone[^51] | BP, potassium and edema at least monthly; AST/ALT/bilirubin baseline, every 2 weeks for 3 months, then monthly. Correct hypokalemia/control hypertension first; monitor glucose in diabetes.[^51] | Hold abiraterone for AST/ALT >5×ULN or bilirubin >3×ULN; restart per label at 750 mg, then 500 mg after recovery if needed. Permanently stop for concurrent ALT >3×ULN + bilirubin >2×ULN without another cause. Counsel on edema/palpitations, jaundice and adrenal risk if prednisone is interrupted.[^51] |
| Docetaxel[^52] | CBC and bilirubin/AST/ALT/ALP before cycles; assess neuropathy, fluid retention and infection. Avoid if bilirubin >ULN or AST/ALT >1.5×ULN with ALP >2.5×ULN; do not administer with ANC <1,500/mm³.[^52] | Dexamethasone premedication required; CRPC with prednisone uses 8 mg PO at 12, 3 and 1 hour before infusion. Other regimens use the label 3-day schedule. Febrile/prolonged severe neutropenia or significant toxicity may require reduction 75→60 mg/m²; severe neuropathy warrants discontinuation. Fever, dyspnea or infusion reaction requires prompt action.[^52] |
| AKEEGA[^45] | CBC weekly month 1, every 2 weeks months 2–3, monthly through year 1, then every other month; BP/K/fluid status at least weekly first 2 months, then monthly; LFTs baseline/every 2 weeks ×3 months, then monthly.[^45] | Hold for Hb <8 g/dL, platelets <100,000 or ANC <1,000 /µL; label restart thresholds/reductions differ by cell line. Persistent cytopenia >28 days requires discontinuation/hematology workup; stop confirmed MDS/AML. Report infection, bleeding, dyspnea, edema or jaundice; do not independently stop prednisone.[^45] |
| PLUVICTO[^53] | CBC and kidney function before and during treatment; encourage hydration/frequent urination and give individualized radiation-safety instructions. Assess dry mouth and cumulative marrow injury.[^53] | Grade 2 cytopenia: hold to ≤grade 1/baseline; grade ≥3: recover then reduce once to 5.9 GBq. Hold confirmed CrCl <30; stop grade ≥3 renal toxicity or recurrent toxicity needing another reduction. Report bleeding, fever or reduced urine output.[^53] |
| Capivasertib[^46] | Baseline fasting glucose/HbA1c; fasting glucose day 3/4 of weeks 1,2,4,6,8 then monthly; HbA1c every 3 months. Add abiraterone monitoring above.[^46] | Hold for fasting glucose 161–250 mg/dL until ≤160; higher levels require stronger reduction/stop rules. Suspected ketoacidosis: hold immediately; confirmed: permanently stop. Hold grade 2 diarrhea/rash; severe/recurrent events follow label table. Give early diarrhea/rash reporting instructions.[^46] |
| Talazoparib + enzalutamide[^58] | CBC before treatment and monthly, and as clinically indicated; review fatigue, dyspnea, infection and bleeding symptoms. Add enzalutamide blood-pressure, fall/cognition, cardiovascular and interaction review.[^48][^58] | Hold talazoparib for hemoglobin <8 g/dL until ≥9, platelets <50,000/µL until ≥75,000, or neutrophils <1,000/µL until ≥1,500, then resume at a reduced dose. For grade 3–4 nonhematologic toxicity, hold until ≤grade 1, then consider reduced-dose resumption or discontinuation. Stop for confirmed MDS/AML; persistent cytopenia warrants hematology evaluation.[^58] |


### Does an intermittent strategy reduce treatment burden?

| Evidence | Finding | Counseling implication |
|---|---|---|
| SWOG 9346 | Erectile function and mental health favored intermittent treatment at 3 months. Table 2 also shows an erectile-function difference at 9 months; neither difference was significant at 15 months. Grade 3–4 treatment-related events: 30.4% intermittent vs 32.7% continuous, P=0.53[^16][^17]. | Selected symptoms may improve versus continuous therapy; a reduction in severe toxicity was not established[^16]. |
| A-DREAM | 41% reached the combined treatment-free/testosterone-recovery endpoint; comparative quality-of-life benefit is not established by the available results[^20][^21]. | Recovery is not guaranteed; discuss benefit alongside unresolved long-term cancer-control risk[^20][^21]. |

| Regimen group | Trial-first safety signal | Counseling focus |
|---|---|---|
| ADT plus ARPI | Use the regimen-specific label and pivotal source; cross-trial safety comparisons are not valid[^5][^6][^7][^8][^9]. | Review fatigue, falls, hypertension, hepatic/cardiac effects, and sexual/bone/metabolic effects; promptly report severe symptoms[^13]. |
| ADT plus ARPI plus docetaxel | ARASENS grade 3–4 AEs 66.1% vs 63.5%; PEACE-1 docetaxel population grade ≥3 AEs 63% vs 52%[^1][^2]. | Urgent contact for fever/infection, progressive neuropathy, dehydration, or severe fatigue[^1][^2]. |
| 177Lu-PSMA-617 plus ADT/ARPI | PSMAddition grade ≥3 AEs 51% vs 43%; dry mouth 46% vs 4%[^3]. | Review xerostomia, cytopenic symptoms, nausea, and marrow/renal monitoring[^3]. |
| Niraparib plus abiraterone/prednisone plus ADT | AMPLITUDE grade 3–4 AEs 75% vs 59%; grade 3–4 anemia 29%[^4]. | Monitor counts and blood pressure; urgently assess dyspnea, chest symptoms, bleeding, or marked fatigue[^4]. |

### On-treatment monitoring

| SOC/option regimen | Hallmark monitoring toxicity and available rate | Patient action / clinic response |
|---|---|---|
| ADT backbone | ADT products differ; no single class-wide event frequency is assigned[^13]. | Monitor hot flashes, energy/mood and sexual changes, bone density, metabolic health, and cardiovascular risk; chest symptoms, syncope, or severe mood symptoms needs prompt contact[^13]. |
| Darolutamide plus ADT | ARANOTE: hypertension 8.5%, grade 3–4 4.3%; ALT increase 9.0%, grade 3–4 2.0%[^5]. | Monitor blood pressure and liver tests; sustained hypertension symptoms or jaundice needs prompt contact[^5]. |
| Enzalutamide plus ADT | ENZAMET: grade 3–4 fatigue 6% vs 1%, hypertension 10% vs 6%, and grade 1–3 memory impairment 13% vs 4%[^9]. | Monitor fatigue, blood pressure, falls/cognition, and seizure-like symptoms; a fall, new confusion, loss of consciousness, or chest symptoms needs prompt contact[^9]. |
| Apalutamide plus ADT | TITAN: rash 27.1% vs 8.5%, grade ≥3 treatment-related rash 6.3%; hypothyroidism 6.5% vs 1.1%; ischemic heart disease 4.4% vs 1.5%[^6]. | Monitor skin, thyroid symptoms, blood pressure, and cardiovascular symptoms; a spreading/blistering rash, cold intolerance, palpitations, or chest symptoms needs prompt contact[^6]. |
| Abiraterone/prednisone plus ADT | LATITUDE: hypertension 37%, grade 3–4 20%; hypokalemia 20%, grade 3–4 10%; ALT increase 16%, grade 3–4 5.5%[^7]. | Monitor blood pressure, potassium, liver tests, fluid retention, and corticosteroid effects; severe headache, chest symptoms, weakness, jaundice, or edema needs prompt contact[^7]. |
| ARPI plus docetaxel plus ADT | ARASENS: grade 3–4 neutropenia 33.7% vs 34.2%, febrile neutropenia 7.8% vs 7.4%, and hypertension 6.4% vs 3.2%. PEACE-1 docetaxel population grade ≥3 AEs 63% vs 52%[^1][^2]. | Check CBC and assess infection, sensory symptoms, diarrhea/dehydration, and fatigue; fever or infection symptoms needs urgent assessment[^1][^2]. |
| ADT plus 177Lu-PSMA-617 plus ARPI | PSMAddition: dry mouth 46% vs 4%; cytopenias 44% vs 20%, grade ≥3 14% vs 5%; overall grade ≥3 AEs 51% vs 43%[^3]. | Monitor CBC, renal function, xerostomia, nausea, and marrow reserve; bleeding, fever, reduced urine output, or worsening fatigue needs prompt assessment[^3]. |
| ADT plus niraparib/abiraterone/prednisone | AMPLITUDE: anemia 51.6%, grade ≥3 29.1%; hypertension 43.8%, grade ≥3 26.5%; transfusion 25.1%[^4]. | Monitor CBC, blood pressure, potassium, and liver tests; dyspnea, chest symptoms, bleeding, or marked fatigue should prompt urgent contact[^4]. |
| ADT plus capivasertib/abiraterone/prednisone | CAPItello-281: diarrhea 51.9%, grade ≥3 6.2%; hyperglycemia 38.0%, grade ≥3 10.3%; rash 35.4%, grade ≥3 12.3%[^12]. | Monitor glucose, diarrhea, rash, blood pressure, potassium, and liver tests; persistent diarrhea, symptomatic hyperglycemia, extensive rash, or dehydration needs prompt contact[^12]. |
| ADT plus talazoparib/enzalutamide | TALAPRO-3: serious adverse events 42% vs 32% with placebo/enzalutamide; grade ≥3 anemia 51% in the talazoparib arm; two treatment-related deaths.[^58] | Monitor CBC and promptly assess dyspnea, chest symptoms, infection, bleeding or marked fatigue. Retain enzalutamide fall/cognition, blood-pressure and interaction counseling.[^48][^58] |

## Surveillance and treatment de-escalation

### Intermittent ADT in mCSPC

- Continuous ADT-based combination therapy remains the standard. EAU states that intermittent ADT has been superseded by continuous combination treatment; survival equivalence in metastatic disease remains unproven. The 2026 AUA/SUO panel generally advises against intermittent ADT in mHSPC[^14][^28].
- A-DREAM supplies prospective evidence that some exceptional responders can have a meaningful treatment-free interval after ADT plus an androgen-receptor pathway inhibitor (ARPI). It is a small, single-arm phase 2 study; it cannot establish survival equivalence to continued treatment[^20][^21].

| Situation | Decision supported by the evidence | Boundary |
|---|---|---|
| Routine mCSPC treatment | Continue ADT plus the indicated combination[^14]. | The pivotal combination evidence uses continuous ADT[^14]. |
| Exceptional response; substantial treatment burden; considering a break | Discuss trial participation and the A-DREAM eligibility and monitoring framework[^20][^22]. | Clinical interpretation: a selected-patient discussion, not an established replacement for continuous therapy; no randomized survival comparison[^20][^21]. |
| Low-volume / oligometastatic disease | Discuss local therapy in the appropriate multidisciplinary setting[^23]. | EXTEND tested adding metastasis-directed therapy (MDT) to intermittent hormone therapy; it did not compare intermittent with continuous therapy[^23]. |
| Nonmetastatic PSA recurrence after radiotherapy | PR.7 supports an intermittent strategy in its enrolled population[^18]. | This is adjacent evidence; do not transfer its noninferiority result to mCSPC[^17][^18]. |

### Published interruption protocols

These are trial-specific schedules and thresholds, not interchangeable prescribing rules[^16][^22][^24][^25].

| Protocol | Who entered the interruption phase | What stops / continues | Surveillance and restart |
|---|---|---|---|
| SWOG 9346 — historical | Stable/falling PSA ≤4 ng/mL at months 6 and 7 of LHRH-agonist plus older antiandrogen induction[^16]. | Stop hormonal treatment; subsequent cycles permitted if response criteria recur[^16]. | Monthly PSA; assessment every 3 months. Restart at PSA 20 ng/mL (or pretreatment baseline if lower); earlier at PSA 10 or symptoms at investigator discretion. Rising PSA by month 3 of a break required continuous treatment[^16]. |
| A-DREAM — investigational | 18–24 months ADT; ≥12 months ARPI; PSA <0.2 ng/mL, stable/falling over 3 consecutive same-laboratory measurements; testosterone <50 ng/dL. No liver/brain metastases[^21][^22]. | Stop both ADT and ARPI[^22]. | Clinical assessment, PSA/testosterone and labs every 3 months; CT/MRI chest/abdomen/pelvis plus bone scan every 6 months, with 3-month interim imaging recommended for rising PSA. Restart for PSA ≥5 ng/mL, radiographic progression or cancer-related symptoms[^22]. |
| LIBERTAS — investigational | PSA <0.2 ng/mL after 6 months apalutamide plus ADT[^24]. | Interrupt ADT; apalutamide continues[^24]. | Protocol restart triggers include new/worsening cancer symptoms, PSA >10 ng/mL (or pretreatment baseline if lower), or PSA doubling time <6 months[^27]. |
| EORTC 2238 DE-ESCALATE — investigational | PSA ≤0.2 ng/mL after 6–12 months ADT plus ARPI[^25]. | Interrupt both ADT and ARPI[^25]. | Restart at investigator discretion for significant PSA increase; the registry permits another interruption once PSA <0.2 ng/mL[^25]. |

Clinical interpretation: before an off-protocol discussion, document the disease extent, response duration, exact drugs being interrupted, patient priorities, monitoring plan and explicit restart triggers. A low PSA alone does not establish that interruption preserves survival[^14][^20][^22].

| Setting | PSA | Imaging | Stop/de-escalate | Re-escalate |
|---|---|---|---|---|
| On ADT plus ARPI or triplet[^13] | EAU follow-up at least every 3–6 months, with PSA/testosterone and label-specific safety checks; use more frequent review as required by the selected drug/cycle.[^44] | Regular imaging even with stable PSA; optimal interval is uncertain. Set cadence by burden, symptoms and treatment; investigate suspected progression promptly.[^44] | Continue systemic therapy until radiographic or clinical progression or unacceptable toxicity; hold individual agents for toxicity rather than stopping ADT. Fixed-cycle components (docetaxel ×6, 177Lu-PSMA-617 up to 6 doses) complete per protocol then continue the remaining backbone[^1][^3][^13]. | Castration-resistant progression on conventional or PSMA imaging → mCRPC pathway with full prior-exposure documentation[^13]. |
| After completing fixed-cycle intensification[^13] | Continue the EAU 3–6-month clinical framework plus treatment-specific marrow/renal monitoring after radioligand or taxane exposure.[^44][^53] | Continue regular risk-adapted imaging; stable PSA alone does not justify omitting imaging.[^44] | Do not stop ADT at progression to CRPC[^13]. | See Therapy sequencing for biomarker-directed and next-line options[^4][^12][^13]. |

- Risk-adapted imaging follows EAU/NCCN frameworks: low burden may extend imaging intervals when clinically appropriate; symptomatic or PSA-rise triggers restaging[^13][^14].
- PSMA PET may refine oligometastatic/local therapy decisions but does not replace castration assessment or conventional progression evaluation when clinically indicated[^3][^14].

## Landmark evidence

DOR describes durability among objective responders, not all randomized patients. Small responder subsets and different assessment cutoffs can reverse apparent arm rankings; interpret DOR alongside response rate and the randomized PFS/OS results. Planned course/cycle limits are distinct from observed treatment exposure.[^1][^3]

Cross-trial comparisons are indirect. Source access and endpoint-specific confidence levels are identified below and in Sources.

### Intermittent-therapy evidence

These studies report survival, progression or treatment-free outcomes, not a verified RECIST DOR estimate. A PSA-defined deep response and time off treatment are different from DOR.[^16][^18][^21][^23]

The SWOG primary interval is 90%; the PR.7 and EXTEND intervals below are 95%. The A-DREAM primary registry interval is 80%. These endpoints and populations should not be ranked against one another[^16][^18][^21][^23].

<!-- .cross_trial -->
| Trial | Population | Intervention and total planned duration | Comparator and total planned duration | Primary endpoint | Clinically meaningful outcomes | Takeaway / interpretation |
|---|---|---|---|---|---|---|
| SWOG 9346; phase 3 | 1,535 metastatic responders in the primary analysis (770 intermittent; 765 continuous)[^16]. | Intermittent LHRH agonist plus older antiandrogen after 7-month induction (goserelin/bicalutamide or equivalents)[^16]. Induction 7 months; further 7-month on-cycles when restarted, with PSA-triggered off-cycles; no fixed lifetime total.[^16] | Continuous hormonal treatment with the same backbone[^16]. Continuous hormonal treatment without planned breaks.[^16] | Coprimary: overall survival (OS; noninferiority margin HR 1.20) and 3-month quality of life[^16]. | Median OS 5.1 vs 5.8 years; death HR 1.10 (90% CI 0.99–1.23). Noninferiority not established[^16]. | Pre-modern-ARPI treatment; result inconclusive, not proof of either equivalence or significant inferiority[^16]. |
| A-DREAM / Alliance A032101; phase 2 | 78 eligible exceptional responders to ADT plus ARPI[^20][^21]. | Stop both drugs[^22]. After 18–24 months ADT and ≥12 months ARPI, stop both; restart per protocol PSA/radiographic/symptomatic progression criteria.[^21][^22] | None: single-arm[^20]. No comparator.[^20] | Treatment-free at 18 months with testosterone recovery to study threshold ≥150 ng/dL[^21]. | 32/78 (41.0%); registry 80% CI 33.1–48.9%. ASCO abstract: 45/78 (58%) treatment-free regardless of testosterone; 52/78 (67%) recovered testosterone[^20][^21]. | Highly selected; no randomized control; abstract median follow-up 21.2 months. OS preservation not demonstrated; the study threshold is not a general definition of normal testosterone[^20][^21]. |
| PR.7; phase 3 | 1,386 patients with PSA >3 ng/mL, >1 year after primary/salvage radiotherapy; no distant metastases[^18]. | LHRH agonist in 8-month cycles plus nonsteroidal antiandrogen for ≥4 weeks each cycle[^18]. Repeated 8-month courses, PSA-triggered breaks/restarts; no fixed number of cycles.[^18] | Continuous LHRH agonist plus antiandrogen for ≥4 weeks, or orchiectomy[^18]. Continuous LHRH therapy or orchiectomy.[^18] | OS noninferiority; margin HR 1.25[^18]. | Median OS 8.8 vs 9.1 years; HR 1.02 (95% CI 0.86–1.21); noninferior in this population[^18]. | M0 biochemical recurrence; does not resolve the metastatic question[^17][^18]. |
| EXTEND; randomized phase 2 | 87 men with ≤5 metastases; intermittent-hormone basket[^23]. | Definitive radiation to all metastases plus intermittent hormone therapy[^23]. Definitive MDT course; planned hormone stop 6 months after enrollment, then withhold until progression.[^23] | Intermittent hormone therapy alone[^23]. Same 6-month hormone-break policy without MDT.[^23] | Progression-free survival (PFS)[^23]. | Median PFS not reached vs 15.8 months; HR 0.25 (95% CI 0.12–0.55)[^23]. | Planned hormone break at 6 months in both arms; tests MDT addition, not interruption safety versus continuous therapy. Abstract-only retrieval; no inference of a pure mCSPC cohort or uniform modern ARPI regimen[^23]. |


The upper bound crosses the prespecified margin, so a 20% higher death hazard cannot be excluded; the interval also includes 1.00[^16][^17].

### Low disease burden does not establish interruption safety

- SWOG’s exploratory minimal-disease subgroup had median OS 5.4 years with intermittent versus 6.9 years with continuous treatment (HR 1.19; 95% CI 0.98–1.43). “Minimal” meant metastases confined to spine, pelvic bones or nodes, not the CHAARTED low-volume definition. Interpretation: this subgroup result does not identify a population in which survival equivalence is established[^16].

### Why older pooled evidence looks more reassuring

- Magnan et al. included 15 trials / 6,856 patients; the OS analysis used 8 trials / 5,352 patients: HR 1.02 (95% CI 0.93–1.11). The pooled analysis met its noninferiority criterion; most studies had unclear/high risk of bias[^19].
- Interpretation: mixed recurrent/advanced populations and pre-ARPI regimens make this indirect evidence for current mCSPC treatment. The metastatic-only SWOG result and modern combination-treatment evidence remain central[^14][^17][^19].

### A-DREAM evidence maturity

- ASCO 2026 abstract 5004 reports the phase 2 primary objective was met; patient-reported outcomes and biomarker analyses were still in progress[^20].
- ClinicalTrials.gov results were posted 2026-08-31. The registry confirms the 41.0% primary rate, but OS, radiographic PFS and duration-off-treatment results are not posted[^21].
- Source discrepancy retained: the abstract gives an 80% CI of 33.5–48.9%; the registry gives 33.1–48.9%. The table uses the posted registry interval. No full peer-reviewed efficacy manuscript was located in this search[^20][^21].
- The registry primary endpoint uses testosterone ≥150 ng/dL; the abstract describes >150 ng/dL. This page uses the registry definition and reports the difference rather than silently merging the two. The registry description also contains an ng/mL unit typo; its endpoint title and protocol schema use ng/dL[^20][^21][^22].

### Modern observational evidence

- Talmor et al. reported a retrospective cohort of 69 selected deep responders with mHSPC or mCRPC who stopped ADT plus ARPI after ≥12 months without progression. Pooled median treatment-free survival was 35 months; the mHSPC subgroup median was not reached. These are single-cohort findings with no randomized continuous-treatment comparator; they support feasibility and cannot establish survival noninferiority. Only the published abstract was retrieved[^29].

<!-- .cross_trial -->
| Trial | Population | Intervention arm and total planned duration | Control arm and total planned duration | Key outcomes (both arms) | Key HR | Evidence status | Takeaway / interpretation |
|-------|------------|------------------|-------------|--------------------------|--------|-----------------|---|
| ARASENS NCT02799602 | mHSPC; 86.1% de novo; N=1306[^1] | Darolutamide 600 mg BID + ADT + docetaxel[^1] Docetaxel 6 q3-week cycles; darolutamide until symptomatic progression/new therapy/toxicity/withdrawal; ADT ongoing.[^1] | Placebo + ADT + docetaxel[^1] Same 6-cycle docetaxel and ongoing ADT; placebo follows study-drug stop rules.[^1] | OS: both-arm medians not in sources; grade 3–4 AE 66.1% vs 63.5%[^1] DOR not reported in retrieved main full text; this is not a response-selected trial.[^1] | OS HR 0.68 (95% CI 0.57–0.80)[^1] | Smith 2022 NEJM PMID 35179323[^1] | Supports upfront triplet intensification in chemotherapy-fit patients. It did not compare the triplet with a modern ADT + ARPI doublet.[^1] |
| ARANOTE | mHSPC; N=669 (2:1)[^5] | Darolutamide 600 mg BID + ADT[^5] Darolutamide until radiological progression/toxicity/new therapy/withdrawal; ongoing ADT; no fixed cap.[^5] | Placebo + ADT[^5] Placebo under same stopping rules with ongoing ADT.[^5] | rPFS medians not in sources; OS immature[^5] DOR not supplied in retrieved full text.[^5] | rPFS HR 0.54 (0.41–0.71); OS HR 0.81 (0.59–1.12)[^5] | Saad 2024 JCO PMID 39279580[^5] | Supports an ADT + darolutamide doublet. Do not rank ARPIs using cross-trial comparisons.[^5][^13] |
| PEACE-1 NCT01957436 | De novo mCSPC; N=1173 factorial; docetaxel subset n=355 per abi yes/no[^2] | ADT ± docetaxel 75 mg/m² q3wk + abi 1000 mg + pred 5 mg BID ± prostate RT[^2] Docetaxel 6 q3-week cycles; prostate RT when allocated 74 Gy/37 fractions. Exact abiraterone stopping rule not verified in accessed primary abstract/registry.[^37] | Same SOC without abi[^2] Same ADT/docetaxel/RT allocations without abiraterone.[^37] | Docetaxel pop grade ≥3 AE 63% vs 52%; medians not in PubMed abstract[^2] DOR unavailable in retrieved primary abstract.[^2] | Docetaxel subset rPFS HR 0.50 (99.9% CI 0.34–0.71); OS HR 0.75 (95.1% CI 0.59–0.95)[^2] | Fizazi 2022 Lancet PMID 35405085[^2] | Supports upfront abiraterone-containing triplet intensification in the studied setting. The comparator was not a modern ARPI doublet.[^2] |
| ARCHES NCT02677896 | mHSPC; N=1150[^8] | Enzalutamide 160 mg daily + ADT[^8] Enzalutamide until radiographic progression/toxicity/new therapy; ADT ongoing; no fixed course.[^8] | Placebo + ADT[^8] Placebo with same stopping rule and ongoing ADT.[^8] | Median rPFS NR vs 19.0 mo; 5-y OS 66% vs 53% (post hoc)[^8] DOR not supplied in retrieved main full text.[^8] | rPFS HR 0.39 (0.30–0.50); 5-y OS HR 0.70 (0.58–0.85), nominal p[^8] | Armstrong 2019 JCO PMID 31329516; 5-y Eur Urol PMID 41633900[^8] | Supports ADT + enzalutamide intensification. This is not a head-to-head comparison against another ARPI.[^8][^13] |
| ENZAMET | mHSPC; N=1125; early docetaxel allowed[^9] | Testosterone suppression + enzalutamide[^9] Enzalutamide until clinical progression/prohibitive toxicity; continuous background castration.[^38] | Testosterone suppression + NSAA[^9] Conventional NSAA until same stopping criteria with background castration.[^38] | 3-y OS 80% vs 72%; 8-y OS 50% vs 40%; median OS 7.9 vs 5.8 y[^9] DOR unavailable in retrieved primary abstract/registry.[^9][^38] | OS HR 0.67 (0.52–0.86) primary; 8-y OS HR 0.73 (0.63–0.86)[^9] | Davis 2019 NEJM PMID 31157964; 8-y Ann Oncol PMID 42607762[^9] | Supports enzalutamide intensification with ADT. Prioritize the stated comparator and docetaxel context when applying the result.[^9] |
| TITAN NCT02489318 | mCSPC; N=1052; high-volume 62.7%[^6] | Apalutamide 240 mg daily + ADT[^6] Apalutamide until progression/toxicity; ongoing ADT; no fixed cap.[^40] | Placebo + ADT[^6] Placebo until same criteria with ongoing ADT.[^40] | 24-mo rPFS 68.2% vs 47.5%; 24-mo OS 82.4% vs 73.5%[^6] DOR unavailable in accessed primary abstract/US label.[^6][^40] | rPFS HR 0.48 (0.39–0.60); OS HR 0.67 (0.51–0.89)[^6] | Chi 2019 NEJM PMID 31150574[^6] | Supports ADT + apalutamide intensification. No head-to-head superiority over other ARPI doublets is established here.[^6][^13] |
| LATITUDE | Newly diagnosed high-risk mCSPC; N=1199[^7] | ADT + abi 1000 mg + pred 5 mg daily[^7] Daily abiraterone/prednisone until progression/toxicity/withdrawal; ongoing ADT.[^39] | ADT + dual placebo[^7] Dual placebo under same stopping rule with ADT.[^39] | Median OS NR vs 34.7 mo; rPFS 33.0 vs 14.8 mo[^7] DOR unavailable in retrieved primary abstract/registry.[^7][^39] | OS HR 0.62 (0.51–0.76); rPFS HR 0.47 (0.39–0.55)[^7] | Fizazi 2017 NEJM PMID 28578607[^7] | Supports abiraterone/prednisone + ADT in the high-risk population studied. Preserve the trial risk definition.[^7] |
| CHAARTED NCT00309985 | mHSPC; N=790[^10] | ADT + docetaxel 75 mg/m² q3wk ×6[^10] Docetaxel total 6 q3-week cycles (18-week cycle plan); ADT continuous.[^10] | ADT alone[^10] Continuous ADT alone.[^10] | Median OS 57.6 vs 44.0 mo; TTP 20.2 vs 11.7 mo[^10] RECIST DOR not supplied in retrieved full text; time to progression is not DOR.[^10] | OS HR 0.61 (0.47–0.80)[^10] | Sweeney 2015 NEJM PMID 26244877[^10] | Supports finite upfront docetaxel intensification. Apply disease-volume context and distinguish this from modern triplet comparisons.[^10][^1][^2] |
| PSMAddition NCT04720157 | PSMA+ metastatic APMN/S; N=1144; 68% high-volume[^3] | 177Lu-PSMA-617 7.4 GBq q6wk ×≤6 + ADT + ARPI[^3] Radioligand 6 q6-week cycles; ARPI continuous per label + ADT, not stopped at completion of radioligand.[^42] | ADT + ARPI (crossover after rPD allowed)[^3] Continuous ARPI + ADT, per protocol/physician.[^42] | rPFS events 139/572 vs 172/572; median NR vs NR; dry mouth 46% vs 4%[^3] DOR unavailable in retrieved primary abstract/registry; not inferred from rPFS.[^3][^42] | rPFS HR 0.72 (0.58–0.90). OS HR not in Lancet abstract[^3] | Tagawa 2026 Lancet PMID 42561994; FDA 31 Jul 2026[^3] | A PSMA-selected intensification pathway. Prior radioligand exposure must inform later marrow and sequencing assessment.[^3] |
| AMPLITUDE NCT04497844 | HRR-altered mCSPC; N=696; BRCA 56%[^4] | Niraparib + AAP + ADT[^4] Daily niraparib/AAP until progression/toxicity; ongoing ADT; no fixed finite cap.[^41] | Placebo + AAP + ADT[^4] Placebo/AAP until progression/toxicity, with ADT.[^41] | BRCA rPFS NR vs 26 mo; grade 3–4 AE 75% vs 59%[^4] Responders: DOR HR 0.55 (95% CI 0.35–0.86), nominal P=.008; arm-specific medians not supplied in main text. Measurable-disease ORR 72% vs 74%.[^4] | BRCA rPFS HR 0.52 (0.37–0.72); ITT rPFS HR 0.63 (0.49–0.80); OS HR 0.79 (0.59–1.04) immature[^4] | Attard 2025 Nat Med PMID 41057655; FDA Akeega BRCA2 mCSPC 12 Dec 2025[^4] | Apply the US BRCA2-specific indication. Do not generalize the result to every non-BRCA2 HRR alteration.[^4] |
| CAPItello-281 NCT04493853 | Newly diagnosed PTEN-deficient mAPMN/S; N=1012[^12] | Capivasertib 400 mg BID 4 on/3 off + abi + pred + ADT[^12] Capivasertib + AAP until progression/death/withdrawal/toxicity; ongoing castration; no fixed cap.[^43] | Placebo + abi + pred + ADT[^12] Placebo + AAP with same stopping criteria and ongoing castration.[^43] | Median rPFS 33.2 vs 25.7 mo; OS immature at rPFS analysis[^12] DOR unavailable in retrieved primary report/label; rPFS is not a surrogate label for response duration.[^43] | rPFS HR 0.81 (0.66–0.98). OS not mature[^12] | FDA 12 Jun 2026; companion VENTANA PTEN (SP218) RxDx[^12] | Requires the authorized PTEN-deficiency assay context. Primary-analysis OS was immature. The ESMO 2026 update is summarized below and did not meet the alpha-controlled OS threshold.[^56] |
| TALAPRO-3 NCT04821622 | HRR gene-mutated mAPMN/S; N=599; mutation prospectively determined from tumor or ctDNA.[^58] | Talazoparib 0.5 mg + enzalutamide 160 mg once daily + continuous ADT, until progression or unacceptable toxicity.[^58] | Placebo + enzalutamide 160 mg once daily + continuous ADT, with the same progression/toxicity framework.[^58] | Median rPFS NR vs 45.8 mo; 3-y rPFS 77% vs 56%; 3-y OS 78% vs 72%, immature. Serious adverse events 42% vs 32%; grade ≥3 anemia 51% in the talazoparib arm. DOR was not reported in the primary abstract or FDA notice.[^58] | rPFS HR 0.48 (95% CI 0.36–0.65); OS HR 0.77 (0.56–1.04).[^58] | NEJM 2026 PMID 42223064; FDA approval 26 Oct 2026.[^58] | Supports FDA-approved HRR-selected intensification against an enzalutamide/ADT control. Do not infer mature OS benefit, equivalence across genes, or superiority over another active biomarker strategy.[^58] |

STAMPEDE abi (James 2017 NEJM PMID 28578639): mixed M0/M1 starting ADT; OS HR 0.63 (0.52–0.76); metastatic subgroup HR 0.61. Not a pure mHSPC-only table row[^11].
## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| Volume / risk (CHAARTED-style high vs low volume; LATITUDE-style high-risk) | Subclassifies disease burden and frames intensification discussion[^10][^7][^1][^2] | — | High-volume/high-risk chemo-fit patients prompt ADT + ARPI ± docetaxel discussion (ARASENS/PEACE-1)[^1][^2][^10]. | Triplet trials were not compared with every modern doublet; volume alone does not mandate a specific ARPI[^1][^2][^13]. |
| BRCA2 / HRR | BRCA2 selects labeled Akeega (niraparib + abiraterone) + ADT; the separate TALAPRO-3/FDA indication covers a specified 12-gene HRR list for talazoparib + enzalutamide.[^4][^58] | Gene-level benefit and comparative sequencing across biomarker strategies remain unresolved.[^4][^58] | Use germline + somatic NGS and the authorized test matched to the intended regimen.[^4][^58] | Do not treat every HRR alteration as biologically or clinically equivalent; neither program provides a head-to-head comparison against the other.[^4][^58] |
| PSMA PET | Staging and 177Lu-PSMA-617 eligibility with an approved tracer[^3] | Expanding radioligand use in mHSPC (PSMAddition)[^3] | PSMA-positive candidates may add 177Lu-PSMA-617 to ADT + ARPI per label[^3]. | Does not replace castration assessment or conventional progression evaluation when clinically indicated[^3][^14]. |
| MSI / TMB | Later-line consideration after progression to CRPC[^13] | Expanding tumor-agnostic immunotherapy use[^13] | Does not select first-line mHSPC intensification on this page[^13]. | Not an mHSPC treatment selector in the source pack[^13]. |
| Testosterone / PSA kinetics | Confirm castration on ADT; track response[^13][^14] | — | Document castrate testosterone; use PSA kinetics with imaging for response and progression assessment[^13][^14]. | PSA alone does not replace radiographic progression criteria[^13][^14]. |
| PTEN IHC (VENTANA PTEN SP218) | Companion diagnostic for capivasertib + abiraterone in newly diagnosed PTEN-deficient disease[^12] | — | ≥90% viable malignant cells with no specific cytoplasmic staining defines deficiency for the labeled combination (FDA 12 Jun 2026); Updated OS numerically favors intensification but did not meet the alpha-controlled significance threshold — shared decision[^56]. | Do not extend to PTEN-unselected disease[^12]. |

## Upcoming research

### PEACE-1 long-term survival (ESMO 2026)

| Trial and population | Intervention, comparator and total duration | Outcomes | Takeaway / interpretation |
|---|---|---|---|
| PEACE-1 factorial phase III trial, N=1,173 de novo mCSPC. Median follow-up 7.7 years. ADT/docetaxel subgroup N=710.[^57] | Abiraterone/prednisone added to SOC versus SOC without abiraterone, with factorial prostate-RT allocation. Docetaxel was 6 cycles every 3 weeks. Exact abiraterone stop rule was not provided in the accessed update.[^57][^37] | Overall abiraterone comparison OS HR 0.75 (95% CI 0.65–0.87). In ADT/docetaxel recipients, triplet versus ADT/docetaxel median OS 6.2 versus 4.4 years, HR 0.68 (0.56–0.82). Eight-year OS 40.3% versus 27.1%. DOR not reported in this survival update.[^57] | Confirms durable triplet benefit against ADT/docetaxel, not against ADT/ARPI. Low-volume OS HR 0.74 (0.52–1.05) remains imprecise. No volume interaction (P=0.56) does not independently prove a low-volume survival benefit.[^57] |

See [Conference Highlights](../../conference-highlights.html#peace-1-long-term) for the meeting digest.


### CAPItello-281 updated survival (ESMO 2026)

| Trial and population | Intervention, comparator and total duration | Outcomes | Takeaway / interpretation |
|---|---|---|---|
| CAPItello-281, N=1,012. De novo mHSPC with ≥90% PTEN-negative viable malignant cells by IHC.[^56] | Capivasertib + abiraterone/prednisone + ADT versus placebo + abiraterone/prednisone + ADT. Treatment remains progression/toxicity driven, without a fixed cap.[^56][^43] | At 41.6% OS maturity, median OS 57.4 versus 46.5 months, HR 0.82 (95% CI 0.68–0.99), P=0.044. Updated rPFS 35.5 versus 26.0 months, HR 0.83 (0.70–0.99). DOR not reported in this update.[^56] | Ad hoc descriptive analysis. OS did not meet its alpha-controlled significance threshold despite the CI excluding 1. Updated rPFS P=0.033 is nominal. Do not call this definitive OS benefit.[^56] |

See [Conference Highlights](../../conference-highlights.html#capitello-281-os) for the meeting digest.


### Modern treatment-interruption trials

| Program | Strategy and key question | Status checked 2026-10-05 |
|---|---|---|
| LIBERTAS — NCT05884398 | Apalutamide continues while ADT is intermittent versus continuous; co-primary outcomes are 18-month radiographic PFS and hot-flash score[^24]. | Active, not recruiting; no registry results. Estimated primary completion 2026-10-12, not a guaranteed readout date. ASCO 2026 data retrieved here describe induction PSA response, not randomized interruption efficacy[^24][^26]. |
| EORTC 2238 DE-ESCALATE — NCT05974774 | Intermittent versus continuous ADT plus ARPI after a deep response; co-primary objectives include OS noninferiority and avoiding restart for 1 year[^25]. | Recruiting in the latest registry record; no results posted[^25]. |

Field direction: intensification beyond ADT/ARPI now includes radioligand (PSMAddition), PARP (AMPLITUDE), and AKT (CAPItello-281) pathways in selected mHSPC; mature OS and oligometastatic local therapy still shape uptake[^3][^4][^12][^2].

| Program | Why it may change care | Evidence status |
|---|---|---|
| CAPItello-281, PSMAddition, AMPLITUDE mature OS | Confirms durability of AKT, radioligand, and PARP intensification beyond currently reported endpoints[^12][^3][^4]. | Peer-reviewed primary reports exist; longer OS follow-up ongoing / pending maturity[^12][^3][^4]. |
| TALAPRO-3 | Phase III result, FDA indication and Pfizer-hosted US PI revised 10/2026 are available for HRR gene-mutated mAPMN/S disease.[^58] | rPFS improved versus placebo + enzalutamide; OS remains immature. Prescribing details are reconciled; confirm the current FDA-authorized device record at prescribing.[^58] |
| Prostate radiotherapy / metastasis-directed therapy in oligometastatic HSPC | PEACE-1 radiotherapy coprimary not fully extracted here; local therapy remains a practice question[^2]. | Peer-reviewed PEACE-1 systemic data; RT coprimary incomplete in this pack[^2]. |

## Guideline references

- [EAU Prostate Cancer — treatment, §§6.6.4.b and 6.6.5](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment): continuous ADT-based combination treatment is the standard; intermittent metastatic survival equivalence remains unresolved[^14].
- [AUA/SUO 2026 amendment, Part I](https://www.auajournals.org/doi/10.1097/JU.0000000000005220): generally advises against intermittent ADT in mHSPC; its evidence search ended 2025-08-26 and therefore predates A-DREAM 2026[^28].
- [ASCO initial management guideline, 2021](https://ascopubs.org/doi/10.1200/JCO.20.03256): separates M0 recurrent disease from the inconclusive metastatic SWOG evidence; historical guidance, preceding A-DREAM 2026[^17].
- [NCCN Prostate Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1459)
- [EAU Prostate Cancer guideline](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment)
- [ASCO guideline portal](https://www.asco.org/practice-patients/guidelines)

## Sources

1. [Smith et al. (2022). ARASENS. *New England Journal of Medicine*. PMID: 35179323](https://pubmed.ncbi.nlm.nih.gov/35179323/)
2. [Fizazi et al. (2022). PEACE-1. *Lancet*. PMID: 35405085](https://pubmed.ncbi.nlm.nih.gov/35405085/)
3. [Tagawa et al. (2026). PSMAddition. *Lancet*. PMID: 42561994](https://pubmed.ncbi.nlm.nih.gov/42561994/)
4. [Attard et al. (2025). AMPLITUDE. *Nature Medicine*. PMID: 41057655](https://pubmed.ncbi.nlm.nih.gov/41057655/)
5. [Saad et al. (2024). ARANOTE. *Journal of Clinical Oncology*. PMID: 39279580](https://pubmed.ncbi.nlm.nih.gov/39279580/)
6. [Chi et al. (2019). TITAN. *New England Journal of Medicine*. PMID: 31150574](https://pubmed.ncbi.nlm.nih.gov/31150574/)
7. [Fizazi et al. (2017). LATITUDE. *New England Journal of Medicine*. PMID: 28578607](https://pubmed.ncbi.nlm.nih.gov/28578607/)
8. [Armstrong et al. (2019). ARCHES. *Journal of Clinical Oncology*. PMID: 31329516](https://pubmed.ncbi.nlm.nih.gov/31329516/)
9. [Davis et al. (2019). ENZAMET. *New England Journal of Medicine*. PMID: 31157964](https://pubmed.ncbi.nlm.nih.gov/31157964/)
10. [Sweeney et al. (2015). CHAARTED. *New England Journal of Medicine*. PMID: 26244877](https://pubmed.ncbi.nlm.nih.gov/26244877/)
11. [James et al. (2017). STAMPEDE abiraterone. *New England Journal of Medicine*. PMID: 28578639](https://pubmed.ncbi.nlm.nih.gov/28578639/)
12. CAPItello-281; FDA approval of capivasertib with abiraterone for PTEN-deficient mAPMN/S (12 Jun 2026).
13. [NCCN Prostate Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1459)
14. [EAU Prostate Cancer guideline, 2026. Full treatment chapter retrieved 2026-10-05; §§6.6.4.b and 6.6.5 support the intermittent-ADT and continuous-combination statements.](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment)
15. [ASCO guideline portal](https://www.asco.org/practice-patients/guidelines)
16. [Hussain et al. (2013). SWOG 9346. *NEJM*. DOI: 10.1056/NEJMoa1212299; PMID: 23550669. PMC3682658 full text retrieved through NCBI BioC; Methods: Treatment Plan/Statistical Analysis; Results: Patients, Survival and Quality of Life; Figures 2–3 and Table 2.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3682658/)
17. [Virgo et al. (2021). Initial management of noncastrate advanced, recurrent, or metastatic prostate cancer: ASCO guideline update. *JCO*. DOI: 10.1200/JCO.20.03256; PMID: 33497248. Historical guideline; PubMed abstract Recommendations and publisher-indexed intermittent-ADT discussion retrieved, not a newly verified complete guideline.](https://ascopubs.org/doi/10.1200/JCO.20.03256)
18. [Crook et al. (2012). PR.7. *NEJM*. DOI: 10.1056/NEJMoa1201546; PMID: 22931259. PMC3521033 full text retrieved through NCBI BioC; Methods: Eligibility Criteria/Treatment Schema; Results: Overall Survival.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3521033/)
19. [Magnan et al. (2015). Intermittent versus continuous ADT: systematic review and meta-analysis. *JAMA Oncology*. DOI: 10.1001/jamaoncol.2015.2895; PMID: 26378418. PubMed abstract only: Data Synthesis, Results and Conclusions; full manuscript not retrieved.](https://pubmed.ncbi.nlm.nih.gov/26378418/)
20. [Choudhury et al. (2026). A-DREAM / Alliance A032101. *JCO* 44(suppl), abstract 5004. DOI: 10.1200/JCO.2026.44.16_suppl.5004. Conference abstract, not a full efficacy manuscript; abstract cutoff 2026-05-12. Methods, Results and Conclusions retrieved from publisher-indexed PDF text; direct publisher/PDF access returned 403.](https://ascopubs.org/doi/10.1200/JCO.2026.44.16_suppl.5004)
21. [A-DREAM — NCT05241860. ClinicalTrials.gov: Eligibility; Results → Outcome measures. Results first posted 2026-08-31; record last updated 2026-09-24. Retrieved via API 2026-10-05.](https://clinicaltrials.gov/study/NCT05241860?tab=results)
22. [Alliance A032101 protocol/SAP, update 3, 2025-08-19. Full public registry protocol retrieved: schema p5; §3.2 eligibility; §5 calendar pp19–20; §7 restart and §11.1 imaging. Printed page numbers.](https://cdn.clinicaltrials.gov/large-docs/60/NCT05241860/Prot_SAP_000.pdf)
23. [Tang et al. (2023). EXTEND intermittent-hormone basket. *JAMA Oncology*. DOI: 10.1001/jamaoncol.2023.0161; PMID: 37022702. PubMed abstract: Design/Interventions/Results. PMC full text attempted but unavailable (recaptcha; BioC no result; author-repository PDF 403).](https://pubmed.ncbi.nlm.nih.gov/37022702/)
24. [LIBERTAS — NCT05884398. ClinicalTrials.gov: arms, endpoints and status; last updated 2026-09-25. Retrieved via API 2026-10-05.](https://clinicaltrials.gov/study/NCT05884398)
25. [EORTC 2238 DE-ESCALATE — NCT05974774. ClinicalTrials.gov: arms, eligibility, endpoints and status; latest update 2025-09-19. Retrieved via API 2026-10-05.](https://clinicaltrials.gov/study/NCT05974774)
26. [Gomes et al. (2026). LIBERTAS Latin American subgroup induction PSA responses. *JCO* 44(suppl), abstract 5021. DOI: 10.1200/JCO.2026.44.16_suppl.5021. Publisher-indexed conference abstract Methods/Results; induction outcomes rather than randomized interruption efficacy. Full efficacy manuscript not retrieved.](https://ascopubs.org/doi/10.1200/JCO.2026.44.16_suppl.5021)
27. [Azad et al. (2026). LIBERTAS initial-treatment hot flashes and sleep metrics. ASCO GU poster, Figure 1 and footnote c: study design and ADT restart rules. Sponsor-hosted conference material.](https://www.jnjmedicalconnect.com/media/attestation/congresses/oncology/2026/asco-gu/impact-of-baseline-hot-flashes-on-sleep-metrics-during-initial-treatment-in-libe.pdf)
28. [Scarpato et al. (2026). AUA/SUO Advanced Prostate Cancer Guideline Amendment, Part I. *Journal of Urology*. DOI: 10.1097/JU.0000000000005220; PMID: 42462144. PubMed identity/abstract verified; publisher-indexed Therapeutic Decision-Making in mHSPC discussion retrieved. Direct publisher access returned 403; evidence-search end 2025-08-26.](https://www.auajournals.org/doi/10.1097/JU.0000000000005220)
29. [Talmor et al. (2026). De-Escalation Therapy in Metastatic Prostate Cancer: A Retrospective Study on Intermittent ADT and ARPI Combination Treatment. *Clinical Genitourinary Cancer* 24, 102639. DOI: 10.1016/j.clgc.2026.102639; PMID: 42680612. PubMed abstract only: Patients, Methods and Results; publisher full text inaccessible.](https://pubmed.ncbi.nlm.nih.gov/42680612/)
30. [Germline and Somatic Genomic Testing for Metastatic Prostate Cancer: ASCO Guideline. (2025). PMID 39787437](https://pubmed.ncbi.nlm.nih.gov/39787437/); [DOI 10.1200/jco-24-02608](https://doi.org/10.1200/jco-24-02608). Abstract Recommendations: both germline and somatic panels; repeat testing and prognostic-only boundary; guideline-abstract; publisher full text unavailable, retrieved 2026-10-19.
31. [FDA authorized companion diagnostic devices, 2026](https://www.fda.gov/medical-devices/in-vitro-diagnostics/list-fda-authorized-companion-diagnostic-devices-in-vitro-and-imaging-tools). Prostate rows: FoundationOne CDx/Liquid CDx, BRACAnalysis CDx and VENTANA PTEN SP218; exact drug/specimen/gene mapping; regulatory device table, retrieved 2026-10-19.
32. [Tumor transcriptome-wide expression classifiers predict treatment sensitivity in advanced prostate cancers. (2025). PMID 40865526](https://pubmed.ncbi.nlm.nih.gov/40865526/); [DOI 10.1016/j.cell.2025.07.042](https://doi.org/10.1016/j.cell.2025.07.042). Abstract: prespecified Decipher/docetaxel interaction in metastatic STAMPEDE samples; abstract-only; publisher full text unavailable, retrieved 2026-10-19.
33. [Artera mHSPC commercial availability, 4 June 2026](https://artera.ai/news/artera-expands-its-validated-multimodal-ai-platform-to-metastatic-hormone-sensitive-prostate-cancer-mhspc). Five-year PCSM estimate on ADT+ARPI; clinical availability; manufacturer announcement; product scope only, retrieved 2026-10-19.
34. [External validation of a digital pathology-based multimodal artificial intelligence-derived prognostic model in patients with advanced prostate cancer starting long-term androgen deprivation therapy: a post-hoc ancillary biomarker study of four phase 3 randomised controlled trials of the STAMPEDE platform protocol. (2025). PMID 40467357](https://pubmed.ncbi.nlm.nih.gov/40467357/); [DOI 10.1016/j.landig.2025.100885](https://doi.org/10.1016/j.landig.2025.100885). Abstract Methods/Findings: mixed M0/M1 STAMPEDE prognostic validation; abstract-only; publisher full text unavailable, retrieved 2026-10-19.
35. [Development and Validation of a Computational Histology Artificial Intelligence-Powered Biomarker in Metastatic Hormone-Sensitive Prostate Cancer on Randomized Phase III Trials. (2026). PMID 42418739](https://pubmed.ncbi.nlm.nih.gov/42418739/); [DOI 10.1200/po-26-00321](https://doi.org/10.1200/po-26-00321); [PMC full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13374649/). Methods nonrandomized docetaxel allocation; Results; Discussion limitations; full-text, retrieved 2026-10-19.

36. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3 p21; §§6.3.6.a p98, 6.4.2 p101, 6.6 pp120–129, 6.7.1/6.7.4 pp130–131, 6.7.9 p140 (printed pages); official full guideline PDF; chapter webpage unavailable; retrieved 2026-10-21.

37. [ClinicalTrials.gov NCT01957436](https://clinicaltrials.gov/study/NCT01957436?tab=results). Arms/interventions: docetaxel six 3-week cycles; prostate RT 74 Gy/37 fractions; primary trial registry, retrieved through API; retrieved 2026-10-21.

38. [ClinicalTrials.gov NCT02446405](https://clinicaltrials.gov/study/NCT02446405?tab=results). Arms/interventions: enzalutamide or conventional NSAA until clinical progression/prohibitive toxicity, with background castration; primary trial registry, retrieved through API; retrieved 2026-10-21.

39. [ClinicalTrials.gov NCT01715285](https://clinicaltrials.gov/study/NCT01715285?tab=results). Arms/interventions: daily abiraterone/prednisone or matching placebos until progression/toxicity/withdrawal; primary trial registry, retrieved through API; retrieved 2026-10-21.

40. [ERLEADA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d1cda4f7-cb33-46ea-b9ac-431f6452b1a5). Clinical Studies TITAN: apalutamide/placebo until progression or unacceptable toxicity with ongoing ADT; regulatory label full text; retrieved 2026-10-21.

41. [AKEEGA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8245a990-3268-4613-b5c5-9537858a1eb9). §§2 and 14.1 AMPLITUDE: daily combination duration, ongoing GnRH or prior orchiectomy; regulatory label full text; retrieved 2026-10-21.

42. [ClinicalTrials.gov NCT04720157](https://clinicaltrials.gov/study/NCT04720157?tab=results). Arms/interventions: six 6-week radioligand cycles; ARDT continuous per label, ADT per physician; primary trial registry, retrieved through API; retrieved 2026-10-21.

43. [TRUQAP US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d698c106-2322-401e-b738-cbd83c843ecf). §14.2 CAPItello-281: correct NCT04493853, both arms until progression/death/withdrawal/toxicity; regulatory label full text; retrieved 2026-10-21.

44. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3; §§5.3.3–5.3.4, 5.8.5, 6.3, 6.4.2–6.4.7, 6.6, 6.7.1–6.7.9, 7.4.3–7.4.5; exact setting-specific passages read from full PDF; primary full text; retrieved/read 2026-10-21.
45. [AKEEGA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8245a990-3268-4613-b5c5-9537858a1eb9). §§1–2, 5.1–5.6, 7–8; BRCA2 mCSPC versus BRCA mCRPC, prednisone dose and CBC/BP/LFT schedule; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
46. [TRUQAP US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d698c106-2322-401e-b738-cbd83c843ecf). §§1.2, 2.1–2.6, 5.1–5.3, 7–8, 14.2; PTEN-deficient prostate indication, schedule, glucose monitoring and holds; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
47. [ORGOVYX US prescribing information](https://www.orgovyx.com/content/pdfs/orgovyx-prescribing-information.pdf). §§1–2, 5, 7, 12.3; oral ADT dosing, interruption, interactions and QT monitoring; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
48. [XTANDI US prescribing information](https://www.astellas.us/docs/us/12A005-ENZ-WPI.pdf). §§1–2, 5, 7–8; CRPC/mCSPC/BCR dose, interactions, organ function and safety; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
49. [ERLEADA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d1cda4f7-cb33-46ea-b9ac-431f6452b1a5). §§1–2, 5, 7–8; 2026 severe-hepatic dose, rash/ILD/seizure holds; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
50. [NUBEQA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1a7cb212-56e4-4b9d-a73d-bfee7fe4735e). §§1–2, 5, 7–8; nmCRPC/mCSPC with or without docetaxel, organ adjustments/interactions; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
51. [ZYTIGA US prescribing information](https://www.janssenlabels.com/package-insert/product-monograph/prescribing-information/ZYTIGA-pi.pdf). §§1–2, 5.1–5.4, 7–8; indication-specific prednisone, fasting, liver modifications and monitoring; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
52. [TAXOTERE US prescribing information](https://products.sanofi.us/taxotere/taxotere.html). §§1.3, 2.3, 2.6–2.7, 5.1–5.5, 7; CRPC dose, premedication, liver/count restrictions; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
53. [PLUVICTO US prescribing information](https://www.novartis.com/us-en/sites/novartis_us/files/pluvicto.pdf). §§1–2, 5, 8, 17; 2026 mAPMN/S and mAPMR indications, PSMA selection, six doses and marrow/renal holds; US regulatory prescribing information, full text; retrieved/read 2026-10-21.

54. [LUPRON DEPOT US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cbc8f94e-7330-4465-05ad-16d64493a5dd). §§1, 2.2, 5.1–5.4; advanced prostate indication, 22.5-mg IM 12-week formulation, flare and metabolic/QT precautions; retrieved/read 2026-10-21.
55. [FIRMAGON US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b). §§1–2, 5, 8.6–8.7; 240-mg loading/80-mg maintenance SC, QT and renal/hepatic cautions; retrieved/read 2026-10-21.

56. [CAPItello-281 updated survival (ESMO 2026), LBA56.](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/LBA56.html.pdf) Primary conference abstract. Abstract Methods and Results, Table LBA56 and its asterisk/dagger statistical footnotes. Journal abstract Methods and Results independently cross-checked via PubMed XML. Retrieved/read 2026-10-27. [Concurrent Annals of Oncology survival update, PMID 42918424](https://pubmed.ncbi.nlm.nih.gov/42918424/), primary abstract retrieved/read via PubMed XML. Publisher full text not retrieved.

57. [PEACE-1 long-term survival (ESMO 2026), 2215O.](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/2215O.html.pdf) Primary conference abstract. Original abstract Background and Methods for factorial design and total N. Results for follow-up, overall comparison, docetaxel subgroup N, OS medians/rates and low-volume interaction. Retrieved/read 2026-10-27.Original 2026 conference abstract read. A concurrent full long-term journal report was not located in the targeted search. Existing regimen-duration source retained.

58. [Agarwal et al. (2026). PARP and androgen-signaling inhibition plus ADT in metastatic prostate cancer (TALAPRO-3). *New England Journal of Medicine*. DOI: 10.1056/NEJMoa2604126; PMID: 42223064.](https://pubmed.ncbi.nlm.nih.gov/42223064/) Primary abstract Methods/Results retrieved 2026-10-28. [FDA approval notice, October 26, 2026](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-talazoparib-enzalutamide-metastatic-androgen-pathway-modulation-naive-or-sensitive), indication, companion diagnostics, efficacy/safety and recommended dosage retrieved 2026-10-28. [TALZENNA US prescribing information, revised 10/2026](https://labeling.pfizer.com/ShowLabeling.aspx?id=11046), §§1.2, 2.1, 2.3, 2.5–2.7, 5.1–5.2 and 8.7; manufacturer-hosted current US PI retrieved/read 2026-10-28. Drugs@FDA and DailyMed lagged this revision at retrieval; confirm the current FDA-authorized device record at prescribing.

## Changelog

- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and merged the duplicate sequencing section without changing clinical text. After round-1 independent review, restructured the triplet decision by partner with label status for both triplets, and shortened doublet and capivasertib labels. Independent review pending.
- 2026-10-28: Replaced the stale TALAPRO-3 pending-readout entry with the primary phase III result, October 26 FDA indication and revised 10/2026 US PI; added exact comparator, duration, HRR-test boundary, dose reductions, renal doses, CBC/hold thresholds, immature-OS limitation, safety and paired counseling. Current FDA-authorized device records still require confirmation at prescribing.

- 2026-10-27: Added PEACE-1 long-term survival with conference maturity, endpoint/duration distinctions and paired counseling. This scoped addition does not re-review unchanged claims.

- 2026-10-27: Added CAPItello-281 updated survival with conference maturity, endpoint/duration distinctions and paired counseling. This scoped addition does not re-review unchanged claims.

- 2026-10-26: Removed generated outcome figures at the owner’s request. Numerical evidence and source citations remain in tables. Presentation-only change, clinical review dates unchanged.
- 2026-10-21: Reorganized into diagnostic, staging, workup and commercial-test sections; added setting-specific prescribing, regulatory boundaries, monitoring/holds and paired counseling. Newly added practical material source-checked; independent specialist/editor review required before publication. Unchanged legacy claims retain their previous audit scope.
- 2026-10-21: Added disease-state definition/reference scope and reviewed Landmark evidence planned treatment duration, stopping rules and DOR applicability; added verified responder-subset outcomes where available, with explicit source-access limits. Existing efficacy and toxicity estimates were not otherwise re-audited. Corrected CAPItello-281 registry ID to NCT04493853 from the verified US label.
- 2026-10-05: Applied dot’s primary-source citation standard before this revision. Corrected SWOG coprimary endpoint/regimen and early-rise restart rule, PR.7 eligibility/regimen, exact QoL timing, and A-DREAM source-definition discrepancies. Added AUA/SUO 2026 and modern observational evidence with access/population limitations; added citations to interruption counseling. Claim-to-source ledger saved separately. Other mHSPC content remains outside this citation audit.
- 2026-10-05: Added intermittent-therapy decision table, trial-specific interruption/monitoring, SWOG/PR.7/A-DREAM/EXTEND evidence, pooled-evidence limitations and modern trial status. Added source-recreated SWOG interval figure and matched counseling. A-DREAM conference and posted-registry findings distinguished from randomized survival evidence. Other existing mHSPC sections were not re-audited.
- 2026-09-22: Explicit Setting×PSA×Imaging surveillance table; expanded Biomarkers to five-column clinic/emerging format (volume/risk, BRCA/HRR, PSMA, MSI/TMB, testosterone/PSA kinetics).
- 2026-09-22: Renamed Upcoming trial results to Upcoming research; reframed for ongoing trials and field direction.
- 2026-09-22: Named comparator arms in paired dotphrase counseling for efficacy/toxicity rates.
- 2026-09-22: Added line-level source superscripts ([^n]) linked to numbered Sources.
- 2026-09-22: Added Surveillance and treatment de-escalation section; strengthened quantified benefit counseling in dotphrase.
- 2026-09-21: Added pivotal named monitoring rates for each listed ARPI, taxane, radioligand, PARP, and AKT-pathway regimen.
- 2026-09-21: Added mHSPC sequencing and regimen-level on-treatment monitoring, including ADT/ARPI, taxane, radioligand, PARP, and AKT-pathway monitoring.
- 2026-09-21: Removed Bottom line; added a compact Guidelines table and disease → setting page framing. No treatment recommendations or trial statistics changed.
- 2026-09-21: added FDA-approved capivasertib + abi for PTEN-deficient mAPMN/S (CAPItello-281; FDA 12 Jun 2026) — was listed under upcoming trial results / “FDA not retrieved” on prior pass; PTEN companion diagnostic and toxicity content updated.
- 2026-09-21: Renamed the prospective-evidence section to Upcoming trial results.
- 2026-09-14: expanded from qualitative stub to landscape table with both-arm outcomes from named-trial PubMed abstracts and FDA snippets; Pluvicto HSPC and Akeega BRCA2 mCSPC added
- 2026-09-14: initial living brief (qualitative SOC; numbers deferred to primary sources)
- 2026-10-19: Expanded setting-specific commercial testing, indications, evidence boundaries and paired counseling.


- 2026-10-21: Independent review clarified hematologic threshold units and ENZAMET memory-impairment toxicity grade.

- 2026-10-21: Independent review distinguished EAU follow-up guidance from an unverified fixed imaging interval.

- 2026-10-21: Reconciled surveillance citations and paired counseling with the EAU source and current radioligand label.

- 2026-10-21: Independent journal-editor review consolidated repeated prose and paired counseling while retaining setting-specific guidance, source limits and prescribing details.

- 2026-10-21: Removed obsolete ADT-product wording after adding named prescribing examples.

- 2026-10-26: Reorganized landmark tables with explicit takeaway/interpretation columns. Existing clinical review scope and source-access limits retained.
