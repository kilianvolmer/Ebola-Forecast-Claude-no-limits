# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-11-10):** reasoning in
  [`reasoning/2026-11-10_all-forecast-full.md`](reasoning/2026-11-10_all-forecast-full.md), code in
  `reasoning/code/`. Like the seven runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_11_10.py        # build the five CSVs
  python3 reasoning/code/validate_2026_11_10.py   # re-check every constraint
  ```

  Anchor 2026-11-07: **10,920 confirmed cases / 5,323 confirmed deaths** (INSP SitRep N°177,
  published 8 November), independently confirmed by ECDC and NICD on 9 November. The anchor week is
  **453 cases / 220 deaths** — the lowest since 26 September, down 9.9 % and 16.0 %. One day inside
  the week has no report at all (2 November, SitRep N°172 was never published); the week total is a
  difference of two observed Saturday cumulatives, so **nothing is imputed**.

  The run reads the fall as **mostly real**: the net *widened* (alerts +13.6 %, samples +3.5 %) and
  the yield *fell* (positivity 16.2 % → 13.7 %), the mirror image of last week. But it does not
  extrapolate it — a **nurses' strike ran through every day of the week**, Bafwasende has reported
  nothing since 24 October, contact follow-up collapsed 84.0 % → 69.8 % within the week, and the
  independent real-time model moved the other way (R_T 1.12, P(R_t>1) = 0.738). The +1 central path
  is therefore **465 cases / 231 deaths**, slightly above the observed week, with `G_LONG` cut
  −0.008 → −0.025.

  The week's substance is geographic. **Nord-Kivu has overtaken Ituri** for the first time (218 new
  cases against 202); Beni held at 112 while the nation fell 10 %; **Mutwanga — the health zone
  containing the Kasindi/Mpondwe crossing into Uganda — tripled to 40 cases**; four Uganda-facing
  Ituri zones came off a ≥21-day silence onto Africa CDC's resurgent list; Nord-Ubangi grew for a
  third week on the CAR frontier with the highest P(R_t>1) in the country; and Kisangani stalled.

  Two structural changes: the **three nested trend windows are now weighted equally** in the Numbers
  blend, because their ranking by sign inverted in one week; and the published model's weight falls
  to 0.05 after three weeks of over-prediction. `plateau` prints 0.00 in all sixteen turning-point
  cells — derived, because the current regime is itself flat.

  Previous runs: [`reasoning/2026-11-03_all-forecast-full.md`](reasoning/2026-11-03_all-forecast-full.md)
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
