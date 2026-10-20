# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-10-20):** reasoning in
  [`reasoning/2026-10-20_all-forecast-full.md`](reasoning/2026-10-20_all-forecast-full.md), code in
  `reasoning/code/`. Like the four runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_10_20.py        # build the five CSVs
  python3 reasoning/code/validate_2026_10_20.py   # re-check every constraint
  ```

  Anchor 2026-10-18: **9,552 confirmed cases / 4,602 confirmed deaths** (INSP SitRep N°157) — the
  first fully observed anchor in three runs, with **no day imputed**. Week 41 is **corrected** from
  the 2026-10-13 run's imputed 428/220 to the observed **463/233**: SitRep N°150 was published on
  14 October. Weeks 40–42 are 487, 463, 486 — flat — so the decline forecast last week did not
  happen.

  Previous runs: [`reasoning/2026-10-13_all-forecast-full.md`](reasoning/2026-10-13_all-forecast-full.md)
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
