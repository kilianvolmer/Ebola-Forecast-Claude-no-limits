# BDBV 2026 DRC outbreak — forecast reasoning, sources and reconciliations

**`forecast_date` 2026-10-06 · `anchor_date` 2026-10-04 (end of epi week 40) · `country` DRC**

Eleventh weekly run. Five deliverables, all at `forecasts/all/<category>/2026-10-06_full.csv`.
Every value is produced by the code in `reasoning/code/`:

| file | what it is |
|---|---|
| `reasoning/code/bdbv_model.py` | the Monte-Carlo engine and the five emitters (pure stdlib, unchanged) |
| `reasoning/code/run_2026_10_06.py` | every input and every judgment call, as a named parameter |
| `reasoning/code/validate_2026_10_06.py` | the specification's constraints, re-checked against the emitted CSVs |

```sh
python3 reasoning/code/run_2026_10_06.py        # rebuild the five CSVs
python3 reasoning/code/validate_2026_10_06.py   # re-check every constraint
```

`N_PATHS = 200000`, `SEED = 20261006`, no external dependencies, so every published number
is reproducible to the digit.

> **Format note.** This run emits the specification's **nineteen** quantile columns
> (`lo90 … lo10, median, hi10 … hi90`), as the 2026-09-29 run did. The nine runs from
> 2026-07-28 to 2026-09-22 emit five and are left exactly as published, so
> `scripts/validate_forecasts.py` still passes on them; this run is built and checked by the
> two scripts above instead.

---

## 0. Headline

**The decline called by the last two runs is over. Week 40 rebounded, and the last run's 90%
interval did not contain the outcome on either metric.**

Week 40 comes in at **456 confirmed cases / 227 confirmed deaths** (five days observed, Saturday
and Sunday imputed) against week 39's now-observed **383 / 192** — up **17.5%** and **16.8%**.
The imputation-free Monday–Friday like-for-like comparison is **256 → 326 = ×1.273** on cases and
**120 → 156 = ×1.300** on deaths, so the rebound is *larger* in the observed part of the week than
in the week as a whole.

Four things make the rebound a real change in transmission rather than a counting artefact, and
all four are primary-sourced:

1. **Test positivity rose in both major provinces while sample volume fell.** Ituri 15.4% → 18.0%
   on 225 → 209 samples/day; Nord-Kivu 9.8% → 15.4% on 167 → 150/day; nationally 13.3% → 16.7%
   on 418 → 391/day. This is the exact mirror of the test that carried the last two runs' decline
   call. A rise in counts produced by *more* testing shows falling positivity; positivity rising
   on falling volume means the reported rise, if anything, **understates** the rise in incidence.
2. **A new health zone, the first in sixteen days: Alimbongo (Nord-Kivu)**, 2 October, 4 confirmed
   cases including 2 deaths. 63/167 → **64/167**; Nord-Kivu goes to 17 of its own 34 zones.
3. **Nord-Kivu has taken over as the engine.** Monday–Friday provincial increments: Nord-Kivu
   81 → 116 (**×1.432**), Ituri 151 → 188 (×1.245). On 2 October **Nord-Kivu reported more new
   cases than Ituri for the first time in this series** (33 vs 28) and Ituri's share of new cases
   fell to 42.4%. Beni went 343 → 376 cumulative in five days.
4. **Surveillance degraded in the province that is growing.** National contact follow-up fell to
   **73.1%** on 2 October, a series low, driven by **Nord-Kivu at 60.2%** (8,793/14,595), down
   from 78.5% the day before. Alert verification collapsed to **57.9%** on 30 September.

Three things changed in how this run is built, and each is a direct response to a specific error:

- **The ±70/30 directional weighting is retired.** The 2026-09-22 run put 70% on the no-change
  null and forecast 455 against a realised 383. The 2026-09-29 run reversed to 70% on
  continuation and forecast 333 against a realised ~456 — **a ratio of 1.37, outside its own 90%
  band on both metrics**. Two consecutive out-of-band misses *in opposite directions* are the
  signature of extrapolating the latest step in a mean-reverting series. The lag-1
  autocorrelation of this series' residuals around trend is **−0.155** (cases) and **−0.183**
  (deaths): a big step is more often followed by a step back. This run blends 40% no-change,
  40% trend reversion, 20% continuation.
- **The bands are widened.** Ten resolved +1 pairs now give a forecast log-sd of **0.224**; the
  last run targeted 0.185 and missed. This run targets **0.209**.
- **This run agrees with the published model instead of diverging from it.** epiforecasts
  forecast **449** new confirmed cases (90% PI 311–616) for the week ending 4 October from a
  27 September cut; the realised value is ~456 — essentially exactly on its median, while this
  series forecast 333. Rescaled, its path for the weeks ending 11/18/25 October is 431/425/415;
  this run's central path is 442/426/409. Within 3% at every horizon.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

All current-outbreak counts are taken from the **DRC national daily situation reports** published
by the **Institut National de Santé Publique (INSP)**, `insp.cd`, as the task requires, because
the forecasts are scored against that series. Each day is read from its own PDF with
`pdftotext -layout`; the PDF's own reporting-date field is used as the reporting date. **Both the
research pass and the main session extracted these independently and agree digit for digit.**

| Reporting date | SitRep | URL | Cum. cases | Cum. deaths | Stated 24h new (cases / deaths = community + CTE) | Stated CFR |
|---|---|---|---|---|---|---|
| Sun 27 Sep 2026 | N°136 | [`SitRep_MVEBDB_136_27_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_136_27_09_2026.pdf) | 8,116 | 3,924 | +49 / +23 (18 + 5) | 48.3% |
| Mon 28 Sep 2026 | N°137 | [`…_137_28_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_137_28_09_2026.pdf) | 8,171 | 3,954 | +55 / +30 (17 + 13) | 48.4% |
| Tue 29 Sep 2026 | N°138 | [`…_138_29_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_138_29_09_2026.pdf) | 8,224 | 3,982 | +53 / +28 (22 + 6) | 48.4% |
| Wed 30 Sep 2026 | N°139 | [`…_139_30_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_139_30_09_2026.pdf) | 8,300 | 4,018 | +76 / +36 (28 + 8) | 48.4% |
| Thu 1 Oct 2026 | N°140 | [`…_140_01_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_140_01_10_2026.pdf) | 8,376 | 4,042 | +76 / +24 (19 + 5) | 48.3% |
| Fri 2 Oct 2026 | N°141 | [`…_141_02_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf) | 8,442 | 4,080 | +66 / +38 (22 + 16) | 48.3% |
| Sat 3 Oct 2026 | N°142 | **not published as of 2026-10-06** | — | — | — | — |
| Sun 4 Oct 2026 | N°143 | **not published as of 2026-10-06** | — | — | — | — |

*Publication dates are the PDFs' own `Date de publication`: 28 Sep, 29 Sep, 30 Sep, 1 Oct, 2 Oct
and 3 Oct respectively — one day after each reporting date. WordPress upload timestamps (media
API `date_gmt`) are 2026-09-29T11:58, 2026-10-01T04:42, 2026-10-01T04:44, 2026-10-02T22:30,
2026-10-02T22:33 and 2026-10-04T09:21. Files retrieved 2026-10-06.*

**N°141's title line carries a typo** — `SitRep N°141/MVE-BDBV/01/10/2026`, repeating N°140's
date — while its body gives `Date du rapport : 02 octobre 2026` and its filename is
`…_141_02_10_2026.pdf`. The body date is used.

**Audit: zero silent retrospective additions, on a 40-day window.** The full daily series was
reconstructed from SitReps N°101–N°141 (23 August – 2 October; N°094–N°100 are no longer served
by `insp.cd`). On **all 40 consecutive daily transitions** the change in the national cumulative
equals that SitRep's own stated 24-hour count, for both metrics, and the provincial deltas equal
each province's own stated 24-hour figure and sum to the national total. The week-40 chain reads
8,116 →+55→ 8,171 →+53→ 8,224 →+76→ 8,300 →+76→ 8,376 →+66→ 8,442 on cases and
3,924 →+30→ 3,954 →+28→ 3,982 →+36→ 4,018 →+24→ 4,042 →+38→ 4,080 on deaths.

**Two SitReps for 3 and 4 October do not exist.** Verified five ways: the `insp.cd` media REST
API returns no SitRep asset newer than `SitRep_MVEBDB_141_02_10_2026.pdf` (uploaded
2026-10-04T09:20:50) across six pages of 100; the posts API's newest SitRep post is N°141; the
search API's highest result is N°141; direct probes of eleven filename variants for N°142/143/144
all return **HTTP 404** (with N°141 as a 200 positive control); and the site was demonstrably
publishing on 5 October (three weekly epidemiological-profile PDFs uploaded 15:10–15:26). The gap
is a publication-calendar event, not a site outage — but note that INSP's usual lag is two days
and batches two SitReps at a time, so N°142/143 were due around 4–5 October and are now **longer
overdue than at any point in the preceding three weeks**.

### 1.2 The weekend imputation — larger this week, and flagged as such

`WEEKEND_RATIO_* = week total ÷ (Mon–Fri total)`, measured on the five fully observed weeks in
the reconstructed daily series:

| week | Mon–Fri cases | week | ratio | Mon–Fri deaths | week | ratio |
|---|---|---|---|---|---|---|
| wk35 | 361 | 516 | 1.4294 | 182 | 270 | 1.4835 |
| wk36 | 422 | 586 | 1.3886 | 184 | 276 | 1.5000 |
| wk37 | 427 | 572 | 1.3396 | 211 | 284 | 1.3460 |
| wk38 | 356 | 475 | 1.3343 | 166 | 222 | 1.3373 |
| wk39 | 256 | 383 | 1.4961 | 120 | 192 | 1.6000 |
| **5-week mean** | | | **1.39759** (sd 0.0674) | | | **1.45337** (sd 0.1113) |

```
cases   326 × 1.39759 = 455.6  ->  Sat+Sun 130,  WEEK 40 = 456
deaths  156 × 1.45337 = 226.7  ->  Sat+Sun  71,  WEEK 40 = 227
```

No shade is applied in either direction. The last run's single-day Sunday imputation came in at
46 cases against an observed 49 (−6%) and 29 deaths against an observed 23 (+26%) — errors of
**opposite sign**, which is no evidence of a systematic bias in either metric.

**Anchor: 8,572 confirmed cases / 4,151 confirmed deaths at Sunday 4 October 2026**, implied CFR
48.43%, consistent with the 48.3–48.4% INSP printed every day of the week. DRC reports zero
probable cases and zero probable deaths nationally — the word "probable" does not occur anywhere
in SitReps N°135–141 — so confirmed = total on the published basis.

**Two of seven days are imputed (29% of the week) against one of seven last week, and they are
the two highest-variance days.** A ±1 sd move in `WEEKEND_RATIO_CASES` moves the week to 434–478;
a ±1 sd move in `WEEKEND_RATIO_DEATHS` moves it to 210–244. **Every substantive conclusion in §0
is therefore stated on the imputation-free Monday–Friday comparison**, which contains no imputed
day at either end and gives a *larger* rebound (×1.273 / ×1.300) than the imputed week does
(×1.175 / ×1.168).

### 1.3 The weekly series, and the correction to week 39

