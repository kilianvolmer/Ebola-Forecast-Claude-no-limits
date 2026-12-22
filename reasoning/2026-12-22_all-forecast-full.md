# BDBV 2026, DR Congo — forecast run of 2026-12-22

**Anchor: Saturday 19 December 2026 — 13,637 confirmed cases / 6,843 confirmed deaths.**
Week grid Sunday–Saturday (INSP's own epi-week convention). Anchor week (Sun 13 – Sat 19 Dec):
**427 confirmed cases, 245 confirmed deaths.**

| | |
|---|---|
| Forecast date | 2026-12-22 |
| Anchor date | 2026-12-19 |
| Current week ending (late reporting) | 2026-12-19 |
| Horizons +1 … +4 | 2026-12-26, 2027-01-02, 2027-01-09, 2027-01-16 (7/14/21/28 days) |
| Country | DRC |
| Neighbour set (9) | Uganda, South Sudan, Central African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola |

**Files written**

* `forecasts/all/numbers/2026-12-22_full.csv` — 16 rows
* `forecasts/all/turning_points/2026-12-22_full.csv` — 40 rows
* `forecasts/all/spread/2026-12-22_full.csv` — 80 rows
* `forecasts/all/underreporting/2026-12-22_full.csv` — 6 rows
* `forecasts/all/future_underreporting/2026-12-22_full.csv` — 18 rows (late reporting)

**Code** — every CSV value is produced by this code; no forecast number is typed anywhere.

```sh
python3 reasoning/code/run_2026_12_22.py        # build the five CSVs
python3 reasoning/code/validate_2026_12_22.py   # re-check every constraint
```

`reasoning/code/run_2026_12_22.py` holds the observed data and every named judgment
parameter with its dated evidence in the comment directly above it;
`reasoning/code/bdbv_model.py` (unchanged, shared across all runs) holds the simulation and
the five emitters.

---

## 0. Summary

The anchor week is **427 confirmed cases and 245 confirmed deaths** — cases down 5.5 %, deaths
down 7.9 % — and **every one of the previous run's nine candidate estimators missed high**, by
between 2.6 % and 22.0 %. The week contains a **documented reporting shock**: a response-pillar
strike in Nord-Kivu over more than three months of unpaid bonuses ran 15–17 December, and a
seven-point-of-control strike at Beni, Oicha and Mabalako has run **since 14 December and was
still running at the anchor**. The daily case series is a clean V — 67, 68, [46, 53, 48], 73, 71 —
contact follow-up fell from 82.0 % to a 73.5 % trough and recovered only to 78.9 %, and Nord-Kivu's
point-of-control report completeness fell to 60.9 %. This run therefore does **not** read 427 as a
clean 5.5 % decline: it prices a named, derived, one-off **catch-up of +3.0 % at +1 only**, deepens
the surveillance drag from 2.5 % to 3.2 %, and **cuts both reporting rates**, because all four
ascertainment indicators this file tracks reversed. Two structural things changed outside the data:
**both independent R_t consensuses fell to one** (epiforecasts 1.048 → 0.9914 with P(R_t>1) 0.60 →
0.48; the hub's five submissions 1.048 → 1.002 with median P(R_t>1) 0.78 → 0.52), largely resolving
the tension earlier runs could not; and the **hub's twelve-vintage revision triangle** replaced
inference with measurement in deliverable 5. The central path is deliberately a middle position:
**+1 median 434 cases and 250 deaths**, i.e. flat on the observed week, between the ~410 a pure
trend read gives and the ~470–500 a strike-suppression read gives.

---

## 1. Data and sources

### 1.1 The primary series — INSP daily situation reports

Every count in the anchor week is read from its own PDF with `pdftotext -layout`, each report
identified by the **data date printed inside the PDF**. Files are under
`https://insp.cd/wp-content/uploads/2026/12/`; upload timestamps are the `date_gmt` of the
WordPress media endpoint
`https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc`.

| data date | SitRep | published | uploaded (GMT) | cum cases | cum deaths | stated 24h | comm+CTE deaths | follow-up |
|---|---|---|---|---|---|---|---|---|
| Sat 12/12 | N°212 | 13/12 | 2026-12-13T21:12:04 | 13,210 | 6,598 | 52 | 14+9 | 82.0 % |
| Sun 13/12 | N°213 | 14/12 | 2026-12-15T09:52:06 | 13,278 | 6,635 | 67 | 29+7 | 79.0 % |
| Mon 14/12 | N°214 | 15/12 | 2026-12-16T06:09:41 | 13,346 | 6,678 | 68 | 26+17 | 74.4 % |
| Tue 15/12 | N°215 | 16/12 | 2026-12-17T08:06:01 | 13,392 | 6,710 | 46 | 19+13 | 74.4 % ← strike |
| Wed 16/12 | N°216 | 17/12 | 2026-12-18T15:31:51 | 13,445 | 6,741 | 53 | 20+11 | 74.4 % ← strike |
| Thu 17/12 | N°217 | 18/12 | 2026-12-18T15:35:23 | 13,493 | 6,767 | 48 | 14+12 | 73.5 % ← strike |
| Fri 18/12 | N°218 | 19/12 | 2026-12-20T04:59:29 | 13,566 | 6,800 | 73 | 22+11 | 77.8 % |
| **Sat 19/12** | **N°219** | **20/12** | **2026-12-21T13:07:51** | **13,637** | **6,843** | **71** | **28+15** | **78.9 %** |

File names: `SitRep_N212_12-12-2026_VF.pdf`, `SitRep_N213_13-12-2026_VF.pdf`,
`SitRep_N214_14-12-2026_VF.pdf`, `SitRep_N215_15-12-2026_VF.pdf`,
`SitRep_N216_16-12-2026_VF.pdf`, `SitRep_N217_17-12-2026.pdf` (no `_VF`),
`SitRep_N218_18-12-2026_VF.pdf`, `SitRep_N219_19-12-2026_VF.pdf`.

**What reconciles.** Six of seven case transitions equal the report's own stated 24h count
exactly (68, 46, 53, 48, 73, 71) and six of seven death transitions equal the stated
community+CTE split exactly. The seventh — **13 December** — is one higher on each.

**The residual is located exactly and it is a restatement, not an error.** Between N°212 and
N°213, Nord-Ubangi moved 10 cases / 1 death → 11 / 2 **while its own 24h columns both read zero**,
and Tableau 2 puts the whole move in **ZS Wapinda (6/1 → 7/2)**. It was never flagged in prose and
then held at 11/2 through 19 December. This run forecasts the **cumulative chain**, so the
restatement is inside the anchor week by construction: **427 and 245**, not 426 and 244.
(Both bases are carried in code and asserted.)

**Other checks that pass**, all asserted in `run_2026_12_22.py`:

* the eight-province Tableau 1 sums exactly to the national cumulative on **all eight days**;
* every zone column of Tableau 2 sums exactly to its printed province row in both bracketing
  reports, and the **zone name sets at 12 and 19 December are identical (79 rows)** — no new
  health zone, for a fourth consecutive week;
* the 493 unallocated Ituri deaths ("À ventiler") are frozen at 0 cases / 493 deaths on all eight
  days — a **forty-four-day freeze** — contributing exactly zero to the anchor week;
* N°217 was uploaded twice and the two files are md5-identical
  (`28e01e0f034f1a9635d125c69d6b0a84`) — a duplicate upload, not a correction.

**N°220 (data of 20 December) had not been published at this cutoff.** The media endpoint's newest
SitRep is N°219 and the newest post is its landing page (2026-12-21T13:14:10); direct probes for
N220/N221 filenames returned HTTP 404 on both the `insp.cd` and the `sante.gouv.cd` paths.

**The standing Ituri/Tshopo harmonisation warning disappeared without being resolved.** The bullet
*"Un travail sur l'harmonisation et la conciliation des données est en cours de réalisation entre
l'équipe du pilier Gestion des Données et les provinces de l'Ituri et de Tshopo"* appears in the
FAITS SAILLANTS of N°212–N°217 and is **absent from N°218 and N°219**, where its slot is taken by a
bullet about the arrival of the MoH/partner delegation. **Neither report says the meeting was held
or the data validated.** Ituri and Tshopo did not move retrospectively in the window — Tshopo is
pinned at 121/38 at every zone for all eight days, and every Ituri daily delta is exactly its
stated 24h count — so the restatement **has not happened yet**. It is treated as still pending,
with its timing now completely unsignposted, and the upper tail is left room for it
(`RATIO_MAX`, §6.3).

**Printing defects found and not used** (recorded so a reader can see they were looked for):
(a) N°219's Haut-Uélé laboratory paragraph prints "62 échantillons … 55 positifs", impossible on
its own denominator and contradicting Haut-Uélé's **zero** new confirmed cases that day — no
Haut-Uélé laboratory figure is taken from it; (b) the "Tableau 4" caption is missing from
N°214–N°219 and N°217 prints a duplicated "Tableau 2. Répa|Tableau 2. Répartition" fragment;
(c) **N°213's own EDS section flags that the provincial decks disagree with themselves** on
swab/EDS counts ("flux à vérifier"), for both Nord-Kivu and Ituri — so EDS pillar counts are used
qualitatively only and are never divided into the laboratory pillar's denominators;
(d) N°216's Bas-Uélé EDS prose and table disagree (1 alert vs 0); (e) N°218's Ituri vaccination
prints a **range**, "6 235–6 239 vaccinés"; (f) N°219 relabels Nord-Kivu's third positivity
stratum "suivis" rather than "décès", and the 20/59 figure is carried with that caveat.

**The publication cadence slipped, for the first time in this series.** Nothing was published on
17 December (N°216 and N°217 were both uploaded on 18 December) or on 20 December, and N°219 was
uploaded two days after its data date. This is the only observable evidence bearing on the holiday
parameter (§3.5).

### 1.2 Independent corroboration of the anchor

| source | published | data to | DRC figure | agrees? |
|---|---|---|---|---|
| **US CDC situation summary** <br> `https://www.cdc.gov/ebola/situation-summary/index.html` | **21 Dec 2026** | **19 Dec** | five-country total **13,668 / 6,847**, non-DRC block **31 / 4** (Uganda 20/2, Kenya 9/2, Nigeria 1/0, France 1/0) → DRC **13,637 / 6,843** | **exact** |
| **WHO DON636** <br> `https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636` | 18 Dec 2026 | 15 Dec | 13,392 / 6,710, CFR 50.1 %, 3,782 recovered, 1,135 in isolation | **exact on this chain** |
| **WHO news release** <br> `https://who.int/news/item/20-12-2026-who-chief-concludes-dr-congo-visit-with-urgent-appeal-for-peace-to-stop-ebola` | 20 Dec 2026 | 18 Dec | "As of 18 December, DRC had reported 13,566 confirmed Ebola cases and 6,800 deaths" | **exact on this chain** |
| **ECDC** <br> `https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17` | 17 Dec 2026 | 15/16 Dec | 13,392 / 6,710, identical province table | exact |
| **WHO AFRO External Sit. Rep. 30** <br> `https://iris.who.int/bitstreams/6ce445c7-f259-4196-b0d8-503bd9677e04/download` | posted 16 Dec | 6 Dec | 12,840 / 6,384; WHO week 49 = 474 cases / 302 deaths | level and direction only (WHO weeks ≠ this grid) |
| **WHO Continental Preparedness and Response Plan contribution** <br> `https://www.who.int/publications/m/item/who-s-contribution-to-the-updated-bundibugyo-virus-continental-preparedness-and-response-plan` | 18 Dec 2026 | 9 Dec | 13,037 / 6,495 | exact |

The sources differ **only by cutoff date**; there are no contradictions. The non-DRC block has been
**frozen at 31 cases and 4 deaths for two consecutive weeks**.

**Three of this file's usual weekly cross-checks are unavailable at once, and that is a loss worth
naming.** (i) The INSP CNC weekly deck is **still at SE47** (uploaded 2026-12-07T08:51:59, covering
22–28 November); SE48, SE49 and SE50 do not exist — verified against the media endpoint's full
series and by direct HEAD probes, all HTTP 404. (ii) **WHO AFRO Situation Report 31 does not
exist**; report 30 (data to 6 December) remains the newest. (iii) **Africa CDC has published no
December Epidemic Intelligence Weekly Report at all** — the archive stops at October 2026 and the
expected December URL returns HTTP 404. For three runs this file used Africa CDC's weekly report as
an independent contact-tracing and burial cross-check; that source is gone.

### 1.3 The weekly series (Sunday–Saturday, report-date basis)

```
w/e         cases deaths      w/e         cases deaths
2026-09-05    563    264      2026-11-07    453    220
2026-09-12    596    300      2026-11-14    456    245
2026-09-19    472    224      2026-11-21    445    242
2026-09-26    395    202      2026-11-28    497    246
2026-10-03    477    213 *    2026-12-05    440    276
2026-10-10    434    222 *    2026-12-12    452    266
2026-10-17    477    225      2026-12-19    427    245  <-- ANCHOR WEEK
2026-10-24    509    280
2026-10-31    503    262
```
`*` 3 October (N°142) was never published; the fortnight 26 Sep – 10 Oct is observed at both ends
and split using **INSP's own published SE40 weekly figure** (434/222), so the pair is observed
exactly and no window used below starts inside it.

**Friday-grid control.** The Saturday–Friday series extended by 13,566 − 13,158 = **408 cases**
and 6,800 − 6,575 = **225 deaths** (N°211 → N°218). It falls 490 → 408 on cases (−16.7 %) and
286 → 225 on deaths (−21.3 %) where the Sunday grid falls 5.5 % and 7.9 %. **Both grids now agree
on the sign**, where last week they disagreed sharply on magnitude. This run forecasts the Sunday
grid, because that is INSP's own convention and what is scored.

### 1.4 Geography — Nord-Kivu now out-adds Ituri by better than two to one

Province deltas 12 → 19 December, every one asserted against both the zone table and the national
total:

| province | cases | deaths | share of week |
|---|---|---|---|
| **Nord-Kivu** | **+287** | **+161** | **67.2 % / 65.7 %** |
| Ituri | +133 | +81 | 31.1 % / 33.1 % |
| Haut-Uélé | +6 | +2 | 1.4 % / 0.8 % |
| Nord-Ubangi | +1 | +1 | the Wapinda **restatement** |
| Tshopo, Sud-Kivu, Bas-Uélé, Sud-Ubangi | 0 | 0 | — |

* **Beni alone**: +113 cases / +75 deaths — 26.5 % of the national week, cumulative CFR 65.4 %
  (955/1,460). The IRC called it "the new epicentre" on 16 December.
* **Mutwanga — the Mpondwe/Kasindi border zone — went +25 → +45 (+80 %)**, with 26 deaths on
  45 cases. N°219 singles it out: Mutwanga supplied **9 of the day's 28 community deaths (32.1 %)**,
  the highest share of any zone. Oicha went +22 → +30.
* **The twelve Kasindi-corridor zones took 287 of 427 cases = 67.2 %, 41.0/day against 38.6, and
  all of Nord-Kivu's growth for a second week** — Biena, Goma, Kayna, Kibirizi, Alimbongo and
  Manguredjipa were all unchanged. **The corridor rose 6.3 % while the nation fell 5.5 %.**
* Border-facing counts, all computed from the same zone deltas so deliverables 1 and 3 cannot
  disagree: Uganda-facing Ituri (Aru/Ariwara/Aungba/Logo/Mahagi/Tchomia) **1**; Haut-Uélé
  (→ South Sudan) **6**, with Dungu and Gombari — the two zones physically on the border — at
  **zero for a third consecutive week**; Tshopo (→ Rep. of Congo) **0**; CAR-facing **1**, and that
  one is the restatement; Rwanda-facing Nord-Kivu **0**; Sud-Kivu (→ Burundi) **0**; the
  Butembo–Lubero–Kanyabayonga axis toward Rwanda **60**, down from 70.
* **69/178 health zones affected (38.8 %), unchanged on all eight days**, with health areas at
  249/3,104 (8.0 %) — a fourth consecutive week with no geographic extension.
* **The 42-day count cannot be refreshed.** N°212–N°216 print, verbatim and identically,
  "19 zones de santé ont atteint au moins 42 jours sans nouveau cas confirmé, tandis que 5 autres
  totalisent entre 22 et 42 jours" — frozen boilerplate, not a refreshed count — and **N°217–N°219
  drop the sentence entirely**, replacing it with a province countdown: Sud-Ubangi 88 days clear,
  Bas-Uélé 71 days, **Nord-Ubangi at day 38 of 42, clearing on or about 23 December, inside the
  +1 week.** So 19 is the last published figure, at 16 December, and is carried as a last-known
  value, never asserted for the anchor.

### 1.5 The surveillance pipeline — all four ascertainment indicators reversed

| indicator | w/e 5 Dec | w/e 12 Dec | **w/e 19 Dec** |
|---|---|---|---|
| Nord-Kivu new-sample positivity (anchor-day) | 0.194 | **0.067** | **0.140** (week mean 0.137) |
| post-mortem share of new cases | 0.391 | 0.347 | **0.370** |
| community share of deaths | 0.623 | 0.590 | **0.648** |
| contact follow-up (week mean) | 0.809 | 0.809 | **0.761** (trough 0.735) |

Nord-Kivu analysed **2,182 samples** across the week (against 1,792) and Ituri received 1,616.
Last run called the positivity collapse from 19.4 % to 6.7 % "the clearest single indicator of a
net catching up with its epidemic that this deliverable has ever had"; it was a one-week value and
it did not hold. **The lesson is recorded in code: this run uses the week mean as well as the
endpoint.** Ituri's death-sample positivity went from 1 in 69 bodies (1.4 %) on 12 December to
9 in 61 (14.8 %) on 19 December; Nord-Kivu's third stratum ran 16–34 % and ended at its week high.

The counter-reading is carried rather than netted: a rising positivity on a rising sample count is
**also** what you see if a strike removed low-yield routine sampling and left only high-yield
symptomatic referrals. That reading is consistent with the strike, and it is why §6 cuts the
reporting rates by 0.010–0.015 rather than 0.040.

**Two denominator caveats on the follow-up fall, both arguing it is smaller than 4.85 points:**
N°218 says Ituri's figure covers only 12 health zones, *"sans Bunia ni Rwampara"*, and N°219 says
14 zones, *"désormais avec Rwampara (92,1 %) mais toujours sans Bunia"*; and Tshopo's 590 → 330
fall on 19 December is explained in the report itself — *"264 contacts étant sortis du suivi au
terme des 21 jours"* — a completion, not a failure.

**The alert pipeline did not stop**: ~5,059 alerts verified a day, **up 5.7 %** on last week's
~4,800, of which 8.3–10.9 % became suspected cases. What fell was contact **follow-up** and
point-of-control completeness, not alert **verification** — this is the single strongest argument
against reading the whole week as a reporting failure.

### 1.6 The strike — the defining fact of the anchor week

Two separate stoppages, both over unpaid bonuses, both documented in INSP's own reports:

1. **A response-pillar strike in Nord-Kivu**, cited in N°215–N°217 (data 15–17 December) and
   **lifted on the evening of 17 December** — N°218: *"La grève des prestataires de la riposte a
   été levée dans la soirée du 17 décembre"*.
2. **A seven-point-of-control strike at Beni, Oicha and Mabalako**, *"depuis le 14 décembre en
   raison d'arriérés de primes de plus de 3 mois"*, recorded in N°219 — **still running at the
   anchor**. Nord-Kivu point-of-entry/control report completeness fell to **60.9 % (14/23)**.

WHO names it independently: DON636 (18 December) attributes Nord-Kivu's 66.0 % contact follow-up
to *"a strike by response workers"*.

**What it did to the daily series** — 67/68 | 46 53 48 | 73 71. Beni health zone's own follow-up
traces the same shape: 32 % on 17 December (2,059/6,465), 43 % on 18 December, 55 % on 19 December,
with 1,341 contacts lost to follow-up for more than 72 hours (down from 2,293). Excluding Beni,
Nord-Kivu reached 86.3 %.

**Two independent estimates of the deficit, both computed in code:**

```
(a) day-shape:    3 × (68.0 − 49.0) − 2 × (72.0 − 68.0) = 49 cases  (11.5 % of the week)
(b) elasticity:   427 × 0.5 × (1 − 76.06/80.91)         = 12.8 cases ( 3.0 % of the week)
```

The elasticity of 0.5 is the midpoint of the range implied by WHO RRA v5's finding that only
8–16 % of new confirmed cases are identified among followed contacts. **The two disagree by a
factor of four, and that disagreement is why `STRIKE_CATCHUP` is set at the low end** (§3.4).

**The Sunday effect, re-measured a fourth time**: 0.903, 0.735, 1.136, 1.136 → mean **0.978**.
There is still no measurable Sunday effect on this series. (The w/e 12 Dec figure is recomputed
here on the same rest-of-week basis as the others, where the previous run used a slightly different
denominator and printed 1.330; the correction is noted rather than hidden.)

### 1.7 The operational picture

**Worse on every axis this file measures:**

* **Attacks on health care went 119 (9 Dec) → 125 (17 Dec) → 138 (20 Dec)** — nineteen in eleven
  days, against 119 in the preceding seven months. Seven health workers killed, 42 injured.
  (WHO news release, 20 December; WHO DON636, 18 December; WHO CPRP, 18 December.)
* **The Cantine-Aloya attacks killed 94 people and displaced 34,000, including five confirmed
  patients and more than 1,000 high-risk contacts who were not relocated** (WHO AFRO SR30). A
  further 74,000 displaced in Nord-Kivu and 40,000 in Ituri; **WHO evacuated or repositioned
  31 staff cut off from seven Ituri health zones**; the control points Avakubi, Iga-Barrière and
  Butuhe are closed or intermittently closed.
* In Haut-Uélé's **Rungu** zone only 32 of 131 contacts (24.4 %) were seen on 19 December,
  **97 having fled armed exactions**; Boma Mangbetu transmitted no follow-up data at all.
* **Tshopo's safe-burial pillar took zero swabs on 19 December** from 54 alerts (62 with
  carry-over) *"en raison de l'inaccessibilité des corps et du refus des familles"*, with 14
  failures and 48 deferrals. **Nord-Kivu carried 101 deferred burials**; Ituri completed 57 of 73
  with 9 swab failures.
* Only **49.1 %** of investigated suspected cases were isolated and transferred within 24 hours
  (WHO AFRO SR30, week 49), which AFRO calls "the main weakness of the alert-management cascade";
  and on 19 December only **356 of 447 validated suspects (79.6 %) were investigated at all**.
* MSF, 19 December: accusations against health workers at **Wamba** are impeding the response.
  `https://actualite.cd/2026/12/19/ebola-en-rdc-wamba-les-accusations-contre-les-soignants-compliquent-la-riposte-sanitaire`

**Better on two axes this file does not measure, both slow-acting:**

* **The IMF Board approved about US$755 million on 18 December** (368.1m SDR under the ECF and
  199.9m SDR under the RSF, with access increases of 266.5m and 133.25m SDR), explicitly linked to
  the epidemic. The binding constraint on the strike is unpaid bonuses, so this is the right
  instrument — but money approved on 18 December does not reach a point-of-control worker inside
  the +1 week.
  `https://actualite.cd/2026/12/19/rdc-le-fmi-approuve-de-nouveaux-financements-de-plus-de-700-millions-usd-pour-soutenir`
* **President Tshisekedi instructed the Defence Minister to secure response teams** at the 105th
  Council of Ministers, 18 December.
  `https://actualite.cd/2026/12/21/ebola-en-rdc-felix-tshisekedi-donne-des-instructions-fermes-au-ministre-de-la-defense`
* **TUMAINI ring vaccination launched at Beni on 19 December** — the anchor day — with the INSP and
  INRB directors-general, the WHO Director-General and the Africa CDC deputy director-general
  present; a fifth Ituri site opened at Rwampara on 20 December. Nord-Kivu's doses received went
  10,500 → 14,500 between 17 and 18 December, ending a compassionate-use stock-out (stock 157 →
  4,044).
* **Nord-Ubangi reaches 42 days on or about 23 December**, inside the +1 week, which would make
  five provinces cleared. WHO restated on 18 and 20 December that transmission is **interrupted in
  the four provinces without armed conflict and continues in the four with it**.

### 1.8 The two external models

**epiforecasts `BVDOutbreakSize`, release `results-3628`, published 15 December 2026, data cut
12 December 2026.** No newer release exists (`latest` resolves to results-3628). Its
laboratory-confirmed count at the cut is 13,210 — exactly this file's 12 December anchor. Seven
days stale, against eleven last run.

| quantity | value |
|---|---|
| **R_T** | **0.9914** (90 % 0.7032–1.3849; 30 % 0.9205–1.0695) |
| **P(R_t > 1)** | **0.4795** (published, not derived) |
| structural CFR | 0.5121 (90 % 0.4019–0.6270) |
| generation-interval mean | 90 % range 12.87–16.08 d; **no median published** → 90 % midpoint 14.475 used and labelled |
| delay-corrected confirmed CFR | 48.3 % (90 % 45.4–51.2 %) |
| cumulative infections | 28,054 (90 % 19,562–40,869), "about 1.5–3.1×" the 13,210 confirmed |

**Last run the same model read R_T = 1.0484 with P(R_t>1) = 0.6005. It has moved from above one to
below it.**

**Its grid now coincides with this run's, so the week shift earlier runs applied is retired.**
Its `made_date` is Saturday 12 December with horizons +7/+14/+21/+28 days — target weeks ending
Saturday 19 and 26 December and 2 and 9 January. Its published values are **cumulative since the
cut-off**; the weekly increments below are obtained by differencing consecutive horizons draw by
draw over its 400 archived draws, which is a derivation and is labelled as one. Its own site
publishes only the first week (565 cases, 90 % 407–771; 265 deaths, 90 % 205–332), and those
published figures are what §2 scores.

```
weekly increments   w/e 19 Dec  26 Dec   2 Jan   9 Jan
  confirmed cases       565.0   555.5   580.0   592.5
  confirmed deaths      264.0   264.5   262.0   266.5
```

**Its province split is right again and is the part this file trusts.** At the 12 December cut:
Nord-Kivu R_t **1.0518** (P(R>1) 0.593), 1-week 345 cases; Ituri 0.8715 (0.257), 192; Haut-Uélé
0.7802 (0.212), 14; Tshopo 0.7135 (0.094), 2; Bas-Uélé 0.6524 (0.101), 0; Sud-Kivu 0.7567 (0.225),
0. **Observed**: Nord-Kivu 287 against 345 and Ituri 133 against 192 — both 17–31 % high, but the
ratio it predicted (1.80) came in at **2.16**, i.e. the concentration it called is happening
*faster* than it said. **Its only above-one province is Nord-Kivu, which is the one facing Uganda**,
and deliverable 3 uses exactly that. Its province relative ascertainment — Ituri 0.977,
**Nord-Kivu 0.830**, Haut-Uélé 1.015, Tshopo 1.120 — is used in deliverable 4.

**The BDBV Modeling Hub** (`https://github.com/InsightNet-US/BDBV-Modeling-Hub`, hubverse; Insight
Net + the Kinshasa School of Public Health + INSP). Round **2026-12-19 is closed** (submission
window 13–15 December), with **15 model submissions from 11 teams**; target-data vintage
`as_of 2026-12-20`. Targets are `wk inc confirmed cases` **by symptom-onset week** (Sunday–Saturday,
this run's grid exactly) and `wk R_t`. **There is no deaths target and no cumulative target** —
re-verified against `hub-config/tasks.json`.

> **A correction this run makes to its own predecessors.** The hub publishes **no official
> ensemble**: `model-output/` contains only `BDBVHub-baseline`, the hub's own reference model, and
> no `*-ensemble` directory; the Reich Lab dashboard was retired on 24 October 2026 and its
> replacement renders no values. Previous runs called their figure "the hub ensemble". It never was
> one. The figure used here is an **equal-weight pooling of all 1,500 submitted national sample
> trajectories**, computed for this run and named as such.

```
pooled onset-week medians   w/e 19 Dec  26 Dec   2 Jan   9 Jan
                                 473     472     469     466
90 % (q05–q95)              290–726 262–754 240–797 215–819
```

**The hub is flat at ~470 by onset across all four weeks, and it revised itself down hard**: the
same crowd gave 510 for the week ending 19 December in the previous round and now gives 473 for it.
The spread of the fifteen model medians at the first horizon is 372 (CEPH-Rtrend) to 568
(NAU-EpiPathsty). **The hub still does not reach +4** — no model submits a target end date of
16 January (verified: zero rows), so the +4 path is this file's own extrapolation.

**The hub's own R_t**, round 2026-12-19, week ending 19 December — only five of the fifteen models
submit it, all as quantile ladders. **No model publishes P(R_t>1)**; the values below are derived
by linear interpolation of each ladder at 1.0 and are labelled as derived.

| model | median R_t | P(R_t>1) (derived) |
|---|---|---|
| ACCIDDA-insightcast | 0.9938 | 0.469 |
| CEPH-Rtrend_BDBV | 0.8760 | 0.171 |
| KIMIA-renewal | 1.0020 | 0.517 |
| MOBS-GLEAM_BDBV | 1.0740 | 0.826 |
| seabbs-renewal | 1.1107 | 0.787 |

**Median R_t 1.0020, median P(R_t>1) 0.517.** Last run the same five teams gave 1.048 with median
P(R_t>1) 0.78 and four of five above one. **Both independent R_t consensuses have moved to one.**
The tension earlier runs could not resolve — a reported series falling against an R_t consensus
above one — has largely closed, **and it closed from the model side, not the data side.**

### 1.9 Two historical anchors this series had wrong, corrected here

**(i) A BDBV-specific CFR and ascertainment benchmark now exists.** de Padua & Akhmetzhanov,
"Transmission dynamics and case fatality of Bundibugyo virus disease, Uganda, 2007", *Emerging
Infectious Diseases* 32(10), online **16 September 2026**, DOI 10.3201/eid3210.261175
(`https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article`). **Adjusted CFR 31.4 % (95 % CrI
21.8–42.8) pre-intervention and 25.1 % (16.3–34.6) post-intervention**, against a crude 34 %
(39/116). It also estimates **under-ascertainment of about 15 % (95 % CrI 2.7–31.7 %)**, with a
serosurvey cross-check that **21 % of symptomatic infections went unrecorded** — a reporting rate
near 0.79–0.85 in the only previous BDBV outbreak of any size.

**(ii) The "1.2–1.5× underreporting" prior earlier runs carried for 2018–2020 Nord-Kivu does not
survive checking.** What exists is: **EWARS sensitivity 84.6 % (95 % CI 84.1–85.1)** against the
suspected-case definition, i.e. about 1.18× (Keita et al., *Emerg Infect Dis* 27(12):2988–2998,
December 2021, DOI 10.3201/eid2712.210290) — and the zone-level figures are the striking part,
**Beni 94.8 %, Oicha 64.3 %, Mutwanga 54.9 %, all three of which are active hotspots again now**;
and a Bayesian reconstruction whose posterior outbreak size, 3,481.4 (95 % CrI 2,877–4,156), equals
the 3,481 reported — **a fitted multiplier of 1.00** (Vossler et al., *Sci Rep* 12:5534, 1 April
2022, DOI 10.1038/s41598-022-09564-4), which also found that about **one third of fatalities were
not identified until death**. Nothing in the 2018–2020 literature supports 1.5×.

**(iii) A third, smaller correction.** The medRxiv gravity-kernel preprint of 30 November (Tamuzi &
Luyindula, 2026.11.27.26369138) contains **no** underreporting or ascertainment estimate. The
previous run quoted its hindcast as having "under-predicted the observed plateau by 30–57 %"; that
is model performance, not an ascertainment statement, and it is not reused. Its plateau band of
440–510 cases/week **no longer contains the observed week (427)**.

### 1.10 The one care-seeking survey that exists

IRC, 16 December 2026: **approximately 45 % of surveyed households delay or avoid care out of
fear**, and Beni is described as the new epicentre.
`https://reliefweb.int/report/democratic-republic-congo/drc-fastest-growing-ebola-outbreak-record-spreads-nearly-45-irc-surveyed-households-delay-or-avoid-care-out-fear`

---

## 2. How the previous forecasts scored

Four published forecasts become scoreable at this cutoff, at four different horizons.

| run | horizon | week ending | cases fc → obs (ratio) | deaths fc → obs (ratio) |
|---|---|---|---|---|
| 2026-12-15 | +1 | 2026-12-19 | 452 → 427 (**0.945**) | 262 → 245 (**0.935**) |
| 2026-12-08 | +2 | 2026-12-19 | 454 → 427 (0.941) | 265 → 245 (0.925) |
| 2026-12-01 | +3 | 2026-12-19 | 462 → 427 (0.924) | 231 → 245 (1.061) |
| 2026-11-24 | +4 (Friday grid) | 2026-12-18 | 414 → 408 (**0.986**) | 222 → 225 (**1.014**) |

The 2026-12-15 run's **+1 cumulative case median was 13,662 against an observed 13,637 — 25 cases
in 13,637 (0.18 %)** — and its +1 cumulative death median 6,860 against 6,843 (0.25 %). The
cumulative level is right to a fifth of a per cent even where the weekly increment is 6 % high; that
is the usual pattern and is worth stating plainly. The 2026-11-24 run's **+4 is the best this series
has produced on both metrics at once: six cases in 408 and three deaths in 225, at twenty-eight
days** — and it is the same run whose +3 was the worst of the previous cutoff, a grid effect in both
directions. The four windows overlap heavily and are not four independent observations.

**All nine of the previous run's candidates missed high:**

```
trend8        438.4   obs/cand 0.974   BEST
trend4        449.5            0.950
flat          452.0            0.945
trend6        456.5            0.935
level4        458.5            0.931
level3        463.0            0.922
continuation  464.3            0.920
hub           496.8            0.860
published     547.8            0.779   WORST
```

When every candidate in a nine-member blend misses the same way, there are only two explanations:
the level genuinely stepped down, or something suppressed the reported count. **This run says it
was both, and §3 splits the difference explicitly rather than choosing.**

**External models.** epiforecasts forecast ~565 cases (90 % 407–771) and ~265 deaths (90 % 205–332)
for the week ending 19 December; observed 427 and 245 — **ratio 0.756 on cases, 32 % high, its
third consecutive overshoot and the worst of the three** (427 sits just inside its 90 % lower bound
of 407). The hub's previous-round figure converted to 496.8 on a report basis against 427 — 16.3 %
high, after 12.5 % the week before.

**Calibration.** Twenty-one scored +1 case pairs: geometric mean **0.9847**, log-sd **0.1689**,
against a model-implied 0.2039 at last run's TAU_DRIFT of 0.150 — the model is **21 % wider** than
the empirical spread. Five +1 death pairs: 1.000, 1.068, 1.140, 1.015, **0.935** — geometric mean
1.029, **now straddling one**, which is what a corrected parameter looks like.

**What this run changes as a result**, stated once and implemented in §3–§7:

1. `published` (epiforecasts) **0.08 → 0.05**, the largest weight cut this deliverable has made.
2. `trend4` 0.07 → 0.06 — for a forward-looking reason, not its score (§3.2).
3. `flat` 0.20 → 0.21, `level4` **0.14 → 0.16**, `trend6` 0.11 → 0.12, `trend8` 0.12 → 0.13,
   `continuation` 0.04 → 0.03; `hub` and `level3` held.
4. `SHADE_SURVEILLANCE` **0.975 → 0.968**.
5. A new, one-off, +1-only **`STRIKE_CATCHUP` = 1.030**, derived rather than chosen.
6. `TAU_DRIFT` 0.150 → **0.145** (a half step).
7. `HOLIDAY_SHADE` tilt **halved** and its spread **widened**, both on a search that came back
   empty in both directions.
8. `EXPOSURE_ELASTICITY` 0.65 → **0.60**; six of nine spillover hazards trimmed, Uganda raised.
9. Reporting rates **cut** on both metrics, reversing last run's raise.
10. Deliverable 5's leading estimator replaced by a **chain ladder on a twelve-vintage triangle**.

---

## 3. Deliverable 1 — Numbers

`forecasts/all/numbers/2026-12-22_full.csv` — 16 rows (2 metrics × 2 types × 4 horizons).

### 3.1 The generative model

One Monte-Carlo simulation of **200,000 joint paths** (`SEED = 20261222`) drives Numbers, Turning
points and Spillover, so the three cannot disagree. Per path:

```
d       ~ Normal(MU_DRIFT, TAU_DRIFT)                      # persistent drift
g_k      = G_LONG + (d − G_LONG) · PHI^(k−1)               # mean weekly log step
level_k  = level_{k−1} · exp(g_k + Normal(0, SIGMA_LEVEL))  # latent level
s_k      = HOLIDAY_SHADE[k] · exp(Normal(0, HOLIDAY_SHADE_SD[k]))   # REPORTED only
lat_k    = level_k · s_k
C_k     ~ NegBin(mean = lat_k, size = NB_SIZE_CASES)

ratio   ~ clip(RATIO_0 · exp(Normal(0, RATIO_SD)), RATIO_MIN, RATIO_MAX)
base_k   = LAG_W · lat_{k−1} + (1 − LAG_W) · lat_k          # lat_0 ≡ anchor week
D_k     ~ NegBin(mean = ratio · exp(Normal(0, RATIO_WEEK_SD)) · base_k,
                 size = NB_SIZE_DEATHS)
```

`new` at horizon *h* is the quantiles of `C_h` (resp. `D_h`); `cumulative` is the quantiles of
`anchor + Σ_{k≤h} C_k`. **Both come from the same joint distribution**, so cumulative = anchor +
Σ new on every path, quantiles do not add, and at +1 each cumulative quantile equals anchor + the
+1 `new` quantile exactly (checked by the validator).

### 3.2 The +1 central path — a nine-candidate log-blend

| candidate | value | weight | what it is |
|---|---|---|---|
| flat | 427.0 | **0.21** | the anchor week repeats |
| continuation | 403.4 | 0.03 | 427 × (427/452), momentum |
| level4 | 454.00 | **0.16** | four-week mean (497, 440, 452, 427) |
| level3 | 439.67 | 0.11 | three-week mean |
| trend4 | 407.2 | 0.06 | 4-week log-linear fit, one step out |
| trend6 | 434.4 | 0.12 | 6-week fit |
| trend8 | 431.0 | **0.13** | 8-week fit |
| published | 555.5 | 0.05 | epiforecasts results-3628, its own w/e 26 Dec increment |
| hub | 456.1 | 0.13 | pooled hub 472 ÷ onset-to-report 1.0348 |

```
blend = exp(Σ w_i · log v_i) = 441.5
PLUS1_CENTRAL = 441.5 × SHADE_SURVEILLANCE (0.968) × SHADE_CONTROL_MEASURES (1.000) = 427.4
MU_DRIFT      = log(427.4 / 427) = +0.00095        # the PERSISTENT part only
```

**Weight reasoning.**

* **`published` 0.08 → 0.05** — worst of the nine by a wide margin for a **third** consecutive
  week and the margin is widening (+13.0 %, +23.4 %, +22.0 % against the blend; its own published
  one-week forecast missed its own week by +13 % then +32 %). Not cut further, for three reasons
  that all got *stronger*: its build is now seven days stale rather than eleven; **its R_T crossed
  below one**, so it is no longer the direction outlier; and **its province split was right again**,
  with the single above-one province being the one facing Uganda. A model wrong about the level and
  right about the structure earns a small weight, not none.
* **`trend4` 0.07 → 0.06 for a forward-looking reason, not its score** — it was *second best* this
  week. But its value swung 449.5 → 407.2 in one step, because the 497 of w/e 28 November rolled
  into the window at the same time as the strike-suppressed 427 arrived at the end. A four-point
  fit with a documented reporting shock on its last point is reading an artefact as a trend.
* **`flat` 0.20 → 0.21 and `level4` 0.14 → 0.16** — these two carry the run's central reading
  between them: flat says the new level is 427, level4 says the level is 454 and 427 was a dip.
  **The strike makes level reversion more credible than it was**, which is why level4 takes the
  largest single raise.
* **`trend6` 0.11 → 0.12, `trend8` 0.12 → 0.13** — trend8 best of the nine for a second week, and
  both are long enough that one strike week moves them by about a point of weekly growth, not four.
* **`continuation` 0.04 → 0.03** — seventh of nine, and its value of 403.4 now *extrapolates the
  strike*, which is exactly the error this run is trying not to make.
* **`hub` 0.13 held** — a judgment with two sides. Against: second-worst of the nine (−14.0 %)
  after third-worst (−12.5 %), a repeated high bias. For: the round is closed with 15 models from
  11 teams, its grid matches exactly, it **revised itself down 510 → 473 for the very week it had
  forecast**, and its onset-to-report conversion rose again (1.0266 → 1.0348), so its candidate
  falls 496.8 → 456.1 without any change of weight. **A source that corrects itself is not the same
  as a source that was right**, so it is held rather than raised.

### 3.3 `SHADE_SURVEILLANCE` = 0.968 (was 0.975)

**The size is disciplined by a measurement rather than by the mood of §1.7.** The previous run's
unshaded blend was 465.6 and the observed week was 427, so the **realised** drag was 8.3 % against
the 2.5 % assumed. That gap is not all environment: removing the strike's recoverable part
(13–49 cases) puts the counterfactual week at 440–476 and the realised environmental drag at
**5.5 % to −2.2 %**. 3.2 % is inside that range.

Justification for deepening: attacks 119 → 138 in eleven days; follow-up down 4.85 points with a
73.5 % trough; Tshopo's burial pillar taking zero swabs on the anchor day and Nord-Kivu carrying
101 deferred burials; only 49.1 % of investigated suspects isolated within 24 h and only 79.6 % of
validated suspects investigated at all; the point-of-control strike still running with completeness
at 60.9 %.

What holds it back from 0.95: the alert pipeline did **not** stop (~5,059/day, up 5.7 %); no new
health zone for a fourth week; the response-pillar strike *was* lifted on 17 December and the daily
series recovered immediately; the IMF approved ~US$755m on 18 December against the exact
constraint; Nord-Kivu's vaccine stock went 157 → 4,044 doses.

### 3.4 `STRIKE_CATCHUP` = 1.030 — new, one-off, +1 only, derived

```python
STRIKE_CATCHUP = 1.0 + STRIKE_DEFICIT_ELASTICITY / WK_CASES   # 1 + 12.81/427 = 1.0300
```

It multiplies the **reported** count at +1 and nothing else — it is deliberately **not** in
`MU_DRIFT`, so it does not compound through `PHI` into +2, +3 and +4. **A backlog arrives once.**

**Why the low of the two estimates (3.0 %, not 11.5 %):**

(a) the point-of-control strike is **still running at the anchor**, so the +1 week inherits
continuing suppression and not only catch-up; (b) part of the deficit is **permanent loss, not
deferral** — a contact not visited during a stoppage is partly a case that will never be confirmed —
and that part belongs in deliverable 4, where §6 cuts both reporting rates; (c) **the 73 and 71 of
18–19 December may themselves be the catch-up**, two days is a thin basis, and the lag-1
autocorrelation of weekly log growth is −0.60 over the last eight steps, i.e. high prints are
routinely followed by low ones.

**The day-shape alternative is not discarded — it is carried in the upper tail.** At the published
+1 spread an 11.5 % catch-up week (~490) sits near the 68th percentile, well inside the interval.
This is the least-precedented parameter in this file and is named as such: no previous run has had
a documented strike inside its anchor week.

### 3.5 `HOLIDAY_SHADE` — tilt halved, spread widened

```
base = [0.990, 0.990, 0.997, 1.000]      sd = [0.035, 0.035, 0.035, 0.025]
+1  20–26 Dec   Christmas Day, Fri 25 Dec
+2  27 Dec–2 Jan New Year's Day, Fri 1 Jan
+3  3–9 Jan     Martyrs of Independence Day, Mon 4 Jan
+4  10–16 Jan   no public holiday
passed to the model as [0.990×1.0300, 0.990, 0.997, 1.000] = [1.0197, 0.990, 0.997, 1.000]
```

One public holiday on a working day at 0.93 of a normal day costs (1 − 0.93)/7 = 1.0 % of a week.
The previous run assumed 0.85 and therefore 2.0 %. **The assumption is weakened because the
evidence went against it**: all fourteen December SitReps were searched for *Noël, fêtes, férié,
martyrs, 1er janvier, 4 janvier, congé* — **zero hits**; WHO AFRO's situation report likewise has
no hit for Christmas, holiday, New Year or festive; and in the 2018–2020 Nord-Kivu outbreak the
DRC Ministry of Health's daily bulletins and WHO's updates **ran straight through the holidays**
(a WHO DON of 28 December 2018 covering 5–26 December, its successor covering 27 December –
2 January, and a UK HPR of 4 January 2019 citing a MoH daily update dated 28 December 2018). The
documented late-December disruption in 2018 was **election-related unrest around the 30 December
poll**, not the holidays, and there is no 2026 election analogue. The four-observation Sunday
effect says the same: ~0.98.

**The spread going 0.030 → 0.035 is the substantive move.** No source states whether INSP will
slow, and this run has its first observable cadence degradation (§1.1). A publication system
already two days behind entering a holiday fortnight has a wide, **two-sided** uncertainty — and
the two sides genuinely differ in sign, because a report *written late* can be *more* complete for
its data date, not less.

The shade multiplies the reported count only; the latent level is untouched, so a holiday dip does
not compound into later weeks.

### 3.6 The remaining parameters

| parameter | value | change | basis |
|---|---|---|---|
| `G_LONG` | −0.012 | **held** (3rd run) | see below |
| `PHI` | 0.40 | held (3rd run) | see below |
| `TAU_DRIFT` | **0.145** | 0.150 → 0.145 | calibration, half step |
| `SIGMA_LEVEL` | 0.100 | held (14 runs) | transitory level shock |
| `NB_SIZE_CASES` | 110 | held | width taken in TAU_DRIFT instead |
| `LAG_W` | 0.45 | held (14 runs) | deaths lag cases ~half a week |
| `RATIO_0` | **0.5802** | derived | §3.7 |
| `RATIO_SD`, `RATIO_WEEK_SD` | 0.070, 0.070 | held (4th run) | empirical log-sd 0.0918 |
| `RATIO_MIN`, `RATIO_MAX` | 0.30, 0.75 | held | restatement headroom |
| `NB_SIZE_DEATHS` | 125 | held | |

**`G_LONG` held at −0.012, and this week the hold is better evidenced than it has ever been.**
The three independent descriptions of the underlying rate now agree:

```
sixteen-week log-linear slope        −1.01 %/wk   (every case window negative)
epiforecasts R_T 0.9914, GI 14.475 d −0.42 %/wk
hub median R_t 1.0020                +0.10 %/wk
```

A month ago these three said −0.9 %, +2.3 % and +2.3 %. **G_LONG at −1.2 % sits just below the
bottom of the current range**, which is where a long-run parameter should sit when the structural
facts — nineteen zones past 42 days at the last publication, no new zone in four weeks, five
provinces cleared or clearing, transmission stopped in the four peaceful provinces — all point the
same way. It is **not** cut further negative because **Nord-Kivu is still above one (R_t 1.0518,
P(R>1) 0.593) and is now two thirds of the epidemic**, because Mutwanga went +25 → +45 and Oicha
+22 → +30, and because the environment deteriorated sharply.

**`PHI` held at 0.40.** Its empirical analogue, the lag-1 autocorrelation of weekly log growth, is
now cases −0.286 (all 15 steps) and **−0.602** (last 8), deaths −0.130 and −0.122. The case
measurement has gone further negative again and is deliberately not followed: fifteen overlapping
steps on a series with three documented reporting shocks is not enough to build deterministic
alternation into a published mean. **It is worth saying plainly what a negative PHI would do this
week — it would forecast a rebound after the low week, i.e. push the +1 up, in the same direction
as `STRIKE_CATCHUP`. The run takes that effect once, through the explicitly evidenced parameter,
and not twice.** With PHI = 0.40 the mean weekly log steps are **+0.0010, −0.0068, −0.0099,
−0.0112**, converging on G_LONG.

**`TAU_DRIFT` 0.150 → 0.145, a half step** where last run took a full one. The model is 21 % wider
than the empirical spread at 0.150 and 19 % wider at 0.145. Only half a step because (a) the
twenty-one pairs overlap, so the effective sample is well below twenty-one; (b) **the +1…+4 window
contains an unresolved, unsignposted Ituri/Tshopo harmonisation, an ongoing strike of unknown
duration, and two public holidays** — a +1 calibration record cannot see any of the three; (c) this
series has three documented reporting shocks. The empirical log-sd itself fell (0.1730 → 0.1689)
only because the newest pair is 0.945, near the centre, and a parameter is not narrowed to chase
one central observation.

### 3.7 Deaths — `RATIO_0` is derived, not chosen

The same nine candidates at the same weights, run on the death series:

| candidate | value | | candidate | value |
|---|---|---|---|---|
| flat | 245.0 | | trend6 | 263.3 |
| continuation | 225.7 | | trend8 | 261.4 |
| level4 | 258.25 | | published | 264.5 |
| level3 | 262.33 | | hub (derived) | 456.1 × 0.5688 = 259.4 |
| trend4 | 254.8 | | | |

```
death_blend = exp(Σ w_i log v_i) × SHADE_SURVEILLANCE               = 247.9
base_1      = LAG_W·427 + (1−LAG_W)·PLUS1_CENTRAL                   = 427.2
RATIO_0     = round(247.9 / 427.2, 4)                               = 0.5802
```

The hub forecasts **no** deaths target, so its death candidate is its case candidate carried
through the observed four-week ratio of totals (1,033/1,816 = 0.5688) — a derived value, labelled.

**The stability is the finding.** (a) The anchor week's own reported ratio fell again, 0.5885 →
0.5738, a third consecutive fall from the 0.6273 peak; it is now **1.13 sd** above the sixteen-week
geometric mean of 0.5173 (log-sd 0.0918), against 1.50 sd last week and 2.45 sd two weeks ago — the
outlier is closing. (b) The **composition** kept moving the same way and pushes the other way:
Nord-Kivu (cumulative CFR 57.2 %) went 59.7 % → 67.2 % of weekly cases while Ituri (47.8 %) shrank,
so a pure composition effect would **raise** the ratio. (c) So the fall is again within-province —
but this week there is a counter-fact that did not exist before, and it is why RATIO_0 does *not*
follow the ratio down: **the post-mortem share of cases rose (34.7 % → 37.0 %) and the community
share of deaths rose sharply (59.0 % → 64.8 %)**. More of the week's deaths were found in the
community, which is the mechanism that *inflates* the reported ratio, and it points up while the
ratio itself points down. The two cancel and the derivation lands flat.

epiforecasts' own four-week death/case path on its weekly increments (0.467, 0.476, 0.452, 0.450)
sits well below 0.580; the disagreement is disclosed rather than split, because its denominator is
a case path 30 % above the observed one.

### 3.8 The published numbers

| metric | type | +1 (26 Dec) | +2 (2 Jan) | +3 (9 Jan) | +4 (16 Jan) |
|---|---|---|---|---|---|
| cases | new, median | **434** | 418 | 417 | 414 |
| cases | new, 90 % | 306–610 | 266–652 | 251–689 | 240–707 |
| cases | cumulative, median | **14,071** | 14,492 | 14,913 | 15,331 |
| deaths | new, median | **250** | 248 | 243 | 241 |
| deaths | new, 90 % | 186–335 | 161–376 | 146–397 | 139–413 |
| deaths | cumulative, median | **7,093** | 7,343 | 7,588 | 7,831 |

**How interval width changes across horizons, and why.** At +1 the 90 % case interval spans
306–610, a ratio of 1.99; at +4 it spans 240–707, a ratio of 2.95. The widening is driven by three
terms that compound differently:

* `TAU_DRIFT` (0.145) is a **persistent** drift error — it enters the level once and is then
  carried by every subsequent week, so its contribution to the log-variance of the cumulative
  *path* grows roughly as *h*²;
* `SIGMA_LEVEL` (0.100) is a **random walk** on the level, contributing variance ∝ *h*;
* `NB_SIZE_CASES` (110) is **i.i.d. counting noise**, contributing a constant per-week variance
  that does **not** accumulate in the weekly `new` figures.

The implied +1 log-sd is √(1/110 + 0.100² + 0.145²) = **0.2003**; by +4 the drift and random-walk
terms have grown to roughly 0.30. The `new` intervals widen more slowly than the *cumulative* ones
in relative terms precisely because the counting noise partly averages out in a sum, while the
drift error does not. The `HOLIDAY_SHADE_SD` of 0.035 adds a further ~3.5 % of width at +1…+3 and
2.5 % at +4, and is the only term that does **not** grow with horizon.

**Cumulative quantiles are ≥ the anchor and non-decreasing across horizons at every quantile
level**, and at +1 each cumulative quantile equals 13,637 (resp. 6,843) plus the corresponding
`new` quantile exactly — both checked by `validate_2026_12_22.py`. Away from +1 the cumulative
quantiles are **not** the sum of the `new` quantiles, because quantiles do not add; they are read
off the simulated path sums.

All values are non-negative integers.

---

## 4. Deliverable 2 — Turning points

`forecasts/all/turning_points/2026-12-22_full.csv` — 40 rows (2 metrics × 5 events × 4 horizons).

### 4.1 The current dynamics of new cases and of new deaths

**New confirmed cases** (Sun–Sat): 563 596 472 395 477 434 477 509 503 453 456 445 497 440 452 **427**.
Log steps: +0.057 −0.233 −0.178 +0.189 −0.094 +0.094 +0.065 −0.012 −0.105 +0.007 −0.024 +0.111
−0.122 +0.027 **−0.057**.

```
nested windows   4wk −0.04285 (se 0.0194)   6wk −0.01153 (se 0.0125)   8wk −0.01374 (se 0.0078)
sixteen-week     −0.01008
G_NOW(cases)     mean of the three = −0.0227   →  Rt proxy exp(−0.0227 × 15/7) = 0.952
doubling time    negative; halving time 30.5 weeks at −2.27 %/wk
```

**The case regime is a decline of 2.27 %/week, three times last run's read of −0.75 %.** The three
windows disagree far more than last week, and **the reason is the four-week window**, which runs
from the 497 of 28 November to the strike-suppressed 427. The six- and eight-week windows, which
cannot be dominated by either, both read about **−1.2 %/wk — exactly `G_LONG`**. The honest
description is still an oscillation, but around a level that has moved down from ~455 to ~440:
the last four weeks are 497, 440, 452, 427, mean 454, range 70.

**New confirmed deaths**: 264 300 224 202 213 222 225 280 262 220 245 242 246 276 266 **245**.

```
nested windows   4wk −0.00491 (se 0.0321)   6wk +0.01139 (se 0.0134)   8wk +0.01016 (se 0.0109)
sixteen-week     +0.00388
G_NOW(deaths)    mean of the three = +0.0055  →  Rt proxy exp(+0.0055 × 15/7) = 1.012
```

**The death regime has gone flat, and that is the largest single change in this deliverable.**
Last run it read +2.68 %/wk with **every** window positive and the four-week window at +3.99 %.
**The four-week window has crossed zero** to −0.49 %, because the two highest weeks since September
(276, 266) rolled out and were replaced by 245. The two metrics have converged from a 3.4-point
gap to a 2.8-point one, and — more importantly — **both now straddle or sit below zero rather than
pointing in opposite directions**.

Both external R_t consensuses corroborate a rate near zero: epiforecasts R_T 0.9914 with
P(R_t>1) = 0.4795, and the hub's five submissions with median 1.0020 and median P(R_t>1) 0.517.

### 4.2 How the probabilities follow from the Numbers distribution

Each of the **200,000 paths from the same simulation** that produced Numbers is classified into
exactly one of four regimes, on the **net endpoint change** at the end of +*h* versus the anchor
week — never the extreme touched. **The median path is never classified on its own.**

```python
r     = log(W_h / W_0)                     # net log change over h weeks
g     = r / h                              # realised average weekly log rate
band  = sqrt(TREND_BAND**2 + SIGMA_OBS**2 / h)

1. continued_trend   if |g − G_NOW| <= band          # tested FIRST
2. plateau           elif |r| <= PLATEAU_BAND        # net near-zero; up-then-down lands here
3. reacceleration    elif r > 0
4. peak_decline      else                            # r < 0
```

`any_substantial_change` is the sum of the three rounded non-continuation probabilities and
`continued_trend` is 1 minus it, so the two identities close exactly at 2 dp by construction.
The regimes are point-in-time, not cumulative, so they need not be monotone in *h*.

**`TREND_BAND` is recomputed by the unchanged formula, not chosen** — the four-way mean of, per
metric, 2 sd across the three nested window slopes and 2 se of the six-week fit:

```
2 sd across windows:   cases 0.0350   deaths 0.0182
2 se of the 6wk fit:   cases 0.0250   deaths 0.0268
TREND_BAND = mean = 0.0263      (was 0.0247)
band(1) 0.1131  band(2) 0.0821  band(3) 0.0687  band(4) 0.0609
```

**The two metrics have swapped places inside it.** Last run the death windows disagreed most
(0.0418) and the case windows least (0.0146); this run the case windows disagree most (0.0350) and
the death windows least (0.0182). That swap is the strike week entering the four-week case window.
One shared band is used because the spec asks for one classification rule, and the consequence is
flagged: **a wider band makes `continued_trend` a larger target, so this run publishes less
probability on substantial change than the same path spread would have produced last run.**

`SIGMA_OBS` is held at 0.11. If anything the anchor week argues for raising it — a documented
stoppage moved one week by 3–11 % — but `SIGMA_OBS` is precisely the parameter that protects
`continued_trend` from that kind of noise, and raising it *after* the noise has been observed would
be fitting the band to the event.

**Where `plateau` is structurally zero, derived rather than excused.** Under the spec's own
precedence, `plateau` can only be non-empty where the plateau region escapes the continued-trend
region.

* **Cases**: G_NOW = −0.0227, so the continued-trend region at *h* is |r − h·(−0.0227)| ≤ h·band(h).
  At *h*=1 that is [−0.1358, +0.0904], which does **not** contain the whole of |r| ≤ 0.10 — a
  sliver from +0.0904 to +0.100 escapes on the up side, so `plateau` = **0.02** at +1, non-zero for
  the first time in several runs. At *h* = 2, 3, 4 the region widens faster than the plateau band
  and `plateau` returns to 0.00.
* **Deaths**: G_NOW = +0.0055, essentially zero, so the region is centred on zero at every horizon
  and contains the whole plateau region. `plateau` is **exactly 0.00 at all four horizons** — which
  is the right answer: when the current trend *is* flat, a flat outcome is continuation of that
  trend, not a change of regime. Last run the cases had the structural zero and the deaths the
  sliver; the convergence of the two metrics has swapped them.

The spec's "up-then-down" paths are captured by the net endpoint, which for such a path is near
zero — inside `continued_trend` for deaths, and either the plateau sliver or `reacceleration` for
cases.

### 4.3 The published probabilities

| metric | h | continued | any change | plateau | peak_decline | reaccel. | raw continued |
|---|---|---|---|---|---|---|---|
| cases | +1 | 0.40 | 0.60 | 0.02 | 0.23 | 0.35 | 0.4050 |
| cases | +2 | 0.45 | 0.55 | 0.00 | 0.24 | 0.31 | 0.4497 |
| cases | +3 | 0.49 | 0.51 | 0.00 | 0.21 | 0.30 | 0.4956 |
| cases | +4 | 0.53 | 0.47 | 0.00 | 0.18 | 0.29 | 0.5363 |
| deaths | +1 | 0.46 | 0.54 | 0.00 | 0.24 | 0.30 | 0.4665 |
| deaths | +2 | 0.47 | 0.53 | 0.00 | 0.27 | 0.26 | 0.4741 |
| deaths | +3 | 0.51 | 0.49 | 0.00 | 0.27 | 0.22 | 0.5056 |
| deaths | +4 | 0.53 | 0.47 | 0.00 | 0.27 | 0.20 | 0.5390 |

**Reading.** `continued_trend` rises with horizon on both metrics — from 0.40 to 0.53 on cases and
0.46 to 0.53 on deaths — because the band *h*·band(*h*) widens faster in *r*-space than the path
spread does, so a longer horizon is a larger target for "the current regime persisted". On **cases**
`reacceleration` (0.29–0.35) exceeds `peak_decline` (0.18–0.24) at every horizon: the current
regime is already a 2.27 %/week *decline*, so a path that merely flattens is classified as a net
upward departure from it. That is the correct reading of this week's evidence — Nord-Kivu above
one, Mutwanga doubling, the hub flat at ~470, and a documented stoppage in the denominator week.
On **deaths** the two are closer and cross between +2 and +3, because G_NOW is essentially zero and
the classification is then nearly symmetric; the slight tilt toward `peak_decline` at +3 and +4
comes from `G_LONG` pulling the latent path down.

The probabilities are **not monotone** across horizons on cases (`peak_decline` 0.23, 0.24, 0.21,
0.18) and that is allowed and expected: they are point-in-time statements, not cumulative ones.

---

## 5. Deliverable 3 — Spillover

`forecasts/all/spread/2026-12-22_full.csv` — 80 rows (9 neighbours + `ANY_NEIGHBOUR`, each
2 events × 4 horizons).

### 5.1 The base rate

In the whole outbreak exactly **one** of the nine neighbours has confirmed a case: Uganda, whose
own outbreak ran May–July 2026 (20 confirmed — 15 imported from DRC and 5 locally acquired — plus
1 probable, and 2 deaths).

> **A date this series had wrong, corrected here.** Previous runs dated Uganda's closure to July
> 2026, which was the **Ugandan Ministry of Health's own declaration of 28 July**. **WHO and Africa
> CDC declared it over on 27 August 2026**, and that is the date WHO, ECDC, the US CDC and every
> tracker use. The quantity this deliverable actually uses is time since the **last confirmed case
> (21 June 2026)**, which is unaffected: **26 consecutive weeks of neighbour-zero**, through the
> outbreak's largest weeks.

Re-verified for this window against the US CDC situation summary (updated 21 December, counts to
19 December), ECDC (17 December) and WHO DON636 (18 December). Every one lists the same five
entries — DRC, Kenya, Nigeria, Uganda (Ended) and France — and **no neighbour appears in any of
them**. No suspected, alert or confirmed BDBV case was reported in any neighbour between 1 November
and this cutoff.

Two non-neighbour episodes: **Nigeria was declared Ebola-free on 7 December** after 42 days (one
imported case, 62 contacts, zero secondary cases) — and a correction, its exposure was
**Uganda-linked** (the patient arrived from Uganda on 3 October), not a direct DRC importation, so
it is weaker evidence about DRC-origin importation than previous runs implied. **Kenya's
declaration is due 23 December — inside this run's +1 week — and has not happened**; Kenya is still
listed as active by WHO AFRO and the US CDC on 21 December. Together these remain the strongest
argument for keeping `local_transmission` well below `imported_case`.

### 5.2 How the DRC trajectory enters each neighbour

This is the spec's explicit requirement and it is answered province by province **from the same
zone deltas Numbers and Turning points use**:

| neighbour | DRC-side driver this week | direction |
|---|---|---|
| **Uganda** | Nord-Kivu corridor 287 cases (67.2 % of the national week), 41.0/day vs 38.6, R_t 1.0518 with P(R>1) 0.593; **Mutwanga, the Mpondwe border zone, +25 → +45**; Uganda-facing Ituri took **1** | **up** |
| South Sudan | Haut-Uélé 6 cases (was 11), R_t 0.7802; Watsa +4 still the growth point; **Dungu and Gombari zero for a third week**; 89,693 screened at Haut-Uélé PoE with **zero alerts** | down |
| CAR | Nord-Ubangi/Bas-Uélé/Sud-Ubangi **zero genuine cases** (the one movement was the Wapinda restatement); Bas-Uélé R_t 0.6524, lowest of the eight; Nord-Ubangi at day 38 of 42 | down |
| Rwanda | Rwanda-facing Nord-Kivu **zero**; Butembo–Lubero axis 60 (was 70); **Kibirizi still frozen at 1 case five weeks on**; Sud-Kivu R_t 0.7567 and zero cases | down |
| Rep. of Congo | Tshopo **zero** (Makiso-Kisangani frozen at 50), R_t 0.7135 with P(R>1) 0.094; Sud-Ubangi 88 days clear | down |
| Burundi | Sud-Kivu **zero**, transmission interrupted, past 42 days | down |
| Tanzania / Zambia / Angola | no affected province adjoins any of them | down (elapsed only) |

**The pattern is the point: every border except Uganda's went quieter this week, and Uganda's got
louder.** Six of the nine hazards are trimmed, one is raised, and the raise is larger than all six
trims together.

### 5.3 Mechanics

```
h_ik = SPREAD_HAZARD[i] · (C_k / C_0) ** EXPOSURE_ELASTICITY
```

evaluated on the **same simulated case paths** as Numbers and Turning points, so the
reacceleration paths of §4 are exactly the paths on which every neighbour's hazard is highest.

**The dependence assumption behind `ANY_NEIGHBOUR` is that shared driver, and nothing else.**
`ANY_NEIGHBOUR` is computed as the **fraction of simulated paths on which at least one neighbour
has the event** — not from an independence product — so the bound
max_i p_i ≤ ANY ≤ min(1, Σ_i p_i) holds automatically. (Because each neighbour's published value
is rounded to 3 dp, the ANY series is additionally clipped to the bound computed from the
**rounded** values it is published alongside, so the printed numbers satisfy the bound exactly.)
The resulting dependence is **positive but modest**: at +4, Σ_i p_i = 0.510 and ANY = 0.418, i.e.
18 % below the independence-free upper bound, which is what a common incidence driver with
elasticity 0.60 produces.

**`EXPOSURE_ELASTICITY` 0.65 → 0.60.** The national total and the border-facing corridor have
moved at very different rates for three consecutive weeks, and **this week they moved in opposite
directions**: nation −5.5 %, corridor +6.3 %, corridor share 59.7 % → 67.2 %. A national case path
is a progressively weaker proxy for border exposure. It is not cut to zero because the correlation
is still positive over longer windows and because zero would remove the only mechanism that makes
the neighbours dependent.

**`LOCAL_LAG_WK` = 2.0**, unchanged — one serial interval (epiforecasts' generation-interval mean
is 12.87–16.08 days at 90 %) plus the confirmation delay. Local transmission is drawn conditionally
on importation: at the importation week, whether it ever produces a confirmed locally acquired case
(Bernoulli with `LOCAL_GIVEN_IMPORT`) and how long that takes (Exponential, mean 2 weeks) are drawn
**once**, so `local ≤ imported` and both are non-decreasing in *k* by construction. Still consistent
with Kenya (importation 6 October, first locally acquired case 14 October) and with Nigeria, where
no locally acquired case ever occurred.

### 5.4 The hazards

| neighbour | hazard /wk | change | the decisive fact |
|---|---|---|---|
| **Uganda** | **0.0605** | **+6.1 %** | **Mutwanga +25 → +45 (+80 %) at the Mpondwe crossing**, 9 of 28 community deaths on the anchor day |
| South Sudan | 0.0222 | −2.6 % | Haut-Uélé 11 → 6; but **WHO AFRO's own 99 % importation probability** and WHO's US$5.2m allocation |
| Centr. Afr. Rep. | 0.0180 | −5.3 % | the only facing-province movement was a **restatement**; but WHO's US$5.2m and **seven epidemiologists deployed to Mbomou/Haut-Mbomou in mid-December** |
| Rwanda | 0.0120 | −3.2 % | axis 70 → 60, facing zones zero; **and the biggest evidence gap partly closed** (below) |
| Rep. of Congo | 0.0085 | −3.4 % | Tshopo fully dormant; WHO gave it the **smallest** named allocation, US$3.6m |
| Burundi | 0.0066 | −2.9 % | Sud-Kivu interrupted and past 42 days |
| Tanzania | 0.0040 | −2.4 % | elapsed zero only; no affected province behind the frontier |
| Zambia | 0.0024 | −4.0 % | elapsed zero only; nearest affected zone ~1,200–1,500 km |
| Angola | 0.0021 | **held** | **the absence is of information, not of risk** |

**Uganda, raised 6.1 %.** Mutwanga is the Mpondwe/Kasindi crossing and it almost doubled, with
26 deaths on 45 cases; N°219 singles it out for 32.1 % of the day's community deaths. Around it:
the corridor took 67.2 % of the national week and **all** of Nord-Kivu's growth for a second week;
Beni added 113 cases at a cumulative CFR of 65.4 %; Oicha went +22 → +30; epiforecasts puts
Nord-Kivu at R_t 1.0518, **its only above-one province**; and the national total *fell* while this
corridor *rose*.

**What holds the raise to 6 % and not 25 %.** (a) The formal border remains restricted — cross-border
movement with DRC was suspended by Uganda's National Ebola Response Task Force on 27 May 2026 and
since then only cargo moves, under screening. (b) **Uganda restated its position from the crossing
itself on or about 20 December**: NTV Uganda, reporting from Mpondwe in Kasese, quotes the Ministry
of Health saying Uganda has no Ebola cases and that border security and screening have been
strengthened — the most recent Uganda-side statement that exists, and it is inside this run's
window. `https://ntv.co.ug/news/okwerinda-ebola-engeri-ebyokwerinda-gye-binywezeddwa-ku-e-mpondwe`
(c) The Lake Albert / West Nile channel is still almost silent — the six Uganda-facing Ituri zones
took one case between them. (d) Twenty-six consecutive weeks of neighbour-zero, now through the
corridor's two strongest weeks.

Against those: the ~32 porous footpath crossings beside the closed Mpondwe post, ~670,240 DRC
refugees already in Uganda, Mpondwe market drawing up to ~20,000 people on market days, Kasese's
54 km of porous border, **Nord-Kivu's own point-of-control network on strike since 14 December with
report completeness at 60.9 %** (i.e. the DRC-side screening that would catch an outbound traveller
is degraded exactly now), and **Uganda operating three Ebola treatment units inside DRC** — Aru,
Kasenyi/Tchomia and Butembo — with more than 120 Ugandan personnel rotating home. **WHO has also
publicly called for the Ebola-related travel restrictions on Uganda to be lifted**, which is a live
downside risk to (a).

**Level check**: 0.0605/week gives P(import by +4) ≈ 0.216, and at twenty-six weeks of observed
zero, exp(−26 × 0.0605) = 0.207 — the observed record remains consistent with this hazard, though
less comfortably than at 0.0570.

**Rwanda — the biggest evidence gap in this deliverable partly closed.** **UNICEF Rwanda published
a preparedness piece on 14 December 2026**, the first Rwanda-specific operational reporting since
July: screening of all travellers arriving from or transiting DRC, a quarantine site identified and
equipped at **Rubavu Community Centre**, IPC supplies reaching up to 10,000 people, a free 114
hotline, and no confirmed cases.
`https://www.unicef.org/rwanda/stories/ready-it-begins-ebola-preparedness-rwanda`
Still unassessable: Goma and Rutshuru are under AFC/M23 administration and the Kibirizi case was
confirmed by a laboratory in M23-held territory, so "Kibirizi is still one case" is weaker evidence
than the same statement would be anywhere else; and **the current status of the Goma–Gisenyi
crossing remains unknown** (reportedly closed in May 2026, no December source), with
Bukavu–Cyangugu yielding **nothing at all, at any date**.

**A new WHO source that actually differentiates.** WHO's Continental Preparedness and Response Plan
contribution of 18 December puts **US$5.2m each into CAR and South Sudan, US$5.0m into Uganda,
US$3.6m into the Republic of the Congo, and names no other neighbour** (DRC 98.0, Kenya 5.0,
Nigeria 5.0, "all other preparedness countries" 17.0). That is WHO spending its own money against
its own ranking, which is better evidence than a risk table that calls nine countries "high" — and
**the hazard ordering above matches it for the four named countries**. Rwanda, Burundi, Tanzania,
Zambia and Angola are not named, which is weak corroboration of their lower placement.

### 5.5 `LOCAL_GIVEN_IMPORT` — two values move, seven are held

| country | value | change |
|---|---|---|
| Central African Republic | 0.62 | 0.63 → 0.62 — **seven WHO epidemiologists** deployed to Mbomou/Haut-Mbomou in mid-December, a treatment centre planned at Béma, isolation tents at Ouango |
| South Sudan | 0.58 | held — "can detect but cannot yet contain safely" (19–24 October full-scale exercise) is the most recent assessment |
| Burundi | 0.56 | held — low EPR, lab and HR gaps, **no WHO readiness score at all**, nothing published since August |
| Republic of the Congo | 0.53 | held — WHO readiness 50 %, nothing published since 1 July |
| Angola | 0.45 | held — WHO readiness 64 % |
| Uganda | 0.37 | held — 21-day quarantine regime, restricted border, and a record in which 5 of 20 cases were locally acquired, i.e. it **has** contained before |
| Rwanda | 0.34 | 0.35 → 0.34 — UNICEF documents an equipped quarantine site at Rubavu, screening of all DRC arrivals and a free hotline, all on the containment side |
| Zambia | 0.33 | held — WHO readiness 70 %, ECSA-HC harmonised screening with 21-day contact tracking |
| Tanzania | 0.33 | held — strong capacity, screened lake port, pre-arrival digital screening since May |

**The ordering is almost the reverse of the importation ordering, and that inversion is the
substantive point of this deliverable: the countries most likely to receive a case are not the ones
best able to hold it.** The principle the previous run established is applied again — *a clock
running is not a new fact*, and **Kenya's declaration is still only due, not made** — so nothing
moves on aggregate news. Counter-evidence carried rather than netted: the Uganda–Rwanda joint
simulation of 10–12 November found real gaps (officials lacked direct contact details for their
counterparts across the border; evacuation, sample collection and sample preservation all remain
problems). Those two are already the lowest in the table and are not raised for it.

### 5.6 The published probabilities (cumulative, non-decreasing)

| neighbour | imported +1 | +2 | +3 | **+4** | local +4 |
|---|---|---|---|---|---|
| Uganda | 0.058 | 0.113 | 0.165 | **0.214** | 0.055 |
| South Sudan | 0.022 | 0.044 | 0.065 | **0.086** | 0.033 |
| Central African Republic | 0.018 | 0.035 | 0.052 | **0.068** | 0.029 |
| Rwanda | 0.012 | 0.024 | 0.035 | **0.047** | 0.011 |
| Republic of the Congo | 0.009 | 0.017 | 0.025 | **0.034** | 0.012 |
| Burundi | 0.007 | 0.013 | 0.020 | **0.026** | 0.010 |
| Tanzania | 0.004 | 0.008 | 0.012 | **0.016** | 0.004 |
| Zambia | 0.002 | 0.005 | 0.007 | **0.010** | 0.002 |
| Angola | 0.002 | 0.004 | 0.007 | **0.009** | 0.003 |
| **ANY_NEIGHBOUR** | **0.129** | **0.238** | **0.335** | **0.418** | **0.148** |

Bounds at +4: max_i = 0.214 ≤ ANY = 0.418 ≤ min(1, Σ_i) = 0.510 ✔.
`local ≤ imported` everywhere and both are non-decreasing in *k* ✔ (validator).

### 5.7 Drivers that could not be assessed

* **No per-country numeric importation probability in a stated window exists for eight of the
  nine.** The *Nature Health* article (Fanelli, Parino et al., 1 December 2026, DOI
  10.1038/s44360-026-00217-8) is SSO-gated and its open summary publishes only the 73 %/93 %
  aggregates and quartile placements; percentages must not be attributed to it. WHO AFRO's **99 %
  for South Sudan** (October 2026, published 12 November) is the sole exception and is open-ended
  rather than windowed. The *Lancet Infect Dis* per-country figures (Uganda 94.2 %, South Sudan
  69.3 %, Rwanda 8.6 %, Burundi 2.0 %) are a June 2026 recalibration and the page returned
  **HTTP 403 again** — they remain second-hand.
* **The current open/closed status of Mpondwe–Kasindi and of Goma–Gisenyi.** The most recent
  Uganda-side statement (NTV, ~20 December) says measures were "strengthened" but does **not** say
  whether general passage has resumed, and no December source addresses Goma–Gisenyi at all.
  **This is the most consequential remaining gap, and it bears directly on the one hazard this run
  raised.**
* **Current crossing volumes** for November–December 2026 at Kasindi-Mpondwe, Bunagana,
  Mahagi/Goli, Aru/Arua or the Grande Barrière. IOM's DTM flow monitoring covers eight DRC–Uganda
  crossings but the newest retrievable report is 15–24 May 2026. (DRC-**side** throughput *is*
  published daily and is used: Ituri 154,774 and Nord-Kivu 67,382 travellers on 19 December, with
  96.0 % and 97.7 % screened; Ituri recorded its **78th point-of-control-detected positive**, a
  live traveller intercepted on 18 December at Mudzi Bala and confirmed on 19 December.)
* **Refugee arrivals** into Uganda, South Sudan, Rwanda or Burundi for November–December 2026. The
  newest UNHCR regional figures are 30 June / 31 July 2026. The >260,000 newly displaced in
  Nord-Kivu and Ituri this autumn is **internal** displacement; no evidence of a corresponding
  cross-border surge was found, and its absence is a gap, not a finding.
* **No per-neighbour screening or alert counts** for November–December 2026 except South Sudan's
  (to 30 October: 76 alerts, all negative or discarded).
* **Surveillance quality inside M23-administered territory** (Goma, Rutshuru, Kibirizi).
* **No national epidemic-intelligence bulletin** from Rwanda, Burundi, Tanzania, Zambia or Angola
  for October–December 2026 could be found at all. Angola, the Republic of the Congo and Burundi
  have nothing dated after August; Rwanda now has the 14 December UNICEF piece and CAR the
  mid-December WHO deployment, which is why those two moved.
* **WHO's Q4 priority recategorisation is referenced but not published** (AFRO SR30 says countries
  were "recategorised by priority based on regional cross-border risk modelling"), so the only WHO
  differentiation available is the 18 December budget.
* **WHO's per-country readiness scores are now four months old** (29 August 2026) and have not been
  refreshed: Rwanda 94 %, Zambia 70 %, South Sudan 65 % (revised to 72.5 % at end-October), Angola
  64 %, Tanzania 53 %, Republic of the Congo 50 %, CAR 38 %, Burundi no data, Uganda not assessed.

---

## 6. Deliverable 4 — Underreporting (present-state nowcast)

`forecasts/all/underreporting/2026-12-22_full.csv` — 6 rows (3 quantities × 2 metrics). No
horizons; the nowcast is keyed to `anchor_date` = 2026-12-19.

### 6.1 Construction

**One** reporting-rate distribution per metric, specified by (median, lo90, hi90) and expanded to
19 quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median:

```
mu    = logit(median)
sd_lo = (mu − logit(lo90)) / z95          sd_hi = (logit(hi90) − mu) / z95
Q(q)  = expit(mu + sd_lo·z_q)  for q < 0.5;   expit(mu + sd_hi·z_q)  for q ≥ 0.5
```

A two-parameter family cannot honour a median *and* both 90 % bounds (two degrees of freedom
against three constraints), and the evidence here is genuinely asymmetric — the upside is bounded
by 1, the downside is not bounded away from 0. The split form reproduces all three inputs to
machine precision, lives in (0,1) by construction and is monotone in *q*.

The other two quantities are **exact monotone decreasing transforms**, so their quantile columns
flip sides:

```
underreporting_rate[q]   = 1 − reporting_rate[1−q]
underreporting_factor[q] = 1 / reporting_rate[1−q]
```

Reports still pending are **not** underreporting — they belong to deliverable 5.

### 6.2 The inputs

```
cases   (median 0.385, lo90 0.232, hi90 0.660)     was (0.395, 0.240, 0.645)
deaths  (median 0.510, lo90 0.330, hi90 0.785)     was (0.525, 0.340, 0.790)
```

**Both medians are cut, reversing last run's raise, and the reversal is forced by the same
indicators that drove the raise — all four of which moved back the other way** (§1.5).

**Cases, 0.395 → 0.385.** What moved it down: Nord-Kivu's new-sample positivity went 6.7 % → 14.0 %
on a *larger* sample count; the post-mortem share of cases rose 34.7 % → 37.0 %, and **WHO AFRO
constructs the identical indicator and calls a rise in it "a deterioration of case detection that
is independent of the quality of care in treatment centres"** (its own series: wk47 35 %, wk48
33 %, wk49 41 %; this file's continuation 34.7 % then 37.0 %); contact follow-up fell 4.85 points
with a 73.5 % trough during a strike WHO names in DON636; only 49.1 % of investigated suspects were
isolated within 24 h and only 79.6 % of validated suspects were investigated at all on the anchor
day (~91 left uninvestigated in one day).

**A composition effect that is new and measured.** epiforecasts fits **Nord-Kivu's relative
ascertainment at 0.830 against Ituri's 0.977** — Nord-Kivu detects about 15 % worse — and
**Nord-Kivu's share of the epidemic went 59.7 % → 67.2 % in one week**. Holding both provinces
fixed, that shift alone cuts national ascertainment by about 1.2 %. **This is the first run in
which the national reporting rate falls for a reason that requires no deterioration anywhere.**

And the only care-seeking survey that exists: **IRC, 16 December — approximately 45 % of surveyed
households delay or avoid care out of fear.** That is the strongest direct evidence of a large
undetected denominator this deliverable has ever had.

**Why the cut is only 0.010, and why the upper bound rises at the same time.** The *model* evidence
moved **up**, not down. epiforecasts rebuilt and its **`p_drc_national`** — the national
suspected-case ascertainment, the closest published analogue to this quantity — now has a **median
of 0.5647**, a 30 % CrI of **0.510–0.617** and a 90 % CrI of **0.372–0.808**. Its onset-curve
"median modelled ascertainment" is a different and lower quantity, 90 % 0.263–0.548 and 30 %
0.359–0.434, which brackets 0.385 almost exactly. **The same model still supports two readings that
differ by 0.18**, and this run sits on the lower one while widening the tail toward the higher one.
Its cumulative-infection posterior of 19,562–40,869 (90 %, median 28,054) against 13,210 confirmed
is "about 1.5–3.1×" — a reporting fraction of **0.32–0.68 for infections**; infections include
subclinical ones, so the rate for **symptomatic** cases, which is what this deliverable publishes,
must be higher than that range implies.

**And the historical anchor this series was using was wrong in the same direction** (§1.9). The
only previous BDBV outbreak of any size is now estimated at about **15 % under-ascertainment
(95 % CrI 2.7–31.7 %)** with a serosurvey cross-check of 21 % of symptomatic infections unrecorded —
a reporting rate near **0.79–0.85**. The 2018–2020 Nord-Kivu comparators are EWARS sensitivity
**84.6 %** and a Bayesian reconstruction with a fitted multiplier of **1.00**. **Nothing in the
published record supports a factor as large as the 2.6× this file publishes.**

Why this run still publishes 0.385 rather than 0.6: Bundibugyo 2007 was 116 cases in one district
with no armed conflict; this is 13,637 cases across eight provinces with 138 verified attacks on
health care, 45 % of households avoiding care, and 37 % of confirmed cases first met as corpses.
**And the 2018–2020 zone-level figures are the warning, not the reassurance**: EWARS sensitivity
was 94.8 % in Beni but **64.3 % in Oicha and 54.9 % in Mutwanga** — the two zones accelerating
fastest right now. A national average hides exactly the heterogeneity that matters. The honest
response is the asymmetric band: **hi90 goes 0.645 → 0.660**, so that epiforecasts'
`p_drc_national` 30 % CrI and the BDBV-2007 anchor are inside the published distribution rather
than outside it.

**Deaths, 0.525 → 0.510 — a larger cut, resting on the burial pipeline.** The community-death share
jumped **59.0 % → 64.8 %**, the largest one-week rise recorded here, and WHO AFRO independently
reports 64 % (194/302) for its week 49 while the Director-General restated "six in 10" on
20 December. **On the anchor day Tshopo's burial pillar took zero swabs from 54 alerts** (62 with
carry-over) *"en raison de l'inaccessibilité des corps et du refus des familles"*, with 14 failures
and 48 deferrals — an entire province's death-detection failing for one day, for reasons that are
permanent losses, not delays. **Nord-Kivu carried 101 deferred burials**, up from the 99 pending
Africa CDC reported on 7 December; Ituri recorded 9 swab failures out of 71 bodies. The 493
unallocated Ituri deaths are frozen for a forty-fourth day.

