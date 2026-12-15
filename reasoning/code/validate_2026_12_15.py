#!/usr/bin/env python3
"""Self-check for the 2026-12-15 BDBV forecast deliverables.

Checks every structural and coherence constraint the task specification lists,
against the five emitted CSVs. Exits non-zero on any violation.

    python3 reasoning/code/validate_2026_12_15.py
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "forecasts", "all")

sys.path.insert(0, HERE)
from bdbv_model import QUANTILE_COLS  # noqa: E402
import run_2026_12_15 as R  # noqa: E402

HK = ["+1", "+2", "+3", "+4"]
errs = []


def bad(m):
    errs.append(m)


def load(name):
    p = os.path.join(OUT, name, "%s_full.csv" % R.FORECAST_DATE)
    with open(p) as fh:
        rows = list(csv.DictReader(fh))
    with open(p) as fh:
        header = next(csv.reader(fh))
    return rows, header, os.path.relpath(p, ROOT)


def asc(r, tag, path):
    v = [float(r[k]) for k in QUANTILE_COLS]
    for i in range(len(v) - 1):
        if v[i] > v[i + 1] + 1e-9:
            bad("%s: interval not ascending [%s] at %s->%s: %s > %s"
                % (path, tag, QUANTILE_COLS[i], QUANTILE_COLS[i + 1], v[i], v[i + 1]))
            break


def dp_ok(r, cols, dp, tag, path):
    for c in cols:
        s = r[c]
        if "." not in s or len(s.split(".")[1]) != dp:
            bad("%s: %s not to %d dp [%s]: %r" % (path, c, dp, tag, s))


FRAME = dict(forecast_date=R.FORECAST_DATE, anchor_date=R.ANCHOR_DATE)
HDATE = {"+%d" % h: d for h, d in zip((1, 2, 3, 4), R.HORIZON_DATES)}
DFA = {"+%d" % h: str(d) for h, d in zip((1, 2, 3, 4), R.DAYS_FROM_ANCHOR)}


def frame(r, path, horizons=True):
    for k, v in FRAME.items():
        if r[k] != v:
            bad("%s: %s=%r != %r" % (path, k, r[k], v))
    if horizons:
        if r["horizon_date"] != HDATE[r["horizon"]]:
            bad("%s: horizon_date %s wrong for %s" % (path, r["horizon_date"],
                                                      r["horizon"]))
        if r["days_from_anchor"] != DFA[r["horizon"]]:
            bad("%s: days_from_anchor %s wrong for %s"
                % (path, r["days_from_anchor"], r["horizon"]))


# ------------------------------------------------------------------ numbers
rows, header, path = load("numbers")
exp = (["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
        "type", "horizon", "horizon_date"] + QUANTILE_COLS)
if header != exp:
    bad("%s: header mismatch\n  expected %s\n  got      %s" % (path, exp, header))
if len(rows) != 16:
    bad("%s: %d rows, expected 16" % (path, len(rows)))
num = {}
for r in rows:
    frame(r, path)
    if r["country"] != R.COUNTRY:
        bad("%s: country %r" % (path, r["country"]))
    tag = "%s/%s/%s" % (r["metric"], r["type"], r["horizon"])
    asc(r, tag, path)
    for c in QUANTILE_COLS:
        v = float(r[c])
        if v < 0:
            bad("%s: negative %s [%s]" % (path, c, tag))
        if v != int(v):
            bad("%s: non-integer %s=%s [%s]" % (path, c, r[c], tag))
    num[(r["metric"], r["type"], r["horizon"])] = r

for metric in ("cases", "deaths"):
    a = R.ANCHOR[metric]
    prev = None
    for h in HK:
        cum = num[(metric, "cumulative", h)]
        for c in QUANTILE_COLS:
            if float(cum[c]) < a:
                bad("%s: cumulative %s/%s %s=%s < anchor %d"
                    % (path, metric, h, c, cum[c], a))
        if prev is not None:
            for c in QUANTILE_COLS:
                if float(cum[c]) < float(prev[c]) - 1e-9:
                    bad("%s: cumulative %s decreased across horizons at %s (%s)"
                        % (path, metric, c, h))
        prev = cum
    n1, c1 = num[(metric, "new", "+1")], num[(metric, "cumulative", "+1")]
    for c in QUANTILE_COLS:
        if abs((float(c1[c]) - a) - float(n1[c])) > 0.5:
            bad("%s: +1 cumulative != anchor + +1 new for %s at %s: %s vs %s"
                % (path, metric, c, float(c1[c]) - a, n1[c]))

# ---------------------------------------------------------- turning points
rows, header, path = load("turning_points")
exp = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
       "event", "horizon", "horizon_date", "probability"]
if header != exp:
    bad("%s: header mismatch\n  expected %s\n  got      %s" % (path, exp, header))
if len(rows) != 40:
    bad("%s: %d rows, expected 40" % (path, len(rows)))
tp = {}
for r in rows:
    frame(r, path)
    p = float(r["probability"])
    if not (0.0 <= p <= 1.0):
        bad("%s: probability %s out of [0,1]" % (path, r["probability"]))
    if len(r["probability"].split(".")[1]) != 2:
        bad("%s: probability not 2 dp: %r" % (path, r["probability"]))
    tp[(r["metric"], r["event"], r["horizon"])] = p
for metric in ("cases", "deaths"):
    for h in HK:
        cont = tp[(metric, "continued_trend", h)]
        anyc = tp[(metric, "any_substantial_change", h)]
        comp = (tp[(metric, "plateau", h)] + tp[(metric, "peak_decline", h)]
                + tp[(metric, "reacceleration", h)])
        if abs(cont + anyc - 1.0) > 1e-9:
            bad("%s: continued+any != 1 for %s/%s (%.2f + %.2f)"
                % (path, metric, h, cont, anyc))
        if abs(comp - anyc) > 1e-9:
            bad("%s: components sum %.2f != any %.2f for %s/%s"
                % (path, comp, anyc, metric, h))

# ------------------------------------------------------------------- spread
rows, header, path = load("spread")
exp = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
       "neighbour_country", "event", "horizon", "horizon_date", "probability"]
if header != exp:
    bad("%s: header mismatch\n  expected %s\n  got      %s" % (path, exp, header))
if len(rows) != 80:
    bad("%s: %d rows, expected 80" % (path, len(rows)))
sp = {}
for r in rows:
    frame(r, path)
    if r["source_countries"] != R.SOURCE_COUNTRIES:
        bad("%s: source_countries %r" % (path, r["source_countries"]))
    if len(r["probability"].split(".")[1]) != 3:
        bad("%s: probability not 3 dp: %r" % (path, r["probability"]))
    sp[(r["neighbour_country"], r["event"], r["horizon"])] = float(r["probability"])
names = set(k[0] for k in sp)
if names != set(R.NEIGHBOURS) | {"ANY_NEIGHBOUR"}:
    bad("%s: neighbour set mismatch: %s" % (path, sorted(names)))
for nb in list(R.NEIGHBOURS) + ["ANY_NEIGHBOUR"]:
    for ev in ("imported_case", "local_transmission"):
        series = [sp[(nb, ev, h)] for h in HK]
        for i in range(3):
            if series[i] > series[i + 1] + 1e-9:
                bad("%s: %s/%s not non-decreasing: %s" % (path, nb, ev, series))
                break
    for h in HK:
        if sp[(nb, "local_transmission", h)] > sp[(nb, "imported_case", h)] + 1e-9:
            bad("%s: local > imported for %s at %s" % (path, nb, h))
for ev in ("imported_case", "local_transmission"):
    for h in HK:
        ps = [sp[(nb, ev, h)] for nb in R.NEIGHBOURS]
        any_p = sp[("ANY_NEIGHBOUR", ev, h)]
        if not (max(ps) - 1e-9 <= any_p <= min(1.0, sum(ps)) + 1e-9):
            bad("%s: ANY bound violated %s/%s: max=%.3f any=%.3f sum=%.3f"
                % (path, ev, h, max(ps), any_p, sum(ps)))

# ----------------------------------------------------------- underreporting
rows, header, path = load("underreporting")
exp = (["forecast_date", "anchor_date", "country", "metric", "quantity"]
       + QUANTILE_COLS)
if header != exp:
    bad("%s: header mismatch\n  expected %s\n  got      %s" % (path, exp, header))
if len(rows) != 6:
    bad("%s: %d rows, expected 6" % (path, len(rows)))
ur = {}
for r in rows:
    frame(r, path, horizons=False)
    tag = "%s/%s" % (r["metric"], r["quantity"])
    asc(r, tag, path)
    dp_ok(r, QUANTILE_COLS, 2 if r["quantity"] == "underreporting_factor" else 3,
          tag, path)
    ur[(r["metric"], r["quantity"])] = {c: float(r[c]) for c in QUANTILE_COLS}
REV = {"lo90": "hi90", "lo80": "hi80", "lo70": "hi70", "lo60": "hi60",
       "lo50": "hi50", "lo40": "hi40", "lo30": "hi30", "lo20": "hi20",
       "lo10": "hi10", "median": "median", "hi10": "lo10", "hi20": "lo20",
       "hi30": "lo30", "hi40": "lo40", "hi50": "lo50", "hi60": "lo60",
       "hi70": "lo70", "hi80": "lo80", "hi90": "lo90"}
for metric in ("cases", "deaths"):
    rr = ur[(metric, "reporting_rate")]
    urr = ur[(metric, "underreporting_rate")]
    uf = ur[(metric, "underreporting_factor")]
    for c in QUANTILE_COLS:
        if not (0.0 < rr[c] <= 1.0):
            bad("%s: reporting_rate %s=%s outside (0,1]" % (path, c, rr[c]))
        # Tolerances are the DOUBLE-ROUNDING budget, not slack: the published
        # reporting_rate is itself rounded to 3 dp, so recomputing a transform
        # from the printed value cannot reproduce a transform of the exact one
        # to better than the rounding of both.
        r = rr[REV[c]]
        if abs(urr[c] - (1 - r)) > 1.1e-3:        # 5e-4 (rate) + 5e-4 (rr)
            bad("%s: underreporting_rate %s/%s=%.3f != 1-rr[%s]=%.3f"
                % (path, metric, c, urr[c], REV[c], 1 - r))
        tol = 5.1e-3 + 5e-4 / (r * r)             # 5e-3 (factor) + d(1/r)
        if abs(uf[c] - 1 / r) > tol:
            bad("%s: underreporting_factor %s/%s=%.2f != 1/rr[%s]=%.2f "
                "(tol %.4f)" % (path, metric, c, uf[c], REV[c], 1 / r, tol))

# ---------------------------------------------------------- late reporting
rows, header, path = load("future_underreporting")
exp = (["forecast_date", "anchor_date", "current_week_ending", "country",
        "metric", "quantity", "horizon", "horizon_week_ending"] + QUANTILE_COLS)
if header != exp:
    bad("%s: header mismatch\n  expected %s\n  got      %s" % (path, exp, header))
if len(rows) != 18:
    bad("%s: %d rows, expected 18" % (path, len(rows)))
lr = {}
for r in rows:
    if r["forecast_date"] != R.FORECAST_DATE or r["anchor_date"] != R.ANCHOR_DATE:
        bad("%s: frame mismatch in %s" % (path, r["quantity"]))
    if r["current_week_ending"] != R.CURRENT_WEEK_ENDING:
        bad("%s: current_week_ending %r" % (path, r["current_week_ending"]))
    tag = "%s/%s/%s" % (r["metric"], r["quantity"], r["horizon"])
    asc(r, tag, path)
    dp_ok(r, QUANTILE_COLS, 3, tag, path)
    for c in QUANTILE_COLS:
        if not (0.0 <= float(r[c]) <= 1.0):
            bad("%s: fraction out of [0,1] [%s] %s=%s" % (path, tag, c, r[c]))
    lr[(r["metric"], r["quantity"], r["horizon"])] = {c: float(r[c])
                                                      for c in QUANTILE_COLS}
    if r["quantity"] == "unreported_this_week":
        if r["horizon"] != "0" or r["horizon_week_ending"] != R.CURRENT_WEEK_ENDING:
            bad("%s: unreported_this_week horizon/week wrong" % path)
    else:
        if r["horizon_week_ending"] != HDATE[r["horizon"]]:
            bad("%s: horizon_week_ending %s wrong for %s"
                % (path, r["horizon_week_ending"], r["horizon"]))
for metric in ("cases", "deaths"):
    u0 = lr[(metric, "unreported_this_week", "0")]
    for c in QUANTILE_COLS:
        prev = None
        for h in HK:
            v = lr[(metric, "still_unreported_fraction", h)][c]
            if v > u0[c] + 1e-9:
                bad("%s: still_unreported %s/%s/%s=%.3f > u0=%.3f"
                    % (path, metric, h, c, v, u0[c]))
            if prev is not None and v > prev + 1e-9:
                bad("%s: still_unreported not non-increasing %s/%s at %s"
                    % (path, metric, h, c))
            prev = v

# ------------------------------------------------------- shared-frame check
stamps = set()
for name in ("numbers", "turning_points", "spread", "underreporting",
             "future_underreporting"):
    rows, _, _ = load(name)
    for r in rows:
        stamps.add((r["forecast_date"], r["anchor_date"]))
if stamps != {(R.FORECAST_DATE, R.ANCHOR_DATE)}:
    bad("shared frame not identical across CSVs: %s" % sorted(stamps))

# ------------------------------------------------------------------ report
if errs:
    print("FAILED (%d):" % len(errs))
    for e in errs:
        print("  -", e)
    sys.exit(1)
print("All structural and coherence checks passed "
      "(16 + 40 + 80 + 6 + 18 = 160 rows).")
