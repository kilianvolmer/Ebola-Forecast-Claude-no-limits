#!/usr/bin/env python3
"""
Generate the five BDBV (2026 Bundibugyo virus disease) forecast deliverables.

Outbreak: Ebola disease caused by Bundibugyo virus (BDBV). Declared DRC + Uganda
15 May 2026; WHO PHEIC 17 May 2026. Epicentre: Ituri Province, DRC (Mongbwalu/Bunia).
NO licensed vaccine / therapeutic for BDBV (rVSV-ZEBOV does not protect against
Bundibugyo) -> assume NO pharmaceutical-driven decline in the forecast window.

------------------------------------------------------------------------------
SHARED FRAME (derived once; identical across every CSV that carries the fields)
------------------------------------------------------------------------------
  forecast_date = 2026-07-24  (today, run context; a Friday)
  anchor_date   = 2026-07-19  (latest reliable weekly reporting week-ending, Sunday)
  horizons +1..+4 = next four Sunday week-endings on/after forecast_date:
      +1 2026-07-26 (7d), +2 2026-08-02 (14d), +3 2026-08-09 (21d), +4 2026-08-16 (28d)
  Affected countries = DRC (epicentre) + Uganda (contained chain, 42-day countdown
                        started 16 Jul, possible end 27 Aug -> "contained but not closed")
  current_week_ending (late-reporting) = 2026-07-19 (most recent completed reporting week)

ANCHORS (confirmed cumulative):
  DRC    : 2473 cases / 999 deaths as of 2026-07-19 (INRB/UMIE weekly snapshot;
           ECDC/INSP report 2536/1033 as of 21 Jul, 2 days later -> upside context)
  Uganda : 20 cases / 2 deaths (frozen since last case 21 Jun 2026)

Recent DRC weekly-new confirmed cases (wk endings to ~19 Jul): ~226, 350, 302, 547.
Cumulative CFR ~40-41% and still rising (resolution lag + backlog death confirmation).
Rt fell from ~2.3-2.4 toward roughly-linear cumulative growth (weekly increments ~stable);
geographic spread still expanding (5 provinces, ~46 health zones). No peak reported.
"""
import csv
import os
import numpy as np

RNG = np.random.default_rng(20260724)
NSIM = 400_000
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ----------------------------------------------------------------------------
# SHARED FRAME
# ----------------------------------------------------------------------------
FORECAST_DATE = "2026-07-24"
ANCHOR_DATE = "2026-07-19"
CURRENT_WEEK_ENDING = "2026-07-19"
HORIZONS = ["+1", "+2", "+3", "+4"]
HORIZON_DATE = {"+1": "2026-07-26", "+2": "2026-08-02", "+3": "2026-08-09", "+4": "2026-08-16"}
DAYS_FROM_ANCHOR = {"+1": 7, "+2": 14, "+3": 21, "+4": 28}
# horizon_week_ending for late-reporting (0 = current week)
HWE = {"0": "2026-07-19", "+1": "2026-07-26", "+2": "2026-08-02",
       "+3": "2026-08-09", "+4": "2026-08-16"}

ANCHOR = {"DRC": {"cases": 2473, "deaths": 999},
          "Uganda": {"cases": 20, "deaths": 2}}

NEIGHBOURS = ["Republic of the Congo", "Central African Republic", "South Sudan",
              "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya"]
SOURCE_COUNTRIES = "DRC;Uganda"

QP = [0.05, 0.25, 0.50, 0.75, 0.95]  # lo90, lo50, median, hi50, hi90


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {os.path.relpath(path, ROOT)}  ({len(rows)} rows)")


def q(arr, p):
    return np.quantile(arr, p, axis=0)


# ============================================================================
# 1. NUMBERS
# ============================================================================
DRC_NEW_CASES_MED = [520, 510, 490, 470]        # decelerating high plateau (no vaccine)
DRC_CASES_SIGMA = [0.34, 0.40, 0.46, 0.52]      # lognormal, widening; fat upside
DRC_NEW_DEATHS_MED = [235, 225, 210, 200]       # ~41-42% CFR, backlog runs hot then eases
CFR_SIGMA = 0.13                                 # shared systematic CFR uncertainty


