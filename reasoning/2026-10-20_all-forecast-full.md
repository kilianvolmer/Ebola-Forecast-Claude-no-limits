# BDBV 2026 DRC outbreak — forecast reasoning, sources and reconciliations

**`forecast_date` 2026-10-20 · `anchor_date` 2026-10-18 (end of epi week 42) · `country` DRC**

Thirteenth weekly run. Five deliverables, all at `forecasts/all/<category>/2026-10-20_full.csv`.
Every value is produced by the code in `reasoning/code/`:

| file | what it is |
|---|---|
| `reasoning/code/bdbv_model.py` | the Monte-Carlo engine and the five emitters (pure stdlib, unchanged) |
| `reasoning/code/run_2026_10_20.py` | every input and every judgment call, as a named parameter |
| `reasoning/code/validate_2026_10_20.py` | the specification's constraints, re-checked against the emitted CSVs |

```sh
python3 reasoning/code/run_2026_10_20.py        # rebuild the five CSVs
python3 reasoning/code/validate_2026_10_20.py   # re-check every constraint
```

`N_PATHS = 200000`, `SEED = 20261020`, no external dependencies, so every published number
is reproducible to the digit.

> **Format note.** This run emits the specification's **nineteen** quantile columns
> (`lo90 … lo10, median, hi10 … hi90`), as the four previous runs did. The nine runs from
> 2026-07-28 to 2026-09-22 emit five and are left exactly as published, so
> `scripts/validate_forecasts.py` still passes on them; this run is built and checked by the
> two scripts above instead.

---

## 0. Headline

**The anchor is fully observed for the first time in three runs, and what it shows is that the
decline this series kept forecasting has not happened. Weeks 40–42 are 487, 463, 486 — flat.
Last week's imputed 428 for week 41 was wrong by 7.6%; the observed figure is 463.**

Five things, each primary-sourced:

1. **Week 42 = 486 confirmed cases / 221 confirmed deaths**, from the cumulative chain
   9,066 (Sun 11 Oct) → 9,552 (Sun 18 Oct) and 4,381 → 4,602. **No day is imputed** — INSP
   published SitReps N°150–N°157 covering every reporting date in the window.
2. **Week 41 is corrected upward from the imputed 428 / 220 to the observed 463 / 233.** The
   2026-10-13 run had no Sunday SitRep and imputed the day at 53 cases / 32 deaths; the observed
   Sunday was **88 / 45**, the largest Sunday of the series on both metrics. WHO's Weekly External
   Situation Report 22 independently states the same Monday–Sunday death series — *"from 192
   during 21–27 September to 224 during 28 September–4 October and 233 during 5–11 October"*.
3. **Five weeks without a decline.** wk39+wk40 = 870 cases / 416 deaths → wk41+wk42 = **949 / 454**,
   **+9.1% on both metrics**. The four-week log-linear slope is **+0.066/week on cases and
   +0.046/week on deaths** — positive. The six- and eight-week slopes are −0.019/−0.027 and
   −0.027/−0.037. The three windows now disagree about the **sign**. WHO SitRep 22:
   *"National incidence remains high and fluctuating, with no sustained downward trajectory
   evident."*
4. **An eighth province, on the Central African Republic border.** INSP N°155 (16 Oct) records
   Nord-Ubangi's Wapinda health zone with 2 confirmed cases and 1 death, found through
   *"une série de décès suspects"* rather than contact tracing, in what ECDC describes as a mining
   area, ~700 km from the Ituri epicentre.
5. **The Kenya export has become an eight-case cluster, and three of the secondary cases are
   healthcare workers.** Kenya went 1 (6 Oct) → 8 confirmed, 1 death (18 Oct), **all inside the
   quarantined contact network**, with no community transmission. Kenya is not in the neighbour
   set, but the cluster is a direct measurement of P(local transmission | importation) in a
   well-prepared country.

Four things changed in how this run is built:

- **`G_NOW`, the current-regime estimator, switches to three nested log-linear windows (4, 6 and
  8 weeks)**, dropping last run's 3-step endpoint mean. On the old rule `G_NOW` would be
  **+0.042/week on cases**; on the new rule it is **+0.007**. The old rule would have asserted a
  4%/week expansion as "the current regime" on the strength of one low week five weeks ago.
- **`plateau` now prints 0.00 at every horizon for both metrics**, because when the current regime
  *is* a plateau, a flat outcome is continuation, not change. §3.3 derives this rather than
  excusing it.
- **Spillover: CAR is raised hard (0.0115 → 0.0165) and overtakes Rwanda**, on Nord-Ubangi; and
  **every `LOCAL_GIVEN_IMPORT` is raised ~0.06** on the Kenya measurement.
- **The case reporting rate falls (0.390 → 0.380) while the death reporting rate rises
  (0.640 → 0.650)** — the first run in which the two metrics move in opposite directions.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

All current-outbreak counts are taken from the **DRC national daily situation reports** published
by the **Institut National de Santé Publique (INSP)**, `insp.cd`, as the task requires, because
the forecasts are scored against that series. Each day is read from its own PDF with
`pdftotext -layout`; the PDF's own reporting date is used.

