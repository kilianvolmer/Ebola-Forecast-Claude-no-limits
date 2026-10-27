# BDBV 2026 DRC outbreak — forecast reasoning, sources and reconciliations

**`forecast_date` 2026-10-27 · `anchor_date` 2026-10-24 (end of the week ending Sat 24 Oct) · `country` DRC**

Fourteenth weekly run. Five deliverables, all at `forecasts/all/<category>/2026-10-27_full.csv`.
Every value is produced by the code in `reasoning/code/`:

| file | what it is |
|---|---|
| `reasoning/code/bdbv_model.py` | the Monte-Carlo engine and the five emitters (pure stdlib, unchanged) |
| `reasoning/code/run_2026_10_27.py` | every input and every judgment call, as a named parameter |
| `reasoning/code/validate_2026_10_27.py` | the specification's constraints, re-checked against the emitted CSVs |

```sh
python3 reasoning/code/run_2026_10_27.py        # rebuild the five CSVs
python3 reasoning/code/validate_2026_10_27.py   # re-check every constraint
```

`N_PATHS = 200000`, `SEED = 20261027`, no external dependencies, so every published number is
reproducible to the digit.

---

## 0. Headline

**The epidemic is growing again, the international agencies now say so in terms, and the
clearest signal is in deaths rather than cases. The anchor week — Sunday 18 to Saturday
24 October, fully observed — is 509 confirmed cases and 280 confirmed deaths, the largest week on
both metrics since 12 September. Deaths rose 24.4 % in one week.**

Six things, each primary-sourced:

1. **The anchor is 9,964 confirmed cases / 4,841 confirmed deaths at Saturday 24 October**
   (INSP SitRep N°163), with **no day imputed**. The eight-province table sums exactly to both
   national totals.
2. **The week convention changes from Monday–Sunday to Sunday–Saturday, and the anchor moves
   from Sunday to Saturday, so that nothing has to be imputed.** INSP's Sunday 25 October report
   does not exist at the cutoff. The two previous runs that met this situation imputed the missing
   Sunday and **both understated the week**. Sunday–Saturday is INSP's own epi-week convention and
   its own SE41 bulletin validates the reconstruction to one case (§1.3).
3. **Four weeks without a decline on cases, and a sharp rise in deaths.** Sun–Sat cases
   477, 434, 477, **509**; deaths 213, 222, 225, **280**. Paired to cancel the oscillation:
   911 → **986** cases (+8.2 %) and 435 → **505** deaths (**+16.1 %**).
4. **WHO has reversed its own trend language and its own 21-day arithmetic.** Weekly External
   Situation Report 23: *"The most recent seven-day moving average indicates a modest upward trend,
   suggesting renewed intensification of transmission."* Its 21-day comparison is **+10.4 % on
   cases and +7.5 % on deaths**, where the same comparison a week earlier was **−18.4 %**.
5. **The independent real-time model's R has crossed one.** The epiforecasts build of 23 October
   (data cut advanced to 20 October) puts R_T at **1.08** (30 % CrI 1.01–1.15, 90 % 0.78–1.49),
   P(R_t > 1) = **0.684**; the build on the 27 September cut had R_T at 0.74–0.86.
6. **The geography inverted and the outbreak went intercontinental.** Nord-Kivu went from 32 % to
   **42 %** of national new cases (153 → 215, ×1.405) while Ituri fell (280 → 261, ×0.932);
   **Nigeria** confirmed an imported case on 20 October in a traveller who arrived **from Uganda**,
   and **Switzerland** received that patient by medical evacuation on 26 October.

Six things changed in how this run is built:

- **The anchor and the week convention** (above) — the single structural change.
- **A seventh candidate, WHO's 21-day growth, enters the central blend at weight 0.10**, and the
  eight-week trend candidate is cut from 0.25 to 0.18. The `+1` central path goes from a 2.5 %
  weekly decline to **essentially flat** (506 against an observed 509).
- **`G_LONG` is raised again, −0.030 → −0.015.**
- **`RATIO_0` is raised 0.478 → 0.527**, derived from an independently constructed death blend.
- **The case reporting rate is raised 0.380 → 0.395**, reversing last run's cut, and the death
  rate 0.650 → 0.660. Both delay profiles speed up.
- **Uganda's importation hazard is raised 30 %** on WHO's reading that the Nigerian index case was
  infected in Uganda; `EXPOSURE_ELASTICITY` is lowered 0.90 → 0.80 because the border zones are now
  growing faster than the national total.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

All current-outbreak counts are taken from the **DRC national daily situation reports** published
by the **Institut National de Santé Publique (INSP)**, `insp.cd`, as the task requires, because the
forecasts are scored against that series. Each day is read from its own PDF with
`pdftotext -layout`; the reporting date printed on the document itself is used.