> **A correction to this file's own past reasoning, and it is why the cut is 0.015 and not 0.005.**
> Previous runs cited epiforecasts' `death_ascertainment` (90 % 0.790–0.951) as model evidence for
> a high death reporting rate. **It is prior-dominated and must not be used**: the model's prior is
> `Normal(logit(0.9), 0.5)`, whose 90 % prior interval is about 0.80–0.95 — identical to the
> posterior — and the model's own documentation states that this parameter "is weakly identified on
> its own, trading off with the CFR for the suspected-death level, so it leans on this prior".
> What **is** data-moved is `death_confirmation`, 90 % 0.265–0.680 and 30 % 0.380–0.474. Composing
> the two at their 30 % midpoints gives a death reporting fraction near **0.38**, well below this
> run's 0.510, and the lo90 of 0.330 is set to carry that reading.

### 6.3 The coherence constraint — bracketed from both sides for the first time

With medians (r_c, r_d) the implied true case-fatality ratio is

```
(D/r_d) / (C/r_c) = reported CFR × (r_c / r_d) = 0.5018 × (0.385/0.510) = 0.5018 × 0.7549 = 0.3788
```

so the deaths/cases reporting-rate **ratio** is exactly the factor by which this run says the true
CFR is below the reported 50.18 %. The sequence of that ratio across runs is