De-contaminated weekly-new confirmed, Monday–Sunday, report-date basis:

| wk33 | wk34 | wk35 | wk36 | wk37 | wk38 | wk39 | wk40 |
|---|---|---|---|---|---|---|---|
| 640 / 364 | 563 / 302 | 516 / 270 | 586 / 276 | 572 / 284 | 475 / 222 | **383 / 192** | **456 / 227** |

Case log-steps: −0.128, −0.087, +0.127, −0.024, −0.186, −0.215, **+0.175**.
Death log-steps: −0.187, −0.112, +0.022, +0.029, −0.246, −0.145, **+0.168**.

**Week 39 is corrected** from the 380 / 198 the 2026-09-29 run published with an imputed Sunday to
the observed **383 / 192**; its anchor is corrected from 8,113 / 3,930 to **8,116 / 3,924**.
N°136 published at 2026-09-29T11:58, hours after that forecast.

Weeks 35–39 were recomputed from the primary daily series this run and reproduce the previously
published values exactly. **Weeks 33 and 34 are carried forward and could not be re-verified** —
SitReps N°094–N°100 are no longer served by `insp.cd` — and nothing in this run depends on them
beyond the eight-week trend slope, which moves by less than 0.003/week if they are dropped.

### 1.4 Provincial decomposition (Monday–Friday, imputation-free)

| province | wk39 Mon–Fri | wk40 Mon–Fri | factor | cum. cases @ 2 Oct | cum. deaths @ 2 Oct | CFR |
|---|---|---|---|---|---|---|
| **Nord-Kivu** | 81 | **116** | **×1.432** | 1,657 | 979 | **59.1%** |
| **Ituri** | 151 | **188** | ×1.245 | 6,370 | 2,933 | 46.0% |
| Haut-Uélé | 17 | 17 | ×1.00 | 352 | 146 | 41.5% |
| Tshopo | 4 | 5 | ×1.25 | 48 | 16 | 33.3% |
| Bas-Uélé | 2 | 0 | — | 10 | 4 | 40.0% |
| Sud-Kivu | 0 | 0 | — | 3 | 1 | 33.3% |
| Sud-Ubangi | 1 | 0 | — | 2 | 1 | 50.0% |
| **National** | **256** | **326** | **×1.273** | **8,442** | **4,080** | **48.3%** |

The provincial table closes to the national total exactly on every day. Scaled to full weeks the
provincial trajectories are:

- **Ituri (75.5% of the cumulative epidemic) is on a plateau, not a rebound**: ~294, 288, 235, 263
  over weeks 37–40. Its week-39 dip is the outlier.
- **Nord-Kivu has a genuine V**: ~242, 144, 116, 162. It fell by half and has recovered a third
  of the fall in one week.
- **Haut-Uélé is flat** at ~24/week; Tshopo is small and noisy (Mangobo, where N°136 and N°138
  both record *"deux cas confirmés évadés du CTE restent signalés à domicile"*).

**Geographic spread restarted.** Every SitRep from 27 to 1 October states that no new health zone
was touched; **N°141 (2 Oct) states: *"Nouvelle zone de santé touchée : Alimbongo (Nord-Kivu),
avec 4 cas confirmés dont 2 décès"*** and *"Avec l'ajout de la zone de santé d'Alimbongo au
Nord-Kivu, 64 zones de santé sur 167 (38,3 %), réparties dans sept provinces, ont été touchées
depuis le début de l'épidémie."* The health-*area* count stayed frozen at 246/3,104 even in N°141,
i.e. that denominator is stale and should not be read as "no new areas".

### 1.5 Surveillance process indicators, week 40

| date | SitRep | alerts received | % verified | validated suspects | contacts seen / under follow-up | follow-up rate | in isolation | cum. cured |
|---|---|---|---|---|---|---|---|---|
| 27 Sep | N°136 | 1,812 | 98.2% | 283 | — | 75.9% | 817 | 2,088 |
| 28 Sep | N°137 | 2,621 | 96.9% | 420 | 24,717 / 30,159 | 82.0% | 759 | 2,105 |
| 29 Sep | N°138 | 1,971 | 100.0% | 334 | 24,206 / 30,751 | 78.7% | 851 | 2,121 |
| 30 Sep | N°139 | 2,688 | **57.9%** | 425 | 26,089 / 32,363 | 80.6% | 842 | 2,162 |
| 1 Oct | N°140 | 2,402 (table: 2,441) | 99.6% | 514 | 25,277 / 31,092 | 81.3% | 869 | 2,182 |
| 2 Oct | N°141 | 2,493 | 99.9% | 405 | 23,876 / 32,654 | **73.1%** | 846 | 2,213 |

The follow-up rate recovered mid-week and then **collapsed on the last day, to the series low**,
and the collapse is provincial: N°141 gives *"60,2% (8 793/14 595) au Nord Kivu"*, down from 78.5%
the day before, in the week Nord-Kivu became the leading source of cases. N°141's own narrative
contradicts itself here — *"soit une proportion de suivi de 73,1%, est inférieure à celle de la
veille (73,1%)"* — the previous day was 81.3%, so the drop is real and larger than the text says.

### 1.6 Laboratory volume and positivity — the decisive test, run again

| province | wk39 positivity (samples/day) | wk40 Mon–Fri positivity (samples/day) | change |
|---|---|---|---|
| Ituri | 15.4% (~225) | **18.0%** (1,046 / 5 = 209) | +2.6 pp on **−7%** volume |
| Nord-Kivu | 9.8% (~167) | **15.4%** (752 / 5 = 150) | +5.6 pp on **−10%** volume |
| National | 13.3% (~418, Mon–Sat) | **16.7%** (1,957 / 5 = 391) | +3.4 pp on **−6%** volume |

Daily national positivity across the week: 18.1%, 14.5%, 16.2%, 16.0%, 16.8%, **20.4%**. Every
stated percentage reproduces exactly from the published positives/samples, and the provincial
sample counts sum to the stated national total on every day.

**This is the same diagnostic that justified the last two runs' decline call, and it has flipped
sign in both major provinces simultaneously.** It is the single strongest piece of evidence in
this run.

### 1.7 Ascertainment-quality indicators that moved against the response

| indicator | week 39 | week 40 | source |
|---|---|---|---|
| post-mortem-only detection (corpse swabs ÷ confirmations) | 30.5% | **33.1%** (108 / 326) | INSP daily laboratory tables, "vivants et décès" split |
| community share of confirmed deaths | 64.0% (110 / 172, six days) | **69.2%** (108 / 156) | INSP daily "dont N décès communautaires" |
| national contact follow-up (last day) | 74.7% | **73.1%** | N°135 / N°141 |
| alert verification (worst day) | 89.1% | **57.9%** | N°135 / N°139 |

### 1.8 Independent cross-validation of the series

Every international source published in the window reproduces the INSP daily bulletin faithfully.
**No source disagrees with INSP on a matching date.**

