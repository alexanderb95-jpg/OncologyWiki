# Prostate → mCRPC

Last reviewed: 2026-10-26
Next review: 2027-01-24
Owner: GU clinic
Purpose: Disease → setting page for metastatic castration-resistant prostate cancer
Status: expanded clinical reference; prescribing and source-review scope recorded in the audit

Review scope: 2026-12-14: treatment-selection algorithm and merged sequencing section independently reviewed by a disease specialist and a journal editor; pembrolizumab TMB-high threshold corrected to ≥13 mut/Mb per the current label. Earlier scope: 2026-10-26 SWITCH, Fenioux and Khalaf sequencing additions; explicit landmark takeaways; NCCN v1.2027 steroid-switch subsection reference check only. Earlier scope retained. 2026-10-21 new diagnosis/staging/workup organization, commercial-test decision context, prescribing and monitoring additions; prior clinical text retained with its existing source-specific limitations. Independent review status is recorded separately; no blanket recertification of legacy outcomes.

## Diagnosis

### Disease-state definition

Distant metastatic prostate cancer with biochemical and/or radiographic progression despite castrate testosterone (<50 ng/dL). Symptoms alone do not establish CRPC without investigation; metastatic disease must be documented.[^24]
- Document de novo vs recurrent HSPC, volume, visceral disease, and the full prior-therapy list (ARPI, docetaxel in HSPC vs CRPC, RLT, PARP). Prior HSPC Pluvicto (PSMAddition) changes marrow/eligibility counseling[^10][^11].
- Fitness for taxane, marrow reserve (for RLT or chemo), renal function, dental status, and whether visceral or bulky nodal disease excludes Ra-223[^9][^4].

## Staging and risk classification

EAU CRPC requires testosterone <50 ng/dL plus biochemical progression (three PSA rises ≥1 week apart, two 50% rises above nadir, PSA >2 ng/mL), radiologic progression or unequivocal clinical progression. Symptoms alone require investigation. Record conventional M0 versus M1 separately from PSMA PET findings.[^36]

## Workup

| Assessment | Purpose | Decision consequence |
|---|---|---|
| Testosterone and treatment history[^36] | Confirm castrate testosterone and adherence; list all prior ARPIs, taxanes, PARP inhibitors and radioligands with response and toxicity.[^36] | Correct inadequate castration and account for resistance/cumulative toxicity before changing treatment.[^36] |
| Imaging and phenotype[^36] | CT/MRI plus bone scan establish the conventional-imaging disease state; image symptoms regardless of PSA. Consider new lesion biopsy with low-PSA visceral/lytic progression.[^36] | Distinguish nmCRPC, mCRPC and neuroendocrine transformation; do not use PSA alone to exclude progression.[^36] |

Before ADT, assess cardiovascular/metabolic health, medications, fracture risk/DXA, sexual function and fertility priorities. Obtain PSA/testosterone, creatinine, liver tests, glucose/HbA1c and lipids; ECG before ADT, cardiology assessment for established cardiovascular disease.[^36]

## Commercial tests

| Test / intended use | Specimen, timing and evidence | Management impact / limitations |
|---|---|---|
| FoundationOne CDx / Liquid CDx; BRACAnalysis CDx | Tissue, plasma and germline specimens have different gene/drug authorizations; select the exact pairing, not only the platform name.[^23][^37] | Match gene, specimen and line to the intended PARP regimen. A negative plasma BRCA result may warrant tissue testing; germline-only testing misses somatic findings.[^39] |
| HRR panel for talazoparib + enzalutamide | Use the TALZENNA prostate gene list. FDA now identifies FoundationOne CDx and FoundationOne Liquid CDx as authorized companion diagnostics for the combination.[^38][^57] | Confirm exact alteration, specimen and current drug indication; do not import another PARP drug’s list or imply equal benefit across HRR genes.[^38][^57] |
| MSI/MMR and TMB | Tissue testing can identify tissue-agnostic treatment eligibility; use the exact drug-label criteria.[^36] | Risk classifiers such as Decipher/Artera do not replace predictive sequencing/MMR testing.[^36] |



### Commercial molecular testing before the next line

Confirm whether both germline and somatic panel testing have been completed and whether an earlier result was informative. After meaningful clinical change, a metastatic biopsy or ctDNA reassessment can be considered. The actionable question is the exact alteration and treatment indication, not simply whether a broad commercial panel was ordered.[^22]

Decipher, Artera, GPS and Prolaris expression/pathology risk estimates are not substitutes for actionable genomic testing. Clinical interpretation: use a result for therapy only when its treatment-predictive evidence and current label match the mCRPC setting; a generic favorable prognosis score does not select the next drug.[^22][^23]

See [Commercial tests — assay comparison and primary studies](../commercial-tests/evidence.md).

## Treatment selection and sequencing

```algorithm
title: Metastatic castration-resistant prostate cancer
Continue ADT; confirm castrate testosterone; trial at every point[^19]
  ? Prior therapy and biomarker
    - ARPI-naive
      Abiraterone + prednisone {COU-AA-302}[^7]
      Enzalutamide {PREVAIL}[^15]
    - First-line mCRPC with bone metastases
      Enzalutamide + radium-223 ×6 with bone-protecting agent {PEACE-3}[^4]
    - ARPI-naive, BRCA or label-listed HRR; not all-comer analyses
      ? FDA label match
        - BRCA-mutated
          Olaparib + abiraterone/prednisone {PROpel}[^16][^37]
          Niraparib/abiraterone + prednisone {MAGNITUDE}[^17][^45]
        - HRR gene on talazoparib label
          Talazoparib + enzalutamide {TALAPRO-2}[^18][^38]
    - After ARPI, taxane-naive
      ? PSMA status, disease burden, marrow reserve, fitness
        - PSMA-positive on approved PSMA PET, taxane deferral appropriate
          177Lu-PSMA-617 up to 6 doses; compared with ARPI switch {PSMAfore}[^11][^46]
        - Chemotherapy-fit
          Docetaxel 75 mg/m² q3w + prednisone, up to 10 cycles {TAX327}[^5][^43]
    - After ARPI + docetaxel
      ? PSMA status and CARD criteria
        - PSMA-positive
          177Lu-PSMA-617 up to 6 doses {VISION}[^1][^46]
        - Progression ≤12 months on ARPI (CARD-like)
          Cabazitaxel rather than ARPI switch {CARD}[^2][^44]
    - BRCA or label-eligible HRR, after ARPI
      Olaparib, label-qualifying HRR gene {PROfound}[^3][^37]
      Rucaparib, BRCA; ATM not interchangeable {TRITON3}[^13][^39]
    - Symptomatic bone-predominant, no visceral metastases
      Radium-223 ×6; not with abiraterone {ALSYMPCA}[^9][^47]
    - MSI-H/dMMR (tumor-agnostic criteria)
      Pembrolizumab[^19]
    - After standard options
      Trial or supportive care[^19]
? Selected, off label or not a default
  - Stable PSA progression on abiraterone/prednisone
    Steroid switch to dexamethasone (phase II, off label) {SWITCH}[^52]
  - Serial ARPI
    Abiraterone then enzalutamide; OS advantage not shown {Khalaf}[^53]
  - Cabozantinib + atezolizumab
    Not a default: PFS without OS gain[^19]
```

- Continue ADT in all patients[^19].
- ARPI-naive: abiraterone/prednisone or enzalutamide. If BRCA (and selected HRR per current FDA label) and ARPI-naive: PARP + ARPI combination — US labels are biomarker-restricted; do not use all-comer PROpel/TALAPRO-2 analyses as the indication[^6][^7][^8][^15][^16][^18].
- After prior ARPI: if PSMA+, Pluvicto (VISION post-taxane; PSMAfore taxane-naive vs ARPI switch). Fit chemo-naive: docetaxel (TAX327). After ARPI + docetaxel: Pluvicto (PSMA+) or cabazitaxel (CARD preferred over ARPI switch)[^1][^11][^5][^2].
- BRCA / selected HRR after ARPI: PARP monotherapy (PROfound olaparib; TRITON3 rucaparib — benefit concentrated in BRCA; ATM exploratory HR 0.95 in TRITON3)[^3][^13].
- Symptomatic bone-predominant, no visceral disease: radium-223 (ALSYMPCA). PEACE-3: enzalutamide + Ra-223 improved rPFS and OS vs enza alone; co-administer a bone-protecting agent. Do not pair Ra-223 with abiraterone (that combination was not in the retrieved ALSYMPCA or PEACE-3 sources)[^9][^4].
- MSI-H/dMMR: pembrolizumab (later-line, histology-agnostic) — prostate-specific RCT numbers not in this pack[^19].
- CONTACT-02 (cabozantinib + atezolizumab vs ARPI switch) improved PFS not OS — not a default OS-proven SOC[^19].
- Clinical trial and best supportive care at every decision point[^19].

### Sequencing across lines

| Prior therapy / disease branch | Next treatment order | Evidence boundary |
|---|---|---|
| All mCRPC | Continue ADT while selecting the next systemic treatment[^19]. | Confirm castrate testosterone and document every prior ARPI, taxane, PARP, and radioligand exposure[^19]. |
| ARPI-naive mCRPC | ARPI, or biomarker-restricted PARP plus ARPI when its FDA criteria are met[^6][^7][^8][^15][^16]. | Do not use all-comer PARP-combination analyses as an indication[^16][^18]. |
| After one ARPI, PSMA-positive and taxane-naive | Discuss 177Lu-PSMA-617 or docetaxel according to disease burden, marrow reserve, and fitness[^11][^5]. | PSMAfore compares radioligand therapy with an ARPI switch; it does not establish a sequence against docetaxel[^11]. |
| After ARPI plus docetaxel | 177Lu-PSMA-617 if PSMA-positive, or cabazitaxel rather than another ARPI switch when CARD criteria resemble the patient[^1][^2]. | CARD does not select cabazitaxel for every taxane-exposed patient; VISION required prior ARPI and taxane[^1][^2]. |
| BRCA or label-eligible HRR alteration after ARPI | PARP monotherapy[^3][^13]. | Benefit was concentrated in BRCA in TRITON3; ATM is not interchangeable with BRCA[^13]. |
| Symptomatic bone-predominant disease without visceral metastases | Radium-223; consider enzalutamide plus radium-223 only with the PEACE-3 bone-protecting strategy[^9][^4]. | Do not combine radium-223 with abiraterone on the basis of this page's source set[^9][^4]. |
| MSI-H/dMMR disease or later progression after standard options | Pembrolizumab when tumor-agnostic criteria are met, clinical trial, or supportive care[^19]. | Prostate-specific randomized efficacy data for pembrolizumab are not in this source pack[^19]. |

