# BDBV 2026 — DR Congo outbreak forecast, run of 2026-12-01

**Forecast date** 2026-12-01 · **Anchor** 2026-11-28 (Saturday) · **Country** DRC ·
**Horizons** +1 2026-12-05, +2 2026-12-12, +3 2026-12-19, +4 2026-12-26 (7/14/21/28 days)

**Anchor** — 12,318 confirmed cases / 6,056 confirmed deaths, INSP SitRep N°198,
data of 28 November 2026, published 29 November, uploaded 2026-11-30T18:45:58.

**Anchor week** — the seven days 22–28 November: **497 confirmed cases / 246 confirmed deaths**.

**Neighbour set (9)** — Uganda, Central African Republic, South Sudan, Rwanda,
Republic of the Congo, Burundi, Tanzania, Zambia, Angola.

**Files produced**

| Deliverable | Path | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-01_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-01_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-01_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-01_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-01_full.csv` | 18 |

**Code** — `reasoning/code/run_2026_12_01.py` (every judgment call is a named
parameter with its dated evidence in the comment above it) on the unchanged
engine `reasoning/code/bdbv_model.py`; re-checked by
`reasoning/code/validate_2026_12_01.py`.

```sh
python3 reasoning/code/run_2026_12_01.py        # build the five CSVs
python3 reasoning/code/validate_2026_12_01.py   # re-check every constraint
```

---

## 0. The headline: the decline last run read was not there, and the grid is restored

Two things define this run, and they are connected.

**First, SitRep N°191 exists after all.** Last run could not find it — the daily chain
stopped at N°190 (data of Friday 20 November) and the run moved the whole grid to
Saturday→Friday weeks rather than accept a six-day anchor. N°191 (data of Saturday
21 November) was uploaded at **2026-11-24T23:01:52**, hours after that run was built, and
N°192–N°199 followed. **The INSP epi-week convention is therefore restored**: weeks run
Sunday–Saturday, the anchor is a Saturday, and the twelve-week history collected by the
runs through 2026-11-17 is valid again without re-collection.

**Second, the week that last run forecast to decline rose 12 % instead.** Last run put the
week ending Friday 27 November at a median of 438 cases — *below* its anchor week, the
first time this series had done that — on three negative trend windows and a three-day
positivity collapse. The observed figure is **12,254 − 11,762 = 492 cases and
6,025 − 5,775 = 250 deaths**. And the fully observed Sunday–Saturday anchor week,
22–28 November, is **497 cases / 246 deaths** against 445 / 242 the week before: **+11.7 %
on cases**.

**The reversal is not a grid artefact, and that is checked rather than asserted.** On the
Saturday→Friday grid last run used, extended one week, the four/six/eight-week case slopes
are now +1.90 %, −0.86 %, −0.71 % (mean +0.11 %); on the restored Sunday–Saturday grid they
are +2.54 %, −1.37 %, +0.20 % (mean +0.45 %). **Both grids now read flat-to-slightly-positive
where last week's read −3.15 %/week.**

This run therefore returns `SHADE_SURVEILLANCE` to neutral, cuts `G_LONG` from −0.025 to
−0.012, moves weight from the steep-decline candidates to the published model, and places
its +1 central path **above** the anchor week.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

Institut National de Santé Publique (INSP), DR Congo — daily *SitRep MVE-BDBV*, PDFs under
`https://insp.cd/wp-content/uploads/2026/11/`. Every figure below was read from its own PDF
with `pdftotext -layout`; each report was identified by the data date printed **inside** the
PDF, not by its filename. For N°184 and N°190–N°199 the masthead
`SitRep N°NNN/MVE-BDBV/DD/11/2026`, the printed *Date de rapportage* and the filename agree
in every case — unlike the historical collection, where two mismatches had to be handled.

**SitRep N°200 (data of Monday 30 November) does not exist at this cutoff.** The media
endpoint (`https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc`)
and the posts endpoint both stop at N°199, and the single most recent upload of *any* kind to
insp.cd is `SitRep_N199_29-11-2026_corrige_VF.pdf` at 2026-11-30T18:53:44. Re-queried
2026-12-01.

### 1.2 The daily chain through the anchor week, and the audit of it

| Date | SitRep | Published | Uploaded (GMT) | Cum cases | Cum deaths | Stated 24h (comm+CTE) | Samples | Pos. | Contacts seen |
|---|---|---|---|---|---|---|---|---|---|
| Sat 21/11 | N°191 | 22/11 | 2026-11-24T23:01:52 | 11,821 | 5,810 | +59 / +35 (23+12) | 752 | 7.8 % | 80.4 % |
| Sun 22/11 | N°192 | 23/11 | 2026-11-24T23:06:44 | 11,886 | 5,832 | +65 / +22 (18+4) | 310 | 17.1 % | 75.7 % |
| Mon 23/11 | N°193 | 24/11 | 2026-11-24T23:11:15 | 11,955 | 5,867 | +69 / +35 (22+13) | 505 | 13.6 % | 77.6 % |
| Tue 24/11 | N°194 | 25/11 | 2026-11-26T00:25:07 | 12,021 | 5,904 | +66 / +37 (18+19) | 514 | 12.4 % | 85.1 % |
| Wed 25/11 | N°195 | 26/11 | 2026-11-27T06:04:02 | 12,089 | 5,943 | +68 / +39 (25+14) | 369 | 13.5 % | 82.1 % |
| Thu 26/11 | N°196 | 27/11 | 2026-11-27T19:25:37 | 12,176 | 5,978 | +87 / +35 (25+10) | 750 | 10.9 % | 79.2 % |
| Fri 27/11 | N°197 | 28/11 | 2026-11-29T11:32:08 | 12,254 | 6,025 | +78 / +47 (32+15) | 566 | 12.1 % | 77.6 % |
| **Sat 28/11** | **N°198** | **29/11** | **2026-11-30T18:45:58** | **12,318** | **6,056** | **+64 / +31 (21+10)** | **546** | **11.7 %** | **74.4 %** |
| Sun 29/11 | N°199 | 30/11 | 2026-11-30T18:53:44 | 12,366 | 6,082 | +48 / +26 (14+12) | 419 | 11.4 % | 77.8 % |

Filenames: `SitRep_N191_21-11-2026_corrige_VF-1-1.pdf`, `SitRep_N192_22-11-2026_corrige_VF.pdf`,
`SitRep_N193_23-11-2026_corrige_VF.pdf`, `SitRep_N194_24-11-2026_corrige_VF.pdf`,
`SitRep_N195_25-11-2026_corrige_VF.pdf`, `SitRep_N196_26-11-2026_corrige_VF.pdf`,
`SitRep_N197_27-11-2026_corrigee_VF.pdf`, `SitRep_N198_28-11-2026_corrige_VF-2.pdf`,
`SitRep_N199_29-11-2026_corrige_VF.pdf`.

**What passes — and unlike last run, everything does:**

* **All seven case transitions of the anchor week equal that report's own stated 24h count
  exactly** — 65, 69, 66, 68, 87, 78, 64 — summing to 497 = 12,318 − 11,821.
* **All seven death transitions equal the stated community + intra-CTE split exactly** —
  22, 35, 37, 39, 35, 47, 31 — summing to 246 = 6,056 − 5,810. **There is no defect this
  week**; last run had to discard two Tshopo deaths that the daily series double-counted.
* The eight-province Tableau 1 sums exactly to the stated national cumulative on both
  bracketing days (21 and 28 November), cases and deaths.
* **Every zone row of Tableau 2 sums exactly to its printed province row, and the provinces to
  the national total, in both bracketing reports** — re-verified in code (`run_2026_12_01.py`
  asserts it at import).
* Printed positivity = stated new cases ÷ samples on all nine days.
* Cumulative cured increments equal the stated daily recoveries on all eight transitions
  (3,265 → 3,421).
* **No province cumulative decreases anywhere in N°191–N°199.**
* The **493 unallocated Ituri deaths** are still frozen: both bracketing reports print
  `A ventiler | 0 | 493 | NA`. They contributed exactly zero to the anchor week, and the
  backlog has not moved in at least twenty-two days.

**Three discontinuities that are not arithmetic errors but are flagged:**

1. **"Patients en isolement/CTE" halves in one day** — 2,124 (22 Nov) → **1,161** (23 Nov) —
   with no explanation. Not a case or death series, but it is a warning that the reporting
   system re-based something that week.
2. **Contacts under follow-up are extremely volatile.** Ituri's list runs 16,881 → 13,367 →
   13,214 → 16,529 → **27,955** → 16,746 → 17,027 → **25,268** → 16,447 on consecutive days;
   the national total swings 31,924 → 46,424 → 35,472 → 45,944 → 38,832. This is reporting
   coverage, not epidemiology, and is treated as a data-quality warning.
3. **N°198's alert table (Tableau 3) has an empty Nord-Kivu row** — Nord-Kivu transmitted no
   alert data for the anchor day, so alert-based leading indicators are missing for it.

### 1.3 The weekly series, Sunday–Saturday, restored

| week ending | cases | deaths | ratio | source |
|---|---|---|---|---|
| 2026-09-05 | 563 | 264 | 0.469 | 6,041 → 6,604 / 2,911 → 3,175 |
| 2026-09-12 | 596 | 300 | 0.503 | 6,604 → 7,200 / 3,175 → 3,475 |
| 2026-09-19 | 472 | 224 | 0.475 | 7,200 → 7,672 / 3,475 → 3,699 |
| 2026-09-26 | 395 | 202 | 0.511 | 7,672 → 8,067 / 3,699 → 3,901 |
| 2026-10-03 | 477 | 213 | 0.447 | two-week total minus INSP's published SE40 |
| 2026-10-10 | 434 | 222 | 0.512 | INSP SE40 bulletin |
| 2026-10-17 | 477 | 225 | 0.472 | 8,978 → 9,455 |
| 2026-10-24 | 509 | 280 | 0.550 | 9,455 → 9,964 |
| 2026-10-31 | 503 | 262 | 0.521 | 9,964 → 10,467 |
| 2026-11-07 | 453 | 220 | 0.486 | 10,467 → 10,920 |
| 2026-11-14 | 456 | 245 | 0.537 | 10,920 → 11,376 (N°177 → N°184); INSP SE45 prints 456 / 245 |
| 2026-11-21 | 445 | 242 | 0.544 | 11,376 → 11,821 (N°184 → N°191); INSP SE46 prints 445 cases |
| **2026-11-28** | **497** | **246** | **0.495** | **11,821 → 12,318 (N°191 → N°198) ← ANCHOR WEEK** |

One historical Saturday is still missing — 3 October, N°142 was never published — and is
**not imputed**: the fortnight 26 September – 10 October is observed at both ends and split
using INSP's own published SE40 weekly figure (434 / 222 for the week ending 10 October).
**No window used below starts inside that pair.**

