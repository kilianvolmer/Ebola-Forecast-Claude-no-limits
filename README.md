# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-11-24):** reasoning in
  [`reasoning/2026-11-24_all-forecast-full.md`](reasoning/2026-11-24_all-forecast-full.md), code in
  `reasoning/code/`. Like the nine runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_11_24.py        # build the five CSVs
  python3 reasoning/code/validate_2026_11_24.py   # re-check every constraint
  ```

  **The week convention changed this run, and the source forced it.** SitRep **N°191, the
  Saturday 21 November report, does not exist** — the daily chain stops at N°190 (data of Friday
  20 November). insp.cd is live and still publishing, so the gap is real. Rather than accept a
  six-day anchor week, this run moves the whole grid to **Saturday→Friday weeks** and
  re-collects twelve weeks of history from individual Friday SitReps. Anchor 2026-11-20:
  **11,762 confirmed cases / 5,775 confirmed deaths** (SitRep N°190, published
  21 November), corroborated by UN News, US CDC and epiforecasts' `as_of` on 23 November. The
  anchor week is the fully observed seven days 14–20 November: **446 cases / 243 deaths**.
  Nothing is imputed in the anchor. The grid shift also aligns the run exactly with
  epiforecasts' newest build, which cuts at 20 November and forecasts weeks ending 27 November,
  4, 11 and 18 December.

  Three things define the run. **The week ended with a positivity collapse that may or may not be
  real** — 13.4 % over the first four days against **7.4 % over the last three at a higher daily
  sample volume**, with 43 and 39 cases on 19–20 November. **The geography inverted and harder**:
  Nord-Kivu overtook Ituri in weekly incidence for the first time (+195 against +170) and the
  Uganda-facing Kasindi corridor rebounded from 33.1 % to **48.7 %** of national cases, undoing
  last run's 19 % cut to Uganda in a single week. **And the reporting system is failing at four
  points at once** — a hardened *grève sèche* in Butembo, Katwa and Musienene since 16 November,
  a providers' strike at Tchomia, a Bas-Uélé dry strike that stopped a corpse being swabbed, and
  combat from 21 November that trapped an Ituri response team in a maternity ward for over
  24 hours and halted contact tracing there.

  All three case trend windows are negative for the first time (−6.25 %, −2.54 %, −0.67 %/wk), so
  the **+1 central path sits below the anchor week for the first time in the series** (438 cases,
  234 deaths). Deaths have not followed: the eight-week death slope is still positive.

  Two external inputs are genuinely new. The hub's eight dated `target-data` versions give a
  **directly observed backfill curve** — only ~24 % of an onset week is visible at week's end,
  ~71 % at +1, ~91 % at +2 — which shows last run's delay profile was too fast from +1 onward and
  materially slows this one. And the **Africa CDC Six-Month Report (20 November) finds that only
  11 % of confirmed cases arose from existing contact lists**, which trims the case reporting rate
  to 0.405. The death reporting rate is cut to 0.585, a fifth consecutive narrowing of the
  deaths/cases ratio (now 1.444), made to close the disclosed true-CFR incoherence — which
  narrows but still does not close.

  Two corrections to last run are recorded: the published model's R_T did **not** cross below one
  (the sequence across four cuts is 0.978 → 0.997 → 1.006/1.020 → 0.961, noise around the
  threshold), and the hub round described last week had eleven models with an ensemble median of
  440, not nine with 434. `plateau` prints a non-zero value (0.02) for the first time in three
  runs, in a single cell, and the reason is derived.

  Previous runs: [`reasoning/2026-11-17_all-forecast-full.md`](reasoning/2026-11-17_all-forecast-full.md)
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
