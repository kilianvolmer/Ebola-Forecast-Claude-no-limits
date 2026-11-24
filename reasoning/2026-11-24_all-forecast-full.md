# BDBV 2026 — DR Congo outbreak forecast, run of 2026-11-24

**Forecast date** 2026-11-24 · **Anchor** 2026-11-20 (Friday) · **Country** DRC ·
**Horizons** +1 2026-11-27, +2 2026-12-04, +3 2026-12-11, +4 2026-12-18 (7/14/21/28 days)

**Anchor** — 11,762 confirmed cases / 5,775 confirmed deaths, INSP SitRep N°190,
data of 20 November 2026, published 21 November, uploaded 2026-11-22T09:31:35.

**Anchor week** — the seven days 14–20 November: **446 confirmed cases / 243 confirmed deaths**.

**Neighbour set (9)** — Uganda, Central African Republic, South Sudan, Rwanda,
Republic of the Congo, Burundi, Tanzania, Zambia, Angola.

**Files produced**

| Deliverable | Path | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-24_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-24_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-24_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-24_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-24_full.csv` | 18 |

**Code** — `reasoning/code/run_2026_11_24.py` (every judgment call is a named
parameter with its dated evidence in the comment above it) on the unchanged
engine `reasoning/code/bdbv_model.py`; re-checked by
`reasoning/code/validate_2026_11_24.py`.

```sh
python3 reasoning/code/run_2026_11_24.py        # build the five CSVs
python3 reasoning/code/validate_2026_11_24.py   # re-check every constraint
```

---

## 0. The thing that forced everything else: SitRep N°191 does not exist

For seventeen runs this series has used **Sunday–Saturday** weeks, INSP's own epi-week
convention, and anchored on a Saturday. **This run cannot.** The daily SitRep chain stops
at **N°190, data of Friday 20 November**. There is no report for Saturday 21 November,
none for 22 or 23 November, and none had appeared by this run's cutoff.

The gap is real, not a search failure:

* `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=100&orderby=date&order=desc`
  returns 98 items whose newest SitRep is `SitRep_N190_20-11-2026_corrige_VF-1.pdf`.
* The WordPress posts endpoint shows the newest SitRep post as N°190
  (2026-11-22T09:34:06) — **and the site is still publishing**: a non-Ebola news post went
  up 2026-11-23T10:18:37 and a photo 2026-11-23T10:14:59. This is not site-wide staleness.
* Media searches for `191`, `N191`, `21-11-2026` and `192` return zero SitRep hits; seven
  direct filename guesses and two post-slug guesses all return 404.
* Re-verified a second time at 2026-11-24T00:20Z against a fresh query.

The choice was between a **six-day anchor week** (15–20 November, 386 cases) and a
**seven-day anchor week on a shifted grid**. This run takes the shifted grid: weeks now run
**Saturday→Friday**, and the anchor week is the fully observed seven days 14–20 November,
every one of which has its own published SitRep. **Nothing is imputed in the anchor.**

Three consequences, all handled explicitly:

1. **The whole weekly history was re-collected on the new grid**, from twelve Friday SitReps
   read individually (§1.3) — not spliced from the Saturday series.
2. **The grid shift is also where the outside now is.** epiforecasts' newest build cuts at
   20 November and forecasts weeks ending 27 November, 4, 11 and 18 December — *exactly*
   this run's four horizons. For the first time in the series that candidate needs no
   day-weighted blending.
3. **The absence is itself evidence.** A system that cannot publish Saturday's report may
   not be counting Saturday's cases either. That reading feeds `SHADE_SURVEILLANCE` (§3.4)
   and deliverable 5, not the trend.

Note also that INSP's upload lag has been stretching — N°189 (data 19 Nov) appeared 21 Nov,
N°190 (data 20 Nov) on 22 Nov — so N°191 may yet appear *late* rather than never. It is not
available at this cutoff and is therefore not used.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

Institut National de Santé Publique (INSP), DR Congo — daily *SitRep MVE-BDBV*, PDFs under
`https://insp.cd/wp-content/uploads/2026/MM/`. Every figure below was read from its own PDF
with `pdftotext -layout`; reports were identified by the data date printed **inside** the
PDF, never by the filename.

That mattered twice in the historical collection:

* The 23 October file is named `SITREP_MVEBDB_163_23_10_2026.pdf` but its masthead reads
  **N°162**; a separate file covers 24 October as N°163.
* N°141's title line reads `01/10/2026` but its "Date du rapport", Tableau 1 heading and
  narrative all say 2 October. **It is the 2 October report.**

### 1.2 The daily chain through the anchor week, and the audit of it

| Date | SitRep | Published | Uploaded (GMT) | Cum cases | Cum deaths | Stated 24h (comm+CTE) | Samples | Pos. | Contacts seen |
|---|---|---|---|---|---|---|---|---|---|
| Fri 13/11 | N°183 | 14/11 | 2026-11-15T22:04:46 | 11,316 | 5,532 | *(left bracket)* | 485 | 12.8 % | — |
| Sat 14/11 | N°184 | 15/11 | 2026-11-15T22:11:33 | 11,376 | 5,568 | +60 / +36 (14+22) | 634 | 9.5 % | 83.1 % |
| Sun 15/11 | N°185 | 16/11 | 2026-11-17T12:02:31 | 11,432 | 5,593 | +56 / +25 (18+7) | 435 | 12.9 % | 85.1 % |
| Mon 16/11 | N°186 | 17/11 | 2026-11-17T19:12:38 | 11,504 | 5,630 | +72 / +39 (20+19) | 488 | 14.8 % | 81.6 % |
| Tue 17/11 | N°187 | 18/11 | 2026-11-19T12:29:36 | 11,613 | 5,678 | +109 / +48 (34+14) | 668 | 16.3 % | 82.6 % |
| Wed 18/11 | N°188 | 19/11 | 2026-11-19T15:18:04 | 11,680 | 5,715 | +67 / +37 (24+13) | 643 | 10.4 % | 79.2 % |
| Thu 19/11 | N°189 | 20/11 | 2026-11-21T09:11:44 | 11,723 | 5,752 | +43 / +37 (22+15) | 753 | 5.7 % | 85.3 % |
| **Fri 20/11** | **N°190** | **21/11** | **2026-11-22T09:31:35** | **11,762** | **5,775** | **+39 / +23 (17+6)** | **625** | **6.2 %** | **81.2 %** |

File names, all under `https://insp.cd/wp-content/uploads/2026/11/`:
`SitRep_N183_13-11-2026_corrige-VF.pdf`, `SitRep_N184_14-11-2026_VF.pdf`,
`SitRep_N185_15-11-2026_VF-2.pdf`, `SitRep_N186_16-11-2026_VF-1.pdf`,
`SitRep_N187_17-11-2026_corrige_VF.pdf`, `SitRep_N188_18-11-2026_corrige_VF.pdf`,
`SitRep_N189_19-11-2026_corrige_VF.pdf`, `SitRep_N190_20-11-2026_corrige_VF-1.pdf`.

N°188 was uploaded a **second** time on 2026-11-20T16:02:08 as
`SitRep_N188_18-11-2026_corrige_VF-2.pdf`; the two files are md5-identical
(`0687855566a8b8f4e4708cb62183cdc4`) — a re-post, not a revision, and not double-counted.

**What passes:**

* **All seven case transitions equal that report's own stated 24h count exactly** —
  60, 56, 72, 109, 67, 43, 39 — summing to 446 = 11,762 − 11,316.
* The eight-province Tableau 1 sums exactly to the stated national cumulative on all seven days.
* Printed positivity = stated new cases ÷ samples on all seven days.
* Tableau 4 contact province rows sum to the stated total and the printed rate = seen ÷ under
  on all seven days.
* Cumulative cured increments equal the stated daily recoveries on all six transitions
  (3,083 → 3,240).
* **Every zone column of Tableau 2 sums exactly to its printed province row, and the provinces
  to the national total, in both bracketing reports (N°184 and N°190)** — re-verified in code
  (`run_2026_11_24.py` asserts it).
* The **493 unallocated Ituri deaths** are still frozen: N°184 and N°190 both print
  `A ventiler | 0 | 493 | NA`. They contributed exactly zero to the anchor week.

**The one material defect — and the choice it forces.** N°186 states **39** deaths in 24 hours
(20 community + 19 intra-CTE, which do sum to 39) but the national cumulative rises only
5,630 − 5,593 = **37**. Cause traced: **Tshopo's cumulative deaths were silently revised down
from 35 to 33 with no corrective note**, having been revised up 33 → 35 the day before and back
to 35 the day after. Tshopo's net over the week is +2 while the daily claims total +4.

> The sum of stated daily deaths is **245**; the cumulative difference is **243**.
> **This run uses 243.** The cumulative series is what every international mirror reproduces
> and what the forecast is scored against; the stated-24h series double-counts two Tshopo deaths.

### 1.3 The weekly series, re-collected on Saturday→Friday boundaries

Each Friday cumulative read from its own SitRep:

| Friday | SitRep | Cum cases | Cum deaths |
|---|---|---|---|
| 28/08 | N°106 | 5,945 | 2,862 |
| 04/09 | N°113 | 6,522 | 3,134 |
| 11/09 | N°120 | 7,113 | 3,437 |
| 18/09 | N°127 | 7,614 | 3,676 |
| 25/09 | N°134 | 7,989 | 3,852 |
| 02/10 | N°141 | 8,442 | 4,080 |
| 09/10 | N°148 | 8,914 | 4,315 |
| 16/10 | N°155 | 9,415 | 4,536 |
| 23/10 | N°162 | 9,876 | 4,803 |
| 30/10 | N°169 ⚠ | 10,414 | **5,372** ⚠ |
| 06/11 | N°176 | 10,879 | 5,302 |
| 13/11 | N°183 | 11,316 | 5,532 |
| **20/11** | **N°190** | **11,762** | **5,775** |

**One contaminated point, and how it is handled.** N°169 (30 October) is the **only report in
the series that omits the Ituri "À ventiler" row**, and its Ituri cumulative deaths carry an
explicit asterisk footnoted:

> *"Un exercice d'harmonisation des données non ventilées a été réalisé le 29 octobre 2026
> entre le pilier Gestion des données et le SGI provincial de l'Ituri. Cet exercice a entraîné
> des ajustements des données rapportées dans la province."*

Ituri's death series is non-monotonic only here — 3,338 (23/10) → **3,769\*** (30/10) → 3,584
(06/11) — and national CFR spikes to 51.58 % on that day alone against 48.0–48.7 % either
side. Differencing across it gives **+569 deaths on +538 cases (CFR 105.8 %)** and then
**−70 deaths** the following week. INSP never republished N°169.

**Cases are unaffected** (the "À ventiler" pool is 0 cases), so only the two death figures
need handling. The fortnight 23/10 → 06/11 is clean at both ends (both on the
`À ventiler = 493` basis) and totals **499 deaths**. It is split using **INSP's own published
Sunday–Saturday weekly deaths** for the two overlapping weeks, 262 (w/e 31 Oct) and 220
(w/e 7 Nov):

```
499 × 262/482 = 271      499 × 220/482 = 228
```

This is the same device the series used for the missing 3 October Saturday: an observed
two-week total split by INSP's own published weekly figures, never a free-hand guess. **No
window used anywhere below starts inside the pair**, so the split cannot move any four-, six-
or eight-week aggregate.

Resulting series (Saturday→Friday):

| w/e | 04/09 | 11/09 | 18/09 | 25/09 | 02/10 | 09/10 | 16/10 | 23/10 | 30/10 | 06/11 | 13/11 | **20/11** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cases | 577 | 591 | 501 | 375 | 453 | 472 | 501 | 461 | 538 | 465 | 437 | **446** |
| deaths | 272 | 303 | 239 | 176 | 228 | 235 | 221 | 267 | *271* | *228* | 230 | **243** |
| ratio | .471 | .513 | .477 | .469 | .503 | .498 | .441 | .579 | .504 | .490 | .526 | **.545** |