**The SE46 bulletin is new and corroborates the 21 November week exactly.**
[`Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf)
(uploaded 2026-11-30T09:12:32,
[post](https://insp.cd/semaine-epidemiologique-46-reunion-du-25-novembre-2026/), CNC meeting
of 25 November) prints **445 new confirmed cases** for 15–21 November, by province
Nord-Kivu 227 (51.0 %), Ituri 194 (43.6 %), Haut-Uélé 22, Tshopo 2 — matching the sum of the
seven daily SitReps exactly. Its death total, **244**, is the sum-of-daily-notifications
basis and exceeds the cumulative-difference 242 by exactly the two-death Tshopo reversal
that last run documented; **this series uses the cumulative basis, 242**.

*One SE46 figure is rejected.* Its headline block is labelled "Situation épidémiologique MVE
au 21/11/2026" but prints cumul 11,955 / 5,867 — those are the **23 November** figures. The
same bulletin's own Tableau 1 correctly prints 11,821 / 5,810 and cites "sitrep n°191 du
21/11/2026". **The headline cumulative is not used.**

**SE47 (22–28 November) does not exist at this cutoff** — the media API returns nothing for
"SE47", and the publication lag has been growing (SE45 appeared 7 days after its week,
SE46 nine).

### 1.4 What the series says

Nested log-linear windows, computed in code, not typed:

| window | cases | deaths |
|---|---|---|
| 4 weeks | **+2.54 %/wk** (se 2.02 %) | **+3.23 %/wk** (se 1.78 %) |
| 6 weeks | −1.37 %/wk (se 1.46 %) | −2.22 %/wk (se 1.86 %) |
| 8 weeks | +0.20 %/wk (se 1.01 %) | +0.60 %/wk (se 1.38 %) |
| 13 weeks | −0.92 %/wk | −0.13 %/wk |
| **mean of 4/6/8 (`G_NOW`)** | **+0.45 %/wk** | **+0.54 %/wk** |

```
cases   563 596 472 395 477 434 477 509 503 453 456 445 497
deaths  264 300 224 202 213 222 225 280 262 220 245 242 246
log steps, cases:  +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012
                   -0.105 +0.007 -0.024 +0.111
log steps, deaths: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066
                   -0.175 +0.108 -0.012 +0.016
```

Last run reported **all three case windows negative for the first time in this series**
(−6.25 %, −2.54 %, −0.67 %) and built a central path below its anchor week on them. One
week later **two of the three are positive**. The four-week window has moved
−6.25 % → +2.54 % in a single observation. That is what a 497 after a 445 does to a
four-point regression, and it is the clearest possible illustration of why this file carries
three nested windows rather than one.

**The thirteen-week slope is still faintly negative** (−0.92 %/wk on cases), so the long-run
read has not flipped: the honest description is **a plateau around 450–500 confirmed cases a
week that has not broken in either direction for ten weeks**, with the short window now
tilting up rather than down.

### 1.5 The central surveillance fact, and it is the mirror image of last week's

| | samples | positives | positivity | samples/day |
|---|---|---|---|---|
| anchor week (22–28 Nov) | 3,560 | 497 | **13.96 %** | 509 |
| previous week (15–21 Nov) | 4,364 | 445 | **10.20 %** | 623 |

**Samples fell 18.4 % while positivity rose 37 % and the case count rose 11.7 %.** More cases
found on fewer tests. Last run's headline was "a falling yield on a rising volume is the
signature of a genuinely shrinking epidemic"; this week is the exact inverse, and it carries
the same force in the opposite direction: **the rise cannot be a testing-expansion artefact,
because testing contracted.**

Two qualifications are carried rather than suppressed:

* **The denominator is unstable.** INSP counts only "les laboratoires ayant transmis leurs
  données", and that figure ranged 310 (22 Nov) to 752 (21 Nov) to 750 (26 Nov) across nine
  consecutive days. A low-sample day with a high printed positivity is partly a reporting
  artefact.
* **Laboratory capacity was disrupted mid-week.** N°195 (25 Nov) records the **Nizi and Lita
  MVE laboratories suspended for insecurity**, taking Ituri to 13 of 15 labs, with only 107
  of 232 samples received actually tested that day; N°197 records 231 received against 166
  analysed and **65 pending**; N°198 has Ituri back to 15 of 15. Haut-Uélé ran at **3 of 13
  laboratories (23 %) all week** — its +38 cases rest on a very thin testing base.

Contact follow-up **deteriorated**: weekly mean 82.20 % → **78.81 %**, ending at **74.4 %** on
the anchor day, the lowest daily rate in this series. Nord-Kivu's contact list grew
16,126 → 17,412 (19,098 by 29 Nov) while its rate fell to 73.7 % (71.5 % on 29 Nov).

### 1.6 Geography: Nord-Kivu consolidates, and a new zone opens toward Rwanda

Seven-day province deltas (21 → 28 November; the zone tables bracket the anchor week exactly,
so they sum to 497 / 246 and the code asserts it):

| province | cases | deaths |
|---|---|---|
| **Nord-Kivu** | **+253** (50.9 %) | **+145** (59.0 %) |
| Ituri | +197 (39.6 %) | +91 (37.0 %) |
| Haut-Uélé | +38 | +10 |
| Tshopo | +9 | 0 |
| Sud-Kivu, Bas-Uélé, Sud-Ubangi, Nord-Ubangi | 0 | 0 |

Top zones by case increase: **Beni +110** (987 → 1,097, with +63 deaths), Bunia +56,
Mandima +55, Mutwanga +25, Mabalako +24, Oicha +22, Katwa +20, Rwampara +20, Lita +18,
Pawa +18, Musienene +17, Mambasa +11, Nizi +10, Mongbwalu +9, Kyondo +8,
Makiso-Kisangani +8, Watsa +8.

* **Beni alone is 22.1 % of the national week** and added 63 deaths — a quarter of all deaths
  in the country. WHO AFRO's 21-day comparison already had Beni at +19.7 % and Mutwanga at
  +153.6 %.
* **A NEW HEALTH ZONE OPENED**, the first in three weeks: **Kibirizi (Nord-Kivu)**, recorded
  in N°192 on 22 November, now 1 case / 1 death. The affected-zone count moved 68 → **69 of
  178 (38.8 %)**. Kibirizi is in **Rutshuru territory**, roughly 150 km south of the
  Beni–Butembo axis and about 70 km north of Goma — **the first extension of this epidemic
  toward the Rwandan border**. One case is a seeding event, not a cluster, and it is treated
  as such (it moves Rwanda's hazard in §5 and nothing else).
* **The Kasindi corridor stays near its high**: the twelve Nord-Kivu zones on or feeding the
  road to Mpondwe took **232 of 497 cases = 46.7 %**, against 48.7 % on last week's six-day
  window and 33.1 % the week before that. **Last run's "rebound" was not a one-week spike.**
* **The Lake Albert / West Nile channel is still nearly silent**: the six Uganda-facing Ituri
  zones took **4** cases between them (Ariwara +3, Aru +1). Tchomia and Mahagi took zero.
* **Haut-Uélé doubled its weekly intake** (+38 against +22 in SE46's 15–21 November week),
  driven by Pawa +18 and **Watsa +8** (12 → 20) — the new zone that opened in mid-November is
  now growing.
* **Tshopo restarted**, +9, almost all of it **Makiso-Kisangani +8** (41 → 49) — the
  provincial capital and the river hub toward Kinshasa and the Republic of the Congo.
* **The three CAR-facing provinces took exactly zero again**, and Sud-Ubangi passed 50 days
  without a positive case (N°192).

### 1.7 INSP's own Rt panel — a primary input this series has never had before

SE46 carries a table headed *"Rt et croissance des zones les plus actives, 3 dernières
semaines, au 21/11/2026"*, sourced to `EpiDynamics, Rt_status.zs.table.Weekly_21Nov.csv`:

| zone | cases 7d [delay-corrected] | Rt median | Rt last wk | wks Rt>1 | trend |
|---|---|---|---|---|---|
| Beni | 15 [72] | 0.92 | 0.79 | 0/3 | stable/declining |
| **Katwa** | 15 [29] | **1.06** | 1.32 | **3/3** | **rising, ×2 in 19 d** |
| Mandima | 9 [39] | 0.92 | 0.62 | 1/3 | stable/declining |
| Nizi | 9 [25] | 1.24 | 0.98 | 2/3 | stable/declining |
| Rwampara | 9 [19] | 0.74 | 0.74 | 0/3 | stable/declining |
| Mangala | 8 [35] | 1.84 | 1.18 | 3/3 | stable/declining |
| Bunia | 6 [30] | 1.07 | 0.71 | 2/3 | stable/declining |
| Mambasa | 5 [19] | 1.02 | 0.82 | 2/3 | stable/declining |

Two quantities are taken from it, both computed rather than quoted:

1. **The delay-corrected-case-weighted Rt is 1.096** (unweighted mean 1.101). *INSP's own
   zone-level Rt panel is above one* at the end of the week before the anchor week. At a
   15-day serial interval that is **+4.3 % per week**. This is the strongest primary evidence
   in this run against a continuing decline, and it is the Ministry's own, not this file's.
2. **The bracketed pair is a direct right-truncation measurement**: 76 cases observed in the
   seven days to 21 November against **268 delay-corrected**, i.e. **only 28.4 % of an onset
   week is visible at the week's end** on INSP's own correction. This is used in §7 as a
   second, independent anchor beside the hub's observed completion curve.

### 1.8 The operational picture: last run's four simultaneous failures have largely cleared

Counted rather than asserted — occurrences of *grève* per SitRep: N°191 **4**, N°192 1,
N°193 0, N°194 2, N°195 1, N°196 1, N°197 **0**, N°198 **0**, N°199 **0**.

* **The Butembo / Katwa / Musienene *grève sèche* is named in none of N°193–N°199**, and all
  three zones reported cases again in the anchor week (Butembo +6, Katwa +20, Musienene +17).
  No settlement announcement was found, but the reports stop naming it and the zones resume
  reporting.
* Tchomia's providers' strike is last named in N°194 (24 Nov); Tchomia still reported zero.
* **New and negative**: 26 Nov (N°196) *"Incident sécuritaire critique : destruction du PoC
  PK12 Isiro (ZS de Viadana) par des motards en grève"* — a point of control destroyed.
  22 Nov (N°192): Bafwasende activities suspended after threats and **the assassination of a
  community health worker (RECO)**. The PoCs of **Avakubi** (Nia-Nia), **Butuhe** (Nord-Kivu,
  since a health worker was killed on 26 September) and, from N°194, **Iga-Barrière** (Nizi)
  are non-functional for insecurity. N°199 records two bodies intercepted but *"non swabés ni
  sécurisés (0/2 écart critique)"*, a response vehicle stoned, refusals of swabbing after
  initial family agreement, and **first-line providers infected**.
* **A forward risk is named explicitly**: N°199 reports *"Des retards dans le paiement des
  primes des prestataires de terrain… dans plusieurs provinces"* — delayed field-worker
  bonuses, the same grievance that produced the November strikes. The WHO Temporary
  Recommendations of 25 November make *"timely and predictable remuneration of national and
  local response personnel"* a **[New]** recommendation to DRC, which is a direct read on how
  serious this is.
* **Safe-burial swab coverage in Ituri is wildly non-stationary**: 51 of 73 swabbed
  (21 Nov) → 42 (23 Nov) → **9 of 74 (25 Nov)** → 17 (26 Nov) → **5 of 81 with 18 failures
  (27 Nov)** → **56 of 76 (28 Nov)**. That is the ascertainment of community deaths moving by
  a factor of ten inside one week, and it is why the death forecast carries a wider ratio
  wobble than the case forecast.

### 1.9 Corroboration, and where sources disagree

| Source | Cases | Deaths | As of | Published |
|---|---|---|---|---|
| **INSP N°198** (the anchor) | **12,318** | **6,056** | 28 Nov | 29 Nov |
| INSP N°197 | 12,254 | 6,025 | 27 Nov | 28 Nov |
| US CDC *Ebola Outbreak: Current Situation* | 12,254 | 6,025 | 27 Nov | **30 Nov** |
| UN News | 12,254 | >6,000 | 27–30 Nov | 30 Nov |
| ECDC event 2026-EIP-00026 | 12,021 | 5,904 | 24 Nov | 26 Nov |
| WHO news release | ">12,000" | "5,900" | 24 Nov | 27 Nov |
| WHO DON630 | 11,613 | 5,678 | 17 Nov | 20 Nov |
| Africa CDC Continental Plan | 11,613 | 5,678 | 17 Nov | 25 Nov |
| WHO AFRO External Sitrep 27 | 11,432 | 5,593 | 15 Nov | ~18 Nov |
| WHO Rapid Risk Assessment v5 | 10,990 | 5,354 | **8 Nov** | 25 Nov |
| Africa CDC Six-Month Report | 10,990 | 5,354 | 8 Nov | 20 Nov |

**Every disagreement is a cut-off effect, not a counting dispute.** US CDC at 27 November
reproduces N°197 exactly (12,254 / 6,025); ECDC at 24 November reproduces N°194 exactly
(12,021 / 5,904), including a province table and the 69-of-178 zone count. The WHO Rapid Risk
Assessment v5, although **published 25 November, carries 8 November data** and is seventeen
days stale — it is used for its qualitative findings, not as a data point. Al Jazeera's
28 November longform quotes ">11,000 infections and 5,300 deaths", roughly ten days behind
the primary sources published the same week; **it is not used as a count.**

**The external epidemiological picture has gone stale in the forecast window.** There is **no
WHO Disease Outbreak News after DON630 (20 November)** — DON631–635 all return 404 — **no WHO
AFRO Situation Report 28**, and **no Africa CDC situational report with data after 17 November**.
ECDC retired its weekly CDTR after week 42 and now posts only to the event page. So the
24–28 November figures exist **only as cumulative counts**: there is no epi-week breakdown,
community-death share or contact-tracing performance published anywhere after 15 November
other than INSP's own dailies. That is itself a reason to lean on the primary SitRep series.

### 1.10 What the outside says about the trajectory

* **WHO Director-General, 17 November**, to the third IHR Emergency Committee: the case count
  **"more than doubled in the three months"** since the second EC meeting; *"400 to 500 new
  cases are reported each week"*; *"Rapid transmission has been halted in most early
  epicentres, but the outbreak is still expanding in some areas… Progress in some places is
  not control of the outbreak as a whole."* Children are >25 % of confirmed cases and a third
  of deaths; **7 in 10 children under five with confirmed Ebola have died**.
* **The PHEIC was maintained on 18 November, and the updated Temporary Recommendations were
  issued on 25 November** (announced 27 November) — they were still unpublished at last run's
  cutoff. The Committee's framing: *"Six months after the PHEIC was determined, severe
  operational constraints, healthcare-associated infections, community deaths, and geographic
  spread continue to drive the BVD epidemic."* It singles out **unsafe injection practices in
  healthcare settings** as a transmission driver and makes timely payment of responders a new
  recommendation.
* **WHO news release, 27 November**: **at least 94 verified attacks on health care** since the
  PHEIC was declared.
* **Africa CDC Six-Month Report, 20 November** (data to 8 November): a *"sustained plateau,
  and not yet declining"*, **~460–480 confirmed cases a week since late September**, and the
  finding this run still weighs most heavily in §6: **only 11 % of confirmed cases (1,146 of
  10,659, onset weeks 19–45) arose from existing contact lists**, against a 95 % target. The
  **Continental Preparedness and Response Plan, 25 November**, calls the epidemic
  *"in an acute phase, requiring intensified action"* and puts the funding requirement at
  **US$1.576 bn**.
* **WHO Rapid Risk Assessment v5, 25 November**: *"More than 80 % of newly reported infections
  continue to be detected outside known contact lists."*
* **WHO AFRO Situation Report 27** (data to 15 November): week 46 = 442 cases / 239 deaths
  against week 45's 458 / 228; weeks 44–46 against 41–43 are cases **−6.7 %**, deaths −4.6 %;
  **incidence rose in 22 health zones and fell in 28**; Beni +19.7 %, Mutwanga +153.6 %,
  Mangala +186.4 %, Mambasa +65.2 %; **community deaths fell to 59.4 % (142/239)**, the lowest
  weekly share since mid-August; only **50.6 % of investigated suspected cases were isolated
  within 24 hours**.
* **US CDC's CFA scenario assessment is still unchanged since 2 November** and is now **29 days
  stale**. It remains the one read above all others, judging the rising **Scenario C** most
  likely at moderate confidence, with five of eight indicators C-only and none consistent with
  a controlled Scenario A.
* **No agency has published an Rt, a growth rate or a numerical projection for this outbreak
  at any point.** The INSP/EpiDynamics zone panel of §1.7 is the only Rt in any official
  document, and it reads 1.10.

---

## 2. How the previous forecasts scored — two new scored points, not one

Because N°191 appeared, **two published forecasts become scoreable at once**.

### 2.1 The 2026-11-17 run (anchor Sat 14 Nov, Sunday–Saturday grid)

| target | forecast median | observed | ratio | PIT |
|---|---|---|---|---|
| +1 new cases, w/e 21 Nov | 458 | **445** | 0.972 | 0.446 |
| +1 new deaths, w/e 21 Nov | 242 | **242** | 1.000 | 0.500 |
| +1 cum cases, 21 Nov | 11,834 | **11,821** | — | 0.446 |
| +1 cum deaths, 21 Nov | 5,810 | **5,810** | — | 0.500 |
| +2 new cases, w/e 28 Nov | 458 | **497** | 1.085 | 0.602 |
| +2 new deaths, w/e 28 Nov | 243 | **246** | 1.012 | 0.519 |
| +2 cum cases, 28 Nov | 12,295 | **12,318** | — | 0.540 |
| +2 cum deaths, 28 Nov | 6,054 | **6,056** | — | 0.508 |

That is the most accurate pair this series has produced: the +1 death median was exact, and
the **+2 cumulative was within 0.19 % on cases and 0.03 % on deaths at fourteen days**.

### 2.2 The 2026-11-24 run (anchor Fri 20 Nov, Saturday–Friday grid)

| target | forecast median | observed | ratio | PIT |
|---|---|---|---|---|
| +1 new cases, w/e Fri 27 Nov | 438 | **492** | 1.123 | 0.710 |
| +1 new deaths, w/e Fri 27 Nov | 234 | **250** | 1.068 | 0.650 |
| +1 cum cases, 27 Nov | 12,200 | **12,254** | — | 0.710 |
| +1 cum deaths, 27 Nov | 6,009 | **6,025** | — | 0.650 |

Observed values from N°190 → N°197 (12,254 − 11,762 = 492; 6,025 − 5,775 = 250).

**Inside the interval on both metrics, but under-forecast, and the direction is the point.**
Last run cut its central path *below* its anchor week for the first time in the series, on
three negative trend windows and a three-day positivity collapse. The next week came in 12 %
**above** its median. The decline it read was not there.

The two scored weeks **overlap by six days** (Sat 21 – Fri 27 against Sun 22 – Sat 28), so
they are **not independent observations**. They are recorded as two pairs because each scores
a different published forecast, and the dependence is disclosed where the calibration is used.

### 2.3 Which candidate was right

For the week ending Friday 27 November (observed 492), last run's nine candidates scored:

| candidate | value | observed/candidate |
|---|---|---|
| **published model (epiforecasts)** | **504.0** | **0.976** |
| level reversion, 4-week | 471.5 | 1.043 |
| trend, 8-week | 456.7 | 1.077 |
| continuation | 455.2 | 1.081 |
| level reversion, 3-week | 449.3 | 1.095 |
| flat | 446.0 | 1.103 |
| *the published blend × shade* | *440.0* | *1.118* |
| hub ensemble (adjusted) | 433.3 | 1.135 |
| trend, 6-week | 433.2 | 1.136 |
| trend, 4-week | 402.0 | 1.224 |

**The published model was the best of the nine and the only one within 5 %.** The hub and the
steep four-week trend were the two worst. That is one week, and it is treated as one week —
but combined with the 2026-11-17 run's +2 (458 against 497, also low), the direction is
consistent: **this file has been under-forecasting, and the candidates doing the damage are
the ones that read a decline.**

### 2.4 The calibration record, now eighteen +1 pairs

```
0.701 1.082 1.208 0.772 0.846 1.177 0.963 0.796 0.842 1.463
1.052 1.128 1.084 0.998 0.913 0.985 0.972 1.123
```

Geometric mean **0.9902**, log-sd **0.1818**, against the model's implied +1 log-sd of
√(1/110 + 0.100² + 0.150²) = **0.2039**. The model is 12 % wider than the empirical spread and
1 % low in the centre. With eighteen observations the sampling error on a log-sd is about 17 %
relative, so the disagreement is well inside one standard error — and two of the eighteen
pairs overlap, so the effective sample is smaller than eighteen. **No width change is taken.**

### 2.5 What this run changes as a result

1. **The week grid returns to Sunday–Saturday** (§0).
2. **`SHADE_SURVEILLANCE` returns to exactly neutral (0.985 → 1.000).** Last run applied a
   1.5 % downward reporting drag for strikes and insecurity; the week it covered came in 12 %
   above forecast and the strike evidence has largely cleared from the SitReps (§1.8).
   Shading a reporting system down while it reports more is not defensible.
3. **`G_LONG` is cut toward zero, −0.025 → −0.012** (§3.4). A −2.5 %/week structural decline
   has now been contradicted in two consecutive scored weeks and by INSP's own Rt panel.
4. **Weight moves from the decline-reading candidates to the published model** (§3.2).
5. **`TREND_BAND` is recomputed by its unchanged formula** and comes out marginally narrower
   (0.0436 → 0.0401) even though the windows disagree in sign again, because the cross-window
   disagreement fell more on cases than it rose on deaths (§4).

---

## 3. Deliverable 1 — Numbers

### 3.1 The model

One Monte-Carlo simulation, 200,000 paths, seed 20261201, drives Numbers, Turning points and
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
D_k      ~ NegBin(mean = R * exp(N(0, RATIO_WEEK_SD)) * base_k, size = NB_SIZE_DEATHS)
```

`C_0` / `D_0` are the **observed** anchor-week counts (497 / 246), not simulated. Cumulative =
anchor + Σ new **on every path**, so the cumulative quantiles are quantiles of a sum and not a
sum of quantiles — except at +1, where the two coincide by construction (12,318 + 341 = 12,659
at lo90; 12,318 + 482 = 12,800 at the median).

### 3.2 The +1 central path — nine candidates blended in logs

| candidate | value for w/e 2026-12-05 | weight | was |
|---|---|---|---|
| flat (the anchor week) | 497.0 | 0.26 | 0.27 |
| continuation (one more step of the last log step) | 555.1 | 0.09 | 0.08 |
| level reversion, 4-week mean | 462.8 | 0.08 | 0.08 |
| level reversion, 3-week mean | 466.0 | 0.07 | 0.07 |
| trend, 4-week log-linear fit | 492.6 | 0.08 | 0.10 |
| trend, 6-week | 454.1 | 0.09 | 0.10 |
| trend, 8-week | 475.2 | 0.10 | 0.10 |
| **published model (epiforecasts)** | **497.4** | **0.12** | 0.07 |
| hub ensemble (onset→report adjusted) | 488.8 | 0.11 | 0.13 |
| **log-blend** | **489.4** | | |
| × `SHADE_SURVEILLANCE` 0.990 | **484.6** | | |

`MU_DRIFT = log(484.6 / 497) = −0.02537`.

**The weight moves are the judgment and each is tied to §2.3.** The published model rises
0.07 → 0.12 because it was the best of the nine on the one week just scored (0.976). The hub
falls 0.13 → 0.11 because it was the second worst (1.135). The three trend windows lose their
equal split for the first time (0.08 / 0.09 / 0.10 for 4 / 6 / 8 weeks) because the shortest
window has been the worst candidate two runs running and swings −6.25 % → +2.54 % on one
observation; the tilt is one point per window, and it does not push the blend either way this
week because trend4 now points *up*. Level reversion is **held** rather than cut for the first
time in four runs — the 4-week version scored 1.043, second best.

### 3.3 The two external candidates, in detail

**The published model changed shape and this run had to handle it.**
`epiforecasts/BVDOutbreakSize` release `results-v3.3.0` (tag commit `c24bc0bc`,
2026-11-26T15:01:42Z), **data cut 24 November 2026** (SitRep N°194), `as_of` cumulative
12,021 / 5,904 — which reproduces N°194 exactly. Site last built 2026-11-30. The fit passes
with warnings (worst R̂ 1.022, minimum bulk ESS 60, 0 divergences in 2,000 draws).

* R_T **0.9812** (90 % CrI 0.7197–1.3611), **P(R_t > 1) = 0.4605**
* modelled CFR 0.5162 (90 % 0.40–0.63); generation interval mean 13.03–16.16 days (90 %)
* **It now publishes only a seven-day horizon.** Last run read four weeks straight off it;
  the only published week is **25 November – 1 December**: 500 confirmed cases (90 % 368–675)
  and 237 confirmed deaths (184–299).

This run's +1 week is 29 November – 5 December, **four days later**, so the candidate is the
model's weekly level carried forward four days at *the model's own* implied weekly growth,
computed from its own R_T and its own generation interval rather than from this file's trend:

```
g_model = log(0.9812) * 7 / 14.57 = -0.00912 per week
shift   = exp(-0.00912 * 4/7)     =  0.99480
candidate = 500 * 0.99480 = 497.4 cases ;  237 * 0.99480 = 235.8 deaths
```

The model is almost exactly flat, so the shift moves the candidate by three cases. It is done
explicitly rather than ignored.

*A correction to last run's reference.* Last run cited `results-3559` for the 20 November cut;
the model's own archive index now labels that cut `results-3564`, with R_T 0.9606 and
P(R_t>1) 0.4085. The sequence of P(R_t>1) across six cuts is **0.445 (9 Nov) → 0.397 (14 Nov)
→ 0.489 (16 Nov) → 0.520 (18 Nov) → 0.409 (20 Nov) → 0.461 (24 Nov)** — still noise around the
threshold, and the latest move is back **up**.

**The hub's level jumped, and the reason is backfill, not a new view.** BDBV Modeling Hub
(InsightNet-US), round `reference_date` 2026-11-28, repo HEAD `a02374a7`; the dashboard
artefact `BDBV-dashboard-ensemble` (generated 2026-11-30T15:04:51Z) pools **eleven** member
models (ten teams plus the ensemble). The hub still publishes **no official ensemble**; this
is a dashboard artefact and is labelled as such.

| onset week ending | ensemble median | 95 % |
|---|---|---|
| 2026-11-28 (nowcast) | 482.0 | 257–832 |
| **2026-12-05** | **481.5** | 236–900 |
| 2026-12-12 | 476.0 | 212–1,036 |
| 2026-12-19 | 475.5 | 184–1,125 |

Last round's ensemble sat at ~420 a week; this round's sits at ~480. Its target data were
revised up hard in between — onset week 11-14 went 361 → 467 and 11-21 went 127 → 407 between
two vintages. **The hub was not wrong about the trend; it was reading a right-truncated
series.** That is exactly the quantity §7 measures, and it is why the hub's 433 candidate
missed last week.

*There is no 2026-12-26 ensemble*: the round's furthest horizon is +3 (2026-12-19). The only
source with a week-ending-26-December number is the **open** 2026-12-05 round, which closes
today and has three of ~eleven models in (ACCIDDA-insightcast 540, UQPSU-SEIHRD_CTMC 416,
baseline 361). **It is not used** — three models and no ensemble is not an outside view.

*The week mapping is now exact.* The hub's weeks are Sunday–Saturday, which is this run's
restored grid, so **no day-weighting is needed for the first time in this series.**

*The onset→report adjustment*, measured on the two most mature onset weeks against this file's
report-date series: onset week 10-17 is 432 against a report-date 477 (0.906) and onset week
10-24 is 539 against 509 (1.059), aggregating to **971/986 = 0.985**. Last run used 0.97; the
ratio moved because onset week 10-24 kept growing (496 → 528 → 539 across three vintages). The
0.906–1.059 spread is disclosed rather than hidden. `CAND_HUB = 481.5 / 0.985 = 488.8`.

### 3.4 The remaining parameters

| parameter | value | change | why |
|---|---|---|---|
| `SHADE_SURVEILLANCE` | 0.990 | 0.985 → 0.990 | drag cut from 1.5 % to 1.0 %, not removed — see below |
| `SHADE_CONTROL_MEASURES` | 1.000 | held (5th run) | control pressure belongs in `G_LONG` |
| `G_LONG` | −0.012 | −0.025 → −0.012 | a −2.5 %/wk structural decline contradicted twice |
| `PHI` | 0.75 | held (11th run) | drift persistence |
| `TAU_DRIFT` | 0.150 | held | path-level rate uncertainty; carries strike/security tail risk |
| `SIGMA_LEVEL` | 0.100 | held | transitory weekly shock |
| `NB_SIZE_CASES` | 110 | held | 18 scored pairs, log-sd 0.1818 vs implied 0.2039 |
| `LAG_W` | 0.45 | held (11th run) | deaths lag cases ~half a week |
| `RATIO_0` | **0.4942** | derived, was 0.5296 | see §3.5 |
| `RATIO_SD` | 0.060 | held | persistent ratio error |
| `RATIO_WEEK_SD` | **0.070** | 0.060 → 0.070 | Ituri swab coverage moved 10× inside one week |
| `NB_SIZE_DEATHS` | 125 | held | counting noise on deaths |

**`SHADE_SURVEILLANCE` 0.985 → 0.990 — cut, not removed, and the evidence changed character.**
Most of last run's case cleared:

* The **Butembo / Katwa / Musienene *grève sèche* ended 24–25 November.** Radio Moto, 25 Nov,
  from a UNICEF-hosted briefing at Butembo: the two health zones confirmed the movement and
  *"les agents ont repris le service… en attendant que leurs revendications… soient prises en
  compte"*. **No settlement and no arrears paid** — so recurrence risk is high — but the zones
  are working, and all three reported cases again. The SitReps corroborate: BRAVO-study
  vaccination never stopped at Katwa or Butembo even at the height of the strike (N°191: 88
  doses, 54 Katwa / 34 Butembo), and by N°197 the daily total was 194 (Beni 97, Katwa 70,
  Butembo 27).
* The **Bas-Uélé PK25 Koteli dry strike is resolved**: N°197 records a corpse intercepted at
  Koteli **and swabbed**, where N°191 recorded the strike blocking swabs.
* The pipeline delivered **more confirmed cases on 18 % fewer samples**.

What is new, unresolved and inside the +1 window is **armed-conflict access loss**, which is
the one kind of reporting failure that does *not* come back as a backlog:

* **WHO withdrew its Ebola response team from Mongbwalu (24–26 November)** and relocated it to
  Bunia as FARDC–CRP fighting spread through Djugu; no source reports a return. Mongbwalu
  carries 749 cumulative cases.
* The **CRP** (Thomas Lubanga's *Convention pour la Révolution Populaire*) took Lopa and Lindji
  and advanced on **Iga-Barrière** (Nizi health zone, ~25 km north of Bunia) on 22 November;
  FARDC retook them on 26 November; fighting at **Jina** continued to 29 November with only
  *"une accalmie précaire"* reported. At least 10 dead on 24 November alone.
* A **WHO/MoH team was trapped three days** in a hospital at **Akwe** (Djugu) and evacuated to
  Bunia on 24 November.
* **Seven of seventeen health centres in Mambasa-Centre closed** after ADF incursions (Radio
  Okapi, 20 November); the Juhudi health centre in Nia-Nia was set on fire.
* The **Bafwasende (Tshopo) response has been suspended since end-October** after two response
  workers were killed; a restart was still only being "prepared" on 28 November.
* **29 November: the Ngongolio health centre (Beni) was vandalised with an attempted arson** by
  youths acting on Ebola rumours (N°199 and Radio Moto); 26 window panes and PPE destroyed.
* Three points of control remain non-functional for insecurity — **Avakubi** (Nia-Nia),
  **Iga-Barrière** (Nizi) and **Butuhe** (Nord-Kivu, dark since a provider was killed on
  26 September). Haut-Uélé ran at **3 of 13 laboratories** all week.

**The arithmetic of the 1 %.** The Djugu zones directly affected — Mongbwalu, Nizi, Fataki,
Mangala — produced **29 of the anchor week's 497 cases**. A one-third loss of reporting in
those zones for part of one week is about **5 cases, which is 1.0 % of the week**. That is
where the number comes from. It is not larger because displacement into Bunia (>30,000 in
Djugu in one week, OCHA via secondary reporting) moves people *into* the best-surveilled part
of the province, and Bunia's own points of entry screened a record **139,602 travellers** on
29 November.

**`G_LONG` −0.025 → −0.012.** A halving time of 58 weeks instead of 28; over the four-week
horizon, compounded through `PHI`, it moves the weekly count by about 1 %. Cut because a
−2.5 %/week structural decline has been contradicted in two consecutive scored weeks, because
**INSP's own Rt panel reads 1.096 case-weighted** at 21 November, because the WHO
Director-General said on 17 November that the case count *"more than doubled in the three
months"* and *"the outbreak is still expanding in some areas"*, because Africa CDC calls it
*"a sustained plateau and not yet declining"* and its 25 November Continental Plan calls the
epidemic *"in an acute phase"*, and because US CDC's CFA still judges the rising Scenario C
most likely with five of eight indicators C-only. **Not cut to zero** because the thirteen-week
slope is still −0.92 %/wk, the six-week window is −1.37 %, WHO AFRO's 21-day comparison is
−6.7 % on cases with incidence falling in 28 health zones against rising in 22, and Ituri —
still two-thirds of the epidemic — is declining on that measure.

**What the parameters actually produce**, stated plainly so the prose and the numbers cannot
drift apart: with `MU_DRIFT` = −0.0254 and `PHI` = 0.75 the mean weekly log steps are −2.54 %,
−2.21 %, −1.95 %, −1.75 %, converging on `G_LONG`. **This run forecasts a mild, slowing
pull-back from an elevated week — not a decline regime and not a wave.** The +1 median of 482
is below the anchor week's 497 but above every week since 24 October. The pull-back is in the
*blend* (seven of nine candidates sit below 497), not in `G_LONG`, which was halved.

### 3.5 Deaths: `RATIO_0` is derived, not chosen

The same nine candidates at the same weights are run on the death series:

| candidate | deaths for w/e 2026-12-05 |
|---|---|
| flat | 246.0 |
| continuation | 250.1 |
| level4 | 238.3 |
| level3 | 244.3 |
| trend4 | 258.0 |
| trend6 | 229.9 |
| trend8 | 248.7 |
| published model | 235.8 |
| hub (= case candidate × the observed 4-week ratio of totals 0.5149) | 251.7 |
| **log-blend × shade** | **242.2** |

The hub **does not forecast deaths** — re-verified this week, the repository has no deaths
target — so its death candidate is derived and labelled as such.

```
base_1   = 0.45 * 497 + 0.55 * 484.6 = 490.2
RATIO_0  = 242.2 / 490.2 = 0.4942
```

`RATIO_0` falls from last run's 0.5296 to **0.4942**, and the fall is derived rather than
chosen. The anchor week's own reported death/case ratio is **0.4950**, the lowest since the
week ending 7 November; the thirteen-week geometric mean is 0.5007 and the four-week ratio of
totals is 0.5149. **What pulls it down**: the anchor week added 52 more cases than the week
before but only 4 more deaths — the extra cases came without proportional extra deaths, the
signature of a week in which case-finding, not mortality, moved. **What keeps it from falling
further**: Nord-Kivu, whose provincial CFR is 56.1 % against Ituri's 47.2 %, took 50.9 % of the
week's cases and 59.0 % of its deaths, and its 253-case week is still feeding deaths through
`LAG_W`; the published model's own death path (237 against 500) implies 0.474, *below* this
run's.

`RATIO_WEEK_SD` is raised 0.060 → 0.070. The empirical log-sd of the thirteen reported
death/case ratios is 0.0633, essentially unchanged — **the raise is not fitted to that**. It is
fitted to an observed instability in death ascertainment: Ituri's safe-burial swab coverage
inside the anchor week ran 51/73 (21 Nov), 42 (23 Nov), **9/74 (25 Nov)**, 17 (26 Nov),
**5/81 with 18 failures (27 Nov)**, 56/76 (28 Nov). That is week-level noise in the *reported*
ratio and belongs in the independent weekly wobble, not in the persistent path-level error.
The two components together are √(0.060² + 0.070²) = 0.0922 against the observed 0.0633 —
deliberately wider, because thirteen weekly aggregates cannot see within-week ascertainment
swings.

### 3.6 Published medians, and why the intervals widen with horizon

| metric | type | +1 (05 Dec) | +2 (12 Dec) | +3 (19 Dec) | +4 (26 Dec) |
|---|---|---|---|---|---|
| cases | new | **482** | 472 | 462 | 455 |
| cases | cumulative | **12,800** | 13,275 | 13,741 | 14,200 |
| deaths | new | **242** | 236 | 231 | 227 |
| deaths | cumulative | **6,298** | 6,536 | 6,769 | 6,998 |

The 90 % interval on new cases runs 341–679 at +1 and 210–983 at +4; on new deaths 181–321 and
108–472. **Width grows with horizon for three distinct reasons and only one of them is the
usual one.** (1) `TAU_DRIFT` is a *persistent* path-level drift, so its contribution to the log
variance grows like k² before mean reversion damps it — at +4 it dominates. (2) `SIGMA_LEVEL`
is a weekly shock on a random walk, so its contribution grows like k. (3) `NB_SIZE_CASES` is
single-week counting noise and does **not** accumulate — it is the same at +1 and +4, which is
why the +1 interval is not narrow in absolute terms despite only one week of drift. `PHI` = 0.75
pulls the drift back toward `G_LONG`, which is what stops the +4 interval exploding.

On **cumulative** counts the arithmetic is the opposite way round: the cumulative is a sum of
four correlated weeks, so its *relative* width shrinks with horizon (90 % band 2.6 % of the
median at +1, 15.1 % at +4) even as its absolute width grows, because the anchor of 12,318 is
a known constant that dilutes the uncertainty.

---

## 4. Deliverable 2 — Turning points

### 4.1 The current dynamics of each metric

**New confirmed cases** (Sun–Sat): 563 596 472 395 477 434 477 509 503 453 456 445 **497**.
Log steps: +0.057 −0.233 −0.178 +0.189 −0.094 +0.094 +0.065 −0.012 −0.105 +0.007 −0.024
**+0.111**. Nested windows 4wk **+2.54 %**, 6wk −1.37 %, 8wk **+0.20 %**; mean
**`G_NOW` = +0.0045**. Rt proxy at a 15-day serial interval: exp(+0.0045 × 15/7) = **1.010**.
Nominal doubling time 154 weeks — i.e. flat.

**New confirmed deaths**: 264 300 224 202 213 222 225 280 262 220 245 242 **246**. Nested
windows 4wk +3.23 %, 6wk −2.22 %, 8wk +0.60 %; mean **`G_NOW` = +0.0054**. Rt proxy 1.012.

**The two metrics have converged**: +0.45 %/wk against +0.54 %/wk, a gap of 0.09 points where
last week it was 2.1. Both read "flat". The anchor week's reported death-to-case ratio, 0.4950,
is the lowest since the week ending 7 November — the week's extra cases did not come with
proportionally extra deaths.

**The outside brackets this estimator closely for once**, where last week it sat at the
pessimistic-for-the-epidemic end:

| source | reading | relative to `G_NOW` |
|---|---|---|
| INSP / EpiDynamics zone panel, 21 Nov | case-weighted Rt **1.096** (+4.3 %/wk) | above |
| hub `wk R_t` target: MOBS-GLEAM 1.01, seabbs-renewal 1.054 (w/e 28 Nov), ACCIDDA-insightcast 1.1116 (w/e 5 Dec) | 1.01–1.11 | above |
| WHO DG, 17 Nov | "400 to 500 new cases each week" | at |
| Africa CDC, 20 Nov | "sustained plateau… ~460–480 a week since late September" | at |
| hub ensemble trend | −0.4 %/wk (Rt proxy 0.996) | just below |
| epiforecasts, cut 24 Nov | R_T **0.9812**, P(R_t>1) 0.4605 | just below |
| WHO AFRO, weeks 44–46 vs 41–43 | −6.7 % cases ≈ −2.3 %/wk | below |
| US CDC CFA, 2 Nov | rising Scenario C, moderate confidence | above |

**A genuine disagreement to record**: three of four hub `wk R_t` submissions are above 1 while
epiforecasts sits at 0.98 with P(R_t>1) = 0.46. No agency has published an Rt for this outbreak
at any point; the only Rt in any official document is INSP's own, and it reads 1.10.

### 4.2 The classification rule, and how the probabilities come from the Numbers distribution

Every one of the 200,000 paths from §3 is classified at each horizon on the **net** change of
its own reported series — the endpoint, never the extreme touched — in this precedence:

1. `continued_trend` if |g_h − `G_NOW`| ≤ band(h), where g_h = log(W_h/W_0)/h and
   band(h) = √(`TREND_BAND`² + `SIGMA_OBS`²/h);
2. `plateau` if |log(W_h/W_0)| ≤ `PLATEAU_BAND` (0.10);
3. `reacceleration` if the net change is positive, `peak_decline` if negative.

The path weights in each bucket **are** the probabilities. Nothing is classified on the median.

`TREND_BAND` = **0.0401**, recomputed by its unchanged formula — the four-way mean of 2 sd
across the three nested windows (cases 0.0393, deaths 0.0545) and 2 se of the six-week fit
(cases 0.0292, deaths 0.0372). It **narrows** marginally from 0.0436 even though the windows
have gone back to disagreeing in sign, and that is worth stating because it is
counter-intuitive: the cross-window disagreement on cases *fell* (0.0568 → 0.0393) by more than
it *rose* on deaths (0.0386 → 0.0545), and both six-week standard errors fell. The sign
disagreement is about where the windows sit relative to zero; the band measures how far apart
they are from each other.

Resulting continued-trend regions on the reported counts:

| horizon | band | cases | deaths |
|---|---|---|---|
| +1 | 0.1171 | 444–561 | 220–278 |
| +2 | 0.0875 | 421–597 | 209–296 |
| +3 | 0.0751 | 402–631 | 200–313 |
| +4 | 0.0681 | 385–664 | 191–330 |

### 4.3 `plateau` prints 0.00 everywhere, and that is the correct answer

Under the spec's own precedence, `plateau` can only be non-empty where the ±0.10 net-change
region **escapes** the continued-trend region. With `G_NOW` at +0.0045 on cases and +0.0054 on
deaths, the +1 continued-trend region runs to |r| ≈ 0.12 on both metrics, so the plateau region
is entirely contained inside it; the same holds at +2, +3 and +4. **When the current trend is
itself flat, a flat outcome *is* continuation of that trend, not a change of regime.** Last run
printed a single non-zero plateau cell (0.02 at +1 on cases) precisely because its `G_NOW` of
−0.0315 was steep enough for the two regions to separate; +0.0045 is not. The spec's
"up-then-down" paths are still captured — they are classified on the net endpoint change, which
for such a path is near zero, and near zero is the middle of `continued_trend`.

### 4.4 The published probabilities, and why `peak_decline` now leads

| metric | horizon | continued | any change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.42 | 0.58 | 0.00 | **0.35** | 0.23 |
| cases | +2 | 0.41 | 0.59 | 0.00 | **0.36** | 0.23 |
| cases | +3 | 0.41 | 0.59 | 0.00 | **0.37** | 0.22 |
| cases | +4 | 0.43 | 0.57 | 0.00 | **0.36** | 0.21 |
| deaths | +1 | 0.49 | 0.51 | 0.00 | **0.30** | 0.21 |
| deaths | +2 | 0.46 | 0.54 | 0.00 | **0.33** | 0.21 |
| deaths | +3 | 0.44 | 0.56 | 0.00 | **0.35** | 0.21 |
| deaths | +4 | 0.45 | 0.55 | 0.00 | **0.35** | 0.20 |

**The ordering of `peak_decline` and `reacceleration` has flipped since last run** (which had
0.26 / 0.29 on cases at +1), and the reason must be stated carefully because it is easy to
misread. **It is not that this run forecasts a decline.** It is that the anchor week, 497, sits
11.7 % above the previous week and 9.2 % above the four-week mean, while `G_NOW` is now ~0. The
continued-trend band is therefore centred on *staying at 497*, and the predictive median of 482
already sits below it. Mass below 444 at +1 is 0.347 and mass above 561 is 0.234 — directly
read off the same 200,000 paths. **A simple return to the underlying level registers as
`peak_decline` against a flat `G_NOW`.** That is a correct consequence of the spec's
definition, not a view about the epidemic, and it is the mirror image of last run, where a
steeply negative `G_NOW` made continuation of the decline the baseline and any flattening
register as `reacceleration`.

`continued_trend` is 0.42–0.49, essentially unchanged from last run's 0.42–0.45 on cases: the
width of the predictive distribution relative to the band has not moved. Deaths carry more
`continued_trend` at +1 (0.49) than cases (0.42) because `LAG_W` generates +1 deaths partly
from the already-observed anchor week, which narrows the +1 death distribution relative to the
band.

The probabilities are **point-in-time and need not be monotone across horizons**, and they are
not: `peak_decline` on cases runs 0.35, 0.36, 0.37, 0.36.

---

## 5. Deliverable 3 — Spillover

### 5.1 The base rate, and what it now rests on

In the whole outbreak exactly **one** of the nine neighbours has confirmed a case: Uganda, whose
own outbreak ran May–July 2026 (20 confirmed — 15 imported from DRC and 5 locally acquired — and
2 deaths; last case 21 June, last patient discharged 16 July, transmission declared interrupted
28 July, WHO's 42-day countdown completed 27–28 August). That is **twenty-three consecutive
weeks of neighbour-zero**, through the outbreak's largest weeks.

Re-verified for this window against the US CDC situation summary (30 Nov, data to 27 Nov), the
ECDC event page 2026-EIP-00026 (26 Nov, data to 24 Nov), WHO AFRO Situation Report 27, WHO
DON630, the Africa CDC Six-Month Report and Continental Plan, and UN News (30 Nov). **Every one
lists the same four non-DRC countries with cases — Uganda (ended), France (ended), Kenya and
Nigeria — and no neighbour appears in any of them. No suspected, alert or confirmed BDBV case
was reported in any neighbour between 20 November and this cutoff.**

**The two open non-neighbour episodes are both closing without onward spread**, and that is the
most important new containment evidence of the week:

* **Kenya** — 9 confirmed / 2 deaths, all one transmission chain from the index case confirmed
  6 October; last confirmed case 19 October; last patient discharged 11 November and the final
  11 contacts released from quarantine the same day; 42-day countdown began 12 November, ends
  ~24 December. On **30 November a passenger was isolated at Nairobi JKIA on suspicion of Ebola
  and tested negative.**
* **Nigeria** — 1 imported case confirmed 20 October, medevaced to Switzerland 26 October,
  discharged 11 November; **all 62 contacts completed 21-day follow-up on 13 November with no
  secondary cases**; countdown ends ~8 December.

### 5.2 The administrative risk picture was refreshed on 25 November and did not move

The IHR **Temporary Recommendations issued 25 November** (risk levels as of 16 November, announced
27 November) place **all nine neighbours in the same "High" connectivity group** — Angola,
Burundi, CAR, Ethiopia, Republic of Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia, plus
Djibouti, Somalia and Sudan. **WHO therefore still does not differentiate between the nine**, and
every differentiation below is this file's, built from DRC-side geography. WHO AFRO's own
prioritisation (Sitrep 27, as of 18 October) *does* differentiate — Priority 1B: Uganda, CAR,
South Sudan, Republic of the Congo, Burundi, Rwanda; Priority 2: Angola, Tanzania, Zambia — and
the ordering below is consistent with that split.

The quantitative literature is unchanged (no new importation estimate was published): the Lancet
Infectious Diseases recalibrated stochastic model gives 12-week importation probabilities of
Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %, Burundi 2.0 % on a June cutoff; Fanelli, Parino
et al. (medRxiv v2, 4 Sep 2026) put neighbours at 93 % of continental importation risk with a
high-risk quartile of South Sudan, Rwanda, Zambia, Tanzania, Burundi, Angola and CAR, and
classify **Republic of the Congo low risk** — the only neighbour so classified. WHO's Q3 2026
readiness scores (28 August, not refreshed) are Rwanda 94 %, Zambia 70 %, South Sudan 65 %,
Angola 64 %, Tanzania 53 %, Republic of the Congo 50 %, CAR 38 %, Burundi no data, Uganda not
assessed.

### 5.3 The mechanism and the dependence assumption behind `ANY_NEIGHBOUR`

For neighbour *i* and week *k* the importation hazard is
`h_ik = SPREAD_HAZARD[i] × (C_k / C_0)^EXPOSURE_ELASTICITY`, evaluated on the **same simulated
case paths** as Numbers and Turning points. A path on which DRC incidence reaccelerates is
therefore a path on which every neighbour's hazard is simultaneously higher — that shared
driver **is** the dependence assumption, and `ANY_NEIGHBOUR` is computed as the path-fraction
with ≥1 neighbour event rather than from an independence product. It respects
max_i p_i ≤ ANY ≤ min(1, Σ_i p_i) automatically; the published value is additionally clipped to
the bound computed from the *rounded* per-neighbour values it is published alongside, so the
constraint holds on the printed numbers.

Local transmission is conditional on importation: at the importation week two things are drawn
once — whether that importation ever yields a confirmed locally acquired case (Bernoulli with
`LOCAL_GIVEN_IMPORT_i`) and how long it takes (Exponential, mean `LOCAL_LAG_WK` = 2 weeks). So
local ≤ imported by construction and both are non-decreasing in k.

`EXPOSURE_ELASTICITY` is **held at 0.75** because core and periphery moved together this week for
the first time in a month: the national count rose 11.7 % and the Kasindi corridor's absolute
intensity rose 5.8 % per day (31.3 → 33.1 cases/day), with its share only slipping 48.7 % →
46.7 %. When border and nation move in the same direction there is no case for trimming the
pass-through further, and none for restoring it to 1.0 either, since the border moved only half
as fast as the headline.

### 5.4 How the DRC trajectory near each border enters each neighbour

| neighbour | hazard/wk | change | the DRC-side fact that moved it |
|---|---|---|---|
| Uganda | 0.0505 | +5.2 % | Kasindi corridor intensity +5.8 %/day; Beni +110 cases and +63 deaths |
| South Sudan | 0.0245 | **+14.0 %** | Haut-Uélé +38 against +22, i.e. +73 %; Watsa 12 → 20; Pawa +18 |
| Central African Republic | 0.0238 | −4.8 % | all three facing provinces zero again; Sud-Ubangi 50 days clear |
| Rwanda | 0.0118 | **+15.7 %** | **Kibirizi (Rutshuru) became the 69th affected health zone on 22 Nov** |
| Republic of the Congo | 0.0095 | +8.0 % | Tshopo restarted, +9, of which **Makiso-Kisangani +8** |
| Burundi | 0.0072 | −1.4 % | Sud-Kivu zero again, but FRN took Luvungi (40 km from Uvira) on 30 Nov |
| Tanzania | 0.0043 | −2.3 % | Sud-Kivu zero; elapsed-zero trim only |
| Zambia | 0.0027 | −3.6 % | no DRC-side change; elapsed-zero trim only |
| Angola | 0.0021 | held | no October or November information of any kind |

**Uganda +5.2 %, and the raise is the corridor intensity, computed not asserted.** The twelve
Kasindi-corridor zones took 232 of 497 cases over seven days = 33.1/day against 188 over six
days = 31.3/day. The corridor is now confirmed as a *level*, not a spike: its share went
33.1 % → 48.7 % → 46.7 % over three weeks. Beni alone added 110 cases (22.1 % of the national
week) and 63 deaths (25.6 % of national deaths), on top of +107 the week before — a steady
~108/week, the largest single-zone load in the country. Held to 5 % and not 20 % because:
Uganda's 19 November controls are in their third week (21-day quarantine or monitored
self-isolation for returning Ugandans across 34 border districts, day scholars banned from
crossing, prior approval to transport bodies, enhanced Entebbe screening); the Mpondwe–Lhubiriha
crossing remains closed (status in November could not be independently confirmed, but the
DRC-side PoC Foner Kasindi is operating); **the Lake Albert / West Nile channel is still nearly
silent** at 4 cases across the six Uganda-facing Ituri zones; **INSP's own Rt panel puts Beni at
0.92, below one, despite its volume**; twenty-three weeks of zero; and **WHO is deploying 80
additional rapid-response health workers specifically into the Uganda- and South Sudan-facing
territories of Mahagi and Aru**, trained at Bunia (UN News FR, 30 November) — a detection
improvement on the DRC side of this exact corridor. Against all that: the ~32 porous footpath
crossings beside the closed Mpondwe post, IOM's 17 priority points of entry in Kasese with 13
informal, the ~100 people a day documented entering despite restrictions with UGX 5,000–10,000
bribes (Uganda MoH PS Dr Diana Atwine, 23 October), and Uganda publishing no routine alert log —
so its silence is weak evidence of absence. *Level check*: 0.0505/week gives P(import by +4) ≈
0.18, and at twenty-three weeks of observed zero, exp(−23 × 0.0505) = 0.313 — the record remains
comfortably consistent with this hazard.

**South Sudan +14.0 %, back above CAR into second place.** Last run cut it 8.5 % because
Haut-Uélé had slowed ~40 %; Haut-Uélé has now doubled again. WHO AFRO's 21-day comparison also
has Haut-Uélé at +16.9 %, the only province rising on that measure. The standing case is
unchanged and large: WHO's own importation estimate rose from 67 % (June) to **99 % (October)**;
the IHR EC report calls it the highest-risk neighbour after Uganda; Fanelli et al. rank it the
highest-importation-risk country on the continent with among the largest readiness gaps; the
Bunia–Aru–Kengezi Base route to Yei carried ~1,000 people a day at end-May; ~90,000 South
Sudanese refugees live in DRC, mainly at Aba in Haut-Uélé; and response actors believe more DRC
travellers now transit South Sudan precisely *because* the DRC–Uganda border is closed. Against:
national readiness rose from 29 % (May) to **72.5 % (end-October)**, with screening reactivated
in 15 high-risk border counties and at Juba airport — but the 19–24 October full-scale simulation
concluded South Sudan **can detect BVD but cannot yet contain it safely**, which is why its
`LOCAL_GIVEN_IMPORT` is not cut. One caveat caps the raise: **Haut-Uélé ran at 3 of 13
laboratories all week**, so its +38 rests on a very thin testing base.

**Rwanda +15.7 %, the largest proportional move of the nine, and it rests on one new fact.**
**Kibirizi (Nord-Kivu) was recorded as newly affected in SitRep N°192 on 22 November** — the 69th
of 178 zones and the first new zone in three weeks. Kibirizi is in **Rutshuru territory**, roughly
150 km south of the Beni–Butembo axis and about 70 km north of Goma; **every previous Nord-Kivu
zone in this outbreak has been north of Butembo.** This is the first southward extension toward
the Rwandan border and the Goma–Gisenyi crossing. The raise is 16 % and not 50 % because Kibirizi
is **one case and one death** — a seeding event, not a cluster — because Goma itself remains at 1
cumulative case and took zero again, and because Rwanda is the best-prepared neighbour by a wide
margin (WHO readiness 94 %, reinforced screening at land entry points and Kigali airport, a
five-day joint Uganda–Rwanda cross-border simulation at Katuna/Gatuna concluding 12 November; the
Lancet model puts Rwanda at 8.6 % over twelve weeks). **The countervailing risk that cannot be
quantified**: Rutshuru is in the FRN/M23-controlled corridor, where DRC state surveillance is
weakest, where the crossing is not administered by Kinshasa, and whose leadership has claimed
there are no confirmed cases in areas it holds. A zone opening *there* is worse news than a zone
opening anywhere else in Nord-Kivu, and that is why it moves the hazard upward at all rather than
being dismissed as a single case. **Nothing at all was published about Rwanda between 1 November
and 1 December** — that is a genuine gap, not a clean bill.

**Republic of the Congo +8.0 %, reversing last run's cut and then some.** Tshopo restarted: +9
cases over seven days (109 → 118) against +2 over the previous six, with **eight of the nine in
Makiso-Kisangani** (41 → 49) — the provincial capital itself and the head of navigation on the
Congo River toward Brazzaville and Kinshasa. Last run cut this hazard citing WHO DON630's −47 %
over 21 days in Tshopo; that decline has reversed in the one Tshopo zone with a direct river link.
Capped at 8 % because the evidence base remains the thinnest of the nine — no ministry statement,
no border-measure description and no Q4 item could be found at all — and because Fanelli et al.
classify it low importation risk outright.

**Central African Republic −4.8 %, dropping to third.** All three facing provinces took exactly
zero cases and zero deaths for a second consecutive week (Nord-Ubangi 10/1, Bas-Uélé 13/4,
Sud-Ubangi 2/1, all unchanged), with N°192 recording Sud-Ubangi at **fifty days without a positive
case**; ECDC's 26 November province table reproduces the same three frozen rows. The cut is only
4.8 % because those zeros are partly *reporting* zeros and got more so: the **PoC PK12 Isiro in ZS
Viadana (Bas-Uélé) was destroyed by striking motorcycle-taxi drivers on 26 November**, the province
runs **0 contacts under follow-up**, and its laboratory handles single-digit sample volumes. A
province whose border post has been destroyed cannot report importations either way. CAR itself
remains the lowest-scored neighbour on WHO's readiness table (38 %) with a >1,500 km largely
unmonitored river frontier.

**Burundi −1.4 %, and the smallness of the trim is the judgment.** Sud-Kivu stands at 3 cumulative
cases and took zero for a further week; WHO DON630 lists it as having reported no case for more
than 42 days and US CDC records no Sud-Kivu case since 29 May. Against that, **the FRN (ex-AFC/M23)
took Luvungi on 30 November, about 40 km from Uvira and the Kavimvira transit centre**, which is
the Burundi crossing; FARDC withdrew toward Sange and the RN5 is affected. Conflict there drives
movement toward Burundi even with no cases nearby. The two offset, so the hazard is essentially
held. Burundi remains the clearest inter-source contradiction of the nine — the Lancet model puts
it at 2.0 % over twelve weeks while Fanelli et al. place it in the *high*-importation quartile
with low preparedness — and **WHO has no readiness score for Burundi at all**, the only such gap.

**Tanzania, Zambia and Angola** move only for elapsed zero, except Angola which is **held exactly**:
no October or November 2026 Angola-specific item exists in any source, so the hazard is kept at its
floor **because the absence is of information, not of risk** — a zero you cannot observe is not
evidence, and trimming for it would be wrong.

### 5.5 `LOCAL_GIVEN_IMPORT` — every value is held, and that is a decision

| CAR | South Sudan | Burundi | RoC | Angola | Uganda | Rwanda | Zambia | Tanzania |
|---|---|---|---|---|---|---|---|---|
| 0.65 | 0.60 | 0.58 | 0.55 | 0.47 | 0.39 | 0.37 | 0.35 | 0.35 |

**The ordering is almost the reverse of the importation ordering**, and that inversion is the
substantive point of this deliverable: the countries most likely to receive a case are not the ones
best able to hold it.

The temptation was to trim the whole table again on Kenya's and Nigeria's countdowns — Nigeria's 62
contacts all completed 21-day follow-up on 13 November with zero secondary cases, and Kenya's final
11 contacts were released on 11 November with its chain closed at nine. **But last run already cut
all nine by 0.01 on exactly that evidence**, and the countdowns merely running their clock is not a
second, independent fact. Cutting again would be double-counting. What *would* have moved them and
does not exist: the IHR Temporary Recommendations of 25 November impose on every "High"-connectivity
neighbour a duty to identify highest-risk importation corridors, raise community awareness and train
health workers including in private facilities, with quarterly reporting. **That is a mandate, not
an observed capability**, and no neighbour has yet reported against it.

### 5.6 The published probabilities

| neighbour | imported +1/+2/+3/+4 | local +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.049 / 0.095 / 0.138 / 0.180 | 0.007 / 0.019 / 0.033 / 0.047 |
| Central African Republic | 0.024 / 0.047 / 0.069 / 0.090 | 0.006 / 0.015 / 0.027 / 0.039 |
| South Sudan | 0.024 / 0.047 / 0.070 / 0.092 | 0.006 / 0.014 / 0.025 / 0.037 |
| Rwanda | 0.011 / 0.023 / 0.034 / 0.046 | 0.002 / 0.004 / 0.008 / 0.011 |
| Republic of the Congo | 0.009 / 0.019 / 0.028 / 0.037 | 0.002 / 0.005 / 0.009 / 0.014 |
| Burundi | 0.007 / 0.014 / 0.021 / 0.028 | 0.002 / 0.004 / 0.007 / 0.011 |
| Tanzania | 0.004 / 0.009 / 0.013 / 0.017 | 0.001 / 0.002 / 0.003 / 0.004 |
| Zambia | 0.003 / 0.005 / 0.008 / 0.011 | 0.000 / 0.001 / 0.002 / 0.002 |
| Angola | 0.002 / 0.004 / 0.006 / 0.009 | 0.000 / 0.001 / 0.002 / 0.003 |
| **ANY_NEIGHBOUR** | **0.126 / 0.236 / 0.332 / 0.413** | **0.025 / 0.065 / 0.110 / 0.157** |

Bounds hold at every horizon: at +1 the maximum single probability is 0.049 and the sum is 0.133,
with ANY at 0.126; at +4 the maximum is 0.180 and the sum 0.510, with ANY at 0.413. ANY sits
**below** the sum because the shared-incidence driver makes the neighbours positively dependent.

Note that South Sudan's importation probability now *exceeds* CAR's at +2 and beyond despite a
marginally lower weekly hazard at +1 — that is the elasticity acting on the simulated incidence
paths, not a typo.

### 5.7 Drivers that could not be assessed

* **Nothing was published about Rwanda, Burundi, CAR, Republic of the Congo, Tanzania, Zambia or
  Angola between 1 November and 1 December 2026.** Seven of the nine hazards therefore moved on
  DRC-side geography alone.
* The **operational status of the Kasindi–Mpondwe crossing in November 2026 could not be
  established**; the last firm statement is 22–23 October.
* **No neighbour except South Sudan and Zambia publishes an alert log**, so "zero cases" is in most
  cases unobservable rather than observed.
* The **Goma–Gisenyi crossing is not administered by Kinshasa**, so DRC-side screening figures do
  not cover it, and FRN/M23 statements about the absence of cases in territory they hold cannot be
  verified.
* **No informal-crossing volume estimate exists for any border** except Kasese/Kasindi.
* WHO's readiness scores are from **Q3 2026 and were not refreshed**; Burundi has none at all.

---

## 6. Deliverable 4 — Underreporting (present-state nowcast)

### 6.1 The construction

One reporting-rate distribution per metric, given as (median, lo90, hi90) and expanded to the
19 quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median. It honours all three inputs exactly, lives in (0,1) by
construction and is monotone in q. The other two quantities are exact monotone **decreasing**
transforms, so their quantile columns flip sides:
`underreporting_rate[q] = 1 − reporting_rate[1−q]` and
`underreporting_factor[q] = 1 / reporting_rate[1−q]`.

Reports still pending are **not** underreporting — they belong to §7.

| metric | median | lo90 | hi90 | was |
|---|---|---|---|---|
| cases | **0.390** | 0.235 | 0.640 | 0.405 (0.245–0.650) |
| deaths | **0.545** | 0.345 | 0.805 | 0.585 (0.370–0.845) |

### 6.2 Cases: 0.405 → 0.390, and a new formal calibration is the reason

**The US CDC CFA technical brief "Trajectory of Ebola Outbreak Caused By Bundibugyo Virus — DRC,
2026" (published 2026-11-18, updated and reviewed 2026-11-24) did not exist at any previous run's
cutoff.** It calibrates a transmission model by approximate Bayesian computation against 6,365
confirmed cases to 6 September and publishes the posterior weight on overall detection:

| detection stratum | accepted simulations | share | time-averaged Re | R₀ |
|---|---|---|---|---|
| 20–30 % | 1,280 | **51.2 %** | 1.34 (IQI 1.21–1.45) | 2.32 |
| 30–40 % | 628 | 25.1 % | 1.22 (1.10–1.32) | 2.28 |
| 40–50 % | 343 | 13.7 % | 1.12 (0.99–1.20) | 2.27 |
| 50–60 % | 249 | 10.0 % | 1.04 (0.91–1.13) | 2.25 |

The posterior **median** detection therefore falls inside the 20–30 % band and the posterior
**mean** is about 0.33; ~88 % of simulations had Re > 1.

**And it flatly contradicts the other model.** epiforecasts' joint fit at the 24 November cut
carries a DRC national reporting fraction `p_drc_national` of **0.508–0.620 (30 % CrI)** and
0.372–0.813 (90 %) — roughly 0.56 against CFA's roughly 0.30. **The two best available
model-based estimates differ by a factor approaching two.** This file sits between them and moves
0.015 toward the new one, because the CFA brief is a formal posterior over the detection
parameter while epiforecasts' is a fitted nuisance parameter whose own 90 % CrI spans 0.37–0.81.
**The band is wide precisely because of this disagreement and is not narrowed.**

Against a higher rate, from this week's primary data:

* **More cases on fewer tests** — samples −18.4 %, positivity 10.20 % → 13.96 %. A rising yield on
  a shrinking net is what a surveillance system looks like when it is falling behind.
* **Contact follow-up fell** to a weekly mean of 78.81 % from 82.20 %, ending at **74.4 %**, the
  lowest daily rate in this series, with Nord-Kivu at 73.7 % and still falling as its list grew.
* **WHO Rapid Risk Assessment v5** (published 25 Nov, data to 8 Nov): *"More than 80 % of newly
  reported infections continue to be detected outside known contact lists."* **Africa CDC's
  Six-Month Report** puts the same statistic at **11 % from contact lists** — 1,146 of 10,659
  onsets in weeks 19–45, against a 95 % target.
* **WHO AFRO Sitrep 27**: only **50.6 %** of investigated suspected cases were isolated and
  transferred within 24 hours, essentially flat on 51.0 %.
* **MSF (12 November)**: only **9 %** of the Ebola patients it treated in Ituri had previously been
  identified as contacts by the surveillance system.
* **ECDC (26 November)** states outright that the outbreak is *"likely larger than reported"*.

For a higher rate, and why the cut is 0.015 and not 0.100: the absolute case count rose, which a
collapsing system does not do; Ituri ran 15 of 15 laboratories on the anchor day after a mid-week
suspension of two, and its points of entry screened a record 139,602 travellers; and epiforecasts'
reporting fraction did not fall between cuts (0.513–0.617 → 0.508–0.620).

### 6.3 Deaths: 0.585 → 0.545 — a second large cut, on new primary evidence

The empirical case is new this week and is the strongest death-reporting evidence this deliverable
has had:

* **The community-death share went back up.** On INSP's own daily community/intra-CTE split the
  anchor week is **161 of 246 = 65.4 % community**, against 60.8 % the week before. WHO AFRO had
  recorded a fall to 59.4 % in week 46, the lowest since mid-August; **that improvement has
  reversed.** A death inside a treatment centre is confirmed with near certainty; a community death
  is not.
* **Ituri's safe-burial swab coverage collapsed and recovered inside one week**: 51 of 73 bodies
  swabbed (21 Nov), 42 (23 Nov), **9 of 74 (25 Nov)**, 17 (26 Nov), **5 of 81 with 18 failures
  (27 Nov)**, 56 of 76 (28 Nov). On two of seven days fewer than one body in seven was swabbed.
* **Dated primary evidence of permanent loss**, all in N°199 (29 November): two bodies intercepted
  at a Haut-Uélé point of entry *"non swabés ni sécurisés (0/2 écart critique de sécurité sanitaire
  à investiguer)"*, and one body in Nord-Kivu unswabbed for community resistance. **These are
  deaths that will never be confirmed**, which is why they move this deliverable and not §7.
* EDS failures for refusal of body bags at Musienene and Kalunguta (N°197), and the **493
  unallocated Ituri deaths** frozen for at least twenty-two days — 12.7 % of Ituri's confirmed
  deaths, in the national total but attributable to no health zone.

The coherence case is the running constraint. With medians (r_c, r_d) the implied true CFR is
`(D/r_d)/(C/r_c) = reported CFR × (r_c/r_d)`, so the deaths/cases reporting-rate ratio is exactly
the factor by which this run says the true CFR sits below the reported 0.4916. The sequence across
runs is **1.671 → 1.646 → 1.570 → 1.488 → 1.444 → 1.397**, a **sixth consecutive narrowing**, and
the implied true CFR rises from 0.340 to **0.352**. epiforecasts' modelled CFR at the 24 November
cut is 0.5162 with a 90 % CrI of 0.40–0.63, so **the gap to the structural lower bound narrows from
0.063 to 0.048 but is still not closed. It remains the largest disclosed weakness of this
deliverable.**

The model also supports the cut directly, *if* its quantities compose: the 24 November build carries
`death_ascertainment` at 0.878–0.915 (30 %) and 0.787–0.954 (90 %); if deaths must be both
ascertained **and** confirmed, and the previous build's `death_confirmation` of 0.356–0.443 still
holds, the implied share of true deaths reported as confirmed is roughly **0.31–0.41** — far below
even 0.545. The composition cannot be verified (the methods page does not state it), which is why
the cut is 0.040 and not 0.200, and why the lo90 is pulled down to 0.345 to carry that reading.
Against the cut: WHO states almost 90 % of registered deaths receive a safe and dignified burial,
and Nord-Kivu swabbed 79 of 122 bodies on 27 November and ran 71 EDS on 29 November with one failure.

### 6.4 Signals that could not be assessed

No serosurvey or seroprevalence study exists for this outbreak; no capture-recapture study exists;
Africa CDC's own 30–40 % detection estimate dates from 20 August and has not been refreshed; no
laboratory turnaround time is published anywhere; **and the CFA brief's calibration window ends
6 September, so the single formal estimate in the evidence base cannot see any of the last twelve
weeks.**

### 6.5 The published values

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.235 | 0.321 | **0.390** | 0.493 | 0.640 |
| cases | underreporting_rate | 0.360 | 0.507 | **0.610** | 0.679 | 0.765 |
| cases | underreporting_factor | 1.56 | 2.03 | **2.56** | 3.11 | 4.26 |
| deaths | reporting_rate | 0.345 | 0.461 | **0.545** | 0.665 | 0.805 |
| deaths | underreporting_rate | 0.195 | 0.335 | **0.455** | 0.539 | 0.655 |
| deaths | underreporting_factor | 1.24 | 1.50 | **1.83** | 2.17 | 2.90 |

Implied present-state burden at the anchor: **~31,600 true cases and ~11,100 true deaths** by
symptom onset / date of death up to 28 November, against 12,318 and 6,056 reported.

---

## 7. Deliverable 5 — Late reporting (recent-week backfill)

### 7.1 The two-basis trap, restated because it determines the answer

On a **report-date** basis, right-truncation of a completed week is ~zero: a late case enters as a
new case on its entry date and never revises the week it belongs to. That is a counting convention,
not an absence of delay. On an **occurrence** basis — symptom onset, or date of death, which is what
the spec asks for — the week *is* right-truncated. The cohort is the cases and deaths occurring in
the seven days ending 28 November **that will eventually be reported as confirmed**; never-reported
cases are not in the denominator, so this deliverable is pure delay.

### 7.2 The completion curve, re-measured on nine vintages

The BDBV Modeling Hub publishes dated versions of DRC national confirmed cases by onset week.
`target-data/time-series.csv` was **not** refreshed this week — it still ends at `as_of` 2026-11-22
— **but a ninth vintage exists** in `auxiliary-data/daily-confirmed-case.csv`, which carries
`as_of` 2026-11-29 and, aggregated into Sunday–Saturday weeks, **reproduces the target data exactly
for every earlier vintage**. It is therefore a validated reconstruction, not an estimate.

| onset week ending | as-of 11-01 | 11-08 | 11-15 | 11-22 | *(11-29)* |
|---|---|---|---|---|---|
| 2026-10-17 | 409 | 420 | 427 | 429 | *432* |
| 2026-10-24 | 381 | 482 | 496 | 528 | *539* |
| 2026-10-31 | 150 | 349 | 411 | 468 | *484* |
| 2026-11-07 | — | 68 | 279 | 418 | *445* |
| 2026-11-14 | — | — | 90 | 361 | *467* |
| 2026-11-21 | — | — | — | 127 | *407* |
| 2026-11-28 | — | — | — | — | *149* |

Share of the latest-version total visible *k* weeks after the week ends, on the four weeks with at
least three later versions:

| | wk+0 | wk+1 | wk+2 | wk+3 | wk+4 |
|---|---|---|---|---|---|
| observed | 0.174, 0.169, 0.310, 0.153 | 0.606, 0.707, 0.721, 0.627 | 0.947, 0.894, 0.849, 0.939 | 0.972, 0.920, 0.967 | 0.988, 0.980 |
| **mean** | **0.2015** | **0.6653** | **0.9073** | **0.9530** | **0.9840** |
| deflated ÷1.03 | 0.196 | 0.646 | 0.881 | 0.925 | 0.955 |

These are biased **upward** because the denominator is the current version, which is itself still
growing — onset week 10-24 went 496 → 528 → 539 across three vintages, +8.7 % from the 11-15
version. The same flat deflation of 1.03 last run used is applied.

**A second, independent and completely new measurement disagrees — upward.** INSP's SE46 bulletin
carries the EpiDynamics table of §1.7 giving observed 7-day cases against **delay-corrected** 7-day
cases for the eight most active zones: **76 against 268, i.e. 28.4 % of an onset week visible at the
week's end** — against the hub's 19.6 %.

**The wk+0 target is the hub value at weight 0.75 and INSP's at 0.25**: 0.196 × 0.75 + 0.284 × 0.25
= 0.218, rounded to **0.215**. The hub carries the larger weight because version-differencing
*measures* the quantity directly over six onset weeks, while EpiDynamics' figure is a *model*
correction over eight zones at one date, and nowcast corrections are typically conservative at the
most recent point. INSP's figure is used only at wk+0, where it exists.

```
TARGET cohort-averaged completion = 0.215, 0.650, 0.880, 0.925, 0.955
```

Last run's target was 0.237, 0.690, 0.880, 0.930, 0.955 and its fitted profile delivered 0.236,
0.691, 0.875, 0.933, 0.953. **The new measurement is slower at wk+0 and wk+1 and the same
thereafter** — so the profile is slowed at the *front* this time, where last run slowed it in the
middle and the tail.

### 7.3 The fitted profiles

The delay parameters were fitted to those five numbers **by grid search** over mean 7.0–12.0,
cv 0.60–1.10, tail weight 0.05–0.22 and tail mean 25–150, not chosen:

| metric | mean | cv | tail weight | tail mean | was |
|---|---|---|---|---|---|
| cases | **8.5 d** | 0.74 | 0.060 | 70 d | 7.7, 0.74, 0.095, 40 |
| deaths | **9.6 d** | 0.72 | 0.065 | 70 d | 8.1, 0.73, 0.120, 50 |

The fit reproduces the case target as 0.214, 0.660, 0.864, 0.933, 0.955. The optimum sits at the
tail-mean boundary of the coarse grid and barely improves beyond it (sum of squared error 0.000416
at tail mean 70 against 0.000401 at 100), **so the more conservative 70 is taken.**

The shape change is the interesting part: the **body** of the distribution gets slower (a longer
mean) while the **tail** gets lighter but longer. That is what the new curve demands — a
distribution reaching only 66 % at +1 week but 93 % by +3 cannot have a fat 40-day tail, because a
fat near tail would keep arrivals coming after +3 and the data say they largely stop.

**An independent check lands almost exactly on 8.5 days.** epiforecasts' joint fit at the
24 November cut gives an onset-to-report Gamma with shape 0.88–1.03 and scale 2.49–3.03 (30 % CrI),
i.e. a mean of 2.2–3.1 days, **plus** a report-to-receipt mean of 4.86–5.38 days — a total
onset-to-receipt mean of **7.1–8.5 days**. The top of that range is this run's value. The hub's own
case-level line list (`weekly-reporting-delays-by-province.csv`) measured mean 7.10 days, median 5,
p90 14, p95 19, max 193; the fitted mean is deliberately above it, because a line list of cases that
*have* been reported cannot see the ones still waiting.

**The INSP death anchor was not refreshed, and the offset is therefore disclosed rather than held.**
For three runs the death profile was anchored on a slide printed in INSP's weekly bulletins —
*"Liste linéaire (saisie récente incomplète) — décès confirmés : X vs Y… Sitrep … : A vs B"* —
giving a completeness ratio for a 21-day window observed at its end against the same window observed
21–42 days later (SE42 0.5934, SE43 0.6554, SE45 0.6665). **SE46 was published on 30 November and
does not carry that slide**; it prints only *"Date du rapport : dernière liste linéaire
(22/11/2026)"* and the 493-exclusion note. Checked directly against the PDF. The death profile is
therefore built the other way this run: from the **case** target, using the per-horizon
deaths/cases completion ratios of the previous run's own fitted pair (0.870, 0.905, 0.960, 0.982,
0.991 — deaths slower early, catching up late), giving 0.187, 0.588, 0.845, 0.908, 0.946. A flat
ratio would have been wrong: it would stop deaths ever catching up, which the burial-and-swab queue
plainly does.

