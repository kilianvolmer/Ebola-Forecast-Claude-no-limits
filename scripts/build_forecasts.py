#!/usr/bin/env python3
"""
Build the five BDBV (Bundibugyo virus disease) forecast deliverables for the
2026 DRC/Uganda outbreak.

One shared frame per run, five CSVs:
  forecasts/all/numbers/<forecast_date>_full.csv
  forecasts/all/turning_points/<forecast_date>_full.csv
  forecasts/all/spread/<forecast_date>_full.csv
  forecasts/all/underreporting/<forecast_date>_full.csv
  forecasts/all/future_underreporting/<forecast_date>_full.csv

Every quantitative input lives in scripts/runs/run_<YYYY_MM_DD>.py with its
provenance, so any past run stays exactly reproducible. See METHODS.md for the
full reasoning.

Usage:
  python3 scripts/build_forecasts.py                # latest run
  python3 scripts/build_forecasts.py --date 2026-08-04
  python3 scripts/build_forecasts.py --all          # rebuild every run
Validate with scripts/validate_forecasts.py.
"""

import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import runs  # noqa: E402

OUT_ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "forecasts", "all")
HORIZONS = [1, 2, 3, 4]


class Frame:
    """The shared frame, derived once per run and identical across every CSV."""

    def __init__(self, mod):
        self.m = mod
        self.stamp = mod.FORECAST_DATE.isoformat()
        self.anchor_date = mod.ANCHOR_DATE.isoformat()
        self.current_week_ending = mod.CURRENT_WEEK_ENDING.isoformat()
        self.hdates = [d.isoformat() for d in mod.HORIZON_DATES]
        self.dfa = {h: (d - mod.ANCHOR_DATE).days
                    for h, d in zip(HORIZONS, mod.HORIZON_DATES)}
        self.source_countries = ";".join(mod.COUNTRIES)

    def hd(self, h):
        return self.hdates[h - 1]


def ascending(*vals):
    """Enforce lo90 <= lo50 <= median <= hi50 <= hi90 without reordering."""
    out = list(vals)
    for i in range(1, len(out)):
        if out[i] < out[i - 1]:
            out[i] = out[i - 1]
    return out


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"  wrote {os.path.relpath(path)}  ({len(rows)} rows)")


# --------------------------------------------------------------------------
# 1. NUMBERS
# --------------------------------------------------------------------------
def emit_numbers(f):
    m = f.m
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country",
              "metric", "type", "horizon", "horizon_date",
              "median", "lo50", "hi50", "lo90", "hi90"]
    rows = []
    discrete = getattr(m, "DISCRETE_COUNTS", {})
    for country in m.COUNTRIES:
        for metric in ("cases", "deaths"):
            anchor = m.ANCHOR[country][metric]
            for typ in ("new", "cumulative"):
                for h in HORIZONS:
                    if country in discrete:
                        key = "new" if typ == "new" else "increment"
                        lo90, lo50, med, hi50, hi90 = discrete[country][metric][key][h]
                        if typ == "cumulative":
                            lo90, lo50, med, hi50, hi90 = (
                                anchor + lo90, anchor + lo50, anchor + med,
                                anchor + hi50, anchor + hi90)
                    elif typ == "new":
                        med = m.WEEKLY_NEW[country][metric][h]
                        fac = m.WEEKLY_FACTORS[h]
                        lo90, lo50 = round(med * fac["lo90"]), round(med * fac["lo50"])
                        hi50, hi90 = round(med * fac["hi50"]), round(med * fac["hi90"])
                    else:
                        # band on the cumulative INCREMENT, then add the anchor,
                        # so cumulative >= anchor holds at every quantile
                        inc = sum(m.WEEKLY_NEW[country][metric][k]
                                  for k in range(1, h + 1))
                        fac = m.INCREMENT_FACTORS[h]
                        med = anchor + inc
                        lo90 = anchor + round(inc * fac["lo90"])
                        lo50 = anchor + round(inc * fac["lo50"])
                        hi50 = anchor + round(inc * fac["hi50"])
                        hi90 = anchor + round(inc * fac["hi90"])

                    lo90, lo50, med, hi50, hi90 = ascending(lo90, lo50, med, hi50, hi90)
                    vals = [max(0, int(round(v))) for v in (med, lo50, hi50, lo90, hi90)]
                    rows.append([f.stamp, f.anchor_date, f.dfa[h], country, metric,
                                 typ, f"+{h}", f.hd(h), *vals])
    write_csv(os.path.join(OUT_ROOT, "numbers", f"{f.stamp}_full.csv"), header, rows)


# --------------------------------------------------------------------------
# 2. TURNING POINTS
# --------------------------------------------------------------------------
def emit_turning_points(f):
    m = f.m
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country",
              "metric", "event", "horizon", "horizon_date", "probability"]
    rows = []
    for country in m.COUNTRIES:
        for metric in ("cases", "deaths"):
            for h in HORIZONS:
                reacc, plat, peak = m.TURNING[country][metric][h]
                any_change = round(reacc + plat + peak, 2)
                cont = round(1.0 - any_change, 2)
                for event, p in (("continued_trend", cont),
                                 ("any_substantial_change", any_change),
                                 ("plateau", plat),
                                 ("peak_decline", peak),
                                 ("reacceleration", reacc)):
                    rows.append([f.stamp, f.anchor_date, f.dfa[h], country, metric,
                                 event, f"+{h}", f.hd(h), f"{p:.2f}"])
    write_csv(os.path.join(OUT_ROOT, "turning_points", f"{f.stamp}_full.csv"),
              header, rows)


