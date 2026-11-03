# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-11-03):** reasoning in
  [`reasoning/2026-11-03_all-forecast-full.md`](reasoning/2026-11-03_all-forecast-full.md), code in
  `reasoning/code/`. Like the six runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_11_03.py        # build the five CSVs
  python3 reasoning/code/validate_2026_11_03.py   # re-check every constraint
  ```

  Anchor 2026-10-31: **10,467 confirmed cases / 5,103 confirmed deaths** (INSP SitRep N°170,
  published 1 November), with **all seven days of the anchor week observed and nothing imputed**.
  The anchor week is **503 cases / 262 deaths** — cases flat for a second week (509 → 503) and
  deaths back from a spike (280 → 262). The previous run forecast 504 and 267, **its most accurate
  call of the series**.

  The week's substance is geographic and operational rather than in the total. **Nord-Kivu has
  caught Ituri** (228 against 233 new cases) with **Beni alone taking 117 cases and 70 deaths, up
  46 %**; the Beni–Butembo–Kasindi corridor toward Uganda carried 41 % of the national week;
  **Kisangani grew 26 %**; and Nord-Ubangi doubled by opening a **new health zone, Yakoma, on the
  Ubangi facing CAR**. Meanwhile the machinery producing the count degraded: laboratory throughput
  fell 12.6 % on printed reagent stock-outs at the Beni and Kisangani laboratories, a treatment
  centre was burned at Bafwasende, and a health-worker strike ran in two provinces. The central
  path is therefore flat with a slight downward tilt (496 cases / 256 deaths at +1), ascertainment
  is shaded **down**, and the case reporting delay is **slowed** against a published model whose
  data cut predates all of it.

  Two structural changes: the single eight-week trend candidate becomes the **three nested windows
  (4, 6, 8 weeks) that already define `G_NOW`**, because they now disagree by sign; and the WHO
  21-day candidate is **dropped**, because WHO published no new report in the window.

  Previous runs: [`reasoning/2026-10-27_all-forecast-full.md`](reasoning/2026-10-27_all-forecast-full.md)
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