| Reporting date | SitRep | Uploaded (media API, UTC) | URL | Cum. cases | Cum. deaths | Stated 24h (cases / deaths = community + CTE) | CFR | Samples | Positivity |
|---|---|---|---|---|---|---|---|---|---|
| Sun 18 Oct | N°157 | 2026-10-19 20:11 | [`…_157_18_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_157_18_10_2026.pdf) | 9,552 | 4,602 | +97 / +41 (30 + 11) | 48.2 % | 500 | 19.4 % |
| Mon 19 Oct | N°158 | 2026-10-21 05:05 | [`…_158_19_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_158_19_10_2026.pdf) | 9,637 | 4,646 | +85 / +44 (29 + 15) | 48.2 % | 514 | 16.5 % |
| Tue 20 Oct | N°159 | 2026-10-21 21:06 | [`…_159_20_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_159_20_10_2026.pdf) | 9,704 | 4,687 | +67 / +41 (23 + 18) | 48.3 % | 462 | 14.5 % |
| Wed 21 Oct | N°160 | 2026-10-24 08:30 | [`…_160_21_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_160_21_10_2026.pdf) | 9,765 | 4,727 | **+71** / **+41** (23 + 18) | 48.4 % | 580 | 12.3 % |
| Thu 22 Oct | N°161 | 2026-10-24 10:55 | [`…_161_22_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_161_22_10_2026.pdf) | 9,816 | 4,757 | +51 / +30 (12 + 18) | 48.5 % | 545 | 9.4 % |
| Fri 23 Oct | N°162 | 2026-10-25 10:11 | [`…_163_23_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_163_23_10_2026.pdf) | 9,876 | 4,803 | +60 / +46 (31 + 15) | 48.6 % | 450 | 13.3 % |
| **Sat 24 Oct** | **N°163** | 2026-10-26 06:34 | [`…_163_24_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_163_24_10_2026.pdf) | **9,964** | **4,841** | **+88** / +38 (26 + 12) | 48.6 % | 512 | 17.2 % |

All files retrieved 2026-10-27.

**A filename error worth stating.** The 23 October report is served as
`SITREP_MVEBDB_163_23_10_2026.pdf` but is internally headed *"SitRep N°162/MVE-BDBV/23/10/2026,
Date de rapportage : 23 octobre 2026"*. The 24 October report is `SitRep_MVEBDB_163_24_10_2026.pdf`
and is internally N°163. Both were downloaded and read; only the filename of the first is wrong.

**The upload lag has lengthened from 1–2 days to 2–3 days**, which is why 21 and 22 October were
both uploaded on 24 October and why no 25 October report exists yet.

**Audit of the six daily transitions.**

- **The eight-province Tableau 1 sums exactly to the national cumulative on all seven days, for
  both metrics.** N°163: 7,179 + 2,251 + 436 + 77 + 3 + 13 + 2 + 3 = 9,964 and
  3,355 + 1,262 + 190 + 27 + 1 + 4 + 1 + 1 = 4,841.
- **Five of six case transitions equal that report's own stated 24-hour count exactly.** The
  exception is **Wednesday 21 October (N°160)**: it states 71 new confirmed and 41 deaths, the
  cumulative advances **+61 and +40**, and the whole gap is in **Nord-Kivu** (2,146 → 2,163 = +17
  against a stated 27; deaths 1,199 → 1,210 = +11 against a stated 12). N°160 also reprints
  N°159's exact death split (23 community + 18 CTE) and its Nord-Kivu health-zone count drops
  17/34 → 16/34 for two days before returning to 17/34. That is a **retrospective de-duplication
  in Nord-Kivu**, not a missing day. **The cumulative basis is used throughout**, so the anchor
  week is **509** rather than the 519 the stated 24-hour counts sum to — a 1.9 % difference, in the
  conservative direction.
- **Laboratory arithmetic checks on all seven days**: positives ÷ samples reproduces the printed
  positivity to the stated decimal every day.

**Independent confirmation of the chain.** WHO AFRO Weekly External Situation Report 23 (data as of
19 Oct) states DRC **9,637 / 4,646** — exactly N°158. WHO DON622 (data to 20 Oct, published 23 Oct)
states **9,704 / 4,687** — exactly N°159. US CDC's situation summary (updated 24 Oct) states
**9,964 / 4,841** — exactly N°163, with 0 probable cases and 0 probable deaths.

**One source conflict, resolved.** ECDC's multi-country page (updated 26 Oct 16:30, data to 24 Oct)
gives **9,964 / 4,851**. The case figure matches; **its death figure is ten higher than INSP's
4,841**. INSP's own province table sums to 4,841 and US CDC carries 4,841, so 4,841 is used and
ECDC's +10 is recorded as unexplained.

### 1.2 Why the anchor moved to Saturday, and the week to Sunday–Saturday

**SitRep N°164 (reporting date Sunday 25 October) does not exist at the cutoff.** Verified three
ways: the media REST API's newest asset of any kind across three pages of 100 is N°163 at
`2026-10-26T06:34:38`; direct probes of `SitRep_MVEBDB_164_25_10_2026.pdf`,
`SITREP_MVEBDB_164_25_10_2026.pdf` and `SitRep_MVEBDB_164_25_10_2026-1.pdf` all return **HTTP 404**;
and no asset of any kind has been uploaded since 26 October 06:34.

The two previous runs that met this situation imputed the missing Sunday from a day-of-week ratio,
and **both understated the week**:

| run | week | imputed | observed | error |
|---|---|---|---|---|
| 2026-10-13 | wk41 (Mon–Sun) | 428 / 220 | **463 / 233** | −7.6 % / −5.6 % |
| 2026-10-20 | wk43 (Mon–Sun) | 472 (forecast on an observed anchor) | ~512 (see §8.1) | ~−8 % |

Both failures had the same cause: the Sunday completion factor is **not stationary**. Measured as
(week total ÷ Monday–Saturday) on the four weeks where both the Saturday and the Sunday report
exist:

| week ending Sunday | 20 Sep | 27 Sep | 11 Oct | 18 Oct |
|---|---|---|---|---|
| cases | 1.1473 | 1.1467 | **1.2347** | **1.2494** |
| deaths | 1.1746 | 1.1361 | **1.2394** | **1.2278** |

The factor rose by nine points between September and October. Any estimator fitted on the longer
history is biased low, which is exactly what happened twice.

**So this run does not impute.** It anchors on the last fully observed reporting date, Saturday
24 October, and uses **Sunday–Saturday weeks**. That is not a contrivance: **Sunday–Saturday is
INSP's own epi-week convention** — its SE bulletins are headed *"du 04 au 10 octobre"* and
*"du 11 au 17 octobre"*. `days_from_anchor` stays 7/14/21/28 and the horizon dates are Saturdays
(31 Oct, 7 Nov, 14 Nov, 21 Nov).

**The cost** is that the Monday–Sunday series of the thirteen previous runs is not directly
comparable week-for-week. The two-week sums are, and they are quoted alongside throughout. The
**benefit** is that nothing in the anchor is invented.

### 1.3 The weekly series, and how it is validated

Saturday cumulative anchors, each read from its own SitRep:

| Sat | 29 Aug | 5 Sep | 12 Sep | 19 Sep | 26 Sep | 3 Oct | 10 Oct | 17 Oct | 24 Oct |
|---|---|---|---|---|---|---|---|---|---|
| cases | 6,041 | 6,604 | 7,200 | 7,672 | 8,067 | *(no report)* | 8,978 | 9,455 | **9,964** |
| deaths | 2,911 | 3,175 | 3,475 | 3,699 | 3,901 | *(no report)* | 4,336 | 4,561 | **4,841** |

**One historical Saturday is missing** — 3 October; N°142 was never published (404 on three
filename variants, absent from the media API). It is **not imputed**. The pair is split using
**INSP's own published weekly figure**: the SE40 bulletin, *"Situation épidémiologique MVE du 04 au
10 octobre 2026"*, prints **434 new confirmed cases and 222 deaths**, so

```
w/e 03/10 cases  = (8,978 − 8,067) − 434 = 477
w/e 03/10 deaths = (4,336 − 3,901) − 222 = 213
```

The two-week total is observed exactly, so this split cannot move any window containing both weeks.

**Sunday–Saturday weekly new confirmed, report-date basis:**

| w/e | 5 Sep | 12 Sep | 19 Sep | 26 Sep | 3 Oct | 10 Oct | 17 Oct | **24 Oct** |
|---|---|---|---|---|---|---|---|---|
| cases | 563 | 596 | 472 | 395 | 477 | 434 | 477 | **509** |
| deaths | 264 | 300 | 224 | 202 | 213 | 222 | 225 | **280** |

**The construction is validated to one case by INSP itself.** The SE41 bulletin (uploaded
2026-10-24 18:13) prints **478 confirmed cases / 225 deaths** for 11–17 October against **477 / 225**
from the cumulative chain. The one-case gap is the known −1 Ituri revision of 12 October. SE41 also
prints SE40 as 434, matching the SE40 deck.

Case log steps: +0.057, −0.233, −0.178, **+0.189, −0.094, +0.094, +0.065**.
Death log steps: +0.128, −0.292, −0.103, **+0.053, +0.041, +0.013, +0.219**.

**Nested log-linear slopes — the central quantitative object of this run** (computed in
`run_2026_10_27.py:_loglin`, not typed):

| window | cases | (se) | deaths | (se) |
|---|---|---|---|---|
| 4 weeks | **+0.02893** | 0.0296 | **+0.08339** | 0.0325 |
| 6 weeks | **+0.02425** | 0.0206 | **+0.04230** | 0.0211 |
| 8 weeks | −0.02241 | 0.0201 | −0.01191 | 0.0232 |
| mean | **+0.0103** | | **+0.0379** | |

**Two-week pairing, which cancels the fortnightly oscillation:** w/e 3+10 Oct = 911 cases /
435 deaths → w/e 17+24 Oct = **986 / 505**, **+8.2 % on cases and +16.1 % on deaths**. There is
still no four-week window in which this epidemic has declined.

For continuity with earlier runs, the **Monday–Sunday** series is 475, 383, 487, 463, 486 for
weeks 38–42, and week 43 is observed Monday–Saturday at **412 / 239** against week 42's Monday–
Saturday **389 / 180** — +5.9 % on cases and **+32.8 % on deaths**. The two conventions tell the
same story.

### 1.4 The death rise is not a swab-backlog artefact

This matters because a jump of this size in a single week usually is one. Three checks say it
is not:

- **Both death channels rose.** Community deaths 142 → **174** (+22.5 %); intra-CTE deaths
  83 → **107** (+28.9 %). The community *share* therefore **fell**, 63.1 % → **61.9 %**. A corpse-
  swab backlog raises the community channel alone.
- **The cumulative reported CFR rose 48.2 % → 48.6 %** in one week — the largest weekly move of
  the series — and the reported weekly death/case ratio is **0.550** against a series mean of
  0.492 (sd 0.033), about two standard deviations high.
- **WHO's 21-day comparison independently shows deaths rising faster than cases**: nationally
  +7.5 % on deaths against +10.4 % on cases, and by province **Ituri deaths +23.8 %** on cases
  +3.7 %, **Nord-Kivu deaths +26.3 %** on cases +22.6 %, Tshopo deaths +42.9 %. WHO: *"The increase
  in confirmed deaths, particularly in Ituri and Nord-Kivu, reflects a worsening mortality burden
  alongside rising national case incidence."*

### 1.5 Provincial and health-zone decomposition

From Tableau 1 of N°156 (17 Oct) and N°163 (24 Oct), with the previous week from INSP's SE41:

| Province | w/e 17 Oct | w/e 24 Oct | ratio | cum. cases / deaths @ 24 Oct | CFR |
|---|---|---|---|---|---|
| Ituri | 280 | **261** | ×0.932 | 7,179 / 3,355 | 46.7 % |
| **Nord-Kivu** | 153 | **215** | **×1.405** | 2,251 / 1,262 | **56.1 %** |
| Haut-Uélé | 29 | 28 | ×0.966 | 436 / 190 | 43.6 % |
| Tshopo | 14 | 4 | ×0.286 | 77 / 27 | 35.1 % |
| Nord-Ubangi | 2 | 1 | — | 3 / 1 | 33.3 % |
| Bas-Uélé | 0 | 0 | — | 13 / 4 | 30.8 % |
| Sud-Kivu | 0 | 0 | — | 3 / 1 | 33.3 % |
| Sud-Ubangi | 0 | 0 | — | 2 / 1 | 50.0 % |
| **total** | **478** | **509** | ×1.065 | **9,964 / 4,841** | **48.6 %** |

**Nord-Kivu is now the engine**, at 42.2 % of national new cases against 32.0 %, while Ituri fell
for the first time in three weeks. Deaths by province for the anchor week: Ituri 158, Nord-Kivu
106, Haut-Uélé 14, Tshopo 2. Nord-Kivu's cumulative CFR of 56.1 % against Ituri's 46.7 % is most of
the national CFR rise, and the mix shift toward Nord-Kivu is one of the two reasons `RATIO_0` is
raised (§2.4).

**Health zones, computed from Tableau 2 of N°156 and N°163:**

| zone | province | new | deaths | cumulative |
|---|---|---|---|---|
| **Mandima** | Ituri | **92** | **62** | 330 → 422 |
| **Beni** | Nord-Kivu | **80** | **56** | 506 → 586 |
| Bunia | Ituri | 60 | 33 | 1,881 → 1,941 |
| Mabalako | Nord-Kivu | 24 | 6 | 74 → 98 |
| Rwampara | Ituri | 23 | 15 | 1,160 → 1,183 |
| Katwa | Nord-Kivu | 20 | 10 | 639 → 659 |
| **Mutwanga** | Nord-Kivu | **18** | 7 | 24 → 42 |
| Butembo / Wamba | N-Kivu / H-Uélé | 17 / 17 | 4 / 2 | |
| Oicha / Vuhovi | Nord-Kivu | 16 / 16 | 8 / 4 | |
| Kalunguta / Mambasa | N-Kivu / Ituri | 14 / 13 | 7 / 9 | |
| Nizi | Ituri | 12 | 8 | 827 → 839 |
| **Aru** | Ituri | **12** | 0 | 11 → 23 |
| Tchomia | Ituri | 9 | 2 | 76 → 85 |
| Wapinda | Nord-Ubangi | 1 | 0 | 2 → 3 |
| **Goma** | Nord-Kivu | **0** | 0 | 1 (unchanged) |
| **Dungu** | Haut-Uélé | **0** | 0 | 1 (unchanged) |

**INSP's own EpiEstim estimates** (SE41 deck, 21-day window to 11 October, extraction of 18 October)
make the heterogeneity quantitative:

| zone | cases/21 d | Rt [95 % CrI] | P(Rt>1) | r /day | doubling | expected next 7 d |
|---|---|---|---|---|---|---|
| **Mandima** | 118 | **2.10 [1.74–2.50]** | **100 %** | +0.094 | **×2 in 7 d** | 161 [132–198] |
| Bafwasende | 12 | 2.84 [1.63–4.37] | 100 % | +0.213 | ×2 in 3 d | 53 [30–100] |
| Rimba | 7 | 1.69 | 94 % | +0.067 | n.s. | 7 |
| Mambasa | 16 | 1.39 | 93 % | +0.038 | n.s. | 11 |
| Oicha | 29 | 1.28 | 91 % | +0.026 | n.s. | 17 |
| Nizi | 74 | 1.12 | 84 % | +0.077 | ×2 in 9 d | 82 |
| Beni | 146 | 0.99 | 46 % | −0.017 | n.s. | 49 |
| Bunia | 95 | 0.89 | 9 % | +0.068 | ×2 in 10 d | 95 |
| Katwa | 88 | 0.86 | 6 % | −0.001 | n.s. | 40 |
| Rwampara | 56 | 0.72 | 0 % | +0.036 | n.s. | 38 |

Mandima delivered **92** against an expected 161 — so even the hottest zone undershot INSP's own
extrapolation, which is part of why this run does not simply follow the four-week slope.
**The epidemic is a small number of very hot zones inside a near-flat national total**, which is
why the national series oscillates and why single-week extrapolation keeps failing.

WHO's 21-day zone comparison (29 Sep–19 Oct vs 8–28 Sep) agrees: **Mandima 87 → 216 (+148.3 %)**,
Mambasa 12 → 45 (+275.0 %), Mabalako 22 → 47 (+113.6 %), Oicha 17 → 28 (+64.7 %), Beni
158 → 194 (+22.8 %); 50 of 66 health zones reported a case, 31 increased, 21 decreased, and 16 had
none — including **Goma, Dungu, Mahagi, Ariwara, Aungba, Adja, Boga, Drodro** and **Miti-Murhesa**.
Those absences do real work in §4.

### 1.6 Surveillance process indicators — the anchor week turned round, the week before did not

Both are reported, rather than the convenient one, because they cover different weeks.

**WHO SitRep 23, for 12–18 October** (i.e. the week *before* the anchor week) — deteriorating:

| indicator | 5–11 Oct | 12–18 Oct |
|---|---|---|
| alerts received | 18,472 (2,639/day) | **23,290 (3,327/day), +26.1 %** |
| alert verification | 99.2 % | 99.1 % |
| validated as suspected cases | 2,861 | 3,654 |
| isolated and transferred within 24 h | 1,410 (**52.4 %→48.9 %**) | 1,715 (**48.0 %**) |
| average daily contacts to follow | 28,466 | **33,611 (+18.1 %)** |
| average follow-up performance | 81.4 % | **79.0 %** |

**INSP daily, for the anchor week 18–24 October** — improving:

| | Sun | Mon | Tue | Wed | Thu | Fri | Sat | mean |
|---|---|---|---|---|---|---|---|---|
| w/e 17 Oct | 80.4 | 82.0 | 80.0 | 83.5 | 83.1 | 81.0 | 79.5 | **81.4** |
| w/e 24 Oct | 76.9 | 77.8 | 79.7 | 84.8 | 89.1 | 88.4 | 87.1 | **83.4** |

and the composition improved more than the mean. N°163: *"32 697 contacts sur 37 552 ont été vus…
soit un taux de suivi de 87,1 %… Le Nord-Kivu présente le taux de suivi le plus faible (82,4 %),
suivi du Haut-Uélé (88,9 %), de l'Ituri (92,2 %) et du Bas-Uélé (99,5 %)."* **Ituri went from
69.9 % — with Bunia at 26.0 % on three consecutive days — to 92.2 %**, while the contact list
*grew* from 32,744 to **37,552 (+14.7 %)**.

On INSP's own suspect-transfer line (investigated suspects transferred to a treatment centre the
same day) the series runs **232/468 = 49.6 %** (18 Oct) → **236/449 = 52.6 %** (23 Oct) →
**237/375 = 63.2 %** (24 Oct). Ituri opened **35 of 38 IPC rings (92.1 %)** against 8 of 22
(36.4 %) a week earlier.

**Safe burials are the one weekly series where both sources point the same way.** WHO: national
SDB requests ~**180/day in October** against ~140 in September, with completion rising from
**~81 % in early October to 95 % by 19 October** on a three-day moving average.

**The honest summary: the cascade was deteriorating through 18 October and improved over the
following six days.** `SHADE_SURVEILLANCE` is sized for one week of improvement, not a trend.

### 1.7 What did not improve — and it is where the cases are

- **Nord-Kivu containment.** N°163: rings open **14/22 (63.6 %)** *"avec des gaps à Katwa, Beni et
  Oicha"*; households decontaminated **8/17 (47.1 %)** and *"aucun ménage décontaminé n'a été
  doté"*; mean IPC/WASH score of eight assessed facilities **28.4 %**; *"50 EDS sont reportés au
  jour suivant faute d'accord des familles"*; **suspect beds 97.9 % saturated (188/192)** and
  **147 patients managed outside a CTE/CT**; ambulance response capacity 50 % (14/28).
  WHO's own weekly figures put Nord-Kivu IPC scores at 36.3–49.4 % and Haut-Uélé **as low as
  13.0 %**, against a ≥80 % standard.
- **Burial refusal in Ituri.** *"22 EDS sur 78 n'ont pu être réalisés (28,2 %) et des résistances
  ont été enregistrées à Bambu, Mangala, Fataki et Mandima."*
- **Insecurity.** Decontamination teams **assaulted at Butsili and Butanuka (Beni)** on 18 October;
  the **Butuhe** point of control has been closed since the 26 September incident and **Avakubi**
  is non-functional; **39 % of travellers refused screening** at PoC Nzebi, Ituri (921/2,354).
- **Nord-Ubangi has no treatment centre at all**, and on 26 October **a confirmed patient absconded
  from Wapinda general referral hospital**.
- **Health workers: 301 cases and 48 deaths** (WHO SitRep 23) — a CFR of **15.9 %** in the
  best-ascertained cohort in the outbreak. That number does the heavy lifting in §5.3.

### 1.8 Laboratory volume and positivity

National, Sunday–Saturday, from each SitRep's *échantillons analysés*:

| week | confirmed | samples | samples/day | positivity |
|---|---|---|---|---|
| w/e 17 Oct | 477 | 3,070 | 438.6 | **15.5 %** |
| w/e 24 Oct | 509 | 3,563 | 509.0 | **14.3 %** |

**+16.1 % volume, −1.2 points positivity, and 32 more confirmed cases.** Testing is not the binding
constraint anywhere: WHO records **26 active laboratories** (11 open RT-PCR, 19 RadiOne near-point-
of-care) with *"combined capacity >5,000 samples/day"* against ~509/day used, and a new laboratory
at **Biakato, in Mandima health zone** — the hottest zone in the country. A wider net at slightly
lower yield finding *more* cases is a true-incidence signal diluted by an ascertainment signal, and
both are carried in the mean (§2.2).

### 1.9 What the agencies say

- **WHO Weekly External Situation Report 23** (data to 19 Oct):
  *"National daily incidence increased steadily from May, reaching its highest levels in late July
  and mid-August, before fluctuating at persistently high levels through September. Following a
  decline in late September, incidence rebounded in early October. **The most recent seven-day
  moving average indicates a modest upward trend, suggesting renewed intensification of
  transmission.**"* And: *"Ituri shows a slight recent rebound despite an overall decline from its
  August peak, while Nord-Kivu continues to experience elevated but fluctuating transmission.
  Haut-Uélé remains relatively stable with a slight increase, and Tshopo shows renewed upward
  activity."* And: *"The BVD outbreak remains at a critical juncture… escalating insecurity,
  displacement and restricted humanitarian access are further challenging response operations and
  increasing the risk of undetected transmission."*
- **WHO DON622** (23 Oct): *"Sustained, high-level transmission continues in the Democratic
  Republic of the Congo… the outbreak remains geographically active even as intensity varies
  between health zones."* Since DON619 (8 Oct): **+976 confirmed cases and +482 deaths**.
- **WHO risk assessment unchanged** from 14 August — very high in DRC, **high for countries sharing
  land borders**, low for the rest of the African region and globally — and DON622 records that it
  *"is currently being revised"*. No revision published by the cutoff.
- **US CDC** (updated 24 Oct): *"now the second-largest Ebola outbreak on record"* and *"spreading
  substantially faster than previous Ebola outbreaks"* — >1,000 confirmed cases in **40 days**
  against ~235 days for the 2018 DRC outbreak. Ituri and Nord-Kivu at **Level 4 Avoid All Travel**.
- **Africa CDC** convened African health ministers on 21 October and called an emergency virtual
  ministerial for 28 October; its DG said on 23 October that the threat had been underestimated.
- **Not published as of the cutoff**, each verified: WHO Weekly External Situation Report 24 (the
  #22→#23 cadence puts it around 28 October); WHO AFRO Weekly Bulletin weeks 42 and 43 (the index's
  most recent is week 41, published 11 Oct); any DON after DON622; a new WHO rapid risk assessment;
  Africa CDC's Epidemic Intelligence Report for weeks 42–43 (the file posted 21 October carries an
  internal issue date of 11 October and week-41 content); ECDC's weekly CDTR for weeks 43–44 (the
  series was discontinued after week 42 in favour of daily publication); IOM Multi-Country SitRep
  No. 24; INSP's SE42 bulletin; and any OCHA, UNICEF, MSF, IMC or IFRC situation report dated
  19–27 October.

> **Coverage gap, stated.** ReliefWeb returned HTTP 403 to every retrieval method available in this
> environment. Partner situation reports posted *only* to ReliefWeb in the window could have been
> missed; everything cited here was read at the publisher.

### 1.10 The published real-time model — the data cut advanced, and R crossed one

The **epiforecasts BVDOutbreakSize** project (github.com/epiforecasts/BVDOutbreakSize; Abbott,
Sherratt, Brand, Funk; LSHTM) publishes a build on every push. The latest on or before the cutoff is
**`results-3151`**, commit `7704956`, published **2026-10-23 06:53**.

**Its data cut advanced from 10 October to 20 October**, confirmed three ways in the release assets
(`observations.toml` `as_of_date = "2026-10-20"`; `national_estimates.csv` `as_of` = 2026-10-20; the
rendered report's *"Data as of: 20 October 2026"*). So unlike last week it carries genuinely new
information.

| quantity | value |
|---|---|
| new confirmed cases, week to 27 Oct | **658** (90 % CrI 475–901) |
| new confirmed deaths, same week | **263** (90 % 202–336) |
| R_T at the cut | **1.08** (30 % CrI 1.01–1.15; 90 % 0.78–1.49) |
| P(R_t > 1) | **0.684** |
| latest growth rate | 0.001–0.011 /day (30 %); −0.017 to 0.031 (90 %) |
| cumulative infections to date | 19,852–23,821 (30 %); 14,896–32,793 (90 %) — **1.5–3.4× confirmed** |
| onset-stream ascertainment | **0.330–0.399** (30 %); 0.242–0.530 (90 %) |
| `p_drc` reporting fraction | 0.490–0.604 (30 %); 0.343–0.815 (90 %) |
| death-stream ascertainment | 0.880–0.916 (30 %); 0.788–0.954 (90 %) |
| delay-corrected confirmed CFR | **46.9 %** (90 % 43.3–50.8 %); structural CFR **49.1 %** (38.0–60.0 %) |
| share of eventual reports within 7 days of onset | **0.527–0.542** (30 %); 0.501–0.567 (90 %); `ONSET_REPORT_MAX_DELAY = 28` |

**The R_T point estimate crossing from ~0.80 (27 September cut) to 1.08 (20 October cut) is the
single largest model-side change of this window**, and it is independent corroboration of WHO's
"renewed intensification".

**Its level forecast, however, is already failing.** Its week-to-27-October median of 658 implies
376 cases over 21–24 October; the observed figure is **260** — it is running **45 % high four days
into its own forecast week**. Its published skill says the same: relative CRPS against a persistence
baseline of **5.24 across releases** (90 % coverage 0.87, bias **+0.39**, n = 143) and **2.39 frozen**
(coverage 0.77, bias +0.31, n = 308) on the confirmed-case stream — values above 1 are *worse* than
persistence. Its joint fit passes *"with warnings"* (worst R-hat 1.03, lowest bulk ESS 60 against a
threshold of 100). **So its weight in the blend is cut again, 0.07 → 0.05, while its directional
signal is taken seriously.**

Interpolating its published cumulative forecast (658 at 7 days, 1,366 at 14 days from the 20 October
cut) to the week 25–31 October gives **687**, which is the candidate value used.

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

`C_0 / D_0` are the **observed** anchor-week counts (509 / 280), not simulated. Cumulative rows are
`anchor + Σ new` **on every path**, so the `+1` cumulative equals `anchor + +1 new` at every
quantile; at +2..+4 the quantiles do not add, which is why the `+4` cumulative `lo90` (11,149) sits
far above `anchor + Σ lo90(new)` (9,964 + 1,132 = 11,096).

### 2.2 The central path

Seven candidates for the week ending 31 October, blended in logs. The candidate *values* are
arithmetic on the observed series; the *weights* are the judgment.

| candidate | value | weight | why |
|---|---|---|---|
| no change | 509 | 0.30 | the anchor week, fully observed |
| continuation of the last step (×1.0671) | 543.1 | 0.10→**0.14** | WHO independently reports an upward 7-day moving average |
| reversion to the 4-week mean level | 474.25 | 0.18→**0.14** | mean(477, 434, 477, 509) |
| reversion to the 3-week mean level | 473.33 | 0.10→**0.09** | mean(434, 477, 509) |
| 8-week log-linear trend at the next week | 439.9 | 0.25→**0.18** | tightest se in the series (0.0201), but now contradicted |
| **WHO 21-day growth (new)** | **525.8** | **0.10** | +10.4 % over 21 days = +3.3 %/week |
| the published model's own next week | 687 | 0.07→**0.05** | §1.10; already 45 % high |

```
exp(0.30·ln509 + 0.14·ln543.1 + 0.14·ln474.25 + 0.09·ln473.33
    + 0.18·ln439.9 + 0.05·ln687 + 0.10·ln525.8) = 501.2
× SHADE_SURVEILLANCE 1.015 × SHADE_CONTROL_MEASURES 0.995 = 506.2
MU_DRIFT = ln(506.2 / 509) = −0.00550
```

**The WHO 21-day candidate is new, and the eight-week trend is cut, for one reason:** the eight-week
window still slopes down mainly because it measures distance from the mid-September peak, and the
organisation that publishes the line list now says the opposite about the recent data. +10.4 % over
21 days is +3.3 %/week; it enters as a separate candidate rather than being folded into the trend
windows because it is computed by a different organisation, on a different window, from a different
extraction.

**The two shades.**

- `SHADE_SURVEILLANCE = 1.015` (**up**), a *reporting* effect and the only ascertainment term this
  run puts in the mean — contact follow-up, suspect transfer, IPC rings, burial completion and
  sample throughput all improved over the anchor week (§1.6). It is small for two reasons: 1.5 % of
  a 500-case week is seven cases, well inside one day's noise; and **WHO's weekly cascade figures
  for 12–18 October move the other way**, so the improvement rests on six days of INSP dailies.
- `SHADE_CONTROL_MEASURES = 0.995` (**down**), deliberately tiny. The Nord-Kivu restrictions ran
  19–26 October; their *transmission* effect appears only after an incubation period plus a
  reporting delay, i.e. in horizons +2 and +3, where `G_LONG` carries it. Their *reporting* effect
  was a single closed day inside the anchor week.

**`G_LONG` is raised from −0.030 to −0.015.** The eight-week slope is −0.0224 while the four- and
six-week slopes are +0.029 and +0.024, and both WHO's 21-day comparison and the model's R_T now
point up. It is not set to zero or above because four dated forces act downward inside a four-week
horizon: the 19 October movement restrictions; safe-burial completion at 95 %; the Ituri
contact-tracing recovery; and INSP's own EpiEstim putting **Bunia 0.89, Katwa 0.86, Rwampara 0.72
and Beni 0.99** — four of the five largest zones — at or below one. −0.015/week is a halving time
of **46 weeks**.

Central weekly factors 0.9945, 0.9907, 0.9893, 0.9882 → central weekly-new cases
**504, 500, 495, 489**; cumulative medians **10,468 / 10,971 / 11,469 / 11,962**.

### 2.3 Deaths, and the cross-check that fixes `RATIO_0`

`RATIO_0 = 0.527` is **not a free parameter**. Running the *same seven candidates at the same
weights* on the death series —

| candidate | value | weight |
|---|---|---|
| no change | 280 | 0.30 |
| continuation (×1.244) | 348.5 | 0.14 |
| 4-week mean | 235.0 | 0.14 |
| 3-week mean | 242.3 | 0.09 |
| 8-week trend | 226.6 | 0.18 |
| published model | 263 | 0.05 |
| WHO 21-day (+7.5 % / 21 d) | 286.8 | 0.10 |

— gives **267.5** for the week ending 31 October, and

```
267.5 / (0.45 × 509 + 0.55 × 506.2) = 267.5 / 507.5 = 0.5271
```

The ratio route and the level route to the `+1` death forecast agree to three decimals. That is the
check that the ratio model is not quietly importing a different view of the death series than of
the case series. The emitted `+1` death median is **267**.

**Why not the full 0.550** (the anchor week's realised ratio): it has never stayed two sd high for
two consecutive weeks in this series, the eight-week death slope is still negative, and the
published structural CFR is 49.1 % with a delay-corrected confirmed CFR of 46.9 % — both below.
**Why not the four-week mean 0.495**: the cumulative reported CFR rose 0.4 points in a week, both
death channels rose, and Nord-Kivu — cumulative CFR 56.1 % — went from 32 % to 42 % of national new
cases, so the national mix is shifting toward the higher-CFR province.

`RATIO_SD` and `RATIO_WEEK_SD` are **widened 0.058 → 0.065**: the empirical log-sd of the eight
observed weekly ratios is 0.067 and the ratio has just made its largest single-week move.

### 2.4 Why the intervals widen the way they do

The `+1` interval carries one week of three independent terms and nothing else:

```
+1 log-sd = sqrt(NB_cv² + SIGMA_LEVEL² + TAU_DRIFT²)
          = sqrt(0.0953² + 0.100² + 0.150²) = 0.2029
```

At +2..+4 two of those three **accumulate** and the third does not:

- `NB_SIZE_CASES` is one week's counting noise — present at every horizon, never adding up.
- `SIGMA_LEVEL` is a transitory shock to the latent level and accumulates as a random walk: by +4,
  `sqrt(4)·0.100 = 0.200`.
- `TAU_DRIFT` is a *persistent* path-level error and accumulates fastest, because a wrong weekly
  rate compounds: by +4, roughly `0.150·(1 + 0.75 + 0.5625 + 0.4219) = 0.395`.

The realised widths, read off the emitted CSV as `ln(hi90/lo90)/(2·1.645)`:

| horizon | cases log-sd | hi90/lo90 | deaths log-sd | hi90/lo90 |
|---|---|---|---|---|
| +1 | 0.209 | 1.99 | 0.174 | 1.77 |
| +2 | 0.317 | 2.83 | 0.280 | 2.51 |
| +3 | 0.402 | 3.76 | 0.373 | 3.41 |
| +4 | 0.471 | 4.70 | 0.447 | 4.35 |

The band roughly **doubles** from +1 to +4 and the 90 % range goes from a factor of 2 to a factor
of 4.7. **Deaths are narrower than cases at every horizon** because they are generated from the
same case paths through a ratio whose own spread (combined log-sd 0.092) is smaller than the
case-level noise it replaces, and because `LAG_W = 0.45` averages two weeks of cases in the
denominator, which damps week-to-week case variation before it reaches deaths.

**Calibration.** Thirteen `+1` pairs now exist (realised ÷ forecast, cases):

```
0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842, 1.463, 1.052, 1.128, (1.084)
geometric mean 0.988     log-sd 0.2120
```

The thirteenth is **provisional** and bracketed: it scores the 2026-10-20 run, whose target week
ends on the unpublished Sunday 25 October (§8.1). The model's own implied `+1` log-sd of 0.2029 is
within 5 % of the empirical 0.2120, **so no width change is taken**. But **the last four ratios are all above 1**
(1.463, 1.052, 1.128, 1.084) — the quantitative form of the finding that this series keeps declining less
than it is forecast to. That finding is answered this run by **moving the central path up** (the
flat, continuation and WHO candidates now carry 0.54 of the weight against 0.47 last run), not by
widening the band.

### 2.5 Ascertainment inside the Numbers forecast

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through
*changes* in reporting over the four-week window.

- On the **case** side this run assumes **a one-off level improvement and then stable
  ascertainment**: the improvement measured over the anchor week is put in the mean as
  `SHADE_SURVEILLANCE = 1.015`, and nothing further is assumed. The improvement is not extrapolated,
  because WHO's weekly series for the preceding week moved the other way and one week is not a
  trend.
- On the **death** side a small continuing improvement is assumed — burial completion at 95 % and a
  falling community share — which is one of the two reasons `RATIO_0` sits above the four-week mean.

**The reported death-to-case relationship is kept consistent with the different ascertainment of
the two metrics**; the arithmetic is in §7.2.

---

## 3. Deliverable 2 — Turning points

### 3.1 The current dynamics, per metric

Regimes are defined on **new** reported confirmed cases and, for deaths, **new** reported confirmed
deaths — never the cumulative series. Each metric's regime is determined from its own series.

**New confirmed cases (Sun–Sat)** — 563, 596, 472, 395, 477, 434, 477, **509**

- log steps: +0.057, −0.233, −0.178, **+0.189, −0.094, +0.094, +0.065**
- nested windows: 4-week **+0.02893**, 6-week **+0.02425**, 8-week **−0.02241**; mean **+0.0103**
- at +1.0 %/week the series is near-flat; nominal doubling time 67 weeks
- **Rt proxy:** with a serial interval of ~15 days, `R ≈ exp(0.0103 × 15/7) = 1.02`. The published
  model puts R_T at **1.08** (30 % CrI 1.01–1.15), P(R_t>1) = 0.684 — the same side of one, and
  close in magnitude. WHO's 21-day case comparison is **+3.3 %/week**, *above* this estimator; the
  estimator is kept as computed and the gap is carried in `TREND_BAND`.

**New confirmed deaths (Sun–Sat)** — 264, 300, 224, 202, 213, 222, 225, **280**

- log steps: +0.128, −0.292, −0.103, **+0.053, +0.041, +0.013, +0.219**
- nested windows: 4-week **+0.08339**, 6-week **+0.04230**, 8-week **−0.01191**; mean **+0.0379**

```python
G_NOW = {"cases": 0.0103, "deaths": 0.0379}
```

**The two metrics no longer share a regime, and that is the central fact of this deliverable.**
Cases are flat at +1 %/week; deaths are expanding at +3.8 %/week on the same estimator applied to
their own series. The estimator rule is unchanged from last run — the equal-weighted mean of three
nested log-linear windows (4, 6 and 8 weeks), which uses every observation in each window and lets
no single week dominate.

### 3.2 How the probabilities follow from the Numbers distribution

The regime probabilities are **not** a separate judgment. Each of the **same 200,000 paths** that
produced the Numbers CSV is classified into exactly one of four regimes by `bdbv_model.classify`,
and the path weights are summed. The median path is never classified on its own.

For one path at horizon *h*, with `W_0` the observed anchor week and `W_h` that path's reported
count:

```
r_h     = log(W_h / W_0)                         net log change, endpoint only
g_h     = r_h / h                                realised average weekly log rate
band(h) = sqrt(TREND_BAND² + SIGMA_OBS²/h)
```

with precedence, applied in this order: (1) `continued_trend` if `|g_h − G_NOW| ≤ band(h)`;
(2) `plateau` if `|r_h| ≤ PLATEAU_BAND` (this is where the spec's up-then-down case lands,
classified on its **endpoint**); (3) `reacceleration` if `r_h > 0`; (4) `peak_decline` if `r_h < 0`.

**`TREND_BAND = 0.059`, narrowed from 0.080, and the narrowing is computed rather than chosen.**
It is the four-way mean of two measures of how well each metric's current regime is known:

| measure | cases | deaths |
|---|---|---|
| 2 sd across the three nested windows | 0.0568 | 0.0956 |
| 2 se of the 6-week log-linear fit | 0.0413 | 0.0422 |

whose mean is **0.0590**. It narrowed because the **case** windows now agree far better than a week
ago (2 sd 0.0568 against 0.1036), while the death windows disagree slightly more. One shared band is
used because the spec asks for one classification rule.

`SIGMA_OBS = 0.11` widens the band at short horizons, because **one noisy reported week is not a
regime change**: band(1) = 0.1248, band(2) = 0.1026, band(3) = 0.0937, band(4) = 0.0885.

At `+1` this partitions next week's reported counts as:

| metric | peak_decline | continued_trend | reacceleration |
|---|---|---|---|
| cases | below **454** | 454 – 583 | above **583** |
| deaths | below **257** | 257 – 329 | above **329** |

### 3.3 Why `plateau` is 0.00 for cases and 0.03 for deaths at +1

The plateau band `|r| ≤ 0.10` maps to 460–563 cases and 253–309 deaths **at every horizon** (it is
defined on the net change, so it does not grow with *h*). The `continued_trend` window has
half-width `h·band(h)` in *r*, which grows roughly like `h·TREND_BAND`.

- **For cases**, where `G_NOW` = +0.0103, the continued-trend window at +1 is `r ∈ [−0.1145,
  +0.1351]`, which strictly contains the plateau band, and it is wider at every later horizon. So
  **plateau prints 0.00 at every horizon**. That is derived, not excused: **when the current regime
  is itself a plateau, a flat outcome is continuation, not change.**
- **For deaths**, where `G_NOW` = +0.0379, the continued-trend window at +1 is `r ∈ [−0.0869,
  +0.1627]`, so the sliver `r ∈ [−0.100, −0.0869]` — a week of 253 to 257 deaths — escapes it and is
  classified plateau. That sliver carries **0.03**. By +2 the window has grown past it and plateau
  returns to 0.00.

### 3.4 The resulting probabilities, and the arithmetic tying them to Numbers

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.45 | 0.55 | 0.00 | 0.31 | 0.24 |
| cases | +2 | 0.46 | 0.54 | 0.00 | 0.31 | 0.23 |
| cases | +3 | 0.48 | 0.52 | 0.00 | 0.31 | 0.21 |
| cases | +4 | 0.51 | 0.49 | 0.00 | 0.30 | 0.19 |
| deaths | +1 | 0.48 | 0.52 | 0.03 | 0.38 | 0.11 |
| deaths | +2 | 0.47 | 0.53 | 0.00 | 0.41 | 0.12 |
| deaths | +3 | 0.47 | 0.53 | 0.00 | 0.41 | 0.12 |
| deaths | +4 | 0.48 | 0.52 | 0.00 | 0.41 | 0.11 |

**The published probabilities can be recovered from the published Numbers quantiles**, which is the
strongest form the Numbers ↔ turning-points reconciliation can take:

- **cases +1, `peak_decline`** requires the week below **454**. The Numbers `+1` new-case row puts
  `lo40` (the 30th percentile) at 452 and `lo30` (the 35th) at 465, so
  P(<454) ≈ 0.30 + (454−452)/(465−452)×0.05 = **0.308** — the published **0.31**.
- **cases +1, `reacceleration`** requires above **583**. `hi50` (75th) is 579 and `hi60` (80th) is
  600, so P(>583) ≈ 1 − [0.75 + (583−579)/(600−579)×0.05] = **0.240** — the published **0.24**.
- **deaths +1, below 257** (peak_decline plus the plateau sliver): `lo20` (40th) is 256 and `lo10`
  (45th) is 261, so P(<257) ≈ 0.40 + (257−256)/(261−256)×0.05 = **0.41** — the published
  0.38 + 0.03 = **0.41**.

Three features, all of which fall out of the Numbers distribution rather than being imposed:

- **`continued_trend` rises slowly with horizon on cases** (0.45 → 0.51) even though the predictive
  interval widens, because the classification is on the *average* weekly rate `g_h = r_h/h`, whose
  dispersion falls faster in *h* than the band narrows.
- **Cases are more evenly split than last run** (peak_decline 0.30–0.31 against reacceleration
  0.19–0.24) because the central drift is now essentially zero rather than −2.5 %/week, so the mass
  leaving the band leaves in both directions.
- **Deaths lean hard to `peak_decline` (0.38–0.41 against reacceleration 0.11–0.12), and this is a
  deliberate, substantive position rather than an artefact.** The death series just jumped 24 % to a
  ratio two standard deviations above its own mean, and this run forecasts a 4 % pullback. Measured
  against a *current regime of +3.8 %/week*, a pullback is a change in dynamics. In plain terms:
  **this run puts about a 40 % chance on the anchor week's 280 deaths having been the peak**, and
  only an 11 % chance on deaths accelerating beyond it. If the 280 was real rather than a ratio
  excursion, this is the number that will be wrong.

---

## 4. Deliverable 3 — Spillover

### 4.1 The neighbour set

The DRC's **nine land neighbours**: Uganda, Central African Republic, South Sudan, Rwanda, Burundi,
Republic of the Congo, Tanzania, Zambia, Angola — plus `ANY_NEIGHBOUR`. **Kenya is excluded** (no
land border) although it now has 9 confirmed cases and 2 deaths, and **Nigeria is excluded** (not a
neighbour on any definition) although it confirmed its first case on 20 October. Uganda is
**included**: its own outbreak is over, and the spec's `imported_case` event explicitly covers
*"countries that have had cases before"*. Tanzania's frontier with DRC runs across Lake Tanganyika
with no land crossing, but it is a neighbour on the spec's definition and is kept.

### 4.2 The base rate, and what changed outside DRC this week

In the whole outbreak exactly **one** of the nine has confirmed a case: Uganda, May–July 2026, 20
confirmed / 2 deaths, declared over. That is **eighteen consecutive weeks of neighbour-zero**,
through the outbreak's largest weeks.

**Verified four ways for this window**, all published 19–27 October: WHO **DON622** (23 Oct), WHO
AFRO **Weekly External Situation Report 23** (data to 19 Oct), the **ECDC multi-country page**
(updated 26 Oct) and independent trackers. All four list the same five countries with confirmed
cases — DRC, Uganda (ended), France (ended), Kenya, Nigeria — and **no suspected or alert case in
any of the nine neighbours**.

Four developments move the numbers anyway:

1. **Nigeria, 20 October, first confirmed case.** A traveller who arrived **from Uganda** on
   3 October, onset 7 October, confirmed 20 October — **thirteen days symptomatic before
   confirmation**. **WHO's DON622 states that available information does not indicate she travelled
   to DRC.** If that is right, the exposure was **in Uganda**, which would mean Uganda has had an
   undetected chain since late September despite declaring its outbreak over. Uganda's health
   minister publicly disputed this on 25 October, citing relatives who had visited DRC and met her
   near Kampala. **The question is unresolved at the cutoff and is the single largest source of
   uncertainty in this deliverable.** Africa CDC announced on 26 October that it will deploy
   scientists led by Jean-Jacques Muyembe to investigate the origin.
2. **Switzerland, 26 October.** The Nigerian patient was medically evacuated to Geneva University
   Hospitals; her husband, an asymptomatic close contact, is isolated in Zurich. Not a neighbour;
   recorded because it shows the long-range air channel is live in both directions.
3. **Uganda, 25 October, imposed the strictest regime of the outbreak:** mandatory **21-day
   quarantine at the traveller's own expense** for returnees with DRC travel history; the DRC border
   restricted to essential travellers; a **transit ban** for anyone with DRC travel history,
   including chartered flights; passenger locator forms for all arrivals with **no diplomatic or UN
   exemption**; a 21-day no-fly list for contacts. *A government does not do that about a risk it
   believes it has excluded.*
4. **Kenya: 9 confirmed / 2 deaths**, last case 20 October, second death 23 October, **all eight
   secondary cases detected inside the quarantined contact network**, no community transmission, the
   first 20 contacts released on 26 October with 98 still quarantined. **Two residual tails:** one
   listed contact was never quarantined, and **eight of the 135 listed contacts travelled out of
   Kenya** and their destination countries were notified — destinations unpublished, and some could
   be in this set.

### 4.3 How the DRC trajectory enters each neighbour's probability

The importation hazard for neighbour *i* in week *k* is

```
h_ik = SPREAD_HAZARD[i] × (C_k / C_0) ** EXPOSURE_ELASTICITY
```

evaluated on the **same simulated case paths** as Numbers and Turning points. Three consequences:
the near-flat central path of §2 barely decays any neighbour's hazard, so the cumulative
probabilities rise close to linearly; the **`reacceleration` paths of §3 are exactly the paths on
which every neighbour's hazard is highest**, so the spillover numbers already contain the
turning-point uncertainty; and `ANY_NEIGHBOUR` is computed as the **fraction of paths with ≥1
neighbour event**, not an independence product. That shared incidence driver is the stated
**dependence assumption**: it is positive, so ANY sits *below* the independence product and strictly
inside `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)`.

**`EXPOSURE_ELASTICITY` is lowered from 0.90 to 0.80.** The elasticity says how much of a change in
the *national* count is passed through to *border* exposure. Last run raised it because core and
periphery were co-moving. **They diverged again this week, and in the direction that matters:** the
national total rose 6.5 % while Ituri — 51 % of the week — *fell* 6.8 %, and the growth was in the
border-facing Nord-Kivu zones (Beni 80, Mabalako 24, Mutwanga 18, Oicha 16, Vuhovi 16, Butembo 17,
Kalunguta 14, all on the Beni–Butembo–Kasindi axis) plus Ituri's own Uganda-facing zones waking up
(**Aru 12** after being >14 days quiet, Tchomia 9, Mahagi 1). A lower elasticity passes less of any
national decline through to the border.

`LOCAL_LAG_WK = 2.0` — mean weeks from importation to a confirmed locally acquired case: one serial
interval (~12–15 days) plus the confirmation delay. Unchanged, and still consistent with Kenya
(importation confirmed 6 October, first locally acquired case confirmed 14 October).

### 4.4 The outside check on the ordering

**WHO re-issued its regional prioritisation as of 18 October** (SitRep 23), based on its own
cross-border risk modelling: **Priority 1A** = DRC and **Kenya**; **Priority 1B** = Uganda, Central
African Republic, South Sudan, Republic of the Congo, Burundi, Rwanda; **Priority 2** = Angola,
Ethiopia, Tanzania, Zambia. **This run's top six and bottom three match that split exactly.**

The Lancet ensemble (Chamla et al., *Lancet Infect Dis*, 25 June 2026) gives 12-week importation
probabilities of Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %, Burundi 2.0 % — used as a
**ranking only**, because its 990-case 12-week central projection has been overtaken ten times over
and its own authors flag the spillover parameters as *"the principal sources of uncertainty"*.
Fanelli et al. (medRxiv v2, 4 Sep 2026) find neighbouring countries account for **85 %** of
estimated continental importation risk, with the largest readiness gaps in **South Sudan, Burundi
and CAR** — which is where it enters, in `LOCAL_GIVEN_IMPORT` rather than in the hazard.

### 4.5 Per neighbour

| # | neighbour | hazard/wk | was | P(import) +1..+4 | P(local) +4 | the move, and why |
|---|---|---|---|---|---|---|
| 1 | **Uganda** | 0.0460 | 0.0355 | 0.045 / 0.089 / 0.131 / **0.172** | 0.049 | **+30 %, the largest move: WHO's reading of the Nigerian case** |
| 2 | **CAR** | 0.0205 | 0.0165 | 0.021 / 0.041 / 0.061 / **0.081** | 0.038 | raised: Wapinda at 3 cases, no treatment centre, a patient absconded |
| 3 | **South Sudan** | 0.0190 | 0.0205 | 0.019 / 0.038 / 0.057 / **0.076** | 0.032 | trimmed: Dungu still at 1 case; readiness 72.5 % |
| 4 | **Rwanda** | 0.0105 | 0.0100 | 0.010 / 0.021 / 0.031 / **0.042** | 0.011 | token raise: Nord-Kivu is the engine, but Goma took zero |
| 5 | **Burundi** | 0.0074 | 0.0075 | 0.007 / 0.015 / 0.022 / **0.030** | 0.012 | held; Sud-Kivu dormant since 29 May |
| 6 | **Rep. of the Congo** | 0.0068 | 0.0074 | 0.007 / 0.014 / 0.021 / **0.028** | 0.011 | trimmed: Tshopo 14 → 4 new |
| 7 | **Tanzania** | 0.0044 | 0.0040 | 0.004 / 0.009 / 0.013 / **0.018** | 0.005 | raised on the long-range air channel |
| 8 | **Zambia** | 0.0029 | 0.0027 | 0.003 / 0.006 / 0.009 / **0.012** | 0.003 | as above, smaller base |
| 9 | **Angola** | 0.0022 | 0.0020 | 0.002 / 0.004 / 0.007 / **0.009** | 0.003 | as above |
| — | **ANY_NEIGHBOUR** | — | — | 0.113 / 0.215 / 0.305 / **0.384** | **0.153** | path fraction, not a product |

**Uganda (0.0355 → 0.0460), the largest move of this run.** Five drivers, three of them new:

- **(a) WHO's position on the Nigerian case** (§4.2). Carried as a *raise*, not as a certainty,
  because Uganda disputes it.
- **(b) The hottest DRC transmission is on the Uganda axis and grew 40 %.** Nord-Kivu went 32 % →
  42 % of national new cases (153 → 215), with Beni 80, Mabalako 24, **Mutwanga 18** (24 → 42,
  nearly doubling, and Mutwanga sits on the Kasindi road), Oicha 16, Vuhovi 16, Butembo 17,
  Kalunguta 14 — the Beni–Butembo–Kasindi corridor, tens of kilometres from Mpondwe.
- **(c) Ituri's Uganda-facing zones woke up.** **Aru took 12 new cases** (11 → 23) after being more
  than 14 days without one on 12 October; Tchomia (Lake Albert) 9; Mahagi 1.
- **(d) An unresolved alert at the border itself.** IOM SitRep 23 records one fever alert at
  **Mpondwe PoE** in a traveller with DRC travel history, isolated and referred, **result pending**.
  No resolution published by the cutoff.
- **(e) The informal channel is an order of magnitude larger than the formal one.** IOM's Arua
  assessment found a point of control near **Vurra** where **18 of 168 identified informal routes
  converge**, screening ~**800 travellers a day** against 150–170 at the formal Vurra PoE.

**Mitigants, the strongest of any neighbour:** 57,830 entry/exit screenings at priority points of
entry in the week; the 25 October regime; **all 60 Ugandan contacts of the Kenyan index case
completed 21 days and were cleared** (announced 25 Oct); Mpondwe-Lhubiriha still restricted to
cargo with cross-border markets and public transport suspended; and Uganda is standing up **240 beds
of treatment capacity inside DRC**, with a fourth centre opening at **Bulongo near Kasindi**
explicitly so patients stop crossing for care.
**Level check:** 0.0460/week gives P(import by +4) = 0.172 and, over eighteen observed weeks of
zero, `exp(−18 × 0.046) = 0.44` — the record is comfortably consistent with this hazard, where the
~0.08/week the Lancet ensemble's 94.2 % implies would give 0.24.

**Central African Republic (0.0165 → 0.0205), second, and ahead of South Sudan on a specific dated
event.** Nord-Ubangi went to **3 confirmed / 1 death**, with a third case on 19 October carrying
**61 listed contacts**; **the province has no Ebola treatment centre and no isolation facility for
suspects**; and **on 26 October a confirmed patient absconded from Wapinda general referral
hospital** and was being searched for. Wapinda is on the Ubangi opposite CAR, was found through a
cluster of suspect deaths rather than contact tracing, sits in a mining area with a mobile
cross-border workforce, and is ~700 km from the Ituri epicentre — which means the virus travelled
that distance undetected. **CAR is also the largest information void of the nine:** no CAR
government, WHO-CAR or CAR-press item of any kind dated 19–27 October was found in English or
French, and the most recent CAR-specific report (17 Oct) was itself a report of the *absence* of a
CAR statement on the cluster. **Mitigant, weaker than it looks:** the January–April preventive
campaign reached >41,400 people at 84 % coverage — but with **Ervebo, a *Zaire* vaccine of unproven
value against BDBV**. A sanitary checkpoint operates at the Béma landing stage, and IOM continued
technical work on the Bangui airport improvement plan.

**South Sudan (0.0205 → 0.0190), trimmed on both sides of the border.** The DRC-side driver
weakened: Haut-Uélé contributed 28 cases against 29, and **all of them are interior zones** (Wamba
17, Pawa 7, Isiro 3, Rungu 1) — **Dungu, the border zone, took zero and still stands at one
cumulative case**, and WHO lists it among the 16 zones with no case in 21 days. The South Sudan side
improved on the record: a **full-scale national simulation exercise ran 19–24 October** across Juba,
Yei and Yambio at ten sites with >100 field participants, and the National Public Health Institute
published a **readiness level of 72.5 % across eleven pillars** — up from 65 % on 8 October, and
**the only numeric readiness score published for any neighbour in the window**. Its surveillance has
detected **71 alerts**, verified 23 against the case definition, and **all 23 tested negative**.
208,910 entry/exit screenings across 14 points of entry and 3 points of control in the week, with
flow monitoring at 12 border locations. Still third because the corridor volume is the largest of
any DRC land border.

**Rwanda (0.0100 → 0.0105), a token raise.** Nord-Kivu is the Rwanda-facing province and it is now
the engine — that is the whole of the raise. Against it: the growth is in the **north** of Nord-Kivu
(Beni, Mabalako, Oicha, Mutwanga, ~350 km from Goma); **Goma took zero new cases in the anchor week,
still stands at one cumulative, and is on WHO's list of zones with no case in 21 days**; and
Sud-Kivu has been dormant at three cases since May. The exposure is corridor volume — Goma–Gisenyi is
one of Africa's busiest land crossings — not adjacent incidence. **No Rwanda-specific item dated
19–27 October exists**; the most recent is IOM's 12–18 October line on a Lake Kivu preparedness and
funding framework with twelve budget lines, and twelve rumour-tracking entries across five
districts. IOM separately flags the risk that restrictions at formal crossings **redirect movement
to informal routes**, and a July 2026 mobility preprint found the Lancet ensemble *misclassified*
Rwanda as low-risk — which is why it is not cut.

**Burundi (0.0075 → 0.0074), held.** Nearest transmission is Sud-Kivu's three cumulative cases in
Miti-Murhesa, ~100 km from Gatumba, with nothing new since 29 May and Miti-Murhesa on WHO's
21-day-silent list. The pathway is transit via Goma or Bukavu rather than adjacency. **No
Burundi-specific item dated 19–27 October exists**; the most recent is IOM's 12–18 October line on a
5,000-litre water tank at Gatumba, PPE for immigration staff at Gatumba and Bujumbura airport, and a
solar assessment at Mugina to power thermoscanners.

**Republic of the Congo (0.0074 → 0.0068), trimmed.** Its risk runs through the river system and the
leading indicator stalled: **Tshopo took 4 new cases against 14**, with Makiso-Kisangani — the river
port — taking none. Nord-Ubangi's Wapinda is upriver on the Ubangi. In-window: the **WHO Regional
Director inspected passenger screening at Beach Ngobila**, the Kinshasa–Brazzaville river crossing,
and WHO's Preparedness Data Exchange platform was to be commissioned in Brazzaville in the week of
19–25 October. WHO judges importation risk into Congo-Brazzaville **high** on the
Brazzaville–Kinshasa flow alone — but that flow is conditional on **Kinshasa** being seeded, which
has not happened in eight months.

**Tanzania, Zambia, Angola (all raised ~10 %).** Their borders are on DRC provinces with no
confirmed cases; the nearest affected province is 700–1,000 km away. **What changed is the channel,
not the border:** the Nigerian case travelled Entebbe→Abuja and was confirmed thirteen days after
onset, the patient was then flown to Geneva, and eight of Kenya's 135 listed contacts left Kenya for
unpublished destinations. Tanzania's own Travel Advisory No. 18 (17 Oct) extends mandatory
health-surveillance forms to **all** arrivals by air, land and sea. **None of the three produced any
item dated 19–27 October**; Angola's most recent signal is IOM's Cabinda mobility mapping, Zambia's
is WHO's 18 October Priority 2 classification.

### 4.6 Local transmission given importation

```python
LOCAL_GIVEN_IMPORT = {
  "Central African Republic": 0.69,  "South Sudan": 0.64,  "Burundi": 0.62,
  "Republic of the Congo":    0.59,  "Angola":      0.51,  "Uganda":  0.42,
  "Rwanda":                   0.41,  "Zambia":      0.39,  "Tanzania": 0.39,
}
```

**The ordering is almost the reverse of the importation ordering, and that inversion is the
substantive point of this deliverable: the countries most likely to receive a case are not the ones
least able to hold it.** The ranking follows Fanelli et al., the one quantitative readiness
assessment covering all nine.

**Every value except Uganda's is trimmed by 0.01 this run, on Nigeria.** Its index case was
symptomatic in the community in Abuja for **thirteen days** before confirmation, has 53 listed
contacts, and **had produced no secondary case as of 26 October**. That is evidence against a very
high conditional local-transmission probability — but **the window is shorter than one incubation
period**, so the trim is deliberately small.

**Uganda is raised 0.40 → 0.42 against that trend**, because the specific scenario that raised its
importation hazard — WHO's reading that the Nigerian case was infected in Uganda — is a scenario in
which a first confirmed Ugandan case would be found as part of an *existing* chain rather than at a
border post, i.e. local transmission would already have happened when the importation is recorded.

**One structural fact applies to all nine:** there is no Bundibugyo vaccine. Ervebo is rVSV-ZEBOV, a
*Zaire* ebolavirus vaccine, and SAGE concluded on 19 August 2026 that evidence was insufficient to
support programmatic use for BVD and that efficacy in humans remains unknown. **No neighbour
reported any BDBV-relevant health-worker vaccination in the window.**

### 4.7 Drivers that could not be assessed

Stated so the absences are not read as zeros:

- **Readiness scores exist for exactly one of the nine in the window**: South Sudan, 72.5 %. WHO
  SitRep 23 says high-priority countries completed repeat readiness assessments but **publishes no
  scores**. Nothing for Uganda, Rwanda, Burundi, CAR, Congo-Brazzaville, Angola, Tanzania or Zambia.
- **Rwanda, Burundi, Tanzania, Zambia and Angola produced no public information at all dated
  19–27 October.** Their absence of cases is an absence of any statement either way, not a positive
  denial.
- **CAR produced none either**, which is why its hazard is raised on the DRC-side event rather than
  on any CAR-side assessment.
- **The destinations of the eight Kenyan contacts who left Kenya are not published**; some may be in
  this set.
- **The Mpondwe fever alert's laboratory result was not published.**
- **Whether Nord-Kivu's seven-day ban on entry from Ituri was extended past 26 October was not
  published.**
- **The origin of the Nigerian infection is formally unresolved**, with WHO and the Ugandan
  government in public disagreement and an Africa CDC investigation announced but not reported.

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

Medians map to medians (0.395 → 0.605 → 2.53 for cases). Reports still pending are **not**
underreporting — they belong to deliverable 5.

### 5.2 Both metrics improve, and the case rate reverses last week's cut

```python
REPORTING_RATE = {"cases": (0.395, 0.250, 0.580), "deaths": (0.660, 0.450, 0.890)}
```

**Cases: 0.380 → 0.395.** Last run cut the rate on four adverse indicators; three of the four turned
round over the anchor week and the fourth is unchanged:

- **Contact follow-up**: weekly mean 81.4 % → **83.4 %**, **Ituri 69.9 % → 92.2 %**, Bunia no longer
  the 26.0 % outlier — and the denominator grew, 32,744 → **37,552** contacts listed (+14.7 %), so
  more contacts are being followed *and* more are being found.
- **Referral**, on INSP's own daily line: **49.6 % → 52.6 % → 63.2 %** of investigated suspects
  transferred to a treatment centre.
- **Alert investigation**: 375 of 424 validated suspects (**88.4 %**), on 3,023 alerts.
- **Sample throughput +16.1 %**, with laboratory capacity (26 laboratories, >5,000/day) exceeding
  use by a factor of nine, and a new laboratory at **Biakato, inside Mandima**.

**Against, and this is why the move is +0.015 and not +0.040:** Nord-Kivu's containment is worst
where its cases are growing (rings 63.6 %, households decontaminated 47.1 %, mean IPC score 28.4 %,
suspect beds 97.9 % full, 147 patients outside a treatment centre); 39 % of travellers refused
screening at an Ituri point of control; Avakubi and Butuhe remain closed for insecurity; only four
of eight provinces transmitted alert data on 24 October; **WHO's own weekly cascade figures for
12–18 October moved the other way** (follow-up 79.0 %, 24-hour referral 48.0 %); and **the
independent model's ascertainment estimate moved slightly down**, to 0.330–0.399 at 30 % CrI
(0.242–0.530 at 90 %) from 0.340–0.402 a week earlier. **That model's 90 % interval and this run's
0.250–0.580 are very nearly the same interval**, which is the main external check available.

**What keeps the case rate far below 1**, structural and unchanged: DRC counts **zero probable
cases** nationally and US CDC records suspected cases and deaths as excluded from official
reporting; Africa CDC reports that **more than 70 % of new cases are detected in the community among
people not previously listed as contacts**; and the IHR Emergency Committee concluded on 28 August
2026 that the true number of infections **could be three to four times higher than reported** — a
rate of 0.25–0.33, which is where the `lo90` of 0.250 sits.

**Deaths: 0.650 → 0.660.** Two dated positive signals: the **community share of confirmed deaths
fell 63.1 % → 61.9 %** with both channels rising in absolute terms, so the channel where
ascertainment is near-certain is taking a larger absolute *and* relative load; and **national
safe-burial completion rose from ~81 % in early October to 95 % by 19 October** on a three-day moving
average, against requests rising from ~140/day to ~180/day. A corpse that is swabbed is a death that
is counted. Against: the burial pipeline deteriorated in Nord-Kivu specifically, where the deaths
are growing fastest — **50 safe burials deferred in one day** for lack of family agreement (40 a week
earlier) — and Ituri could not perform 22 of 78 (28.2 %), with resistance at Bambu, Mangala, Fataki
and Mandima. **A refusal is a permanent loss (this deliverable); a deferral is not (deliverable 5).**

**The deaths/cases reporting-rate ratio is 1.671, down from 1.711** — the first narrowing of that gap
in the series, because the case channel improved faster than the death channel.

### 5.3 The implied burden, and the largest disclosed tension

| quantity | median | 90 % interval |
|---|---|---|
| true cases at the anchor | 9,964 / 0.395 = **25,225** | 17,179 – 39,856 |
| true deaths at the anchor | 4,841 / 0.660 = **7,335** | 5,439 – 10,758 |
| implied **cumulative** true CFR | **29.1 %** | — |
| implied **marginal** true CFR (from the forecast weekly ratio 0.527) | **31.5 %** | — |

The gap between the two is intentional and is the Numbers ↔ underreporting reconciliation (§7.2):
the recent cohorts are dying at a higher rate than the epidemic's average, because the case mix has
shifted to Nord-Kivu (cumulative CFR 56.1 %) and case management there is saturated.

**The largest disclosed tension, carried forward unresolved.** The published real-time model puts
the structural (infection-denominator) CFR at **49.1 %** (90 % 38.0–60.0 %) and the delay-corrected
CFR among confirmed cases at **46.9 %** (43.3–50.8 %) against a naive 48.3 %. Taken together those
require case and death ascertainment to be **nearly equal**, which is flatly inconsistent with a
channel in which roughly three in five confirmations of death come from corpse swabs. This run keeps
~29–32 % on **measured subgroup data** instead:

- **health workers, the best-ascertained cohort: 301 cases / 48 deaths = CFR 15.9 %** (WHO SitRep
  23, data to 19 Oct) — down from 17.5 % a week earlier on a larger denominator;
- the 2026 re-estimate of the 2007 Uganda BDBV outbreak adjusting for under-ascertainment:
  **CFR 31 %, "declining to 25 %"**;
- historical BDBV benchmarks **30 %** (2007 Uganda) and **50 %** (2012 DRC), both restated in
  DON622.

**Where ascertainment is good, the BDBV CFR is 16–31 %.** The disagreement with the model's
structural CFR is real, is not resolved here, and remains the single number in this run most likely
to be wrong. It is also the reason the intervals are wide: **no serosurvey or other
non-surveillance measurement of true burden exists.**

---

## 6. Deliverable 5 — Late reporting (recent-week backfill)

### 6.1 The two-basis trap

- **(a) Report-date basis.** Right-truncation of a *completed* week is ~zero: a late case enters as
  a *new* case on its entry date and never revises the week it belongs to. That is a **counting
  convention**, not an absence of delay. This run's audit (§1.1) found the cumulative delta equal to
  the stated 24-hour count on five of six case transitions and five of six death transitions, with
  the one exception a *subtraction*.
- **(b) Occurrence basis** (symptom onset / date of death) — what the spec asks for. It **is**
  right-truncated. **No statement about data harmonisation or retrospective revision was published
  in this window** (full-text searches of WHO SitRep 23, DON622 and INSP N°163 for *harmonis*,
  *révision*, *rétrospectif*, *reclass*, *ajust* and *correction* return nothing), so the magnitude
  is carried over from the documented OCHA/ECDC harmonisation footnotes of previous weeks rather
  than re-measured.

The cohort is the cases (by onset) and deaths (by date of death) in the seven days ending
24 October **that will eventually be reported as confirmed** — never-reported cases are *not* in the
denominator, so this deliverable is pure delay.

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
  "cases":  {"mean": 7.2, "mean_log_sd": 0.12, "cv": 0.62, "cv_log_sd": 0.10,
             "tail_w": 0.065, "tail_w_sd": 0.03, "tail_mean": 25.0},
  "deaths": {"mean": 9.6, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
             "tail_w": 0.110, "tail_w_sd": 0.04, "tail_mean": 30.0},
}
```

