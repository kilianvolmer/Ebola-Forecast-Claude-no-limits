# BDBV 2026 DRC outbreak — forecast reasoning, sources and reconciliations

**`forecast_date` 2026-10-13 · `anchor_date` 2026-10-11 (end of epi week 41) · `country` DRC**

Twelfth weekly run. Five deliverables, all at `forecasts/all/<category>/2026-10-13_full.csv`.
Every value is produced by the code in `reasoning/code/`:

| file | what it is |
|---|---|
| `reasoning/code/bdbv_model.py` | the Monte-Carlo engine and the five emitters (pure stdlib, unchanged) |
| `reasoning/code/run_2026_10_13.py` | every input and every judgment call, as a named parameter |
| `reasoning/code/validate_2026_10_13.py` | the specification's constraints, re-checked against the emitted CSVs |

```sh
python3 reasoning/code/run_2026_10_13.py        # rebuild the five CSVs
python3 reasoning/code/validate_2026_10_13.py   # re-check every constraint
```

`N_PATHS = 200000`, `SEED = 20261013`, no external dependencies, so every published number
is reproducible to the digit.

> **Format note.** This run emits the specification's **nineteen** quantile columns
> (`lo90 … lo10, median, hi10 … hi90`), as the three previous runs did. The nine runs from
> 2026-07-28 to 2026-09-22 emit five and are left exactly as published, so
> `scripts/validate_forecasts.py` still passes on them; this run is built and checked by the
> two scripts above instead.

---

## 0. Headline

**Week 41 fell 12%. The positivity test that justified last week's rebound call has flipped
back down — and this time on *rising* testing volume, which makes it the cleanest decline
signal this series has had. Against that, the epidemic has still not declined at all over the
last month, and a confirmed BDBV case reached Kenya by road through Kampala.**

Four things, each primary-sourced:

1. **Week 41 = 428 confirmed cases / 220 confirmed deaths** (six days observed, Sunday imputed)
   against week 40's **now fully observed 487 / 224** — cases −12.1%, deaths −1.8%. The
   imputation-free Monday–Saturday comparison is **428 → 375 = ×0.876** on cases and
   **190 → 188 = ×0.989** on deaths.
2. **Test positivity fell while sample volume rose.** Nationally, Monday–Saturday,
   18.2% on 392 samples/day → **15.0% on 416 samples/day**. In Nord-Kivu the fall is clean —
   16.7% → 13.8% on **20% more** testing. INSP N°148 leads with it: *"Une amélioration du taux
   de positivité est observée, passant de 20,4 % le 02 octobre à 16,0 %, soit une baisse de
   4,4 points, **malgré une augmentation de 33,4 % des échantillons analysés**."* A fall in
   counts produced by less testing shows rising positivity; this is the opposite.
3. **But the epidemic has not declined this month.** Pairing weeks to cancel the oscillation:
   wk38+wk39 = **858** cases / 414 deaths, wk40+wk41 = **915** / 444 — **+6.6% / +7.2%**. The
   four-week log-linear slope is **−0.0072/week (se 0.0599)**: statistically indistinguishable
   from flat. The −6.5%/week visible in the six-week window is carried entirely by the week 36–37
   level, now five weeks old. **The death series has not declined for four weeks at all**
   (222, 192, 224, 220) and its four-week slope is *positive*.
4. **The sixteen-week zero on exports broke — outside the neighbour set.** Kenya confirmed an
   imported BDBV case on **6 October 2026**: a Kenyan resident of DRC who fell ill in DRC,
   travelled **by road to Kampala**, flew to Nairobi on 3 October, and **died on 5 October**.
   Kenya has no land border with DRC so it cannot appear in the spillover CSV — but the case
   **transited Uganda while infectious and was not flagged by exit or entry screening in either
   country.**

Three things changed in how this run is built:

- **Week 40 is corrected upward, from the imputed 456 / 227 to the observed 487 / 224.** The
  2026-10-06 run recorded SitReps N°142 and N°143 as unpublished and imputed both weekend days.
  **Both were published.** N°142 (Sat 3 Oct) carries **+102 confirmed cases** — the largest single
  day in the series. That correction *worsens* the 2026-09-29 run's score (ratio 1.369 → **1.463**)
  and leaves the 2026-10-06 run's unchanged in sign and better in magnitude than any run since
  early September.
- **`G_NOW`, the current-regime estimator, now averages three windows instead of two**, because
  the 6-week and 4-week slopes now disagree by a factor of nine on cases and by a *sign* on
  deaths. The result is a shallow decline — **−3.6%/week on cases, −1.6%/week on deaths** — and
  the two metrics no longer agree, which is itself the finding.
- **Spillover is raised about 8%**, entirely on the Kenya export and two corpse interceptions at
  Uganda-facing border points on one day, against a DRC-side geography that *cooled*.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

All current-outbreak counts are taken from the **DRC national daily situation reports** published
by the **Institut National de Santé Publique (INSP)**, `insp.cd`, as the task requires, because
the forecasts are scored against that series. Each day is read from its own PDF with
`pdftotext -layout`; the PDF's own `Date du rapport` field is used as the reporting date. **The
research pass and the main session downloaded and extracted these independently and agree digit
for digit.**

| Reporting date | SitRep | Published | URL | Cum. cases | Cum. deaths | Stated 24h new (cases / deaths = community + CTE) | CFR |
|---|---|---|---|---|---|---|---|
| Sun 27 Sep | N°136 | 28 Sep | [`…_136_27_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_136_27_09_2026.pdf) | 8,116 | 3,924 | +49 / +23 (18 + 5) | 48.3% |
| Mon 28 Sep | N°137 | 29 Sep | [`…_137_28_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_137_28_09_2026.pdf) | 8,171 | 3,954 | +55 / +30 (17 + 13) | 48.4% |
| Tue 29 Sep | N°138 | 30 Sep | [`…_138_29_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_138_29_09_2026.pdf) | 8,224 | 3,982 | +53 / +28 (22 + 6) | 48.4% |
| Wed 30 Sep | N°139 | 1 Oct | [`…_139_30_09_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_139_30_09_2026.pdf) | 8,300 | 4,018 | +76 / +36 (28 + 8) | 48.4% |
| Thu 1 Oct | N°140 | 2 Oct | [`…_140_01_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_140_01_10_2026.pdf) | 8,376 | 4,042 | +76 / +24 (19 + 5) | 48.3% |
| Fri 2 Oct | N°141 | 3 Oct | [`…_141_02_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf) | 8,442 | 4,080 | +66 / +38 (22 + 16) | 48.3% |
| **Sat 3 Oct** | **N°142** | **4 Oct** | *filename `SitRep_MVE_142_2026.pdf`; not in the `/wp-content/uploads/2026/10/` naming pattern* | **8,544** | **4,114** | **+102** / +34 (19 + 15) | 48.2% |
| Sun 4 Oct | N°143 | 5 Oct | [`…_143_04_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_143_04_10_2026.pdf) | 8,603 | 4,148 | +59 / +34 (23 + 11) | 48.2% |
| Mon 5 Oct | N°144 | 6 Oct | [`…_144_05_10_2026-2.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_144_05_10_2026-2.pdf) | 8,665 | 4,178 | +62 / +30 (20 + 10) | 48.2% |
| Tue 6 Oct | N°145 | 7 Oct | [`…_145_06_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_145_06_10_2026.pdf) | 8,728 | 4,205 | +63 / +27 (17 + 10) | 48.2% |
| Wed 7 Oct | N°146 | 8 Oct | [`…_146_07_10_2026-1.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_146_07_10_2026-1.pdf) | 8,787 | 4,242 | +59 / +37 (26 + 11) | 48.3% |
| Thu 8 Oct | N°147 | 9 Oct | [`…_147_08_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_147_08_10_2026.pdf) | 8,845 | 4,275 | +58 / +33 (14 + 19) | 48.3% |
| Fri 9 Oct | N°148 | 10 Oct | [`…_148_09_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_148_09_10_2026.pdf) | 8,914 | 4,315 | +69 / +40 (30 + 10) | 48.4% |
| **Sat 10 Oct** | **N°149** | **11 Oct** | [`…_149_10_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf) | **8,978** | **4,336** | +64 / +21 (13 + 8) | 48.3% |
| Sun 11 Oct | N°150 | — | **not published as of 2026-10-13** | — | — | — | — |

*WordPress upload timestamps (media REST API `date_gmt`) for the files retrieved here: N°143
2026-10-06T09:23, N°144 2026-10-07T11:19, N°145 2026-10-08T02:31, N°146 2026-10-11T14:27,
N°147 2026-10-11T14:29, N°148 2026-10-11T14:31, N°149 2026-10-11T22:55. Files retrieved
2026-10-13.* N°146–N°148 were **batch-posted on 11 October**, which is why the publication lag
runs 1–3 days rather than a steady 1.

**Audit: zero silent retrospective additions, on 14 consecutive daily transitions.** On every one
of them the change in the national cumulative equals that SitRep's own stated 24-hour count, for
both metrics, and the seven-province table sums to the national cumulative exactly on every day.
The week-41 chain reads 8,603 →+62→ 8,665 →+63→ 8,728 →+59→ 8,787 →+58→ 8,845 →+69→ 8,914 →+64→
8,978 on cases and 4,148 →+30→ 4,178 →+27→ 4,205 →+37→ 4,242 →+33→ 4,275 →+40→ 4,315 →+21→ 4,336
on deaths.

**No SitRep for Sunday 11 October exists.** Verified three ways: the `insp.cd` media REST API
returns no SitRep asset newer than `SitRep_MVEBDB_149_10_10_2026.pdf` (uploaded 2026-10-11T22:55)
across three pages of 100; direct probes of `SitRep_MVEBDB_150_11_10_2026.pdf` and
`SitRep_MVEBDB_151_12_10_2026.pdf` under both the `/2026/09/` and `/2026/10/` upload paths all
return **HTTP 404**; and the site was demonstrably publishing on 12 October (the SE39 weekly
epidemiological profile was uploaded that day).

### 1.2 The correction to week 40 — the 2026-10-06 run was wrong about what existed

The 2026-10-06 run stated that *"Two SitReps for 3 and 4 October do not exist"* and verified that
claim five ways against the `insp.cd` APIs at the time. **Both were in fact published, on 4 and
5 October respectively.** N°143 appears in the media API under the standard filename;
**N°142 does not** — it is served under a different filename pattern (`SitRep_MVE_142_2026.pdf`)
and does not appear in the media listing, search API or posts API under the
`SitRep_MVEBDB_142_03_10_2026` name that run probed. The probe was correct about the *name*
and wrong about the *document*.

The consequence is material and is carried through everywhere in this run:

| | 2026-10-06 run (imputed) | observed | error |
|---|---|---|---|
| week 40 cases | 456 | **487** | −6.4% |
| week 40 deaths | 227 | **224** | +1.3% |
| anchor cases @ 4 Oct | 8,572 | **8,603** | −31 |
| anchor deaths @ 4 Oct | 4,151 | **4,148** | +3 |

The weekend ratio applied to Monday–Friday understated the week by 6.4% on cases because
**Saturday 3 October was the largest single day of the outbreak (+102, 25.9% positivity)** — an
outlier the five-week mean ratio had no way to anticipate. The death imputation was within 1.3%.

### 1.3 The Sunday imputation — one day, and better conditioned than last week's

`SUNDAY_COMPLETION_* = week total ÷ (Mon–Sat total)`, measured on the five fully observed weeks:

| week | Mon–Sat cases | week | ratio | Mon–Sat deaths | week | ratio |
|---|---|---|---|---|---|---|
| wk36 | 504 | 586 | 1.16270 | 225 | 276 | 1.22667 |
| wk37 | 514 | 572 | 1.11284 | 249 | 284 | 1.14056 |
| wk38 | 414 | 475 | 1.14734 | 189 | 222 | 1.17460 |
| wk39 | 334 | 383 | 1.14671 | 169 | 192 | 1.13609 |
| wk40 | 428 | 487 | 1.13785 | 190 | 224 | 1.17895 |
| **5-week mean** | | | **1.14149** (sd 0.0183) | | | **1.17137** (sd 0.0365) |

```
cases   375 × 1.14149 = 428.1  ->  Sunday 53,  WEEK 41 = 428
deaths  188 × 1.17137 = 220.2  ->  Sunday 32,  WEEK 41 = 220
```

No shade is applied in either direction. **The imputation is one of seven days against two last
week, and the ratio it uses is nearly four times tighter** (sd 0.0183 against the Mon–Fri weekend
ratio's 0.0674). A ±1 sd move takes the week only to **421–435** on cases and **213–227** on
deaths, against last week's 434–478 and 210–244. The imputed Sunday — 53 cases, 32 deaths — sits
squarely inside the five observed Sundays (82, 58, 61, 49, 59 cases; 51, 35, 33, 23, 34 deaths).

**Anchor: 9,031 confirmed cases / 4,368 confirmed deaths at Sunday 11 October 2026**, implied
CFR 48.37%, consistent with the 48.2–48.4% INSP printed every day of the window. DRC reports zero
probable cases and zero probable deaths nationally — the word "probable" does not occur anywhere
in SitReps N°136–N°149, and US CDC records DRC probable cases as 0 by convention — so
confirmed = total on the published basis. Suspected cases and deaths are **excluded** from the
headline totals pending investigation.

### 1.4 The weekly series

De-contaminated weekly-new confirmed, **Monday–Sunday**, report-date basis:

| wk33 | wk34 | wk35 | wk36 | wk37 | wk38 | wk39 | wk40 | wk41 |
|---|---|---|---|---|---|---|---|---|
| 640 / 364 | 563 / 302 | 516 / 270 | 586 / 276 | 572 / 284 | 475 / 222 | 383 / 192 | **487 / 224** | **428 / 220** |

Case log-steps: −0.128, −0.087, +0.127, −0.024, −0.186, −0.215, **+0.240, −0.129**.
Death log-steps: −0.187, −0.112, +0.022, +0.029, −0.246, −0.145, **+0.154, −0.018**.

Weeks 36–40 are recomputed from the primary daily series this run. Weeks 33–35 are carried
forward from earlier runs and **could not be re-verified** — SitReps N°094–N°100 are no longer
served by `insp.cd` — and nothing in this run depends on them beyond the 8- and 9-week trend
slopes, which are the only places they enter.

> **A note on week conventions, because two exist and both are correct.** INSP's own epi weeks
> run **Sunday–Saturday**: its SE39 bulletin covers *"du 27 septembre au 3 octobre 2026"*. This
> run's weeks run **Monday–Sunday**, because the task defines `new` at +2..+4 as "the increase
> over the 7 days ending `horizon_date`" and every horizon date is a Sunday. Both are derived
> from the same daily cumulative series by subtraction, so they are reconcilable exactly — and
> §1.6 shows they are.

### 1.5 Provincial decomposition (Monday–Saturday, imputation-free)

| province | wk40 Mon–Sat | wk41 Mon–Sat | factor | cum. cases @ 10 Oct | cum. deaths @ 10 Oct | CFR | zones |
|---|---|---|---|---|---|---|---|
| **Ituri** | 245 | **189** | **×0.771** | 6,639 | 3,074 | 46.3% | 28/36 |
| **Nord-Kivu** | 155 | **154** | ×0.994 | 1,883 | 1,075 | **57.1%** | 17/34 |
| Haut-Uélé | 22 | 20 | ×0.909 | 379 | 159 | 42.0% | 7/13 |
| Tshopo | 6 | 9 | ×1.50 | 59 | 22 | 37.3% | 7/23 |
| Bas-Uélé | 0 | **3** | — | 13 | 4 | 30.8% | 4/11 |
| Sud-Kivu | 0 | 0 | — | 3 | 1 | 33.3% | 1/34 |
| Sud-Ubangi | 0 | 0 | — | 2 | 1 | 50.0% | 1/16 |
| **National** | **428** | **375** | **×0.876** | **8,978** | **4,336** | **48.3%** | **65/167** |

The provincial table closes to the national total exactly on every day. The decline is **entirely
Ituri's**: it is 74.1% of the cumulative epidemic and fell 23%, while Nord-Kivu did not move at
all and now supplies **41.1%** of new cases against 36.2% the week before. MSF, via Al Jazeera on
11 October, measures the same shift from the other end: North Kivu rose from **24% of national new
confirmed cases at the end of August to nearly 40% on 5 October**.

**Geographic spread continued at the periphery while the core fell.** INSP N°147 (8 Oct) reports
*"la notification d'un premier cas de la zone de santé de **Dakwa (anciennement Angu)**, au
Bas-Uélé, nécessitant une riposte rapide et ciblée"* — the 65th health zone of 167 (38.9%), in
the province that borders the **Central African Republic** and that had added nothing for three
weeks. Counting health zones with ≥1 new confirmed case from the SitReps' own zone tables with one
parser applied identically to both weeks gives **37 in week 40 → 39 in week 41**. (The absolute
level is about 2 low because the parser drops wrapped zone names such as Boma-Mangbetu and
Makiso-Kisangani; INSP's own bulletin counts 38 for its Sunday–Saturday SE39. The **like-for-like
change, +2**, is what is used.) INSP's SE39 bulletin asserts *"le nombre de ZS ayant rapporté des
cas confirmés est en baisse"*; on the following week's data that is no longer true. Offsetting:
**12 health zones have now passed 42 days with no new confirmed case**, and only **57 of 167** are
currently affected.

### 1.6 Laboratory volume and positivity — the decisive test, run again, and it flipped

| province | wk40 Mon–Sat positivity (samples/day) | wk41 Mon–Sat positivity (samples/day) | change |
|---|---|---|---|
| **Nord-Kivu** | 16.7% (155/day) | **13.8%** (186/day) | **−2.9 pp on +20% volume** |
| Ituri | 19.8% (206/day) | 17.2% (183/day) | −2.6 pp on −11% volume |
| **National** | **18.2%** (392/day) | **15.0%** (416/day) | **−3.2 pp on +6% volume** |

National daily positivity across the week, from the SitReps' own "échantillons analysés" and
confirmed counts: 19.9%, 12.0%, 15.0%, 14.9%, 16.0%, 14.4%. Provincial positives and sample
counts reproduce the stated provincial percentages exactly on every day.

**This is the same diagnostic that justified the 2026-10-06 run's rebound call, and it has
flipped sign.** The Nord-Kivu reading is the clean one: positivity down on *more* testing cannot
be a testing artefact in either direction. The Ituri reading is weaker, because volume fell
there too. Nationally the reported decline is therefore **not** a testing artefact and, if
anything, understates the fall in incidence.

**Cross-validation against INSP's own weekly bulletin.** The *Profil épidémiologique de la RDC,
Semaine Épidémiologique 39* (Comité National de Coordination meeting 7 October; PDF uploaded
2026-10-12, [`Repartition_hebdomadaire_…_SE39_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE39_2026.pdf))
prints, for *"du 27 septembre au 3 octobre 2026"*: **477 new confirmed cases, 213 confirmed
deaths, ratio décès/cas 44.7%, contact follow-up 73.8%, 38 health zones with ≥1 new case**
(Ituri 16, Nord-Kivu 15, Haut-Uélé 5, Tshopo 2).

