# BDBV 2026 — DR Congo outbreak forecast, run of 2026-11-17

**Anchor: Saturday 14 November 2026 — 11,376 confirmed cases / 5,568 confirmed deaths**
(INSP SitRep N°184, reporting date 14 November, printed publication date 15 November, uploaded
2026-11-15T22:11:33 UTC). The anchor week, Sunday 8 – Saturday 14 November, is **456 new confirmed
cases and 245 new confirmed deaths**. Cases are **flat** on the previous week's 453 (+0.7 %);
deaths **rebounded 11.4 %** from 220.

**This is the cleanest week of source data the series has had.** All seven days have a published
SitRep (N°178–N°184); all seven case transitions and all seven death transitions equal that
report's own stated 24-hour count exactly; every province column sums to the printed national
total on every day; every zone column sums to its printed province row in both bracketing reports;
and **no PDF in the window contains an editorial query, tracked-change marker or placeholder**.
Last run's baseline (N°177) carried six unresolved `(À l'équipe : …)` queries and the run before
that was missing a day outright. **Nothing is imputed anywhere in this run.**

| deliverable | file |
|---|---|
| Numbers | `forecasts/all/numbers/2026-11-17_full.csv` |
| Turning points | `forecasts/all/turning_points/2026-11-17_full.csv` |
| Spillover | `forecasts/all/spread/2026-11-17_full.csv` |
| Underreporting | `forecasts/all/underreporting/2026-11-17_full.csv` |
| Late reporting | `forecasts/all/future_underreporting/2026-11-17_full.csv` |

Build and check:

```sh
python3 reasoning/code/run_2026_11_17.py        # writes the five CSVs
python3 reasoning/code/validate_2026_11_17.py   # re-checks every constraint
```

Every published value in the five CSVs is produced by `reasoning/code/run_2026_11_17.py` driving
the shared Monte-Carlo engine `reasoning/code/bdbv_model.py`. **No forecast value is typed into a
script.** Every judgment call is a named parameter in the run file with its dated evidence in the
comment above it, and this document walks each one.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

Counts are taken from the **DRC national daily situation reports** published by the **Institut
National de Santé Publique (INSP)**, `insp.cd`, as the task requires. Each report was downloaded
as a PDF and read with `pdftotext -layout`; none of the figures in this section comes from an
aggregator.

| reporting date | SitRep N° | printed publication | uploaded (media API, UTC) | file |
|---|---|---|---|---|
| Sun 8 Nov | N°178 | 9 Nov | 2026-11-10T07:53:13 | [`SitRep_MVE_RDC_N178_08-11-2026_corrige.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N178_08-11-2026_corrige.pdf) |
| Mon 9 Nov | N°179 | 10 Nov | 2026-11-10T21:50:09 | [`SitRep_N179_09-11-2026_corrige.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_N179_09-11-2026_corrige.pdf) |
| Tue 10 Nov | N°180 | 11 Nov | 2026-11-12T05:33:36 | [`SitRep_N180_10-11-2026_corrige-1.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_N180_10-11-2026_corrige-1.pdf) |
| Wed 11 Nov | N°181 | 12 Nov | 2026-11-12T22:56:05 | [`SitRep_N181_11-11-2026_corrige_2.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_N181_11-11-2026_corrige_2.pdf) |
| Thu 12 Nov | N°182 | 13 Nov | 2026-11-14T14:16:46 | [`SitRep_N182_12-11-2026_corrige.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_N182_12-11-2026_corrige.pdf) |
| Fri 13 Nov | N°183 | 14 Nov | 2026-11-15T22:04:46 | [`SitRep_N183_13-11-2026_corrige-VF.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_N183_13-11-2026_corrige-VF.pdf) |
| **Sat 14 Nov** | **N°184** | **15 Nov** | **2026-11-15T22:11:33** | [**`SitRep_N184_14-11-2026_VF.pdf`**](https://insp.cd/wp-content/uploads/2026/11/SitRep_N184_14-11-2026_VF.pdf) |

**No report exists yet for 15 or 16 November.** N°184 is the newest SitRep asset of any kind; the
newest media item of *any* type on insp.cd is a JPEG of 2026-11-16T19:10:28, so the listing is
current through the evening of 16 November. `?search=185`, `186`, `187`, `15-11-2026` and
`16-11-2026` on `https://insp.cd/wp-json/wp/v2/media?per_page=100&orderby=date&order=desc` all
return nothing; the posts API's newest SitRep post is `SitRep N°184/MVE-BDBV/14/11/2026`
(2026-11-15T22:12:58); and the insp.cd homepage banner reads *"SitRep N°184 · données du
14 novembre 2026"*. N°183 and N°184 were uploaded seven minutes apart, i.e. a catch-up batch.

> **One scraping trap, recorded so it is not repeated.** The insp.cd homepage ticker displays
> "SitRep N°180 : 0 nouveaux cas". The N°180 PDF says 72. The PDF is authoritative; the homepage
> ticker is not.

### 1.2 The daily chain, and the audit of it

| date | SitRep | cum cases | cum deaths | stated 24 h cases | stated deaths (comm + CTE) | samples | positivity | contacts seen |
|---|---|---|---|---|---|---|---|---|
| Sat 07/11 | N°177 | 10,920 | 5,323 | +41 | +21 (12 + 9) | 423 | 9.7 % | 69.8 % |
| Sun 08/11 | N°178 | 10,990 | 5,354 | +70 | +31 (22 + 9) | 614 | 11.4 % | 79.2 % |
| Mon 09/11 | N°179 | 11,042 | 5,387 | +52 | +33 (19 + 14) | 557 | 9.3 % | 79.7 % |
| Tue 10/11 | N°180 | 11,114 | 5,433 | +72 | +46 (30 + 16) | 603 | 11.9 % | 85.5 % |
| Wed 11/11 | N°181 | 11,197 | 5,471 | +83 | +38 (28 + 10) | 647 | 12.8 % | 80.9 % |
| Thu 12/11 | N°182 | 11,254 | 5,505 | +57 | +34 (19 + 15) | 602 | 9.5 % | 82.6 % |
| Fri 13/11 | N°183 | 11,316 | 5,532 | +62 | +27 (14 + 13) | 485 | 12.8 % | 83.8 % |
| **Sat 14/11** | **N°184** | **11,376** | **5,568** | **+60** | **+36 (14 + 22)** | **634** | **9.5 %** | **83.1 %** |

Six checks, all of which pass:

1. **All seven case transitions equal that report's own stated 24 h count exactly** — 70, 52, 72,
   83, 57, 62, 60 — and so do all seven death transitions — 31, 33, 46, 38, 34, 27, 36.
2. **They sum to the observed week on both metrics:** `70+52+72+83+57+62+60 = 456 = 11,376 − 10,920`
   and `31+33+46+38+34+27+36 = 245 = 5,568 − 5,323`.
3. **Tableau 1 sums to the printed national cumulative on every one of the seven days**, and every
   province's day-on-day increment equals that province's own stated 24 h figure. At 14 November:
   `7,858 + 2,860 + 523 + 107 + 13 + 10 + 3 + 2 = 11,376` and
   `3,715 + 1,590 + 223 + 33 + 4 + 1 + 1 + 1 = 5,568`. Printed CFR 48.9 % = 5,568 / 11,376.
4. **Every zone column in Tableau 2 sums exactly to its printed province row in both N°177 and
   N°184.** The run file asserts this: `sum(ZONE_NEW) == 456 / 245` is checked at import and the
   script will not run otherwise.
5. **Printed positivity = positives / samples on all seven days** (70/614 = 11.4 %, 52/557 = 9.3 %,
   72/603 = 11.9 %, 83/647 = 12.8 %, 57/602 = 9.5 %, 62/485 = 12.8 %, 60/634 = 9.5 %), and the
   printed day-on-day percentage changes reconcile (N°183 "+8,8 %" = 62 vs 57; N°184 "−3,2 %" =
   60 vs 62).
6. **The 493 unallocated Ituri deaths are still frozen.** Tableau 2 of N°177 and N°184 both print
   an Ituri row `A ventiler | 0 cases | 493 deaths | NA`, footnoted *"des décès confirmés survenus
   dans les différents CTE de la province qui sont en cours de ventilation pour être classifiés par
   zone de santé"*, and the row is identical on all seven intervening days. **It contributed
   exactly zero to the anchor week.** 493 is 13.3 % of Ituri's 3,715 cumulative confirmed deaths
   and 2.0 weeks of national deaths at the anchor week's rate, unattributed to any health zone for
   at least seventeen days. It is used in §6 and §7, never in the anchor.

**The anchor is triple-sourced**, all three published 16 November 2026:

- **ECDC**, event page 2026-EIP-00026, [16 November](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-16):
  DRC 11,376 confirmed cases / 5,568 confirmed deaths as of 14 November, with the identical
  eight-province table and 68 of 178 health zones. ECDC published a dated page on 3, 5, 6, 9, 10,
  11, 12, 13 and 16 November; there is no page for 14 or 17 November, so the 16 November page
  carries a three-day step (11 → 14 Nov, +179 cases / +97 deaths) that must **not** be read as a
  daily increment.
- **US CDC**, ["Ebola Outbreak: Current Situation"](https://www.cdc.gov/ebola/situation-summary/index.html),
  updated 16 November: DRC 11,376 / 5,568 as of 14 November; all-country total 11,407 / 5,572.
- **NICD South Africa**, [Bundibugyo virus disease updates](https://www.nicd.ac.za/bundibugyo-virus-disease-updates/),
  updated 16 November: DRC 11,376 / 5,568 / 3,083 recovered, CFR 48.9 %.

These are **three renderings of one DRC source, not three independent counts** — they agree because
they all read INSP. The independent value is that they confirm no national revision or
harmonisation occurred between publication and the cutoff.

**WHO AFRO External Situation Report 25** (data as of 7 November, published to ReliefWeb
10 November, [PDF](https://iris.who.int/bitstreams/eb1ff8a3-b3b3-420f-b505-e372a5a38a21/download))
confirms the **previous** anchor exactly — 10,920 confirmed cases, 5,323 confirmed deaths, crude
CFR 48.7 %, +388 cases / +197 deaths since SitRep 24 — so the left edge of the anchor week is
independently verified. **No Situation Report 26 has been published**, so there is no independent
weekly cross-check of the anchor week's own Sunday–Saturday totals. **No new WHO Disease Outbreak
News** was issued 8–17 November (DON625 of 6 November remains current), and **no Africa CDC
Executive Brief numbered 160 or above** exists; the latest Africa CDC BVD situational report on its
knowledge hub is 4 November. The Africa CDC death-series divergence noted in previous runs
(its 1 November report carried 5,372 deaths as of 30 October, ~174 above WHO's) therefore
**could not be re-measured inside this window**.

### 1.3 The weekly series

Sunday–Saturday weeks, report-date basis, from Saturday cumulatives each read from its own SitRep.

| week ending | new confirmed cases | new confirmed deaths | ratio | source |
|---|---|---|---|---|
| 2026-09-05 | 563 | 264 | 0.469 | 6,041 → 6,604 / 2,911 → 3,175 |
| 2026-09-12 | 596 | 300 | 0.503 | 6,604 → 7,200 / 3,175 → 3,475 |
| 2026-09-19 | 472 | 224 | 0.475 | 7,200 → 7,672 / 3,475 → 3,699 |
| 2026-09-26 | 395 | 202 | 0.511 | 7,672 → 8,067 / 3,699 → 3,901 |
| 2026-10-03 | 477 | 213 | 0.447 | two-week total minus INSP's published SE40 |
| 2026-10-10 | 434 | 222 | 0.512 | INSP SE40 bulletin |
| 2026-10-17 | 477 | 225 | 0.472 | 8,978 → 9,455 (INSP SE41/SE42: 478 / 225) |
| 2026-10-24 | 509 | 280 | 0.550 | 9,455 → 9,964 (INSP SE42: 509 / 280) |
| 2026-10-31 | 503 | 262 | 0.521 | 9,964 → 10,467 |
| 2026-11-07 | 453 | 220 | 0.486 | 10,467 → 10,920 |
| **2026-11-14** | **456** | **245** | **0.537** | **10,920 → 11,376 ← ANCHOR WEEK** |

One historical Saturday is still missing — 3 October, N°142 was never published — and is **not
imputed**. The pair is split using INSP's own published weekly figure (SE40 prints 434 / 222 for the
week ending 10 October), so the two-week total is observed exactly and no window used below starts
inside the pair.

**The INSP weekly bulletin refreshed once.** SE43
([`Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf),
uploaded 2026-11-10T08:48:53, [post](https://insp.cd/semaine-epidemiologique-43-reunion-du-04-novembre-2026/),
CNC meeting of 4 November) exists — it did not when the last run was built. **Its Ebola tables
reproduce SitRep N°170 of 31 October**, so it adds no new weekly case/death totals. What it adds is
three things this run uses: a refreshed line-list right-truncation statement (§7, the most important
new input in this run), an EpiEstim panel to 25 October, and a structural surveillance finding (§6).
**No SE44 or SE45 exists** — `?search=SE44` and `?search=SE45` both return empty.

### 1.4 What the series says

```
cases   563 596 472 395 477 434 477 509 503 453 456
deaths  264 300 224 202 213 222 225 280 262 220 245
log steps, cases:  +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105 +0.007
log steps, deaths: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175 +0.108
```

**The single most important fact of this run is that last week's −9.9 % step did not reverse.**
Last run placed 0.20 of its weight on two level-reversion candidates asserting that 453 was a low
draw from an unchanged ~490 level; the next observation was 456, not 490.

Nested log-linear windows, computed in the run file rather than typed:

| metric | 4-week | 6-week | 8-week | mean (`G_NOW`) | 10-week | 11-week |
|---|---|---|---|---|---|---|
| cases | **−0.04346** | +0.00230 | +0.01494 | **−0.0087** | −0.0073 | −0.0132 |
| deaths | **−0.05753** | +0.01026 | +0.02653 | **−0.0069** | +0.0011 | −0.0040 |

**The window inversion of last week has not only persisted, it has widened**: the four-week slope on
cases moved −1.67 % → −4.35 % while the eight-week slope stayed positive. That is why `TREND_BAND`
in §4 widens sharply rather than narrowing. Pairing to cancel the fortnightly oscillation:
w/e 31 Oct + 7 Nov = 956 cases / 482 deaths against w/e 7 Nov + 14 Nov = 909 / 465, i.e. **−4.9 % on
cases and −3.5 % on deaths**.

### 1.5 The net widened 28 % and found the same number of cases

This is the central surveillance fact of the run, so the arithmetic is given in full.

| indicator | w/e 7 Nov | w/e 14 Nov | change |
|---|---|---|---|
| samples analysed | 3,225 (6 obs days × 7/6) | **4,142** (7 observed days) | **+28.4 %** |
| positivity | 13.7 % (379/2,764) | **11.0 %** (456/4,142) | **−19.7 % relative** |
| alerts, last day of week | 3,686 | **4,108** | +11.4 % |
| contact follow-up, weekly mean | 79.7 % | **82.1 %** | +2.4 pts |
| contact follow-up, **last day** | **69.8 %** | **83.1 %** | **+13.3 pts** |
| laboratories reporting (WHO) | 26 | **30** | +4 |
| days with a published report | 6 of 7 | **7 of 7** | — |

Last week's argument was *"a wider net at a lower yield found ten per cent fewer cases, so the
decline is real"*. **This week the net widened four times as much and found the same number.** That
is a weaker statement about decline and a **stronger statement about ascertainment**: a 28 % wider
net holding the count flat is consistent with a true incidence that is flat to gently falling while
the share of it being detected rises. It is the main reason the case reporting rate in §6 moves
**up** for the first time in four runs, and the main reason the central path in §3 is not pushed
down. Positivity on WHO's own weekly basis has now fallen three weeks running: 17.2 % → 13.2 % →
11.0 %.

### 1.6 Two new reporting shocks landed inside the week, and both run on

- **The Cantine-Aloya massacres.** An ADF attack at Cantine-Aloya (Nord-Kivu) on **5 November**
  killed 66 civilians including 3 health workers and looted and burned 3 health facilities; **a
  second attack on the same town was reported on 11 November**. The WHO Director-General's remarks
  to the Member State briefing of **11 November** state the cost to the line list in terms:
  *"More than 1,000 contacts have been lost to follow up, and three confirmed cases are unaccounted
  for."* [Africa CDC's statement of 8 November](https://africacdc.org/news-item/africa-cdc-statement-on-the-attack-in-north-kivu-drc/)
  adds that hundreds of patients with confirmed or suspected Ebola fled in search of safety. WHO AFRO
  (15 November) counts **more than 80 attacks on health care** since the outbreak was declared.
  SitRep N°178 records the Aloya massacres as causing loss to follow-up of suspects and contacts.
- **An indefinite nurses' strike in Butembo, Katwa and Musienene from 12 November.** Nurses,
  hygienists and infection-control supervisors in the three Nord-Kivu zones announced an indefinite
  strike; Denise Muvughe, head of the ITAV treatment centre, said staff had gone two months without
  pay ([Ghana Eye Report, 13 November](https://www.ghanaeyereport.com/drc-health-workers-walk-out-over-pay-working-conditions-as-deadly-ebola-outbreak-surges-in-north-kivu/)).
  A filmed strike poster gives a 5 November start, so the start date is between 5 and 12 November;
  either way it covers the end of the anchor week and runs into the +1 week. The three zones took
  12 + 3 + 5 = 20 of the week's 456 cases.
- **The older strikes persist.** The Kasenyi CTE (Ituri) is on strike over unpaid salaries in N°178
  through N°183 and is **explicitly not submitting case reports**
  ([Infection Control Today, 13 November](https://www.infectioncontroltoday.com/view/bundibugyo-ebola-drc-what-puts-frontline-health-workers-risk-));
  a nurses' strike has paralysed care across the whole of Bas-Uélé; three Bas-Uélé points of control
  are struck over September/October bonus arrears; Haut-Uélé providers are threatening to strike.
  September salaries are unpaid in Ituri and Haut-Uélé and Nord-Kivu is three months in arrears
  (N°179). **One improvement:** the Magambe PoC resumed after an eight-day strike (IOM SitRep 26).

**Net read: the national surveillance pipeline measurably recovered (§1.5) while the damage became
more localised and more severe (§1.6).** That is why `SHADE_SURVEILLANCE` is relaxed from −1.5 % to
−1.0 % rather than either removed or deepened.

### 1.7 Geography: the inversion reversed

| province | cum 7 Nov | cum 14 Nov | new cases | (prev week) | new deaths | weekly ratio |
|---|---|---|---|---|---|---|
| Ituri | 7,614 / 3,594 | 7,858 / 3,715 | **+244** | (+202, **+20.8 %**) | +121 | 0.496 |
| Nord-Kivu | 2,697 / 1,478 | 2,860 / 1,590 | **+163** | (+218, **−25.2 %**) | +112 | **0.687** |
| Haut-Uélé | 486 / 213 | 523 / 223 | **+37** | (+26, +42.3 %) | +10 | 0.270 |
| Tshopo | 96 / 31 | 107 / 33 | **+11** | (+4, ×2.75) | +2 | 0.182 |
| Nord-Ubangi | 9 / 1 | 10 / 1 | +1 | (+3) | 0 | — |
| Bas-Uélé, Sud-Kivu, Sud-Ubangi | — | — | **0** | (0) | 0 | — |

**Last week Nord-Kivu overtook Ituri for the first time in the outbreak; this week Ituri took it
straight back, 244 to 163.** A province pair that swaps rank in consecutive weeks is not two trends,
it is one noisy split, and that is a further reason the trend windows are weighted equally in §3.

Top health zones by new cases (computed in `ZONE_NEW` from the complete Tableau 2 of both reports):

```
Mandima (Ituri)     +75 (+21 deaths)   550 ->  625   (was 62)  *** now #1
Beni (Nord-Kivu)    +65 (+50 deaths)   815 ->  880   (was 112) *** HALVED
Bunia (Ituri)       +49 (+37 deaths) 2,041 -> 2,090  (was 34)  *** +44 %
Mangala (Ituri)     +35 (+3 deaths)    415 ->  450   (was 17)  *** doubled
Mambasa (Ituri)     +26 (+16 deaths)   132 ->  158   (was 31)
Oicha (Nord-Kivu)   +21 (+14 deaths)   104 ->  125   (was 15)  *** +40 %
Mutwanga (N-Kivu)   +19 (+6 deaths)     95 ->  114   (was 40)  *** HALVED
Nizi +15, Rwampara +13, Katwa +12, Lita +12, Kalunguta +11, WATSA +9 (NEW), Pawa +9,
Vuhovi +8, Mongbwalu +7, Masereka +7, Isiro +6, Wamba +6, Boma-Mangbetu +5, Mabalako +5,
Musienene +5, Kabondo +5, Butembo +3, Makiso-Kisangani +3, Kilo +3, Kyondo +3, Lubero +3,
Rungu +2, Komanda +2, Nia-Nia +2, Fataki +2, Bafwasende +1, Wapinda +1, and six zones at +1.
```

Five reads matter for the parameters:

- **The Kasindi corridor collapsed.** The twelve Beni–Butembo–Kasindi zones took **151 of 456
  (33.1 %)** against 211 of 453 (46.6 %) — an **absolute fall of 28.4 %** in a week when the nation
  was flat. Beni halved (112 → 65) and **Mutwanga halved (40 → 19)**. Last run raised the Uganda
  hazard 10.1 % — the largest raise it had ever taken — specifically on Mutwanga's tripling and the
  corridor's growing share. **Both drivers have reversed.**
- **All six Uganda-facing Ituri zones are exactly static.** Aru 25/7, Ariwara 8/2, Aungba 12/5,
  Logo 14/10, Mahagi 6/1, Tchomia 86/27 — unchanged on both metrics (`UGANDA_FACING_NEW = 0`). Only
  Kambala moved, 2/0 → 3/1. The three zones Africa CDC and WHO had listed as resurgent a week ago
  (Tchomia 10, Mahagi 2, Yakoma 4) all took zero. **Caveat:** INSP's own SE43 put **Aru at the
  highest Rt in the country — 2.98 [1.86–4.40], P(Rt>1) = 100 %, doubling 5 days, on 17 cases in the
  21 days to 25 October.** A zero from that zone is better read as a surveillance signal than a true
  zero, and §5 says so.
- **Ituri's rebound is Mandima, Bunia and Mangala** — the Biakato/Nia-Nia forest axis plus the
  provincial capital. Bunia had halved last week (66 → 34) and is back to 49. WHO AFRO (15 November)
  names Mongbwalu, Nyankunde, Nizi, Rwampara and Butembo as epicentres *"brought under control"* and
  the zone table agrees: they took 7, 1, 15, 13 and 3.
- **Watsa is the only new health zone in the window, and it is in Haut-Uélé.** It first appears in
  N°181 (11 November) at **2 cases / 2 deaths — both index cases already community deaths**, i.e. the
  zone was detected through corpses rather than care-seeking — then takes 7 more on 13 November to
  reach 9/2. It raised the national count from 67/178 to **68/178** health zones and Haut-Uélé from
  7/13 to 8/13. Watsa had been flagged as a priority PoC-activation site in N°179 and N°180 *before*
  any case was confirmed there.
- **Tshopo restarted and Bafwasende broke its zero.** Tshopo 96 → 107 after a 4-case week: Kabondo
  +5, Makiso-Kisangani +3, Mangobo +1, Tshopo ZS +1 and **Bafwasende +1 on 12 November** — its first
  case since 24 October, when response activities there were suspended. Response remains suspended
  and the two confirmed patients who escaped its treatment centre remain untraced.

### 1.8 The death side: a rebound with a visible mechanism

245 deaths against 220, +11.4 %; the reported weekly death-to-case ratio is **0.537**, the
second-highest of eleven observed weeks against a mean of 0.497. Three things explain it and none is
a new epidemiological regime:

- **The lag.** Deaths in the week ending 14 November are generated mostly by cases in the weeks
  ending 7 and 14 November, and Nord-Kivu — the high-CFR half — had its *largest* case week (218) in
  the week ending 7 November. Nord-Kivu duly took **112 deaths on 163 cases, a weekly ratio of
  0.687**, against Ituri's 121 on 244 (0.496).
- **The mix.** Nord-Kivu's cumulative CFR is 55.6 % against Ituri's 47.3 %.
- **WHO's own 21-day comparison says the same.** 18 Oct – 7 Nov against 27 Sep – 17 Oct is
  1,472 cases against 1,388 (**+5.5 %**) but 763 deaths against 660 (**+15.5 %**), and WHO states
  *"the rise in deaths outpaced the rise in cases and was concentrated in Nord-Kivu"* (Nord-Kivu
  deaths 250 → 323, +28.8 %).

**Community deaths fell as a share:** 146 of 245 (**59.6 %**) on INSP's swab-confirmed daily split,
against WHO's 66.8 % for the previous week and Africa CDC's "over 65 %" (Kaseya, 15 November).
INSP's SE43 **line list**, on an occurrence basis, puts the community share at 415/453 = **91.6 %**
over 12 October – 1 November. **The two are not interchangeable** — the SitRep column counts only
community deaths confirmed by post-mortem swab *on the day*, the line list classifies by place of
death across the whole record — and the gap between them is itself a measurement of how much of the
death stream is recovered late. §7 uses it.

### 1.9 What the outside says, and it has moved decisively

- **The published model crossed below one.** `epiforecasts/BVDOutbreakSize` build **`results-3515`**,
  released **16 November 2026 18:02 UTC**, **data cut 9 November**, read from the `dev` site
  (`https://epiforecasts.io/BVDOutbreakSize/dev/`) and from the release assets
  (`national_estimates.csv`, `forecast.csv`, `province_estimates.csv`, `zone_estimates.csv`); the
  `stable` site is a release behind at v3.1.0, cut 1 November. **R_T 0.978 (90 % CrI 0.685–1.311)
  and P(R_t > 1) = 0.445, against 1.12 and 0.738 at the 4 November cut.** Latest growth rate −0.026
  to +0.021 per day at 90 %, an interval that now straddles zero. Weekly confirmed cases ≈ 520
  (90 % 370–714) for the week to 16 November and 514 / 525 / 524 thereafter — flat, and down from
  ~600–650 a week ago; deaths 234 / 234 / 230 / 230. **Every zone's P(R_t>1) fell**: Mutwanga
  0.831 → 0.634, Beni 0.762 → 0.339, Oicha 0.675 → 0.370, Kabondo 0.755 → 0.466, Bafwasende
  0.700 → 0.358, Wapinda 0.939 → 0.869, Nord-Kivu province 0.814 → 0.414, Nord-Ubangi 0.914 → 0.765.
  **The model that was the only independent input disagreeing with last run's read has come across
  to it.**
- **A new and better input: the BDBV Modeling Hub.** InsightNet-US / ACCIDDA / epiEngage / Kinshasa
  School of Public Health / INSP run a Hubverse multi-model hub
  ([github.com/InsightNet-US/BDBV-Modeling-Hub](https://github.com/InsightNet-US/BDBV-Modeling-Hub),
  dashboard [here](https://insightnet-us.github.io/BDBV-Modeling-Hub-Dashboard/)) whose round with
  reference date **2026-11-14** carries **eleven models**. Its target is weekly incident confirmed
  cases by **symptom-onset week, Sunday–Saturday — the same week boundaries as this run**. Per-model
  medians for the week ending 21 November: Chromantis 369, insightcast 422, baseline 482,
  CEPH-Rtrend 403, MOBS-GLEAM 434, NTUCPH-LLM 480, OHTJHU-BM 338, UQPSU-SEIHRD 440, pedro-zonemix
  464, seabbs-renewal 571, seabbs-rwnowcast 532. The hub also **moved down hard**: its previous
  round (reference 7 November) had a median-of-medians of 562 / 572 / 560 / 558; this round has
  446 / 440 / 427 / 420. **A ~20 % downward revision by nine mostly independent teams in one week is
  the strongest corroboration this series has had for the level shift.**
- **WHO AFRO's news release of 15 November** puts the outbreak at *"400 to 500 new cases reported
  each week"*; Africa CDC's Kaseya gave the same range the same day. The anchor week's 456 is the
  middle of it.
- **The one dissenter** is US CDC's Center for Forecasting and Outbreak Analytics, whose
  [scenario assessment of 2 November](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html)
  (data to 31 October) still judges **Scenario C** — a very large, sustained outbreak with *rising*
  case rates and an expanding footprint — most likely through January 2027, at moderate confidence.
  It publishes no R_t and is now fifteen days stale, predating both the model's reversal and two
  flat weeks.

### 1.10 One peer-reviewed item inside the window

**Ebengo DM, Akilimali P, Tshitenge TB, … Kraemer MUG, Ngandu C, Kazadi DM, Mbala-Kingebeni P.**
*"Early epidemiological and spatial assessment of the Bundibugyo virus outbreak 2026."* **Science**,
online **12 November 2026**, doi [10.1126/science.aej4586](https://doi.org/10.1126/science.aej4586),
PMID 43019389. It pairs resolved case and testing records with human-mobility data, finds that
*"human movement was a principle driver of early spatial expansion between May 10th and June 1st"*
and estimates an **early doubling time of ~10 days**. It is retrospective and carries no current
R_t, ascertainment or forecast, so it informs §5's treatment of mobility corridors but moves no
parameter. (Read as abstract via Europe PMC; science.org blocks automated fetch.)

---

## 2. How the previous forecast scored, and what changed as a result

The run of **2026-11-10** (anchor 2026-11-07) forecast the week ending 14 November. It is scored
here against the observed 456 cases / 245 deaths and the observed cumulative 11,376 / 5,568.

| quantity | median | observed | ratio | observation falls at |
|---|---|---|---|---|
| cases, new, +1 | 463 | **456** | **0.985** | ≈ 47th percentile — **inside the central 10 % interval (451–475)** |
| cases, cumulative, +1 | 11,383 | **11,376** | 0.9994 | ≈ 47th percentile |
| deaths, new, +1 | 231 | **245** | **1.061** | ≈ 62nd percentile — inside the central 60 % interval (216–247) |
| deaths, cumulative, +1 | 5,554 | **5,568** | 1.0025 | ≈ 62nd percentile |

**This is the best pair in seventeen runs** and the probability-integral transforms (≈ 0.47 and
≈ 0.62) sit close to the uniform ideal. Turning points: the +1 continued-trend bands were 404–510
for cases and 198–250 for deaths; **456 and 245 both fell inside**, so `continued_trend` — the modal
single event at 0.42 and 0.49 — was the realised regime on both metrics.

What changed as a result:

| finding | change made this run |
|---|---|
| The flat candidate was right again; the **level-reversion candidates were wrong** (they said ~490, the observation was 456) | level4 + level3 cut 0.20 → **0.17**; flat cut 0.29 → 0.27 only to fund the new hub candidate |
| `RATIO_0` 0.5027 was **6.4 % too low** (observed ratio 0.5373), the second consecutive ratio miss but in the *opposite* direction | the ratio is re-derived, not re-tuned, and comes out at **0.5293**; `RATIO_SD`/`RATIO_WEEK_SD` **held**, because alternating-sign misses of ~1.6 empirical sd are exactly what a 0.0637-log-sd mean-reverting ratio produces |
| Width calibration over sixteen pairs: geometric mean 0.9836, log-sd **0.1906** against the model's implied 0.2039 | **no width change.** With n = 16 the sampling error on a log-sd is ≈ 18 % relative; a 7 % disagreement is a third of one standard error |
| The published model, discounted to 0.05 for a documented positive bias, **reversed toward this run's read** and its worst convergence pathology cleared | weight raised 0.05 → **0.06**; its ascertainment and delay quantities promoted from "band to be touched" to usable inputs (§6, §7) |
| A genuinely new external source appeared (BDBV Modeling Hub, nine independent teams, correct week boundaries) | **new ninth candidate at 0.11** |
| The one external anchor for deliverable 5 refreshed and **moved 10.5 % faster** | death delay profile sped up by the same 10.5 %, offset held constant (§7) |

---

## 3. Deliverable 1 — Numbers

`forecasts/all/numbers/2026-11-17_full.csv`, **16 rows** (2 metrics × 2 types × 4 horizons).
Horizons +1…+4 are the weeks ending 21 and 28 November and 5 and 12 December;
`days_from_anchor` = 7, 14, 21, 28.

### 3.1 The model

Weekly-new reported confirmed **cases**, in logs, for horizon k = 1…4:

```
g_k      = G_LONG + (d − G_LONG) · PHI^(k−1)          persistent drift, mean-reverting
d        ~ Normal(MU_DRIFT, TAU_DRIFT)                 path-level regime
log L_k  = log L_{k−1} + g_k + η_k,   η ~ N(0, SIGMA_LEVEL)
C_k      ~ NegBin(mean = L_k, size = NB_SIZE_CASES)    reported count
```

Weekly-new reported confirmed **deaths** are tied to cases through the *reported* death-to-case
ratio, not modelled independently, so the reported CFR stays inside its historical band by
construction:

```
R        ~ LogNormal(log(RATIO_0), RATIO_SD), clipped to [0.30, 0.70]
base_k   = LAG_W · L_{k−1} + (1 − LAG_W) · L_k         deaths lag cases
D_k      ~ NegBin(mean = R · r_k · base_k, size = NB_SIZE_DEATHS),  r_k = exp(N(0, RATIO_WEEK_SD))
```

`C_0 = 456` and `D_0 = 245` are the **observed** anchor-week counts, not simulated.
**200,000 paths, seed 20261117.** `cumulative = anchor + Σ new` holds **on every path**, which is
why the `+1` cumulative row equals `anchor + +1 new` at **every one of the 19 quantiles** while the
later cumulative rows do not decompose (quantiles do not add).

### 3.2 The +1 central path — nine candidates, blended in logs

| candidate | value | weight | what it is |
|---|---|---|---|
| `flat` | 456.0 | **0.27** | the anchor week |
| `continuation` | 459.0 | 0.09 | one more step of the last log step (+0.007) |
| `level4` | 480.3 | 0.09 | mean of the last four weeks |
| `level3` | 470.7 | 0.08 | mean of the last three weeks |
| `trend4` | 430.2 | 0.10 | 4-week log-linear fit, next step |
| `trend6` | 475.0 | 0.10 | 6-week log-linear fit, next step |
| `trend8` | 493.7 | 0.10 | 8-week log-linear fit, next step |
| `published` | 515.1 | 0.06 | BVDOutbreakSize build 3515, day-weighted |
| `hub` | **445.6** | **0.11** | BDBV Modeling Hub, nine independent medians |

**Log-blend = 464.6.** Two shades are then applied:

- **`SHADE_SURVEILLANCE` = 0.990** (relaxed from 0.985). *Why it shrinks:* the national pipeline
  measurably recovered — the +1 week starts from a contact follow-up of 83.1 %, not 69.8 %; all
  seven days reported; samples +28.4 %; alerts +11.4 %; 30 laboratories; the Magambe PoC back after
  an eight-day strike. *Why it does not go to zero:* the Aloya massacres cost >1,000 contacts and
  three unaccounted confirmed cases; the Butembo/Katwa/Musienene strike runs into the +1 week; the
  Kasenyi CTE is not submitting case reports; Bas-Uélé is paralysed; Bafwasende's response is
  suspended; and only 51.0 % of investigated suspects reach a treatment centre within 24 hours, down
  from 53.1 %. **1.0 % of a 460-case week is five cases.**
- **`SHADE_CONTROL_MEASURES` = 1.000**, held neutral for a third run. WHO AFRO names five epicentres
  "brought under control" and the zone table agrees — but **that is already in the trend**, and
  asserting it here would double-count it. The one lever that could move independently is
  vaccination and it cannot be counted: Ervebo is a Zaire-ebolavirus vaccine whose efficacy against
  Bundibugyo SAGE declared unknown on 19 August 2026; **Nord-Kivu has 247 doses left of 3,600 and an
  "urgent need for 10,000"** (N°184); Africa CDC puts continental availability at ~200,000 doses
  against a stated need of at least 10 million; and the BDBV-specific candidates added to the
  TUMAINI trial on 4 November (ChAdOx1, mRNA-1469) report in **early 2027**.

```
PLUS1_CENTRAL = 464.6 × 0.990 × 1.000 = 460.0
MU_DRIFT      = log(460.0 / 456) = +0.00873   (×1.0088 on the anchor week)
```

**The statement is a lower plateau that has now held for two weeks** — not a decline and not a
rebound. Last run placed the central path 2.6 % above the observed week because it did not want to
extrapolate a single −9.9 % step; that step has now been confirmed by a second observation, so there
is less to lean against and the central path sits almost exactly on the anchor week.

### 3.3 The hub candidate and its one adjustment

The hub's target is confirmed cases by **symptom-onset week** including onsets imputed from the
reporting-delay distribution; this run forecasts cases by **report date**. The hub's own revision
history measures the difference: the week ending 2026-10-24 was reported as 91 (as of 24 Oct), 381
(1 Nov), 482 (8 Nov) and 496 (15 Nov) against a **report-date total of 509** for the same week. The
settled onset-week figure is therefore ≈ 0.974 of the report-date one, and the candidate is divided
by that factor: **434 / 0.974 = 445.6**. It is a single observed ratio from one week and it moves the
candidate by 2.7 %; it is applied rather than ignored because the direction is known and the
alternative is to compare two different quantities silently.

**`seabbs-renewal` (571) and `seabbs-rwnowcast` (532) are excluded** from the median: they are the
same group as BVDOutbreakSize and `seabbs-renewal` explicitly conditions on its R_t, so including
them would double-count the published model. Including them would raise the median from 434 to 440.

### 3.4 The remaining parameters

| parameter | value | change | justification |
|---|---|---|---|
| `G_LONG` | −0.025 | **held** | corroborated from four independent directions this week (model R_T below 1, hub −2.0 %/wk, positivity down a third week, five epicentres controlled). **Not cut further** because deaths rose 11.4 %, Ituri rebounded 21 %, a new zone opened, Tshopo restarted, the 11-week slope is only −1.3 %/wk, and the 6- and 8-week windows are still positive |
| `PHI` | 0.75 | held (9 runs) | drift persistence toward `G_LONG` |
| `TAU_DRIFT` | 0.150 | held | path-level regime uncertainty; compounds fastest with horizon |
| `SIGMA_LEVEL` | 0.100 | held | transitory weekly shock, accumulates as a random walk |
| `NB_SIZE_CASES` | 110 | held | see §2 — 7 % width disagreement on n = 16 is a third of one standard error |
| `LAG_W` | 0.45 | held | **this week is the cleanest demonstration the series has produced**: Nord-Kivu's cases fell 25 % while its deaths rose 17 % |
| `RATIO_0` | **0.5293** | derived, up from 0.5027 | see below |
| `RATIO_SD`, `RATIO_WEEK_SD` | 0.060, 0.060 | held | empirical log-sd of eleven ratios is 0.0637; √2 × 0.060 = 0.0849 still exceeds it |
| `RATIO_MIN`, `RATIO_MAX` | 0.30, 0.70 | held | observed range 0.447–0.550; the clip binds on essentially no path |
| `NB_SIZE_DEATHS` | 125 | held | deaths inherit the case path's noise, so less of their own |

**`RATIO_0` is not a free parameter.** It is computed as the value reproducing an independently
constructed death blend — the *same nine candidates at the same weights* run on the death series,
times the same surveillance shade. The hub does not forecast deaths, so its death candidate is its
case candidate carried through the observed four-week ratio of totals (1,003 / 1,921 = 0.5242); that
is a **derived** value and is labelled as such in the code. Death candidates: flat 245.0,
continuation 272.8, level4 251.8, level3 242.3, trend4 217.2, trend6 250.1, trend8 261.8, published
234.0, hub 233.6 → blend × 0.990 = **242.5**, and

```
base_1   = 0.45 × 456 + 0.55 × 460.0 = 458.2
RATIO_0  = 242.5 / 458.2 = 0.5293
```

0.5293 lands **between the four-week ratio of totals (0.5242) and the anchor week's (0.5373)**,
having been derived rather than chosen. What pushes it above 0.524: Nord-Kivu's weekly ratio of
0.687 and its 218-case week still feeding deaths through `LAG_W`; WHO's 21-day deaths +15.5 % against
cases +5.5 %; the model's own infection CFR of 0.50–0.55 at 30 % CrI with a delay-corrected
*confirmed* CFR of 0.441–0.509. What keeps it below 0.537: Nord-Kivu's case share fell to 35.7 %, so
the high-CFR input to next week's deaths is smaller, and 0.537 has been exceeded once in eleven weeks.

### 3.5 Published medians and why the intervals widen with horizon

| metric / type | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases, new | **458** | 458 | 455 | 450 |
| cases, cumulative | **11,834** | 12,295 | 12,754 | 13,207 |
| deaths, new | **242** | 243 | 242 | 240 |
| deaths, cumulative | **5,810** | 6,054 | 6,298 | 6,540 |

The median weekly path is essentially flat (458 → 450 on cases), because `MU_DRIFT` is +0.9 % and
`G_LONG` is −2.5 % and the two nearly cancel over four weeks through `PHI`.

**Interval width across horizons.** The 90 % interval on *new* cases runs 323–644 at +1 (ratio
hi90/lo90 = 1.99), 271–768 at +2 (2.83), 233–880 at +3 (3.78) and 207–972 at +4 (4.70). Three terms
drive the widening, and only two of them accumulate:

- `NB_SIZE_CASES` — one week's counting noise. **Present at every horizon, never accumulating.**
- `SIGMA_LEVEL` — a transitory shock to the latent level that enters as a **random walk**, so its
  variance grows like *k*.
- `TAU_DRIFT` — path-level uncertainty in the weekly *rate*, so its contribution to the log level at
  horizon *k* grows like the squared sum of the `PHI`-damped weights, i.e. **faster than linearly
  at short horizons**. This is the dominant term by +3.

The *cumulative* intervals widen more slowly in relative terms (+1 90 % interval is 11,699–12,020,
a ±1.4 % band around the median; +4 is 12,460–14,555, ±8 %) because the anchor of 11,376 is known
exactly and only the four-week increment is uncertain.

**Cumulative quantiles are not sums of the new-count quantiles** — they are taken from the same
paths. At +1 and only at +1 does each cumulative quantile equal `anchor + the new quantile`
(11,376 + 323 = 11,699, …, 11,376 + 644 = 12,020); the validator checks this at all 19 levels.
Cumulative quantiles are ≥ anchor and non-decreasing across horizons at every level, by construction
and by check.

---

## 4. Deliverable 2 — Turning points

`forecasts/all/turning_points/2026-11-17_full.csv`, **40 rows** (2 metrics × 5 events × 4 horizons).

### 4.1 The current dynamics of each metric

**New confirmed cases** (Sun–Sat): `563 596 472 395 477 434 477 509 503 453 456`. Nested windows
4wk −4.346 %, 6wk +0.230 %, 8wk +1.494 %; mean **`G_NOW` = −0.0087/week**. This is the **first
negative `G_NOW` on cases this series has produced**. Nominal halving time 79 weeks, i.e. none in any
meaningful sense. **Rt proxy** with a ~15-day serial interval: `exp(−0.0087 × 15/7) = 0.981`.

The outside reads now bracket this closely, which is new: the published model puts R_T at **0.978**
(90 % 0.685–1.311) with P(R_t>1) = 0.445 — essentially the same number — where a week ago it was
1.12 against this estimator's 1.003. The hub consensus declines at −2.0 %/week. WHO AFRO says
"400 to 500 new cases each week". WHO's 21-day comparison is +5.5 %, i.e. +1.8 %/week, still above
this estimator but far closer than the +10 % it printed a week ago. US CDC's CFA remains the one
read above all of these.

**New confirmed deaths**: `264 300 224 202 213 222 225 280 262 220 245`. Nested windows 4wk
−5.753 %, 6wk +1.026 %, 8wk +2.653 %; mean **`G_NOW` = −0.0069/week**. Rt proxy 0.985. **The two
metrics have converged on a regime for the first time in this series** — a gap of 0.18 percentage
points, where a week ago it was +0.16 % against +1.19 % and the week before +3.0 % against +4.6 %.
That convergence is why the two metrics' regime probabilities below are closer than they have been.

### 4.2 The classification rule, and how the probabilities come from the Numbers distribution

Each of the **same 200,000 paths** used for Numbers is classified at each horizon into exactly one
of four regimes, on the **net** change at the endpoint of +k versus now — never on the extreme
touched — and the path weights are summed. **The median is never classified on its own.**

```
r_h = log(W_h / W_0)            net log change at the endpoint
g_h = r_h / h                   realised average weekly log rate
band(h) = sqrt(TREND_BAND² + SIGMA_OBS²/h)

1. continued_trend   |g_h − G_NOW| ≤ band(h)
2. plateau           |r_h| ≤ PLATEAU_BAND
3. reacceleration    r_h > 0
4. peak_decline      r_h < 0
```

Precedence is applied in that order, so an up-then-down path whose endpoint is near its start is
classified on its near-zero *net* change, as the spec requires.

**`TREND_BAND` = 0.0591, widened sharply from 0.0404, and the widening is computed, not chosen.**
It is the four-way mean of two measures, per metric, of how well the current regime is known:

| | cases | deaths |
|---|---|---|
| 2 sd across the three nested windows | 0.0614 | 0.0892 |
| 2 se of the 6-week log-linear fit | 0.0335 | 0.0522 |

mean = **0.05908**. The cross-window disagreement on cases **nearly doubled** (0.0325 → 0.0614) and
on deaths rose by half (0.0437 → 0.0892), because the four-week windows plunged while the eight-week
windows stayed positive. **Last week this parameter narrowed because the three windows agreed; this
week it widens because they do not.** The consequence is deliberate and correct: a run that does not
know whether the current regime is −4 %/week or +1.5 %/week should call a *wider* range of outcomes
"continuation", not a narrower one.

`SIGMA_OBS` = 0.11 (held) widens the band at short horizons, because one noisy reported week is not a
regime change. The resulting continued-trend bands:

| horizon | band | cases "continuation" | deaths "continuation" |
|---|---|---|---|
| +1 | 0.1249 | **399 – 512** | **215 – 276** |
| +2 | 0.0977 | 369 – 545 | 199 – 294 |
| +3 | 0.0868 | 342 – 576 | 185 – 311 |
| +4 | 0.0807 | 319 – 608 | 173 – 329 |

The +1 central paths — 460 cases and 242 deaths — sit inside `continued_trend` on both metrics,
which is the honest statement that **a lower plateau is the current regime** and another week near
456 would be its continuation, not a change.

### 4.3 Why `plateau` prints 0.00 in all sixteen cells

`PLATEAU_BAND` = 0.10. Under the spec's own precedence (`continued_trend` is tested first), plateau
can only be non-empty where the plateau region **escapes** the continued-trend region, which
requires `band(h) < 0.10/h + |G_NOW|`. With `G_NOW` at −0.0087 on cases and −0.0069 on deaths and
`band(1) = 0.1249 > 0.10`, the plateau region is entirely contained in `continued_trend` at every
horizon on both metrics. **This is derived, not excused**, and it is the direct consequence of the
regime itself being flat: when the current trend *is* a plateau, a plateau outcome is continuation,
not change. It is also more emphatically true than last week, because `TREND_BAND` widened — the
continued-trend region at +1 is now 113 cases wide against 106.

### 4.4 The published probabilities

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.45 | 0.55 | 0.00 | 0.26 | 0.29 |
| cases | +2 | 0.46 | 0.54 | 0.00 | 0.25 | 0.29 |
| cases | +3 | 0.48 | 0.52 | 0.00 | 0.24 | 0.28 |
| cases | +4 | 0.51 | 0.49 | 0.00 | 0.23 | 0.26 |
| deaths | +1 | 0.54 | 0.46 | 0.00 | 0.24 | 0.22 |
| deaths | +2 | 0.52 | 0.48 | 0.00 | 0.23 | 0.25 |
| deaths | +3 | 0.52 | 0.48 | 0.00 | 0.23 | 0.25 |
| deaths | +4 | 0.53 | 0.47 | 0.00 | 0.23 | 0.24 |

`continued_trend + any_substantial_change = 1` exactly, and `any_substantial_change` is the sum of
its three rounded components, both forced to close at 2 dp in the engine.

**Reading these.** `continued_trend` on cases **rises** with horizon (0.45 → 0.51) even though the
predictive interval widens, because the band `band(h)` is applied to the *average* weekly rate
`r_h/h`, and averaging over more weeks damps the single-week noise faster than the path-level drift
accumulates. On deaths it is flat-to-slightly-rising around 0.52–0.54, higher than on cases at every
horizon, because the death band is wider relative to the death series' own predictive spread.
`reacceleration` exceeds `peak_decline` on cases at every horizon (0.29 vs 0.26 at +1) — the
distribution is right-skewed in logs, so a given band is easier to exit upward. The series is
**not monotone across horizons**, as the spec allows, because each cell is a point-in-time
classification, not a cumulative event.

**These numbers are the Numbers distribution, re-read.** The run prints the cross-check directly:
at +1, 25.5 % of case paths fall below the continued band and 29.3 % above, against the published
0.26 and 0.29 (the small differences are the 2 dp rounding and the plateau test); for deaths, 24.0 %
below and 22.3 % above against 0.24 and 0.22.

---

## 5. Deliverable 3 — Spillover

`forecasts/all/spread/2026-11-17_full.csv`, **80 rows** (9 neighbours + `ANY_NEIGHBOUR`, × 2 events
× 4 horizons). `source_countries` = `DRC`.

**The neighbour set** is the DRC's nine land neighbours: **Uganda, Central African Republic, South
Sudan, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.** Uganda is *in* — its own
outbreak closed in July 2026 and the spec's `imported_case` event explicitly covers countries that
have had cases before. Kenya and Nigeria are *out* despite having confirmed cases, because neither
shares a land border. Tanzania's frontier runs across Lake Tanganyika with no land crossing but it is
a neighbour on the spec's definition and is kept.

### 5.1 The base rate

In the whole outbreak exactly **one** of the nine has confirmed a case: Uganda, whose outbreak ran
May–July 2026 — **20 confirmed (15 imported from DRC, 5 locally acquired) and 2 deaths**, last case
21 June, last patient discharged 16 July, transmission declared interrupted 28 July, WHO 42-day
countdown completed 27 August. **That is twenty-one consecutive weeks of neighbour-zero**, through
the outbreak's largest weeks. Verified for this window by ECDC's nine dated event pages, WHO AFRO
SitRep 25, the WHO DG's briefing of 11 November, WHO AFRO's release of 15 November, Africa CDC's
press briefing of 15 November, IOM Multi-country Situation Report 26 (13 November), and the US CDC
and NICD pages of 16 November. Every one lists the same four non-DRC countries with cases — Uganda
(ended), France (ended), Kenya and Nigeria — and **no neighbour appears in any of them**.

### 5.2 A structural fact this deliverable had been under-weighting

**Uganda's 20 cases were confined to Kampala and Wakiso districts.** The index case was a Congolese
man admitted to a private hospital in **Kampala** on 11 May and confirmed retrospectively on 15 May;
the subsequent cases were his contacts and health workers, five of them nosocomial
([CDC MMWR mm7522e3](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e3.htm)). **The demonstrated
importation pathway into Uganda was long-distance travel to the capital, not a crossing at
Mpondwe.** And the **Mpondwe / Kasindi-Lubiriha crossing and its market have been closed since
28 May 2026**, reaffirmed on **13 November 2026** by State Minister for Health Dr Charles Ayume, who
said reopening *"is not yet safe"* with cases 20–30 km from the border
([Daily Monitor, 13 Nov](https://www.monitor.co.ug/uganda/news/national/uganda-rwanda-drill-together-to-stop-ebola-at-katuna-border-5669498)).
The last three runs moved the Uganda hazard largely on Mutwanga and the Kasindi corridor; **that
channel is formally shut, and the one that actually produced Uganda's outbreak is the air and
long-road route to Kampala.**

### 5.3 The mechanism, and the dependence assumption behind `ANY_NEIGHBOUR`

For neighbour *i* and week *k* the importation hazard is

```
h_ik = SPREAD_HAZARD[i] · (C_k / C_0) ^ EXPOSURE_ELASTICITY
```

evaluated on the **same simulated case paths** as Numbers and Turning points. **That shared driver
is the dependence assumption**: a path on which the DRC epidemic reaccelerates is a path on which
*every* neighbour's hazard is higher, so the neighbours are positively dependent and
`ANY_NEIGHBOUR` is computed as the **path-fraction with ≥ 1 neighbour event**, never from an
independence product. It therefore respects `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` automatically; the
engine additionally clips `ANY` to the bound computed from the **rounded** per-neighbour values it
is published alongside, so the bound holds on the printed numbers.

Local transmission is modelled conditionally on importation: at the importation week *j*, two things
are drawn **once** — whether this importation ever produces a confirmed locally acquired case
(Bernoulli with `LOCAL_GIVEN_IMPORT[i]`) and how long that takes (Exponential, mean `LOCAL_LAG_WK`
= 2.0 weeks). So `P(local by +k) ≤ P(import by +k)` by construction and both are non-decreasing in k.

**`EXPOSURE_ELASTICITY` raised 0.70 → 0.80.** It was lowered twice because core and periphery were
diverging — the national total fell while the border corridor grew. **That divergence has reversed
completely**: this week the national count was flat (+0.7 %) while the Kasindi corridor fell 28.4 %
in absolute terms and its share fell 13.5 points, and every Uganda-facing Ituri zone took zero. The
border is now moving *faster down* than the nation, so there is no longer any case for damping the
pass-through. It is not taken to 1.0 because the mechanism is real in both directions and will
recur — Haut-Uélé grew 42 % in the same flat week.

### 5.4 How the DRC trajectory near each border enters each neighbour

| neighbour | hazard /wk | change | the DRC-side driver, and the posture |
|---|---|---|---|
| **Uganda** | **0.0440** | **−19.3 %** | **The largest cut of the run, reversing last run's +10.1 %.** Mutwanga halved (40 → 19); the corridor fell 211 → 151 (−28.4 %) with its share 46.6 % → 33.1 %; Beni halved; **all six Uganda-facing Ituri zones took exactly zero**; the model cut Mutwanga 0.831 → 0.634 and Beni 0.762 → 0.339. Posture: Mpondwe closed since 28 May and reaffirmed 13 Nov; locator forms for all arrivals and a transit ban for travellers with recent DRC history (25 Oct); a **Uganda–DRC joint cross-border coordination meeting at Arua City on 4 November**; a five-day **Uganda–Rwanda field simulation at Katuna/Gatuna concluding 12 November**; Africa CDC unlocking US$25m from the Pandemic Fund; Kaseya (15 Nov) calls Uganda "under control". **Against a deeper cut:** Aru's SE43 Rt of 2.98 with P(Rt>1)=100 % against a reported zero; ~32 porous footpaths beside the closed post and IOM's count of **17 priority PoEs in Kasese, 13 of them informal**; **ten Congolese nationals intercepted entering illegally through Echuya National Park, reported 13 November**; Butuhe PoC still closed on the DRC side with no reopening statement; Uganda publishes no routine alert log |
| **Central African Republic** | 0.0265 | **held** | Two-sided and nets to nothing. *Against:* Nord-Ubangi stalled (9 → 10, Yakoma zero) after three weeks of growth; the model cut the province 0.914 → 0.765 and Wapinda 0.939 → 0.869. *For:* IOM records **two alerts identified and verified/referred in CAR during 2–8 November** — the first CAR-side alert activity this series has seen; Kaseya named CAR a **major concern** (15 Nov); **Haut-Uélé grew 42 % with a new zone**, and Haut-Uélé and Bas-Uélé face CAR's Mbomou prefecture, so the CAR-facing exposure is no longer only the Ubangi. **Geography correction:** the Nord-Ubangi cluster sits **upstream of Bangui** facing Basse-Kotto/Mbomou; **Zongo, opposite Bangui, is in Sud-Ubangi**, which has 2 cases and nothing for 21+ days. CAR's only documented screening post — M'Poko Bac at Bangui, filmed 30 October — therefore **faces the dormant stretch**. Fanelli et al. give CAR **low healthcare capacity *and* low emergency preparedness**, the worst pair of the nine. CAR's preventive Ervebo campaign (Jan–Apr 2026, 52,010 doses, 84 % coverage) is **Zaire-species and is not BDBV protection** and is not reflected in the number |
| **South Sudan** | **0.0235** | **+22.4 %** | **The largest raise of the run.** The Haut-Uélé driver turned sharply up and **opened a new front**: +37 cases against 26, a **new health zone (Watsa, 9 cases / 2 deaths, detected through two community deaths)**, **Isiro now the second-highest-P(R_t>1) zone in the country (0.756)** and Haut-Uélé the second province (0.595). SSHAP documents Lasu as road-linked to Haut-Uélé, Nabiapai likewise with a weekly border market at 800–1,000 weekend crossings, and gold moving from Yei into Aba. **WHO has published a numeric importation estimate for this country and only this country, and it rose from 67 % (June) to 99 % (October 2026), nationwide** ([WHO AFRO, 12 Nov](https://afro.who.int/countries/south-sudan/news/first-case-who-helps-south-sudan-prepare-ebola-bundibugyo-virus-disease)). Alert stream: 76 cumulative alerts by 30 Oct, all investigated, 33 lab-negative; a Morobo farmer who had travelled to DRC died 1 Nov, tested negative twice and was **confirmed as yellow fever on 10 November**; an Aweil alert ruled out 5 Nov; **a Yei alert reported pending laboratory results ~12–13 November with no published result at the cutoff**. WHO's own verdict from the 19–24 October full-scale simulation: South Sudan **"can detect BVD but cannot yet contain it safely"**; readiness 72.5 % but laboratory 60 %, point-of-entry surveillance 40 %, IPC 33 %; temporary isolation units in only 8 of 15 high-risk counties; ~US$2m secured against US$11.8m needed. **The corridor is the largest of any DRC land border and it is open** — SSHAP measured ~1,000 people/day on Bunia–Aru–Morobo — and **South Sudan's borders with both DRC and Uganda remain open while the DRC–Uganda border is closed**, so closing one route concentrates movement on this one. *Against a larger raise:* Dungu, the zone actually on the border, is still at **one** cumulative case and has taken zero for seven weeks |
| **Rwanda** | 0.0096 | −6.8 % | The driver that held it steady reversed: Nord-Kivu is now the shrinking half (218 → 163) and what growth remains is ~350 km north of Goma. **Goma took zero again** (1 cumulative); Kayna zero (3); Sud-Kivu dormant at 3 since 29 May. Posture: foreign nationals in DRC within 30 days **denied entry**, residents quarantined, thermal scanners at Rusizi I, Rusizi II and Gatuna, and the **12 November Katuna/Gatuna joint simulation**. Kaseya's Goma/Bukavu warning is *conditional* on a southward spread that has not happened. Trimmed only slightly because the exposure is corridor volume, not adjacent incidence, and a July 2026 mobility preprint found the Lancet ensemble **misclassified Rwanda as low-risk**. No Rwandan ministry update of any kind exists after June 2026 |
| **Republic of the Congo** | 0.0092 | **+15 %** | Restores most of last week's cut. **The driver came back**: Tshopo 96 → 107 after a 4-case week, with Kabondo +5, Makiso-Kisangani +3, Mangobo +1, Tshopo ZS +1 and **Bafwasende breaking a nineteen-day zero** on 12 November. The pathway is named in the sources, not inferred: WHO's v4 RRA flags BDBV cases in **Kisangani**, *"a major port linking the Congo River to Kinshasa and connecting to the Republic of the Congo and indirectly to CAR and Angola"*, warning that many river sites are informal landing stages outside formal oversight; the **IHR Emergency Committee's Temporary Recommendations of 24 August call for surveillance on inland waterway vessels**; and IOM has identified **19 strategic river locations in Tshopo** needing surveillance points. Tshopo's contact follow-up is the worst in the country (71 %), its laboratory is in reagent stock-out, it performed **zero safe burials on five of seven days**, and Bafwasende's response is suspended with two confirmed escapees untraced — so a Tshopo count is a floor. *Against more:* the Brazzaville–Kinshasa flow is conditional on **Kinshasa** being seeded, which has not happened in eight months; Fanelli et al. place RoC outside the continental high-risk quartile, alone among the land neighbours; and **no RoC item of any kind has been published since 1 July 2026** |
| **Burundi** | 0.0075 | held | The week produced the **first positive measurement this deliverable has ever had** for Burundi, and it is a clean zero: IOM records **38,941 screenings with 0 alerts and 0 referrals** during 2–8 November. Sud-Kivu dormant since 29 May. *Against trimming on that:* a screening is not a test, and the DRC-side gap is unchanged — the three Burundi-facing Sud-Kivu points of entry (**Kavimvira, Kalundu Port, Baraka**) have **no isolation facilities** and Sud-Kivu's PoE completeness is 56 % (5 of 9 sites in N°184). N°184 records a body repatriated **from** Burundi to Uvira for burial — the wrong direction for risk, but a demonstration that the corridor carries deceased persons, which IOM names as the pathway formal screening cannot see. **No Burundi-specific item dated anywhere in October or November exists.** Fanelli et al. place Burundi in the lowest readiness tier (low emergency preparedness), reflected in `LOCAL_GIVEN_IMPORT` rather than here |
| **Tanzania** | 0.0045 | held | Nearest affected province ~700 km across a lake. Travel Advisory No. 18 (17 Oct) widened screening to **all** arrivals at air, land and sea PoEs with a mandatory online health form and 21-day follow-up of high-risk travellers; at Kigoma Lake Port screening begins **on the water**, before disembarkation. Fanelli et al.: high healthcare capacity **and** high emergency preparedness. No Tanzania-specific item dated in the window |
| **Zambia** | 0.0028 | held | Five formal DRC crossings screened under ZNPHI (Kasumbalesa, Kashiba, Mokambo, Jimbe, Chembe), but **the affected provinces do not border Zambia** — exposure is long-distance road freight through Katanga, ~1,000 km away. Only 2026 event: two suspected cases on 30 May, **both negative**. High capacity and high preparedness. No Zambia item after August 2026 |
| **Angola** | 0.0022 | held | **The largest information void of the nine, now five and a half months long**: no Ebola-related reporting for Angola of any kind after early June 2026 in Portuguese, English or French. Border provinces on "maximum health alert" across 2,511 km in seven provinces; Cabinda's governor flagged informal crossings; the Lunda Norte training item usually cited dates from **September 2025**. No affected DRC province borders Angola, so exposure is via Kinshasa air and river links — the same Kisangani–Kinshasa axis WHO's v4 RRA names. **Held because the absence is of information, not of risk** |

**`LOCAL_GIVEN_IMPORT`** — probability that an importation produces at least one confirmed locally
acquired case. **The ordering is almost the reverse of the importation ordering**, and that inversion
is the substantive point of this deliverable: the countries most likely to receive a case are not the
ones best able to hold it. The ranking follows Fanelli et al. (medRxiv v2, 4 September), the one
quantitative readiness assessment covering eight of the nine.

```
CAR 0.65 · South Sudan 0.60 · Burundi 0.58 · Republic of the Congo 0.55 · Angola 0.47
Uganda 0.43 · Rwanda 0.37 · Zambia 0.35 · Tanzania 0.35
```

**Every value falls by 0.01, including Uganda's this time, and the reason is a closure rather than
more elapsed time.** Both importation episodes outside the neighbour set have now **formally ended
with zero community transmission**: Kenya's last patient was discharged on **11 November** and the
42-day countdown began, all 135 listed contacts completed 21-day quarantine, and the 8 who tested
positive **were all already in quarantine at onset** — not one chain escaped into the community;
Nigeria's 62 contacts all completed 21-day monitoring by **13 November** with no secondary case.
Uganda is no longer exempted from the trim: it was held at 0.44 last week on the argument that, with
four Uganda-facing Ituri zones resurgent and Mutwanga tripling, a first Ugandan case would likely be
found inside an already-running chain — **all six of those zones took zero this week** and Mutwanga
halved, so that argument no longer holds.

### 5.5 The published probabilities

| neighbour | imported +1 | +2 | +3 | +4 | local +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|---|---|---|
| Uganda | 0.043 | 0.085 | 0.125 | **0.165** | 0.007 | 0.019 | 0.033 | 0.048 |
| Central African Republic | 0.026 | 0.053 | 0.079 | 0.105 | 0.007 | 0.017 | 0.031 | 0.045 |
| South Sudan | 0.024 | 0.047 | 0.070 | 0.094 | 0.006 | 0.015 | 0.026 | 0.038 |
| Rwanda | 0.010 | 0.020 | 0.030 | 0.040 | 0.002 | 0.004 | 0.007 | 0.010 |
| Republic of the Congo | 0.009 | 0.019 | 0.028 | 0.037 | 0.002 | 0.005 | 0.009 | 0.014 |
| Burundi | 0.007 | 0.015 | 0.023 | 0.031 | 0.002 | 0.004 | 0.008 | 0.012 |
| Tanzania | 0.004 | 0.009 | 0.013 | 0.018 | 0.001 | 0.002 | 0.003 | 0.004 |
| Zambia | 0.003 | 0.006 | 0.009 | 0.012 | 0.000 | 0.001 | 0.002 | 0.003 |
| Angola | 0.002 | 0.004 | 0.007 | 0.009 | 0.000 | 0.001 | 0.002 | 0.003 |
| **ANY_NEIGHBOUR** | **0.123** | **0.232** | **0.327** | **0.411** | **0.026** | **0.066** | **0.114** | **0.163** |

Bound check at +1: `max_i p_i = 0.043`, `Σ_i p_i = 0.128`, and `ANY = 0.123` lies between them — close
to the sum because the per-neighbour probabilities are small and the shared-driver dependence is
modest at these levels. Note that CAR's **local_transmission** at +4 (0.045) is almost equal to
Uganda's (0.048) despite CAR's importation probability being a third lower — that is the readiness
inversion doing its work.

**Level check on Uganda.** 0.0440/week gives `P(import by +4) = 1 − exp(−4 × 0.0440) = 0.161`, and at
twenty-one weeks of observed zero, `exp(−21 × 0.0440) = 0.397` — the observed record is comfortably
consistent with this hazard. (The ~0.08/week implied by the Lancet ensemble's reported 94 % over
12 weeks would give `exp(−21 × 0.08) = 0.19`, which the observed zero strains.)

### 5.6 Drivers that could not be assessed

Stated so the absences are not read as zeros.

- **No WHO AFRO External Situation Report 26** (latest is 25, data to 7 November), **no new Disease
  Outbreak News** (DON625 of 6 November remains current) and **no updated Rapid Risk Assessment**
  (v4 of 14 August remains current; DON625 says the revision is in progress). So there is **no
  neighbour-readiness table dated inside the window**.
- **No Africa CDC Executive Brief numbered 160 or above** and no Epidemic Intelligence Weekly Report
  after October. The Africa CDC death-series divergence could not be re-measured.
- **No 2026 IHR, JEE or SPAR capacity score was retrieved for any of the nine.** A country-level
  readiness percentage is published for **South Sudan alone** (72.5 %).
- **No GeneXpert or PCR site inventory for any of the nine**; only South Sudan's national laboratory
  and CAR's Obo mobile laboratory are documented by platform and location. **No isolation or
  treatment-bed count is published for any neighbour.**
- **Nothing at all is published for the CAR prefectures facing the Nord-Ubangi cluster** — no alert
  count, no test log, no bed, no laboratory, no screening throughput. IFRC's Emergency Plan of Action
  MDRCF026 exists on ReliefWeb but returned HTTP 403 to every fetch attempt and is an acknowledged
  unread source.
- **Five of the nine produced no national reporting of any kind in the window** — Rwanda (nothing
  since June), Republic of the Congo (nothing since 1 July), Burundi (nothing since August), Zambia
  (nothing since August) and Angola (nothing since early June). Their absence of cases is an absence
  of any statement either way, not a positive denial.
- **The South Sudan Yei alert of ~12–13 November has no published result** at the cutoff, and South
  Sudan's 15 priority counties are not named.
- **Both published risk models pre-date the Nord-Ubangi, Tshopo and Haut-Uélé expansion** (Fanelli
  data to 22 August; the Lancet ID ensemble calibrated to Ituri), so their country rankings — notably
  Republic of the Congo = low — may understate current exposure via the Congo/Ubangi river axis. The
  Lancet ensemble's per-country probabilities remain paywalled and were read from secondary reporting.
- **No Mpondwe, Bwera or Kasindi throughput figure of any kind exists** in IOM SitRep 26 or anywhere
  else, and N°184 does not mention Kasindi, Lubiriha, Mpondwe or Uganda at all.

---

## 6. Deliverable 4 — Underreporting (present-state nowcast)

`forecasts/all/underreporting/2026-11-17_full.csv`, **6 rows** (3 quantities × 2 metrics), keyed to
`anchor_date` with no horizon column.

### 6.1 The construction

**One** reporting-rate distribution per metric, given as (median, lo90, hi90) and expanded to the 19
quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median:

```
mu = logit(median);  sd_lo = (mu − logit(lo90))/z95;  sd_hi = (logit(hi90) − mu)/z95
Q(q) = expit(mu + sd_lo·z_q)  for q < 0.5;   expit(mu + sd_hi·z_q)  for q ≥ 0.5
```

A two-parameter family cannot honour a median and **both** 90 % bounds at once, and the evidence is
genuinely asymmetric (the upside is bounded by 1, the downside is not bounded away from 0). This
family reproduces all three inputs to machine precision, lives in (0,1) by construction and is
monotone in q. The other two quantities are **exact monotone decreasing transforms**, so their
quantile columns flip sides:

```
underreporting_rate[q]   = 1 − reporting_rate[1−q]
underreporting_factor[q] = 1 / reporting_rate[1−q]
```

Verified on the published file: for cases, `underreporting_rate` lo90 = 0.355 = 1 − 0.645 =
1 − `reporting_rate` hi90; median 0.590 = 1 − 0.410. **Reports still pending are not underreporting**
— they belong to §7.

### 6.2 The inputs

```
REPORTING_RATE = { "cases":  (0.410, 0.250, 0.645),
                   "deaths": (0.610, 0.390, 0.860) }
```

**Cases: median raised 0.395 → 0.410, the first upward move in four runs**, with both tails widened
(0.245 → 0.250 and 0.625 → 0.645).

*The reason is the surveillance arithmetic of §1.5* — the net widened 28.4 % and the count did not
move, with positivity down a third consecutive week to 11.0 %, laboratories 26 → 30, alerts +11.4 %,
contact follow-up recovered from an ending 69.8 % to an ending 83.1 %, and all seven days reported.
**A substantially wider net holding a flat count is the signature of a rising detected share.**

*The second reason is that the model's ascertainment numbers are now usable.* At the 4 November cut
they came from a fit with R-hat 2.145 and bulk ESS 5; at the 9 November cut that fit has **R-hat
1.050 and ESS 41**. Build 3515 carries onset-curve ascertainment at **0.375–0.445** (30 % CrI) and
0.273–0.559 (90 %); a national reporting fraction at **0.530–0.642** (30 %) and 0.384–0.840 (90 %);
and cumulative infections of **19,915–23,745** (30 %) and 15,800–32,172 (90 %) against 11,042
confirmed at its cut — an implied infection-ascertainment of **0.465–0.554** at 30 %. **The model
therefore still carries three different numbers — ~0.41, ~0.51 and ~0.59.** The published median,
0.410, sits on the lowest; the hi90 of 0.645 covers the middle; the top is reachable only in the far
upper tail.

*Against a higher rate, and why the move is 0.015 and not 0.05:*

- **Africa CDC's Kaseya, 15 November:** *"over 80 % of new cases emerged outside contact lists"* and
  the outbreak is *"still not under control"*. (Its 5 November briefing put the same figure above
  85 % and quantified the cause: 137,565 contacts listed against the 641,940 the 2018–2020 ratio of
  57 contacts per confirmed case would imply — **21.4 % of the historical benchmark**.)
- **The Cantine-Aloya massacres cost more than a thousand contacts and three unaccounted confirmed
  cases** (WHO DG, 11 November), with hundreds of confirmed and suspected patients fleeing.
- **ECDC states on every dated page in the window** that the DRC outbreak *"is likely larger than
  currently reported"*; MSF (11 November) that *"the real figures are likely higher"*.
- **INSP's own SE43 reports a structural surveillance hole:** *"37 zones de santé sans notification
  sur > 6 mois … dont 7 sans notification > 12 mois"*, and *"39 % des ZS sans notification sur
  > 6 mois sont dans la province de Ituri, province la plus touchée par la MVE"*.
- Aru's SE43 Rt of 2.98 against a reported zero; Bafwasende suspended since 24 October with two
  confirmed escapees untraced; the Kasenyi CTE not submitting case reports; Bas-Uélé with no
  functional treatment centre.
- **The standing structural anchors**, unchanged: DRC counts **zero probable cases** nationally and
  US CDC records suspected cases and deaths as "temporarily excluded from the count"; Africa CDC's
  **"30–40 % of cases are detected"** (20 August, carried forward in the US CDC CFA assessment of
  2 November); WHO's 14 July statement that the true toll is "at least double" (a rate of at most
  0.50); **the IHR Emergency Committee's 28 August conclusion that true infections could be three to
  four times reported** (0.25–0.33 — which is where the lo90 sits); and Fujiwara & Nishiura
  (*New Microbes New Infect* 2026;72:101811, 7 July), who estimate R0 at 3.26 (95 % CI 3.01–3.52)
  from suspected-plus-confirmed growth against 8.90 (7.17–10.87) from confirmed-only growth and
  attribute the whole discrepancy to ascertainment.

**Signals that could not be assessed:** no serosurvey, no capture-recapture and no burial-based
burden estimate exists for this outbreak; every number above is model- or process-based, and **no
agency published an under-ascertainment multiplier in the window**.

**Deaths: 0.620 → 0.610, trimmed for a third consecutive run**, lower tail widened 0.400 → 0.390 and
upper trimmed 0.870 → 0.860.

*Against a higher rate:*

- **The burial pipeline is the clearest deterioration of the week and it is measured.** On WHO's
  national basis, safe-burial completion fell from 1,062/1,140 (93.2 %) to **1,155/1,359 (85.0 %)**
  with refusals rising from **75 to 113** and requests up 19 %. On INSP's own daily Ituri series the
  week runs **83 %, 66 %, 74 %, 77 %, 63 %, 59 %, 59 %** with failures-and-refusals rising from
  **4 of 77 (5 %) to 23 of 73 (20 %)**. **Tshopo performed zero safe burials on five of the seven
  days** (N°179: *"Le pilier se dégrade"*), and **Bas-Uélé performed zero on all seven**, N°183
  recording a *"gap complet d'équipes EDS"* and N°184 four community deaths signalled and none
  handled. A death outside care has to be found by corpse swab; a burial team that does not arrive is
  a confirmed death that never becomes confirmed.
  *(Note: there is **no national EDS table** in any SitRep — burials are reported only as per-province
  free text with fields varying by day, so the Ituri series above is the only continuous one
  available. N°177 contains no EDS sub-section at all.)*
- **The community share remains the dominant route**: Kaseya "over 65 %" (15 Nov), WHO AFRO
  "two-thirds" (15 Nov), WHO SitRep 25 66.8 % for 1–7 November, and **INSP's SE43 line list 91.6 %**
  on an occurrence basis. This week's swab-confirmed split gives 59.6 % — *lower* than all of them,
  itself consistent with a pipeline swabbing a smaller share of the community deaths that occur.
- **The model's composed death reporting fell.** Build 3515 carries `death_ascertainment` at
  0.879–0.916 (30 %) and `death_confirmation` at **0.356–0.443** (was 0.377–0.475); composed
  multiplicatively that implies **0.313–0.406**, down from 0.33–0.43. The composition **cannot be
  verified** — the methods page does not state it — so it justifies the trim and the wider lower
  tail, not a move of the median to 0.40.
- **The 493 unallocated Ituri deaths** have sat frozen for at least seventeen days.

*For a higher rate, and why the trim is 0.010 rather than 0.030:* safe-burial **requests rose 19 %**
week on week, i.e. the system is being *asked* about more bodies even as it completes a smaller
share; deaths remain intrinsically more visible than infections; and **the reported death count rose
11.4 % in the week the burial pipeline degraded**, which is hard to reconcile with a sharply falling
death ascertainment.

### 6.3 The published values

| metric | quantity | lo90 | median | hi90 |
|---|---|---|---|---|
| cases | reporting_rate | 0.250 | **0.410** | 0.645 |
| cases | underreporting_rate | 0.355 | **0.590** | 0.750 |
| cases | underreporting_factor | 1.55 | **2.44** | 4.00 |
| deaths | reporting_rate | 0.390 | **0.610** | 0.860 |
| deaths | underreporting_rate | 0.140 | **0.390** | 0.610 |
| deaths | underreporting_factor | 1.16 | **1.64** | 2.56 |

---

## 7. Deliverable 5 — Late reporting (recent-week backfill)

`forecasts/all/future_underreporting/2026-11-17_full.csv` (directory name is historical),
**18 rows** (9 per metric). `current_week_ending` = **2026-11-14**.

### 7.1 The two-basis trap, restated because it determines the answer

- **Report-date basis.** Right-truncation of a *completed* week is ≈ zero: a late case enters as a
  *new* case on its entry date and never revises the week it belongs to. That is a counting
  convention, not an absence of delay.
- **Occurrence basis** (symptom onset / date of death) — **what the spec asks for**. It *is*
  right-truncated.

The cohort is the cases (by onset) and deaths (by date of death) in the seven days ending
14 November **that will eventually be reported as confirmed**. Never-reported cases are not in the
denominator, so this deliverable is **pure delay** and partitions cleanly against §6.

### 7.2 The external anchor refreshed, and it moved

**This is the most important new input in this run.** SE43 (extraction dated 01/11/2026) carries the
same slide SE42 did, with new numbers:

> *"Liste linéaire (saisie récente incomplète) — décès confirmés : **453 vs 574 (−21 %)** ; décès
> communautaires : 415 vs 506 (−18 %). Sitrep (11/10-31/10 vs 20/09-10/10) : **767 vs 637 décès
> confirmés (+20 %)**."*

with the windows stated in the slide header as 12/10–01/11 against 21/09–11/10, and the footnote
*"Les décès des derniers jours peuvent encore être complétés."* The implied **completeness ratio** —
how complete a 21-day window is when observed at its end, relative to the same window observed
21–42 days later — is

```
SE43:  (453/574) / (767/637) = 0.7892 / 1.2041 = 0.6554
SE42:  (403/597) / (727/639) = 0.6751 / 1.1377 = 0.5934
```

**The death backfill is measurably faster than it was two weeks ago, by 10.5 % on this statistic.**

### 7.3 The profiles

Per scenario a delay distribution is drawn — a gamma body plus a heavy "dragged backlog" tail
component, with the mean, the coefficient of variation and the tail weight each randomised — and the
cohort's seven onset days are averaged over, giving the cumulative reported share
`trunc[k] = mean over t∈{0..6} of F(t + 0.5 + 7k)`. Then on **every scenario**:

```
unreported_this_week      u0   = 1 − trunc[0]
late_report_fraction_+k        = trunc[k] − trunc[k−1]
still_unreported_+k            = 1 − trunc[k]
```

so `u0 = Σ_k late_k + still_4` and `still_k = u0 − Σ_{j≤k} late_j` hold **exactly on every
scenario**, and only approximately after quantiles are taken (60,000 scenarios, seed 20261119).

| metric | mean (d) | cv | tail weight | tail mean | change |
|---|---|---|---|---|---|
| cases | **7.2** | 0.62 | 0.080 | 25.0 | 7.5 → 7.2, tail 0.085 → 0.080 |
| deaths | **8.2** | 0.65 | 0.090 | 28.0 | 9.9 → 8.2, cv 0.70 → 0.65, tail 0.125 → 0.090 |

Resulting profiles, printed by the run:

```
cases   F(7) 0.539  F(14) 0.880  F(21) 0.955  F(28) 0.973
deaths  F(7) 0.469  F(14) 0.824  F(21) 0.932  F(28) 0.962
```

**Cases — faster, for two reasons.** The model's reporting-delay quantity is no longer drawn from a
broken chain: build 3515 puts the share of eventual reports arriving within 7 days at **0.543–0.558**
(30 % CrI) and 0.518–0.583 (90 %) — essentially unchanged in value, but its onsets fit now has
R-hat 1.050 and ESS 41 against 2.145 and 5. **Last run placed F(7) at 0.514, on its 90 % lower bound,
explicitly because the quantity came from the model's worst-converged fit. That argument is gone**,
and F(7) = 0.539 now sits **just at the lower edge of the 30 % band** and comfortably inside the
90 % band. The pipeline itself also recovered (all seven days reported, follow-up ending at 83.1 %,
samples +28.4 %, 30 laboratories, Magambe PoC back). *Against a larger speed-up, which is why F(7)
lands at the band's lower edge rather than its centre:* the Butembo/Katwa/Musienene strike began on
or before 12 November and covers the **last three days of the cohort week**; the Kasenyi CTE submits
no case reports; Bas-Uélé is paralysed; and only **51.0 %** of investigated suspects reach a
treatment centre within 24 hours, down from 53.1 %.

**Deaths — faster, tracking the anchor, with the offset held constant.** The run's own check prints:

```
SE CHECK deaths: modelled completeness recent 0.586 / older 0.965 = 0.608
                 against INSP SE43 0.655 (SE42 was 0.593);
                 run is 7.3 % slower than the anchor (was 7.3 %)
```

**The external statistic moved +10.5 % and the profile's value for it moved +10.5 % (0.550 → 0.608),
holding the run's conservative offset at 7.3 %.** Nothing is fitted to the run's own output; the
level moves with the anchor and the offset is a stated judgment. The offset is **retained rather
than closed** because the anchor's extraction is dated **1 November** and therefore cannot see the
burial-pipeline deterioration of 8–14 November documented in §6.2.

**A second, independent check on the case profile** still says 7.2 days is if anything optimistic.
The only line-list-grounded delay estimate published for this outbreak is **onset-to-sample**: mean
7.4 days (95 % CrI 5.3–13.5), median 4.8 days (3.46–7.84), N = 129, a Gamma fitted with
double-interval censoring and right-truncation correction (Akilimali et al., *NEJM*
2026;395(6):610–612, online 24 June 2026). **Onset-to-sample is a lower bound on onset-to-report.**
It is not taken literally — the model's fitted 7-day share is calibrated against the published onset
curve rather than a 129-case June sample — but it is why the profile is not sped up to the middle of
the model's band.

### 7.4 The published values (medians)

| metric | u0 (h=0) | late +1 | late +2 | late +3 | late +4 | still +1 | still +2 | still +3 | still +4 |
|---|---|---|---|---|---|---|---|---|---|
| cases | **0.777** | 0.519 | 0.178 | 0.038 | 0.012 | 0.253 | 0.075 | 0.036 | 0.024 |
| deaths | **0.806** | 0.478 | 0.209 | 0.060 | 0.019 | 0.324 | 0.112 | 0.053 | 0.033 |

The identities hold to **0.006 on cases and 0.007 on deaths** at the median
(0.519+0.178+0.038+0.012+0.024 = 0.771 against u0 = 0.777), which is exactly the expected
quantile-vs-scenario discrepancy: the identities are exact per scenario and the medians of a sum are
not the sum of the medians. At **every** quantile level `still_unreported` is non-increasing in k and
≤ `unreported_this_week`, which the validator checks at all 19 levels.

**Signals that could not be assessed:** no line list with onset dates is published, so the delay
distribution is never observed directly; the one external anchor is INSP's SE-slide statistic, whose
extraction is dated 1 November and which measures **deaths only**; **no fitted death-to-report delay
exists anywhere for this outbreak**, so the 1.0-day case–death offset and the tail weight are this
run's judgment on the observed burial queue; **no current laboratory backlog figure exists in any
source** (capacity, throughput and stock-outs are published, queue length is not); and the split
between **refusal** (permanent loss, §6) and **deferral** (recoverable delay, here) is made from the
burial tables' own wording — this week Ituri alone records 23 failures-and-refusals against 14–20
deferrals on the days that print both, and the wording does not separate refusal from failure.

---

## 8. Cross-deliverable reconciliation

Each of the five reconciliations the task requires, with the arithmetic.

### 8.1 Numbers ↔ Turning points

**Satisfied by construction, not by adjustment.** The regime probabilities are computed from the
*same 200,000 paths* as Numbers: each path's reported new-case and new-death series is classified
into exactly one regime and the path weights are summed. **The median is never classified on its
own.** The run prints the cross-check:

```
COHERENCE cases  +1 continued band 399-512 against predictive median 458 (P below 0.255, P above 0.293)
COHERENCE deaths +1 continued band 215-276 against predictive median 242 (P below 0.240, P above 0.223)
```

against published `peak_decline` 0.26 / `reacceleration` 0.29 for cases and 0.24 / 0.22 for deaths.
The small residuals are the 2 dp rounding and the plateau test, which is empty here.

### 8.2 Numbers ↔ Underreporting

**Numbers forecasts *reported* counts, so ascertainment enters it only through *changes* in reporting
over the window — not through its level.** This run assumes **ascertainment is stable in level over
the four-week horizon with a small one-off drag at +1**: that drag is `SHADE_SURVEILLANCE` = 0.990,
and it is a reporting term, not a transmission term. **Nothing in §6's level feeds the Numbers
median.** The one place the two must not contradict each other is the reported death-to-case
relationship, because cases and deaths have *different* ascertainment (0.410 against 0.610). That is
handled by modelling deaths through the **reported** ratio `RATIO_0` = 0.5293 rather than through a
true CFR, so the different ascertainment of the two metrics is absorbed into a single reported ratio
that is calibrated against eleven observed reported ratios (mean 0.497, log-sd 0.064).

The consistency check that matters is the implied true burden:

```
true cases  ≈ 11,376 / 0.410 = 27,746
true deaths ≈  5,568 / 0.610 =  9,128
implied true CFR = 0.329    (reported CFR 0.489)
```

against the published model's **infection-based CFR of 0.50–0.55 at 30 % CrI and 0.41–0.63 at 90 %**,
and against its cumulative-infection posterior of 19,915–23,745 (30 %) and 15,800–32,172 (90 %).
**This run's implied 27,746 true cases is above the model's 30 % band and inside its 90 % band.**

**This is the largest disclosed weakness of the underreporting deliverable and it is narrowing but
has not closed.** The implied true CFR has gone 0.311 → 0.329 against an unchanged 90 % lower bound
of 0.41, and the deaths/cases reporting-rate ratio has narrowed for a **fourth consecutive run**:
1.671 → 1.646 → 1.570 → **1.488**. It cannot be closed without abandoning either the ~0.41 case
reporting rate (which Africa CDC, WHO, the IHR Emergency Committee and the model's own onset curve
all support) or the model's structural CFR. **It is narrowed, not hidden.**

### 8.3 Late reporting ↔ Underreporting

**The two partition the missing reports**: §6 covers reports that never arrive, §7 the delay among
reports that do. The implied share of the cohort's **true** cases and deaths reported as confirmed by
+k is `reporting_rate × (1 − still_unreported_+k)`, assuming the cohort's ascertainment matches the
nowcast. The run prints it:

| metric | reporting_rate | by week end | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|---|
| cases | 0.410 | 0.091 | 0.306 | 0.379 | 0.395 | **0.400** |
| deaths | 0.610 | 0.119 | 0.413 | 0.541 | 0.578 | **0.590** |

**Is this plausible?** Yes, and the shape is the point. Only **9.1 %** of the cohort's true cases are
confirmed by the end of the week they occur in — which is exactly what a 7.2-day mean onset-to-report
delay against a 3.5-day mean elapsed time implies, and is consistent with Africa CDC's statement that
most cases are found outside the contact list rather than prospectively. By +4 the figure has reached
0.400 against an eventual ceiling of 0.410, i.e. **97.6 % of everything that will ever be reported has
arrived within four weeks**, with the residual 2.4 % in the dragged tail. For deaths the ceiling is
0.610 and +4 reaches 0.590, i.e. 96.7 %. **Deaths are slower to arrive but end higher**, which is the
correct ordering: a death is more visible than an infection but takes longer to confirm because it
requires a burial team and a post-mortem swab.

### 8.4 Late reporting ↔ Numbers

**Late reports arriving inside the horizon intervals are part of the reported counts in Numbers**, and
the two must assume the same backlog arrival. They do, in both directions:

- **The dip was not extrapolated.** §3's central path sits at 460, *above* the observed 456, because
  `SHADE_SURVEILLANCE` recognises that part of the recent count is delayed rather than absent — in
  particular Nord-Kivu's −25 % week, which coincides with the Aloya displacement and the
  Butembo/Katwa/Musienene strike. Read in light of §7, a cohort whose 7-day completeness is 0.539
  cannot have its recent weeks read at face value as a trend.
- **The backlog release is not double-counted either.** `SHADE_SURVEILLANCE` is a *drag* of 1.0 % at
  the mean, applied once; the matching *rebound* is not added to +2…+4, because on the report-date
  basis a late case enters as a new case on its entry date and is therefore already inside the
  weekly counts the model is fitted to. The eleven-week history on which `G_LONG`, `G_NOW` and the
  trend candidates are computed is itself a report-date series containing all historical backfill, so
  the average backlog arrival rate is already in the fitted trend. **What is *not* in it is a
  one-off, which is what the 1.0 % shade represents.**
- **The direction is stated explicitly:** if the Butembo/Katwa/Musienene strike settles inside the
  horizon, the +2 or +3 week will carry a visible backlog spike. That possibility is carried in the
  upper quantiles of Numbers (the +2 hi90 is 768 against a median of 458) and in
  `reacceleration` ≈ 0.29, **not** in the median.

### 8.5 Spillover ↔ the rest

**Same anchor, same hotspot reads, same simulated paths.** The spillover hazards are evaluated on the
*identical* case paths `C_k` that produce Numbers and Turning points, scaled by
`(C_k/C_0)^0.80`, so the `reacceleration` paths of §4 are exactly the paths on which every
neighbour's importation hazard is highest. The per-neighbour *levels* then come from the same
geography §1.7 computes:

- **Uganda** is cut 19.3 % because the Kasindi corridor — 151 of 456 cases against 211 of 453 — and
  the six Uganda-facing Ituri zones — exactly zero — are the DRC-side quantities that drive it, and
  both fell in the same week the nation was flat.
- **South Sudan** is raised 22.4 % because Haut-Uélé, whose zones feed Lasu and Nabiapai, grew 42 %
  and opened a new health zone, and because Isiro is now the second-highest-P(R_t>1) zone nationally.
- **Republic of the Congo** is raised 15 % because Tshopo restarted (96 → 107) and Kisangani is the
  river port on the axis WHO's RRA names.
- **CAR** is held because Nord-Ubangi's stall and Haut-Uélé's growth pull in opposite directions
  across two different stretches of the same frontier.
- **Rwanda** is trimmed because Nord-Kivu — the Rwanda-facing province — shrank 25 % and its
  remaining growth is 350 km from Goma.

**The turning-point read enters too:** `reacceleration` at ≈ 0.29 on cases is the probability mass on
paths where border exposure rises. Its effect is visible but small at these levels: a flat-path
calculation (every `C_k = C_0`, so every hazard is exactly `SPREAD_HAZARD[i]`) gives
`1 − exp(−4 × Σ h_i) = 1 − exp(−4 × 0.1298) = 0.405` at +4, against the simulated **0.411** — the
excess is the convexity of the hazard scaling over the case paths, i.e. the reacceleration paths
contribute more than the decline paths subtract.

---

## 9. Self-check

Run `python3 reasoning/code/validate_2026_11_17.py`. It exits 0 with:

```
All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160 rows).
```

An **independent** second check was also written and run against the emitted CSVs without importing
the run file (re-deriving every constraint from the spec text):

| deliverable | rows | checks |
|---|---|---|
| Numbers | **16** | header exact; 19-column interval ordering everywhere; non-negative integers; cumulative ≥ anchor and non-decreasing across horizons at every quantile; **`+1` cumulative = anchor + `+1` new at all 19 quantiles** |
| Turning points | **40** | header exact; probabilities in [0,1] to exactly 2 dp; `continued_trend + any_substantial_change = 1`; `any_substantial_change = plateau + peak_decline + reacceleration`; regimes computed on new cases and new deaths from the Numbers paths; non-monotonicity across horizons permitted and present |
| Spillover | **80** | header exact; 3 dp; non-decreasing across +1…+4 for both events; `local_transmission ≤ imported_case` at every horizon; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` on the **published rounded** values |
| Underreporting | **6** | header exact (no horizon columns); rates 3 dp, factor 2 dp; interval ordering; all three quantities verified to be **exact roundings of one split-logit-normal** — `underreporting_rate[q] = 1 − reporting_rate[1−q]` and `underreporting_factor[q] = 1/reporting_rate[1−q]` reproduce the published strings character-for-character |
| Late reporting | **18** | header exact; 3 dp; fractions in [0,1]; interval ordering; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at **all 19 quantile levels**; median identity residual 0.006 (cases) / 0.007 (deaths) |

**Shared frame:** `forecast_date = 2026-11-17` and `anchor_date = 2026-11-14` are identical in all
five files; `days_from_anchor` ∈ {7,14,21,28} matches `horizon` ∈ {+1…+4} and `horizon_date` ∈
{2026-11-21, 2026-11-28, 2026-12-05, 2026-12-12} in all three horizon-bearing files;
`current_week_ending = 2026-11-14`; `country = DRC`; `source_countries = DRC`.

**Every reconciliation in §8 holds or is explained**; the one open tension — the implied true CFR of
0.329 against the model's 0.41–0.63 at 90 % — is quantified in §8.2 and has narrowed for a fourth
consecutive run.

---

## 10. Source list

Every current-outbreak figure used above, with URL and publication date.

**Primary (DRC INSP, `insp.cd`)**
- SitReps N°177 (pub 8 Nov), N°178 (9 Nov), N°179 (10 Nov), N°180 (11 Nov), N°181 (12 Nov),
  N°182 (13 Nov), N°183 (14 Nov), **N°184 (15 Nov)** — URLs in §1.1.
- SE43 weekly bulletin, [`Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf),
  uploaded 10 Nov 2026, CNC meeting of 4 Nov; [post](https://insp.cd/semaine-epidemiologique-43-reunion-du-04-novembre-2026/).
- WordPress REST APIs used to establish non-publication of N°185/N°186 and SE44/SE45:
  `https://insp.cd/wp-json/wp/v2/media?per_page=100&orderby=date&order=desc` and
  `https://insp.cd/wp-json/wp/v2/posts?per_page=50&orderby=date&order=desc`.

**International agencies**
- ECDC, event 2026-EIP-00026, dated pages [9 Nov](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09),
  10, 11, 12, 13 and [16 Nov 2026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-16).
  (ECDC discontinued the weekly CDTR in October 2026 in favour of these daily pages; the CDTR archive
  ends at week 42.)
- WHO AFRO, **Weekly External Situation Report 25**, data to 7 Nov, pub 10 Nov 2026 —
  [PDF](https://iris.who.int/bitstreams/eb1ff8a3-b3b3-420f-b505-e372a5a38a21/download).
- WHO, **Disease Outbreak News DON625**, 6 Nov 2026 (data to 3 Nov) —
  [link](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625). No newer DON exists.
- WHO Director-General, remarks to the Member State briefing, **11 Nov 2026** (Aloya contact losses,
  national plan extended to January 2027, TUMAINI vaccine candidates).
- WHO AFRO news release, **15 Nov 2026** ("400 to 500 new cases each week"; epicentres under control;
  >80 attacks on health care).
- WHO AFRO, **South Sudan preparedness**, [12 Nov 2026](https://afro.who.int/countries/south-sudan/news/first-case-who-helps-south-sudan-prepare-ebola-bundibugyo-virus-disease)
  (importation risk 67 % → 99 %; readiness 72.5 %; "can detect but cannot contain").
- WHO AFRO, South Sudan simulation exercise, 26 Oct 2026.
- WHO **Rapid Risk Assessment v4**, 14 Aug 2026 —
  [PDF](https://cdn.who.int/media/docs/default-source/_sage-2026/web_20260814_ebola-bundibugyo-virus-disease--democratic-republic-of-the-congo_v4.pdf). Still current.
- Africa CDC, [statement on the Nord-Kivu attack](https://africacdc.org/news-item/africa-cdc-statement-on-the-attack-in-north-kivu-drc/), 8 Nov 2026.
- Africa CDC (Kaseya), press briefing **15 Nov 2026**, via
  [Al Jazeera](https://www.aljazeera.com/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control)
  (">80 % of new cases outside contact lists"; ">65 % of deaths in the community"; US$1.3bn of
  US$2.9bn released).
- US CDC, [situation summary](https://www.cdc.gov/ebola/situation-summary/index.html), updated 16 Nov 2026.
- US CDC CFA, [scenario assessment](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html), 2 Nov 2026.
- US CDC MMWR [mm7522e3](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e3.htm) (Uganda index case).
- NICD South Africa, [BVD updates](https://www.nicd.ac.za/bundibugyo-virus-disease-updates/), updated 16 Nov 2026.
- IOM, **Multi-country Situation Report No. 26**, data 2–8 Nov, pub 13 Nov 2026 (CAR 2 alerts;
  Burundi 38,941 screenings / 0 alerts; South Sudan 226,682 screenings; Magambe PoC resumed).
- IOM press release, ["71 Ebola Cases Detected on DRC Routes"](https://www.iom.int/news/71-ebola-cases-detected-drc-routes-funding-gap-risks-outbreak-remaining-out-control-iom-warns), 10 Nov 2026
  (17 PoEs in Kasese, 13 informal; 19 river locations in Tshopo).
- UNICEF Humanitarian Situation Report No. 3 (regional preparedness), 9 Nov 2026.
- International Medical Corps Situation Report #15, 10 Nov 2026.
- MSF, ["Broader use of ERVEBO®…"](https://reliefweb.int/report/democratic-republic-congo/broader-use-ervebor-vaccine-could-help-protect-people-bundibugyo-ebola-outbreak-today), 10 Nov 2026; MSF "Behind the mask", 11 Nov 2026.
- CARE DRC statement, 13 Nov 2026.

**Models and literature**
- `epiforecasts/BVDOutbreakSize` build **`results-3515`**, released 16 Nov 2026, data cut 9 Nov —
  [releases](https://github.com/epiforecasts/BVDOutbreakSize/releases), `dev` site
  `https://epiforecasts.io/BVDOutbreakSize/dev/`, assets `national_estimates.csv`, `forecast.csv`,
  `province_estimates.csv`, `zone_estimates.csv`, `confirmed_cfr_summary.csv`,
  `cumulative_cases_by_stream.csv`.
- **BDBV Modeling Hub** (InsightNet-US / ACCIDDA / epiEngage / Kinshasa SPH / INSP), round
  reference_date 2026-11-14 — [repo](https://github.com/InsightNet-US/BDBV-Modeling-Hub),
  [dashboard](https://insightnet-us.github.io/BDBV-Modeling-Hub-Dashboard/).
- Ebengo DM *et al.*, *Science*, 12 Nov 2026, doi [10.1126/science.aej4586](https://doi.org/10.1126/science.aej4586).
- Akilimali P *et al.*, *NEJM* 2026;395(6):610–612, online 24 Jun 2026 (onset-to-sample delay).
- Fujiwara & Nishiura, *New Microbes New Infect* 2026;72:101811, 7 Jul 2026 (R0 and ascertainment).
- Fanelli *et al.*, medRxiv v2, 4 Sep 2026 (neighbour readiness).
- Verheyden JG & Mudogo CN, Research Square preprint, 10 Nov 2026,
  doi [10.21203/rs.3.rs-11498099/v1](https://doi.org/10.21203/rs.3.rs-11498099/v1) (surveillance under
  epidemic load; retrospective to 31 Aug).
- SSHAP Brief 1, Sep 2026, doi 10.19088/MHRN.2026.001 (South Sudan–DRC cross-border dynamics).

**Regional / national (neighbours)**
- Daily Monitor, [13 Nov 2026](https://www.monitor.co.ug/uganda/news/national/uganda-rwanda-drill-together-to-stop-ebola-at-katuna-border-5669498)
  (Mpondwe stays closed; Katuna/Gatuna simulation; Echuya interceptions); Daily Monitor, 24 Oct 2026
  (locator forms, transit ban); [allAfrica, 13 Nov 2026](https://allafrica.com/stories/202611130521.html).
- Ghana Eye Report, [13 Nov 2026](https://www.ghanaeyereport.com/drc-health-workers-walk-out-over-pay-working-conditions-as-deadly-ebola-outbreak-surges-in-north-kivu/) (Butembo/Katwa/Musienene strike).
- Infection Control Today, [13 Nov 2026](https://www.infectioncontroltoday.com/view/bundibugyo-ebola-drc-what-puts-frontline-health-workers-risk-) (strikes; Kasenyi CTE not reporting).
- Radio Tamazuj, "Fatal yellow fever case confirmed in Morobo County" (10 Nov 2026); Eye Radio,
  Aweil alert negative (5 Nov 2026).
- Africanews/AFP, [30 Oct 2026](https://www.africanews.com/2026/10/30/car-tightens-border-checks-tightened-as-dr-congos-ebola-cases-rise/) (M'Poko Bac screening).
- Rwanda MoH, [notice of 22 May 2026](https://www.moh.gov.rw/news-detail/notice-on-enhanced-ebola-prevention-measures); WHO AFRO Congo, [1 Jul 2026](https://www.afro.who.int/countries/congo/news/republic-congo-strengthens-ebola-preparedness-points-entry);
  WHO AFRO CAR, [10 Aug 2026](https://www.afro.who.int/countries/central-african-republic/news/facing-risk-ebola-central-african-republic-strengthens-preparedness);
  The Chanzo, [18 Oct 2026](https://thechanzo.com/2026/10/19/tanzania-widens-ebola-screening-to-all-arrivals-as-kenyas-cases-hit-seven) (Tanzania Travel Advisory No. 18).