#### Steroid switch and sequential ARPIs

SWITCH studied continuing abiraterone while replacing prednisone with dexamethasone in 26 clinically stable men with PSA progression after ≥12 weeks of abiraterone/prednisone. Permitted imaging progression was limited to ≤3 new asymptomatic bone lesions, no new soft-tissue lesions and <40% target-lesion enlargement. Its single-arm activity supports a selected off-label discussion, not a proven survival benefit or a substitute for changing therapy in symptomatic or extensive progression. Exploratory plasma AR findings do not establish a validated selection assay.[^52]

Khalaf's randomized phase II trial favored abiraterone/prednisone → enzalutamide over the reverse sequence for time to second PSA progression. Second-line PSA30 responses were 26/73 (36%) with enzalutamide after abiraterone versus 3/75 (4%) with abiraterone after enzalutamide. Prior CYP17 inhibitors, enzalutamide and experimental AR inhibitors were excluded at enrollment. These results do not directly establish a preferred sequence after modern mHSPC ARPI exposure, and they did not demonstrate an OS advantage. For patients resembling CARD after docetaxel and progression within 12 months on an ARPI, use the randomized cabazitaxel-versus-alternate-ARPI evidence below rather than extrapolating a serial-ARPI strategy.[^53][^2]

## Approved drugs and regimens

| Regimen / status | Eligibility / role | Dose, route, administration | Planned duration / restrictions |
|---|---|---|---|
| Relugolix (oral ADT example) | FDA advanced-prostate indication; use as the castration backbone when ADT is indicated in this chapter.[^40] | 360 mg PO day 1, then 120 mg PO daily, with or without food. If interrupted >7 days, repeat loading dose. Avoid oral P-gp inhibitors; if unavoidable, give relugolix first and separate ≥6 hours. Avoid combined P-gp/strong CYP3A inducers; if unavoidable, increase relugolix to 240 mg/day while coadministered.[^40] | Duration follows the disease-setting plan below. Check adherence before interpreting testosterone escape; ESRD/dialysis and severe hepatic impairment lack established pharmacokinetic data.[^36][^40] |
| Enzalutamide[^41] | FDA CRPC and mCSPC; high-risk M0 BCR is a separate labeled setting.[^41] | 160 mg PO daily, with or without food. Continue GnRH therapy/prior orchiectomy in CRPC/mCSPC. Avoid strong CYP2C8 inhibitors (if unavoidable, 80 mg/day); strong CYP3A4 inducers and clinically critical CYP3A4/2C9/2C19 substrates need interaction review.[^41] | Until progression/unacceptable toxicity; BCR alone has the 36-week suspension option. No hepatic dose adjustment; severe renal impairment <30 mL/min not studied.[^41] |
| Abiraterone + prednisone[^42] | FDA mCRPC or metastatic high-risk CSPC; selected nonmetastatic use below is off-label.[^42] | Abiraterone 1,000 mg PO daily fasting (no food 2 hours before/1 hour after) + prednisone 5 mg twice daily; continue ADT. Avoid strong CYP3A4 inducers and review CYP2D6-sensitive medicines.[^42] | Until progression/toxicity in metastatic use. Child-Pugh B: 250 mg/day with intensified LFT checks; do not use Child-Pugh C. No renal dose adjustment.[^42] |
| Docetaxel + prednisone | FDA mCRPC; assess prior taxane exposure and fitness.[^43] | 75 mg/m² IV over 1 hour every 3 weeks + prednisone 5 mg PO twice daily.[^43] | TAX327 used up to 10 cycles; stop earlier for progression/toxicity. This trial cap is distinct from a universal label-mandated lifetime maximum.[^35][^43] |
| Cabazitaxel + prednisone | FDA mCRPC previously treated with docetaxel.[^44] | 20 mg/m² IV over 1 hour every 3 weeks + prednisone 10 mg PO daily; 25 mg/m² for selected patients. IV H1 blocker, dexamethasone 8 mg and H2 blocker ≥30 minutes before; antiemetic prophylaxis.[^44] | Until progression/toxicity; TROPIC capped 10 cycles. Primary G-CSF for high-risk features; consider for all 25-mg/m² recipients.[^26][^44] |
| Olaparib monotherapy | FDA qualifying germline/somatic HRR-mutated mCRPC after enzalutamide or abiraterone; gene/specimen-specific CDx.[^37] | 300 mg PO twice daily; CrCl 31–50: 200 mg twice daily. Avoid strong/moderate CYP3A inhibitors/inducers; if unavoidable inhibitor, use label reductions.[^37] | Until progression/toxicity; maintain ADT. Severe renal impairment ≤30 and severe hepatic impairment lack established dosing.[^37] |
| Olaparib + abiraterone/prednisone | FDA BRCA-mutated mCRPC; not an all-comer PROpel indication.[^37] | Olaparib 300 mg PO twice daily + abiraterone 1,000 mg PO daily + prednisone/prednisolone 5 mg PO twice daily; ADT continues.[^37] | Until progression/toxicity; apply separate component toxicity modifications.[^37] |
| Niraparib/abiraterone (AKEEGA) + prednisone | FDA BRCA-mutated mCRPC (BRCA1/2), selected by approved test.[^45] | 200 mg niraparib/1,000 mg abiraterone PO daily fasting + prednisone 10 mg daily; ADT continues.[^45] | Until progression/toxicity; avoid moderate/severe hepatic impairment. This prednisone dose differs from mCSPC.[^45] |
| Talazoparib + enzalutamide | FDA HRR gene-mutated mCRPC using the label’s gene list.[^38] | Talazoparib 0.5 mg PO daily + enzalutamide 160 mg PO daily. CrCl 30–59: talazoparib 0.35 mg; CrCl 15–29: 0.25 mg daily.[^38] | Until progression/toxicity; maintain ADT. Do not use the 1-mg breast-cancer talazoparib dose.[^38] |
| Rucaparib | FDA deleterious germline/somatic BRCA-mutated mCRPC after AR-directed therapy; prior taxane is no longer required by current indication.[^39] | 600 mg PO twice daily with/without food; reductions 500→400→300 mg twice daily.[^39] | Until progression/toxicity; maintain ADT. Plasma-negative BRCA result can require tissue testing.[^39] |
| Lutetium-177 vipivotide tetraxetan | FDA PSMA-positive resistant disease after ARPI; prior taxane or appropriate to delay taxane. Select with approved PSMA PET.[^46] | 7.4 GBq (200 mCi) IV every 6 weeks.[^46] | Up to 6 doses or earlier progression/toxicity; prior HSPC radioligand exposure requires separate reassessment, not automatic repeat six-dose eligibility.[^46] |
| Radium-223 | FDA CRPC with symptomatic bone metastases and no known visceral disease.[^47] | 55 kBq/kg IV every 4 weeks ×6; continue ADT.[^47] | 6 injections; no established benefit beyond 6. Do not combine with abiraterone/prednisone outside a trial; concurrent chemotherapy is not recommended.[^47] |
| Sipuleucel-T | FDA asymptomatic/minimally symptomatic mCRPC.[^48] | 3 autologous infusions approximately 2 weeks apart, each over 60 minutes, with preceding leukapheresis; acetaminophen + antihistamine about 30 minutes before.[^48] | 3-dose course; missed/expired product generally requires repeat leukapheresis. Monitor ≥30 minutes after each infusion.[^48] |
| Pembrolizumab — tissue-agnostic indication | Unresectable/metastatic MSI-H/dMMR or TMB-high ≥13 mut/Mb solid tumors as determined by an FDA-authorized test, after prior treatment with no satisfactory alternatives; use label-required testing.[^49][^59] | 200 mg IV every 3 weeks or 400 mg IV every 6 weeks.[^49] | Until progression/toxicity or up to 24 months. No dose reduction; immune toxicity requires grade/organ-specific holding or discontinuation.[^49] |
| Leuprolide depot — injectable ADT | FDA advanced-prostate indication; select the formulation and disease-specific ADT course.[^50][^36] | LUPRON DEPOT 22.5 mg IM every 12 weeks (one specified formulation); other depot strengths have different intervals and are not interchangeable by splitting doses.[^50] | Finite duration with local RT when selected; continuous castration in metastatic/CRPC care. Initial agonist flare can worsen pain, urinary obstruction or spinal disease; consider an antagonist when rapid suppression is needed and monitor closely.[^50][^36] |
| Degarelix — injectable ADT | FDA advanced-prostate indication; GnRH antagonist option when ADT is indicated.[^51] | 240 mg SC as two 120-mg abdominal injections initially, then 80 mg SC every 28 days, beginning day 28.[^51] | Follow the selected disease-state duration. Injection-site reactions and QT risk need counseling; caution if CrCl <50 mL/min. In hepatic impairment, monitor testosterone monthly until castration, then consider every other month.[^51] |

### Guideline-supported off-label / investigational branches

Taxane–platinum combinations for aggressive-variant disease are not a general FDA-approved mCRPC combination; use the [neuroendocrine/small-cell chapter](../neuroendocrine-small-cell/evidence.md). PEACE-3 enzalutamide/radium evidence does not erase the radium label’s combination limitations; discuss bone protection and regulatory status explicitly.[^4][^36][^47]

### Selected off-label steroid switch