**Cases speed up, 7.5 → 7.2 days, giving F(7) = 0.535.** The anchor is the real-time model's
published share of eventual reports arriving within seven days of onset, **0.527–0.542 at 30 % CrI**
and 0.501–0.567 at 90 % — and **its data cut advanced to 20 October this week**, so unlike last run
that band is fresh information rather than a repeat. Last run deliberately placed F(7) just *below*
the 30 % band on deteriorating field indicators; those indicators reversed (§1.6), so F(7) is moved
back **inside** the 30 % band. The tail weight is trimmed 0.07 → 0.065 on the same evidence.

**Deaths speed up too, 9.8 → 9.6 days, with the tail weight held at 0.110.** The driver is the one
national weekly series on this channel: **safe-burial completion rising from ~81 % to 95 %**. The
speed-up is held to 0.2 days, and the tail is *not* trimmed, because the specific mechanism that
makes deaths slower than cases got worse where the deaths are: Nord-Kivu deferred **50** burials in
one day against 40 a week earlier, and Ituri failed 22 of 78 outright. **There is no corresponding
queue anywhere in the case channel**, which is why deaths stay 2.4 days slower.

Resulting profiles: **cases F(7) = 0.535, F(14) = 0.884, F(21) = 0.961, F(28) = 0.976**; **deaths
F(7) = 0.404, F(14) = 0.745, F(21) = 0.886, F(28) = 0.916** — consistent with the model's own
`ONSET_REPORT_MAX_DELAY = 28`.