def simulate(new_medians, sigmas=None, is_deaths=False, case_draws=None, case_meds=None):
    weekly = np.zeros((NSIM, 4))
    if not is_deaths:
        for k in range(4):
            weekly[:, k] = RNG.lognormal(mean=np.log(new_medians[k]), sigma=sigmas[k], size=NSIM)
    else:
        cfr_factor = RNG.lognormal(mean=0.0, sigma=CFR_SIGMA, size=NSIM)  # per-replicate CFR shock
        for k in range(4):
            case_ratio = np.sqrt(case_draws[:, k] / case_meds[k])          # couple to case path
            weekly[:, k] = new_medians[k] * cfr_factor * case_ratio
    return weekly, np.cumsum(weekly, axis=1)


def enforce_num(v, floor=0):
    m = max(int(round(v["median"])), floor)
    lo50 = max(min(int(round(v["lo50"])), m), floor)
    lo90 = max(min(int(round(v["lo90"])), lo50), floor)
    hi50 = max(int(round(v["hi50"])), m)
    hi90 = max(int(round(v["hi90"])), hi50)
    return {"median": m, "lo50": lo50, "hi50": hi50, "lo90": lo90, "hi90": hi90}


def build_numbers():
    rows = []
    cw, ci = simulate(DRC_NEW_CASES_MED, DRC_CASES_SIGMA)
    dw, di = simulate(DRC_NEW_DEATHS_MED, is_deaths=True, case_draws=cw, case_meds=DRC_NEW_CASES_MED)

    for metric, wsim, isim, new_med in [("cases", cw, ci, DRC_NEW_CASES_MED),
                                        ("deaths", dw, di, DRC_NEW_DEATHS_MED)]:
        anchor = ANCHOR["DRC"][metric]
        cum_med_path = anchor + np.cumsum(new_med)
        for k, h in enumerate(HORIZONS):
            wq = q(wsim[:, k], QP)
            new_vals = enforce_num({"median": new_med[k], "lo50": wq[1], "hi50": wq[3],
                                    "lo90": wq[0], "hi90": wq[4]}, floor=0)
            iq = q(isim[:, k], QP)
            shift = (cum_med_path[k] - anchor) - iq[2]     # pin cumulative median to path
            cum_vals = enforce_num({"median": cum_med_path[k],
                                    "lo50": anchor + iq[1] + shift, "hi50": anchor + iq[3] + shift,
                                    "lo90": anchor + iq[0] + shift, "hi90": anchor + iq[4] + shift},
                                   floor=anchor)
            for typ, vals in [("new", new_vals), ("cumulative", cum_vals)]:
                rows.append([FORECAST_DATE, ANCHOR_DATE, DAYS_FROM_ANCHOR[h], "DRC", metric, typ,
                             h, HORIZON_DATE[h], vals["median"], vals["lo50"], vals["hi50"],
                             vals["lo90"], vals["hi90"]])

    # Uganda: contained; median stays at anchor, upper tail = re-importation-seeded cluster.
    # tuple order (lo90, lo50, median, hi50, hi90)
    UG_NEW = {
        ("cases", "new"):  {"+1": (0, 0, 0, 0, 2), "+2": (0, 0, 0, 0, 3),
                            "+3": (0, 0, 0, 1, 3), "+4": (0, 0, 0, 1, 4)},
        ("deaths", "new"): {"+1": (0, 0, 0, 0, 1), "+2": (0, 0, 0, 0, 1),
                            "+3": (0, 0, 0, 0, 1), "+4": (0, 0, 0, 0, 2)},
    }
    UG_CUM = {
        ("cases", "cumulative"):  {"+1": (20, 20, 20, 20, 22), "+2": (20, 20, 20, 21, 24),
                                   "+3": (20, 20, 20, 21, 26), "+4": (20, 20, 20, 22, 28)},
        ("deaths", "cumulative"): {"+1": (2, 2, 2, 2, 3), "+2": (2, 2, 2, 2, 3),
                                   "+3": (2, 2, 2, 2, 4), "+4": (2, 2, 2, 2, 4)},
    }
    for (metric, typ), table in list(UG_NEW.items()) + list(UG_CUM.items()):
        for h in HORIZONS:
            lo90, lo50, med, hi50, hi90 = table[h]
            rows.append([FORECAST_DATE, ANCHOR_DATE, DAYS_FROM_ANCHOR[h], "Uganda", metric, typ,
                         h, HORIZON_DATE[h], med, lo50, hi50, lo90, hi90])

    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
              "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
    write_csv(os.path.join(ROOT, "forecasts/all/numbers", f"{FORECAST_DATE}_full.csv"), header, rows)
    return rows