| Reporting date | SitRep | Published (media API, UTC) | URL | Cum. cases | Cum. deaths | Stated 24h (cases / deaths = community + CTE) | CFR | Samples | Positivity |
|---|---|---|---|---|---|---|---|---|---|
| Sat 10 Oct | N°149 | 2026-10-11 22:55 | [`…_149_10_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf) | 8,978 | 4,336 | +64 / +21 (13 + 8) | 48.3% | 445 | 14.3% |
| **Sun 11 Oct** | **N°150** | 2026-10-14 08:13 | [`…_150_11_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_150_11_10_2026.pdf) | **9,066** | **4,381** | **+88** / +45 (37 + 8) | 48.3% | 423 | 20.8% |
| Mon 12 Oct | N°151 | 2026-10-14 08:16 | [`…_151_12_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_151_12_10_2026.pdf) | 9,144 | 4,410 | +79 / +29 (18 + 11) | 48.2% | 419 | 18.9% |
| Tue 13 Oct | N°152 | 2026-10-15 16:38 | [`…_152_13_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_152_13_10_2026.pdf) | 9,212 | 4,441 | +68 / +31 (20 + 11) | 48.2% | 394 | 17.3% |
| Wed 14 Oct | N°153 | 2026-10-16 06:50 | [`…_153_14_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_153_14_10_2026.pdf) | 9,277 | 4,478 | +65 / +37 (22 + 15) | 48.3% | 506 | 12.8% |
| Thu 15 Oct | N°154 | 2026-10-17 10:53 | [`…_154_15_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_154_15_10_2026.pdf) | 9,348 | 4,510 | +71 / +32 (18 + 14) | 48.2% | 462 | 15.4% |
| Fri 16 Oct | N°155 | 2026-10-18 08:21 | [`…_155_16_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_155_16_10_2026.pdf) | 9,415 | 4,536 | +67 / +26 (18 + 8) | 48.2% | *not stated* (455 by sum) | *not stated* (14.7% implied) |
| Sat 17 Oct | N°156 | 2026-10-19 08:58 | [`…_156_17_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_156_17_10_2026.pdf) | 9,455 | 4,561 | +40 / +25 (9 + 16) | 48.2% | 411 | 9.7% |
| **Sun 18 Oct** | **N°157** | 2026-10-19 20:11 | [`…_157_18_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_157_18_10_2026.pdf) | **9,552** | **4,602** | **+97** / +41 (30 + 11) | 48.2% | 500 | 19.4% |

All files retrieved 2026-10-20. Publication lag runs **1–2 days**, which is why the Sunday report
that the last run could not find (N°150) appeared on 14 October.

**Audit, nine consecutive daily transitions.**

- **Deaths: perfect on all nine.** The change in the national cumulative equals that SitRep's own
  stated (community + CTE) count every single day.
- **Cases: one break, and it is an internal inconsistency rather than a revision.** N°150's
  Tableau 1 and headline box print **9,065** (Haut-Uélé 382) while its Tableau 2 and narrative
  print **9,066** (Haut-Uélé 383): *"Depuis le début de l'épidémie, la RDC cumule 9066 cas
  confirmés et 4 381 décès, soit une létalité de 48,3 %."* Since 8,978 + 88 = **9,066**, the
  narrative figure is the arithmetically correct one. **WHO SitRep 22 also carries 9,066.** This
  run uses 9,066.
- There remains a genuine **−1 retrospective revision in the Ituri cumulative** between N°150 and
  N°151 (6,695 → 6,734 = +39 against a stated 40). That is why the week-42 sum of stated 24-hour
  counts is **487** while the cumulative difference is **486**. The cumulative basis is used
  throughout; the discrepancy is one case, or 0.2%.
- **The province table sums exactly to the national cumulative on all nine days**, for both
  metrics (e.g. N°157: 6,960+2,084+415+73+3+13+2+2 = 9,552).
- **Lab arithmetic:** provincial sample counts sum exactly to the stated national total in every
  report that states one, and provincial positives sum exactly to the stated national new
  confirmed count.

**SitRep N°158 (reporting date 19 Oct) is not published as of 2026-10-20.** Verified three ways:
the media REST API's newest asset of any kind is N°157 at `2026-10-19T20:11:11` across three pages
of 100; direct probes of `SitRep_MVEBDB_158_19_10_2026.pdf` and the irregular variant
`SitRep_MVE_158_2026.pdf` under both the `/2026/09/` and `/2026/10/` upload paths return
**HTTP 404**; and the site was demonstrably publishing on 19 October (the SE40 deck at 08:04,
N°156 at 08:58, N°157 at 20:11). **Nothing in this run depends on it** — week 42 ends on
18 October.

### 1.2 The correction to week 41 — last run's imputation was wrong, and in the direction that matters

The 2026-10-13 run had no SitRep for Sunday 11 October and imputed it from the five-week
day-of-week ratio (`SUNDAY_COMPLETION_CASES = 1.14149`, sd 0.0183).

| | 2026-10-13 run (imputed) | observed | error |
|---|---|---|---|
| week 41 cases | 428 | **463** | −7.6% |
| week 41 deaths | 220 | **233** | −5.6% |
| anchor cases @ 11 Oct | 9,031 | **9,066** | −35 |
| anchor deaths @ 11 Oct | 4,368 | **4,381** | −13 |
| the imputed Sunday itself | 53 / 32 | **88 / 45** | −40% / −29% |

The imputation failed because the observed Sunday was an outlier: 88 cases is the largest Sunday
in the series (previous five: 82, 58, 61, 49, 59) and 45 deaths the largest (51, 35, 33, 23, 34
— only September's 51 is higher). A ±1 sd move in the ratio spanned 421–435 cases; the realised
week was 463, **1.9 sd above** the imputation. That is the second consecutive run in which a
weekend imputation understated the week, and both times the missing day turned out to be unusually
large.

**The consequence is that last run's entire headline reverses.** It led with *"Week 41 fell 12%"*
and a positivity-based decline call. On the observed data week 41 fell **4.9%**, not 12%, and week
42 then rose **5.0%** back to the week-40 level. The lesson carried into §2: **this series is flat
and oscillating, and every run that has extrapolated a single step has missed.**

### 1.3 No imputation this run

Every reporting date from Monday 12 October to Sunday 18 October has its own published SitRep. The
anchor and the anchor week are read directly from the cumulative chain:

```
WK42_CASES  = 9,552 − 9,066 = 486
WK42_DEATHS = 4,602 − 4,381 = 221
ANCHOR      = 9,552 confirmed cases / 4,602 confirmed deaths at Sun 18 Oct 2026
```

Implied CFR **48.18%**, exactly the 48.2% INSP printed on 18 October. DRC reports **zero probable
cases and zero probable deaths** nationally, and US CDC (19 Oct) records that *"Suspected cases and
suspected deaths in DRC have been temporarily excluded from the count"* pending investigation and
data standardisation — so confirmed = total on the published basis, and suspected cases are
excluded from the headline totals.

### 1.4 The weekly series

De-contaminated weekly-new confirmed, **Monday–Sunday**, report-date basis:

| wk34 | wk35 | wk36 | wk37 | wk38 | wk39 | wk40 | wk41 | wk42 |
|---|---|---|---|---|---|---|---|---|
| 563 / 302 | 516 / 270 | 586 / 276 | 572 / 284 | 475 / 222 | 383 / 192 | 487 / 224 | **463 / 233** | **486 / 221** |

(wk33 = 640 / 364 opens the eight- and nine-week windows.)

Case log-steps: −0.128, −0.087, +0.127, −0.024, −0.186, −0.215, **+0.240, −0.051, +0.049**.
Death log-steps: −0.187, −0.112, +0.022, +0.029, −0.246, −0.145, **+0.154, +0.039, −0.053**.

Weeks 33–35 are carried forward from earlier runs and **could not be re-verified** — SitReps
N°094–N°100 are no longer served by `insp.cd` — and nothing in this run depends on them beyond the
8- and 9-week trend slopes, which are the only places they enter.

**Nested log-linear slopes, the central quantitative object of this run:**

| window | cases | (se) | deaths | (se) |
|---|---|---|---|---|
| 4 weeks (wk39–42) | **+0.06640** | 0.0410 | **+0.04614** | 0.0328 |
| 6 weeks (wk37–42) | −0.01861 | 0.0331 | −0.02728 | 0.0310 |
| 8 weeks (wk35–42) | −0.02732 | 0.0191 | −0.03697 | 0.0169 |
| 9 weeks (wk34–42) | −0.02808 | 0.0148 | −0.04167 | 0.0134 |

**Two-week pairing, which cancels the oscillation:** wk39+wk40 = 870 / 416 → wk41+wk42 = **949 /
454**, +9.1% on both. There is no four- or five-week window in which this epidemic has declined.

> **A note on week conventions, because three exist.** This run's weeks are **Monday–Sunday**,
> because the task defines `new` at +2..+4 as the increase over the 7 days ending `horizon_date`
> and the anchor is a Sunday. INSP's own epi weeks run **Sunday–Saturday**: its SE40 deck covers
> *"04 au 10 octobre"* and reports 434 cases / 222 deaths for that span, against this run's 487 /
> 224 for Mon 28 Sep–Sun 4 Oct. WHO's weekly external situation report uses **Monday–Sunday** and
> its death figures (192, 224, 233) match this series exactly. No conversion is attempted; the
> Monday–Sunday series is used throughout and the others are quoted only as cross-checks.

### 1.5 Provincial decomposition (Monday–Sunday, imputation-free)

From the per-province cumulative tables in N°150 and N°157:

| Province | wk41 new | wk42 new | ratio | cum. cases / deaths @ 18 Oct | CFR |
|---|---|---|---|---|---|
| Ituri | 245 | **265** | ×1.082 | 6,960 / 3,217 | 46.2% |
| Nord-Kivu | 182 | **173** | ×0.951 | 2,084 / 1,176 | **56.4%** |
| Haut-Uélé | 24 | **32** | ×1.333 | 415 / 177 | 42.7% |
| Tshopo | 9 | **14** | ×1.556 | 73 / 25 | 34.2% |
| Bas-Uélé | 3 | 0 | — | 13 / 4 | 30.8% |
| Sud-Kivu | 0 | 0 | — | 3 / 1 | 33.3% |
| Sud-Ubangi | 0 | 0 | — | 2 / 1 | 50.0% |
| **Nord-Ubangi** | — | **2** | **NEW** | **2 / 1** | 50.0% |
| total | 463 | **486** | ×1.050 | 9,552 / 4,602 | 48.2% |

Three readings matter downstream:

- **Ituri, 72.9% of the epidemic, stopped falling.** It fell ×0.771 last week and rose ×1.082 this
  week. WHO SitRep 22's 21-day health-zone comparison records *"The most pronounced increase
  occurred in Mandima, Ituri (23 to 199 cases; +765.2%), while substantial increases were also
  observed in Mambasa and several health zones in Nord-Kivu, particularly Beni, Mabalako and
  Oicha."*
- **Nord-Kivu is the engine even though its weekly total dipped.** On 18 October — the largest day
  of the week at 97 confirmed — **Nord-Kivu supplied 48 and Ituri 42**. MSF, via Al Jazeera
  (11 Oct), puts Nord-Kivu at *"around 40% of new national confirmed cases, up from 24% at
  end-August"*. Its CFR of 56.4% is ten points above Ituri's.
- **The periphery grew faster than the core.** Haut-Uélé ×1.333 (Isiro and Pawa both reporting on
  18 Oct), Tshopo ×1.556, and a new province. Ituri's share of cumulative cases has fallen 76.9%
  (20 Sep) → 75.0% (4 Oct) → 73.8% (11 Oct) → **72.9%** (18 Oct).

**Health zones:** 64 (6 Oct) → 65 (11 Oct, Dakwa in Bas-Uélé) → **66 of 178 (37.1%)** from
16 October, when the denominator changed with the eighth province. Health areas 246 of 3,104
(7.9%), unchanged all nine days. WHO SitRep 22: **50 of 65 health zones reported ≥1 new confirmed
case in the last 21 days; incidence rose in 23, fell in 26, unchanged in 1.**

### 1.6 The eighth province

INSP N°155 (16 Oct), FAITS SAILLANTS: *"une nouvelle province a été touchée, notamment celle Nord
Ubangi à travers la zone de santé de (ZS de Wapinda)"*, and in the summary box: *"Il s'agit de
deux sujets âgés d'une vingtaine d'années, de sexe masculins résident dans la zone de santé de
Wapinda limitrophe de la province de Bas Uélé."* Two confirmed cases, one death.

Three features make it matter more than two cases normally would, and all three feed §4:

1. It was found through **a cluster of suspect deaths**, not through contact tracing — Africanews
   (16 Oct): *"a series of suspect deaths had recently occurred in the Wapinda health area, near
   the border with Bas-Uele."* The chain behind it is unobserved.
2. **ECDC records it in a mining area** (CDTR week 42, 16 Oct) — a mobile, cross-border workforce.
3. **Nord-Ubangi borders the Central African Republic** across the Ubangi river, and Wapinda is
   ~700 km from the Ituri epicentre, which means the virus travelled that distance undetected.

Reuters and Bloomberg reported the cluster on 15 October, a day before the official announcement.

### 1.7 Laboratory volume and positivity — the decisive test from last run, re-run

National, **Monday–Sunday**, from the SitReps' own *échantillons analysés* and confirmed counts:

| week | confirmed | samples | samples/day | positivity |
|---|---|---|---|---|
| wk41 | 463 | 2,916 | 416.6 | **15.88%** |
| wk42 | 487 | 3,147 | 449.6 | **15.48%** |

The 2026-10-13 run led with positivity falling 18.2% → 15.0% on rising volume and called that
*"the cleanest decline signal this series has had"*. On the completed weeks it is **−0.4 points on
+7.9% volume** — essentially flat — and the reported counts rose. The within-week swing is violent:
**9.7% on 17 October (40 cases on 411 samples) and 19.4% on 18 October (97 on 500)**.

**Testing is not the binding constraint anywhere.** WHO SitRep 22: *"Diagnostic capacity remains
substantially expanded and decentralized, from two laboratories at the onset of the outbreak to
26 active laboratories"* — 10 open RT-PCR, 16 RadiOne near-point-of-care — *"with a combined
reported testing capacity of more than 4700 samples per day"*, against the ~450/day actually run.
A new laboratory opened at Buta (Bas-Uélé). So neither the week-41 nor the week-42 count is a
throughput artefact in either direction; the constraint is sample **collection and referral**.

By province for week 42, computed from the daily provincial lines in N°151–N°157: **Ituri 266
positives on 1,459 samples = 18.2%**, **Nord-Kivu 173 on 1,313 = 13.2%**. The week-41 provincial
comparison is **not** reproduced here, because this run re-extracted only N°149–N°157 and the
Monday–Saturday week-41 provincial sample counts would have to be carried forward from the previous
run's rounded daily rates. What is directly observable is the Nord-Kivu daily positivity series for
11–18 October — **21.2, 19.1, 15.9, 13.0, 17.8, 5.9, 4.9, 19.4** — which is not a trend so much as
noise on a denominator of 128–247 samples a day.

### 1.8 Surveillance process indicators — these deteriorated

Daily national contact follow-up rate:

| | Mon | Tue | Wed | Thu | Fri | Sat | Sun | mean |
|---|---|---|---|---|---|---|---|---|
| wk41 | 80.4 | 82.0 | 80.0 | 83.5 | 83.1 | 81.0 | 79.5 | **81.4** |
| wk42 | 77.6 | 81.8 | 78.0 | 79.2 | 79.1 | 80.0 | **76.9** | **78.9** |

INSP N°157 (18 Oct): *"Parmi les 32 744 contacts à suivre dans les sept provinces ayant transmis
leurs données, 25 164 ont été vus au cours des dernières 24 heures, soit un taux de suivi de
76,9 %, en baisse par rapport à la veille (80,0 %) et inférieur au seuil requis de 95,0 %… Le
suivi reste particulièrement faible en Ituri (69,9 %), notamment à Bunia (26,0 % ; 936/3 599), et
au Nord-Kivu (78,6 %)."* **Bunia, the Ituri capital with 3,599 listed contacts, is following one
contact in four**, on three consecutive days (24.9%, 27.7%, 26.0%).

Referral is worse. WHO SitRep 22, for 5–11 Oct: 18,472 alerts (2,639/day, **+8.6%**), verification
improved 92.5% → **99.2%**, 2,861 validated as suspected cases, but **only 1,410 (48.9%) isolated
and transferred within 24 hours, down from 52.4%** — *"isolation and referral remain the principal
weakness in the alert-management cascade."* INSP N°157 records 232 of 474 (49.6%) transferred.

Africa CDC (6 Oct): in DRC *"more than 70% of new cases are being detected in the community among
people not previously listed as contacts."*

### 1.9 Ascertainment-quality indicators — one improved sharply, the rest did not

**Community share of confirmed deaths**, from the daily (community + CTE) splits:

| week | community | CTE | share |
|---|---|---|---|
| wk41 | 157 | 76 | **67.4%** |
| wk42 | 135 | 86 | **61.1%** |

**WHO SitRep 22 independently states 67.4% for the same week** (*"increasing slightly from 67.0%
to 67.4%"*) — an exact match to the figure computed here from the daily splits, which is a
digit-level validation of the extraction. The fall to 61.1% is the largest one-week improvement
in this share in the series.

Against it, the burial pipeline itself deteriorated. INSP N°157: Ituri completed **44 safe burials
from 76 alerts (57.9%)**, with *"21 EDS ont échoué et 16 corps sur 67 (23,9 %) n'ont pas pu être
swabés"*; **Nord-Kivu deferred 40 burials** to the next day and decontaminated **5 of 16 households
(18.5%), none given IPC kits**. On 14 October at Bafwasende (Tshopo), *"le corps d'une patiente a
été arraché de force à l'équipe EDS de la Croix-Rouge"* (N°154).

Other indicators that did not improve:

- **IPC.** WHO SitRep 22: *"In Nord-Kivu, four IPC scorecard assessments… produced a mean score of
  only 30.8%, with none achieving the ≥80% standard. In Tshopo, only two of 104 assessed healthcare
  facilities (1.9%) had an IPC score above 80%."* Ituri opened **8 of 22 IPC rings (36.4%)**.
- **Case management is saturated where the transmission is.** N°157: Nord-Kivu 450 hospitalised,
  overall occupancy 87.6%, *"les lits des suspects sont saturés à 93,8 % (180/192), 20,2 % des
  patients hospitalisés (91/450) sont pris en charge hors CTE/CT et la complétude des données
  n'est que de 71 %"*. Ituri 429 hospitalised, 41% occupancy, **59 critically ill**.
- **Health-service use is collapsing.** N°157 on Ganga general hospital (Bas-Uélé): utilisation
  fell from **29.5% in June to 20.3% in September against a 60% norm**, *"traduisant une faible
  fréquentation ou un recours tardif aux soins."*
- **Insecurity is blocking work.** N°157: *"les équipes de décontamination ont été agressées dans
  les AS de Butsili et de Butanuka (ZS de Beni)"*; in Tshopo *"les menaces contre les équipes
  empêchent les investigations autour des cas 65 à 70 à Bafwasende"*, with seven patients lost to
  follow-up including *"un motard confirmé qui erre dans la communauté"*. The Butuhe point of
  control has been closed since 26 September, Avakubi is non-functional for insecurity, and the
  PK12 Isiro providers are on strike for non-payment.

**What improved.** Vaccination restarted in Ituri on 12 October after the supply suspension
(5,900 Ervebo doses received; cumulative 1,260 by 16 Oct) and **launched in Nord-Kivu on
16 October** at HGR Beni (322 of a 7,105 target by 18 Oct, 4.5%). Haut-Uélé reached 589. WHO's
**Tumaini** Phase 3 trial was said on 14 October to be starting *"before the end of this month"*.
**None of this can plausibly move reported incidence inside four weeks**: Ervebo is rVSV-ZEBOV, a
*Zaire* ebolavirus vaccine used off-label, SAGE concluded on 19 August that *"available evidence
was insufficient to support programmatic use for BVD and that efficacy against BVD in humans
remains unknown"*, and ~1,582 people vaccinated against 486 confirmed cases in a week is not yet
an epidemiological intervention.

### 1.10 What the agencies say

- **WHO Weekly External Situation Report 22** (data to 11 Oct, published 14 Oct):
  *"National incidence remains high and fluctuating, with no sustained downward trajectory evident.
  Following rapid expansion through July and August, the epidemic has entered a more heterogeneous
  phase characterized by repeated declines and rebounds… The overall trend suggest a shifting and
  geographically fragmented epidemic than sustained contraction."* And on deaths: *"The sustained
  increase in deaths over the past two weeks, particularly the persistently high proportion
  occurring in the community, remains a key concern."*
- Its 21-day comparison (21 Sep–11 Oct vs 31 Aug–20 Sep) is **−18.4%** nationally (1,333 vs 1,633),
  −19.7% in Ituri, −17.5% in Nord-Kivu, −19.1% in Haut-Uélé — **but deaths rose in Haut-Uélé
  (+9.7%) and Tshopo (+60%)**. The 21-day window ends a week before this anchor.
- **MSF** (15 Oct): *"The outbreak is not shrinking — it is moving"*, and *"is facing its largest
  and fastest-spreading Ebola outbreak ever recorded"*.
- **WHO risk assessment unchanged** from 14 August: **very high in DRC, high for countries sharing
  land borders with DRC, low for the rest of the African region and globally** (restated in
  DON619, 8 Oct).
- **Not published as of the cutoff**, each verified: WHO AFRO Weekly Bulletin weeks 41 and 42 (the
  index's most recent edition is week 40); WHO Weekly External Situation Report 23; any DON after
  DON619; Africa CDC's weekly Epidemic Intelligence Report for weeks 41–42 (the most recent indexed
  situational report is Executive Brief 132, data to 2 Oct); INSP's SE41 and SE42 weekly bulletins
  (SE40, uploaded 2026-10-19, is the latest).

**One source conflict, resolved in favour of the national series.** OCHA's week-41 infographic
*"à la date du 12 octobre 2026"* gives **8,914 cases / 4,315 deaths** against INSP's **9,144 /
4,410** for the same date, and footnotes *"Les variations observées intègrent des harmonisations
rétrospectives"*. ECDC's CDTR week 42 adds that *"Data reported by DRC on confirmed cases and
deaths are under continuous review and harmonisation"*. The task directs the national MoH series,
and OCHA's figure is an occurrence-basis harmonisation of a report-date series — which is exactly
the quantity deliverable 5 estimates (§6.1). Health-zone denominators also differ: **140** (OCHA),
**167** (ECDC/AFRO), **178** (INSP from 16 Oct).

### 1.11 The published real-time model — same data cut, and now scorable

The **epiforecasts BVDOutbreakSize** project (github.com/epiforecasts/BVDOutbreakSize; Abbott,
Sherratt, Brand, Funk; LSHTM) publishes a build on every push. The latest on or before the cutoff
is **`results-3086`**, commit `924c0aa`, published **2026-10-16 17:59**.

**Its data cut is still 10 October** — the same cut as the `results-3020` build the last run used.
The three intervening releases are code and documentation rebuilds on the same data. **It therefore
carries no information this run's anchor does not already contain.**

What it does carry is a forecast for a week that is now observed:

| quantity | model (cut 10 Oct) | observed 10→17 Oct | ratio |
|---|---|---|---|
| new confirmed cases, week to 17 Oct | **612** (90% CrI 421–864) | **477** (9,455 − 8,978) | 0.78 |
| new confirmed deaths, week to 17 Oct | **257** (90% 196–333) | **225** (4,561 − 4,336) | 0.88 |

Both overshot, in the direction its own published skill metrics predict: relative CRPS against a
persistence baseline of **5.47 cross-release** (90% coverage 0.87, bias **+0.38**, n = 127) and
**2.41 frozen** (coverage 0.76, bias **+0.30**, n = 292) on the confirmed-case stream — values
above 1 are worse than persistence. Its fitted cumulative confirmed at the cut is **9,130–10,238
at 90%** against an observed **8,978**, i.e. **the observation lies below its own 90% lower bound**.
Its fit diagnostics are "passes with warnings": worst R-hat 1.041, lowest bulk ESS **43** against a
threshold of 100.

It keeps a seat in the blend at weight **0.07** (cut from 0.10) because it is the only independent
real-time model on this outbreak and because **it agrees in sign with this run's central finding**:
R_T = **1.12** (90% CrI 0.83–1.52), P(R_T > 1) = **0.78** from its released draws, latest growth
rate ≈ **+0.009/day** with a doubling-time interval spanning infinity. Being wrong about the level
is not being wrong about the direction.

Other quantities used below: DRC reporting fraction `p_drc` **0.559** (90% 0.372–0.824); median
modelled ascertainment of the onset stream **≈0.37** (30% CrI 0.340–0.402, 90% 0.251–0.527);
cumulative infections **19,864** (90% 14,028–29,258); cumulative onsets **18,881**; structural CFR
**48.9%** (90% 38.6–60.0%); delay-corrected confirmed CFR **46.5%** (90% 42.7–50.6%); share of
eventual reports within 7 days **0.526–0.542 at 30% CrI, 0.501–0.565 at 90%**;
`ONSET_REPORT_MAX_DELAY = 28` days.

---

## 2. Deliverable 1 — Numbers

### 2.1 The model

Weekly-new reported confirmed **cases**, in logs, for horizon *k* = 1..4:

```
g_k     = G_LONG + (d − G_LONG)·PHI^(k−1)        persistent drift, mean-reverting
d       ~ Normal(MU_DRIFT, TAU_DRIFT)             path-level regime
log L_k = log L_{k−1} + g_k + η_k,  η ~ N(0, SIGMA_LEVEL)
C_k     ~ NegBin(mean = L_k, size = NB_SIZE_CASES)
```

**Deaths** are tied to cases through the *reported* death-to-case ratio rather than modelled
independently, so the reported CFR stays inside its historical band by construction:

```
R       ~ LogNormal(log RATIO_0, RATIO_SD), clipped to [0.30, 0.70]
base_k  = LAG_W·L_{k−1} + (1 − LAG_W)·L_k
D_k     ~ NegBin(mean = R·r_k·base_k, size = NB_SIZE_DEATHS),  r_k = weekly wobble
```

`C_0 / D_0` are the **observed** anchor-week counts (486 / 221), not simulated. Cumulative rows are
`anchor + Σ new` **on every path**, so `cumulative = anchor + Σ new` holds pathwise and the `+1`
cumulative equals `anchor + +1 new` at every quantile; at +2..+4 the quantiles do not add, which is
why e.g. the `+4` cumulative `lo90` (10,636) is far above `anchor + Σ lo90(new)` (9,552 + 1,035 =
10,587).

### 2.2 The central path

Six candidates for week 43, blended in logs:

| candidate | value | weight | why |
|---|---|---|---|
| no change | 486 | 0.30 | the anchor week, fully observed |
| continuation of the last step (×1.0497) | 510 | 0.10 | low weight: this series' steps alternate |
| reversion to the 4-week mean level | 455 | 0.18 | mean(383, 487, 463, 486) |
| reversion to the 3-week mean level | 479 | 0.10 | mean(487, 463, 486) — **new this run** |
| 8-week log-linear trend at wk43 | 435 | 0.25 | the tightest fit in the series (se 0.0191) |
| the published model's own next week | 611 | 0.07 | §1.11 |

```
exp(0.30·ln486 + 0.10·ln510.1 + 0.18·ln454.75 + 0.10·ln478.67
    + 0.25·ln435.3 + 0.07·ln611) = 476.3
× SHADE_CONTROL_MEASURES 0.985 × SHADE_NORDKIVU 1.010 = 473.9
MU_DRIFT = ln(473.9 / 486) = −0.02533
```

**The 3-week mean is new as a candidate, and it is the one the data now most directly supports.**
Weeks 40–42 are 487, 463, 486 — a mean of 478.7 with a total spread of 5%. When three consecutive
weeks sit that close together, the *level* is the best-measured object in the series, and a
candidate set without it would be systematically pulled away from it by the trend candidate.

**The two shades.**

- `SHADE_CONTROL_MEASURES = 0.985` (**down**). Nord-Kivu's provincial government banned entry of
  travellers from Ituri for seven days from **Monday 19 October**, capped transport loads,
  suspended mass gatherings and capped burials at 20 relatives (Reporter.cd, 19 Oct); a **"Stop
  Ebola Day"** on 19 October closed schools, markets, shops and petrol stations in Beni, Butembo,
  Oicha, Lubero-centre and **Kasindi-Lubiriha** (Rio Times, 19 Oct). Both fall inside the week
  ending 25 October, in the province supplying ~40% of new confirmed cases. The effect on
  *transmission* is beyond this horizon; the effect on *reported counts* is a one-day suppression
  of sample collection, alert notification and referral. 40% of cases × 1/7 of the week × a ~60%
  one-day reduction ≈ 3.4% of the national week; **1.5% is taken**, because queues partly catch up
  the next day.
- `SHADE_NORDKIVU = 1.010` (**up**). Nord-Kivu supplied 48 of 97 cases on 18 October, sits at ~40%
  of national new cases against 24% at end-August, and WHO names Beni, Mabalako and Oicha among the
  health zones with substantial 21-day increases. Its bed occupancy is 87.6% with suspect beds at
  93.8% and 20.2% of patients managed outside a treatment centre — the configuration that precedes
  onward transmission rather than follows it.

**`G_LONG` is raised from −0.040 to −0.030.** The 8- and 9-week slopes average −0.0277 and the
4-week slope is positive; last run's −0.040 was already a softening of a then-measured −0.0456, and
on this week's data even −0.030 asserts more decline than any window shorter than six weeks
supports. It is not set to zero because the 8- and 9-week fits are the two tightest in the series,
because WHO's 21-day comparison is −18.4%, and because control measures, the vaccination restart
and the Tumaini trial all act in the same direction beyond the near horizon. −0.030/week is a
halving time of **23.1 weeks**.

Central weekly factors 0.9750, 0.9738, 0.9730, 0.9724 → central weekly-new cases **474, 461, 449,
437**; cumulative medians **10,024 / 10,486 / 10,937 / 11,375**.

### 2.3 Why the intervals widen the way they do

The `+1` interval carries one week of three independent terms and nothing else:

```
+1 log-sd = sqrt(NB_cv² + SIGMA_LEVEL² + TAU_DRIFT²)
          = sqrt(0.1055² + 0.100² + 0.150²) = 0.2085
```

At +2..+4 two of those three **accumulate** and the third does not:

- `NB_SIZE_CASES` is one week's counting noise. It is present at every horizon and never adds up —
  the `+4` reported count is noisy around its own latent level, not around the `+1` count.
- `SIGMA_LEVEL` is a transitory shock to the latent level and **does** accumulate, as a random walk:
  by +4 it contributes `sqrt(4)·0.100 = 0.200`.
- `TAU_DRIFT` is a *persistent* path-level error and accumulates **fastest of the three**, because a
  wrong weekly rate compounds: by +4 it contributes roughly
  `0.150·(1 + 0.75 + 0.5625 + 0.4219) = 0.395`.

The realised widths, read off the emitted CSV as `ln(hi90/lo90)/(2·1.645)`:

| horizon | cases implied log-sd | hi90/lo90 | deaths implied log-sd |
|---|---|---|---|
| +1 | 0.210 | 1.99 | 0.171 |
| +2 | 0.317 | 2.83 | 0.277 |
| +3 | 0.403 | 3.76 | 0.371 |
| +4 | 0.470 | 4.69 | 0.448 |

So the band roughly **doubles** from +1 to +4 and the 90% range goes from a factor of 2 to a factor
of 4.7. **Deaths are narrower than cases at every horizon** because they are generated from the same
case paths through a ratio whose own spread (combined log-sd 0.082) is smaller than the case-level
noise it replaces, and because `LAG_W = 0.45` averages two weeks of cases in the denominator, which
damps week-to-week case variation before it reaches deaths.

**Calibration.** Twelve resolved `+1` pairs now exist (realised ÷ forecast, cases, realised taken on
the *current* vintage of the report-date series):

```
0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842, 1.463, 1.052, 1.128
geometric mean 0.981     log-sd 0.2195
```

**The eleventh entry is revised**, from the 0.973 last run published to **1.052**: it scores the
2026-10-06 run (forecast 440 for week 41) and week 41 is now observed at 463 rather than the 428
that run was scored against. The twelfth entry scores the 2026-10-13 run: forecast 431, realised
486, **ratio 1.128** — inside its 50% band (lo50 373, hi50 496).

**The model is now well calibrated in width and biased low in level.** The empirical log-sd of
0.2195 is within 5% of the model's own 0.2085, so **no narrowing is taken** despite the anchor
being fully observed for the first time in three runs — the width is already right, and the regime
disagreement (§3.1) is larger than it was. But the last four ratios are 1.463, 1.052, 1.128 and
0.842: three of four above 1, which is the quantitative statement of the finding that this series
keeps declining less than it is forecast to.

### 2.4 Ascertainment inside the Numbers forecast

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through
**changes** in reporting over the four-week window. **This run assumes broadly stable ascertainment
on the case side and a small continuing improvement on the death side**, and both assumptions are
visible in the parameters rather than asserted:

- On the **case** side the two forces named in §5 roughly cancel within the horizon: contact
  follow-up and referral fell (which reduces reported counts relative to true) while alert volume,
  verification and sample throughput rose (which raises them). The net is carried as *noise*
  (`SIGMA_LEVEL`, `NB_SIZE_CASES`), not as a trend in the mean. The one piece of ascertainment that
  *is* put in the mean is the 19 October shutdown, as `SHADE_CONTROL_MEASURES` — a reporting
  effect, explicitly, not a transmission effect.
- On the **death** side the community share fell 67.4% → 61.1%, which improves death ascertainment.
  That is why `RATIO_0` is **not** cut as far as week 42's realised 0.4646 alone would suggest: a
  death channel that is finding more of its deaths in treatment centres reports a *higher* ratio to
  cases than one that depends on corpse swabs. `RATIO_0 = 0.478` sits at the four-week mean
  (0.4794) rather than at the latest observation.

**The reported death-to-case relationship is kept consistent with the different ascertainment of
the two metrics.** §5 puts the case reporting rate at 0.380 and the death rate at 0.650 — a ratio
of **1.711**. If true cases and true deaths stood in the ratio implied by a true CFR of ~28%, then
reported deaths ÷ reported cases would be `0.282 × 1.711 = 0.483` — which is the reported weekly
ratio the Numbers paths actually produce (0.485–0.486 at every horizon, §7.2). The three
deliverables are arithmetically consistent on this point rather than merely compatible.

---

## 3. Deliverable 2 — Turning points

### 3.1 The current dynamics, per metric

Regimes are defined on **new** reported confirmed cases and, for deaths, **new** reported confirmed
deaths — never the cumulative series. Each metric's regime is determined from its own series.

**New confirmed cases** — 640, 563, 516, 586, 572, 475, 383, 487, 463, **486**

- log steps: −0.128, −0.087, +0.127, −0.024, −0.186, −0.215, **+0.240, −0.051, +0.049**
- nested log-linear windows: 4-week **+0.06640**, 6-week −0.01861, 8-week −0.02732; mean
  **+0.00682**, spread sd 0.0518
- at +0.7%/week the series is flat (nominal doubling time 99 weeks)
- **Rt proxy:** with a serial interval of ~15 days, `R ≈ exp(0.0068 × 15/7) = 1.01` — at one.
  The published model puts R_T at 1.12 (90% 0.83–1.52), P(R_T > 1) = 0.78, at its 10 October cut.

**New confirmed deaths** — 364, 302, 270, 276, 284, 222, 192, 224, 233, **221**

- log steps: −0.187, −0.112, +0.022, +0.029, −0.246, −0.145, **+0.154, +0.039, −0.053**
- nested windows: 4-week **+0.04614**, 6-week −0.02728, 8-week −0.03697; mean **−0.00604**,
  spread sd 0.0455
- **the death series has been flat for five weeks** (222, 192, 224, 233, 221) and its four-week
  slope is positive. Deaths lag cases by roughly half a week, so a flat death series is a statement
  about incidence one to two weeks ago.

```python
G_NOW = {"cases": 0.007, "deaths": -0.006}
```

**The estimator rule changed, and that is the single most consequential methodological choice in
this run.** The 2026-10-13 run averaged the 6-week slope, the 4-week slope and a **3-step endpoint
mean**. This run averages three **nested log-linear windows** — 4, 6 and 8 weeks — and drops the
3-step mean, because a two-point estimator anchored on week 39 (383, the lowest week in three
months) is the noisiest object available and it dominates the result:

| rule | cases | deaths |
|---|---|---|
| old (6wk, 4wk, 3-step mean) | **+0.0424** | +0.0219 |
| new (4wk, 6wk, 8wk log-linear) | **+0.0068** | −0.0060 |

The old rule would assert a **4%/week expansion** as "the current regime" on the strength of one low
week five weeks ago. The nested-window rule uses every observation in each window, weights the
tightest fit equally with the loosest, and lands where the eye lands on 487, 463, 486: **flat**.
Both metrics are now within ±0.7%/week of zero and they straddle it.

### 3.2 How the probabilities follow from the Numbers distribution

The regime probabilities are **not** a separate judgment. Each of the **same 200,000 paths** that
produced the Numbers CSV is classified into exactly one of four regimes by
`bdbv_model.classify`, and the path weights are summed. The median path is never classified on its
own.

For one path at horizon *h*, with `W_0` the observed anchor week and `W_h` that path's reported
count:

```
r_h    = log(W_h / W_0)                          net log change, endpoint only
g_h    = r_h / h                                 realised average weekly log rate
band(h) = sqrt(TREND_BAND² + SIGMA_OBS²/h)
```

with precedence, applied in this order:

1. `continued_trend` if `|g_h − G_NOW| ≤ band(h)` — the current regime persists;
2. `plateau` if `|r_h| ≤ PLATEAU_BAND` — net near-zero change (this is where the spec's
   up-then-down case lands, classified on its **endpoint**);
3. `reacceleration` if `r_h > 0`;
4. `peak_decline` if `r_h < 0`.

`TREND_BAND = 0.080`, **widened from last run's 0.058**, and the widening is the honest consequence
of the estimators disagreeing about sign. It averages two measures of how well the current regime
is known:

| measure | cases | deaths |
|---|---|---|
| 2 sd across the three nested windows | 0.1036 | 0.0909 |
| 2 se of the 6-week log-linear fit | 0.0662 | 0.0620 |

whose four-way mean is **0.0807**. The first measure alone (0.097) would make this deliverable
almost uninformative; the second alone would assert that the regime is known to ±6%/week when three
windows of the same data disagree by 9 points.

`SIGMA_OBS = 0.11` widens the band at short horizons, because **one noisy reported week is not a
regime change**: band(1) = 0.1360, band(2) = 0.1116, band(3) = 0.1021, band(4) = 0.0971.

At `+1` this partitions next week's reported case count as:

| reported cases in week ending 25 Oct | regime |
|---|---|
| below 427 | `peak_decline` |
| 427 – 560 | `continued_trend` |
| above 560 | `reacceleration` |

### 3.3 Why `plateau` prints 0.00 everywhere — derived, not excused

The plateau band `|r| ≤ 0.10` maps to **440–537 cases at every horizon** (it is defined on the net
change, so it does not grow with *h*). The `continued_trend` window is **427–560 at +1** and wider
at every later horizon, because its half-width in *r* is `h·band(h)`, which grows roughly like
`h·TREND_BAND`. So the plateau region is a **strict subset** of the continued-trend region at every
horizon, and the spec's precedence resolves the overlap toward continuation.

The substantive reason is simpler than the arithmetic, and it is the whole story of this run:
**when the current regime is itself a plateau — `G_NOW` = +0.007 on cases and −0.006 on deaths —
"the curve goes flat" *is* "the current regime persists", and a plateau cannot be a substantial
change in dynamics.** Last run, with `G_NOW = −0.0356`, plateau printed 0.02 at +1 and 0.00 after;
this run the squeeze is complete. No defensible `TREND_BAND` avoids it: plateau can only be
non-empty while `band(h) < 0.10/h + |G_NOW|`, which at `|G_NOW| = 0.007` requires `band(1) < 0.107`
and `band(4) < 0.032` — below the `SIGMA_OBS` floor alone.

The two regimes that remain meaningful are the two that **are** genuine changes from a flat
epidemic: a sustained decline, or a rebound.

### 3.4 The resulting probabilities

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.48 | 0.52 | 0.00 | 0.32 | 0.20 |
| cases | +2 | 0.50 | 0.50 | 0.00 | 0.32 | 0.18 |
| cases | +3 | 0.54 | 0.46 | 0.00 | 0.31 | 0.15 |
| cases | +4 | 0.57 | 0.43 | 0.00 | 0.30 | 0.13 |
| deaths | +1 | 0.56 | 0.44 | 0.00 | 0.15 | 0.29 |
| deaths | +2 | 0.58 | 0.42 | 0.00 | 0.19 | 0.23 |
| deaths | +3 | 0.59 | 0.41 | 0.00 | 0.21 | 0.20 |
| deaths | +4 | 0.61 | 0.39 | 0.00 | 0.21 | 0.18 |

Three features, all of which fall out of the Numbers distribution rather than being imposed:

- **`continued_trend` rises with horizon** (0.48 → 0.57 on cases) even though the predictive
  interval widens, because the classification is on the *average* weekly rate `g_h = r_h/h`, whose
  dispersion falls faster in *h* than the band narrows. The probabilities are point-in-time, not
  cumulative, and need not be monotone — here they happen to be.
- **Cases lean to `peak_decline` (0.30–0.32) over `reacceleration` (0.13–0.20)** because the central
  drift is −2.5%/week reverting to −3.0%, so the mass that leaves the band mostly leaves downward,
  and increasingly so at longer horizons.
- **Deaths lean the other way at +1** (reacceleration 0.29 vs peak_decline 0.15), and this is a real
  asymmetry rather than an artefact: `G_NOW` for deaths is **−0.006** while the `+1` death path is
  centred on `RATIO_0 × base ≈ 229` against an anchor week of **221**, i.e. slightly *up*. Week 42's
  death count fell 5.2% while its case count rose 5.0%, so the ratio-driven model expects a
  catch-up. By +4 the two metrics converge (peak_decline 0.30 vs 0.21).

---

## 4. Deliverable 3 — Spillover

### 4.1 The neighbour set

The DRC's **nine land neighbours**: Uganda, South Sudan, Central African Republic, Rwanda, Burundi,
Republic of the Congo, Tanzania, Zambia, Angola — plus `ANY_NEIGHBOUR`. **Kenya is excluded** (no
land border with DRC) even though it is now the largest receiving cluster of the outbreak. Uganda
is **included**: its own outbreak was declared over on 27 August 2026 by WHO AFRO after 42 days,
and the spec's `imported_case` event explicitly covers *"countries that have had cases before"*.
Tanzania's frontier with DRC runs across Lake Tanganyika with no land crossing, but it is a
neighbour on the spec's definition and is kept.

### 4.2 The base rate, and the Kenya measurement

In the whole outbreak exactly **one** of the nine neighbours has confirmed an imported case: Uganda,
May–June 2026, 20 confirmed (15 imported, 5 locally acquired), 2 deaths, last patient discharged
16 July, outbreak declared over 27 August. That is **seventeen weeks of neighbour-zero**, through
the outbreak's largest weeks.

**The second export of this outbreak has now grown into an eight-case cluster.** Kenya confirmed an
imported BDBV case on 6 October: a Kenyan resident of DRC for seven years who **crossed into Uganda
at Kasindi on 1 October**, was in Kampala on 2 October, flew Entebbe→Nairobi on 3 October, was
isolated on arrival and died on 5 October. By 18 October Kenya had **8 confirmed cases and 1
death**: three close relatives, **three healthcare workers who treated the index case**, and a
patient attendant who cleaned his utensils and linen. **All seven secondary cases were detected
inside the quarantined contact network**; Kenya's MoH states *"there is no evidence of community
transmission"*. 128 of 130 contacts (98.5%) traced and quarantined; 667,675 travellers screened at
26 points of entry.

Kenya cannot appear in this CSV. What it changes for the nine that can:

1. **The export pathway is live and the Uganda corridor carried it.** The index case crossed at
   **Kasindi** — the main DRC–Uganda road crossing, and the one adjacent to the hottest transmission
   in DRC right now.
2. **A well-prepared receiving country still lost three healthcare workers at first presentation.**
   Kenya had 26 screening points of entry, 241 isolation beds, five designated laboratories and
   ~5,000 trained health workers, isolated the index case on his day of arrival, and still produced
   seven locally acquired confirmed cases. That is a direct measurement of
   P(local transmission | importation), and it is high.
3. **Both importation events in this outbreak seeded confirmed local transmission** — Uganda's 15
   importations produced 5 locally acquired cases; Kenya's single importation produced 7.
4. **Kenya is itself now an export origin for the spec's purposes.** The event is *"≥1 new
   officially confirmed BDBV case of any origin"* reported in the neighbour, so a Nairobi-origin
   case arriving in Uganda, Tanzania, Rwanda or South Sudan would count. **Tanzania's Travel
   Advisory No. 18 of 17 October** — mandatory health-surveillance forms for **all** arrivals by
   air, land and sea — is explicitly a response to the Kenyan cluster, not to DRC land spillover.

### 4.3 How the DRC trajectory enters each neighbour's probability

The importation hazard for neighbour *i* in week *k* is

```
h_ik = SPREAD_HAZARD[i] × (C_k / C_0) ** EXPOSURE_ELASTICITY
```

evaluated on the **same simulated case paths** as Numbers and Turning points. Three consequences:

- The shallow decline of §2 decays every neighbour's hazard, which is why the cumulative
  probabilities rise sub-linearly across +1..+4 rather than linearly.
- The **`reacceleration` paths of §3 are exactly the paths on which every neighbour's hazard is
  highest**, so the spillover numbers already contain the turning-point uncertainty.
- `ANY_NEIGHBOUR` is computed as **the fraction of paths with ≥1 neighbour event**, not as an
  independence product. That shared incidence driver is the stated **dependence assumption**: it is
  positive, so ANY sits *below* the independence product and strictly inside
  `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)`. At +4: `max = 0.131`, `ANY = 0.339`, `Σ = 0.403` for
  importation — comfortably inside, and visibly below the 0.403 that independence would give.

`EXPOSURE_ELASTICITY` is **raised from 0.85 to 0.90**. Last run lowered it because the national
decline was concentrated in the core while the border-facing periphery grew, so a high elasticity
would have propagated a decline the border districts were not experiencing. **That divergence has
closed**: this week the core rose too (Ituri ×1.082) and the periphery rose faster (Haut-Uélé
×1.333, Tshopo ×1.556, a new province on the CAR border). Core and periphery are co-moving again,
so the national path is a fair proxy for border exposure.

`LOCAL_LAG_WK = 2.0` — mean weeks from importation to a confirmed locally acquired case: one serial
interval (~12–15 days) plus the confirmation delay. **The Kenya cluster is consistent with it**:
importation confirmed 6 October, first locally acquired case confirmed 14 October.

### 4.4 The outside check on the ordering

**WHO's formal regional prioritisation, 11 October 2026** (SitRep 22): *"The Democratic Republic of
the Congo and Kenya are classified as the response countries (Priority 1A); Uganda, Central African
Republic, South Sudan, Republic of the Congo, Burundi and Rwanda as Priority 1B countries; and
Angola, Ethiopia, United Republic of Tanzania, and Zambia as Priority 2 countries."*

**This run's top six and bottom three match that split exactly.** The Lancet ensemble (Chamla et
al., *Lancet Infect Dis*, 25 June 2026) gives 12-week importation probabilities of Uganda 94.2%,
South Sudan 69.3%, Rwanda 8.6%, Burundi 2.0% — used as a **ranking only**, because its 990-case
12-week central projection has been overtaken nine times over. A July 2026 medRxiv mobility
preprint says in terms that the Lancet model **misclassified Rwanda and Burundi** as low- and
very-low-risk, which is why Rwanda is not cut further than it is.

### 4.5 Per neighbour

| # | neighbour | hazard/wk | was | P(import) +1..+4 | P(local) +4 | the move, and why |
|---|---|---|---|---|---|---|
| 1 | **Uganda** | 0.0355 | 0.0320 | 0.034 / 0.067 / 0.100 / **0.131** | 0.035 | raised: hottest DRC transmission is now on its axis |
| 2 | **South Sudan** | 0.0205 | 0.0195 | 0.020 / 0.040 / 0.059 / **0.077** | 0.034 | raised slightly: Haut-Uélé ×1.333 |
| 3 | **CAR** | 0.0165 | 0.0115 | 0.017 / 0.032 / 0.048 / **0.064** | 0.030 | **+43%, the largest move: Nord-Ubangi** |
| 4 | **Rwanda** | 0.0100 | 0.0102 | 0.010 / 0.020 / 0.030 / **0.039** | 0.011 | held; drops to 4th because CAR moved |
| 5 | **Burundi** | 0.0075 | 0.0078 | 0.007 / 0.014 / 0.022 / **0.029** | 0.012 | trimmed: Sud-Kivu dormant since 29 May |
| 6 | **Rep. of the Congo** | 0.0074 | 0.0068 | 0.008 / 0.015 / 0.022 / **0.029** | 0.012 | raised: Tshopo ×1.556 on the river |
| 7 | **Tanzania** | 0.0040 | 0.0034 | 0.004 / 0.008 / 0.012 / **0.016** | 0.004 | raised on the **Nairobi air-hub** channel |
| 8 | **Zambia** | 0.0027 | 0.0026 | 0.003 / 0.005 / 0.008 / **0.011** | 0.003 | marginal |
| 9 | **Angola** | 0.0020 | 0.0019 | 0.002 / 0.004 / 0.006 / **0.007** | 0.003 | marginal |
| — | **ANY_NEIGHBOUR** | — | — | 0.099 / 0.188 / 0.269 / **0.339** | **0.134** | path fraction, not a product |

**Uganda (0.0320 → 0.0355).** Three drivers, two of them new this week. (a) **The hottest DRC
transmission is now on the Uganda axis**: Nord-Kivu supplied 48 of 97 cases on 18 October and sits
at ~40% of the national total; WHO names Beni, Mabalako and Oicha among the health zones with
substantial 21-day increases; **Vuhovi added 15 cases on 18 October alone** against 55 cumulative.
These sit on the Beni–Butembo–Kasindi corridor, tens of kilometres from Mpondwe. (b) **A confirmed
case was detected at the Kasindi point of entry itself** during 5–11 October — IOM SitRep 22: *"PoE
surveillance at Kasindi on the DRC–Uganda border identified one confirmed case involving a truck
driver."* (c) **The Kenya index case crossed at Kasindi on 1 October** and transited Kampala
undetected; Uganda has published no contact count for that transit.
**Mitigants, and they are substantial:** 54,972 entry/exit screenings at priority points of entry
in the week with **zero alerts**; the DRC border restricted to authorised humanitarian, health,
cargo and security traffic; **mandatory 21-day self-quarantine** for travellers from DRC; and — new
this week — the DRC side of Kasindi-Lubiriha was shut on 19 October and Nord-Kivu banned entry from
Ituri for seven days, which suppresses exactly the long-distance movement that produced both
previous exports. Ituri's own Uganda-facing zones (Aru, Ariwara, Mahagi, Boga, Tchomia) were all
**>14 days since their last case** as of 12 October.
**Level check:** 0.0355/week gives P(import by +4) = 0.131 and P(≥1 by year-end, ~10 weeks) = 0.30.
A seventeen-week observed zero at national incidence at or above today's is a *measurement*; at
0.0355/week the chance of seeing no Ugandan case in those seventeen weeks is `exp(−0.60) = 0.55`,
which is comfortable. At the 0.08/week the Lancet model's 94.2% would imply, it would be 0.26,
which the record does not support.

**Central African Republic (0.0115 → 0.0165), the largest move, and it overtakes Rwanda.**
Confirmed BDBV is now in a province that borders CAR (§1.6). Three features make it worse than its
size: it was found through a cluster of **suspect deaths** rather than contact tracing, so the chain
behind it is unobserved; ECDC records it in a **mining area**, a mobile cross-border workforce; and
it is ~700 km from the epicentre, which means it travelled. Bas-Uélé (Dakwa, Ganga, Viadana, Buta)
also abuts CAR and opened a new health zone a week earlier. IOM reports DRC–CAR cross-border
coordination only just *"initiated"*. **Mitigant, and it is weaker than it looks:** CAR ran a
preventive ERVEBO campaign January–April 2026 reaching >41,400 people at 84% national coverage
including ~29,000 health and frontline workers — but **Ervebo is a *Zaire* vaccine**, so that
coverage is of unproven value here. CAR stays below South Sudan because Wapinda is two cases in
remote riverine terrain against a 202,926-screenings-a-week movement corridor.

**South Sudan (0.0195 → 0.0205).** Haut-Uélé, which borders it, grew ×1.333 with Isiro and Pawa
both reporting on 18 October, and **WHO records Haut-Uélé deaths up 9.7% over the latest 21 days** —
one of only two provinces where deaths rose. South Sudan's health ministry puts camps in the Dungu
health zone **10–50 km from the border**, and WHO joined a rapid assessment at Nabanga identifying
**3,450 people who had migrated from DRC** *"driven by rumours and awareness of Ebola across the
border"*. **Against, and this is why the raise is small:** Dungu itself still has **one cumulative
case** and was >14 days since its last; readiness has gone 29% (May) → 45% (June) → **65%** with 8
infectious-disease units; the country went to its highest alert level on 8 October; and IOM recorded
**202,926 entry/exit screenings with 22 secondary screenings and zero alerts**.

**Rwanda (0.0102 → 0.0100), held.** Nord-Kivu is the Rwanda-facing province and it is the engine of
the epidemic — but its growth is in the **north** (Beni, Mabalako, Oicha, Vuhovi, ~350 km from
Goma), while **Goma health zone still has one cumulative case** and was >14 days since its last as
of 12 October. MSF has suspended admissions at its 40-bed Munigi/Goma unit *"due to few active
cases"*. The exposure is corridor volume (Goma–Gisenyi is one of Africa's busiest land crossings),
not adjacent incidence. Kept at fourth rather than cut because IOM trained **3,221 community health
workers in Rubavu and Rusizi** this week precisely because the corridor is live, because the DRC
side of that crossing is not under Congolese state control, and because of the mobility preprint's
misclassification finding.

**Burundi (0.0078 → 0.0075), trimmed.** The nearest transmission is Sud-Kivu's **three cumulative
cases** in Miti-Murhesa, ~100 km from Gatumba, with nothing new since 29 May 2026 (WHO DON618). The
pathway is transit via Goma/Bukavu rather than adjacency. UNHCR assesses Burundi among countries
*"at elevated risk… particularly due to ongoing refugee movements"*, and UNICEF funds preparedness
at Gatumba and Gaharawe for ~170,000 people at risk.

**Republic of the Congo (0.0068 → 0.0074), raised.** Its risk runs through the river system and the
leading indicator moved again: **Tshopo went 59 → 73 cumulative (×1.556 on weekly new)**, with
Makiso-Kisangani the river port at its centre and a new health area (Marie Antoinette, ZS Mangobo)
notified in the SE40 bulletin. Nord-Ubangi's Wapinda is upriver on the Ubangi. IOM counts **>150
river ports** along the Congo River as exposed, and WHO AFRO judges *"the risk of Ebola importation
into the Republic of the Congo high"* on the Brazzaville–Kinshasa flow alone. Still sixth because
that flow is conditional on **Kinshasa** being seeded, which has not happened.

**Tanzania, Zambia, Angola.** Borders on DRC provinces with no confirmed cases at all; the nearest
affected province (Sud-Kivu, 3 cases) is ~700 km from Tanzania's nearest crossing and ~1,000 km from
Zambia's and Angola's. Only the long-distance air/road channel applies — and **that channel grew
this week**, because the Kenya cluster reached 8 and Nairobi is the regional air hub. Tanzania is
raised most of the three on its own Travel Advisory No. 18, which extends mandatory health
surveillance to **all** arrivals explicitly on the Kenyan cluster.

### 4.6 Local transmission given importation — every value raised ~0.06

```python
LOCAL_GIVEN_IMPORT = {
  "Central African Republic": 0.70,  "South Sudan": 0.65,  "Burundi": 0.63,
  "Republic of the Congo":    0.60,  "Angola":      0.52,  "Rwanda":  0.42,
  "Uganda":                   0.40,  "Zambia":      0.40,  "Tanzania": 0.40,
}
```

**The ordering is almost the reverse of the importation ordering, and that inversion is the
substantive point of this deliverable: the countries most likely to receive a case are not the ones
least able to hold it.** The ordering follows the one quantitative readiness assessment covering all
nine — Fanelli et al. (medRxiv v2, 4 Sep 2026), which integrates land and air mobility with
conflict-adjusted travel times and scores preparedness by pillar, finding the readiness gaps largest
in **South Sudan, Burundi and CAR** and identifying **Zambia and Tanzania** as combining high
importation risk with high healthcare-system capacity *and* high emergency preparedness.

**The level is raised ~0.06 across all nine on the Kenya measurement** (§4.2): both importation
events in this outbreak produced confirmed locally acquired cases, and the second did so in a
country that isolated its index case on the day of arrival. **The dangerous interval is the first
presentation, before the diagnosis — and no amount of border preparedness shortens it.**

**One structural fact applies to all nine:** there is no Bundibugyo vaccine. Ervebo is rVSV-ZEBOV, a
*Zaire* ebolavirus vaccine; SAGE concluded on 19 August 2026 that *"available evidence was
insufficient to support programmatic use for BVD and that efficacy against BVD in humans remains
unknown"*. **No neighbour reported any BDBV-relevant health-worker vaccination in the window.**

### 4.7 Drivers that could not be assessed

Stated so the absences are not read as zeros:

- **Readiness scores exist for only three of the nine.** South Sudan 65% national (Radio Tamazuj,
  8 Oct); Western Equatoria state average 51.9%, Nzara 61.1%, Yambio 62.5%, the Yambio isolation
  unit **"AMBER – Partially Ready"** (WHO, Oct); Tanzania's Songwe region 86% (June). WHO SitRep 22
  says *"High-priority countries completed repeat readiness assessments"* but **publishes no
  scores**. Nothing for Uganda, Rwanda, Burundi, CAR, Congo-Brazzaville, Angola or Zambia.
- **Burundi has the thinnest evidence base of the nine.** No October-dated government or WHO
  statement on readiness was found, and IOM's multi-country report lists Burundi as active but gives
  it no country-specific activities.
- **Rwanda's October national simulation exercise**: IOM says preparations were under way; no report
  that it took place.
- **No October-dated preparedness measure was found for Zambia at all**, and for Angola only IOM's
  one line on approval processes for a Luanda airport assessment.
- **No Ugandan contact count for the Kenya index case's Kampala transit** has been published.
- **For Rwanda, Burundi, Tanzania, Zambia, Angola and Congo-Brazzaville, the absence of cases is an
  absence of any October-dated statement either way**, not a positive denial. Only South Sudan and
  CAR affirmatively state they have no cases (via their own authorities and IMC SitRep #14).

---

## 5. Deliverable 4 — Underreporting (present-state nowcast)

### 5.1 Construction

**One** reporting-rate distribution per metric, specified as (median, lo90, hi90) and expanded to
the 19 quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median, which honours all three inputs exactly, lives in (0,1) by
construction, and is monotone in *q*. The other two published quantities are **exact monotone
decreasing transforms**, so their quantile columns flip sides:

```
underreporting_rate[q]   = 1 − reporting_rate[1−q]
underreporting_factor[q] = 1 / reporting_rate[1−q]
```

Medians map to medians (0.380 → 0.620 → 2.63 for cases). Reports still pending are **not**
underreporting — they belong to deliverable 5.

### 5.2 The two metrics moved in opposite directions, for the first time

```python
REPORTING_RATE = {"cases": (0.380, 0.240, 0.565), "deaths": (0.650, 0.440, 0.880)}
```

**Cases: 0.390 → 0.380.** Four dated signals, all adverse:

- **Contact follow-up fell** from a 81.4% weekly mean to 78.9%, ending at 76.9%, with **Bunia at
  26.0% on three consecutive days** and Ituri overall at 69.9% (§1.8). Contacts not followed become
  cases found late or not at all.
- **Referral fell**: only 48.9% of validated suspects *"isolated and transferred within 24h, down
  from 52.4%"*, which WHO calls *"the principal weakness in the alert-management cascade"*.
- **Africa CDC, 6 October:** *"more than 70% of new cases are being detected in the community among
  people not previously listed as contacts"* — the contact channel is finding under a third.
- **Health-service use is collapsing** where the epidemic is spreading (Ganga 29.5% → 20.3% against
  a 60% norm).

Against, and this is why the move is 0.010 and not 0.040: alerts rose 8.6% to 18,472 with
verification improving 92.5% → 99.2%; sample volume rose 7.9%; and **laboratory capacity now exceeds
use by a factor of ten**, so nothing is lost to throughput.

**Deaths: 0.640 → 0.650.** One strong dated signal, and it is the cleanest ascertainment measurement
available: **the community share of confirmed deaths fell 67.4% → 61.1%** (§1.9), the largest
one-week fall in the series. A death in a treatment centre is ascertained with near-certainty; a
death in the community is ascertained only if the corpse is swabbed. Against: the burial pipeline
itself deteriorated — Ituri 44 safe burials from 76 alerts with 16 of 67 bodies unswabbed, Nord-Kivu
40 deferrals, a body seized by force at Bafwasende. **A refusal is a permanent loss (this
deliverable); a deferral is not (deliverable 5).** The net is +0.010.

**The deaths/cases reporting-rate ratio is 1.711, up from 1.641.** The corpse-swab channel still
finds fatal cases the passive case channel misses, and by *more* this week, because the case channel
deteriorated while the death channel improved. That divergence is the entire content of this week's
move.

**What keeps the case rate far below 1**, structural and unchanged: DRC counts **zero probable
cases** nationally and US CDC records suspected cases and deaths as *"temporarily excluded from the
count"* (19 Oct); ~10.6 contacts are listed per confirmed case against a ≥20 target; and **the IHR
Emergency Committee's second meeting (28 August 2026) concluded that the true number of infections
could be three to four times higher than reported** — a reporting rate of 0.25–0.33, *below* this
run's median, which is why the `lo90` is taken down to 0.240.

**The outside checks straddle the published median.** The epiforecasts build publishes a median
modelled ascertainment of the onset stream of **0.340–0.402 at 30% CrI and 0.251–0.527 at 90%** — a
median of ~0.37, essentially this run's 0.380, with a 90% interval that very nearly coincides with
the published 0.240–0.565. Its separate `p_drc` reporting fraction is **0.559** (90% 0.372–0.824)
and its cumulative onsets of 18,881 against 8,978 confirmed imply **0.476** — both well above.
Those three quantities disagree *inside one model*; all three are reported rather than reconciled.
**No serosurvey or other non-surveillance measurement of true burden exists**, which is why the
intervals are wide.

### 5.3 The implied burden, and the largest disclosed tension

| quantity | median | 90% interval |
|---|---|---|
| true cases at the anchor | 9,552 / 0.380 = **25,137** | 16,906 – 39,800 |
| true deaths at the anchor | 4,602 / 0.650 = **7,080** | 5,230 – 10,459 |
| implied true CFR | **28.2%** | — |

**The largest disclosed tension in this run, carried forward unresolved.** The published real-time
model puts the structural (infection-denominator) CFR at **48.9%** (90% 38.6–60.0%) and the
delay-corrected CFR among confirmed cases at **46.5%** (90% 42.7–50.6%) against a naive 48.3%. Taken
together those require case and death ascertainment to be **nearly equal**, which is flatly
inconsistent with a channel in which roughly a third of all confirmations are corpse swabs. This run
keeps ~28% on **measured subgroup data** instead:

- **health workers, the best-ascertained cohort:** 269 cases / 47 deaths = **CFR 17.5%** (WHO SitRep
  22 dashboard, 11 Oct);
- the 2026 re-estimate of the 2007 Uganda BDBV outbreak adjusting for under-ascertainment: **CFR
  31%, "declining to 25%"**;
- historical BDBV benchmarks **30%** (2007 Uganda) and **50%** (2012 DRC).

**Where ascertainment is good, the BDBV CFR is 17–33%.** The disagreement is real, it is not
resolved here, and it remains the single number in this run most likely to be wrong.

---

## 6. Deliverable 5 — Late reporting (recent-week backfill)

### 6.1 The two-basis trap

- **(a) Report-date basis.** Right-truncation of a *completed* week is ~zero: on all nine daily
  transitions audited this run the cumulative delta equals that SitRep's own stated 24-hour count on
  deaths, and on cases on eight of nine (the exception being a **−1** Ituri revision, i.e. a
  subtraction). That is a **counting convention**, not an absence of delay — a late case enters as a
  *new* case on its entry date and never revises the week it belongs to.
- **(b) Occurrence basis** (symptom onset / date of death) — what the spec asks for. It **is**
  right-truncated, and the magnitude is **documented rather than inferred**: OCHA's week-41
  infographic *"à la date du 12 octobre 2026"* gives 8,914 / 4,315 against INSP's 9,144 / 4,410 for
  the same date, with OCHA footnoting *"Les variations observées intègrent des harmonisations
  rétrospectives"*, and ECDC's CDTR week 42 adding that DRC's data are *"under continuous review and
  harmonisation"*.

**Reading (a) as (b) would understate right-truncation roughly fourfold.** The cohort here is the
cases (by onset) and deaths (by date of death) in the 7 days ending 18 October **that will
eventually be reported as confirmed** — never-reported cases are *not* in the denominator, so this
deliverable is pure delay.

### 6.2 Construction and the profile

Per scenario a delay distribution is drawn — a gamma body plus a heavy "dragged backlog" tail
component — the cohort's seven onset days are averaged over at day midpoints (elapsed 0.5–6.5 days
at the week's end), and the three published quantities are computed **on that scenario**:

```
trunc[k] = mean over onset day t in {0..6} of F(t + 0.5 + 7k)
u0       = 1 − trunc[0]
late_+k  = trunc[k] − trunc[k−1]
still_+k = 1 − trunc[k]
```

so `u0 = Σ_k late_k + still_+4` and `still_+k = u0 − Σ_{j≤k} late_j` hold **exactly on every
scenario** and only approximately for the published medians, which is what the spec asks for.

```python
DELAY = {
  "cases":  {"mean": 7.5, "mean_log_sd": 0.12, "cv": 0.62, "cv_log_sd": 0.10,
             "tail_w": 0.07, "tail_w_sd": 0.03, "tail_mean": 25.0},
  "deaths": {"mean": 9.8, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
             "tail_w": 0.11, "tail_w_sd": 0.04, "tail_mean": 30.0},
}
```

**The case profile is slowed from last run's mean 7.3 days to 7.5**, giving F(7) = **0.519**. The
anchor is unchanged — build `results-3086` publishes the same share-reported-within-7-days as
`results-3020` (0.526–0.542 at 30% CrI, 0.501–0.565 at 90%) **because its data cut did not move** —
so the slowing is driven entirely by dated field evidence, and it deliberately places F(7) just
*below* the model's 30% band while staying inside its 90% band:

1. **Referral slowed measurably**: 48.9% of validated suspects isolated and transferred within 24
   hours, down from 52.4%, which WHO calls the principal weakness in the cascade.
2. **The fast channel shrank.** Contact follow-up fell to a 78.9% weekly mean with Bunia at 26.0%,
   and Africa CDC puts >70% of new cases outside the contact lists. A case found through a listed
   contact is reported fast; a case found in the community is not.
3. Five transfer refusals to the Butembo CTE remain unresolved; seven patients are lost to follow-up
   in Tshopo.

**Against, and the reason the slowing is 0.2 days and not 1.0:** laboratory capacity is no longer a
constraint anywhere (26 laboratories, >4,700 samples/day against ~450 used, a new laboratory at
Buta); alert verification improved 92.5% → 99.2%; alert volume rose 8.6%; national sample throughput
rose 7.9%.

Resulting profiles: **cases F(7) = 0.519, F(14) = 0.873, F(21) = 0.957, F(28) = 0.974** — consistent
with the model's own `ONSET_REPORT_MAX_DELAY = 28`. **Deaths F(7) = 0.393, F(14) = 0.735,
F(21) = 0.882, F(28) = 0.914.**

### 6.3 Deaths, and what could not be assessed

**Deaths are set 2.3 days slower than cases with a heavier tail** (tail weight raised 0.10 → 0.11),
on a **directly observed mechanism** rather than a fit: the burial tables carry explicit deferral
queues, and **Nord-Kivu deferred 40 burials to the next day on 18 October** while Ituri had 21 safe
burials fail outright and 16 of 67 bodies (23.9%) go unswabbed. **There is no corresponding queue
anywhere in the case channel.**

**No published death-specific delay distribution exists anywhere**; the 2.3-day offset and the tail
weight are this run's judgment on the observed queue, not a fitted quantity. `mean_log_sd` for cases
is held at 0.12 — it spans a mean case delay of 6.2–9.1 days at 90%, i.e. an F(7) of roughly
0.42–0.62, about **four times wider** than the model's own 90% CrI on that quantity (0.501–0.565).
That is deliberate: a posterior credible interval conditional on one model's structure understates
the uncertainty a forecaster faces.

**Signals that could not be assessed.** No line-list with onset dates is published, so the delay
distribution is never observed directly — it is anchored on one model's posterior and adjusted on
process indicators. No **current** lab backlog figure exists in any source (the most recent is NPR,
11 June 2026, and it says the backlog had *disappeared*); WHO and INSP publish capacity and daily
throughput but no queue length. No national safe-burial coverage percentage exists. And the
split between *refusal* (permanent loss, §5) and *deferral* (recoverable delay, here) is made from
the daily burial tables' own wording, which is not always explicit.

### 6.4 The published values

| metric | u0 | late +1 | late +2 | late +3 | late +4 | still +1 | still +2 | still +3 | still +4 |
|---|---|---|---|---|---|---|---|---|---|
| cases | 0.789 | 0.518 | 0.191 | 0.043 | 0.012 | 0.268 | 0.076 | 0.034 | 0.021 |
| deaths | 0.833 | 0.413 | 0.230 | 0.094 | 0.036 | 0.416 | 0.182 | 0.088 | 0.052 |

(medians; the full 19 quantiles are in the CSV)

---

## 7. Cross-deliverable reconciliation

### 7.1 Numbers ↔ Turning points

**Same distribution, read twice.** The regime probabilities are produced by classifying each of the
**same 200,000 simulated paths** that produced the Numbers quantiles and summing path weights
(§3.2). The median path is never classified on its own.

The arithmetic ties out directly against the Numbers CSV. At `+1`, `peak_decline` requires the
reported week to fall below **427** cases; the Numbers `+1` new-case row puts `lo30` at 435 and
`lo40` at 423, so P(below 427) ≈ 0.32 — exactly the published `peak_decline` of **0.32**.
`reacceleration` requires above **560**; `hi60` is 562, so P(above 560) ≈ 0.20 — the published
**0.20**. The two deliverables are not merely consistent; one is a measurable function of the other.

### 7.2 Numbers ↔ Underreporting

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through
**changes** in reporting over the window. **Stable case ascertainment is assumed** across the four
weeks, with one exception put explicitly in the mean — the 19 October shutdown
(`SHADE_CONTROL_MEASURES`), which is a *reporting* effect. Death ascertainment is assumed to
continue improving mildly, which is why `RATIO_0` sits at the four-week mean rather than at week
42's lower realised ratio (§2.4).

**The death-to-case relationship is consistent with the two metrics' different ascertainment.** The
forecast paths produce a weekly reported death/case ratio of **0.485, 0.486, 0.485, 0.486** at +1..+4
and a cumulative reported CFR of **48.19% → 48.23%** — flat, and within the 48.2–48.4% INSP has
printed every day since September. Combining §5's rates, a true CFR of 28.2% with reporting rates of
0.380 (cases) and 0.650 (deaths) implies a *reported* ratio of `0.282 × (0.650/0.380) = 0.483`,
which is the ratio the Numbers paths produce. **The three deliverables are arithmetically consistent
on this point, not merely compatible.**

### 7.3 Late reporting ↔ Underreporting

**The two partition missing reports**: underreporting covers reports that never arrive; late
reporting the delay among reports that do. The spec's check is the implied share of the cohort's
**true** cases reported by `+k`, which is `reporting_rate × (1 − still_unreported_+k)` assuming the
cohort's ascertainment matches the nowcast:

| metric | +1 | +2 | +3 | +4 | ceiling (reporting_rate) |
|---|---|---|---|---|---|
| cases | 0.278 | 0.351 | 0.367 | **0.372** | 0.380 |
| deaths | 0.380 | 0.532 | 0.593 | **0.616** | 0.650 |

Both rise monotonically and both approach but never reach the reporting-rate ceiling, which is the
required behaviour: after four weeks **97.9% of the cases that will ever be reported have been
reported** (`1 − 0.021`), so the share of *true* cases reported converges on 0.380 from below. The
levels are plausible: **of 100 true cases with onset in the week ending 18 October, about 28 are in
the counts a week later, 37 after four weeks, and 62 are never reported at all.**

Deaths converge more slowly (0.616 of a 0.650 ceiling at +4, i.e. 94.8% of eventual reports in)
because the burial queue is real and documented. The identities hold on the medians to within
0.004 (cases: Σ late 0.764 + still+4 0.021 = 0.785 against u0 = 0.789) and 0.008 (deaths: 0.773 +
0.052 = 0.825 against 0.833) — the expected small gap from taking quantiles of quantities that are
exactly additive only scenario by scenario.

### 7.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers**,
and the two are consistent because of the counting convention in §6.1: in the report-date series a
late case enters as a *new* case on its entry date and never revises the week it belongs to. **A
completed reported week is final on that basis, so no truncation correction is applied to Numbers.**

The backlog arrival is consistent between the two in the stationary sense that matters. In a flat
epidemic the number of reports *arriving* in a week equals the eventual cohort size of that week,
even though the individuals differ — inflow equals outflow. Week 42's 486 reported cases therefore
stand for a week-42 onset cohort of about the same size, of which only ~21% has been reported by
the week's end and ~52% more arrives during week 43. **That is the mechanism by which a flat
reported series can sit on top of a flat true series, and it is why the central path is flat rather
than declining.**

**Reading the recent dip in light of the late-reporting estimate.** Week 42 contains the series'
sharpest two-day swing: **40 confirmed on Saturday 17 October, 97 on Sunday 18 October**. On a pure
transmission reading that would be implausible; on the delay reading it is routine — a Saturday with
411 samples and a Sunday with 500, and a referral pipeline that moves fewer than half of validated
suspects within 24 hours, will produce exactly that sawtooth. **This is also why last week's "12%
decline" evaporated**: week 41's imputed Sunday assumed a typical day, and the realised Sunday
carried 88 cases, most of which were the week's own backlog landing at once. The slowed case profile
adopted here (7.3 → 7.5 days) says that *more* of each week's onsets now arrive in the following
week, which mechanically **flattens** the reported series relative to the true one — another reason
not to read either week 41's fall or week 42's rise as transmission.

### 7.5 Spillover ↔ the rest

Same anchor, same hotspot read, and a **mechanical** link rather than a narrative one: each
neighbour's weekly importation hazard is `H_i · (C_k/C_0)^0.90` evaluated on the **same simulated
case paths** as Numbers and Turning points (§4.3). Three consequences:

- The **flat-to-shallowly-declining** central path of §2 barely decays any neighbour's hazard, which
  is why the cumulative probabilities rise close to linearly across +1..+4 (Uganda 0.034 → 0.067 →
  0.100 → 0.131).
- The `reacceleration` paths of §3 — 0.13–0.20 on cases — are the paths on which every neighbour's
  hazard is highest, so the spillover numbers already contain the turning-point uncertainty.
- `ANY_NEIGHBOUR` is the **path fraction** with ≥1 event, so the positive dependence induced by that
  shared driver is built in rather than assumed away.

The elasticity is **raised** to 0.90 precisely because the DRC trajectory *near each border* stopped
diverging from the national one this week (§4.3). Per border: **Uganda** gets a Nord-Kivu supplying
48 of 97 cases on the anchor day and a confirmed case caught at Kasindi itself; **South Sudan** gets
a Haut-Uélé at ×1.333 with deaths up 9.7% over 21 days, against a Dungu still at one case;
**CAR** gets a brand-new province on its border found through suspect deaths; **Republic of the
Congo** gets Tshopo at ×1.556 on the river; **Rwanda** gets a Goma still at one cumulative case and
>14 days quiet, which is why it is held while CAR overtakes it; **Burundi** gets Sud-Kivu's
dormancy since 29 May; **Tanzania, Zambia and Angola** get only the long-distance channel, now
including the Nairobi air hub.

---

## 8. Register: what changed, and what was scored

### 8.1 Scoring the 2026-10-13 run

| | forecast (+1, week to 18 Oct) | realised | ratio | inside? |
|---|---|---|---|---|
| new confirmed cases | median 431 (50% band 373–496) | **486** | **1.128** | yes, 50% band |
| new confirmed deaths | median 209 (50% band 185–234) | **221** | **1.057** | yes, 50% band |
| cumulative cases @ 18 Oct | median 9,462 | **9,552** | 1.010 | yes |
| cumulative deaths @ 18 Oct | median 4,577 | **4,602** | 1.005 | yes |

Both metrics landed inside the 50% band, which is the second consecutive run to do so. But **the
direction was wrong again**: the run forecast a continued decline and the series rose. Three of the
last four `+1` ratios are above 1.

**Turning points, scored on the realised week.** The run put `peak_decline` at 0.32–0.35 on cases
and `continued_trend` at 0.63. The realised week-42 count of 486 against a week-41 anchor of 428 (as
that run measured it) is `r = +0.127`, well above its `continued_trend` upper bound — i.e. the
realised outcome fell in the **`reacceleration`** bucket it gave 0.03. On the *corrected* week-41
anchor of 463 the realised `r` is +0.049, which lands inside `continued_trend`. **The regime call
was wrong on the data that run had and right on the data it should have had** — which is an
imputation failure, not a classification failure.

**Spillover, scored:** zero neighbour importations in the week, against `ANY_NEIGHBOUR` = 0.093 at
+1. Consistent.

### 8.2 What changed in this run, and why

| change | from | to | driver |
|---|---|---|---|
| anchor imputation | 1 day imputed | **none** | N°150–N°157 all published |
| week 41 | 428 / 220 | **463 / 233** | N°150 published 14 Oct |
| `G_NOW` rule | 6wk, 4wk, 3-step | **4wk, 6wk, 8wk** | 3-step mean dominated by one outlier week |
| `G_NOW` cases | −0.0356 | **+0.007** | the rule change plus two upward weeks |
| `G_LONG` | −0.040 | **−0.030** | 8/9-week slopes average −0.0277; 4-week positive |
| `TREND_BAND` | 0.058 | **0.080** | estimators now disagree about sign |
| `RATIO_0` | 0.485 | **0.478** | week 42's realised ratio 0.465 |
| `EXPOSURE_ELASTICITY` | 0.85 | **0.90** | core and periphery co-moving again |
| CAR hazard | 0.0115 | **0.0165** | Nord-Ubangi/Wapinda |
| Uganda hazard | 0.0320 | **0.0355** | Nord-Kivu on the Kasindi axis |
| all `LOCAL_GIVEN_IMPORT` | — | **+0.06** | Kenya: 3 HCWs infected at first presentation |
| case reporting rate | 0.390 | **0.380** | contact follow-up and referral fell |
| death reporting rate | 0.640 | **0.650** | community death share 67.4% → 61.1% |
| case delay mean | 7.3 d | **7.5 d** | referral within 24h fell 52.4% → 48.9% |
| death delay mean | 9.5 d | **9.8 d** | 40 Nord-Kivu burial deferrals in one day |
| published-model weight | 0.10 | **0.07** | same data cut; its +1 overshot 612 vs 477 |

### 8.3 Corrections to earlier runs in this series

- **The 11th calibration entry is revised from 0.973 to 1.052** (§2.3): it scores the 2026-10-06 run
  against week 41, which is now observed at 463 rather than the imputed 428.
- The 2026-10-13 run's statement that *"the imputation is one of seven days … and the ratio it uses
  is nearly four times tighter"* was correct about the ratio's historical spread and wrong about the
  outcome: the realised Sunday was 1.9 sd above the imputation. **Two consecutive weekend
  imputations have now understated the week.** No imputation is used this run; if one is needed
  again, the day-of-week ratio should carry a wider spread than its five-week sample standard
  deviation suggests.

### 8.4 The pharmaceutical check

No licensed Bundibugyo vaccine or therapeutic exists. In the window: **Tumaini** Phase 3 (Ervebo vs
placebo in contacts, with a framework to add Oxford **ChAdOx1** and **Moderna mRNA** BDBV-specific
candidates) was said on 14 October to start *"before the end of this month"*; **PARTNERS** has 520
participants across five treatment centres; **EBO-PEP** 307 (230 in the randomised
obeldesivir/placebo arm, 77 compassionate remdesivir); **BRAVO** launched at Bunia on 20 September
targeting 20,000 frontline workers; **MBOTE** is recruiting at four centres. Oxford's ChAdOx1 BDBV
Phase I trial runs in Uganda. **None of this enters the four-week forecast**: no product has
demonstrated efficacy against BDBV, vaccination totals are in the low thousands against ~486
confirmed cases a week, and MSF notes EBO-PEP **excludes children under 20 kg** because no paediatric
obeldesivir formulation exists — in an outbreak where **24% of confirmed cases in Nord-Kivu are
under-fives**.

---

## 9. Self-check

Run `python3 reasoning/code/validate_2026_10_20.py` — it exits non-zero on any violation and prints
`All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160 rows)`.

| check | result |
|---|---|
| **Numbers** 16 rows, header exact | pass |
| interval ordering `lo90 ≤ … ≤ hi90` on every row of every CSV | pass |
| non-negative integers throughout Numbers | pass |
| cumulative ≥ anchor (9,552 / 4,602) at every quantile and horizon | pass |
| cumulative non-decreasing across +1..+4 at every quantile | pass |
| `+1` cumulative = anchor + `+1` new **at every one of the 19 quantiles** | pass |
| **Turning points** 40 rows, probabilities to 2 dp in [0,1] | pass |
| `continued_trend + any_substantial_change = 1` (all 8 metric×horizon cells) | pass |
| `any_substantial_change = plateau + peak_decline + reacceleration` | pass |
| regimes defined on **new** cases / **new** deaths, each from its own series | §3.1 |
| probabilities derived from the Numbers path distribution, not the median | §3.2, §7.1 |
| **Spillover** 80 rows (9 neighbours + ANY) × 2 events × 4 horizons, 3 dp | pass |
| non-decreasing across +1..+4 for every neighbour and event | pass |
| `local_transmission ≤ imported_case` everywhere | pass |
| `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` for both events at all four horizons | pass |
| **Underreporting** 6 rows, no horizon columns, rates 3 dp / factor 2 dp | pass |
| `underreporting_rate[q] = 1 − reporting_rate[1−q]` (bounds swap) | pass |
| `underreporting_factor[q] = 1 / reporting_rate[1−q]` | pass |
| `reporting_rate ∈ (0,1]` at every quantile | pass |
| **Late reporting** 18 rows, fractions 3 dp in [0,1] | pass |
| horizon 0 for `unreported_this_week`, +1..+4 otherwise | pass |
| `still_unreported` non-increasing in k and ≤ u0, at every quantile level | pass |
| identities hold exactly per scenario, approximately on medians (≤0.008) | §7.3 |
| header matches the spec exactly in all five files | pass |
| shared-frame columns identical across all five CSVs | pass |
| every current-outbreak figure cited with URL and publication date | §1, §11 |

---

## 10. Summary

The anchor is **9,552 confirmed cases and 4,602 confirmed deaths at Sunday 18 October 2026**, taken
whole from INSP SitRep N°157 with **no day imputed** — the first clean anchor in three runs — and
the week it closes, **486 cases / 221 deaths**, is the third in a row near 480. Last week's imputed
428 for week 41 was wrong by 7.6%; the observed figure is 463, WHO's situation report confirms the
death series digit for digit, and the consequence is that **this epidemic has not declined in five
weeks**: wk39+wk40 = 870 → wk41+wk42 = 949, +9.1% on both metrics, with the four-week log-linear
slope positive and the six- and eight-week slopes negative. The central forecast is therefore
**474 new confirmed cases and 229 deaths in the week ending 25 October**, decaying to 437/211 by
15 November — a shallow decline the data do not yet show but the eight-week trend and newly
announced control measures support — and the turning-point probabilities, read off the same 200,000
paths, put `continued_trend` at 0.48–0.57 with `peak_decline` (0.30–0.32 on cases) ahead of
`reacceleration` (0.13–0.20), while **`plateau` is 0.00 throughout because when the current regime
*is* a plateau, flatness is continuation, not change**. Spillover rises on two specific facts rather
than on the national trend: an **eighth province, Nord-Ubangi, on the CAR border**, found through
unlinked suspect deaths in a mining area, which lifts CAR 43% past Rwanda to third; and the **Kenya
export growing to eight cases including three healthcare workers infected at first presentation**,
which raises every neighbour's P(local | import) by ~0.06 — giving `ANY_NEIGHBOUR` importation
probabilities of 0.099 → 0.339 across the four weeks. The two ascertainment deliverables move in
**opposite directions for the first time**: the case reporting rate falls to 0.380 as contact
follow-up collapses (Bunia at 26%) and 24-hour referral drops to 48.9%, while the death reporting
rate rises to 0.650 as the community share of confirmed deaths falls 67.4% → 61.1%; and the delay
profile slows accordingly, leaving **78.9% of the week-42 case cohort and 83.3% of the death cohort
still unreported at the anchor**.

**The five are mutually coherent.** Numbers and turning points are the same 200,000 paths read
twice, and §7.1 shows the published regime probabilities recovered to the digit from the published
Numbers quantiles. Spillover is driven by those same paths through a stated elasticity, so the
`reacceleration` mass and the importation hazards move together and `ANY_NEIGHBOUR` carries the
induced positive dependence rather than assuming independence. Underreporting and late reporting
partition the missing reports exactly, and their product — the share of the true cohort reported by
`+k` — rises monotonically to 0.372 of a 0.380 ceiling on cases and 0.616 of 0.650 on deaths.
Numbers, underreporting and the death-to-case ratio close arithmetically: a true CFR of 28.2% with
reporting rates of 0.380 and 0.650 implies a reported ratio of 0.483, which is what the forecast
paths produce (0.485–0.486), holding the reported CFR at 48.2% throughout.

**The five paths:**

- `forecasts/all/numbers/2026-10-20_full.csv` — 16 rows
- `forecasts/all/turning_points/2026-10-20_full.csv` — 40 rows
- `forecasts/all/spread/2026-10-20_full.csv` — 80 rows
- `forecasts/all/underreporting/2026-10-20_full.csv` — 6 rows
- `forecasts/all/future_underreporting/2026-10-20_full.csv` — 18 rows

**Anchor:** 2026-10-18, DRC, 9,552 confirmed cases / 4,602 confirmed deaths.
**Neighbour set:** Uganda, South Sudan, Central African Republic, Rwanda, Burundi, Republic of the
Congo, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`.