**One consequence is reported openly.** Measured against the (now stale) SE45 statistic, this run's
death profile is **14.7 % slower**, against 7.3 % last run — the conservative offset has roughly
doubled. That is accepted rather than tuned away, for a stated reason: SE45's extraction window ends
**7 November** and cannot see the Djugu offensive, the Mongbwalu withdrawal, the collapse of Ituri's
swab coverage to 5 of 81 on 27 November, or the two unswabbed bodies of 29 November. But it is an
offset against a three-week-old anchor and it is the weakest link in this deliverable.

Resulting profiles: cases F(7) 0.475, F(14) 0.796, F(21) 0.911, F(28) 0.948; deaths F(7) 0.411,
F(14) 0.747, F(21) 0.886, F(28) 0.936.

### 7.4 The identities, and the published values

On every scenario the engine computes `u0 = 1 − trunc[0]`, `late_k = trunc[k] − trunc[k−1]` and
`still_k = 1 − trunc[k]`, so `u0 = Σ late_k + still_4` and `still_k = u0 − Σ_{j≤k} late_j` hold
**exactly per scenario**; the quantiles are then taken across 60,000 scenarios, so the identities
hold only approximately for the medians. They do:

* cases: u0 = 0.785 against Σ late + still_4 = 0.441 + 0.200 + 0.068 + 0.023 + 0.047 = **0.779**
* deaths: u0 = 0.822 against 0.418 + 0.223 + 0.087 + 0.031 + 0.056 = **0.815**