SWITCH used abiraterone 1,000 mg PO daily plus dexamethasone 0.5 mg PO daily in continuous 28-day cycles, replacing prednisone rather than adding a second glucocorticoid. There was no fixed course. Biochemical progression could be observed while continuing treatment until radiographic or clinical progression. This is a phase II regimen, not the FDA-labeled prednisone combination. Apply the eligibility limits above and reassess clinical benefit and tolerability.[^52][^42]

## Counseling, toxicity, and monitoring

| Treatment | Baseline / scheduled checks | Counseling and action |
|---|---|---|
| ADT[^36] | PSA/testosterone, creatinine, liver/metabolic tests every 3–6 months; baseline glucose/HbA1c, lipids, ECG and DXA. Review cardiovascular disease, falls, mood, fatigue and sexual function. DXA at least every 2 years if no bone-protective drug.[^36] | Explain hot flushes, sexual dysfunction, bone/muscle loss and delayed testosterone recovery after finite therapy. Correct electrolytes; consider ECG/electrolyte monitoring with QT risk. New weakness, sensory loss or urinary retention requires urgent assessment; do not wait for PSA review.[^36][^40] |

### Drug-specific prescribing checks

| Treatment | Baseline / scheduled checks | Counseling and component-specific action |
|---|---|---|
| Enzalutamide[^41] | Assess BP/CV risk, fatigue/cognition, falls/fractures and seizure risks at visits; review concomitant medicines. No label-mandated fixed CBC schedule.[^41] | Grade ≥3/intolerable toxicity: hold ≥1 week or until ≤grade 2, then same dose or 120/80 mg. Permanently stop for seizure; stop for PRES or grade 3–4 ischemic heart disease. Report seizure, acute confusion/visual change, chest pain or swallowing difficulty promptly.[^41] |
| Abiraterone/prednisone[^42] | BP, potassium and edema at least monthly; AST/ALT/bilirubin baseline, every 2 weeks for 3 months, then monthly. Correct hypokalemia/control hypertension first; monitor glucose in diabetes.[^42] | Hold abiraterone for AST/ALT >5×ULN or bilirubin >3×ULN; restart per label at 750 mg, then 500 mg after recovery if needed. Permanently stop for concurrent ALT >3×ULN + bilirubin >2×ULN without another cause. Counsel on edema/palpitations, jaundice and adrenal risk if prednisone is interrupted.[^42] |
| Docetaxel[^43] | CBC and bilirubin/AST/ALT/ALP before cycles; assess neuropathy, fluid retention and infection. Avoid if bilirubin >ULN or AST/ALT >1.5×ULN with ALP >2.5×ULN; do not administer with ANC <1,500/mm³.[^43] | Dexamethasone premedication required; CRPC with prednisone uses 8 mg PO at 12, 3 and 1 hour before infusion. Other regimens use the label 3-day schedule. Febrile/prolonged severe neutropenia or significant toxicity may require reduction 75→60 mg/m²; severe neuropathy warrants discontinuation. Fever, dyspnea or infusion reaction requires prompt action.[^43] |
| AKEEGA[^45] | CBC weekly month 1, every 2 weeks months 2–3, monthly through year 1, then every other month; BP/K/fluid status at least weekly first 2 months, then monthly; LFTs baseline/every 2 weeks ×3 months, then monthly.[^45] | Hold for Hb <8 g/dL, platelets <100,000 or ANC <1,000 /µL; label restart thresholds/reductions differ by cell line. Persistent cytopenia >28 days requires discontinuation/hematology workup; stop confirmed MDS/AML. Report infection, bleeding, dyspnea, edema or jaundice; do not independently stop prednisone.[^45] |
| PLUVICTO[^46] | CBC and kidney function before and during treatment; encourage hydration/frequent urination and give individualized radiation-safety instructions. Assess dry mouth and cumulative marrow injury.[^46] | Grade 2 cytopenia: hold to ≤grade 1/baseline; grade ≥3: recover then reduce once to 5.9 GBq. Hold confirmed CrCl <30; stop grade ≥3 renal toxicity or recurrent toxicity needing another reduction. Report bleeding, fever or reduced urine output.[^46] |
| Cabazitaxel[^44] | CBC weekly during cycle 1 and before later cycles; monitor renal function, diarrhea, neuropathy and hepatic tests. Contraindicated ANC ≤1,500 or bilirubin >3×ULN; moderate hepatic impairment dose 15 mg/m² (efficacy unknown).[^44] | Hold febrile/prolonged grade ≥3 neutropenia until ANC >1,500, then reduce one level with G-CSF; hold grade 2 neuropathy and reduce, stop grade ≥3. Avoid strong CYP3A inhibitors; if unavoidable consider 25% reduction. Fever/severe diarrhea requires urgent review.[^44] |
| Olaparib / talazoparib / rucaparib[^37][^38][^39] | CBC baseline and monthly; assess fatigue, dyspnea, bleeding and infection. Review renal function and drug interactions; each agent has different reduction rules.[^37][^38][^39] | Talazoparib: hold Hb <8 g/dL, platelets <50,000 or ANC <1,000 /µL; resume reduced at Hb ≥9 g/dL, platelets ≥75,000 /µL, ANC ≥1,500 /µL. Prolonged cytopenia warrants interruption/weekly CBC and hematology assessment; stop confirmed MDS/AML. Olaparib additionally requires assessment of new respiratory symptoms/VTE and bilirubin/transaminases at baseline and throughout treatment; increase monitoring for abnormalities, hold suspected DILI and permanently discontinue confirmed DILI.[^37][^38][^39] |
| Radium-223[^47] | CBC before each dose; initial ANC ≥1.5×10⁹/L, platelets ≥100×10⁹/L, Hb ≥10 g/dL; later ANC ≥1 and platelets ≥50. Monitor diarrhea/dehydration and bone symptoms.[^47] | Discontinue if counts do not recover within 6–8 weeks despite support; avoid concurrent chemotherapy/abiraterone combination. Explain marrow injury, fracture prevention and body-fluid precautions.[^47] |
| Sipuleucel-T[^48] | Confirm identity, collection/infusion schedule and product expiry; close cardiac/pulmonary monitoring; observe ≥30 minutes after infusion.[^48] | Slow/interrupt for infusion reaction; treat dyspnea, rigors or hypotension promptly. Explain leukapheresis burden and that this is not a rapid PSA-response treatment.[^48] |
| Pembrolizumab[^49] | Liver enzymes, creatinine and thyroid function baseline and periodically; assess diarrhea, dyspnea, rash, endocrine symptoms at visits.[^49] | No dose reductions. Hold or permanently discontinue according to organ/grade table; initiate corticosteroids when indicated. New severe diarrhea, breathlessness, jaundice, marked weakness or neurologic symptoms needs urgent assessment; endocrine deficits may persist.[^49] |


| Regimen group | Trial-first safety signal | Counseling focus |
|---|---|---|
| Taxanes | TROPIC febrile neutropenia 8% vs 1%; CARD used routine G-CSF[^14][^2]. | Urgent contact for fever/infection, diarrhea, neuropathy, or dehydration[^14][^2]. |
| 177Lu-PSMA-617 | Use the labeled product and pivotal source; prior marrow-directed treatment matters[^1][^11]. | Review xerostomia, cytopenias, fatigue, nausea, renal effects, and radiation precautions[^1][^11]. |
| PARP-based therapy | TALAPRO-2 final analysis grade ≥3 anemia 49% vs 4%[^18]. | Monitor blood counts; promptly report dyspnea, chest symptoms, bleeding, or marked fatigue[^18]. |
| Radium-223 | PEACE-3 fractures 24.3% vs 13.4%[^4]. | Use bone-protecting treatment when indicated; review marrow, gastrointestinal, and fracture symptoms[^4][^9]. |

### On-treatment monitoring