| Source | Published | Data cut | Cases / deaths | Verdict |
|---|---|---|---|---|
| [ECDC live outbreak page](https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda) | 5 Oct 2026 16:30 | 2 Oct | 8,442 / 4,080 | **exact match**, incl. all seven provinces, 64/167 zones, 846 isolated, 2,213 recovered, 73.1% follow-up |
| [ECDC CDTR week 40](https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-40-2026.pdf) | 2 Oct 2026 | 29 Sep | 8,224 / 3,982 | **exact match**, incl. 851 isolated, 2,121 recovered, 78.7% follow-up, seven-province table |
| [IOM Multi-Country Situation Report No. 20](https://reliefweb.int/report/democratic-republic-congo/iom-multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-20-21-27-september-2026) | 2 Oct 2026 | 27 Sep | 8,116 / 3,924 | **exact match**, incl. CFR 48.3%, 49 new / 23 deaths with 18 community, 75.9% follow-up |
| OCHA, *RDC – Épidémie de MVE – Aperçu de la situation, semaine 40* | 5 Oct 2026 | 2 Oct (SitRep N°141) | 8,442 / 4,080 | **exact match** |
| [Actualité.cd](https://actualite.cd/2026/10/02/rdc-ebola-le-bilan-depasse-les-4-000-morts-selon-linstitut-national-de-sante-publique) | 2 Oct 2026 | 30 Sep | 8,300 / 4,018 | **exact match**, incl. 2,162 cured, 842 isolated, 80.6% follow-up |
| [Al Jazeera](https://www.aljazeera.com/news/2026/9/28/ebola-cases-surpass-8000-as-drc-struggles-to-control-outbreak) | 28 Sep 2026 | 26 Sep | 8,067 / 3,901 | **exact match** |

**What does NOT exist in the window**, each verified by direct probe rather than assumed:
WHO AFRO Weekly External Situation Report **20 and 21** (the AFRO publications listing and the
SitRep-19 sidebar both end at "Report 19, Data as of 20 September 2026"); WHO **DON619+**
(`2026-DON619/620/621/622` all HTTP 404; DON618 of 25 Sep is the latest); Africa CDC **Epidemic
Intelligence Weekly Report** for 27 Sep or 4 Oct (the September download page carries only two
PDFs, Date of Issue 2026-09-13 and 2026-09-20; the October URL 404s); **ECDC CDTR week 41**
(due ~9 Oct); **IOM Multi-Country Situation Report No. 21**; and any **epiforecasts** build with a
data cut on or after 29 September. *WHO AFRO's Weekly Bulletin on Outbreaks is recorded as
**unverified rather than absent**: `iris.who.int` returns HTTP 403 to this environment.*

**That absence is itself a finding.** Four of the five agency series that would normally
cross-check a week-40 turn are overdue, so this run leans harder on the primary daily SitReps and
on ECDC's live page than any previous run in this series.

### 1.9 The weekly series is vintage-dependent — a finding that matters for deliverable 5

OCHA's week-40 situation overview (5 Oct, built from INSP SitRep N°141) prints the weekly bars as:

| S.36 | S.37 | S.38 | S.39 | S.40* |
|---|---|---|---|---|
| 586 / 276 | 572 / 284 | **414 / 189** | 383 / 192 | 326 / 156 |

\* partial, 28 Sep – 2 Oct.

Weeks 36, 37, 39 and the partial 40 match the report-date series **exactly**. Week 38 does not:
OCHA gives **414 / 189** where the 20 September vintage of the same INSP series gives **475 / 222**,
while the 20 September *cumulative* is untouched at 7,733 / 3,732. Africa CDC's EIWR of 20
September prints the same week as **388 / 187**. **Three vintages of one week: 475, 414, 388.**
OCHA's own footnote gives the mechanism verbatim:

> *"Les variations observées intègrent des harmonisations rétrospectives. Les données ont
> également été révisées, entraînant une légère hausse des cumuls. Ces écarts ne reflètent donc
> pas uniquement une augmentation récente de la transmission."*

**This run forecasts the report-date series.** The task specifies `cumulative` as "the reported
cumulative count on `horizon_date`", and the report-date series is the one that reconciles
digit-for-digit with ECDC, OCHA, IOM and Actualité.cd on every matching date. The occurrence-basis
revision appears only in deliverable 5 and in §7.3/§7.4 — but it is now **documented rather than
inferred**, which is new, and it is the strongest direct evidence this series has ever had that
the onset-basis triangle is materially right-truncated.

### 1.10 What the agencies and the field say — and they flatly contradict each other

Within 72 hours either side of the anchor:

- **DRC Health Minister Samuel Roger Kamba**, press conference 2 October, via
  [Radio Okapi, 3 Oct](https://www.radiookapi.net/2026/10/03/actualite/sante/ebola-baisse-du-nombre-de-nouveaux-cas-assure-le-ministre-de-la-sante):
  ***"Le pic est vraiment derrière nous, donc l'épidémie ne peut plus nous échapper."*** He quoted
  8,224 confirmed as of 29 September — **three days and 218 cases stale** at the time he spoke.
- **MSF**, [5 October](https://reliefweb.int/report/democratic-republic-congo/msf-north-kivus-ebola-outbreak-spreading-megafire-new-hotspots-multiply):
  North Kivu *"has intensified dramatically since early September, with the province now
  accounting for nearly 40% of all newly confirmed cases nationwide, up from 24% at the end of
  August."* Stéphanie Hoffmann, MSF Butembo ETC: ***"It is like fighting a megafire."***
  Also: *"As of 28 September, 34% of confirmed Ebola patients were still being treated in
  non-specialized health facilities because of limited bed capacity … and delays in diagnosis"*;
  *"More than 60% of Ebola-related deaths continue to occur in the community."*
- **ACAPS**, 28 September: *"This is the largest and fastest-growing Ebola outbreak ever recorded
  in the DRC, with transmission continuing to outpace control efforts."* Measures primary
  healthcare utilisation down **42%** across Bunia, Mongbwalu, Nizi and Rwampara (Apr–Jun 2026).
- **IOM Situation Report 20** (2 Oct, cut 27 Sep): *"Although the daily number of new confirmed
  cases has declined from earlier peaks observed during the outbreak, transmission continues
  across multiple provinces, and the outbreak remains a significant public health threat."*
- **Save the Children**, 1 October: 2,071 children infected, **961 child deaths** (~7/day), CFR
  **61% in ages 0–4**; *"81.5% of Ebola deaths over the previous three weeks occurred in
  communities."*
- **Health Cluster**, 5 October (data to 27 Sep): 94 responding organisations, ~58 in Ituri and 57
  in Nord-Kivu but only **6 in Haut-Uélé and 2 in Bas-Uélé**; in Ituri *"seuls 47,8 % des
  établissements concernés avaient été décontaminés."*
- **INSP itself**, N°136, 27 September: *"La situation épidémiologique demeure préoccupante …
  **sans preuve suffisante d'un ralentissement de la transmission**."* N°139–141 repeat: *"Une
  transmission communautaire active et soutenue demeure observée dans les provinces de l'Ituri, du
  Nord-Kivu, du Haut-Uélé."*

**This run sides with the data over the Minister.** Week 40's daily rate (65.2 cases/day over five
days) ran *above* week 39's (54.7/day over seven), positivity rose in both major provinces, and a
new health zone was added. The peak claim is not supported by the series it is made about.

### 1.11 Security, capacity and funding — the mechanism behind the degradation

- **UN News, 1 October 2026** ([FR](https://news.un.org/fr/story/2026/10/1159585) /
  [EN](https://news.un.org/en/story/2026/10/1168499)): organisations have suspended movements
  *"limitant notamment les activités liées à la réponse à la maladie à virus Ebola dans les zones
  de santé de **Fataki, Drodro et Lita**"*; the Ebola transit centre at the **Kigonze displacement
  camp** (~19,000 displaced) ***"a été ravagé dans la soirée du 30 septembre"***; laboratory
  samples **cannot be moved from Fataki to Bunia**; >5,000 displaced from Djugu, >3,000 from the
  Rhoe site since 27 Sep; >24,000 displaced in Masisi since mid-September. UN Humanitarian
  Coordinator Julien Harneis: *"when we lose a centre, that means we lose capacity, we lose
  investment and we have to start again."*
- **INSP N°141, 2 October**: in Ituri ring opening was 53.8% (21/39) *"en raison du manque
  d'équipes à Komanda, Mangala et Mandima et de la **grève des équipes à Bunia**"*; *"**10 corps
  n'ont pas été swabés** faute d'intrants et d'équipes à Mandima ou à la suite de refus des
  familles, des **résistances persistent à Bambu, Rwampara, Mangala et Fataki**"*; EDS teams lack
  transport at Kilo, Nia-Nia, Mandima, Damas and Fataki; *"aucun ménage, ESS ni école n'a été doté
  en kits."* Only **38 corpses swabbed against 69 EDS alerts (55%)** in Ituri. Against that,
  **Nord-Kivu realised 51 of 51 EDS alerts with 51 bodies swabbed (100%)** the same day.
- **INSP N°135, 26 September**: *"attaque armée au PoC de Vulemba/Butuhe (ZS de Kalunguta) ayant
  coûté la vie à un prestataire"*. **IFRC, 3 October**: Uganda Red Cross ambulance driver Ismael
  Mulindwa, attacked in Aru (Ituri) on 17 August, **died 1 October**.
- **Funding.** IOM's plan is **27% funded** (US$29.6m of US$110m,
  [Actualité.cd, 5 Oct](https://actualite.cd/2026/10/05/ebola-le-plan-de-loim-finance-seulement-27-des-besoins-pour-maintenir-la-surveillance));
  DRC launched a **180-day, US$1.2bn** preparedness and response plan on
  [3 October](https://actualite.cd/2026/10/03/ebola-en-rdc-kinshasa-met-en-place-un-plan-de-preparation-et-de-reponse-de-180-jours);
  Africa CDC published a 4 October communiqué on traceability of the US$2.9bn mobilised at the
  G20+ meeting.

---

## 2. Deliverable 1 — Numbers

### 2.1 The model

One Monte-Carlo simulation of **200,000 joint paths** of weekly-new reported confirmed cases and
deaths (`bdbv_model.Simulation`, seed 20261006). In logs, for horizon k = 1..4:

```
d        ~ Normal(MU_DRIFT, TAU_DRIFT)                 path-level regime draw
g_k      = G_LONG + (d - G_LONG) * PHI**(k-1)          drift, mean-reverting
log L_k  = log L_{k-1} + g_k + eta_k,  eta ~ N(0, SIGMA_LEVEL)
C_k      ~ NegBin(mean = L_k, size = NB_SIZE_CASES)    the REPORTED count
```

with `L_0 = C_0 = 456`, the week-40 count. Deaths are tied to the case path through the reported
death-to-case ratio rather than modelled independently:

```
R        ~ LogNormal(log RATIO_0, RATIO_SD), clipped to [RATIO_MIN, RATIO_MAX]
base_k   = LAG_W * L_{k-1} + (1 - LAG_W) * L_k
D_k      ~ NegBin(mean = R * exp(N(0, RATIO_WEEK_SD)) * base_k, size = NB_SIZE_DEATHS)
```

`new` at +k is the quantile of `C_k` (at +1 this is the 7-day bridging interval from the anchor
exclusive to 11 Oct inclusive, `days_from_anchor` = 7, coinciding with epi week 41). `cumulative`
at +k is the quantile of `8572 + Σ_{j≤k} C_j`. **Because both come from the same paths,
`cumulative = anchor + Σ new` holds on every path**, which is why `cumulative` at +1 equals
`anchor + new` at *every* quantile while at +2..+4 the quantiles correctly do not add.

### 2.2 The central path, and where the judgment sits

The three candidate +1 values and how they are combined:

| candidate | value | weight |
|---|---|---|
| continuation of the last step (×1.175) | 543 | 0.20 |
| no change | 456 | 0.40 |
| reversion to the 6-/8-week log-linear trend | 400 / 405 → 402 | 0.40 |

```
exp(0.40·ln 456 + 0.40·ln 402 + 0.20·ln 543) = 449   ->  x0.985
  shaded to x0.975 for the 3-week aggregate still falling (-21.5%) and Ituri's flat plateau
  shaded to x0.970 to meet the published model's rescaled path (431 at +1)
```

| parameter | value | what it encodes |
|---|---|---|
| `MU_DRIFT` | −0.030459 = ln(0.970) | the +1 weekly factor |
| `G_LONG` | −0.055 | the long-run attractor — and, not by accident, the measured **eight-week log-linear slope (−0.0544/wk)** |
| `PHI` | 0.75 | how fast the drift reverts to it |

Resulting central weekly factors **0.970, 0.964, 0.960, 0.956** → central weekly-new cases
442, 426, 409, 391.

**Why the rebound is not extrapolated.** The log-linear trend slopes are −0.0895/wk over four
weeks, −0.0594 over six and −0.0544 over eight. Residuals around the six-week fit are
−0.103, +0.084, +0.119, −0.007, **−0.163**, **+0.071**, with a **lag-1 autocorrelation of −0.155**
(cases) and **−0.183** (deaths). Week 39 was a downward outlier 0.163 below trend; week 40 is
0.071 above it. In a series with negative residual autocorrelation the expected next residual is
near zero, which is exactly where ×0.97 puts it.

Resulting values (from `forecasts/all/numbers/2026-10-06_full.csv`; 90% band in brackets):

| horizon | date | new cases | new deaths | cumulative cases | cumulative deaths |
|---|---|---|---|---|---|
| +1 | 2026-10-11 | **440** (310–619) | **214** (157–289) | **9,012** (8,882–9,191) | **4,365** (4,308–4,440) |
| +2 | 2026-10-18 | **425** (251–713) | **206** (128–330) | **9,440** (9,152–9,874) | **4,572** (4,453–4,746) |
| +3 | 2026-10-25 | **407** (209–787) | **198** (106–367) | **9,850** (9,377–10,636) | **4,773** (4,572–5,094) |
| +4 | 2026-11-01 | **390** (179–839) | **190** (90–397) | **10,243** (9,568–11,450) | **4,964** (4,671–5,475) |

`+1` cumulative equals anchor + `+1` new at **every** quantile (8,572 + 310 = 8,882;
8,572 + 440 = 9,012; 8,572 + 619 = 9,191), verified at all nineteen levels by the validator. At
+2..+4 they correctly do not add.

### 2.3 Why the intervals widen the way they do

| parameter | value | how it scales with horizon |
|---|---|---|
| `NB_SIZE_CASES` = 110 | cv = √(1/445 + 1/110) = 0.1065 | **constant** — one week's reporting noise, present at every horizon, never accumulating |
| `SIGMA_LEVEL` = 0.100 | transitory weekly latent shocks | **√k** — shocks add in variance |
| `TAU_DRIFT` = 0.150 | persistent, path-level regime error | **≈ k** — a wrong drift compounds every week |

+1 log-sd = √(0.1065² + 0.100² + 0.150²) = **0.209**; at +4 the drift carries a weight of
1 + 0.75 + 0.5625 + 0.4219 = 2.734 and the total is **0.442**. The log band roughly **doubles**
over four weeks, and after +2 it is dominated by the possibility that the regime read is simply
wrong. That is why the `new` upper bound *rises* across horizons (619 → 713 → 787 → 839) while
the median falls 440 → 390: the upper tail is the world in which week 40 was the start of a second
wave rather than a bounce.

**Calibration, and the reason the bands are wider.** Ten resolved +1 pairs now exist
(realised/forecast, cases): 0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.835,
**1.369** — geometric mean **0.953**, log-sd **0.224**. The last run targeted 0.185 and its 90%
band missed on both metrics. This run targets **0.209** — close to, and deliberately just below,
the empirical 0.224, because two of the ten errors (0.701 and 1.369) are directional-extrapolation
errors that this run's blend is built to avoid repeating. It does not go down to the series' own
one-step variation around trend (0.126), which measures a realised path rather than forecast error.

`TAU_DRIFT = 0.150` against a drift of −0.0305 means **43% of paths carry a non-declining drift**.
That is not a bug; it is the honest posterior on a series whose last three steps are −0.186,
−0.215, +0.175.

### 2.4 Ascertainment inside the Numbers forecast

The Numbers forecast **reported confirmed counts**, so ascertainment enters only through *changes*
in reporting over the window. **This run assumes stable ascertainment over the four weeks**, and
the assumption is stated rather than buried because this week it is doing more work than usual:
positivity rose while sample volume fell, which means ascertainment arguably *fell* in week 40. If
it keeps falling, reported counts will understate incidence and the reported series will look
flatter than the epidemic is; if the laboratory pipeline recovers, reported counts will rise
faster than incidence. **Both error directions are live, and neither is modelled as a trend** —
they are absorbed into `SIGMA_LEVEL` and `TAU_DRIFT`.

The reported death-to-case relationship is kept consistent with the two streams' different
ascertainment by tying deaths to cases through the **reported** ratio `RATIO_0 = 0.477`, not a CFR.
Calibration on weeks 37–40 with the model's own lag weights (`LAG_W = 0.45`):

| week | base = 0.45·C₍t−1₎ + 0.55·C₍t₎ | deaths | ratio |
|---|---|---|---|
| wk37 | 578.3 | 284 | 0.4911 |
| wk38 | 518.7 | 222 | 0.4280 |
| wk39 | 424.4 | 192 | 0.4524 |
| wk40 | 423.1 | 227 | **0.5365** (imputed weekend) |
| **4-week mean** | | | **0.4770** — adopted as-is |

The last run adopted 0.475 with a shade *up* for a declining epidemic; with the epidemic now
near-flat the lag effect roughly cancels, so no shade is applied. `RATIO_WEEK_SD` is raised
0.070 → 0.080 because the measured log-sd of the last four weekly ratios is 0.0985, which
0.070 (path) + 0.080 (week) reproduces.

### 2.5 Agreement with the published model — reversed from last week

**epiforecasts build `results-2817`** (released 2026-10-01 02:35, commit 3989693, data cut
**27 September** = SitRep N°136; posterior read directly from the release's own
`posterior_draws.csv`, 200 draws) gives:

| quantity | median | 90% CrI |
|---|---|---|
| latest growth rate `r` | **−0.0154**/day → weekly ×0.898 | −0.0376 to +0.0038 |
| latest `R_T` | **0.809** | 0.572–1.053 |
| **P(R_T > 1)** | **0.095** | — |
| cumulative infections `C_T` | **17,535** | 12,091–25,165 |
| cumulative onsets | 16,962 | 11,764–24,194 |
| infection-denominator CFR | 0.486 | 0.371–0.608 |
| delay-corrected CFR among confirmed | 0.462 | 0.412–0.505 |

Per province P(R > 1): **Ituri 10%, Nord-Kivu 12%, Haut-Uélé 30%, other provinces pooled 54%**.
Nord-Kivu isolation beds are at **100% utilisation** (273 against a demand of 286), independently
corroborating MSF's bed alarm; Ituri has no shortfall.

**Its one-week forecast, made on 27 September, was 449 new confirmed cases (90% PI 311–616) for
the week ending 4 October. The realised value is ~456 — essentially exactly on its median.** The
2026-09-29 run of this series forecast **333**. (Quantiles recomputed in this session from the
release's own `forecast.csv`, 400 draws per stream, rather than taken from the site.)

| week ending | epiforecasts median, new confirmed | rescaled ×456/449 | this run's central path |
|---|---|---|---|
| 2026-10-04 | 449 (90% 311–616) | — | *realised ~456* |
| 2026-10-11 | 424 | 431 | **442** |
| 2026-10-18 | 419 | 425 | **426** |
| 2026-10-25 | 409 | 415 | **409** |

Within 3% at every horizon. On deaths their path is 239 for the week ending 4 October (against a
realised ~227, i.e. a 5% over-forecast) and then 217, 189, 180, against this run's 214, 206, 198 —
the same level, with this run declining more slowly because its case path does.

**The remaining divergence is in the tails, and it is disclosed rather than closed.** Their
P(R_T > 1) = 0.095 against this run's 43% of non-declining drift paths and `reacceleration`
probabilities of 0.26–0.30. These are not the same quantity — theirs is the instantaneous
infection reproduction number at a **27 September** cut, before the entire week-40 acceleration;
this is the forward four-week drift of the reported series with week 40 in hand. Their own model
puts P(R > 1) at 30% in Haut-Uélé and 54% in the pooled other provinces, so its national 9.5% is
an aggregate that already contains growing components. Given two consecutive out-of-band misses,
narrowing the bands toward their 9.5% is not defensible.

---

## 3. Deliverable 2 — Turning points

### 3.1 The current dynamics, per metric

**New confirmed cases.** Weekly-new 640, 563, 516, 586, 572, 475, 383, **456**; the last two log
steps are −0.2153 and **+0.1745**. The regime is **a slow decline of about 6–7%/week with ±20%
weekly oscillation**, not a monotone trend in either direction. Supporting a continuing underlying
decline: the three-week aggregate is −21.5% against the previous three weeks; the 6- and 8-week
log-linear slopes are −0.0594 and −0.0544/week; epiforecasts puts `R_T` at 0.809 with
P(R_T > 1) = 0.095. Supporting an upside break: positivity up in both major provinces on falling
volume; Alimbongo; Nord-Kivu ×1.432 Monday–Friday and overtaking Ituri; contact follow-up at a
series low with Nord-Kivu at 60.2%; the Kigonze transit centre destroyed and Fataki's samples
stranded; MSF's "megafire" read with Nord-Kivu at ~40% of new cases.

**New confirmed deaths.** Weekly-new 364, 302, 270, 276, 284, 222, 192, **227**; the last two log
steps are −0.1452 and **+0.1675**. **The two metrics are telling the same story this week**, which
is unusual for this series and is itself informative: the death stream lags cases by roughly half
a week, so a death rebound concurrent with a case rebound means the case rebound began at the end
of week 39 rather than in week 40. The 2 October death print (38, of which 16 in CTEs) is the
largest single-day CTE death count of the window.

**The `G_NOW` estimator is changed, and it had to be.** The last run used the mean of the last two
log steps. On this week's data that is mean(−0.2153, +0.1745) = **−0.020**, which describes
nothing: the two steps are of opposite sign and nearly equal size. In an oscillating series the
current regime is the *trend through* the oscillation, so two estimators that average over it are
used and averaged:

| estimator | cases | deaths |
|---|---|---|
| six-week log-linear slope | −0.05942 | −0.06292 |
| three-step mean, wk37 → wk40 | −0.07555 | −0.07467 |
| **adopted** (mean of the two) | **−0.0675** | **−0.0688** |

Both metrics land in the same place — about **−6.8%/week** — which is itself a consistency check.

### 3.2 How the probabilities follow from the Numbers distribution

They are **not** a separate judgment. Each of the same 200,000 paths is classified into exactly
one of four regimes and the path weights are summed (`bdbv_model.classify`) — the median path is
never classified on its own. For a path at horizon h, with `r = log(W_h / W_0)` the **net** log
change (the endpoint, never the extreme touched) and `g = r / h`:

```
1. continued_trend   |g - G_NOW| <= band(h),  band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2/h)
2. plateau           |r| <= PLATEAU_BAND
3. reacceleration    r > 0
4. peak_decline      r < 0
```

applied in that order, so the four are mutually exclusive and exhaustive and
`continued_trend + any_substantial_change = 1` holds by construction, as does
`any_substantial_change = plateau + peak_decline + reacceleration`.

**`TREND_BAND` is cut from 0.10 to 0.055, and the reason is principled rather than cosmetic.** It
is set to about two standard errors of the measured slope itself: the six-week fit has a residual
sd of 0.126 and Σ(t − t̄)² = 17.5, so se(slope) = 0.126/√17.5 = **0.0301** and 2 se = 0.060.
Keeping 0.10 would have been actively misleading this week: with a shallow `G_NOW` of −0.0675, a
±0.10 band swallows the entire plateau region, so `plateau` would print **0.00 at every horizon**
and `continued_trend` would absorb everything from a 22% weekly fall to a 3% weekly rise. The last
run could afford 0.10 because its `G_NOW` was −0.2045, i.e. far from zero.

`SIGMA_OBS = 0.11` widens the band at short horizons, because one noisy reported week is not a
regime change; at +1 the band is √(0.055² + 0.11²) = 0.123, by +4 it is 0.074.
`PLATEAU_BAND = 0.10` keeps the spec's "net near-zero change", covering both the stall case and
the up-then-down case (classified on its endpoint).

Concretely, at +1 those thresholds partition next week's reported count as:
**below 377 → `peak_decline` · 377–482 → `continued_trend` · 482–504 → `plateau` · above 504 →
`reacceleration`.** (The 413–482 overlap with the plateau band goes to `continued_trend` on
precedence, which is correct: a slow decline *is* the current regime.)

The regimes are read off the **reported** series, as the spec requires, so a reporting artefact can
move a path between regimes — which is exactly why the reporting-noise term appears in the band.

### 3.3 The resulting probabilities

| metric | horizon | continued | any change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.44 | 0.56 | 0.07 | 0.23 | 0.26 |
| cases | +2 | 0.45 | 0.55 | 0.05 | 0.21 | 0.29 |
| cases | +3 | 0.46 | 0.54 | 0.04 | 0.20 | 0.30 |
| cases | +4 | 0.49 | 0.51 | 0.04 | 0.18 | 0.29 |
| deaths | +1 | 0.50 | 0.50 | 0.07 | 0.24 | 0.19 |
| deaths | +2 | 0.49 | 0.51 | 0.05 | 0.21 | 0.25 |
| deaths | +3 | 0.48 | 0.52 | 0.05 | 0.20 | 0.27 |
| deaths | +4 | 0.49 | 0.51 | 0.05 | 0.19 | 0.27 |

Five features, all consequences of the construction rather than of separate assumptions:

1. **`any_substantial_change` is around 0.5 everywhere, far above last run's 0.31–0.44.** That is
   the honest consequence of a near-flat current regime with a wide predictive distribution: when
   the trend you are asked to extrapolate is −6.8%/week and the one-week noise is ±21%, "the
   current regime persists" is simply a less probable statement than it was when the regime was
   −20%/week.
2. **`reacceleration` (0.26–0.30 on cases) now exceeds `peak_decline` (0.18–0.23).** This is the
   reverse of last run and follows mechanically: the central path is near-flat, so the upper
   threshold (+10% net) is closer to the median in log terms than the lower one, and the
   distribution is right-skewed on the log scale.
3. **`plateau` is small (0.04–0.07) and falls with horizon** — it is defined on a fixed ±10% net
   band while the predictive distribution spreads, and at short horizons most of it is absorbed by
   `continued_trend` on precedence. **This is the honest reading, not a defect**: when the current
   regime is itself a mild decline, "plateau" and "continuation" are nearly the same event, and
   the precedence rule assigns the overlap to continuation.
4. **`continued_trend` rises slightly from +1 to +4** (0.44 → 0.49 on cases). The classification
   is on the *average* weekly rate, which self-averages: one week's reporting noise can throw `g`
   outside the band at +1 but is diluted at longer horizons. The spec explicitly allows
   non-monotonicity, and this is the mechanism it anticipates.
5. **Deaths show less reacceleration than cases at +1** (0.19 vs 0.26) but converge by +3. Deaths
   are tied to a lagged blend of the case path, so their series is smoother at short horizons and
   inherits the case path's regime uncertainty at long ones.

**A cross-read against the published model.** epiforecasts puts P(R_T > 1) at 0.095 against this
run's `reacceleration` of 0.26–0.30. These are not the same quantity (§2.5), and their cut is
27 September — before the week this deliverable is about. The direction of the gap is real and is
disclosed rather than closed.

---

## 4. Deliverable 3 — Spillover

### 4.1 The neighbour set

The DRC's nine land neighbours: **Uganda, South Sudan, Rwanda, Central African Republic, Burundi,
Republic of the Congo, Tanzania, Zambia, Angola**, plus `ANY_NEIGHBOUR`. Kenya is out — no DRC
land border. Tanzania has no land crossing to DRC at all (the frontier runs across Lake
Tanganyika) but is a neighbour on the spec's definition and is kept. Uganda is **in**: its own
outbreak closed on 27 August 2026 (WHO AFRO; the date is itself contested — MoH 28 Jul,
ECDC 25 Aug, WHO AFRO 27 Aug — and 27 Aug is used here).

### 4.2 The base rate, which still dominates

In 20 weeks of this outbreak exactly **one** neighbour importation has occurred — Uganda,
May–June 2026, **20 confirmed (15 imported, 5 locally acquired), 2 deaths**, Kampala and Wakiso,
last case 21 June. In the **15 weeks since**, through the outbreak's largest weeks, there have
been **zero confirmed or probable BDBV cases in any of the nine neighbours.**

That is a documented negative, not an absence of looking (IOM Situation Report 20, 21–27 Sep):

| neighbour | screening / surveillance throughput | alerts |
|---|---|---|
| South Sudan | 198,761 screenings, 26 secondary | **13 raised, all verified and discarded** |
| Uganda | 52,970 screenings at 27+ PoEs | **zero** |
| Burundi | 49,833 screenings at 6 priority PoEs | 1 raised, laboratory-negative (2 the week before, both negative) |
| Rwanda | community-based surveillance in 10 districts | 58 alerts and 58 referrals Jul–Aug, mean time to action 1.6 → 1.3 days; **2 in week 38, outcome unpublished** |
| CAR, RoC, Tanzania, Zambia, Angola | — | **no published alert stream at all** |

The only new BDBV case outside DRC in the window is a **medevac, not a neighbour importation**: a
DRC-based healthcare worker who tested positive on 29 September and was admitted to the
high-level isolation unit at **Leiden University Medical Center on 1 October 2026** (ECDC live
page; MSF confirms the patient is a staff member). It joins Germany (×2), France and the UK.
Medevacs are outside this deliverable, but they are evidence that the detect-and-export pathway
works, not that border spread is occurring.

### 4.3 How the DRC trajectory enters each neighbour's probability

The importation hazard for neighbour *i* in week *k* is `H_i · (C_k / C_0) ** EXPOSURE_ELASTICITY`,
evaluated on **the same simulated case paths** as Numbers and Turning points. So:

- The near-flat central path of §2 barely decays the hazards — a change from last run, where a
  12%/week decline cut them hard.
- The paths carrying the `reacceleration` regime of §3 are exactly the paths on which every
  neighbour's hazard is highest.
- That shared driver is the **stated dependence assumption** behind `ANY_NEIGHBOUR`, computed as
  **the fraction of paths on which at least one neighbour has the event** — not as an independence
  product. The dependence is positive, so `ANY` sits slightly *below* the independence product and
  comfortably inside `maxᵢ pᵢ ≤ ANY ≤ min(1, Σᵢ pᵢ)` (at +4: 0.092 ≤ **0.276** ≤ 0.315).

**`EXPOSURE_ELASTICITY` is raised from 0.70 to 0.90.** The damping existed because the hot
geography was moving *away* from the borders; this week it is moving *toward* them — Beni on the
Kasindi–Mpondwe axis, Alimbongo in Nord-Kivu, and the Djugu displacement crisis pushing people
toward Lake Albert. It is still below 1.0 rather than above it, because the extra border-adjacent
risk is put into the per-neighbour **levels**, where the evidence for it is per-country, rather
than into the elasticity, where it would apply to all nine equally.

Local transmission is drawn **once** at the importation week — whether it ever happens
(`LOCAL_GIVEN_IMPORT`) and how long it takes (Exponential, mean `LOCAL_LAG_WK = 2.0` weeks: one
serial interval plus the confirmation delay) — so `local_transmission ≤ imported_case` holds by
construction and the ratio widens across horizons.

### 4.4 Two published models, which disagree, and neither is adopted wholesale

| model | date | content |
|---|---|---|
| **Lancet Infect Dis** recalibrated stochastic SEIRD (via [EurekAlert, 25 Jun 2026](https://www.eurekalert.org/news-releases/1133585)) | calibrated to 8 Jun data, 12-week horizon | Uganda **94.2%**, South Sudan **69.3%**, Rwanda **8.6%**, Burundi **2.0%**. Only four countries. **SECOND-HAND — the paper is paywalled and the figures reached this run only through the press release.** Calibration is four months stale. |
| **medRxiv preprint**, Fanelli/Parino/…/Colizza (Sorbonne, Africa CDC, INRB), v2 posted [4 Sep 2026](https://www.medrxiv.org/content/10.64898/2026.07.21.26358330v2.full.pdf) | high-resolution land + air mobility, conflict-adjusted travel times | *"The 11 countries in the high-risk quartile – South Sudan, Rwanda, Zambia, Kenya, Ethiopia, Tanzania, Burundi, Angola, South Africa, Central African Republic, and Nigeria – accounted for 93% of the total estimated importation risk … All countries directly bordering DRC were classified as high risk, **except the Republic of the Congo at low risk**."* Excludes Uganda ("being declared Ebola-free"). Explicitly contradicts the Lancet model: *"discrepancies with recent modeling estimates … which classified Rwanda and Burundi as low- and very-low-risk countries."* |

This run follows the **medRxiv ordering** on Rwanda vs Burundi vs CAR, the **Lancet model** on
Uganda being first (because medRxiv simply does not model it), and **neither** on the absolute
level, which is set by the fifteen-week observed zero.

### 4.5 The two rankings, and why they are almost reversed

| rank | importation (`SPREAD_HAZARD`, /week) | local transmission given importation (`LOCAL_GIVEN_IMPORT`) |
|---|---|---|
| 1 | Uganda 0.0245 | Central African Republic 0.65 |
| 2 | South Sudan 0.0175 | South Sudan 0.60 |
| 3 | **Rwanda 0.0105** ← up from 5th | Republic of the Congo 0.55 |
| 4 | Central African Republic 0.0095 ← down from 3rd | Burundi 0.52 |
| 5 | Burundi 0.0080 | Angola 0.45 |
| 6 | Republic of the Congo 0.0062 | Zambia 0.40 |
| 7 | Tanzania 0.0034 | Tanzania 0.40 |
| 8 | Zambia 0.0024 | Rwanda 0.35 |
| 9 | Angola 0.0019 | Uganda 0.33 |

**The inversion is the substantive point of this deliverable: the countries most likely to receive
a case are not the ones least able to hold it.** No neighbour is put below ~1/3, because the single
observed precedent — Uganda's own May–June importation — *did* seed local transmission.

Per neighbour, with how the DRC trajectory enters:

- **Uganda** (first, and its case for first place changed shape this week). It is no longer
  carried mainly by Ituri: the fastest-growing cluster in the country is on the
  **Kasindi–Mpondwe axis** (Beni 343 → 376 in five days; Alimbongo new on 2 Oct), and northern
  Ituri's displacement crisis pushes people toward Lake Albert. 151,587 movements monitored since
  June through 12 flow-monitoring points, seven on the DRC border; **657,223 DRC refugees** at
  31 Mar 2026. **The demonstrated mechanism is not border-village spread**: CDC EID 32(10) finds
  *"15 of Uganda's 20 confirmed cases were directly imported from the DRC, principally among
  persons in search of specialized medical care"* — medical referral to Kampala, which PoE
  screening does not catch. Mitigant, and it is strong: **zero alerts on 52,970 screenings** in
  21–27 September, and a 6-day detection / same-day notification record on its own index case.
- **South Sudan** (second). #1 on the continental model, 69.3% at 12 weeks on the Lancet model, the
  worst published readiness of the nine (**65%** in July, no update since; *"particularly low human
  resources and IPC capacity, together with limited capacity at points of entry"*), and **Dungu**
  (Haut-Uélé) on its border has been affected since mid-September with Haut-Uélé sustaining
  ~24 cases/week. Thirteen alerts in one week shows real exposure and a firing system.
- **Rwanda** (raised fifth → third; 0.0075 → 0.0105 — the largest re-ranking here). Nord-Kivu, the
  Rwanda-facing province, is the one accelerating; the continental model ranks Rwanda #2 and says
  in terms that the earlier model misclassified it; and the **Goma–Gisenyi/Rubavu crossing, closed
  17/18 May, reopened on 2 July — the reopening announced by the M23 rebels who hold Goma**, so the
  DRC side of the highest-volume DRC–Rwanda crossing is not under Congolese state control, which
  complicates both screening and IHR notification. Mitigants: Goma health zone itself still has
  1 case and has added none; Rwanda runs the densest community surveillance of any neighbour.
- **Central African Republic** (lowered third → fourth; 0.0115 → 0.0095). WHO RRA v4 names it with
  Uganda and South Sudan as *"of particular concern"*, but **the adjacent case load did not move at
  all this week**: Bas-Uélé stood at 10 and Sud-Ubangi at 2 on every day from 26 Sep to 2 Oct. The
  continental model ranks it 10th of 11. The hazard is cut on the static geography; the
  *consequence* term is not — it stays first.
- **Burundi** (fifth). Highest-traffic crossings (Gatumba; Rumonge port at 100–250 people per
  market day) and 49,833 screenings/week with a visibly working cascade. But the nearest
  transmission is Sud-Kivu's **three** cumulative cases, with nothing new since 29 May, so the
  pathway is transit via Goma/Bukavu rather than adjacency. Aggravator: M23 is pressing on Uvira,
  directly opposite Bujumbura.
- **Republic of the Congo** (lowered; 0.0074 → 0.0062). The only neighbour the continental model
  puts outside the high-risk quartile, while WHO AFRO rates it high on the Brazzaville–Kinshasa
  axis alone. Bulu was static at 2 cases all week. Its risk is conditional on **Kinshasa** being
  seeded — the same model moves RoC *into* the high-risk group under a Kinshasa amplification
  scenario — and Kinshasa has not been seeded. Kisangani (Tshopo, 48 cases, Congo River port) is
  the leading indicator, and Tshopo did add 5 cases this week.
- **Tanzania, Zambia, Angola.** Borders on unaffected provinces; no measured traveller flow from
  any affected zone. Zambia is raised marginally (0.0020 → 0.0024) only because the continental
  model ranks it #3 on aggregate DRC mobility, and its `LOCAL_GIVEN_IMPORT` is cut (0.47 → 0.40)
  because that model rates it among only three high-risk countries combining *"high healthcare
  system capacity with high emergency preparedness and response"*. `0.000` in the CSV means
  **below 0.0005, not zero.**

**One structural fact applies to all nine: there is no Bundibugyo vaccine.** WHO SAGE *"recommends
that Ervebo not be used outside research settings in this outbreak because evidence of
cross-protection against Bundibugyo virus is very limited and inconclusive."* CAR's 41,400
Ervebo-vaccinated health workers (Jan–Apr 2026, 84% national coverage) are therefore **not
BDBV-protected**, and no neighbour has ring or readiness vaccination available. The world's first
BDBV-specific human dose was given on 24 July 2026 in an Oxford Phase I trial.

### 4.6 Drivers that could not be assessed

1. **No per-country numeric readiness score** exists for any neighbour except South Sudan (65%,
   July 2026, not updated since). Everything else is the medRxiv preprint's ordinal categories and
   WHO's Priority 1/2 tiering. This remains the largest gap in this deliverable.
2. **No isolation or treatment bed capacity** is published for any neighbour.
3. **Corridor volumes are missing for the crossings that matter most**: no daily figure for
   Goma–Gisenyi/Rubavu, Bukavu–Cyangugu, Uvira–Gatumba alone, Bunia–Mahagi–Aru, Lake Albert
   fishing traffic, Aru–Yei/Morobo, Faradje–Kaya, Zongo–Bangui, Ubangi/Congo river traffic, or
   Lake Tanganyika–Kigoma. Only country aggregates exist.
4. **No IOM Situation Report No. 21** exists, so the most recent week is unobserved in the only
   source that publishes per-neighbour alert counts. **Every alert figure above is at least nine
   days old at the anchor.**
5. **Rwanda's two week-38 alerts have no published outcome**, and its national full-scale
   simulation exercise "planned for October" is not confirmed as executed.
6. **The Lancet spillover probabilities are second-hand** (press release, not paper) and
   calibrated to 8 June data.
7. **ProMED-mail could not be searched**, so rumour-stage reporting in the neighbours is weaker
   than it should be.
8. Uganda's end-of-outbreak date is itself contested across sources.

### 4.7 The level, and why it is raised

`ANY_NEIGHBOUR` reaches **0.276** for an imported case at +4, up from the 0.223 the 2026-09-29 run
published. The rise rests on four things: the national decline that justified last run's ~⅓ cut did
not happen; the growth is now in the border province; security collapsed in the Uganda-facing part
of Ituri; and Dungu remains on the South Sudan border. Against it: fifteen weeks of zero
importations at *higher* national incidence than today's, a visibly working alert cascade in three
neighbours, and 235 supported points of entry with 38.5 million cumulative screenings region-wide.
That is why the rise is ~25% rather than a doubling.

---

## 5. Deliverable 4 — Underreporting (present-state nowcast)

### 5.1 Construction

One reporting-rate distribution per metric, given as **(median, lo90, hi90)** and turned into 19
quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median:

```
mu    = logit(median)
sd_lo = (mu - logit(lo90)) / z95        sd_hi = (logit(hi90) - mu) / z95
Q(q)  = expit(mu + (sd_lo if q < 0.5 else sd_hi) * z_q)
```

A two-parameter family (Beta, plain logit-normal) cannot honour a median and *both* 90% bounds —
two degrees of freedom against three constraints — and the evidence is genuinely asymmetric. The
split form reproduces all three stated numbers to machine precision, so **every published quantile
is a checkable transform of three numbers**. `underreporting_rate = 1 − r` and
`underreporting_factor = 1/r` are exact monotone **decreasing** transforms, so their quantile
columns **flip**: `underreporting_rate` lo90 = 1 − `reporting_rate` hi90 (0.410 = 1 − 0.590 ✓) and
`underreporting_factor` hi90 = 1 / `reporting_rate` lo90 (4.00 = 1/0.250 ✓).

### 5.2 Cases: 0.400 → **0.390** (90% band 0.250–0.590)

**A small move down, field-driven rather than model-driven — and made *against* the published
model, with the gap disclosed.** The week's field evidence is one-sided and heavy:

| signal | week 39 | week 40 | source |
|---|---|---|---|
| post-mortem-only detection | 30.5% | **33.1%** (108/326) | INSP daily laboratory tables |
| community share of confirmed deaths | 64.0% | **69.2%** (108/156) | INSP daily |
| national contact follow-up (last day) | 74.7% | **73.1%**; Nord-Kivu **60.2%** | N°135 / N°141 |
| alert verification (worst day) | 89.1% | **57.9%** | N°135 / N°139 |

Plus, dated and specific:

- **Security destroyed capacity and broke the sample chain.** The Kigonze transit centre burned on
  30 September; response activities are limited in Fataki, Drodro and Lita; **laboratory samples
  cannot be moved from Fataki to Bunia**. A sample that never reaches a laboratory is a
  **permanent** loss to the confirmed series, not a late report.
- **Care-seeking has collapsed in the epicentre.** ACAPS, 28 September: primary healthcare
  utilisation down **42%** across Bunia, Mongbwalu, Nizi and Rwampara; 9 of 12 health posts
  suspended in Héritage/Limani, Djugu. People who do not present are not ascertained.
- **Treatment capacity is binding where the growth is.** MSF, 5 October: *"As of 28 September,
  34% of confirmed Ebola patients were still being treated in non-specialized health facilities
  because of limited bed capacity … and delays in diagnosis."* epiforecasts independently puts
  **Nord-Kivu isolation beds at 100% utilisation** (273 against 286 demand).
- **The response is unevenly distributed.** Health Cluster, 5 October: 94 organisations, ~58 in
  Ituri and 57 in Nord-Kivu but **6 in Haut-Uélé and 2 in Bas-Uélé**; in Ituri *"seuls 47,8 % des
  établissements concernés avaient été décontaminés."*

**The counterweight, and it is why the move is 0.010 and not 0.040.** epiforecasts `results-2817`
puts cumulative infections at **17,535** (90% 12,091–25,165) against 8,116 confirmed at its
27 September cut — **an implied case reporting rate of 0.463** (90% 0.323–0.671); on the
symptomatic denominator (16,962) it is 0.479. **Both are above the adopted 0.390**, which sits at
about the 30th percentile of the model's own distribution. The model has however been moving
*toward* this series: the same quantity read 0.508 at the 25 September build.

The rest of the estimate set straddles the adopted value:

| source | date / cut | implied case reporting rate |
|---|---|---|
| [WHO IHR Emergency Committee, second meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report) | meeting 18 Aug, published 28 Aug 2026 | **0.25–0.33** (*"three- to four-fold higher"*) |
| Africa CDC (Kyeng Mercy, press briefing 20 Aug, carried by [CGTN](https://news.cgtn.com/news/2026-08-22/DR-Congo-Ebola-cases-top-5-200-Africa-CDC-warns-outbreak-far-larger-1POb7AKAJwc/p.html) 22 Aug) | 20 Aug 2026 | 0.30–0.40 — **provenance caveat carried forward: a press-briefing quote in a single outlet, not a numbered Africa CDC report. Weak corroboration of the order of magnitude only.** |
| epiforecasts `results-2817`, cumulative infections | cut 27 Sep 2026 | **0.463** (90% 0.323–0.671) |
| the same build, cumulative onsets | cut 27 Sep 2026 | 0.479 |

**What keeps the rate far below 1**, structural and unchanged: DRC counts **zero probable cases
nationally** (the word does not appear in SitReps 135–141; probables were ~4.5% of the 2018–20 DRC
outbreak); MMWR 2026;75(35) measures laboratory testing for only **72% of validated alerts** and
**10.6 contacts per confirmed case** against a ≥20 target; the IHR EC finds only ~20% of cases
identified through contact follow-up and ~40% ever linked to a transmission chain, and says
*"the geographic mapping of confirmed BVD cases likely understates the real extent of the spread,
as some affected areas remain outside government control."* **No serosurvey or other
non-surveillance measurement of true burden exists**; every burden estimate in circulation is
model-based, which is why the intervals are wide.

### 5.3 Deaths: 0.650 → **0.640** (90% band 0.430–0.875)

A smaller move, because the week's death-side evidence genuinely splits by province.

- **Down:** Ituri swabbed only **38 corpses against 69 EDS alerts (55%)** on 2 October, with ring
  opening at 53.8% *"en raison du manque d'équipes à Komanda, Mangala et Mandima et de la grève des
  équipes à Bunia"*, 10 bodies unswabbed at Mandima *"faute d'intrants et d'équipes ou à la suite
  de refus des familles"*, and persistent resistance at Bambu, Rwampara, Mangala and Fataki —
  whose samples cannot reach Bunia at all. **An unswabbed body is a permanent loss, not a late
  report.**
- **Up:** Nord-Kivu realised **51 of 51 EDS alerts with 51 bodies swabbed (100%)** the same day —
  the best single-day burial figure in this series.

Ituri is 75.5% of the cumulative epidemic, so the net is mildly negative.

### 5.4 The implied burden, and the largest disclosed tension

```
true cases  = 8,572 / 0.390 = ~21,980
true deaths = 4,151 / 0.640 = ~6,486
implied TRUE CFR = 6,486 / 21,980 = ~29.5%
```

**epiforecasts `results-2817` puts the infection-denominator CFR at a median of 0.486 (90% CrI
0.371–0.608).** Taken with its `C_T`, that model implies cases and deaths are ascertained **almost
equally** (both ~0.46), which is what a true CFR of ~0.49 against a reported 48.3% requires. It
contradicts both the corpse-swab mechanism and the subgroup data.

**This run keeps ~29.5% and the reason is the measured subgroup data rather than a joint
posterior:**

| evidence | value | source |
|---|---|---|
| **Health workers** — the best-ascertained cohort in the outbreak | **23.3%** (47/202) | WHO AFRO SitRep 19, data to 20 Sep |
| **In-facility** outcomes, 14–20 Sep | ≈32.8% (86 deaths vs 176 recoveries) | derived from WHO AFRO SitRep 19 |
| 2007 Uganda, re-estimated adjusting for under-ascertainment | **CFR 31%, "declining to 25%"** | [Emerg Infect Dis 2026;32(10)](https://wwwnc.cdc.gov/eid/article/32/10/26-1411_article), online 16 Sep 2026 |
| Historical BDBV benchmark | 30% (2007 Uganda), 50% (2012 DRC) | WHO DON617/DON618 |
| the same, by MMWR's denominators | 32% (42/131), 55% (34/62) | [MMWR 75(37)](https://www.cdc.gov/mmwr/volumes/75/wr/mm7537e1.htm), 24 Sep 2026 |

**Where ascertainment is good, the BDBV CFR is 23–33%.** The disagreement is real, it is not
resolved here, and it remains the single number in this run most likely to be wrong.

**A new datum on the same axis, cutting slightly the other way:** the same model's
`confirmed_cfr_corrected` — the delay-corrected CFR among *confirmed* cases — has a median of
**0.462** (90% 0.412–0.505), i.e. *below* the crude 48.3%. And Save the Children reports a CFR of
**61% in ages 0–4** against 48% overall, with 961 child deaths.

The deaths/cases reporting-rate ratio is **1.641**, essentially unchanged from last run's 1.625.

---

## 6. Deliverable 5 — Late reporting (recent-week backfill)

### 6.1 The two-basis trap — no longer theoretical

- **(a) Report-date basis.** Right-truncation of a *completed* week is ≈ zero: **all 40
  consecutive daily transitions from 23 August to 2 October** have a cumulative delta exactly equal
  to that SitRep's own stated 24-hour count, nationally and by province. That is a **counting
  convention**, not an absence of delay — a late case enters as a *new* case on its entry date and
  never revises the week it belongs to.
- **(b) Occurrence basis** (symptom onset / date of death) — what the spec asks for. **This week it
  is documented rather than inferred**: OCHA's week-40 overview prints epi week 38 as 414/189
  where the 20 September vintage gives 475/222, with the 20 September cumulative untouched, and
  OCHA's own footnote names the mechanism (*"harmonisations rétrospectives"*, §1.9). Africa CDC
  gives the same week as 388. **Three vintages of one completed week.**

Reading (a) as (b) would understate right-truncation roughly fourfold.

### 6.2 Fitting the profile

Per scenario a delay distribution is drawn — a gamma body plus a "dragged backlog" tail — and

```
trunc[k] = mean over onset day t in {0.5 .. 6.5} of  F(t + 7k)
unreported_this_week = 1 - trunc[0]
late_report_fraction_+k = trunc[k] - trunc[k-1]
still_unreported_+k     = 1 - trunc[k]
```

so `u0 = Σ late_k + still_4` and `still_k = u0 − Σ_{j≤k} late_j` hold **exactly on every
scenario**, and only approximately for the published medians (which is what the spec asks for).
60,000 scenarios.

**The anchor the last run used is no longer published.** `results-2536` gave the share of a given
onset date's eventual reports arriving within 7 days as a median of 0.525, and that pinned the last
run's profile. **Build `results-2817` does not publish it**: its `posterior_summary.csv` carries
only `r, r0, doubling_time, T, R_T, CFR, C_T, p_drc, p_uganda, k, tau_test, lambda_bg,
daily_travellers`, and the summary page states only that the model *"accounts for time-varying
ascertainment and reporting delays"* without quantifying them. **The anchor is therefore a week
stale and the bands are widened to say so** (`mean_log_sd` 0.13 → 0.15 for cases, 0.15 → 0.17 for
deaths).

The central profile is **slowed** from F(7) = 0.528 to **F(7) = 0.505** on four dated observations
that delays got longer:

1. Laboratory samples **cannot be moved from Fataki to Bunia at all** (UN News, 1 Oct) — a whole
   health zone's specimens queued behind a security corridor.
2. MSF, 5 Oct: 34% of confirmed patients still in non-specialised facilities because of bed limits
   **and "delays in diagnosis"**.
3. National sample throughput **fell ~6%** week on week (418/day → 391/day) while positivity rose
   13.3% → 16.7%: the laboratory pipeline is the binding constraint, not demand.
4. Nord-Kivu isolation beds at **100% utilisation**, which lengthens presentation-to-swab.

| | F(7) | F(10) | F(14) | F(21) |
|---|---|---|---|---|
| adopted (cases): mean 8.2 d, cv 0.74, tail 5% @ 22 d | **0.505** | 0.683 | 0.830 | 0.941 |
| last run (cases) | 0.528 | 0.710 | 0.855 | 0.955 |
| empirical profile in the repository's data documentation | 0.55–0.60 | 0.85 | — | 0.98–0.99 |

Central profiles (`trunc[0..4]`): **cases 0.230, 0.693, 0.896, 0.962, 0.983**;
**deaths 0.202, 0.590, 0.805, 0.905, 0.950**.

`mean_log_sd = 0.15` spans a mean case delay of 6.4–10.5 days at 90%, i.e. an F(7) of about
0.42–0.60 — wider than last run's, which is where it belongs now that the quantity it was anchored
to is unpublished.

### 6.3 Deaths, and what could not be assessed

Deaths are set ~2.0 days slower than cases with a heavier tail, on a **directly observed
mechanism**: the EDS burial tables carry explicit *"reports de la veille"* queues (Ituri carried
8 deferred EDS alerts on both 28 September and 2 October), there is a **burial-team strike in
Bunia**, and there is no corresponding queue in the case channel.

Signals that could **not** be assessed:

1. **INSP's onset-basis epidemic curve shows only a rolling 21 days with no cumulative n**, so the
   triangle's *level* cannot be measured from the primary source at all.
2. **The model no longer publishes the 7-day share**, so the shape at k = 1..4 is this run's,
   informed by the repository's own data documentation (empirically *"around 55–60% by 7 days, 85%
   by ~10 days and 90%+ by ~12 days … 95% by ~2.5 weeks, 98–99% by ~3 weeks"*, with the instruction
   to *"quote the interval, not the point"*).
3. **No published death-specific delay distribution exists anywhere.** The death profile is a
   mechanism-based offset, not a fit.
4. **The revision magnitudes in §6.1 are known for one week (38) from two vintages.** No full
   reporting triangle is published by anyone.

---

## 7. Cross-deliverable reconciliation

### 7.1 Numbers ↔ Turning points

**Identical by construction, not merely consistent.** The regime probabilities are the same 200,000
paths of the Numbers distribution, re-read through `classify()` (§3.2). No path is classified by
its median; every path is classified on its own endpoint. `G_NOW` is measured from the observed
series by two estimators that are averaged (§3.1), and the central path's average weekly rate stays
inside `band(h)` of it at every horizon — |−0.0305 − (−0.0675)| = 0.037 against a +1 band of
0.123 — which is why `continued_trend` is the modal regime throughout even at 0.44–0.49, and why
the Numbers median and the Turning-points mode tell the same story: *a slow decline resumes from a
higher level, but with genuinely even odds that it does not.*

### 7.2 Numbers ↔ Underreporting

The Numbers forecast **reported** counts, so ascertainment enters only through *changes* in
reporting over the window. **Stable ascertainment over the four weeks is assumed and stated**
(§2.4), with the explicit caveat that week 40's positivity-up-on-volume-down pattern suggests
ascertainment *fell* in the anchor week and that both error directions are live.

The reported death-to-case relationship is kept consistent with the two streams' different
ascertainment by tying deaths to cases through the *reported* ratio (0.477) rather than a CFR, and
the two deliverables then agree on the same true CFR from two directions:

```
from the ratio:      0.477 x 0.390 / 0.640  =  0.2907
from the cumulative: (4,151/0.640) / (8,572/0.390)  =  6,486 / 21,980  =  0.2951
```

The reported cumulative CFR in the Numbers forecast drifts **48.43% → 48.44% → 48.43% → 48.46% →
48.46%** across the four horizons — essentially flat, which is the correct signature of a
near-flat epidemic in which deaths lag cases only slightly, and which stays inside the 30–60% band
this series has used throughout.

### 7.3 Late reporting ↔ Underreporting

The two **partition** the missing reports: underreporting covers reports that never arrive, late
reporting the delay among reports that do. The spec's joint quantity — the implied share of the
cohort's **true** cases reported by +k, `reporting_rate × (1 − still_unreported_+k)` — is:

| | +1 | +2 | +3 | +4 | limit |
|---|---|---|---|---|---|
| **cases** (rr = 0.390) | 0.271 | 0.349 | 0.374 | 0.383 | → 0.390 |
| **deaths** (rr = 0.640) | 0.379 | 0.515 | 0.578 | 0.607 | → 0.640 |

**This is plausible and it is the check that matters.** Each series converges monotonically on its
own permanent reporting rate and never exceeds it — exactly what "the delay resolves, the
undercount does not" means. Of week 40's true cases, ~27% are confirmed a week after the cohort
closes, ~38% after a month, and the remaining ~61% never will be. For deaths: ~38%, ~61%, and ~36%
never. The deaths curve sits above the cases curve at every horizon *and* converges higher, which
is the same statement as `reporting_rate(deaths) > reporting_rate(cases)` in §5 — the corpse-swab
channel finds fatal cases the passive case channel misses.

**Identity check on the published medians** (the spec requires it only approximately, because the
identities hold per scenario and quantiles are taken afterwards):

```
cases   u0 = 0.768   vs   sum(late_+k) + still_+4 = 0.741 + 0.019 = 0.760   (-0.008)
deaths  u0 = 0.795   vs   sum(late_+k) + still_+4 = 0.734 + 0.052 = 0.786   (-0.009)
```

### 7.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers**,
and the assumed backlog arrival is consistent between the two because of the counting convention in
§6.1: in the report-date series a late case enters as a *new* case on its entry date and never
revises the week it belongs to. So a completed reported week is final on that basis, the series
Numbers forecasts is **not** right-truncated, and no truncation correction is applied. In steady
state, reported-per-week ≈ onset-per-week shifted by the mean delay, and the delay is assumed
stable in level though slowed in central value this run (§6.2).

**Reading the recent move in light of the late-reporting estimate is the sharpest version of this
check, and this week it cuts the opposite way from last week.** Last run asked whether week 39's
low print was a *reporting slowdown* that would catch up. **It partly was.** Week 40 delivered
+17.5% in reported counts while sample throughput fell 6% and positivity rose 3.4 points. Two
readings are consistent with that, and this run does not fully separate them:

1. **Transmission genuinely rose** (the positivity-on-falling-volume argument), in which case the
   reported rise understates the true rise.
2. **A week-39 laboratory backlog cleared into week 40.** The counting convention means such a
   backlog enters as *new* cases in week 40 rather than revising week 39 — and OCHA's documented
   13% downward revision of week 38 (§1.9, §6.1) proves the occurrence-basis triangle really does
   move.

**The two readings have the same sign for the +1 forecast and opposite signs for +2.** If week 40
contains cleared backlog, week 41 should fall back; if it is pure transmission, week 41 should
hold or rise. **That is precisely the ambiguity `TAU_DRIFT = 0.150` and the 0.26 `reacceleration`
probability are sized to carry**, and it is why this run does not resolve it by picking a side.
Against reading 2: a backlog clearing would show *falling* positivity among those tested as the
queue of lower-prior samples drains, and positivity rose in both major provinces.

### 7.5 Spillover ↔ the rest

Same anchor, same hotspot read, and a **mechanical** link rather than a narrative one: each
neighbour's weekly importation hazard is `H_i · (C_k/C_0)^0.90` evaluated on the *same simulated
case paths* as Numbers and Turning points (§4.3). Three consequences:

- The near-flat central path of §2 barely decays any neighbour's probability — the reason the
  levels rise this week even before the per-neighbour evidence is applied.
- The `reacceleration` paths of §3, now at 0.26–0.30, are the paths on which every neighbour's
  hazard is highest — so the spillover numbers already contain the turning-point uncertainty, and
  they contain more of it than last week.
- `ANY_NEIGHBOUR` is the **path fraction** with ≥1 event, so the positive dependence induced by
  that shared driver is built in rather than assumed away.

The elasticity is raised to **0.90** precisely because the DRC trajectory *near each border* is now
the national trajectory or faster: **Uganda** gets the Beni/Kasindi–Mpondwe growth and the Djugu
displacement toward Lake Albert; **Rwanda** gets Nord-Kivu's ×1.432 week; **South Sudan** gets
Dungu plus a flat Haut-Uélé behind it; **CAR** and **Republic of the Congo** get static adjacent
geography (Bas-Uélé 10, Sud-Ubangi 2, unchanged all week) and so are cut in level despite the
national rebound; **Burundi** gets Sud-Kivu's dormancy and so moves least; **Tanzania, Zambia,
Angola** get only the long-distance channel.

---

## 8. Register: what changed, what is retracted, and the pharmaceutical check

### 8.1 Scoring the 2026-09-29 run

| target | forecast (median) | realised | ratio | inside 50%? | inside 90%? |
|---|---|---|---|---|---|
| week 40 new cases | 333 (50%: 294–372; 90%: 244–450) | **456** | 1.369 | **no** | **no** |
| week 40 new deaths | 168 (50%: 151–186; 90%: 125–224) | **227** | 1.351 | **no** | **no** |
| anchor at 27 Sep (imputed Sunday) | 8,113 / 3,930 | **8,116 / 3,924** | — | — | — |
| week 39 total (imputed Sunday) | 380 / 198 | **383 / 192** | — | — | — |

**This is the worst miss in the series' history and the first to fall outside the 90% band on both
metrics.** What changed as a result, each traceable to a named parameter:

| change | parameter | from → to |
|---|---|---|
| directional weighting retired | the +1 blend | 70/30 toward continuation → 40/40/20 flat/trend/continuation |
| bands widened | `TAU_DRIFT` | 0.105 → **0.150** |
| | `SIGMA_LEVEL` | 0.110 → 0.100 |
| | `NB_SIZE_CASES` | 120 → 110 |
| | implied +1 log-sd | 0.185 → **0.209** |
| regime estimator changed | `G_NOW` | mean of last two steps → mean of (6-week slope, 3-step mean) |
| regime band narrowed | `TREND_BAND` | 0.10 → **0.055** (≈ 2 se of the measured slope) |
| spillover re-levelled | `EXPOSURE_ELASTICITY` | 0.70 → **0.90**; `ANY` imported +4 0.223 → **0.276** |
| ascertainment cut | `REPORTING_RATE` cases / deaths | 0.400 → 0.390 / 0.650 → 0.640 |
| delay slowed and widened | `DELAY["cases"]` mean / `mean_log_sd` | 7.8 → 8.2 d / 0.13 → 0.15 |

### 8.2 Corrections to earlier runs in this series

1. **Week 39 is corrected** from the imputed 380/198 to the observed **383/192**, and its anchor
   from 8,113/3,930 to **8,116/3,924** (INSP N°136, published 2026-09-29T11:58).
2. **Weeks 35–39 were recomputed from the primary daily series and reproduce the published values
   exactly.** Weeks 33 and 34 are carried forward and **could not be re-verified** — SitReps
   N°094–N°100 are no longer served by `insp.cd`. This is a new, explicit caveat.
3. **The weekly series is vintage-dependent** (§1.9). Week 38 reads 475 (report-date / WHO AFRO
   SitRep 19), 414 (OCHA from SitRep N°134 and N°141) or 388 (Africa CDC EIWR). This run forecasts
   the **report-date** series and says so.
4. **The 2026-09-29 run's week-40 central call was wrong in a specific, informative direction**,
   and the direction is the opposite of the 2026-09-22 run's. Both errors are extrapolations of
   the latest step. §2.2 is the fix.
5. Retractions made by the 2026-09-29 run — the September "newly affected health zones" list
   (only Dungu and Bulu were real), the Africa CDC "30–40%" provenance, the community-death-share
   figures, the health-worker CFR denominator, and the late-reporting mis-specification — all
   **stand and are carried forward**.

### 8.3 The pharmaceutical check

Per the spec, no pharmaceutical-driven change in incidence is assumed, and this run **verifies**
rather than assumes it — which matters this week in the opposite direction from last week, because
it would be easy to attribute a rebound to the vaccine stockouts.

- **SAGE has ruled.** On 19 August 2026 SAGE concluded that the evidence remains insufficient for
  programmatic use of Ervebo® against BVD and that it be used **only within a research protocol**.
  Ervebo is rVSV-ZEBOV, a *Zaire* ebolavirus vaccine; this is a Bundibugyo outbreak. ECDC CDTR 40
  restates that no licensed product exists; ChAdOx1-BDBV (Oxford), Moderna mRNA, two rVSV
  candidates and MVA-CR19 are all pre-clinical or early-phase. The **world's first BDBV-specific
  human dose** was given on 24 July 2026 in the Oxford Phase I trial.
- **Uptake is trivial, frontline-worker only, and in stockout.** National cumulative was **6,897
  vaccinated** at 28 September against 8,572 cases. Ituri reached 817 by 30 September and then
  *"une rupture temporaire du stock d'ERVEBO a entraîné l'arrêt temporaire des activités de
  vaccination et de recherche"*. Tshopo's rupture **persists** (N°135: *"Rupture totale de vaccin
  ERVEBO à la Tshopo (0 dose congelée ; 47 doses décongelées restantes)"*; N°137: the two providers
  confirmed on 28 September *"n'étaient ni vaccinés ni sous PEP"*). Bas-Uélé is at 1,147 of a
  13,202 target (8.7%). **No ring vaccination of contacts is described anywhere.**

**Conclusion: the pharmaceutical contribution to incidence over the next four weeks is effectively
zero, in both directions.** The vaccine stockouts are real and are evidence of a strained response,
but they cannot mechanically explain a 17.5% weekly rise in a programme that has reached 6,897
frontline workers against an epidemic of 8,572 confirmed cases. Week 40's rebound is therefore
non-pharmaceutical — a loss of non-pharmaceutical control (contact tracing at 73.1%, burial teams
on strike in Bunia, a transit centre burned, response suspended in three health zones) in a
province where beds are at 100% utilisation.

---

## 9. Self-check

Run `python3 reasoning/code/validate_2026_10_06.py` — it exits non-zero on any violation and
reports **"All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160 rows)."**

| deliverable | rows | checks enforced |
|---|---|---|
| numbers | **16** | header exact; 19 quantiles ascending; non-negative integers; cumulative ≥ anchor at every quantile and non-decreasing across horizons at every quantile; `+1` cumulative = anchor + `+1` new **at every quantile** |
| turning_points | **40** | header exact; probabilities ∈ [0,1] at 2 dp; `continued_trend + any_substantial_change = 1`; `any_substantial_change = plateau + peak_decline + reacceleration` |
| spread | **80** | header exact; 3 dp; 9 neighbours + `ANY_NEIGHBOUR`; non-decreasing across +1..+4; `local ≤ imported` at every horizon; `maxᵢ pᵢ ≤ ANY ≤ min(1, Σᵢ pᵢ)` on the **published rounded** values |
| underreporting | **6** | header exact; no horizon columns; 3 dp (rates) / 2 dp (factor); ascending; `reporting_rate ∈ (0,1]`; `underreporting_rate[q] = 1 − reporting_rate[rev q]` and `underreporting_factor[q] = 1/reporting_rate[rev q]` within the double-rounding budget |
| future_underreporting | **18** | header exact; 3 dp; fractions ∈ [0,1]; ascending; `horizon = 0` only for `unreported_this_week`, keyed to `current_week_ending`; `still_unreported` non-increasing in k and ≤ `unreported_this_week` **at every quantile level** |

Shared-frame columns (`forecast_date` = 2026-10-06, `anchor_date` = 2026-10-04) are identical
across all five CSVs, and `days_from_anchor` / `horizon_date` match the horizon label in all four
horizon-bearing files. The `ANY_NEIGHBOUR` bounds hold with margin at every horizon
(imported +4: 0.092 ≤ 0.276 ≤ 0.315).

**One published value deserves a reader's note:** `0.000` in the spread CSV (Tanzania, Zambia and
Angola local transmission at +1) means **below 0.0005, not zero.**

---

## 10. Summary

The DRC BDBV epidemic **did not continue the decline the last two runs forecast**. Week 40 closed
at **456 confirmed cases / 227 confirmed deaths** (five days observed, the weekend imputed) against
week 39's now-observed 383 / 192 — up 17.5% and 16.8%, with the imputation-free Monday–Friday
comparison at 256 → 326 = **×1.273** — and **test positivity rose in both major provinces while
sample volume fell** (Ituri 15.4% → 18.0%, Nord-Kivu 9.8% → 15.4%), so the rebound is a real change
in transmission rather than a testing artefact. **Nord-Kivu is now the engine**: ×1.432
Monday–Friday, more new cases than Ituri on 2 October for the first time, the outbreak's first new
health zone in sixteen days (Alimbongo), and contact follow-up at 60.2% in that province while the
Kigonze transit centre burned, burial teams struck in Bunia and Fataki's samples could not reach
the laboratory. This run therefore forecasts a **slow decline resuming from a higher level** — a +1
median of **440 cases / 214 deaths** and a cumulative of **10,243 / 4,964 by 1 November** — with
**much wider bands** (+1 log-sd 0.209 against the last run's 0.185) and near-even regime
probabilities (`continued_trend` 0.44, `reacceleration` 0.26 at +1), because this series oscillates
and two consecutive runs have now missed in opposite directions. Against the anchor, roughly
**61% of true cases and 36% of true deaths are never reported as confirmed**, implying ~21,980 true
cases and ~6,486 true deaths at an implied true CFR of ~29.5% — defended on the measured
health-worker CFR of 23.3% against the published model's ~0.49, and flagged again as the number
most likely to be wrong. **Spillover risk is raised about a quarter**, to a **27.6%** chance that
any of the nine neighbours reports an imported case within four weeks, with **Rwanda moved from
fifth to third** because the province that is accelerating is the one that faces it.

**The five are mutually coherent.** Turning points are the Numbers distribution re-read path by
path, not a separate judgment. Spillover runs on the same simulated case paths, so the national
trajectory and its uncertainty propagate into every neighbour's probability and into
`ANY_NEIGHBOUR`'s dependence structure. Underreporting and Numbers agree on the same true CFR from
two directions (0.2907 from the reported death-to-case ratio, 0.2951 from the cumulative counts).
Late reporting and underreporting partition the missing reports exactly, with
`reporting_rate × (1 − still_unreported_+k)` converging monotonically on each metric's permanent
rate and never exceeding it. And the week-40 rise is read consistently across Numbers and late
reporting: the counting convention makes a completed reported week final on a report-date basis,
the occurrence-basis triangle is now *documented* to revise (OCHA's week 38: 475 → 414), and the
two readings of the rebound — real transmission versus a cleared week-39 backlog — are left
unresolved on purpose, carried by `TAU_DRIFT` and by a `reacceleration` probability that no longer
collapses toward zero.