*(italics = this run's split of the contaminated fortnight)*

### 1.4 What the series says

Nested log-linear windows, computed in code, not typed:

| window | cases | deaths |
|---|---|---|
| 4 weeks | **−6.25 %/wk** (se 2.63 %) | **−3.18 %/wk** (se 3.73 %) |
| 6 weeks | **−2.54 %/wk** (se 1.66 %) | −0.42 %/wk (se 2.28 %) |
| 8 weeks | −0.67 %/wk (se 1.10 %) | **+0.53 %/wk** (se 1.25 %) |
| 12 weeks | −1.45 %/wk | −0.52 %/wk |

**All three case windows are negative for the first time in this series.** Deaths are not:
the eight-week death slope is still positive. The anchor week is +2.1 % on the previous Friday
week (437) and −2.2 % on the last Sunday–Saturday week (456). **On any grid the level is flat.**

### 1.5 The central surveillance fact: positivity collapsed in the last three days

The daily cases inside the anchor week are **60 56 72 109 67 43 39**: the week opens with a
109-case Tuesday and closes with 43 and 39, the two lowest daily counts since early September.

| | samples | positives | positivity | samples/day |
|---|---|---|---|---|
| first four days (14–17 Nov) | 2,225 | 297 | **13.35 %** | 556 |
| last three days (18–20 Nov) | 2,021 | 149 | **7.37 %** | 674 |
| whole week | 4,246 | 446 | **10.50 %** | 607 |
| previous week (8–14 Nov) | 4,142 | 456 | 11.01 % | 592 |

**A falling yield on a rising volume is the signature of a genuinely shrinking epidemic**, and
this is the strongest decline signal the series has seen. It is also **only three days**, and
two readings argue the other way:

* the 109-case Tuesday at 16.3 % looks like a lab batch landing, which mechanically depresses
  the days after it;
* the reporting system began to fail in exactly those three days (§1.7).

**The run therefore takes this signal into `G_NOW` and the trend candidates — where three days
of a seven-day week belong — and not into an extra downward shade.**

### 1.6 Geography: the inversion went the other way, and harder

Six-day province deltas (14 → 20 November; the zone tables bracket six transitions, not seven,
so they sum to 386/207 and the code asserts exactly that):

| province | cases | deaths |
|---|---|---|
| **Nord-Kivu** | **+195** | **+118** |
| Ituri | +170 | +76 |
| Haut-Uélé | +19 | +11 |
| Tshopo | +2 | +2 |
| Sud-Kivu, Bas-Uélé, Sud-Ubangi, Nord-Ubangi | 0 | 0 |

**Nord-Kivu overtook Ituri in weekly incidence for the first time in this series** and took
57 % of the week's deaths. WHO DON630 (20 Nov) records Nord-Kivu at 235 cases in the seven days
to 17 November, **+40 %** on the week before, against Ituri −13 % over 21 days; OCHA puts
Nord-Kivu at around 60 % of newly reported national cases.

Top zones: Beni **+86** (880 → 966), Bunia +51, Mandima +41, Oicha +33, Mutwanga +25,
Mangala +18, Mambasa +14, Nizi +14, Rwampara +12, Butembo +9.

* **The Kasindi corridor rebounded hard**: 188 of 386 six-day cases = **48.7 %**, against
  33.1 % last week. Last run cut Uganda's hazard 19 % on this corridor collapsing; **it has
  undone itself in one week.**
* **The Lake Albert / West Nile channel is still almost silent**: the six Uganda-facing Ituri
  zones took **2** cases between them (Aru +2). Tchomia took zero — but Tchomia has a
  providers' strike running, so its zero is partly a reporting zero.
* **Haut-Uélé slowed sharply** — +19 over six days against +37 over seven, roughly −40 % —
  reversing the 42 % growth that drove last run's 22 % raise to South Sudan. Watsa, the new
  zone, went 9 → 12.
* **CAR's three facing provinces took zero**, and N°190 records Sud-Ubangi at **48 days without
  a new positive case**.
* **No new health zone was affected on any of the seven days**: 68 of 178 (38.2 %), frozen.

### 1.7 The reporting system is failing at four points at once — three of them new

1. **The Nord-Kivu strike hardened.** The indefinite strike by CTE/CT providers, hygienists and
   IPC supervisors in **Butembo, Katwa and Musienene** that began 12 November was suspended to
   a service minimum on ~13 November against a four-day ultimatum; the governor's health
   coordinator did not come; and it **resumed Monday 16 November as a full *grève sèche*** —
   minimum service withdrawn, "no staff member will be present at the specialised facilities"
   (mediacongo.net, 17 Nov 2026). A governorate meeting ended without agreement. **No report of
   resolution exists as of 24 November.** The three zones hold 1,236 cumulative cases and sit
   inside the corridor that just rebounded.
2. **A providers' strike at Tchomia** (Ituri), named in N°185, N°187, N°188 and N°190 — one of
   the six Uganda-facing zones, reporting zero.
3. **A Bas-Uélé *grève sèche* stopped a corpse being swabbed.** N°190 records a body intercepted
   at Pk25 Koteli *"non prélevé (swab non réalisé) en raison d'une grève sèche des prestataires
   du centre de santé"*. **That is a death that will never be confirmed** — dated primary
   evidence of *permanent* loss, which is why it moves deliverable 4 and not deliverable 5.
4. **Combat trapped an Ituri response team from 21 November.** Tedros stated on 22 November
   that an Ebola response team was trapped for more than 24 hours in a hospital maternity ward
   by fighting, called for immediate safe passage, and said attacks in eastern DRC **have
   increased since the end of October**. **Contact tracing and vaccination were halted in that
   area** (UN News, 23 Nov 2026). **This lands inside the +1 week, not the anchor week.**

A fifth, planned: a strike in **Isiro** (Haut-Uélé) from 21 November over four months of unpaid
wages; status unconfirmed.

And the publication chain itself is slipping (§0).

### 1.8 Against all that, the measurable pipeline held or improved

Samples 4,246 against 4,142 (**+2.5 %**); alerts 29,017 over the week with 4,604 on the last
day against 4,108; contact follow-up mean 82.6 % against 82.1 %; **Ituri ran 15 of 15
laboratories with zero samples pending on 20 November**; the Yakoma laboratory (Nord-Ubangi)
came online on 15 November after being out of service.

**But the contact denominator exploded and the rate fell with it**: contacts under follow-up
went 25,864 (14 Nov) → **35,643** (20 Nov), **+38 % in six days**, almost entirely Ituri
(5,298 → 16,222), while the rate fell to 81.2 %. **About 6,700 contacts went unseen on
20 November alone.** INSP calls the rate *"toujours inférieur au seuil de 95 %"*. Ituri's list
has swung 14,368 → 5,298 → 16,222 within four days. The jump is a coverage or definition change
that no report explains; **it is treated as a data-quality warning, not as evidence of improved
tracing.**

### 1.9 Corroboration, and where sources disagree

| Source | Cases | Deaths | As of | Published |
|---|---|---|---|---|
| **INSP N°190** (the anchor) | **11,762** | **5,775** | 20 Nov | 21 Nov |
| UN News | 11,762 | 5,775 | 20 Nov | 23 Nov |
| US CDC *Ebola Outbreak: Current Situation* | 11,762 | 5,775 | 20 Nov | 23 Nov |
| epiforecasts `results-3559` (`as_of`) | 11,762 | 5,775 | 20 Nov | 23 Nov |
| WHO DON630 | 11,613 | 5,678 | 17 Nov | 20 Nov |
| ECDC event 2026-EIP-00026 | 11,504 | 5,630 | 16 Nov | 19 Nov |
| WHO AFRO External Sitrep 27 | 11,432 | 5,593 | 15 Nov | Nov 2026 |
| Africa CDC Six-Month Report | 10,990 | 5,354 | 8 Nov | 20 Nov |

Every disagreement is a **cut-off effect**, not a counting dispute: WHO DON630 at 17 November
reproduces N°187 exactly; ECDC at 16 November reproduces N°186 exactly; Africa CDC freezes at
8 November. US CDC states the DRC MoH excludes probable cases and that suspected cases and
deaths are *"temporarily excluded from the count pending investigation and data
standardization"* — so confirmed = total on the published basis, and the spec's "confirmed"
target is unambiguous.

**One figure is rejected.** Archyde and CIDRAP (22–23 Nov) report **11,793 / 5,779**. That
exceeds N°190 and could not be traced to any primary document. **Not used.**

INSP's own **SE45 weekly bulletin** (uploaded 2026-11-21, CNC meeting of 18 November) confirms
the *previous* week exactly — 8–14 Nov = 456 cases / 245 deaths, reconciling with
11,376 − 10,920 and 5,568 − 5,323. **SE46 (15–21 Nov) is not published**, consistent with the
missing N°191.

### 1.10 What the outside says about the trajectory

* **WHO Director-General, 17 November**, to the third IHR Emergency Committee: *"400 to 500 new
  cases are reported each week."* **The PHEIC was maintained on 18 November**; updated temporary
  recommendations were still unpublished at this cutoff.
* **Africa CDC Six-Month Situation and Response Report, 20 November** (data cut 8 November): a
  *"sustained plateau, with about 460 to 480 confirmed cases a week since late September"* —
  and the finding this run weighs most heavily in deliverable 4: **only 11 % of confirmed cases
  (1,146 of 10,659 with onset in weeks 19–45) arose from existing contact lists**, against a
  95 % target.
* **WHO AFRO External Situation Report 27** (data to 15 November): week 46 = 442 cases / 239
  deaths against week 45's 458/228; weeks 44–46 against 41–43 are cases −6.7 %, deaths −4.6 %;
  **community deaths fell to 59 % (142/239), the lowest weekly share since August**.
* **US CDC's CFA scenario assessment is unchanged since 2 November** and is now 22 days stale.
  It remains the one read above all others, judging a rising **Scenario C** most likely at
  moderate confidence.

---

## 2. How the previous forecast scored — partially, and the reason is the same gap

Last run forecast the week ending **Saturday 21 November** at a median of **458 cases and 242
deaths**. **That week can never be scored**: its closing report was never published.

What *is* observable is the six days 15–20 November — **386 cases, 207 deaths**. Scaled to a
seven-day equivalent that is 450.3 and 241.5, i.e. ratios of **0.983** and **0.998** against the
forecast. **The pro-rata scaling is not an observation** and is reported as indicative only; a
Saturday is not an average day in this series.

On the cumulative side: last run's median at 21 November was 11,834 cases / 5,810 deaths; the
observed 20 November cumulative is 11,762 / 5,775, so the forecast implies 72 cases and 35
deaths on the missing Saturday against a weekly mean of 63.7 and 34.7.

> **The previous run is not contradicted by anything observable, and it is not confirmed
> either.** No parameter is moved on the strength of this non-score, and `NB_SIZE_CASES` adds
> no new calibration point. The record stands at the **sixteen scored +1 pairs** documented in
> `run_2026_11_17.py` — geometric mean 0.9836, log-sd 0.1906, against the model's implied +1
> log-sd of √(1/110 + 0.100² + 0.150²) = 0.2039.

**One explicit correction to last run**, which *is* actionable. Last run read the published
model's R_T of 0.978 (9 November cut) as having *"crossed below one"*. The two cuts after it
went back **above** one:

| data cut | R_T (90 % CrI) | P(R_t > 1) |
|---|---|---|
| 9 Nov (`results-3515`) | 0.978 (0.685–1.311) | 0.445 |
| 16 Nov (`results-3536`) | 0.997 (0.725–1.378) | 0.489 |
| 18 Nov (`results-v3.2.0` / `3541`) | 1.006 / 1.020 | 0.520 / 0.538 |
| **20 Nov (`results-3559`)** | **0.961 (0.694–1.301)** | **0.422** |

**That is noise around the threshold, not a crossing.** It is why `G_LONG` is held rather than
cut further (§3.4), and why the published model's weight rises only one point (§3.2).

**A second correction.** Last run described *"nine independent model medians"* and a *"hub
median of 434"*. That was wrong in two ways: the 2026-11-14 round carried **eleven** models with
an ensemble median of **440** for the week ending 21 November, and 434 was MOBS-GLEAM's
*individual* median. This run uses the published ensemble (§3.3).

---

## 3. Deliverable 1 — Numbers

### 3.1 The model

One Monte-Carlo simulation, 200,000 paths, seed 20261124, drives Numbers, Turning points and
Spillover jointly. Weekly-new reported confirmed **cases** in logs:

```
d        ~ Normal(MU_DRIFT, TAU_DRIFT)            path-level persistent drift
g_k      = G_LONG + (d - G_LONG) * PHI^(k-1)      mean-reverting to G_LONG
log L_k  = log L_{k-1} + g_k + eta_k,  eta ~ N(0, SIGMA_LEVEL)
C_k      ~ NegBin(mean = L_k, size = NB_SIZE_CASES)
```

**Deaths are tied to cases** through the *reported* death-to-case ratio, not modelled
independently, so the reported CFR stays inside its historical band by construction:

```
R        ~ LogNormal(log(RATIO_0), RATIO_SD), clipped to [0.30, 0.70]
base_k   = LAG_W * L_{k-1} + (1 - LAG_W) * L_k
D_k      ~ NegBin(mean = R * wobble_k * base_k, size = NB_SIZE_DEATHS)
```

`C_0 = 446` and `D_0 = 243` are the **observed** anchor-week counts, not simulated.

Because `new` and `cumulative` are read off the **same paths**,
`cumulative = anchor + Σ new` holds **on every path**. Quantiles of course do not add — and at
`+1` alone each cumulative quantile equals anchor + the `+1` new quantile, which the validator
checks column by column.

### 3.2 The +1 central path — nine candidates blended in logs

| candidate | value | weight | what it is |
|---|---|---|---|
| flat | 446.0 | **0.27** | the anchor week, fully determined |
| continuation | 455.2 | 0.08 | one more step of the last log step (+2.1 %) |
| level4 | 471.5 | 0.08 | mean of the last four weeks |
| level3 | 449.3 | 0.07 | mean of the last three weeks |
| trend4 | 402.0 | 0.10 | 4-week log-linear fit, next step |
| trend6 | 433.2 | 0.10 | 6-week fit |
| trend8 | 456.7 | 0.10 | 8-week fit |
| published model | 504.0 | 0.07 | epiforecasts `results-3559`, w/e 27 Nov |
| hub ensemble | 433.3 | **0.13** | BDBV Modeling Hub, adjusted (§3.3) |

Log-blend = **446.2**, essentially the anchor week itself. The spread of the candidates (402 to
504) is the honest statement of how little the published evidence agrees.

**Weight changes and why:**

* **flat 0.27, held exactly.** The level has now survived a grid change: 446 on the Friday grid
  against 456 on the Saturday grid, 437 the Friday before. Five consecutive weeks have landed
  between 437 and 538 with no trend a human eye can see.
* **continuation 0.09 → 0.08.** At 455.2 this candidate now points slightly *up* while every
  trend window points down; it carries little information and funds part of the hub's raise.
* **level reversion 0.17 → 0.15 combined.** Cut for the third consecutive run. They have been
  wrong twice running — they asserted reversion to ~490 and the series delivered 456 then 446 —
  and the four-week version is dragged up by the 538 of the week ending 30 October, which is the
  one week this run already distrusts.
* **the three trend windows, 0.30 combined, equal at 0.10 each — held, but the reason has
  inverted.** Last week they were held equal because they disagreed *by sign*. **This week all
  three agree in sign** (−6.25 %, −2.54 %, −0.67 %) and disagree only in magnitude. The equal
  split is kept because the magnitude disagreement is still a factor of nine, and because an
  unequal split would be a back-door way of choosing how fast the decline is — which is
  `G_LONG`'s job, stated openly.
* **published model 0.06 → 0.07**, for the exact week alignment (§3.3), against its unchanged
  poor relative skill and its R_t oscillation (§2).
* **hub 0.11 → 0.13** (§3.3).

### 3.3 The two external candidates

**The published model — and the structural gain of the grid shift.**
Build `results-3559` of `epiforecasts/BVDOutbreakSize`, released 2026-11-23T23:35Z, **data cut
20 November** — the same day as this run's anchor, carrying the identical cumulative
11,762 / 5,775. **Its weeks now end 27 November, 4, 11 and 18 December — exactly this run's four
horizon dates.** For seventeen runs this candidate had to be day-weighted across two of the
model's weeks; this run reads it off directly.

| | w/e 27 Nov | 4 Dec | 11 Dec | 18 Dec |
|---|---|---|---|---|
| confirmed cases, median | **504** (90 % 365–694) | 508 | 510 | 518 |
| confirmed deaths, median | **232** | 228 | 224 | 225 |

(The release's `forecast.csv` is *cumulative* from the made_date; these are the per-draw
differences, not the raw rows.) Its convergence has continued to improve — the joint fit now
"passes with warnings", worst R-hat 1.02, lowest bulk ESS 94, 1 divergent transition in 2,000
draws, against ESS 5 and R-hat 2.145 three weeks ago.

**Note that its own forecast *rises*** (504 → 518). That is the single strongest argument
against cutting `G_LONG` further.

**The hub ensemble.** BDBV Modeling Hub (InsightNet-US,
`github.com/InsightNet-US/BDBV-Modeling-Hub`), round `reference_date` 2026-11-21, repo HEAD
`b0722b6` committed 2026-11-23T18:03Z. **Thirteen member models** this round against eleven
last round. The hub publishes **no official ensemble**; the figures used are the dashboard
ensemble (`BDBV-dashboard-ensemble`, an equal-weight pool of all member sample trajectories,
data generated 2026-11-23T06:24:43Z), **a dashboard artefact rather than a hub product** —
labelled as such.

| target week | ensemble median | 95 % |
|---|---|---|
| w/e 2026-11-21 | 422 | 231–697 |
| w/e 2026-11-28 | 420 | 198–736 |
| w/e 2026-12-05 | 420 | — |
| w/e 2026-12-12 | 413 | — |

**The ~20 % collapse did not continue.** Round over round the ensemble moved only −4.1 %
(w/e 11-21), −3.0 % (11-28) and −0.7 % (12-05). The hub has **settled** at ~410–425 a week flat
through 12 December, and its between-model spread has collapsed from a min:max ratio of 1.76 to
1.48. A settled thirteen-team consensus is a better input than a moving nine-team one — hence
0.11 → 0.13. It is not weighted higher because the ensemble is a dashboard artefact, the
onset/report adjustment rests on two weeks, and this file still has no scored track record for it.

**The week mapping.** Hub weeks are Sunday–Saturday; this run's +1 week is Sat 21 – Fri 27
November, overlapping the hub's w/e 21 Nov week by one day and its w/e 28 Nov week by six:

```
HUB_RAW = (1 × 422 + 6 × 420) / 7 = 420.3
```

**The adjustment.** The hub's target is cases by **symptom-onset week, final revised**; this run
forecasts by **report date**. The hub's own `target-data/time-series.csv` at `as_of` 2026-11-22
measures the gap on the two most settled weeks: onset-week 10-17 is 429 against a report-date
477 (0.899) and onset-week 10-24 is 528 against 509 (1.037), aggregating to 957/986 = **0.971**.

```
CAND_HUB = 420.3 / 0.97 = 433.3
```

The ratio is noisy and has moved: last run used 0.974 from a 10-24 figure of **496**, which has
since grown to **528**. 0.97 is used and the 0.90–1.04 spread is disclosed rather than hidden.

### 3.4 The remaining parameters

**`SHADE_SURVEILLANCE = 0.985`** (tightened from 0.990). A **reporting** effect, not a
transmission effect — the only ascertainment term this run puts in the mean. It tightens for
the four failures of §1.7, every one dated and inside or adjacent to the +1 week, plus the
missing N°191. It is only 1.5 % because the measurable pipeline held (§1.8) and because **most
of a strike's effect is recoverable delay rather than permanent loss** — a settlement inside the
horizon produces a *backlog rebound*. That is why the bulk of this evidence is carried in
deliverable 5, and only the Bas-Uélé unswabbed corpse — a permanent loss — moves deliverable 4.
1.5 % of a 446-case week is about seven cases.

**`SHADE_CONTROL_MEASURES = 1.000`**, held at exactly neutral for a fourth run. Whatever
downward pressure control exerts inside four weeks is carried by `G_LONG`; asserting it again
here would double-count it. Vaccination still cannot be counted: Ervebo is a *Zaire* ebolavirus
vaccine whose efficacy against Bundibugyo SAGE declared unknown on 19 August 2026, and N°190
itself records *"un faible engouement à la vaccination des contacts des cas confirmés"*. The
BDBV-specific candidates report in early 2027, far outside this horizon.

```
PLUS1_CENTRAL = 446.2 × 0.985 × 1.000 = 439.5
MU_DRIFT      = log(439.5 / 446) = −0.01466   (×0.9855)
```

> **The +1 central path is about 440 cases, −1.5 % on the observed week — the first run in this
> series whose central path sits *below* the anchor week.** It sits there because the three
> trend windows now agree in sign and the hub has settled below the observed level, not because
> of the last three days' positivity, which is carried in `G_NOW` instead.

**`G_LONG = −0.025`**, held for a third run (halving time 28 weeks; compounded through `PHI` it
moves the weekly count about 2 % over four weeks).

*Supporting it:* the twelve-week case slope is −1.45 %/wk and all three nested windows are
negative for the first time; WHO AFRO's weeks 44–46 vs 41–43 is −6.7 % on cases (−2.3 %/wk); the
hub ensemble declines −0.7 %/wk and has stopped revising; positivity fell to 10.5 % on a wider net.

*Why it is not cut further* — the honest tension of this run:

* the published model's own forecast **rises**, 504 → 518, and its R_t has oscillated across one
  rather than crossing it (§2);
* **deaths are not falling** — the eight-week death slope is still positive and the anchor
  week's reported ratio, 0.5448, is the second highest of twelve weeks;
* **Nord-Kivu — the high-CFR half of the epidemic — overtook Ituri** and grew 40 % on WHO's
  seven-day comparison;
* Africa CDC calls it a sustained plateau at **460–480** a week, *above* this run's anchor;
* US CDC's CFA still judges a rising Scenario C most likely, and **WHO maintained the PHEIC on
  18 November**.

> **This run forecasts a plateau that has just started to tilt, not a decline.** A genuine
> sustained decline is carried in the lower quantiles and in `peak_decline`, not in the median.

`PHI = 0.75`, `TAU_DRIFT = 0.150`, `SIGMA_LEVEL = 0.100`, `NB_SIZE_CASES = 110`,
`LAG_W = 0.45`, `RATIO_SD = RATIO_WEEK_SD = 0.060`, `RATIO_MIN/MAX = 0.30/0.70`,
`NB_SIZE_DEATHS = 125` — all unchanged, each for the reasons set out in the code comments. On
`RATIO_SD`: the empirical log-sd of the twelve Friday-grid ratios is 0.0727, up from 0.0637 on
the Saturday grid — **but part of that rise is this run's own split of the contaminated
fortnight**, so it is not treated as new information about volatility. The two components
together still exceed it (√2 × 0.060 = 0.0849).

### 3.5 Deaths: `RATIO_0` is derived, not chosen

`RATIO_0` is computed as the value that reproduces an **independently constructed death blend**:
the same nine candidates at the same weights run on the death series, times the same
surveillance shade. The two routes to the +1 death forecast therefore agree by construction.

The hub has **no deaths target** (re-verified this week — the repository has cases only), so its
death candidate is its *case* candidate carried through the observed four-week ratio of totals
(972/1,886 = 0.5154) — a derived value, labelled as such.

| candidate | flat | continuation | level4 | level3 | trend4 | trend6 | trend8 | published | hub |
|---|---|---|---|---|---|---|---|---|---|
| deaths | 243.0 | 256.7 | 243.0 | 233.7 | 223.9 | 239.1 | 245.6 | 232.0 | 223.3 |

Death blend 234.3; `base1 = 0.45 × 446 + 0.55 × 439.5 = 442.4`; **`RATIO_0 = 0.5296`**, giving a
+1 central of **234.3 deaths**.

> `RATIO_0` comes out at **0.5296**, essentially unchanged from last run's 0.5293 — and **that
> stability is itself informative**, because it was derived from a different grid, a different
> anchor week and a different death series.

It lands between the four-week ratio of totals (0.5154) and the anchor week's (0.5448). What
pushes it above 0.5154: Nord-Kivu, provincial CFR 55.9 % against Ituri's 47.2 %, took 50.5 % of
the six-day cases and 57 % of the deaths, and its 195-case week is still feeding deaths through
`LAG_W`. What keeps it below 0.5448: that value has been exceeded once in twelve weeks, and the
published model's own death path (232/228/224/225 against 504/508/510/518) implies a ratio near
0.45, well below this run's.

### 3.6 Published medians, and why the intervals widen with horizon

| metric | type | +1 (27 Nov) | +2 (4 Dec) | +3 (11 Dec) | +4 (18 Dec) |
|---|---|---|---|---|---|
| cases | new | **438** | 430 | 422 | 414 |
| cases | cumulative | **12,200** | 12,633 | 13,058 | 13,476 |
| deaths | new | **234** | 230 | 226 | 222 |
| deaths | cumulative | **6,009** | 6,241 | 6,468 | 6,692 |

Central 90 % interval on new cases: **309–616** at +1, widening to **190–894** at +4 (ratio
hi90/lo90 1.99 → 4.70).

**Why.** Three variance components behave differently with horizon:

* `NB_SIZE_CASES` (counting noise) is present at every horizon and **never accumulates**;
* `SIGMA_LEVEL` accumulates as a **random walk** — variance ∝ k;
* `TAU_DRIFT` is a **persistent** path-level rate error compounding through `PHI`, so its
  contribution to the log level grows roughly like (Σ φ^j)² — **the fastest-growing term, and
  the reason the fan opens the way it does.**

Cumulative intervals widen far more slowly in relative terms, because the anchor (11,762) is
known exactly and dominates: hi90/lo90 is 1.025 at +1 and 1.153 at +4.

**Cumulative quantiles do not add, and the CSV reflects that.** At +1 alone, cumulative
quantile = 11,762 + new quantile at every level (12,071 = 11,762 + 309, …, 12,378 = 11,762 + 616).
At +2..+4 they do not: the +2 cumulative median 12,633 is *less* than 11,762 + 438 + 430 = 12,630
would suggest adding medians — the sum of medians is not the median of sums, and taking the
quantile of the summed paths is the correct operation.

---

## 4. Deliverable 2 — Turning points

### 4.1 The current dynamics of each metric

**New confirmed cases (Sat–Fri):** 577 591 501 375 453 472 501 461 538 465 437 446
log steps +0.024 −0.165 −0.290 +0.189 +0.041 +0.060 −0.083 +0.154 −0.146 −0.062 +0.020

Windows 4wk **−6.25 %**, 6wk **−2.54 %**, 8wk **−0.67 %** → **`G_NOW` = −0.0315**.

> **The current regime is a shallow but unambiguous decline: −3.15 %/week** — the most negative
> `G_NOW` this series has produced, and the **first time all three windows have been negative at
> once**. Nominal halving time 22 weeks. **Rt proxy** with a ~15-day serial interval:
> exp(−0.0315 × 15/7) = **0.933**.

**The outside brackets this, but no longer tightly.** The published model (cut 20 Nov) puts R_T
at 0.961 (90 % CrI 0.694–1.301), P(R_t>1) = 0.422, with a latest daily growth rate spanning zero
(−0.025 to +0.020 at 90 %) — i.e. **above** this estimator's 0.933, where last week the two
coincided. The hub ensemble declines at only −0.7 %/wk (Rt proxy 0.985). WHO AFRO's three-week
comparison is −2.3 %/wk, the closest outside read. Africa CDC calls it flat; US CDC's CFA still
calls it rising. **This estimator is therefore at the pessimistic-for-the-epidemic end of the
published range** — which is exactly what `TREND_BAND` exists to absorb.

**New confirmed deaths (Sat–Fri):** 272 303 239 176 228 235 221 267 *271* *228* 230 243
log steps +0.108 −0.237 −0.306 +0.259 +0.030 −0.061 +0.189 +0.015 −0.173 +0.009 +0.055

Windows 4wk −3.18 %, 6wk −0.42 %, 8wk **+0.53 %** → **`G_NOW` = −0.0102**.

> **The two metrics have diverged again after one week of convergence**: cases −3.15 %/wk
> against deaths −1.02 %/wk, a gap of 2.1 points where last week it was 0.18. **Deaths are still
> flat; cases have tilted.** That divergence is mechanically consistent with `LAG_W` — this
> week's deaths belong to last week's cases — and it is why the two metrics' regime
> probabilities separate sharply below.

### 4.2 The classification rule, and how the probabilities come from the Numbers distribution

Every one of the 200,000 paths is classified at each horizon, on the **net endpoint change**
(never the extreme touched), on the **reported** series:

```
r_h  = log(W_h / W_0)            net log change from the anchor week
g_h  = r_h / h                   realised average weekly log rate
band(h) = sqrt(TREND_BAND² + SIGMA_OBS²/h)

1. continued_trend   |g_h − G_NOW| ≤ band(h)
2. plateau           |r_h| ≤ PLATEAU_BAND          (tested only if 1 fails)
3. reacceleration    r_h > 0
4. peak_decline      r_h < 0
```

**The regime probabilities are the Numbers distribution re-read** — the path weights summed in
each regime, not a classification of the median.

**`TREND_BAND = 0.0436`**, narrowed from 0.0591, and the narrowing is **computed**:

| | 2 sd across the three nested windows | 2 se of the 6-week fit |
|---|---|---|
| cases | 0.0568 | 0.0332 |
| deaths | 0.0386 | 0.0457 |

four-way mean = **0.04358**. The cross-window disagreement on **deaths more than halved**
(0.0892 → 0.0386) and on cases fell slightly (0.0614 → 0.0568), because on the Friday grid the
windows no longer disagree by sign. **Last week this parameter widened because the windows
contradicted each other; this week it narrows because they agree.** Part of the narrowing is the
grid change itself rather than new information, and that is disclosed: re-collecting the series
on Friday boundaries re-sampled every weekly total and happened to produce a tidier death series.

`SIGMA_OBS = 0.11` — one noisy reported week is not a regime change.

| h | band(h) | cases: continued | deaths: continued |
|---|---|---|---|
| +1 | 0.1183 | 384 – 486 | 214 – 271 |
| +2 | 0.0892 | 350 – 501 | 199 – 285 |
| +3 | 0.0770 | 322 – 511 | 187 – 297 |
| +4 | 0.0702 | 297 – 521 | 176 – 309 |

The +1 central paths (440 cases, 234 deaths) sit inside `continued_trend` on both metrics — the
honest statement that **a tilting plateau is the current regime**, and another week near 440
would be its continuation, not a change.

### 4.3 `plateau` becomes reachable for the first time in three runs — and only just

Under the spec's precedence (`continued_trend` tested first), `plateau` can only be non-empty
where the plateau region **escapes** the continued-trend region.

With `G_NOW` = −0.0315 on cases, the +1 continued-trend region runs to r = +0.0868, leaving
r ∈ (0.0868, 0.10] — **reported cases 487 to 493** — classified as `plateau`. That is a
seven-case window and it prints as **0.02**.

**On deaths, and on both metrics at +2, +3 and +4, the plateau region is still entirely
contained in `continued_trend` and `plateau` prints 0.00.**

> This is **derived, not excused.** When the current trend is itself nearly flat, a flat outcome
> *is* continuation; plateau becomes reachable only once the current trend is steep enough to
> separate from zero — which on cases it has now barely become. The spec's "up-then-down" paths
> are still captured: they are classified on the net endpoint change, which for such a path is
> near zero, and near zero is the middle of `continued_trend`.

### 4.4 The published probabilities

| metric | h | continued | any_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.43 | 0.57 | **0.02** | 0.26 | 0.29 |
| cases | +2 | 0.42 | 0.58 | 0.00 | 0.26 | 0.32 |
| cases | +3 | 0.43 | 0.57 | 0.00 | 0.25 | 0.32 |
| cases | +4 | 0.45 | 0.55 | 0.00 | 0.24 | 0.31 |
| deaths | +1 | 0.50 | 0.50 | 0.00 | 0.30 | 0.20 |
| deaths | +2 | 0.48 | 0.52 | 0.00 | 0.30 | 0.22 |
| deaths | +3 | 0.46 | 0.54 | 0.00 | 0.31 | 0.23 |
| deaths | +4 | 0.47 | 0.53 | 0.00 | 0.30 | 0.23 |

`continued_trend + any_substantial_change = 1` exactly, and
`any = plateau + peak_decline + reacceleration` exactly, by construction (the sum of the three
rounded components is taken, and `continued_trend` is 1 minus it).

**Reading them.** On **cases**, `reacceleration` exceeds `peak_decline` at every horizon
(0.29 vs 0.26 at +1) — **because the current regime is already a decline**, so a path merely
holding level counts as upward relative to it. On **deaths** the ordering is reversed
(0.30 vs 0.20) — because `G_NOW` is near zero there, so the band is nearly symmetric about the
anchor week and the simulated death paths, which follow the case paths down through `LAG_W`,
fall below it more often than above. **The two metrics' regimes are genuinely different reads,
and they are each determined from their own series, as the spec requires.**

They are **not monotone in h** (cases continued: 0.43, 0.42, 0.43, 0.45), which is correct —
these are point-in-time, not cumulative, probabilities.

---

## 5. Deliverable 3 — Spillover

### 5.1 The base rate

In the whole outbreak exactly **one** of the nine neighbours has confirmed a case: **Uganda**,
whose own outbreak ran May–July 2026 (20 confirmed — 15 imported from DRC and 5 locally
acquired — and 2 deaths; last case 21 June, last patient discharged 16 July, transmission
declared interrupted 28 July, WHO's 42-day countdown completed 27 August).

**That is twenty-two consecutive weeks of neighbour-zero**, through the outbreak's largest
weeks. Re-verified against WHO DON630 (20 Nov), WHO AFRO External Situation Report 27, the
Africa CDC Six-Month Report (20 Nov), ECDC's 19 November event page, UKHSA week 46, and the US
CDC and NICD situation pages (both 23 Nov). Every one lists the same four non-DRC countries with
cases — Uganda (ended), France (ended), Kenya and Nigeria — and **no neighbour appears in any of
them**.

The only published neighbour alert logs: **South Sudan** 76 cumulative BVD alerts to 30 October,
**all negative** by rt-PCR at the National Public Health Laboratory; **Zambia** two suspected
cases mid-2026, both negative; **CAR**'s health ministry on 30 October — *"We've not had any
cases yet."*

### 5.2 What the quantitative literature says — and it disagrees with itself

* **Lancet Infect Dis** recalibrated stochastic model, 12-week importation probabilities:
  **Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %, Burundi 2.0 %.** An earlier SSRN version of
  the same group's work gave 79.9 / 37.5 / 3.0 / 0.4 — **the two versions disagree materially on
  South Sudan.** It covers only four countries.
* **Fanelli, Parino et al.** (medRxiv v2, 4 Sep 2026, accepted *Nature Health*): neighbouring
  countries account for **93 %** of estimated continental importation risk. High-risk quartile
  includes South Sudan, Rwanda, Zambia, Tanzania, Burundi, Angola and CAR. **Republic of the
  Congo is classified LOW risk** because the affected areas are distant, entering the high-risk
  group only under a Kinshasa-amplification scenario. **Uganda is excluded** from the flow
  analysis because it had been declared Ebola-free. Readiness gaps largest in **South Sudan,
  Burundi and CAR**; Zambia and Tanzania combine exposure with strong capacity.
* **WHO Q3 2026 BVD-readiness scores** (IHR EC meeting report, 28 August — the only published
  country-by-country numbers, **not refreshed since**): Rwanda 94 %, Zambia 70 %, South Sudan
  65 %, Angola 64 %, Tanzania 53 %, Republic of the Congo 50 %, CAR 38 %, **Burundi no data**,
  Uganda not assessed.
* **WHO's 24 August temporary recommendations** classify all nine neighbours as "High" regional
  risk; DON630's 17 November assessment keeps DRC "very high" and land-border neighbours "high".
  **The PHEIC was maintained on 18 November** and the updated temporary recommendations promised
  "in the coming days" **had not appeared by this cutoff**.

### 5.3 The mechanism, and the dependence assumption behind `ANY_NEIGHBOUR`

Per neighbour *i* and week *k*:

```
h_ik = SPREAD_HAZARD[i] × (C_k / C_0) ^ EXPOSURE_ELASTICITY
```

evaluated on **the same simulated case paths as Numbers and Turning points**. A path on which
the DRC epidemic reaccelerates is exactly a path on which **every** neighbour's hazard is
higher. **That shared driver is the dependence assumption** — `ANY_NEIGHBOUR` is computed as the
**path-fraction with ≥1 neighbour event**, not from an independence product, so
`max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` holds automatically (and is clipped to the bound computed
from the *rounded* published values, so it holds on the printed numbers too).

Local transmission is drawn **once** at the importation week — whether that importation ever
yields a confirmed locally acquired case (Bernoulli, `LOCAL_GIVEN_IMPORT`) and how long it takes
(Exponential, mean `LOCAL_LAG_WK = 2.0` weeks, ≈ one generation interval of 14.2–15.0 days plus
confirmation delay). So
`P(local by +k | import week j) = q_i × (1 − exp(−(k−j+1)/LOCAL_LAG_WK))`, which is ≤ P(import
by +k) by construction and non-decreasing in k.

**`EXPOSURE_ELASTICITY = 0.75`**, trimmed from 0.80, **because core and periphery have diverged
again — in the opposite direction** to the divergence that first justified damping: the national
count fell 2.2 % on the Saturday grid while the Kasindi corridor's share went 33.1 % → 48.7 %
and Beni grew 32 % in six days. When the border moves that differently from the nation, passing
national changes through at near-unit elasticity overstates how much border exposure tracks the
headline. Not cut further because the mechanism is genuinely two-sided and reversed completely
within one week last time.

### 5.4 How the DRC trajectory near each border enters each neighbour

| neighbour | hazard/wk | Δ | the DRC read that drives it |
|---|---|---|---|
| Uganda | 0.0480 | **+9.1 %** | Kasindi corridor 33.1 % → **48.7 %** of cases; Beni +86, Oicha +33, Mutwanga +25; Nord-Kivu now the leading province (+40 % on WHO's 7-day). Offset by the **19 Nov Ugandan advisory** and 22 weeks of zero. |
| CAR | 0.0250 | −5.7 % | **All three facing provinces took zero**; Sud-Ubangi at 48 days without a positive. Cut only 5.7 % because Bas-Uélé's zero is partly a *reporting* zero. |
| South Sudan | 0.0215 | −8.5 % | **Haut-Uélé slowed ~40 %** (+19 over six days vs +37 over seven); Watsa added only 3 cases. Reverses most of last run's +22 %. |
| Rwanda | 0.0102 | +6.3 % | **Nord-Kivu inversion** — the province facing Rwanda at Goma–Gisenyi is now the leader. But Goma itself took zero and the growth is 300 km north. |
| Rep. of the Congo | 0.0088 | −4.3 % | **Tshopo took 2 cases** (107 → 109) after restarting; WHO DON630 records Tshopo at −47 % over 21 days, the steepest provincial decline in the country. |
| Burundi | 0.0073 | −2.7 % | Sud-Kivu zero again, >42 days without a case. |
| Tanzania | 0.0044 | −2.2 % | Sud-Kivu (its facing province) zero again. |
| Zambia | 0.0027 | −3.6 % | No affected province within 1,500 km. |
| Angola | 0.0021 | −4.5 % | Nearest affected zone >1,200 km. |

**Uganda — the detail, because it is the biggest move.** Last run cut 19.3 % on the corridor
collapsing and the Uganda-facing Ituri zones taking zero. **Half of that has reversed in one
week**: the corridor's share nearly matched its earlier peak, Beni and Mutwanga both un-halved.

What holds the raise to half the cut, and it is substantial and **new**:

* **Uganda tightened sharply on 19 November, inside this week.** A Ministry of Health advisory
  approved by the National Task Force and announced by PS Dr Diana Atwine, effective immediately
  across **34 high-risk districts**: returning Ugandans from DRC face health risk assessment and
  **21-day quarantine** or monitored self-isolation; **day scholars may no longer cross**;
  transporting bodies needs prior approval; concerts, festivals and rallies need written MoH
  authorisation; humanitarian workers need DGHS clearance; hotels must keep accurate guest
  registers; enhanced Entebbe screening with passenger locator forms; sanctions on transport
  operators carrying unauthorised passengers.
* **Mpondwe-Lhubiriha remains closed** and the border generally so.
* **The Lake Albert / West Nile channel is still nearly silent** — 2 cases across six zones.
* **Twenty-two consecutive weeks of zero.**

Against that: ~32 porous footpath crossings beside the closed Mpondwe post, IOM's 17 priority
points of entry in Kasese district with **13 informal**, Kasese's ~54 km of porous border,
traders documented crossing illegally at Arua/Odramacaku and Lia in defiance of the ban, and
**Uganda publishes no routine alert log — so its silence is weak evidence of absence**.

*Level check:* 0.0480/week gives P(import by +4) ≈ 0.175 and, at twenty-two weeks of observed
zero, exp(−22 × 0.0480) = 0.348 — the observed record remains comfortably consistent.

**South Sudan — why the cut is small and it stays third.** WHO's own importation estimate was
raised from 67 % (June) to **99 %** (October); the IHR EC report calls it the highest-risk
neighbour after Uganda; Fanelli et al. rank it the highest-importation-risk country on the
continent. The Bunia–Aru–Kengezi Base route to Yei carried ~1,000 people/day at end-May; the
Nabiapai market draws 200–500 people/day from DRC on weekdays and 800–1,000 at weekends;
~90,000 South Sudanese refugees live in DRC, mainly at Aba in Haut-Uélé; a September joint
assessment identified 3,450 people who had crossed from DRC. And **response actors believe more
DRC travellers now transit South Sudan precisely because the DRC–Uganda border is closed** —
i.e. Uganda's tightening partly *displaces* risk here.

### 5.5 `LOCAL_GIVEN_IMPORT` — the ordering inverts, and only Uganda moves

| | CAR | S Sudan | Burundi | RoC | Angola | Uganda | Rwanda | Zambia | Tanzania |
|---|---|---|---|---|---|---|---|---|---|
| q | 0.65 | 0.60 | 0.58 | 0.55 | 0.47 | **0.39** | 0.37 | 0.35 | 0.35 |

**The ordering is almost the reverse of the importation ordering**, and that inversion is the
substantive point of this deliverable: *the countries most likely to receive a case are not the
ones best able to hold it.*

**Every value is held except Uganda's.** Last run cut all nine by 0.01 on the closure of the
Kenyan and Nigerian importation episodes with zero community transmission. **No new evidence of
containment capacity arrived this week** — Kenya's 42-day countdown is simply still running and
Nigeria's too — and trimming again on the same fact would double-count it.

**Uganda 0.43 → 0.39**, the only move. The 19 November advisory puts returning Ugandans from DRC
into **21-day quarantine or monitored self-isolation** across 34 border districts. An importation
arriving under those conditions is substantially more likely to be detected *inside quarantine*
than in the community — precisely the mechanism that produced zero onward transmission in Kenya,
where **all 8 secondary infections were already quarantined at onset**.

**South Sudan is deliberately not cut** despite readiness rising 29 % → 72.5 %: its own
full-scale simulation of 19–24 October concluded that it **can detect BVD but cannot yet contain
it safely**, and the exercise covered one of 26 priority points of entry. *Detection capacity and
containment capacity are different quantities, and this deliverable needs the second.*

### 5.6 The published probabilities

`imported_case`, cumulative:

| | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda | 0.047 | 0.092 | 0.134 | 0.174 |
| CAR | 0.024 | 0.049 | 0.072 | 0.094 |
| South Sudan | 0.021 | 0.042 | 0.063 | 0.083 |
| Rwanda | 0.010 | 0.020 | 0.030 | 0.040 |
| Rep. of the Congo | 0.009 | 0.018 | 0.026 | 0.034 |
| Burundi | 0.007 | 0.015 | 0.022 | 0.029 |
| Tanzania | 0.004 | 0.009 | 0.013 | 0.017 |
| Zambia | 0.003 | 0.005 | 0.008 | 0.011 |
| Angola | 0.002 | 0.004 | 0.006 | 0.008 |
| **ANY_NEIGHBOUR** | **0.122** | **0.229** | **0.320** | **0.399** |

`local_transmission`, cumulative: Uganda 0.007 / 0.019 / 0.032 / 0.046; CAR 0.006 / 0.016 /
0.027 / 0.041; South Sudan 0.005 / 0.013 / 0.023 / 0.033; **ANY_NEIGHBOUR 0.024 / 0.063 / 0.106
/ 0.152**.

Bounds check at +4 on `imported_case`: max_i = 0.174, Σ_i = 0.490, ANY = 0.399 — **inside**.
Non-decreasing across horizons and `local ≤ imported` everywhere, both enforced and validated.

### 5.7 Drivers that could not be assessed

* **No quantified DRC→CAR, DRC→Angola, DRC→Tanzania or DRC→Republic of the Congo crossing
  volumes** exist in any source. Only South Sudan and Uganda have published corridor counts.
* **Republic of the Congo has the thinnest evidence base of the nine** — no ministry statement,
  no border-measure description, no Q4 2026 item could be found at all. **Its hazard is cut for
  what Tshopo did, not for anything published about the country**, and that is a disclosed
  weakness.
* **Burundi has no WHO readiness score at all** — the only such gap — and no November 2026
  Burundian case or alert reporting could be found. It is also **the clearest inter-source
  contradiction of the nine**: the Lancet ID model puts it at 2.0 % (lowest of the four modelled)
  while Fanelli et al. place it in the *high*-importation quartile with *low* preparedness. The
  hazard sits between the two readings rather than on either.
* **No October–November 2026 Angola- or Tanzania-specific update exists**, so those trims are for
  elapsed zero only. As last run noted: the hazard is held near its floor **because the absence
  is of information, not of risk**.
* **WHO's readiness table has not been refreshed since 28 August** (Q3), so the capacity ranking
  underlying `LOCAL_GIVEN_IMPORT` is nearly three months old.
* **No neighbour except South Sudan and Zambia publishes an alert log**, so "zero cases" is in
  most cases "zero reported", and that asymmetry cannot be corrected.

---

## 6. Deliverable 4 — Underreporting (present-state nowcast)

### 6.1 The construction

One reporting-rate distribution per metric, given as (median, lo90, hi90) and expanded to the 19
quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median. It honours all three inputs to machine precision, lives in
(0,1) by construction, and is monotone in q. A two-parameter family cannot honour a median and
both 90 % bounds at once, and the evidence here is genuinely asymmetric (the upside is bounded
by 1, the downside is not bounded away from 0).

The other two published quantities are **exact monotone decreasing transforms**, so their
quantile columns flip sides:

```
underreporting_rate[q]   = 1 − reporting_rate[1−q]
underreporting_factor[q] = 1 / reporting_rate[1−q]
```

Check on the published rows: `reporting_rate` hi90 = 0.650 → `underreporting_rate` lo90 =
1 − 0.650 = 0.350 ✓ and `underreporting_factor` lo90 = 1/0.650 = 1.54 ✓.

**Reports still pending are not underreporting** — they belong to deliverable 5.

### 6.2 Cases: 0.410 → **0.405**, band widened to 0.245–0.650

**Against a higher rate**, and this is the single most important new fact in this deliverable:

* **The Africa CDC Six-Month Report (20 November, data cut 8 November) states that only 11 % of
  confirmed cases — 1,146 of 10,659 with onset in weeks 19–45 — arose from existing contact
  lists, against a 95 % target.** Eighty-nine per cent of the cases the system found, it found
  *outside* the networks it was tracking. That is the most direct published measure of how much
  of this epidemic is invisible to its own surveillance, it is worse than the ">80 % outside
  contact lists" the DG gave on 15 November, and it is why the median moves down rather than up.
* **Of 573 alerts validated as suspect cases on 20 November, only 292 were transferred to a
  transit or treatment centre — 281 (49 %) were not.** A suspect who is not transferred is a
  suspect who may never be tested.
* **The contact denominator grew 38 % in six days while the rate fell to 81.2 %** (§1.8), leaving
  ~6,700 contacts unseen on 20 November alone, with an unexplained Ituri swing of
  14,368 → 5,298 → 16,222 within four days.
* **The share of confirmed cases with an imputed onset date is rising**: September 12.2 %,
  October 18.9 %, **November 23.1 %**, with 1,911 confirmed cases all-time carrying no onset date
  — and the hub's imputation model **has not been refitted since 17 October**, so late-November
  onsets are imputed from a five-week-old delay distribution.

**For a higher rate**, and it is why the trim is 0.005 rather than 0.030:

* **The net widened and the yield fell**: 4,246 samples (+2.5 %) at 10.50 % positivity against
  11.01 %, a fourth consecutive fall; Ituri 15/15 laboratories with **zero pending**; Yakoma back
  online 15 November.
* **The published model's ascertainment quantities now come from a converged fit.**
  `results-3559` carries a DRC national **reporting fraction of 0.513–0.617 (30 % CrI)** and
  0.371–0.799 (90 %), and a **median modelled symptom-onset ascertainment of 0.362–0.426 (30 %)**
  and 0.269–0.551 (90 %). **These are not the same quantity and the model does not say how they
  compose.** The spec asks for the share of true cases *by symptom onset* ever reported as
  confirmed — which is the **second** of them, and **0.405 sits just inside its 30 % band**. The
  first, at ~0.56, is the strongest published argument that this deliverable is too pessimistic,
  and **hi90 is widened to 0.650 to reflect it rather than ignore it.**
* The model's cumulative infections to 20 November are 22,153–26,208 (30 % CrI) and
  17,175–35,092 (90 %) against 11,762 confirmed, i.e. **1.5–3.0×** — but **infections include
  subclinical ones** and are a larger denominator than cases by onset, so that band is an *upper
  bound* on the multiplier this deliverable reports, not a direct reading of it.

### 6.3 Deaths: 0.610 → **0.585** — a fifth consecutive narrowing, made to close an incoherence

**The binding constraint is the implied true CFR.** With medians (r_c, r_d):

```
true CFR = (D / r_d) / (C / r_c) = reported CFR × (r_c / r_d)
```

so **the deaths/cases reporting-rate ratio is exactly the factor by which this run says the true
CFR is below the reported 0.491**. At last run's ratio of 1.488 the implied true CFR was 0.329.
The published model's **structural, infection-based CFR is 0.518 (90 % CrI 0.403–0.635)** and its
**delay-corrected confirmed CFR is 0.478 (0.447–0.511)**. A ratio of 1.5 asserts that this
epidemic's true lethality is a third below everything the model says.

Cutting the death rate to 0.585 takes the ratio to **1.444** — the fifth consecutive narrowing,
**1.671 → 1.646 → 1.570 → 1.488 → 1.444** — and the implied true CFR to **0.340** against a 90 %
lower bound of 0.403. **The gap narrows from 0.074 to 0.063. It is not closed, and it remains the
largest disclosed weakness of this deliverable.**

**The model supports the cut directly, if its quantities compose.** `results-3559` carries
`death_ascertainment` at 0.878–0.914 (30 %), and the previous build carried `death_confirmation`
at 0.356–0.443; if deaths must be both ascertained **and** confirmed, the implied share of true
deaths reported as confirmed is roughly **0.31–0.41** — far *below* even 0.585. **The composition
cannot be verified** (the methods page does not state it, and this build's `death_confirmation`
was not retrievable), which is why the cut is 0.025 and not 0.200.

**Against the cut, and these are real.** **The community-death share improved.** WHO AFRO
Situation Report 27 puts week 46 at **59 % (142/239), the lowest weekly share since August**; WHO
DON630 gives 62.8 % (452 of 720) since 28 October; this week's INSP swab-confirmed daily split
gives 149 of 245 (**60.8 %**), down from 65.2 % over 15–20 November alone. **A death inside a
treatment centre is confirmed with near certainty, so a falling community share argues for better
death reporting, not worse.** WHO also records that "almost 90 % of registered deaths receive a
safe and dignified burial".

The other side: Ituri completed only **59 of 87** EDS alerts on 20 November (67.8 %); the
Bas-Uélé *grève sèche* left a corpse unswabbed — **a death that will never be confirmed**, the
one piece of dated primary evidence of *permanent* loss this week; and **the 493 unallocated
Ituri deaths have now sat frozen for at least twenty-three days**, 13.0 % of Ituri's cumulative
confirmed deaths, in the national total but attributable to no health zone.

**Net:** the cut is made on the coherence argument, moderated by the genuine improvement in the
community-death share. The lower tail is widened to 0.370 to carry the composed-model reading.

### 6.4 Signals that could not be assessed

* **No serosurvey or seroprevalence study exists for this outbreak.** (The 4 November preprint on
  cross-reactive antibody and T-cell responses is immunological, not a population serosurvey.)
  The CFR gap against the ~25–40 % natural-history BDBV figure therefore **cannot be decomposed**
  into severity vs ascertainment from published material.
* **No capture–recapture or formal under-ascertainment multiplier study exists.**
* **Africa CDC's own 30–40 % detection estimate dates from 20 August** and has not been refreshed.
* **No laboratory turnaround time is published anywhere.** Only indirect proxies: Ituri "0
  pending" on 20 November, Bas-Uélé 2 pending, Nord-Ubangi 16 *reportés*.
* **No national laboratory count exists in any SitRep** — only Ituri's 15/15, and a 12 November
  press-conference "more than two dozen" processing 500–600 samples/day.
* **No treated-cohort CFR** for this outbreak.

### 6.5 The published values

| metric | quantity | lo90 | median | hi90 |
|---|---|---|---|---|
| cases | reporting_rate | 0.245 | **0.405** | 0.650 |
| cases | underreporting_rate | 0.350 | **0.595** | 0.755 |
| cases | underreporting_factor | 1.54 | **2.47** | 4.08 |
| deaths | reporting_rate | 0.370 | **0.585** | 0.845 |
| deaths | underreporting_rate | 0.155 | **0.415** | 0.630 |
| deaths | underreporting_factor | 1.18 | **1.71** | 2.70 |

Implied burden at the anchor: **~29,000 true cases and ~9,900 true deaths** against 11,762 and
5,775 reported.

---

## 7. Deliverable 5 — Late reporting (recent-week backfill)

### 7.1 The two-basis trap, restated because it determines the answer

* **Report-date basis.** Right-truncation of a *completed* week is ~zero: a late case enters as a
  **new** case on its entry date and never revises the week it belongs to. That is a counting
  convention, not an absence of delay.
* **Occurrence basis** (symptom onset / date of death) — *what the spec asks for*. It **is**
  right-truncated.

The cohort is the cases (by onset) and deaths (by date of death) in the seven days ending
20 November **that will eventually be reported as confirmed**. Never-reported cases are not in
the denominator, so this deliverable is **pure delay**.

### 7.2 The biggest methodological gain this deliverable has ever had

For seventeen runs the case profile was calibrated against a *model's fitted* 7-day share, with
no observation of the quantity the spec actually asks for. **The BDBV Modeling Hub publishes
eight dated versions of `target-data/time-series.csv`** (`as_of` 2026-08-18, 10-09, 10-17, 10-24,
11-01, 11-08, 11-15 and **11-22**), each giving DRC national confirmed cases **by onset week** as
known on that date. Differencing the versions measures backfill **directly**:

| onset week | as-of 11-01 | 11-08 | 11-15 | **11-22** |
|---|---|---|---|---|
| 2026-10-17 | 409 | 420 | 427 | **429** |
| 2026-10-24 | 381 | 482 | 496 | **528** |
| 2026-10-31 | 150 | 349 | 411 | **468** |
| 2026-11-07 | — | 68 | 279 | **418** |
| 2026-11-14 | — | — | 90 | **361** |

Share of the latest-version total visible *k* weeks after the week ends:

| | observations | mean |
|---|---|---|
| wk+0 | 32.1 %, 16.3 %, 24.9 % | **24.4 %** |
| wk+1 | 72.2 %, 74.6 %, 66.7 % | **71.2 %** |
| wk+2 | 95.3 %, 91.3 %, 87.8 % | **91.5 %** |
| wk+3 | 97.9 %, 93.9 % | **95.9 %** |
| wk+4 | 99.5 %, 100.0 % | **99.8 %** |

**These are biased upward**, because the denominator is the *current* version, which is itself
still growing — onset week 10-24 went **496 → 528 (+6.5 %)** between two consecutive versions
*four weeks after the week ended*. A flat **deflation of 1.03** is applied, a deliberately
conservative reading of that 6.5 %, and the result smoothed across k:

```
TARGET cohort-averaged completion = 0.237, 0.690, 0.880, 0.930, 0.955
```

**The delay parameters were fitted to those five numbers by grid search, not chosen.** The fit
reproduces them as 0.236, 0.691, 0.875, 0.933, 0.953, and the simulation's medians come out at
**0.238, 0.690, 0.873, 0.931, 0.952**.

**What this does to last run.** Its case profile implied completion of 0.223, 0.747, 0.925,
0.964, 0.976. **It was right at wk+0 and too fast everywhere else** — 0.747 against an observed
0.691 at +1, 0.925 against 0.880 at +2. **The profile is therefore slowed in the middle and the
tail, and that is the main change in this deliverable.**

### 7.3 A second, independent measurement now exists too, and it agrees

`auxiliary-data/weekly-reporting-delays-by-province.csv`, `as_of` 2026-11-22, **n = 9,904
case-level records**: onset-to-report **mean 7.10 days, median 5, p25 3, p75 9, p90 14, p95 19,
max 193**, with roughly **65–70 % reported within seven days** on the fully observed weeks. (Its
last two onset weeks, mean 4.59 and 2.00 days, are right-truncation artefacts and are not used.)
By province for onsets 1–21 November: Ituri n=356 mean 5.88, Nord-Kivu n=261 mean 5.02,
Haut-Uélé n=68 mean 5.63.

**The fitted mean below is 7.7 days against that observed 7.10, and the gap is deliberate**: a
line list of cases that *have* been reported cannot see the ones still waiting, so its mean is
itself truncated downward. The completion curve *can* see them, and it is the quantity the spec
asks for.

epiforecasts' independent fit puts the 7-day share at 0.542–0.558 (30 % CrI), against this
profile's **F(7) = 0.512** — just below its band, where last run sat just inside it. **The
profile is anchored on the observed completion curve in preference to either fit, and the
disagreement is disclosed.**

### 7.4 The death anchor refreshed again, and moved only slightly

INSP's **SE45** bulletin (uploaded 2026-11-21, CNC meeting of 18 November) carries the same slide
SE43 and SE42 did:

> *"Liste linéaire (saisie récente incomplète) — décès confirmés : 434 vs 564 (−23 %) ; décès
> communautaires : 399 vs 510 (−22 %). Sitrep (18/10–07/11 vs 27/09–17/10) : 762 vs 660."*

Implied completeness ratio (a 21-day window observed at its end against the same window observed
21–42 days later):

```
(434/564) / (762/660) = 0.7695 / 1.1545 = 0.6665
```

against SE43's 0.6554 and SE42's 0.5934. **The death backfill improved again, but only 1.7 % this
time after 10.5 % last time — it is levelling off.**

The death profile is set so this run's value for the same statistic lands at **0.615, i.e. 7.7 %
slower than the external anchor**, holding last run's 7.3 % conservative offset to within half a
point. **The offset is held, not re-fitted, and the level moves with the anchor; nothing is fitted
to this run's own output.** It is retained because SE45's extraction window ends **7 November** and
therefore cannot see the Bas-Uélé *grève sèche*, the Tchomia strike or the 21 November Ituri combat.

**The death target is built from the case target rather than invented**: the per-horizon
deaths/cases completion ratios of the *previous* run's own fitted pair (0.870, 0.905, 0.960,
0.982, 0.991 — deaths slower early, catching up late) are applied to this run's case targets,
giving 0.206, 0.624, 0.845, 0.914, 0.946, and the parameters were fitted to those jointly with
the SE-slide statistic. **A flat ratio would have been wrong**: it would stop deaths ever catching
up, which the burial-and-swab queue plainly does.

### 7.5 The profiles

```python
DELAY = {
  "cases":  {"mean": 7.7, "cv": 0.74, "tail_w": 0.095, "tail_mean": 40.0, ...},
  "deaths": {"mean": 8.1, "cv": 0.73, "tail_w": 0.120, "tail_mean": 50.0, ...},
}
```

Cases 7.2 → 7.7 days, cv 0.62 → 0.74, tail weight 0.080 → 0.095, **tail mean 25 → 40**. The tail
is where most of the change lives, and it is what the observed completion curve demands: a
distribution that reaches 69 % at +1 week but only 88 % at +2 and 95.5 % at +4 has a long, thin
tail that a 25-day mean cannot produce. **The hub line list's max delay of 193 days and p95 of 19
days both support a tail this heavy.**

Deaths 8.2 → 8.1 days, cv 0.65 → 0.73, tail weight 0.090 → 0.120, tail mean 28 → 50. **The
case–death mean gap narrows to 0.4 days while the tail gap widens** — this run says deaths are not
much slower to arrive on average, but their stragglers straggle considerably longer, which is what
an unswabbed corpse and a 20 % refusal rate look like in a delay distribution.

`tail_w_sd` is raised on both metrics (0.030 → 0.035, 0.035 → 0.040) because the tail weight is
now the dominant lever and its evidence base is two to three onset weeks.

Resulting: cases F(7) 0.512, F(14) 0.817, F(21) 0.915, F(28) 0.946; deaths F(7) 0.474, F(14)
0.782, F(21) 0.888, F(28) 0.923.

### 7.6 The identities, and the published values

A delay distribution is drawn **per scenario** (60,000 of them) and all three quantities are
computed on that scenario, so

```
unreported_this_week = Σ_k late_report_+k + still_unreported_+4
still_unreported_+k  = unreported_this_week − Σ_{j≤k} late_report_+j
```

hold **exactly on every scenario** and only approximately for the published medians — which is
what the spec specifies. At every quantile level `still_unreported` is non-increasing in k and
≤ `unreported_this_week`; the validator checks both.

Medians:

| metric | u0 (h=0) | late +1 | late +2 | late +3 | late +4 | still +1 | still +2 | still +3 | still +4 |
|---|---|---|---|---|---|---|---|---|---|
| cases | **0.762** | 0.449 | 0.182 | 0.058 | 0.020 | **0.310** | 0.127 | 0.069 | 0.048 |
| deaths | **0.783** | 0.433 | 0.188 | 0.063 | 0.024 | **0.347** | 0.158 | 0.095 | 0.071 |

Median identity check: cases 0.449 + 0.182 + 0.058 + 0.020 + 0.048 = **0.757** against u0 =
**0.762**; deaths 0.433 + 0.188 + 0.063 + 0.024 + 0.071 = **0.779** against **0.783**. Both agree
to within 0.005, i.e. **approximately, exactly as the spec requires** — the identity is exact on
each of the 60,000 scenarios, and the small residual is the ordinary consequence of taking
quantiles of five separately-skewed functionals of the same draw.

### 7.7 Signals that could not be assessed

* **No DRC line list with onset dates is published by INSP itself**, so the hub's reconstruction
  is the only view of the delay.
* **No fitted death-to-report delay exists anywhere** for this outbreak, so the 0.4-day
  case–death offset and the death tail weight are this run's judgment on the observed burial queue.
* **No current laboratory backlog or turnaround figure exists in any source** — Ituri's "0
  pending" on 20 November is the only queue observation of any kind, and Nord-Ubangi's 16
  *reportés* the only contrary one.
* **The split between refusal (permanent loss, deliverable 4) and deferral (recoverable delay,
  here)** is still made from the burial tables' own wording, which does not separate refusal from
  failure.

---

## 8. Cross-deliverable reconciliation

### 8.1 Numbers ↔ Turning points

**Not a separate model.** Every one of the 200,000 paths that produces a Numbers quantile is
classified into exactly one regime, and the regime probabilities are the summed path weights.
The median is never classified on its own.

The two can be read side by side at +1:

| metric | continued band | predictive median | P(below band) | P(above band) |
|---|---|---|---|---|
| cases | 384 – 486 | 438 | 0.265 | 0.308 |
| deaths | 214 – 271 | 234 | 0.296 | 0.198 |

`P(below)` is essentially `peak_decline` (0.26 / 0.30) and `P(above)` is
`plateau + reacceleration` (0.02 + 0.29 = 0.31 / 0.00 + 0.20 = 0.20). **They agree to rounding,
because they are the same quantity computed two ways.**

### 8.2 Numbers ↔ Underreporting

**Numbers forecast *reported* counts.** Ascertainment enters them only through *changes* in
reporting over the window, not through its level.

> **This run assumes ascertainment is stable in level over the four-week horizon, with one
> explicit exception: a −1.5 % reporting drag in the +1 week (`SHADE_SURVEILLANCE = 0.985`).**
> That drag is a *level* effect on one week, not a trend, and it is not propagated to +2..+4 —
> because the strikes it represents are as likely to settle (producing a backlog rebound) as to
> persist.

The level of underreporting (deliverable 4) therefore does **not** enter the Numbers medians at
all. If it did, the +1 median would be ~1,080 cases, not 438.

**Keeping the reported death-to-case relationship consistent with the different ascertainment of
cases and deaths.** This is the link that binds the two deliverables, and it is the tightest
constraint in the run:

```
implied true CFR = reported CFR × (r_cases / r_deaths)
                 = 0.491 × (0.405 / 0.585) = 0.340
```

The Numbers model holds the *reported* ratio at `RATIO_0 = 0.5296`, between the four-week ratio
of totals (0.5154) and the anchor week's (0.5448). Deliverable 4 says cases are reported at
0.405 and deaths at 0.585 — **a ratio of 1.444, meaning deaths are 44 % better ascertained than
cases.** Those two statements are consistent *only* if the true CFR is 0.340.

**Against the published model's structural infection CFR of 0.518 (90 % 0.403–0.635), 0.340 is
below the 90 % band.** The gap narrowed from 0.074 to 0.063 this run (§6.3) and has narrowed five
runs running, but **it has not closed, and it is stated here rather than hidden.** It cannot be
closed without abandoning either the ~0.40 case reporting rate (which the model's own
symptom-onset ascertainment band supports) or the model's structural CFR.

Second check: this run's implied **29,042 true cases** against the model's cumulative infections
of 22,153–26,208 (30 % CrI) and 17,175–35,092 (90 %) — **above the 30 % band, inside the 90 %
band**. Directionally right, since infections ought to *exceed* symptomatic cases, so being above
the infection band is the one direction that is hard to justify; it is a second expression of the
same CFR tension.

### 8.3 Late reporting ↔ Underreporting

**The two partition missing reports**: deliverable 4 covers reports that *never* arrive,
deliverable 5 the delay among reports that *do*. The cohort denominator in deliverable 5 excludes
never-reported cases entirely.

The implied share of the cohort's **true** cases/deaths reported as confirmed by +k, assuming the
cohort's ascertainment matches the nowcast, is `reporting_rate × (1 − still_unreported_+k)`:

| metric | by week end | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| cases (r = 0.405) | 0.096 | 0.280 | 0.354 | 0.377 | **0.385** |
| deaths (r = 0.585) | 0.127 | 0.382 | 0.493 | 0.529 | **0.544** |

**Is that plausible?** Yes, and in the right way. Each series rises toward but does not reach its
nowcast reporting rate (0.385 → 0.405; 0.544 → 0.585), the residual being the 4.8 % / 7.1 % of the
cohort still in the pipeline after four weeks. The ordering — deaths always ahead of cases — is the
same ordering deliverable 4 asserts, and by a similar factor (0.544/0.385 = 1.41 against the
nowcast ratio 1.444). **The two deliverables are telling one story about who gets counted.**

The "by week end" figures are the striking ones: **less than 10 % of the true cases with onset in
the anchor week have been confirmed by the end of that week.** That is the combination of a 0.405
eventual reporting rate and a 23.8 % completion at week's end, and it is why a single recent week's
reported count is a weak signal about recent incidence.

### 8.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers** —
on the report-date basis a backfilled case enters on its entry date. The two must therefore assume
the same backlog arrival, and they do:

* **The anchor week's dip is read in light of the late-reporting estimate.** The last three days of
  the anchor week (43 and 39 cases at 5.7–6.2 % positivity) are *partly* a right-truncation
  artefact: those days' onsets are the least complete. On this run's profile only 23.8 % of the
  cohort is visible at week's end. **That is precisely why the central path is not pushed down to
  the 3-day run rate** (which would imply ~290/week) and why `G_LONG` is held rather than cut.
* **Conversely, the backlog those days represent arrives inside the +1 and +2 windows** — 45.2 %
  of the cohort during the week ending 27 November on the median profile. That inflow is already
  in the Numbers medians, because the model is fitted to and forecasts the *report-date* series,
  which has carried exactly this backlog every week of its history.
* **The strike evidence is split consistently between the two.** `SHADE_SURVEILLANCE = 0.985`
  takes 1.5 % off the +1 reported count as a transient suppression; the *recoverable* part of the
  same disruption is carried by the slowed delay profile (tail mean 25 → 40 days), not double-counted
  as a permanent shortfall. Only the Bas-Uélé unswabbed corpse — genuinely unrecoverable — is
  routed to deliverable 4.

### 8.5 Spillover ↔ the rest

**Same anchor, same hotspot read, same simulated paths.** Spillover is not computed from the
Numbers *medians*; each neighbour's weekly hazard is scaled by `(C_k/C_0)^0.75` on the **same
200,000 case paths**, so:

* the paths that deliverable 2 classifies as `reacceleration` (0.29–0.32 on cases) are exactly the
  paths on which every neighbour's hazard is highest;
* `ANY_NEIGHBOUR` is the path-fraction with ≥1 event, so the positive dependence induced by the
  shared national driver is carried automatically rather than assumed away.

**How the DRC trajectory near each border enters each neighbour** is set out neighbour by
neighbour in §5.4. The three largest moves all trace directly to §1.6:

* **Uganda +9.1 %** ← the Kasindi corridor going 33.1 % → 48.7 % of national cases, Beni +86;
* **South Sudan −8.5 %** ← Haut-Uélé slowing ~40 %, Watsa adding only 3 cases;
* **Rwanda +6.3 %** ← Nord-Kivu overtaking Ituri.

And the elasticity cut (0.80 → 0.75) is itself the Numbers↔Spillover link made explicit: **when
the border and the national total move in different directions, less of the national change should
be passed through to border exposure.** This week they moved in opposite directions, so it was cut.

---

## 9. Self-check

| check | result |
|---|---|
| Numbers — 16 rows, header exact | ✅ |
| Numbers — interval ordering lo90 ≤ … ≤ median ≤ … ≤ hi90, all rows | ✅ |
| Numbers — cumulative ≥ anchor, non-decreasing across horizons, every quantile | ✅ |
| Numbers — `+1` cumulative = anchor + `+1` new at **every** quantile | ✅ |
| Numbers — non-negative integers | ✅ |
| Turning points — 40 rows, header exact | ✅ |
| Turning points — `continued_trend + any_substantial_change = 1` (all 8 cells) | ✅ |
| Turning points — `any = plateau + peak_decline + reacceleration` | ✅ |
| Turning points — 2 dp, in [0,1], non-monotonicity across h allowed and present | ✅ |
| Spillover — 80 rows (9 neighbours + ANY) × 2 events × 4 horizons | ✅ |
| Spillover — non-decreasing in h; `local ≤ imported`; `max_i ≤ ANY ≤ min(1, Σ_i)` | ✅ |
| Underreporting — 6 rows; coherent monotone transforms; bounds swap sides | ✅ |
| Late reporting — 18 rows; identities hold per scenario; `still` non-increasing in k | ✅ |
| Shared-frame columns identical across all five CSVs | ✅ |
| `python3 reasoning/code/validate_2026_11_24.py` | **exit 0**, 160 rows |
| `python3 scripts/validate_forecasts.py` (all runs) | **exit 0** |

**Summary.** The Saturday 21 November SitRep was never published, so this run moves the whole
weekly grid to Saturday→Friday weeks, re-collects twelve weeks of history from individual Friday
SitReps, and anchors on **11,762 confirmed cases / 5,775 confirmed deaths at 20 November** with a
fully observed anchor week of **446 cases / 243 deaths**. The epidemic is a plateau that has just
begun to tilt: all three case trend windows are negative for the first time (−6.25 %, −2.54 %,
−0.67 %/wk) and positivity fell to 7.4 % over the last three days at a *higher* sample volume, but
deaths are still flat, Nord-Kivu has overtaken Ituri for the first time, the Uganda-facing Kasindi
corridor rebounded from 33 % to 49 % of national cases, and four separate reporting failures —
a hardened *grève sèche* in three Nord-Kivu zones, strikes at Tchomia and in Bas-Uélé, and combat
that trapped an Ituri response team from 21 November — make the tail of the week hard to read. The
+1 medians are therefore **438 cases and 234 deaths**, a shade below the anchor week, with
`continued_trend` at 0.43 on cases and 0.50 on deaths and `peak_decline` at 0.26 / 0.30. Spillover
stays low — `ANY_NEIGHBOUR` importation 0.122 → 0.399 across the four horizons, with Uganda raised
9 % on the corridor rebound but held back by its 19 November 21-day-quarantine advisory. The two
genuinely new external inputs this week are a **directly observed backfill curve** from the hub's
eight dated target-data versions, which slows the case delay profile materially, and the **Africa
CDC finding that only 11 % of confirmed cases came from existing contact lists**, which trims the
case reporting rate to 0.405.

**The five are mutually coherent**, and each link is demonstrated rather than asserted in §8:
Turning points are the Numbers distribution re-read path by path; Spillover is driven by the same
200,000 case paths through a stated elasticity; Numbers forecast *reported* counts under a stated
stable-ascertainment assumption with one documented one-week exception; Underreporting and Late
reporting partition the missing reports and their implied cumulative reporting shares
(0.385 cases / 0.544 deaths by +4) rise toward but do not reach the nowcast rates. **The one
remaining incoherence is disclosed, not hidden**: the implied true CFR of 0.340 sits below the
published model's 90 % structural band of 0.403–0.635. It has narrowed for five consecutive runs
and cannot be closed without abandoning one of two well-supported inputs.

---

## 10. Source list

Every current-outbreak figure used above, with URL and publication date. Everything was published
on or before the information cutoff of **2026-11-24**.

### 10.1 Primary — INSP / DRC Ministry of Health (the anchor series)

All under `https://insp.cd/`. Each PDF read with `pdftotext -layout`; each report identified by
the data date printed inside it.

| Report | Data date | Published | PDF |
|---|---|---|---|
| SitRep N°183 | 13/11/2026 | 14/11/2026 | `…/uploads/2026/11/SitRep_N183_13-11-2026_corrige-VF.pdf` |
| SitRep N°184 | 14/11/2026 | 15/11/2026 | `…/uploads/2026/11/SitRep_N184_14-11-2026_VF.pdf` |
| SitRep N°185 | 15/11/2026 | 16/11/2026 | `…/uploads/2026/11/SitRep_N185_15-11-2026_VF-2.pdf` |
| SitRep N°186 | 16/11/2026 | 17/11/2026 | `…/uploads/2026/11/SitRep_N186_16-11-2026_VF-1.pdf` |
| SitRep N°187 | 17/11/2026 | 18/11/2026 | `…/uploads/2026/11/SitRep_N187_17-11-2026_corrige_VF.pdf` |
| SitRep N°188 | 18/11/2026 | 19/11/2026 | `…/uploads/2026/11/SitRep_N188_18-11-2026_corrige_VF.pdf` |
| **SitRep N°190 (ANCHOR)** | **20/11/2026** | **21/11/2026** | `…/uploads/2026/11/SitRep_N190_20-11-2026_corrige_VF-1.pdf` |
| SitRep N°189 | 19/11/2026 | 20/11/2026 | `…/uploads/2026/11/SitRep_N189_19-11-2026_corrige_VF.pdf` |

Historical Fridays used to rebuild the weekly series (§1.3), each read from its own PDF:
N°106 `…/2026/08/SitRep_MVEBDB_106_28_08_2026.pdf` (28/08, pub. 29/08) ·
N°113 `…/2026/09/SitRep_MVEBDB_113_04_09_2026.pdf` (04/09, pub. 05/09) ·
N°120 `…/2026/09/SitRep_MVEBDB_120_11_09_2026.pdf` (11/09, pub. 12/09) ·
N°127 `…/2026/09/SitRep_MVEBDB_127_18_09_2026.pdf` (18/09, pub. 19/09) ·
N°134 `…/2026/09/SitRep_MVEBDB_134_25_09_2026.pdf` (25/09, pub. 26/09) ·
N°141 `…/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf` (02/10, pub. 03/10; masthead carries a 01/10 typo) ·
N°148 `…/2026/10/SitRep_MVEBDB_148_09_10_2026.pdf` (09/10, pub. 10/10) ·
N°155 `…/2026/10/SitRep_MVEBDB_155_16_10_2026.pdf` (16/10, pub. 17/10) ·
N°162 `…/2026/10/SITREP_MVEBDB_163_23_10_2026.pdf` (23/10, pub. 24/10; **filename says 163, masthead says N°162**) ·
N°169 `…/2026/10/final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf` (30/10, pub. 31/10; **the contaminated point, §1.3**) ·
N°176 `…/2026/11/SitRep_MVE_RDC_N176_06-11-2026_vf.pdf` (06/11, pub. 07/11).

**INSP weekly bulletin SE45** (8–14 Nov), uploaded 2026-11-21T10:37, CNC meeting of 18 Nov:
`https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE45_2026.pdf`,
post `https://insp.cd/semaine-epidemiologique-45-reunion-du-18-novembre-2026/` (published
2026-11-21). Used for the death-backfill statistic (§7.4) and to confirm the previous week.
**SE46 is not published.**

**Negative finding, re-verified 2026-11-24T00:20Z:** no SitRep N°191 or later exists
(`https://insp.cd/wp-json/wp/v2/media?search=191` → 0 hits; newest SitRep media
`SitRep_N190_…` uploaded 2026-11-22T09:31:35; newest site post of any kind 2026-11-23T10:18:37).

### 10.2 WHO

* **Disease Outbreak News DON630**, published **20 Nov 2026**, data as of 17 Nov —
  `https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON630`.
  11,613 / 5,678; 68 health zones, 48 with transmission in the past 21 days; 21-day provincial
  changes (Ituri 668 −13 %, Nord-Kivu 635 +8 %, Haut-Uélé 90, Tshopo 20 −47 %, Nord-Ubangi 4);
  Nord-Kivu 235 cases in the 7 days to 17 Nov, +40 %; 720 deaths since 28 Oct, 452 community
  (62.8 %); contact follow-up 81 % against a 95 % threshold; risk DRC very high, land neighbours
  high. *(Its per-province contact numerators/denominators are internally inconsistent and are
  not used.)*
* **WHO AFRO External Situation Report 27**, data to 15 Nov 2026 —
  `https://www.afro.who.int/countries/kenya/publication/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-uganda-weekly-external-situation`.
  Week 46 = 442 cases / 239 deaths; week 45 = 458/228; weeks 44–46 vs 41–43 cases −6.7 %, deaths
  −4.6 %; **community deaths 59 % (142/239), lowest since August**; Watsa named as the newest
  health zone.
* **WHO Director-General's opening remarks, third IHR Emergency Committee, 17 Nov 2026** —
  `https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-third-ihr-emergency-committee-meeting-on-bundibugyo-virus-disease-epidemic-in-the-democratic-republic-of-the-congo---17-november-2026`.
  "400 to 500 new cases are reported each week"; the Cantine-Aloya toll (66 killed incl. 3 health
  workers, >1,000 contacts lost to follow-up, 3 confirmed cases unaccounted for).
* **PHEIC maintained 18 Nov 2026** (per DON630 and actualite.cd, 19 Nov 2026). Updated temporary
  recommendations **not published by this cutoff**.
* **WHO DG Member State briefing, 11 Nov 2026** —
  `https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-member-state-briefing-on-ebola-outbreak-in-the-democratic-republic-of-the-congo---11-november-2026`.
* **Second IHR EC meeting report, 28 Aug 2026** (Q3 2026 BVD readiness scores, §5.2) —
  `https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report`.
* **Temporary recommendations, 24 Aug 2026** (nine neighbours classified "High") —
  `https://www.who.int/news/item/24-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-temporary-recommendations`.
* **WHO AFRO South Sudan, 12 Nov 2026** (76 alerts all negative; readiness 29 % → 72.5 %;
  importation estimate 67 % → 99 %; Nagero/Dungu detection) —
  `https://afro.who.int/countries/south-sudan/news/first-case-who-helps-south-sudan-prepare-ebola-bundibugyo-virus-disease`
  and `https://afro.who.int/countries/south-sudan/news/south-sudan-conducts-full-scale-simulation-exercise-test-bundibugyo-virus-disease-bvd-readiness`.
* **WHO AFRO cross-border consultation, Bangui, 14 Aug 2026** —
  `https://www.afro.who.int/news/central-african-republic-hosts-cross-border-consultation-risk-bundibugyo-virus-disease`.

### 10.3 Africa CDC, ECDC, US CDC, NICD, UN

* **Africa CDC, "The Bundibugyo Ebola Outbreak in Africa: Six-Month Situation and Response
  Report", published 20 Nov 2026**, data cut 8 Nov —
  `https://africacdc.org/download/the-bundibugyo-ebola-outbreak-in-africa-six-month-situation-and-response-report/`.
  10,990 / 5,354 DRC; "sustained plateau … about 460 to 480 confirmed cases a week since late
  September"; **only 11 % of confirmed cases (1,146 of 10,659, onset weeks 19–45) arose from
  existing contact lists**; 51 of 67 health zones with a case in the last 21 days.
* **Africa CDC DG Jean Kaseya, 15 Nov 2026** (outbreak "still not under control"; >80 % of cases
  outside contact lists; >65 % of deaths in the community; $1.3bn of $2.9bn pledged released) —
  `https://www.aljazeera.com/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control`.
* **ECDC event page 2026-EIP-00026**, update of **19 Nov 2026** (11,504 / 5,630 as of 16 Nov) —
  `https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-19`; update of
  **16 Nov 2026** (11,376 / 5,568) — `…/2026-11-16`; update of **12 Nov 2026** (Uganda screening
  and travel bans; Rwanda measures; South Sudan airport screening) — `…/2026-11-12`.
* **US CDC, "Ebola Outbreak: Current Situation"**, version of **23 Nov 2026** (11,762 / 5,775 as
  of 20 Nov; counting-rule caveat on probable and suspected cases) —
  `https://www.cdc.gov/ebola/situation-summary/index.html`.
* **US CDC Center for Forecasting and Outbreak Analytics scenario assessment, 2 Nov 2026**
  (unchanged since; Scenario C most likely, moderate confidence) —
  `https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html`.
* **NICD South Africa**, page updated **23 Nov 2026**.
* **UN News, 23 Nov 2026** — Ituri response team trapped >24 h in a maternity ward from 21 Nov;
  contact tracing and vaccination halted; Tedros on attacks increasing since late October; 87+
  verified attacks on health care in DRC since 1 January —
  `https://news.un.org/en/story/2026/11/1168858`.
* **UN News, 13 Nov 2026** — Cantine-Aloya (5 Nov) and Beni (6 Nov) attacks; Julien Harneis on
  ADF killings — `https://news.un.org/en/story/2026/11/1168797`.
* **UNICEF, 13 Nov 2026** — child toll as of 4 Nov (2,959 children confirmed, 1,737 child deaths,
  ~72 % of infected under-fives died, ~80 % of child deaths outside ETCs) —
  `https://www.unicef.org/press-releases/fast-facts-ebola-outbreak-toll-children-six-months-response-unicef`.
* **UNHCR Ebola Preparedness and Response Plan, June–November 2026** (>320,000 refugees across
  Ituri, Nord-Kivu, Sud-Kivu and Haut-Uélé; ~46,800 South Sudanese refugees in Ituri) —
  `https://www.unhcr.org/sites/default/files/2026-06/unhcr-ebola-preparedness-response-plan-june-november-2026.pdf`.

### 10.4 Models and modelling literature

* **BDBV Modeling Hub (InsightNet-US)** — `https://github.com/InsightNet-US/BDBV-Modeling-Hub`,
  HEAD `b0722b6` committed **2026-11-23T18:03-05:00**; round `reference_date` **2026-11-21**,
  13 member models. Dashboard (and the ensemble used):
  `https://insightnet-us.github.io/BDBV-Modeling-Hub-Dashboard/`, data generated
  **2026-11-23T06:24:43Z**. Target definition from `hub-config/tasks.json`; backfill curve from
  the eight dated versions of `target-data/time-series.csv` (`as_of` … 2026-11-22); delay
  distribution from `auxiliary-data/weekly-reporting-delays-by-province.csv` (`as_of`
  2026-11-22, n = 9,904); missing-onset counts from
  `auxiliary-data/daily-missing-symptom-by-report-date.csv`; imputation method from
  `auxiliary-data/imputation-details.md` (fitted to the line list as of 2026-10-17, not refitted
  since). **No official hub ensemble, no deaths target, and no team has ever submitted the
  configured `wk R_t` target.**
* **epiforecasts/BVDOutbreakSize** — releases
  `https://github.com/epiforecasts/BVDOutbreakSize/releases`; documentation
  `https://epiforecasts.io/BVDOutbreakSize/dev/` ("Data as of: 20 November 2026", site last
  updated 23 November 2026). Build **`results-3559`, released 2026-11-23T23:35Z, `as_of`
  2026-11-20**: R_T 0.961 (90 % CrI 0.694–1.301), P(R_t>1) = 0.422; weekly confirmed cases
  504/508/510/518 and deaths 232/228/224/225 for weeks ending 27 Nov, 4, 11, 18 Dec; DRC national
  reporting fraction 0.513–0.617 (30 %), 0.371–0.799 (90 %); median modelled symptom-onset
  ascertainment 0.362–0.426 (30 %), 0.269–0.551 (90 %); death ascertainment 0.878–0.914 (30 %),
  0.796–0.954 (90 %); cumulative infections 22,153–26,208 (30 %), 17,175–35,092 (90 %);
  structural infection CFR 0.518 (90 % 0.403–0.635), delay-corrected confirmed CFR 0.478
  (0.447–0.511); generation interval mean 14.23–14.96 d; onset-to-report 7-day share 0.542–0.558
  (30 %); convergence "passes with warnings", worst R-hat 1.02, lowest bulk ESS 94. Earlier cuts
  used for the R_t sequence in §2: `results-3515` (9 Nov), `results-3536` (16 Nov),
  `results-v3.2.0` / `results-3541` (18 Nov).
* **Lancet Infect Dis**, recalibrated stochastic cross-border spillover model (12-week
  importation probabilities Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %, Burundi 2.0 %) —
  `https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext`, with the
  linked commentary `…/PIIS1473-3099(26)00352-X/fulltext`. **Full text returned 403; figures are
  indirectly verified via the search index and the commentary.** Earlier SSRN version
  (79.9 / 37.5 / 3.0 / 0.4) — `https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6794410`.
* **Fanelli, Parino, … Colizza, "Importation risk and preparedness priorities across Africa in
  the 2026 Bundibugyo Ebola outbreak", medRxiv v2, posted 4 Sep 2026**, DOI
  10.64898/2026.07.21.26358330 —
  `https://www.medrxiv.org/content/10.64898/2026.07.21.26358330v2.full.pdf`.
* **Akilimali et al., NEJM 2026;395(6):610-612** (onset-to-sample mean 7.4 d, median 4.8 d,
  N = 129), online 24 June 2026 — cited for the delay lower bound.
* **ESCMID day-100 update**, *Clin Microbiol Infect*, published **20 Nov 2026**, doi
  10.1016/j.cmi.2026.10.042 — retrospective, analytical cut-off 22 Aug, no current estimates.
* **"Slow to see, slower to stop — Bundibugyo virus disease in 2026"**, *Lancet Microbe*,
  published **18 Nov 2026**, doi 10.1016/j.lanmic.2026.101593 — **full text not retrievable and
  no abstract indexed; no figure from it is used.**

### 10.5 Neighbour-country and operational sources

* **Uganda MoH advisory of 19 Nov 2026** (34 border districts; 21-day quarantine for returnees;
  day-scholar crossing ban; body-transport approval; event authorisation; hotel registers;
  Entebbe screening and locator forms), reported 20 Nov 2026 —
  `https://allafrica.com/stories/202611200457.html`. Earlier: 21-day quarantine introduced late
  Oct — `https://www.africanews.com/2026/10/26/ebola-uganda-introduces-21-day-quarantine-for-people-entering-from-drc/`
  (26 Oct 2026); border "remains closed" —
  `https://english.news.cn/20261022/217fea2300a34627ae418d404bebbbce/c.html` (22 Oct 2026);
  Mpondwe screening lapses — `https://nilepost.co.ug/health-2/380986/atwine-warns-border-officers-over-ebola-screening-lapses-at-mpondwe`;
  Kasese/Bundibugyo community surveillance, UNICEF Uganda 17 Nov 2026 —
  `https://www.unicef.org/uganda/stories/ugandas-border-communities-are-building-their-first-line-defence-against-ebola-virus`.
* **SSHAP/IDS MHRN Brief 1, September 2026**, DOI 10.19088/MHRN.2026.001 — South Sudan–DRC
  cross-border dynamics (Bunia–Aru–Kengezi Base ~1,000 people/day; Nabiapai market 200–500
  weekday / 800–1,000 weekend; ~90,000 South Sudanese refugees in DRC; 570,599 travellers
  screened to 19 July) —
  `https://www.socialscienceinaction.org/resources/key-considerations-cross-border-dynamics-between-south-sudan-and-drc-in-the-context-of-the-bundibugyo-ebola-outbreak/`.
* **CAR border screening at M'Poko Bac**, Africanews, **30 Oct 2026** ("We've not had any cases
  yet") — `https://www.africanews.com/2026/10/30/car-tightens-border-checks-tightened-as-dr-congos-ebola-cases-rise/`.
* **Rwanda MoH enhanced measures** — `https://www.moh.gov.rw/news-detail/notice-on-enhanced-ebola-prevention-measures`.
* **Burundi preparedness at Gatumba** — `https://breakingburundi.com/burundi-tightens-ebola-prevention-measures-at-border-with-drc/` (18 May 2026);
  IOM Multi-Country Sitrep 3 —
  `https://crisisresponse.iom.int/sites/g/files/tmzbdl1481/files/uploaded-files/Multi-Country-Ebola-Bundibugyo-Outbreak-Sit-Rep-3-26-May-2-Jun-2026.pdf`.
* **Tanzania Travel Advisory No. 18, 17 Oct 2026** —
  `http://www.xinhuanet.com/english/africa/20261018/4a9d0d0cecb3461287a952ee4f5ae0f1/c.html`.
* **Zambia border screening** — `https://kwachanews.com/writing/zambia-drc-ebola-border-screening-2026`;
  two suspected cases negative — `https://go.ifrc.org/emergencies/7970/details`.
* **Angola preparedness**, WHO AFRO **11 Jun 2026** —
  `https://www.afro.who.int/countries/angola/news/angola-strengthens-its-ebola-response-capacity`.
* **ECSA Health Community cross-border programme, 33 border crossings, 21 Aug 2026** —
  `https://www.thecitizen.co.tz/tanzania/news/national/ecsa-health-community-launches-ebola-preparedness-measures-along-drc-borders-5566406`.
* **The Nord-Kivu strike.** Start 12 Nov (radiomoto.net 12 Nov; actualite.cd 13 Nov);
  **resumed as a full *grève sèche* 16 Nov, meeting ended without agreement**, mediacongo.net,
  published **17 Nov 2026** —
  `https://www.mediacongo.net/article-actualite-169549_lutte_contre_ebola_reprise_de_la_greve_seche_des_prestataires_des_cte_et_services_pci_a_butembo_katwa_et_musienene.html`;
  Butembo civil-society warning — `https://fr.allafrica.com/stories/202611160242.html` (16 Nov 2026).
  **No report of resolution found through 24 Nov.**
* **MSF response and bed capacity** (key facts as of 28 Oct 2026, newest item 12 Nov 2026) —
  `https://www.doctorswithoutborders.org/latest/ebola-disease-outbreak-2026-how-msf-responding`;
  MSF on fund transparency and unpaid teams, actualite.cd, 14 Nov 2026.
* **CIDRAP six-month feature** (~22–23 Nov 2026) —
  `https://www.cidrap.umn.edu/ebola/ebola-dr-congo-6-months-rampant-spread-new-waves-violence`.
  **Note:** CIDRAP and Archyde report **11,793 / 5,779**, which exceeds INSP N°190 and could not
  be traced to a primary document. **Not used.**

### 10.6 Explicitly not available at this cutoff

SitRep N°191 and later · INSP weekly bulletin SE46 · WHO AFRO External Situation Report 28 ·
updated WHO IHR temporary recommendations following the 18 Nov PHEIC decision · any US CDC CFA
update since 2 Nov · any Q4 2026 WHO country readiness table · any Africa CDC weekly Epidemic
Intelligence Report for November 2026 · any serosurvey, capture–recapture study or treated-cohort
CFR for this outbreak · any national DRC laboratory count · any laboratory turnaround-time figure ·
confirmation of the Nord-Kivu strike's status on 23–24 Nov or of the planned Isiro strike from
21 Nov · any November 2026 Burundi, Tanzania, Angola or Republic of the Congo case/alert report.