```
1.671 → 1.646 → 1.570 → 1.488 → 1.444 → 1.397 → 1.338 → 1.329 → 1.325
```

a **ninth consecutive narrowing**, with the implied true CFR rising to about **0.379**.

**That 0.379 now sits *between* two independent benchmarks rather than outside one**: above the
only BDBV clinical estimate that exists (Bundibugyo 2007 adjusted CFR 31.4 %, 95 % CrI 21.8–42.8,
falling to 25.1 % post-intervention) and below epiforecasts' structural CFR of 0.5121 (90 %
0.4019–0.6270). For eight runs this file could report only a gap to epiforecasts; it can now report
a **bracket**, and the gap to epiforecasts' 90 % lower bound has narrowed from 0.031 to **0.023**.

What would close it completely, stated plainly: either case reporting is higher than 0.385, or
death reporting is lower than 0.510, or the structural CFR is at the bottom of its interval. Note
also that epiforecasts publishes a **delay-corrected confirmed CFR of 48.3 % (90 % 45.4–51.2 %)**, a
different quantity, consistent with the reported 50.2 %; and that the WHO Director-General's own
20 December statement — "with timely care, survival rates can reach 80 %", i.e. a CFR near 20 % —
is a fourth benchmark, the lowest of all, and a statement about care under good conditions rather
than about this outbreak's average.

