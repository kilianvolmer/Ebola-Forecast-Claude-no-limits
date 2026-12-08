# BDBV 2026, DR Congo — forecast run of 2026-12-08

**Anchor: Saturday 5 December 2026 — 12,758 confirmed cases / 6,332 confirmed deaths.**
Source: INSP SitRep N°205/MVE-BDBV/05/12/2026, reporting date 5 December, publication date
6 December, file uploaded to insp.cd at **2026-12-07T08:56:21**
([PDF](https://insp.cd/wp-content/uploads/2026/12/SitRep_N205_05-12-2026_corrige_VF.pdf)).

Everything below is produced by `reasoning/code/run_2026_12_08.py`, which drives the Monte-Carlo
engine in `reasoning/code/bdbv_model.py`. **No CSV value is typed anywhere in this repository.**
Every judgment call is a named parameter in that file with its dated evidence in the comment
immediately above it. To reproduce:

```sh
python3 reasoning/code/run_2026_12_08.py        # build the five CSVs
python3 reasoning/code/validate_2026_12_08.py   # re-check every constraint
```

## The five output paths

| Deliverable | Path | Rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-08_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-08_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-08_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-08_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-08_full.csv` | 18 |

Frame shared by all five: `forecast_date` 2026-12-08, `anchor_date` 2026-12-05,
`current_week_ending` 2026-12-05, `country`/`source_countries` DRC, horizons
+1 → 2026-12-12 (7 days from anchor), +2 → 2026-12-19 (14), +3 → 2026-12-26 (21),
+4 → 2027-01-02 (28). Weeks are **Sunday–Saturday**, INSP's own epi-week convention, unchanged
from the previous run.

**Neighbour set (9):** Uganda, South Sudan, Central African Republic, Rwanda, Republic of the
Congo, Burundi, Tanzania, Zambia, Angola — the DRC's nine land neighbours, ordered by this run's
assessed importation risk. Kenya (9 confirmed cases) and Nigeria (1) are **excluded**: neither
shares a land border with DRC. Uganda is **included** despite its own outbreak having ended,
because the spec's `imported_case` event explicitly covers "countries that have had cases before".

---

## 1. The data

### 1.1 The daily chain through the anchor week

All seven days read from their own PDFs with `pdftotext -layout`; each report identified by the
data date printed **inside** the PDF. N°199 is under `https://insp.cd/wp-content/uploads/2026/11/`
and N°200–N°205 under `https://insp.cd/wp-content/uploads/2026/12/`.

| date | SitRep | publ. | uploaded (GMT) | cum cases | cum deaths | 24 h | comm+CTE | samples | pos. | f/u |
|---|---|---|---|---|---|---|---|---|---|---|
| Sat 28/11 | N°198 | 29/11 | 2026-11-30T18:45:58 | 12,318 | 6,056 | 64 | 21+10 | 546 | 11.7 % | 74.4 % |
| Sun 29/11 | N°199 | 30/11 | 2026-11-30T18:53:44 | 12,366 | 6,082 | 48 | 14+12 | 419 | 11.4 % | 77.8 % |
| Mon 30/11 | N°200 | 01/12 | 2026-12-02T08:12:12 | 12,426 | 6,122 | 60 | 26+14 | 514 | 12.4 % | 81.3 % |
| Tue 01/12 | N°201 | 02/12 | 2026-12-03T06:47:42 | 12,484 | 6,162 | 58 | 25+15 | 543 | 10.7 % | 81.2 % |
| Wed 02/12 | N°202 | 03/12 | 2026-12-04T10:51:50 | 12,550 | 6,209 | 66 | 27+20 | 567 | 11.6 % | 80.3 % |
| Thu 03/12 | N°203 | 04/12 | 2026-12-05T10:32:40 | 12,617 | 6,258 | 67 | 30+19 | 491 | 13.6 % | 82.6 % |
| Fri 04/12 | N°204 | 05/12 | 2026-12-05T19:34:47 | 12,668 | 6,289 | 51 | 20+11 | 631 | 8.1 % | 82.4 % |
| **Sat 05/12** | **N°205** | **06/12** | **2026-12-07T08:56:21** | **12,758** | **6,332** | **90** | **30+13** | **443** | **20.3 %** | **81.0 %** |

**The anchor week (Sun 29 Nov – Sat 5 Dec) is 440 confirmed cases and 276 confirmed deaths.**

Internal checks, all asserted in code:

* All seven case transitions equal that report's own stated 24 h count exactly — 48, 60, 58, 66,
  67, 51, 90 — summing to 440.
* All seven death transitions equal the stated community + intra-CTE split exactly — 26, 40, 40,
  47, 49, 31, 43 — summing to 276. **No defect this week.**
* Printed positivity = stated new cases ÷ samples on all seven days.
* The eight-province Tableau 1 sums exactly to the national cumulative in both bracketing reports
  (N°198 and N°205), and **every one of the 70 zone rows of Tableau 2 sums exactly to its printed
  province row in both** (verified in code for both tables).
* The 493 unallocated Ituri deaths (the "A ventiler" row) are still frozen at 0 cases / 493
  deaths — a thirty-day freeze.

**N°206 and N°207 (data of 6 and 7 December) had not been published at this cutoff.** The media
endpoint `https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc`
stops at N°205. Note also that **INSP's publication cadence has slipped**: N°202 (data 2 Dec)
appeared on 4 Dec, N°203 and N°204 both on 5 Dec, and N°205 only on 7 Dec, against a historical
norm of next-day publication. The series therefore runs only to 5 December — a three-day
truncation at the cutoff — which is why 5 December is the anchor.

Independent corroboration of the anchor: the **US CDC situation summary** (updated 7 December 2026,
<https://www.cdc.gov/ebola/situation-summary/index.html>) gives DRC 12,758 / 6,332 as of 5 December,
reproducing N°205 exactly. **WHO DON632** (published 4 December 2026, data to 2 December,
<https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632>) gives 12,550 / 6,209 —
exactly N°202 — and states "an additional 937 confirmed cases including 531 confirmed deaths since
the 20 November update", which reproduces 12,550 − 11,613 and 6,209 − 5,678 exactly.
**ECDC**'s multi-country page (updated 4 December) gives 12,484 / 6,162 labelled "2 Dec"; that is
INSP's **1 December** value (N°201), i.e. ECDC is mislabelled by one reporting day, not in conflict.
No source disagrees with the anchor once its data-as-of date is honoured.

### 1.2 The weekly series (Sunday–Saturday, report-date basis)

| week ending | cases | deaths | | week ending | cases | deaths |
|---|---|---|---|---|---|---|
| 2026-09-05 | 563 | 264 | | 2026-10-24 | 509 | 280 |
| 2026-09-12 | 596 | 300 | | 2026-10-31 | 503 | 262 |
| 2026-09-19 | 472 | 224 | | 2026-11-07 | 453 | 220 |
| 2026-09-26 | 395 | 202 | | 2026-11-14 | 456 | 245 |
| 2026-10-03 | 477 | 213 | | 2026-11-21 | 445 | 242 |
| 2026-10-10 | 434 | 222 | | 2026-11-28 | 497 | 246 |
| 2026-10-17 | 477 | 225 | | **2026-12-05** | **440** | **276** |

One historical Saturday is missing — 3 October, N°142 was never published — and is **not imputed**:
the fortnight 26 Sep – 10 Oct is observed at both ends and split using INSP's own published SE40
weekly figure (434 / 222 for the week ending 10 October), so the pair is observed exactly and no
window used below starts inside it.

**Cross-check against INSP's own weekly bulletin.** The SE47 bulletin
([`Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf`](https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf),
uploaded 2026-12-07T08:51:59, CNC meeting of 2 December, data 22–28 November) prints **497 cases
and 246 deaths** for 22–28 November — exactly the previous anchor week of this series, computed
independently from the daily cumulative chain.

**WHO AFRO External Situation Report 29** (data as of 29 November,
[PDF](https://iris.who.int/bitstreams/724b2c0a-50d7-4d1c-99cc-51f2fb5c43e2/download)) reports
480 cases / 250 deaths in ISO week 48 and 454 / 241 in week 47. That is **not** a conflict with
445 / 497: AFRO uses ISO weeks (Mon 23 – Sun 29 Nov), this series uses INSP's Sunday–Saturday
epi-weeks. Both are report-date based.

### 1.3 Is the case fall / death rise a grid artefact? No, and it is checked

On the Saturday–Friday grid the 2026-11-24 run used, extended one week with
12,668 − 12,254 = **414 cases** and 6,289 − 6,025 = **264 deaths** (N°197 → N°204):

| | 4 wk | 6 wk | 8 wk | mean |
|---|---|---|---|---|
| cases, Sun–Sat grid | +0.034 %/wk | −1.18 % | −1.24 % | **−0.80 %** |
| cases, Sat–Fri grid | −0.64 % | −3.20 % | −1.95 % | **−1.93 %** |
| deaths, Sun–Sat grid | +3.74 % | +1.67 % | +0.78 % | **+2.06 %** |
| deaths, Sat–Fri grid | +4.42 % | +0.57 % | +0.71 % | **+1.90 %** |

**Same sign on both metrics in all six windows.** The divergence between cases and deaths is in
the data, not in the calendar.

### 1.4 The epicentre has moved — this is the run

Zone-level deltas from Tableau 2 of N°198 and N°205 (both tables fully reconciled against their
printed province rows and the national total):

| province | cases 15–21 Nov | 22–28 Nov | **29 Nov – 5 Dec** | deaths 15–21 | 22–28 | **29 Nov – 5 Dec** |
|---|---|---|---|---|---|---|
| Nord-Kivu | 227 | 253 | **253** | 139 | 145 | **168** |
| Ituri | 194 | 197 | **171** | 89 | 91 | **99** |
| Haut-Uélé | 22 | 38 | **14** | 12 | 10 | **6** |
| Tshopo | 2 | 9 | **2** | 4 | 0 | **3** |
| Sud-Kivu, Bas-Uélé, Sud-Ubangi, Nord-Ubangi | 0 | 0 | **0** | 0 | 0 | **0** |

(The first two columns are INSP's own SE46 and SE47 provincial tables, which this series
reproduces exactly from the daily chain.)

**Nord-Kivu takes 57.5 % of the week's cases and 60.9 % of its deaths — its largest share of the
outbreak. Ituri falls below 40 % of new cases for the first time.**

**Beni alone produced 123 cases and 101 deaths** — 28.0 % of the national week's cases and 36.6 %
of its deaths, at a one-week reported death-to-case ratio of **0.821** against a national 0.627
and its own cumulative case-fatality of 65.7 %. SE47's 21-day community-death table independently
puts Beni at 68 deaths — **50 % of all community deaths in the country** — with Oicha (15) and
Mabalako (11) next. Three of the four largest community-death zones are on the Beni–Butembo axis,
the 2018–2020 epicentre.

Border-facing zone deltas, all computed from the same two tables:

| facing | zones | new cases, 29 Nov – 5 Dec | previous week |
|---|---|---|---|
| Uganda, Kasindi–Mpondwe corridor | 12 Nord-Kivu zones | **241** (54.8 % of national, 34.4/day) | 232 (46.7 %, 33.1/day) |
| Uganda, Lake Albert / West Nile | 6 Ituri zones | **1** (Mahagi) | 4 |
| South Sudan | Haut-Uélé | **14** | 38 |
| Republic of the Congo | Tshopo | **2** (Makiso-Kisangani 0) | 9 (Makiso 8) |
| CAR | Nord-Ubangi + Bas-Uélé + Sud-Ubangi | **0** | 0 |
| Rwanda | Kibirizi + Goma + Kayna | **0** | 1 (Kibirizi opened) |
| Burundi | Sud-Kivu | **0** | 0 |

**Every border except Uganda's went quiet or quieter.** Kibirizi — the zone that opened toward
Rutshuru on 22 November — is still frozen at one case and one death.

**No new health zone was touched on any of the seven days.** All seven SitReps print "Aucune
nouvelle zone de santé n'a été touchée au cours des dernières 24 heures"; the count holds at
**69 of 178 (38.8 %)**. AFRO SitRep 29 adds that 25 health zones reported no case at all in weeks
46–48, including Mahagi, Tchomia, Goma, Kayna, Dungu, Gombari, Yakoma and Bulu.

### 1.5 Surveillance pipeline

| | week to 28 Nov | **week to 5 Dec** |
|---|---|---|
| samples analysed | 3,560 | **3,608 (+1.3 %)** |
| positivity | 13.96 % | **12.20 % (−12.6 %)** |
| contact follow-up, weekly mean | 78.81 % | **80.94 %** |
| community share of confirmed deaths | 65.4 % | **62.3 %** |
| post-mortem share of **new cases** | 32.4 % | **39.1 %** |

**The surveillance signal inverts back.** Fewer cases on a slightly larger net is the mirror image
of last week's "more cases on fewer tests", and the ordinary signature of declining incidence
rather than of a testing change. Contact follow-up improved for the first time in three weeks, with
no day below 77.8 % where last week ended at 74.4 %, the lowest in the series. WHO DON632
independently records contact follow-up averaging 81 % over 21 days against a 95 % target.

**The last day is a large caveat.** Saturday 5 December printed **90 cases on 443 samples —
20.3 % positivity, the highest single-day positivity in this series** — a 76.5 % jump on the
previous day, which INSP itself flagged in the report's own highlight text. Nord-Kivu's lab
breakdown that day splits it: 13 % positivity on 191 new living-patient samples, 20 % on 45
re-swabs and **28 % on 64 death samples**. The anchor day is a post-mortem-swab day, not a
transmission-surge day, and it enters this run as a one-day caution carried in `NB_SIZE_CASES` and
`TAU_DRIFT`, not as a parameter of its own.

### 1.6 The operational picture

Occurrences of "grève"/"greve" per SitRep: N°199–N°204 **zero**, N°205 **one** ("une grève des
prestataires au CT Masereka"). The November strike wave has not returned.

**What improved:** report completeness on the anchor day — Ituri 96.8 % (60/62 structures), Tshopo
100 % (18/18), Bas-Uélé 86.4 %, Nord-Kivu 87.0 %; points of entry screened 157,652 travellers in
Ituri at 96.4 % coverage, 103,250 in Nord-Kivu at 97.6 %, 87,668 in Haut-Uélé at 99.6 %; Nord-Kivu
ran 80 safe burials on the anchor day with only 2 swab failures.

**What is new and negative, all dated:**

* **First-line providers' bonuses for September *and* October are still unpaid** (N°205: "Retards
  de paiement des primes des prestataires de première ligne (mois de septembre et octobre)
  provoquant une démotivation globale"). Two months of arrears carried into the forecast window —
  exactly what preceded the November strike wave. AFRO SitRep 29 lists the same item as an
  operational constraint in several provinces.
* **Haut-Uélé's report completeness is 71 % (12 of 17 structures)** on the anchor day, the worst of
  any province, in the same week its case count fell 38 → 14. Part of that fall is a reporting fall.
* **Tshopo's burial and swab pipeline stopped completely on 4 December**: N°204 records twelve
  death alerts, "aucune intervention ni prélèvement n'a pu être réalisé", every one deferred, for
  want of trained mortuary staff, incinerators and team motivation. N°205 managed 2 swabs on 13
  alerts.
* **Nord-Kivu's death-alert queue is growing**: N°205 records 86 alerts carried over from the
  previous day plus 88 received, 80 burials performed and **87 deferred to the next day**.
* **Ituri's safe-burial swab failures ran 11–23 % all week** and burial completion 62–86 %.
* **Security**: Tshopo reported "incidents sécuritaires et opérationnels majeurs, incluant des
  résistances de la population, des menaces ou agressions d'acteurs de la riposte, et
  l'arrestation arbitraire de deux médecins traitants dans la ZS Lubunga" (N°205). Haut-Uélé's team
  was **refused access to a military camp** at the Aéro Matari point of control in Isiro to recover
  a body. N°205 records persistent threats against health workers "notamment dans la zone de
  Butembo" and access "parfois restreints ou refusés par certains services de sécurité". A burial
  in Beni required an armed escort.

**And the single most important new fact of the week, which postdates the anchor:**

> On **6 December 2026** the WHO Director-General said that relentless fighting in eastern DRC is
> **actively derailing the Ebola response in Ituri, Haut-Uélé and North Kivu**, and that if the
> violence does not stop, containment becomes **"nearly impossible"**.
> ([Al Jazeera, 6 Dec 2026](https://www.aljazeera.com/news/2026/12/6/who-warns-violence-in-drc-making-it-nearly-impossible-to-contain-ebola);
> [UN News, 6 Dec 2026](https://news.un.org/en/story/2026/12/1168941))

The specifics from the same reports: **two drivers transporting WHO Ebola supplies were killed** in
overnight armed attacks; **WHO evacuated or repositioned 31 staff cut off from seven Ituri health
zones** in the week to 6 December, i.e. inside the anchor week; fresh fighting displaced **74,000
people in Nord-Kivu and 40,000 in Ituri**; the earlier Cantine attacks killed 94 and displaced
34,000 **including five confirmed Ebola patients and more than 1,000 high-risk contacts** (~80 %
have since returned); contact tracing, patient care, decontamination and safe burials are all
disrupted. INSP itself published "La protection des acteurs de la riposte est un impératif absolu"
on 7 December (<https://insp.cd/la-protection-des-acteurs-de-la-riposte-est-un-imperatif-absolu/>).

### 1.7 INSP's own Rt panel, refreshed

The SE47 bulletin carries the second edition of the EpiDynamics table, headed "Rt et croissance des
zones les plus actives (3 dernières semaines, au 30/11/2026)" and sourced to
`EpiDynamics, Rt_status.zs.table.Weekly_30Nov.csv`:

| zone | cases 7 d [delay-corrected] | Rt median (3 wk) | Rt last week | wks Rt>1 | r/day | trend |
|---|---|---|---|---|---|---|
| Mandima | 13 [58] | 1.05 | 0.83 | 2/3 | +0.002 | en hausse, ×2 in 334 d |
| Katwa | 7 [25] | 1.35 | 0.90 | 2/3 | −0.074 | stable/declining |
| Rwampara | 5 [24] | 1.17 | 0.71 | 2/3 | −0.031 | stable/declining |
| Bunia | 5 [21] | 0.80 | 0.56 | 1/3 | −0.090 | stable/declining |
| Beni | 4 [56] | 0.88 | 0.65 | 1/3 | −0.042 | stable/declining |

Three quantities are computed from it in code, not quoted:

1. **Delay-corrected-case-weighted three-week median Rt = 1.026**, down from 1.096 a week earlier
   (−6.4 %). Still above one.
2. **The last-week Rt column is below one in every one of the five zones** — 0.83, 0.90, 0.71,
   0.56, 0.65, case-weighted **0.738**. A week earlier that column had Katwa at 1.32 and Mangala at
   1.18. This is the strongest primary decline signal in this run, and it is INSP's. It is
   discounted — not ignored — because the last epidemiological week of an EpiEstim fit is the most
   right-truncated point in it.
3. **A direct right-truncation measurement: 34 observed against 184 delay-corrected cases, i.e.
   18.5 % of an onset week visible at the week's end**, against 28.4 % a week earlier. Used in
   deliverable 5.

Note that Beni, which produced 123 *reported* cases in the anchor week, shows only 4 observed
*onsets* in EpiDynamics' seven-day window against 56 delay-corrected. The two bases are different —
report date against symptom onset — and the gap is the clearest illustration in this run of why
deliverable 5 exists.

### 1.8 External models

**epiforecasts / BVDOutbreakSize**, release `results-3622`, commit
`8476b5f7170e13990d96ff6891e3112462196fa8` dated 2026-12-07T18:41:40Z, Zenodo record 24963869
published 2026-12-08, docs build 2026-12-08 on the `dev` channel
(<https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national>). **Data cut 4 December 2026**,
`as_of` cumulative 12,668 / 6,289 — reproducing SitRep N°204 exactly. *(Its `stable` channel is
stale at the 24 November cut the previous run used; anyone reproducing this must use `dev` or the
release assets.)* Fit passes with warnings: worst R-hat 1.017, lowest bulk ESS 58, 0 divergences in
2,000 draws on the joint fit; worst R-hat across all twelve fits is 1.748 (exports fit).

* **R_T 1.0484** (90 % CrI 0.766–1.483), **P(R_t>1) = 0.6005**
* structural CFR 0.5122 (90 % 0.4065–0.6223); delay-corrected *confirmed* CFR 48.3 % (90 % 45.2–51.4 %)
* generation interval mean 12.75–16.01 days (90 %); **no point estimate is published**, so the
  90 % midpoint 14.38 is used and labelled as such
* 7-day forecast, 4 → 11 Dec: **cases 556 (90 % 410–750), deaths 272 (90 % 214–342)**
* four-week weekly paths from the release asset `forecast.csv`: cases 556.5 / 546.0 / 547.0 / 536.5,
  deaths 272.5 / 281.5 / 292.0 / 295.5 — **flat cases, rising deaths**
* `p_drc_national` median 0.553 (90 % 0.374–0.830); onset-curve "median modelled ascertainment"
  30 % CrI 0.367–0.434, 90 % 0.272–0.559; `death_ascertainment` 30 % 0.877–0.912;
  "share of a median onset date's eventual reports arriving within 7 days" 0.549 (90 % 0.515–0.585)

**The model has turned up** — R_T 0.981 → 1.038 → 1.048 and P(R_t>1) 0.46 → 0.58 → 0.60 across its
last three builds — **and it is biased high on cases right now, by its own evaluation**: its frozen
one-week-back validation for the week to 4 December gave a 90 % interval of 416–793 against an
observed 414, i.e. outside its own interval on the low side.

**BDBV Modeling Hub** (InsightNet-US), hub repo HEAD `3e7a3c78` (2026-12-08T00:39:55Z), dashboard
repo HEAD `3ef3bf52`, artefact generated 2026-12-08T06:18:38Z. Reference date **2026-12-12**,
target-data vintage `as_of 2026-12-06`, `nowcast_through 2026-12-05`. **No official ensemble
exists**: `ensemble_model_id` is `BDBV-dashboard-ensemble` with `ensemble_source = "dashboard"` and
there is no ensemble directory in `model-output/`. **The round is open and thin** — five
submissions, **four designated members**, against twelve in the closed 2026-12-05 round. Ensemble
medians, weekly incident confirmed cases by onset, DRC national: w/e 2026-12-05 478.0 (nowcast),
**2026-12-12 500.5**, 2026-12-19 487.5, 2026-12-26 484.5, 2027-01-02 476.0. Weeks are
Sunday–Saturday, this run's grid exactly.

Other evidence used below: **WHO Rapid Risk Assessment v5** (assessed 17 November, published
25 November, data to 8 November,
<https://cdn.who.int/media/docs/default-source/_sage-2026/20261120_ebola-bundibugyo-virus-disease--democratic-republic-of-the-congo_rra_v5.pdf>);
**WHO/Africa CDC Continental Preparedness and Response Plan** (published 24 November,
<https://www.who.int/publications/i/item/9789240126978>); **US CDC CFA technical brief** "Trajectory
of Ebola Outbreak Caused By Bundibugyo Virus — DRC, 2026" (published 18 November, **updated
24 November, no December successor** — re-checked for this run,
<https://www.cdc.gov/cfa-modeling-and-forecasting/technical-briefs/ebola-trajectory-drc2026.html>);
**Fanelli, Parino et al., "Risk of Ebola Bundibugyo importation and readiness gaps across African
countries", _Nature Health_ 1:1556–1566, published 1 December 2026**
(<https://www.nature.com/articles/s44360-026-00217-8>) — the peer-reviewed version of the preprint
the previous five runs cited.

---

## 2. How the previous forecasts scored

Three published forecasts become scoreable at this cutoff, at three different horizons, and **they
all miss in the same direction on each metric: cases a little high, deaths materially low.**

| run | horizon | week ending | metric | median | observed | ratio | PIT |
|---|---|---|---|---|---|---|---|
| 2026-12-01 | +1 | 2026-12-05 | cases | 482 | **440** | 0.913 | 0.329 |
| 2026-12-01 | +1 | 2026-12-05 | deaths | 242 | **276** | 1.140 | 0.775 |
| 2026-11-24 | +2 | 2026-12-04 | cases | 430 | **414** | 0.963 | 0.453 |
| 2026-11-24 | +2 | 2026-12-04 | deaths | 230 | **264** | 1.148 | 0.690 |
| 2026-11-17 | +3 | 2026-12-05 | cases | 455 | **440** | 0.967 | 0.466 |
| 2026-11-17 | +3 | 2026-12-05 | deaths | 242 | **276** | 1.140 | 0.638 |

The 2026-11-17 run's **+3 cumulative case median was 12,754 against an observed 12,758 — four
cases, 0.03 %, at twenty-one days**; its +3 cumulative death median was 6,298 against 6,332.

The three scored windows overlap heavily (two end on the same day), so they are **not** three
independent observations; each scores a different published forecast, and the dependence is
disclosed wherever the calibration is used.

**Calibration, +1 cases, realised ÷ forecast, nineteen pairs:** geometric mean **0.9860**, log-sd
**0.1777**, against the model's implied +1 log-sd of
√(1/110 + 0.100² + 0.160²) = 0.2114. The model is 18 % wider than the empirical spread and 1.4 %
high in the centre; with nineteen observations the sampling error on a log-sd is ~16 % relative,
so that is just inside one standard error, and several pairs overlap. **No width change is taken**,
for the sixth run running.

**Calibration, +1 deaths**, tracked separately for the first time: 1.000, 1.068, 1.140 — **all ≥ 1.0
and monotone upward.** Three points are not a calibration, but three same-signed misses in a row
*are* a reason to stop treating the reported death-to-case ratio as a mean-reverting constant.

**How the nine candidates scored on the week just observed (440 cases):**

| candidate | value | observed ÷ candidate |
|---|---|---|
| trend6 | 454.1 | 0.969 ← best |
| level4 | 462.8 | 0.951 |
| level3 | 466.0 | 0.944 |
| trend8 | 475.2 | 0.926 |
| hub | 488.8 | 0.900 |
| trend4 | 492.6 | 0.893 |
| flat | 497.0 | 0.885 |
| published | 497.4 | 0.885 |
| continuation | 555.1 | 0.793 ← worst |

**Every one of the nine was high.** That is a level problem, not a weighting problem, and it is why
`SHADE_SURVEILLANCE` moves a lot and the weights move only in one direction.

### What this run changed as a result

1. **`PHI` cut 0.75 → 0.40** — the structural change of this run (section 3.3).
2. **Candidate weights tilt from `flat` and `continuation` to level reversion** (section 3.1).
3. **`SHADE_SURVEILLANCE` 0.990 → 0.975**, on the 6 December violence (section 3.2).
4. **A new parameter, `HOLIDAY_SHADE`, for +3 and +4 only** (section 3.4).
5. **`TAU_DRIFT` 0.150 → 0.160**, the first change in twelve runs (section 3.3).
6. **`RATIO_0` rises 0.4942 → 0.5854**, derived rather than chosen (section 3.5).
7. **`RATIO_MAX` 0.70 → 0.75**, mechanically, to stop the clip truncating the death upper tail.
8. **`TREND_BAND` recomputed and narrows 0.0401 → 0.0277** by its unchanged formula (section 4).
9. **`EXPOSURE_ELASTICITY` 0.75 → 0.65**, on an observed core/border decoupling (section 5).
10. **The late-reporting profile speeds up materially**, on a new hub vintage plus a new
    independent source (section 7).

---

## 3. Deliverable 1 — Numbers

### 3.1 The +1 central path

Nine candidates for the week ending Saturday 12 December, blended in logs. The weights are the
judgment; the candidate values are arithmetic on the observed series or quotations from a named
external source.

| candidate | value | weight | what it is |
|---|---|---|---|
| flat | 440.0 | 0.20 | the anchor week |
| continuation | 389.5 | 0.05 | 440 × (440/497) |
| level4 | 459.50 | 0.13 | mean of the last four weeks |
| level3 | 460.67 | 0.11 | mean of the last three weeks |
| trend4 | 459.42 | 0.07 | 4-week log-linear fit, one step out |
| trend6 | 446.07 | 0.10 | 6-week fit |
| trend8 | 446.08 | 0.11 | 8-week fit |
| published | 557.83 | 0.12 | epiforecasts 556 × 1.00329 |
| hub | 508.33 | 0.11 | hub 500.5 ÷ 0.9846 |

**The epiforecasts shift.** Its weeks are rolling 7-day blocks anchored on its Friday 4 December
cut (targets 11 Dec, 18 Dec, 25 Dec, 1 Jan). This run's +1 week is 6–12 December, **one day later**,
so the candidate is the model's weekly level carried forward one day at *the model's own* implied
weekly growth: `g_model = log(1.0484) × 7/14.38 = +0.02301/wk`, `shift = exp(g_model/7) = 1.00329`.

**The hub's onset→report adjustment.** The hub's target is confirmed cases by *symptom-onset* week,
final revised; this run forecasts cases by *report* date. Measured on the three most mature onset
weeks in the new `as_of 2026-12-06` vintage against this file's report-date series:
438/477 = 0.918, 540/509 = 1.061, 488/503 = 0.970; aggregate 1466/1489 = **0.9846**. The
0.918–1.061 spread is disclosed rather than hidden.

**Weight changes and why:**

* **flat 0.26 → 0.20, cut six points** — the largest single move in this deliverable for seven runs.
  The series has printed 456, 445, 497, 440: it **oscillates** around a level near 460 rather than
  persisting at last week's value, and `flat` has been among the three worst candidates in each of
  the last two scored weeks (+13.0 % high this week, 10.3 % low the week before). In an oscillating
  series the last observation is the worst single predictor of the next.
* **level reversion 0.15 → 0.24** (level4 0.08→0.13, level3 0.07→0.11) — the largest raise. These
  are the direct statement that 440 was a low draw from a level near 460; level4 has been the
  second-best candidate in both of the last two scored weeks.
* **continuation 0.09 → 0.05** — worst of the nine by a wide margin (+26 %), and at 389.5 it would
  extrapolate a one-week oscillation into a collapse. Not cut to zero because it is the only
  candidate carrying momentum.
* **trend windows 0.27 → 0.28**, re-ordered 0.07/0.10/0.11 — trend6 was the best of the nine this
  week; trend4 remains the noisiest estimator (its four-point slope has swung −6.25 % → +2.54 % →
  +0.03 % on consecutive weeks).
* **published 0.12, held exactly** — joint-worst this week (+13.0 %) and best the week before
  (−2.4 %), and its own frozen validation now misses the observed week outside its 90 % interval.
  A model that is demonstrably high right now, but is the only genuinely current mechanistic fit,
  keeps its weight and does not gain.
* **hub 0.11, held exactly** — +11.1 % high this week after being 11.9 % low the week before. It
  would have been raised for reaching all four horizons for the first time, and cut for having only
  four members in an open round; the two cancel.

**Log-blend = 464.81.**

### 3.2 Shades

**`SHADE_SURVEILLANCE` = 0.975**, raised from 1.0 % to a 2.5 % drag — reversing the direction of
the last two runs — on the 6 December escalation documented in section 1.6.

The arithmetic of the 2.5 %, stated so the number is not a mood: Ituri produced 171 of the week's
440 cases across 28 reporting zones; seven zones cut off is a quarter of the province's zones, and
if they carry a quarter of its load (≈43 cases/week) and lose a third of their reporting for half of
the +1 week, that is ≈7 cases, **1.6 %** of the national week. Add the >1,000 displaced high-risk
contacts lost from a list of ~38,000 (≈2.6 % of the list, but only a fraction of cases come through
contacts) and the Tshopo burial pipeline, which performed zero swabs on 4 December. **2.5 % is the
sum of those, rounded down.**

What holds it to 2.5 % and not 6 %: every measurable surveillance indicator improved this week
(section 1.5); displacement moves people *into* Bunia and Beni, the best-surveilled towns in the
country, and ~80 % of the Cantine displaced have returned; PoE screening ran at 96–99 % coverage
and has found 75 confirmed cases at Ituri points of entry and 11 in Nord-Kivu over the outbreak;
and the previous two runs applied drags of 1.5 % and 1.0 % and **both weeks came in below their
forecasts**, so the drag has not been the binding error — the level has.

**The sign ambiguity is disclosed rather than hidden:** the same violence that suppresses *reporting*
raises *transmission*, and the transmission effect arrives two to four weeks later, i.e. at +3 and
+4. It is not put in the mean; it is carried in `TAU_DRIFT`.

**`SHADE_CONTROL_MEASURES` = 1.000**, held at exactly neutral for a sixth run. There is still no
licensed BDBV vaccine or therapeutic; Ervebo is a Zaire-ebolavirus vaccine used under research
protocol. The **Tumaini** platform ring-vaccination trial (NCT07842107) opened in Bunia on
23 October and had enrolled **>350 participants** by early December; **ChAdOx1-BDBV-GP entered it on
30 November** and Moderna's mRNA-1469 is "expected to enter shortly" (WHO DON632, 4 December). 350
participants against 440 cases a week cannot move a reported count. The **PARTNERS** therapeutic
trial has enrolled >1,100 confirmed cases across seven sites — a case-fatality lever, not a
case-count lever, and already inside the observed death-to-case ratio. The Continental Plan reports
laboratories expanded 2 → 30 with capacity **exceeding 5,000 tests a day**, against 419–631 samples
a day actually analysed: **the constraint is case finding and sample transport, not laboratory
throughput**, which is why this shade is neutral and the surveillance shade is not.

**`PLUS1_CENTRAL` = 464.81 × 0.975 = 453.2 → `MU_DRIFT` = +0.02954 (×1.0300).**

The statement is the mirror image of last week's and is made by the same method: **440 was a low
draw from a level near 453, just as 497 was a high draw from a level near 485.** The level itself
has drifted down 485 → 453 over the two runs, which is the decline the series actually supports.
453 sits below the four-week mean (459.5), below both external models (508 and 558), and above only
`flat` and `continuation`.

### 3.3 Persistence — the structural change of this run

`PHI` governs how fast a path's growth-rate deviation decays toward `G_LONG`:
mean weekly log step at horizon *k* is `G_LONG + (d − G_LONG) · PHI^(k−1)`.

**`PHI` cut 0.75 → 0.40, after twelve runs unchanged, and it is a measurement.** PHI's empirical
analogue is the **lag-1 autocorrelation of the weekly log growth rate**. Computed on this series
(and printed by `main()` so comment and number cannot drift apart):

| | all 13 steps | last 8 steps |
|---|---|---|
| cases | **−0.2556** | **−0.2019** |
| deaths | **−0.1229** | **−0.2112** |

**A high week is followed by a low week, not by another high week, and `PHI` = 0.75 says the
opposite.** The consequence was concrete: with `PHI` = 0.75 this run's `MU_DRIFT` of +2.95 % would
have produced a four-week central path of **453 / 462 / 467 / 470 — rising** — contradicting this
file's own trend reading (`G_NOW` −0.80 %/wk, `G_LONG` −1.2 %/wk) and both external models
(epiforecasts 556/546/547/537, hub 500/488/485/476, both flat-to-declining). With `PHI` = 0.40 the
mean weekly log steps are **+2.95 %, +0.46 %, −0.54 %, −0.93 %**, converging on `G_LONG`: a one-week
bounce back from a low draw, then the shallow decline the trend windows actually show.

Not cut to zero or negative — where the measurement literally points — because thirteen overlapping
steps on a series with two known reporting shocks is not enough to build deterministic alternation
into a published mean.

**Second-order consequence, disclosed because it narrows published intervals:** the path-level drift
term contributes (1 + PHI + PHI² + PHI³) × `TAU_DRIFT` to the +4 log spread, which falls from
2.734 × τ to 1.624 × τ. That is supported by the scored record — the longer-horizon *point*
forecasts have been better than the long-horizon *intervals* imply (0.03 % at +3 cumulative) — and
is partly offset by `TAU_DRIFT` rising in the same run.

**`TAU_DRIFT` 0.150 → 0.160**, the first change in twelve runs, and the violence does it. This term
compounds fastest with horizon and the 6 December escalation is genuinely two-sided over four weeks:
it suppresses reporting now and raises transmission at two to four weeks. 114,000 newly displaced,
>1,000 high-risk contacts scattered, safe burials disrupted. It also carries the renewed strike risk
from two months of unpaid bonuses.

**`G_LONG` = −0.012, held exactly.** Held rather than cut further toward zero (which epiforecasts'
rising R_T would argue for) because the week it governed came in *below* forecast; every case trend
window is now negative or zero and the fourteen-week slope is −0.98 %/wk; AFRO SitRep 29 has weeks
46–48 against 43–45 at −4.8 % on cases and −3.1 % on deaths; and no new health zone was touched in
seven days with 25 zones silent through weeks 46–48. Not cut further negative because epiforecasts
reads R_T 1.048 with P(R_t>1) 0.60 and **every Nord-Kivu hotspot in its zone table carries
P(R>1) ≥ 0.49** (Beni 0.66, Musienene 0.65, Katwa 0.63, Oicha 0.55, Mabalako 0.52, Mutwanga 0.49)
against **every Ituri hotspot at ≤ 0.33**; INSP's own three-week median Rt is 1.026; and the WHO DG's
6 December statement is not the statement of an epidemic being brought under control.

`SIGMA_LEVEL` 0.100, `NB_SIZE_CASES` 110, `NB_SIZE_DEATHS` 125, `LAG_W` 0.45 — all held.
200,000 paths, seed 20261208.

### 3.4 The holiday parameter

`HOLIDAY_SHADE = [1.000, 1.000, 0.950, 1.000]`, `HOLIDAY_SHADE_SD = [0.000, 0.000, 0.035, 0.035]`.

The +3 week is **20–26 December** and the +4 week is **27 December – 2 January**; DRC public
holidays fall on 25 December and 1 January. **No previous run in this series has had to forecast
across a public holiday.** The shade multiplies the *reported* count only; the latent level is
untouched, so a holiday dip does not compound into later weeks.

*(The parameter was added to `bdbv_model.py` in a backward-compatible way — defaults of 1.0 with
zero spread, and the random stream is only touched when a spread is non-zero. Verified by
re-running `run_2026_12_01.py` against its committed CSVs: bit-identical.)*

**The size is derived from this series' own Sunday effect, not assumed.** INSP has published a
SitRep every day for 205 consecutive days including Sundays, so a holiday is not a gap — it is a low
day. How low is measurable: week to 28 Nov, Sunday 65 against a mean of 72.0 on the other six
(0.903); week to 5 Dec, Sunday 48 against 65.3 (0.735); mean **0.819**. One extra Sunday-like day
therefore costs (1 − 0.819)/7 = **2.6 % of a week**. The +3 week carries Christmas Day (Friday) and
Boxing Day (Saturday), about two such days → 5.1 %, rounded to **5.0 %**.

**+4 is set to exactly 1.000 as a deliberate net of two effects**: New Year's Day costs about one
Sunday-like day (−2.6 %), while roughly half of what Christmas week deferred arrives in the
following week (+2.5 %). The two cancel to within a quarter of a point, so the shade is 1.000 *with
a 3.5 % per-path spread* — the uncertainty is real even though the central value is neutral.

**What could not be established, and it matters: no source anywhere states whether INSP will slow or
pause over Christmas and New Year.** This was searched for specifically and nothing was found.
**This parameter is a prior, not a measurement, and it is the least-evidenced number in this file.**
It is kept small for that reason. One corroborating fact, though not about holidays: INSP's
publication cadence has *already* slipped by two days (section 1.1), and a system already behind is
one a holiday week pushes further behind.

### 3.5 Deaths

`RATIO_0` is **not** a free parameter. It is computed as the value that reproduces an independently
constructed death blend: the same nine candidates at the same weights run on the death series,
times the same surveillance shade.

| death candidate | value | | death candidate | value |
|---|---|---|---|---|
| flat | 276.0 | | trend4 | 276.62 |
| continuation | 309.66 | | trend6 | 262.82 |
| level4 | 252.25 | | trend8 | 257.49 |
| level3 | 254.67 | | published | 272.90 |
| | | | hub (derived) | 279.06 |

**The hub does not forecast deaths** — re-verified against `hub-config/tasks.json`, whose round-2
targets are `wk inc confirmed cases` and `wk R_t` only — so its death candidate is its *case*
candidate carried through the observed four-week ratio of totals (0.5490). That is a derived value,
not a published one, and it inherits the elevated recent ratio, which is disclosed rather than
corrected.

Death blend = **261.84**. Base = 0.45 × 440 + 0.55 × 453.19 = **447.25**.
**`RATIO_0` = 261.84 / 447.25 = 0.5854**, up from 0.4942 — the largest single move this parameter
has made, and derived, not chosen. Three observations put it there:

* the anchor week's own reported ratio is **0.6273**, the highest of the fourteen weeks and
  **2.45 standard deviations** above its geometric mean of 0.5088 (log-sd 0.0856);
* the last three published +1 death forecasts all missed low, in sequence 1.000, 1.068, 1.140;
* the composition has changed — Nord-Kivu's cumulative CFR is 56.8 % against Ituri's 47.4 %, and
  Nord-Kivu went from 50.9 % to 57.5 % of weekly cases and 59.0 % to 60.9 % of weekly deaths.

**Why it does not go all the way to 0.6273.** A compositional check on the two provinces that make
96 % of the epidemic brackets it: *this* week's provincial ratios applied to next week's expected
split give ≈273 deaths; *last* week's provincial ratios on the same split give ≈224. The derived
0.5854 puts the +1 death median at **262**, between those two and just above the midpoint — i.e.
this run says part of the 276 was a catch-up bulge in Beni's post-mortem swabbing and part was a
real shift in the mix. epiforecasts' own four-week death/case path (0.490, 0.516, 0.534, 0.551)
rises through the horizon too, from below this value toward it.

`RATIO_SD` raised 0.060 → 0.070 (the persistent, path-level component — the reason to be less
certain is structural, since `RATIO_0` has been extrapolated 15 % above its own fourteen-week mean
on three weeks of evidence); `RATIO_WEEK_SD` held at 0.070. Together √(0.07² + 0.07²) = 0.0990
against an observed 0.0856 — deliberately wider, because fourteen weekly aggregates cannot see
within-week ascertainment swings and Ituri's swab-failure rate moved between 11 % and 23 % inside
this week.

`RATIO_MAX` raised 0.70 → 0.75, **mechanically rather than as a view**: with `RATIO_0` at 0.5854 and
`RATIO_SD` at 0.070 the old ceiling sat at only +1.9 sd and would have bound on ~1 % of paths,
truncating the death upper tail. **And there is a documented upside mechanism the clip must not cut
off.** On 30 October (SitRep N°169) INSP applied a retrospective harmonisation of Ituri's death
data — "le nombre total de décès passe de 3436 à 3750" — adding ≈314 deaths in one day beyond the 32
printed as new, and the step was withdrawn in N°170 the next day. **The reconciled batch therefore
exists and has been applied once already.** Together with the 493 Ituri deaths still frozen in the
"A ventiler" row and WHO RRA v5's statement that probable deaths including pre-declaration ones "are
undergoing detailed Ministry of Health validation" and "this inclusion could increase the reported
CFR", there is a real, precedented, several-hundred-death upside step that no smooth model produces.
It is **not** in the mean — it is a discrete event of unknown timing — but the upper tail has room
for it.

### 3.6 The published numbers

New weekly (lo90 / median / hi90):

| metric | horizon | week ending | lo90 | median | hi90 |
|---|---|---|---|---|---|
| cases | +1 | 2026-12-12 | 315 | **452** | 642 |
| cases | +2 | 2026-12-19 | 283 | **454** | 722 |
| cases | +3 | 2026-12-26 | 250 | **429** | 728 |
| cases | +4 | 2027-01-02 | 252 | **447** | 788 |
| deaths | +1 | 2026-12-12 | 194 | **262** | 352 |
| deaths | +2 | 2026-12-19 | 170 | **265** | 412 |
| deaths | +3 | 2026-12-26 | 152 | **258** | 434 |
| deaths | +4 | 2027-01-02 | 144 | **258** | 453 |

Cumulative medians: cases 13,210 / 13,667 / 14,099 / 14,551; deaths 6,594 / 6,861 / 7,121 / 7,381.

**The shape of the case path is a bounce, a flat week, a holiday dip and a rebound** — 452, 454, 429,
447. The dip at +3 and the recovery at +4 are entirely `HOLIDAY_SHADE`; without it the medians would
read 452, 454, 452, 447. The non-monotonicity is in the *reported* series by construction and is
exactly what the parameter asserts; the cumulative column is non-decreasing regardless.

**How interval width changes across horizons, and why.** The +1 90 % interval is 315–642, a
log-width of 0.713; +4 is 252–788, a log-width of 1.140 — **1.6× wider at four weeks than at one**.
Three terms drive the growth and they grow at different rates:

* **negative-binomial counting noise** (`NB_SIZE_CASES` = 110, log-sd 0.095) — *constant* across
  horizons, since each week's count is drawn afresh;
* **the transitory level shock** (`SIGMA_LEVEL` = 0.100) — accumulates as a **random walk**, so its
  contribution grows as √k: 0.100, 0.141, 0.173, 0.200;
* **the path-level drift** (`TAU_DRIFT` = 0.160) — the only term that compounds, contributing
  τ·(1 + PHI + … + PHI^(k−1)) = 0.160, 0.224, 0.250, 0.260.

The drift term dominates the growth but, with `PHI` = 0.40, **saturates**: between +3 and +4 it adds
only 0.010 of log-sd where between +1 and +2 it added 0.064. That is why the fan opens fast and then
nearly stops opening, and it is the single largest difference from every previous run in this
series, all of which used `PHI` = 0.75 and therefore fanned out roughly linearly in k. At +3 and +4
the 3.5 % holiday spread adds a further small widening. Deaths are wider in relative terms at every
horizon than cases because they carry the case path's noise *plus* `RATIO_SD` and `RATIO_WEEK_SD`.

---

## 4. Deliverable 2 — Turning points

### 4.1 Current dynamics, both metrics

**New confirmed cases:** 563, 596, 472, 395, 477, 434, 477, 509, 503, 453, 456, 445, 497, **440**.
Nested log-linear windows: 4 wk **+0.00034**, 6 wk **−0.01187**, 8 wk **−0.01245**;
`G_NOW["cases"]` = mean = **−0.0080**, i.e. **−0.80 %/week**. Rt proxy at a ~15-day serial interval:
exp(−0.0080 × 15/7) = **0.983**. Doubling time: none — the halving time is 87 weeks.

The outside brackets this estimator closely: epiforecasts' growth rate 90 % CrI is −0.019 to +0.031
per day (indistinguishable from flat, centred above); INSP's EpiDynamics three-week median Rt is
1.026 (above) but its last-week column is 0.738 (far below); WHO AFRO's 21-day comparison is
−4.8 % on cases, i.e. −1.6 %/wk (essentially at it); the hub's four-member ensemble runs 500.5 →
476.0 across four weeks, about −1.7 %/wk (also at it). **Two of the four bracket it tightly and the
other two straddle it.**

**New confirmed deaths:** 264, 300, 224, 202, 213, 222, 225, 280, 262, 220, 245, 242, 246, **276**.
Nested windows: 4 wk **+0.03738**, 6 wk **+0.01666**, 8 wk **+0.00776**;
`G_NOW["deaths"]` = **+0.0206**, i.e. **+2.08 %/week**, a doubling time of 34 weeks.
276 is the highest weekly death count since the week ending 12 September.

**The two metrics have separated by 2.9 percentage points a week — the widest gap in this series,
where last run they agreed to within 0.1 point. Every death window is positive and every case window
is zero or negative.** The spec requires each metric's regime to be read from its own series, and
that is exactly why the two metrics' regime probabilities differ sharply below.

### 4.2 How the probabilities follow from the Numbers distribution

The regimes are classified **on every one of the 200,000 simulated paths**, not on the median, using
the same paths that produce the Numbers CSV. For a path with reported weekly value `W_h` at horizon
h and anchor week `W_0`:

```
r_h = log(W_h / W_0)              net log change, endpoint not extreme
g_h = r_h / h                     realised average weekly log rate
band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)

1. continued_trend   if |g_h - G_NOW| <= band(h)
2. plateau           else if |r_h| <= PLATEAU_BAND
3. reacceleration    else if r_h > 0
4. peak_decline      else
```

`any_substantial_change` is then the sum of the three rounded non-continuation cells and
`continued_trend` is 1 minus it, so the two identities close exactly at two decimal places.

**`TREND_BAND` = 0.0277**, recomputed by its unchanged formula — the four-way mean of, per metric,
2 sd across the three nested windows (cases 0.0144, deaths 0.0304) and 2 se of the 6-week fit
(cases 0.0284, deaths 0.0376). **It narrows sharply, 0.0401 → 0.0277, and the reason looks
backwards:** the two *metrics* have separated, but the band measures how far each metric's own
nested windows sit from *each other*, and that fell on both — cases from 0.0393 to 0.0144 (all three
case windows now agree to within 1.3 points a week) and deaths from 0.0545 to 0.0304. Each metric
now knows its own regime better; the metrics simply disagree with each other, which the shared band
does not measure. **The consequence is substantive and is flagged: a narrower band makes
`continued_trend` a smaller target, so this run publishes more probability on substantial change
than last run would have at the same path spread** — `continued_trend` at +1 on cases, 0.39, is the
lowest this series has published (the last three runs printed 0.45, 0.43, 0.42).

`SIGMA_OBS` = 0.11 (single-week reporting noise, because one noisy reported week is not a regime
change): band(1) 0.1134, band(2) 0.0826, band(3) 0.0693, band(4) 0.0616.

`PLATEAU_BAND` = 0.10. Under the spec's own precedence (`continued_trend` is tested first), plateau
can only be non-empty where the plateau region *escapes* the continued-trend region. **What that
produces here is derived, not excused:**

* **Cases.** `G_NOW` = −0.0080, so the continued-trend region at every horizon contains the whole of
  |r| ≤ 0.10 and **`plateau` is exactly 0.00 at all four horizons.** When the current trend is
  already nearly flat, a flat outcome is *continuation* of that trend, not a change of regime.
* **Deaths.** `G_NOW` = +0.0206, steep enough that at +1 — and only at +1, where the band is widest —
  a sliver of the plateau region (r ∈ [−0.100, −0.093)) escapes continued_trend. **`plateau` is
  therefore 0.02 at +1 on deaths and 0.00 elsewhere.**

The spec's "up-then-down" paths are still captured: they are classified on the **net endpoint**
change, which for such a path is near zero, and near zero is the middle of `continued_trend`.

### 4.3 The published probabilities

| metric | horizon | continued | any change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.39 | 0.61 | 0.00 | 0.25 | **0.36** |
| cases | +2 | 0.43 | 0.57 | 0.00 | 0.23 | **0.34** |
| cases | +3 | 0.48 | 0.52 | 0.00 | 0.26 | 0.26 |
| cases | +4 | 0.52 | 0.48 | 0.00 | 0.20 | **0.28** |
| deaths | +1 | 0.43 | 0.57 | 0.02 | **0.40** | 0.15 |
| deaths | +2 | 0.45 | 0.55 | 0.00 | **0.37** | 0.18 |
| deaths | +3 | 0.46 | 0.54 | 0.00 | **0.40** | 0.14 |
| deaths | +4 | 0.49 | 0.51 | 0.00 | **0.39** | 0.12 |

**The two metrics lean opposite ways, and that is the substantive result.** For **cases**, whose
current regime is a −0.8 %/wk decline, the central path bounces *up* 3 % at +1, so a net upward
departure (`reacceleration`) is more likely than a net downward one at +1, +2 and +4 — the mass of
paths that beat −0.8 %/wk by more than the band is larger than the mass that falls short of it by
more. For **deaths**, whose current regime is a +2.1 %/wk rise driven by a single catch-up week, the
central path falls from 276 to ≈262 and then flattens, so `peak_decline` dominates at every horizon
by 2–3 to 1. These are not asserted; they are the path weights in each regime bucket.

`continued_trend` **rises with horizon on both metrics** (cases 0.39 → 0.52, deaths 0.43 → 0.49),
which is the opposite of the usual pattern and is a direct consequence of `PHI` = 0.40: averaging
over more weeks shrinks `g_h` toward the long-run rate faster than the band tightens, so a path has
to be more extreme to be classified as a change at +4 than at +1. The probabilities are
point-in-time and need not be monotone, and they are not — `cases/reacceleration` runs
0.36, 0.34, 0.26, 0.28 and `deaths/peak_decline` runs 0.40, 0.37, 0.40, 0.39, the latter dipping and
recovering because the +3 holiday shade pushes a tranche of paths across the boundary and the +4
recovery pulls some back.

---

## 5. Deliverable 3 — Spillover

### 5.1 The base rate and what it rests on

In the whole outbreak exactly **one** of the nine neighbours has confirmed a case: Uganda, whose own
outbreak ran May–July 2026 (20 confirmed — 15 imported from DRC and 5 locally acquired — plus 1
probable, and 2 deaths; last patient discharged 16 July; the Ugandan MoH declared transmission
interrupted on **28 July** and WHO certified the end of the outbreak on **26 August 2026** — sources
differ on which to call "the end" and both are recorded). **That is now twenty-four consecutive weeks
of neighbour-zero, through the outbreak's largest weeks.**

Re-verified for this window against WHO AFRO External Situation Report 29 (data to 29 November),
WHO DON632 (4 December), the US CDC situation summary (7 December), ECDC's event page 2026-EIP-00026
(3 December) and Africa CDC's BVD situational report 191 (2 December,
<https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-december-2-2026>).
**Every one lists the same five entries — DRC, Kenya, Nigeria, Uganda (Ended), France (Ended) — and
no neighbour appears in any of them. No suspected, alert or confirmed BDBV case was reported in any
neighbour between 25 November and this cutoff.**

The two non-neighbour episodes have now closed or are about to:

* **Nigeria was declared Ebola-free on 7 December 2026 — the day before this cutoff** — after 42
  days; one imported case, 62 contacts, **zero secondary cases**
  (<https://africacdc.org/news-item/nigeria-declared-ebola-free-a-victory-for-preparedness-and-continental-solidarity/>).
* **Kenya**: 9 confirmed / 2 deaths, one chain from the index case of 6 October (a traveller from
  DRC *via Uganda*); last case 19 October; final contacts released 11 November; countdown day 1 was
  12 November and **the declaration is due 23 December 2026 — inside this run's +3 week**.

Together these are the strongest argument in this deliverable for keeping `local_transmission` well
below `imported_case`: both importations into countries with no prior BDBV experience were detected
and contained. One live reminder that exportation pressure continues, and it is not a neighbour: a
returned worker from DRC was under test in New South Wales, Australia on 7 December, result pending.

### 5.2 The quantitative literature — and the key paper is seven days old

**Fanelli, Parino et al., _Nature Health_ 1:1556–1566, published 1 December 2026** — the
peer-reviewed version of the preprint the previous five runs cited:

* **Neighbouring countries account for 73 % of continental importation risk** (the preprint said
  93 %).
* High-risk quartile, 11 countries in the paper's order: **South Sudan (highest)**, Rwanda, Zambia,
  Kenya, Ethiopia, Tanzania, Burundi, Angola, South Africa, Central African Republic, Nigeria.
* **Republic of the Congo is classified low risk**, the only neighbour so classified, "because the
  currently affected areas are geographically distant from its borders"; it enters the high-risk
  group only under an epidemic-amplification scenario near its borders.
* **Uganda is excluded from the analysis as a destination** because its outbreak had been declared
  over, so the paper gives no Uganda number.
* Largest readiness gaps among high-risk countries: **South Sudan, Burundi, CAR**.

**Two caveats cap how far this run leans on it, both the paper's own:** it is calibrated on cases
through **22 August 2026** (5,514 confirmed, an Ituri-centred epidemic), i.e. *before* the Nord-Kivu
intensification, the Kibirizi extension and the Haut-Uélé/Tshopo expansion; and it reports rank
order and aggregate shares, **not per-country probabilities in a stated window**. Since the centre of
gravity has moved to Nord-Kivu, which is closer to Uganda and Rwanda than Ituri is, the paper's
ranking is *conservative* for those two.

The administrative picture is unchanged and undifferentiated: WHO's RRA v5 keeps the risk "very
high" nationally in DRC, "high" for Kenya and Nigeria and for States Parties with substantial
connectivity or with moderate connectivity and low response capacity, and "low" elsewhere — **all
nine neighbours sit in the same "high" bucket.** And the one differentiation WHO does publish has
just been withdrawn: AFRO SitRep 29 states that "countries have been recategorized by priority for
response and preparedness" **but does not publish the new categorisation**, and the 24 November
successor continental plan could not be retrieved. The June 2026 tiers (1A DRC and Uganda; 1B South
Sudan, Rwanda, Burundi; 2 Angola, CAR, Ethiopia, Kenya, Republic of the Congo, Tanzania, Zambia,
Somalia) are therefore stale and used only as background.

### 5.3 Mechanics and parameters

Each neighbour's weekly importation hazard is `h_ik = H_i · (C_k / C_0)^EXPOSURE_ELASTICITY`,
evaluated on **the same simulated case paths as Numbers and Turning points**, so the reacceleration
paths of section 4 are exactly the paths on which every neighbour's hazard is highest. That shared
driver is the stated dependence assumption: `ANY_NEIGHBOUR` is the fraction of paths on which at
least one neighbour has the event, which respects `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` by
construction and **does not assume independence** — the nine are positively dependent through the
common DRC incidence path. (The published `ANY` is clipped to the bound computed from the *rounded*
per-neighbour values it is published beside, so the bound holds on the printed numbers.)

**`EXPOSURE_ELASTICITY` cut 0.75 → 0.65**, the first change in six runs, **on an observed
decoupling**: the national count fell 11.5 % while the Kasindi-corridor intensity rose 3.9 % and its
share went 46.7 % → 54.8 %. When the border-facing part of the epidemic grows as the national count
shrinks, less of the national signal belongs in the border hazard.

`LOCAL_LAG_WK` = 2.0, unchanged: one serial interval (~14–15 days) plus the confirmation delay,
consistent with Kenya (importation confirmed 6 October, first locally acquired case 14 October) and
with Nigeria, where no locally acquired case ever occurred.

| neighbour | hazard/wk | change | the DRC-side read that moves it |
|---|---|---|---|
| Uganda | **0.0530** | +5.0 % | corridor 34.4 cases/day (+3.9 %); **Mutwanga +28 (164→192), and Mutwanga *is* the border** — ~1,047 passengers/day at Mpondwe, second only to Kamango's ~1,308, and **every catalogued official crossing in the affected zone faces Uganda**; Beni +123/+101; Oicha +30, Mabalako +15, Musienene +15 — the four zones AFRO names as intensifying; every Nord-Kivu hotspot P(R>1) ≥ 0.49 |
| South Sudan | **0.0228** | −6.9 % | Haut-Uélé 38 → 14; Dungu and Gombari (the border zones) zero in weeks 46–48 — but **Watsa +7 (20→27, +35 %), which AFRO names as "renewed transmission"**, Pawa rising, and 71 % report completeness means part of the fall is a reporting fall |
| CAR | **0.0205** | −13.9 % | **the DRC MoH announced on 7 December that Sud-Kivu, Sud-Ubangi, Bas-Uélé and Nord-Ubangi have reported no new case for >42 days** — three of the four are the CAR-facing provinces, and 42 days is the standard for declaring a chain closed |
| Rwanda | **0.0120** | +1.7 % | **Kibirizi did not become a cluster** (still 1 case / 1 death; Goma, Kayna, Alimbongo all silent) — against which the Butembo–Lubero–Kanyabayonga axis keeps moving south (Musienene +15 at P(R>1) 0.65, Masereka +8, Kyondo +5, Lubero +3) and MSF has isolation units in Rutshuru and Kibirizi. The two nearly cancel |
| Rep. of the Congo | **0.0087** | −8.4 % | **reverses last run's raise exactly**: Tshopo 9 → 2 and **Makiso-Kisangani 49 → 49**; its burial pipeline did zero swabs on 4 December |
| Burundi | **0.0070** | −2.8 % | Sud-Kivu zero again and now past 42 days; nearest front ~400–500 km. New: the 29 November Nairobi JKIA alert was **a traveller in transit Kinshasa→Bujumbura** who tested negative — evidence of a live air corridor *and* of it being screened |
| Tanzania | **0.0042** | −2.3 % | no affected zone near; Songwe readiness 76 % → 86 %; 3,497 DRC travellers screened at Tunduma since May with one alert |
| Zambia | **0.0026** | −3.7 % | **no affected health zone within ~1,200–1,500 km**; the Nature Health third-place ranking is driven by aggregate connectivity to DRC as a whole, not to the affected provinces |
| Angola | **0.0021** | held | nearest affected zone >1,800 km; **no Angola-specific update of any kind exists after June 2026** — held at its floor because *the absence is of information, not of risk* |

Level check on the largest: 0.0530/week gives P(import by +4) ≈ 0.195, and at twenty-four weeks of
observed zero, exp(−24 × 0.0530) = 0.280 — the observed record remains comfortably consistent.
What holds Uganda's raise to 5 % and not 20 %: **the formal border remains closed** (closed 27 May;
Uganda's State Minister for Health said on 13 November it is "not yet safe" to reopen, and no
reopening announcement exists at this cutoff); 21-day quarantine for returnees plus traveller
locator forms and transit restrictions from 23 October; the Katuna/Gatuna joint simulation of
10–12 November; **the Lake Albert / West Nile channel is now essentially silent** (one case); and
twenty-four weeks of zero. Against those: ~32 porous footpath crossings beside the closed Mpondwe
post, each Kasese border village reportedly having four or more unofficial routes, 670,240 DRC
refugees already in Uganda, Mpondwe market drawing up to ~20,000 people on market days, and ten
Congolese nationals intercepted entering through Echuya National Park in the weekend before
13 November. Uganda publishes no routine alert log, so its silence is weak evidence of absence.

`LOCAL_GIVEN_IMPORT` — **every value falls by exactly 0.02, and the cut is uniform because the
evidence is aggregate, not per-country**: WHO AFRO Sitrep 29 reports that 34 of 47 countries
completed the Q4 readiness assessment and **the average score across Member States rose to 64 % from
55 % in Q2 and Q3** — a nine-point measured improvement; and Nigeria's completed declaration (the
previous run correctly declined to cut on the countdowns alone, because a clock running is not a new
fact; a completed declaration is one).

| CAR | SS | Burundi | RoC | Angola | Uganda | Rwanda | Zambia | Tanzania |
|---|---|---|---|---|---|---|---|---|
| 0.63 | 0.58 | 0.56 | 0.53 | 0.45 | 0.37 | 0.35 | 0.33 | 0.33 |

**The ranking is almost the reverse of the importation ranking, and that inversion is the
substantive point of this deliverable: the countries most likely to receive a case are not the ones
best able to hold it.** Counter-evidence carried rather than netted: the Uganda–Rwanda joint
simulation of 10–12 November **found real gaps** — officials lacked direct contact details for their
counterparts across the border, and evacuation, sample collection and sample preservation all remain
problems. Those two are already the lowest in the table and are not cut by more than the rest.

### 5.4 The published probabilities

`imported_case` (cumulative, +1 / +2 / +3 / +4):

| neighbour | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda | 0.054 | 0.104 | 0.150 | **0.195** |
| South Sudan | 0.023 | 0.046 | 0.067 | 0.088 |
| Central African Republic | 0.021 | 0.041 | 0.060 | 0.080 |
| Rwanda | 0.012 | 0.025 | 0.036 | 0.048 |
| Republic of the Congo | 0.009 | 0.017 | 0.026 | 0.034 |
| Burundi | 0.007 | 0.014 | 0.021 | 0.028 |
| Tanzania | 0.004 | 0.008 | 0.013 | 0.017 |
| Zambia | 0.003 | 0.005 | 0.008 | 0.011 |
| Angola | 0.002 | 0.004 | 0.007 | 0.009 |
| **ANY_NEIGHBOUR** | 0.128 | 0.238 | 0.332 | **0.416** |

`local_transmission`:

| neighbour | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda | 0.008 | 0.019 | 0.034 | 0.049 |
| South Sudan | 0.005 | 0.013 | 0.023 | 0.035 |
| Central African Republic | 0.005 | 0.013 | 0.023 | 0.033 |
| Rwanda | 0.002 | 0.005 | 0.008 | 0.011 |
| Republic of the Congo | 0.002 | 0.005 | 0.008 | 0.012 |
| Burundi | 0.002 | 0.004 | 0.007 | 0.011 |
| Tanzania | 0.001 | 0.001 | 0.003 | 0.004 |
| Zambia | 0.000 | 0.001 | 0.001 | 0.002 |
| Angola | 0.000 | 0.001 | 0.002 | 0.002 |
| **ANY_NEIGHBOUR** | 0.024 | 0.061 | 0.104 | **0.149** |

Bounds at +4: max_i = 0.195 ≤ ANY = 0.416 ≤ min(1, Σ_i) = 0.510 for importation; 0.049 ≤ 0.149 ≤
0.159 for local transmission. ANY sits well below the sum at every horizon, which is the positive
dependence doing its work. Note that **Uganda and CAR swap places between the two tables**: Uganda
has four times CAR's importation probability and only 1.5 times its local-transmission probability.

### 5.5 Drivers that could not be assessed

* **No per-country numeric importation probability exists in any current source.** The Nature Health
  paper publishes rank order and aggregate shares; the Lancet ID per-country probabilities are a
  year-old recalibration and its page returned HTTP 403.
* The post-November WHO/Africa CDC **priority recategorisation is announced but unpublished**.
* **Current border status for Rwanda and Burundi**: no source after early July 2026 says whether
  crossings are open, restricted or re-closed following the Kibirizi case.
* **No per-neighbour screening or alert counts** for November–December 2026. IOM's multi-country
  situation reports 28 and 29 give only aggregates (~3.83 m traveller screenings in the week to
  29 November across 279 points of entry, >87 m cumulative) and both ReliefWeb pages returned 403.
* **Net cross-border displacement** into Rwanda, Burundi, South Sudan, CAR or the Republic of the
  Congo during the 114,000-person displacement of early December is unknown.
* **Surveillance quality inside M23-administered territory** (Goma, Rutshuru, Kibirizi): the
  Kibirizi case was confirmed by a laboratory in M23-held territory, so "Kibirizi is still one case"
  is weaker evidence than the same statement would be anywhere else in Nord-Kivu.
* **No national epidemic-intelligence bulletin from Rwanda, Burundi, Tanzania, Zambia or Angola** for
  November–December 2026 could be found at all.

One source warning, recorded so it is not repeated: the English Wikipedia page "2026 in the Republic
of the Congo" states that confirmed Ebola cases in the Republic of the Congo passed 10,000 on
27 October. **That is a DRC mix-up, contradicted by WHO, ECDC, Africa CDC and US CDC, and it is not
used.**

---

## 6. Deliverable 4 — Underreporting (present-state nowcast)

One reporting-rate distribution per metric, given as (median, lo90, hi90) and expanded to the 19
quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median, which honours all three inputs exactly, lives in (0,1) by
construction and is monotone in q. The other two published quantities are exact monotone
**decreasing** transforms, so their quantile columns flip sides:
`underreporting_rate[q] = 1 − reporting_rate[1−q]`, `underreporting_factor[q] = 1 / reporting_rate[1−q]`.
**Reports still pending are not underreporting — they belong to deliverable 5.**

| metric | median | lo90 | hi90 | previous run |
|---|---|---|---|---|
| cases | **0.385** | 0.232 | 0.636 | 0.390 (0.235–0.640) |
| deaths | **0.515** | 0.330 | 0.780 | 0.545 (0.345–0.805) |

### Cases: a small cut, and the smallness is the point

**The model-based picture is now three-cornered, not two.** epiforecasts' 4 December build publishes
*two* different ascertainment quantities that do not agree with each other — `p_drc_national` median
**0.553** (90 % 0.374–0.830) and an onset-curve "median modelled ascertainment" of **≈0.40** (30 %
CrI 0.367–0.434, 90 % 0.272–0.559) — while the US CDC CFA brief calibrates detection to 20–60 % and
puts **76 % of accepted trajectories between 20 % and 40 %**, with 20–30 % the modal band (1,280 of
2,500 accepted simulations). **This run's 0.385 sits almost exactly on epiforecasts' own onset-curve
figure and inside CFA's modal range**, and well below `p_drc_national`. The band is wide precisely
because the two epiforecasts quantities differ by a third from each other and from CFA by nearly a
factor of two, and it is **not** narrowed.

*Against* a higher rate, from this week's primary data:

* **More of the epidemic is being found at death.** 172 of the week's 440 new confirmed cases were
  community deaths found by post-mortem swab — **39.1 %, against 32.4 % the week before.** In Beni,
  123 cases and 101 deaths.
* **WHO RRA v5** (25 November, data to 8 November), the strongest triangulation material this
  deliverable has had: "around **64 % of reported deaths occurred before Ebola was detected**, either
  in the community or in non-BVD health facilities"; "an average of only **15 contacts are reported
  for each confirmed case** … against an estimated 30–60 actual contacts per case (**25–50 % contact
  listing success**)"; "the proportion of new confirmed cases who are identified among known and
  followed contacts remains low, **ranging from 8 % to 16 % in the last six epidemiological
  weeks**"; "community deaths >60 % of all reported confirmed deaths; **positivity among tested
  community deaths 20–30 %**".
* **The constraint is not laboratory capacity.** Capacity exceeds 5,000 tests a day against 419–631
  samples a day actually analysed. When a system has ten times the testing capacity it uses, the
  missing cases are missing because nobody brought them.
* 114,000 newly displaced and >1,000 high-risk contacts scattered in early December.

*For* a higher rate, and it is why the cut is 0.005 and not 0.050: contact follow-up improved for
the first time in three weeks (78.81 % → 80.94 %; DON632 has 81 % over 21 days against a 95 %
target); report completeness 96.8 % in Ituri and 100 % in Tshopo; positivity **fell** on slightly
**more** samples; and 75 confirmed cases have been detected at Ituri points of entry over the
outbreak and 11 in Nord-Kivu.

**Signals that could not be assessed:** no serosurvey or seroprevalence study exists for this
outbreak; no capture-recapture study exists; Africa CDC's own 30–40 % detection estimate dates from
20 August and has not been refreshed; no laboratory turnaround time is published anywhere; and the
CFA brief's calibration window **ends 6 September**, so it cannot see any of the last thirteen weeks.

### Deaths: a third consecutive cut

*Empirical:* the death pipeline is **queueing, not clearing** — Nord-Kivu carried 86 alerts over,
received 88, performed 80 burials and **deferred 87**; Tshopo's pipeline stopped entirely on
4 December; Ituri's swab failures ran 11–23 % all week with burial completion 62–86 %; a team was
refused access to a military camp to recover a body; safe burials are disrupted by the fighting and
a Beni burial needed an armed escort; the 493 unallocated Ituri deaths are frozen for thirty days;
and the Continental Plan's own figure is 18,078 safe and dignified burials, "approximately 88 % of
20,458 suspected and confirmed deaths" — **one death in eight in the known denominator never got a
safe burial, and an unsafe burial is usually an unswabbed one.**

*Against the cut, and it is real:* the community-death share **fell** from 65.4 % to 62.3 % on
INSP's own daily split (AFRO Sitrep 29 independently has 63 % in week 48 against 66 % in week 47),
and a death inside a treatment centre is confirmed with near certainty; Nord-Kivu's anchor-day
burial performance was 80 of 88 with 2 swab failures.

*Coherence:* with medians (r_c, r_d) the implied true case-fatality ratio is
reported CFR × (r_c / r_d). **The sequence of r_d/r_c across runs is 1.671 → 1.646 → 1.570 → 1.488 →
1.444 → 1.397 → 1.338, a seventh consecutive narrowing**, and the implied true CFR rises from 0.352
to **0.371** (= 0.4963 × 0.385/0.515). **And the target moved closer too**: epiforecasts' structural
CFR 90 % lower bound is now 0.4065 against 0.400 a week ago, so the gap narrows from 0.048 to
**0.036 but is still not closed.** It remains the largest disclosed weakness of this deliverable,
and what would close it is stated plainly: either case reporting is higher than 0.385, or death
reporting is lower than 0.515, or the structural CFR is at the bottom of its interval.

**A second, harder problem is disclosed rather than solved.** epiforecasts' own numbers do not
compose consistently: its cumulative infections (median ≈26,490) against 12,668 confirmed cases
imply a case reporting fraction near 0.48; against 6,289 confirmed deaths and a structural CFR of
0.512 they imply a **death** reporting fraction near 0.46 — i.e. the model's own quantities imply
deaths and cases are reported at almost the same rate — while its `death_ascertainment` (0.877–0.912)
and `death_confirmation` (0.368–0.462) compose to something near 0.40. **Three readings of one model
span 0.40 to 0.55 on deaths.** This run's 0.515 sits inside that span and the lo90 of 0.330 carries
the lowest reading.

---

## 7. Deliverable 5 — Late reporting (recent-week backfill)

**The two-basis trap, restated because it determines the answer.** On a *report-date* basis,
right-truncation of a completed week is ~zero: a late case enters as a new case on its entry date and
never revises the week it belongs to. That is a counting convention, not an absence of delay. On an
*occurrence* basis (symptom onset / date of death) — what the spec asks for — it **is**
right-truncated. The cohort is the cases and deaths in the seven days ending 5 December **that will
eventually be reported as confirmed**; never-reported cases are not in the denominator, so this
deliverable is pure delay.

### 7.1 Three independent measurements, and for the first time they agree

**(1) The hub vintage ladder, refreshed.** A **tenth vintage** (`as_of 2026-12-06`) now exists in
`target-data/time-series.csv`, and unlike last week's reconstruction it is the primary target file
itself. DRC national confirmed cases by symptom-onset week as each vintage recorded them:

| onset week | 11-01 | 11-08 | 11-15 | 11-22 | 11-29 | **12-06** |
|---|---|---|---|---|---|---|
| 2026-10-17 | 409 | 420 | 427 | 429 | 432 | **438** |
| 2026-10-24 | 381 | 482 | 496 | 528 | 539 | **540** |
| 2026-10-31 | 150 | 349 | 411 | 468 | 484 | **488** |
| 2026-11-07 | — | 68 | 279 | 418 | 445 | **458** |
| 2026-11-14 | — | — | 90 | 361 | 467 | **482** |
| 2026-11-21 | — | — | — | 127 | 407 | **485** |
| 2026-11-28 | — | — | — | — | 149 | **362** |
| 2026-12-05 | — | — | — | — | — | **117** |

The week's revisions are large: **+213 into onset week 11-28 (×2.43), +78 into 11-21 (×1.19)**. The
vintage total grew 12,414 → 12,917, of which only 117 is the new week: **386 of 503, or 77 %, was
backfill into earlier onset weeks.**

Share of the latest-version total visible k weeks after the week ends, on the four weeks with at
least three later versions:

| | wk+0 | wk+1 | wk+2 | wk+3 | wk+4 |
|---|---|---|---|---|---|
| 2026-10-31 | 0.307 | 0.715 | 0.842 | 0.959 | 0.992 |
| 2026-11-07 | 0.148 | 0.609 | 0.913 | 0.971 | 1.000 |
| 2026-11-14 | 0.187 | 0.749 | 0.969 | 1.000 | |
| 2026-11-21 | 0.262 | 0.839 | 1.000 | | |
| **mean** | **0.2261** | **0.7281** | **0.9309** | **0.9769** | **0.9959** |

These are biased upward because the denominator is still growing. **The deflation is now measured
rather than assumed**: the four mature weeks grew by 1.39 %, 0.19 %, 0.83 % and 2.92 % between the
two newest vintages, a mean of **1.33 % per extra vintage**, and a week at wk+1 has about three more
vintages of growth ahead, so 1.0133³ = **1.040**. Deflating by 1.04 (up from the flat 1.03 the
previous two runs used) gives **0.2174, 0.7001, 0.8951, 0.9393, 0.9576**.

**(2) INSP's EpiDynamics panel, refreshed:** 34 observed against 184 delay-corrected cases in the
seven days to 30 November, i.e. **18.5 % visible at the week's end** (against 28.4 % a week earlier).
It exists only at wk+0.

**(3) New this run, and the most useful: epiforecasts' fitted delay.** Its 4 December build publishes
"share of a median onset date's eventual reports arriving within 7 days" at **0.549** (30 % CrI
0.541–0.558, 90 % 0.515–0.585), together with the components — an onset-to-report Gamma with shape
0.88–1.06 and scale 2.41–2.96 (mean ≈2.6 days) **plus** a report-to-receipt mean of 4.91–5.43 days
with sd 3.65–4.21. Convolving the two at their 30 % midpoints and averaging over a uniform onset
week — done numerically in `reasoning/code/` rather than asserted — gives cohort completions of
**0.201, 0.744, 0.952, 0.993, 0.999**, and reproduces their own published F(7) as 0.515 against the
stated 0.549, **i.e. to within 6 %**. The construction is therefore validated against its own source
before being used.

### 7.2 The target profile and the fit

Weighted blend: hub 0.55, epiforecasts 0.30, INSP 0.15 at wk+0; hub 0.55 / epiforecasts 0.30
renormalised to 0.85 for wk+1…wk+4, where INSP has nothing to say.

```
wk+0  0.2174 x 0.55 + 0.2008 x 0.30 + 0.1848 x 0.15 = 0.208
wk+1  (0.7001 x 0.55 + 0.7442 x 0.30) / 0.85        = 0.716
wk+2  (0.8951 x 0.55 + 0.9520 x 0.30) / 0.85        = 0.915
wk+3  (0.9393 x 0.55 + 0.9926 x 0.30) / 0.85        = 0.958
wk+4  (0.9576 x 0.55 + 0.9988 x 0.30) / 0.85        = 0.972
```

The hub carries the largest weight because version-differencing **measures** the quantity directly
over six onset weeks and ten vintages; epiforecasts is a fitted parametric delay, smoother but an
inference; EpiDynamics is a model correction over five zones at one date.

**What this changes from last run, stated because it is a real revision:** last run's target was
0.215, 0.650, 0.880, 0.925, 0.955. **The new one is the same at wk+0 and materially faster from
wk+1 onward.** Two observations did it: the hub's new vintage put +213 into one onset week in a
single week, lifting the measured wk+1 share from 0.665 to 0.728; and epiforecasts' fitted delay,
which did not exist as an input before, is faster still. **This run therefore says backfill is faster
than last run said** — which is also what the SitReps show, with Nord-Kivu's burial queue turning
over a full day's volume daily.

**The death profile has a direct anchor again, after one run without one.** SE46 did not carry
INSP's line-list completeness slide; **SE47 does**: "Liste linéaire (saisie récente incomplète) —
décès confirmés : 183 vs 226 (−19 %) ; décès communautaires : 135 vs 197 (−31 %)", comparing the
21 days 09/11–29/11 observed at 29/11 against 19/10–08/11 observed 21–42 days later. **That ratio is
183/226 = 0.810**, against 0.5934 (SE42), 0.6554 (SE43) and 0.6665 (SE45). The two windows carry
almost the same report-date death totals (≈759 against ≈762 on this file's own weekly series), so
the comparison is close to like-for-like. Death completeness has improved sharply, and the
deaths/cases completion ratios are set faster accordingly — **0.890, 0.930, 0.970, 0.985, 0.993**
(last run 0.870, 0.905, 0.960, 0.982, 0.991) — giving a death target of
**0.185, 0.666, 0.888, 0.943, 0.965**. Supporting it: the community-death share fell 65.4 % → 62.3 %,
and Nord-Kivu's burial queue turns over in about one day. Counter-evidence, carried in the wider
spread rather than the centre: Tshopo did zero swabs on 4 December, Ituri's failures ran to 23 %, and
the SE47 ratio compares two incomplete windows rather than measuring against a settled total.

**The four central parameters per metric were fitted to those five numbers by grid search**, over
mean 5.0–13.0 step 0.1, cv 0.50–1.20 step 0.02, tail weight 0.000–0.200 step 0.005 and tail mean in
{25, 30, 40, 50, 60, 70, 85, 100, 125, 150}:

| metric | mean | cv | tail weight | tail mean | SSE | fitted profile |
|---|---|---|---|---|---|---|
| cases | **7.7 d** | 0.64 | 0.060 | 40 d | 0.000008 | 0.207, 0.716, 0.913, 0.959, 0.971 |
| deaths | **8.3 d** | 0.64 | 0.095 | 30 d | 0.000024 | 0.185, 0.668, 0.884, 0.946, 0.965 |

**The fitted case body is validated against an independent number**: it gives F(7) = 0.506 against
epiforecasts' published 0.549 for the same quantity — a 7.8 % disagreement between a profile fitted
to the hub's version-differences and a parameter fitted to the line list by a different team on a
different likelihood. **That is the closest independent agreement this deliverable has achieved.**
The case-death mean gap narrows to 0.6 days, from 1.1 last run. The death tail is **heavier but
shorter** than the case tail: more of the death cohort arrives late, but what arrives late arrives
within a month rather than trailing for a quarter — the shape a burial-and-swab backlog has. The
spread parameters (`mean_log_sd`, `cv_log_sd`, `tail_w_sd`) are **deliberately not narrowed** even
though the three sources now agree far better than they did (0.185–0.217 at wk+0 against 0.196–0.284
last run), because three sources agreeing once is not the same as the quantity being stable.

### 7.3 The published fractions

| metric | quantity | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| cases | `unreported_this_week` (h=0) | **0.791** | | | |
| cases | `late_report_fraction` | 0.502 | 0.195 | 0.047 | 0.013 |
| cases | `still_unreported_fraction` | 0.285 | 0.090 | 0.043 | **0.030** |
| deaths | `unreported_this_week` (h=0) | **0.813** | | | |
| deaths | `late_report_fraction` | 0.477 | 0.212 | 0.061 | 0.019 |
| deaths | `still_unreported_fraction` | 0.332 | 0.118 | 0.057 | **0.037** |

(medians; the full 19 quantiles are in the CSV)

The identities `u0 = Σ late_k + still_4` and `still_k = u0 − Σ_{j≤k} late_j` hold **exactly on every
one of the 60,000 scenarios**; the quantiles are derived from those scenarios, so for the medians
they hold only approximately — 0.791 against 0.787 for cases (difference 0.004) and 0.813 against
0.806 for deaths (0.007). At every quantile level `still_unreported` is non-increasing in k and
≤ `unreported_this_week`, which is checked in code.

**Signals that could not be assessed:** no DRC line list with onset dates is published by INSP
itself, so the hub's version-differencing, EpiDynamics' correction and epiforecasts' fit are the
only three views of the delay — and **all three ultimately rest on the same underlying INSP data;
they are independent estimators on one sample, not independent samples of the world.** No current
laboratory backlog or turnaround figure is published anywhere. The split between **refusal**
(permanent loss, deliverable 4) and **deferral** (recoverable delay, here) is still made from the
burial tables' own wording, which does not separate refusal from failure.

**One item falls between the two definitions and the gap is disclosed rather than papered over.**
WHO RRA v5 records that probable deaths, including ones that occurred before the outbreak was
declared, "have been investigated and are undergoing detailed Ministry of Health validation; this
inclusion could increase the reported CFR". That is a known, deliberately-delayed cohort of unknown
size and timing. Because it is neither in the seven-day cohort this deliverable measures nor a
permanent loss, **it appears in neither deliverable 4 nor deliverable 5** — it is carried in
`RATIO_MAX` and in the Numbers upper tail instead.

---

## 8. Cross-deliverable reconciliation

### 8.1 Numbers ↔ turning points

The regime probabilities are derived from **exactly the same 200,000 simulated paths** that produce
the Numbers quantiles — the same `Simulation` object is passed to `emit_numbers` and
`emit_turning_points`. Each path's reported weekly new-case and new-death series is classified into
one of the four regimes by the rule in section 4.2 and the path weights are summed in each bucket.
**The median is never classified on its own.** The visible consequences:

* cases lean `reacceleration` (0.36 at +1) because the central path bounces +3.0 % against a
  −0.8 %/wk current regime;
* deaths lean `peak_decline` (0.40 at +1) because the central path falls from 276 to 262 against a
  +2.1 %/wk current regime;
* `continued_trend` rises with horizon on both metrics because `PHI` = 0.40 shrinks `g_h` toward the
  long-run rate faster than the band tightens;
* the +3 holiday shade visibly moves `deaths/peak_decline` (0.37 → 0.40) and
  `cases/reacceleration` (0.34 → 0.26), which is the spec's point that **reporting artefacts can
  change the regime** on the reported series.

### 8.2 Numbers ↔ underreporting

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through *changes*
in reporting over the window. **This run assumes ascertainment for cases is stable over the four
weeks, with one explicitly modelled exception and one explicitly excluded one.** The exception is
`SHADE_SURVEILLANCE` = 0.975, which is a one-off 2.5 % *reduction* in the reported fraction at +1
carried through the path — i.e. the run does **not** assume stability, it assumes a small, named,
conflict-driven loss. The exclusion is the holiday shade, which is a calendar effect on *timing*, not
on ascertainment, and is why it is applied to the reported count without touching the latent level.

The reported death-to-case relationship is kept consistent with the *different* ascertainment of the
two metrics. Deliverable 4 says deaths are reported at 0.515 and cases at 0.385, a ratio of 1.338;
the Numbers deliverable says the **reported** death-to-case ratio will run at `RATIO_0` = 0.5854.
Those two are consistent with a **true** CFR of 0.4963 × 0.385/0.515 = **0.371** at the anchor, and
with a true weekly CFR over the forecast window of 0.5854 × 0.385/0.515 = **0.4376** — higher than
the anchor's implied true CFR, which is exactly what a shift of the epidemic's centre of mass from
Ituri (47.4 % reported CFR) to Nord-Kivu (56.8 %) should produce. **The two deliverables therefore
tell the same story: deaths rise relative to cases both because more of the epidemic is in the
higher-fatality province and because deaths are better ascertained than cases.** If instead this run
had held `RATIO_0` at the long-run 0.5088 while cutting the death reporting rate, the implied true
CFR would have *fallen* over the window while the reported one rose, which would have been incoherent.

### 8.3 Late reporting ↔ underreporting

The two **partition** the missing reports: deliverable 4 covers reports that never arrive,
deliverable 5 the delay among reports that do. The implied share of the cohort's **true** cases
reported by +k is `reporting_rate × (1 − still_unreported_+k)`:

| metric | reporting rate | 1 − still_+4 | implied share of true reported by +4 |
|---|---|---|---|
| cases | 0.385 | 0.970 | **0.374** |
| deaths | 0.515 | 0.963 | **0.496** |

Both are plausible: four weeks after a cohort week, about **37 % of its true cases and 50 % of its
true deaths** have been confirmed and counted, and essentially all of the remainder is permanent
loss rather than further delay (3.0 % and 3.7 % respectively are still pending). That is the right
shape for an outbreak where the surveillance system is meeting two-fifths of its cases as corpses:
the delay is substantially resolved within a month, but the *level* of ascertainment is low and does
not improve with time.

### 8.4 Late reporting ↔ numbers

Late reports arriving within the horizon intervals **are** part of the reported counts in Numbers,
and the two are kept consistent by construction rather than by assertion: Numbers forecasts the
**report-date** series, in which a late case is counted on the day it arrives. The backlog assumed
in deliverable 5 is therefore *already inside* the reported weekly counts the Numbers blend is
fitted to — no separate backlog term is added, and adding one would double-count.

The consistency check that matters is quantitative. epiforecasts' nowcast puts "reports this week of
onsets before T" — the recoverable backfill arriving in the coming week — at **187–443 (30 % CrI
270–328)**, against this run's +1 median of 452 reported cases. So roughly **55–70 % of next week's
reported cases will be onsets from before 5 December**, which is precisely what a wk+1 cohort
completion of 0.716 against a wk+0 of 0.208 implies: of the cohort that will ever be reported, half
arrives in the week after the cohort week. **The two deliverables agree on the same arithmetic from
different directions.**

**And a recent dip is read in that light.** The anchor week's 440 is 11.5 % below the previous week's
497, and the question is whether it is a real fall or a truncation artefact. On the report-date basis
it **cannot** be a truncation artefact — a completed week is complete by construction — which is why
this run treats the fall as real and sets `MU_DRIFT` from a blend rather than inflating 440. The
onset-basis series tells the opposite-looking story (the hub's nowcast for the onset week ending
5 December is 478 and will keep rising toward ~500), and the two are reconciled by the
onset→report ratio of 0.9846 and the delay profile, not by preferring one over the other.

### 8.5 Spillover ↔ the rest

Same anchor (5 December), same hotspot read, same simulated case paths. The DRC trajectory near each
border enters that neighbour's probability through two channels:

1. **The level**, through `SPREAD_HAZARD[i]`, which this run sets from the *zone-level* deltas in
   section 1.4 — Uganda raised on the corridor's 34.4 cases/day and Mutwanga's +28; South Sudan cut
   on Haut-Uélé 38 → 14; CAR cut on the MoH's >42-day statement; Republic of the Congo cut on
   Makiso-Kisangani going to zero; Rwanda nearly held because Kibirizi did not propagate.
2. **The path**, through `h_ik = H_i · (C_k/C_0)^0.65` evaluated on the same draws as Numbers, so the
   reacceleration paths of section 4 are exactly the paths on which every neighbour's hazard is
   highest, and the +3 holiday dip mildly damps every neighbour's +3 hazard — which is defensible in
   its own right, since a holiday period also reduces *detection* in the neighbour, and the published
   event is a **reported** confirmed case.

The elasticity cut from 0.75 to 0.65 is itself a reconciliation: the national count and the border
intensity moved in opposite directions this week, so less of the Numbers signal is allowed to pass
into the spillover hazards than last run allowed.

---

## 9. Self-check

| check | result |
|---|---|
| Interval ordering, every row of every quantile file | ✔ |
| **Numbers** 16 rows; cumulative ≥ anchor and non-decreasing across horizons | ✔ |
| **Numbers** +1 cumulative = anchor + +1 new **at every one of the 19 quantiles** | ✔ |
| Numbers non-negative integers | ✔ |
| **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` at 2 dp | ✔ |
| `any_substantial_change = plateau + peak_decline + reacceleration` at 2 dp | ✔ |
| Regimes on new cases / new deaths, each from its own series; non-monotone allowed and present | ✔ |
| **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere | ✔ |
| `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` on the **printed** values, both events, all horizons | ✔ |
| **Underreporting** 6 rows; `underreporting_rate[q] = 1 − reporting_rate[1−q]` to 3 dp | ✔ |
| `underreporting_factor[q] = 1/reporting_rate[1−q]` to 2 dp; `reporting_rate ∈ (0,1]` | ✔ |
| **Late reporting** 18 rows; identities exact on every scenario, approximate on medians (0.004 / 0.007) | ✔ |
| `still_unreported` non-increasing in k and ≤ `unreported_this_week` at every quantile | ✔ |
| Headers match the spec exactly, byte for byte, in all five files | ✔ |
| Shared-frame columns identical across all five CSVs | ✔ |

Checked twice: by `reasoning/code/validate_2026_12_08.py` (which imports the run script) and by an
independent checker written from the task specification alone, not from the run script. Both pass.

### Summary

The anchor is **Saturday 5 December 2026: 12,758 confirmed cases and 6,332 confirmed deaths**, with
an anchor week of **440 cases and 276 deaths** — cases down 11.5 % and deaths up 12.2 % in the same
week, the widest divergence this series has recorded, and the reason is geographic: **Nord-Kivu has
taken the epidemic over from Ituri**, producing 57.5 % of the cases and 60.9 % of the deaths, with
**Beni alone contributing 123 cases and 101 deaths**. The run forecasts **452 / 454 / 429 / 447 new
confirmed cases** and **262 / 265 / 258 / 258 new confirmed deaths** over the four weeks to
2 January, reaching cumulative medians of **14,551 cases and 7,381 deaths**; the +3 dip is a
documented Christmas reporting artefact and the cumulative path is monotone throughout. Turning
points lean opposite ways by metric — `reacceleration` 0.36 at +1 on cases against `peak_decline`
0.40 on deaths — because each metric's regime is read from its own series and the two series have
separated by 2.9 percentage points a week. Spillover remains dominated by Uganda
(**P(imported) 0.195 by +4, P(any neighbour) 0.416**) on a corridor that is now 54.8 % of the
national epidemic and sits on the two busiest crossings, while every other border went quieter; local
transmission stays far below importation on the strength of Nigeria's 7 December clean declaration
and Kenya's closed chain. Nowcast ascertainment is **0.385 for cases and 0.515 for deaths** and the
cohort week's backfill resolves fast — **71.5 % of the eventual case reports arrive within one
week** — so about 37 % of the week's true cases and 50 % of its true deaths will have been confirmed
four weeks on.

**The five are mutually coherent**: Numbers and Turning points come from one simulation; Numbers and
Underreporting agree on a true CFR of 0.371 rising to 0.438 over the window through the Ituri →
Nord-Kivu shift; Late reporting and Underreporting partition the missing reports exactly and imply
plausible true-coverage shares; Late reporting's wk+1 completion reproduces epiforecasts' independent
backfill nowcast of 270–328 reports against a +1 median of 452; and Spillover runs on the same
simulated case paths with per-neighbour levels set from the same zone table.
