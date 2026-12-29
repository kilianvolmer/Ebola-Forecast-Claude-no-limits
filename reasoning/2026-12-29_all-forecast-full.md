# BDBV 2026, DR Congo — forecast run of 2026-12-29

**Forecast date** 2026-12-29 · **Anchor** Saturday **2026-12-26**, **14,082 confirmed cases / 7,114
confirmed deaths** (INSP SitRep N°226, data of 26 December, published 27 December) ·
**Horizons** +1 2027-01-02, +2 2027-01-09, +3 2027-01-16, +4 2027-01-23 (7/14/21/28 days) ·
**Country** DRC · **Neighbour set** Uganda, South Sudan, Central African Republic, Rwanda,
Republic of the Congo, Burundi, Tanzania, Zambia, Angola (+ `ANY_NEIGHBOUR`).

**The five files**

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-29_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-29_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-29_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-29_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-29_full.csv` | 18 |

**Code.** Every published value is produced by

```sh
python3 reasoning/code/run_2026_12_29.py        # build the five CSVs
python3 reasoning/code/validate_2026_12_29.py   # re-check every constraint
```

with the shared Monte-Carlo engine in `reasoning/code/bdbv_model.py` (pure standard library,
`SEED = 20261222`, `N_PATHS = 200,000`, `N_SCENARIOS = 60,000`). **No CSV value is typed anywhere in
this repository.** Every judgment call is a named module-level constant in the run script with its
dated evidence in the comment directly above it, and this document walks the same path.

---

## 0. Summary

The anchor week is **445 reported confirmed cases and 271 reported confirmed deaths** — but **34 of
those cases and 18 of those deaths never passed through any 24-hour column.** They are a
*restatement*, and for the first time in this series the largest part of it is **declared in prose**:
SitRep N°226's *faits saillants* read, verbatim, *"Les données des zones de santé de Kayna et
d'Alimbongo ont été harmonisées"*, and those two Nord-Kivu zones jump 3/2 → 20/7 and 6/4 → 22/13 on a
day whose 24-hour columns both read zero. The remainder is located exactly: +4 silent Ituri deaths in
N°224 and +1 silent Bunia case in N°226. **So the week as reported is 445/271 and the week as
incidence is 411/253, against 427/245 the week before.** The reported series is up 4.2 %; the incident
series is down 3.5 %. Essentially every decision in this run follows from how that difference is
handled: candidates are built on the incidence series, shaded, given back a *priced expected
restatement*, and converted to the reported basis by a constant multiplier that does not compound. The
+1 median lands at **411 cases / 249 deaths** — −7.6 % on the reported anchor and +0.0 % on the
incident one.

**The strike that defined the previous run did not end. It restarted, larger.** The Nord-Kivu
point-of-control stoppage is last named in N°221 and never again; Nord-Kivu's October–November arrears
*were* paid and point-of-control completeness recovered 60.9 % → 87.0 %. Then on **Friday 25 December
the surveillance agents at Beni stopped work again over six to seven months of arrears, and the posts
at Mavivi, Oicha and Katsana are physically abandoned** (Radio Okapi, 28 December). Nord-Kivu's contact
follow-up fell **77.4 % → 65.4 % in one day** between the anchor and N°227. More than 300 response
workers are out in Nizi. Unlike last run, the suppression is *in front of* the forecast, not behind it:
there is **no `STRIKE_CATCHUP` this week**, and `SHADE_SURVEILLANCE` deepens 0.968 → 0.962.

**The previous run was the best this series has produced.** Its +1 cases landed at the **55th
percentile** of its own published distribution (+2.5 % on the median) and deaths at the **67th**
(+8.4 %); its +1 cumulative case median missed by **eleven cases in 14,082**. The nine candidates,
however, **rank almost exactly oppositely on the two bases** — level-reversion wins on the reported
basis, short-trend wins on the incidence basis — so four weights move by one point each and no more.

**Christmas is answered by observation rather than by assumption.** All seven SitReps were published,
one per data date, straight through Christmas Day; 25 December printed 55 cases and 26 December 47
against an incident week mean of 58.7; 27 December printed 59. The holiday tilt is therefore cut from
0.990 to 0.997, and the spread is *widened* instead — to 0.045 at +1 — to carry the lumpy,
strictly-positive restatement hazard and a publication cadence that is now one to two days behind.

**The two R_t consensuses diverged again.** epiforecasts rebuilt (`results-3635`, data cut
18 December): **R_T ≈ 0.92–0.94 with P(R_t>1) ≈ 0.35–0.40**, a sixth consecutive fall, and its own
summary sentence is *"0 of 8 provinces are more likely than not to be growing"*. The hub's thirteen
teams give a median R_t of **1.0023** with a median P(R_t>1) of **0.511** — exactly flat, for a second
round. Last run the three descriptions spanned 1.1 points of weekly growth; they now span 4.3.
`G_LONG` moves **one tick**, −0.012 → −0.013.

**Both reporting rates are held for the first time in this series** (cases 0.385, deaths 0.510) and
both bands are widened on the side the evidence moved. The four tracked ascertainment indicators split
**two–two**, and the two that improved did so *inside* the week while the week *ended* with a new
stoppage. A new independent bracket arrived from below: the US CDC's forecasting centre finds **76 % of
accepted trajectories had overall detection of 20–40 %**, and Africa CDC said 30–40 %. 0.385 sits at
the top of that band.

**Deliverable 5 is re-run on a thirteenth vintage and the mix adjustment does more work than ever.**
Nord-Kivu is now **70 % of the cohort** (0.700 from the hub's own lag-1 vintage, 0.696 from INSP's
incident week — two data systems agreeing to four thousandths) and its chain ladder is far slower than
Ituri's at both ends. The blended wk+0 target moves 0.2307 → **0.2496**, and the independent crowd
cross-check, which agreed to a quarter of a point last run, **now differs by 0.034–0.039**; that
disagreement is disclosed and priced rather than split.

---

## 1. Data and sources

### 1.1 The primary series — INSP daily situation reports

Every count below was read from its own PDF with `pdftotext -layout`, each report identified by the
**data date printed inside the PDF**, not by its filename. All are under
`https://insp.cd/wp-content/uploads/2026/12/`. Upload timestamps are the `date_gmt` of the WordPress
media endpoint
`https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc`.

| data date | SitRep | published | uploaded (GMT) | cum cases | cum deaths | 24h | comm+CTE | follow-up |
|---|---|---|---|---|---|---|---|---|
| Sat 19/12 | N°219 | 20/12 | 2026-12-21T13:07:51 | 13,637 | 6,843 | 71 | 28+15 | 78.9 % |
| Sun 20/12 | N°220 | 21/12 | 2026-12-22T19:58:27 | **13,709** | **6,879** | 72 | 26+10 | 77.4 % |
| Mon 21/12 | N°221 | 22/12 | 2026-12-22T20:06:38 | **13,759** | **6,917** | 50 | 24+14 | 78.6 % |
| Tue 22/12 | N°222 | 23/12 | 2026-12-24T08:47:50 | **13,828** | **6,955** | 69 | 26+12 | 80.9 % |
| Wed 23/12 | N°223 | 24/12 | 2026-12-24T19:55:01 | **13,875** | **6,974** | 47 | 12+7 | 78.9 % |
| Thu 24/12 | N°224 | 25/12 | 2026-12-26T08:10:03 | **13,946** | **7,021** | 71 | 28+15 | 80.2 % |
| Fri 25/12 | N°225 | 26/12 | 2026-12-27T07:57:39 | **14,001** | **7,066** | 55 | 25+20 | 84.5 %\* |
| **Sat 26/12** | **N°226** | **27/12** | **2026-12-28T07:15:19** | **14,082** | **7,114** | 47 | 14+20 | 80.0 %† |
| Sun 27/12 | N°227 | 28/12 | off-index | 14,141 | 7,139 | 59 | 17+9 | 71.2 %‡ |

\* excludes Nord-Kivu · † excludes Haut-Uélé · ‡ excludes four Ituri zones; see §1.7.

**File names.** N°225's plain `_VF.pdf` path serves an **HTML error document, not a PDF** (verified
with `file`: *"HTML document, UTF-8 text"*); the real report is `_VF-2.pdf`. N°226 was uploaded twice
and the two files are **md5-identical** (`949ab4dc49759c6b93b623e99d701211`), i.e. a duplicate upload,
not a correction. **N°228 (data of 28 December) does not exist** at this cutoff; direct probes on every
filename variant returned HTTP 404.

**N°227 was found by probing the canonical uploads path**, not the media index: it is live at
`https://insp.cd/wp-content/uploads/2026/12/SitRep_N227_27-12-2026_VF.pdf` but had not been registered
in WordPress. It is used only as a cross-check (§3.9), never as the anchor.

**The anchor** is therefore **14,082 confirmed cases / 7,114 confirmed deaths at Saturday
26 December 2026**, implied CFR 50.52 %, exactly the 50,5 % INSP printed that day. DRC reports **zero
probable cases and zero probable deaths** — the word *probable* does not occur in any of the eight
PDFs — so confirmed = total on the published basis and the spec's "confirmed" target is unambiguous.

### 1.2 The restatement, located exactly

The seven printed 24-hour case counts sum to **411** and the cumulative chain moves **445**. The seven
printed community+CTE death splits sum to **253** and the chain moves **271**. Both gaps are located
zone by zone by diffing every Tableau 2 row across the eight reports:

| where | report | movement | 24h column | nature |
|---|---|---|---|---|
| **Kayna** (Nord-Kivu) | N°226 | 3/2 → **20/7** (+17/+5) | **0** | **declared harmonisation** |
| **Alimbongo** (Nord-Kivu) | N°226 | 6/4 → **22/13** (+16/+9) | **0** | **declared harmonisation** |
| Bunia (Ituri) | N°226 | 2,337 → 2,340 (+3) | 2 | silent, +1 case |
| Bunia (Ituri) | N°224 | 864 → 866 (+2) | 1 | silent, +1 death |
| Komanda (Ituri) | N°224 | 126 → 127 (+1) | 0 | silent, +1 death |
| Nizi (Ituri) | N°224 | 372 → 375 (+3) | 2 | silent, +1 death |
| Rwampara (Ituri) | N°224 | 538 → 540 (+2) | 1 | silent, +1 death |

33 + 1 = **34 restated cases**; 14 + 4 = **18 restated deaths**. **Nothing else in the week moved
silently.** This run forecasts the **cumulative chain**, which is what is scored, so the restatement is
inside the anchor week by construction: 445 and 271, not 411 and 253. §3 then removes the
non-recurring part of it from the forward level, by a named parameter.

**OCHA says the same thing in its own words.** Its week-51 overview (created 23 December) carries the
standing caveat: *"Les variations observées intègrent des **harmonisations rétrospectives**. Les
données ont également été révisées, entraînant une légère hausse des cumuls. Ces écarts ne reflètent
donc pas uniquement une augmentation récente de la transmission."*

### 1.3 What else passes, and what is broken

Asserted in code: the eight-province Tableau 1 sums exactly to the national cumulative on **all eight
days**; the zone name sets at 19 and 26 December are identical and *"Aucune nouvelle zone de santé
touchée"* is printed on **all seven days**, with the counter pinned at 69/178 zones (38.8 %) and
249/3,104 health areas — a **fifth consecutive week with no geographic extension**; the 493 unallocated
Ituri deaths (*"À ventiler"*) are frozen at 0 cases / 493 deaths on every day, a **fifty-one-day
freeze**.

Printing defects found and **not used**, recorded so a reader can see they were looked for:

* **N°224's *faits saillants* sentence is verbatim identical to N°219's** — *"71 cas confirmés dont
  43 décès (28 communautaires et 15 intra-CTE)"*, the same quadruple five days apart. Its **cumulative**
  reconciles with its own province rows and is used; **its 24-hour death split is treated as
  unreliable** and used only in aggregate.
* **N°226 relabels "PATIENTS EN ISOLEMENT/CTE" as "(hors Nord-Kivu)"** and prints 229 against 846 the
  day before. This is a **series break, not a collapse in admissions**, and no admissions figure is
  taken from it. Its Nord-Kivu clinical, logistics, security and PSEA blocks print *"Données du jour non
  disponibles"*.
* N°221's Ituri contact denominator (11,549) is inflated by Mandima double-counting, which the report
  itself flags; the corrected rate is 81.7 % (7,830/9,582).
* N°222's Ituri follow-up improvement is an artefact of six zones plus Bunia dropping out of that day's
  data — again flagged in the report.
* N°225's Ituri point-of-entry passage count (185,560) is identical to N°224's, i.e. carried over.
* N°226's narrative says the national follow-up rate covers *"les trois provinces ayant transmis leurs
  données (hors Haut-Uélé)"* while its own table lists four rows.
* N°227 **repeats the Kayna/Alimbongo harmonisation sentence verbatim** while its own zone rows show no
  further movement in either zone — the third duplicated-prose instance in nine reports — so the
  sentence is read as carried-over text, not a second harmonisation.

### 1.4 Independent corroboration of the anchor

Every external tracker in the window is a **lagged mirror of a different day of this chain**:

| source | published | data date | DRC cases / deaths | = SitRep |
|---|---|---|---|---|
| OCHA weekly overview wk 51 | 23 Dec | 20 Dec | 13,709 / 6,879 | **N°220 exactly** |
| ECDC event page | 23 Dec | 21 Dec | 13,759 / 6,917 | **N°221 exactly** |
| Africa CDC BVD situation update | 24 Dec | 22 Dec | 13,828 / 6,955 | **N°222 exactly** |
| US CDC situation summary | **28 Dec** | 25 Dec | 14,001 / 7,066 | **N°225 exactly** |

The **non-DRC block is frozen at 31 cases / 4 deaths** in every one of them, for a fourth consecutive
week (Uganda 20/2, Kenya 9/2, Nigeria 1/0, France 1/0).

**One external error identified and not used.** The US CDC page prints *"14,032 total confirmed cases
and 7,040 total confirmed deaths"* while its own country rows sum to **7,070** (7,066 + Kenya 2 +
Uganda 2). Africa CDC's figure for the same data date is 7,070. **7,040 is read as a typographical
error.** <https://www.cdc.gov/ebola/situation-summary/index.html>

Weekly series on other grids, which corroborate the **level** and **direction** but cannot be
differenced against this file's grid:

* **WHO AFRO External Situation Report 31**, data to 13 December, **posted 24 December** (an eleven-day
  lag): week 50 **437 cases / 250 deaths** against week 49's 474 / 302. Weeks 48–50 against 45–47:
  **cases +2.7 %, deaths +13.3 %**, and *"the increase was driven entirely by Nord-Kivu"*, which
  reported more cases than Ituri **for the fourth consecutive week** (272 against 153). The sentence
  this run weighs most: the seven-day moving average was *"62 cases/day on 13 December against 68 on
  6 December"* with **"no sustained downward trend observed over the preceding ten weeks"**. 24-hour
  isolation of investigated suspects rose **48.6 % → 59.7 %**.
  <https://reliefweb.int/attachments/fe3ccb64-572a-5264-ba78-2a69e05c1c6e/Wk_Ext_SitRep_3113122026.pdf>
* **OCHA week 51** (14–20 Dec): 431 cases / 244 deaths, with an S.35–S.51 series of 516, 504, 654, 383,
  475, 462, 487, 472, 458, 442, 454, 508, 487, 480, 474, 438, 431 — a slow, noisy decline from the
  ~500/week plateau with no break in trend.

**Three weekly cross-checks are stale or gone, and that is itself a finding.** WHO AFRO SitRep 32 does
not exist; no Ebola Disease Outbreak News has appeared since DON636 of 18 December (DON637 is yellow
fever, DON638 is MERS); the Africa CDC Epidemic Intelligence Weekly posted on 24 December carries
13 December data and is a scanned image with no text layer; IOM's Multi-Country BVD SitRep stops at
number 31 (7–13 December); the INSP CNC weekly deck is still at **SE47**, uploaded 2026-12-07, i.e.
**twenty-two days stale** (re-verified against the media endpoint's full non-SitRep series, whose
newest PDF of any kind is that same deck); and **ECDC has formally paused until 7 January 2027** — the
only explicit holiday reporting pause any source announced.

### 1.5 The weekly series (Sunday–Saturday, report-date basis)

| week ending | cases | deaths | | week ending | cases | deaths |
|---|---|---|---|---|---|---|
| 2026-09-05 | 563 | 264 | | 2026-11-07 | 453 | 220 |
| 2026-09-12 | 596 | 300 | | 2026-11-14 | 456 | 245 |
| 2026-09-19 | 472 | 224 | | 2026-11-21 | 445 | 242 |
| 2026-09-26 | 395 | 202 | | 2026-11-28 | 497 | 246 |
| 2026-10-03 | 477 | 213 | | 2026-12-05 | 440 | 276 |
| 2026-10-10 | 434 | 222 | | 2026-12-12 | 452 | 266 |
| 2026-10-17 | 477 | 225 | | 2026-12-19 | 427 | 245 |
| 2026-10-24 | 509 | 280 | | **2026-12-26** | **445** | **271** |
| 2026-10-31 | 503 | 262 | | *(incidence basis)* | *411* | *253* |