# ============================================================================
# 2. TURNING POINTS
# ============================================================================
# order tuple: (continued_trend, reacceleration, plateau, peak_decline); must sum to 1.
# any_substantial_change = reacceleration + plateau + peak_decline.
# death any_change <= case any_change at the same horizon (deaths lag).
TP = {
    ("DRC", "cases"):  {"+1": (0.72, 0.09, 0.13, 0.06), "+2": (0.60, 0.09, 0.18, 0.13),
                        "+3": (0.50, 0.10, 0.20, 0.20), "+4": (0.42, 0.11, 0.22, 0.25)},
    ("DRC", "deaths"): {"+1": (0.82, 0.06, 0.08, 0.04), "+2": (0.70, 0.07, 0.13, 0.10),
                        "+3": (0.58, 0.08, 0.18, 0.16), "+4": (0.50, 0.09, 0.21, 0.20)},
    ("Uganda", "cases"):  {"+1": (0.91, 0.05, 0.02, 0.02), "+2": (0.88, 0.07, 0.03, 0.02),
                           "+3": (0.86, 0.08, 0.03, 0.03), "+4": (0.84, 0.09, 0.04, 0.03)},
    ("Uganda", "deaths"): {"+1": (0.94, 0.03, 0.02, 0.01), "+2": (0.92, 0.05, 0.02, 0.01),
                           "+3": (0.90, 0.06, 0.02, 0.02), "+4": (0.89, 0.07, 0.02, 0.02)},
}


def build_turning_points():
    rows = []
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
              "event", "horizon", "horizon_date", "probability"]
    for (country, metric), table in TP.items():
        for h in HORIZONS:
            cont, reacc, plat, peak = table[h]
            assert abs((cont + reacc + plat + peak) - 1.0) < 1e-9, (country, metric, h)
            emit = [("continued_trend", cont),
                    ("any_substantial_change", reacc + plat + peak),
                    ("plateau", plat), ("peak_decline", peak), ("reacceleration", reacc)]
            for event, p in emit:
                rows.append([FORECAST_DATE, ANCHOR_DATE, DAYS_FROM_ANCHOR[h], country, metric,
                             event, h, HORIZON_DATE[h], f"{round(p, 2):.2f}"])
    for country in ["DRC", "Uganda"]:                        # death change <= case change
        for h in HORIZONS:
            assert sum(TP[(country, "deaths")][h][1:]) <= sum(TP[(country, "cases")][h][1:]) + 1e-9
    write_csv(os.path.join(ROOT, "forecasts/all/turning_points", f"{FORECAST_DATE}_full.csv"),
              header, rows)
    return rows


# ============================================================================
# 3. SPILLOVER
# ============================================================================
# p4 = cumulative probability by +4 (end of 4 weeks). Evidence-weighted:
#   South Sudan: Lancet importation 69.3%/12wk (#1), weakest containment -> highest local.
#   Rwanda: Lancet 8.6%/12wk, busiest corridor (Goma-Gisenyi) but strong controls (Marburg 2024).
#   Burundi: Lancet 2.0%/12wk. Others: structural priors (proximity/corridor/preparedness).
# imported_case cumulative share by horizon (rising hazard) and local lags import.
SP_IMPORT_P4 = {
    "South Sudan": 0.350, "Rwanda": 0.080, "Burundi": 0.030, "Kenya": 0.060,
    "Tanzania": 0.020, "Republic of the Congo": 0.020, "Central African Republic": 0.015,
    "Zambia": 0.010, "Angola": 0.008,
}
SP_LOCAL_P4 = {  # = import * P(onward | imported), by containment capacity
    "South Sudan": 0.190, "Rwanda": 0.012, "Burundi": 0.014, "Kenya": 0.015,
    "Tanzania": 0.006, "Republic of the Congo": 0.008, "Central African Republic": 0.008,
    "Zambia": 0.003, "Angola": 0.003,
}
IMPORT_SHARE = {"+1": 0.25, "+2": 0.50, "+3": 0.74, "+4": 1.00}   # rising-hazard cumulative
LOCAL_SHARE = {"+1": 0.10, "+2": 0.30, "+3": 0.62, "+4": 1.00}    # lags import (generation time)


FLOOR = 0.001  # smallest interior value at 3 dp (rare events must not collapse to 0.000)


