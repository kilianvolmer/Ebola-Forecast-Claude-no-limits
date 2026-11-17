# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-11-17):** reasoning in
  [`reasoning/2026-11-17_all-forecast-full.md`](reasoning/2026-11-17_all-forecast-full.md), code in
  `reasoning/code/`. Like the eight runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_11_17.py        # build the five CSVs
  python3 reasoning/code/validate_2026_11_17.py   # re-check every constraint
  ```

  Anchor 2026-11-14: **11,376 confirmed cases / 5,568 confirmed deaths** (INSP SitRep N°184,
  published 15 November), independently confirmed by ECDC, US CDC and NICD on 16 November. The
  anchor week is **456 cases / 245 deaths** — cases **flat** on the previous week's 453, deaths
  **up 11.4 %** from 220. **All seven days have a published, unqueried SitRep** (N°178–N°184),
  every transition matches its report's own stated 24-hour count, and every zone column sums to its
  printed province row — the cleanest week of source data the series has had. Nothing is imputed.

  The previous run scored its **best pair in seventeen runs**: +1 medians 463 cases / 231 deaths
  against observed 456 / 245, PIT ≈ 0.47 and ≈ 0.62, with the case observation inside the central
  10 % interval.

  Three things define this run. **The net widened 28 % and found the same number of cases** —
  samples 3,225 → 4,142, positivity 13.7 % → 11.0 % (a third consecutive fall), 30 laboratories
  against 26, contact follow-up recovering from an ending 69.8 % to an ending 83.1 %. That is a
  weaker statement about decline and a stronger one about ascertainment, and it is why the case
  reporting rate rises for the first time in four runs (0.395 → 0.410). **The geography inverted
  back** — Ituri +244 against Nord-Kivu +163, exactly reversing last week — while the Kasindi
  corridor collapsed (211 → 151 cases, 46.6 % → 33.1 % share), Mutwanga and Beni both halved, and
  **all six Uganda-facing Ituri zones took exactly zero**. **Two new reporting shocks landed inside
  the week**: the Cantine-Aloya massacres of 5 and 11 November, which cost more than a thousand
  contacts and three unaccounted confirmed cases, and an indefinite nurses' strike in Butembo,
  Katwa and Musienene from 12 November.

  Two structural changes. A **ninth Numbers candidate** enters at 0.11 — the InsightNet-US **BDBV
  Modeling Hub**, nine independent model medians on exactly this run's Sunday–Saturday weeks, which
  revised down ~20 % in one week. And the published model (`results-3515`, cut 9 November) **crossed
  below one** — R_T 1.12 → 0.978, P(R_t>1) 0.738 → 0.445 — with its worst convergence pathology
  cleared, so its ascertainment and delay quantities become usable inputs rather than bands to touch.
  Deliverable 5's external anchor refreshed for the first time since SE42 and moved 10.5 % faster;
  the death delay profile moves with it, offset held at 7.3 %.

  Spillover: **Uganda cut 19 %** (the largest cut the parameter has taken, reversing last run's
  raise), **South Sudan raised 22 %** on Haut-Uélé's 42 % growth, the new Watsa health zone and
  WHO's importation estimate rising from 67 % to 99 %. `plateau` prints 0.00 in all sixteen
  turning-point cells for a second run — derived, because the current regime is itself flat.

  Previous runs: [`reasoning/2026-11-10_all-forecast-full.md`](reasoning/2026-11-10_all-forecast-full.md)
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