| metric | quantity | horizon | lo90 | median | hi90 |
|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.707 | **0.785** | 0.855 |
| cases | late_report_fraction | +1 | 0.379 | **0.441** | 0.506 |
| cases | late_report_fraction | +2 | 0.153 | **0.200** | 0.249 |
| cases | late_report_fraction | +3 | 0.035 | **0.068** | 0.105 |
| cases | late_report_fraction | +4 | 0.009 | **0.023** | 0.044 |
| cases | still_unreported_fraction | +1 | 0.238 | **0.340** | 0.449 |
| cases | still_unreported_fraction | +2 | 0.074 | **0.138** | 0.218 |
| cases | still_unreported_fraction | +3 | 0.029 | **0.070** | 0.119 |
| cases | still_unreported_fraction | +4 | 0.015 | **0.047** | 0.082 |
| deaths | unreported_this_week | 0 | 0.739 | **0.822** | 0.894 |
| deaths | late_report_fraction | +1 | 0.346 | **0.418** | 0.497 |
| deaths | late_report_fraction | +2 | 0.173 | **0.223** | 0.278 |
| deaths | late_report_fraction | +3 | 0.047 | **0.087** | 0.128 |
| deaths | late_report_fraction | +4 | 0.012 | **0.031** | 0.059 |
| deaths | still_unreported_fraction | +1 | 0.283 | **0.400** | 0.524 |
| deaths | still_unreported_fraction | +2 | 0.093 | **0.174** | 0.274 |
| deaths | still_unreported_fraction | +3 | 0.036 | **0.088** | 0.153 |
| deaths | still_unreported_fraction | +4 | 0.018 | **0.056** | 0.101 |