### 6.4 The published values

| metric | quantity | lo90 | median | hi90 |
|---|---|---|---|---|
| cases | reporting_rate | 0.232 | **0.385** | 0.660 |
| cases | underreporting_rate | 0.340 | **0.615** | 0.768 |
| cases | underreporting_factor | 1.52 | **2.60** | 4.31 |
| deaths | reporting_rate | 0.330 | **0.510** | 0.785 |
| deaths | underreporting_rate | 0.215 | **0.490** | 0.670 |
| deaths | underreporting_factor | 1.27 | **1.96** | 3.03 |

Coherence is exact by construction: 1 − 0.660 = 0.340 ✔, 1/0.660 = 1.52 ✔, 1 − 0.232 = 0.768 ✔,
1/0.232 = 4.31 ✔ (and the same for deaths). Rates to 3 dp, factor to 2 dp.

### 6.5 Signals that could not be assessed

* **The proportion of new confirmed cases arising among registered contacts is not published by
  anyone** — not INSP, not WHO, not ECDC, not Africa CDC, not the hub. **This is the single most
  informative missing ascertainment indicator for this outbreak.**
* No **national** count of contacts lost to follow-up exists (only Beni's 1,341 over 72 hours).
* **No serosurvey, seroprevalence study or capture-recapture study exists for this outbreak.**
* **No laboratory turnaround time is published anywhere** — only WHO's qualitative note that "the
  backlog of samples in Ituri and turnaround times" is the lab pillar's main challenge.
* Africa CDC's own 30–40 % detection estimate dates from **20 August** and Africa CDC has published
  **no December weekly report at all**.
* The **national positivity line is still absent from the SitReps** (dropped from N°206 onward).
* **No December 2026 preprint or paper estimating ascertainment for this outbreak exists** —
  medRxiv, bioRxiv and the journals were searched.
* The **US CDC CFA technical brief** (18 November, updated 24 November) still has no December
  successor; its calibration window ends 6 September, so it cannot see any of the last fifteen
  weeks.

---

## 7. Deliverable 5 — Late reporting (recent-week backfill)

`forecasts/all/future_underreporting/2026-12-22_full.csv` — 18 rows (9 per metric).
Cohort week: the seven days ending **Saturday 19 December 2026**.

### 7.1 The two-basis trap, now measured rather than argued

* **Report-date basis.** Right-truncation of a *completed* week is ~zero. **And this run can prove
  it**: over the eight-day anchor window the INSP cumulative chain contained **exactly one** silent
  revision (+1 case, +1 death, Wapinda, 13 December) and every other transition reconciled to the
  digit. The INSP series by report date is a running sum, not a restated one.
* **Occurrence basis** (symptom onset / date of death) — what the spec asks for. It **is**
  right-truncated, severely: the hub's `as_of 2026-12-20` vintage holds **108** cases with onset in
  the cohort week.

**The two bases are different objects and deliverables 1 and 5 do not share a correction.**

The cohort is the cases (by onset) and deaths (by date of death) in that week **that will
eventually be reported as confirmed** — never-reported cases are not in the denominator, so this
deliverable is pure delay.

### 7.2 The method changes — from inference to measurement

For five runs the leading estimator was version-differencing with a hand-computed deflation for the
still-growing denominator. The hub's `target-data/time-series.csv` carries **twelve dated vintages**
(2026-08-18, 10-09, 10-17, 10-24, 11-01, 11-08, 11-15, 11-22, 11-29, 12-06, 12-13, 12-20), each a
full restatement by onset week. Vintages fall on Sundays and onset weeks end on Saturdays, so the
lag `as_of − week_end` takes the values **1, 8, 15, 22, 29, 36 days — exactly the wk+0…wk+4 grid
this deliverable publishes.**

**The national triangle** (completeness relative to the 2026-12-20 vintage):

```
onset wk end  latest    +1d    +8d    +15d   +22d   +29d   +36d
2026-10-24      542      --   0.703  0.889  0.915  0.974  0.994
2026-10-31      496    0.302  0.704  0.829  0.944  0.976  0.984
2026-11-07      478    0.142  0.584  0.874  0.931  0.958  0.975
2026-11-14      502    0.179  0.719  0.930  0.960  0.986  1.000*
2026-11-21      515    0.247  0.790  0.942  0.979  1.000*   --
2026-11-28      460    0.324  0.787  0.957    --     --     --
2026-12-05      461    0.254  0.844    --     --     --     --
2026-12-12      317    0.341    --     --     --     --     --
2026-12-19      108      --     --     --     --     --     --
(* mechanical 1.000 — that cell IS the latest vintage)
```

**Estimator 1 — chain ladder, weight 0.60.** Volume-weighted development factors

```
+1d→+8d 3.046   →+15d 1.252   →+22d 1.052   →+29d 1.030   →+36d 1.012   →+43d 1.008   →+50d 1.003
```

whose product is **4.228**, giving completions **0.2365, 0.7204, 0.9020, 0.9489, 0.9774**. The
chain ladder **projects to ultimate**, so unlike the raw triangle it does not suffer from a
still-growing denominator, and the 1.05 hand deflation the previous two runs applied is **replaced
by a measurement**.

**And it is mix-adjusted, which is new and matters.** The two provinces backfill at very different
speeds — at +1d **Ituri is 30.1 % complete and Nord-Kivu only 17.6 %** — and Nord-Kivu's share of
incidence went from about 52 % averaged over the triangle's cohorts to **67.2 % in this cohort**.
Standardising the national curve from the historical mix to the current one multiplies it by

```
MIX_ADJ = [0.9200, 0.9843, 0.9963, 0.9965, 0.9965]
→ 0.2176, 0.7092, 0.8987, 0.9456, 0.9739
```

**The adjustment is −8.0 % at wk+0 and negligible beyond wk+1**, which is the right shape: a mix
difference in *speed* shows up early and washes out late. The province gap is **not** a longer
clinical delay — Nord-Kivu's onset-to-report median is 5 days, the same as Ituri's — it is pipeline
lag reaching the hub, which one submitting team fits explicitly at 3.5 days for Nord-Kivu against
1.5 elsewhere.

**Estimator 2 — epiforecasts' fitted delay, weight 0.25 (cut from 0.30).** Its 12 December build
publishes an onset-to-report Gamma (shape 30 % CrI 0.89–1.06, scale 2.48–3.05) plus a
report-to-receipt delay (mean 4.90–5.42, sd 3.63–4.18 at 30 %). Convolving the two at their 30 %
midpoints and averaging over a uniform onset week gives **0.1960, 0.7392, 0.9507, 0.9926, 0.9990**.
**The weight is cut** because it measures the filling-in of a published epi-curve raster, and
**INSP stopped printing the symptom-onset epidemic curve around SitRep 189 (18–19 November)** — so
this estimator has been fitting a series its own source no longer publishes for five weeks.

**Estimator 3 — the hub's published line-list delays, weight 0.15 (held).**
`auxiliary-data/weekly-reporting-delays-by-province.csv` at `as_of 2026-12-20` carries 11,481 rows,
of which **11,435 have a non-negative onset-to-report delay: mean 7.4574 d, median 5, q25 3, q75 9,
p90 14, p95 19, max 196.** (Last run's vintage had 11,078 observations with essentially identical
quantiles — the distribution is stable on a 3 % larger sample.) **WHO AFRO independently states the
same numbers**: "median five days, 90th percentile 14 days". A gamma-plus-exponential-tail mixture
fitted to the four statistics **by grid search** (mean 6.1, cv 0.82, tail weight 0.040, tail mean
40; reproducing median 4.98, p90 14.08, p95 18.88, mean 7.46) gives **0.3413, 0.8021, 0.9368,
0.9705, 0.9802**. It is **right-truncated by construction** — the line list can only contain cases
already reported — and the per-onset-week mean delay falling from 8.44 to 2.32 days across the last
six weeks *is* that truncation made visible. It is an **upper bound on speed** and keeps the
smallest weight.

**The blended case target:**

```
wk+0  0.60 × 0.2176 + 0.25 × 0.1960 + 0.15 × 0.3413 = 0.2307
wk+1  0.60 × 0.7092 + 0.25 × 0.7392 + 0.15 × 0.8021 = 0.7306
wk+2  0.60 × 0.8987 + 0.25 × 0.9507 + 0.15 × 0.9368 = 0.9174
wk+3  0.60 × 0.9456 + 0.25 × 0.9926 + 0.15 × 0.9705 = 0.9610
wk+4  0.60 × 0.9739 + 0.25 × 0.9990 + 0.15 × 0.9802 = 0.9811
```

**What this changes from last run**: the target was 0.2387, 0.7272, 0.9013, 0.9445, 0.9594. The new
one is slightly **slower at wk+0** and clearly **faster from wk+2** — the exact opposite of last
week's move, and both legs are consequences of replacing the hand-deflated version-differencing
with the chain ladder. The old method applied a flat 1.05 deflation at every lag, which the
previous run itself flagged as "conservative at high *k*"; the chain ladder prices the remaining
development properly and the tail comes in.

**An independent cross-check that lands within 0.0024.** The hub's fifteen models nowcast the
anchor onset week. Their pooled median for the week ending 19 December is **473** cases; the
`as_of 2026-12-20` vintage has **108** of them reported. **108/473 = 0.2283 against this run's
blended wk+0 target of 0.2307.** Fifteen modelling teams that never saw this file agree with it to
a quarter of a percentage point.

**The death profile still has no direct anchor and the ratios are held.** SE47's line-list
completeness slide ("décès confirmés : 183 vs 226, −19 %", a ratio of 0.810) was the last direct
measurement, and **SE48, SE49 and SE50 all do not exist**. The hub publishes **no deaths target and
no death delay distribution**, and no death-by-date-of-death series is published by anyone — so any
number assigned here is an assumption, and this sentence is the disclosure. The deaths/cases
completion ratios are held at **[0.890, 0.930, 0.970, 0.985, 0.993]**, giving a death target of
**0.2054, 0.6795, 0.8899, 0.9466, 0.9743**.

Supports for keeping the death profile faster than the case one: 64.8 % of the week's deaths were
community deaths confirmed by post-mortem swab and entering the count **on the swab date**;
safe-burial teams swab same-day at scale (Ituri 62 of 68 bodies, Nord-Kivu 65 on the anchor day);
and post-mortem swab positivity (24.0 %) runs well above live new-sample positivity (13.8 %), i.e.
a high-yield, short-latency confirmation route. Counter-evidence, carried in the wider spread
rather than the centre, **and it got worse this week**: 101 deferred burials in Nord-Kivu, Tshopo's
zero swabs from 54 alerts, Ituri's 9 swab failures, and the 493 unallocated Ituri deaths frozen for
a forty-fourth day.

### 7.3 The fitted delay distributions

The four central parameters per metric were **fitted to the five target numbers by grid search, not
chosen** — over mean 5.0–13.0 step 0.1, cv 0.50–1.20 step 0.02, tail weight 0.000–0.200 step 0.005,
tail mean in {25, 30, 40, 50, 60, 70, 85, 100, 125, 150}:

```
cases   mean 7.5 d, cv 0.68, tail weight 0.060, tail mean 30 d   (SSE 3.12e-05)
        fitted 0.2306 0.7280 0.9162 0.9640 0.9773
        target 0.2307 0.7306 0.9174 0.9610 0.9811
deaths  mean 8.2 d, cv 0.68, tail weight 0.090, tail mean 25 d   (SSE 3.72e-05)
        fitted 0.2041 0.6783 0.8878 0.9511 0.9713
        target 0.2054 0.6795 0.8899 0.9466 0.9743
```

**Cases went 7.1 → 7.5 days and the tail weight 0.110 → 0.060 — the body slows and the tail
lightens**, which is exactly what removing the flat deflation does: the old target had too much
mass arriving after four weeks and the fit was buying it with a heavy tail.

**The fitted body is validated against an independent number**: the fitted case distribution gives
**F(7) = 0.5309** against epiforecasts' published **0.517–0.584 (90 % CrI)** for the same quantity —
inside its interval, 3.6 % below the midpoint of its 30 % CrI.

Spreads: `mean_log_sd`, `cv_log_sd` and `tail_w_sd` are held except that the **death tail-weight
spread rises 0.035 → 0.040**, for the Tshopo zero-swab day and the 101 deferred Nord-Kivu burials:
the quantity least well known about the death profile is how much of it drags, and this week
produced direct evidence that a province's whole death-detection can stop for a day. **The spreads
are not narrowed** despite the three estimators agreeing better than ever at wk+1…wk+4, because
**they disagree more than ever at wk+0** (0.1960 to 0.3413, a range of 0.145 against 0.136 last
run) — and wk+0 is the quantity the spec publishes as `unreported_this_week`.

### 7.4 From scenarios to quantiles

60,000 scenarios (`SEED+2`). Per scenario a delay distribution is drawn — mean and cv log-normal
around their central values, tail weight normal and clipped to [0, 0.60] — and the cohort's onset
days are averaged at their midpoints, so elapsed time at the week end runs 0.5…6.5 days:

```
trunc[k] = mean over onset day t ∈ {0..6} of F(t + 0.5 + 7k)
u0       = 1 − trunc[0]                 # unreported_this_week
late_+k  = trunc[k] − trunc[k−1]        # incremental
still_+k = 1 − trunc[k]                 # cumulative
```

**The identities `u0 = Σ_k late_+k + still_+4` and `still_+k = u0 − Σ_{j≤k} late_+j` hold exactly
on every scenario**; the published quantiles are read off the scenario distribution, so the
identities hold only approximately for the medians — which is what the spec requires. At every
quantile level `still_unreported` is non-increasing in *k* and ≤ `unreported_this_week` (checked by
the validator). All fractions are in [0, 1] to 3 dp.

### 7.5 The published values

| metric | quantity | h | lo90 | median | hi90 |
|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.686 | **0.768** | 0.843 |
| cases | late_report_fraction | +1 | 0.430 | **0.492** | 0.552 |
| cases | late_report_fraction | +2 | 0.127 | 0.186 | 0.244 |
| cases | late_report_fraction | +3 | 0.021 | 0.048 | 0.085 |
| cases | late_report_fraction | +4 | 0.005 | 0.014 | 0.030 |
| cases | still_unreported_fraction | +1 | 0.175 | **0.272** | 0.384 |
| cases | still_unreported_fraction | +2 | 0.041 | 0.086 | 0.150 |
| cases | still_unreported_fraction | +3 | 0.014 | 0.038 | 0.069 |
| cases | still_unreported_fraction | +4 | 0.006 | **0.024** | 0.042 |
| deaths | unreported_this_week | 0 | 0.709 | **0.794** | 0.868 |
| deaths | late_report_fraction | +1 | 0.397 | **0.468** | 0.541 |
| deaths | late_report_fraction | +2 | 0.146 | 0.205 | 0.265 |
| deaths | late_report_fraction | +3 | 0.030 | 0.063 | 0.105 |
| deaths | late_report_fraction | +4 | 0.009 | 0.021 | 0.042 |
| deaths | still_unreported_fraction | +1 | 0.212 | **0.322** | 0.441 |
| deaths | still_unreported_fraction | +2 | 0.057 | 0.114 | 0.193 |
| deaths | still_unreported_fraction | +3 | 0.022 | 0.052 | 0.092 |
| deaths | still_unreported_fraction | +4 | 0.011 | **0.031** | 0.053 |

Median identity check on cases: 0.492 + 0.186 + 0.048 + 0.014 + 0.024 = 0.764 against
`unreported_this_week` = 0.768 — a 0.004 gap, which is the expected consequence of taking quantiles
of each quantity separately rather than of a single path. On deaths: 0.468 + 0.205 + 0.063 + 0.021
+ 0.031 = 0.788 against 0.794, a 0.006 gap.

---

## 8. Cross-deliverable reconciliation

### 8.1 Numbers ↔ Turning points

They come from **one object**. The 200,000 paths that produce the Numbers quantiles are the same
200,000 paths that are classified in §4.2 — each path's `new` series for its own metric is
classified into exactly one regime on the net endpoint change, and the regime probabilities are the
path-weight sums. **The median path is never classified on its own.** Internal consistency follows:

* The `cases` median path is flat-to-slightly-declining (434, 418, 417, 414) against a `G_NOW` of
  −0.0227, i.e. the central path is a **slower** decline than the current regime. That is exactly
  why `reacceleration` (0.29–0.35) exceeds `peak_decline` (0.18–0.24) on cases at every horizon:
  relative to a −2.27 %/week regime, flattening is a net upward departure.
* The `deaths` median path (250, 248, 243, 241) against a `G_NOW` of +0.0055 is a slight decline
  from a flat regime, which is why `peak_decline` edges ahead of `reacceleration` on deaths at +3
  and +4.
* `continued_trend` rises with horizon on both metrics because the classification band
  *h*·band(*h*) widens in *r*-space faster than the path spread does — a mechanical consequence of
  `SIGMA_OBS²/h` inside the band, and the correct one: one noisy reported week is not a regime
  change, four consistent ones are more informative.

### 8.2 Numbers ↔ Underreporting

**Numbers forecasts *reported* counts.** Ascertainment enters them only through *changes* in
reporting over the four-week window, not through its level. **This run assumes ascertainment is
stable in expectation across the window, with two explicit exceptions carried as reported-count
multipliers and not as level changes:**

* `STRIKE_CATCHUP` = 1.030 at +1 — deferred confirmations arriving, a **reporting** event;
* `HOLIDAY_SHADE` = [0.990, 0.990, 0.997, 1.000] — calendar effects on **reporting**.

Both multiply `lat_k` and leave the latent epidemic untouched, so neither compounds into later
weeks. `SHADE_SURVEILLANCE` = 0.968 is applied **once**, inside `MU_DRIFT`, and is therefore a
persistent level statement rather than an ascertainment one.

**The level of underreporting is deliberately *not* fed into Numbers.** Deliverable 4 says about
**61.5 %** of true cases are never reported as confirmed; if that share were improving or
deteriorating inside the window, Numbers would have to move. The evidence says it is **drifting
down slowly** (−0.010 this week, after +0.010 last week), and a 1-point move in a reporting rate
over four weeks is about 2.6 % on the reported count — well inside the published intervals and not
placed in the median. **This is the honest reconciliation of the central tension of this outbreak**:
a reported series that is flat-to-declining sits against an R_t consensus at one and a Nord-Kivu
R_t of 1.05. With a reporting rate near 0.385 the true epidemic can be flat or growing while the
reported one falls. **What changed this week is that the tension largely closed from the model
side**: both R_t consensuses fell to one, so the gap the ascertainment argument had to explain is
now small.

**The reported death-to-case relationship is kept consistent with the different ascertainment of
the two metrics.** `RATIO_0` = 0.5802 is a **reported** ratio, derived from a death blend built on
the observed reported death series — it is not the true CFR. The true CFR implied by the two
reporting rates is 0.5018 × (0.385/0.510) = **0.379** (§6.3). The two statements are consistent by
construction because they are different quantities on different bases, and the second is checked
against external benchmarks rather than against the first.

### 8.3 Late reporting ↔ Underreporting

**The two partition the missing reports.** Deliverable 4 covers reports that **never arrive**;
deliverable 5 covers the **delay among reports that do**. The cohort denominator in §7 excludes
never-reported cases by definition.

**The implied share of the cohort's true cases reported by +*k*** is
`reporting_rate × (1 − still_unreported_+k)`:

| metric | reporting rate | 1 − still_+4 | implied share of **true** cohort reported by +4 |
|---|---|---|---|
| cases | 0.385 | 0.976 | **0.376** |
| deaths | 0.510 | 0.969 | **0.494** |

**Is that plausible?** Yes, and the check is non-trivial. It says that of all true cases with onset
in 13–19 December, **37.6 % will have been reported as confirmed by 16 January** and the remaining
62.4 % splits into 61.5 % never reported and 0.9 % still in the pipeline. The pipeline residual is
small because four weeks is long relative to a median 5-day onset-to-report delay — which is the
right shape: **at four weeks, almost everything that will ever arrive has arrived, and what is
missing is missing permanently.** For deaths the same arithmetic gives 49.4 % reported by +4, with
49.0 % never reported and 1.6 % still pending — a slightly longer tail, consistent with the death
profile's heavier tail weight (0.090 against 0.060) and the burial backlog.

The assumption behind the check is stated: **the cohort's ascertainment is taken to match the
underreporting estimate**, which is a cumulative-to-date quantity. For a cohort that falls inside a
documented stoppage week, the cohort's own ascertainment is probably a little *worse* than the
cumulative average, so 0.376 is more likely an over- than an under-statement.

**The strike splits across the two deliverables and the split is stated.** A contact not visited
during the 15–17 December stoppage is partly a case that arrives late (deliverable 5) and partly a
case that is never confirmed (deliverable 4). This run puts the recoverable part at **3.0 % of the
week** (`STRIKE_CATCHUP`) and the permanent part into the **0.010 cut in the case reporting rate**
and the **0.015 cut in the death reporting rate**. Those two numbers are deliberately of the same
order, because the day-shape estimate of the total deficit (11.5 %) minus the recoverable 3.0 %
leaves about 8.5 % of one week, which against a cumulative denominator of sixteen weeks is roughly
half a percentage point on the reporting rate — the same magnitude as the cuts taken.

### 8.4 Late reporting ↔ Numbers

**Late reports arriving within the horizon intervals are part of the reported counts in Numbers,
and the assumed backlog arrival is consistent between the two.**

On the **report-date basis Numbers uses**, a late-arriving case enters as a *new* case on its entry
date and never revises the week it belongs to. **This is now measured, not assumed**: over the
eight-day anchor window the INSP cumulative chain had exactly one silent revision (§7.1). So the
backfill quantified in deliverable 5 does **not** require a correction to the historical weekly
series in deliverable 1 — it is already inside it, spread forward in time.

Where the two *do* have to agree is on the **dip**. **The recent dip is read in light of the
late-reporting estimate**, and the reading is explicit: deliverable 5 says the cohort week is only
**23.1 % complete on an onset basis**, and the hub's fifteen models independently nowcast its
ultimate at 473 against the 427 reported. **On an onset basis the anchor week is not a 5.5 %
decline at all — it is an unfinished week whose ultimate the crowd puts 11 % above the reported
figure.** Deliverable 1 cannot simply adopt 473, because it forecasts the **report-date** series,
which is what is scored, and on that basis 427 is a completed and final number. But the gap is
exactly the reason this run (a) prices `STRIKE_CATCHUP` at +1, (b) raises `level4` to 0.16, and
(c) does **not** follow the −4.29 %/week four-week trend window down. **The two deliverables tell
the same story about the same week on two different clocks, and the translation between them is
stated rather than left implicit.**

One further consistency point: `STRIKE_CATCHUP` (3.0 % of a week, ~13 cases) is a **report-date**
quantity — confirmations deferred past 19 December arriving before 26 December. On the onset basis
it is a small part of the 49.2 % of the cohort that deliverable 5 expects to arrive during the +1
week. The two are not double-counted because deliverable 5's `late_report_fraction` is a fraction
of an **onset cohort**, while `STRIKE_CATCHUP` is a multiplier on a **reported weekly count**; the
first does not enter the Numbers CSV at all.

### 8.5 Spillover ↔ the rest

* **Same anchor, same paths.** Spillover is simulated on the **same 200,000 case paths** as Numbers
  and Turning points, with each neighbour's weekly hazard scaled by
  `(C_k / 427)^0.60`. The paths on which §4 records `reacceleration` are precisely the paths on
  which every neighbour's importation hazard is highest, so the three deliverables cannot tell
  contradictory stories about risk.
* **Same hotspot read.** Every border-facing count in §5.2 is computed from the **same zone
  deltas** as §1.4 — `CORRIDOR_NEW`, `UGANDA_FACING_NEW`, `SOUTH_SUDAN_FACING_NEW`,
  `RWANDA_AXIS_NEW` and the rest are derived in code from `ZONE_MOVED`, and their sums are asserted
  against the province table and the national total. A geography error would fail an assertion
  before it could reach either deliverable.
* **How the DRC trajectory near each border enters each probability.** The Numbers central path is
  flat (+0.1 % persistent drift) and Turning points reads cases at −2.27 %/week with 29–35 %
  probability of net reacceleration. **A flat national path with a positive reacceleration
  probability is why no hazard is cut hard**: the elasticity of 0.60 means a path that reaccelerates
  to +20 % raises every hazard by about 12 %. Against that shared driver, each neighbour's *level*
  moves with its own border: **Uganda is raised because its border zone almost doubled while the
  nation fell**, and the other six are trimmed because their facing provinces went to zero or near
  it. **The national decline and the Uganda raise are not in conflict — they are the same
  observation, which is that the epidemic is concentrating into the corridor that faces Uganda.**
* **ANY_NEIGHBOUR's dependence assumption is the shared incidence path** and nothing else; it is
  computed as a path fraction, so the bound holds by construction (§5.3), and the measured
  dependence at +4 is 18 % below the independence-free upper bound.

### 8.6 Self-check

| deliverable | rows | checks |
|---|---|---|
| Numbers | **16** | interval ordering everywhere; cumulative ≥ anchor and non-decreasing; **+1 cumulative = anchor + +1 new at every quantile**; non-negative integers |
| Turning points | **40** | `continued_trend + any_substantial_change = 1` at every row; `any = plateau + peak_decline + reacceleration`; probabilities to 2 dp in [0,1]; regimes of **new** cases and **new** deaths, each from its own series; derived from the Numbers path distribution; non-monotone across horizons, as allowed |
| Spillover | **80** | non-decreasing in *k*; `local ≤ imported` in all 36 pairs; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at all four horizons and both events; 3 dp |
| Underreporting | **6** | exact monotone transforms (`1 − r` and `1/r` with flipped quantile columns); interval ordering; rates 3 dp, factor 2 dp |
| Late reporting | **18** | identities hold exactly on every scenario and approximately on the medians (gaps 0.004 and 0.006); `still_unreported` non-increasing in *k* and ≤ `unreported_this_week` at every quantile level; fractions in [0,1] to 3 dp |

`python3 reasoning/code/validate_2026_12_22.py` → **All structural and coherence checks passed
(16 + 40 + 80 + 6 + 18 = 160 rows).**

**Headers match the spec exactly**, and the shared-frame columns are identical across the five
files: `forecast_date` = 2026-12-22 and `anchor_date` = 2026-12-19 in all five;
`days_from_anchor` ∈ {7, 14, 21, 28} in Numbers, Turning points and Spillover (absent by design in
Underreporting and Late reporting); `country` = DRC; `source_countries` = DRC;
`current_week_ending` = 2026-12-19.

---

## 9. What this run would get wrong, and how you would know

1. **If the strike was bigger than the elasticity estimate.** `STRIKE_CATCHUP` takes the 3.0 %
   estimate over the 11.5 % one. If the post-strike daily rate of 72/day is the true level, the +1
   week is ~490–500 and this run's median of 434 is 13 % low. That outcome sits near the 68th
   percentile of the published +1 interval, so it would not break the forecast — but it would mean
   the parameter was set at the wrong end of its range. **The signal to watch is N°220–N°226: if
   the first days of the +1 week print above 70, the catch-up was larger.**
2. **If the Ituri/Tshopo harmonisation lands inside the window.** The standing warning vanished
   from N°218 and N°219 without any statement of resolution, and the precedents are +369 cases in a
   day (22 July) and +314 deaths withdrawn the next day (30 October). A several-hundred step of
   unknown sign would fall outside the +2…+4 intervals. It is deliberately not in the mean and the
   upper tail is left room for it; this is the main reason `TAU_DRIFT` took only half a step.
3. **If the reporting-rate cut is the wrong direction.** This run reversed last week's raise on one
   week of indicator movement, having raised on one week of movement the week before. **That is two
   reversals in two weeks and it is a weakness, not a strength.** The structural evidence
   (epiforecasts' `p_drc_national` median 0.565, the BDBV-2007 anchor near 0.80, the 2018–2020
   EWARS 0.846) all points **above** this file's 0.385, and only the operational evidence points
   below. If the next vintage of `p_drc_national` holds near 0.56, the case reporting rate should
   move up rather than oscillate, and the hi90 of 0.660 is the first step in that direction.
4. **If `G_LONG` is too negative.** Nord-Kivu is at R_t 1.05 and is two thirds of the epidemic;
   if the corridor keeps growing at 6 %/week while Ituri shrinks, the national rate turns positive
   within three to four weeks and the +3/+4 medians of 417 and 414 are low.
5. **The Uganda hazard is the one raised on the thinnest confirmation.** It rests on Mutwanga's
   +80 % and on a Nord-Kivu R_t above one, against a border whose current passage status **cannot
   be verified from any December source**. If Mpondwe has quietly reopened, 0.0605/week is too low;
   if it is fully shut, it is too high. This is named in §5.7 as the most consequential gap.

---

## 10. Sources

**Primary (DRC national)**

* INSP SitReps N°212–N°219, data dates 12–19 December 2026, published 13–20 December, uploaded
  2026-12-13T21:12:04 to 2026-12-21T13:07:51 — `https://insp.cd/wp-content/uploads/2026/12/`
  (filenames in §1.1); media index
  `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc`
* INSP CNC weekly deck SE47, uploaded 2026-12-07T08:51:59 —
  `https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf`
  (SE48–SE50 do not exist at this cutoff; HTTP 404)

**Corroboration and situational**

* US CDC Ebola situation summary, **updated 21 December 2026**, counts to 19 December —
  `https://www.cdc.gov/ebola/situation-summary/index.html`
* WHO Disease Outbreak News 636, **18 December 2026**, data to 15 December —
  `https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636`
* WHO news release, **20 December 2026** —
  `https://who.int/news/item/20-12-2026-who-chief-concludes-dr-congo-visit-with-urgent-appeal-for-peace-to-stop-ebola`
* WHO Director-General's remarks to the UN Security Council, **9 December 2026** —
  `https://www.who.int/news-room/speeches/item/who-director-general-s-remarks-at-united-nations-security-council-briefing-on-ebola-in-the-democratic-republic-of-the-congo---9-december-2026`
* WHO AFRO Weekly External Situation Report 30, data to 6 December 2026, posted 16 December —
  `https://iris.who.int/bitstreams/6ce445c7-f259-4196-b0d8-503bd9677e04/download`
* WHO contribution to the updated BVD Continental Preparedness and Response Plan (Nov 2026 – May
  2027), **18 December 2026** —
  `https://www.who.int/publications/m/item/who-s-contribution-to-the-updated-bundibugyo-virus-continental-preparedness-and-response-plan`
* WHO Rapid Risk Assessment v5, assessed 17 November, published 25 November 2026 —
  `https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v5`
* WHO IHR Temporary Recommendations, 25 November 2026 —
  `https://www.who.int/publications/m/item/pheic-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-temporary-recommendations-november-2026`
* ECDC communicable disease threats update, **17 December 2026** —
  `https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17`
* IRC, **16 December 2026** —
  `https://reliefweb.int/report/democratic-republic-congo/drc-fastest-growing-ebola-outbreak-record-spreads-nearly-45-irc-surveyed-households-delay-or-avoid-care-out-fear`
* OCHA West and Central Africa, events 8–14 December 2026 —
  `https://reliefweb.int/report/nigeria/west-and-central-africa-latest-events-glance-8-14-december-2026`
* Actualité.cd, **19 December 2026** (IMF approval) —
  `https://actualite.cd/2026/12/19/rdc-le-fmi-approuve-de-nouveaux-financements-de-plus-de-700-millions-usd-pour-soutenir`
* Actualité.cd, **21 December 2026** (Council of Ministers, 18 December) —
  `https://actualite.cd/2026/12/21/ebola-en-rdc-felix-tshisekedi-donne-des-instructions-fermes-au-ministre-de-la-defense`
* Actualité.cd, **19 December 2026** (MSF, Wamba) —
  `https://actualite.cd/2026/12/19/ebola-en-rdc-wamba-les-accusations-contre-les-soignants-compliquent-la-riposte-sanitaire`
* Mediacongo, **21 December 2026** (Cantine-Aloya; transmission interrupted in four provinces) —
  `https://www.mediacongo.net/article-actualite-170859_ebola_en_rdc_pres_de_100_civils_tues_dans_deux_attaques_la_transmission_interrompue_dans_quatre_provinces.html`

**Models and data products**

* BDBV Modeling Hub, round 2026-12-19 (closed; 15 models, 11 teams), target data `as_of
  2026-12-20`, `auxiliary-data/weekly-reporting-delays-by-province.csv` —
  `https://github.com/InsightNet-US/BDBV-Modeling-Hub` (HEAD `111b870`, 2026-12-21)
* epiforecasts `BVDOutbreakSize` release **`results-3628`, published 15 December 2026, data cut
  12 December 2026** — `https://github.com/epiforecasts/BVDOutbreakSize/releases`,
  `https://epiforecasts.io/BVDOutbreakSize/dev/`, Zenodo record
  `https://zenodo.org/records/25257630`

**Literature**

* de Padua & Akhmetzhanov, "Transmission dynamics and case fatality of Bundibugyo virus disease,
  Uganda, 2007", *Emerg Infect Dis* 32(10), online **16 September 2026**, DOI 10.3201/eid3210.261175
  — `https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article`
* Keita et al., *Emerg Infect Dis* 27(12):2988–2998, December 2021, DOI 10.3201/eid2712.210290 —
  `https://pmc.ncbi.nlm.nih.gov/articles/PMC8632192/`
* Vossler et al., *Sci Rep* 12:5534, 1 April 2022, DOI 10.1038/s41598-022-09564-4 —
  `https://pmc.ncbi.nlm.nih.gov/articles/PMC8972744/`
* Polonsky et al., *Emerg Infect Dis* 27(12), 2021, DOI 10.3201/eid2712.204958
* Fanelli, Parino et al., "Risk of Ebola Bundibugyo importation and readiness gaps across African
  countries", *Nature Health* 1:1556–1566, **1 December 2026**, DOI 10.1038/s44360-026-00217-8 —
  `https://www.nature.com/articles/s44360-026-00217-8` (SSO-gated; only the open summary's
  aggregates and quartiles are used)
* Tamuzi & Luyindula, medRxiv 2026.11.27.26369138, posted 30 November 2026 —
  `https://www.medrxiv.org/content/10.64898/2026.11.27.26369138v1`
* ECDC, "Overview of available modelling evidence", 17 June 2026 —
  `https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf`
* SSHAP/IDS cross-border brief, September 2026, DOI 10.19088/MHRN.2026.001

**Spillover-specific**

* WHO AFRO, "Before the first case: WHO helps South Sudan prepare…", **12 November 2026** (the 99 %
  importation probability) —
  `https://afro.who.int/countries/south-sudan/news/first-case-who-helps-south-sudan-prepare-ebola-bundibugyo-virus-disease`
* UNICEF Rwanda, "Ready Before It Begins: Ebola Preparedness in Rwanda", **14 December 2026** —
  `https://www.unicef.org/rwanda/stories/ready-it-begins-ebola-preparedness-rwanda`
* NTV Uganda from Mpondwe, Kasese, ~**20 December 2026** —
  `https://ntv.co.ug/news/okwerinda-ebola-engeri-ebyokwerinda-gye-binywezeddwa-ku-e-mpondwe`
* WHO readiness scores (29 August 2026), as reported —
  `https://africanhealthreport.com/drc-ebola-outbreak-neighbouring-african-countries-who-warning/`
* *Lancet Infect Dis* recalibrated stochastic model, 25 June 2026 — page returned **HTTP 403**;
  the four per-country figures are carried second-hand and flagged as such

**Could not be retrieved** (named so the gaps are visible): Africa CDC Epidemic Intelligence Weekly
Report for December 2026 (does not exist; archive stops October, expected URL 404s); WHO AFRO
External Situation Report 31; INSP SitRep N°220/N°221; INSP CNC weekly decks SE48–SE50; the
*Nature Health* per-country probability table (SSO-gated); the *Lancet Infect Dis* article
(HTTP 403); any INSP statement on holiday-period reporting (searched all fourteen December SitReps
for *Noël, fêtes, férié, martyrs, 1er janvier, 4 janvier, congé* — zero hits).