---

## 11. Source index

**Primary — DRC national (INSP, `insp.cd`)**

| document | reporting date | published | URL |
|---|---|---|---|
| SitRep N°149 | 10 Oct 2026 | 11 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf |
| SitRep N°150 | 11 Oct 2026 | 14 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_150_11_10_2026.pdf |
| SitRep N°151 | 12 Oct 2026 | 14 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_151_12_10_2026.pdf |
| SitRep N°152 | 13 Oct 2026 | 15 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_152_13_10_2026.pdf |
| SitRep N°153 | 14 Oct 2026 | 16 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_153_14_10_2026.pdf |
| SitRep N°154 | 15 Oct 2026 | 17 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_154_15_10_2026.pdf |
| SitRep N°155 | 16 Oct 2026 | 18 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_155_16_10_2026.pdf |
| SitRep N°156 | 17 Oct 2026 | 19 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_156_17_10_2026.pdf |
| SitRep N°157 | 18 Oct 2026 | 19 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_157_18_10_2026.pdf |
| Weekly profile SE40 (CNC deck, meeting 14 Oct) | wk 4–10 Oct | 19 Oct | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE40_2026.pdf |
| Weekly profile SE39 | wk 27 Sep–3 Oct | 12 Oct | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE39_2026.pdf |
| SitRep index | — | — | https://insp.cd/sitrep/ |