`mean_log_sd` for cases is held at 0.12: it spans a mean case delay of 5.9–8.8 days at 90 %, i.e. an
F(7) of roughly 0.44–0.64, about **four times wider** than the model's own 90 % CrI on that quantity
(0.501–0.567). That is deliberate — a posterior credible interval conditional on one model's
structure understates the uncertainty a forecaster faces.

### 6.3 Signals that could not be assessed

- **No line-list with onset dates is published**, so the delay distribution is never observed
  directly; it is anchored on one model's posterior and adjusted on process indicators.
- **No current laboratory backlog figure exists in any source.** WHO and INSP publish capacity and
  daily throughput but no queue length; the most recent backlog statement anywhere (NPR, 11 June
  2026) said the backlog had disappeared.
- **No national safe-burial *coverage* percentage exists** — WHO publishes a completion rate against
  requests, which is a different denominator.
- **The split between refusal (permanent loss, §5) and deferral (recoverable delay, here)** is made
  from the daily burial tables' own wording, which is not always explicit.
- **No death-specific delay distribution is published anywhere**; the 2.4-day offset and the tail
  weight are this run's judgment on the observed queue, not a fitted quantity.

### 6.4 The published values

| metric | u0 | late +1 | late +2 | late +3 | late +4 | still +1 | still +2 | still +3 | still +4 |
|---|---|---|---|---|---|---|---|---|---|
| cases | 0.775 | 0.526 | 0.179 | 0.037 | 0.010 | 0.246 | 0.067 | 0.030 | 0.020 |
| deaths | 0.829 | 0.418 | 0.228 | 0.090 | 0.035 | 0.406 | 0.175 | 0.085 | 0.051 |

