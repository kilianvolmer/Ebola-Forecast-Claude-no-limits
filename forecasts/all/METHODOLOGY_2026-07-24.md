# BDBV 2026 outbreak — forecast methodology (forecast_date 2026-07-24)

Forecasts for the ongoing **Ebola disease caused by Bundibugyo virus (BDBV)** epidemic,
declared in the DRC and Uganda on 15 May 2026 (WHO PHEIC 17 May 2026). Five deliverables,
one CSV each, under `forecasts/all/<category>/2026-07-24_full.csv`. All figures are produced
by `scripts/generate_forecasts.py` and checked by `scripts/validate_forecasts.py`
(2,090 constraint checks pass).

## Shared frame (derived once; identical across every CSV that carries the fields)

| field | value |
|---|---|
| `forecast_date` | 2026-07-24 (a Friday) |
| `anchor_date` | 2026-07-19 (latest reliable weekly reporting week-ending, Sunday) |
| horizons `+1..+4` | 2026-07-26, 2026-08-02, 2026-08-09, 2026-08-16 (next four Sunday week-endings) |
| `days_from_anchor` | 7, 14, 21, 28 |
| `current_week_ending` | 2026-07-19 (most recent completed reporting week) |
| affected countries | **DRC** (epicentre, Ituri) + **Uganda** (contained chain, in 42-day countdown) |

**Anchors (confirmed cumulative):**
- **DRC — 2,473 cases / 999 deaths** as of 2026-07-19 (INRB/UMIE weekly snapshot; CFR ≈ 40.4%).
  ECDC/INSP report 2,536 / 1,033 as of 21 Jul (2 days later) — used as upside context, not the anchor,
  because the weekly-cadence snapshot lines up cleanly with the Sunday week-ending frame.
- **Uganda — 20 cases / 2 deaths**, frozen since the last case on 21 Jun 2026.

**Key structural assumption:** BDBV has **no licensed vaccine or therapeutic** (rVSV-ZEBOV does not
protect against Bundibugyo). Per the brief, we assume **no pharmaceutical-driven decline** in the window;
any deceleration comes only from classic control (isolation, contact tracing, safe burials) and saturation.

## Epidemiological picture used

- **DRC** is still growing/accelerating in late July: recent weekly-new confirmed cases ≈ 226 → 350 → 302
  → 547 (weeks ending to 19 Jul). Early growth rate ~0.15/day (doubling ~4.6 d, Rt ~2.3–2.4) has decelerated
  toward roughly *linear* cumulative growth (near-constant weekly increments), i.e. effective Rt now well below
  its early value but still >1. Spread continues (5 provinces, ~46 health zones). Crude CFR climbed 11% → ~40%
  as case cohorts resolved and backlog deaths were confirmed. No peak reported. MSF: "third-largest, fastest-growing"
  Ebola outbreak on record.
- **Uganda** is *contained but not closed*: 15 imported + 5 secondary cases (~1 generation, no community
  transmission), last case 21 Jun, last patient discharged 16 Jul, 42-day countdown started 16 Jul (possible
  end 27 Aug). Residual risk = re-importation from the still-active DRC epidemic, not internal spread.

## Per-deliverable method

1. **Numbers.** DRC weekly-new cases projected as a decelerating high plateau (median 520/510/490/470),
   Monte-Carlo lognormal intervals widening with horizon (σ 0.34→0.52, fat upside for reacceleration risk).
   Deaths derived from a data-estimated CFR (~41%) coupled to the case path plus a shared CFR shock, so
   cumulative CFR stays in-band (41.2–41.9%). Cumulative = anchor + running sum of weekly-new; intervals band the
   cumulative *increment*. Uganda medians stay at anchor with a non-zero upper tail (re-importation cluster) —
   the ~0 median's upper bound is **not** collapsed to zero.
2. **Turning points.** DRC in a high-growth regime; `continued_trend` falls with horizon (0.72→0.42 cases) as the
   response is more likely to bend the curve (`plateau`/`peak_decline` rise). Uganda's contained regime persists
   (`continued_trend` ≈ 0.84–0.94); the main change mode is `reacceleration` (re-importation). Deaths lag cases,
   so `any_substantial_change(deaths) ≤ any_substantial_change(cases)` at every horizon. All values interior.
3. **Spillover.** Cumulative over 4 weeks, evidence-weighted from a Lancet importation model (South Sudan
   69.3%/12wk → clear #1; Rwanda 8.6%; Burundi 2.0%) and structural priors for the six un-modelled neighbours.
   South Sudan pairs the highest import probability with the weakest containment (import +4 = 0.35, local +4 = 0.19).
   `local_transmission ≤ imported_case`, non-decreasing across horizons, `ANY_NEIGHBOUR = 1 − ∏(1−pᵢ)` computed
   from the published (rounded) per-neighbour values. Rare events floored at 0.001 to stay interior.
4. **Underreporting (nowcast).** One reporting-rate distribution per country×metric, carried into
   `underreporting_rate = 1 − r` and `underreporting_factor = 1/r`. DRC cases ≈ 0.33 (WHO: "true burden 2–4×"),
   DRC deaths ≈ 0.37 (≈ tied, direction ambiguous), Uganda cases ≈ 0.85, deaths ≈ 0.92.
   **Interpretation of the "Uganda ≤ DRC" constraint:** read as *Uganda's underreporting ≤ DRC's underreporting*
   (equivalently Uganda's reporting rate ≥ DRC's). This is the epidemiologically-correct reading — Uganda's urban
   surveillance is far stronger than conflict-affected eastern DRC — and all four research streams support it;
   the alternative (Uganda reports a *smaller* fraction than DRC) contradicts the evidence.
5. **Late-reporting (recent-week backfill).** Right-truncation of the current-week cohort, as fractions of that
   week's *eventual confirmed* total (the recoverable delay — distinct from deliverable 4's permanent undercount).
   DRC dragged backfill: ~55% of cases (60% of deaths) still unreported now, reaching ~95% complete by +4.
   Uganda ~complete within a week (unreported ≈ 0.08 cases / 0.05 deaths). Coherence enforced exactly:
   `still_unreported_+k = unreported_this_week − Σ_{j≤k} late_report_+j`, non-increasing.

## Primary sources
WHO Disease Outbreak News 2026-DON603/608/612/613; WHO PHEIC declaration (17 May 2026); WHO AFRO; WHO rapid risk
assessment for adjoining countries; Africa CDC situation reports (Issues 01–62); ECDC outbreak page & threat
assessment; NICD; INRB/UMIE data repository (genomicepi.com); Lancet Infectious Diseases importation model;
NEJM review/clinical correspondence; CDC MMWR & HAN; MSF; IOM; US State Department. Full URLs are recorded in the
session research transcripts under `transcripts/`.

> All quantitative claims are sourced as retrieved on 2026-07-24; every synthesized rate is an explicitly reasoned
> estimate, not a published point statistic. Reproduce with `python3 scripts/generate_forecasts.py`.