| SOC/option regimen | Hallmark monitoring toxicity and available rate | Patient action / clinic response |
|---|---|---|
| Abiraterone/prednisone plus ADT | COU-AA-302: grade 3–4 ALT increase 6% vs 1%, hypertension 4% vs 3%, hypokalemia 3% vs 2%, and cardiac disorders 8% vs 4%[^7]. | Monitor blood pressure, potassium, liver tests, fluid retention, and cardiovascular symptoms; swelling, shortness of breath, palpitations, weakness, or jaundice needs prompt contact[^7]. |
| Enzalutamide plus ADT | PREVAIL: grade ≥3 AEs 46% vs 37% with placebo; grade ≥3 hypertension 7% (treatment-arm rate in this row)[^15]. | Monitor fatigue, falls/cognition, blood pressure, and seizure-like symptoms; a fall, new confusion, loss of consciousness, or chest symptoms needs prompt contact[^15]. |
| Docetaxel/prednisone | TAX327 treatment-arm rates (single-arm rates in this row; mitoxantrone comparator named-event % not retained here): neutropenia 41%, grade 3–4 32%; febrile neutropenia 3%; infection 32%, grade 3–4 6%; sensory neuropathy 30%, grade 3–4 2%[^5]. | Check CBC and sensory symptoms; fever/infection, severe diarrhea, dehydration, or progressive numbness/weakness needs urgent assessment[^5]. |
| Cabazitaxel/prednisone | TROPIC: grade 3–4 neutropenia 81.7% and febrile neutropenia 7.5% (trial-level febrile neutropenia 8% vs 1% with mitoxantrone); grade 3–4 diarrhea 6.2%[^14]. CARD with routine G-CSF: grade ≥3 neutropenia 44.7% and febrile neutropenia 3.2% (CARD treatment-arm rates; comparator named-event % not retained in this row)[^2]. | Check CBC and sensory symptoms; fever/infection, severe diarrhea, dehydration, or progressive numbness/weakness needs urgent assessment[^14][^2]. |
| 177Lu-PSMA-617 | PSMAfore treatment-arm rates (single-arm label/trial rates in this row; no paired ARPI-switch % retained here): dry mouth 60.8%, grade ≥3 0.9%; hematologic AEs 39.2%, grade ≥3 13.2%; anemia 27.3%, grade ≥3 6.2%[^11]. | Check CBC and renal function and review xerostomia, nausea, fatigue, and radiation precautions; bleeding, fever, reduced urine output, or marked fatigue should prompt contact[^11]. |
| Olaparib or rucaparib monotherapy | PROfound olaparib treatment-arm rates: anemia 50%, grade ≥3 23% (single-arm rates in this row). TRITON3 rucaparib treatment-arm rates: anemia/decreased hemoglobin 47%, grade ≥3 24%; neutropenia/decreased neutrophils 14%, grade ≥3 7%[^3][^13]. | Monitor CBC and thromboembolic symptoms; dyspnea, chest pain, leg swelling, fever/infection, bleeding, or marked fatigue needs urgent assessment[^3][^13]. |
| Olaparib plus abiraterone/prednisone | PROpel: anemia 46.0% vs 16.4%, grade 3–4 16% vs 3%; pulmonary embolism 6.5% vs 1.8%[^16]. | Monitor CBC and thromboembolic symptoms; chest pain, new breathlessness, unilateral leg swelling, bleeding, or profound fatigue needs prompt contact[^16]. |
| Niraparib plus abiraterone/prednisone | MAGNITUDE: anemia 52.4%, grade 3 30.7%; hypertension 34.0%, grade 3 16.5%; thrombocytopenia 24.1%, grade 3 8.5%[^17]. | Monitor CBC, blood pressure, potassium, and liver tests; bleeding, fever, breathlessness, severe fatigue, or high-pressure symptoms needs prompt contact[^17]. |
| Talazoparib plus enzalutamide | TALAPRO-2: grade 3–4 anemia 46.7%, neutropenia 18.3%, and thrombocytopenia 7.3%[^18]. | Monitor CBC; dyspnea, chest symptoms, fever, infection symptoms, or bleeding needs urgent assessment[^18]. |
| Radium-223 with or without enzalutamide | ALSYMPCA: grade 3–4 anemia 13%, neutropenia 2%, and thrombocytopenia 7%. PEACE-3 fractures 24.3% vs 13.4%[^9][^4]. | Check CBC and bone protection; new focal bone pain, a fall, fracture symptoms, bleeding, or persistent gastrointestinal symptoms should prompt contact[^9][^4]. |
| Pembrolizumab for MSI-H/dMMR disease | Prostate-specific randomized safety rates were not retrieved in this page[^19]. | Review bowel, lung, liver, skin, and endocrine symptoms before each dose; persistent diarrhea/abdominal pain, cough/dyspnea, jaundice, or marked fatigue needs prompt contact[^19]. |

### Steroid-switch counseling and follow-up

In SWITCH, 12/26 men (46.2%) had a confirmed ≥30% PSA decline at 6 weeks. No randomized comparator established benefit. Related grade 1–2 toxicity occurred in 8/26 (31%), including muscle weakness in 3/26 (12%), hypertension in 2/26 (8%) and hyperglycemia in 2/26 (8%). No grade 3–4 related events were reported in this small cohort. The trial checked symptoms, PSA, CBC, biochemistry, renal and liver function every 2 weeks for 8 weeks and every 4 weeks thereafter, with CT/bone scans every 12 weeks. This is the trial schedule, not a new label requirement. Retain abiraterone label monitoring and prompt reassessment for worsening symptoms or toxicity.[^52][^42]

## Surveillance and treatment de-escalation

| Setting | PSA | Imaging | Stop/de-escalate | Re-escalate |
|---|---|---|---|---|
| On any mCRPC regimen | Clinical review, PSA and blood profile every 2–3 months as an EAU/APCCC expert-consensus framework; increase frequency to the selected drug’s label/cycle safety schedule.[^36] | CT and bone scan at least every 6 months in that framework and earlier for symptoms or suspected progression; do not rely on PSA alone.[^36] | Continue ADT. Radium-223 has six injections; current Pluvicto label permits up to six cycles. Apply component-specific holds in the safety table, not a class-wide rule.[^46][^47][^36] | Reassess clinical benefit, radiographic findings, symptoms and prior exposure before changing systemic therapy.[^36] |
| After radioligand or radium-223 | Continue PSA, CBC, renal function and symptom assessment according to the selected treatment label and marrow recovery.[^46][^47] | Reimage for suspected progression and according to the surveillance framework above; obtain dental assessment before denosumab or zoledronic acid, not because of prior radioligand treatment itself.[^36] | Review marrow reserve and prior radiation exposure before further marrow-toxic treatment.[^46][^47] | Reassess PSMA expression, fitness, prior therapies and alternatives when considering another line.[^36] |

- Bone-protecting agent with radium-223 or extensive bone disease per PEACE-3/ALSYMPCA counseling[^4][^9].
- Re-staging at progression documents visceral disease (excludes further radium-223) and PSMA avidity (selects radioligand)[^9][^1][^11].

## Landmark evidence

DOR describes durability among objective responders, not all randomized patients. Small responder subsets and different assessment cutoffs can reverse apparent arm rankings; interpret DOR alongside response rate and the randomized PFS/OS results. Planned course/cycle limits are distinct from observed treatment exposure.[^1][^3]

### Steroid switch and ARPI sequencing trials

NCCN reference check covers the steroid-switch subsection of Prostate Cancer v1.2027 (MS-64). Its two cited studies, SWITCH and Fenioux, are included below. Other NCCN mCRPC references have not yet been fully reconciled.[^55]

<!-- .cross_trial -->
| Trial | Population | Intervention arm and total planned duration | Control arm and total planned duration | Key outcomes (both arms) | Key HR | Evidence status | Takeaway / interpretation |
|-------|------------|------------------|-------------|--------------------------|--------|-----------------|---|
| Khalaf sequencing, NCT02125357 | Newly diagnosed mCRPC, ECOG ≤2, no prior CYP17 inhibitor/enzalutamide/experimental AR inhibitor. N=202, 101 per sequence.[^53] | Abiraterone 1,000 mg/day + prednisone 5 mg BID → enzalutamide 160 mg/day. First drug until confirmed PSA progression, wide-field bone RT, unacceptable toxicity or withdrawal. Second drug until symptomatic/clinical progression, unacceptable toxicity or withdrawal. No fixed cap.[^53] | Enzalutamide → abiraterone/prednisone, same doses and stopping rules. Continue medical/surgical castration in both arms.[^53] | Primary time to second PSA progression 19.3 vs 15.2 months. Second-line PSA30 26/73 (36%) vs 3/75 (4%). Observed second-line treatment exposure 4.6 vs 3.6 months. OS 28.8 vs 24.7 months, not significantly different. Objective DOR not reported in the retrieved main manuscript.[^53] | Second PSA progression HR 0.66 (95% CI 0.45–0.97), P=.036. OS HR 0.79 (0.54–1.16), P=.23.[^53] | Randomized open-label phase II. Secondary endpoints exploratory without multiplicity adjustment. Prior-ARPI and crossover-selection limits apply.[^53] | Sequence favored abiraterone → enzalutamide for second PSA progression, without demonstrated OS superiority. Does not establish the sequence after modern mHSPC ARPI exposure.[^53] |
| SWITCH, NCT02928432 | Clinically stable mCRPC with PSA ± limited radiographic progression after ≥12 weeks abiraterone/prednisone. N=26.[^52] | Continue abiraterone 1,000 mg/day and replace prednisone with dexamethasone 0.5 mg/day. Continuous 28-day cycles, no fixed cap. Radiographic/clinical progression stops treatment, not PSA progression alone.[^52] | None. Single-arm study.[^52] | Primary PSA30 at 6 weeks 12/26 (46.2%). Median biochemical progression-free survival 5.3 months (95% CI 3.1–7.5), radiographic progression-free survival 11.8 months (6.6–17.1). Two objective partial responses. Median observed treatment exposure 8.6 months. Cohort median objective DOR not reported.[^52] | No comparative HR or demonstrated survival benefit.[^52] | Prospective phase II. Selected stable population and no control arm prevent causal benefit estimates.[^52] | Selected clinically stable patients may discuss an off-label steroid switch while continuing abiraterone. Single-arm PSA activity does not establish survival benefit or justify delaying a needed therapy change.[^52] |
| Fenioux 2019, PMID 30099821 | Retrospective single-center analysis of 48 asymptomatic men with PSA-only progression on abiraterone/prednisone. No clinical/radiographic progression.[^54] | Continue abiraterone 1,000 mg/day. Replace prednisone 10 mg/day with dexamethasone 0.5 mg/day until radiological/symptomatic progression. No fixed cap.[^54] | None.[^54] | Median PFS from switch 10.35 months (95% CI 4.83–15.21), defined by radiological/clinical progression or death. PSA decreased/stabilized in 27/48 (56.25%). Median objective DOR not reported.[^54] | No comparative HR.[^54] | Retrospective analysis of a prospectively treated cohort, with selection bias.[^54] | Supports activity in selected PSA-only progression, not survival benefit or superiority to changing systemic therapy. Do not apply to symptomatic/radiographic progression.[^54] |

### Other landmark systemic-therapy trials