(medians; the full 19 quantiles are in the CSV)

---

## 7. Cross-deliverable reconciliation

### 7.1 Numbers ↔ Turning points

**Same distribution, read twice.** The regime probabilities are produced by classifying each of the
**same 200,000 simulated paths** that produced the Numbers quantiles and summing path weights
(§3.2). The median path is never classified on its own. §3.4 recovers three of the published
probabilities **to within 0.01 from the published Numbers quantiles alone**, by reading off the
classification boundaries: cases +1 `peak_decline` 0.308 against a published 0.31, cases +1
`reacceleration` 0.240 against 0.24, and deaths +1 below-257 mass 0.41 against a published
0.38 + 0.03. The two deliverables are not merely consistent; one is a measurable function of the
other.

### 7.2 Numbers ↔ Underreporting

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through
*changes* in reporting over the window. **This run assumes a one-off case-ascertainment improvement
(in the mean, as `SHADE_SURVEILLANCE = 1.015`) and stable ascertainment thereafter**, plus a small
continuing improvement on the death side (carried in `RATIO_0`, not as a separate term).

**The reported death-to-case relationship is consistent with the two metrics' different
ascertainment.** The forecast paths produce a weekly reported death/case ratio of **0.530, 0.530,
0.529, 0.532** at +1..+4 and a cumulative reported CFR rising **48.58 % → 48.80 % → 48.99 % →
49.18 % → 49.34 %** — a continuation of the observed 48.2 % → 48.6 % move, at about a quarter of its
weekly speed.

