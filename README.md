# Prospective evaluation of outbreak forecasting with large language models during the 2026 Bundibugyo epidemic

This repository contains the forecasts generated using Claude in the *Do-it-all* configuration. For more details, see 
the corresponding publication. 

**Forecasts and estimates contained in this repository are experimental and not designed to inform outbreak response. They should be treated with caution**


## Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-12-29):** reasoning in
  [`reasoning/2026-12-29_all-forecast-full.md`](reasoning/2026-12-29_all-forecast-full.md), code in
  `reasoning/code/`. Like the fourteen runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_12_29.py        # build the five CSVs
  python3 reasoning/code/validate_2026_12_29.py   # re-check every constraint
  ```

  Anchor **Saturday 26 December 2026: 14,082 confirmed cases / 7,114 confirmed deaths** (INSP SitRep
  N°226, data of 26 December, published 27 December). The anchor week is **445 cases / 271 deaths**
  — **but 34 of those cases and 18 of those deaths never passed through any 24-hour column.**

  **The defining fact of this week is a restatement, and for the first time it is DECLARED IN
  PROSE.** N°226's *faits saillants* read *"Les données des zones de santé de Kayna et d'Alimbongo
  ont été harmonisées"*, and those two Nord-Kivu zones jump 3/2 → 20/7 and 6/4 → 22/13 on a day whose
  24-hour columns both read zero; the remainder is +4 silent Ituri deaths in N°224 and +1 silent
  Bunia case in N°226. **So the week as reported is 445/271 and the week as incidence is 411/253,
  against 427/245 before.** The reported series is up 4.2 %; the incident series is down 3.5 %.
  Almost every decision in this run follows from how that is handled: candidates are built on the
  **incidence** series, shaded, given back a **priced expected restatement** (`RESTATE_EVENT_P` =
  0.25, the mirror of last run's `STRIKE_CATCHUP`), and converted back with a **constant,
  non-compounding** multiplier. The +1 median lands at **411 cases / 249 deaths** — −7.6 % on the
  reported anchor and +0.0 % on the incident one, i.e. **58.9 a day against the 59 that SitRep N°227
  actually printed for 27 December**.

  **The strike did not end — it restarted, larger.** The Nord-Kivu point-of-control stoppage is last
  named in N°221; October–November arrears *were* paid and completeness recovered 60.9 % → 87.0 %.
  Then on **Friday 25 December the Beni surveillance agents stopped work again over six to seven
  months of arrears and the posts at Mavivi, Oicha and Katsana are physically abandoned** (Radio
  Okapi, 28 December); Nord-Kivu's contact follow-up fell **77.4 % → 65.4 % in one day**; 300+
  workers are out in Nizi. The suppression is now *in front of* the forecast, so there is **no
  `STRIKE_CATCHUP`** and `SHADE_SURVEILLANCE` deepens 0.968 → 0.962.

  **The previous run was the best this series has produced** — +1 cases at the **55th percentile**
  of its own distribution, +1 cumulative cases off by **eleven in 14,082** — **but the nine
  candidates rank almost exactly oppositely on the two bases** (level-reversion wins on reported,
  short-trend on incidence), so four weights move by one point each and no more.

  **Christmas is answered by observation, not assumption.** All seven SitReps published straight
  through Christmas Day; 25 December printed 55 cases and 26 December 47 against an incident week
  mean of 58.7. The holiday tilt is cut 0.990 → 0.997 and the **spread widened instead** (0.045 at
  +1) to carry the lumpy restatement hazard and a publication cadence now one to two days behind.

  **The two R_t consensuses diverged again.** epiforecasts' `results-3635` (cut 18 Dec) reads
  **R_T ≈ 0.92–0.94, P(R_t>1) ≈ 0.35–0.40** — a sixth consecutive fall, with its own summary *"0 of
  8 provinces are more likely than not to be growing"* — against the hub's thirteen teams at a median
  **R_t of 1.0023**. Last run the three descriptions spanned 1.1 points of weekly growth; they now
  span 4.3. `G_LONG` moves **one tick**, −0.012 → −0.013.

  **Both reporting rates are held for the first time in this series** (cases 0.385, deaths 0.510),
  bands widened on the side the evidence moved. The four ascertainment indicators split **two–two**,
  and a new independent bracket arrived from below: the **US CDC's forecasting centre finds 76 % of
  accepted trajectories had detection of 20–40 %**, and Africa CDC said 30–40 %.

  **Deliverable 5's mix adjustment does more work than ever.** Nord-Kivu is **70 % of the cohort**
  (0.700 from the hub's lag-1 vintage, 0.696 from INSP's incident week) and backfills far more slowly
  than Ituri at both ends, so wk+0 moves 0.2307 → **0.2496** while the share still missing after four
  weeks rises 1.9 % → 2.8 %. The crowd cross-check, which agreed to a quarter of a point last run,
  **now differs by 0.034–0.039**, and that is disclosed and priced rather than split.

  Previous runs: [`reasoning/2026-12-22_all-forecast-full.md`](reasoning/2026-12-22_all-forecast-full.md)
  (`run_2026_12_22.py`),
  [`reasoning/2026-12-15_all-forecast-full.md`](reasoning/2026-12-15_all-forecast-full.md)
  (`run_2026_12_15.py`), [`reasoning/2026-12-08_all-forecast-full.md`](reasoning/2026-12-08_all-forecast-full.md)
  (`run_2026_12_08.py`), [`reasoning/2026-12-01_all-forecast-full.md`](reasoning/2026-12-01_all-forecast-full.md)
  (`run_2026_12_01.py`), [`reasoning/2026-11-24_all-forecast-full.md`](reasoning/2026-11-24_all-forecast-full.md)
  (`run_2026_11_24.py`), [`reasoning/2026-11-17_all-forecast-full.md`](reasoning/2026-11-17_all-forecast-full.md)
  (`run_2026_11_17.py`), [`reasoning/2026-11-10_all-forecast-full.md`](reasoning/2026-11-10_all-forecast-full.md)
  (`run_2026_11_10.py`), [`reasoning/2026-11-03_all-forecast-full.md`](reasoning/2026-11-03_all-forecast-full.md)
  (`run_2026_11_03.py`), [`reasoning/2026-10-27_all-forecast-full.md`](reasoning/2026-10-27_all-forecast-full.md)
  (`run_2026_10_27.py`), [`reasoning/2026-10-20_all-forecast-full.md`](reasoning/2026-10-20_all-forecast-full.md)
  (`run_2026_10_20.py`), [`reasoning/2026-10-13_all-forecast-full.md`](reasoning/2026-10-13_all-forecast-full.md)
  (`run_2026_10_13.py`), [`reasoning/2026-10-06_all-forecast-full.md`](reasoning/2026-10-06_all-forecast-full.md)
  (`run_2026_10_06.py`) and
  [`reasoning/2026-09-29_all-forecast-full.md`](reasoning/2026-09-29_all-forecast-full.md)
  (`run_2026_09_29.py`), each with a matching `validate_<date>.py`.
- **Generators:** `scripts/build_forecasts.py`, with each run's inputs and provenance in
  `scripts/runs/run_<YYYY_MM_DD>.py`
- **Validator:** `scripts/validate_forecasts.py` — checks every structural and coherence
  constraint across all runs, exits non-zero on any violation

```sh
python3 scripts/build_forecasts.py     # build the latest run
python3 scripts/validate_forecasts.py  # validate every run
```

Session transcripts for each run are kept under `transcripts/`.
