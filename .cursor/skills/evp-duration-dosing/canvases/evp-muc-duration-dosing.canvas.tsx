import {
  Callout,
  Card,
  CardBody,
  CardHeader,
  Divider,
  Grid,
  H1,
  H2,
  H3,
  Pill,
  Row,
  Stack,
  Stat,
  Table,
  Text,
} from "cursor/canvas";

const SNAPSHOT = "2026-12-14";
const NEXT_DUE = "2027-06-14";

const LANDSCAPE_HEADERS = [
  "Source",
  "Design / N",
  "Duration or dose finding",
  "Status",
];

const LANDSCAPE_ROWS = [
  [
    "EV-302 / KEYNOTE-A39 (Powles 2024)",
    "Phase 3 RCT, 886 1L la/mUC",
    "EV 1.25 mg/kg D1/D8 + pembro 200 mg D1 q21d to PD/toxicity. Pembro cap 35 cycles. No EV cap. Median 12 combo cycles (1-46) vs chemo 6. Median combo duration 9.4 mo. Grade >=3 TRAE 55.9% vs 69.5%.",
    "journal PMID 38446675",
  ],
  [
    "EV-302 2.5-year update",
    "Same RCT, median f/u 2.5 y",
    "Median OS 33.8 vs 15.9 mo (HR 0.51). PFS 12.5 vs 6.3 mo (HR 0.48). Grade >=3 TRAE 57.3% vs 69.5%.",
    "journal PMID 40460988",
  ],
  [
    "EV-302 3.5-year + CR conversion",
    "Same RCT, median f/u 42.8 mo; CR cutoff Aug 8, 2024",
    "OS 33.6 vs 15.9 mo (HR 0.53); 42-mo OS 44.0% vs 24.6%. First PR ~2.1 mo. Median time to CR 4.3 mo. 66.2% of CRs converted from PR after median +5 EV cycles (IQR 3-8). Median EV cycles before CR 6; median total EV in CRs 13. 42-mo OS in CRs 83.6%.",
    "congress ASCO 2026 #4507",
  ],
  [
    "EV-103 / KEYNOTE-869 cohort A 5-year",
    "Phase 1b/2, n=45 cisplatin-ineligible 1L",
    "Same 1.25 + 200 mg q3w schedule. Median f/u 62.1 mo. ORR 73.3%. Median OS 26.1 mo. Estimated 5-year OS 41.5%. No new safety signal.",
    "journal PMID 42155320",
  ],
  [
    "Li Fox Chase discontinuation",
    "Single-center retrospective, 147 EV or EV+P; 73 held EV >=8 wk",
    "1-y alive and treatment-free 68.9% after EV+P vs 41.9% after EV alone. EV duration did not predict treatment-free interval; CR vs PR did. Rechallenge n=23: PR 21.7%, SD 30.4%, PD 47.8%.",
    "journal PMID 42618453",
  ],
  [
    "Flatiron 1L time on treatment",
    "US EHR, n=510 1L EV+P",
    "Median real-world time on treatment 7.5 mo (IQR 6.4-8.7) vs 9.4 mo in EV-302. 60.4% had discontinued by cutoff.",
    "journal PMID 42727307",
  ],
  [
    "GUARDIANS German RWE",
    "25 hospitals, n=468 EVP",
    "Median combo duration 3.2 mo (IQR 1.7-6.5). Any-component duration 5.5 mo. 95.6% started EV 1.25. EV dose reductions 40.4%.",
    "journal PMID 42437411",
  ],
  [
    "EV+P exposure-response",
    "PK/ER, EV-103 n=121 and EV-302 n=432",
    "Higher early-cycle EV exposure associated with higher ORR. Later dose modifications did not erase attained responses. Supports start 1.25 mg/kg then protocol dose mods.",
    "journal PMID 42717277",
  ],
  [
    "Alberta start-dose RWE",
    "Multicenter retrospective, n=60 1L EV+P",
    "Start 1.25 (n=46) vs 1.0 (n=14) associated with better PFS (HR 0.30) and OS (HR 0.32). Dose reductions 62%, delays 43%, discontinuation 38%. Observational; small reduced-dose n.",
    "journal PMID 42782889",
  ],
  [
    "Otani chronological age",
    "Multicenter retrospective, n=190 1L EV+P",
    "Increasing age associated with initial EV dose reduction. Adjusted age-PFS HR 0.877 per 10 years (95% CI 0.626-1.228). Not an independent PFS penalty. Associations with severe toxicity and AE discontinuation were imprecise.",
    "journal PMID 43147390",
  ],
  [
    "Fox Chase RDI-3 / RDI-6",
    "Single-center EV+P n=104",
    "RDI through cycle 3 or 6 not associated with PFS or OS (adjusted landmark Cox).",
    "congress ASCO GU 2026 #689",
  ],
  [
    "UNITE on-treatment reductions",
    "Multisite, n=360 EV+P without upfront reduction",
    "Early/late EV reductions: efficacy maintained. Apparent survival advantage for reductions not consistent in landmark analyses (immortal-time / selection).",
    "congress ASCO 2026 #4565",
  ],
  [
    "UNITE upfront start <1.25",
    "Multisite, n=456; 96 (21%) started <1.25",
    "ORR 28% vs 60%. Unadjusted PFS/OS shorter; MVA PFS/OS not significant. ORR remained lower after adjustment.",
    "congress ASCO GU 2026 #696",
  ],
  [
    "Mar ultra-elderly (>=80 y)",
    "Retrospective n=29 EV +/- P",
    "Only 20.7% started 1.25; most started 1.0 or lower. ORR 57.7%. No grade 4-5 TRAE.",
    "journal PMID 42612175",
  ],
  [
    "Two-weekly EV+P",
    "Retrospective n=20",
    "ORR 75%. Hypothesis-generating schedule change only.",
    "journal PMID 42521985",
  ],
  [
    "Miyake initial RDI / dose omission",
    "Int J Urol 2026; first-line EV+P",
    "Indexed exploratory analysis of initial relative dose intensity and EV dose omission. PubMed has no abstract; Wiley full text was not retrieved at this snapshot. No numbers cited.",
    "journal PMID 43146554 (no numbers retrieved)",
  ],
  [
    "EV monotherapy TGI model",
    "EV-201 / EV-301 monotherapy, n=603",
    "Start 1.25 maximized simulated response. Mods at/after cycle 3 had limited impact. Context only; not EV+P.",
    "journal PMID 42466532",
  ],
];