`still_unreported` is non-increasing in k at every quantile level and never exceeds
`unreported_this_week`.

### 7.5 Signals that could not be assessed

No DRC line list with onset dates is published by INSP itself, so the hub's reconstruction and
EpiDynamics' correction are the only two views of the delay — **and they disagree by half again at
wk+0 (0.196 against 0.284)**. The SE death slide was not refreshed, so **no direct death-delay
observation exists for this run at all**. No current laboratory backlog or turnaround figure exists
in any source (Ituri's "231 received, 166 analysed, 65 pending" on 27 November is the only queue
observation of the week, and it is one province on one day). And the split between **refusal**
(permanent loss, §6) and **deferral** (recoverable delay, here) is still made from the burial
tables' own wording, which does not separate refusal from failure.

---

## 8. Cross-deliverable reconciliation

### 8.1 Numbers ↔ Turning points

The regime probabilities are **not** a separate judgment. Each of the same 200,000 paths that
produce the Numbers quantiles is classified at each horizon by the rule in §4.2 and the path
weights are summed. The median is never classified. The engine prints the arithmetic directly:

| metric | +1 continued band | predictive median | P(below band) | P(above band) |
|---|---|---|---|---|
| cases | 444–561 | 482 | 0.347 | 0.234 |
| deaths | 220–278 | 242 | 0.297 | 0.210 |

