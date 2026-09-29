# BDBV 2026 DRC outbreak — forecast reasoning, sources and reconciliations

**`forecast_date` 2026-09-29 · `anchor_date` 2026-09-27 (end of epi week 39) · `country` DRC**

Tenth weekly run. Five deliverables, all at `forecasts/all/<category>/2026-09-29_full.csv`.
Every value is produced by the code in `reasoning/code/`:

| file | what it is |
|---|---|
| `reasoning/code/bdbv_model.py` | the Monte-Carlo engine and the five emitters (pure stdlib) |
| `reasoning/code/run_2026_09_29.py` | every input and every judgment call, as a named parameter |
| `reasoning/code/validate_2026_09_29.py` | the specification's constraints, re-checked against the emitted CSVs |

```sh
python3 reasoning/code/run_2026_09_29.py        # rebuild the five CSVs
python3 reasoning/code/validate_2026_09_29.py   # re-check every constraint
```

`N_PATHS = 200000`, `SEED = 20260929`, no external dependencies, so every published number
is reproducible to the digit.

> **Format note.** This run emits the specification's **nineteen** quantile columns
> (`lo90 … lo10, median, hi10 … hi90`). The nine earlier runs in this repository emit five
> (`median, lo50, hi50, lo90, hi90`) and are left exactly as published, so
> `scripts/validate_forecasts.py` still passes on them; this run is built and checked by the
> two scripts above instead.

---

## 0. Headline

**The decline is now two weeks old, national rather than provincial, and confirmed twice over
by a measurement that cannot be faked by a reporting artefact.** Week 39 comes in at
**380 confirmed cases / 198 confirmed deaths** against week 38's corrected **475 / 222** — a
second consecutive step of ×0.80. The Monday–Saturday like-for-like comparison, which contains
no imputed day at either end, is **414 → 334 = ×0.807**, almost exactly the ×0.806 measured a
week earlier.

Three things changed this week and all three point the same way:

1. **The decline broadened from one province to two.** Last week Nord-Kivu fell ×0.60 while
   Ituri — 62% of *new* cases and 76.3% of the cumulative — was flat at ×0.98. This week Ituri
   falls ×0.823 and Nord-Kivu ×0.778. A decline carried by the largest province as well as the
   second is a different object from a decline carried by the second alone. (The ~61% figure
   carried in earlier runs as "Ituri's share of the epidemic" is the share of *recent* cases;
   INSP consistently reports Ituri at 76–77% of the cumulative.)
2. **Test positivity fell in both major provinces while sample volume rose in both.** Ituri
   23.1% → 15.4% on ~183 → ~225 samples/day (+23%); Nord-Kivu 13.0% → 9.8% on ~155 → ~167
   samples/day (+8%). An artefact that suppresses counts also suppresses alerts and *raises*
   positivity. This is the same test that carried last week's call, run again in a second
   province, and passed again.
3. **Last week's forecast was wrong in a specific, informative direction.** The 2026-09-22 run
   forecast 455 for week 39 against a realised 380 — a ratio of 0.835, **outside its own 50%
   band** — because it damped a fresh ×0.81 decline to ×0.97. Damping a one-week-old turn was
   defensible. Damping a two-week-old, two-province turn is not.

So this run **reverses the weight it puts on continuation**: where the 2026-09-22 run blended
70/30 toward the no-change null, this one blends **70/30 toward continuation**, giving a +1
median of **331** against a pure-continuation 304 and a flat-null 380.

**But it does not extrapolate ×0.80,** and the reason is concrete and dated. **The last
observed day of the week is the week's highest.** 26 September printed 78 cases nationally and
57 in Ituri — Ituri's largest day of the week — on a **Mandima health-zone cluster that went
9 → 25 cases (+177.8%)** and supplied 74.1% of Ituri's community deaths that day, in the same
health zone whose burial teams had been failing to swab bodies *"faute d'intrants et
d'équipes"* on 22–24 September. Alongside it, contact follow-up fell monotonically from 83.4%
(23 Sep) to **74.7%** (26 Sep), a series low, and alert verification fell to 89.1%, also a
series low. Those are the reasons `reacceleration` does not go to zero and the central path
damps toward a ×0.92 weekly factor rather than holding ×0.80.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

All current-outbreak counts are taken from the **DRC national daily situation reports**
published by the **Institut National de Santé Publique (INSP)**, `insp.cd`, as the task
requires, because the forecasts are scored against that series. Each day is read from its own
PDF; the PDF's own `Date de rapportage` field is used as the reporting date (the post title
drifted one day ahead of the reporting date from 5 September, but for N°129–135 **title,
filename and `Date de rapportage` all agree again**).