const CR_HEADERS = [
  "Metric",
  "All EV+P CR (n=133)",
  "EV+P CR after PR (n=88)",
];

const CR_ROWS = [
  ["Median OS", "NE", "NE"],
  ["42-month OS", "83.6%", "82.4%"],
  ["Median time to CR", "4.3 mo (IQR 2.2-8.4)", "6.6 mo (IQR 4.3-12.1)"],
  ["Time to first PR", "-", "2.1 mo (IQR 1.9-2.2)"],
  ["EV cycles before CR", "6 (IQR 3-9)", "8 (IQR 6-11.5)"],
  ["Additional EV cycles PR to CR", "-", "5 (IQR 3-8)"],
  ["Median total EV cycles", "13 (IQR 8-28)", "15 (IQR 9-30)"],
  ["Median total pembro cycles", "28 (IQR 10-35)", "31 (IQR 12.5-35)"],
];

const DOSE_HEADERS = ["Question", "Finding", "How to use it", "Status"];

const DOSE_ROWS = [
  [
    "Start below 1.25 mg/kg?",
    "UNITE ORR 28% vs 60%. Alberta start 1.25 vs 1.0: better PFS/OS. E-R: higher early exposure, higher ORR. GUARDIANS: 95.6% started 1.25.",
    "Start 1.25 unless frail/ultra-elderly. Upfront reduction is not the same as later reduction.",
    "congress + journal",
  ],
  [
    "Reduce after early cycles for AE?",
    "E-R: later mods did not erase responses. UNITE on-treatment DR: efficacy maintained. RDI-3/RDI-6: no PFS/OS link.",
    "After cycle 3, reduce or hold EV for AE rather than stop the regimen.",
    "journal + congress",
  ],
  [
    "Stop EV at first PR?",
    "66.2% of CRs converted from PR after median +5 EV cycles. First PR clusters at ~3 cycles; CR later.",
    "Do not stop at first PR if the goal is CR.",
    "congress #4507",
  ],
  [
    "Hold EV after CR or neuropathy, continue pembro?",
    "Selected patients, EV held >=8 wk: 1-y treatment-free 68.9% after EV+P. Duration of EV did not predict TFI; CR did.",
    "Reasonable selected-patient practice. Not a randomized de-escalation protocol.",
    "journal PMID 42618453",
  ],
];