<!-- .cross_trial -->
| Trial | Population | Intervention arm and total planned duration | Control arm and total planned duration | Key outcomes (both arms) | Key HR | Evidence status | Takeaway / interpretation |
|-------|------------|------------------|-------------|--------------------------|--------|-----------------|---|
| TAX327 | mHRPC; N=1006[^5] | Docetaxel 75 mg/m² q3wk + pred 5 mg BID[^5] Maximum 10 q3-week cycles (30-week cycle plan).[^35] | Mitoxantrone 12 mg/m² q3wk + pred[^5] Maximum 10 q3-week cycles (same 30-week plan).[^35] | Median OS 18.9 vs 16.5 mo; PSA50 45% vs 32%[^5] DOR unavailable in retrieved primary abstract/Methods passages.[^5] | OS HR 0.76 (95% CI 0.62–0.94)[^5] | Tannock 2004 NEJM PMID 15470213[^5] | Supports docetaxel as a chemotherapy option. Interpret the historical mitoxantrone comparison in the context of current prior ARPI exposure.[^5] |
| TROPIC NCT00417079 | Post-docetaxel mCRPC; N=755[^14] | Cabazitaxel 25 mg/m² q3wk + pred 10 mg[^14] q3 weeks for maximum 10 cycles, or earlier progression/death/toxicity.[^26] | Mitoxantrone 12 mg/m² + pred[^14] Mitoxantrone q3 weeks, same 10-cycle cap/stopping rules.[^26] | Median OS 15.1 vs 12.7 mo; PFS 2.8 vs 1.4 mo; FN 8% vs 1%[^14] DOR unavailable in retrieved abstract/posted registry results; tumor-progression time is a different endpoint.[^14][^26] | OS HR 0.70 (0.59–0.83)[^14] | de Bono 2010 Lancet PMID 20888992[^14] | Supports cabazitaxel after docetaxel. Retain the febrile-neutropenia burden when choosing treatment and prophylaxis.[^14] |
| CARD | After docetaxel + ARPI, PD ≤12 mo on ARPI; N=255[^2] | Cabazitaxel 25 mg/m² + pred + G-CSF[^2] q3 weeks until radiographic progression, unacceptable toxicity or refusal; no fixed cycle cap.[^25] | Alternate ARPI (abi or enza)[^2] Daily alternate ARPI until same stopping criteria.[^25] | Imaging PFS 8.0 vs 3.7 mo; OS 13.6 vs 11.0 mo[^2] Registry median tumor DOR 6.5 months (95% CI 5.6–11.4; n=23 responders) vs 8.0 (1.1–NE; n=6). Responder-only, small selected groups; not an ITT efficacy comparison.[^25] | Imaging PFS HR 0.54 (0.40–0.73); OS HR 0.64 (0.46–0.89)[^2] | de Wit 2019 NEJM PMID 31566937[^2] | Favors cabazitaxel over another ARPI switch after docetaxel and early progression on an ARPI in patients matching CARD eligibility.[^2] |
| COU-AA-301 | Post-docetaxel; N=1195 (2:1)[^6] | Abi 1000 mg + pred 5 mg BID[^6] Continuous 28-day cycles until protocol progression based on PSA, imaging and clinical findings.[^6] | Placebo + pred[^6] Placebo/prednisone with same progression rule.[^6] | OS 14.8 vs 10.9 mo[^6] RECIST DOR not given in retrieved main full text.[^6] | OS HR 0.65 (0.54–0.77)[^6] | de Bono 2011 NEJM PMID 21612468[^6] | Supports abiraterone/prednisone in the post-docetaxel setting studied. Current selection also depends on prior ARPI exposure.[^6][^19] |
| COU-AA-302 | Chemo-naive; N=1088[^7] | Abi 1000 mg + pred 5 mg BID[^7] No finite course: until radiographic and/or unequivocal clinical progression.[^29] | Placebo + pred[^7] Placebo/prednisone with same stopping criteria.[^29] | rPFS 16.5 vs 8.3 mo[^7] DOR not given in retrieved main report or posted registry outcomes.[^7][^29] | rPFS HR 0.53 (0.45–0.62); OS HR 0.75 (0.61–0.93)[^7] | Ryan 2013 NEJM PMID 23228172[^7] | Supports abiraterone/prednisone in ARPI-naive mCRPC. Do not interpret the placebo-controlled study as evidence for repeating an ARPI after resistance.[^7][^19] |
| AFFIRM | Post-chemo; N=1199 (2:1)[^8] | Enzalutamide 160 mg daily[^8] No fixed course; unacceptable toxicity or confirmed progression with next systemic treatment planned.[^30] | Placebo[^8] Placebo follows same stopping rule.[^30] | OS 18.4 vs 13.6 mo[^8] DOR unavailable in retrieved abstract/posted registry outcomes.[^8][^30] | OS HR 0.63 (0.53–0.75)[^8] | Scher 2012 NEJM PMID 22894553[^8] | Supports enzalutamide after chemotherapy in the population studied. Prior ARPI exposure remains a sequencing boundary.[^8][^19] |
| PREVAIL | Chemo-naive; N=1717[^15] | Enzalutamide 160 mg daily[^15] Until toxicity or radiographic progression plus chemotherapy/investigational treatment; PSA rise alone discouraged as stop trigger.[^15] | Placebo[^15] Placebo with same stopping rule.[^15] | 12-mo rPFS 65% vs 14%[^15] DOR not given in retrieved main full text (soft-tissue ORR is reported separately).[^15] | rPFS HR 0.19 (0.15–0.23); OS HR 0.71 (0.60–0.84)[^15] | Beer 2014 NEJM PMID 24881730[^15] | Supports enzalutamide for ARPI-naive mCRPC. The comparator was placebo, not another active modern regimen.[^15][^19] |
| ALSYMPCA NCT00699751 | Bone-metastatic CRPC; N=921 updated[^9] | Ra-223 50 kBq/kg q4wk ×6 + best SOC[^9] Maximum 6 injections at 4-week intervals (24-week cycle plan), with ongoing best care.[^9] | Placebo + best SOC[^9] Placebo maximum 6 injections q4 weeks + best care.[^9] | Median OS 14.9 vs 11.3 mo[^9] RECIST DOR is not an appropriate whole-cohort summary of this bone-metastatic trial; not supplied in retrieved abstract.[^9] | OS HR 0.70 (0.58–0.83)[^9] | Parker 2013 NEJM PMID 23863050[^9] | A bone-predominant symptomatic disease option without visceral metastases. Preserve marrow and fracture-risk assessment.[^9][^4] |
| VISION | PSMA+ after ARPI + taxane; N=831 (2:1)[^1] | 177Lu-PSMA-617 7.4 GBq q6wk ×4–6 + SOC[^1] 4 q6-week cycles, with 2 additional cycles in eligible benefiting patients; stop earlier for progression/toxicity/lack of benefit. SOC continues per protocol.[^1] | SOC (no chemo/IO/Ra-223/investigational)[^1] SOC until progression/toxicity/lack of benefit/new prohibited therapy.[^1] | Imaging PFS 8.7 vs 3.4 mo; OS 15.3 vs 11.3 mo[^1] Registry DOR 9.8 months (95% CI 9.1–11.7; n=95) vs 10.6 (CI not estimable; n=2); responder subset of PFS-FAS, 27-Jan-2021 cutoff. Tiny control subset prevents useful arm ranking.[^28] | rPFS HR 0.40 (99.2% CI 0.29–0.57); OS HR 0.62 (0.52–0.74)[^1] | Sartor 2021 NEJM PMID 34161051[^1] | A radioligand option for PSMA-positive disease after ARPI and taxane exposure. Apply the trial and label selection criteria.[^1] |
| PSMAfore NCT04689828 | Taxane-naive PSMA+ after 1 ARPI; N=468; 57% crossover[^11] | 177Lu-PSMA-617 7.4 GBq q6wk ×6[^11] Maximum 6 q6-week cycles (36-week cycle plan), with earlier progression/toxicity stopping.[^11] | ARPI change (abi or enza)[^11] Continuous alternative ARPI per label; no fixed course.[^11] | rPFS 9.30 vs 5.55 mo (primary); updated 11.60 vs 5.59 mo[^11] At third interim analysis: DOR NE (95% CI 15.67–NE) vs 10.05 months (4.63–NE) among responders; baseline measurable disease n=72 per arm.[^33] | rPFS HR 0.41 (0.29–0.56); updated HR 0.49 (0.39–0.61). OS not in abstract[^11] | Morris 2024 Lancet PMID 39293462[^11] | Supports a PSMA-positive, taxane-naive option after an ARPI. The ARPI-switch comparator does not establish sequencing against docetaxel.[^11] |
| PROfound | HRR+ after NHA; cohort A BRCA/ATM n=245[^3] | Olaparib[^3] 300 mg twice daily until progression or unacceptable toxicity; ongoing castration.[^31] | Physician-choice abi or enza[^3] Abiraterone or enzalutamide until progression/toxicity; ongoing castration.[^31] | Imaging PFS 7.4 vs 3.6 mo; OS 19.1 vs 14.7 mo (cohort A)[^3] Label single-BRCA2 olaparib responders: median DOR 5.6 months (95% CI 5.5–9.2; n=24); this is neither pooled cohort-A DOR nor a randomized comparator estimate.[^31] | PFS HR 0.34 (0.25–0.47); OS HR 0.69 (0.50–0.97)[^3] | de Bono 2020 NEJM PMID 32343890; Hussain 2020 PMID 32955174[^3] | Supports biomarker-selected PARP monotherapy after ARPI. Match the exact alteration and current label rather than treating all HRR findings alike.[^3][^31] |
| TRITON3 | BRCA or ATM after ARPI; N=405 ITT[^13] | Rucaparib 600 mg BID[^13] Continuous rucaparib; no finite cap verified in main article; ongoing castration.[^13] | Docetaxel or second ARPI[^13] Docetaxel maximum 10 q3-week cycles; alternate ARPI continuous.[^13] | BRCA PFS 11.2 vs 6.4 mo; ATM 8.1 vs 6.8 mo[^13] Posted registry BRCA DOR 7.4 (95% CI 6.4–12.7; n=37) vs 7.4 months (3.5–NE; n=7); IRR responder subset, not the ITT population. Registry counts differ from paper ORR counts.[^27] | BRCA HR 0.50 (0.36–0.69); ATM HR 0.95 (0.59–1.52)[^13] | Fizazi 2023 NEJM PMID 36795891[^13] | Benefit concentrated in BRCA. The ATM exploratory result does not establish equivalent benefit, and responder-only DOR is not an ITT comparison.[^13][^27] |
| PROpel NCT03732820 | 1L mCRPC, HRR-unselected[^16] | Olaparib 300 mg BID + abi + pred[^16] Olaparib + AAP until progression or unacceptable toxicity; ongoing castration.[^31] | Placebo + abi + pred[^16] Placebo + AAP until same stopping criteria.[^31] | ibPFS 24.8 vs 16.6 mo[^16] DOR not available in retrieved primary abstract/US label for the all-comer population.[^16][^31] | ibPFS HR 0.66 (0.54–0.81); OS HR 0.86 (0.66–1.12) immature at primary[^16] | Clarke 2022 NEJM Evid PMID 38319800. Check FDA BRCA restriction[^16] | US use is biomarker-restricted. An all-comer efficacy analysis is not the treatment indication.[^16][^31] |
| MAGNITUDE NCT03748641 | 1L mCRPC; HRR+ n=423; HRR− futility[^17] | Niraparib + AAP[^17] Continuous 28-day cycles until unequivocal clinical progression, toxicity or death; radiographic progression alone could permit continuation.[^17] | Placebo + AAP[^17] Placebo + AAP, same stopping criteria.[^17] | BRCA rPFS 16.6 vs 10.9 mo; HRR+ 16.5 vs 13.7 mo[^17] DOR not supplied in retrieved main full text.[^17] | BRCA HR 0.53 (0.36–0.79); HRR+ HR 0.73 (0.56–0.96)[^17] | Chi 2023 JCO PMID 36952634[^17] | Supports molecular selection rather than treating HRR-negative disease. Apply the current BRCA-restricted combination indication.[^17][^45] |
| TALAPRO-2 NCT03395197 | 1L mCRPC unselected; N=805[^18] | Talazoparib 0.5 mg + enza 160 mg[^18] Continuous daily combination until progression/toxicity; ongoing castration.[^32] | Placebo + enza[^18] Placebo + enzalutamide until same stopping criteria.[^32] | rPFS NR vs 21.9 mo (primary); final OS 45.8 vs 37.0 mo; grade ≥3 anemia 195 vs 18 patients (49% vs 4%) at OS analysis[^18] All-comer DOR not verified in accessed primary abstract/registry; do not substitute HRR-only response data.[^18] | rPFS HR 0.63 (0.51–0.78); OS HR 0.80 (0.66–0.96); HRR+ OS HR 0.55 (0.36–0.83)[^18] | Agarwal 2023 Lancet PMID 37285865; OS 2025 PMID 40683290. Check FDA HRR list[^18] | Apply the label-defined HRR population despite the all-comer trial analysis, and weigh the substantial anemia burden.[^18][^38] |
| PEACE-3 / EORTC 1333 | 1L mCRPC bone mets; N=446; BPA mandatory from 2018[^4] | Enzalutamide + Ra-223 ×6[^4] Radium-223 total 6 cycles; enzalutamide continued, with up to 3 months after first progression or until second-line therapy (earlier).[^34] | Enzalutamide[^4] Enzalutamide uses same progression/next-therapy rule.[^34] | rPFS 19.4 vs 16.4 mo; final OS 38.2 vs 32.6 mo; fractures 24.3% vs 13.4% (primary paper)[^4] DOR not supplied in retrieved primary abstract/Methods text; rPFS/OS are the reported whole-cohort endpoints.[^4][^34] | rPFS HR 0.69 (0.54–0.87); OS HR 0.76 (0.60–0.96)[^4] | Gillessen 2025 Ann Oncol PMID 40450503; OS 2026 PMID 41763609[^4] | Improved rPFS and OS with the combination. Bone protection and fracture-risk counseling remain integral to this approach.[^4] |
## Biomarkers