One historical Saturday is missing — 3 October, N°142 was never published — and is **not imputed**: the
fortnight 26 Sep – 10 Oct is observed at both ends and split using INSP's own published SE40 weekly
figure (434 / 222 for the week ending 10 October), so the pair is observed exactly and no window used
below starts inside it.

**The nested log-linear windows, computed rather than typed, on both bases:**

| | 4wk | 6wk | 8wk | 17wk |
|---|---|---|---|---|
| cases, reported | −0.00230 (se 0.0131) | −0.01224 (se 0.0124) | −0.00629 (se 0.0069) | **−0.00957** |
| cases, incidence | −0.02614 | −0.02360 | −0.01291 | −0.01113 |
| deaths, reported | −0.01371 (se 0.0271) | +0.01477 (se 0.0137) | +0.02212 (se 0.0084) | **+0.00526** |
| deaths, incidence | −0.03433 | +0.00495 | +0.01639 | +0.00392 |

**The two bases disagree about the sign of the week, and that is the whole problem this run has to
solve.** The scored series is the reported one, so the table above and §4's classification both use it;
the **candidates** in §3 use the incidence series, because a candidate is a statement about the level
the next week will be drawn from and a one-off harmonisation is not part of that level. What is common
to both readings: **every case window is negative on both bases**, and the death windows straddle zero
on both. The last four reported weeks are 440, 452, 427, 445 — mean 441, **range 25, the narrowest
four-week range in the whole series**.

**Grid check.** The Saturday–Friday series this file has carried since the 2026-11-24 run, extended by
one week with 14,001 − 13,566 = **435 cases** and 7,066 − 6,800 = **266 deaths** (N°218 → N°225),
**rises** 408 → 435 (+6.6 %) and 225 → 266 (+18.2 %). The reason is not a mystery and is not a
contradiction: its *previous* week contained all three strike days of 15–17 December and was the lowest
Friday-grid week in the series, and its *new* week contains **no case restatement at all** — the
Kayna/Alimbongo harmonisation and the Bunia silent case both land on Saturday 26 December, outside it —
so **435 is pure incidence**. Put both grids on the incidence basis and they agree: a weekly level
somewhere around **410–440**. This run forecasts the Sunday grid, because that is INSP's own epi-week
convention and what is scored.

### 1.6 Geography — Nord-Kivu is now 72 % of the week and Beni alone is 30 %

Province movements, 19 → 26 December (asserted against Tableau 1 on all eight days):

| province | cases | deaths | note |
|---|---|---|---|
| **Nord-Kivu** | **+319** | **+196** | 71.7 % / 72.3 %; **+286/+182 = 69.6 % net of the harmonisation** |
| Ituri | +118 | +70 | share of cumulative cases fell 64.0 % → **62.8 %** |
| Haut-Uélé | +4 | +2 | Isiro +2, Watsa +2 |
| **Tshopo** | **+4** | **+3** | **restarted after weeks frozen** |
| Sud-Kivu, Bas-Uélé, Sud-Ubangi, Nord-Ubangi | 0 | 0 | |

INSP's own prose changed with it: N°226 says *"la transmission demeure soutenue **au Nord-Kivu**"*
where every earlier report said *"en Ituri et au Nord-Kivu"*.

Zone detail (verified by direct diff of N°219 and N°226):

* **Beni +135 cases / +89 deaths** — **30.3 % of the national week** (32.8 % of the incident week), a
  one-week reported death-to-case ratio of 0.659 and a **cumulative case-fatality of 65.5 %**
  (1,044/1,595). Largest single-zone load for a **fourth consecutive week** and the gap is widening.
  N°226: Beni (15), Oicha (11), Katwa (5) and Kalunguta (3) supplied **72.3 %** of that day's cases.
* **Oicha +42** (was +30, **+40 %**), with its biggest single day (11) on the anchor day itself; its
  follow-up fell 88.1 % → 78.9 %.
* **Mutwanga +37 / +27.** Cases went +45 → +37, **but its case count froze at 299 from 24 December
  while its deaths kept climbing (+12 over 24–26 Dec, all intra-CTE), and its contact follow-up
  collapsed from 67.4 % to 45.9 %** (765/1,668). A zone whose deaths rise while its cases stop moving
  and whose follow-up halves is not a zone that is getting better. "Kasindi" is not itself a health
  zone; the SitReps locate the border post as *"Bulongo/Mutwanga"*.
* Kalunguta +26, Katwa +17, Musienene +7, Mabalako +7, Butembo +6, Vuhovi +4, Kyondo +3, Masereka +2,
  **Lubero 0**.
* **The twelve-zone Kasindi corridor took 286 incident cases = 69.6 % of the incident week** (was
  67.2 %), 40.9/day against 41.0 — **flat in absolute terms, up in share, while the national incident
  week fell 3.5 %.** Third consecutive week in which the border-facing part holds up better than the
  national total.
* **Uganda-facing Ituri** (Aru, Ariwara, Aungba, Logo, Mahagi, Tchomia): **zero**, against one last
  week. **South-Sudan-facing** Dungu and Gombari: **zero for a fourth consecutive week.**
* **The Butembo–Lubero axis halved**, 60 → 35.

**The one genuinely new geographic fact is the harmonisation itself, and it is a statement about the
southern axis.** Kayna and Alimbongo are Lubero-territory zones on the road toward Rutshuru and Goma.
They were carried at 3 and 6 cumulative cases for weeks and are now carried at 20 and 22 —
**understated by 6.7× and 3.7×**. That is direct, measured evidence that the southern axis had more
transmission than the published series showed, and it is why Rwanda's hazard is only trimmed for
elapsed zero rather than cut. It is **not** new transmission (both 24h columns read zero), which is why
both zones are excluded from the corridor and axis arithmetic above.

**Tshopo restarted and it is the one border that got louder.** N°222 (22 December) names it in the
*faits saillants*: *"La reprise de la transmission dans la Tshopo (3 décès communautaires confirmés à
**Kabondo**, AS Gloria)"*. N°224 books Tshopo case n°128 at **Makiso-Kisangani**, the Kisangani
river-port zone — exactly the corridor WHO's Rapid Risk Assessment v5 names as the route to the
Republic of the Congo. Tshopo had been pinned at 121/38 at every zone for the whole previous anchor
week.

### 1.7 The surveillance pipeline — two indicators better, two worse

| indicator | w/e 12 Dec | w/e 19 Dec | **w/e 26 Dec** | |
|---|---|---|---|---|
| Nord-Kivu pooled new-sample positivity | 0.067\* | 0.137 | **0.169** | **worse** |
| post-mortem share of new cases (incidence basis) | 0.347 | 0.370 | **0.377** | **worse** |
| community share of deaths | 0.590 | 0.645 | **0.613** | better |
| contact follow-up (comparable days) | 0.809 | 0.761 | **0.792** | better |

\* an anchor-day value; the week-mean construction used from this run on gives 0.137 for w/e 19 Dec.

* **Laboratory.** Nord-Kivu analysed 1,947 samples (236, 249, 321, 309, 315, 287, 230); new-sample
  positives 31/112, 20/112, 30/192, 25/190, 34/177, 23/178, 16/96 → **pooled 16.9 % on 1,057 new
  samples**, against 13.7 % on 1,186 last week. Two consecutive rises on falling volume. Ituri received
  1,480 and pooled **12.7 %** (81/637), with its daily series drifting *down* within the week, 16.5 % →
  9.5 %, and its death-sample positivity ending at **2.6 % (2/77)** against 14.8 % a week earlier.
  **Ituri and Nord-Kivu are diverging on this indicator as well as on incidence.** Nord-Kivu carried a
  laboratory **backlog for the first time in this series** — 26 samples pending on 23 December and 38 on
  24 December, cleared to 2 by 25 December — which is one reason the 71 cases of 24 December are not
  read as signal.
