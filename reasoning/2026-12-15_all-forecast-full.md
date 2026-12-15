# BDBV 2026, DR Congo — forecast run of 2026-12-15

**Anchor: Saturday 12 December 2026 — 13,210 confirmed cases / 6,598 confirmed deaths.**
Source: INSP SitRep N°212/MVE-BDBV/12/12/2026, data of 12 December, published
13 December, file uploaded to insp.cd at **2026-12-13T21:12:04**
([PDF](https://insp.cd/wp-content/uploads/2026/12/SitRep_N212_12-12-2026_VF.pdf),
[landing page](https://insp.cd/sitrep-n212-mve-bdbv-12-12-2026/)).

**The anchor week is 452 confirmed cases and 266 confirmed deaths** — cases up 2.7 %,
deaths down 3.6 %. The reported death-to-case ratio fell from 0.627 to 0.589, so the
record-wide divergence the previous run reported has partly closed.

**The previous run's +1 was an exact hit.** It forecast 452 cases against an observed 452,
and a +1 cumulative case median of **13,210 against an observed 13,210**. Its +1 death median
was 262 against 266. The 2026-11-17 run's **+4** median was 450 against 452 — two cases at
twenty-eight days.

Everything below is produced by `reasoning/code/run_2026_12_15.py`, which imports the shared
Monte-Carlo engine `reasoning/code/bdbv_model.py`. **No CSV value is typed anywhere**: every
published number is an output of that code, and every judgment call is a named parameter whose
dated evidence sits in the comment directly above it. Re-check with
`reasoning/code/validate_2026_12_15.py`.

```sh
python3 reasoning/code/run_2026_12_15.py        # build the five CSVs
python3 reasoning/code/validate_2026_12_15.py   # re-check every constraint
```

## The five output paths

| Deliverable | Path | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-15_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-15_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-15_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-15_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-15_full.csv` | 18 |

**Shared frame, identical across all five files:** `forecast_date` 2026-12-15, `anchor_date`
2026-12-12, `country`/`source_countries` DRC, horizons +1…+4 at `days_from_anchor` 7/14/21/28
and `horizon_date` 2026-12-19, 2026-12-26, 2027-01-02, 2027-01-09. `current_week_ending`
(late reporting only) 2026-12-12.

**Neighbour set (nine land neighbours):** Uganda, South Sudan, Central African Republic,
Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola — plus `ANY_NEIGHBOUR`.
Kenya and Nigeria are excluded (no DRC land border) despite both having had confirmed cases.
Tanzania's frontier runs across Lake Tanganyika with no land crossing but it is a neighbour on
the spec's definition and is kept.

---

## 1. The data

### 1.1 The daily chain through the anchor week

Every figure read from its own PDF with `pdftotext -layout`; each report identified by the data
date printed **inside** the PDF. Upload timestamps are `date_gmt` from
`https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc`.

| Data date | SitRep | Published | Uploaded (GMT) | Cum cases | Cum deaths | Stated 24 h | Community | CTE | Contact f/u |
|---|---|---|---|---|---|---|---|---|---|
| Sat 05/12 | N°205 | 06/12 | 2026-12-07T08:56:21 | 12,758 | 6,332 | 90 | 30 | 13 | 81.0 % |
| Sun 06/12 | N°206 | 07/12 | 2026-12-08T15:59:05 | 12,840 | 6,384 | 82 | 36 | 16 | 75.0 % |
| Mon 07/12 | N°207 | 08/12 | 2026-12-09T08:07:50 | 12,888 | 6,416 | 48 | 15 | 17 | 81.2 % |
| Tue 08/12 | N°208 | 09/12 | 2026-12-10T07:07:35 | 12,956 | 6,445 | 68 | 15 | 14 | 81.6 % |
| Wed 09/12 | N°209 | 10/12 | 2026-12-10T20:46:36 | 13,037 | 6,495 | 81 | 35 | 15 | 83.8 % |
| Thu 10/12 | N°210 | 11/12 | 2026-12-12T06:13:47 | 13,105 | 6,545 | 68 | 27 | 23 | 80.0 % |
| Fri 11/12 | N°211 | 12/12 | 2026-12-13T08:59:51 | 13,158 | 6,575 | 53 | 15 | 15 | 82.8 % |
| **Sat 12/12** | **N°212** | **13/12** | **2026-12-13T21:12:04** | **13,210** | **6,598** | **52** | **14** | **9** | **82.0 %** |

File names (N°208 uses the older `MVEBDB` pattern):
`SitRep_N206_06-12-2026_VF-1.pdf`, `SitRep_N207_07-12-2026_VF.pdf`,
`SitRep_MVEBDB_208_08_12_2026-1-1.pdf`, `SitRep_N209_09-12-2026_VF.pdf`,
`SitRep_N210_10-12-2026_VF.pdf`, `SitRep_N211_11-12-2026_corrige_VF.pdf`,
`SitRep_N212_12-12-2026_VF.pdf`, all under `https://insp.cd/wp-content/uploads/2026/12/`.

**Arithmetic checks, all asserted in code:**

* All seven case transitions equal each report's own stated 24 h count: **82 48 68 81 68 53 52 = 452**.
* All seven death transitions equal the stated community + CTE split: **52 32 29 50 50 30 23 = 266**
  (community 157, CTE 109). **No defect this week.**
* The eight-province Tableau 1 sums exactly to the printed national cumulative on **all eight days**.
* Tableau 2's zone columns sum exactly to their printed province rows in both bracketing reports:
  Ituri 29 rows → 8,590/4,089; Nord-Kivu 18 zones → 3,863/2,212.
* The 493 unallocated Ituri deaths ("A ventiler") are **frozen at 0 cases / 493 deaths** in both
  bracketing reports — a **thirty-seven-day freeze** — so they contributed exactly zero to the week.
* N°209 was uploaded twice; the two files are md5-identical (`0626b449…`), a duplicate upload, not
  a correction.

**N°213 (data of Sunday 13 December) had not been published at this cutoff.** Verified two ways:
the media endpoint filtered `after=2026-12-05` returns nothing newer than N°212's upload, and the
posts endpoint's newest post is N°212's landing page at 2026-12-13T21:13:32.

**Three printing defects found and not used** (recorded so a reader can see they were looked for):

1. N°208's prose says "68 nouveaux cas … **contre 58 la veille** (17,2 %)". The previous day
   printed **48**. The cumulative figures are unaffected (12,888 + 68 = 12,956) and this file uses
   the cumulative chain, so the typo changes nothing.
2. N°208's Tableau 1 total row prints "69/167 (41,3 %)" for zones touched where its own body text
   and every other report print 69/178 (38,8 %).
3. N°212's Haut-Uélé laboratory paragraph is internally contradictory (16 vs 63 samples). No
   Haut-Uélé sample count is taken from it.

**And one standing warning printed by INSP itself in all seven reports:**

> « Un travail sur l'harmonisation et la conciliation des données est en cours de réalisation entre
> l'équipe du pilier Gestion des Données et les provinces de l'Ituri et de Tshopo. Une réunion
> d'harmonisation avec les parties prenantes sera tenue pour validation. »

**A retrospective restatement of Ituri and Tshopo is explicitly anticipated.** This outbreak has
done it before in both directions (§2.4). It is not in the central path; the upper tail is left
room for it via `RATIO_MAX`.

**Probable and suspected cases.** No "probable" category appears anywhere in these SitReps; all
national cumulative figures are confirmed only. US CDC states plainly that "probable cases are
shown as 0 because the DRC Ministry of Health does not include them in official reporting" and
that suspected cases and deaths are "temporarily excluded from the count pending investigation and
data standardization"
([cdc.gov/ebola/situation-summary](https://www.cdc.gov/ebola/situation-summary/index.html),
updated 14 December 2026). So confirmed = total on the published basis and the spec's target is
unambiguous. Suspected cases appear only as operational counts: N°212 records 4,787 alerts
verified (100 %), of which 447 (9.3 %) were validated as suspected cases.

### 1.2 Independent corroboration of the anchor

The **US CDC page updated 14 December** gives a 12 December headline of **13,241 confirmed /
6,602 deaths across all countries**, with a country table on a 9 December vintage. Subtracting
the non-DRC rows from the headline — Kenya 9/2, Nigeria 1/0, Uganda 20/2, France 1/0, i.e. 31
cases and 4 deaths — gives **13,210 / 6,598, exactly this run's anchor.** The apparent
inconsistency on that page (its own country table sums to 13,068/6,499) is a mixing of vintages
and resolves completely.

Three further sources reproduce the chain exactly on their own data dates: WHO DON632 (4 December,
data to 2 December) 12,550/6,209; Africa CDC situational report 191 (2 December) the same figures;
Africa CDC's 11 December update, DRC 13,037 at 9 December; ECDC's 10 December weekly update
12,956/6,445 at 8 December. **The INSP chain is being transcribed faithfully by WHO, ECDC and
Africa CDC.**

### 1.3 The weekly series (Sunday–Saturday, report-date basis)

| Week ending | Cases | Deaths | Ratio |
|---|---|---|---|
| 2026-09-05 | 563 | 264 | 0.469 |
| 2026-09-12 | 596 | 300 | 0.503 |
| 2026-09-19 | 472 | 224 | 0.475 |
| 2026-09-26 | 395 | 202 | 0.511 |
| 2026-10-03 | 477 | 213 | 0.447 |
| 2026-10-10 | 434 | 222 | 0.512 |
| 2026-10-17 | 477 | 225 | 0.472 |
| 2026-10-24 | 509 | 280 | 0.550 |
| 2026-10-31 | 503 | 262 | 0.521 |
| 2026-11-07 | 453 | 220 | 0.486 |
| 2026-11-14 | 456 | 245 | 0.537 |
| 2026-11-21 | 445 | 242 | 0.544 |
| 2026-11-28 | 497 | 246 | 0.495 |
| 2026-12-05 | 440 | 276 | 0.627 |
| **2026-12-12** | **452** | **266** | **0.589** |

One historical Saturday is missing — 3 October, N°142 was never published — and is **not imputed**:
the fortnight 26 Sep – 10 Oct is observed at both ends and split using INSP's own published SE40
weekly figure (434/222 for the week ending 10 October), so the pair is observed exactly and no
window used below starts inside it.

**No independent INSP weekly cross-check is available this run, and that is a loss worth naming.**
The CNC weekly deck is still at **SE47** (uploaded 2026-12-07T08:51:59, covering 22–28 November,
[PDF](https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf),
[post](https://insp.cd/semaine-epidemiologique-47-reunion-du-02-decembre-2026/)). **SE48 and SE49
do not exist at this cutoff.** For the last two runs this file could check its differenced
cumulative chain against INSP's own independently compiled weekly figure; this week it cannot.
The loss also costs deliverable 5 one of its three estimators (§7).

### 1.4 Is the picture a grid artefact? No — but the check disagrees on magnitude

The Saturday-Friday series, extended by 13,158 − 12,668 = **490 cases** and 6,575 − 6,289 =
**286 deaths** (N°204 → N°211), gives a **much stronger week** than the Sunday grid: **+18.4 % on
cases where the Sunday grid has +2.7 %.** The reason is purely which Saturday the 90-case day of
5 December and the 52-case day of 12 December fall on.

The **sign structure is unchanged** — Friday-grid case slopes +1.10 % / +0.57 % / −0.83 % per week
over 4/6/8 weeks, death slopes +5.43 % / +4.50 % / +0.81 % — i.e. deaths up on every window on
both grids. But anyone reading a single week off the Friday grid would see a surge where the
Sunday grid sees a flat week. **This run forecasts the Sunday grid**, because that is INSP's own
epi-week convention and what is scored. This is also the whole explanation of the one poor score
in §2 (the 2026-11-24 run's +3, on the Friday grid, at ratio 1.161).

### 1.5 The epicentre: Nord-Kivu consolidates

| Province | Cases 5→12 Dec | Δ | Deaths 5→12 Dec | Δ | CFR 12 Dec |
|---|---|---|---|---|---|
| Ituri | 8,420 → 8,590 | **+170** | 3,994 → 4,089 | **+95** | 47.6 % |
| **Nord-Kivu** | 3,593 → 3,863 | **+270** | 2,042 → 2,212 | **+170** | **57.3 %** |
| Haut-Uélé | 597 → 608 | +11 | 251 → 252 | +1 | 41.4 % |
| Tshopo | 120 → 121 | +1 | 38 → 38 | 0 | 31.4 % |
| Sud-Kivu, Bas-Uélé, Sud-Ubangi, Nord-Ubangi | unchanged | 0 | unchanged | 0 | — |
| **Total** | **12,758 → 13,210** | **+452** | **6,332 → 6,598** | **+266** | **49.9 %** |

Nord-Kivu took **59.7 % of cases and 63.9 % of deaths**, up from 57.5 % / 60.9 %. Ituri still holds
65.0 % of cumulative cases but is no longer where the epidemic is growing.

**Zone increments, Nord-Kivu:** Beni **+127/+78**, Katwa +31/+29, Mutwanga +25/+20, Oicha +22/+11,
Musienene +13/+5, Kalunguta +11/+7, Kyondo +10/+1, Butembo +9/+7, Mabalako +9/+4, Vuhovi +6/+3,
Masereka +4/0, Lubero +3/+5. **Biena, Goma, Kayna, Kibirizi, Alimbongo and Manguredjipa took
nothing**, so the twelve Kasindi-corridor zones took *all* of Nord-Kivu's growth.

**Zone increments, Ituri:** Mandima +33/+24, Bunia +30/+15, Rwampara +30/+19, Nizi +20/+3,
Mambasa +17/+13, Lolwa +12/+1, Lita +7/+7, Mangala +7/+7, Mongbwalu +7/+4, Fataki +3/0,
Komanda +3/+1, Bambu +1/0, Nia-Nia 0/+1. **Aru, Ariwara, Aungba, Logo, Mahagi and Tchomia — every
Uganda-facing Ituri zone — took zero.**

**Haut-Uélé:** Wamba +5, Watsa +4 (and the province's only death), Isiro +1, Pawa +1. Dungu and
Gombari, the two zones physically on the South Sudan border, took zero for a second week.
**Tshopo:** Makiso-Kisangani 49 → 50, on 9 December, its first case in two weeks.

**Beni alone**: 28.1 % of the national week's cases and 29.3 % of its deaths, a one-week reported
death-to-case ratio of **0.614** (down from 0.82) and a **cumulative case-fatality of 65.3 %**
(880/1,347). N°212 flags it explicitly: Beni took 8 of the day's 14 community deaths.

**Derived border-facing counts** (all computed from the same zone deltas, so §5 cannot disagree
with §1):

| Axis | This week | Last week |
|---|---|---|
| Kasindi corridor (12 zones) | **270 cases, 38.6/day (+12.0 %)** | 241, 34.4/day |
| Butembo–Lubero–Kanyabayonga axis (toward Rutshuru/Rwanda) | **70** | ~40 |
| Uganda-facing Ituri (6 zones) | **0** | 1 |
| Haut-Uélé (South Sudan-facing) | 11 | 14 |
| Tshopo (Rep. of the Congo-facing) | 1 | 2 |
| CAR-facing (Nord-Ubangi + Bas-Uélé + Sud-Ubangi) | **0** (4th week) | 0 |
| Rwanda-facing zones (Kibirizi, Goma, Kayna, Alimbongo) | **0** | 0 |
| Sud-Kivu (Burundi-facing) | **0** | 0 |

**No new health zone was touched on any of the seven days** — every one of N°206–N°212 prints
« Aucune nouvelle zone de santé touchée au cours des dernières 24 heures » — and the count held at
**69/178 (38.8 %)**, 249/3,104 health areas, all week. **Third consecutive week with no geographic
extension.** From N°207 onward every report states **19 health zones have reached ≥42 days with no
new confirmed case and 5 more are at 22–42 days.**

### 1.6 The surveillance pipeline — and a reporting change that costs an indicator

**N°205 printed a consolidated national laboratory line. N°206 through N°212 dropped it**, printing
only province-level laboratory figures. **No national sample count or national positivity exists
for the anchor week**, and the provinces are not summed into a pseudo-national total here, because
they print "received" and "analysed" on different bases and one paragraph is garbled.

What is available is the better indicator anyway, since Nord-Kivu is now 60 % of the epidemic:

| | 6 Dec | 7 Dec | 8 Dec | 9 Dec | 10 Dec | 11 Dec | 12 Dec |
|---|---|---|---|---|---|---|---|
| Nord-Kivu samples analysed | 253 | 181 | 290 | 299 | 210 | 259 | **300** |
| Nord-Kivu **new-sample positivity** | **19.4 %** | 23.7 % | 15.0 % | 11.0 % | 15.0 % | 9.5 % | **6.7 %** |
| Ituri samples analysed | 237 | 189 | 270 | 244 | 206 | 259 | 241 |
| Contact follow-up | 75.0 % | 81.2 % | 81.6 % | 83.8 % | 80.0 % | 82.8 % | 82.0 % |

**Nord-Kivu's new-sample positivity fell from 19.4 % to 6.7 % on a rising sample count.** That is
the single clearest surveillance signal in this run. **Ituri's death-sample positivity collapsed to
1.4 % (1 of 69) on the anchor day**, against 17–28 % earlier in the same week; its living-case
positivity went 17.8 % → 12.7 %.

A counter-reading is carried rather than netted: a falling positivity is *also* what pure reporting
attrition looks like if sampling has shifted toward low-yield contacts. The two readings are
separated by the case count, which did **not** fall — so this run reads it as yield, not attrition.

Other pipeline measures: contact follow-up weekly mean **80.91 %** against 80.94 % last week — flat
to three significant figures, after a 75.0 % dip on 6 December. WHO DON632 records 81 % over 21
days against a 95 % target; Africa CDC's 7 December sitrep has 81.2 % nationally with Nord-Kivu
worst at 76.8 %. All three agree. ~4,800 alerts verified a day, 9–11 % validated as suspects.
Frontline health workers affected: 225 on 7 December, **272** from 8 December and flat after — a
step of that size in one report is more likely a recount than five days of infections, and is read
as such.

**Post-mortem share of new cases 39.1 % → 34.7 %; community share of deaths 62.3 % → 59.0 %.**
Community deaths are swab-positive corpses that enter the count as confirmed cases on the day they
are swabbed, so the first ratio directly measures how much of the epidemic is found only at death.
The WHO Director-General independently told the Security Council on 9 December that **"six in ten
deaths occur outside treatment centres"** — 0.59 on INSP's own daily split that same week.

### 1.7 The Sunday effect, re-measured — and it reversed

The previous run introduced `HOLIDAY_SHADE` and derived its size from a **two-observation** estimate
that a Sunday runs at 0.82 of a normal day. **The third observation contradicts the first two:**

| Week ending | Sunday | Mean of other six | Ratio |
|---|---|---|---|
| 28 Nov | 65 | 72.0 | 0.903 |
| 5 Dec | 48 | 65.3 | 0.735 |
| **12 Dec** | **82** | **61.7** | **1.330** |

**Mean 0.989 — on three observations there is no Sunday effect at all.** This is acted on in §3.4.

---

## 2. How the previous forecasts scored

Four published forecasts become scoreable at this cutoff, at four different horizons.

| Run | Horizon | Week ending | Metric | Median | Observed | Ratio |
|---|---|---|---|---|---|---|
| 2026-12-08 | **+1** | 2026-12-12 | cases | 452 | **452** | **1.000** |
| | | | deaths | 262 | 266 | 1.015 |
| 2026-12-01 | +2 | 2026-12-12 | cases | 472 | 452 | 0.958 |
| | | | deaths | 236 | 266 | 1.127 |
| 2026-11-24 | +3 | 2026-12-11 (Friday grid) | cases | 422 | 490 | 1.161 |
| | | | deaths | 226 | 286 | 1.265 |
| 2026-11-17 | **+4** | 2026-12-12 | cases | 450 | **452** | **1.004** |
| | | | deaths | 240 | 266 | 1.108 |

The 2026-12-08 run's **+1 cumulative case median was 13,210 against an observed 13,210** — exact —
and its +1 cumulative death median 6,594 against 6,598. Its PIT values were 0.500 on cases and
0.533 on deaths.

The four windows overlap heavily, so they are **not four independent observations**; each scores a
different published forecast and the dependence is disclosed wherever the calibration is used.
The one poor score (2026-11-24 +3) is a **grid effect**, not a model failure: that forecast was made
on the Saturday-Friday grid, and the Friday-grid week captured both the 90-case Saturday and the
82-case Sunday (§1.4).

**The external models are also scoreable, and both missed high.** epiforecasts' `results-3622`
forecast **556** confirmed cases (90 % 410–750) for its own Friday-to-Friday week 4–11 December;
observed on that exact grid: **490**. Ratio 0.881 — inside its own interval this time, but 13 %
high, its second consecutive overshoot. Its death forecast of 272 against 286 was 5 % *low*.
The hub's 2026-12-05-round ensemble gave 500.5 by onset for the week ending 12 December, which last
run converted to 508.3 on a report basis against an observed 452: **12.5 % high**, after being
11.9 % low the week before.

### 2.1 Calibration

**+1 cases, twenty pairs:** 0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842, 1.463,
1.052, 1.128, 1.084, 0.998, 0.913, 0.985, 0.972, 1.123, 0.913, **1.000**.
Geometric mean **0.9867**, log-sd **0.1730**.

Against the model's implied +1 log-sd of `sqrt(1/NB_SIZE_CASES + SIGMA_LEVEL² + TAU_DRIFT²)`:
at last run's TAU = 0.160 that is **0.2114 — the model is 22 % wider than the empirical spread**.
For six runs this gap sat inside one standard error (about 16 % relative at this sample size) and
no width change was taken. **It is now outside it for the first time**, and §3.5 acts.

**+1 deaths, four pairs:** 1.000, 1.068, 1.140, **1.015**. The previous run *derived* a `RATIO_0`
of 0.5854, up from 0.4942, because three consecutive +1 death forecasts had missed low with a
monotone upward trend. **The fourth pair is 1.015: a 14 % systematic miss became a 1.5 % one in a
single step.** The same derivation is run again, unchanged in method, and produces a *smaller*
ratio this week because the observed ratio itself fell.

### 2.2 What this run changed as a result

1. **`published` (epiforecasts) cut 0.12 → 0.08** — the largest single weight cut this deliverable
   has made. It was 23.4 % high against the week it forecast, worst of the nine, for the second
   consecutive week; **and its build is now eleven days stale** (§2.3).
2. **`hub` raised 0.11 → 0.13.** Its round **closed with fifteen submitting teams** against four or
   five in the open round the previous run had to use, and its onset-to-report conversion is
   re-measured on the newest vintage, which moves the candidate down 4 % by itself (§3.1).
3. **`TAU_DRIFT` 0.160 → 0.150** on the calibration measurement above.
4. **`HOLIDAY_SHADE` cut back hard and re-phased** on the Sunday-effect re-measurement (§3.4).
5. **`SHADE_SURVEILLANCE` held exactly at 0.975**: the week it governed came in on the median.
6. **Underreporting rises on both metrics** for the first time in this series (§6).

### 2.3 The operational picture

**Worse on security, better on surveillance — the same split as last week, both sides sharper.**

New and negative, all dated:

* **The WHO Director-General briefed the UN Security Council on 9 December**, asking it to demand
  **truces of at least six months** in all affected provinces and to write that into the **MONUSCO
  mandate renewal, which expires 20 December 2026 — inside the +1 window**. He reported **119
  verified attacks on health care** since May and made the most useful structural statement
  available this week: **"transmission has stopped in the four affected provinces without violence
  and continues in the four with violence."** Thirteen health workers, two of them WHO, sheltered
  for three days during an attack; a nurse and a community health worker were killed in Tshopo.
  [who.int speech, 9 Dec 2026](https://www.who.int/news-room/speeches/item/who-director-general-s-remarks-at-united-nations-security-council-briefing-on-ebola-in-the-democratic-republic-of-the-congo---9-december-2026)
* **Only 2 of 20 health facilities in Nizi, Ituri, are operational** — WHO's Ebola incident manager
  for DRC, Catherine Smallwood, 11 December (China Daily). Nizi took 20 cases this week on that
  base. More than 30 responders have been relocated or evacuated (WHO AFRO, same date).
* **OCHA, 8 December:** ~860,000 civilians affected by displacement in eastern DRC, **more than
  260,000 displaced in Nord-Kivu and Ituri since October**; partners suspending, delaying or
  redirecting activities across Ituri, Nord-Kivu, Sud-Kivu and Haut-Uélé; fighting near a major
  Ituri displacement camp wounded 18 civilians and closed health centres. Separately **>156,000
  people displaced from the Plaine de la Ruzizi (Sud-Kivu) since 20 November** with no assistance as
  of 10 December ([Radio Okapi, 13 Dec](https://www.radiookapi.net/2026/12/13/actualite/sante/rdc-ebola-depasse-les-13-000-cas-les-violences-compliquent-la-riposte)).
* **A doctor died of Ebola on 10 December**: Dr Kavalami Ngohe Paulin, chief of staff at CHU-UCBC
  Beni, at the Matanda treatment centre in Butembo — the sixth named physician or nurse death this
  outbreak, with reported shortages of equipment for treating patients and protecting staff
  ([Actualité.cd, 12 Dec](https://actualite.cd/2026/12/12/ebola-le-corps-medical-perd-un-autre-medecin-emporte-butembo)).
* **N°212's own constraints section** records payment disputes and the sequestration of a payroll
  commission at Ganga (Bas-Uélé), **health-worker strike action** affecting facility operation, and
  **eighteen suspected cases in Tshopo not isolated because of refusal**.
* **Africa CDC's 7 December sitrep**: Nord-Kivu decontaminated only 33.3 % of households and carried
  **99 pending burials**; 7 of 45 ambulances in Ituri non-functional.

What improved: Nord-Kivu positivity 19.4 % → 6.7 % on rising samples; post-mortem share 39.1 % →
34.7 %; community death share 62.3 % → 59.0 %; **nineteen zones past 42 days**; no new zone for a
third week; contact follow-up flat at 80.9 %; ~4,800 alerts verified a day.

**Net: a surveillance system working better than the week before inside a response environment that
is not improving.** The improvement is in *detection*; the drag is on *access*. They are not the
same quantity and the better detection does not cancel the worse access.

### 2.4 Documented data revisions in this outbreak

Carried because the Ituri/Tshopo harmonisation notice (§1.1) is live, and because these set the
size of the tail this run leaves room for (from `observations.toml` in epiforecasts `results-3622`):

* **22 July (N°069)** — acknowledged retrospective harmonisation. Cumulative confirmed stepped
  **+369** (2,536→2,905) against a printed 24 h count of +97, and deaths **+236** against +62,
  explicitly attributed to « l'intégration des bases provinciales harmonisées ».
* **18 July (N°065)** — a second harmonisation that revised **down**.
* **30 October (N°169)** — Ituri's confirmed deaths taken from 3,436 to 3,750 in one day
  (**+346** nationally against 32 printed), **silently withdrawn the next day** (−269).
* **15 November (N°185)** — Lubunga (Tshopo) printed 1 case / 2 deaths « En cours d'harmonisation »,
  restated to 0 deaths the next day with no note.
* INSP's own SitRep 150 prints **two different cumulative totals** (9,065 on the cover, 9,066 in the
  narrative); independent digitisations by INRB-UMIE and the Kraemer Lab disagree on 8 August.

**Harmonisations go both ways and are not predictable in timing.** They are therefore not in the
central path.

---

## 3. Deliverable 1 — Numbers

### 3.1 The +1 central path

Nine candidates for the week ending Saturday 19 December, blended in logs. The weights are the
judgment; the candidate values are arithmetic on the observed series or quotations from a named
source.

| Candidate | Value | Weight | Was | Last week's score (obs/cand) |
|---|---|---|---|---|
| flat | 452.0 | 0.20 | 0.20 | 1.027 |
| continuation | 464.3 | 0.04 | 0.05 | 1.160 |
| level4 | 458.5 | **0.14** | 0.13 | 0.984 |
| level3 | 463.0 | 0.11 | 0.11 | 0.981 |
| trend4 | 449.5 | 0.07 | 0.07 | 0.984 |
| trend6 | 456.5 | **0.11** | 0.10 | **1.013 (best)** |
| trend8 | 438.4 | **0.12** | 0.11 | **1.013 (best)** |
| published (epiforecasts) | 547.8 | **0.08** | 0.12 | **0.810 (worst)** |
| hub | 496.8 | **0.13** | 0.11 | 0.889 |

**Six of the nine landed inside 3 % last week** — a different picture from the week before, when
every one of the nine was high. That is why the weights move only where there is a reason beyond
one week's score.

* **`published` 0.12 → 0.08.** Worst of the nine by a wide margin for the second consecutive week
  (+23.4 % after +13.0 %); its own published 7-day forecast missed its own observed week by +13 %;
  **and the build has not refreshed in eleven days**. Not cut to zero: it is still the only
  genuinely mechanistic national fit with a published posterior, and its *province-level* split was
  right (§3.2).
* **`hub` 0.11 → 0.13.** The round **closed with fifteen submitting teams**; its grid is this run's
  grid exactly; and its onset-to-report conversion was re-measured on the newest vintage, moving
  the candidate from ~518 (at last week's ratio) to 496.8 by itself. A better-populated round
  measured on a better-measured conversion earns two points even though its last score was +12.5 %.
* **level reversion 0.24 → 0.25, trend windows 0.28 → 0.30, continuation 0.05 → 0.04, flat held.**

**The hub candidate, derived.** The hub's target is confirmed cases **by symptom-onset week** from
a line list with imputed onsets; this run forecasts cases **by report date** from the cumulative
chain. Measured on the three most mature onset weeks in the `as_of 2026-12-13` vintage against this
file's own series:

| Onset week | Hub (onset) | This file (report date) | Ratio |
|---|---|---|---|
| 2026-10-24 | 542 | 509 | 1.065 |
| 2026-10-31 | 496 | 503 | 0.986 |
| 2026-11-07 | 466 | 453 | 1.029 |
| **aggregate** | **1,504** | **1,465** | **1.0266** |

**The ratio crossed one** (the previous run measured 0.9846 on the 10-17/10-24/10-31 weeks in the
12-06 vintage), because those onset weeks kept filling in. `CAND_HUB = 510 / 1.0266 = 496.8`.
The hub's national onset total (13,442) exceeds the INSP cumulative (13,210) for the same basis
reason, so the two must not be cross-compared directly.

**The epiforecasts candidate, derived.** Its weeks are rolling 7-day blocks anchored on its Friday
4 December cut, so its 18 December block is one day earlier than this run's +1 week ending
19 December. The candidate is its 18 December level carried forward one day at **its own** implied
weekly growth:

```
g_model = log(R_T) × 7 / GI_mean = log(1.0484) × 7/14.38 = +0.02301 /wk
shift   = exp(g_model / 7) = 1.00329
CAND_PUBLISHED_MODEL        = 546.0 × 1.00329 = 547.8
CAND_PUBLISHED_MODEL_DEATHS = 281.5 × 1.00329 = 282.4
```

**The blend, and the shades.**

```
blend = exp(Σ w_k · log(candidate_k)) = 465.94
PLUS1_CENTRAL = 465.94 × SHADE_SURVEILLANCE(0.975) × SHADE_CONTROL_MEASURES(1.000) = 454.29
MU_DRIFT      = log(454.29 / 452) = +0.00506   (×1.0051)
```

**The +1 central path is about 454 cases — +0.5 % on the observed anchor week and essentially on
the four-week mean of 458.5. This is the flattest +1 statement this file has made.** The four
forces nearly cancel:

* **Up:** the hub's five R_t submissions have a median of **1.048** with a median P(R_t>1) of
  **0.78**, four of five above one; epiforecasts' R_T is 1.048 with P(R_t>1) = 0.60; the hub's
  fifteen-team consensus is 510 by onset; the Kasindi corridor grew **12 %** and Nord-Kivu's
  P(R>1) is **0.719**; the medRxiv gravity-kernel preprint reads Cori R_t 1.06.
* **Down:** every case trend window is negative (−0.75 %, −0.02 %, −1.48 %/wk) and the fifteen-week
  slope is −0.94 %/wk; Nord-Kivu's positivity fell from 19.4 % to 6.7 %; **nineteen zones have
  passed 42 days**; no new health zone for a third week; WHO says transmission has **stopped** in
  the four provinces without violence; and the 2.5 % surveillance drag.

### 3.2 The external models in detail

**epiforecasts `BVDOutbreakSize`, release `results-3622`, published 8 December, data cut
4 December 2026 — still the latest at this cutoff.** Re-checked against the releases page and the
rendered `dev` site; no newer build exists, and the `stable` channel is staler still (24 November).
**The model this file used last week is now eleven days old and has not seen the anchor week.**

* R_T **1.0484** (90 % CrI 0.766–1.483), P(R_t>1) = **0.6005**
* structural CFR 0.5122 (90 % 0.4065–0.6223); delay-corrected confirmed CFR 48.3 % (90 % 45.2–51.4)
* generation interval mean 12.75–16.01 days (90 %); **no point estimate is published**, so the 90 %
  midpoint 14.38 is used and labelled as such
* weekly case path 546.0 / 547.0 / 536.5 for weeks ending 18, 25 December and 1 January; death path
  281.5 / 292.0 / 295.5
* cumulative infections 18,602–38,353 (90 %), median ~26,490, against 12,668 confirmed at its cut

**Its province split was right, and that is why its weight is cut rather than zeroed.** At the
4 December cut it had Nord-Kivu at R_t **1.125** (90 % 0.759–1.685, P(R>1) = **0.719**) with a
one-week forecast of 329, and Ituri at **0.896** (P(R>1) = **0.296**) with 190. Observed this week:
Nord-Kivu 270, Ituri 170 — both high, but the **ratio** it predicted (1.73) came in at 1.59. The
model knows where the epidemic is even when it is wrong about how big it is.

**The BDBV Modeling Hub** (`InsightNet-US/BDBV-Modeling-Hub`, hubverse), a joint effort of Insight
Net, the School of Public Health of the University of Kinshasa and INSP itself. Reference date
**2026-12-12, round closed, fifteen teams submitting cases and five submitting `wk R_t`**; target
data vintage `as_of 2026-12-13`.

National weekly confirmed cases by onset week, median of the fifteen teams' own medians:

| | w/e 11-28 | w/e 12-05 | w/e 12-12 | **w/e 12-19** | **w/e 12-26** | **w/e 01-02** |
|---|---|---|---|---|---|---|
| median of medians | 512 | 498 | 515 | **510** | **506** | **500** |

The spread across models at 2 January runs **352 to 588**, much wider than any single model's own
medians. **The hub does not reach +4**: its furthest target week is 2 January, this run's +3.
There is no candidate for the week ending 9 January, and the +4 path is this file's own
extrapolation — stated here rather than implied.

National `wk R_t` for the week ending 12 December, the five submissions:

| Model | R_t median | 95 % interval | P(R_t>1) |
|---|---|---|---|
| ACCIDDA-insightcast | 1.011 | 0.867–1.172 | 0.56 |
| CEPH-Rtrend_BDBV | 0.988 | 0.758–1.261 | 0.46 |
| KIMIA-renewal | 1.048 | 0.935–1.221 | 0.80 |
| MOBS-GLEAM_BDBV | 1.081 | 0.893–1.290 | 0.78 |
| seabbs-renewal | 1.069 | 0.839–1.352 | 0.82 |

**Four of five are above one.** This is the strongest evidence in this run against the decline the
reported series shows, and it is weighed against the fact that these are **onset-basis** R_t
estimates for a week that is only ~21 % reported, i.e. almost entirely nowcast.

**Other published evidence, used as cross-checks and not as candidates:**

* **WHO DON632**, 4 December, data to 2 December: 12,550/6,209; trend "high and sustained";
  Ituri + Nord-Kivu >90 % of new cases in the last 21 days; active transmission in 44 of 69 zones.
  DONs are **biweekly** for this outbreak, so the next is due ~18 December: **there is no WHO DON
  in this window.** [2026-DON632](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632)
* **WHO AFRO External Situation Report 29**, data to 29 November, remains the newest; **no
  December-dated AFRO situation report exists at this cutoff**, and the AFRO weekly bulletin series
  is behind to Week 41 (11 October).
* **Africa CDC** is publishing near-daily BVD situation reports (6, 7, 9, 10 December) but
  `africacdc.org/download/` returns HTTP 403 to automated fetches; the 2 and 7 December editions
  were read via the Africa Health Knowledge Hub mirror.
* **medRxiv preprint, 30 November** — "Spatial spread of the Ebola BVD epidemic in the DRC: a
  gravity-kernel metapopulation modelling analysis", data 14 May – 17 November:
  **Cori R_t 1.06 (95 % CrI 0.97–1.15)**; incidence **"plateaued at ~440–510 cases/week"**;
  forecasts **1.4 newly affected health zones within four weeks** (95 % CI 0.4–3.0), likely
  Kamango, Jiba, Linga, Karisimbi, Rethy; its hindcast under-predicted the observed plateau by
  30–57 %. [medRxiv 10.64898/2026.11.27.26369138v1](https://www.medrxiv.org/content/10.64898/2026.11.27.26369138v1)
  **Its plateau band of 440–510 cases/week contains every one of the last four observed weeks
  (445, 497, 440, 452) and this run's whole central path.** Three independent descriptions — this
  file's, the hub's and the preprint's — now say the same thing.
* **US CDC CFA technical brief** (18 November, updated 24 November): **no December successor** —
  re-checked. Re by assumed detection: 20–30 % → 1.34, 30–40 % → 1.22, 40–50 % → 1.12, 50–60 % →
  1.04; ~88 % of simulations Re > 1. Its explicit warning is carried into §7: *"any decreases in
  weekly reported incidence should be interpreted with caution."*
* **Countermeasures still cannot bite inside four weeks.** No licensed BDBV vaccine or therapeutic
  exists. The TUMAINI ring-vaccination platform (NCT07842107) has >350 participants against ~450
  cases a week; ChAdOx1-BDBV-GP entered 30 November and Moderna's mRNA-1469 has now joined it.
  PARTNERS has enrolled >1,100 confirmed cases across seven sites — a case-fatality lever already
  inside the observed death-to-case ratio, not a case-count lever.

### 3.3 Shades

**`SHADE_SURVEILLANCE = 0.975`, held exactly, and the reason is that it was measured right.** The
previous run raised the drag from 1.0 % to 2.5 % on the WHO DG's 6 December statement, and **the
week that shade governed came in on the median — 452 forecast, 452 observed.** A parameter whose
week lands on the median is a parameter with no evidence against it. What would have argued for
easing it is in §1.6; what holds it is in §2.3, and specifically the Security Council briefing,
Nizi's 2-of-20 facilities, the 260,000 newly displaced, the strike action in N°212's own
constraints, and the **MONUSCO mandate expiring 20 December, inside the +1 window**.

**`SHADE_CONTROL_MEASURES = 1.000`**, neutral for the seventh consecutive run. Laboratory capacity
is not the binding constraint: the WHO/Africa CDC continental plan reports >5,000 tests/day across
30 laboratories against the ~490 samples a day Nord-Kivu and Ituri between them actually analysed.
Any structural effect inside four weeks is carried by `G_LONG`.

### 3.4 The holiday parameter — cut back hard

```
HOLIDAY_SHADE    = [1.000, 0.980, 0.980, 0.995]
HOLIDAY_SHADE_SD = [0.000, 0.030, 0.030, 0.030]
```

**The cut is a measurement, not a change of mind.** The parameter was introduced last week at 0.950
for a two-holiday week, and its size came from a two-observation estimate that a Sunday runs at 0.82
of a normal day. **The third observation is 1.330 and the three-week mean is 0.989** (§1.7). The
empirical basis for a 5 % holiday dip has evaporated and the parameter follows it down.

**The phasing also changes, because the calendar moved on by a week:**

| Horizon | Week | DRC public holiday | Shade |
|---|---|---|---|
| +1 | 13–19 Dec | none | 1.000 |
| +2 | 20–26 Dec | **Christmas Day, Friday 25 December** | 0.980 |
| +3 | 27 Dec – 2 Jan | **New Year's Day, Friday 1 January** | 0.980 |
| +4 | 3–9 Jan | **Martyrs of Independence Day, Monday 4 January** | 0.995 |

DRC's official holiday list contains 25 December, 1 January and 4 January; it does **not** contain
26 December, so the previous run's "two Sunday-like days" at its +3 was one day too many on DRC's
own calendar. One public holiday on a working day, at a conservative 0.85 of a normal day, costs
(1 − 0.85)/7 = 2.1 % of a week, rounded to 2.0 %. The +4 week carries one holiday but also
**receives** the catch-up deferred by the two festive weeks, so it is netted to −0.5 %.

**The spread is kept at 3.0 % on all three, and that is now the point of this parameter.** The
central values are small because the measurement says so; the uncertainty is not, because **no
source anywhere states whether INSP will slow over Christmas and New Year.** This was searched for
again across WHO, ReliefWeb, MSF and the 2018–2020 Nord-Kivu literature and **nothing exists** —
not in this outbreak and not in the previous one. **This remains the least-evidenced number in this
file.**

Two measured facts bracket it. Against any holiday effect: **INSP published 195 SitRep vintages
between 14 May and 4 December with only ten missing calendar days**, all but one before August, and
**since 5 October the only missing day is 2 November**; the missing days show **no weekday pattern**
(3 Fri, 2 Sat, 1 each Sun/Mon/Tue/Wed/Thu). For keeping something: the cadence **has** been running
one to two days behind the data date all week (N°210 published 11 Dec, uploaded 12 Dec; N°211 and
N°212 both uploaded on 13 Dec).

The shade multiplies the **reported** count only; the latent level is untouched, so a holiday dip
does not compound into later weeks.

### 3.5 Persistence and width

**`PHI = 0.40`, held, after last run cut it from 0.75 and the cut was validated by an exact +1 hit.**
PHI's empirical analogue is the lag-1 autocorrelation of weekly log growth, and on this series it
has **strengthened in the same direction**:

| | all steps | last 8 steps |
|---|---|---|
| cases | **−0.277** (was −0.256) | **−0.481** (was −0.202) |
| deaths | −0.144 | −0.243 |

A high week is still followed by a low week. **The literal measurement now points well below 0.40
and is deliberately not followed there**: fourteen overlapping steps on a series with two known
reporting shocks is not enough to build deterministic alternation into a published mean, and a
negative PHI would forecast a down-week after every up-week as a matter of parameterisation rather
than of evidence. With PHI = 0.40 and MU_DRIFT = +0.51 % the mean weekly log steps are **+0.51 %,
−0.52 %, −0.93 %, −1.09 %**, converging on G_LONG: a flat week, then the shallow decline the trend
windows actually show.

**`TAU_DRIFT` 0.160 → 0.150 — and the calibration does it.** Over twenty scored +1 case pairs the
realised log-sd is 0.1730 against a model-implied **0.2114** at TAU = 0.160: 22 % too wide, outside
the ~16 % relative sampling error for the first time. At 0.150 the implied figure is **0.2039** and
the gap is 18 %. **And the raise it reverses was not borne out**: the week it governed landed
exactly on the median, i.e. the 6 December escalation did not express itself as count variance.

It is **not** cut to the 0.104 that would match 0.1730 exactly, for three structural reasons:
(a) the twenty pairs overlap in time, so the effective sample is well below twenty; (b) the +2 to
+4 horizons cross a holiday period **and an announced, unscheduled Ituri/Tshopo harmonisation**,
neither of which a +1 calibration record can see; (c) this series has had two documented reporting
shocks (§2.4), and a log-sd computed over a quiet stretch understates a process that occasionally
steps. The holiday uncertainty that part of last week's raise was carrying now lives in
`HOLIDAY_SHADE_SD`, so this is a re-attribution as much as a cut.

**`G_LONG = −0.012`, held** for the second run. The fifteen-week slope is −0.94 %/wk and every case
trend window is negative; nineteen zones have passed 42 days; WHO says transmission has stopped in
the four non-violent provinces. Against cutting it further negative: four of five hub R_t
submissions above one, epiforecasts' Nord-Kivu at 1.125, the medRxiv model at 1.06 forecasting 1.4
new zones, and a corridor growing 12 % inside a flat national total. **The tension is real and is
not resolved by this file**; the honest reconciliation is that the gap is *ascertainment* — a
reporting rate near 0.40 means the true epidemic can grow while the reported one does not — and
that is exactly what §8.2 reconciles.

`SIGMA_LEVEL = 0.100` and `NB_SIZE_CASES = 110` are unchanged. The width correction is taken in
`TAU_DRIFT`, the term that compounds with horizon and therefore the one the long-horizon evidence
speaks to (the 2026-11-17 run's +4 median missed by two cases in 452). Cutting `NB_SIZE_CASES` too
would double-count the same observation.

### 3.6 Deaths

`LAG_W = 0.45` (deaths lag cases by roughly half a week), unchanged for thirteen runs.

**`RATIO_0` is not a free parameter.** It is computed as the value that reproduces an independently
constructed death blend: the same nine candidates at the same weights, run on the death series,
times the same surveillance shade. The hub does not forecast deaths — re-verified against its
`hub-config/tasks.json`, whose round-2 targets are `wk inc confirmed cases` and `wk R_t` only — so
its death candidate is its **case** candidate carried through the observed four-week ratio of
totals (0.5616), a derived value labelled as such.

| Death candidate | Value |
|---|---|
| flat | 266.0 |
| continuation | 256.4 |
| level4 | 257.3 |
| level3 | 262.7 |
| trend4 | 284.1 |
| trend6 | 283.7 |
| trend8 | 257.0 |
| published | 282.4 |
| hub (derived) | 279.0 |

```
death_blend = exp(Σ w_k · log(d_k)) × 0.975 = 262.25
base1       = 0.45 × 452 + 0.55 × 454.29   = 453.26
RATIO_0     = 262.25 / 453.26 = 0.5786
→ +1 central deaths = 0.5786 × 453.26 = 262.3
```

**`RATIO_0` comes out at 0.5786, down from 0.5854, and the direction is the important part.** Last
run this parameter made the largest single move in its history, *upward*, on three consecutive low
death forecasts; the fourth pair came in at 1.015, so the correction is validated and the parameter
is free to follow the data back down. Three observations put it there:

* **The anchor week's own reported ratio fell, 0.6273 → 0.5885.** Still the second-highest of the
  fifteen weeks and **1.50** standard deviations above the geometric mean of 0.5138 (log-sd 0.0906),
  but down from 2.45 sd.
* **The composition kept moving the same way, which pushes the other way**: Nord-Kivu (cumulative
  CFR 57.3 %) went from 57.5 % to 59.7 % of weekly cases and 60.9 % to 63.9 % of weekly deaths,
  while Ituri (47.6 %) shrank. A pure composition effect would *raise* the ratio.
* **So the fall is within-province, not compositional** — and that is the substantive reading:
  Beni's one-week ratio fell 0.82 → 0.61, the post-mortem share of cases fell 39.1 % → 34.7 %, and
  Ituri swabbed 69 bodies on the anchor day and found **one** positive. The bulge of post-mortem
  detection that inflated the previous week is clearing.

epiforecasts' own forward death/case path (0.516, 0.534, 0.551) rises toward this value from below.

`RATIO_SD = 0.070` and `RATIO_WEEK_SD = 0.070` are both **held**. The empirical log-sd of the
fifteen weekly ratios is 0.0906, up from 0.0856; the two components together are
√(0.070² + 0.070²) = 0.0990, deliberately wider, because fifteen weekly aggregates cannot see
within-week ascertainment swings and Ituri's death-sample positivity moved between 1.4 % and 28 %
*inside this week*. `RATIO_SD` is not cut back along with `RATIO_0`, because one validated
correction is not a reason to become confident about a parameter that has moved 0.494 → 0.585 →
0.579 in three weeks.

`RATIO_MIN, RATIO_MAX = 0.30, 0.75`, **held**. With `RATIO_0` at 0.5786 and `RATIO_SD` at 0.070 the
ceiling sits at +2.9 sd and binds on well under 1 % of paths. It is kept high because the upside
mechanism in §2.4 is **live this week**, not historical: an Ituri/Tshopo harmonisation is in
progress, 493 Ituri deaths have been frozen for thirty-seven days, and WHO's RRA v5 records that
probable deaths including pre-declaration ones "are undergoing detailed Ministry of Health
validation" and "this inclusion could increase the reported CFR". `NB_SIZE_DEATHS = 125`,
unchanged. `N_PATHS = 200,000`, `SEED = 20261215`.

### 3.7 The published numbers

`forecasts/all/numbers/2026-12-15_full.csv` — 16 rows.

**New weekly** (`+1` = the increase from 2026-12-12 exclusive to 2026-12-19 inclusive, a 7-day
bridging interval; `+2…+4` = the increase over the 7 days ending `horizon_date`):

| Metric | Horizon | Week ending | lo90 | lo50 | **median** | hi50 | hi90 | hi90/lo90 |
|---|---|---|---|---|---|---|---|---|
| cases | +1 | 2026-12-19 | 319 | 392 | **452** | 521 | 636 | 1.99 |
| cases | +2 | 2026-12-26 | 279 | 366 | **441** | 530 | 692 | 2.48 |
| cases | +3 | 2027-01-02 | 261 | 354 | **437** | 539 | 728 | 2.79 |
| cases | +4 | 2027-01-09 | 253 | 350 | **439** | 549 | 757 | 2.99 |
| deaths | +1 | 2026-12-19 | 195 | 232 | **262** | 295 | 350 | 1.79 |
| deaths | +2 | 2026-12-26 | 167 | 217 | **259** | 308 | 395 | 2.37 |
| deaths | +3 | 2027-01-02 | 152 | 206 | **254** | 313 | 421 | 2.77 |
| deaths | +4 | 2027-01-09 | 145 | 202 | **254** | 318 | 439 | 3.03 |

**Cumulative** on `horizon_date`:

| Metric | Horizon | lo90 | **median** | hi90 |
|---|---|---|---|---|
| cases | +1 | 13,529 | **13,662** | 13,846 |
| cases | +2 | 13,829 | **14,106** | 14,507 |
| cases | +3 | 14,109 | **14,546** | 15,204 |
| cases | +4 | 14,382 | **14,989** | 15,926 |
| deaths | +1 | 6,793 | **6,860** | 6,948 |
| deaths | +2 | 6,979 | **7,120** | 7,319 |
| deaths | +3 | 7,147 | **7,376** | 7,717 |
| deaths | +4 | 7,306 | **7,632** | 8,135 |

**The joint distribution.** Both types come from the **same 200,000 paths**, so
`cumulative = anchor + Σ new` holds **on every path**. Quantiles of course do not add — and the
only place where they must coincide is +1, where each cumulative quantile equals the anchor plus
the corresponding `new` quantile. That is checked at all 19 levels for both metrics
(13,210 + 319 = 13,529, …, 13,210 + 636 = 13,846; 6,598 + 195 = 6,793, …, 6,598 + 350 = 6,948).

**Why the intervals widen the way they do.** The +1 fan carries only one week of the three variance
sources (`1/NB_SIZE_CASES`, `SIGMA_LEVEL²`, `TAU_DRIFT²` → implied log-sd 0.2039). From +2 the
`SIGMA_LEVEL` random walk accumulates (√k) and the path-level drift `TAU_DRIFT` compounds through
`(1 + PHI + PHI² + PHI³) = 1.624`, so the hi90/lo90 ratio climbs 1.99 → 2.48 → 2.79 → 2.99 on cases.
**Two things make the widening slower than it would otherwise be**: PHI = 0.40 rather than 0.75
(which cuts the drift's compounding from 2.734×TAU to 1.624×TAU), and the TAU cut this run. **One
thing makes it faster at +2…+4**: `HOLIDAY_SHADE_SD = 0.030` adds a per-path reporting-calendar
shock at exactly those horizons that does not exist at +1. Deaths widen slightly faster than cases
at long horizon (3.03 vs 2.99) because the path-level `RATIO_SD` compounds on top of the case
spread the death draw inherits.

**Cumulative medians rise by 452, 444, 440, 443** — the ratio-level path, not the median of the
weekly medians, because the sum of medians is not the median of the sum.

---

## 4. Deliverable 2 — Turning points

### 4.1 Current dynamics, both metrics

Regimes are defined on **new** reported confirmed cases and, for deaths, **new** reported confirmed
deaths — never the cumulative series — and each metric's regime is read from its own series.

**New confirmed cases** (Sun–Sat): 563 596 472 395 477 434 477 509 503 453 456 445 497 440 **452**.
Log steps: +0.057 −0.233 −0.178 +0.189 −0.094 +0.094 +0.065 −0.012 −0.105 +0.007 −0.024 +0.111
−0.122 **+0.027**.

| Window | Slope (/wk) | Standard error | Fit one step ahead |
|---|---|---|---|
| 4 weeks | **−0.75 %** | 3.00 % | 449.5 |
| 6 weeks | **−0.02 %** | 1.16 % | 456.5 |
| 8 weeks | **−1.48 %** | 0.79 % | 438.4 |
| 15 weeks | −0.94 % | — | — |

**`G_NOW` (cases) = −0.0075**, the three-window mean — the same estimator the classification band
is built around, so "continued trend" means "continues at the rate the nested windows jointly say".
**Rt proxy at a ~15-day serial interval: exp(−0.0075 × 15/7) = 0.984.** The three windows now agree
to within 1.5 points a week, the tightest agreement this series has shown.

**The case series is best described as an oscillation around ~455, not as a trend.** Four weeks:
445, 497, 440, 452; mean 458.5, range 57. The hub's fifteen-team consensus (510, 506, 500 by onset
≈ 497, 493, 487 on a report basis) and the medRxiv preprint's "plateau at 440–510 cases/week" both
say the same.

**New confirmed deaths:** 264 300 224 202 213 222 225 280 262 220 245 242 246 276 **266**.

| Window | Slope (/wk) | Standard error | Fit one step ahead |
|---|---|---|---|
| 4 weeks | **+3.99 %** | 1.96 % | 284.1 |
| 6 weeks | **+3.78 %** | 0.96 % | 283.7 |
| 8 weeks | **+0.27 %** | 1.33 % | 257.0 |
| 15 weeks | +0.46 % | — | — |

**`G_NOW` (deaths) = +0.0268. Rt proxy 1.059.** The steepening versus last run (+2.08 %) is
arithmetic: the two most recent values (276, 266) are the two highest since 12 September, so the
four- and six-week fits both tilt up hard **even though the most recent step was down (−3.7 %)**.
The eight-week window is +0.27 %/wk, essentially flat — and **that disagreement is what drives this
metric's wide contribution to the band**.

**The two metrics are still separated**: cases −0.75 %/wk against deaths +2.68 %/wk, a gap of 3.4
points, up from 2.9. Every case window is negative and every death window is positive, for the
second consecutive run. §1.4 confirms this is not a grid artefact: on the Friday grid the case
slopes are +1.10 / +0.57 / −0.83 % and the death slopes +5.43 / +4.50 / +0.81 %, i.e. deaths up on
every window on both grids.

### 4.2 How the probabilities follow from the Numbers distribution

**The regime probabilities are the Numbers distribution, re-read.** Each of the same 200,000 paths
carries its own reported new-case and new-death series; every path is classified into exactly one
of four regimes at each horizon and the path weights are summed. **The median is never classified
on its own.**

Classification is on the **net** change at the endpoint of +k versus now, never the extreme touched:

```
r_h  = log(W_h / W_0)                 net log change from the anchor week
g_h  = r_h / h                        realised average weekly log rate
band(h) = sqrt(TREND_BAND² + SIGMA_OBS² / h)

1. continued_trend   |g_h − G_NOW| ≤ band(h)
2. plateau           |r_h| ≤ PLATEAU_BAND        (tested only if 1 fails)
3. reacceleration    r_h > 0                      (otherwise)
4. peak_decline      r_h < 0
```

**`TREND_BAND = 0.0247`, recomputed by the unchanged formula, not chosen** — the four-way mean of
two measures per metric of how well the current regime is known:

| | 2 sd across the three nested windows | 2 se of the 6-week fit |
|---|---|---|
| cases | 0.0146 | 0.0232 |
| deaths | **0.0418** | 0.0192 |

mean = 0.02470. **It narrows again (0.0277 → 0.0247) and the two metrics move in opposite
directions inside it**: the case 6-week standard error fell sharply (0.0284 → 0.0232) while the
**death** window disagreement widened (0.0304 → 0.0418) as the death 6-week standard error
collapsed (0.0376 → 0.0192). One shared band is used because the spec asks for one classification
rule, and the consequence is flagged: **a narrower band makes `continued_trend` a smaller target,
so this run publishes more probability on substantial change than the same path spread would have
produced last run.**

`SIGMA_OBS = 0.11` widens the band at short horizons, because one noisy reported week is not a
regime change: **band(1) 0.1127, band(2) 0.0816, band(3) 0.0681, band(4) 0.0603.**

`PLATEAU_BAND = 0.10`. Under the spec's precedence, plateau can only be non-empty where the plateau
region escapes the continued-trend region. **For cases, `G_NOW` is −0.0075, so at every horizon the
continued-trend region contains the whole of |r| ≤ 0.10 and `plateau` is exactly 0.00 at all four
horizons** — when the current trend is already nearly flat, a flat outcome *is* continuation of that
trend, not a change of regime. **For deaths, `G_NOW` is +0.0268**, steep enough that at +1 a sliver
of the plateau region escapes on the low side; `plateau` is 0.03 there and 0.00 elsewhere.

The spec's up-then-down paths are still captured: they are classified on the **net endpoint**
change, which for such a path is near zero — the middle of `continued_trend` for cases, and the
plateau sliver or `peak_decline` for deaths.

### 4.3 The published probabilities

`forecasts/all/turning_points/2026-12-15_full.csv` — 40 rows. Rounding is forced to close exactly:
`any_substantial_change` is the sum of its three rounded components and `continued_trend` is
1 minus it.

| Metric | Horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.41 | 0.59 | 0.00 | 0.28 | 0.31 |
| cases | +2 | 0.45 | 0.55 | 0.00 | 0.29 | 0.26 |
| cases | +3 | 0.49 | 0.51 | 0.00 | 0.27 | 0.24 |
| cases | +4 | 0.54 | 0.46 | 0.00 | 0.23 | 0.23 |
| deaths | +1 | 0.46 | 0.54 | 0.03 | 0.32 | 0.19 |
| deaths | +2 | 0.45 | 0.55 | 0.00 | 0.38 | 0.17 |
| deaths | +3 | 0.46 | 0.54 | 0.00 | 0.40 | 0.14 |
| deaths | +4 | 0.48 | 0.52 | 0.00 | 0.40 | 0.12 |

**Reading them.**

* **Cases: `continued_trend` rises with horizon (0.41 → 0.54) and `any_substantial_change` falls.**
  That is the opposite of the usual shape and it is a direct consequence of the band formula: the
  band is widest at +1 in *g* terms but the tolerance in *r* terms is `h × band(h)` = 0.113, 0.163,
  0.204, 0.241, which grows faster than the path spread does under PHI = 0.40. At +1 a single noisy
  reported week has a good chance of landing outside a ±0.113 window around a trend of −0.0075; by
  +4 the accumulated drift has mostly converged to G_LONG and a ±0.241 window around −0.030 catches
  more of the mass. **Point-in-time, not cumulative — the spec allows non-monotonicity and this is
  where it shows.**
* **Cases are near-symmetric between `peak_decline` and `reacceleration`** (0.28/0.31 at +1, 0.23/0.23
  at +4). That is the honest output of a flat central path with a symmetric log fan: with `G_NOW`
  essentially zero, "continues flat" and "net up" and "net down" partition a nearly symmetric
  distribution.
* **Deaths are strongly asymmetric and get more so**: `peak_decline` 0.32 → 0.40 while
  `reacceleration` falls 0.19 → 0.12. This is not a view imposed on the death series; it falls out
  of the Numbers distribution. `G_NOW` for deaths is **+2.68 %/wk**, so *continuing the current
  trend* means reaching ~1.11× the anchor week by +4. The death central path instead runs
  262/259/254/254 — flat to slightly declining, because `RATIO_0` ties deaths to a flat case path
  and reverts the elevated ratio. **A flat death path, measured against a current regime of +2.7 %/wk,
  is a net decline relative to that regime**, and most of the probability mass therefore sits in
  `peak_decline`. The deliverable is reporting exactly the tension §4.1 described: the death trend
  windows say +4 %/wk, and the model does not believe the series will sustain it.
* **`plateau` is 0.00 almost everywhere by construction, not by neglect** — see §4.2.

---

## 5. Deliverable 3 — Spillover

### 5.1 The base rate

In the whole outbreak **exactly one of the nine neighbours has confirmed a case**: Uganda, whose
own outbreak ran May–July 2026 (20 confirmed — 15 imported from DRC, 5 locally acquired — plus 1
probable, and 2 deaths; last patient released from care 16 July, Ugandan MoH declared transmission
interrupted 28 July, WHO/Africa CDC certified the end 26–27 August). **That is now twenty-five
consecutive weeks of neighbour-zero**, through the outbreak's largest weeks.

Re-verified for this window against the US CDC situation summary (updated **14 December**, data to
12 December), ECDC's weekly update of **10 December** (data to 9 December), Africa CDC's 7 December
situational report and 11 December update, and WHO DON632 (4 December). **Every one lists the same
five entries — DRC, Kenya, Nigeria, Uganda (Ended) and France — and no neighbour appears in any of
them.** No suspected, alert or confirmed BDBV case was reported in any neighbour between 1 October
and this cutoff, with the single exception of **South Sudan's alert pipeline** (81 cumulative
alerts by 27 October — 32 tested negative, 47 discarded; the Morobo case was confirmed as **yellow
fever** on 10 November), every one of which tested negative or was discarded.

**The two non-neighbour episodes are closing:**

* **Nigeria was declared Ebola-free on 7 December 2026** after 42 days. One imported case, 62
  contacts, **zero secondary cases**.
* **Kenya**: 9 confirmed / 2 deaths from one chain (index 6 October, a traveller from DRC via
  Entebbe); last case 19 October; all contacts completed quarantine by 11 November; **the
  declaration is due 23 December 2026 — inside this run's +2 week.**
* **EU/EEA**: four cases linked to DRC, all healthcare or humanitarian workers (ECDC, 10 December).

Together these remain the strongest argument for keeping `local_transmission` well below
`imported_case`. **The WHO Director-General made the same point to the Security Council on
9 December** — imported cases in France, Kenya, Nigeria and Uganda were "all prevented or
contained".

### 5.2 The quantitative literature

* **Fanelli, Parino et al., "Risk of Ebola Bundibugyo importation and readiness gaps across African
  countries", *Nature Health* 1:1556–1566, published 1 December 2026**, DOI 10.1038/s44360-026-00217-8
  ([nature.com](https://www.nature.com/articles/s44360-026-00217-8)).
  Neighbouring countries = **73 %** of continental importation risk; countries two border-crossings
  away add 21 %. High-risk quartile in the paper's stated order: **South Sudan (highest), Rwanda,
  Zambia, Kenya, Ethiopia, Tanzania, Burundi, Angola, South Africa, CAR, Nigeria** — together 93 %
  of continental risk. *"All countries directly bordering DRC were classified as high risk, except
  the Republic of the Congo at low risk."* **Uganda is excluded as a destination** because its
  outbreak was over, so the paper gives no Uganda number. Readiness gaps largest in **South Sudan,
  Burundi and CAR**; Zambia and Tanzania high on both readiness indicators; Rwanda and Angola
  intermediate.
  **Three caveats cap how much this run leans on it**: it is calibrated on cases **through 22 August
  2026**, i.e. before the Nord-Kivu intensification; **it publishes no per-country probabilities at
  all**, only rank order and quartiles (verified again this week — percentages must not be
  attributed to it); and its ranking is driven by aggregate land mobility with DRC *as a whole*,
  which is why it puts Zambia third on a frontier 1,500 km from any affected zone. This file
  weights the geography and says so.
* **New and better-matched this run: WHO AFRO's own importation probability for South Sudan is 99 %
  (October 2026), up from 67 % (June 2026)** — the only WHO numeric country-level importation
  probability that exists
  ([afro.who.int, 12 Nov 2026](https://afro.who.int/countries/south-sudan/news/first-case-who-helps-south-sudan-prepare-ebola-bundibugyo-virus-disease)).
  It is a cumulative, open-ended probability, not a four-week one, so it **cannot be used as a
  hazard directly** — but it is a strong argument against cutting South Sudan on one quiet week.
* **Lancet Infect Dis recalibrated stochastic model** (25 June 2026): 12-week importation
  probabilities **Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %, Burundi 2.0 %**. thelancet.com
  returned HTTP 403 again this week, so these remain **second-hand**, carried from previous runs'
  record and flagged as such.
* **WHO Q3 2026 BVD-readiness scores** (28 August, still the only published country-by-country
  numbers, not refreshed): Rwanda 94 %, Zambia 70 %, South Sudan 65 % (since revised to 72.5 % at
  end-October by WHO AFRO), Angola 64 %, Tanzania 53 %, Republic of the Congo 50 %, CAR 38 %,
  **Burundi no data**, Uganda not assessed.
* **WHO Rapid Risk Assessment v5** (assessed 17 November, published 25 November) remains current —
  **no v6 exists at this cutoff**. It keeps DRC "very high" and places **all nine neighbours in the
  same "High" bucket**, singling out four for "particular attention" (South Sudan, CAR, the
  Republic of the Congo and Uganda). **Every differentiation below is therefore this file's own**,
  built from DRC-side geography.

### 5.3 Mechanics

Per-neighbour weekly importation hazards are scaled by the **same simulated DRC incidence paths**
as Numbers and Turning points:

```
h_ik = SPREAD_HAZARD[i] × (C_k / C_0) ** EXPOSURE_ELASTICITY
```

so a path on which the DRC epidemic reaccelerates is also a path on which every neighbour's hazard
is higher. **That shared driver is the stated dependence assumption behind `ANY_NEIGHBOUR`**, which
is computed as the path-fraction with at least one neighbour event, not from an independence
product. It therefore respects `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` automatically; because each
neighbour's value is rounded to 3 dp before publication, `ANY` is additionally clipped to the bound
computed from the *rounded* values it is published alongside.

Local transmission is modelled conditionally on importation: at the importation week two things are
drawn **once** — whether this importation ever produces a confirmed locally acquired case
(Bernoulli, `LOCAL_GIVEN_IMPORT`) and how long that takes (Exponential, mean `LOCAL_LAG_WK`) — so
`P(local by +k) ≤ P(import by +k)` by construction and both are non-decreasing in k.

**`EXPOSURE_ELASTICITY = 0.65`, held.** Last run cut it from 0.75 because the national count fell
11.5 % while the corridor rose 3.9 %. **This week both rose, but at wildly different rates: the
nation +2.7 %, the corridor +12.0 %**, and the corridor's share went 54.8 % → 59.7 %. The decoupling
persists in magnitude even though the signs now agree, so the elasticity stays below one.

**`LOCAL_LAG_WK = 2.0`**, unchanged — one serial interval (~14–15 days) plus the confirmation delay,
still consistent with Kenya (importation confirmed 6 October, first locally acquired case 14
October) and with Nigeria, where no locally acquired case ever occurred.

### 5.4 The per-neighbour hazards, and how the DRC trajectory enters each

| Neighbour | Hazard /wk | Was | Change | The DRC-side read (from §1.5) |
|---|---|---|---|---|
| Uganda | **0.0570** | 0.0530 | **+7.5 %** | Kasindi corridor 38.6 cases/day, **+12.0 %**; Beni +127; **Mutwanga (the Mpondwe border zone) +25** |
| South Sudan | 0.0228 | 0.0228 | **held** | Haut-Uélé 14 → 11; Dungu and Gombari zero again; **but Watsa still growing** |
| Central African Republic | **0.0190** | 0.0205 | −7.3 % | CAR-facing provinces zero for a **fourth** week |
| Rwanda | **0.0124** | 0.0120 | +3.3 % | **Butembo–Lubero axis 70 cases (+75 %)**; Rwanda-facing zones zero; Kibirizi still frozen at 1 |
| Republic of the Congo | **0.0088** | 0.0087 | +1.1 % | **Makiso-Kisangani restarted (+1 on 9 Dec)**, its first case in two weeks |
| Burundi | **0.0068** | 0.0070 | −2.9 % | Sud-Kivu zero; **but >156,000 displaced from the Plaine de la Ruzizi** |
| Tanzania | **0.0041** | 0.0042 | −2.4 % | No affected province on its frontier |
| Zambia | **0.0025** | 0.0026 | −3.8 % | No affected zone within ~1,200–1,500 km |
| Angola | 0.0021 | 0.0021 | **held** | Nearest affected zone >1,800 km; **held at its floor because the absence is of information, not of risk** |

**Uganda, +7.5 %.** The twelve corridor zones took 270 of 452 cases = 38.6/day against 34.4 — and
they took **all** of Nord-Kivu's growth. Beni alone added 127 cases and 78 deaths at a cumulative
CFR of 65.3 %. **Mutwanga, which sits on the Mpondwe crossing (~1,047 passengers a day in DRC's own
register, second only to Kamango's ~1,308), added 25.** Katwa +31, Oicha +22, Musienene +13 — the
corridor is broadening, not only deepening at Beni. epiforecasts puts Nord-Kivu at R_t **1.125**,
P(R>1) = 0.719, against Ituri at 0.896 and 0.296; the medRxiv model names **Kamango** among the five
zones most likely to be newly affected within four weeks.
*What holds the raise to 7.5 % and not 20 %*: the formal border remains restricted to essential
movement since late May (Uganda's State Minister for Health said on 13 November it is "not yet safe"
to reopen; no reopening announcement exists); **Uganda tightened further on 19 November across 34
designated high-risk border districts** — rallies and festivals suspended without MoH clearance,
21-day quarantine for returnees, cross-border movement restricted **including through unofficial
crossing points**, day scholars prohibited, body transfers requiring authorisation, airlines
sanctioned, hotels keeping verified registers — on top of the 25 October regime (mandatory
passenger locator forms with no exemptions, no-fly lists for contacts, no transit with DRC travel
history by any means including chartered flights); **every Uganda-facing Ituri zone took zero**;
and twenty-five weeks of observed zero.
*Against*: the ~32 porous footpath crossings beside the closed Mpondwe post, ~670,240 DRC refugees
already in Uganda, Mpondwe market drawing up to ~20,000 on market days, **Kasese's 54 km of porous
border with informal crossings UNICEF explicitly calls an unclosed gap (17 November)**, and UNHCR's
own judgement that closures push movement to unofficial crossings.
**And one exposure specific to Uganda that runs the other way: Uganda operates three Ebola
treatment units *inside* DRC — Aru (80 beds), Kasenyi/Tchomia and Butembo (80 beds, expandable to
120) — with more than 120 Ugandan personnel deployed, 127 confirmed patients treated, and a fourth
unit at Bulongo to serve Kasindi.** Ugandan health workers work inside the epicentre and rotate
home. That is a pathway no border measure addresses.
*Level check*: 0.0570/week gives P(import by +4) ≈ 0.20, and at twenty-five weeks of observed zero,
exp(−25 × 0.0570) = 0.241 — the observed record remains consistent with this hazard.

**South Sudan, held exactly — and the hold is the judgment.** The arithmetic would say cut:
Haut-Uélé fell again (14 → 11 cases, 6 → 1 deaths) and the two border zones reported zero for a
second week. Three things say do not: **WHO AFRO's own 99 % importation probability**; the
**SSHAP/IDS cross-border brief** (September 2026, DOI 10.19088/MHRN.2026.001), which states that
responders assume **more people now transit South Sudan to reach Uganda because the direct border is
shut** — a pathway shift invisible in DRC's zone table, on a Bunia–Aru–Morobo–Yei road carrying
~1,000 people/day and a Nabiapai weekly border market at 200–1,000 crossings/day; and **Watsa still
being the province's growth point** (27 → 31, +15 %, and its only death). Against: readiness
72.5 % at end-October and a functioning alert pipeline — but the 19–24 October full-scale simulation
concluded **South Sudan "can detect BVD but cannot yet contain it safely"** (burial sites identified
in only 7 of 15 priority areas; 13 counties without dedicated burial transport), which is why its
`LOCAL_GIVEN_IMPORT` stays high. One **unverified** negative, recorded as such and not acted on:
OCHA's November access snapshot reportedly says armed groups damaged EVD screening facilities in
Morobo.

**CAR, −7.3 %, for elapsed zero.** Nord-Ubangi (10/1), Bas-Uélé (13/4) and Sud-Ubangi (2/1)
unchanged for a **fourth** consecutive week, and on 7 December the DRC Ministry of Health declared
Sud-Kivu, Sud-Ubangi, Bas-Uélé and Nord-Ubangi past 42 days. Why only 7 %: **WHO's RRA v5 states
explicitly that detection of cases in Nord-Ubangi, which borders CAR, increases the risk to that
country**, and names CAR for "particular attention"; CAR's health minister warned on 9 November
that the epidemic front is nearing Bambouti and Obo; CAR is the lowest-scored neighbour on WHO's
readiness table (38 %) with a >1,500 km largely unmonitored river frontier and is among the three
worst risk-vs-readiness mismatches; **and nothing CAR-specific has been published since 14 August**
— a zero you cannot observe is weak evidence.

**Rwanda, +3.3 %, and the reason moved this week.** The **Butembo–Lubero–Kanyabayonga axis** — the
road toward Rutshuru and thence Rwanda — took **70 cases** (Katwa +31, Musienene +13, Kyondo +10,
Butembo +9, Masereka +4, Lubero +3) against about 40 the week before: **+75 % on the one axis that
connects the active epidemic to Rwanda at all**. MSF has isolation units in Rutshuru and Kibirizi;
the medRxiv model names **Karisimbi**, a Goma health zone, among its five likely new zones.
Against: **Kibirizi did not become a cluster** — still frozen at one case and one death three weeks
on; Goma still at 1 cumulative; the Rwanda-facing zones took zero. Rwanda remains the best-prepared
neighbour (WHO Q3 readiness 94 %, four BioFire platforms and seven testing sites, the Katuna/Gatuna
joint simulation with Uganda of 10–12 November explicitly on Bundibugyo, the 2024 Marburg record).
**Two things cannot be assessed and are named**: (i) Goma and Rutshuru are under AFC/M23
administration and the Kibirizi case was confirmed by a laboratory in M23-held territory, so
"Kibirizi is still one case" is weaker evidence than it would be elsewhere; (ii) **no
Rwanda-specific reporting from October, November or December 2026 exists** on the status of the
Goma–Gisenyi crossings, screening volumes, alerts or RBC readiness — everything is May–July plus
the Katuna exercise, which is on the *Uganda* border. **This is the most consequential evidence gap
in this deliverable.** The sources also disagree sharply: *Nature Health* ranks Rwanda **second of
46**, driven by the pre-closure Goma–Gisenyi volume (~80,000 people/day); the Lancet ID hazard
model, anchored on proximity to the active chains, puts it at **8.6 %**. **Goma is ~350 km south of
Beni and Sud-Kivu has three cases in the whole outbreak**, so this file weights the Lancet framing.

**Republic of the Congo, +1.1 %, a token move.** Makiso-Kisangani restarted (49 → 50 on 9 December),
and it is the provincial capital at the head of river navigation — the one place in Tshopo whose
cases matter for Brazzaville. Tshopo's whole week was that single case. **Nothing RoC-specific has
been published since 1 July 2026.** The source contradiction is the sharpest in this file and is not
resolved: WHO names it among four for "particular attention" because of heavy Brazzaville–Kinshasa
travel, while *Nature Health* classifies it **low risk — the only neighbour so classified**. The
WHO pathway runs Tshopo → Kisangani → river → Kinshasa → Brazzaville, which is long and indirect,
and Kinshasa is not among the eight affected provinces. This file sits near the *Nature Health*
reading and prices the single Makiso case rather than the corridor.
*A source warning recorded so it is not repeated*: the English Wikipedia page "2026 in the Republic
of the Congo" states that confirmed Ebola cases in the Republic of the Congo passed 10,000 on
27 October. **That is a DRC mix-up**, contradicted by WHO, ECDC, Africa CDC and US CDC, and is not
used.

**Burundi, −2.9 %, with a new countervailing fact that keeps the trim small.** Sud-Kivu stands at 3
cumulative cases, took zero again, and is one of the four provinces declared past 42 days; Beni is
~400–500 km away by road. **But more than 156,000 people (~26,000 households) have been displaced
from the Plaine de la Ruzizi since 20 November and had received no assistance as of 10 December** —
the Uvira hinterland immediately adjacent to Gatumba, the largest movement event in this corridor in
the whole outbreak. It does **not** raise the hazard, because the province those people are moving
within has three cases in seven months; it stops the hazard being trimmed by more than elapsed time.
Burundi remains the clearest inter-source contradiction: *Nature Health* high quartile with among
the three largest readiness gaps, Lancet ID at 2.0 %. **WHO has no readiness score for Burundi at
all** — the only such gap — and nothing Burundi-specific has been published since August 2026.

**Tanzania, Zambia, Angola** are trimmed for elapsed zero or held. Tanzania's crossings that appear
in its preparedness record (Tunduma, Mutukula, Kabanga–Kobero) face **Zambia, Uganda and Burundi,
not DRC**; 64 alerts investigated from 21 regions, 11 meeting the suspected-case definition, all
eleven negative. Zambia has **never** recorded a confirmed EVD case; four Q3 alerts, all negative.
**Angola is held rather than trimmed because no Angola-specific update of any kind exists after
July 2026** — no MoH source, no named crossing, no alert data, no screening volumes.

**`LOCAL_GIVEN_IMPORT` — the whole table is held exactly, and the hold is deliberate.**

| | CAR | South Sudan | Burundi | RoC | Angola | Uganda | Rwanda | Zambia | Tanzania |
|---|---|---|---|---|---|---|---|---|---|
| P(local \| import) | 0.63 | 0.58 | 0.56 | 0.53 | 0.45 | 0.37 | 0.35 | 0.33 | 0.33 |

**The ordering is almost the reverse of the importation ordering, and that inversion is the
substantive point of this deliverable: the countries most likely to receive a case are not the ones
best able to hold it.** Last run cut every value by 0.02 on two dated aggregate facts (WHO AFRO's
Q4 readiness average rising to 64 % from 55 %, and Nigeria's declaration). **Nothing comparable
happened this week**: Kenya's declaration is *due* 23 December but has **not happened** — a clock
running is not a new fact, and the previous run established that principle, applied symmetrically
here; there is no new readiness assessment, no WHO RRA v6, and no published priority
recategorisation. The WHO DG's 9 December statement is a restatement of a record this table already
prices. **The ranking does not move either**, because nothing published this week differentiates
between the nine — WHO's own risk table puts all nine in one bucket. Counter-evidence carried rather
than netted: the Uganda–Rwanda simulation of 10–12 November **found real gaps** (officials lacked
direct contact details for counterparts across the border; evacuation, sample collection and sample
preservation all remain problems). Those two are already the lowest in the table and are not raised
for it.

### 5.5 The published probabilities

`forecasts/all/spread/2026-12-15_full.csv` — 80 rows (9 neighbours + `ANY_NEIGHBOUR`, each 2 events
× 4 horizons). Cumulative, so non-decreasing across +1…+4.

| Neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.056 / 0.108 / 0.157 / **0.204** | 0.008 / 0.021 / 0.036 / **0.051** |
| South Sudan | 0.023 / 0.045 / 0.067 / **0.087** | 0.005 / 0.014 / 0.024 / **0.034** |
| Central African Republic | 0.019 / 0.038 / 0.056 / **0.074** | 0.005 / 0.012 / 0.021 / **0.031** |
| Rwanda | 0.013 / 0.025 / 0.036 / **0.049** | 0.002 / 0.004 / 0.008 / **0.012** |
| Republic of the Congo | 0.009 / 0.018 / 0.027 / **0.035** | 0.002 / 0.005 / 0.009 / **0.013** |
| Burundi | 0.007 / 0.014 / 0.020 / **0.027** | 0.002 / 0.004 / 0.007 / **0.010** |
| Tanzania | 0.004 / 0.008 / 0.012 / **0.016** | 0.001 / 0.001 / 0.003 / **0.004** |
| Zambia | 0.003 / 0.005 / 0.007 / **0.010** | 0.000 / 0.001 / 0.002 / **0.002** |
| Angola | 0.002 / 0.004 / 0.006 / **0.008** | 0.000 / 0.001 / 0.002 / **0.002** |
| **ANY_NEIGHBOUR** | 0.128 / 0.238 / 0.334 / **0.417** | 0.024 / 0.062 / 0.105 / **0.150** |

**Bounds check at +4**: `max_i p_i = 0.204 ≤ ANY = 0.417 ≤ min(1, Σ_i p_i) = 0.510`. ANY sits well
below the sum, which is what positive dependence through the shared incidence path produces.
`local_transmission ≤ imported_case` holds at every neighbour and horizon.

### 5.6 Drivers that could not be assessed

* **No per-country numeric importation probability in a stated window exists for eight of the
  nine.** *Nature Health* publishes rank order and quartiles only — verified again this week, and
  percentages must not be attributed to it. WHO AFRO's 99 % for South Sudan is the sole exception
  and is open-ended rather than windowed. The Lancet ID figures are a June 2026 recalibration whose
  page returned 403.
* **Current crossing volumes for November–December 2026** at Kasindi–Mpondwe, Bunagana, Mahagi/Goli,
  Aru/Arua or the Grande Barrière. IOM's DTM flow monitoring covers eight DRC–Uganda crossings but
  the newest retrievable report is **15–24 May 2026**.
* **Refugee arrivals** into Uganda, South Sudan, Rwanda or Burundi for November–December 2026. The
  newest UNHCR regional figures are 30 June / 31 July 2026 (>251,500 crossings from eastern DRC into
  Burundi, Rwanda, Tanzania, Uganda and Zambia between January 2025 and 30 June 2026). **The
  >260,000 newly displaced in Nord-Kivu and Ituri this autumn is *internal* displacement**; no
  evidence of a corresponding cross-border surge was found, and its absence is a gap, not a finding.
* **Current border status for Rwanda and Burundi** — no source after early July 2026. Uganda's
  restriction is the only one confirmed current, last confirmed 19–20 November.
* **No per-neighbour screening or alert counts** for November–December 2026. IOM's multi-country
  situation report 29 gives only aggregates (3,834,404 traveller screenings in the week to
  29 November across 279 points of entry) and reliefweb.int returned 403, so even those are
  second-hand.
* **Surveillance quality inside M23-administered territory** (Goma, Rutshuru, Kibirizi).
* **No national epidemic-intelligence bulletin** from Rwanda, Burundi, Tanzania, Zambia or Angola
  for October–December 2026 could be found at all. **Angola, CAR, the Republic of the Congo and
  Burundi have nothing dated after August.**
* **Whether the Yei (South Sudan) alert of ~12 November was formally resolved.** Context suggests it
  was folded into the Yei/Morobo yellow fever investigation (9 confirmed, 6 deaths), but no
  published result was found.

---

## 6. Deliverable 4 — Underreporting (present-state nowcast)

One reporting-rate distribution per metric, given as (median, lo90, hi90) and expanded to the 19
quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median, which honours all three inputs exactly, lives in (0,1) by
construction and is monotone in q. The other two published quantities are exact monotone
**decreasing** transforms, so their quantile columns flip sides:

```
underreporting_rate[q]   = 1 − reporting_rate[1−q]
underreporting_factor[q] = 1 / reporting_rate[1−q]
```

**Reports still pending are not underreporting — they belong to deliverable 5.**

```
REPORTING_RATE = { "cases":  (0.395, 0.240, 0.645),
                   "deaths": (0.525, 0.340, 0.790) }
```

**Both metrics rise this week, the first raise this deliverable has made in this series**, and it is
made on measured surveillance improvement rather than on a model.

### 6.1 Cases: 0.385 → 0.395 (band 0.232–0.636 → 0.240–0.645)

**What moved it**, all primary and all from the anchor week:

* **Nord-Kivu's new-sample positivity fell from 19.4 % to 6.7 % on a rising sample count
  (253 → 300 analysed).** Nord-Kivu is 60 % of the epidemic. A test yield that falls by two-thirds
  while testing effort grows is the clearest single indicator of a net catching up with its
  epidemic that this deliverable has had.
* **The post-mortem share of new cases fell from 39.1 % to 34.7 %.** Fewer of the week's confirmed
  cases were first met as corpses.
* **Ituri swabbed 69 bodies on the anchor day and found one positive (1.4 %)**, against 17–28 %
  earlier in the same week. A death-detection net sampling that heavily for that little yield is
  over-sampling, not under-sampling.
* **The hub's line-list onset-to-report delays are shortening**: p90 fell from 15 to 10 days over
  four weeks; Nord-Kivu and Ituri both sit at median 5 / p90 11–13 since 1 November. Faster
  reporting is not the same as more complete reporting, but they move together.
* **Nineteen health zones have passed 42 days with no confirmed case.**

**Why the raise is 0.010 and not 0.050:**

* **The model-based estimates have not moved at all, because epiforecasts has not rebuilt.** Its two
  ascertainment quantities still disagree: `p_drc_national` median **0.553** (90 % 0.374–0.830)
  against an onset-curve "median modelled ascertainment" near **0.40** (90 % 0.272–0.559). The US
  CDC CFA technical brief (18 November, updated 24 November, **no December successor** — re-checked)
  calibrates detection to 20–60 % with 76 % of accepted trajectories between 20 % and 40 %.
  **0.395 sits almost exactly on epiforecasts' own onset-curve figure and inside CFA's modal range**,
  and well below `p_drc_national`. The band is wide precisely because the two epiforecasts
  quantities differ by a third from each other, and it is not narrowed.
* **Access got worse even as detection got better**: only 2 of 20 health facilities in Nizi
  operational; >260,000 newly displaced since October; 119 verified attacks on health care;
  partners suspending in four provinces; 18 suspected cases in Tshopo not isolated because of
  refusal.
* **WHO's RRA v5 triangulation still stands and is only five weeks old**: ~64 % of reported deaths
  occurred **before** Ebola was detected; an average of only **15 contacts listed per confirmed
  case against an estimated 30–60 actual** (25–50 % listing success); only **8–16 % of new confirmed
  cases are identified among known followed contacts**.
* **MSF/ALIMA reporting in mid-December** (secondary, could not be verified against an MSF original
  and therefore **not acted on, only recorded**): patients in Nord-Kivu reach testing four to five
  days after symptom onset, and only 21 % of samples are collected within three days.

**Signals that could not be assessed**: no serosurvey or seroprevalence study exists for this
outbreak; no capture-recapture study exists; Africa CDC's own 30–40 % detection estimate dates from
20 August and has not been refreshed; no laboratory turnaround time is published anywhere; CFA's
calibration window **ends 6 September**, so it cannot see any of the last fourteen weeks; **and this
week the national positivity line was dropped from the SitReps entirely** (§1.6), so the single
national indicator this deliverable used for four months no longer exists.

### 6.2 Deaths: 0.515 → 0.525 (band 0.330–0.780 → 0.340–0.790)

**This reverses three consecutive cuts**, on the same kind of evidence that drove them — the burial
and swab pipeline — now pointing the other way:

* **The community-death share fell again, 62.3 % → 59.0 %**, and the WHO Director-General
  independently told the Security Council on 9 December that **"six in ten deaths occur outside
  treatment centres"**. A death inside a treatment centre is confirmed with near certainty.
* **Ituri's death-sample positivity of 1.4 % on 69 samples** (anchor day) is the strongest evidence
  this deliverable has had that the death-detection net is now sampling beyond the epidemic rather
  than behind it. Nord-Kivu's was 23.1 % on 52.
* Nord-Kivu's burial queue, which last run described as "a full day's volume and not shrinking", is
  still turning over daily rather than accumulating.

**Against the raise, and why it is only 0.010:** Africa CDC's 7 December sitrep records **99 pending
burials** in Nord-Kivu and only 33.3 % of households decontaminated; **the 493 unallocated Ituri
deaths are frozen for thirty-seven days**; an Ituri/Tshopo harmonisation is in progress and
unresolved; and the continental plan's own figure is 18,078 safe and dignified burials,
"approximately 88 % of 20,458 suspected and confirmed deaths" — **one death in eight in the known
denominator never got a safe burial**, and an unsafe burial is usually an unswabbed one.

### 6.3 The coherence constraint, and the gap that remains open

With medians (r_c, r_d) the implied true case-fatality ratio is

```
(D/r_d) / (C/r_c) = reported CFR × (r_c / r_d) = 0.4995 × (0.395/0.525) = 0.4995 × 0.7524 = 0.3758
```

so the deaths/cases reporting-rate **ratio** is exactly the factor by which this run says the true
CFR is below the reported 0.4995. The sequence of that ratio across runs is
**1.671 → 1.646 → 1.570 → 1.488 → 1.444 → 1.397 → 1.338 → 1.329**, an **eighth consecutive
narrowing**, and the implied true CFR rises from 0.352 to **0.376**.

**The gap to epiforecasts' structural CFR narrows again but is still not closed**: its 90 % lower
bound is **0.4065** against this run's implied 0.376, a gap of 0.031 where last week it was 0.036.
**This remains the largest disclosed weakness of this deliverable**, and what would close it is
stated plainly: either case reporting is higher than 0.395, or death reporting is lower than 0.525,
or the structural CFR is at the bottom of its interval. (epiforecasts also publishes a
**delay-corrected confirmed CFR of 48.3 %**, 90 % 45.2–51.4 — a different quantity, consistent with
the reported 49.95 %.)

**A second, harder problem is disclosed rather than solved.** epiforecasts' own numbers do not
compose consistently: its cumulative infections (90 % 18,602–38,353, median ~26,490) against 12,668
confirmed cases imply a case reporting fraction near **0.48**; against 6,289 confirmed deaths and a
structural CFR of 0.512 they imply a **death** reporting fraction near **0.46** — i.e. the model's
own quantities imply deaths and cases are reported at almost the same rate, while its
`death_ascertainment` (30 % CrI 0.877–0.912) and `death_confirmation` (0.368–0.462) compose to
something near **0.40**. **Three readings of one model span 0.40 to 0.55 on deaths.** This run's
0.525 sits inside that span and the lo90 of 0.340 is pulled down to carry the lowest reading.

### 6.4 The published values

`forecasts/all/underreporting/2026-12-15_full.csv` — 6 rows.

| Metric | Quantity | lo90 | median | hi90 |
|---|---|---|---|---|
| cases | reporting_rate | 0.240 | **0.395** | 0.645 |
| cases | underreporting_rate | 0.355 | **0.605** | 0.760 |
| cases | underreporting_factor | 1.55 | **2.53** | 4.17 |
| deaths | reporting_rate | 0.340 | **0.525** | 0.790 |
| deaths | underreporting_rate | 0.210 | **0.475** | 0.660 |
| deaths | underreporting_factor | 1.27 | **1.90** | 2.94 |

**The transforms are exact and the bounds swap sides**, as the spec requires:
`underreporting_rate` lo90 = 1 − `reporting_rate` hi90 (1 − 0.645 = 0.355; 1 − 0.790 = 0.210);
`underreporting_factor` lo90 = 1 / `reporting_rate` hi90 (1/0.645 = 1.55; 1/0.790 = 1.27);
medians map to medians (1 − 0.395 = 0.605; 1/0.395 = 2.53). Checked at all 19 quantile levels for
both metrics.

---

## 7. Deliverable 5 — Late reporting (recent-week backfill)

**The two-basis trap, restated because it determines the answer.** On a **report-date** basis,
right-truncation of a completed week is ~zero: a late case enters as a *new* case on its entry date
and never revises the week it belongs to. That is a counting convention, not an absence of delay.
On an **occurrence** basis (symptom onset / date of death) — what the spec asks for — it **is**
right-truncated. The cohort is the cases and deaths in the seven days ending 12 December **that
will eventually be reported as confirmed**; never-reported cases are not in the denominator, so
this deliverable is pure delay.

### 7.1 Three measurements — but a different three

**INSP's EpiDynamics panel is gone this week.** It rides on the weekly CNC deck and SE48/SE49 do
not exist (§1.3). In its place is a genuinely better input: **the hub's own published line-list
delay data**. The substitution is named so it is not silent.

**(1) The hub vintage ladder, refreshed to `as_of 2026-12-13`.** Share of the latest-version total
visible k weeks after the week ends, computed on every onset week whose k-th vintage is **not**
itself the latest (so no week contributes a mechanical 1.000):

| | values | mean | weeks |
|---|---|---|---|
| wk+0 | 0.302, 0.146, 0.182, 0.252, 0.339 | **0.2442** | 5 |
| wk+1 | 0.704, 0.599, 0.729, 0.808, 0.823 | **0.7326** | 5 |
| wk+2 | 0.829, 0.897, 0.943, 0.962 | **0.9078** | 4 |
| wk+3 | 0.944, 0.955, 0.974 | **0.9577** | 3 |
| wk+4 | 0.976, 0.983 | **0.9795** | 2 |

These are biased upward because the denominator is the current version, which is itself still
growing. **The deflation is measured, not assumed**: the four mature weeks grew by 0.37 %, 1.64 %,
1.75 % and 2.70 % between the two newest vintages, a mean of **1.615 % per extra vintage**, and a
week sitting at wk+1 has about three more vintages ahead of it, so 1.01615³ = 1.049. **The
deflation is 1.05**, up from the 1.04 the previous run applied, giving

```
0.2326, 0.6977, 0.8646, 0.9121, 0.9329
```

It is applied flat across k, which is **conservative at high k** — an older week has fewer vintages
of growth left than a younger one. The previous two runs did the same, so the cross-run comparison
is clean; the conservatism is disclosed rather than corrected.

Context for how large the backfill is: **the vintage total grew 12,917 → 13,442, +525, of which
only 108 is the new onset week — 417 of 525, or 79.4 %, was backfill into weeks that already
existed.** Even weeks three to six weeks old are still accruing 2–19 cases each.

**(2) epiforecasts' fitted delay**, unchanged because the build is unchanged. Its 4 December build
publishes "share of a median onset date's eventual reports arriving within 7 days" at **0.549**
(90 % 0.515–0.585), with an onset-to-report Gamma (shape 0.88–1.06, scale 2.41–2.96 at 30 % CrI,
mean ~2.6 days) plus a report-to-receipt mean of 4.91–5.43 days. Convolving the two at their 30 %
midpoints and averaging over a uniform onset week gives

```
0.2008, 0.7442, 0.9520, 0.9926, 0.9988
```

It measures the **filling-in of a published epi-curve raster**, with `ONSET_REPORT_MAX_DELAY = 28`
days — a different thing from individual case reporting. **And the project's own changelog records
that INSP stopped printing the symptom-onset epidemic curve from around SitRep 189 (18–19
November).** That is a real loss of official onset-date information and means this estimator is now
fitting a series its own source has stopped publishing. Weighted accordingly.

**(3) New: the hub's published line-list delays.** `auxiliary-data/weekly-reporting-delays-by-province.csv`
at `as_of 2026-12-13` carries **11,078 non-negative onset-to-report observations**: mean 7.48 d,
median 5, q25 3, q75 9, **p90 14, p95 19**, max 196. A gamma-plus-exponential-tail mixture fitted to
those statistics by grid search (mean 6.0, cv 0.80, tail weight 0.060, tail mean 30 — reproducing
median 5.02, p90 14.17, p95 19.40, mean 7.44) gives

```
0.3367, 0.8016, 0.9343, 0.9673, 0.9778
```

**It is right-truncated by construction** — the line list can only contain cases already reported,
so long delays from recent weeks are structurally absent — and the per-onset-week means falling from
7.93 to 2.11 across six weeks is that truncation made visible. **It is therefore an upper bound on
speed and takes the smallest weight.**

### 7.2 The target profile and the fit

**Weights: hub version-differencing 0.55, epiforecasts 0.30, hub line list 0.15.**
Version-differencing carries the largest weight because it *measures* exactly the published
quantity, over seven onset weeks and eleven vintages; epiforecasts is a fitted parametric delay on
a source that has stopped publishing; the line list is a direct measurement of a truncated sample.

```
wk+0  0.55×0.2326 + 0.30×0.2008 + 0.15×0.3367 = 0.2387
wk+1  0.55×0.6977 + 0.30×0.7442 + 0.15×0.8016 = 0.7272
wk+2  0.55×0.8646 + 0.30×0.9520 + 0.15×0.9343 = 0.9013
wk+3  0.55×0.9121 + 0.30×0.9926 + 0.15×0.9673 = 0.9445
wk+4  0.55×0.9329 + 0.30×0.9988 + 0.15×0.9778 = 0.9594
```

**What this changes from last run** (0.208, 0.716, 0.915, 0.958, 0.972): **faster at wk+0 and
slower from wk+2**. Both moves are observations: the hub's newest vintage pushed the measured wk+0
share from 0.226 to 0.244 (and the new line-list source says faster still), while the **same**
vintage revealed that weeks three to six weeks old are *still* accruing, which drags the tail out.
**This run says the first week arrives faster and the last few per cent arrive slower.**

**An independent cross-check that did not exist before, and it agrees.** The hub's fifteen modelling
teams nowcast the onset weeks this file has already observed:

| Onset week | Reported (vintage 12-13) | Hub consensus nowcast | Implied completion | This run's target |
|---|---|---|---|---|
| 2026-11-28 (wk+2) | 440 | 512 | 0.859 | 0.9013 |
| 2026-12-05 (wk+1) | 389 | 498 | 0.781 | 0.7272 |
| 2026-12-12 (wk+0) | 108 | 515 | 0.210 | 0.2387 |

**Mean absolute difference 0.043 across three horizons, from fifteen modelling teams that never saw
this file. That is the closest external agreement this deliverable has achieved.**

**The death profile has no new direct anchor, and the ratios are held.** SE47's line-list
completeness slide ("décès confirmés : 183 vs 226, −19 %", a ratio of 0.810) was the last direct
measurement and SE48 does not exist. The deaths/cases completion ratios are held at
**0.890, 0.930, 0.970, 0.985, 0.993**, giving a death target of
**0.2124, 0.6763, 0.8742, 0.9304, 0.9527**. Supports for keeping them fast: the community-death
share fell again and Ituri swabbed 69 bodies for one positive. Counter-evidence, carried in the
wider spread rather than the centre: 99 pending burials in Nord-Kivu, 493 unallocated Ituri deaths
frozen for a thirty-seventh day, and an unresolved harmonisation.

**The fit.** The four central parameters per metric were fitted to the five target numbers **by grid
search, not chosen** — over mean 5.0–13.0 step 0.1, cv 0.50–1.20 step 0.02, tail weight 0.000–0.200
step 0.005, tail mean ∈ {25,30,40,50,60,70,85,100,125,150}:

| Metric | mean | cv | tail weight | tail mean | SSE | fitted profile |
|---|---|---|---|---|---|---|
| cases | **7.1 d** | 0.68 | 0.110 | 30 d | 0.0000037 | 0.2397, 0.7278, 0.9002, 0.9448, 0.9604 |
| deaths | **8.0 d** | 0.70 | 0.085 | 50 d | 0.0000101 | 0.2128, 0.6777, 0.8744, 0.9329, 0.9515 |

**Cases 7.7 → 7.1 days, cv 0.64 → 0.68, tail weight 0.060 → 0.110**: the body speeds up and the tail
gets heavier — exactly what a faster first week and a longer-accruing remainder demand.

**The fitted body is validated against an independent number, better than ever before**: the fitted
case distribution gives **F(7) = 0.5412 against epiforecasts' published 0.549** for the same
quantity — **a 1.4 % disagreement** between a profile fitted to the hub's version-differences and
line list and a parameter fitted to a different data source by a different team on a different
likelihood. Last run the same comparison was 7.8 % apart. Resulting profiles: cases F(7) 0.541,
F(14) 0.851, F(21) 0.931, F(28) 0.955; deaths F(7) 0.487, F(14) 0.813, F(21) 0.915, F(28) 0.945.

**Deaths 8.3 → 8.0 days, cv 0.64 → 0.70, tail weight 0.095 → 0.085, tail mean 30 → 50.** The
case-death mean gap narrows to 0.9 days. The death tail is now **lighter but longer** than the case
tail: less of the death cohort arrives late, but what does arrive late trails further — the shape of
a pipeline clearing its routine work (Ituri's 69 swabs) while a known block of 493 deaths sits
unallocated.

`mean_log_sd`, `cv_log_sd` and `tail_w_sd` are held at the previous run's values. They are **not**
narrowed despite the three sources agreeing well on the blend, because the raw spread at wk+0 is
**0.201–0.337 — wider than last run's 0.185–0.217** — and the new line-list source is the
widest-apart of the three with a real truncation bias.

**Signals that could not be assessed**: no DRC line list with onset dates is published by INSP
itself — **and INSP has now stopped printing the onset epidemic curve altogether since ~SitRep 189**,
so the hub's line list is the only current onset-date source and **two of this run's three
estimators ultimately rest on it**; no current laboratory backlog or turnaround figure is published
anywhere; and the split between **refusal** (permanent loss, deliverable 4 — N°212 records eighteen
suspected cases in Tshopo not isolated because of refusal) and **deferral** (recoverable delay,
here) is still made from the burial tables' own wording, which does not separate refusal from
failure. One item falls **between** the two deliverables and is in neither: WHO's RRA v5 records
that probable deaths, including pre-declaration ones, "are undergoing detailed Ministry of Health
validation; this inclusion could increase the reported CFR" — a known, bounded, deliberately-delayed
cohort of unknown size and timing, outside the seven-day cohort measured here and not a permanent
loss. It is carried in `RATIO_MAX` and the Numbers upper tail instead, and this sentence is the
disclosure that it falls between the two definitions.

### 7.3 The published fractions

`forecasts/all/future_underreporting/2026-12-15_full.csv` — 18 rows (9 per metric), keyed to
`current_week_ending` 2026-12-12.

| Metric | Quantity | Horizon | Week ending | lo90 | median | hi90 |
|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 2026-12-12 | 0.680 | **0.759** | 0.831 |
| cases | late_report_fraction | +1 | 2026-12-19 | 0.425 | **0.482** | 0.538 |
| cases | late_report_fraction | +2 | 2026-12-26 | 0.114 | **0.171** | 0.226 |
| cases | late_report_fraction | +3 | 2027-01-02 | 0.022 | **0.045** | 0.078 |
| cases | late_report_fraction | +4 | 2027-01-09 | 0.009 | **0.016** | 0.029 |
| cases | still_unreported_fraction | +1 | 2026-12-19 | 0.184 | **0.273** | 0.375 |
| cases | still_unreported_fraction | +2 | 2026-12-26 | 0.062 | **0.102** | 0.157 |
| cases | still_unreported_fraction | +3 | 2027-01-02 | 0.034 | **0.057** | 0.084 |
| cases | still_unreported_fraction | +4 | 2027-01-09 | 0.023 | **0.040** | 0.058 |
| deaths | unreported_this_week | 0 | 2026-12-12 | 0.699 | **0.785** | 0.863 |
| deaths | late_report_fraction | +1 | 2026-12-19 | 0.389 | **0.459** | 0.531 |
| deaths | late_report_fraction | +2 | 2026-12-26 | 0.136 | **0.193** | 0.252 |
| deaths | late_report_fraction | +3 | 2027-01-02 | 0.026 | **0.058** | 0.098 |
| deaths | late_report_fraction | +4 | 2027-01-09 | 0.008 | **0.019** | 0.040 |
| deaths | still_unreported_fraction | +1 | 2026-12-19 | 0.215 | **0.322** | 0.440 |
| deaths | still_unreported_fraction | +2 | 2026-12-26 | 0.067 | **0.128** | 0.207 |
| deaths | still_unreported_fraction | +3 | 2027-01-02 | 0.031 | **0.070** | 0.115 |
| deaths | still_unreported_fraction | +4 | 2027-01-09 | 0.019 | **0.050** | 0.083 |

**The identities hold exactly on every scenario and only approximately for the medians**, which is
what the spec requires. Per scenario, `unreported_this_week = Σ late_report_+k + still_unreported_+4`
and `still_unreported_+k = unreported_this_week − Σ_{j≤k} late_report_+j`, by construction from one
drawn delay distribution. On the published medians the first identity closes to within **0.005 on
cases** (0.759 vs 0.482+0.171+0.045+0.016+0.040 = 0.754) and **0.006 on deaths** (0.785 vs 0.779) —
the expected residual from taking quantiles of a non-linear function. At **every** quantile level,
`still_unreported` is non-increasing in k and ≤ `unreported_this_week`; checked at all 19 levels.

**Deaths are slower than cases at every horizon**, as they have been throughout: 0.785 unreported at
week's end against 0.759, and 0.050 still unreported at +4 against 0.040.

---

## 8. Cross-deliverable reconciliation

### 8.1 Numbers ↔ turning points

**Not a reconciliation after the fact: the two deliverables are one object.** The same
`M.Simulation(p, 200000, 20261215)` produces both. `emit_numbers` takes quantiles of the paths;
`emit_turning_points` classifies **each path's** reported new-case and new-death series into exactly
one regime at each horizon and sums the path weights. **The median is never classified on its own.**
Changing any Numbers parameter changes the regime probabilities automatically, and the only inputs
turning points adds are the three classification constants `G_NOW`, `TREND_BAND` and
`PLATEAU_BAND`, all computed from the observed series by the formulas in §4.2.

The visible consequences this run, each traceable to a Numbers parameter:

* `TAU_DRIFT` 0.160 → 0.150 narrows the long-horizon fan, which **raises** `continued_trend` at +3
  and +4 (0.49, 0.54) relative to what the same band would have produced last run.
* `TREND_BAND` narrowing 0.0277 → 0.0247 works the other way, making `continued_trend` a smaller
  target at every horizon.
* `HOLIDAY_SHADE_SD = 0.030` at +2…+4 adds per-path reporting-calendar noise, which pushes a little
  mass out of `continued_trend` at exactly those horizons — visible in the deaths row, where
  `any_substantial_change` is 0.54, **0.55**, 0.54, 0.52 rather than monotone.
* The death asymmetry (`peak_decline` 0.32 → 0.40 against `reacceleration` 0.19 → 0.12) is a direct
  read-out of `RATIO_0 = 0.5786` tying a flat death path to a flat case path while `G_NOW` for
  deaths is +2.68 %/wk. **The two deliverables are telling one story: the death trend windows say
  +4 %/wk and the joint distribution does not believe the series will sustain it.**

### 8.2 Numbers ↔ underreporting

**The Numbers deliverable forecasts *reported* counts, so ascertainment enters it only through
*changes* in reporting over the window, not through its level.** This run **assumes stable
ascertainment across the four weeks**, with one explicit exception: `SHADE_SURVEILLANCE = 0.975`
prices a 2.5 % reporting drag from the access situation in §2.3, and `HOLIDAY_SHADE` prices a 2 %
calendar effect at +2 and +3. **Neither is a change in the underreporting *level* of deliverable 4**
— they are short-run reporting-rate perturbations inside the window, and deliverable 4's 0.395 is a
present-state nowcast at the anchor.

**The two deliverables disagree in direction this week, and the disagreement is deliberate and
stated.** Deliverable 4 **raises** the case reporting rate (0.385 → 0.395) on measured detection
improvement, while Numbers **keeps** a 2.5 % surveillance drag. These are not contradictory: the
improvement is in *detection yield* (positivity, post-mortem share, delays), the drag is on
*access* (Nizi's 2-of-20 facilities, 260,000 displaced, strike action). A system can be finding a
larger share of the cases it can reach while reaching fewer of them.

**The reported death-to-case relationship is kept consistent with the different ascertainment of
cases and deaths.** Deaths are not modelled independently: they are generated from the case paths
through `RATIO_0 = 0.5786`, the **reported** ratio, which is derived from the observed reported
series. Deliverable 4 then says cases are reported at 0.395 and deaths at 0.525 — a ratio of
**1.329** — so the model's reported CFR is *mechanically* higher than the true one by that factor,
and §6.3 states exactly what that implies (true cumulative CFR 0.376 against a reported 0.4995).
**The two deliverables never apply an ascertainment correction twice**: Numbers lives entirely on
the reported scale, deliverable 4 maps reported → true, and nothing maps back.

**One number worth stating because it is where the deliverables meet.** This run's +1 median of 452
reported cases against a reporting rate of 0.395 implies about **1,144 true infections by onset in
that week**, and 262 reported deaths against 0.525 implies about **500 true deaths**. That weekly
pair gives a true weekly CFR near 0.44 — higher than the 0.376 cumulative figure, because this
week's *reported* ratio (0.589) is itself well above the cumulative 0.4995. **The gap between those
two is a restatement of the elevated recent ratio §3.6 describes, carried honestly rather than
smoothed away.**

**And this is where the R_t tension of §3.5 resolves.** Four of five hub models read R_t above one
while the reported series is flat. With ~40 % ascertainment and a falling test yield, **a flat
reported series is consistent with a slowly growing true epidemic** — the reported count is a
constant fraction of a growing total only if ascertainment falls, and ascertainment is instead
rising slightly. So this run's reading is that the true epidemic is close to flat too, and the hub's
above-one R_t estimates are being computed on an onset week that is **21 % reported** and therefore
dominated by nowcast. That is a falsifiable statement: if the 12 December onset week backfills to
~515 rather than to the ~460 this profile implies, the hub is right and this run is wrong.

### 8.3 Late reporting ↔ underreporting

**The two partition the missing reports**: deliverable 4 covers reports that **never** arrive,
deliverable 5 the delay among reports that **do**. The denominators are disjoint by construction —
deliverable 5's cohort is explicitly "cases that will eventually be reported as confirmed", so
never-reported cases are outside it.

**The implied share of the cohort's true cases reported by +k**, assuming the cohort's ascertainment
matches the underreporting estimate, is `reporting_rate × (1 − still_unreported_+k)`:

| Horizon | Cases: 0.395 × (1 − still) | Deaths: 0.525 × (1 − still) |
|---|---|---|
| +1 | 0.395 × 0.727 = **0.287** | 0.525 × 0.678 = **0.356** |
| +2 | 0.395 × 0.898 = **0.355** | 0.525 × 0.872 = **0.458** |
| +3 | 0.395 × 0.943 = **0.372** | 0.525 × 0.930 = **0.488** |
| +4 | 0.395 × 0.960 = **0.379** | 0.525 × 0.950 = **0.499** |

**Is that plausible?** Yes, and the shape is the check. Each column rises toward — but never
reaches — its deliverable-4 asymptote (0.395 and 0.525), reaching **96 %** and **95 %** of it by +4.
That is the right structure: four weeks after a cohort's week, almost all of the reports that will
ever arrive have arrived, and what is left missing is the permanent loss deliverable 4 measures.
At +1, only **29 % of the week's true cases and 36 % of its true deaths are on the books** — so
**roughly seven in ten of the real cases in the anchor week are, right now, either not yet reported
or never will be.** That is a strong claim and it is exactly what a 34.7 % post-mortem detection
share and 8–16 % contact-derived case finding imply.

### 8.4 Late reporting ↔ numbers

**Late reports arriving within the horizon intervals are part of the reported counts in Numbers, and
the two are kept consistent by construction of the basis.** Numbers forecasts the **report-date**
series — the differenced cumulative chain — which already *contains* all backfill arriving in each
week, whatever onset week it belongs to. Deliverable 5 forecasts the **occurrence-date** completion
of one cohort. In a roughly stationary epidemic the two coincide in level: if onset incidence is
near-constant at L, the report-date count in any week is `L × Σ_k f_k = L`, because each week
receives from many cohorts what the current cohort is losing to the future. **The case series has
been near-stationary for four weeks (445, 497, 440, 452), so no basis adjustment is applied, and
that is the assumption stated.**

**The backlog arrival assumed in deliverable 5 is the same one Numbers uses implicitly.** This run's
profile says 48.2 % of the 12 December cohort arrives during the week ending 19 December and a
further 17.1 % during the week ending 26 December. Those arrivals are already inside the 452 and
441 medians, because those medians were fitted to a *report-date* history that contains exactly
this backfill pattern every week.

**Reading the recent dip in light of the late-reporting estimate — and there is one to read.** The
hub's onset series shows **108 cases for the onset week ending 12 December**, which looks
catastrophic next to a report-date 452. It is not a dip: at 0.239 completion, 108 observed implies
an eventual **~452** for that onset week (108/0.239 = 452) — the report-date count almost exactly.
Similarly the onset week ending 5 December stands at 389 at 0.727 completion, implying ~535, above
its report-date 440. **So the onset basis gives no evidence of decline and mild evidence of the
opposite, and anyone reading the hub's raw target data as an epidemic curve would see a collapse
that does not exist.** The US CDC CFA brief's standing warning — "any decreases in weekly reported
incidence should be interpreted with caution" — applies in this direction too.

### 8.5 Spillover ↔ the rest

**Same anchor, same hotspot read, same simulated paths.** Three mechanical links:

1. **The hazards are scaled by the Numbers paths.** `h_ik = H_i × (C_k/C_0)^0.65` is evaluated on
   the same 200,000 case paths, so the ~24 % of paths that `reacceleration` identifies at +4 are
   exactly the paths on which every neighbour's hazard is highest. `ANY_NEIGHBOUR` is the
   path-fraction with at least one event, so the positive dependence those shared paths create is
   priced rather than assumed away — which is why ANY at +4 is 0.417 against a sum of 0.510.
2. **Every border-facing count comes from the same zone deltas as §1.5**, asserted in code against
   the province rows and the national total. The spillover deliverable cannot assert a corridor
   intensity that the Numbers deliverable's data does not support.
3. **The DRC trajectory near each border enters that neighbour's probability explicitly** (§5.4):
   Uganda rises because the Kasindi corridor grew 12 % and Mutwanga — the Mpondwe border zone — took
   25 cases; CAR falls because its three facing provinces took zero for a fourth week; Rwanda rises
   a little because the Butembo–Lubero axis took 70 cases (+75 %) even though the Rwanda-facing
   zones took none; the Republic of the Congo rises a little because Makiso-Kisangani restarted;
   South Sudan is held because Haut-Uélé's decline and the Uganda-closure pathway shift cancel.

**The turning-point read enters too.** `peak_decline` carries 0.23–0.28 of the case mass across
horizons, and those are the paths on which the corridor hazard falls; `reacceleration` carries
0.23–0.31, and those are the paths on which it rises. **The spillover intervals are wide for the
same reason the Numbers intervals are**, not for an independent reason.

**One deliberate asymmetry, stated so it is not mistaken for an error.** The epidemic's centre of
mass moving to Nord-Kivu raises Uganda and Rwanda while the geographic freeze (no new zone for three
weeks, nineteen zones past 42 days) lowers CAR, South Sudan's border zones, Burundi and Tanzania.
**The same two facts that make the Numbers deliverable flat make the spillover deliverable
*concentrate*.** A flat national total that is 60 % Nord-Kivu is a more dangerous epidemic for
Uganda than a rising national total spread across eight provinces would be.

---

## 9. Self-check

**Row counts and headers.** numbers 16, turning_points 40, spread 80, underreporting 6,
future_underreporting 18 — **160 rows**. Every header matches the specification **character for
character**, verified by direct comparison against the spec strings, not by eye.

**Shared-frame columns identical across CSVs.** `forecast_date` = 2026-12-15 on all 160 rows;
`anchor_date` = 2026-12-12 on all 160 rows; `country`/`source_countries` = DRC; the
horizon → (`days_from_anchor`, `horizon_date`) map is `+1 → (7, 2026-12-19)`,
`+2 → (14, 2026-12-26)`, `+3 → (21, 2027-01-02)`, `+4 → (28, 2027-01-09)` in all three files that
carry it; `current_week_ending` = 2026-12-12.

**Numbers (16 rows).** Interval ordering lo90 ≤ … ≤ median ≤ … ≤ hi90 at all 19 levels on all 16
rows; all values non-negative integers; every cumulative quantile ≥ the anchor (13,210 / 6,598);
cumulative non-decreasing across +1…+4 at every quantile level; **+1 cumulative = anchor + +1 new at
every one of the 19 levels on both metrics**; `new` and `cumulative` derived from one joint
distribution so the identity holds on every path.

**Turning points (40 rows).** `continued_trend + any_substantial_change = 1` and
`any_substantial_change = plateau + peak_decline + reacceleration` exactly on all eight
metric × horizon cells (rounding forced to close); all probabilities in [0,1] to 2 dp; regimes
defined on new cases and new deaths, each from its own series; probabilities derived by classifying
every path of the Numbers distribution; **non-monotone across horizons, which the spec permits**
(cases `any` falls 0.59 → 0.46, deaths `any` runs 0.54, 0.55, 0.54, 0.52).

**Spillover (80 rows).** Non-decreasing across +1…+4 for all 10 entities × 2 events;
`local_transmission ≤ imported_case` at every entity and horizon;
`max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at all four horizons for both events (at +4:
0.204 ≤ 0.417 ≤ 0.510 for imports, 0.051 ≤ 0.150 ≤ 0.159 for local); 3 dp; dependence assumption
stated and justified (§5.3).

**Underreporting (6 rows).** Ordering on all three quantities; `reporting_rate` ∈ (0,1];
`underreporting_rate` = 1 − `reporting_rate` and `underreporting_factor` = 1/`reporting_rate` as
exact monotone transforms with bounds swapped, verified at all 19 levels within the published
rounding; rates to 3 dp, factor to 2 dp.

**Late reporting (18 rows).** Ordering on all 18 rows; all fractions in [0,1];
`still_unreported` non-increasing in k and ≤ `unreported_this_week` **at every quantile level**;
the two identities hold **exactly on every scenario** by construction and close to within 0.005
(cases) and 0.006 (deaths) on the published medians; 3 dp.

**Every reconciliation in §8 holds or is explained.** The one deliberate disagreement — deliverable
4 raising case reporting while Numbers keeps a surveillance drag — is stated and explained in §8.2
(detection yield versus access).

**Every CSV value is traceable to the method.** No value is typed: `run_2026_12_15.py` computes all
160 from named parameters, each with its dated evidence in the comment above it, and prints the
intermediate quantities (blend, shades, `MU_DRIFT`, `RATIO_0`, the autocorrelations, the band) so
the comments cannot drift from the numbers.

**Every current-outbreak figure and web input is cited with URL and publication date** in §1–§7.

**Reproducibility.** Pure Python standard library, fixed seed (`SEED = 20261215`), 200,000 paths,
60,000 delay scenarios. As a check on the engine, `run_2026_12_08.py` was re-run before this work
began and reproduced its committed CSVs **bit for bit**.

**One defect in the repository found and fixed.** `reasoning/code/validate_2026_12_08.py` imported
`run_2026_12_01`, so it validated the **previous** run's CSVs rather than its own. The import is
corrected in this commit and the 2026-12-08 deliverables pass all 160 checks under the corrected
validator. `validate_2026_12_15.py` imports `run_2026_12_15`.

### Summary

The outbreak is on a **plateau near 455 confirmed cases a week** that three independent
descriptions now agree on — this file's trend windows, the BDBV hub's fifteen-team consensus, and a
*Nature*-indexed gravity-kernel preprint's "440–510 cases/week". The anchor week added **452 cases
and 266 deaths** to reach **13,210 / 6,598**, and the previous run's +1 forecast of 452 was exact,
as was its +1 cumulative median of 13,210. What has changed is not the level but the **geography and
the quality of the data**: Nord-Kivu now takes 59.7 % of cases and 63.9 % of deaths with the twelve
Kasindi-corridor zones absorbing **all** of its growth at 38.6 cases a day, while nineteen health
zones have passed 42 days with no case and no new zone has been touched in three weeks — so the
epidemic is simultaneously concentrating and shrinking its footprint. Surveillance improved
measurably (Nord-Kivu's test positivity fell 19.4 % → 6.7 % on rising sample volume; Ituri swabbed
69 bodies for one positive), which lifts both reporting rates for the first time in this series,
while access deteriorated (only 2 of 20 facilities operational in Nizi, 119 verified attacks on
health care, the MONUSCO mandate expiring inside the +1 window), which holds the 2.5 % surveillance
drag in place. **The five deliverables are mutually coherent**: Numbers and Turning points are one
Monte-Carlo object, Spillover is scaled by the same incidence paths and the same zone-level
geography, Underreporting and Late reporting partition the missing reports with the implied
cohort-completion rising to 96 % of its asymptote by +4, and the single disagreement between
deliverables — better detection against worse access — is stated rather than smoothed.