| Marker | Current clinic role | Emerging / investigational | How it changes decision now | Limits |
|---|---|---|---|---|
| BRCA / HRR | Selects biomarker-restricted PARP monotherapy or PARP + ARPI combinations per current FDA label[^3][^13][^16][^17][^18] | Expanding companion-diagnostic lists[^16][^18] | Germline + somatic NGS; use the companion diagnostic that matches the intended PARP. Benefit concentrated in BRCA (TRITON3 ATM exploratory HR 0.95)[^3][^13]. | Do not use all-comer PROpel/TALAPRO-2 analyses as the indication; ATM ≠ BRCA[^16][^18][^13]. |
| MSI-H / dMMR / TMB | Pembrolizumab when tumor-agnostic criteria are met[^19] | Broader IO combinations under study[^19] | Consider in later-line MSI-H/dMMR disease[^19]. | Prostate-specific randomized efficacy data for pembrolizumab are not in this source pack[^19]. |
| PSMA PET | Pluvicto eligibility with an approved tracer[^1][^11] | Earlier radioligand use in HSPC changes prior-exposure counseling[^10] | Mixed/PSMA-negative lesions argue against RLT; PSMA+ after ARPI ± taxane opens 177Lu-PSMA-617 pathways[^1][^11]. | Prior HSPC Pluvicto (PSMAddition) changes marrow/eligibility counseling[^10][^11]. |
| Prior ARPI / taxane exposure | Treatment-selection context for sequencing[^19][^2][^1] | — | Documents whether ARPI-naive, post-ARPI taxane-naive, or post-ARPI+taxane pathways apply (ARPI, Pluvicto, docetaxel, cabazitaxel/CARD)[^6][^7][^11][^5][^2][^1]. | Exposure history is clinical context, not a molecular biomarker[^19]. |
| Testosterone | Confirms castration while ADT continues[^19] | — | Required to define mCRPC and continue ADT through all lines[^19]. | Does not select among ARPI, taxane, PARP, or radioligand options[^19]. |

## Upcoming research

Field direction: radioligand therapy is moving earlier (PSMAddition in PSMA-positive HSPC), while mCRPC sequencing among Pluvicto, taxane, and PARP after ARPI remains unsettled; AR degraders and neuroendocrine/lineage-plasticity strategies are next-wave themes without a new SOC default here[^10][^19].

### JNJ-6143 RIPTAC (ESMO 2026)

| Trial and population | Intervention, comparator and total duration | Outcomes | Takeaway / interpretation |
|---|---|---|---|
| NCT06800313 phase I dose escalation/expansion; updated September 21, 2026 cutoff included 105 heavily pretreated mCRPC/mAPMR patients across doses and 38 at the selected 50-mg RP2D; median four prior metastatic systemic lines.[^58] | Oral JNJ-6143 12.5–150 mg once daily in 21-day cycles; 50 mg selected as the RP2D; no randomized comparator. Total fixed-course duration or protocol cap was not reported in the slides.[^58] | At 50 mg, confirmed PSA50/PSA90 were 77%/48% among 31 PSA-evaluable patients. Confirmed RECIST ORR was 69% (11/16), DCR 88%, and median DOR 11.0 months (95% CI 5.9–NE) among the response-evaluable population. At 5.6-month median follow-up, 27/38 remained on treatment. Any TRAE occurred in 58%; the two initially classified grade ≥3 TRAEs (5%) were reclassified after cutoff as unrelated. Treatment-related interruption, reduction and discontinuation occurred in 11%, 3% and 3%, with no serious TRAE at 50 mg.[^58] | Updated uncontrolled phase I signal from a dose-selected cohort. The March 18 abstract snapshot (52 overall; 17 at 50 mg; PSA50/90 71%/41%; 5/7 partial responses, four confirmed) remains a distinct earlier readout.[^56] The update supports clinical-trial consideration only and does not establish comparative efficacy, approval or standard-of-care use.[^58] |

