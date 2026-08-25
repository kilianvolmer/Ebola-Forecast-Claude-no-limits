# BDBV 2026 outbreak forecasts — methods index

Forecasts for the 2026 Bundibugyo virus (BDBV, *Orthoebolavirus bundibugyoense*) outbreak in
the Democratic Republic of the Congo and Uganda.

Each weekly run has its own methods document, carrying the full evidence base, the calibration
reasoning, the limitations, and a corrections register against the previous run.

| Run | Anchor | Methods | Affected set | DRC anchor (cases / deaths) |
|---|---|---|---|---|
| **2026-08-25** | 2026-08-23 | [methods/2026-08-25.md](methods/2026-08-25.md) | DRC + Uganda ¶ | 5,588 / 2,694 § |
| 2026-08-18 | 2026-08-16 | [methods/2026-08-18.md](methods/2026-08-18.md) | DRC + Uganda | 5,044 / 2,387 ‡ |
| 2026-08-11 | 2026-08-09 | [methods/2026-08-11.md](methods/2026-08-11.md) | DRC + Uganda | 4,337 / 2,002 † |
| 2026-08-04 | 2026-08-02 | [methods/2026-08-04.md](methods/2026-08-04.md) | DRC + Uganda | 3,802 / 1,707 |
| 2026-07-28 | 2026-07-26 | [methods/2026-07-28.md](methods/2026-07-28.md) | DRC + Uganda | 3,200 / 1,405 ⚠ |

¶ **Uganda's inclusion expires 27 August 2026**, when WHO's 42-day enhanced monitoring period closes
(RRA v4, 20 Aug). That date falls inside this run's +1 horizon window but after its `anchor_date`, so
Uganda still qualifies on the spec's "contained-but-not-closed" tie-breaker. Barring a new case, the
next run must move Uganda from the affected set to the neighbour set — which changes the neighbour
list and the `source_countries` string in every spread row.

§ The 2026-08-25 anchor carries **one imputed day** (Sunday 23 Aug; no publisher had released it at
run time). Six of seven days are sourced from INSP SitReps N-095…N-0100 and audited day by day:
+491 cases / +264 deaths de-contaminated, with both case discrepancies explicitly footnoted and zero
death discrepancies — the cleanest week of the series. Latest actual 5,514 / 2,642 at 22 Aug. Three
imputation methods give +65 to +82 cases; +74 adopted. Derivation and sensitivity in §3.3 of the
2026-08-25 methods. **Caveat:** 22 Aug is an incomplete reporting day (alerts −29.7%, Ituri samples
−55.5%, 8 Ituri health zones not transmitting), so week 34 likely understates true incidence — see
§3.4.

‡ The 2026-08-18 anchor carried **one imputed day**. INSP SitRep N-093 gave 4,945 / 2,325 exactly at
15 Aug; no publisher had released 16 Aug data at run time, and two independent imputations of the
missing Sunday agreed to within one case (+99 / +62). **Both were wrong in the same direction:** INSP
SitRep N-094 has since given the true 16 Aug figure as **5,021 / 2,378**, so the anchor was 23 cases
and 9 deaths high and the true Sunday was +76 / +53. Week 33 = 640 / 367 raw, not 663 / 373. It is
deliberately left as published; see the corrections register in the 2026-08-25 methods.

† The 2026-08-11 anchor was a two-day carry-forward to 4,337 / 2,002. **It is now known to be wrong:**
the true 9 Aug figure is 4,381 / 2,011 (INSP SitRep N-087, confirmed by WHO AFRO SitRep 13 and by
DON615's week-32 total of 579 / 304) — 44 cases and 9 deaths low. It is deliberately left as
published; see the corrections register in the 2026-08-18 methods.

⚠ The 2026-07-28 anchor was later found to be the 25 Jul figure, not 26 Jul (true 26 Jul =
3,262 / 1,437). It is deliberately left as published; see the corrections register in the
2026-08-04 methods.

## Track record — DRC weekly-new confirmed cases

Every run's forecast for a week, scored once that week is observed. De-contaminated realised values;
the week-33 figure is the corrected 640, not the 663 the 2026-08-18 run acted on.

| Target week ending | Realised | 07-28 run | 08-04 run | 08-11 run | 08-18 run |
|---|---|---|---|---|---|
| 2026-08-02 (wk31) | 540 | **770** (+1) | — | — | — |
| 2026-08-09 (wk32) | 579 | 900 (+2) | **535** (+1) | — | — |
| 2026-08-16 (wk33) | 640 | 1000 (+3) | 505 (+2) | **530** (+1) | — |
| 2026-08-23 (wk34) | 565 | 1060 (+4) | 475 (+3) | 518 (+2) | **729** (+1) |

At the one-week horizon (bold): 0.70×, 1.08×, 1.21×, 0.78×. All four inside their 50% bands, but the
**direction** has been called wrong three times out of five runs. The best-performing forecast in the
series to date is the 2026-08-11 plateau call — which the 2026-08-18 run retracted, wrongly, partly on
an imputed data point that later proved 23 cases too high. Full analysis in §0 and §9 of the
2026-08-25 methods.

## Deliverables

Five CSVs per run, under `forecasts/all/<category>/<forecast_date>_full.csv`:

| Category | Rows | Content |
|---|---|---|
| `numbers` | 16/country | reported cases & deaths, weekly-new and cumulative, +1..+4 |
| `turning_points` | 40/country | probability of a substantial change in dynamics, by regime |
| `spread` | 8/neighbour + 8 | cumulative spillover probability per neighbour and ANY_NEIGHBOUR |
| `underreporting` | 6/country | present-state reporting-rate nowcast (no horizons) |
| `future_underreporting` | 18/country | recent-week backfill of the current cohort week |

## Reproducing and checking

```sh
python3 scripts/build_forecasts.py                    # latest run
python3 scripts/build_forecasts.py --date 2026-08-04  # a specific run
python3 scripts/build_forecasts.py --all              # every run
python3 scripts/validate_forecasts.py                 # check every run, non-zero on violation
```

Every quantitative input, with provenance, lives in `scripts/runs/run_<YYYY_MM_DD>.py`, so past
runs stay exactly reproducible — the generators are date-parameterised and no run's numbers are
overwritten by a later one.

`scripts/validate_forecasts.py` enforces the full constraint set: row counts; header order;
frame identity across CSVs; ascending intervals (`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`);
non-negative integer counts; `cumulative ≥ anchor` at every quantile; `cumulative median =
anchor + Σ weekly-new`; +1 increment equal to +1 weekly-new; no zero-collapsed upper bound on a
~0 median; implied CFR in band at every matched quantile; `continued_trend +
any_substantial_change = 1` with components summing to `any_substantial_change`; death regime
change ≤ case regime change; spillover non-decreasing with `local ≤ imported` and
`ANY_NEIGHBOUR = 1 − ∏(1 − pᵢ)` bounded by `maxᵢ pᵢ ≤ ANY ≤ Σᵢ pᵢ`; reporting-rate transform
coherence with flipped quantiles; Uganda underreporting ≤ DRC; and the late-reporting
identities `u0 = Σ late + still₊₄` and `still₊ₖ = u0 − Σ_{j≤k} late₊ⱼ` with `still`
non-increasing.