* **Contact follow-up must not be modelled as a continuous series.** Denominators swing 26,150 → 31,038
  → 7,698 → 24,106 as provinces drop in and out; the 25 December 84.5 % excludes Nord-Kivu entirely and
  the 26 December 80.0 % excludes Haut-Uélé. **N°226 gives the only like-for-like comparison that exists
  and it is the number used:** *"80,0 % … contre 80,1 % le 24 décembre **à périmètre égal**, dernière
  date où les données du Nord-Kivu étaient disponibles."* Over the five comparable days the mean is
  **79.2 %**, against 76.1 % last week. The province detail is where the danger is: **Beni improved
  63.3 % → 71.6 % but still holds 1,567 contacts lost or never seen (47 % of Nord-Kivu's total);
  Mutwanga collapsed to 45.9 % and holds another 26 %; Oicha fell to 78.9 %.**
* **Alerts.** 4,553 / 5,649 / 5,665 / 5,949 / 5,362 / 4,150 / 5,006 verified — mean **5,191 a day, up
  2.6 %**. 82.0 % of validated suspects were investigated on the anchor day, against 79.6 % a week
  earlier. **The alert pipeline ran straight through Christmas and that is the single strongest argument
  that this was not a holiday reporting failure.** Only six of eight provinces transmitted alert data on
  the anchor day (Bas-Uélé ND), so 5,006 is a floor, not a fall.
* **Frontline-worker infections: 297, unchanged from the previous anchor** — zero new PPL cases booked
  in the week.

### 1.8 The strike — it restarted on Christmas Day

The seven-point-of-control stoppage at Beni, Oicha and Mabalako that was running at the previous anchor
is **last named in N°221** (21 December): *"Le dispositif reste fragilisé par la grève des PoC à Beni,
Oicha et Mabalako (primes impayées depuis plus de 3 mois)"*. From N°222 onward it is never mentioned
again, and **no report states that it was lifted.** Nord-Kivu's point-of-control report completeness
recovered 60.9 % (14/23) → 82.6 % (19/23) → **87.0 % (20/23)** on the anchor day, and N°223 records
*"paiement effectif des prestataires d'octobre-novembre 2026"*. So the mid-week recovery is real and it
was paid for — **but only October and November were paid.**

**Then, on Friday 25 December, the surveillance agents at Beni stopped work again.** Radio Okapi,
published Monday 28 December 2026 at 17:32, *"Ebola à Beni : plusieurs points de contrôle sanitaire
abandonnés faute de paiement des primes des agents"*:

> *"Cette situation fait suite à l'arrêt de travail observé **depuis vendredi dernier** par les agents
> de surveillance"* … *"plusieurs postes de contrôle sanitaire sont actuellement abandonnés, notamment
> ceux de **Mavivi, d'Oicha et de Katsana**"*

The standfirst says seven months of arrears and the body says six; the article does not reconcile them,
and neither does this file. Travellers pass without temperature checks or systematic handwashing. The
article notes that the Health Minister and the WHO Director-General had promised, during the
20–21 December visit, to settle the agents' demands, and that nothing has changed on the ground.
<https://www.radiookapi.net/2026/12/28/actualite/sante/ebola-beni-plusieurs-points-de-controle-sanitaire-abandonnes-faute-de>

And it is not only Beni: **more than 300 response workers are on strike in Nizi (Ituri)**, the
fourth-largest zone by caseload, over two to four months of unpaid wages (AFREEQUE sourcing *Le
Potentiel*, published 22 December, updated 25 December); **Biena (Lubero)** has eight months of arrears
with a stoppage being prepared (REDHO via Radio Okapi, 28 December); **Bas-Uélé**'s IPC supervisors are
out (N°223–N°227); **Tshopo** has a health-worker strike and five months of PECH arrears; and N°227
records *"une grève timide de l'équipe de décontamination à Oicha"*.

**What it has done so far, measured rather than asserted.** The two anchor-week days inside the restart
printed **55 and 47** cases, against an incident week mean of 58.7 — below, but inside the week's own
range (47–72), and 47 is exactly what 23 December printed before any restart. **The clear signal is not
in the case count, it is in contact follow-up: Nord-Kivu went 77.4 % on 26 December to 65.4 %
(11,362/17,369) on 27 December, a twelve-point fall in one day.**

### 1.9 The operational picture

**New and negative:** the abandoned Beni posts; the Nizi stoppage; Mutwanga's follow-up at 45.9 %;
**Ervebo compassionate-use vaccination has stopped in Haut-Uélé for budget reasons** (*"arrêt de la
vaccination lié au dépassement du budget prévu"*, 10,100 doses received and **zero remaining**) **and
closed in Ituri on 24 December** at 6,360 of an 8,000 target, with **728 doses left in Nord-Kivu** —
the vaccination pillar's own *défi majeur* on the anchor day is *"Arrêt des opérations lié au
dépassement du budget prévu"*; **Ituri lost drinking water at 21 points of control** after the
IOM–supplier contract was terminated; PPE is in pre-rupture; **FARDC soldiers assaulted
point-of-control staff at FONER, Mambasa** (N°225); CS Butsili in Beni was vandalised and nurses at
Masereka received armed threats (N°226); **eight Ituri health zones — Fataki, Nizi, Mangala, Bambu,
Kilo, Mongbwalu, Lita, Damas — had activities suspended or restricted on security grounds and about
80,000 people were newly displaced in Djugu** (OCHA Ituri SitRep 12, published 24 December); **seven
aid organisations have suspended work or relocated staff in Ituri since 18 December**; **138 verified
attacks on health care** at 16 December, 7 killed, 42 injured; **the response plan is 56.3 % funded**
against a US$2.13bn estimate, and MSF stated on 21 December that *"in North Kivu, despite the funding,
WHO has very little presence on the ground, and many community health workers are absent"*.

**Barrier measures were visibly abandoned over the holiday in Bunia** — crowded markets, motorcycle
taxis carrying three or four passengers, vehicles carrying seven to nine (Radio Okapi, 27 December
18:35). **This is a transmission risk, not a reporting one**, and its effect would appear in confirmed
counts around 8–18 January, i.e. at **+2 and +3**.
<https://www.radiookapi.net/2026/12/27/actualite/sante/ebola-mepris-des-mesures-barrieres-pendant-la-periode-des-festivites>

**What improved:** Nord-Kivu's October–November arrears *were* paid and point-of-control completeness
recovered 60.9 % → 87.0 %; national follow-up recovered about three points and Beni's own rate rose
63.3 % → 71.6 %; **24-hour isolation of investigated suspects rose 48.6 % → 59.7 %**, the largest
single-week gain in that indicator; no new health zone for a fifth week and **Nord-Ubangi cleared
42 days exactly as the previous run forecast**, making four provinces past the threshold; **the
Bundibugyo-strain vaccine trial launched at Beni on 20 December** with the national Health Minister and
the WHO Director-General present, and a fifth Ituri TUMAINI site opened at Rwampara the same day;
**Kenya was declared Ebola-free on 23 December**, leaving DRC as the only country with active
transmission; and MSF reports *"our centres in Butembo are not full… we have the capacity to admit
patients"*.

### 1.10 Christmas, answered by observation

The previous run assumed a 1.0 % reported-count drag at +1 for Christmas Day and carried a wide
two-sided spread because no source stated whether INSP would slow. **The week has now happened:**

* **All seven SitReps were published**, one per data date, no gaps, straight through Christmas Day and
  Boxing Day.
* **Christmas Day printed 55 cases and Boxing Day 47**, against an incident week mean of 58.7 and a
  week range of 47–72. 27 December then printed 59.
* The alert pipeline ran at 4,150 and 5,006 verified alerts on those two days against a week mean of
  5,191; Nord-Kivu's laboratory analysed 287 and 230 samples.
* Five measurements of a Sunday effect now average **1.04** (0.903, 0.735, 1.136, 1.136, 1.274).

**There was no Christmas cliff in either publication or detection.** What *did* degrade is the
publication lag — N°224 appeared on Boxing Day morning, N°226 on 28 December, N°227 on 28 December
without reaching the media index at all, and N°228 does not exist — and the per-province completeness
of individual tables, which is a different failure and is priced in §3.6.

### 1.11 The two external models

**epiforecasts `results-3635`** — commit `320360c100275976afa078f670eeb6d8b3d03769`, *"data: advance to
SitRep 218 (18 December)"*, 2026-12-21 16:25:11 +0000, docs built 22 December, **data cut 18 December**
(`observations.toml`: `as_of_date = "2026-12-18"`). Eleven days stale at this cutoff.
<https://github.com/epiforecasts/BVDOutbreakSize> · <https://epiforecasts.io/BVDOutbreakSize/dev/>

| quantity | value |
|---|---|
| R_T | 90 % CrI 0.64–1.33, 60 % 0.77–1.12, 30 % 0.85–1.01 |
| R_T median | **0.9202** (200 thinned `posterior_draws.csv`) / **0.9427** (400 joint-stream draws) |
| P(R_t > 1) | **0.345** / **0.3975** |
| growth rate | median −0.0062/day (90 % −0.0277 to +0.0224) = **−4.3 %/week** (90 % −17.6 % to +16.9 %) |
| structural CFR | median 0.5195 (90 % 0.40–0.62) |
| delay-corrected confirmed CFR | 48.3 % (90 % 45.3–51.2 %) |
| cumulative infections | 90 % 19,996–39,907, median 27,950, against 13,566 confirmed → **1.5–2.9×** |
| `p_drc_national` | 90 % 0.387–0.812, 30 % 0.525–0.636, **median 0.588** |
| onset-curve ascertainment | 90 % 0.270–0.542, 30 % 0.364–0.431 |
| `death_confirmation` | 90 % 0.251–0.651, 30 % 0.364–0.460 |
| share of eventual reports within 7 days | 90 % 0.518–0.583, 30 % **0.544–0.560** |

**Neither the point estimate nor P(R>1) is published as a number** on the project's pages; both are
**derived here from the released draws**, and the two files are different thinnings of one chain, so
the honest statement is R_T ≈ 0.92–0.94 with P(R_t>1) ≈ 0.35–0.40 and a Monte-Carlo error of
±0.03–0.04 on P. Across its own releases, recomputed on one consistent definition: `results-3605`
1.0884 (P 0.670), `-3614` 1.0649 (0.640), `-3622` 1.0454 (0.625), `-3628` 0.9705 (0.415), **`-3635`
0.9202 (0.345)** — **six consecutive falls, and P(R_t>1) has halved in four builds.** (These are not
exactly the figures previous runs of this file recorded, which came from a different thinning; that
discrepancy is disclosed, not hidden.)

Its forward path, from `results-3635/forecast.csv` (400 draws, made 18 December; published values are
cumulative over the horizon and differenced here): 7 d to 25 Dec **473** cases (90 % 346–628) / 245
deaths; week 2 to 1 Jan **460** / 232; week 3 to 8 Jan **489** / 226; week 4 to 15 Jan **469** / 229.
Its grid is Friday-anchored, so its *"14 d to 1 January"* block is the closest match to this run's +1
week and is used as the candidate; the one-day offset is a sub-1 % effect and is not corrected.

**This is a collapse in its own level**: the previous build put this run's +1 week at 580 and this one
puts it at 460, **a fall of 21 % from one build to the next on six days of extra data.** A source that
moves that far is either correcting a real error or is unstable, and this file cannot tell which, so
the weight stays at 0.05.

Its province table: Nord-Kivu P(R>1) **0.49**, Ituri 0.14, Haut-Uélé 0.09, Tshopo 0.03, Nord-Ubangi
0.30, Bas-Uélé 0.06, Sud-Ubangi 0.12, Sud-Kivu 0.18 — and its own summary sentence is **"0 of 8
provinces are more likely than not to be growing"**, where last run Nord-Kivu was above one at
P = 0.593. Its health-zone table puts **Katwa 0.54, Kalunguta 0.53, Mutwanga 0.42, Oicha 0.42** —
**its four highest are all corridor zones**, and §5 uses exactly that. Relative ascertainment:
Nord-Kivu 90 % 0.64–1.04 against Ituri 0.78–1.16.

**The hub** — `InsightNet-US/BDBV-Modeling-Hub`, HEAD `7d91790ea250ac12d4b554bb2645ef07f74edc7a`
(2026-12-28 14:06:13 −0500). *Sourcing correction:* `sjfox/BDBV-Modeling-Hub` is a **stale mirror**
(pinned at 2026-12-22, twelve vintages, six submissions in the last round); only the InsightNet-US
repository is used. The hub publishes **no official ensemble** (no `*-ensemble` directory exists); the
figure used here is an **equal-weight pooling of all submitted national sample trajectories**, computed
for this run.

Round **2026-12-26**, **13 submissions from 13 teams** (BDBVHub-baseline and KIMIA-KFDA submitted in
the previous round but not this one, so the count falls 15 → 13 — a thinning, not a disagreement):

| target week (onset) | pooled median | 90 % |
|---|---|---|
| 2026-12-26 | 458.0 | 301.6 – 646.1 |
| **2027-01-02** | **457.0** | 271.9 – 673.1 |
| 2027-01-09 | 455.5 | 246.9 – 710.0 |
| 2027-01-16 | 456.0 | 232.9 – 767.1 |

**Flat at ~456 by onset across all four of its weeks, for a second consecutive round**, and it revised
the week ending 26 December *down* again, 472 → 458. **The crowd has corrected itself downward in three
consecutive rounds and its scored error fell 16.3 % → 12.5 % → 2.4 %.** It reaches +3 but still not
+4 — no model submits a target end date of 23 January — so the +4 path remains this file's own
extrapolation.

Its five R_t submissions for the week ending 26 December: ACCIDDA-insightcast 1.0023 (P 0.511),
CEPH-Rtrend_BDBV 0.9210 (0.277), KIMIA-renewal 1.0002 (0.502), MOBS-GLEAM_BDBV 1.0600 (0.746),
seabbs-renewal 1.0308 (0.583) → **median R_t 1.0023, median P(R_t>1) 0.511**, against 1.0020 and 0.5172
last round. `P(R_t>1)` is not a hub target; it is derived by linear interpolation of each team's
23-level quantile ladder at R = 1, then the median across teams. **That derivation is disclosed, not
hidden.**

### 1.12 Other published evidence

* **WHO Rapid Risk Assessment v5**, assessed 17 November, published 25 November — **no v6 exists**.
  Tiers: DRC *Very high*; Kenya and Nigeria *High*; and a *High* tier containing **all nine land
  neighbours** plus Ethiopia and three Eastern Mediterranean states. Likelihood *Likely*, impact
  *Moderate*, confidence *Moderate*. The sentence §5 follows: *"**Uganda, the Central African Republic,
  Republic of the Congo, and South Sudan are of particular concern for importation** given their
  proximity, high population mobility and connectivity with areas of the Democratic Republic of the
  Congo currently experiencing intense transmission."* It also flags the festive season — *"may further
  intensify movement between affected areas, major cities and neighbouring countries"* — and that
  window is this run's +1.
* **IHR Temporary Recommendations amended 22 December 2026** — the only WHO instrument change in the
  window — renaming *"entry screening"* as *"risk-based monitoring"*. Terminology, not substance; the
  country list is unchanged; WHO continues to advise against travel or trade restrictions.
* **US CDC CFA technical brief**, updated 24 November 2026: 2,500 simulated outbreaks fitted to 1 June –
  6 September with detection constrained to 20–60 %, finding that **76 % of accepted trajectories had
  overall detection of 20–40 %**; cumulative symptomatic cases at 6 September by band: 32,200 (20–30 %),
  22,100 (30–40 %), 16,900 (40–50 %), 13,600 (50–60 %). **Africa CDC** told the press on 20 August that
  *"an estimated 30–40 % of cases are detected"*.
* **de Padua & Akhmetzhanov**, *"Transmission dynamics and case fatality of Bundibugyo virus disease,
  Uganda, 2007"*, Emerging Infectious Diseases 32(10), online 16 September 2026, DOI
  10.3201/eid3210.261175: **adjusted CFR 31.4 % (95 % CrI 21.8–42.8) pre-intervention**, 25.1 %
  post-intervention; **under-ascertainment about 15 % (95 % CrI 2.7–31.7 %)**, with a serosurvey
  cross-check that 21 % of symptomatic infections went unrecorded.
* **The 2018–2020 Nord-Kivu comparators**: EWARS sensitivity **84.6 %** (Keita et al., EID 27(12), DOI
  10.3201/eid2712.210290) — and the zone-level figures are the striking part, **Beni 94.8 %, Oicha
  64.3 %, Mutwanga 54.9 %** — and a Bayesian reconstruction with a **fitted multiplier of 1.00**
  (Vossler et al., Sci Rep 12:5534, DOI 10.1038/s41598-022-09564-4).
* **IRC, 16 December**: approximately **45 % of surveyed households delay or avoid care out of fear** —
  still the only care-seeking survey figure that exists for this outbreak.
* **Fanelli, Parino et al.**, *Nature Communications Medicine*, DOI 10.1038/s44360-026-00217-8.
  **Correction to this file's own previous reading: neighbouring countries account for 93 % of estimated
  continental importation risk, not 73 %.** The previous run recorded 73 %, which came from a
  search-index rendering; the preprint text says 93 %. The correction *strengthens* the case for
  concentrating probability on the nine. Readiness gaps largest in **South Sudan, Burundi and CAR**.
  Caveats unchanged: calibrated on cases through 22 August, publishes no per-country probabilities, and
  driven by aggregate land mobility with DRC as a whole.
* **No serosurvey and no capture–recapture study exists for this outbreak** (searched Europe PMC,
  2026-05-01 to 2026-12-29, 117 hits, none an infection-prevalence survey). **No new WHO, Imperial/MRC
  GIDA or IDM projection appeared in December.**

---

## 2. How the previous forecasts scored

Four published forecasts become scoreable at this cutoff, all onto the **same** Saturday, so they are
four horizons onto one week rather than four independent observations.

| run | horizon | cases median → obs | ratio (reported) | [incident] | deaths median → obs | ratio | [incident] |
|---|---|---|---|---|---|---|---|
| 2026-12-22 | +1 | 434 → **445** | **1.025** | [0.947] | 250 → **271** | **1.084** | [1.012] |
| 2026-12-15 | +2 | 441 → 445 | **1.009** | [0.932] | 257 → 271 | 1.054 | [0.984] |
| 2026-12-08 | +3 | 448 → 445 | **0.993** | [0.917] | 262 → 271 | 1.034 | [0.966] |
| 2026-12-01 | +4 | 456 → 445 | 0.976 | [0.901] | 227 → 271 | 1.194 | [1.115] |

The 2026-12-22 +1 observation sat at the **55th percentile** of its own published predictive
distribution on cases and the **67th** on deaths. Its +1 cumulative case median was **14,071 against an
observed 14,082 — eleven cases in 14,082 (0.08 %)**, the best cumulative call in this record; the death
cumulative missed by 21 in 7,114 (0.30 %). **The one-off `STRIKE_CATCHUP` of 1.030 that run introduced
was vindicated on the reported basis and was if anything too small**: the competing day-shape estimate
of 11.5 % would have put +1 near 470, which overshoots the reported 445 by 5.6 % but is much further
from the incident 411. **Taking the low estimate was right.**

**And the whole table flips on the incidence basis**: against 411 the four case medians read 0.947,
0.932, 0.917 and 0.901, i.e. **all four missed high by 5–10 %.** The restatement is worth about 8 % of
a week and it is the difference between *"the best week this series has had"* and *"a fifth consecutive
high miss"*. This run's central judgment — build the forward level on the incidence series, then give
back a priced expected restatement — follows directly from that.

**The nine candidates rank almost exactly oppositely on the two bases.** This is the single most
important table in the run:

| candidate | value | reported 445 | incident 411 |
|---|---|---|---|
| level3 | 439.7 | **+1.2 %** | −6.5 % |
| level4 | 454.0 | −2.0 % | −9.5 % |
| hub | 456.1 | −2.4 % | −9.9 % |
| trend6 | 434.4 | +2.4 % | −5.4 % |
| trend8 | 431.0 | +3.2 % | −4.6 % |
| flat | 427.0 | +4.2 % | −3.7 % |
| trend4 | 407.2 | +9.3 % | **+0.9 %** |
| continuation | 403.4 | +10.3 % | **+1.9 %** |
| published | 555.5 | **−19.9 %** | **−26.0 %** |

**The level-reversion candidates win on the basis that contains the restatement and the short-trend
candidates win on the basis that does not.** The only defensible response is small weight moves, and
§3.3 makes four of them, none larger than one point. `published` is last on **both** bases for a fourth
consecutive week and is the only candidate whose weight is not raised.

**Calibration.** Twenty-two scored +1 case pairs: geometric mean **0.9865**, log-sd **0.1655**, against
a model-implied 0.1991 at `TAU_DRIFT = 0.145` — the model is **20 % wider** than the empirical spread.
Six +1 death pairs: 1.000, 1.068, 1.140, 1.015, 0.935, 1.084, geometric mean **1.0387**.

**External models.** epiforecasts' old build put the week ending 26 December at 555.5 against an
observed 445 (**25 % high**, its fourth consecutive overshoot; 35 % against the incident 411). But its
**new** build's first horizon is directly scoreable on the Friday grid: **473 against an observed
14,001 − 13,566 = 435, i.e. 8.7 % high** — its best one-week call in this record and a third of its
previous error. The hub's 2026-12-19-round pooling converted to 456.1 against an observed 445: **2.4 %
high**, after 16.3 % and 12.5 %. **The hub's error has fallen by a factor of six in two weeks.**

---

## 3. Deliverable 1 — Numbers

### 3.1 The generative model

Weekly-new reported confirmed **cases**, in logs, for horizon *k* = 1…4:

```
d        ~ Normal(MU_DRIFT, TAU_DRIFT)                 path-level regime
g_k      = G_LONG + (d - G_LONG) * PHI**(k-1)          persistent drift, mean-reverting
log L_k  = log L_{k-1} + g_k + eta_k,  eta ~ N(0, SIGMA_LEVEL)
C_k      ~ NegBin(mean = L_k * s_k, size = NB_SIZE_CASES)
   s_k   = HOLIDAY_SHADE[k] * exp(N(0, HOLIDAY_SHADE_SD[k]))   REPORTED-count multiplier only
```

Weekly-new reported confirmed **deaths** are tied to cases through the **reported death-to-case
ratio**, not modelled independently, so the reported CFR stays inside its historical band by
construction:

```
R        ~ LogNormal(log(RATIO_0), RATIO_SD), clipped to [RATIO_MIN, RATIO_MAX]
base_k   = LAG_W * (L_{k-1} s_{k-1}) + (1 - LAG_W) * (L_k s_k)
D_k      ~ NegBin(mean = R * r_k * base_k, size = NB_SIZE_DEATHS)
```

`C_0`/`D_0` are the **observed** anchor-week counts, not simulated. Cumulative = anchor + Σ new **on
every path**, so the cumulative identity holds path-wise and the quantiles are read off the same
200,000 paths. At +1 and only at +1, each cumulative quantile equals anchor + the corresponding new
quantile exactly; beyond +1 they do not add, because quantiles of sums are not sums of quantiles.
**Interval width grows with horizon** because `d` is drawn once per path and its effect compounds
through `PHI`, and because `SIGMA_LEVEL` accumulates as a random walk: the 90 % case width goes 289 at
+1 to 451 at +4.

### 3.2 The central construction — the basis problem, solved once

The anchor week is 445 reported cases, of which 34 are a restatement. The level the *next* week will be
drawn from is therefore not 445. But the scored series is the reported one, and restatements will keep
happening, so the forecast is not 411 either. The run therefore:

1. builds the nine candidates on the **incidence** series (anchor week 411);
2. shades them for the surveillance environment;
3. adds back a **priced expected restatement** for the forecast weeks;
4. converts back to the reported basis with a **constant, non-compounding multiplier**.

Steps (3) and (4) ride on the model's existing per-horizon reported-count multiplier (`HOLIDAY_SHADE`),
which multiplies the **reported** count and never the latent level — exactly the right place for a
basis correction and a backlog, and exactly where last run put `STRIKE_CATCHUP`.

```
BASIS_SHADE      = 411 / 445                       = 0.9236
MU_DRIFT         = log(PLUS1_LATENT / 411)         = -0.01485   (incidence-to-incidence)
RESTATE_UPLIFT   = 1 + 0.25 * 34 / 404.9           = 1.0210
HOLIDAY_SHADE[k] = BASIS_SHADE * RESTATE_UPLIFT * HOLIDAY_SHADE_BASE[k]
                 = [0.9402, 0.9411, 0.9430, 0.9430]
```

Because `BASIS_SHADE` is applied at **all four** horizons it cancels out of the week-on-week growth and
changes only the level; because `MU_DRIFT` is measured incidence-to-incidence, the one-off never enters
the drift and so is never compounded through `PHI` into +2, +3 and +4.

### 3.3 The nine candidates, on the incidence series

| candidate | construction | value | weight |
|---|---|---|---|
| flat | `WK_CASES_INCIDENT` | 411.0 | 0.20 ← 0.21 |
| continuation | 411 × (411/426) | 396.5 | **0.04 ← 0.03** |
| level4 | mean of last 4 incident weeks | 432.5 | 0.15 ← 0.16 |
| level3 | mean of last 3 | 430.0 | 0.11 |
| trend4 | log-linear fit, 4 wk, one step on | 404.9 | **0.07 ← 0.06** |
| trend6 | 6 wk | 409.3 | 0.12 |
| trend8 | 8 wk | 421.8 | 0.13 |
| published | epiforecasts `results-3635`, week to 1 Jan | 460.0 | 0.05 |
| hub | 457.0 / 1.0679 | 427.9 | 0.13 |

Log-blend = **420.9**. The nine run 396.5 to 460.0, a span of **16 %** — the narrowest this file has
published; last run they ran 403 to 556, a span of 38 %. **The sources have converged**, mostly because
epiforecasts came down 21 % and the hub came down 3 %.

**Four weights move, each by one point.** When the nine rank oppositely on the two bases the evidence
does not support large moves, and the honest response is to nudge the candidates that won on the basis
this run **builds on** (incidence) while leaving alone the ones that won on the basis it **scores
against** (reported):

* **trend4 0.06 → 0.07.** Best of the nine on the incidence basis (+0.9 %). Its value also stops being
  an artefact this week: last run it was reading a strike-suppressed point as a trend and was trimmed
  for exactly that; the strike week has now rolled to the middle of its window.
* **continuation 0.03 → 0.04.** Second best on the incidence basis (+1.9 %) after being seventh of nine
  on the reported basis. It is still the lowest-weighted candidate because a two-point extrapolation is
  the most fragile construction in the set.
* **flat 0.21 → 0.20 and level4 0.16 → 0.15.** Both in the top half on the reported basis and the
  bottom half on the incidence basis. Trimmed by a point each because the level they revert to is a
  reported level that this run has decided contains a one-off.
* **level3, trend6, trend8 and hub all held.** level3 was the best of the nine on the reported basis and
  sixth on the incidence basis; trend6 and trend8 were mid-table on both, which is what a stable
  candidate looks like. **The hub's hold is now well earned** — its scored error fell 16.3 % → 12.5 % →
  2.4 %, it revised itself down in the right direction for a third consecutive round, its grid is this
  run's grid exactly, and thirteen teams are not one model. It is not *raised* because the better score
  comes partly from a conversion ratio this run itself changed.
* **published 0.05 held**, the only candidate not moved for score. Last of the nine on both bases for a
  fourth consecutive week. Against that: its new build is a different object — R_T 0.92 against 0.99,
  forecast 460 against 580, and a first horizon that scored 8.7 % high on the Friday grid rather than
  25–32 % high. **A source that moves 21 % between builds on six days of data is either correcting or
  unstable and this file cannot tell which**, so it is neither cut to zero nor raised.

**The onset-to-report conversion changed deliberately.** The hub's target is cases by **symptom-onset**
week; this run forecasts cases by **report** date. The previous three runs used the three most mature
onset weeks and the ratio drifted 0.9846 → 1.0266 → 1.0348 across vintages, because three weeks is too
few and those weeks were still filling in. This run uses the **eight** most mature weeks (all at lag
≥ 36 days at the 2026-12-27 vintage): **4,009 onset-week cases against 3,754 report-week cases =
1.0679**. The ratio exceeds one because the epidemic is declining — a case with onset in week *W* is
reported in *W* or later, so in a falling epidemic the report-week count sits below the onset-week
count. The three-week definition on this vintage would give 1.0416 and the four-week 1.0878, so 1.0679
sits inside the range its own neighbours bracket. **The consequence is disclosed**: the hub candidate is
427.9 where the three-week definition would have given 438.8 — a 2.5 % move on one candidate carrying
13 % weight, i.e. about 0.3 % on the published median.

### 3.4 `SHADE_SURVEILLANCE` = 0.962 (was 0.968)

A drag of 3.8 % rather than 3.2 %, and **the deepening is about the end of the window, not its
average**. The +1 week is Sunday 27 December to Saturday 2 January; the stoppage that defines it began
on Friday 25 December, so unlike last run the suppression is **in front of** the forecast.

*What justifies it* (all §1.7–1.9): the Beni surveillance posts at Mavivi, Oicha and Katsana are
**physically abandoned** — a harder fact than "a strike is reported", because the posts are not
staffed; Nord-Kivu's contact follow-up fell twelve points in one day; 300+ workers are out in Nizi and
Bas-Uélé's IPC supervisors and Tshopo's health workers are out too; Mutwanga's follow-up collapsed to
45.9 % and its case count froze for three days while its deaths kept rising; Ervebo vaccination has
stopped in Haut-Uélé and closed in Ituri, and Ituri lost drinking water at 21 points of control; eight
Ituri health zones have activities suspended and seven aid organisations have pulled back.

*What holds it back from 0.94*: the alert pipeline ran at 5,191 verified alerts a day **through
Christmas, up 2.6 %**, and 82.0 % of validated suspects were investigated on the anchor day; national
follow-up rose about three points and Beni's own rate rose 63.3 % → 71.6 %; 24-hour isolation rose
48.6 % → 59.7 %; Nord-Kivu's point-of-control completeness recovered 60.9 % → 87.0 % and
October–November arrears *were* paid; **the first observed day of the +1 week printed 59 cases**, the
highest since 24 December, which is not what a collapsing net looks like; and no new health zone for a
fifth week.

*Realised-drag check*, which is how this parameter is kept honest: the previous run's unshaded blend
was 448.3 and the observed **incident** week was 411, so the realised drag on the incidence basis was
**8.3 %**. Against the **reported** 445 it was **−0.7 %**, i.e. no drag at all. The true value is
somewhere between and 3.8 % is inside it, nearer the reported end because part of the 8.3 % is the step
down in level that the candidates have already absorbed.

### 3.5 `RESTATE_EVENT_P` = 0.25 — the new parameter, and the mirror of `STRIKE_CATCHUP`

The probability that a restatement event comparable to the Kayna/Alimbongo harmonisation lands in any
given forecast week.

*What it rests on.* **Two restatements in two audited weeks, of wildly different size**: 1 case
(Wapinda, 13 December) and 34 cases (26 December). Two observations cannot identify a rate, so the
parameter is set from the **pipeline** rather than from the frequency, and the pipeline is documented
and open: WHO AFRO SitRep 31 records that *"the national data-management pillar **began** harmonizing
and reconciling data with **Ituri and Tshopo** provinces"* — started, no figures, no date; INSP's own
reports flag *"écarts de compteurs entre tableaux"* and *"tableaux figés au 10/12 ou 19/12"* on most
days of the window; N°226 records *"la vulgarisation de la note circulaire sur les données de la
riposte"* in Ituri; and OCHA states in its own caveat that cumulative variations *"intègrent des
harmonisations rétrospectives"*. There is also a **named, bounded target sitting there**: the 493
unallocated Ituri deaths, frozen for fifty-one days. (Those are already inside the national total, so
reallocating them would *not* move the national chain — but the Ituri/Tshopo reconciliation that would
move them is the same exercise that could.)

A one-in-four weekly rate means **about one such event per month**, which is slower than the observed
two-in-two and faster than the one-in-seventeen the series' earlier audits suggest. It is a middle
position and it is named as a judgment.

```
RESTATE_EXPECTED_CASES  = 0.25 * 34 = 8.5     (+2.1 % on the week)
RESTATE_EXPECTED_DEATHS = 0.25 * 18 = 4.5     (+1.8 %)
```

The expectation is added to **every** horizon, not only +1, because the hazard is ongoing rather than a
backlog that arrives once. **Its lumpiness is priced separately, in `HOLIDAY_SHADE_SD`**: a
Bernoulli(0.25) × 34 is not a smooth +8.5 — three weeks in four it is zero and one week in four it is
+8 % on the week. A log-normal multiplier cannot reproduce that shape, but widening its spread does put
the right amount of mass in the upper tail, and the shape mismatch is stated.

**There is no `STRIKE_CATCHUP` this run, and its absence is deliberate.** Last run introduced a one-off
+3.0 % at +1 for confirmations deferred by a stoppage that had **ended** before the forecast week. This
run's stoppage **begins** inside the forecast week. There is nothing to catch up on; if anything the
sign is the other way, and that is already in `SHADE_SURVEILLANCE`. The catch-up from the 15–17 December
stoppage has been observed and is **inside** the anchor week's 411.

### 3.6 `HOLIDAY_SHADE` — tilt almost eliminated, spread widened

```
HOLIDAY_SHADE_BASE = [0.997, 0.998, 1.000, 1.000]
HOLIDAY_SHADE_SD   = [0.045, 0.040, 0.035, 0.030]
```

Phasing on DRC's official public-holiday list: +1 (27 Dec – 2 Jan) contains **New Year's Day, Friday
1 January**; +2 (3–9 Jan) contains **Martyrs of Independence Day, Monday 4 January**; +3 and +4 contain
none.

**The tilt goes 0.990 → 0.997 because the Christmas week has now happened and it contained no holiday
effect at all** (§1.10). The previous run assumed a 1.0 % drag for one public holiday and searched
fourteen SitReps for *"Noël"*, *"fêtes"*, *"férié"* and *"congé"* without a single hit; the week has now
confirmed the search. A residual 0.3 % is kept at +1 for New Year's Day because a single Friday holiday
plausibly costs a fraction of a day's confirmations, and 0.2 % at +2 for Martyrs' Day.

**The spread goes 0.035 → 0.045 at +1 and that is the substantive move**, for two reasons that both
belong here rather than in the latent level: (1) the restatement is a **Bernoulli, not a constant**;
(2) the **publication cadence is slipping measurably** — N°224 appeared on Boxing Day morning, N°226 on
28 December, N°227 on 28 December **without reaching the WordPress media index at all**, and N°228 does
not exist; per-province completeness failed on three separate tables inside the anchor week (Nord-Kivu
clinical and logistics, Haut-Uélé contacts, Bas-Uélé alerts). A system that is one to two days behind
and dropping provinces from individual tables has a wide, **two-sided** error: a report written late can
be *more* complete for its data date, not less.

### 3.7 The remaining parameters

| parameter | value | note |
|---|---|---|
| `G_LONG` | **−0.013** ← −0.012 | one tick; see below |
| `PHI` | 0.40 | held; measured lag-1 autocorrelation of weekly log growth is −0.29 all / −0.60 last 8 steps, i.e. *negative*, and is deliberately not followed |
| `TAU_DRIFT` | **0.145 held** | after two consecutive cuts |
| `SIGMA_LEVEL` | 0.100 | unchanged for fifteen runs |
| `NB_SIZE_CASES` | 110 | held |
| `NB_SIZE_DEATHS` | 125 | held |
| `LAG_W` | 0.45 | held |
| `SIGMA_OBS` | 0.11 | held |
| `N_PATHS` / `SEED` | 200,000 / 20261222 | |

**`G_LONG` = −0.013.** −1.3 %/week is a halving time of 53 weeks; over four weeks, compounded through
`PHI`, it moves the weekly count by about 1 %. The three independent descriptions of the underlying rate
have **diverged again, having agreed last run**, and the move is sized by that divergence: the
seventeen-week slope reads −0.96 %/wk reported and −1.11 %/wk incident; **epiforecasts reads
−4.3 %/wk** with R_T 0.92–0.94 and P(R_t>1) 0.35–0.40 and the summary *"0 of 8 provinces are more likely
than not to be growing"*; **the hub reads exactly flat** at R_t 1.0023. Last run these three said
−1.0 %, −0.4 % and +0.1 %, a span of 1.1 points; **they now say −1.0 %, −4.3 % and +0.0 %, a span of
4.3 points.** `G_LONG` moves **one tick toward epiforecasts rather than four**, because thirteen teams
with a 26 December data cut disagreeing with one model with an 18 December cut is not evidence that the
one model is right — and because epiforecasts' own growth-rate 90 % interval runs from −17.6 % to
+16.9 % a week, i.e. it is not claiming to know. It is not moved further negative because **WHO AFRO
says in terms that there has been "no sustained downward trend observed over the preceding ten
weeks"**; because the operational environment got worse inside the window; because holiday crowding is
documented and would appear at +2 and +3; and because Beni and Oicha are still adding and Nord-Kivu is
now 70 % of the incident epidemic with the worse of the two provinces' ascertainment.

**`TAU_DRIFT` held at 0.145.** A third cut is the obvious move — the model is 20 % wider than the
empirical spread — and it is **not taken**, for four reasons, three specific to this week: the
twenty-two pairs overlap in time so the effective sample is well below twenty-two; **the empirical
record does not yet contain the restatement process** (the anchor week moved 8 % on a single
data-cleaning exercise, and the +1…+4 window contains an open, undated Ituri/Tshopo reconciliation);
**the stoppage is live and its duration is unknown**; and the two R_t consensuses disagree by 4.3 points
of weekly growth, the widest gap this file has recorded. Some of the width is added **elsewhere**
instead — `HOLIDAY_SHADE_SD` rises to 0.045 at +1 — which widens the +1 distribution specifically, where
the restatement hazard lives, rather than every horizon. That is the right place for it: a restatement
is a reported-count event, not a change in the epidemic's rate, so it should not compound through `PHI`.

### 3.8 Deaths — `RATIO_0` is derived, not chosen

`RATIO_0` is computed as the value that reproduces an independently constructed death blend: the **same
nine candidates at the same weights** run on the **incidence** death series, times the same surveillance
shade, plus the death-side expected restatement.

| candidate | value | | candidate | value |
|---|---|---|---|---|
| flat | 253.0 | | trend6 | 258.8 |
| continuation | 262.3 | | trend8 | 267.7 |
| level4 | 260.0 | | published | 232.0 |
| level3 | 254.7 | | hub (derived) | 257.3 |
| trend4 | 238.4 | | | |

```
_death_blend   = exp(sum w_k log v_k) * 0.962          = 245.8
_death_uplift  = 1 + 4.5 / 245.8                       = 1.0183
_death_target  = 245.8 * 1.0183 * 0.997                = 249.6
_base1         = 0.45 * 445 + 0.55 * (413.4 * 0.997)   = 427.0
RATIO_0        = 249.6 / 427.0                         = 0.5845
```

The death candidates are run on the incidence death series (anchor 253) for the same reason as the case
candidates, and the expected restatement is added back on the death side **separately**, because the
observed restatement ratio (18 deaths per 34 cases = 0.53) is **not** the same as `RATIO_0` (0.58). The
difference is small and is named rather than netted.

Four facts behind the number:

* **The anchor week's own reported ratio rose sharply, 0.5738 → 0.6090**, reversing three consecutive
  falls and returning almost to the 0.6273 peak. It is **1.67 standard deviations** above the
  seventeen-week geometric mean of 0.5223 (log-sd 0.0918), against 1.13 sd last week. On the incidence
  basis it is higher still, 253/411 = 0.6156.
* **Composition explains about an eighth of it.** Nord-Kivu (cumulative CFR 57.5 %) went from 67.2 % to
  71.7 % of weekly cases and 65.7 % to 72.3 % of weekly deaths while Ituri (48.0 %) shrank; holding the
  two provinces' own ratios fixed, that shift alone raises the national reported ratio by about
  0.4 points against an observed rise of 3.5.
* **The rest is within-province and concentrated.** Beni alone added 135 cases and 89 deaths — a
  one-week ratio of 0.659 on 30 % of the national week, at a cumulative case-fatality of 65.5 %.
  **Mutwanga added 37 cases and 27 deaths (0.73) with its case count frozen for the last three days** —
  its deaths were being booked while its cases were not, a reporting asymmetry inside a single zone and
  exactly the kind of thing that moves this ratio.
* **Against all that: the community share of deaths fell, 64.5 % → 61.3 %.** Community deaths are
  swab-confirmed corpses that enter *both* counts on the same day, so a falling community share pushes
  the reported ratio *down*. This is the one indicator pointing the other way and it is why the
  derivation lands at 0.5845 rather than at the 0.61 the raw week would imply.

epiforecasts' own four-week death/case path at its 18 December cut (0.518, 0.504, 0.462, 0.488) sits
well below this value; that disagreement is disclosed rather than split — its denominator is a case path
12 % above this run's.

### 3.9 The published numbers

```
+1 LATENT path 404.9  (blend 420.9, surveillance shade 0.962, MU_DRIFT -0.01485)
REPORTED-COUNT MULTIPLIERS [0.9402, 0.9411, 0.9430, 0.9430] (sd [0.045, 0.040, 0.035, 0.030])
+1 central REPORTED cases 412.2 = 58.9/day
+1 central deaths 249.6  (RATIO_0 0.5845 on base 427.0)
```

| metric | type | +1 (2 Jan) | +2 (9 Jan) | +3 (16 Jan) | +4 (23 Jan) |
|---|---|---|---|---|---|
| cases | new, median | **411** | 405 | 400 | 396 |
| cases | new, 90 % | 289 – 578 | 258 – 633 | 241 – 663 | 229 – 680 |
| cases | cumulative, median | **14,493** | 14,901 | 15,305 | 15,704 |
| deaths | new, median | **249** | 239 | 236 | 233 |
| deaths | new, 90 % | 186 – 332 | 155 – 364 | 143 – 387 | 134 – 400 |
| deaths | cumulative, median | **7,363** | 7,604 | 7,841 | 8,077 |

**The +1 median is −7.6 % on the anchor's 445 and +0.0 % on the incident 411.** That is the whole
judgment of the run in one number: the forecast says the reported series falls back, and it falls back
because the thing that lifted it was a one-off, not because the epidemic is shrinking fast.

**And it has a check no previous run of this file has had.** 412 cases over seven days is **58.9 a
day**. The first day of the +1 week is already observed and it printed **59** (N°227, Sunday
27 December: 14,141 − 14,082 = 59 cases, 7,139 − 7,114 = 25 deaths; its stated 24h is 59 cases and 26
deaths, so there is a **−1 death restatement**, the first negative one in this record; province deltas
reconcile exactly — Ituri +12/+5, Nord-Kivu +46/+19, Haut-Uélé +1/+1). **One day against a seven-day
forecast is a coincidence, not evidence** — the daily lag-1 autocorrelation over the anchor week is
−0.59, so a high Sunday is routinely followed by a low Monday — but it is reported because it is the
only direct observation inside the forecast window that exists.

**Interval width across horizons.** The 90 % case interval widens from 289 at +1 to 451 at +4 and the
death interval from 146 to 266. Three mechanisms: the path-level drift `d` is drawn once and compounds
through `PHI`; `SIGMA_LEVEL` accumulates as a random walk; and the negative-binomial observation noise is
re-drawn each week. The widening is **asymmetric** — the upper tail grows faster than the lower —
because the model is multiplicative in logs, and the asymmetry at +1 is enlarged this run because
`HOLIDAY_SHADE_SD` carries the strictly-positive restatement hazard there.

---

## 4. Deliverable 2 — Turning points

### 4.1 The current dynamics, on the reported series

The spec is explicit that *"the regimes are defined on the reported series, so reporting artefacts can
change them"*, and each metric's regime is read from its own series. **The reported series is the one
that contains the restatement**, so this deliverable reads a week that went **up** where §3 builds on a
week that went **down**. That is correct rather than inconsistent, and it is the single most important
thing a reader of these numbers has to understand.

**New confirmed cases**, log steps over the series: +0.057, −0.233, −0.178, +0.189, −0.094, +0.094,
+0.065, −0.012, −0.105, +0.007, −0.024, +0.111, −0.122, +0.027, −0.057, **+0.041**. Nested windows
**−0.00230 / −0.01224 / −0.00629, mean −0.0069.** The current case regime on the reported series is a
decline of **0.69 % per week** — a third of last run's read of −2.27 %, because the four-week window has
gone from −4.29 % to −0.23 % as the strike week rolled to the middle of it and a +4.2 % week arrived at
the end. R_t proxy at a ~15-day serial interval: exp(−0.0069 × 15/7) = **0.985**. The three windows now
agree far better than last week, which is what happens when a shock moves out of the short window's
endpoint. On the **incidence** series the same three windows read −2.61 %, −2.36 % and −1.29 %, mean
−2.09 %, i.e. **three times steeper**; that alternative is not used for classification but it is why
§3's central path falls while this section's `continued_trend` region is centred on a nearly flat rate.

**New confirmed deaths.** Nested windows **−0.01371 / +0.01477 / +0.02212, mean +0.0077.**
Flat-to-mildly-rising, and barely moved (+0.55 % → +0.77 %), but its internal structure changed: the
four-week window went −0.49 % → −1.37 % while the eight-week went +1.02 % → +2.21 %. The short window is
reading the 276/266 pair rolling out; the long window is reading the 271 arriving. R_t proxy **1.017**.
Cases are negative on all three windows and deaths are negative on one of three; the mechanism is in
§3.8 — Nord-Kivu, whose cumulative case-fatality is 57.5 % against Ituri's 48.0 %, is now 72 % of the
week.

### 4.2 How the probabilities follow from the Numbers distribution

Each of the **same 200,000 paths** is classified at each horizon into exactly one of four regimes, on
the **net** change at the endpoint (never the extreme touched), with `continued_trend` tested first:

```
r   = log(W_h / W_0)                      net log change from the anchor week
g   = r / h                               realised average weekly log rate
band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
1. continued_trend   |g - G_NOW| <= band(h)
2. plateau           |r| <= PLATEAU_BAND
3. reacceleration    r > 0
4. peak_decline      r < 0
```

`TREND_BAND` is **recomputed, not chosen**: the four-way mean of 2 sd across the three nested window
slopes and 2 se of the six-week fit, per metric. This run it is **0.0250**, down from 0.0263, with
components cases 0.0100 / deaths 0.0379 (2 sd) and cases 0.0248 / deaths 0.0274 (2 se). **The two
metrics have swapped back**: last run the case windows disagreed most (0.0350) and the death windows
least (0.0182); this run the case windows agree to a hundredth — the tightest this file has recorded —
and the death windows disagree most. Both swaps are the same event seen twice: the 15–17 December
stoppage entering, then leaving, the endpoint of the four-week window. One shared band is used because
the spec asks for one classification rule, and the consequence is flagged in both directions: the shared
band is now **wider** than the case windows alone would justify and **narrower** than the death windows
would.

`SIGMA_OBS = 0.11` gives band(1) 0.1128, band(2) 0.0817, band(3) 0.0682, band(4) 0.0604. It is **held**
for a second run with a stronger case for it: the anchor week contains a documented 7.6 % restatement
and the week before it a documented 3–11 % stoppage — **two consecutive weeks in which the reported
count moved for non-epidemiological reasons.** `SIGMA_OBS` is exactly the parameter that protects
`continued_trend` from that, and raising it after the noise has been observed would be fitting the band
to the events it is meant to absorb.

**`plateau` is exactly 0.00 in all eight cells, and that is a derived consequence, not a choice.** For
cases, G_NOW = −0.0069, so the continued-trend region is [−0.1197, +0.1059] at h=1, [−0.1772, +0.1496]
at h=2, [−0.2253, +0.1839] at h=3 and [−0.2692, +0.2140] at h=4 — all **strictly containing**
|r| ≤ 0.10 and widening faster than it. For deaths, G_NOW = +0.0077 gives [−0.1051, +0.1205],
[−0.1480, +0.1788], [−0.1815, +0.2277] and [−0.2108, +0.2724] — again all strictly containing the
plateau region. **When the current trend is itself flat, a flat outcome is a continuation of that trend,
not a change of regime.** Last run cases had a small sliver (0.02 at +1) and deaths had the structural
zero; this run both have the structural zero, because the case regime moved from −2.27 % to −0.69 % a
week.

**And the asymmetry this creates at +1 is the other thing a reader must understand.** The +1 case median
is 411 against an anchor of 445, a net log change of **−0.080**, which sits *inside* `continued_trend`
but well left of its centre. So more of the path distribution falls out of the **left** edge
(r < −0.1197) than the right, and `peak_decline` is correspondingly elevated. **That is the correct
reading of the reported series**: this run forecasts that the reported count steps back down from a
restatement-inflated week, and on the reported series a step down *is* a decline, whatever its cause.
The alternative is published alongside: **on the incidence basis the +1 median is +0.0 % on the anchor
week and the same paths would classify overwhelmingly as `continued_trend`.** The spec's "up-then-down"
paths are still captured — they are classified on the net endpoint change, which for such a path is near
zero, and near zero is inside `continued_trend` for both metrics this run.

### 4.3 The published probabilities

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.38 | 0.62 | 0.00 | **0.43** | 0.19 |
| cases | +2 | 0.43 | 0.57 | 0.00 | 0.38 | 0.19 |
| cases | +3 | 0.48 | 0.52 | 0.00 | 0.35 | 0.17 |
| cases | +4 | 0.52 | 0.48 | 0.00 | 0.32 | 0.16 |
| deaths | +1 | 0.43 | 0.57 | 0.00 | **0.45** | 0.12 |
| deaths | +2 | 0.41 | 0.59 | 0.00 | 0.47 | 0.12 |
| deaths | +3 | 0.45 | 0.55 | 0.00 | 0.44 | 0.11 |
| deaths | +4 | 0.47 | 0.53 | 0.00 | 0.43 | 0.10 |

`continued_trend + any_substantial_change = 1` exactly, and `any_substantial_change` is the sum of its
three rounded components, by construction in `emit_turning_points`. The probabilities are **not
monotone** across horizons (deaths fall then rise), which the spec permits: these are point-in-time
classifications, not cumulative events. `continued_trend` **rises** with horizon on cases because the
band widens in absolute terms faster than the median's displacement from G_NOW accumulates.

---

## 5. Deliverable 3 — Spillover

### 5.1 The base rate

In the whole outbreak exactly **one** of the nine neighbours has confirmed a case: Uganda, whose own
outbreak ran May–July 2026 (20 confirmed — 15 imported from DRC and 5 locally acquired — plus 1
probable, and 2 deaths), declared over by WHO and Africa CDC on **27 August 2026**. The quantity this
deliverable uses is time since the **last confirmed case in a neighbour** (21 June 2026): to
26 December is 188 days, **twenty-seven consecutive weeks of neighbour-zero**, through the whole of the
outbreak's largest period. Re-verified against four independent trackers (US CDC 28 Dec, Africa CDC
24 Dec, ECDC 23 Dec, WHO AFRO SitRep 31), all of which list the same five entries and **no neighbour**.

**The single best piece of evidence for the base rate is new this run.** IOM's Multi-Country BVD
Situation Report 31 (7–13 December) publishes traveller screening and alert outcomes by country:

| country | screenings | outcome |
|---|---|---|
| South Sudan | 228,833 | 80 alerts → **zero verified or referred** |
| Ethiopia | 184,669 | **zero alerts** |
| Kenya | 97,904 | **zero alerts** |
| Burundi | 42,096 | **zero alerts** |
| **Uganda** | **not available** | **the one blank row** |
| DRC | 3,198,406 | 208 alerts, 50 verified, **one confirmed** |

**Across about 550,000 screenings in the neighbouring and at-risk countries that report, zero alerts
were verified anywhere outside DRC.** Cumulative since the outbreak began: 94.7 million screenings,
1,512 alerts, 75 confirmed cases detected, 374 deceased persons intercepted, 292 points supported. That
Uganda is the one blank row is itself a caveat and is carried as one.

**The non-neighbour episodes, updated.** **Kenya was declared Ebola-free on 23 December 2026** — the
previous run forecast this declaration for 23 December and it happened on 23 December — leaving **DRC as
the only country on earth with active BDBV transmission**. Nigeria declared over 7 December after one
Uganda-linked case, 62 contacts, zero secondary cases. France one case; EU/EEA four in all, all
healthcare or humanitarian workers. **A fifth importation event that appears in no country table**:
WHO's RRA v3 records a Congolese national who travelled DRC → Uganda → **United Arab Emirates** →
Uganda; the case was counted as Ugandan and the UAE had no secondary cases — recorded here because it
demonstrates the air-transit pathway the land-border arithmetic does not capture. **Israel** investigated
a *suspected* case around 25 December in a traveller returning from the Uganda–DRC border area; its
Health Ministry stated no confirmed case has been diagnosed — an alert data point only.

Together these remain the strongest argument for keeping `local_transmission` well below
`imported_case`: **four importations into BDBV-naive countries (Kenya, Nigeria, France, UAE) produced
local transmission in exactly one**, and all four were detected and contained.

### 5.2 How the DRC trajectory enters each neighbour

Answered province by province from the **same zone deltas** §1.6, §3 and §4 use:

* **Uganda** ← Nord-Kivu corridor: **286 incident cases, 69.6 % of the incident national week** (was
  67.2 %), 40.9/day against 41.0. **Beni alone took 135 cases (30 % of the week) and Oicha accelerated
  40 %.** Mutwanga, the Mpondwe/Kasindi border zone, took 37 (was 45) **but its case count froze for
  three days while its deaths rose 12 and its contact follow-up halved to 45.9 %.** Uganda-facing Ituri
  took **zero**, against one last week. **And the DRC-side screening on that exact axis is gone: the
  Mavivi, Oicha and Katsana posts are abandoned.**
* **South Sudan** ← Haut-Uélé: **4 cases** (was 6, was 11). **The two zones on the border, Dungu and
  Gombari, took zero for a fourth consecutive week.** But Haut-Uélé's Ervebo stock is exhausted, Rungu's
  follow-up is 45.6 % with 99 contacts never seen, and the province transmitted no contact data at all
  on the anchor day amid ADF-driven displacement.
* **CAR** ← Nord-Ubangi / Bas-Uélé / Sud-Ubangi: **zero**, and all three are past or near clearance (45,
  78 and 95 days). **But MSF ends its activities in Yakoma and Wapinda on 31 December**, inside the +1
  week, on that border.
* **Rwanda** ← Rwanda-facing Nord-Kivu (Kibirizi, Goma): **zero**, both frozen at one case. The
  Butembo–Lubero axis **halved**, 60 → 35. Sud-Kivu zero for thirty weeks. **Against that**: the
  Kayna/Alimbongo harmonisation revealed those two southern-axis zones at 20 and 22 cases rather than 3
  and 6.
* **Republic of the Congo** ← **Tshopo restarted**: +4 cases and +3 deaths after weeks frozen, with
  three community deaths confirmed at Kabondo (AS Gloria) on 22 December and Tshopo case n°128 at
  **Makiso-Kisangani, the Kisangani river-port zone**, on 24 December — precisely the corridor RRA v5
  names for the Republic of the Congo.
* **Burundi** ← Sud-Kivu: **zero**, transmission interrupted since 29 May; 42,096 IOM screenings produced
  zero alerts. The Gatumba crossing closed 30 Nov – 2 Dec **and reopened**, and the closure was
  **security-driven, not Ebola-driven**.
* **Tanzania / Zambia / Angola** ← no affected province adjoins any of them.

**The pattern has changed from last week**: last week every border except Uganda's went quieter. **This
week Uganda's is flat-but-degraded and the Republic of the Congo's is the one that got louder.** Two
hazards are raised, six trimmed, one held.

### 5.3 Mechanics

```
h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
```

evaluated on the **same simulated case paths** as Numbers and Turning points, so the reacceleration
paths of §4 are exactly the paths on which every neighbour's importation hazard is highest. **That
shared driver is the dependence assumption behind `ANY_NEIGHBOUR`**, which is computed as the
**path-fraction with at least one neighbour event**, not from an independence product — it therefore
respects max p_i ≤ ANY ≤ min(1, Σ p_i) automatically. (ANY is additionally clipped to the bound computed
from the **rounded** per-neighbour values it is published alongside, because nine values of
~0.001–0.003 can lose up to 9 × 0.0005 to rounding.)

`EXPOSURE_ELASTICITY = 0.60`, **held** after three consecutive cuts, and the hold is evidenced: the
national incident week fell 3.5 % and the corridor fell 0.3 %, so the two moved in the **same
direction** for the first time in four weeks. The corridor's share still rose, so the divergence has
paused rather than closed — which is why the elasticity is held rather than restored.

`LOCAL_LAG_WK = 2.0` — one serial interval (~14–15 days) plus the confirmation delay. Local transmission
is modelled **conditionally on importation**: at the importation week two things are drawn **once**
(whether this importation ever produces a confirmed locally acquired case, Bernoulli with probability
`LOCAL_GIVEN_IMPORT`, and how long that takes, Exponential with mean `LOCAL_LAG_WK`), so
P(local by +k) ≤ P(import by +k) by construction and is non-decreasing in k.

### 5.4 The hazards

| # | neighbour | weekly hazard | change | driver |
|---|---|---|---|---|
| 1 | Uganda | **0.0632** | +4.5 % | abandoned Beni posts; Mutwanga frozen cases with rising deaths; Beni 30 % of the week |
| 2 | South Sudan | **0.0214** | −3.6 % | Haut-Uélé 4 cases; Dungu/Gombari zero for a fourth week |
| 3 | CAR | **0.0170** | −5.6 % | three provinces at 45/78/95 days; CAR readiness 50 % → 76 % |
| 4 | Rwanda | **0.0118** | −1.7 % | axis halved, but the harmonisation revealed hidden southern transmission |
| 5 | Republic of the Congo | **0.0094** | **+10.6 %** | **Tshopo restarted at Kabondo and Makiso-Kisangani** |
| 6 | Burundi | **0.0064** | −3.0 % | Sud-Kivu zero for thirty weeks; 42,096 screenings, zero alerts |
| 7 | Tanzania | **0.0039** | −2.5 % | elapsed zero only |
| 8 | Zambia | **0.0023** | −4.2 % | elapsed zero only |
| 9 | Angola | **0.0021** | held (6th run) | no affected province adjoins |

**Uganda +4.5 %, and the reason is the abandoned posts rather than the case count.** The corridor itself
was flat (287 → 286, 41.0 → 40.9 a day) and Mutwanga's own count fell 45 → 37; on incidence alone this
hazard would be trimmed. Three facts override that: (a) **the DRC-side screening on the Beni–Oicha axis
is physically absent** — the mechanism this hazard models is an infected traveller crossing undetected,
and the detection layer on that road has been removed; **no previous run has had a fact this directly on
the causal path**; (b) Mutwanga's case count froze while its deaths rose and its follow-up halved, and it
holds 26 % of Nord-Kivu's unseen contacts to Beni's 47 % (1,567 people); (c) epiforecasts puts Katwa,
Kalunguta, Mutwanga and Oicha — all corridor zones — at P(R>1) of 0.42–0.54, its four highest.

*What holds the raise to 4.5 % and not 20 %*: the formal border remains restricted (suspended since
27 May 2026, cargo only, markets and public transport suspended); **Uganda's November measures are still
in force and are severe** — mass gatherings stopped in 34 high-risk border districts, 21 days of
quarantine for returnees, prosecution for illegal crossing, a mandatory passenger locator form, and a
ban on day scholars crossing — with a **sourcing correction**: these appear on Uganda's MoH site with a
19 December listing date, but **the PDF itself is dated 19 November 2026** and matches contemporaneous
reporting of 20 November, so they are November measures still in force, **not a new December
escalation**, and this file does not count them twice; the Uganda side is staffed even where the DRC
side is not (IFRC, 27 December: Uganda Red Cross screening and IPC at **Mpondwe** with 853 trained
volunteers across 23 branches in ten border districts and 14 ambulances deployed; UNICEF documents
temperature checks at Aporus and Busunga on 18 December; IOM has 48 MoH screeners at Entebbe); the Lake
Albert / West Nile channel is silent; and twenty-seven consecutive weeks of neighbour-zero.

*Against those*: the ~32 porous footpath crossings beside the closed Mpondwe post and roughly 300
informal contraband routes in Kasese alone; ~670,240 DRC refugees already in Uganda; Mpondwe market
drawing up to ~20,000 people on market days; **~1,000 outbound international movements a day originating
in health zones with new cases** (IOM DTM, 2–29 November: 3,245,441 crossings, 9 % from a zone with new
cases to one without, **1 % from a zone with new cases destined for outside DRC**); Uganda operating
treatment units inside DRC with personnel rotating home; **a diplomatic rift between Kampala and
Kinshasa since late November**; and Uganda being the one country with no screening data in IOM's table.

*Level check*: 0.0632/week gives P(import by +4) ≈ 0.225, and at twenty-seven weeks of observed zero,
exp(−27 × 0.0632) = 0.181 — the observed record remains consistent with this hazard, though it is
getting harder to sustain, **and that tension is stated rather than resolved by fiat**.

**Republic of the Congo +10.6 %, the largest proportional move of the nine**, on Tshopo's restart at
exactly the corridor RRA v5 names. *What holds it to one notch and not three*: the absolute numbers are
tiny (125 cumulative in a province of 2.6 million); epiforecasts puts Tshopo at P(R>1) = 0.03, its
lowest province; and **Tshopo has just imposed the only new travel control any actor announced in the
window** — from 24 December, travellers leaving affected areas of Tshopo via Kisangani International
Airport and the river ports must present to health services at least 24 hours before boarding, with an
official health certificate, and contacts under surveillance are barred from boarding (Radio Okapi,
25 December). That is a counter-measure aimed precisely at the corridor this raise is about.

**CAR −5.6 %, the largest cut**, evidenced from both sides: zero cases from the three facing provinces
for a second week at 45/78/95 days since their last case, and **WHO AFRO's feature of 22 December**
reporting readiness 50 % (May) → **76 %** (October), 47 suspected cases all negative, 40 border screening
points operational, **three treatment centres meeting standard with Ugandan experts supporting**, >350
health professionals trained, and Institut Pasteur de Bangui able to run up to 1,500 Bundibugyo tests.
*What stops a larger cut*: **MSF ends its activities in Yakoma and Wapinda on 31 December**, inside the
+1 week; only 12 of 160 informal crossings are monitored; facilities at Banangui and Tabane were looted
after operations of 7–10 December; CAR's RCCE reach was **76 people** in IOM's reporting week, by far the
lowest of any country; and WHO put US$5.2m into it.

**Rwanda −1.7 %, the smallest trim, and the smallness is the judgment.** On incidence alone Rwanda
deserves a larger cut. **What stops it is the harmonisation itself**: Kayna and Alimbongo, both on the
southern axis toward Rutshuru, were understated by 6.7× and 3.7×. That is measured evidence that this
file's read of the southern axis was too low, arriving in the same week that the axis's reported
incidence halved. The two cancel almost exactly. Rwanda also has **the biggest evidence gap of the
nine**: its Ministry of Health has published no Ebola item since 16 June 2026. Its WHO readiness score of
94 % is the highest of the nine. The Nature model puts Rwanda in its high-importation group while the
Lancet model rates it **low**; this file splits that disagreement.

### 5.5 `LOCAL_GIVEN_IMPORT` — two values move, seven held

CAR 0.62 → **0.60** (readiness 50 % → 76 %, three treatment centres to standard with Ugandan experts,
>350 staff trained, 1,500-test laboratory capacity — **CAR was the weakest of the nine on WHO's Q3 score
and is no longer**; it stays first because the Nature model still names it among the three largest
readiness gaps, WHO's stated gaps are funding and water/handwashing in health centres, only 12 of 160
informal crossings are monitored, and two facilities were looted). Rwanda 0.34 → **0.32** (a
WHO-supported **full-scale cross-border simulation exercise at Gatuna/Katuna**, and IFRC's **Rwanda BVD
Readiness DREF final report (MDRRW027) published 22 December** — a completed, closed-out readiness
operation; Rwanda already had the highest WHO readiness score of the nine and now has a tested
cross-border protocol — **it becomes the lowest of the nine**). Held: South Sudan 0.58, Burundi 0.56, RoC
0.53, Angola 0.45, Uganda 0.37, Zambia 0.33, Tanzania 0.33.

**The ordering is almost the reverse of the importation ordering**, and that inversion is the substantive
point of this deliverable: the countries most likely to receive a case are not the ones best able to hold
it. *Counter-evidence carried rather than netted*: the Uganda–Rwanda joint simulation **found real gaps**
— officials lacked direct contact details for their counterparts across the border, and evacuation,
sample collection and sample preservation all remain problems. **Rwanda is cut for the exercise having
happened, not for it having gone well.**

### 5.6 The published probabilities (cumulative, non-decreasing)

| neighbour | imported +1 | +2 | +3 | **+4** | local +1 | +2 | +3 | **+4** |
|---|---|---|---|---|---|---|---|---|
| Uganda | 0.058 | 0.113 | 0.165 | **0.214** | 0.009 | 0.022 | 0.037 | **0.054** |
| South Sudan | 0.020 | 0.040 | 0.059 | **0.078** | 0.004 | 0.012 | 0.021 | **0.031** |
| Central African Republic | 0.017 | 0.032 | 0.048 | **0.063** | 0.004 | 0.010 | 0.017 | **0.025** |
| Rwanda | 0.012 | 0.023 | 0.034 | **0.045** | 0.001 | 0.004 | 0.006 | **0.009** |
| Republic of the Congo | 0.009 | 0.018 | 0.027 | **0.035** | 0.002 | 0.005 | 0.009 | **0.013** |
| Burundi | 0.006 | 0.012 | 0.018 | **0.024** | 0.001 | 0.003 | 0.006 | **0.009** |
| Tanzania | 0.004 | 0.007 | 0.011 | **0.015** | 0.000 | 0.001 | 0.002 | **0.003** |
| Zambia | 0.002 | 0.004 | 0.006 | **0.009** | 0.000 | 0.001 | 0.001 | **0.002** |
| Angola | 0.002 | 0.004 | 0.006 | **0.008** | 0.000 | 0.001 | 0.002 | **0.002** |
| **ANY_NEIGHBOUR** | **0.123** | **0.231** | **0.324** | **0.406** | **0.021** | **0.058** | **0.098** | **0.140** |

Bounds at +4: max p_i = 0.214 ≤ ANY = 0.406 ≤ min(1, Σ p_i) = 0.491. ✔ `local ≤ imported` holds in every
one of the 40 pairs. ✔ Non-decreasing across +1…+4 everywhere. ✔

### 5.7 Drivers that could not be assessed

No neighbour publishes a numeric importation probability of its own except South Sudan's WHO AFRO 99 %
(October, cumulative and open-ended, so not usable as a hazard). The Lancet Infect Dis per-country
12-week probabilities (Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %, Burundi 2.0 %) remain
**second-hand**: thelancet.com returned HTTP 403 again. WHO's Q3 readiness table is four months old and
only one entry (CAR) has been superseded. WHO AFRO's Q4 recategorisation "by priority based on regional
cross-border risk modelling" **is not published**, so it cannot differentiate the nine. **No Ministry of
Health of Rwanda, Burundi, Tanzania, Zambia, Angola or the Republic of the Congo published any December
2026 Ebola statement that could be found.** Uganda reports no screening data to IOM. There is no
published count of informal-crossing volumes for any border except Uganda's.

---

## 6. Deliverable 4 — Underreporting (present-state nowcast)

### 6.1 Construction

One reporting-rate distribution per metric, given as (median, lo90, hi90) and expanded to the 19
quantiles by a **split logit-normal** — a normal on the logit scale with different standard deviations
below and above the median. A two-parameter family cannot honour a median and *both* 90 % bounds at
once, and the evidence is genuinely asymmetric (the upside is bounded by 1, the downside is not bounded
away from 0). The family is monotone in q by construction, lives in (0,1) by construction, and reproduces
all three inputs to machine precision. The other two published quantities are **exact monotone decreasing
transforms**, so their quantile columns flip sides:

```
underreporting_rate[q]   = 1 - reporting_rate[1-q]
underreporting_factor[q] = 1 / reporting_rate[1-q]
```

Reports still pending are **not** underreporting — they belong to deliverable 5.

### 6.2 The inputs — both medians held, both bands widened

```
cases  (0.385, 0.232, 0.670)        median HELD, hi90 0.660 -> 0.670
deaths (0.510, 0.325, 0.785)        median HELD, lo90 0.330 -> 0.325
```

**This is the first run in this series to hold both medians, and holding is a decision with a reason.**
The four tracked indicators split **two–two for the first time** (table in §1.7), and the two that
improved did so *inside* the week while the week *ended* with a new stoppage. By 27 December Nord-Kivu's
follow-up had fallen from 77.4 % to 65.4 % and the Beni posts were abandoned. A nowcast keyed to
26 December has to carry both the in-week recovery and the end-of-week collapse, and they genuinely
cancel.

*For raising the case rate*: contact follow-up recovered about three points like-for-like and Beni's own
rate rose 63.3 % → 71.6 %; **24-hour isolation rose 48.6 % → 59.7 %**, the largest one-week gain recorded
here; 82.0 % of validated suspects were investigated on the anchor day against 79.6 %; the alert pipeline
grew 2.6 % through Christmas; **epiforecasts' `p_drc_national` moved up again, median 0.5647 → 0.588**;
and — **a genuinely new argument** — **the harmonisation itself is evidence for a higher reporting
rate**: thirty-three cases in two zones that had been carried at a sixth and a quarter of their true
value were *booked*. Cases that eventually arrive are **late reports, not never-reports**; they belong to
deliverable 5. Every such event moves mass from "never reported" to "reported late" and therefore raises
this deliverable's quantity.

*For cutting it*: **Nord-Kivu's pooled positivity rose again, 13.7 % → 16.9 %, on a smaller sample
count** — two consecutive rises on falling volume is what a net losing ground looks like; the post-mortem
share of cases rose again, 37.0 % → 37.7 %, an indicator WHO AFRO constructs itself and calls *"a
deterioration of case detection that is independent of the quality of care in treatment centres"*; the
composition effect continued (Nord-Kivu relative ascertainment 0.64–1.04 against Ituri's 0.78–1.16, and
Nord-Kivu's share went 67.2 % → 69.6 %); the surveillance environment at the end of the window is the
worst it has been; and IRC's 45 % of households delaying or avoiding care out of fear stands.

**A new external bracket arrived that sits almost exactly on 0.385.** The US CDC CFA technical brief
finds **76 % of accepted trajectories had overall detection of 20–40 %**, and Africa CDC said 30–40 %.
**0.385 is at the top of the band CDC calls most likely and inside Africa CDC's range.** For eight runs
this file's case median had no independent bracket from below; it now has two, and they agree with it.

The band is widened **upward only** because the model evidence is the thing that moved and it moved up:
epiforecasts' `p_drc_national` median of 0.588 and its 30 % CrI lower bound of 0.525 both need to sit
inside the published distribution. Its onset-curve "median modelled ascertainment" is a different and
lower quantity, 90 % 0.270–0.542 and 30 % 0.364–0.431, which brackets 0.385 almost exactly. **The same
model still supports two readings that differ by 0.20**, and this run sits on the lower one while
widening the tail toward the higher one.

The historical anchors are unchanged and still uncomfortable: Bundibugyo 2007 implies a reporting rate
near 0.79–0.85 and the 2018–2020 comparators are EWARS sensitivity 84.6 % and a fitted multiplier of
1.00. **The zone-level EWARS figures remain the warning rather than the reassurance**: 94.8 % in Beni but
**64.3 % in Oicha and 54.9 % in Mutwanga** — and Oicha accelerated 40 % this week while Mutwanga's
follow-up halved.

**Deaths.** The community share of deaths fell 64.5 % → 61.3 %, the one clearly favourable
death-detection signal: proportionally more deaths occurred in treatment centres, where they are counted
promptly and completely. WHO's Director-General's *"six in ten deaths occur outside treatment centres"*
now matches the INSP split almost exactly. Against that, epiforecasts' `death_confirmation` **moved
down** (90 % 0.265–0.680 → 0.251–0.651; 30 % 0.380–0.474 → 0.364–0.460); composing it with
`death_ascertainment` at their 30 % midpoints gives a death reporting fraction near **0.36**, well below
0.510, and the lo90 is widened 0.330 → 0.325 to carry that reading. (`death_ascertainment` itself remains
**prior-dominated** — its posterior 90 % of 0.795–0.950 is essentially its Normal(logit(0.9), 0.5) prior —
and the correction made two runs ago stands: it is not used as evidence.) Two operational facts cut the
other way and are why the median does not move down: Tshopo swabbed **2 of 14 bodies** on 13 December
because families refused, and MSF reports nearly two thirds of Butembo-area deaths occur in communities.

### 6.3 The coherence constraint

With medians (r_c, r_d), the implied **true** case-fatality ratio is

```
(D/r_d) / (C/r_c) = reported CFR * (r_c / r_d) = 0.5052 * 0.7549 = 0.3813
```

The sequence of r_d/r_c across runs is 1.671 → 1.646 → 1.570 → 1.488 → 1.444 → 1.397 → 1.338 → 1.329 →
1.325 → **1.325**, i.e. **it has stopped narrowing after nine consecutive falls**, because both medians
are held. That is the right behaviour: the ratio narrowed while the evidence moved in one direction and
it stops when the evidence splits.

**It is still bracketed from both sides, and the gap to the upper bracket has narrowed again**: above the
only BDBV clinical estimate that exists (Bundibugyo 2007 adjusted CFR **31.4 %**, 95 % CrI 21.8–42.8) and
below epiforecasts' structural CFR of **0.5195** (90 % 0.40–0.62). The gap to epiforecasts' 90 % lower
bound has gone 0.031 → 0.023 → **0.019**. What would close it completely, stated plainly: either case
reporting is higher than 0.385, or death reporting is lower than 0.510, or the structural CFR is at the
bottom of its interval. Note also that epiforecasts publishes a **delay-corrected confirmed CFR of
48.3 %** (90 % 45.3–51.2 %), a different quantity, consistent with the reported 50.5 %; and the WHO
Director-General's 20 December statement — *"with timely care, survival rates can reach 80 %"*, i.e. a
CFR near 20 % — is a fourth benchmark, the lowest of all, and a statement about care under good
conditions rather than about this outbreak's average.

### 6.4 The published values

| metric | quantity | lo90 | median | hi90 |
|---|---|---|---|---|
| cases | reporting_rate | 0.232 | **0.385** | 0.670 |
| cases | underreporting_rate | 0.330 | **0.615** | 0.768 |
| cases | underreporting_factor | 1.49 | **2.60** | 4.31 |
| deaths | reporting_rate | 0.325 | **0.510** | 0.785 |
| deaths | underreporting_rate | 0.215 | **0.490** | 0.675 |
| deaths | underreporting_factor | 1.27 | **1.96** | 3.08 |

Coherence is exact by construction: `underreporting_rate` lo90 = 1 − `reporting_rate` hi90
(1 − 0.670 = 0.330 ✔), `underreporting_factor` lo90 = 1 / `reporting_rate` hi90 (1/0.670 = 1.49 ✔), and
medians map to medians (1 − 0.385 = 0.615 ✔, 1/0.385 = 2.60 ✔).

### 6.5 Signals that could not be assessed

The list has **not shortened**. The proportion of new confirmed cases arising among registered contacts
is **not published by anyone** for the current period — the most recent figure of any kind is WHO's
*"only 8–16 % over six epi weeks"* in RRA v5 and CDC's *"15–20 % as of 12 July"* — and it is the single
most informative missing indicator. No national count of contacts lost to follow-up is published (only
the Beni and Mutwanga zone figures). **No serosurvey and no capture–recapture study exists for this
outbreak** (searched Europe PMC, 2026-05-01 to 2026-12-29, 117 hits, none an infection-prevalence
survey). No line list with onset dates is published by INSP itself.

---

## 7. Deliverable 5 — Late reporting (recent-week backfill)

### 7.1 The two-basis trap

**(a) Report-date basis.** Right-truncation of a *completed* week is ~zero, **but it is not exactly zero
and this week proves it in the other direction**: the anchor window contained **34 cases and 18 deaths of
restatement**. Those are *retrospective additions to earlier cohorts*, not late reports of the anchor
week, so they belong to deliverable 1's level and to this deliverable's *prior* cohorts, not to the
cohort measured here. **(b) Occurrence basis** (symptom onset / date of death) — what the spec asks for —
*is* right-truncated, severely. The cohort is the cases (by onset) and deaths (by date of death) in the
seven days ending **26 December** that **will eventually be reported as confirmed**; never-reported cases
are not in the denominator, so this deliverable is pure delay. **The two bases are different objects and
deliverables 1 and 5 do not share a correction.**

### 7.2 The three estimators

**(1) Chain ladder on the 13-vintage triangle, weight 0.55** (was 0.60). The hub's
`target-data/time-series.csv` is self-versioning and carries thirteen dated `as_of` vintages, each a full
restatement by onset week. Vintages fall on Sundays and onset weeks end on Saturdays, so the lag takes
the values 1, 8, 15, 22, 29, 36 days — **exactly the wk+0…wk+4 grid this deliverable publishes.**

The national triangle (last eight vintages):

| week end | 11-08 | 11-15 | 11-22 | 11-29 | 12-06 | 12-13 | 12-20 | 12-27 |
|---|---|---|---|---|---|---|---|---|
| 2026-10-24 | 482 | 496 | 528 | 539 | 540 | 542 | 542 | 544 |
| 2026-10-31 | 349 | 411 | 468 | 484 | 488 | 496 | 496 | 501 |
| 2026-11-07 | 68 | 279 | 418 | 445 | 458 | 466 | 478 | 481 |
| 2026-11-14 | | 90 | 361 | 467 | 482 | 495 | 502 | 509 |
| 2026-11-21 | | | 127 | 407 | 485 | 504 | 515 | 529 |
| 2026-11-28 | | | | 149 | 362 | 440 | 460 | 469 |
| 2026-12-05 | | | | | 117 | 389 | 461 | 500 |
| 2026-12-12 | | | | | | 108 | 317 | 422 |
| 2026-12-19 | | | | | | | 108 | 382 |
| **2026-12-26** | | | | | | | | **130** |

Volume-weighted development factors (first seven): **3.1036, 1.2605, 1.0565, 1.0291, 1.0139, 1.0092,
1.0034**. Their product is 4.3671, so a cohort is 1/4.3671 = **22.90 %** complete one day after its week
ends, against 23.65 % last vintage — **the pipeline got slightly slower.**

| | wk+0 | wk+1 | wk+2 | wk+3 | wk+4 |
|---|---|---|---|---|---|
| national | 0.2290 | 0.7107 | 0.8958 | 0.9464 | 0.9740 |
| **Ituri** | 0.3116 | 0.7617 | 0.9169 | 0.9618 | 0.9892 |
| **Nord-Kivu** | 0.1626 | 0.6504 | 0.8650 | 0.9203 | 0.9526 |
| **mix-adjusted (NK 0.700)** | **0.2073** | **0.6838** | **0.8806** | **0.9327** | **0.9636** |
| `MIX_ADJ` | 0.9053 | 0.9622 | 0.9830 | 0.9855 | 0.9893 |

**The province gap is now enormous and it is why the mix adjustment matters more than last run.** At one
day Ituri is 31.2 % complete and Nord-Kivu 16.3 %; at fifteen days 91.7 % against 86.5 %; and **Nord-Kivu
is still only 95.3 % complete at twenty-nine days against Ituri's 98.9 %.** Concretely, the onset week
ending 19 December went **57 → 276 in Nord-Kivu** between the 12-20 and 12-27 vintages (×4.8) against
**51 → 101 in Ituri** (×2.0). The adjustment is **−9.5 % at wk+0** (against −8.0 % last run) and −3.8 %
at wk+1 (against −1.6 %).

**The cohort's Nord-Kivu share is 0.700 from the hub's own lag-1 vintage (91 of 130) and 0.696 from
INSP's incident week (286 of 411) — two independent data systems agreeing to four thousandths**, which is
what makes the mix adjustment safe to apply.

**(2) epiforecasts' fitted delay, weight 0.27** (was 0.25). Its 18 December build publishes, as a direct
quantity, the *"share of eventual reports arriving within 7 days (median onset date)"*: 90 % CrI
0.518–0.583, 30 % CrI 0.544–0.560. **The 30 % midpoint, 0.552, is used as a single anchor** and a gamma
body with the line-list's own coefficient of variation (0.82) plus a 5 % exponential tail of mean 40 days
is solved to reproduce it exactly: mean 7.57 days, F(7) = 0.5522. Cohort completions **0.2762, 0.7175,
0.8926, 0.9511, 0.9711**. *The weight rises* because this is now a **published scalar** rather than a
convolution this file performed itself. *It is still capped at 0.27* because it measures the filling-in
of a published epi-curve raster and **INSP stopped printing the symptom-onset epidemic curve around
SitRep 189** — so this estimator is fitting a series its own source no longer publishes, and has been for
six weeks.

**(3) The hub's published line-list delays, weight 0.18** (was 0.15).
`auxiliary-data/weekly-reporting-delays-by-province.csv` at `as_of 2026-12-27` carries **11,905 rows**
(11,481 last vintage, a 3.7 % larger sample). Restricted to onset weeks from 1 November:

| province | n | median | mean | p75 | p90 | share ≤7 d |
|---|---|---|---|---|---|---|
| Nord-Kivu | 1,366 | 5 | 6.19 | 8 | 12 | 0.717 |
| Ituri | 1,008 | 5 | 5.63 | 8 | 13 | 0.730 |
| Haut-Uélé | 148 | 5 | 5.86 | 8 | 11 | 0.696 |
| Tshopo | 25 | 5 | 4.60 | 7 | 8 | 0.880 |

**The provinces' clinical delay distributions are essentially identical — all four medians are 5 days —
which is the proof that the Nord-Kivu/Ituri gap in (1) is pipeline lag reaching the hub and not a longer
clinical delay.** That is why the mix adjustment is applied to the chain ladder and **not** to this
estimator. A gamma-plus-tail mixture fitted by grid search to the pooled statistics (median 5, mean 5.95,
p75 8, p90 12.5) gives mean 6.0, cv 0.76, tail weight 0.000 — reproducing median 4.89, mean 6.00, p75
8.15, p90 12.08 — and cohort completions **0.3390, 0.8392, 0.9706, 0.9951, 0.9992**. It is
right-truncated by construction, so it is an **upper bound on speed** and keeps the smallest weight.

### 7.3 The blend, and a cross-check that no longer agrees

```
wk+0  0.55 x 0.2073 + 0.27 x 0.2762 + 0.18 x 0.3390 = 0.2496
wk+1  0.55 x 0.6838 + 0.27 x 0.7175 + 0.18 x 0.8392 = 0.7209
wk+2  0.55 x 0.8806 + 0.27 x 0.8926 + 0.18 x 0.9706 = 0.9000
wk+3  0.55 x 0.9327 + 0.27 x 0.9511 + 0.18 x 0.9951 = 0.9489
wk+4  0.55 x 0.9636 + 0.27 x 0.9711 + 0.18 x 0.9992 = 0.9720
```

Last run's target was 0.2307, 0.7306, 0.9174, 0.9610, 0.9811. **The new one is faster at wk+0
(+1.9 points) and slower everywhere after (−1.0 to −1.7 points)** — more arrives immediately and more
drags past four weeks. Both legs come from the same source: the chain ladder's tail got heavier because
Nord-Kivu, now 70 % of the cohort, keeps accruing past 29 days where Ituri does not. **The share still
missing after four weeks goes 1.9 % → 2.8 %.**

**The independent cross-check no longer agrees, and that is disclosed rather than split.** The hub's
thirteen models nowcast the anchor onset week at a median-of-medians of **450** (pooled median 458); the
2026-12-27 vintage has **130** reported. 130/450 = **0.2889**, or 130/458 = 0.2838, against this run's
blended wk+0 target of **0.2496**. **Last run the same comparison agreed to 0.0024; it now differs by
0.034–0.039.** Which is right? The evidence is genuinely split and both cases are put:

* **For the crowd**: on the previous cohort (onset week ending 12 December) the crowd nowcast 475 and the
  mix-adjusted chain ladder now implies 422/0.8806 = **479** — agreement to 0.8 %. The crowd has been
  right once, recently, on a mature cohort.
* **Against the crowd**: on the cohort ending 19 December the crowd nowcast 441, and that cohort has
  **already reached 382 at lag 8 days**. 441 would require a lag-8 completeness of **0.866** against a
  historical 0.65–0.78. **The crowd's 441 is almost certainly too low**, and a crowd that under-nowcasts
  the denominator necessarily over-states the already-reported fraction.

The chain ladder keeps the largest weight but is **cut 0.60 → 0.55**, and the spreads are **not**
narrowed, so the crowd's reading sits inside the published interval: an already-reported fraction of
0.289 is near the 83rd percentile of 1 − `unreported_this_week`.

**The death profile still has no direct anchor and the ratios are held** at 0.890, 0.930, 0.970, 0.985,
0.993, giving a death target of 0.2221, 0.6704, 0.8730, 0.9347, 0.9652. SE47's line-list completeness
slide was the last direct measurement and **SE48 through SE52 all do not exist**. The hub publishes no
deaths target and no death delay distribution, and no death-by-date-of-death series is published by
anyone — **so any number assigned here is an assumption, and this sentence is the disclosure.** Supports
for keeping the death profile faster: 61.3 % of the week's deaths were community deaths confirmed by
post-mortem swab and entering the count on the swab date; burial teams swab same-day at scale; and
post-mortem swab positivity (24.0 % in WHO week 49) runs well above live new-sample positivity. **One
reason to question it, recorded rather than acted on**: the community share *fell*, so slightly less of
the death stream came through the fast post-mortem route — an effect of about −0.5 points on the wk+0
ratio, inside the spread.

### 7.4 The fitted delay distributions

```
cases   mean 7.3 d, cv 0.72, tail weight 0.100, tail mean 25 d   (SSE 2.10e-05)
        fitted 0.2481 0.7223 0.9007 0.9521 0.9696
deaths  mean 8.2 d, cv 0.74, tail weight 0.110, tail mean 25 d   (SSE 3.13e-05)
        fitted 0.2226 0.6694 0.8692 0.9383 0.9636
```

Fitted **by grid search, not chosen**: over mean 5.0–13.0 in steps of 0.1, cv 0.50–1.20 in steps of 0.02,
tail weight 0.000–0.200 in steps of 0.005, tail mean in {25, 30, 40, 50, 60, 70, 85, 100, 125, 150}.

**Cases 7.5 → 7.3 days and the tail weight 0.060 → 0.100: the body speeds up and the tail nearly
doubles.** That is the signature of the mix shift — Nord-Kivu's backfill is not uniformly slower than
Ituri's, it is **slower to start and slower to finish**, so putting 70 % weight on it both lowers wk+0
relative to the national curve and raises the share still missing at four weeks. **The fitted body is
validated against an independent number**: it gives **F(7) = 0.5405** against epiforecasts' published
0.518–0.583 (90 %) and 0.544–0.560 (30 %) — inside its 90 % interval and 2.1 % below the midpoint of its
30 % interval, where last run the same comparison was 3.6 % apart.

**Both tail-weight spreads rise** (cases 0.030 → 0.040, deaths 0.040 → 0.045) because the quantity least
well known in this deliverable is now **how much of the Nord-Kivu stream drags**. The spreads are not
narrowed anywhere, because the three estimators disagree more than ever at wk+0 (0.2073 to 0.3390, a
range of 0.132) and the crowd cross-check now sits 0.034–0.039 above the blend.

### 7.5 From scenarios to quantiles

Per scenario a delay distribution is drawn (mean and cv log-normal around their fitted values, tail
weight normal, clipped to [0, 0.60]) and the cohort's onset days are averaged over at day midpoints, so
elapsed time at the week end runs 0.5…6.5 days:

```
trunc[k] = mean over onset day t in {0..6} of F(t + 0.5 + 7k)
u0       = 1 - trunc[0]
late_k   = trunc[k] - trunc[k-1]
still_k  = 1 - trunc[k]
```

so `u0 = Σ late_k + still_4` and `still_k = u0 − Σ_{j≤k} late_j` hold **exactly on every one of the
60,000 scenarios**, and only approximately for the published medians. Median check, cases:
0.469 + 0.176 + 0.051 + 0.018 + 0.032 = **0.746** against `unreported_this_week` = **0.750** — a
discrepancy of 0.004, which is exactly the quantile-non-additivity the spec anticipates. Deaths:
0.441 + 0.196 + 0.069 + 0.026 + 0.039 = **0.771** against 0.775.

### 7.6 The published values

| metric | quantity | h | lo90 | median | hi90 |
|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.672 | **0.750** | 0.823 |
| cases | late_report_fraction | +1 | 0.412 | **0.469** | 0.527 |
| cases | late_report_fraction | +2 | 0.125 | **0.176** | 0.228 |
| cases | late_report_fraction | +3 | 0.026 | **0.051** | 0.085 |
| cases | late_report_fraction | +4 | 0.008 | **0.018** | 0.034 |
| cases | still_unreported_fraction | +1 | 0.187 | **0.278** | 0.380 |
| cases | still_unreported_fraction | +2 | 0.054 | **0.102** | 0.162 |
| cases | still_unreported_fraction | +3 | 0.023 | **0.050** | 0.082 |
| cases | still_unreported_fraction | +4 | 0.012 | **0.032** | 0.052 |
| deaths | unreported_this_week | 0 | 0.692 | **0.775** | 0.850 |
| deaths | late_report_fraction | +1 | 0.376 | **0.441** | 0.511 |
| deaths | late_report_fraction | +2 | 0.146 | **0.196** | 0.248 |
| deaths | late_report_fraction | +3 | 0.036 | **0.069** | 0.105 |
| deaths | late_report_fraction | +4 | 0.012 | **0.026** | 0.047 |
| deaths | still_unreported_fraction | +1 | 0.228 | **0.331** | 0.439 |
| deaths | still_unreported_fraction | +2 | 0.072 | **0.133** | 0.209 |
| deaths | still_unreported_fraction | +3 | 0.030 | **0.064** | 0.108 |
| deaths | still_unreported_fraction | +4 | 0.016 | **0.039** | 0.064 |

`still_unreported_fraction` is non-increasing in k **at every one of the nineteen quantile levels** and
never exceeds `unreported_this_week` — checked in the validator, not asserted here.

---

## 8. Cross-deliverable reconciliation

### 8.1 Numbers ↔ Turning points

**Same distribution, read twice.** The regime probabilities are **not** derived from the median: each of
the 200,000 paths that produces the Numbers quantiles is classified at each horizon by `classify()` in
`bdbv_model.py` and the path weights are summed. There is no second model and no second random draw. A
path on which the reported count rises 20 % is a path in `reacceleration`; the same path contributes its
value to the upper quantiles of Numbers.

The consistency is visible in the published values: the +1 case median of 411 against an anchor of 445 is
a net log change of −0.080, which sits inside the continued-trend region [−0.1197, +0.1059] but **left of
its centre**, and `peak_decline` at +1 is correspondingly 0.43 against `reacceleration` 0.19. **That
asymmetry is the restatement unwind showing up in deliverable 2**, exactly as it shows up in deliverable
1, and §4.2 says so explicitly. As the horizon lengthens the band widens faster than the median's
displacement accumulates, so `continued_trend` rises 0.38 → 0.52 on cases.

### 8.2 Numbers ↔ Underreporting

**The Numbers deliverable forecasts *reported* counts, so ascertainment enters it only through *changes*
in reporting over the window, not through its level.** This run assumes **stable ascertainment across the
four horizons**: the reporting-rate medians are held at 0.385 and 0.510 and no trend is imposed on them.
That assumption is *not* costless and it is stated: the +1 week begins with the Beni posts abandoned and
Nord-Kivu's follow-up twelve points down, which if sustained would *lower* ascertainment over the window.
**That expected deterioration is priced in `SHADE_SURVEILLANCE` = 0.962, which is a reported-count drag,
not in the reporting-rate level**, because the nowcast is keyed to the anchor date and the drag is about
the forecast weeks. The two are therefore complements, not duplicates: §6 says *what share of the
epidemic to 26 December was ever reported*; §3.4 says *how much the reported count over 27 Dec – 23 Jan
is held down relative to the latent level*.

**The reported death-to-case relationship is kept consistent with the different ascertainment of the two
metrics.** Deaths are reported at 0.510 and cases at 0.385, a ratio of 1.325, so the reported CFR of
0.5052 corresponds to a true CFR of 0.3813. The model does **not** generate deaths independently — it
generates them from cases through `RATIO_0 = 0.5845`, which is a *reported* ratio derived from the
*reported* series. So the forecast's reported CFR path stays inside the historical band by construction,
and the gap between the reported 0.505 and the implied true 0.381 is carried entirely by deliverable 4
rather than being double-counted in deliverable 1. **A reader can check the arithmetic in one line:**
cumulative +4 medians are 15,704 cases and 8,077 deaths, a reported CFR of 0.5144; divide by 1.325 and
the implied true CFR at +4 is 0.388 — within 0.007 of the anchor's 0.381, i.e. the model does not drift
the implied CFR as the horizon lengthens.

### 8.3 Late reporting ↔ Underreporting

**The two partition the missing reports**: underreporting covers reports that **never** arrive, late
reporting the delay among reports that **do**. The spec's reconciliation quantity is
`reporting_rate × (1 − still_unreported_+k)`, the implied share of the cohort's **true** cases reported
by +k (assuming the cohort's ascertainment matches the underreporting estimate):

| | wk+0 | +1 | +2 | +3 | **+4** |
|---|---|---|---|---|---|
| cases: 0.385 × (1 − still) | 0.096 | 0.278 | 0.346 | 0.366 | **0.373** |
| deaths: 0.510 × (1 − still) | 0.115 | 0.341 | 0.442 | 0.477 | **0.490** |

**Is that plausible?** It says that of all the people who truly fell ill in the week ending 26 December,
**9.6 % had been confirmed by the anchor date and 37.3 % will have been confirmed four weeks later**, the
remaining 62.7 % splitting into 1.2 % still in the pipeline after four weeks (= 0.385 × 0.032) and
**61.5 % never reported at all** (= 1 − 0.385). For deaths: 11.5 % at the anchor, **49.0 % by +4**, with
2.0 % still pending and 49.0 % never reported. Three checks:

* **It is bounded correctly.** The +4 figure must lie below the reporting rate (0.373 < 0.385 ✔;
  0.490 < 0.510 ✔) and converge to it as k → ∞, which it does: the remaining gap is exactly
  `reporting_rate × still_unreported_+4`.
* **It is consistent with the observed pipeline.** 130 of the cohort's cases were booked at lag 1 day
  against a chain-ladder ultimate of 130/0.2073 = 627 *reported* cases, which at a reporting rate of
  0.385 implies about 1,630 true cases that week. Against 411 cases actually reported in the week by
  report date, that is a plausible onset-week/report-week offset in a declining epidemic plus the
  ascertainment gap — the two numbers are different objects and the arithmetic does not force them equal.
* **The harmonisation is a live test of the partition and it passed in the right direction.** The 33
  Kayna/Alimbongo cases were *eventually booked*, i.e. they were **late reports of old cohorts, not
  never-reports**. That is precisely the boundary these two deliverables draw, and §6.2 records it as an
  argument for the reporting rate being **higher** rather than lower. It is also why neither deliverable
  counts them: deliverable 5 measures only the seven-day cohort ending 26 December, and those cases have
  onset weeks far earlier.

### 8.4 Late reporting ↔ Numbers

**Late reports arriving inside the horizon intervals are part of the reported counts in Numbers.** The
two deliverables sit on different bases — Numbers on report date, late reporting on occurrence date — so
they do not share a correction, and the consistency requirement is about the **assumed backlog arrival**,
not about the numbers matching.

The assumed arrival is consistent, and it can be checked: the chain ladder says a week's onset cohort is
22.9 % complete nationally at one day and 71.1 % at eight days, i.e. **the reported count in any given
week is dominated by onsets from the previous one to two weeks.** That is exactly the structure
`LAG_W = 0.45` encodes on the death side and exactly why a *report-date* series can be flat while an
*onset-date* series is falling. It is also why this run does **not** read the anchor week's 411 incident
cases as a dip needing a catch-up: on the chain-ladder profile, a genuine one-week drop in onsets would
show up spread across two or three *reported* weeks, not concentrated in one.

**Reading the recent dip in light of the late-reporting estimate.** The reported incident series fell
426 → 411 (−3.5 %). Against a wk+0 completeness of 0.2496 and a wk+1 completeness of 0.7209, a single
week's reported count carries roughly 25 % of its own onset cohort and roughly 46 % of the previous
week's. **So a −3.5 % move in the reported count corresponds to a considerably smaller move in onsets** —
mechanically, about −2 % if the two cohorts moved together. That is one of the reasons `G_LONG` moves only
one tick despite epiforecasts' −4.3 %/week: **epiforecasts works on an onset/infection basis where this
file works on a report basis, and the report basis damps week-to-week moves.**

**And the restatement is explicitly kept out of this reconciliation.** The 34 restated cases are
*additions to earlier onset cohorts*, so they inflate the *reported* week without belonging to the
*cohort* deliverable 5 measures. Putting them in `BASIS_SHADE` and `RESTATE_EVENT_P` — both reported-count
multipliers in deliverable 1 — and leaving them out of the chain-ladder cohort is what keeps the two
deliverables from double-counting the same cases.

### 8.5 Spillover ↔ the rest

**Same anchor, same hotspot reads, same simulated paths.** The per-neighbour hazards are scaled by
`(C_k / C_0) ** 0.60` on the **same** 200,000 case paths that produce Numbers and Turning points, so a
path on which the DRC epidemic reaccelerates is literally the same path on which every neighbour's
importation hazard is higher. `ANY_NEIGHBOUR` is the path-fraction with at least one event, so the
dependence is the shared DRC driver rather than an independence assumption.

The hotspot reads are the same objects, not parallel ones: §5.2's border-facing counts
(`UGANDA_FACING_NEW`, `SOUTH_SUDAN_FACING_NEW`, `CONGO_FACING_NEW`, `CAR_FACING_NEW`,
`RWANDA_FACING_NEW`, `BURUNDI_FACING_NEW`, `RWANDA_AXIS_NEW`, `CORRIDOR_NEW`) are **computed from the
same `ZONE_NEW` dictionary** that produces the province totals asserted against Tableau 1 in §1.6. It is
arithmetically impossible for the two deliverables to disagree about where the epidemic is.

**How each neighbour's probability moves with the DRC trajectory**: Uganda's hazard is raised because the
corridor that feeds it holds its level while the nation falls *and* the DRC-side screening on that axis
has been removed; the Republic of the Congo's is raised because Tshopo — which Numbers records as +4
cases after weeks of zero — restarted at the river-port zone RRA v5 names; CAR's is cut because the three
provinces facing it are at 45/78/95 days of zero in the same series Numbers differences; South Sudan's is
trimmed because Haut-Uélé's contribution to the national week fell for a third consecutive week and the
two zones actually on the border took zero for a fourth; Rwanda's is barely trimmed because the
harmonisation that lifted the *reported* anchor week in Numbers is **the same event** that revealed hidden
transmission on the axis facing Rwanda. **Every hazard move in §5.4 traces to a line of §1.6.**

### 8.6 Self-check

Run `python3 reasoning/code/validate_2026_12_29.py`. It re-reads the five emitted CSVs and checks, per
deliverable:

* **headers match the spec exactly**, and the shared-frame columns (`forecast_date`, `anchor_date`) are
  identical across all five files;
* **Numbers** — 16 rows; 19 quantile columns ascending in every row; cumulative ≥ anchor and
  non-decreasing across horizons at every quantile; **+1 cumulative = anchor + +1 new at every one of the
  nineteen quantile levels**; non-negative integers;
* **Turning points** — 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly, at 2 dp; probabilities in
  [0,1]; both metrics' regimes present at all four horizons; non-monotonicity across horizons permitted;
* **Spillover** — 80 rows (9 neighbours + `ANY_NEIGHBOUR` × 2 events × 4 horizons); non-decreasing across
  +1…+4; `local_transmission ≤ imported_case` in every pair; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` on the
  **published, rounded** values; 3 dp;
* **Underreporting** — 6 rows; `underreporting_rate[q] = 1 − reporting_rate[1−q]` and
  `underreporting_factor[q] = 1 / reporting_rate[1−q]` to within rounding at every level; rates 3 dp,
  factor 2 dp;
* **Late reporting** — 18 rows; fractions in [0,1] at 3 dp; `still_unreported` non-increasing in k and
  ≤ `unreported_this_week` at every quantile level; horizon 0 only for `unreported_this_week`.

```
All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160 rows).
```

---

## 9. What this run would get wrong, and how you would know

1. **If `RESTATE_EVENT_P` is too low.** If a second harmonisation of Kayna/Alimbongo size lands in the +1
   week — and WHO says an Ituri/Tshopo reconciliation has *begun* — the reported week could be 440–460
   rather than 412. **You would see it the same way this run saw this one**: a daily cumulative jump that
   exceeds the printed 24-hour column, located in one or two zones whose own 24-hour columns read zero.
   At the published +1 spread, 450 sits near the 72nd percentile, so the interval covers it.
2. **If the stoppage is settled in the first days of January.** `SHADE_SURVEILLANCE` at 0.962 assumes it
   runs. If the December arrears are paid, the drag disappears and a catch-up follows, as it did between
   17 and 19 December. That would push +1 toward 430–445. **You would see it in point-of-control report
   completeness and in Beni's and Mutwanga's follow-up**, both of which move within a day.
3. **If the stoppage deepens instead.** Six to eight months of arrears across Beni, Nizi, Biena, Bas-Uélé
   and Tshopo is a wider base than the 14–17 December event, and abandoned posts are harder to restart
   than a work-to-rule. A 410-case week could be a 360-case week. The lo90 of 289 covers it.
4. **If the holiday crowding in Bunia produces a wave.** Infections around 25 December – 1 January would
   be confirmed around 8–18 January, i.e. at **+2 and +3**, exactly where this run forecasts 405 and 400.
   **This is the single clearest identified upside risk and it is deliberately not in the central path**,
   because no source quantifies it. `reacceleration` at +2 and +3 is 0.19 and 0.17.
5. **If epiforecasts is right and the hub is wrong.** A −4.3 %/week latent decline would put +4 near 340
   rather than 396. The lo90 of 229 covers it, but the median would be badly high. **You would know by
   watching whether the hub's next round moves down toward epiforecasts or epiforecasts' next build moves
   back up** — it has moved 21 % in one build before.
6. **If Nord-Kivu's chain-ladder slowness is a vintage artefact.** Deliverable 5's whole shape now rests
   on Nord-Kivu backfilling much more slowly than Ituri, measured on one triangle. If the next vintage
   shows Nord-Kivu catching up, wk+0 would move back toward 0.28 and the crowd would have been right.
7. **The deliverable with the least evidence behind it remains the death late-reporting profile.** It
   rests on a ratio last measured on 7 December against a weekly deck that has not updated in twenty-two
   days.

---

## 10. Sources

**Primary — INSP daily situation reports** (all `https://insp.cd/wp-content/uploads/2026/12/`):
`SitRep_N219_19-12-2026_VF.pdf` · `SitRep_N220_20-12-2026_VF.pdf` · `SitRep_N221_21-12-2026_VF.pdf` ·
`SitRep_N222_22-12-2026_VF.pdf` · `SitRep_N223_23-12-2026_VF.pdf` · `SitRep_N224_24-12-2026_VF.pdf` ·
`SitRep_N225_25-12-2026_VF-2.pdf` · `SitRep_N226_26-12-2026_VF.pdf` (and `_VF-1`, md5-identical) ·
`SitRep_N227_27-12-2026_VF.pdf`. Media index:
<https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc>

**WHO**

* Rapid Risk Assessment v5, assessed 17 Nov, published 25 Nov 2026 —
  <https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v5>
* Disease Outbreak News DON636, 18 Dec 2026 —
  <https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636>
* News release, 20 Dec 2026 —
  <https://www.who.int/news/item/20-12-2026-who-chief-concludes-dr-congo-visit-with-urgent-appeal-for-peace-to-stop-ebola>
* AFRO External Situation Report 31, data to 13 Dec, posted 24 Dec 2026 —
  <https://reliefweb.int/attachments/fe3ccb64-572a-5264-ba78-2a69e05c1c6e/Wk_Ext_SitRep_3113122026.pdf>
* AFRO feature, Central African Republic preparedness, 22 Dec 2026 —
  <https://afro.who.int/countries/central-african-republic/news/central-african-republic-steps-ebola-preparedness>
* IHR Temporary Recommendations, 25 Nov 2026, amended 22 Dec 2026 —
  <https://www.who.int/publications/m/item/pheic-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-temporary-recommendations-november-2026>
* Continental Preparedness and Response Plan contribution, 18 Dec 2026 —
  <https://www.who.int/publications/m/item/who-s-contribution-to-the-updated-bundibugyo-virus-continental-preparedness-and-response-plan>

**Other official / institutional**

* US CDC situation summary, updated 28 Dec 2026 — <https://www.cdc.gov/ebola/situation-summary/index.html>
* US CDC CFA technical brief, updated 24 Nov 2026 —
  <https://www.cdc.gov/cfa-modeling-and-forecasting/technical-briefs/ebola-trajectory-drc2026.html>
* ECDC event page, 23 Dec 2026 —
  <https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-23>
* Africa CDC BVD situation update, 24 Dec 2026 —
  <https://africacdc.org/download/bundibugyo-virus-disease-outbreak-situation-report-december-24-2026/>
* OCHA weekly overview week 51, created 23 Dec 2026 —
  <https://reliefweb.int/report/democratic-republic-congo/republique-democratique-du-congo-epidemie-de-maladie-virus-ebola-apercu-de-la-situation-semaine-51-la-date-du-20-decembre-2026>
* OCHA Ituri Situation Report 12, published 24 Dec 2026 —
  <https://reliefweb.int/report/democratic-republic-congo/rd-congo-situation-humanitaire-dans-la-province-dituri-rapport-de-situation-12-24-decembre-2026>
* IOM Multi-Country BVD SitRep 31, 7–13 Dec 2026 —
  <https://crisisresponse.iom.int/sites/g/files/tmzbdl1481/files/uploaded-files/IOM_Multi-Country_BVD_SitRep_31_07-13Dec_2026.pdf>
* WHO AFRO, Kenya completes 42 days, 23 Dec 2026 —
  <https://reliefweb.int/report/kenya/kenya-completes-42-days-no-new-ebola-cases>
* UNICEF DRC Humanitarian Situation Report No. 6, posted 23 Dec 2026 —
  <https://reliefweb.int/report/democratic-republic-congo/unicef-democratic-republic-congo-humanitarian-situation-report-no-6-ebola-outbreak-bundibugyo-virus-30-november-2026>
* IFRC, Uganda Red Cross at Mpondwe, 27 Dec 2026 —
  <https://www.ifrc.org/article/holding-line-uganda-red-cross-volunteers-protect-communities-ebolas-cross-border-threat>
* IFRC Rwanda BVD Readiness DREF final report MDRRW027, 22 Dec 2026 —
  <https://reliefweb.int/report/rwanda/rwanda-bvd-readiness-2026-dref-final-report-mdrrw027>
* Uganda MoH, "Additional Measures to Prevent the Importation of Ebola" (PDF dated 19 Nov 2026) —
  <https://health.go.ug/download/additional-measures-to-prevent-the-importation-of-ebola>

**Media**

* Radio Okapi, 28 Dec 2026 17:32, Beni checkpoints abandoned —
  <https://www.radiookapi.net/2026/12/28/actualite/sante/ebola-beni-plusieurs-points-de-controle-sanitaire-abandonnes-faute-de>
* Radio Okapi, 28 Dec 2026 07:15, Lubero/Biena eight months of arrears —
  <https://www.radiookapi.net/2026/12/28/actualite/sante/lubero-le-redho-alerte-sur-8-mois-darrieres-de-salaire-des-agents-de-la>
* Radio Okapi, 27 Dec 2026 18:35, barrier measures ignored in Bunia —
  <https://www.radiookapi.net/2026/12/27/actualite/sante/ebola-mepris-des-mesures-barrieres-pendant-la-periode-des-festivites>
* Radio Okapi, 25 Dec 2026, Tshopo pre-boarding health control —
  <https://www.radiookapi.net/2026/12/25/actualite/sante/un-controle-sanitaire-obligatoire-24-heures-avant-lembarquement-laeroport>
* Radio Okapi, 26 Dec 2026, four provinces without new cases —
  <https://www.radiookapi.net/2026/12/26/actualite/sante/ebola-en-rdc-4-provinces-sans-nouveau-cas-du-virus-bundibugyo-depuis-au>
* AFREEQUE (sourcing *Le Potentiel*), 22 Dec 2026 updated 25 Dec, 300+ workers strike in Nizi —
  <https://afreeque.com/en/news/ebola-in-dr-congo-300-response-workers-strike-in-nizi>
* AP via PBS, 26 Dec 2026 —
  <https://www.pbs.org/newshour/health/congos-fastest-growing-ebola-outbreak-tops-7000-deaths-as-violence-hinders-response>
* Al Jazeera, 23 Dec 2026, Kenya Ebola-free —
  <https://www.aljazeera.com/news/2026/12/23/kenya-officially-ebola-free-after-42-days-with-no-new-case-health-ministry>
* MSF via ReliefWeb, 21 Dec 2026 —
  <https://reliefweb.int/report/democratic-republic-congo/ebola-drc-health-promotion-efforts-hampered-shortcomings-international-response>

**Models and data**

* epiforecasts `BVDOutbreakSize`, release `results-3635` — <https://github.com/epiforecasts/BVDOutbreakSize>
  · <https://epiforecasts.io/BVDOutbreakSize/dev/> · release assets `posterior_summary.csv`,
  `posterior_draws.csv`, `stream_draws.csv`, `forecast.csv`, `observations.toml`
* BDBV Modeling Hub (canonical) — <https://github.com/InsightNet-US/BDBV-Modeling-Hub> ·
  `target-data/time-series.csv` · `auxiliary-data/weekly-reporting-delays-by-province.csv` ·
  `model-output/*/2026-12-26-*.csv` · dashboard
  <https://insightnet-us.github.io/BDBV-Modeling-Hub-Dashboard/>
* Fanelli, Parino et al., *Nature Communications Medicine*, DOI 10.1038/s44360-026-00217-8; values at
  <https://github.com/EPIcx-lab/2026-Bundibugyo-Ebola-importation-risk-and-readiness>
* de Padua & Akhmetzhanov, *Emerg Infect Dis* 32(10), DOI 10.3201/eid3210.261175
* Keita et al., *Emerg Infect Dis* 27(12):2988-2998, DOI 10.3201/eid2712.210290
* Vossler et al., *Sci Rep* 12:5534, DOI 10.1038/s41598-022-09564-4
* Mooring, Koval, Routledge et al., *MMWR* 2026;75:285-289, DOI 10.15585/mmwr.mm7522e1

---

*Forecasts and estimates in this repository are experimental and are not designed to inform outbreak
response. They should be treated with caution.*