See [Conference Highlights](../../conference-highlights.html#jnj-6143-esmo-2026) for the meeting digest.

| Program or theme | Why it may change care | Evidence status |
|---|---|---|
| Earlier 177Lu-PSMA-617 (PSMAddition) | Already moved radioligand into PSMA-positive HSPC; spillover changes mCRPC prior-exposure counseling[^10]. | Peer-reviewed HSPC result; mCRPC sequencing implications ongoing[^10]. |
| CONTACT-02 | Cabozantinib plus atezolizumab showed PFS without an OS standard-changing result in this pack[^19]. | Not a new default sequence on this page[^19]. |
| AR degraders / novel AR ligands; NEPC / lineage plasticity | Potential options after ARPI failure when adenocarcinoma biology shifts[^19]. | Pipeline / investigational; no practice-changing phase 3 SOC here[^19]. |
| JNJ-6143 RIPTAC | Updated phase I presentation showed PSA and measurable-disease activity at the selected 50-mg RP2D after extensive prior therapy.[^58] | Uncontrolled, dose-selected and short follow-up; no active comparator, approval or treatment recommendation. Preserve the earlier March abstract as a distinct readout.[^56][^58] |
| Pluvicto vs taxane vs PARP after ARPI | Optimal order among these classes[^19]. | No head-to-head phase 3 preferred sequence in this pack[^19]. |

## Guideline references

- [NCCN Prostate Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1459)
- [EAU Prostate Cancer guideline](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment)
- [ASCO guideline portal](https://www.asco.org/practice-patients/guidelines)

## Sources

1. [Sartor et al. (2021). VISION. *New England Journal of Medicine*. PMID: 34161051](https://pubmed.ncbi.nlm.nih.gov/34161051/)
2. [de Wit et al. (2019). CARD. *New England Journal of Medicine*. PMID: 31566937](https://pubmed.ncbi.nlm.nih.gov/31566937/)
3. [de Bono et al. (2020). PROfound. *New England Journal of Medicine*. PMID: 32343890](https://pubmed.ncbi.nlm.nih.gov/32343890/)
4. [Gillessen et al. (2025). PEACE-3. *Annals of Oncology*. PMID: 40450503](https://pubmed.ncbi.nlm.nih.gov/40450503/)
5. [Tannock et al. (2004). TAX327. *New England Journal of Medicine*. PMID: 15470213](https://pubmed.ncbi.nlm.nih.gov/15470213/)
6. [de Bono et al. (2011). COU-AA-301. *New England Journal of Medicine*. PMID: 21612468](https://pubmed.ncbi.nlm.nih.gov/21612468/)
7. [Ryan et al. (2013). COU-AA-302. *New England Journal of Medicine*. PMID: 23228172](https://pubmed.ncbi.nlm.nih.gov/23228172/)
8. [Scher et al. (2012). AFFIRM. *New England Journal of Medicine*. PMID: 22894553](https://pubmed.ncbi.nlm.nih.gov/22894553/)
9. [Parker et al. (2013). ALSYMPCA. *New England Journal of Medicine*. PMID: 23863050](https://pubmed.ncbi.nlm.nih.gov/23863050/)
10. [Tagawa et al. (2026). PSMAddition. *Lancet*. PMID: 42561994](https://pubmed.ncbi.nlm.nih.gov/42561994/)
11. [Morris et al. (2024). PSMAfore. *Lancet*. PMID: 39293462](https://pubmed.ncbi.nlm.nih.gov/39293462/)
12. [Hussain et al. (2020). PROfound overall survival. *New England Journal of Medicine*. PMID: 32955174](https://pubmed.ncbi.nlm.nih.gov/32955174/)
13. [Fizazi et al. (2023). TRITON3. *New England Journal of Medicine*. PMID: 36795891](https://pubmed.ncbi.nlm.nih.gov/36795891/)
14. [de Bono et al. (2010). TROPIC. *Lancet*. PMID: 20888992](https://pubmed.ncbi.nlm.nih.gov/20888992/)
15. [Beer et al. (2014). PREVAIL. *New England Journal of Medicine*. PMID: 24881730](https://pubmed.ncbi.nlm.nih.gov/24881730/)
16. [Clarke et al. (2022). PROpel. *NEJM Evidence*. PMID: 38319800](https://pubmed.ncbi.nlm.nih.gov/38319800/)
17. [Chi et al. (2023). MAGNITUDE. *Journal of Clinical Oncology*. PMID: 36952634](https://pubmed.ncbi.nlm.nih.gov/36952634/)
18. [Agarwal et al. (2023). TALAPRO-2. *Lancet*. PMID: 37285865](https://pubmed.ncbi.nlm.nih.gov/37285865/)
19. [NCCN Prostate Cancer](https://www.nccn.org/guidelines/guidelines-detail?category=1&id=1459)
20. [EAU Prostate Cancer guideline](https://uroweb.org/guidelines/prostate-cancer/chapter/treatment)
21. [ASCO guideline portal](https://www.asco.org/practice-patients/guidelines)
22. [Germline and Somatic Genomic Testing for Metastatic Prostate Cancer: ASCO Guideline. (2025). PMID 39787437](https://pubmed.ncbi.nlm.nih.gov/39787437/); [DOI 10.1200/jco-24-02608](https://doi.org/10.1200/jco-24-02608). Abstract Recommendations: both germline and somatic panels; repeat testing and prognostic-only boundary; guideline-abstract; publisher full text unavailable, retrieved 2026-10-19.
23. [FDA authorized companion diagnostic devices, 2026](https://www.fda.gov/medical-devices/in-vitro-diagnostics/list-fda-authorized-companion-diagnostic-devices-in-vitro-and-imaging-tools). Prostate rows: FoundationOne CDx/Liquid CDx, BRACAnalysis CDx and VENTANA PTEN SP218; exact drug/specimen/gene mapping; regulatory device table, retrieved 2026-10-19.

24. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3 p21; §§6.3.6.a p98, 6.4.2 p101, 6.6 pp120–129, 6.7.1/6.7.4 pp130–131, 6.7.9 p140 (printed pages); official full guideline PDF; chapter webpage unavailable; retrieved 2026-10-21.

25. [ClinicalTrials.gov NCT02485691](https://clinicaltrials.gov/study/NCT02485691?tab=results). Arms/interventions; Results: Duration of Tumor Response, responder denominators 23 versus 6; primary trial registry, retrieved through API; retrieved 2026-10-21.

26. [ClinicalTrials.gov NCT00417079](https://clinicaltrials.gov/study/NCT00417079?tab=results). Detailed description: maximum ten cycles or progression/death/toxicity; Results endpoint inventory; primary trial registry, retrieved through API; retrieved 2026-10-21.

27. [ClinicalTrials.gov NCT02975934](https://clinicaltrials.gov/study/NCT02975934?tab=results). Results: DOR by IRR, BRCA population, 37 versus 7 responders; registered outcome differs from publication ORR denominator; primary trial registry, retrieved through API; retrieved 2026-10-21.

28. [ClinicalTrials.gov NCT03511664](https://clinicaltrials.gov/study/NCT03511664?tab=results). Results: Duration of Response, PFS-FAS, cutoff 27 January 2021; 95 versus 2 participants; primary trial registry, retrieved through API; retrieved 2026-10-21.

29. [ClinicalTrials.gov NCT00887198](https://clinicaltrials.gov/study/NCT00887198?tab=results). Detailed description: radiographic and/or unequivocal clinical progression stopping rule; primary trial registry, retrieved through API; retrieved 2026-10-21.

30. [ClinicalTrials.gov NCT00974311](https://clinicaltrials.gov/study/NCT00974311?tab=results). Results arm descriptions: stopping on unacceptable toxicity or confirmed progression with new therapy planned; primary trial registry, retrieved through API; retrieved 2026-10-21.

31. [LYNPARZA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=741ff3e3-dc1a-45a6-84e5-2481b27131aa). §§2.3, 6.1 PROfound/PROpel and 14.7 Table 27: single-BRCA2 responder DOR; regulatory label full text; retrieved 2026-10-21.

32. [TALZENNA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c6fd147f-a77e-4a0b-9280-e82ecc41b4be). §§2.3 and 6.1 TALAPRO-2: both-arm treatment until progression/toxicity; HRR label population differs from all-comer table; regulatory label full text; retrieved 2026-10-21.

33. [Morris et al. (2024). PSMAfore. Lancet. DOI 10.1016/S0140-6736(24)01653-2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12121614/pdf/nihms-2073891.pdf). Figure 3B p21, third interim OS analysis; measurable soft-tissue disease n=72 per arm; primary PDF figure text retrieved through indexed publisher/PMC result; direct PMC/BioC/efetch/Europe PMC unsuccessful; retrieved 2026-10-21.

34. [Gillessen et al. (2025). PEACE-3. Annals of Oncology. DOI 10.1016/j.annonc.2025.05.011](https://www.annalsofoncology.org/article/S0923-7534(25)00203-0/fulltext). Methods treatment: six radium cycles; enzalutamide extension after first progression; publisher-indexed primary Methods text; direct access restricted; retrieved 2026-10-21.

35. [Tannock et al. (2004). TAX327. NEJM. DOI 10.1056/NEJMoa040720](https://www.nejm.org/doi/full/10.1056/NEJMoa040720). Methods Treatment: ten 3-week cycles in docetaxel/mitoxantrone arms; primary publisher-indexed Methods text; direct publisher access 403; retrieved 2026-10-21.

36. [EAU Prostate Cancer Guidelines 2026](https://d56bochluxqnz.cloudfront.net/documents/full-guideline/EAU-EANM-ESTRO-ESUR-ISUP-SIOG-Guidelines-on-Prostate-Cancer-2026_2026-03-12-221052_zxex.pdf). Table 4.3; §§5.3.3–5.3.4, 5.8.5, 6.3, 6.4.2–6.4.7, 6.6, 6.7.1–6.7.9, 7.4.3–7.4.5; exact setting-specific passages read from full PDF; primary full text; retrieved/read 2026-10-21.
37. [LYNPARZA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=741ff3e3-dc1a-45a6-84e5-2481b27131aa). §§1.7–1.8, 2, 5, 7–8; HRR monotherapy versus BRCA combination, renal adjustment, CBC and interaction management; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
38. [TALZENNA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c6fd147f-a77e-4a0b-9280-e82ecc41b4be). §§1.2, 2.1, 2.3–2.6, 5, 7–8; HRR prostate gene list, prostate-specific dose reductions, CBC/holds; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
39. [RUBRACA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0295d202-1cfe-7659-e063-6294a90a476e). §§1.2, 2, 5.1, 7–8; October 2026 SPL, post-ARPI BRCA mCRPC, plasma-negative reflex tissue, CBC/holds; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
40. [ORGOVYX US prescribing information](https://www.orgovyx.com/content/pdfs/orgovyx-prescribing-information.pdf). §§1–2, 5, 7, 12.3; oral ADT dosing, interruption, interactions and QT monitoring; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
41. [XTANDI US prescribing information](https://www.astellas.us/docs/us/12A005-ENZ-WPI.pdf). §§1–2, 5, 7–8; CRPC/mCSPC/BCR dose, interactions, organ function and safety; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
42. [ZYTIGA US prescribing information](https://www.janssenlabels.com/package-insert/product-monograph/prescribing-information/ZYTIGA-pi.pdf). §§1–2, 5.1–5.4, 7–8; indication-specific prednisone, fasting, liver modifications and monitoring; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
43. [TAXOTERE US prescribing information](https://products.sanofi.us/taxotere/taxotere.html). §§1.3, 2.3, 2.6–2.7, 5.1–5.5, 7; CRPC dose, premedication, liver/count restrictions; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
44. [JEVTANA US prescribing information](https://products.sanofi.us/jevtana/jevtana.html). §§1–2, 4–5, 7–8; post-docetaxel indication, dose, premedication, G-CSF, hepatic/count/neuropathy restrictions; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
45. [AKEEGA US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8245a990-3268-4613-b5c5-9537858a1eb9). §§1–2, 5.1–5.6, 7–8; BRCA2 mCSPC versus BRCA mCRPC, prednisone dose and CBC/BP/LFT schedule; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
46. [PLUVICTO US prescribing information](https://www.novartis.com/us-en/sites/novartis_us/files/pluvicto.pdf). §§1–2, 5, 8, 17; 2026 mAPMN/S and mAPMR indications, PSMA selection, six doses and marrow/renal holds; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
47. [XOFIGO US prescribing information](https://labeling.bayerhealthcare.com/html/products/pi/Xofigo_PI.pdf). §§1–2, 5.1–5.2, 8, 17; symptomatic bone-only/no visceral indication, six doses, count thresholds, abiraterone warning; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
48. [PROVENGE US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8309b497-5d4e-4408-ac0c-2452c11c8a35). §§1–2, 5, 14, 17; asymptomatic/minimally symptomatic mCRPC, leukapheresis, 3 infusions, premedication/observation; US regulatory prescribing information, full text; retrieved/read 2026-10-21.
49. [KEYTRUDA US prescribing information](https://www.merck.com/product/usa/pi_circulars/k/keytruda/keytruda_pi.pdf). §§1 MSI-H/dMMR and TMB-H solid tumors, 2 dosage/modifications, 5 immune-mediated adverse reactions; tissue-agnostic use; US regulatory prescribing information, full text; retrieved/read 2026-10-21.

50. [LUPRON DEPOT US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=cbc8f94e-7330-4465-05ad-16d64493a5dd). §§1, 2.2, 5.1–5.4; advanced prostate indication, 22.5-mg IM 12-week formulation, flare and metabolic/QT precautions; retrieved/read 2026-10-21.
51. [FIRMAGON US prescribing information](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b). §§1–2, 5, 8.6–8.7; 240-mg loading/80-mg maintenance SC, QT and renal/hepatic cautions; retrieved/read 2026-10-21.

52. [Romero-Laorden et al. (2018). Phase II pilot study of the prednisone to dexamethasone switch in mCRPC with limited progression on abiraterone plus prednisone (SWITCH). *British Journal of Cancer*. PMID 30131546. DOI 10.1038/s41416-018-0123-9](https://pmc.ncbi.nlm.nih.gov/articles/PMC6219494/). Full text retrieved through NCBI BioC after PMC browser challenge, 2026-10-26. Methods, Results, Table 2 and Discussion. PSA50 count/percentage discrepancy in the paper is not reproduced.
53. [Khalaf et al. (2019). Optimal sequencing of enzalutamide and abiraterone acetate plus prednisone in mCRPC. *Lancet Oncology*. PMID 31727538. DOI 10.1016/S1470-2045(19)30688-6](https://pubmed.ncbi.nlm.nih.gov/31727538/). [Accepted full manuscript](https://trepo.tuni.fi/bitstream/10024/118711/2/optimal_sequencing_of_enzalutamide_2019.pdf), pp 6–11, 14–21. Retrieved/read 2026-10-26. Publisher link unavailable and no PMC link listed. Methods and outcomes verified against institutional manuscript and PubMed abstract.

54. Fenioux C, Louvet C, Charton E, et al. Switch from abiraterone plus prednisone to abiraterone plus dexamethasone at asymptomatic PSA progression in patients with metastatic castration-resistant prostate cancer. BJU Int. 2019;123:300–306. DOI [10.1111/bju.14511](https://doi.org/10.1111/bju.14511). [PMID 30099821](https://pubmed.ncbi.nlm.nih.gov/30099821/). Primary article full text read via [article PDF mirror](https://rvaprostatecancersupport.org/PDF/2%2021%2022%20BJU%20International.pdf), pp301–304, Methods, Results and Discussion. Retrieved 2026-10-26. Publisher inaccessible. No PMCID identified in targeted search.
55. [NCCN Clinical Practice Guidelines in Oncology, Prostate Cancer v1.2027 (October 12, 2026)](https://www.nccn.org/professionals/physician_gls/pdf/prostate.pdf). Authenticated PDF retrieved October 26, 2026. Steroid-switch subsection MS-64 (PDF p172), references 593–594 on MS-134 (PDF p242). Scoped reference check only.

56. [ESMO 2026 abstract 2216O: phase I JNJ-6143 RIPTAC, NCT06800313.](https://s3.eu-central-1.amazonaws.com/m-anage.com.storage.esmo/static/esmo2026_abstracts/2216O.html.pdf) Primary congress abstract, page 1 Background/Methods/Results/Conclusions; data cutoff March 18, 2026. Retrieved/read 2026-10-28. Historical congress-abstract snapshot; later presenter slides are source 58.

57. [FDA approval notice: talazoparib with enzalutamide for HRR gene-mutated metastatic androgen-pathway-modulation-naive/sensitive prostate cancer, October 26, 2026.](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-talazoparib-enzalutamide-metastatic-androgen-pathway-modulation-naive-or-sensitive) Companion-diagnostic paragraph identifies FoundationOne CDx and FoundationOne Liquid CDx; retrieved/read 2026-10-28. The FDA authorized-device table had not yet been reconciled to the new setting in this run.

58. [Garmezy et al. ESMO 2026 presenter slides: updated JNJ-6143 phase I results, NCT06800313.](https://www.jnjmedicalconnect.com/media/attestation/congresses/oncology/2026/esmo/safety-and-efficacy-of-jnj6143-a-firstinclass-oral-artargeted-regulated-ind.pdf) Primary 13-slide congress deck: pp 4–7 and 9–11; data cutoff September 21, 2026. Retrieved/read 2026-10-29. No randomized comparator, peer-reviewed full publication or fixed total treatment cap reported.
59. [KEYTRUDA US prescribing information, DailyMed setid 9333c79b-d487-4538-a9f0-71b91a02b287](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287). §1.18 Tumor Mutational Burden-High Cancer: unresectable or metastatic TMB-H [≥13 mut/Mb] solid tumors as determined by an FDA-authorized test, progressed following prior treatment with no satisfactory alternative treatment options. Label "Revised: 10/2026"; DailyMed page "Updated October 16, 2026" when viewed. US regulatory prescribing information; §1.18 read 2026-12-14.

## Changelog

- 2026-12-14: Added the treatment-algorithm figure (EP-016), restating the sequencing table, and merged the duplicate sequencing section without changing clinical text. After round-1 independent review, limited enzalutamide + radium-223 to first-line mCRPC (PEACE-3), split pembrolizumab (MSI-H/dMMR) from post-standard-option care, added the taxane-deferral qualifier and a consistent 177Lu-PSMA-617 dose cap, and reworded the Khalaf OS caveat. Corrected the pembrolizumab TMB-high threshold in Approved drugs and regimens to ≥13 mut/Mb by an FDA-authorized test, per the current KEYTRUDA label §1.18 (new source 59). Independent review pending.
- 2026-10-29: Updated JNJ-6143 from the directly retrieved ESMO 2026 presenter deck, including the selected 50-mg RP2D, updated denominators, PSA/RECIST activity, DOR, exposure and treatment-duration limits; preserved the March abstract as a distinct earlier readout and updated paired counseling/conference provenance.
- 2026-10-28: Added source-verified ESMO 2026 JNJ-6143 phase I readout with dose-selected denominators, treatment-duration/DOR limits and no-approval/no-SOC boundary; paired counseling and conference digest updated.

- 2026-10-26: Scoped evidence addition. Added Fenioux steroid-switch cohort identified during NCCN reference cross-check, using the primary article. No other legacy clinical content recertified.
- 2026-10-26: Added source-verified SWITCH and Khalaf sequencing evidence, treatment duration/exposure, safety and counseling. Linked applicability to existing CARD evidence. This scoped update does not recertify unrelated legacy claims.
- 2026-10-21: Reorganized into diagnostic, staging, workup and commercial-test sections; added setting-specific prescribing, regulatory boundaries, monitoring/holds and paired counseling. Newly added practical material source-checked; independent specialist/editor review required before publication. Unchanged legacy claims retain their previous audit scope.
- 2026-10-21: Added disease-state definition/reference scope and reviewed Landmark evidence planned treatment duration, stopping rules and DOR applicability; added verified responder-subset outcomes where available, with explicit source-access limits. Existing efficacy and toxicity estimates were not otherwise re-audited.
- 2026-09-22: Explicit Setting×PSA×Imaging surveillance table (PSA every 4–8 weeks early then q3mo; imaging q8–12 weeks); expanded Biomarkers to five-column clinic/emerging format (BRCA/HRR, MSI/TMB, PSMA, prior ARPI/taxane context, testosterone).
- 2026-09-22: Renamed Upcoming trial results to Upcoming research; reframed for ongoing trials and field direction.
- 2026-09-22: Named comparators or labeled single-arm rates in key monitoring cells; mirrored comparator-named efficacy counseling in the paired dotphrase.
- 2026-09-22: Added line-level source superscripts ([^n]) linked to numbered Sources.
- 2026-09-22: Added Surveillance and treatment de-escalation section; strengthened quantified benefit counseling in dotphrase.
- 2026-09-21: Replaced grouped monitoring with pivotal rates for each listed ARPI, taxane, radioligand, PARP, and radium-223 regimen.
- 2026-09-21: Added a prior-exposure sequencing table and regimen-level on-treatment monitoring for ADT/ARPI, taxane, radioligand, PARP, radium-223, and pembrolizumab pathways.
- 2026-09-21: Renamed the prospective-evidence section to Upcoming trial results.
- 2026-09-21: Removed Bottom line; added a compact Guidelines table and disease → setting page framing. No treatment recommendations or trial statistics changed.
- 2026-09-21: Weekly skim — no practice-changing updates since last review.
- 2026-09-14: added landscape table with both-arm outcomes and HRs from named-trial PubMed abstracts; PEACE-3 OS and PSMAfore rPFS included; PARP labels flagged as biomarker-restricted
- 2026-09-14: expanded from stub to living clinic brief (qualitative SOC and trial names; numbers deferred to primary sources)
- 2026-10-19: Expanded setting-specific commercial testing, indications, evidence boundaries and paired counseling.


- 2026-10-21: Independent review corrected surveillance provenance, component-specific holds and the indication for dental assessment.

- 2026-10-21: Independent review clarified hematologic threshold units and olaparib drug-induced liver injury monitoring.

- 2026-10-21: Independent journal-editor review consolidated repeated prose and paired counseling while retaining setting-specific guidance, source limits and prescribing details.

- 2026-10-26: Reorganized landmark tables with explicit takeaway/interpretation columns. Existing clinical review scope and source-access limits retained.