```
daily series, 27 Sep -> 3 Oct:  8,544 − 8,067 = 477   ✓ exact
                                 4,114 − 3,901 = 213   ✓ exact
```

**The weekly bulletin is the exact difference of the daily cumulative series.** That is a direct
primary-source confirmation that the report-date series carries **no retrospective revision** on
this window, and it is the strongest version of that check this series has ever run.

### 1.7 Surveillance process indicators, week 41

| date | SitRep | contact follow-up | samples | positivity | community / CTE deaths |
|---|---|---|---|---|---|
| 4 Oct | N°143 | 79.7% | 331 | 17.8% | 23 / 11 |
| 5 Oct | N°144 | 80.4% | 311 | 19.9% | 20 / 10 |
| 6 Oct | N°145 | 82.0% | 523 | 12.0% | 17 / 10 |
| 7 Oct | N°146 | 80.0% | 393 | 15.0% | 26 / 11 |
| 8 Oct | N°147 | 83.5% | 390 | 14.9% | 14 / 19 |
| 9 Oct | N°148 | 83.1% | 431 | 16.0% | 30 / 10 |
| 10 Oct | N°149 | 81.0%* | 445 | 14.4% | 13 / 8 |

Week 40's series ran 82.0, 78.7, 80.6, 81.3, **73.1**, 73.8, 79.7. **Week 41 is the first week of
this series with every day above 80%**, and the 2026-10-06 run's single strongest aggravating
signal — the 73.1% series low with Nord-Kivu at 60.2% — did not persist.

\* **A caveat that is not small: on 10 October Ituri and Sud-Ubangi transmitted no alert or
contact data at all.** The 81.0% rests on a denominator of 19,346 contacts against 26,170 seen the
day before, and its provincial split is Haut-Uélé 95.1%, Bas-Uélé 92.9%, Tshopo 88.9%, Nord-Kivu
78.9% — with the epicentre simply absent. The 5–9 October days are the comparable ones, and they
run 80.4–83.5%. **A province that stops transmitting surveillance data for a day is also how this
series produced 3 October's +102**, so the catch-up risk at +1 is real and is carried in the upper
tail, not in the median. (Case reporting from Ituri was unaffected — it reported 30 new confirmed
cases in the provincial table that day.)

### 1.8 Ascertainment-quality indicators that moved against the response

| indicator | week 40 | week 41 | source |
|---|---|---|---|
| post-mortem-only detection (corpse swabs ÷ confirmations) | 30.0% | **32.2%** | INSP daily laboratory tables, "vivants et décès" split |
| community share of confirmed deaths | 66.8% (127/190) | 63.8% (120/188) | INSP daily "dont N décès communautaires" |
| Ituri safe-burial failures | 38 swabbed of 69 EDS alerts | 32/99 (32.3%) on 8 Oct, **23/108 (21.3%)** on 10 Oct | INSP N°147, N°149 |
| Nord-Kivu burials deferred to next day | — | **48** (10 Oct) | INSP N°149 |
| Nord-Kivu IPC scorecards | — | mean **37.8%**, none ≥80% | INSP N°149 |
| Nord-Kivu bed occupancy | ~100% | **94.9%**, suspect beds 95.8%, **148 patients (31.2%) outside an ETC** | INSP N°149 |
| Ituri bed occupancy | — | 35.5% (360/1,015) | INSP N°149 |