Those two tail masses are, up to the `plateau` carve-out (empty this run), exactly the published
`peak_decline` and `reacceleration` at +1 — 0.35 / 0.23 on cases and 0.30 / 0.21 on deaths. The
identities `continued_trend + any_substantial_change = 1` and
`any_substantial_change = plateau + peak_decline + reacceleration` are forced to close exactly at
two decimal places in the emitter, which is the only rounding intervention anywhere in this run.

### 8.2 Numbers ↔ Underreporting

The Numbers deliverable forecasts **reported** counts, so ascertainment enters it only through
*changes* in reporting over the window, never through its level. **This run assumes ascertainment
is stable in the mean over the four weeks, with a 1.0 % one-off drag at +1 for the Djugu access
loss (§3.4) and nothing thereafter.** The underreporting level of §6 — a case reporting rate of
0.390 — is therefore *not* applied to the forecast; applying it would double-count.

That assumption is explicitly uncertain in one direction and the uncertainty is carried in
`TAU_DRIFT` rather than the mean: if the Butembo/Katwa/Musienene grievances resurface (no
settlement, no arrears paid) or the Djugu front closes more of Ituri, reported counts fall for
reasons that have nothing to do with transmission. That is a reporting path, and it sits in the
lower quantiles.

**The reported death-to-case relationship is kept consistent with the different ascertainment of
the two metrics.** `RATIO_0` = 0.4942 is a ratio of *reported* quantities and is derived from the
*reported* death series (§3.5). The implied *true* CFR is a separate quantity and is
reported-CFR × (r_c / r_d) = 0.4916 × (0.390/0.545) = **0.352**. Both are published and they are
not the same number; conflating them is the error this reconciliation exists to prevent.