# --------------------------------------------------------------------------
# 3. SPREAD
# --------------------------------------------------------------------------
def emit_spread(f):
    m = f.m
    header = ["forecast_date", "anchor_date", "days_from_anchor",
              "source_countries", "neighbour_country", "event",
              "horizon", "horizon_date", "probability"]
    rows = []
    for nb in m.NEIGHBOURS:
        imported, local = m.SPREAD[nb]
        for event, series in (("imported_case", imported),
                              ("local_transmission", local)):
            for h in HORIZONS:
                rows.append([f.stamp, f.anchor_date, f.dfa[h], f.source_countries,
                             nb, event, f"+{h}", f.hd(h), f"{series[h]:.2f}"])
    # ANY_NEIGHBOUR = 1 - prod(1 - p_i), per event per horizon
    for event, idx in (("imported_case", 0), ("local_transmission", 1)):
        for h in HORIZONS:
            prod = 1.0
            for nb in m.NEIGHBOURS:
                prod *= (1.0 - m.SPREAD[nb][idx][h])
            rows.append([f.stamp, f.anchor_date, f.dfa[h], f.source_countries,
                         "ANY_NEIGHBOUR", event, f"+{h}", f.hd(h),
                         f"{1.0 - prod:.2f}"])
    write_csv(os.path.join(OUT_ROOT, "spread", f"{f.stamp}_full.csv"), header, rows)


# --------------------------------------------------------------------------
# 4. UNDERREPORTING (present-state nowcast, no horizons)
# --------------------------------------------------------------------------
def emit_underreporting(f):
    m = f.m
    header = ["forecast_date", "anchor_date", "country", "metric", "quantity",
              "median", "lo50", "hi50", "lo90", "hi90"]
    rows = []
    for country in m.COUNTRIES:
        for metric in ("cases", "deaths"):
            lo90, lo50, med, hi50, hi90 = m.REPORTING_RATE[country][metric]
            # reporting_rate: as given
            rr = (med, lo50, hi50, lo90, hi90)
            # underreporting_rate = 1 - rr, and factor = 1/rr: both transforms are
            # monotone DECREASING, so the quantiles flip
            ur = (1 - med, 1 - hi50, 1 - lo50, 1 - hi90, 1 - lo90)
            uf = (1 / med, 1 / hi50, 1 / lo50, 1 / hi90, 1 / lo90)
            for quantity, vals, dp in (("reporting_rate", rr, 3),
                                       ("underreporting_rate", ur, 3),
                                       ("underreporting_factor", uf, 2)):
                mm, l50, h50, l90, h90 = vals
                l90, l50, mm, h50, h90 = ascending(l90, l50, mm, h50, h90)
                rows.append([f.stamp, f.anchor_date, country, metric, quantity,
                             f"{mm:.{dp}f}", f"{l50:.{dp}f}", f"{h50:.{dp}f}",
                             f"{l90:.{dp}f}", f"{h90:.{dp}f}"])
    write_csv(os.path.join(OUT_ROOT, "underreporting", f"{f.stamp}_full.csv"),
              header, rows)


# --------------------------------------------------------------------------
# 5. FUTURE UNDERREPORTING (recent-week backfill)
# --------------------------------------------------------------------------
def emit_future_underreporting(f):
    m = f.m
    header = ["forecast_date", "anchor_date", "current_week_ending", "country",
              "metric", "quantity", "horizon", "horizon_week_ending",
              "median", "lo50", "hi50", "lo90", "hi90"]
    rows = []
    for country in m.COUNTRIES:
        for metric in ("cases", "deaths"):
            rr = m.REPORTING_RATE[country][metric][2]      # median reporting rate
            trunc = m.TRUNC_PROFILE[country][metric]
            # fraction of the week's TRUE count still unreported after k weeks.
            # Composing the two effects multiplicatively makes every coherence
            # identity hold by construction, and makes still_unreported_+4
            # converge on the permanent undercount from deliverable 4.
            still = {k: 1.0 - trunc[k] * rr for k in range(0, 5)}
            u0 = still[0]
            late = {k: still[k - 1] - still[k] for k in range(1, 5)}

            def emit(quantity, horizon, week_ending, med, fac):
                lo90, lo50 = med * fac["lo90"], med * fac["lo50"]
                hi50, hi90 = med * fac["hi50"], med * fac["hi90"]
                lo90, lo50, mm, hi50, hi90 = ascending(lo90, lo50, med, hi50, hi90)
                clip = lambda v: min(1.0, max(0.0, v))
                rows.append([f.stamp, f.anchor_date, f.current_week_ending,
                             country, metric, quantity, horizon, week_ending,
                             f"{clip(mm):.3f}", f"{clip(lo50):.3f}",
                             f"{clip(hi50):.3f}", f"{clip(lo90):.3f}",
                             f"{clip(hi90):.3f}"])

            emit("unreported_this_week", "0", f.current_week_ending,
                 u0, m.LATE_FACTORS["u0"])
            for h in HORIZONS:
                emit("late_report_fraction", f"+{h}", f.hd(h),
                     late[h], m.LATE_FACTORS["late"][h])
            for h in HORIZONS:
                emit("still_unreported_fraction", f"+{h}", f.hd(h),
                     still[h], m.LATE_FACTORS["still"][h])
    write_csv(os.path.join(OUT_ROOT, "future_underreporting", f"{f.stamp}_full.csv"),
              header, rows)


def build(stamp):
    print(f"run {stamp}:")
    f = Frame(runs.load(stamp))
    emit_numbers(f)
    emit_turning_points(f)
    emit_spread(f)
    emit_underreporting(f)
    emit_future_underreporting(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="run stamp YYYY-MM-DD (default: latest)")
    ap.add_argument("--all", action="store_true", help="rebuild every run")
    a = ap.parse_args()
    if a.all:
        for stamp in runs.available():
            build(stamp)
    else:
        build(a.date or runs.latest())


if __name__ == "__main__":
    main()