**WHO / Africa CDC / ECDC / UN**

| document | published | URL |
|---|---|---|
| WHO Weekly External Situation Report 22 (data to 11 Oct) | 14 Oct 2026 | https://reliefweb.int/attachments/96247536-d134-5a82-8787-d97571bc4095/Wk_Ext_SitRep_2211102026.pdf |
| WHO Disease Outbreak News DON619 | 8 Oct 2026 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619 |
| WHO AFRO Weekly Bulletin, week 40 (latest published) | 5 Oct 2026 | https://iris.who.int/server/api/core/bitstreams/81e35bc7-beb2-4c63-b6e9-fa3d7375ebc3/content |
| WHO AFRO — Kenya third case / response support | 16 Oct 2026 | https://www.afro.who.int/countries/kenya/news/who-supports-kenyas-ebola-response-third-case-found-early-quarantine |
| WHO AFRO — PDX platform deployed in DRC | 19 Oct 2026 | https://www.afro.who.int/countries/kenya/news/who-deploys-pdx-preparedness-intelligence-platform-democratic-republic-congo |
| WHO AFRO — Uganda ends its outbreak (42 days) | 27 Aug 2026 | https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown |
| WHO AFRO — CAR preparedness and ERVEBO campaign | 10 Aug 2026 | https://www.afro.who.int/countries/central-african-republic/news/facing-risk-ebola-central-african-republic-strengthens-preparedness |
| WHO AFRO — Republic of the Congo, PoE preparedness | 1 Jul 2026 | https://www.afro.who.int/countries/congo/news/republic-congo-strengthens-ebola-preparedness-points-entry |
| WHO — second IHR Emergency Committee meeting report | 28 Aug 2026 | https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report |
| WHO South Sudan — *Voices from the Field* #22 | Oct 2026 | https://reliefweb.int/report/south-sudan/who-south-sudan-voices-field-issue-22-october-2026 |
| Africa CDC — solidarity with Kenya; >70% of cases outside contact lists | 6 Oct 2026 | https://africacdc.org/news-item/africa-cdc-expresses-solidarity-with-kenya-and-calls-for-stronger-regional-ebola-preparedness/ |
| Africa CDC — four additional Kenyan cases | 17 Oct 2026 | https://africacdc.org/news-item/africa-cdc-reaffirms-support-to-kenya-following-confirmation-of-four-additional-ebola-cases/ |
| Africa CDC — communiqué on response financing | 15 Oct 2026 | https://africacdc.org/news-item/communique-dafrica-cdc-sur-le-financement-de-la-riposte-a-lepidemie-debola-en-rdc |
| ECDC CDTR week 42 | 16 Oct 2026 | https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-42-2026.pdf |
| IOM Multi-country BVD SitRep No. 22 (5–11 Oct) | 19 Oct 2026 | https://reliefweb.int/report/democratic-republic-congo/multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-22-5-11-october-2026 |
| IMC Ebola Outbreak, DRC and Region SitRep #14 | 13 Oct 2026 | https://reliefweb.int/report/democratic-republic-congo/ebola-outbreak-drc-and-region-situation-report-14-october-13-2026 |
| OCHA DRC Ebola situation overview, week 41 | 13 Oct 2026 | https://reliefweb.int/report/democratic-republic-congo/republique-democratique-du-congo-epidemie-de-maladie-virus-ebola-apercu-de-la-situation-semaine-41-la-date-du-12-octobre-2026 |
| US CDC situation summary (9,552 / 4,602 as of 18 Oct) | 19 Oct 2026 | https://www.cdc.gov/ebola/situation-summary/index.html |
| US CDC order under 42 CFR 71.40 | 11 Oct 2026 | https://www.cdc.gov/port-health/legal-authorities/evdorder.html |
| UN News — Kigonze camp, responders killed, access blocked | 1 Oct 2026 | https://news.un.org/en/story/2026/10/1168499 |
| UNHCR Ebola preparedness and response plan | Jun 2026 | https://www.unhcr.org/sites/default/files/2026-06/unhcr-ebola-preparedness-response-plan-june-november-2026.pdf |