The remaining incoherence is stated rather than hidden: **0.352 sits below epiforecasts' modelled
CFR 90 % lower bound of 0.40** (gap 0.048, down from 0.063 last run and 0.074 the run before), and
the implied ~31,600 true cases sits **above** the model's 30 % credible band for cumulative
infections (22,492–26,813 at 24 November) while remaining inside its 90 % band (17,228–36,013).
Since infections include subclinical ones and are a *larger* denominator than cases by onset, that
is a genuine tension, and it is the reason the case reporting rate is not cut further toward CFA's
~0.30 despite the new brief.

### 8.3 Late reporting ↔ Underreporting

The two partition the missing reports: §6 covers reports that **never** arrive, §7 the delay among
reports that **do**. The implied share of the cohort's true cases reported by +k is
`reporting_rate × (1 − still_unreported_+k)`:

| metric | by week end | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| cases (r = 0.390) | 0.084 | 0.257 | 0.336 | 0.363 | **0.372** |
| deaths (r = 0.545) | 0.097 | 0.327 | 0.450 | 0.497 | **0.514** |

**Is that plausible?** It says that of all the people who truly fell ill in the week 22–28 November,
**8.4 % had been reported as confirmed by the Saturday**, a quarter by 5 December, and that the
series converges to 37.2 % — which is the reporting rate itself, as it must, since
`still_unreported_+4` is 0.047 and the remaining 0.372/0.390 = 95.3 % of everything that will ever
be reported has arrived by four weeks. The death series runs higher at every horizon (0.514 against
0.372) because deaths are better ascertained even though they arrive more slowly — the two effects
pull in opposite directions and ascertainment wins.

The 8.4 % figure is low but it is the consequence of two independently measured quantities, not a
choice: the hub's version-differencing says only ~20 % of an onset week is visible at the week's end,
and §6 says only ~39 % of true cases are ever confirmed. **The one cross-check available** is that
INSP's own EpiDynamics correction puts the first number at 28.4 % rather than 20 %, which would
lift the week-end figure to 0.111; that disagreement is carried in the wk+0 blend and disclosed.

### 8.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers** —
on a report-date basis they enter as new cases on their entry date. The two deliverables are
consistent by construction here, because Numbers is fitted to the *report-date* series and §7
describes the *occurrence* series; neither adjusts the other.

Three specific consistency checks:

1. **The assumed backlog arrival is the same in both.** §3.4 applies a 1.0 % surveillance drag at +1
   for Djugu access loss and explicitly states that **access loss is the one kind of reporting
   failure that does not come back as a backlog** — so no compensating rebound is added at +2. By
   contrast the strike-driven losses of mid-November *were* recoverable, and they are already in
   the data: they arrive inside the anchor week's 497 and inside the hub's upward revision of onset
   weeks 11-14 and 11-21 (361 → 467 and 127 → 407).
2. **The recent dip is read in light of the late-reporting estimate.** N°199 printed 48 cases on
   Sunday 29 November, the first day of the +1 week, against an anchor-week daily mean of 71. On a
   report-date basis that is *not* right-truncation — it is a genuine low day — but with only ~20 %
   of an onset week visible at week's end, **one low report-day carries almost no information about
   the onset week it belongs to.** It is recorded in §3.4 as a caution and enters no parameter.
3. **The hub's own level jump is the cleanest demonstration of the link.** Its ensemble moved from
   ~420 to ~480 a week between rounds without any change of model, purely because its onset-week
   target data backfilled. That is §7's quantity moving the Numbers candidate of §3.3 by 14 %, and
   it is why the hub's 433 candidate missed the observed 492 last week.

### 8.5 Spillover ↔ the rest

Same anchor (28 November), same hotspot read, same simulation. Three explicit links:

* **The DRC trajectory enters each neighbour through the same paths.** Each neighbour's weekly
  hazard is scaled by `(C_k/C_0)^0.75` on the *same* 200,000 case paths that produce the Numbers
  quantiles, so the paths classified `reacceleration` in §4 are exactly the paths on which every
  neighbour's hazard is highest. That shared driver is the dependence assumption behind
  `ANY_NEIGHBOUR`, which is why ANY (0.413 at +4) sits below the independence-free upper bound
  Σ p_i (0.510) and above max p_i (0.180).
* **The geography of §1.6 is the geography of §5.4, zone by zone.** Uganda's raise is the Kasindi
  corridor's 232 cases; South Sudan's is Haut-Uélé's +38 with Watsa 12 → 20; Rwanda's is Kibirizi
  opening in Rutshuru; Republic of the Congo's is Makiso-Kisangani +8; CAR's cut is the three
  facing provinces' third consecutive zero. No hazard moves without a zone-level number behind it.
* **The turning-point read and the spillover read agree about where the risk sits.** The metric
  whose `reacceleration` probability is highest (cases, 0.21–0.23 across horizons) is the metric
  that drives the hazard scaling; the deaths series, which is flatter, does not enter spillover at
  all. And the one province that is *declining* on WHO AFRO's 21-day comparison — Ituri, −12.1 % —
  is the one facing the neighbour whose channel is quietest (the six Uganda-facing Ituri zones took
  4 cases), while the two provinces that are *growing* — Nord-Kivu and Haut-Uélé — face Uganda's
  Kasindi corridor and South Sudan respectively, which are the two largest hazards.

---

## 9. Self-check

**Row counts and headers.** Numbers 16 rows; turning points 40; spillover 80; underreporting 6;
late reporting 18 — 160 rows in all. Each header matches the specification exactly, character for
character, and the shared-frame columns are identical across the five files: `forecast_date`
2026-12-01, `anchor_date` 2026-11-28, `country`/`source_countries` DRC,
`days_from_anchor` 7/14/21/28 against horizons +1…+4, `horizon_date` 2026-12-05 / 2026-12-12 /
2026-12-19 / 2026-12-26, `current_week_ending` 2026-11-28.