Combining with §5, with `p_deaths / p_cases = 0.660 / 0.395 = 1.671`:

```
cumulative:  true CFR = 29.1 %  →  reported ratio 29.1 % × 1.671 = 0.486   (observed cumulative 48.6 %)
marginal:    reported weekly ratio 0.527  →  true CFR = 0.527 / 1.671 = 31.5 %
```

**The two are deliberately different, and the difference is the substantive claim.** The cumulative
reported ratio (48.6 %) and the forecast weekly ratio (52.7 %) are not the same quantity: the
epidemic's death stream is currently running ahead of its historical average. A marginal true CFR of
**31.5 %** against a cumulative **29.1 %** is exactly what a mix shift toward Nord-Kivu — cumulative
reported CFR 56.1 %, 42 % of new cases, suspect beds 97.9 % full, 147 patients outside a treatment
centre — produces. Both figures sit inside the 25–31 % band from the adjusted 2007 Uganda
re-estimate, with the marginal at its top edge. **If the marginal CFR is instead reverting rather
than rising, the deaths forecast is too high and the death turning-point probabilities are too
weighted to `peak_decline`; that is the single coupled failure mode of this run.**

### 7.3 Late reporting ↔ Underreporting

**The two partition missing reports**: underreporting covers reports that never arrive, late
reporting the delay among reports that do. The spec's check is the implied share of the cohort's
**true** cases reported by `+k`, `reporting_rate × (1 − still_unreported_+k)`, assuming the cohort's
ascertainment matches the nowcast:

