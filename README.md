# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-12-15):** reasoning in
  [`reasoning/2026-12-15_all-forecast-full.md`](reasoning/2026-12-15_all-forecast-full.md), code in
  `reasoning/code/`. Like the twelve runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_12_15.py        # build the five CSVs
  python3 reasoning/code/validate_2026_12_15.py   # re-check every constraint
  ```

  Anchor **Saturday 12 December 2026: 13,210 confirmed cases / 6,598 confirmed deaths** (INSP
  SitRep N°212, data of 12 December, published 13 December, uploaded 2026-12-13T21:12:04). The
  anchor week is **452 cases / 266 deaths**, every one of the seven daily transitions matching its
  report's own stated 24h count and community/CTE split, with no defect. The anchor is corroborated
  exactly by the US CDC page of 14 December: its 12 December headline of 13,241/6,602 **minus** the
  non-DRC rows (31 cases, 4 deaths) is 13,210/6,598.

  **The previous run's +1 was an exact hit** — 452 forecast against 452 observed, and a +1
  cumulative case median of **13,210 against an observed 13,210**. The 2026-11-17 run's **+4**
  median was 450 against 452. The +1 case record stands at **twenty pairs, geometric mean 0.9867,
  log-sd 0.1730**; the derived `RATIO_0` correction of last week closed a three-week systematic
  death miss in one step (+1 death ratios 1.000, 1.068, 1.140, **1.015**).

  **Cases rose 2.7 % and deaths fell 3.6 %**, so the record divergence of the previous run partly
  closed and the reported death-to-case ratio fell 0.627 → 0.589. **Nord-Kivu consolidated**:
  270 of 452 cases (59.7 %) and 170 of 266 deaths (63.9 %), **Beni alone 127 cases and 78 deaths**,
  and the twelve Kasindi-corridor zones took **all** of Nord-Kivu's growth at 38.6 cases/day against
  34.4. At the same time **nineteen health zones have passed 42 days with no confirmed case** and no
  new zone was touched for a third week — the epidemic is concentrating and shrinking its footprint
  at once.

  **`HOLIDAY_SHADE` is cut back hard, and the cut is a measurement.** The parameter was introduced
  last week at 0.950 on a two-observation estimate that a Sunday runs at 0.82 of a normal day; the
  third observation is **1.330** and the three-week mean is **0.989**, so there is no measurable
  Sunday effect on this series. It is re-phased to DRC's actual holiday calendar
  (25 Dec / 1 Jan / 4 Jan) at [1.000, 0.980, 0.980, 0.995] with the 3 % per-path spread kept,
  because no source anywhere states whether INSP will slow over the holidays. `TAU_DRIFT` goes
  0.160 → 0.150: over twenty scored +1 pairs the model is 22 % wider than the empirical spread,
  outside one standard error for the first time. `SHADE_SURVEILLANCE` is **held at 0.975** because
  the week it governed landed on the median.

  **Underreporting rises on both metrics for the first time in this series** (cases 0.385 → 0.395,
  deaths 0.515 → 0.525), on measured detection improvement: Nord-Kivu's new-sample positivity fell
  **19.4 % → 6.7 % on a rising sample count**, the post-mortem share of new cases fell 39.1 % →
  34.7 %, and Ituri swabbed 69 bodies on the anchor day for **one** positive.

  Three genuinely new primary inputs: the BDBV hub's **closed 2026-12-12 round with fifteen
  submitting teams** (against four or five in the open round the previous run had to use), whose
  onset-to-report conversion re-measured on the newest vintage **crossed one** (0.9846 → 1.0266);
  the hub's **published line-list delay data** (11,078 observations, median 5 days, p90 14),
  which replaces INSP's EpiDynamics panel in deliverable 5 now that the weekly CNC deck has stalled
  at SE47; and **WHO AFRO's own importation probability for South Sudan of 99 %**, the only WHO
  numeric country-level figure that exists. epiforecasts is **eleven days stale** (no build since
  `results-3622`, data cut 4 December) and its weight is cut 0.12 → 0.08.

  Previous runs: [`reasoning/2026-12-08_all-forecast-full.md`](reasoning/2026-12-08_all-forecast-full.md)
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