**Three things went backwards that did not before.** (i) INSP N°149, 10 Oct: *"En Ituri, la
vaccination des PPL et l'étude de l'immunité croisée avec la souche BDBV restent **suspendues**
dans l'attente de l'approvisionnement en vaccin Ervebo par le PEV national"* — frontline
vaccination suspended **in the epicentre** for want of supply, with the BRAVO research protocol
also suspended; Bas-Uélé's Ervebo stock is zero. (ii) **Roche Diagnostics announced on 7 October**
that testing demand is outrunning DRC laboratory capacity and delivered two molecular instruments
to INSP, which must still be installed, staffed and validated for the Bundibugyo assay before
reaching Bunia ([PR Newswire, 7 Oct 2026](https://www.prnewswire.com/news-releases/roche-diagnostics-delivers-laboratory-equipment-to-support-ebola-testing-in-drc-302900520.html)).
(iii) **Bas-Uélé, the province with the new health zone, has no standard ETC** — it is still under
construction — and no ambulance for transfers.

### 1.9 Independent cross-validation of the series

| Source | Published | Data cut | Cases / deaths | Verdict |
|---|---|---|---|---|
| [INSP SE39 weekly epidemiological profile](https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE39_2026.pdf) | 12 Oct 2026 | 5 Oct (table) / 3 Oct (weekly) | 8,665 / 4,178 | **exact match**, and its weekly 477/213 is the exact difference of the daily series |
| [WHO AFRO Weekly External Situation Report 21](https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-5) | 4 Oct 2026 | 4 Oct | 8,603 / 4,148 | **exact match** |
| [WHO Disease Outbreak News **DON619**](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619) | 8 Oct 2026 | 6 Oct | 8,728 / 4,205 | **exact match** |
| [ECDC CDTR week 41](https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-41-2026.pdf) | 9 Oct 2026 | 6 Oct | 8,728 / 4,205 | **exact match** |
| [US CDC, *Ebola Outbreak: Current Situation*](https://www.cdc.gov/ebola/situation-summary/index.html) | updated 9 Oct 2026 | 7 Oct | 8,787 / 4,242 | **exact match** (DRC-only; its 8,809/4,245 total adds Uganda, Kenya and France) |
| [Africa CDC BVD Situational Report, Exec Brief 132](https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-october-2-2026) | 5 Oct 2026 | 2 Oct | 8,442 / 4,080 | **exact match** |

**No source disagrees with INSP on a matching date.** Three genuine *provincial*-level
discrepancies are recorded rather than reconciled: WHO DON619's provincial table is one day older
than its national total (it reproduces INSP's 5 October provincial figures under a 6 October
label); ECDC's week-41 provincial figures match INSP's 6 October table but give Tshopo 18 deaths
against WHO's 17; and ECDC warns in terms that *"Data reported by DRC on confirmed cases and
deaths are under continuous review and harmonisation."*

**Two numbers in circulation are rejected, each by direct check.**
*Wikipedia's* "9,000 confirmed cases and 4,339 deaths as of 11 October" is unsupported — no
SitRep for 11 or 12 October exists, and that article's own provincial table sums to **8,978**, the
10 October figure. *ebolamap.org* self-contradicts (its overview gives 8,544/4,114 while its own
country table gives 23,889/15,222) and *outbreaktracker.live* is stale at early September.
Neither is used.

**What does NOT exist in the window**, each verified by direct probe rather than assumed: any
INSP SitRep with data later than 10 October; WHO AFRO Weekly External Situation Report **20**
(missing from the AFRO listing between 19 and 21) or any report after **21**; any Africa CDC
situational report after 2 October; any published **Rt** estimate using data later than
26 August (hierarchical Bayesian) or 6 September (phylodynamic); any published **doubling-time**
estimate for this outbreak; a **GeneXpert site count**; a quantified national **testing backlog**;
and any official WHO/MoH **numerical** under-ascertainment estimate for the current period.
*WHO AFRO's report-21 PDF on `iris.who.int` returns HTTP 403 to this environment, so its figures
are taken from the AFRO landing-page summary and recorded as such.*

### 1.10 What the agencies say — less contradictory than last week, and still split

- **WHO DON619, 8 October** (data to 6 Oct): weekly new confirmed cases **rose 2.5%, 475 → 487**;
  weekly deaths essentially stable 222 → 224; 7-day average ≈ 72 cases/day. *"In some areas, there
  are clear signs that the epidemic is slowing down, although in others it continues to grow."*
  Of 372 deaths in its inter-report period, **264 (71%) were in the community**.
  *Note on the pairing:* 487 is exactly this series' ISO week 40 and 475 is exactly its ISO week
  38, so WHO's "475 → 487" cannot be two consecutive ISO weeks. The **level 487 corroborates the
  corrected week 40 exactly**; the window WHO used for the comparison is not recoverable from the
  DON and is flagged rather than guessed.
- **WHO AFRO Weekly External Situation Report 21, 4 October**: the outbreak *"is still expanding
  geographically"*; transmission is *"increasingly uneven across provinces and health zones"*;
  Ituri's share (75.0%) is declining; substantial transmission in Nord-Kivu.
- **INSP SE39 bulletin, meeting 7 October**: *"L'incidence des décès parmi les confirmés semble
  ralentir plus vite que celle des cas"*; *"le nombre de ZS ayant rapporté des cas confirmés est
  en baisse"*; **but** *"les retards liés à la détection de cas ne permettent pas une meilleure
  évaluation de la situation."* The first claim is contradicted by the data that followed (deaths
  fell 1.8% in week 41 against cases' 12.1%); the second is contradicted by the zone count in
  §1.5; the third is used directly in deliverable 5.
- **INSP daily narrative turned positive through the week**: N°146 *"Une évolution favorable"*;
  N°147 *"Évolution encourageante"*, 58 cases against 76 on 1 October (−23.7%); N°148 the
  positivity fall *"malgré une augmentation de 33,4 % des échantillons analysés"*. N°148 also
  flags the counterweight: ETC deaths down 16 → 10 (−37.5%) but **community deaths up 22 → 30**.
- **US CDC, 9 October**: the outbreak *"is spreading substantially faster than previous Ebola
  outbreaks"* and is the **second-largest Ebola outbreak on record**.
- **MSF, via [Al Jazeera, 11 October](https://www.aljazeera.com/news/2026/10/11/ebola-spreads-in-eastern-drc-as-kenya-confirms-imported-case)**:
  North Kivu at nearly 40% of national new confirmed cases; *"For weeks, treatment capacity has
  stretched to its limit"*; attacks on response workers reported in Beni and Butembo.

**This run sides with the data, which this week point the same way as most of the commentary at
+1 and the opposite way at +2..+4.** Week 41's fall is real and clean; the four-week aggregate
says it has not yet become a trend.

### 1.11 The published real-time model, which now disagrees sharply

**epiforecasts `BVDOutbreakSize`**, build **`results-3020`** (released 2026-10-12 13:26, commit
`f8b5c5e`, **data cut 10 October 2026** — the same week as this anchor):
[github.com/epiforecasts/BVDOutbreakSize](https://github.com/epiforecasts/BVDOutbreakSize/releases/tag/results-3020),
site [epiforecasts.io/BVDOutbreakSize/stable](https://epiforecasts.io/BVDOutbreakSize/stable).
A joint Bayesian renewal model over four provincial patches, fitted to the INSP streams plus
Uganda exports.

| quantity | median | 90% CrI |
|---|---|---|
| latest growth rate `r` | **+0.0088/day** → weekly ×1.064 | −0.013 to +0.035 |
| latest `R_T` | **1.12** | 0.84–1.54 |
| **P(R_T > 1)** | **0.750** | — |
| cumulative infections `C_T` | **19,540** | 14,026–29,234 |
| cumulative symptom onsets | 18,580 | 13,284–27,578 |
| structural (infection-denominator) CFR | 0.484 | 0.388–0.605 |
| delay-corrected CFR among confirmed | 0.463 | 0.423–0.509 |
| **median modelled ascertainment** | **≈0.376** (30% CrI 0.342–0.410) | 0.251–0.532 |
| **share of eventual reports in within 7 days** | **≈0.533** (30% CrI 0.526–0.541) | 0.500–0.567 |

Per province P(R > 1): **Ituri 48%, Nord-Kivu 81%, Haut-Uélé 38%, other provinces pooled 77%**.
Per zone: **Mabalako (Nord-Kivu) 89%**, Beni 66%, Butembo 60%, Katwa 49%, Mandima 63%, Bunia 26%.
Nord-Kivu beds are at **100% utilisation with a shortfall of 100 (41–158)**; Ituri has none.

**Its one-to-four-week forecast, and the size of the disagreement:**

| week ending | its new confirmed cases (90%) | its new confirmed deaths (90%) | **this run** |
|---|---|---|---|
| 17/18 Oct | **614 (434–844)** | 259 (201–328) | **431 / 209** |
| 24/25 Oct | 604 (356–1,064) | 273 (203–373) | 429 / 209 |
| 31 Oct / 1 Nov | 640 (338–1,219) | 292 (198–435) | 424 / 207 |
| 7/8 Nov | 670 (331–1,390) | 306 (185–547) | 416 / 204 |

**Its 90% lower bound at +1 (434) sits above this run's median (431), and the ratio of medians
is 1.42.** This is the largest divergence between this series and the published model in twelve
runs, and it is the reverse of last week, when the two agreed to within 3% at every horizon.

**This run gives the model a weight of 0.10 in the central-path blend and no more, on evidence
the model itself publishes.** Its release carries forecast-skill diagnostics, and on *this exact
stream* they are poor: relative CRPS against a **persistence** baseline of **5.51** cross-release
(90% coverage 0.87, **bias +0.38**, n = 127) and **2.43** frozen (coverage 0.76, **bias +0.30**,
n = 286). Values above 1 are worse than persistence; the model beats persistence on **1 of its 5
streams** and confirmed cases is not that stream. The bias is positive — it has historically
forecast **too many** confirmed cases. A corroborating mechanism: its own fitted
`expected_confirmed_T` at the 10 October cut is **9,551–9,808** (30% CrI) against an **observed
8,978**, so roughly 600 of its forecast "new confirmed cases" is its own level catching up to the
data it was fitted to.

**What this run does take from it**, and it is not nothing: its `R_T` read reversed from 0.809
(P > 1 = 0.095) at the 27 September cut to 1.12 (P > 1 = 0.75) now, **in the same direction as
this run's four-week-aggregate finding**. That is why `G_LONG` is softened, `TAU_DRIFT` is held
wide rather than narrowed, and `reacceleration` rises to 0.32–0.35 on cases.

**Other published models**, for completeness and all older than the anchor: a hierarchical
Bayesian fit to the INSP confirmed series (medRxiv, posted 11 Sep 2026) giving Rt **0.94
(0.88–0.99)** on a 14-day window to **26 August**; a phylodynamic estimate from 680 genomes to
6 September giving R = **0.72 (0.59–0.86)** for 15 Jun–29 Aug; CDC MMWR's early-outbreak R₀ of
**2.51**. **No published Rt estimate uses data later than 26 August (statistical) or 6 September
(phylodynamic), and no published doubling-time estimate for this outbreak exists at all.**

---

## 2. Deliverable 1 — Numbers

### 2.1 The model

One Monte-Carlo simulation of **200,000 joint paths** of weekly-new reported confirmed cases and
deaths (`bdbv_model.Simulation`, seed 20261013). In logs, for horizon k = 1..4:

```
d        ~ Normal(MU_DRIFT, TAU_DRIFT)                 path-level regime draw
g_k      = G_LONG + (d - G_LONG) * PHI**(k-1)          drift, mean-reverting
log L_k  = log L_{k-1} + g_k + eta_k,  eta ~ N(0, SIGMA_LEVEL)
C_k      ~ NegBin(mean = L_k, size = NB_SIZE_CASES)    the REPORTED count
```

with `L_0 = C_0 = 428`, the week-41 count. Deaths are tied to the case path through the reported
death-to-case ratio rather than modelled independently:

```
R        ~ LogNormal(log RATIO_0, RATIO_SD), clipped to [RATIO_MIN, RATIO_MAX]
base_k   = LAG_W * L_{k-1} + (1 - LAG_W) * L_k
D_k      ~ NegBin(mean = R * exp(N(0, RATIO_WEEK_SD)) * base_k, size = NB_SIZE_DEATHS)
```

`new` at +1 is the quantile of `C_1` (the 7-day bridging interval from the anchor exclusive to
18 Oct inclusive, `days_from_anchor` = 7, coinciding with epi week 42). `cumulative` at +k is the
quantile of `9031 + Σ_{j≤k} C_j`. **Because both come from the same paths,
`cumulative = anchor + Σ new` holds on every path**, which is why `cumulative` at +1 equals
`anchor + new` at *every* quantile while at +2..+4 the quantiles correctly do not add.

### 2.2 The central path, and where the judgment sits

| candidate | value | weight | what it is |
|---|---|---|---|
| no change | 428 | 0.32 | week 41 as published |
| continuation of the last step (×0.8789) | 376 | 0.12 | extrapolating −12.1% |
| reversion to the 4-week mean level | 443 | 0.20 | mean(475, 383, 487, 428) |
| 8-week log-linear trend fitted at wk42 | 408 | 0.26 | slope −0.04369/wk, se 0.0174 |
| **the published model's own +1 median** | **614** | **0.10** | epiforecasts `results-3020` |

```
exp(0.32 ln428 + 0.12 ln376 + 0.20 ln443 + 0.26 ln408 + 0.10 ln614) = 434.5
  x SHADE_LEADING_INDICATORS 0.990   (positivity down on more testing; follow-up >80% all week)
  x SHADE_PERIPHERY          1.005   (Dakwa; Haut-Uele, Tshopo and Bas-Uele all up)
  = 432.3
```

The **8-week** fit is preferred to the 6-week fit as the trend candidate because the 6-week window
(−0.0648/wk) is dominated by a level change that finished five weeks ago, while the 8-week fit
spans the whole decline *and* the whole plateau. The 4-week fit (−0.0072/wk, se 0.0599) is
represented by the no-change and level-reversion candidates instead of entering directly.

| parameter | value | what it encodes |
|---|---|---|
| `MU_DRIFT` | +0.01001 = ln(1.0101) | the +1 weekly factor — **essentially flat** |
| `G_LONG` | −0.040 | the long-run attractor (halving time 17.3 weeks) |
| `PHI` | 0.75 | how fast the drift reverts to it |

Resulting central weekly factors **1.010, 0.998, 0.988, 0.981** → central weekly-new cases
**432, 431, 426, 418**, printed as medians of **431, 429, 424, 416** after the reporting-noise
draw.

**`G_LONG` is softened from the measured −0.0456** (the mean of the 8- and 9-week slopes) **to
−0.040**, because the four-week aggregate shows no decline at all and because the published model
at the same data cut puts `R_T` at 1.12. It is still *raised* from last run's −0.055 either way.

Resulting values (from `forecasts/all/numbers/2026-10-13_full.csv`; 90% band in brackets):

| horizon | date | new cases | new deaths | cumulative cases | cumulative deaths |
|---|---|---|---|---|---|
| +1 | 2026-10-18 | **431** (304–605) | **209** (156–277) | **9,462** (9,335–9,636) | **4,577** (4,524–4,645) |
| +2 | 2026-10-25 | **429** (254–720) | **209** (131–330) | **9,893** (9,609–10,329) | **4,787** (4,670–4,955) |
| +3 | 2026-11-01 | **424** (218–820) | **207** (112–381) | **10,321** (9,844–11,122) | **4,995** (4,793–5,320) |
| +4 | 2026-11-08 | **416** (192–898) | **204** (97–423) | **10,741** (10,048–11,999) | **5,201** (4,899–5,729) |

`+1` cumulative equals anchor + `+1` new at **every** quantile (9,031 + 304 = 9,335;
9,031 + 431 = 9,462; 9,031 + 605 = 9,636), verified at all nineteen levels by the validator.

### 2.3 Why the intervals widen the way they do

| parameter | value | how it scales with horizon |
|---|---|---|
| `NB_SIZE_CASES` = 110 | cv = √(1/432 + 1/110) = 0.1064 | **constant** — one week's reporting noise, present at every horizon, never accumulating |
| `SIGMA_LEVEL` = 0.100 | transitory weekly latent shocks | **√k** — shocks add in variance |
| `TAU_DRIFT` = 0.150 | persistent, path-level regime error | **≈ k** — a wrong drift compounds every week |

+1 log-sd = √(0.1064² + 0.100² + 0.150²) = **0.2089**; at +4 the drift carries a weight of
1 + 0.75 + 0.5625 + 0.4219 = 2.734 and the total is **0.455**. The log band roughly **doubles**
over four weeks, and after +2 it is dominated by the possibility that the regime read is simply
wrong. That is why the `new` upper bound *rises* across horizons (605 → 720 → 820 → 898) while the
median falls 431 → 416: the upper tail is the world in which the published model is right.

**Calibration, and why the narrowing this run first drafted was withdrawn.** Eleven resolved +1
pairs now exist (realised ÷ forecast, cases, realised taken on the *current* vintage of the
report-date series):

```
0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842, 1.463, 0.973
geometric mean 0.961   log-sd 0.224   n = 11
```

The eleventh entry scores the 2026-10-06 run: forecast 440, realised 428, **ratio 0.973 — inside
its 50% band on both metrics**, after two consecutive out-of-band misses. The tenth entry
**worsens** from the 1.369 that run published to **1.463**, because week 40 is corrected upward
from 456 to 487 (§1.2). On deaths the five resolved pairs are 0.966, 0.730, 0.881, 1.333, 1.028 —
geometric mean 0.968, log-sd 0.221.

This run first drafted a +1 log-sd of 0.204, arguing that one imputed day beats two and that the
Sunday ratio is four times tighter than the weekend ratio. **That narrowing is withdrawn.** A 42%
disagreement with the only published real-time model at the same data cut *is* forecast
uncertainty and belongs in the band. The three parameters are therefore held at exactly the
2026-10-06 values, giving 0.2089 — and at that width the +1 `hi90` of **605 covers the model's
own median of 614 to within 1.5%**.

`TAU_DRIFT = 0.150` against a drift of +0.010 means **53% of paths carry a non-declining drift**.

### 2.4 Ascertainment inside the Numbers forecast

The Numbers forecast **reported confirmed counts**, so ascertainment enters only through *changes*
in reporting over the window. **This run assumes stable ascertainment over the four weeks**, and
states the assumption because it is doing real work this week in a direction opposite to last
week's: positivity fell while sample volume rose, which means ascertainment arguably *rose* in
week 41. If it keeps rising, reported counts will overstate the change in incidence and the
reported series will look flatter than the epidemic is; if the Ituri reporting gap of 10 October
clears as a batch, reported counts will spike. **Both error directions are live, and neither is
modelled as a trend** — they are absorbed into `SIGMA_LEVEL` and `TAU_DRIFT`.

The reported death-to-case relationship is kept consistent with the two streams' different
ascertainment by tying deaths to cases through the **reported** ratio `RATIO_0 = 0.485`, not a CFR.
Calibration on weeks 38–41 with the model's own lag weights (`LAG_W = 0.45`):

| week | base = 0.45·C₍t−1₎ + 0.55·C₍t₎ | deaths | ratio |
|---|---|---|---|
| wk38 | 518.7 | 222 | 0.4280 |
| wk39 | 424.4 | 192 | 0.4524 |
| wk40 | 440.2 | 224 | 0.5089 |
| wk41 | 454.6 | 220 | 0.4840 |
| **4-week mean** | | | **0.4683** (log-sd 0.0758); last two weeks **0.4965** |

0.485 leans toward the recent pair because **the case path forecast here is flat**, so the
`LAG_W` correction does almost no work and the realised ratio should land near its recent value;
wk38's 0.428 belongs to the steepest part of the decline, the regime least like the one being
forecast. `RATIO_SD` and `RATIO_WEEK_SD` are **cut** 0.070/0.080 → 0.062/0.062 (combined 0.0877
against a measured 0.0758): the ratio has not left 0.43–0.51 in four weeks and last run's combined
0.1064 was clearly wider than the data.

---

## 3. Deliverable 2 — Turning points

### 3.1 The current dynamics, per metric

**New confirmed cases.** Weekly-new 640, 563, 516, 586, 572, 475, 383, **487, 428**; the last two
log steps are **+0.2402** and **−0.1291**. The regime is **a shallow decline with ±20% weekly
oscillation that has flattened over the last month**. Three estimators of "the current weekly
rate", and they disagree, which is itself the finding:

| estimator | cases | deaths |
|---|---|---|
| 6-week log-linear slope (wk36→wk41) | −0.06483 (se 0.0296) | −0.05689 (se 0.0282) |
| 4-week log-linear slope (wk38→wk41) | −0.00723 (se 0.0599) | **+0.01270** (se 0.0389) |
| 3-step mean, wk38 → wk41 | −0.03473 | −0.00302 |
| **adopted `G_NOW` = mean of the three** | **−0.0356** | **−0.0157** |

At −0.0356/week the halving time is **19.5 weeks**; with a serial interval of ~15 days the implied
Rt proxy is exp(−0.0356 × 15/7) = **0.93**, just below 1. The published model's `R_T` at the same
cut is **1.12** — the two straddle 1, which is the honest summary of this week.

**New confirmed deaths.** Weekly-new 364, 302, 270, 276, 284, 222, 192, **224, 220**; the last two
log steps are **+0.1542** and **−0.0180**. **The death series has not declined for four weeks and
its four-week slope is positive.** Deaths lag cases by roughly half a week, so a flat death series
is a statement about incidence one to two weeks ago — and it agrees with the four-week aggregate
rather than with week 41's fall. The two metrics **split** this week, where last week they both
landed on −6.8%/week.

**The `G_NOW` estimator is changed from two windows to three.** The 2026-10-06 run averaged the
6-week slope and the 3-step mean. Adding the 4-week slope is not cosmetic: the three windows now
disagree by a factor of nine on cases and **by a sign on deaths**. Dropping the 4-week window
would assert a 6.5%/week decline that the last month does not show; keeping only the 4-week window
would assert a flat epidemic and ignore that the series is 33% below its week-36 level.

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

`TREND_BAND = 0.058` is set to about **two standard deviations of the spread across the three
`G_NOW` estimators** (sd 0.0288 on cases → 2 sd = 0.0576), which this week measures how well the
current regime is known better than the standard error of any single fit does; it coincides
almost exactly with 2 se of the 6-week slope (0.0591). `SIGMA_OBS = 0.11` widens the band at short
horizons because one noisy reported week is not a regime change: band(1) = 0.1244, band(2) =
0.0970, band(3) = 0.0860, band(4) = 0.0799. `PLATEAU_BAND = 0.10` is the spec's "net near-zero
change", covering both the stall case and the up-then-down case.

Concretely, at +1 those thresholds partition next week's reported case count as
**below 365 → `peak_decline` · 365–468 → `continued_trend` · 468–473 → `plateau` · above 473 →
`reacceleration`**; at +4 the `continued_trend` window is 270–511 against a plateau band of
387–473.

### 3.3 Why `plateau` prints 0.02 and then 0.00 — and why that is the honest answer

The `continued_trend` window grows like `h · band(h)` while the plateau band `|r| ≤ 0.10` is
fixed, so plateau can only be non-empty while `band(h) < 0.10/h + |G_NOW|`. With
`G_NOW = −0.0356` that requires band(2) < 0.0856 and band(4) < 0.0606 — **below the
`SIGMA_OBS = 0.11` floor alone at +2 (0.0778) and barely above it at +4**. No defensible
`TREND_BAND` avoids it.

The substantive reason is simpler than the arithmetic: **when the current regime is itself a
3.6%/week decline, a net-near-zero outcome is not a substantial change in dynamics — it is the
current regime.** The spec defines `any_substantial_change` as the complement of
`continued_trend`, so the precedence has to resolve the overlap toward continuation, and a
near-flat regime leaves `plateau` with nothing of its own to describe. Last run, with
`G_NOW = −0.0675`, printed 0.04–0.07 for the same reason in milder form.

### 3.4 The resulting probabilities

| metric | horizon | continued | any change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.44 | 0.56 | 0.02 | 0.22 | **0.32** |
| cases | +2 | 0.45 | 0.55 | 0.00 | 0.20 | **0.35** |
| cases | +3 | 0.46 | 0.54 | 0.00 | 0.19 | **0.35** |
| cases | +4 | 0.49 | 0.51 | 0.00 | 0.18 | 0.33 |
| deaths | +1 | 0.52 | 0.48 | 0.00 | **0.31** | 0.17 |
| deaths | +2 | 0.51 | 0.49 | 0.00 | 0.27 | 0.22 |
| deaths | +3 | 0.51 | 0.49 | 0.00 | 0.26 | 0.23 |
| deaths | +4 | 0.52 | 0.48 | 0.00 | 0.25 | 0.23 |

Four features, all consequences of the construction rather than of separate assumptions:

1. **`reacceleration` on cases rises to 0.32–0.35, from 0.26–0.30 last run.** The central path is
   now flat rather than mildly declining, so the upper threshold (+10% net at +1) sits closer to
   the median in log terms, and the distribution is right-skewed on the log scale. It is also the
   direction the published model points, though not nearly as far: its P(R_T > 1) is 0.75.
2. **The two metrics have swapped shapes.** On cases, `reacceleration` (0.32–0.35) exceeds
   `peak_decline` (0.18–0.22). On deaths it is the reverse at +1 (0.17 against 0.31). The reason
   is mechanical and informative: `G_NOW(deaths) = −0.0157` is nearly flat, while the Numbers model
   forecasts deaths **falling** 220 → 209 at +1 because they are tied to a lagged blend of a case
   path whose week-40 term (487) drops out of the window. So the model genuinely assigns a higher
   probability to a *downward* turning point in deaths than in cases — **because the death series
   has been flat for a month and is now expected to start following the cases down.**
3. **`continued_trend` rises slightly from +1 to +4** (0.44 → 0.49 on cases). The classification is
   on the *average* weekly rate, which self-averages: one week's reporting noise can throw `g`
   outside the band at +1 but is diluted at longer horizons. The spec explicitly allows
   non-monotonicity, and this is the mechanism it anticipates.
4. **`any_substantial_change` is around 0.5 everywhere.** That is the honest consequence of a
   near-flat current regime with a wide predictive distribution: when the trend you are asked to
   extrapolate is −3.6%/week and the one-week noise is ±21%, "the current regime persists" is a
   weak statement.

**A cross-read against the published model.** Its P(R_T > 1) = 0.750 against this run's
`reacceleration` of 0.32–0.35. These are not the same quantity — theirs is the instantaneous
*infection* reproduction number at the cut, this is the forward net change in the *reported*
weekly series against a measured current regime — and a shallow reported decline is perfectly
compatible with R just above 1 when ascertainment is rising. The direction of the gap is real and
is disclosed rather than closed, exactly as the reverse gap was last week when their P was 0.095
and this run's `reacceleration` was 0.26.

---

## 4. Deliverable 3 — Spillover

### 4.1 The neighbour set

The DRC's nine land neighbours: **Uganda, South Sudan, Rwanda, Central African Republic, Burundi,
Republic of the Congo, Tanzania, Zambia, Angola**, plus `ANY_NEIGHBOUR`. Kenya is **out** — it has
no land border with DRC. Tanzania has no land crossing to DRC (the frontier runs across Lake
Tanganyika) but is a neighbour on the spec's definition and is kept. Uganda is **in**: its own
outbreak closed 28 July 2026 (MoH) / 27 August 2026 (WHO AFRO).

### 4.2 The base rate, and the event that broke it

Until this week the argument holding this deliverable down was a **sixteen-week zero**: exactly
one neighbour importation in the whole outbreak (Uganda, May–June 2026, **20 confirmed — 15
imported, 5 locally acquired — 2 deaths**, last case 21 June), and nothing since, through the
outbreak's largest weeks.

**On 6 October 2026 Kenya confirmed an imported case.** A Kenyan national resident in DRC for
about seven years fell ill in DRC, travelled **by road to Kampala**, flew Kampala–Nairobi on
3 October, was isolated on arrival at Nairobi Hospital and **died on 5 October**; 28 contacts were
quarantined and 23 passengers plus 4 crew traced. No local transmission in Kenya as of the
information cutoff. (WHO DON619, 8 Oct 2026; ECDC CDTR week 41, 9 Oct 2026; IGAD and Kenya MoH met
in Nairobi on 9 October.)

**Kenya is not in the neighbour set, so it cannot appear in this CSV. It changes three things that
can:**

1. **The export pathway is demonstrably live again.** "Zero importations" is no longer evidence
   that nobody infectious is leaving DRC; it is evidence that the nine neighbours have not
   *confirmed* one.
2. **The case transited Uganda by road and through Kampala while infectious**, and was flagged by
   neither Ugandan exit nor Kenyan entry screening. Uganda therefore had an infectious case on its
   territory in early October. It is **not** an "imported case reported in Uganda" on the spec's
   definition, because Uganda never confirmed it — which is precisely why it shows that Uganda's
   sixteen-week zero overstates how well that corridor is watched.
3. **The mechanism is the one already documented for Uganda's own outbreak**: not border-village
   spread but long-distance travel by a sick person toward specialist care, which point-of-entry
   screening does not catch. 15 of Uganda's 20 confirmed cases were directly imported from DRC,
   principally among people seeking specialised medical care.

This cuts both ways, and the level reflects that: a patient who crossed an entire neighbour and
was confirmed in a third country is evidence that the corridor **carries** infectious people and
evidence that carrying them does not automatically **produce a confirmed case** in the transited
country.

### 4.3 How the DRC trajectory enters each neighbour's probability

The importation hazard for neighbour *i* in week *k* is `H_i · (C_k / C_0) ** EXPOSURE_ELASTICITY`,
evaluated on **the same simulated case paths** as Numbers and Turning points. So:

- The **flat** central path of §2 barely decays the hazards — a change from last run, where a
  declining path cut them.
- The `reacceleration` paths of §3, now 0.32–0.35 on cases, are exactly the paths on which every
  neighbour's hazard is highest.
- That shared driver is the **stated dependence assumption** behind `ANY_NEIGHBOUR`, computed as
  **the fraction of paths on which at least one neighbour has the event** — not as an independence
  product. The dependence is positive, so `ANY` sits below the independence product and inside
  `maxᵢ pᵢ ≤ ANY ≤ min(1, Σᵢ pᵢ)` (at +4: 0.124 ≤ **0.325** ≤ 0.382).

**`EXPOSURE_ELASTICITY` is lowered from 0.90 to 0.85**, for a reason specific to this week's
geography. The national decline is concentrated in the **core** — Ituri, 74% of the epidemic,
−23% Monday–Saturday — while the **border-facing periphery grew**: Bas-Uélé 0 → 3 with a new
health zone facing CAR, Haut-Uélé's Wamba +7 on its largest single day, Tshopo 6 → 9 on the Congo
River. An elasticity near 1 would propagate the national decline to CAR, South Sudan and the
Republic of the Congo, which is backwards this week. The per-country evidence goes into the
**levels** instead.

Local transmission is drawn **once** at the importation week — whether it ever happens
(`LOCAL_GIVEN_IMPORT`) and how long it takes (Exponential, mean `LOCAL_LAG_WK = 2.0` weeks) — so
`local_transmission ≤ imported_case` holds by construction and the ratio widens across horizons.

### 4.4 The two published models, which disagree, and neither adopted wholesale

| model | date | content |
|---|---|---|
| **Fanelli et al., medRxiv v2** (Sorbonne/INSERM with Africa CDC, INRB and DRC MoH co-authors), [4 Sep 2026](https://www.medrxiv.org/content/10.64898/2026.07.21.26358330v2.full.pdf) | high-resolution land + air mobility, conflict-adjusted travel times | Neighbours carry **93% of continental importation risk**. High-risk quartile includes South Sudan, **Rwanda, Zambia**, Tanzania, Burundi, Angola, CAR. *"All countries directly bordering DRC were classified as high risk, **except the Republic of the Congo at low risk**"* — and that rating is **conditional on the outbreak staying in the east**: under a Kinshasa-amplification scenario RoC enters the high-risk group. **Readiness gaps largest in South Sudan, Burundi and CAR**; **Zambia and Tanzania** combine high importation risk with **high** health-system capacity *and* high preparedness. |
| **Recalibrated stochastic model, Lancet Infect Dis**, [25 Jun 2026](https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext) | 12-week horizon anchored to **598** DRC cases at 8 June | Uganda **94.2%**, South Sudan **69.3%**, Rwanda **8.6%**, Burundi **2.0%**. Four countries only; full text 403-blocked to this environment, figures via a secondary summary — **flagged as second-hand**. Fanelli et al. explicitly dispute its Rwanda and Burundi ratings. The epidemic is now ~15× the case anchor it used. |

This run follows **Fanelli et al.** on the relative ordering of Rwanda, Burundi and CAR and on the
readiness tiers, the **Lancet** model on Uganda being first (because Fanelli et al. exclude Uganda
from the flow analysis), and **neither** on the absolute level, which is set by the observed
record.

### 4.5 The two rankings, and why they are almost reversed

| rank | importation (`SPREAD_HAZARD`, /week) | local transmission given importation |
|---|---|---|
| 1 | Uganda **0.0320** ← up from 0.0245 | Central African Republic 0.65 |
| 2 | South Sudan 0.0195 | South Sudan 0.60 |
| 3 | Central African Republic **0.0115** ← up from 0.0095 | **Burundi 0.58** ← up from 0.52 |
| 4 | Rwanda 0.0102 | Republic of the Congo 0.55 |
| 5 | Burundi 0.0078 | Angola 0.45 |
| 6 | Republic of the Congo 0.0068 | Rwanda 0.35 |
| 7 | Tanzania 0.0034 | Uganda 0.33 |
| 8 | Zambia 0.0026 | **Zambia 0.33** ← down from 0.40 |
| 9 | Angola 0.0019 | **Tanzania 0.33** ← down from 0.40 |

**The inversion is the substantive point: the countries most likely to receive a case are not the
ones least able to hold it.** No neighbour is put below ~1/3, because the single observed
precedent — Uganda's own May–June importation — *did* seed local transmission (5 of 20 cases).

**The `LOCAL_GIVEN_IMPORT` ordering now follows one quantitative source for all nine** rather than
a mix: Fanelli et al. score preparedness by pillar and find the largest gaps in **South Sudan**
(human resources, IPC, points of entry), **Burundi** (laboratory, human resources, RCCE, points of
entry) and **CAR** (IPC, laboratory, human resources, RCCE, points of entry), and identify
**Zambia and Tanzania** as combining high importation risk with high capacity *and* high
preparedness. Burundi is raised accordingly and Zambia and Tanzania are cut.

**One structural fact applies to all nine: there is no Bundibugyo vaccine.** Ervebo is
rVSV-ZEBOV, a *Zaire* ebolavirus vaccine. No neighbour has a ring-vaccination tool of established
efficacy against BDBV, so containment of an imported case rests entirely on detection speed,
isolation, IPC and contact tracing — exactly the capacities weakest in South Sudan, Burundi and
CAR. Two BDBV-specific candidates entered Phase Ib **in Uganda** on 6–7 October (Oxford
ChAdOx1-BDBV; a Moderna candidate), which is a 2027 story, not a four-week one.

### 4.6 Per neighbour, and how the DRC trajectory enters

- **Uganda** (first; 0.0245 → **0.0320**, the largest single move in this run). Three drivers, two
  of them new: the **Kenya export transited it**; **two corpses were intercepted at Uganda-facing
  border points on one day** — INSP N°149 records a body intercepted at the **PoE de Kasindi**,
  the main road crossing to Mpondwe/Bwera, sent to CSR Lubiriha for swabbing, and the body of a
  newborn intercepted at the **Barrière DGDA in Mahagi** health zone (Goli/Vurra corridor),
  swabbed, result pending; and the Beni–Butembo–Mabalako cluster keeps the Kasindi axis warm
  (Beni 442 cumulative, Mabalako +6 in week 41 with the model putting P(R>1) there at **89%**).
  Against these, the DRC-side geography **cooled**: Ituri ×0.771, Nord-Kivu ×0.994, and the
  border-adjacent zones remain small (Mutwanga 23, Tchomia 76, Aru 9, Ariwara 8, Mahagi 4).
  Mitigants: INSP's point-of-entry table for 10 October records **252,382 travellers in 24 hours
  with 98.0% screened**, 7 alerts, 5 validated, 2 bodies intercepted and 100% swabbed; Uganda met
  its 7-1-7 detection targets on its own index case; it hosts 657,000 Congolese refugees but also
  38 screening points of entry.
  **Level check:** 0.0320/week gives P(imported case by +4) = **0.124** and P(≥1 by year-end,
  ~11 weeks) ≈ 0.30. The research pass's qualitative read is "high" for year-end; this run sits
  deliberately below it, because a **sixteen-week observed zero at higher national incidence than
  today's is a measurement** while "high" is a judgment. At 0.0320/week the chance of seeing no
  Ugandan case in those sixteen weeks is exp(−0.51) = 0.60; at the ~0.08/week "high" would imply,
  it is 0.28, which the record does not support.
- **South Sudan** (second; 0.0175 → 0.0195). Haut-Uélé sustained ~20 cases/week and Wamba posted 7
  on 10 October; **Dungu**, the health zone contiguous with South Sudan, is still affected but
  still at **one** cumulative case, so the adjacency is real and has not grown. WHO DON618 flags
  Dungu explicitly as increasing cross-border risk. The Aru–Ariwara corridor runs on to Koboko and
  South Sudan. It has the worst published readiness of the nine (65%, July 2026, not updated
  since) and ranks **#1** on the continental mobility model. The United States now funnels
  travellers who have been in **Uganda or South Sudan** — not DRC — through designated airports
  for enhanced screening, which is an external read of where leakage is expected.
- **Central African Republic** (third, up from fourth; 0.0095 → **0.0115**). The 2026-10-06 run cut
  CAR explicitly because *"the adjacent case load did not move at all this week — Bas-Uélé stood
  at 10 and Sud-Ubangi at 2 on every day from 26 Sep to 2 Oct."* **That reason is gone.** Bas-Uélé
  went 10 → 13 in week 41 with a **new health zone (Dakwa, ex-Angu)**, and it is the province with
  the thinnest response: two responding organisations, an Ervebo stock of zero, **no standard ETC**
  (still under construction), no ambulance, and only 19 of 41 notification sites functional. Its
  `LOCAL_GIVEN_IMPORT` stays first at 0.65.
- **Rwanda** (fourth; 0.0105 → 0.0102). Last run raised Rwanda to third because *"Nord-Kivu, the
  Rwanda-facing province, is the one accelerating."* It is not accelerating now (×0.994), and Goma
  health zone is still at **one** cumulative case. Kept high rather than cut further because
  Fanelli et al. rank it #2 and say in terms that the Lancet model misclassified it; because the
  DRC side of the Goma–Gisenyi/Rubavu crossing is not under Congolese state control; and because
  **the DRC index case of Sud-Ubangi (11 September) travelled from Sud-Kivu via Rwanda and
  Uganda** — the transit corridor is demonstrably used by infected people even when Rwanda
  confirms nothing. Mitigants: mandatory quarantine for travellers returning from DRC since
  22 May 2026, and the densest community surveillance of any neighbour.
- **Burundi** (fifth; 0.0080 → 0.0078 on hazard, but **0.52 → 0.58** on consequence). The nearest
  transmission is Sud-Kivu's three cumulative cases (Miti-Murhesa), unchanged since May, so the
  pathway is transit via Goma/Bukavu rather than adjacency. The consequence term rises because
  Fanelli et al. name Burundi with South Sudan and CAR for the largest readiness gaps, and because
  it is the neighbour where an importation would most plausibly go undetected longest.
- **Republic of the Congo** (sixth; 0.0062 → 0.0068). Its risk runs down the Congo River, and the
  leading indicator the last run named **moved**: Tshopo went 50 → 59 in week 41, with
  Makiso-Kisangani — the river port — at 32. Sud-Ubangi's Bulu sits on the Zongo–Bangui/river
  corridor. **This run deliberately places RoC above Tanzania, Zambia and Angola although Fanelli
  et al. rate it the only low-risk neighbour** — because that rating is stated to be conditional
  on the affected areas staying geographically distant from its borders, and Tshopo and
  Sud-Ubangi are river-connected to Kinshasa and Brazzaville. The deviation is deliberate and
  cited.
- **Tanzania, Zambia, Angola** (seventh to ninth). Borders on provinces with no confirmed cases;
  no measured traveller flow from any affected health zone; only the long-distance channel. Zambia
  sits above Angola because Fanelli et al. rank it **#3** on the continent for aggregate DRC
  mobility. Their consequence terms are cut to 0.33 on the same model's finding that Zambia and
  Tanzania combine high capacity with high preparedness.

### 4.7 The level, and why it is raised

`ANY_NEIGHBOUR` reaches **0.325** for an imported case at +4, up from **0.276** last run — a rise
of about 18%. It rests on four things: the export pathway is demonstrably live (Kenya); two
corpse interceptions at Uganda-facing border points in one day; Bas-Uélé reactivating with a new
health zone facing CAR; and a **flat** rather than declining national path, so the hazards no
longer decay. Against it: sixteen weeks of zero importations into the nine at *higher* national
incidence than today's, a visibly working alert cascade (98.0% of 252,382 travellers screened in
24 hours; 7 alerts; 100% of intercepted bodies swabbed), and DRC's own outbound movement decree of
24 June 2026 restricting international travel for 21 days after any stay in an affected province.
That is why the rise is ~18% rather than a doubling.

### 4.8 Drivers that could not be assessed

1. **No per-country numeric readiness score** exists for any neighbour except South Sudan (65%,
   July 2026, not updated since). Everything else is Fanelli et al.'s ordinal pillar categories
   and WHO's Priority 1/2 tiering. This remains the largest gap in this deliverable.
2. **No isolation or treatment bed capacity** is published for any neighbour.
3. **Corridor volumes are missing for the crossings that matter most** — no standalone daily
   figure for Goma–Gisenyi/Rubavu, Bukavu–Cyangugu, Uvira–Gatumba, Bunia–Mahagi–Aru, Lake Albert
   fishing traffic, Aru–Yei/Morobo, Faradje–Kaya, Zongo–Bangui, or Lake Tanganyika–Kigoma. Only
   country aggregates exist.
4. **No per-neighbour alert stream was published in this window at all.** The IOM Multi-Country
   Situation Report series, which is the only source that publishes per-neighbour alert counts,
   has nothing after No. 20 (2 October, data to 27 September). Every neighbour alert figure
   available is more than two weeks old at the anchor.
5. **No published preparedness or screening measure could be found for Burundi, CAR, Republic of
   the Congo, Angola or Zambia**, despite targeted searching — five of the nine.
6. **The Lancet spillover probabilities are second-hand** (the paper is 403-blocked to this
   environment) and calibrated to 8 June data.
7. **ProMED-mail could not be searched**, so rumour-stage reporting in the neighbours is weaker
   than it should be.
8. Two WHO bulletins reportedly give **different Bunia-to-Uganda distances** ("<500 km" and
   "<40 km"); the discrepancy could not be reconciled and no WHO distance figure is used.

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
columns **flip**: `underreporting_rate` lo90 = 1 − `reporting_rate` hi90 (0.425 = 1 − 0.575 ✓) and
`underreporting_factor` hi90 = 1 / `reporting_rate` lo90 (4.03 = 1/0.248 ✓).

### 5.2 Both rates are held exactly at last run's values — and that is a decision

| metric | median | lo90 | hi90 | change |
|---|---|---|---|---|
| cases | **0.390** | 0.248 | 0.575 | median unchanged; band narrowed at the top |
| deaths | **0.640** | 0.430 | 0.875 | unchanged |

**On the case side the week's field evidence is mildly positive** — contact follow-up above 80% on
every comparable day against a 73.1% series low; positivity down 3.2 points on 6% *more* testing;
community share of confirmed deaths 66.8% → 63.8% — which on its own would have moved cases
0.390 → 0.395.

**It is cancelled by a better measurement pulling the other way.** The epiforecasts build
`results-3020` (data cut 10 October) now publishes a **`median modelled ascertainment` of
0.342–0.410 at 30% CrI and 0.251–0.532 at 90%** — a median near **0.376, below this series'
0.390**, where a week ago the same model's implied rate (0.463) was well *above* it. The two moves
are of opposite sign and similar size, so the net is none.

**The convergence is worth stating plainly.** This deliverable's published 90% interval
(0.248–0.575) and the model's (0.251–0.532) now very nearly coincide, after eleven weeks in which
they did not. The remaining gap is at the top, where this run allows more room for the response to
be doing better than the model thinks. The upper bound is pulled in from 0.590 to 0.575
accordingly.

**On the death side the evidence genuinely cancels within the week**, so the rate is held:
community share of confirmed deaths fell 66.8% → 63.8% on the daily splits (good), while WHO
DON619 puts **264 of 372 deaths (71%)** in the community over its longer window (bad); Ituri's
corpse-swab failure rate was 32.3% on 8 October and **21.3% on 10 October** (improving within the
week, still high); and **Nord-Kivu deferred 48 burials in one day** — which is *late* reporting,
deliverable 5, **not** a permanent loss. A refusal is a permanent loss; a deferral is not. The two
move the two deliverables in opposite directions and both are reflected.

**What keeps the rate far below 1**, structural and unchanged: DRC counts **zero probable cases
nationally**; laboratory testing reaches only ~72% of validated alerts; ~10.6 contacts are listed
per confirmed case against a ≥20 target; the IHR Emergency Committee finds only ~20% of cases
identified through contact follow-up and ~40% ever linked to a transmission chain, and puts the
multiplier at **3–4×** (i.e. a rate of 0.25–0.33). ECDC's week-41 report says in terms that *"the
outbreak may also be larger than currently detected."* Operationally this week: **Ituri's CREC
report completeness was 39.3% (11 of 28 zones)**, Ituri and Sud-Ubangi transmitted no alert or
contact data on 10 October, and Bas-Uélé has 19 of 41 notification sites functional.
**No serosurvey or other non-surveillance measurement of true burden exists** — every burden
estimate in circulation is model-based, which is why the intervals are wide.

### 5.3 The implied burden, and the largest disclosed tension

```
true cases  = 9,031 / 0.390 = ~23,156
true deaths = 4,368 / 0.640 = ~6,825
implied TRUE CFR = 6,825 / 23,156 = ~29.5%
```

For comparison, the same model puts cumulative **infections** at 19,540 (90% 14,026–29,234) and
cumulative **symptom onsets** at 18,580 — implying cumulative reporting rates of **0.459** and
**0.483** respectively. Those are different quantities from its own ascertainment parameter and
they do not agree with it; both are reported rather than reconciled.

**The CFR tension is now fully quantified from the model's side too.** Build `results-3020` gives a
**structural (infection-denominator) CFR of 0.484** (90% 0.388–0.605) and a **delay-corrected CFR
among confirmed cases of 0.463** (90% 0.423–0.509) against a naive 48.3%. Taken together those
require case and death ascertainment to be nearly **equal** (~0.46 each) — flatly inconsistent
with a corpse-swab channel that supplies a third of all confirmations. Its `incare_cfr` of
0.466–0.493 is the in-facility CFR, the cohort where ascertainment is best, and it is **double**
the 23.3% measured among health workers.

**This run keeps ~29.5%, on the measured subgroups rather than a joint posterior:**

| evidence | value |
|---|---|
| **health workers** — the best-ascertained cohort in the outbreak | **23.3%** (47/202) |
| in-facility outcomes, mid-September | ≈32.8% |
| 2007 Uganda, re-estimated adjusting for under-ascertainment (EID 2026;32(10)) | **CFR 31%, "declining to 25%"** |
| historical BDBV benchmarks | 30% (2007 Uganda), 50% (2012 DRC) |

**Where ascertainment is good, the BDBV CFR is 23–33%.** The disagreement is real, it is not
resolved here, and it remains the single number in this run most likely to be wrong.

The deaths/cases reporting-rate ratio is **1.641**, exactly last run's.

---

## 6. Deliverable 5 — Late reporting (recent-week backfill)

### 6.1 The two-basis trap

- **(a) Report-date basis.** Right-truncation of a *completed* week is ≈ zero: all **14
  consecutive daily transitions** audited this run have a cumulative delta exactly equal to that
  SitRep's own stated 24-hour count, and **INSP's own SE39 weekly bulletin (477 / 213) is the
  exact difference of the daily cumulative series** (§1.6). That is a **counting convention**, not
  an absence of delay — a late case enters as a *new* case on its entry date and never revises the
  week it belongs to.
- **(b) Occurrence basis** (symptom onset / date of death) — what the spec asks for. It is
  right-truncated, and the magnitude is documented: three published vintages of epi week 38 read
  **475** (report-date), **414** (OCHA, from SitRep N°141) and **388** (Africa CDC), with the
  cumulative untouched, and OCHA's own footnote names the mechanism — *"Les variations observées
  intègrent des harmonisations rétrospectives."*

Reading (a) as (b) would understate right-truncation roughly fourfold.

### 6.2 The anchor lost last week is published again — and the profile is refitted, not nudged

Build `results-3020` publishes, in its surveillance table, the **share of eventual reports arriving
within 7 days** of the median onset date: **0.526–0.541 at 30% CrI, 0.500–0.567 at 90%**. Its
repository also documents the shape beyond that: *"Roughly 90% of a bar's eventual total is in by
delay 14–17 days and 95–97% by 20–25 days"*, with `ONSET_REPORT_MAX_DELAY` fixed at 28 days.

The four case-delay parameters were chosen by **grid search** to minimise squared error against
those three anchors, weighting F(7) fourfold:

| | adopted | target |
|---|---|---|
| F(7) | **0.534** | 0.533 |
| F(15) | **0.901** | 0.90 |
| F(22) | **0.963** | 0.96 |

giving `mean = 7.3 d, cv = 0.62, tail_w = 0.07, tail_mean = 25 d`, against last run's
F(7) = 0.505, F(14) = 0.830, F(21) = 0.941. **The whole profile was too slow in the body, not just
at F(7), and the error grew with delay.** The mean falls 8.2 → 7.3 days and the coefficient of
variation 0.74 → 0.62.

Four dated week-41 observations say the pipeline genuinely got faster, which is why the refit is
accepted rather than damped: national sample throughput rose 6% while positivity fell 3.2 points;
N°148 leads with a 33.4% day-on-day increase in samples analysed; contact follow-up above 80%
every comparable day means more cases enter through the fast channel; and isolation occupancy
stabilised (945–978 in CTE) rather than the 100% utilisation reported a week earlier.

**Three dated sources pull the other way**, which is why `mean_log_sd` is only narrowed to 0.12
rather than to the model's own precision: INSP's SE39 bulletin itself concludes *"les retards liés
à la détection de cas ne permettent pas une meilleure évaluation de la situation"*; **Roche
Diagnostics announced on 7 October** that testing demand is outrunning DRC laboratory capacity and
the two instruments it delivered must still be installed, staffed and validated before reaching
Bunia; and the Ituri EDS queue persists (8 deferrals carried into 8 October, 10 still open at the
end of it).

`mean_log_sd = 0.12` spans a mean case delay of 6.0–8.9 days at 90%, i.e. an F(7) of about
0.43–0.64 — still roughly **four times wider** than the model's own 90% CrI on that quantity
(0.500–0.567), which is deliberate: a posterior credible interval conditional on one model's
structure understates the uncertainty a forecaster faces.

Central profiles (`trunc[0..4]`): **cases 0.220, 0.745, 0.928, 0.967, 0.979**;
**deaths 0.174, 0.602, 0.832, 0.920, 0.953**.

### 6.3 Deaths, and what could not be assessed

Deaths are set **2.2 days slower** than cases with a heavier tail (`mean = 9.5 d, cv = 0.70,
tail_w = 0.10, tail_mean = 30 d, mean_log_sd = 0.15`), on a **directly observed mechanism** rather
than a fit: the EDS burial tables carry explicit *"reports de la veille"* queues, and
**Nord-Kivu deferred 48 burials to the next day on 10 October — the largest single-day burial
queue in this series** — on top of 8 Ituri deferrals carried into 8 October with 10 still open at
the end of it. There is no corresponding queue anywhere in the case channel. **The death profile
is therefore not sped up at all this week even though the case profile is.**

Signals that could **not** be assessed:

1. **INSP's onset-basis epidemic curve shows only a rolling window with no cumulative n**, so the
   triangle's *level* cannot be measured from the primary source.
2. **No published death-specific delay distribution exists anywhere.** The death profile is a
   mechanism-based offset, not a fit.
3. **The revision magnitudes in §6.1 are known for one week (38) from two external vintages.** No
   full reporting triangle is published by anyone.
4. The model's own caution on the closest published quantity: its "onsets not yet reported at T"
   (10,609–13,880 at 30% CrI) *"is not a pure backlog: it holds both the reporting backlog and the
   cases surveillance will never confirm"* — i.e. it mixes deliverables 4 and 5 and cannot be used
   directly for either.

---

## 7. Cross-deliverable reconciliation

### 7.1 Numbers ↔ Turning points

**Identical by construction, not merely consistent.** The regime probabilities are the same
200,000 paths of the Numbers distribution, re-read through `classify()` (§3.2). No path is
classified by its median; every path is classified on its own endpoint. `G_NOW` is measured from
the observed series by three estimators that are averaged (§3.1), and the central path's average
weekly rate stays inside `band(h)` of it at every horizon — |+0.0100 − (−0.0356)| = 0.046 against
a +1 band of 0.1244 — which is why `continued_trend` is the modal regime throughout at 0.44–0.52,
and why the Numbers median and the Turning-points mode tell the same story: **a flat epidemic
that drifts very slowly down, with better than one-in-three odds on cases that it turns up
instead.**

The two metrics' different regime shapes trace directly to the Numbers construction:
`G_NOW(deaths) = −0.0157` is nearly flat while deaths are forecast to fall 220 → 209 at +1,
because they are tied to a lagged blend of a case path whose week-40 term (487) drops out of the
window. That is why `peak_decline` on deaths (0.31 at +1) is larger than on cases (0.22), and it
is a statement about the Numbers model, not an extra judgment.

### 7.2 Numbers ↔ Underreporting

The Numbers forecast **reported** counts, so ascertainment enters only through *changes* in
reporting over the window. **Stable ascertainment over the four weeks is assumed and stated**
(§2.4), with the explicit caveat that week 41's positivity-down-on-volume-up pattern suggests
ascertainment *rose* and that the 10 October Ituri reporting gap could clear as a batch.

The reported death-to-case relationship is kept consistent with the two streams' different
ascertainment by tying deaths to cases through the *reported* ratio (0.485) rather than a CFR, and
the two deliverables then agree on the same true CFR from two directions:

```
from the ratio:      0.485 x 0.390 / 0.640            = 0.2955
from the cumulative: (4,368/0.640) / (9,031/0.390)
                   = 6,825 / 23,156                   = 0.2947
```

The reported cumulative CFR in the Numbers forecast drifts **48.367% → 48.372% → 48.388% →
48.396% → 48.422%** across the four horizons — essentially flat, the correct signature of a flat
epidemic in which deaths lag cases only slightly, and inside the 30–60% band this series has used
throughout.

### 7.3 Late reporting ↔ Underreporting

The two **partition** the missing reports: underreporting covers reports that never arrive, late
reporting the delay among reports that do. The spec's joint quantity — the implied share of the
cohort's **true** cases reported by +k, `reporting_rate × (1 − still_unreported_+k)` — is:

| | +1 | +2 | +3 | +4 | limit |
|---|---|---|---|---|---|
| **cases** (rr = 0.390) | 0.291 | 0.362 | 0.377 | 0.382 | → 0.390 |
| **deaths** (rr = 0.640) | 0.385 | 0.532 | 0.589 | 0.610 | → 0.640 |

**This is plausible and it is the check that matters.** Each series converges monotonically on its
own permanent reporting rate and never exceeds it — exactly what "the delay resolves, the
undercount does not" means. Of week 41's true cases, ~29% are confirmed a week after the cohort
closes, ~38% after a month, and the remaining ~61% never will be. For deaths: ~39%, ~61%, and ~36%
never. The deaths curve sits above the cases curve at every horizon *and* converges higher, which
is the same statement as `reporting_rate(deaths) > reporting_rate(cases)` in §5 — the corpse-swab
channel finds fatal cases the passive case channel misses.

The cases curve is **higher at every horizon than last run's** (0.291 against 0.271 at +1) purely
because the delay profile was refitted faster, with the permanent rate unchanged. That is the
correct decomposition: the response got quicker, not more complete.

**Identity check on the published medians** (the spec requires it only approximately, because the
identities hold per scenario and quantiles are taken afterwards):

```
cases   u0 = 0.780   vs   sum(late_+k) + still_+4 = 0.776   (-0.004)
deaths  u0 = 0.826   vs   sum(late_+k) + still_+4 = 0.818   (-0.008)
```

### 7.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers**,
and the assumed backlog arrival is consistent between the two because of the counting convention
in §6.1: in the report-date series a late case enters as a *new* case on its entry date and never
revises the week it belongs to. So a completed reported week is final on that basis — and this
run has the strongest evidence for that claim the series has ever had, because **INSP's own weekly
bulletin reproduces the daily series' difference exactly** (§1.6). No truncation correction is
applied.

**Reading the recent move in light of the late-reporting estimate.** Last week asked whether week
40's high print was real transmission or a cleared week-39 backlog. **With week 40 now corrected
upward to 487 it was, if anything, larger than it looked** — and week 41's fall of 12.1% came with
*rising* sample volume, so it is not a reporting slowdown. The faster delay profile adopted here
(mean 8.2 → 7.3 days) is itself a statement that the pipeline accelerated in week 41, which means
a *larger* share of week 41's own onsets is already in its reported count than was true of week
40's. **That cuts the apparent fall**: part of the 12.1% is week 40 having been inflated by
slower-arriving week-39 onsets that week 41 no longer carries.

This is the strongest argument in this run for not extrapolating week 41's decline, and it is one
of the reasons the central path is flat rather than declining. It is also why the Ituri
surveillance gap of 10 October is carried in the **upper tail** rather than the median: a province
that stops transmitting data for a day is how this series produced 3 October's +102.

### 7.5 Spillover ↔ the rest

Same anchor, same hotspot read, and a **mechanical** link rather than a narrative one: each
neighbour's weekly importation hazard is `H_i · (C_k/C_0)^0.85` evaluated on the *same simulated
case paths* as Numbers and Turning points (§4.3). Three consequences:

- The **flat** central path of §2 barely decays any neighbour's probability — the main reason the
  levels rise this week even before the per-neighbour evidence is applied.
- The `reacceleration` paths of §3, now 0.32–0.35 on cases, are the paths on which every
  neighbour's hazard is highest, so the spillover numbers already contain the turning-point
  uncertainty, and more of it than last week.
- `ANY_NEIGHBOUR` is the **path fraction** with ≥1 event, so the positive dependence induced by
  that shared driver is built in rather than assumed away.

The elasticity is **lowered** to 0.85 precisely because the DRC trajectory *near each border*
diverged from the national one this week: **Uganda** gets a cooling Ituri (×0.771) and a flat
Nord-Kivu but two corpse interceptions at its own border points and the Kenya transit;
**South Sudan** gets a Haut-Uélé that held at ~20/week with Wamba's largest single day;
**CAR** gets Bas-Uélé going 10 → 13 with a new health zone, against a national series that fell;
**Republic of the Congo** gets Tshopo 50 → 59 on the river; **Rwanda** gets a Nord-Kivu that
stopped accelerating and a Goma still at one case; **Burundi** gets Sud-Kivu's dormancy;
**Tanzania, Zambia, Angola** get only the long-distance channel. A uniform elasticity near 1 would
have cut CAR, South Sudan and RoC on a national decline their own adjacent provinces did not
share.

---

## 8. Register: what changed, and the pharmaceutical check

### 8.1 Scoring the 2026-10-06 run

| target | forecast (median) | realised | ratio | inside 50%? | inside 90%? |
|---|---|---|---|---|---|
| week 41 new cases | 440 (50%: 382–506; 90%: 310–619) | **428** | **0.973** | **yes** | **yes** |
| week 41 new deaths | 214 (50%: 188–242; 90%: 157–289) | **220** | **1.028** | **yes** | **yes** |
| cumulative cases @ 11 Oct | 9,012 (90%: 8,882–9,191) | **9,031** | 1.002 | yes | yes |
| cumulative deaths @ 11 Oct | 4,365 (90%: 4,308–4,440) | **4,368** | 1.001 | yes | yes |
| anchor @ 4 Oct (imputed weekend) | 8,572 / 4,151 | **8,603 / 4,148** | — | — | — |
| week 40 total (imputed weekend) | 456 / 227 | **487 / 224** | — | — | — |

**This is the best scoring run in the series' history on both metrics**, and it came immediately
after the worst. The retired directional weighting, the widened bands and the changed `G_NOW`
estimator all did what they were introduced to do. What changed as a result:

| change | parameter | from → to |
|---|---|---|
| the blend gains a fifth candidate | the published model's +1 median | — → **614 at weight 0.10** |
| central path flattens | `MU_DRIFT` | −0.0305 → **+0.0100** |
| long-run attractor softened | `G_LONG` | −0.055 → **−0.040** |
| **bands held, not narrowed** | `TAU_DRIFT` / `SIGMA_LEVEL` / `NB_SIZE_CASES` | 0.150 / 0.100 / 110 — **unchanged** |
| regime estimator widened | `G_NOW` | 2 windows → **3 windows**; cases −0.0675 → −0.0356, deaths −0.0688 → −0.0157 |
| regime band | `TREND_BAND` | 0.055 → 0.058 |
| death ratio | `RATIO_0` | 0.477 → 0.485; `RATIO_SD`/`RATIO_WEEK_SD` 0.070/0.080 → **0.062/0.062** |
| spillover re-levelled | `EXPOSURE_ELASTICITY` | 0.90 → **0.85**; Uganda 0.0245 → **0.0320**; CAR 0.0095 → **0.0115**; `ANY` imported +4 0.276 → **0.325** |
| ascertainment | `REPORTING_RATE` | **unchanged** at 0.390 / 0.640; case hi90 0.590 → 0.575 |
| delay refitted to a republished anchor | `DELAY["cases"]` mean / cv / `mean_log_sd` | 8.2 → **7.3** d / 0.74 → **0.62** / 0.15 → **0.12** |

### 8.2 Corrections to earlier runs in this series

1. **Week 40 is corrected** from the imputed 456 / 227 to the observed **487 / 224**, and its
   anchor from 8,572 / 4,151 to **8,603 / 4,148**. The 2026-10-06 run's statement that SitReps
   N°142 and N°143 "do not exist" was **wrong**: both were published, and N°142 is served under a
   filename outside the pattern that run probed (§1.2).
2. **The 2026-09-29 run's score worsens** as a consequence, from the 1.369 published to **1.463**.
   It remains the worst miss in the series.
3. **Weeks 36–40 were recomputed from the primary daily series and reproduce the published values
   exactly** (week 40 excepted, per 1). Weeks 33–35 are carried forward and **could not be
   re-verified** — SitReps N°094–N°100 are no longer served by `insp.cd`.
4. **The weekly series remains vintage-dependent on the occurrence basis** (§6.1), while the
   report-date series this run forecasts is now confirmed revision-free by INSP's own weekly
   bulletin (§1.6).
5. Retractions made by earlier runs — the September "newly affected health zones" list, the
   Africa CDC "30–40%" provenance, the community-death-share figures, the health-worker CFR
   denominator, and the late-reporting mis-specification — all **stand and are carried forward**.

### 8.3 The pharmaceutical check

Per the spec, no pharmaceutical-driven change in incidence is assumed, and this run **verifies**
rather than assumes it.

- **There is no licensed vaccine and no licensed specific therapeutic for Bundibugyo ebolavirus**
  (WHO DON619, 8 Oct 2026; ECDC CDTR week 41, 9 Oct 2026). Ervebo is rVSV-ZEBOV, a *Zaire*
  ebolavirus vaccine, used off-label here; WHO's position on cross-protection is that the evidence
  is insufficient for programmatic use and that it be used within a research protocol.
- **Uptake is frontline-worker only and in stockout.** About **7,775** health and frontline
  workers were vaccinated by 7 October against **8,978 confirmed cases**, plus 848 under the
  **BRAVO protocol, which is suspended for supply**. INSP N°149: *"En Ituri, la vaccination des
  PPL et l'étude de l'immunité croisée avec la souche BDBV restent suspendues dans l'attente de
  l'approvisionnement en vaccin Ervebo par le PEV national."* Bas-Uélé's stock is **zero doses**
  at 11.4% of its priority target; Haut-Uélé has used 399 of 500 doses received. **No ring
  vaccination of contacts is described anywhere**, and the ring-vaccination platform trial
  (NCT07842107) is a trial, not a programme.
- **BDBV-specific candidates are in Phase Ib in Uganda**, not DRC: Oxford ChAdOx1-BDBV from
  6 October and a Moderna candidate approved 7 October. Therapeutic trials in DRC (PARTNERS,
  ORACLE, EBO-PEP, obeldesivir PEP) have reached **439 people with experimental treatment of whom
  40 confirmed cases, and 399 with post-exposure prophylaxis** since the outbreak began.

**Conclusion: the pharmaceutical contribution to incidence over the next four weeks is effectively
zero, in both directions.** The Ituri suspension is real and is evidence of a response whose
logistics are failing, but a programme that has reached ~7,775 frontline workers with a
*Zaire*-targeted vaccine of unproven cross-protection cannot mechanically move a 428-case week in
either direction. Week 41's fall is therefore **non-pharmaceutical** — better contact follow-up,
more testing, and a cooling Ituri.

---

## 9. Self-check

Run `python3 reasoning/code/validate_2026_10_13.py` — it exits non-zero on any violation and
reports **"All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160 rows)."**

| deliverable | rows | checks enforced |
|---|---|---|
| numbers | **16** | header exact; 19 quantiles ascending; non-negative integers; cumulative ≥ anchor at every quantile and non-decreasing across horizons at every quantile; `+1` cumulative = anchor + `+1` new **at every quantile** |
| turning_points | **40** | header exact; probabilities ∈ [0,1] at 2 dp; `continued_trend + any_substantial_change = 1`; `any_substantial_change = plateau + peak_decline + reacceleration` |
| spread | **80** | header exact; 3 dp; 9 neighbours + `ANY_NEIGHBOUR`; non-decreasing across +1..+4; `local ≤ imported` at every horizon; `maxᵢ pᵢ ≤ ANY ≤ min(1, Σᵢ pᵢ)` on the **published rounded** values |
| underreporting | **6** | header exact; no horizon columns; 3 dp (rates) / 2 dp (factor); ascending; `reporting_rate ∈ (0,1]`; `underreporting_rate[q] = 1 − reporting_rate[rev q]` and `underreporting_factor[q] = 1/reporting_rate[rev q]` within the double-rounding budget |
| future_underreporting | **18** | header exact; 3 dp; fractions ∈ [0,1]; ascending; `horizon = 0` only for `unreported_this_week`, keyed to `current_week_ending`; `still_unreported` non-increasing in k and ≤ `unreported_this_week` **at every quantile level** |

Shared-frame columns (`forecast_date` = 2026-10-13, `anchor_date` = 2026-10-11) are identical
across all five CSVs, and `days_from_anchor` / `horizon_date` match the horizon label in all four
horizon-bearing files. The `ANY_NEIGHBOUR` bounds hold with margin at every horizon
(imported +4: 0.124 ≤ 0.325 ≤ 0.382; local +4: 0.031 ≤ 0.113 ≤ 0.118).

**One published value deserves a reader's note:** `0.000` in the spread CSV (Tanzania, Zambia and
Angola local transmission at +1, and Zambia/Angola at +2) means **below 0.0005, not zero**.

**A second: `plateau` printing 0.00 at +2..+4 is a real probability, not a missing value.** §3.3
gives the arithmetic and the reason.

---

## 10. Summary

The DRC BDBV epidemic fell **12.1%** in epi week 41, to **428 confirmed cases / 220 confirmed
deaths** (six days observed, Sunday imputed) against week 40's **now fully observed 487 / 224** —
and the fall is clean, because **test positivity dropped 18.2% → 15.0% while sample volume rose
6%**, with Nord-Kivu down 2.9 points on 20% *more* testing, and contact follow-up above 80% on
every comparable day for the first time in this series. Against that, **the epidemic has not
declined at all over the last month** (wk38+39 = 858 cases → wk40+41 = 915, +6.6%; the death
series is flat at 222, 192, 224, 220), geographic breadth rose from 37 to 39 active health zones
with a new one in Bas-Uélé facing CAR, and the published real-time model at the **same 10 October
data cut** now puts `R_T` at **1.12 with P(R_T > 1) = 0.75** and forecasts **614** cases for the
week to 17 October against this run's 431. This run therefore forecasts a **flat epidemic** — a +1
median of **431 cases / 209 deaths** and a cumulative of **10,741 / 5,201 by 8 November** — with
bands **held at last week's width rather than narrowed**, because a 42% disagreement with the only
published model is forecast uncertainty; that model's own skill diagnostics put it 2.4–5.5× worse
than persistence on this exact stream with a documented upward bias, which is why it enters the
blend at weight 0.10 and not more. Against the anchor, roughly **61% of true cases and 36% of true
deaths are never reported as confirmed**, implying ~23,156 true cases and ~6,825 true deaths at an
implied true CFR of ~29.5% — held unchanged because mildly positive field evidence was cancelled
by the model's newly published ascertainment parameter (median ≈0.376), whose 90% interval
(0.251–0.532) now nearly coincides with this deliverable's (0.248–0.575) after eleven weeks of
disagreement. **Spillover risk is raised about 18%**, to a **32.5%** chance that any of the nine
neighbours reports an imported case within four weeks, because the sixteen-week export drought
ended — **Kenya confirmed an imported case on 6 October in a patient who reached Nairobi by road
through Kampala** — and because Bas-Uélé reactivated with a new health zone facing CAR.

**The five are mutually coherent.** Turning points are the Numbers distribution re-read path by
path, not a separate judgment — including the otherwise surprising result that a *downward*
turning point is more likely in deaths (0.31 at +1) than in cases (0.22), which follows
mechanically from a flat observed death series being tied to a case path whose week-40 term drops
out. Spillover runs on the same simulated case paths, so the national trajectory and its
uncertainty propagate into every neighbour's probability and into `ANY_NEIGHBOUR`'s dependence
structure. Underreporting and Numbers agree on the same true CFR from two directions (0.2955 from
the reported death-to-case ratio, 0.2947 from the cumulative counts). Late reporting and
underreporting partition the missing reports exactly, with `reporting_rate × (1 − still_+k)`
converging monotonically on each metric's permanent rate and never exceeding it. And the week-41
fall is read consistently across Numbers and late reporting: because the delay profile was
refitted *faster* against a republished anchor, part of the apparent 12.1% drop is week 40 having
carried slower-arriving week-39 onsets that week 41 no longer does — which is one of the two main
reasons the central path is flat rather than declining.

---

## 11. Source index

**Primary (DRC national).** INSP daily SitReps N°136–N°149, `insp.cd` — full table with URLs,
report dates, publication dates and counts at §1.1. INSP weekly epidemiological profile SE39
(uploaded 2026-10-12): `https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE39_2026.pdf`

**International agencies.**
WHO Disease Outbreak News DON619, 8 Oct 2026 — `https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619`;
DON618, 25 Sep 2026 — `https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618`;
WHO AFRO Weekly External Situation Report 21, 4 Oct 2026 — `https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-5`;
ECDC CDTR week 41, 9 Oct 2026 — `https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-41-2026.pdf`;
US CDC *Ebola Outbreak: Current Situation*, updated 9 Oct 2026 — `https://www.cdc.gov/ebola/situation-summary/index.html`;
Africa CDC BVD Situational Report Exec Brief 132, 5 Oct 2026 — `https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-october-2-2026`;
Africa CDC Brief 131, 1 Oct 2026 — `https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-october-1-2026`.

**Models.**
epiforecasts `BVDOutbreakSize` build `results-3020`, released 2026-10-12, data cut 2026-10-10 —
`https://github.com/epiforecasts/BVDOutbreakSize/releases/tag/results-3020`, site
`https://epiforecasts.io/BVDOutbreakSize/stable`;
Fanelli et al., medRxiv v2, 4 Sep 2026 — `https://www.medrxiv.org/content/10.64898/2026.07.21.26358330v2.full.pdf`;
Lancet Infect Dis recalibrated stochastic model, 25 Jun 2026 — `https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext` (403-blocked; figures second-hand);
hierarchical Bayesian Rt, medRxiv, 11 Sep 2026 — `https://www.medrxiv.org/content/10.64898/2026.08.19.26360792v2.full`;
phylodynamic Rt, virological.org, genomes to 6 Sep 2026 — `https://virological.org/t/reproduction-number-of-the-2026-bundibugyo-virus-disease-outbreak-over-time-phylodynamic-estimates-from-genomes-collected-up-to-6-september-2026/1047`;
CDC MMWR early-outbreak R₀ — `https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm`.

**Operational and field.**
Roche Diagnostics laboratory-capacity statement, 7 Oct 2026 — `https://www.prnewswire.com/news-releases/roche-diagnostics-delivers-laboratory-equipment-to-support-ebola-testing-in-drc-302900520.html`;
MSF via Al Jazeera, 11 Oct 2026 — `https://www.aljazeera.com/news/2026/10/11/ebola-spreads-in-eastern-drc-as-kenya-confirms-imported-case`;
CNN on the Kenya case, 10 Oct 2026 — `https://www.cnn.com/2026/10/10/africa/kenya-ebola-cross-border-spread-intl`;
IGAD–Kenya preparedness meeting, 9 Oct 2026 — `https://igad.int/igad-and-kenya-step-up-ebola-preparedness-and-response-after-imported-bundibugyo-case/`;
Uganda outbreak closure, WHO AFRO, 27 Aug 2026 — `https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown`;
ring-vaccination platform trial NCT07842107 — `https://clinicaltrials.gov/study/NCT07842107`;
Africa CDC–WHO Joint Continental Preparedness and Response Plan — `https://khub.africacdc.org/records/resource/bundibugyo-ebola-virus-continental-preparedness-and-response-plan`;
IOM Multi-Country Situation Report No. 20 (2 Oct 2026, data to 27 Sep; the latest in the series) —
`https://reliefweb.int/report/democratic-republic-congo/iom-multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-20-21-27-september-2026`.

**Rejected after direct check:** Wikipedia's "9,000 cases / 4,339 deaths as of 11 October"
(unsupported; its own provincial table sums to the 10 October figure of 8,978); `ebolamap.org`
(self-contradictory); `outbreaktracker.live` (stale at early September). See §1.9.