| metric | +1 | +2 | +3 | +4 | ceiling (reporting_rate) |
|---|---|---|---|---|---|
| cases | 0.298 | 0.369 | 0.383 | **0.387** | 0.395 |
| deaths | 0.392 | 0.544 | 0.604 | **0.626** | 0.660 |

Both rise monotonically and both approach the ceiling from below without reaching it, which is the
required behaviour: after four weeks **98.0 % of the cases that will ever be reported have been
reported** (`1 − 0.020`), so the share of *true* cases reported converges on 0.395. The levels are
plausible: **of 100 true cases with onset in the week ending 24 October, about 30 are in the counts a
week later, 39 after four weeks, and 61 are never reported at all.**

Deaths converge more slowly (0.626 of a 0.660 ceiling at +4, i.e. 94.9 % of eventual reports in)
because the burial queue is real and documented. The identities hold on the medians to within
**0.003** (cases: Σ late 0.752 + still+4 0.020 = 0.772 against u0 = 0.775) and **0.007** (deaths:
0.771 + 0.051 = 0.822 against 0.829) — the expected small gap from taking quantiles of quantities
that are exactly additive only scenario by scenario.

### 7.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers**,
and the two are consistent because of the counting convention in §6.1: in the report-date series a
late case enters as a *new* case on its entry date and never revises the week it belongs to. **A
completed reported week is final on that basis, so no truncation correction is applied to Numbers.**

The backlog arrival is consistent between the two in the stationary sense that matters: in a flat
epidemic the number of reports *arriving* in a week equals the eventual cohort size of that week,
even though the individuals differ — inflow equals outflow. The anchor week's 509 reported cases
therefore stand for an onset cohort of about the same size, of which only ~22 % has been reported by
the week's end and ~53 % more arrives during the following week.

**Reading the recent dip in light of the late-reporting estimate.** The anchor week contains the
series' sharpest swing of the month: **51 confirmed on Thursday 22 October and 88 on Saturday
24 October**, on 545 and 512 samples. On a pure transmission reading that would be implausible; on
the delay reading it is routine — a referral pipeline that moves fewer than two-thirds of
investigated suspects on the day, feeding a laboratory network with nine times the capacity it uses,
produces exactly that sawtooth. **The speeding-up of the case profile adopted here (7.5 → 7.2 days)
mechanically *steepens* the reported series relative to the true one**, because more of each week's
onsets now arrive within their own week — which is a second, independent reason not to read the
anchor week's 509 as a pure transmission increase, and part of why the central path is flat rather
than rising.

### 7.5 Spillover ↔ the rest

Same anchor, same hotspot read, and a **mechanical** link rather than a narrative one: each
neighbour's weekly importation hazard is `H_i · (C_k/C_0)^0.80` evaluated on the **same simulated
case paths** as Numbers and Turning points (§4.3). Three consequences:

- The **near-flat** central path of §2 barely decays any neighbour's hazard, which is why the
  cumulative probabilities rise close to linearly (Uganda 0.045 → 0.089 → 0.131 → 0.172).
- The `reacceleration` paths of §3 — 0.19–0.24 on cases — are the paths on which every neighbour's
  hazard is highest, so the spillover numbers already contain the turning-point uncertainty.
- `ANY_NEIGHBOUR` is the **path fraction** with ≥1 event, so the positive dependence induced by that
  shared driver is built in rather than assumed away. At +4: `max = 0.172`, `ANY = 0.384`,
  `Σ = 0.468` for importation — comfortably inside the bounds and visibly below the independence
  product.

The elasticity is **lowered** to 0.80 precisely because the DRC trajectory *near each border*
diverged from the national one this week (§4.3). Per border: **Uganda** gets Nord-Kivu at 42 % of
national cases with the whole Kasindi corridor lit and Aru waking up; **CAR** gets a three-case
province with no treatment centre and an absconded patient; **South Sudan** gets a Haut-Uélé whose
28 cases are all interior and a Dungu that is 21 days silent; **Republic of the Congo** gets a
Tshopo that fell from 14 to 4; **Rwanda** gets a Goma at zero and 21 days silent, which is why it is
only nudged while Nord-Kivu as a whole is the engine; **Burundi** gets Sud-Kivu's dormancy since
29 May; **Tanzania, Zambia and Angola** get only the long-distance channel, now including
Entebbe→Abuja→Geneva.

---

## 8. Register: what changed, and what was scored

### 8.1 Scoring the 2026-10-20 run

That run forecast the Monday–Sunday week 19–25 October, whose Sunday is unpublished, so it **cannot
be scored exactly at the cutoff**. Both bounds are given:

| | forecast (+1, week to 25 Oct) | observed | ratio |
|---|---|---|---|
| new confirmed cases, Mon–Sat only | — | **412** | — |
| new confirmed cases, full week at the two most recent Sunday factors (1.2347, 1.2494) | median **472** (50 % band 410–543) | **509–515** | **1.08–1.09** |
| new confirmed deaths, Mon–Sat only | — | **239** | — |
| new confirmed deaths, full week at the two most recent Sunday factors | median **229** (50 % band 204–256) | **293–296** | **1.28–1.29** |
| cumulative cases @ 25 Oct | median **10,024** | ≥ 9,964, ~10,020–10,060 | ~1.00 |
| cumulative deaths @ 25 Oct | median **4,831** | ≥ 4,841, ~4,890–4,900 | ~1.013 |

**The cumulative case call was almost exactly right; the deaths call was low on every basis, and
already low against the observed six days alone (4,841 > 4,831 with a day still to come).** That is
the clearest miss of the run and it is the direct reason `RATIO_0` moves 0.478 → 0.527 and `G_NOW`
for deaths moves −0.006 → +0.038.

**Turning points, scored.** That run put `peak_decline` at 0.32 on cases and 0.15 on deaths at +1,
with `continued_trend` 0.48 / 0.56. On any Sunday factor the realised case week is near the top of
its `continued_trend` band and the realised death week is **above** its `reacceleration` boundary —
so the death regime call was wrong, in the direction the Numbers miss predicts.

**Spillover, scored:** zero neighbour importations in the week, against `ANY_NEIGHBOUR` = 0.099 at
+1. Consistent. But **two non-neighbour importations occurred** (Nigeria 20 Oct, Switzerland 26 Oct
by evacuation), which the deliverable does not score and which the hazard structure did not
anticipate: the Nigerian case's route was Uganda→Nigeria, not DRC→Nigeria.

### 8.2 What changed in this run, and why

| change | from | to | driver |
|---|---|---|---|
| week convention | Mon–Sun | **Sun–Sat** | the Sunday report is unpublished; two imputations have failed |
| anchor | Sunday | **Saturday 24 Oct**, fully observed | as above |
| anchor week | 486 / 221 | **509 / 280** | the new convention and a real rise |
| candidate set | six | **seven** (WHO 21-day added) | WHO's 21-day comparison flipped to +10.4 % |
| 8-week trend weight | 0.25 | **0.18** | WHO's own data now contradict it |
| `+1` central cases | ×0.975 | **×0.9945** | the above, plus the last four +1 ratios all above 1 |
| `G_LONG` | −0.030 | **−0.015** | 4- and 6-week slopes positive; R_T crossed one |
| `G_NOW` cases | +0.007 | **+0.0103** | computed from the new series |
| `G_NOW` deaths | −0.006 | **+0.0379** | the 24 % death rise |
| `TREND_BAND` | 0.080 | **0.059** | the case windows now agree (2 sd 0.1036 → 0.0568) |
| `RATIO_0` | 0.478 | **0.527** | the anchor week's 0.550 and the Nord-Kivu mix shift |
| `RATIO_SD` / `RATIO_WEEK_SD` | 0.058 | **0.065** | largest single-week ratio move of the series |
| `EXPOSURE_ELASTICITY` | 0.90 | **0.80** | border zones growing faster than the national total |
| Uganda hazard | 0.0355 | **0.0460** | WHO: the Nigerian case did not travel to DRC |
| CAR hazard | 0.0165 | **0.0205** | Wapinda at 3 cases, no ETC, a patient absconded 26 Oct |
| South Sudan hazard | 0.0205 | **0.0190** | Dungu 21 days silent; readiness 65 % → 72.5 % |
| `LOCAL_GIVEN_IMPORT` | — | **−0.01 except Uganda +0.02** | Nigeria: 13 days, 53 contacts, no secondary case |
| case reporting rate | 0.380 | **0.395** | contact follow-up, referral and IPC rings all up |
| death reporting rate | 0.650 | **0.660** | burial completion 81 % → 95 % |
| case delay mean | 7.5 d | **7.2 d** | referral and investigation improved |
| death delay mean | 9.8 d | **9.6 d** | burial completion, against 50 deferrals |
| published-model weight | 0.07 | **0.05** | already 45 % high four days into its own week |

### 8.3 Corrections to earlier runs in this series

- **A real bug is fixed in `reasoning/code/validate_2026_10_20.py`:** it imported `run_2026_10_13`,
  so it was validating the **2026-10-13** CSVs while reporting a pass for the 2026-10-20 run. The
  import is corrected to `run_2026_10_20` and the 2026-10-20 outputs **do pass** on re-running it —
  the published conclusion was right, the check behind it was not. `validate_2026_09_29.py`,
  `validate_2026_10_06.py` and `validate_2026_10_13.py` import their own runs correctly.
- **The thirteenth calibration entry is bracketed as provisional**, because the week it scores ends
  on a reporting date that does not exist yet. It will be resolved whenever N°164 is published.
- The 2026-10-20 run's note that *"if an imputation is needed again, the day-of-week ratio should
  carry a wider spread than its five-week sample standard deviation suggests"* is superseded by a
  stronger conclusion: **do not impute the anchor at all; move the anchor.**

### 8.4 The pharmaceutical check

No licensed Bundibugyo vaccine or therapeutic exists. In the window: **TUMAINI**, the pivotal
Phase 2/3 adaptive platform trial (INRB and University of Antwerp, CEPI-supported, ring vaccination
of high-risk contacts, ClinicalTrials.gov NCT07842107), **enrolled its first participant in Bunia on
23 October** — confirmed in DON622 and in INSP N°163. Its first candidate is Ervebo, with Oxford
**ChAdOx1** and **Moderna mRNA** BDBV-specific candidates expected to join later. (Secondary
reporting gives contradictory enrolment targets of 3,620 and 20,000; neither is used here.)
**PARTNERS** has 520 participants across five treatment centres; **EBO-PEP** 307 (230 randomised
obeldesivir/placebo, 77 compassionate remdesivir); **MBOTE** recruits at four centres; **BRAVO**
continues in Ituri. Cumulative vaccination is **8,497 people across 15 health zones in five
provinces** (WHO, to 19 Oct) — up from ~1,582 three weeks ago but still against ~500 confirmed cases
a week — and **Ituri's vaccination was temporarily suspended pending stock replenishment** while
**Haut-Uélé's is at a standstill** because the Isiro cold-chain generator has failed. **None of this
enters the four-week forecast**: no product has demonstrated efficacy against BDBV, and SAGE's
19 August conclusion stands.

---

## 9. Self-check

Run `python3 reasoning/code/validate_2026_10_27.py` — it exits non-zero on any violation and prints
`All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160 rows)`.

| check | result |
|---|---|
| **Numbers** 16 rows, header exact | pass |
| interval ordering `lo90 ≤ … ≤ hi90` on every row of every CSV | pass |
| non-negative integers throughout Numbers | pass |
| cumulative ≥ anchor (9,964 / 4,841) at every quantile and horizon | pass |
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
| identities hold exactly per scenario, approximately on medians (≤0.007) | §7.3 |
| header matches the spec exactly in all five files | pass |
| shared-frame columns identical across all five CSVs | pass |
| every current-outbreak figure cited with URL and publication date | §1, §11 |