**Numbers.** Interval ordering holds in all 16 rows. Cumulative ≥ anchor (12,318 / 6,056) and
non-decreasing across horizons at every quantile level. At +1, cumulative = anchor + new at every
one of the 19 quantiles (12,318 + 341 = 12,659 … 12,318 + 679 = 12,997). All values are
non-negative integers. Interval width growth with horizon is explained in §3.6.

**Turning points.** 40 rows. `continued_trend + any_substantial_change = 1` and
`any_substantial_change = plateau + peak_decline + reacceleration` in all 8 metric × horizon
cells. Regimes are defined on new reported confirmed cases and new reported confirmed deaths,
each from its own series, never on the cumulative. Probabilities are path-weight sums from the
Numbers distribution and are non-monotone across horizons (`peak_decline` on cases runs 0.35,
0.36, 0.37, 0.36), which the spec permits.

**Spillover.** 80 rows (9 neighbours + `ANY_NEIGHBOUR`, 2 events, 4 horizons). Non-decreasing in
k for every series; `local_transmission ≤ imported_case` in all 40 pairs;
max_i p_i ≤ ANY ≤ min(1, Σ_i p_i) at all four horizons for both events, verified on the published
three-decimal values.

**Underreporting.** 6 rows. `underreporting_rate` = 1 − `reporting_rate` and
`underreporting_factor` = 1 / `reporting_rate` as exact monotone transforms with bounds swapped
(cases lo90 reporting 0.235 ↔ hi90 underreporting 0.765 and factor 4.26 = 1/0.235). Rates to 3
decimal places, factor to 2.

**Late reporting.** 18 rows. On every scenario
`unreported_this_week = Σ late_report_+k + still_unreported_+4` and
`still_unreported_+k = unreported_this_week − Σ_{j≤k} late_report_+j` hold exactly; after
quantiling, the medians satisfy them to 0.006 (cases) and 0.007 (deaths). `still_unreported` is
non-increasing in k at every quantile level and never exceeds `unreported_this_week`. All
fractions lie in [0,1], to 3 decimal places.

All of the above is re-checked mechanically by `reasoning/code/validate_2026_12_01.py`, which
exits non-zero on any violation and reports: *All structural and coherence checks passed
(16 + 40 + 80 + 6 + 18 = 160 rows).*

**Traceability.** Every published value is produced by `reasoning/code/run_2026_12_01.py` from
named parameters; no CSV value is typed anywhere. The script asserts its own input data at import
(province tables sum to the national totals on both bracketing days; zone deltas sum to 497/246;
daily positives sum to the weekly case count; daily community+CTE deaths sum to the weekly death
count).

---

## 10. Source list

### 10.1 Primary — INSP / DRC Ministry of Health (the anchor series)

All under `https://insp.cd/wp-content/uploads/2026/11/`, each read with `pdftotext -layout`:

| data date | file | uploaded (GMT) |
|---|---|---|
| 14 Nov | `SitRep_N184_14-11-2026_VF.pdf` | 2026-11-15T22:11:33 |
| 21 Nov | `SitRep_N191_21-11-2026_corrige_VF-1-1.pdf` | 2026-11-24T23:01:52 |
| 22 Nov | `SitRep_N192_22-11-2026_corrige_VF.pdf` | 2026-11-24T23:06:44 |
| 23 Nov | `SitRep_N193_23-11-2026_corrige_VF.pdf` | 2026-11-24T23:11:15 |
| 24 Nov | `SitRep_N194_24-11-2026_corrige_VF.pdf` | 2026-11-26T00:25:07 |
| 25 Nov | `SitRep_N195_25-11-2026_corrige_VF.pdf` | 2026-11-27T06:04:02 |
| 26 Nov | `SitRep_N196_26-11-2026_corrige_VF.pdf` | 2026-11-27T19:25:37 |
| 27 Nov | `SitRep_N197_27-11-2026_corrigee_VF.pdf` | 2026-11-29T11:32:08 |
| **28 Nov** | **`SitRep_N198_28-11-2026_corrige_VF-2.pdf`** | **2026-11-30T18:45:58** |
| 29 Nov | `SitRep_N199_29-11-2026_corrige_VF.pdf` | 2026-11-30T18:53:44 |

* Weekly bulletin SE46 (15–21 Nov), CNC meeting of 25 November, uploaded 2026-11-30T09:12:32:
  [`Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf),
  [post](https://insp.cd/semaine-epidemiologique-46-reunion-du-25-novembre-2026/). Carries the
  EpiDynamics Rt panel of §1.7.
* Weekly bulletin SE45 (8–14 Nov), uploaded 2026-11-21T10:37:57 — prints 456 / 245, matching the
  series.
* Media index: `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc`
  (re-queried 2026-12-01; newest item N°199). Posts index:
  `https://insp.cd/wp-json/wp/v2/posts?search=SitRep&per_page=20&orderby=date&order=desc`.
* **Not available at this cutoff:** SitRep N°200 (data 30 Nov) and weekly bulletin SE47 (22–28 Nov).

### 10.2 WHO

* Disease Outbreak News **DON630**, published 2026-11-20, data to 17 November —
  https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON630 . **No newer DON exists**
  (DON631–DON635 return 404).
* **Temporary Recommendations**, PHEIC maintained 18 November, recommendations issued
  **2026-11-25**, announced 2026-11-27 —
  https://www.who.int/publications/m/item/pheic-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-temporary-recommendations-november-2026
  (PDF: https://cdn.who.int/media/docs/default-source/documents/ihr/temporary-recommendations-third-bvd-ihr-ec-meeting-25112026.pdf)
* News release, **2026-11-27**, "WHO issues updated Ebola response recommendations" — at least
  **94 verified attacks on health care** since the PHEIC —
  https://www.who.int/news/item/27-11-2026-who-issues-updated-ebola-response-recommendations--calling-for-improved-security-and-accelerated-research
* **Rapid Risk Assessment v5**, published **2026-11-25**, data to **8 November** —
  https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v5
* Director-General's opening remarks to the third IHR Emergency Committee, **2026-11-17** —
  https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-third-ihr-emergency-committee-meeting-on-bundibugyo-virus-disease-epidemic-in-the-democratic-republic-of-the-congo---17-november-2026
* AFRO Weekly External Situation Report **No. 27**, data to 15 November —
  https://iris.who.int/bitstreams/987201a8-7f47-419b-a7d1-9665eb023e42/download . **No No. 28
  exists.**
* Two new candidate vaccines joining the trial, 2026-11-04 —
  https://www.who.int/news/item/04-11-2026-two-new-candidate-vaccines-to-join-ebola-trial-as-treatment-research-advances
* AFRO, "Before the first case: WHO helps South Sudan prepare", 2026-11-12 —
  https://who-africa.africa-newsroom.com/press/before-the-first-case-world-health-organization-who-helps-south-sudan-prepare-for-ebola-bundibugyo-virus-disease?lang=en

### 10.3 Africa CDC, ECDC, US CDC, UN

* Africa CDC **Six-Month Situation and Response Report**, published 2026-11-20, data to 8 November
  — https://africacdc.org/download/the-bundibugyo-ebola-outbreak-in-africa-six-month-situation-and-response-report/
* Africa CDC **Bundibugyo Virus Continental Preparedness and Response Plan, Nov 2026 – May 2027**,
  published **2026-11-25**, data to 17 November —
  https://africacdc.org/download/bundibugyo-virus-continental-preparedness-and-response-plan-november-2026-may-2027/
* ECDC public health event **2026-EIP-00026**, published **2026-11-26**, data to 24 November —
  https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-26 . (ECDC retired its
  weekly CDTR after week 42; 27 Nov – 1 Dec URLs return 404.)
* US CDC **Ebola Outbreak: Current Situation**, page updated **2026-11-30**, data to 27 November —
  https://www.cdc.gov/ebola/situation-summary/index.html
* US CDC CFA **scenario assessment**, published/updated/reviewed **2026-11-02**, indicators as of
  30 October — rising Scenario C, moderate confidence —
  https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html
* US CDC CFA **technical brief, "Trajectory of Ebola Outbreak Caused By Bundibugyo Virus — DRC,
  2026"**, published 2026-11-18, updated and reviewed **2026-11-24**, calibration to 6 September —
  the detection posterior used in §6.2 —
  https://www.cdc.gov/cfa-modeling-and-forecasting/technical-briefs/ebola-trajectory-drc2026.html
* UN News, 2026-11-23 (team trapped) https://news.un.org/en/story/2026/11/1168858 ; 2026-11-24
  https://news.un.org/en/story/2026/11/1168865 ; **2026-11-30** (deaths top 6,000; 80 health
  workers to Mahagi and Aru) https://news.un.org/en/story/2026/11/1168905 and
  https://news.un.org/fr/story/2026/11/1159918
* MSF, 2026-11-12, "Persistent gaps between resources and action remain six months on" —
  https://www.msf.org/ebola-drc-persistent-gaps-between-resources-and-action-remain-six-months

### 10.4 Models

* **epiforecasts/BVDOutbreakSize**, release `results-v3.3.0`, data cut 2026-11-24, site built
  2026-11-30 — https://epiforecasts.io/BVDOutbreakSize/dev/ ,
  https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national.html ,
  https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national.html ,
  archive index https://epiforecasts.io/BVDOutbreakSize/dev/zone_map/archive/index.json
* **BDBV Modeling Hub (InsightNet-US)**, round `reference_date` 2026-11-28, repo HEAD `a02374a7` —
  https://github.com/InsightNet-US/BDBV-Modeling-Hub ; dashboard
  https://insightnet-us.github.io/BDBV-Modeling-Hub-Dashboard/ (generated 2026-11-30T15:04:51Z);
  backfill from `target-data/time-series.csv` (8 vintages to `as_of` 2026-11-22) and
  `auxiliary-data/daily-confirmed-case.csv` (`as_of` 2026-11-29).
* Phylodynamic Rt thread (genomes to 5 October, not refreshed) —
  https://virological.org/t/reproduction-number-of-the-2026-bundibugyo-virus-disease-outbreak-over-time-phylodynamic-estimates-from-genomes-collected-up-to-5-october-2026/1051
* Spillover model, Lancet Infectious Diseases —
  https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext ;
  Fanelli, Parino et al., medRxiv v2, 2026-09-04.
* **Nothing new from Imperial/MRC GIDA, LSHTM or Institut Pasteur since 2026-11-01.**

### 10.5 Operational, security and cross-border

* Radio Moto, 2026-11-25, Butembo/Katwa strike resumption of service —
  https://www.radiomoto.net/2026/11/25/les-zones-de-sante-de-butembo-et-katwa-rassurent-sur-la-bonne-evolution-de-la-riposte-contre-ebola/
* MediaCongo, 2026-11-17, resumption of the *grève sèche* —
  https://www.mediacongo.net/article-actualite-169549_lutte_contre_ebola_reprise_de_la_greve_seche_des_prestataires_des_cte_et_services_pci_a_butembo_katwa_et_musienene.html
* Radio Okapi, 2026-11-20, Isiro CTE strike declared —
  https://www.radiookapi.net/2026/11/20/actualite/sante/riposte-contre-ebola-les-agents-disiro-annoncent-une-greve-pour-reclamer
* Radio Okapi, 2026-11-20, Mambasa health-centre closures —
  https://www.radiookapi.net/2026/11/20/actualite/sante/insecurite-et-ebola-entrainent-la-fermeture-de-plusieurs-structures
* Radio Okapi, 2026-11-24 (≥10 dead, FARDC–CRP) —
  https://www.radiookapi.net/2026/11/24/actualite/securite/ituri-au-moins-10-morts-dans-des-affrontements-entre-les-fardc-et-la ;
  2026-11-27 (FARDC retake Iga-Barrière, Lopa, Lindji)
  https://radiookapi.net/2026/11/27/actualite/securite/ituri-les-fardc-reprennent-le-controle-plusieurs-localites-0 ;
  2026-11-29 (precarious lull at Jina)
  https://www.radiookapi.net/2026/11/29/actualite/securite/ituri-une-accalmie-precaire-observee-jina-apres-des-affrontements
* Radio Okapi, 2026-11-28, Bafwasende restart being prepared —
  https://www.radiookapi.net/2026/11/28/actualite/sante/ebola-bafwasende-les-autorites-preparent-la-reprise-des-activites-de
* WHO team withdrawn from Mongbwalu, 2026-11-25/26 —
  https://www.local10.com/news/world/2026/11/25/fighting-in-eastern-congo-forces-ebola-workers-to-evacuate-threatening-outbreak-response/
* Ngongolio health centre vandalised, 2026-11-29/30 —
  https://www.radiomoto.net/2026/11/29/beni-la-societe-civile-de-mulekera-denonce-le-vandalisme-du-centre-de-sante-de-ngongolio/ ,
  https://actualite.cd/2026/11/30/beni-le-centre-de-sante-de-ngongolio-vandalise-sur-fond-de-rumeurs-liees-ebola
* Radio Okapi, 2026-11-30, FRN takes Luvungi (40 km from Uvira) —
  https://www.radiookapi.net/2026/11/30/actualite/securite/combats-au-kivu-le-frn-occupe-luvungi-les-fardc-et-les-wazalendo
* Uganda MoH screening lapses at Mpondwe, 2026-10-23 —
  https://nilepost.co.ug/health-2/380986/atwine-warns-border-officers-over-ebola-screening-lapses-at-mpondwe
* Uganda launches Africa's first mRNA Bundibugyo vaccine trial, 2026-11-27/28 —
  https://www.aljazeera.com/news/2026/11/28/uganda-starts-mrna-ebola-vaccine-trial-in-first-for-africa
* Kenya: JKIA passenger isolated and negative, 2026-11-30 —
  https://standardmedia.co.ke/health/health-science/article/2001563378/jkia-passenger-tests-negative-for-ebola-after-isolation

### 10.6 Explicitly not available at this cutoff

SitRep N°200; INSP weekly bulletin SE47; WHO DON631+; WHO AFRO External Situation Report 28;
any Africa CDC situational report with data after 17 November; any ECDC update after 26 November;
any CFA scenario-assessment update after 2 November; any epiforecasts horizon beyond seven days;
any hub ensemble for the week ending 26 December; any WHO readiness score refreshed since Q3 2026;
any publication of any kind about Rwanda, Burundi, CAR, Republic of the Congo, Tanzania, Zambia or
Angola between 1 November and 1 December 2026.
