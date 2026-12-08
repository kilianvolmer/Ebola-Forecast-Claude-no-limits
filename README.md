# Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **Latest run (2026-12-08):** reasoning in
  [`reasoning/2026-12-08_all-forecast-full.md`](reasoning/2026-12-08_all-forecast-full.md), code in
  `reasoning/code/`. Like the eleven runs before it, it emits **19 quantile columns** rather than
  five and drives four of the five deliverables from one Monte-Carlo simulation, so it has its own
  build and validate scripts:

  ```sh
  python3 reasoning/code/run_2026_12_08.py        # build the five CSVs
  python3 reasoning/code/validate_2026_12_08.py   # re-check every constraint
  ```

  Anchor **Saturday 5 December 2026: 12,758 confirmed cases / 6,332 confirmed deaths** (INSP
  SitRep N°205, data of 5 December, published 6 December, uploaded 2026-12-07T08:56:21),
  corroborated exactly by the US CDC summary of 7 December. The anchor week is **440 cases /
  276 deaths**, every one of the seven daily transitions matching its report's own stated 24h
  count, with no defect.

  **Cases fell 11.5 % and deaths rose 12.2 % in the same week** — the widest divergence between the
  two metrics this series has recorded — and the reason is geographic. **Nord-Kivu has taken the
  epidemic over from Ituri**: 253 of the 440 cases (57.5 %) and 168 of the 276 deaths (60.9 %), with
  **Beni alone producing 123 cases and 101 deaths**, a one-week reported death-to-case ratio of
  0.82. Nord-Kivu's cumulative case-fatality is 56.8 % against Ituri's 47.4 %, so the transfer of
  the centre of mass raises reported deaths per reported case mechanically — but both provinces'
  ratios rose on their own too. **No new health zone was touched on any of the seven days**, and
  every border except Uganda's went quieter.

  Three published forecasts become scoreable at once — the 2026-12-01 +1 (482 against 440), the
  2026-11-24 +2 (430 against 414) and the 2026-11-17 +3 (455 against 440, whose **+3 cumulative
  case median missed by four cases in 12,758 at twenty-one days**). All three were a little high on
  cases and **all three were ~14 % low on deaths**, so +1 death calibration is now tracked
  separately (1.000, 1.068, 1.140, monotone upward). The case record stands at **nineteen +1 pairs,
  geometric mean 0.9860, log-sd 0.1777**.

  **`PHI` is cut from 0.75 to 0.40 — the structural change of this run, and a measurement.** PHI's
  empirical analogue is the lag-1 autocorrelation of weekly log growth, which on this series is
  **negative** (cases −0.256 over all 13 steps, −0.202 over the last 8; deaths −0.123 and −0.211).
  A high week is followed by a low week, and PHI = 0.75 said the opposite: it would have turned this
  run's +2.95 % bounce into a *rising* four-week path, contradicting the file's own trend reading
  and both external models. `SHADE_SURVEILLANCE` goes the other way for the first time in three
  runs, 0.990 → 0.975, on the WHO DG's **6 December** statement that fighting is "actively derailing
  the Ebola response" and containment may become "nearly impossible" — two WHO supply drivers
  killed, 31 staff evacuated from seven Ituri health zones, 114,000 newly displaced.

  **A new parameter, `HOLIDAY_SHADE`, appears for the first time**: the +3 week is 20–26 December
  and the +4 week is 27 December – 2 January. Its size is derived from this series' own Sunday
  effect (a Sunday runs at 0.82 of a normal day, so one extra holiday costs 2.6 % of a week), and it
  is labelled plainly as the least-evidenced number in the file, because **no source anywhere states
  whether INSP will slow over Christmas**. It was added to `bdbv_model.py` backward-compatibly, and
  that was verified by re-running `run_2026_12_01.py` bit-for-bit against its committed CSVs.

  Three genuinely new primary inputs: epiforecasts' **`results-3622`** build (data cut 4 December,
  R_T **1.0484** with P(R_t>1) = 0.60, up for a third build, and a published onset-to-report delay
  that this run reproduces to within 6 %); the hub's **tenth target-data vintage**, which put +213
  into a single onset week and made 77 % of its weekly data growth pure backfill; and the
  **_Nature Health_ importation paper of 1 December**, the peer-reviewed version of the preprint
  five previous runs cited.

  Previous runs: [`reasoning/2026-12-01_all-forecast-full.md`](reasoning/2026-12-01_all-forecast-full.md)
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