---

## 10. Summary

The anchor is **9,964 confirmed cases and 4,841 confirmed deaths at Saturday 24 October 2026**, read
whole from INSP SitRep N°163 with **no day imputed** — achieved by moving the anchor to Saturday and
the week convention to Sunday–Saturday, which is INSP's own epi-week convention and which its SE41
bulletin validates to one case, rather than imputing the unpublished Sunday report for a third time
after two imputations that both understated the week. The anchor week is **509 confirmed cases and
280 confirmed deaths**, the largest on both metrics since 12 September, and the death rise of
**24.4 %** is not a swab-backlog artefact: both death channels rose and the community share fell.
WHO has reversed its own language — *"renewed intensification of transmission"* — and its 21-day
comparison has flipped from −18.4 % to **+10.4 % on cases and +7.5 % on deaths**, while the
independent real-time model's **R_T has crossed one to 1.08**; so the central forecast is
**essentially flat at 506 new confirmed cases and 267 deaths in the week ending 31 October**,
decaying only to 489/260 by 21 November, and the turning-point probabilities — read off the same
200,000 paths and recoverable to 0.01 from the published Numbers quantiles — put `continued_trend` at
0.45–0.51 on cases with `peak_decline` (0.30–0.31) a little ahead of `reacceleration` (0.19–0.24),
while **deaths lean hard to `peak_decline` (0.38–0.41)** because a 4 % pullback from a two-sd-high
death week *is* a change against a +3.8 %/week regime. Spillover rises on two specific facts rather
than on the national trend: **WHO's finding that Nigeria's index case, confirmed 20 October,
did not travel to DRC** — which if correct puts an undetected chain in Uganda and lifts Uganda's
hazard 30 % to `P(import by +4) = 0.172` — and **a confirmed patient absconding on 26 October from a
Nord-Ubangi hospital in a province with no treatment centre**, which lifts CAR past South Sudan to
second; `ANY_NEIGHBOUR` importation runs 0.113 → 0.384 across the four weeks. Both ascertainment
deliverables improve for the first time together: the case reporting rate rises to **0.395** as
Ituri's contact follow-up goes 69.9 % → 92.2 % and INSP's suspect-transfer ratio 49.6 % → 63.2 %, the
death rate to **0.660** as national safe-burial completion reaches 95 %, and both delay profiles
speed up — leaving **77.5 % of the anchor-week case cohort and 82.9 % of the death cohort still
unreported at the anchor**.

**The five are mutually coherent.** Numbers and turning points are the same 200,000 paths read
twice, and §3.4 recovers three published regime probabilities to within 0.01 from the published
Numbers quantiles alone. Spillover is driven by those same paths through a stated elasticity, so the
`reacceleration` mass and the importation hazards move together and `ANY_NEIGHBOUR` carries the
induced positive dependence rather than assuming independence. Underreporting and late reporting
partition the missing reports exactly, and their product — the share of the true cohort reported by
`+k` — rises monotonically to 0.387 of a 0.395 ceiling on cases and 0.626 of 0.660 on deaths. Numbers
and underreporting close arithmetically on **two** CFRs rather than one, and the gap is the
substantive claim: reporting rates of 0.395 and 0.660 give a *cumulative* implied true CFR of 29.1 %
matching the observed cumulative reported ratio of 48.6 %, and a *marginal* implied true CFR of
31.5 % matching the forecast weekly reported ratio of 0.527 — the difference being the mix shift
toward Nord-Kivu, whose cumulative CFR is 56.1 % and which now supplies 42 % of new cases.

**The five paths:**

- `forecasts/all/numbers/2026-10-27_full.csv` — 16 rows
- `forecasts/all/turning_points/2026-10-27_full.csv` — 40 rows
- `forecasts/all/spread/2026-10-27_full.csv` — 80 rows
- `forecasts/all/underreporting/2026-10-27_full.csv` — 6 rows
- `forecasts/all/future_underreporting/2026-10-27_full.csv` — 18 rows

**Anchor:** 2026-10-24, DRC, 9,964 confirmed cases / 4,841 confirmed deaths.
**Neighbour set:** Uganda, Central African Republic, South Sudan, Rwanda, Burundi, Republic of the
Congo, Tanzania, Zambia, Angola, plus `ANY_NEIGHBOUR`.

---

## 11. Source index

**Primary — DRC national (INSP, `insp.cd`)**

| document | reporting date | uploaded | URL |
|---|---|---|---|
| SitRep N°157 | 18 Oct 2026 | 19 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_157_18_10_2026.pdf |
| SitRep N°158 | 19 Oct 2026 | 21 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_158_19_10_2026.pdf |
| SitRep N°159 | 20 Oct 2026 | 21 Oct | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_159_20_10_2026.pdf |
| SitRep N°160 | 21 Oct 2026 | 24 Oct | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_160_21_10_2026.pdf |
| SitRep N°161 | 22 Oct 2026 | 24 Oct | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_161_22_10_2026.pdf |
| SitRep N°162 *(filename says 163)* | 23 Oct 2026 | 25 Oct | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_163_23_10_2026.pdf |
| **SitRep N°163 (the anchor)** | **24 Oct 2026** | 26 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_163_24_10_2026.pdf |
| SitRep N°156 (w/e 17 Oct boundary) | 17 Oct 2026 | 19 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_156_17_10_2026.pdf |
| SitRep N°149 (w/e 10 Oct boundary) | 10 Oct 2026 | 11 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf |
| SitRep N°135 (w/e 26 Sep boundary) | 26 Sep 2026 | 28 Sep | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf |
| SitRep N°128 (w/e 19 Sep boundary) | 19 Sep 2026 | 21 Sep | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf |
| SitRep N°121 (w/e 12 Sep boundary) | 12 Sep 2026 | 14 Sep | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf |
| SitRep N°114 (w/e 5 Sep boundary) | 5 Sep 2026 | 7 Sep | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_114_05_09_2026.pdf |
| SitRep N°107 (w/e 29 Aug boundary) | 29 Aug 2026 | 31 Aug | https://insp.cd/wp-content/uploads/2026/08/SitRep_MVEBDB_107_29_08_2026.pdf |
| **Weekly profile SE41** (11–17 Oct; Rt by zone) | wk 11–17 Oct | 24 Oct | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE41_2026.pdf |
| Weekly profile SE40 (4–10 Oct; 434 / 222) | wk 4–10 Oct | 19 Oct | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE40_2026.pdf |
| SitRep index | — | — | https://insp.cd/sitrep/ |

**WHO / Africa CDC / ECDC / US CDC / UN**

| document | published | URL |
|---|---|---|
| **WHO Weekly External Situation Report 23** (data to 19 Oct) | ~21 Oct 2026 | https://iris.who.int/server/api/core/bitstreams/b1d5141b-f884-4fef-ac8a-151afe71259d/content |
| WHO AFRO landing page for the above | 19 Oct 2026 | https://afro.who.int/countries/nigeria/publication/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-uganda-weekly-external-situation |
| **WHO Disease Outbreak News DON622** (data to 20 Oct) | 23 Oct 2026 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622 |
| WHO Disease Outbreak News DON619 | 8 Oct 2026 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619 |
| WHO AFRO Weekly Bulletin, week 41 (latest published) | 11 Oct 2026 | https://afro.who.int/countries/zambia/publication/weekly-bulletin-outbreak-and-other-emergencies-week-41-05-11-october-2026 |
| WHO AFRO — South Sudan full-scale SIMEX, readiness 72.5 % | 26 Oct 2026 | https://afro.who.int/countries/south-sudan/news/south-sudan-conducts-full-scale-simulation-exercise-test-bundibugyo-virus-disease-bvd-readiness |
| WHO — second IHR Emergency Committee meeting report | 28 Aug 2026 | https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report |
| WHO AFRO — CAR preparedness and ERVEBO campaign | 10 Aug 2026 | https://www.afro.who.int/countries/central-african-republic/news/facing-risk-ebola-central-african-republic-strengthens-preparedness |
| ECDC — multi-country outbreak page (data to 24 Oct) | updated 26 Oct 2026 | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| ECDC — Threat Assessment Brief, importation to Kenya and Nigeria | 23 Oct 2026 | https://www.ecdc.europa.eu/en/publications-data/threat-assessment-brief-importation-ebola-disease-cases-caused-bundibugyo-virus |
| ECDC CDTR week 42 (last of the series) | 16 Oct 2026 | https://www.ecdc.europa.eu/en/publications-and-data/monitoring/weekly-threats-reports |
| **US CDC situation summary** (9,964 / 4,841 at 24 Oct) | updated 24 Oct 2026 | https://www.cdc.gov/ebola/situation-summary/index.html |
| US CDC — returning-traveller rules, boarding attestation from 3 Nov | updated 22 Oct 2026 | https://www.cdc.gov/ebola/situation-summary/returning-travelers.html |
| Africa CDC — Epidemic Intelligence Weekly Report (posted 21 Oct, internal issue date 11 Oct) | 21 Oct 2026 | https://africacdc.org/download/africa-cdc-epidemic-intelligence-weekly-report-october-2026/ |
| Africa CDC — four additional Kenyan cases | 17 Oct 2026 | https://africacdc.org/news-item/africa-cdc-reaffirms-support-to-kenya-following-confirmation-of-four-additional-ebola-cases/ |
| **IOM Multi-Country BVD SitRep No. 23** (12–18 Oct) | ~22 Oct 2026 | https://crisisresponse.iom.int/sites/g/files/tmzbdl1481/files/uploaded-files/Multi-Country-Ebola-Bundibugyo-Outbreak-Sit-Rep-22-12th-18th-October-2026.pdf |
| IOM publications index (No. 24 not published) | — | https://crisisresponse.iom.int/iom-publications |
| UNICEF — ~1,900 children orphaned or separated | 6 Oct 2026 | https://www.unicef.org/drcongo |

**Press and NGO (19–27 October)**

| item | published | URL |
|---|---|---|
| Al Jazeera — Uganda orders 21-day quarantine for returnees from DRC | 25 Oct 2026 | https://www.aljazeera.com/news/2026/10/25/uganda-orders-21-day-ebola-quarantine-for-citizens-returning-from-dr-congo |
| Monitor (UG) — the full text of the 25 October measures | 25 Oct 2026 | https://www.monitor.co.ug/uganda/news/national/uganda-imposes-mandatory-21-day-drc-quarantine-as-regional-ebola-threat-expands-5645034 |
| **actualite.cd — confirmed patient absconds from HGR Wapinda, Nord-Ubangi** | 26 Oct 2026 | https://actualite.cd/2026/10/26/nord-ubangi-un-patient-confirme-debola-sevade-wapinda |
| US News / Reuters — Africa CDC to probe the origin of the Nigeria case | 26 Oct 2026 | https://www.usnews.com/news/world/articles/2026-10-26/ebola-scientists-to-probe-nigeria-case-origin-africa-cdc-says |
| Semafor — Africa CDC DG: the threat was underestimated | 23 Oct 2026 | https://www.semafor.com/article/10/23/2026/ebola-threat-was-underestimated-africa-cdc-chief-says |
| CAJ News — WHO Regional Director at Beach Ngobila; PDX platform | 21 Oct 2026 | https://cajnewsafrica.com/2026/10/21/who-taps-technology-to-combat-ebola-in-the-congo/ |
| The Chanzo — Tanzania Travel Advisory No. 18 | 18 Oct 2026 | https://thechanzo.com/2026/10/19/tanzania-widens-ebola-screening-to-all-arrivals-as-kenyas-cases-hit-seven |
| Reporter.cd — Nord-Kivu bans entry from Ituri for 7 days | 19 Oct 2026 | https://www.reporter.cd/nord-kivu-lentree-des-voyageurs-en-provenance-de-lituri-interdite-pendant-7-jours-pour-freiner-ebola/ |
| MSF — "The outbreak is not shrinking — it is moving" | ~15 Oct 2026 | https://www.doctorswithoutborders.org/latest/ebola-disease-outbreak-2026-how-msf-responding |

**Models**

| item | published | URL |
|---|---|---|
| **epiforecasts BVDOutbreakSize, build `results-3151`** (commit `7704956`, data cut 20 Oct) | 23 Oct 2026 | https://github.com/epiforecasts/BVDOutbreakSize/releases/tag/results-3151 |
| epiforecasts BVDOutbreakSize, rendered dev report | 23 Oct 2026 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary |
| epiforecasts BVDOutbreakSize repository | — | https://github.com/epiforecasts/BVDOutbreakSize |
| Chamla et al., *Lancet Infect Dis* — cross-border importation ensemble | 25 Jun 2026 | https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext |
| Fanelli et al., medRxiv v2 — multi-layer mobility and preparedness | 4 Sep 2026 | https://www.medrxiv.org/content/10.64898/2026.07.21.26358330v2.full.pdf |
| ClinicalTrials.gov NCT07842107 — TUMAINI | — | https://clinicaltrials.gov/study/NCT07842107 |
