# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-10-27):** reasoning in
  [`reasoning/2026-10-27_all-forecast-full.md`](reasoning/2026-10-27_all-forecast-full.md), code in
  `reasoning/code/`. Like the five runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_10_27.py        # build the five CSVs
  python3 reasoning/code/validate_2026_10_27.py   # re-check every constraint
  ```

  **The week convention changes this run, from Monday–Sunday to Sunday–Saturday, and the anchor
  from Sunday to Saturday** — INSP's own epi-week convention — so that nothing has to be imputed:
  the Sunday 25 October report does not exist at the cutoff, and the two previous runs that met
  this situation imputed the missing Sunday and both understated the week.

  Anchor 2026-10-24: **9,964 confirmed cases / 4,841 confirmed deaths** (INSP SitRep N°163), with
  **no day imputed**. The anchor week is **509 cases / 280 deaths** — the largest on both metrics
  since 12 September, with deaths up **24.4 %**. WHO's Weekly External Situation Report 23 reports
  *"renewed intensification of transmission"* and its 21-day comparison flipped from −18.4 % to
  **+10.4 %**, while the epiforecasts model's R_T crossed one to **1.08**. The central path is
  therefore flat (506 cases / 267 deaths at +1) rather than declining.

  Previous runs: [`reasoning/2026-10-20_all-forecast-full.md`](reasoning/2026-10-20_all-forecast-full.md)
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