export default function EvpMucDurationDosing() {
  return (
    <Stack gap={24}>
      <Stack gap={8}>
        <H1>EV+P duration and dosing in la/mUC</H1>
        <Row gap={8} align="center" wrap>
          <Pill tone="info" active>
            Snapshot {SNAPSHOT}
          </Pill>
          <Pill tone="neutral">Refresh due {NEXT_DUE}</Pill>
          <Pill tone="warning">No 3-vs-6-cycle EV+P RCT</Pill>
        </Row>
        <Text tone="secondary">
          Metastatic / locally advanced urothelial carcinoma only. Not
          perioperative MIBC (EV-303 / EV-304 sandwich cycles). Numbers are from
          retrieved abstracts, PMC full text, or congress abstract text.
          Secondary news is a pointer only.
        </Text>
      </Stack>

      <Grid columns={4} gap={12}>
        <Stat value="12" label="Median EV+P cycles in EV-302 (range 1-46)" />
        <Stat
          value="33.6 vs 15.9 mo"
          label="3.5-y median OS EV+P vs chemo (congress)"
          tone="success"
        />
        <Stat
          value="66.2%"
          label="CRs that converted from PR with more EV"
          tone="info"
        />
        <Stat
          value="7.5 mo"
          label="Flatiron real-world time on 1L EV+P"
        />
      </Grid>

      <Callout tone="info" title="Clinic take">
        Start 1.25 mg/kg unless frail or ultra-elderly. Do not stop at first PR
        if aiming for CR. After cycle 3, reduce or hold EV for adverse events
        rather than abandon. Holding EV for CR or neuropathy and continuing
        pembrolizumab is selected-patient observational practice, not a
        trial-proven de-escalation protocol.
      </Callout>

      <Stack gap={8}>
        <H2>What the duration question is</H2>
        <Text>
          EV-302 treated to progression or toxicity, with a pembrolizumab cap of
          35 cycles and no EV cycle cap. There is still no randomized comparison
          of 3 versus 6 EV+P cycles in mUC. DISCUS compared 3 versus 6 platinum
          cycles then avelumab, not EV+P. IMPROEV (NCT07221942) is recruiting as
          a single-arm 6-cycle EV+P induction then pembrolizumab maintenance
          study.
        </Text>
      </Stack>

      <Stack gap={8}>
        <H2>Evidence landscape</H2>
        <Table
          headers={LANDSCAPE_HEADERS}
          rows={LANDSCAPE_ROWS}
          rowTone={[
            "success",
            "success",
            "warning",
            "info",
            "info",
            "info",
            "info",
            "success",
            "info",
            "info",
            "warning",
            "warning",
            "warning",
            "neutral",
            "neutral",
            "neutral",
            "neutral",
          ]}
          striped
          stickyHeader
        />
        <Text size="small" tone="secondary">
          Source: PubMed eutils + PMC full text where a PMCID existed, and ASCO
          / ASCO GU meeting abstracts. Snapshot {SNAPSHOT}. Congress rows are
          labeled congress. GU Oncology Now 2026-05-31 points to abstract 4507
          and is not a number source. PMID 43146554 is listed without numbers
          because no abstract or full text was retrieved.
        </Text>
      </Stack>

      <Stack gap={8}>
        <H2>Complete-response timing (EV-302 3.5-year)</H2>
        <Text>
          Among EV+P complete responders, two-thirds first had a partial
          response. Additional EV after that first PR is the duration signal
          if the goal is CR.
        </Text>
        <Table headers={CR_HEADERS} rows={CR_ROWS} striped />
        <Text size="small" tone="secondary">
          Source: Powles et al., ASCO 2026 abstract 4507 (J Clin Oncol 44, 2026
          suppl 16). Congress report; primary journal update of these CR-timing
          numbers not found at this snapshot.
        </Text>
      </Stack>

      <Card>
        <CardHeader trailing={<Pill tone="info">dosing</Pill>}>
          Start full dose versus reduce later
        </CardHeader>
        <CardBody>
          <Stack gap={12}>
            <H3>On-treatment reduction is not upfront reduction</H3>
            <Text>
              Peer-reviewed EV+P exposure-response (PMID 42717277) supports
              starting 1.25 mg/kg. Higher early-cycle exposure tracked with
              higher ORR; subsequent protocol dose modifications did not erase
              responses already attained. UNITE and Fox Chase RDI data are
              congress-only and concern on-treatment intensity, not starting
              below 1.25. Age associated with a lower starting dose (Otani PMID
              43147390) is not the same as an independent PFS penalty.
            </Text>
            <Table headers={DOSE_HEADERS} rows={DOSE_ROWS} striped />
            <Text size="small" tone="secondary">
              Source: Chudasama et al. Clin Pharmacol Ther 2026 PMID 42717277
              (PMC full text); Sayed et al. Curr Oncol 2026 PMID 42782889 (PMC
              full text); Zschabitz et al. Cancer Immunol Immunother 2026 PMID
              42437411 (PMC full text); Otani et al. Target Oncol 2026 PMID
              43147390 (abstract); ASCO GU 2026 #689; ASCO 2026 #4565; ASCO GU
              2026 #696. Snapshot {SNAPSHOT}.
            </Text>
          </Stack>
        </CardBody>
      </Card>

      <Divider />

      <Stack gap={4}>
        <H2>Still missing</H2>
        <Text>
          No randomized 3-versus-6-cycle EV+P trial in metastatic or locally
          advanced urothelial carcinoma as of {SNAPSHOT}. IMPROEV is a
          recruiting single-arm induction-then-maintenance study, not that RCT.
          Peer-reviewed publication of the EV-302 3.5-year CR-conversion table
          was not found; those numbers remain congress-only.
        </Text>
        <Text tone="secondary" size="small">
          SmartPhrase .evpdose. Next evidence refresh due {NEXT_DUE}.
        </Text>
      </Stack>
    </Stack>
  );
}
