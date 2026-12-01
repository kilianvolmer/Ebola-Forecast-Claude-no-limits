# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-12-01):** reasoning in
  [`reasoning/2026-12-01_all-forecast-full.md`](reasoning/2026-12-01_all-forecast-full.md), code in
  `reasoning/code/`. Like the ten runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_12_01.py        # build the five CSVs
  python3 reasoning/code/validate_2026_12_01.py   # re-check every constraint
  ```

  **SitRep N°191 exists after all, and the decline last run read was not there.** Last run could
  not find the Saturday 21 November report and moved the whole grid to Saturday→Friday weeks
  rather than accept a six-day anchor. N°191 was uploaded at **2026-11-24T23:01:52**, hours after
  that run was built, and N°192–N°199 followed. **The Sunday–Saturday grid is restored.** Anchor
  2026-11-28: **12,318 confirmed cases / 6,056 confirmed deaths** (SitRep N°198, published
  29 November), corroborated by the US CDC summary of 30 November at 27-November data (12,254 /
  6,025 = N°197 exactly). The anchor week 22–28 November is **497 cases / 246 deaths**, every one
  of the seven daily transitions matching its report's own stated 24h count, with no defect.

  **Last run forecast that week to fall and it rose 12 %.** Two forecasts become scoreable at
  once: the 2026-11-17 run's +1 (458 forecast, 445 observed, PIT 0.446) and +2 (458 against 497),
  and the 2026-11-24 run's +1 (438 against 492, PIT 0.710). The calibration record stands at
  **eighteen +1 pairs, geometric mean 0.9902, log-sd 0.1818** against the model's implied 0.2039.
  Of last run's nine candidates the **published epiforecasts model was the best** (504 against
  492, −2.4 %) and the four-week trend the worst (402, +22 %); the weights move accordingly
  (published 0.07 → 0.12, hub 0.13 → 0.11, trend windows tilted 0.08/0.09/0.10).

  Three things define the run. **The trend reversed on both grids**: all three case windows were
  negative last week, two of three are positive now (+2.54 %, −1.37 %, +0.20 %), and the
  Saturday→Friday grid reads the same way, so it is the data and not the grid. **The surveillance
  signal inverted too** — samples fell 18.4 % while positivity rose 10.20 % → 13.96 %: more cases
  found on fewer tests. **And a new health zone opened toward Rwanda** — Kibirizi, in Rutshuru
  territory ~70 km north of Goma, the 69th of 178 and the first southward extension of this
  epidemic.

  Two primary inputs are genuinely new. INSP's **SE46 bulletin carries an EpiDynamics Rt panel**
  — the only Rt in any official document anywhere in this outbreak — reading **1.096
  case-weighted** at 21 November, and the same table gives a direct right-truncation measurement
  (76 observed against 268 delay-corrected = 28.4 % visible at week's end). And the **US CDC CFA
  technical brief** (18 November, updated 24 November) publishes the first formal posterior on
  detection for this outbreak, putting the median in the **20–30 %** band — against epiforecasts'
  0.51–0.62, a disagreement of nearly a factor of two that the case reporting rate (0.405 → 0.390)
  now sits between.

  `G_LONG` is cut from −0.025 to −0.012 and the surveillance drag from 1.5 % to 1.0 % — not to
  zero, because the strikes have been replaced by armed-conflict access loss (WHO withdrew its
  team from Mongbwalu, seven of seventeen Mambasa-Centre health centres closed, Bafwasende still
  suspended). `plateau` prints 0.00 everywhere, derived: when the current trend is flat, a flat
  outcome is continuation.

  Previous runs: [`reasoning/2026-11-24_all-forecast-full.md`](reasoning/2026-11-24_all-forecast-full.md)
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