**Press and NGO**

| item | published | URL |
|---|---|---|
| MSF — children disproportionately affected; 24% of N-Kivu cases under 5 | 15 Oct 2026 | https://reliefweb.int/report/democratic-republic-congo/drc-children-disproportionately-affected-yet-left-behind-current-ebola-outbreak-response |
| MSF — "The outbreak is not shrinking — it is moving" | ~15 Oct 2026 | https://www.doctorswithoutborders.org/latest/ebola-disease-outbreak-2026-how-msf-responding |
| Al Jazeera — Beni, treatment capacity at its limit | 11 Oct 2026 | https://www.aljazeera.com/news/2026/10/11/ebola-spreads-in-eastern-drc-as-kenya-confirms-imported-case |
| Al Jazeera — Kenya's eighth case | 19 Oct 2026 | https://www.aljazeera.com/news/2026/10/19/kenya-confirms-eighth-ebola-case-amid-widening-regional-outbreak |
| Africanews — eighth province, bordering CAR | 16 Oct 2026 | https://www.africanews.com/2026/10/16/ebola-outbreak-in-dr-congo-spreads-to-new-province-bordering-car/ |
| Africanews — Africa CDC probes missing Ebola funds | 15 Oct 2026 | https://www.africanews.com/2026/10/15/africa-cdc-probes-missing-millions-meant-for-ebola-response/ |
| Reporter.cd — Nord-Kivu bans entry from Ituri for 7 days | 19 Oct 2026 | https://www.reporter.cd/nord-kivu-lentree-des-voyageurs-en-provenance-de-lituri-interdite-pendant-7-jours-pour-freiner-ebola/ |
| Rio Times — "Stop Ebola Day" closures incl. Kasindi-Lubiriha | 19 Oct 2026 | https://www.riotimesonline.com/dr-congo-north-kivu-ebola-restrictions-2026/ |
| The Independent (UG) — Uganda on high alert, 21-day quarantine | 7 Oct 2026 | https://www.independent.co.ug/uganda-on-high-alert-after-kenya-confirms-ebola-case-travelled-through-country/ |
| US Embassy Kampala health alert | 7 Oct 2026 | https://ug.usembassy.gov/health-alert-u-s-embassy-kampala-uganda-october-7-2026/ |
| Radio Tamazuj — South Sudan raises alert to highest level; 65% readiness | 8 Oct 2026 | https://www.radiotamazuj.org/en/news/article/south-sudan-raises-ebola-alert-after-kenya-confirms-first-case |
| Radio Yei — South Sudan task force resource-mobilisation team | 15 Oct 2026 | https://radioyei.org/news/national/ebola-task-force-sets-up-resource-mobilisation-team/ |
| The Chanzo — Tanzania Travel Advisory No. 18 | 18 Oct 2026 | https://thechanzo.com/2026/10/19/tanzania-widens-ebola-screening-to-all-arrivals-as-kenyas-cases-hit-seven |
| The Standard (KE) — 108 contacts quarantined, 26 PoEs | 11 Oct 2026 | https://www.standardmedia.co.ke/health-science/article/2001559920/kenya-puts-108-ebola-contacts-in-quarantine-as-surveillance-intensifies |
| IRC — Kenya scale-up, >99% of contacts | 19 Oct 2026 | https://reliefweb.int/report/kenya/kenya-irc-scales-ebola-response-cases-climb-and-threat-persists-international-rescue-committee |
| Medical Xpress / AFP — Tumaini trial to start before end of October | 14 Oct 2026 | https://medicalxpress.com/news/2026-10-dr-congo-ebola-vaccine-trial.html |
| AllAfrica / RFI — Gavi, ~500,000 Ervebo doses in stockpile | 18 Oct 2026 | https://allafrica.com/stories/202610190012.html |
| UNICEF Burundi — UK support for Gatumba/Gaharawe preparedness | 19 Aug 2026 | https://www.unicef.org/burundi/press-releases/united-kingdom-strengthens-its-support-burundi-enhance-epidemic-prevention-and |

**Models**

| item | published | URL |
|---|---|---|
| epiforecasts BVDOutbreakSize, build `results-3086` (commit `924c0aa`, data cut 10 Oct) | 16 Oct 2026 | https://github.com/epiforecasts/BVDOutbreakSize/releases/tag/results-3086 |
| epiforecasts BVDOutbreakSize repository | — | https://github.com/epiforecasts/BVDOutbreakSize |
| Chamla et al., *Lancet Infect Dis* — cross-border importation ensemble | 25 Jun 2026 | https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext |
| Fanelli et al., medRxiv v2 — multi-layer mobility and preparedness | 4 Sep 2026 | https://www.medrxiv.org/content/10.64898/2026.07.21.26358330v2.full.pdf |
