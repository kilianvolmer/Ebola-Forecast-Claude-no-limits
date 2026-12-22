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
- **Latest run (2026-12-22):** reasoning in
  [`reasoning/2026-12-22_all-forecast-full.md`](reasoning/2026-12-22_all-forecast-full.md), code in
  `reasoning/code/`. Like the thirteen runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_12_22.py        # build the five CSVs
  python3 reasoning/code/validate_2026_12_22.py   # re-check every constraint
  ```

  Anchor **Saturday 19 December 2026: 13,637 confirmed cases / 6,843 confirmed deaths** (INSP
  SitRep N°219, data of 19 December, published 20 December, uploaded 2026-12-21T13:07:51). The
  anchor week is **427 cases / 245 deaths**. Six of the seven daily transitions match their
  report's own stated 24h count and community/CTE split exactly; the seventh is **one higher on
  each, and the residual is located precisely** — Nord-Ubangi moved 10/1 → 11/2 between N°212 and
  N°213 with both 24h columns reading zero, and Tableau 2 puts it in **ZS Wapinda**: a silent
  restatement, not an error. The anchor is corroborated **exactly** by the US CDC page of
  21 December (five-country total 13,668/6,847 minus the non-DRC block 31/4), and two interior
  points of the chain are reproduced exactly by WHO DON636 (13,392/6,710 at 15 December) and the
  WHO news release of 20 December (13,566/6,800 at 18 December).

  **The anchor week contains a documented reporting shock, and this run prices it rather than
  narrating it.** A response-pillar strike in Nord-Kivu over more than three months of unpaid
  bonuses ran 15–17 December and was lifted on the evening of the 17th; a **seven-point-of-control
  strike at Beni, Oicha and Mabalako has run since 14 December and was still running at the
  anchor**, with Nord-Kivu point-of-control report completeness at 60.9 %. The daily case series is
  a clean V — 67, 68, [46, 53, 48], 73, 71 — contact follow-up fell 82.0 % → 73.5 % → 78.9 %, and
  WHO's own DON636 attributes Nord-Kivu's 66.0 % follow-up to "a strike by response workers". A new
  one-off, +1-only **`STRIKE_CATCHUP` of 1.030** is **derived** from the follow-up elasticity, not
  chosen; the competing day-shape estimate (11.5 %) is carried in the upper tail instead.

  **Every one of the previous run's nine candidates missed high**, by 2.6 % to 22.0 %, so
  `published` (epiforecasts) is cut 0.08 → 0.05 — its third consecutive and worst overshoot — while
  `level4` takes the largest raise, 0.14 → 0.16, because the strike makes level reversion more
  credible. The +1 median lands at **434 cases / 250 deaths**, a deliberate middle position between
  the ~410 a pure trend read gives and the ~470–500 a strike-suppression read gives.

  **Both independent R_t consensuses fell to one.** epiforecasts rebuilt (`results-3628`, data cut
  12 December): **R_T 0.9914 with P(R_t>1) = 0.4795**, from 1.0484 and 0.6005 a week ago — *below*
  one for the first time. The hub's five R_t submissions give a median of **1.0020** with a median
  P(R_t>1) of **0.517**, from 1.048 and 0.78. The tension earlier runs could not resolve — a
  reported series falling against an R_t consensus above one — has largely closed, **and it closed
  from the model side, not the data side.** `G_LONG` is held at −0.012 for a third run, now with
  three independent descriptions (−1.01 %/wk, −0.42 %/wk, +0.10 %/wk) agreeing around it.

  **The two metrics converged.** The death four-week window **crossed zero** (+3.99 %/wk →
  −0.49 %/wk) while the case windows steepened, so `G_NOW` goes −0.0075 → −0.0227 on cases and
  +0.0268 → +0.0055 on deaths. **Nord-Kivu now out-adds Ituri better than two to one** (287 vs 133)
  and took **all** of Nord-Kivu's growth through the twelve Kasindi-corridor zones for a second
  week — **67.2 % of the national week while the nation fell 5.5 %** — with **Mutwanga, the
  Mpondwe border zone, going +25 → +45 (+80 %)**. That is why Uganda's spillover hazard is the one
  of nine that rises.

  **Deliverable 5 moves from inference to measurement.** The hub's `target-data/time-series.csv`
  carries **twelve dated vintages**, supporting a proper **chain ladder** that projects to ultimate
  and makes the hand deflation of the previous five runs unnecessary — and it is **mix-adjusted**
  for Nord-Kivu's slower backfill (30.1 % vs 17.6 % complete at +1d) now that Nord-Kivu is two
  thirds of incidence. The blended wk+0 target of 0.2307 agrees with the fifteen-team crowd
  nowcast (108/473 = 0.2283) **to a quarter of a percentage point**.

  **Both reporting rates are cut** (cases 0.395 → 0.385, deaths 0.525 → 0.510), reversing last
  run's raise, because **all four ascertainment indicators moved back**: Nord-Kivu positivity
  6.7 % → 14.0 % on a larger sample, post-mortem share of cases 34.7 % → 37.0 %, community share of
  deaths 59.0 % → 64.8 %, follow-up 80.9 % → 76.1 %. Three corrections to this file's own past
  reasoning are recorded: epiforecasts' `death_ascertainment` is **prior-dominated** and is no
  longer used as evidence; the "1.2–1.5×" 2018–2020 underreporting prior **does not survive
  checking** (EWARS sensitivity 84.6 %, a Bayesian reconstruction with a fitted multiplier of
  1.00); and the hub **publishes no official ensemble**, so the figure used here is named as an
  equal-weight pooling of its fifteen submissions. The implied true CFR of **0.379** is now
  **bracketed from both sides** for the first time — above the BDBV-2007 adjusted CFR of 31.4 % and
  below epiforecasts' structural 51.2 %.

  Previous runs: [`reasoning/2026-12-15_all-forecast-full.md`](reasoning/2026-12-15_all-forecast-full.md)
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