def build_spillover():
    rows = []
    header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
              "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    # per-neighbour curves, rounded to 3 dp with an interior floor
    imp = {n: {h: max(round(SP_IMPORT_P4[n] * IMPORT_SHARE[h], 3), FLOOR) for h in HORIZONS} for n in NEIGHBOURS}
    loc = {n: {h: max(round(SP_LOCAL_P4[n] * LOCAL_SHARE[h], 3), FLOOR) for h in HORIZONS} for n in NEIGHBOURS}

    for n in NEIGHBOURS:
        for event, tab in [("imported_case", imp[n]), ("local_transmission", loc[n])]:
            for h in HORIZONS:
                assert loc[n][h] <= imp[n][h] + 1e-12, (n, h)      # local <= imported (post-round)
                rows.append([FORECAST_DATE, ANCHOR_DATE, DAYS_FROM_ANCHOR[h], SOURCE_COUNTRIES,
                             n, event, h, HORIZON_DATE[h], f"{tab[h]:.3f}"])

    # ANY_NEIGHBOUR = 1 - prod(1 - p_i) using the PUBLISHED (rounded) per-neighbour p_i,
    # so the file is internally self-consistent; check max_i <= ANY <= sum_i
    for event, curves in [("imported_case", imp), ("local_transmission", loc)]:
        for h in HORIZONS:
            ps = np.array([curves[n][h] for n in NEIGHBOURS])
            any_p = max(round(1.0 - np.prod(1.0 - ps), 3), FLOOR)
            assert ps.max() - 1e-9 <= any_p <= ps.sum() + 1e-9, (event, h, any_p)
            rows.append([FORECAST_DATE, ANCHOR_DATE, DAYS_FROM_ANCHOR[h], SOURCE_COUNTRIES,
                         "ANY_NEIGHBOUR", event, h, HORIZON_DATE[h], f"{any_p:.3f}"])

    write_csv(os.path.join(ROOT, "forecasts/all/spread", f"{FORECAST_DATE}_full.csv"), header, rows)
    return rows


# ============================================================================
# 4. UNDERREPORTING (present-state nowcast, no horizons)
# ============================================================================
# reporting_rate distribution (reported confirmed / true), per country x metric.
# quantiles (lo90, lo50, median, hi50, hi90) ascending in reporting_rate.
# underreporting_rate = 1 - r  (decreasing -> reverse quantiles)
# underreporting_factor = 1 / r (decreasing -> reverse quantiles)
REPORTING_RATE = {
    ("DRC", "cases"):    (0.150, 0.250, 0.330, 0.450, 0.550),   # WHO: true 2-4x reported
    ("DRC", "deaths"):   (0.160, 0.270, 0.370, 0.500, 0.650),   # ~tied w/ cases, fatter tails
    ("Uganda", "cases"): (0.600, 0.750, 0.850, 0.930, 0.970),   # strong urban surveillance
    ("Uganda", "deaths"):(0.700, 0.820, 0.920, 0.970, 0.990),   # facility deaths ~complete
}


def build_underreporting():
    rows = []
    header = ["forecast_date", "anchor_date", "country", "metric", "quantity",
              "median", "lo50", "hi50", "lo90", "hi90"]
    for (country, metric), r in REPORTING_RATE.items():
        lo90, lo50, med, hi50, hi90 = r
        # reporting_rate: ascending as given
        rr = {"median": med, "lo50": lo50, "hi50": hi50, "lo90": lo90, "hi90": hi90}
        # underreporting_rate = 1 - r  (reverse)
        ur = {"median": 1 - med, "lo50": 1 - hi50, "hi50": 1 - lo50,
              "lo90": 1 - hi90, "hi90": 1 - lo90}
        # underreporting_factor = 1/r  (reverse)
        uf = {"median": 1 / med, "lo50": 1 / hi50, "hi50": 1 / lo50,
              "lo90": 1 / hi90, "hi90": 1 / lo90}
        for quantity, d, nd in [("reporting_rate", rr, 3), ("underreporting_rate", ur, 3),
                                ("underreporting_factor", uf, 2)]:
            fmt = f"%.{nd}f"
            vals = [d["median"], d["lo50"], d["hi50"], d["lo90"], d["hi90"]]
            # ascending check
            asc = [d["lo90"], d["lo50"], d["median"], d["hi50"], d["hi90"]]
            assert all(asc[i] <= asc[i + 1] + 1e-12 for i in range(4)), (country, metric, quantity)
            rows.append([FORECAST_DATE, ANCHOR_DATE, country, metric, quantity] +
                        [fmt % v for v in vals])
    # coherence: Uganda underreporting <= DRC underreporting (both metrics)
    for metric in ["cases", "deaths"]:
        assert (1 - REPORTING_RATE[("Uganda", metric)][2]) <= (1 - REPORTING_RATE[("DRC", metric)][2])
    write_csv(os.path.join(ROOT, "forecasts/all/underreporting", f"{FORECAST_DATE}_full.csv"),
              header, rows)
    return rows