| Reporting date | SitRep | URL | Cum. cases | Cum. deaths | Stated 24h new | Stated CFR |
|---|---|---|---|---|---|---|
| Sun 20 Sep 2026 | N°129 | [`SitRep_MVEBDB_129_20_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_129_20_09_2026.pdf) | 7,733 | 3,732 | +61 / +33 | 48.3% |
| Mon 21 Sep 2026 | N°130 | [`…_130_21_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_130_21_09_2026.pdf) | 7,773 | 3,759 | +40 / +27 | 48.4% |
| Tue 22 Sep 2026 | N°131 | [`…_131_22_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_131_22_09_2026.pdf) | 7,820 | 3,779 | +47 / +20 | 48.3% |
| Wed 23 Sep 2026 | N°132 | [`…_132_23_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_132_23_09_2026.pdf) | 7,890 | 3,799 | +70 / +20 | 48.1% |
| Thu 24 Sep 2026 | N°133 | [`…_133_24_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_133_24_09_2026.pdf) | 7,946 | 3,833 | +56 / +34 | 48.2% |
| Fri 25 Sep 2026 | N°134 | [`…_134_25_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_134_25_09_2026.pdf) | 7,989 | 3,852 | +43 / +19 | 48.2% |
| Sat 26 Sep 2026 | N°135 | [`…_135_26_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf) | 8,067 | 3,901 | +78 / +49 | 48.4% |
| Sun 27 Sep 2026 | N°136 | **not published as of 2026-09-29** | — | — | — | — |

*Publication dates are the PDFs' own `Date de publication` — one day after each reporting
date. Files were retrieved 2026-09-29.*

**Audit: zero silent retrospective additions, for the fifth week running.** On every one of the
seven published days the change in the cumulative equals that SitRep's own stated 24-hour
count, for both metrics, nationally and in all seven provinces. The chain reads
7,672 →+61→ 7,733 →+40→ 7,773 →+47→ 7,820 →+70→ 7,890 →+56→ 7,946 →+43→ 7,989 →+78→ 8,067 on
cases and 3,699 →+33→ 3,732 →+27→ 3,759 →+20→ 3,779 →+20→ 3,799 →+34→ 3,833 →+19→ 3,852 →+49→
3,901 on deaths.

**Two of these figures were re-verified directly from the primary PDFs by the main session**,
independently of the research pass: N°135 (26 Sep) states *"la RDC cumule 8 067 cas confirmés
dont 3 901 décès, soit une létalité de 48,4 %"* with 78 new cases and the Mandima passage
quoted in §0, and N°129 (20 Sep) states *"un total cumulé de 7 733 cas confirmés dont 3 732
décès … létalité de 48,3 %"* with 61 new cases.

**N°136 (Sunday 27 September) does not exist as of this forecast date.** Verified three ways:
the `insp.cd` WordPress media API returns no asset newer than `SitRep_MVEBDB_135_26_09_2026.pdf`
(uploaded 2026-09-28T05:08:48; the newest content of any kind on the site is 2026-09-28T09:21),
the posts API's newest SitRep post is N°135, and direct probes of
`https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_136_27_09_2026.pdf` and eight
filename/slug variants all return **HTTP 404** (re-probed by the main session: 404). This is the
**third consecutive Sunday gap** — N°122 (13 Sep) and N°129 (20 Sep) also did not exist at their
forecast dates and appeared two days later. It is a publication-calendar artefact, not missing
data.

### 1.2 The Sunday imputation

Six of seven days of week 39 are primary-sourced; Sunday 27 September is imputed from the
measured day-of-week profile. **Five fully-observed weeks** now support it — one more than last
run, because week 38's Sunday (N°129) published on 2026-09-22T22:18, hours after the last
forecast, and is now primary data:

| week | Sun cases | Mon–Sat | ratio wk/(Mon–Sat) | Sun deaths | Mon–Sat | ratio |
|---|---|---|---|---|---|---|
| wk34 | 70 | 493 | 1.1420 | 38 | 264 | 1.1439 |
| wk35 | 59 | 457 | 1.1291 | 39 | 231 | 1.1688 |
| wk36 | 82 | 504 | 1.1627 | 51 | 225 | 1.2267 |
| wk37 | 58 | 514 | 1.1128 | 35 | 249 | 1.1406 |
| wk38 | 61 | 414 | 1.1473 | 33 | 189 | 1.1746 |
| **5-week mean** | | | **1.13878** (sd 0.0189) | | | **1.17092** (sd 0.0346) |

**The last run's 0.3% downward shade is retired.** It was applied because the method had
overshot twice running; on week 38 it **undershot** — imputed Sunday 55 against a true 61,
imputed week 469 against a true 475. Two misses in one direction followed by one in the other
is no evidence of bias, so the plain five-week mean is used (`SUNDAY_RATIO_CASES = 1.13878`,
`SUNDAY_RATIO_DEATHS = 1.17092` in `run_2026_09_29.py`).

```
cases   334 × 1.13878 = 380.3  ->  Sunday 46,  WEEK 39 = 380
deaths  169 × 1.17092 = 197.9  ->  Sunday 29,  WEEK 39 = 198
```

**Anchor: 8,113 confirmed cases / 3,930 confirmed deaths at Sunday 27 September 2026**, implied
CFR 48.44%, consistent with the 48.1–48.4% INSP printed every day of the week. DRC reports zero
probable cases and zero probable deaths nationally, so confirmed = total on the published basis
(that zero is itself a structural undercount — see §5 — but the anchor must match the published
basis it will be scored against).

**The imputation is not load-bearing.** It moves ~12% of one week. Every substantive conclusion
in §0 rests on the Monday–Saturday like-for-like comparison, which has no imputed day at either
end.

### 1.3 The weekly series

De-contaminated weekly-new confirmed, Monday–Sunday:

| wk33 | wk34 | wk35 | wk36 | wk37 | wk38 | wk39 |
|---|---|---|---|---|---|---|
| 640 / 364 | 563 / 302 | 516 / 270 | 586 / 276 | 572 / 284 | **475 / 222** | **380 / 198** |

Case log-steps: −0.128, −0.087, +0.127, −0.024, **−0.186**, **−0.223**.
Death log-steps: −0.187, −0.112, +0.022, +0.029, **−0.246**, **−0.114**.

**Week 38 is corrected** from the 469 / 220 the 2026-09-22 run published (imputed Sunday) to the
observed **475 / 222**.

### 1.4 Provincial decomposition (7-day, Sunday scaled)

| province | wk37 | wk38 | wk39 | wk38 factor | wk39 factor |
|---|---|---|---|---|---|
| Ituri | 294 | 288 | 237 | 0.980 | **0.823** |
| Nord-Kivu | 242 | 144 | 112 | 0.595 | **0.778** |
| Haut-Uélé | 28 | 30 | 23 | 1.071 | 0.767 |
| Tshopo | 6 | 11 | 5 | 1.833 | 0.455 |
| Bas-Uélé | 1 | 2 | 3 | 2.000 | 1.500 |

Cumulative at 26 Sep by province (cases / deaths), INSP N°135 Tableau 1: Ituri 6,155 / 2,834;
Nord-Kivu 1,523 / 906; Haut-Uélé 331 / 139; Tshopo 43 / 16; Bas-Uélé 10 / 4; Sud-Kivu 3 / 1;
Sud-Ubangi 2 / 1. Total 8,067 / 3,901 — the provincial table closes to the national total
exactly.

**Geographic spread stopped this week.** Every SitRep from 20 to 26 September states *"Aucune
nouvelle zone de santé n'a été touchée au cours des dernières 24 heures"*: **63 of 167 health
zones (37.7%) in 7 provinces, 246 of 3,104 health areas (7.9%), unchanged for seven consecutive
days.** N°129 and N°130 add that 55 zones remain active and 8 have reported no confirmed case
for ≥42 days. The only geographic novelty is Sud-Ubangi's **second** confirmed case (ZS Bulu,
22 Sep, N°131), which INSP continues to classify as imported and excludes from the active-zone
count. Last week's run had three new zones and a rising zone count; a static count for a full
week is a further, independent decline signal.

### 1.5 Surveillance process indicators, week 39

| date | SitRep | alerts | verified | validated suspects | contacts under follow-up | follow-up rate |
|---|---|---|---|---|---|---|
| 20 Sep | N°129 | 1,764 | 99.0% | 318 | 33,520 | 81.4% |
| 21 Sep | N°130 | 1,898 | 98.6% | 359 | 31,612 | 84.5% |
| 22 Sep | N°131 | 2,806 | 95.8% | 449 | 32,745 | 78.3% |
| 23 Sep | N°132 | 2,173 | 98.2% | 353 | 32,342 | 83.4% |
| 24 Sep | N°133 | 1,877 | 98.6% | 300 | 29,542 | 79.2% |
| 25 Sep | N°134 | 1,924 | 98.3% | 321 | 30,018 | 77.8% |
| 26 Sep | N°135 | 2,340 | 89.1% | 355 | 31,034 | **74.7%** |

**This is the one indicator block that moved the wrong way**, and it moved the wrong way
monotonically over the last four days of the week. It is the main reason the central path damps
rather than extrapolating, and the main reason `reacceleration` stays materially above zero at
every horizon.

### 1.6 Laboratory volume and positivity

| province | wk38 positivity (samples/day) | wk39 positivity (samples/day) | change |
|---|---|---|---|
| Ituri | 23.1% (~183) | **15.4%** (~225) | −7.7 pp on **+23%** volume |
| Nord-Kivu | 13.0% (~155) | **9.8%** (~167) | −3.2 pp on **+8%** volume |
| National (wk39, Mon–Sat) | — | **13.3%** (2,507 samples, 334 confirmed) | — |


### 1.7 Independent cross-validation of the series

Every international source published in the window reproduces the INSP daily bulletin
faithfully. Four independent cut-offs match INSP digit for digit:

| Source | Published | Data cut | Cases / deaths | Verdict |
|---|---|---|---|---|
| [WHO AFRO Weekly External Situation Report 19](https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-4) ([PDF](https://iris.who.int/bitstreams/795534d8-edf3-4352-a141-2cc87ddfa561/download)) | 24 Sep 2026 | 20 Sep | 7,733 / 3,732 | **exact match** |
| [IOM Multi-Country Situation Report No. 19](https://reliefweb.int/report/democratic-republic-congo/iom-multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-19-14-20-september-2026) | 25 Sep 2026 | 20 Sep | 7,733 / 3,732 | **exact match**; states 61 new cases on 20 Sep |
| [WHO DON618](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618) | 25 Sep 2026 | 23 Sep | 7,890 / 3,799 | **exact match** |
| [ECDC CDTR week 39](https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-39-2026.pdf) | 25 Sep 2026 | 23 Sep | 7,890 / 3,799 | **exact match**, incl. the seven-province table |
| [ECDC live outbreak page](https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda) | 28 Sep 2026 17:05 | 26 Sep | 8,067 / 3,901 | **exact match**, incl. all seven provinces and 74.7% contact follow-up |

**WHO AFRO Situation Report 19 independently confirms the corrected week 38 to the digit**: it
gives "new confirmed cases, last 7 days" as **475** and deaths as **222** at a 20 September data
cut — exactly the values this run chains from, and exactly the values that replace the
2026-09-22 run's imputed 469 / 220.

### 1.8 What the agencies say about the trend

Every agency in the window describes a modest, geographically uneven national decline that
**nobody is willing to call a peak** — and every one of those statements is at a data cut of
20–23 September, i.e. **before** most of week 39.

- **WHO AFRO SitRep 19** (data to 20 Sep): the seven-day moving average was "rebounding in early
  September before declining in the most recent days… This national pattern masks divergent
  provincial trajectories." 21-day comparison (31 Aug–20 Sep vs 10–30 Aug): **1,633 vs 1,719
  cases, −5.0%**; deaths **782 vs 939, −16.7%**. Ituri −25.8%, Haut-Uélé −18.3%, but
  **Nord-Kivu +72.7%** (341→589), peaking mid-September. Its *Situation interpretation* is blunt:
  *"The outbreak remains uncontrolled and increasingly geographically dispersed."*
- **WHO DON618** (25 Sep, data to 23 Sep): *"a resurgence in early September followed by a decline
  over the most recent reporting days. However, the aggregate national trend conceals substantial
  variation…"* Flags **Nord-Kivu's CFR at 59.7%**, the highest in the outbreak.
- **Africa CDC Emergency Consultative Group**, [17 Sep](https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/):
  declines in Ituri "are encouraging" but *"the available data do not yet confirm that the
  outbreak has reached its peak"*; community deaths "around 60% of reported deaths"; PHECS
  maintained; gains *"remain vulnerable to reversal if interventions are relaxed too early."*
- **WHO DG Tedros**, [23 Sep](https://www.healio.com/news/infectious-disease/20260923/expert-urges-caution-despite-encouraging-signs-in-ebola-outbreak):
  *"We're now starting to see encouraging signs that we're gaining ground"* — with Maria Van
  Kerkhove: *"cautiously optimistic… but we need to be realistic."*
- **Africa CDC**, [28 Sep via AP/Al Jazeera](https://www.aljazeera.com/news/2026/9/28/ebola-cases-surpass-8000-as-drc-struggles-to-control-outbreak):
  the outbreak is **"not under control"**; a complete vaccine stockout is reported in Tshopo and
  "low capacity" to treat cases in Ituri health centres; DRC "runs out of health workers"; a
  ruling-party official was fatally attacked in Butembo after discussing prevention on radio.
- **epiforecasts** (dev channel, "Last updated 27 September 2026, data as of 22 September 2026",
  [summary](https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary) /
  [national](https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national)) gives the sharpest
  quantitative statement of a turn: **latest R_T 30% CrI 0.88–1.01, 60% CrI 0.80–1.10, 90% CrI
  0.66–1.31**, and a **latest growth rate of −0.029 to +0.021/day (90%)** whose doubling time
  spans zero. That is down from R_t ≈ 1.012 with P(R_t>1) ≈ 0.55 at the 16 September cut the last
  run used. Per province, P(R>1) is Ituri **29%**, Nord-Kivu **36%**, Haut-Uélé **39%**, other
  provinces 83%.

**This run's central path is more decisive than any of those statements**, and that is a
deliberate choice, not an oversight: every agency statement above is cut at 20–23 September and
therefore contains at most three days of week 39. The two pieces of evidence that move this run —
Ituri joining the decline, and Ituri's positivity falling 7.7 points on 23% more testing — are
both visible only in the 21–26 September SitReps.

---

## 2. Deliverable 1 — Numbers

### 2.1 The model

One Monte-Carlo simulation of **200,000 joint paths** of weekly-new reported confirmed cases and
deaths (`bdbv_model.Simulation`, seed 20260929). In logs, for horizon k = 1..4:

```
d        ~ Normal(MU_DRIFT, TAU_DRIFT)                 path-level regime draw
g_k      = G_LONG + (d - G_LONG) * PHI**(k-1)          drift, mean-reverting
log L_k  = log L_{k-1} + g_k + eta_k,  eta ~ N(0, SIGMA_LEVEL)
C_k      ~ NegBin(mean = L_k, size = NB_SIZE_CASES)    the REPORTED count
```

with `L_0 = C_0 = 380`, the observed week-39 count. Deaths are **not** modelled independently —
they are tied to the case path through the reported death-to-case ratio, which keeps the reported
CFR inside its historical band by construction:

```
R        ~ LogNormal(log RATIO_0, RATIO_SD), clipped to [RATIO_MIN, RATIO_MAX]
base_k   = LAG_W * L_{k-1} + (1 - LAG_W) * L_k
D_k      ~ NegBin(mean = R * exp(N(0, RATIO_WEEK_SD)) * base_k, size = NB_SIZE_DEATHS)
```

`new` at +k is the quantile of `C_k` (for +1 this is the 7-day bridging interval from the anchor
exclusive to 4 Oct inclusive, `days_from_anchor` = 7, which here coincides with a full epi week).
`cumulative` at +k is the quantile of `8113 + Σ_{j≤k} C_j`. **Because both come from the same
paths, `cumulative = anchor + Σ new` holds on every path**, which is why `cumulative` at +1 equals
`anchor + new` at *every* quantile while at +2..+4 the quantiles correctly do not add.

### 2.2 The central path, and where the judgment sits

| parameter | value | what it encodes |
|---|---|---|
| `MU_DRIFT` | −0.12783 = ln(0.88) | the +1 weekly factor |
| `G_LONG` | −0.055 | the long-run attractor the drift reverts to |
| `PHI` | 0.80 | how fast it reverts |

Pure continuation of the observed ×0.80 gives 304 at +1; the no-net-change null gives 380. A
70/30 log-weighted blend toward continuation is `exp(0.7·ln 0.80) = 0.855`. **0.88 is adopted** —
above that blend, shaded toward the published model for the reason in §2.5. The resulting weekly
log steps are −0.1278, −0.1133, −0.1016, −0.0923, i.e. weekly factors **0.880, 0.893, 0.903,
0.912**: a decelerating decline that flattens as the tail lengthens.

**The 70/30 weight is reversed from the last run, and that reversal is the single largest change
in this run.** The 2026-09-22 run blended 70/30 toward the null and forecast 455 against a
realised 380 (ratio 0.835, outside its own 50% band). Damping a one-week-old turn was defensible;
damping a two-week-old, two-province turn confirmed twice by positivity is not.

Resulting values (from `forecasts/all/numbers/2026-09-29_full.csv`; 90% band in brackets):

| horizon | date | new cases | new deaths | cumulative cases | cumulative deaths |
|---|---|---|---|---|---|
| +1 | 2026-10-04 | **333** (244–450) | **168** (125–224) | **8,446** (8,357–8,563) | **4,098** (4,055–4,154) |
| +2 | 2026-10-11 | **298** (190–460) | **149** (98–224) | **8,746** (8,565–8,997) | **4,249** (4,166–4,361) |
| +3 | 2026-10-18 | **269** (153–466) | **134** (78–226) | **9,017** (8,732–9,441) | **4,384** (4,255–4,572) |
| +4 | 2026-10-25 | **245** (127–466) | **122** (64–227) | **9,265** (8,871–9,886) | **4,507** (4,327–4,786) |

`+1` cumulative equals anchor + `+1` new at **every** quantile (8,113 + 244 = 8,357;
8,113 + 333 = 8,446; 8,113 + 450 = 8,563), because both are read off the same paths. At +2..+4
they correctly do not add.

### 2.3 Why the intervals widen the way they do

Three uncertainty sources compound at different rates, and that is the whole shape of the fan:

| parameter | value | how it scales with horizon |
|---|---|---|
| `NB_SIZE_CASES` = 120 | obs. log-sd ≈ 0.105 at a mean of ~334 | **constant** — one week's reporting noise, present at every horizon, never accumulating |
| `SIGMA_LEVEL` = 0.110 | transitory weekly latent shocks | **√k** — shocks add in variance |
| `TAU_DRIFT` = 0.105 | persistent, path-level regime error | **≈ k** — a wrong drift compounds every week |

So the +1 log-sd is √(0.105² + 0.110² + 0.105²) = **0.185**, while at +4 the drift term carries a
weight of 1 + 0.8 + 0.64 + 0.512 = 2.952 and the total log-sd is **0.394**. The band roughly
doubles in log width over four weeks, and after +2 it is dominated almost entirely by the
possibility that the regime read is simply wrong. That is why the `new` upper bound *rises*
slightly across horizons (450 → 460 → 466 → 466) while the median falls 333 → 245: the upper tail
is the world in which the turn was an artefact and the epidemic is back where it started.

**Calibration.** Nine resolved +1 pairs now exist (realised/forecast): 0.701, 1.082, 1.208, 0.772,
0.846, 1.177, 0.963, 0.796, 0.835 — geometric mean **0.915**, log-sd **0.195**. The repository's
own audit found the 90% bands contained 32/32 outcomes and the 50% bands 23/32, both too wide.
This run therefore targets a +1 log-sd of 0.185, *below* the 0.195 empirical forecast error, but
deliberately not down to the series' own one-step historical variation (0.129 over the last six
steps), which measures a realised path rather than forecast error.

### 2.4 Ascertainment inside the Numbers forecast

The Numbers forecast **reported confirmed counts**, so ascertainment enters only through *changes*
in reporting over the window. **This run assumes stable ascertainment over the four weeks**, and
the assumption is stated rather than buried because it is doing real work: if the improvement in
test positivity is partly an ascertainment improvement, reported counts will fall *more slowly*
than true incidence, and vice versa.

The reported death-to-case relationship is kept consistent with the two streams' different
ascertainment by tying deaths to cases through the **reported** ratio `RATIO_0 = 0.475` — not
through a CFR. That ratio is calibrated on weeks 36–39 using the same lag weights the model uses
(`LAG_W = 0.45` on the previous week): 0.498, 0.491, 0.428, 0.468, four-week mean 0.471, adopted
0.475 because during a decline the death stream lags and its ratio to concurrent cases drifts up.

The consistency check: a reported ratio of 0.475 against implied true reporting rates of 0.400
(cases) and 0.650 (deaths) implies a **true CFR of 0.475 × 0.400 / 0.650 ≈ 0.292** — the same
~29.8% the underreporting nowcast implies from the cumulative counts (8,113/0.400 = 20,280 true
cases; 3,930/0.650 = 6,046 true deaths). Deliverables 1 and 4 are the same statement about the
same epidemic.

### 2.5 The divergence from the published model, stated plainly

**epiforecasts build `results-2536`** (data cut 25 September, released 28 September 16:22; read
directly from the release's own `posterior_summary.csv` and `posterior_draws.csv`) gives:

| quantity | value |
|---|---|
| latest growth rate `r` | median **−0.0074/day** (90% CrI −0.028 to +0.017) → weekly factor **0.950** |
| latest `R_T` | median **0.907** (90% CrI 0.67–1.23) |
| **P(R_T > 1)** | **0.27** |
| cumulative infections | median **15,740** (90% CrI 11,474–23,467) against 7,989 confirmed |

**This run's ×0.88 is a weekly rate of r = −0.0183/day: inside their 90% interval, outside their
60% one.** So this forecast calls a materially faster decline than the published model, and that
is the main residual risk in it. The reasons to be faster:

- their cut is **25 September** and misses the two largest days of week 39 (26 Sep: 78 cases);
- it is a smoothed **infection** curve, not the reported series this forecast is scored against;
- the positivity evidence — falling on *rising* volume in both major provinces — argues the
  reported fall is real rather than a reporting slowdown, which is the alternative their
  right-truncation term would otherwise absorb.

The reason to shade toward it at all (0.87 → 0.88): in this series' own history, **the two runs
that declined to over-call a direction are the two most accurate.**

`TAU_DRIFT` was also **raised from 0.090 to 0.105 specifically to respect P(R_T > 1) = 0.27**. At
0.090 only 7.8% of paths carried a non-declining drift; at 0.105 it is 11.2%. It is not raised
further: matching 0.27 outright would need `TAU_DRIFT ≈ 0.16` and a +4 90% band of ×0.41–2.42,
which is not a credible four-week forecast. The gap is disclosed rather than closed — their `R_T`
is an instantaneous infection quantity with a wide posterior at a 25 September cut; this is the
average forward drift of the reported series with all of week 39 in hand.

---

## 3. Deliverable 2 — Turning points

### 3.1 The current dynamics, per metric

**New confirmed cases.** Weekly-new 640, 563, 516, 586, 572, **475**, **380**; the last two log
steps are −0.1859 and −0.2231. The current regime is a **two-week, broad-based decline at about
×0.815 per week**. Supporting: Ituri ×0.823 and Nord-Kivu ×0.778 in the same week; positivity
falling in both on rising volume; **zero new health zones for seven consecutive days** (63/167,
246/3,104, static 20–26 Sep); epiforecasts' `R_T` median 0.907 with per-province P(R>1) of 24%
(Ituri), 32% (Nord-Kivu), 44% (Haut-Uélé). Against: the last observed day is the week's highest
(78 nationally, 57 in Ituri, Mandima 9 → 25), contact follow-up at a series low of 74.7%, alert
verification at a series low of 89.1%.

**New confirmed deaths.** Weekly-new 364, 302, 270, 276, 284, **222**, **198**; the last two log
steps are −0.2463 and −0.1144. **The death regime is the same direction but far less sharply
defined** — its two steps disagree by more than a factor of two, where the case steps agree to
within 20%. That is expected: the death stream is smaller, noisier, and lags cases by roughly half
a week (onset-to-death ~8–12 days against ~7 for onset-to-confirmation), so it is still partly
tracking week 38's softer case weeks. WHO AFRO SitRep 19 measures the same thing from the other
side: over 21 days deaths fell 16.7% against cases' 5.0%.

```
G_NOW = {"cases": -0.2045, "deaths": -0.1804}     # mean of the last two log steps
```

### 3.2 How the probabilities follow from the Numbers distribution

They are **not** a separate judgment. Each of the same 200,000 paths is classified into exactly
one of four regimes and the path weights are summed (`bdbv_model.classify`) — the median path is
never classified on its own. For a path at horizon h, with `r = log(W_h / W_0)` the **net** log
change (the endpoint, never the extreme touched) and `g = r / h` the realised average weekly rate:

```
1. continued_trend   |g - G_NOW| <= band(h),  band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2/h)
2. plateau           |r| <= PLATEAU_BAND
3. reacceleration    r > 0
4. peak_decline      r < 0
```

applied in that order, so the four are mutually exclusive and exhaustive and
`continued_trend + any_substantial_change = 1` holds by construction, as does
`any_substantial_change = plateau + peak_decline + reacceleration`.

The three thresholds are the judgment calls, and each is stated here:

- **`TREND_BAND = 0.10`** — how far the realised average weekly rate may sit from the current
  regime's and still be *the same regime*. It means "declining at roughly 10–30% a week" all
  counts as continuation. Deliberately generous: a narrow band would classify the ordinary damping
  of a decline as a "substantial change", which is not what the phrase means.
- **`SIGMA_OBS = 0.12`** widens that band at short horizons, because **one noisy reported week is
  not a regime change**. At +1 the band is √(0.10² + 0.12²) = 0.156; by +4 it is 0.108.
- **`PLATEAU_BAND = 0.10`** — a net change within ±10% of today is "near-zero". This covers both
  the stall case and the spec's up-then-down case (a path that rises and comes back is classified
  on its endpoint).

Concretely, at +1 those thresholds partition next week's reported count as:
**below 265 → `peak_decline` · 265–362 → `continued_trend` · 362–418 → `plateau` · above 418 →
`reacceleration`.** (The 342–362 overlap goes to `continued_trend` on precedence.)

The regimes are read off the **reported** series, as the spec requires, so a reporting artefact can
move a path between regimes — which is exactly why the reporting-noise term appears in the band.

### 3.3 The resulting probabilities, and why they are non-monotone

| metric | horizon | continued | any change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.57 | 0.43 | 0.22 | 0.11 | 0.10 |
| cases | +2 | 0.58 | 0.42 | 0.20 | 0.12 | 0.10 |
| cases | +3 | 0.58 | 0.42 | 0.14 | 0.19 | 0.09 |
| cases | +4 | 0.56 | 0.44 | 0.11 | 0.24 | 0.09 |
| deaths | +1 | 0.61 | 0.39 | 0.15 | 0.17 | 0.07 |
| deaths | +2 | 0.68 | 0.32 | 0.17 | 0.09 | 0.06 |
| deaths | +3 | 0.69 | 0.31 | 0.12 | 0.13 | 0.06 |
| deaths | +4 | 0.69 | 0.31 | 0.09 | 0.16 | 0.06 |

Four features are worth reading, and all four are consequences of the construction rather than of
separate assumptions:

1. **`continued_trend` is flat-to-slightly-rising from +1 to +2, then falls.** The classification
   is on the *average* weekly rate, which self-averages: one week's reporting noise can throw `g`
   outside the band at +1 but is diluted by +2. After +2 the accumulating drift error takes over.
   The spec explicitly allows non-monotonicity here, and this is the mechanism it anticipates.
2. **`plateau` falls and `peak_decline` rises with horizon.** `plateau` is defined on a fixed ±10%
   net band while the predictive distribution spreads, so the band captures less probability the
   further out you look. Symmetrically, sustaining a decline materially steeper than ×0.815/week
   for four consecutive weeks — which is what `peak_decline` means here — becomes easier to achieve
   as drift uncertainty accumulates.
3. **`reacceleration` is small but never trivial** (0.09–0.10 on cases). It requires next week to
   end *above* 418, i.e. more than 10% above today, having fallen ~20% in each of the last two
   weeks. The Mandima cluster, the 74.7% contact follow-up and the Tshopo vaccine stockout are what
   keep it from collapsing toward 0.02.
4. **Deaths change less than cases at every horizon** (0.39/0.32/0.31/0.31 against
   0.43/0.42/0.42/0.44). This follows mechanically from the simulation rather than being imposed:
   deaths are tied to a lagged blend of the case path, so their series is smoother.

**A cross-read against the published model.** epiforecasts puts P(R_T > 1) at **0.27**, against
this run's `reacceleration` of 0.09–0.10. These are not the same quantity — theirs is the
probability that the instantaneous infection reproduction number exceeds 1 *today*, this one is
the probability that the *reported weekly count* four weeks out ends more than 10% **above**
today's — but the direction of the gap is real, and it is why `TAU_DRIFT` was raised (§2.5).

---

## 4. Deliverable 3 — Spillover

### 4.1 The neighbour set

The DRC's nine land neighbours: **Uganda, South Sudan, Central African Republic, Rwanda,
Republic of the Congo, Burundi, Tanzania, Zambia, Angola**, plus `ANY_NEIGHBOUR`. Kenya is out —
no DRC land border. Tanzania has no land crossing to DRC at all (the frontier runs across Lake
Tanganyika) but is a neighbour on the spec's definition and is kept. Uganda is **in** the
neighbour set: its own outbreak closed on 27 August 2026 (WHO DON616), and **WHO AFRO Situation
Report 19 has dropped Uganda and France from its country table entirely** — Report 18 listed DRC
"Active" / Uganda "Ended" / France "Ended"; Report 19 lists DRC alone. The affected-country set is
formally DRC only.

### 4.2 The base rate, which dominates everything else

In 19 weeks of this outbreak exactly **one** neighbour importation has occurred — Uganda,
May–June 2026, 20 confirmed + 1 probable, 5 locally acquired, closed 27 August. In the **14 weeks
since**, through the outbreak's largest weeks, there have been **zero confirmed, probable or
suspected BDBV cases in any of the nine neighbours.**

That is a documented negative, not an absence of looking. Burundi raised **17 alerts across three
September weeks and every one returned laboratory-negative**; South Sudan secondary-screened 18
elevated-temperature travellers in 14–20 September alone (19 and 35 in the two preceding weeks)
with no alert raised; Rwanda raised one community alert in Rusizi (7–13 Sep) whose resolution is
not published. WHO DON618, ECDC CDTR39, the ECDC live page (28 Sep), IOM Situation Report 19,
Africa CDC and MMWR 75(37) all report zero cases outside DRC since June 2026.

### 4.3 A correction to every previous run's geography

Runs up to 2026-09-22 listed Watsa, Niangara, Poko, Makoro, Kamango, Rwanguba, Rutshuru,
Nyiragongo and Kirotshe as newly affected health zones in the Haut-Uélé/Bas-Uélé salient and the
Nord-Kivu border belt. **They have never reported a case.** They are entries on WHO's twenty-zone
**two-week invasion-risk forecast**, which those runs read as a list of affected zones. Only
**Dungu** converted.

The actual September additions are exactly two, and both are border-adjacent:

- **Dungu (Haut-Uélé)**, contiguous with **South Sudan**, affected in the week of 14–20 September.
  WHO AFRO SitRep 19, verbatim: *"The emergence of transmission in Dungu, a health zone bordering
  South Sudan that was previously identified as being at high risk, further heightens the
  potential for cross-border spread."*
- **Bulu (Sud-Ubangi)**, on the Ubangi river facing the **Republic of the Congo** and close to the
  CAR frontier, now at **two** cases (the second on 22 September, INSP N°131) and one death. This
  risk did not exist a month ago. The index case **transited Rwanda and Uganda**.

### 4.4 How the DRC trajectory enters each neighbour's probability

The importation hazard for neighbour *i* in week *k* is `H_i · (C_k / C_0) ** EXPOSURE_ELASTICITY`,
evaluated on **the same simulated case paths** as Numbers and Turning points. So:

- The national decline forecast in §2 mechanically lowers every neighbour's probability week by
  week.
- The paths carrying the `reacceleration` regime in §3 are exactly the paths on which every
  neighbour's hazard is highest.
- That shared driver is the **stated dependence assumption** behind `ANY_NEIGHBOUR`, which is
  computed as **the fraction of paths on which at least one neighbour has the event** — not as an
  independence product `1 − Π(1 − pᵢ)`. The dependence is positive, so `ANY` sits slightly *below*
  the independence product and comfortably inside `maxᵢ pᵢ ≤ ANY ≤ min(1, Σᵢ pᵢ)`
  (at +4: 0.065 ≤ **0.223** ≤ 0.249).

**`EXPOSURE_ELASTICITY = 0.70`, deliberately damped rather than one-for-one**, because the
border-adjacent geography is moving the *opposite* way to the national total. Ituri's Uganda-facing
strip — **Aru, Ariwara, Mahagi, Logo, Aungba, Boga — added exactly zero cases between 7 and 26
September**, while the Beni–Mpondwe/Kasindi corridor in Nord-Kivu grew hard over the same 19 days
(**Beni 181 → 329, Mabalako 10 → 31, Oicha 9 → 24, Mutwanga 2 → 12**). A national decline of
20%/week should not cut importation risk by 20%/week when the hot zone is migrating toward a
border crossing.

Local transmission is drawn **once** at the importation week — whether it ever happens
(`LOCAL_GIVEN_IMPORT`) and how long it takes (Exponential, mean `LOCAL_LAG_WK = 2.0` weeks: one
serial interval plus the confirmation delay) — so `local_transmission ≤ imported_case` holds by
construction and the ratio widens across horizons.

### 4.5 The two rankings, and why they are almost reversed

| rank | importation (`SPREAD_HAZARD`, /week) | local transmission given importation (`LOCAL_GIVEN_IMPORT`) |
|---|---|---|
| 1 | Uganda 0.0207 | Central African Republic 0.65 |
| 2 | South Sudan 0.0152 | South Sudan 0.60 |
| 3 | Central African Republic 0.0115 | Republic of the Congo 0.58 |
| 4 | Burundi 0.0083 | Burundi 0.50 |
| 5 | Rwanda 0.0075 | Angola 0.48 |
| 6 | Republic of the Congo 0.0074 | Zambia 0.47 |
| 7 | Tanzania 0.0032 | Tanzania 0.45 |
| 8 | Zambia 0.0020 | Rwanda 0.38 |
| 9 | Angola 0.0017 | Uganda 0.35 |

**The inversion is the substantive point of this deliverable: the countries most likely to receive
a case are not the ones least able to hold it.** Uganda is the most exposed and the most capable —
it contained 20 confirmed cases in under two months this year, with 27 points of entry and 141
surge staff. CAR and South Sudan are the reverse: WHO's Rapid Risk Assessment v4 names them
together, and an importation would land in Mbomou/Haut-Mbomou or remote Western Equatoria rather
than near a referral centre. No neighbour is put below ~1/3, because the single observed precedent
— Uganda's own May–June importation — *did* seed local transmission.

Key evidence per neighbour, with the drivers behind the ordering:

- **Uganda.** **Kampala is 13.3% of all out-of-Ituri journeys from affected health zones** (IOM
  DTM Ituri flow monitoring, week 37, published 25 Sep), **up from 10% in week 34**; 151,587
  movements monitored since June. The growing Beni/Mabalako/Oicha/Mutwanga cluster sits on the
  Kasindi–Mpondwe axis; Tchomia faces Uganda across Lake Albert. Mitigant: the classic Goli–Mahagi
  route is currently cold. **Aggravator: Uganda's EVD dashboard and MoH news have published
  nothing since 28 July — 63 days — so Uganda's detection-to-publication lag is unobservable.**
- **South Sudan.** Dungu; a sustaining Haut-Uélé cluster behind it; >3,000 South Sudanese moved
  from DRC into Ibba County. INSP's own 26 September priority-action list names *"renforcer la
  surveillance transfrontalière avec le Soudan du Sud."* Offsetting: 203,275 screenings/week, a
  presidential task force since 7 September, a Uganda MoU giving laboratory referral pathways.
- **CAR.** Bas-Uélé transmission is live but tiny (Viadana 1 → 6, Ganga 2 → 3, Buta 1). Ranked
  third on importation *only* because the absolute case load adjacent to the CAR border is ~10
  cases — but first on onward transmission.
- **Burundi.** The highest alert volume of any neighbour on the highest-traffic crossing (Gatumba,
  4,500–5,000 people/day), 43,308 screenings/week — but the nearest transmission is Sud-Kivu's
  Miti-Murhesa, which has had **nothing since 29 May**, so the pathway is transit via Goma/Bukavu.
- **Rwanda.** Goma health zone has 1 case and has added none. But the **Sud-Ubangi index case
  demonstrably transited Rwanda**, so the pathway is proven, and no source describes what contact
  tracing followed.
- **Republic of the Congo.** The fastest-rising of the low-ranked and the only one whose risk is
  new: Bulu on the Ubangi, >1,000 km of river frontier, hundreds of daily boat passengers.
  Mitigants: two cases, and Sud-Ubangi runs the best contact follow-up of any province (100% on
  20 Sep, 88.8% on 26 Sep).
- **Tanzania, Zambia, Angola.** No measured traveller flow from any affected zone (Tanzania has a
  0.7% Dar es Salaam air/road share); borders on unaffected provinces. `0.000` in the CSV means
  **below 0.0005, not zero.**

### 4.6 Drivers that could not be assessed

Stated rather than glossed, because several are first-order:

1. **No per-country readiness score exists in the public record for any of the nine.** Only a
   regional average across ten high-priority countries — **55% → 61%** (WHO AFRO SitRep 19). This
   is the largest single gap in this deliverable, and the readiness improvement it does record is
   part of why the level is cut this run.
2. **No isolation or treatment bed capacity is published for any neighbour.** The only figure
   found anywhere — two isolation rooms in Brazzaville — is from October 2025 and a different
   outbreak.
3. **No ring or readiness vaccination exists anywhere outside DRC, and no stockpile figure exists
   because there is nothing to stockpile**: SAGE concluded on 19 August 2026 that the evidence is
   insufficient for programmatic use of Ervebo against BVD and that it be used only within a
   research protocol.
4. **Uganda's current surveillance output is unobservable** (dashboard and MoH news both frozen at
   28 July).
5. **Screening throughput** is published only for DRC, South Sudan, Uganda and Burundi.
6. **No kilometre distances** from affected health zones to international borders are published
   anywhere; adjacency only. The previous run's "~1,200 km" for Bulu could not be verified.
7. **ProMED-mail could not be searched**, so rumour-stage reporting in the neighbours is weaker
   than it should be.
8. **The active-zone count is inconsistent across sources for the same week** — 49 (WHO SitRep 19),
   55 (IOM SR19), 48 (DON618) — a definitional artefact that any "active zones near border X"
   reasoning inherits.
9. The **Rusizi (Rwanda) community alert of 7–13 September** has no published resolution, and no
   source describes the contact tracing of the Sud-Ubangi index case's Rwanda and Uganda legs.

### 4.7 The level, and why it is cut

`ANY_NEIGHBOUR` reaches **0.223** for an imported case at +4, down from the ~0.33 the 2026-09-22
run implied. The cut rests on three things: two weeks of national decline, fourteen weeks of zero
importations at *higher* incidence, and the regional readiness score rising from 55% to 61%.
Against it: Dungu, Bulu, the Beni–Kasindi corridor and Kampala's rising travel share — which is
why the cut is a third rather than a half, and why `EXPOSURE_ELASTICITY` is 0.70 rather than 1.0.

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
two degrees of freedom against three constraints — and the evidence here is genuinely asymmetric.
The split form reproduces all three stated numbers to machine precision, so every published
quantile is a checkable transform of three numbers. `underreporting_rate = 1 − r` and
`underreporting_factor = 1/r` are exact monotone **decreasing** transforms, so their quantile
columns **flip**: `underreporting_rate` lo90 = 1 − `reporting_rate` hi90 (0.405 = 1 − 0.595 ✓) and
`underreporting_factor` hi90 = 1 / `reporting_rate` lo90 (3.92 = 1/0.255 ✓).

### 5.2 Cases: 0.415 → **0.400** (90% band 0.255–0.595)

**The move is evidential, not epidemiological.** A WHO source no previous run in this series had
found says something materially lower than 0.415.

> **WHO IHR Emergency Committee, second meeting report** (meeting 18 August 2026, published
> [28 August 2026](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report)):
> *"Available modelling suggests that substantial under-ascertainment may be occurring, with the
> true number of infections potentially **three- to four-fold higher**"* … *"Triangulation across
> multiple methods and data sources further estimates that the true size of the epidemic is **3 to
> 4 times larger** than what is reflected by surveillance data."*

That implies a case reporting rate of **0.25–0.33** — below every rate this series has published.
It is **not adopted wholesale**, for one dated reason: the assessment is as of mid-August, and
ascertainment has demonstrably improved since (26 laboratories; sample volume up 23% in Ituri and
8% in Nord-Kivu in the last week alone; positivity falling in both). So the median moves part of
the way, and the lower bound moves with it.

The rest of the estimate set straddles the adopted value:

| source | date / cut | implied case reporting rate |
|---|---|---|
| WHO IHR Emergency Committee | 18 Aug 2026 | **0.25–0.33** |
| Africa CDC (Kyeng Mercy, press briefing, via [CGTN](https://news.cgtn.com/news/2026-08-22/DR-Congo-Ebola-cases-top-5-200-Africa-CDC-warns-outbreak-far-larger-1POb7AKAJwc/p.html)) | briefing 20 Aug, reported 22 Aug 2026 | **0.30–0.40** |
| Africa CDC / INRB modelling (10,000–15,000 true vs 5,208 confirmed) | 18 Aug 2026 | 0.35–0.52 |
| **epiforecasts `results-2536`**, onset-triangle ascertainment | data cut 25 Sep 2026 | median **≈0.423** (30% CrI 0.387–0.459; 90% CrI 0.281–0.589) |
| the same build's cumulative infections (15,740 median vs 7,989 confirmed) | 25 Sep 2026 | ≈0.51 |

**The model has moved *down* toward this series, not away**: at the 16 September build the
onset-triangle ascertainment was 0.357–0.699; it is now 0.281–0.589. The adopted 0.400 sits just
inside its 30% CrI. The model's own two numbers disagree with each other (0.42 against 0.51); that
tension is theirs, and 0.400 sits below both.

**Provenance correction.** Every previous run in this series attributed the "detecting just 30 to
40%" figure to an Africa CDC numbered situation report. **It is not in one.** It is an August
press-briefing quote carried by a single outlet. The numbered Africa CDC Bundibugyo series remains
publicly unverifiable beyond **Issue No. 88 (13 Aug 2026)**: the WordPress REST API returns HTTP
403, the outbreak-brief hub carries nothing on Bundibugyo, and the IMST outbreak-brief path 404s.
It is kept as weak corroboration of the order of magnitude only.

**The week's field signals cancel, which is why the median does not move further.**

- *Improved:* test positivity fell in both major provinces on rising volume; 26 laboratories (WHO
  AFRO SitRep 19); epiforecasts puts the bed shortfall at 0.0.
- *Deteriorated:* post-mortem-only detection rose **27.5% → 30.5%** (102 of 334 week-39
  confirmations were corpse swabs); contact follow-up fell monotonically 83.4% → **74.7%**; alert
  verification fell to **89.1%**; and WHO AFRO SitRep 19 puts **Ituri's own reporting completeness
  at 35.7%** (10 of 28 health zones reporting on 20 September) — the most direct completeness
  measurement yet published for this outbreak.

**A previous run's figure is retracted.** Runs up to 2026-09-22 reported the community share of
confirmed deaths as 68.3% (wk37) falling to 60.3% (wk38). **Those numbers are not in the WHO AFRO
reports.** SitRep 18 gives wk37 as **68.0%** and SitRep 19 gives wk38 as **61.3%**, continuing from
a 75.0% peak in 31 Aug – 6 Sep. On the INSP daily tables week 39 runs at **62.1%** (105 community
of 169) — essentially flat rather than continuing to fall, which is part of why the case rate does
not rise.

**What keeps the rate far below 1**, structural and unchanged: DRC counts **zero probable cases
nationally** (probables were ~4.5% of the 2018–20 DRC outbreak, and DRC's unswabbed community
deaths are not downgraded to "probable" — they are not counted at all); MMWR 2026;75(35) finds
laboratory testing performed for only **72% of validated alerts** and **10.6 contacts per confirmed
case** against a ≥20 target; the IHR EC finds only ~20% of cases identified through contact
follow-up and only ~40% ever linked to a transmission chain, and says *"the geographic mapping of
confirmed BVD cases likely understates the real extent of the spread, as some affected areas remain
outside government control"*; Africa CDC's director put the contact list at **30,000 against
~420,000 expected**; and WHO AFRO SitRep 19 measures an **IPC mean score of 39.5% across 202 health
facilities**, with only 7 of 202 at the 80% threshold.

**No serosurvey or other non-surveillance measurement of true burden exists**, re-confirmed this
run against PubMed (60 most recent Bundibugyo records) and a full medRxiv/bioRxiv API sweep
15 Aug – 29 Sep 2026 (13 preprints, none a serosurvey). Every burden estimate in circulation is
model-based, which is why the intervals are wide.

### 5.3 Deaths: **0.650** held (90% band 0.440–0.880)

It is now **bracketed by the model's own two relevant parameters** rather than sitting far below a
single one: `results-2536` gives `death_ascertainment` 0.778–0.949 (median ≈0.890) but
`death_confirmation` at a 30% CrI of **0.391–0.478**. The deliverable asks for the share of true
deaths **reported as confirmed**, which is the second construct at least as much as the first.

This week's evidence also cancels. *Up:* WHO AFRO SitRep 19 measures safe-and-dignified-burial
coverage at **86.5% nationally** (1,176 SDBs against 1,359 death alerts) — the first published
national figure, and better than this series assumed; INSP N°135 has Nord-Kivu swabbing 39 of 40
bodies on 26 Sep. *Down:* the same WHO report gives **Fataki a 53.7% SDB failure rate**, records
**176 death alerts that produced no SDB at all**, and notes insecurity constraining SDB in Mandima;
INSP shows Ituri leaving 13, 19, 25 and 9 bodies unswabbed on 20–24 Sep explicitly *"faute
d'intrants et d'équipes"*, and **Ituri stopped publishing EDS data altogether from 25 September**.
An unswabbed body is a **permanent** loss to the confirmed series, not a late report. WHO AFRO 19
lists the pathways — *"missed diagnosis at peripheral health facilities, self-medication,
care-seeking from traditional healers or religious places, refusal of referral, and no prior
healthcare contact"* — and states that *"their relative contribution cannot yet be quantified"*.

### 5.4 The implied burden, and the largest disclosed tension in this run

```
true cases  = 8,113 / 0.400 = ~20,280
true deaths = 3,930 / 0.650 = ~6,050
implied TRUE CFR = 6,050 / 20,280 = ~29.8%
```

**epiforecasts `results-2536` puts the overall (infection-denominator) CFR at a median of 0.496,
90% CrI 0.37–0.61 — nowhere near 29.8%.** A true CFR of ~0.50 against a reported 48.4% would
require the two streams to be ascertained almost *equally*, which contradicts both the corpse-swab
detection mechanism and that same model's `death_ascertainment` of 0.89.

**This run keeps ~30%, and the reason is the subgroup data, which is measured rather than
modelled:**

| evidence | value | source |
|---|---|---|
| **Health workers** — the best-ascertained cohort in the outbreak | **23.3%** (47 deaths / 202 cases) | WHO AFRO SitRep 19, data to 20 Sep. *Updated from 28.1% (47/167) in SitRep 18: deaths were unchanged at 47 while cases rose 35, so the fall is pure denominator growth.* |
| **In-facility** outcomes, 14–20 Sep | **≈32.8%** (86 deaths vs 176 additional recoveries) | derived from WHO AFRO SitRep 19 |
| Historical BDBV benchmark | 30% (2007 Uganda), 50% (2012 DRC) | WHO DON617 and DON618, identical wording |
| the same, by MMWR's denominators | 32% (42/131), 55% (34/62) | [MMWR 75(37)](https://www.cdc.gov/mmwr/volumes/75/wr/mm7537e1.htm), 24 Sep 2026 |
| **NEW — 2007 Uganda re-estimated, adjusting for under-ascertainment** | **CFR 31%, "declining to 25%"**; underascertainment rate 15% | [Emerg Infect Dis 2026;32(10)](https://wwwnc.cdc.gov/eid/article/32/10/26-1411_article), online 16 Sep 2026, DOI 10.3201/eid3210.261175 |

**Where ascertainment is good, the BDBV CFR is 23–33%.** A ~30% true CFR is what those measured
quantities say; ~0.50 is what the model's joint posterior says. The disagreement is real, it is not
resolved here, and it is the single number in this run most likely to be wrong.

The deaths/cases reporting-rate ratio is **1.625**, up from 1.566 last run purely because the case
rate fell.

---

## 6. Deliverable 5 — Late reporting (recent-week backfill)

### 6.1 A definitional correction to every previous run in this series

Runs 2026-07-28 … 2026-09-22 computed `still_unreported[k] = 1 − trunc[k] × reporting_rate`, which
**folds the permanent undercount into this deliverable.** The specification is explicit that it
does not belong here: the cohort is *"cases … that will eventually be reported as confirmed"* and
*"never-reported cases and deaths belong to underreporting"*. This run therefore reports **pure
delay** — the denominator is the eventually-reported cohort — and the permanent undercount appears
only in deliverable 4 and in the joint reconciliation in §7.3.

**And the last run misread `trunc[0]` even on its own input.** It set `trunc[0] = 0.565` directly
from the model's 7-day onset-to-report share. But the cohort is the **seven days ending the week**,
so at the week's end its members have been symptomatic for only 0.5 to 6.5 days (mean 3.5), not 7.
Averaging F over those seven midpoints gives `trunc[0] = 0.237`, not 0.565. The correction roughly
doubles `unreported_this_week` on a like-for-like basis.

### 6.2 The two-basis trap

- **(a) Report-date basis.** Right-truncation of a *completed* week is ≈ zero: **34 consecutive
  days across weeks 35–39** on which every daily delta equals that SitRep's own stated 24-hour
  count. But that is a **counting convention**, not an absence of delay — WHO DON617 lists
  *"reconciliation of previously unreported data"* among the drivers of new confirmed cases, i.e.
  late cases enter as **new** cases on the entry date and never revise the week they belong to.
  epiforecasts' own methods note says the same from the modelling side: *"a count likelihood cannot
  be used, since a re-dated case can move a bar down in a later scan even though the true running
  total cannot fall."*
- **(b) Occurrence basis** (symptom onset / date of death) — what the spec asks for, and what is
  modelled.

Reading (a) as (b) would understate right-truncation roughly fourfold.

### 6.3 Fitting the profile

Per scenario a delay distribution is drawn — a gamma body plus a "dragged backlog" tail — and

```
trunc[k] = mean over onset day t in {0.5 .. 6.5} of  F(t + 7k)
unreported_this_week = 1 - trunc[0]
late_report_fraction_+k = trunc[k] - trunc[k-1]
still_unreported_+k     = 1 - trunc[k]
```

so `u0 = Σ late_k + still_4` and `still_k = u0 − Σ_{j≤k} late_j` hold **exactly on every scenario**,
and only approximately for the published medians (which is what the spec asks for). 60,000
scenarios.

**The centre is pinned to the published model's own headline delay quantity.** `results-2536` gives
the share of a median onset date's eventual reports arriving within 7 days as **median ≈0.525**
(30% CrI 0.515–0.535, 90% CrI 0.484–0.566). `DELAY["cases"]` is set so that **F(7) = 0.528**.

> **This is a slowdown versus the last run**, which used 0.562 (16 Sep build). Across three builds
> the quantity has gone 0.562 → 0.511 (22 Sep cut) → **0.525** (25 Sep cut). The component delays
> explain the level: onset→report is short (mean ≈2.2 days) but **report → laboratory receipt runs
> 3.55–6.08 days**, so the composite onset→confirmation delay is ~7–8 days.

**The 14/21/28-day shares are not published by the model** — only the 7-day share. The shape at
k = 2, 3, 4 is therefore this run's, informed by the repository's own data documentation, which
publishes an *empirical* right-truncation profile from the same reporting triangle: *"around 55–60%
by 7 days, 85% by ~10 days and 90%+ by ~12 days. By ~2.5 weeks that proportion reaches 95%,
near-complete (98–99%) by ~3 weeks, with a median of ~5–6 days"*, adding that a fuller reanalysis
put the 7-day figure at **54–62% with a 95% interval of 43–68%** and that one should *"quote the
interval, not the point"* and *"prefer [the fitted posterior] over the arithmetic above"*.

The two disagree: the fitted posterior is slower at 7 days, the empirical profile faster at 10–21
days. The adopted parameters take the **fitted posterior's level** and move **partway** toward the
empirical tail:

| | F(7) | F(10) | F(12) | F(17.5) | F(21) | median delay |
|---|---|---|---|---|---|---|
| adopted (cases): mean 7.8 d, cv 0.72, tail 4% @ 22 d | **0.528** | 0.710 | 0.794 | 0.920 | 0.955 | 6.6 d |
| fitted posterior | 0.525 | — | — | — | — | — |
| empirical (data README) | 0.55–0.60 | 0.85 | 0.90+ | 0.95 | 0.98–0.99 | 5–6 d |

Central profiles (`trunc[0..4]`): **cases 0.237, 0.720, 0.915, 0.971, 0.987**;
**deaths 0.209, 0.617, 0.831, 0.923, 0.961**.

`mean_log_sd = 0.13` spans a mean delay of 6.3–9.7 days at 90%, i.e. an F(7) of 0.42–0.64 — **wider
than the fitted posterior's 90% CrI (0.484–0.566) and narrower than the empirical reanalysis'
(0.43–0.68)**, which is where it belongs given the README's own instruction.

### 6.4 Deaths, and what could not be assessed

Deaths are set ~1.8 days slower than cases with a heavier tail, on a **directly observed
mechanism**: the EDS burial tables carry explicit *"reports de la veille"* queues (Nord-Kivu
carried 19, 23, 23 and 22 bodies over from the previous day on 20–23 Sep; Ituri deferred 11 EDS
alerts on 23 Sep), and there is no corresponding queue in the case channel.

Signals that could **not** be assessed:

1. **INSP's onset-basis epidemic curve shows only a rolling 21 days with no cumulative n**, so the
   triangle's *level* cannot be measured from the primary source at all. The shape at k = 2, 3, 4
   is inherited.
2. **No published death-specific delay distribution exists anywhere.** The death profile is a
   mechanism-based offset from the case profile, not a fit.
3. The model's own **7-day share has moved across three builds** (0.562 → 0.511 → 0.525) and the
   first of those moves was partly a methodology change, which is why the bands stay wide.
4. The model's **isolation single-stream fit has not converged** (worst R̂ 1.96, min ESS 3 across
   its twelve fits), so no quantity from that stream is used here; the joint fit passes with
   warnings (max R̂ 1.023, min bulk ESS 133, 2 divergences in 2,000 draws).

---

## 7. Cross-deliverable reconciliation

### 7.1 Numbers ↔ Turning points

**Identical by construction, not merely consistent.** The regime probabilities are the same
200,000 paths of the Numbers distribution, re-read through `classify()` (§3.2). No path is
classified by its median; every path is classified on its own endpoint. `G_NOW` is measured from
the observed series, and the central path's average weekly rate stays inside `band(h)` of it at
every horizon — which is why `continued_trend` is the modal regime throughout and why the Numbers
median and the Turning-points mode tell the same story: *the decline persists and gradually
flattens.*

### 7.2 Numbers ↔ Underreporting

The Numbers forecast **reported** counts, so ascertainment enters them only through *changes* in
reporting over the window. **Stable ascertainment over the four weeks is assumed and stated**
(§2.4). The reported death-to-case relationship is kept consistent with the two streams' different
ascertainment by tying deaths to cases through the *reported* ratio (0.475) rather than a CFR, and
the two deliverables then agree on the same true CFR from two different directions:

```
from the ratio:      0.475 x 0.400 / 0.650  =  0.292
from the cumulative: (3,930/0.650) / (8,113/0.400)  =  6,046 / 20,283  =  0.298
```

The reported cumulative CFR in the Numbers forecast drifts **48.44% → 48.52% → 48.58% → 48.62% →
48.65%** across the four horizons — a mild rise, which is the correct signature of a declining
epidemic in which deaths lag cases, and which stays inside the 30–60% band this series has used
throughout.

### 7.3 Late reporting ↔ Underreporting

The two **partition** the missing reports: underreporting covers reports that never arrive, late
reporting the delay among reports that do. The spec's joint quantity — the implied share of the
cohort's **true** cases reported by +k, `reporting_rate × (1 − still_unreported_+k)`, assuming the
cohort's ascertainment matches the nowcast — is:

| | +1 | +2 | +3 | +4 | limit |
|---|---|---|---|---|---|
| **cases** (rr = 0.400) | 0.288 | 0.366 | 0.388 | 0.394 | → 0.400 |
| **deaths** (rr = 0.650) | 0.402 | 0.539 | 0.599 | 0.623 | → 0.650 |

**This is plausible and it is the check that matters.** Each series converges monotonically on its
own permanent reporting rate and never exceeds it, which is exactly what "the delay resolves, the
undercount does not" means. It says that of week 39's true cases, ~29% are confirmed a week after
the cohort closes, ~39% after a month, and the remaining ~60% never will be. For deaths the
corresponding figures are ~40%, ~62% and ~35% never. The deaths curve sits above the cases curve at
every horizon *and* converges higher, which is the same statement as `reporting_rate(deaths) >
reporting_rate(cases)` in §5 — the corpse-swab channel finds fatal cases that the passive case
channel misses.

**Identity check on the published medians** (the spec requires it only approximately, because the
identities hold per scenario and quantiles are taken afterwards):

```
cases   u0 = 0.760   vs   sum(late_+k) + still_+4 = 0.741 + 0.014 = 0.755   (-0.005)
deaths  u0 = 0.788   vs   sum(late_+k) + still_+4 = 0.739 + 0.041 = 0.780   (-0.008)
```

### 7.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers**,
and the assumed backlog arrival is consistent between the two because of the counting convention in
§6.2: in this series a late case enters as a *new* case on its entry date and never revises the
week it belongs to. So a completed reported week is final, the reported weekly series is **not**
right-truncated on a report-date basis, and the Numbers forecast needs no truncation correction. In
steady state, reported-per-week ≈ onset-per-week shifted by the mean delay, and the delay is assumed
stable (the same stable-ascertainment assumption as §7.2).

**Reading the recent dip in light of the late-reporting estimate is the sharpest version of this
check, and it is where a decline call could go wrong.** If week 39's low print were a *reporting*
slowdown rather than a real fall, the backlog would be building and weeks 40–41 would catch up
above the central path. Three things say it is not:

1. **Test positivity fell in both major provinces while sample volume rose in both.** A backlog
   suppresses confirmations and therefore *raises* positivity among those tested; this data does the
   opposite.
2. **Zero silent retrospective additions in 34 consecutive days** — if a queue were building, the
   daily deltas would stop matching the stated 24-hour counts.
3. **Laboratory throughput rose**: 2,507 samples over six days (≈418/day) against week 38's ~338/day.

The residual risk is the opposite one, and it is real: the model's right-truncation term would
absorb exactly such a dip, which is part of why its growth rate (−0.0074/day) is gentler than this
run's (−0.0183/day). That divergence is §2.5 and it is not resolved here.

### 7.5 Spillover ↔ the rest

Same anchor, same hotspot read, and a **mechanical** link rather than a narrative one: each
neighbour's weekly importation hazard is `H_i · (C_k/C_0)^0.70` evaluated on the *same simulated
case paths* as Numbers and Turning points (§4.4). Three consequences:

- The national decline in §2 lowers every neighbour's probability week by week.
- The `reacceleration` paths of §3 are the paths on which every neighbour's hazard is highest —
  so the spillover numbers already contain the turning-point uncertainty.
- `ANY_NEIGHBOUR` is the **path fraction** with ≥1 event, so the positive dependence induced by
  that shared driver is built in rather than assumed away.

The elasticity is **0.70 rather than 1.0** precisely because the DRC trajectory *near each border*
is not the national trajectory: Ituri's Uganda-facing strip added zero cases all September while
the Beni–Kasindi corridor grew hard, and Dungu and Bulu are new seeds adjacent to South Sudan and
the Republic of the Congo. Per neighbour, the national trajectory enters as follows —

- **Uganda**: the national decline is *offset* by a hot, growing border corridor and a rising travel
  share (Kampala 10% → 13.3% of out-of-Ituri journeys), which is why it stays clearly first.
- **South Sudan**: the national decline is *offset* by Dungu becoming affected in week 38 and by a
  sustaining Haut-Uélé cluster behind it.
- **CAR** and **Republic of the Congo**: the adjacent case loads (Bas-Uélé ~10 cases, Bulu 2) are
  tiny, so their probabilities are small in level but were *raised* this month by new geography.
- **Rwanda, Burundi**: the adjacent source — Sud-Kivu — has had **nothing since 29 May**, so the
  national decline barely moves them; their risk is transit-driven, not adjacency-driven.
- **Tanzania, Zambia, Angola**: no measured traveller flow from any affected zone, so the national
  trajectory enters only through the long-distance air/road channel.

---

## 8. Register: what changed, what is retracted, and the pharmaceutical check

### 8.1 Scoring the 2026-09-22 run

| target | forecast (median) | realised | ratio | inside 50%? | inside 90%? |
|---|---|---|---|---|---|
| week 39 new cases | 455 (50%: 396–523; 90%: 309–682) | **380** | 0.835 | **no** | yes |
| week 39 new deaths | 218 (50%: 190–251; 90%: 148–327) | **198** | 0.908 | yes | yes |
| anchor at 20 Sep (imputed Sunday) | 7,727 / 3,730 | **7,733 / 3,732** | — | — | — |

**What changed as a result:** the 70/30 blend was reversed from the null toward continuation
(§2.2); the Sunday-imputation shade was retired (§1.2); `TAU_DRIFT` was raised (§2.5).

### 8.2 Retractions and corrections to earlier runs in this series

1. **Week 38 is corrected** from 469 / 220 (imputed Sunday) to the observed **475 / 222**,
   independently confirmed by WHO AFRO SitRep 19's own 7-day figures.
2. **The 2026-09-15 Sunday shade was wrong in direction.** Applied because the method had overshot
   twice, it then *undershot* (Sunday 55 forecast against 61 observed). Retired.
3. **The September "newly affected health zones" list was wrong.** Watsa, Niangara, Poko, Makoro,
   Kamango, Rwanguba, Rutshuru, Nyiragongo and Kirotshe **have never reported a case** — they are
   entries on WHO's twenty-zone two-week *invasion-risk forecast*. Only **Dungu** converted. The
   real September additions are **Dungu** and **Bulu**.
4. **The Africa CDC "30–40%" figure is not from an Africa CDC publication** — it is a 20 August
   press-briefing quote carried by CGTN on 22 August. Downgraded to weak corroboration.
5. **The community-death shares 68.3% / 60.3% are retracted** — the WHO AFRO reports give
   **68.0%** (wk37) and **61.3%** (wk38).
6. **The health-worker CFR is updated** from 28.1% (47/167, SitRep 18) to **23.3%** (47/202,
   SitRep 19) — deaths unchanged, denominator grown.
7. **The late-reporting deliverable was mis-specified in every previous run** (permanent undercount
   folded in) **and `trunc[0]` was mis-read** (the 7-day share used where a cohort-average was
   needed). Both corrected — §6.1.
8. **Ituri's share**: 76.3% of *cumulative* cases (INSP, 26 Sep), not the ~61% earlier runs carried,
   which is the share of *recent* cases.
9. **A discrepancy this run could not reproduce:** the 2026-09-22 run recorded epiforecasts build
   `results-2005` as "Rt 1.012, P(Rt>1) ≈ 0.55, cumulative infections 13,537". Read from that
   build's own published draws, the values are **R_T median 1.067, P(R_T>1) = 0.79, C_T median
   13,314**. The cumulative-infection 90% CrI and the ascertainment figures that run quoted *do*
   reproduce exactly; the R_t point estimate does not.

### 8.3 The pharmaceutical check

Per the spec, no pharmaceutical-driven decline is assumed — and this run **verifies** rather than
assumes it, because this is the second week of a real decline and it would be easy to attribute it
to the vaccine. It cannot be.

- **SAGE has ruled.** On 19 August 2026 SAGE concluded that the evidence remains insufficient to
  support programmatic use of Ervebo® against BVD, that its efficacy against BVD in humans remains
  unknown, and that it be used **only within a research protocol**. Ervebo is rVSV-ZEBOV, a *Zaire*
  ebolavirus vaccine; this is a Bundibugyo outbreak. WHO DON618 and ECDC CDTR39 both restate that
  **no approved vaccines or specific treatments exist for BVD**.
- **Uptake is trivial, frontline-worker only, and now in stockout.** Ituri's Bunia campaign launched
  19–20 September and reached a cumulative **436 people** by 26 September against a 300/day target;
  Tshopo reached 4,953 of 11,703 (42.3%) and then hit a **total ERVEBO rupture** on 25–26 September,
  with only 47 thawed doses left in the health zones; Bas-Uélé reported **0 doses** on 24 September;
  **Nord-Kivu has not started** (36,070 frontline workers identified). Against 8,113 cases. **No ring
  vaccination of contacts is described anywhere.**
- **MSF/Epicentre launched an ERVEBO *effectiveness study* on 19 September** — 20,000 frontline
  workers in Ituri and North Kivu followed for 9–12 months. It is a study precisely because the
  answer is unknown.
- Therapeutics are all investigational with no efficacy readout.

**Conclusion: the pharmaceutical contribution to incidence over the next four weeks is effectively
zero.** Week 39's decline is therefore non-pharmaceutical — isolation, contact tracing, safe
burials, IPC and community engagement. **That matters for the forecast, because non-pharmaceutical
gains are reversible**, and three of the relevant indicators went the wrong way in the same week
(contact follow-up to 74.7%, alert verification to 89.1%, Ituri EDS reporting stopping). It is a
large part of why `reacceleration` does not collapse toward zero and why the central path damps to
×0.91 rather than holding ×0.80.

---

## 9. Self-check

Run `python3 reasoning/code/validate_2026_09_29.py` — it exits non-zero on any violation and
reports **"All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160 rows)."**

| deliverable | rows | checks enforced |
|---|---|---|
| numbers | **16** | header exact; 19 quantiles ascending; non-negative integers; cumulative ≥ anchor at every quantile and non-decreasing across horizons at every quantile; `+1` cumulative = anchor + `+1` new **at every quantile** |
| turning_points | **40** | header exact; probabilities ∈ [0,1] at 2 dp; `continued_trend + any_substantial_change = 1`; `any_substantial_change = plateau + peak_decline + reacceleration` |
| spread | **80** | header exact; 3 dp; 9 neighbours + `ANY_NEIGHBOUR`; non-decreasing across +1..+4; `local ≤ imported` at every horizon; `maxᵢ pᵢ ≤ ANY ≤ min(1, Σᵢ pᵢ)` on the **published rounded** values |
| underreporting | **6** | header exact; no horizon columns; 3 dp (rates) / 2 dp (factor); ascending; `reporting_rate ∈ (0,1]`; `underreporting_rate[q] = 1 − reporting_rate[rev q]` and `underreporting_factor[q] = 1/reporting_rate[rev q]` within the double-rounding budget |
| future_underreporting | **18** | header exact; 3 dp; fractions ∈ [0,1]; ascending; `horizon = 0` only for `unreported_this_week`, keyed to `current_week_ending`; `still_unreported` non-increasing in k and ≤ `unreported_this_week` **at every quantile level** |

Shared-frame columns (`forecast_date` = 2026-09-29, `anchor_date` = 2026-09-27) are identical
across all five CSVs, and `days_from_anchor` / `horizon_date` match the horizon label in all four
horizon-bearing files.

**One published value deserves a reader's note:** `0.000` in the spread CSV (Zambia and Angola
local transmission at +1/+2) means **below 0.0005**, not zero.

---

## 10. Summary

The DRC BDBV epidemic is in the **second week of a broad-based decline**. Week 39 closed at **380
confirmed cases / 198 confirmed deaths** against week 38's corrected 475 / 222 — a second
consecutive ×0.80 step, with the imputation-free Monday–Saturday comparison at 414 → 334 = ×0.807 —
and, unlike last week, the fall is carried by **Ituri (×0.823) as well as Nord-Kivu (×0.778)**,
with **test positivity falling in both provinces on rising sample volume** and **no new health zone
anywhere in the country for seven consecutive days**. This run therefore calls a continuing decline
— a +1 median of **333 cases / 168 deaths** and a cumulative of **9,265 / 4,507 by 25 October** —
but damps it to ×0.88 flattening to ×0.91, because the last observed day was the week's highest on
a Mandima cluster, contact follow-up fell to a series-low 74.7%, and the published model
(epiforecasts `results-2536`, 25 September cut) puts the decline at only ×0.95/week with
**P(R_T > 1) = 0.27**. Against the anchor, roughly **60% of true cases and 35% of true deaths are
never reported as confirmed**, implying ~20,300 true cases and ~6,050 true deaths at an implied
true CFR of ~29.8% — a figure this run defends on the measured health-worker CFR of 23.3% and
in-facility ~32.8%, against the model's ~0.50, and flags as the number most likely to be wrong.
**Spillover risk is cut about a third**, to a 22.7% chance that any of the nine neighbours reports
an imported case within four weeks, on fourteen weeks of zero importations and a rising regional
readiness score — though Dungu (South Sudan) and Bulu (Republic of the Congo) are new
border-adjacent seeds and the Beni–Kasindi corridor toward Uganda is the fastest-growing cluster in
the country.

**The five are mutually coherent.** Turning points are the Numbers distribution re-read path by
path, not a separate judgment. Spillover runs on the same simulated case paths, so the national
trajectory and its uncertainty propagate into every neighbour's probability and into
`ANY_NEIGHBOUR`'s dependence structure. Underreporting and Numbers agree on the same true CFR from
two directions (0.292 from the reported death-to-case ratio, 0.298 from the cumulative counts).
Late reporting and underreporting partition the missing reports exactly, with
`reporting_rate × (1 − still_unreported_+k)` converging monotonically on each metric's permanent
rate and never exceeding it. And the recent dip is read consistently across Numbers and late
reporting: the counting convention makes a completed reported week final, the positivity and
throughput data say the fall is real rather than a building backlog, and the one scenario in which
that reading is wrong — the model's — is stated rather than smoothed away.