# ============================================================================
# 5. LATE-REPORTING (recent-week backfill; right-truncation, recoverable delay)
# ============================================================================
# Fractions of the current week's EVENTUAL confirmed total (recoverable delay only;
# distinct from the permanent undercount in deliverable 4).
#   unreported_this_week (h0), late_report_fraction (+1..+4 incremental),
#   still_unreported_fraction (+1..+4) = unreported_this_week - cumsum(late_report).
LATE = {  # (unreported_this_week, [late_report +1..+4])
    ("DRC", "cases"):    (0.55, [0.20, 0.15, 0.10, 0.05]),   # dragged backlog
    ("DRC", "deaths"):   (0.60, [0.20, 0.15, 0.12, 0.06]),   # corpse confirmation lags
    ("Uganda", "cases"): (0.08, [0.060, 0.010, 0.005, 0.003]),  # fast, ~complete in ~1wk
    ("Uganda", "deaths"):(0.05, [0.035, 0.008, 0.004, 0.002]),
}
# interval half-width params per country: (rel50, rel90, floor50, floor90)
LATE_W = {"DRC": (0.30, 0.55, 0.04, 0.08), "Uganda": (0.30, 0.55, 0.015, 0.030)}


def q_around(m, w50, w90):
    lo90 = max(m - w90, 0.0); lo50 = max(m - w50, 0.0)
    hi50 = min(m + w50, 1.0); hi90 = min(m + w90, 1.0)
    return {"median": m, "lo50": lo50, "hi50": hi50, "lo90": lo90, "hi90": hi90}


def build_late_reporting():
    rows = []
    header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
              "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"]
    for (country, metric), (u0, late) in LATE.items():
        rel50, rel90, fl50, fl90 = LATE_W[country]
        cum = np.cumsum(late)
        still = [round(u0 - cum[k], 3) for k in range(4)]     # coherent by construction
        assert still[-1] >= -1e-9 and all(still[i] >= still[i + 1] - 1e-12 for i in range(3))

        def wid(m):
            return max(rel50 * m, fl50), max(rel90 * m, fl90)

        # unreported_this_week (horizon 0)
        w50, w90 = wid(u0)
        d = q_around(u0, w50, w90)
        rows.append([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, country, metric,
                     "unreported_this_week", 0, HWE["0"]] +
                    [f"{d[k]:.3f}" for k in ["median", "lo50", "hi50", "lo90", "hi90"]])

        # late_report_fraction (+1..+4)
        for k, h in enumerate(HORIZONS):
            w50, w90 = wid(late[k])
            d = q_around(late[k], w50, w90)
            rows.append([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, country, metric,
                         "late_report_fraction", h, HWE[h]] +
                        [f"{d[k2]:.3f}" for k2 in ["median", "lo50", "hi50", "lo90", "hi90"]])

        # still_unreported_fraction (+1..+4), bounds forced non-increasing across horizons
        prev = None
        for k, h in enumerate(HORIZONS):
            w50, w90 = wid(max(still[k], 0.0))
            d = q_around(max(still[k], 0.0), w50, w90)
            if prev is not None:
                for key in ["median", "lo50", "hi50", "lo90", "hi90"]:
                    d[key] = min(d[key], prev[key])
            prev = d
            rows.append([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, country, metric,
                         "still_unreported_fraction", h, HWE[h]] +
                        [f"{d[k2]:.3f}" for k2 in ["median", "lo50", "hi50", "lo90", "hi90"]])
    write_csv(os.path.join(ROOT, "forecasts/all/future_underreporting", f"{FORECAST_DATE}_full.csv"),
              header, rows)
    return rows


if __name__ == "__main__":
    nrows = build_numbers()
    build_turning_points()
    build_spillover()
    build_underreporting()
    build_late_reporting()

    print("\n--- DRC cumulative CFR (median) sanity ---")
    cum_c = {r[6]: r[8] for r in nrows if r[3] == "DRC" and r[4] == "cases" and r[5] == "cumulative"}
    cum_d = {r[6]: r[8] for r in nrows if r[3] == "DRC" and r[4] == "deaths" and r[5] == "cumulative"}
    for h in HORIZONS:
        print(f"  {h}: {cum_d[h]}/{cum_c[h]} = {cum_d[h] / cum_c[h] * 100:.1f}%")
