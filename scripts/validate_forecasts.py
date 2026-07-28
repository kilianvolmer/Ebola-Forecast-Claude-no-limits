#!/usr/bin/env python3
"""Strict validator: every structural and coherence constraint in the spec."""

import csv
import os
import sys
from datetime import date
from itertools import product

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "forecasts", "all")
STAMP = "2026-07-28"
ANCHOR = "2026-07-26"
HDATES = {"+1": "2026-08-02", "+2": "2026-08-09", "+3": "2026-08-16", "+4": "2026-08-23"}
DFA = {"+1": "7", "+2": "14", "+3": "21", "+4": "28"}
COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]
NEIGHBOURS = ["Republic of the Congo", "Central African Republic", "South Sudan",
              "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya"]
ANCHOR_VALS = {"Democratic Republic of the Congo": {"cases": 3200, "deaths": 1405},
               "Uganda": {"cases": 20, "deaths": 2}}

errs, warns = [], []
def bad(m): errs.append(m)
def warn(m): warns.append(m)

def load(name):
    p = os.path.join(ROOT, name, f"{STAMP}_full.csv")
    with open(p) as fh:
        return list(csv.DictReader(fh)), p

def check_header(rows, path, expected):
    got = list(rows[0].keys())
    if got != expected:
        bad(f"{path}: header mismatch\n  expected {expected}\n  got      {got}")

def asc(r, path, tag):
    v = [float(r[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
    if not all(v[i] <= v[i + 1] for i in range(4)):
        bad(f"{path}: interval not ascending [{tag}]: {v}")

def frame(r, path, has_h=True, has_dfa=True):
    if r["forecast_date"] != STAMP:
        bad(f"{path}: forecast_date {r['forecast_date']} != {STAMP}")
    if r["anchor_date"] != ANCHOR:
        bad(f"{path}: anchor_date {r['anchor_date']} != {ANCHOR}")
    if has_h and r["horizon_date"] != HDATES[r["horizon"]]:
        bad(f"{path}: horizon_date {r['horizon_date']} wrong for {r['horizon']}")
    if has_dfa and r["days_from_anchor"] != DFA[r["horizon"]]:
        bad(f"{path}: days_from_anchor {r['days_from_anchor']} wrong for {r['horizon']}")

# ---------------------------------------------------------------- 1. numbers
rows, path = load("numbers")
check_header(rows, path, ["forecast_date", "anchor_date", "days_from_anchor", "country",
                          "metric", "type", "horizon", "horizon_date",
                          "median", "lo50", "hi50", "lo90", "hi90"])
for c in COUNTRIES:
    n = sum(1 for r in rows if r["country"] == c)
    if n != 16:
        bad(f"numbers: {c} has {n} rows, expected 16")
idx = {}
for r in rows:
    frame(r, path)
    asc(r, path, f"{r['country']}/{r['metric']}/{r['type']}/{r['horizon']}")
    for k in ("median", "lo50", "hi50", "lo90", "hi90"):
        f = float(r[k])
        if f < 0:
            bad(f"numbers: negative {k} in {r}")
        if f != int(f):
            bad(f"numbers: non-integer {k}={r[k]} in {r['country']}/{r['metric']}")
    idx[(r["country"], r["metric"], r["type"], r["horizon"])] = r

for c, m in product(COUNTRIES, ("cases", "deaths")):
    a = ANCHOR_VALS[c][m]
    prev = None
    for h in ("+1", "+2", "+3", "+4"):
        cum = idx[(c, m, "cumulative", h)]
        for k in ("median", "lo50", "hi50", "lo90", "hi90"):
            if float(cum[k]) < a:
                bad(f"numbers: cumulative {c}/{m}/{h} {k}={cum[k]} < anchor {a}")
        if prev and float(cum["median"]) < float(prev["median"]):
            bad(f"numbers: cumulative median decreased {c}/{m} at {h}")
        prev = cum
    # +1 cumulative increment must equal +1 weekly-new exactly
    new1 = idx[(c, m, "new", "+1")]
    cum1 = idx[(c, m, "cumulative", "+1")]
    for k in ("median", "lo50", "hi50", "lo90", "hi90"):
        if abs((float(cum1[k]) - a) - float(new1[k])) > 0.5:
            bad(f"numbers: +1 increment != weekly-new for {c}/{m} at {k}: "
                f"{float(cum1[k]) - a} vs {new1[k]}")
    # cumulative median must equal anchor + running sum of weekly-new medians
    run = a
    for h in ("+1", "+2", "+3", "+4"):
        run += float(idx[(c, m, "new", h)]["median"])
        if abs(run - float(idx[(c, m, "cumulative", h)]["median"])) > 0.5:
            bad(f"numbers: {c}/{m} {h} cumulative median != anchor + sum(new): "
                f"{idx[(c, m, 'cumulative', h)]['median']} vs {run}")
    # ~0 median must not have a zero upper bound
    for h in ("+1", "+2", "+3", "+4"):
        r = idx[(c, m, "new", h)]
        if float(r["median"]) == 0 and float(r["hi90"]) == 0:
            bad(f"numbers: {c}/{m}/new/{h} zero median collapsed hi90 to 0")

# deaths coherent with an in-band CFR, at every MATCHED quantile (pairing
# independent extremes across metrics would be meaningless, but the same
# quantile of each should imply a plausible CFR)
for c in COUNTRIES:
    lo, hi = (0.30, 0.60) if c == "Democratic Republic of the Congo" else (0.05, 0.35)
    for h in ("+1", "+2", "+3", "+4"):
        line = []
        for q in ("lo90", "lo50", "median", "hi50", "hi90"):
            dc = float(idx[(c, "cases", "cumulative", h)][q])
            dd = float(idx[(c, "deaths", "cumulative", h)][q])
            cfr = dd / dc
            if not lo <= cfr <= hi:
                bad(f"numbers: implied cumulative CFR {cfr:.3f} out of band "
                    f"[{lo},{hi}] for {c}/{h} at {q}")
            line.append(f"{q}={cfr:.3f}")
        med_c = float(idx[(c, "cases", "cumulative", h)]["median"])
        med_d = float(idx[(c, "deaths", "cumulative", h)]["median"])
        print(f"  CFR {c[:22]:22s} {h}: {' '.join(line)}   "
              f"(median {med_d:.0f}/{med_c:.0f})")

# ------------------------------------------------------- 2. turning points
rows, path = load("turning_points")
check_header(rows, path, ["forecast_date", "anchor_date", "days_from_anchor", "country",
                          "metric", "event", "horizon", "horizon_date", "probability"])
for c in COUNTRIES:
    n = sum(1 for r in rows if r["country"] == c)
    if n != 40:
        bad(f"turning_points: {c} has {n} rows, expected 40")
tp = {}
for r in rows:
    frame(r, path)
    p = float(r["probability"])
    if not 0.0 < p < 1.0:
        bad(f"turning_points: probability {p} not interior in {r['country']}/"
            f"{r['metric']}/{r['event']}/{r['horizon']}")
    if len(r["probability"].split(".")[-1]) != 2:
        bad(f"turning_points: probability not 2dp: {r['probability']}")
    tp[(r["country"], r["metric"], r["event"], r["horizon"])] = p
for c, m, h in product(COUNTRIES, ("cases", "deaths"), ("+1", "+2", "+3", "+4")):
    cont = tp[(c, m, "continued_trend", h)]
    any_ = tp[(c, m, "any_substantial_change", h)]
    parts = sum(tp[(c, m, e, h)] for e in ("plateau", "peak_decline", "reacceleration"))
    if abs(cont + any_ - 1.0) > 1e-9:
        bad(f"turning_points: continued+any != 1 for {c}/{m}/{h}: {cont}+{any_}")
    if abs(parts - any_) > 1e-9:
        bad(f"turning_points: components != any for {c}/{m}/{h}: {parts} vs {any_}")
for c, h in product(COUNTRIES, ("+1", "+2", "+3", "+4")):
    dch = tp[(c, "deaths", "any_substantial_change", h)]
    cch = tp[(c, "cases", "any_substantial_change", h)]
    if dch > cch + 1e-9:
        bad(f"turning_points: death regime change {dch} > case {cch} for {c}/{h}")

# ---------------------------------------------------------------- 3. spread
rows, path = load("spread")
check_header(rows, path, ["forecast_date", "anchor_date", "days_from_anchor",
                          "source_countries", "neighbour_country", "event",
                          "horizon", "horizon_date", "probability"])
sp = {}
for r in rows:
    frame(r, path)
    if r["source_countries"] != "Democratic Republic of the Congo;Uganda":
        bad(f"spread: unexpected source_countries {r['source_countries']}")
    p = float(r["probability"])
    if not 0.0 < p < 1.0:
        bad(f"spread: probability {p} not interior for {r['neighbour_country']}")
    sp[(r["neighbour_country"], r["event"], r["horizon"])] = p
for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
    n = sum(1 for r in rows if r["neighbour_country"] == nb)
    if n != 8:
        bad(f"spread: {nb} has {n} rows, expected 8")
for nb, ev in product(NEIGHBOURS + ["ANY_NEIGHBOUR"], ("imported_case", "local_transmission")):
    seq = [sp[(nb, ev, f"+{k}")] for k in (1, 2, 3, 4)]
    if any(seq[i] > seq[i + 1] + 1e-9 for i in range(3)):
        bad(f"spread: {nb}/{ev} not non-decreasing: {seq}")
for nb, h in product(NEIGHBOURS + ["ANY_NEIGHBOUR"], ("+1", "+2", "+3", "+4")):
    if sp[(nb, "local_transmission", h)] > sp[(nb, "imported_case", h)] + 1e-9:
        bad(f"spread: local > imported for {nb}/{h}")
for ev, h in product(("imported_case", "local_transmission"), ("+1", "+2", "+3", "+4")):
    ps = [sp[(nb, ev, h)] for nb in NEIGHBOURS]
    prod_ = 1.0
    for p in ps:
        prod_ *= (1 - p)
    expect = 1 - prod_
    got = sp[("ANY_NEIGHBOUR", ev, h)]
    if abs(got - expect) > 0.005:
        bad(f"spread: ANY_NEIGHBOUR {ev}/{h} = {got}, formula gives {expect:.4f}")
    if not (max(ps) - 1e-9 <= got <= sum(ps) + 1e-9):
        bad(f"spread: ANY {got} outside [max {max(ps)}, sum {sum(ps):.3f}] for {ev}/{h}")
    print(f"  ANY {ev:19s} {h}: {got:.2f}   (max {max(ps):.2f}, sum {sum(ps):.2f})")

# -------------------------------------------------------- 4. underreporting
rows, path = load("underreporting")
check_header(rows, path, ["forecast_date", "anchor_date", "country", "metric",
                          "quantity", "median", "lo50", "hi50", "lo90", "hi90"])
for c in COUNTRIES:
    n = sum(1 for r in rows if r["country"] == c)
    if n != 6:
        bad(f"underreporting: {c} has {n} rows, expected 6")
ur = {}
for r in rows:
    if r["forecast_date"] != STAMP or r["anchor_date"] != ANCHOR:
        bad(f"underreporting: frame mismatch in {r}")
    if "horizon" in r or "days_from_anchor" in r:
        bad("underreporting: must not carry horizon/days_from_anchor")
    asc(r, path, f"{r['country']}/{r['metric']}/{r['quantity']}")
    dp = 2 if r["quantity"] == "underreporting_factor" else 3
    for k in ("median", "lo50", "hi50", "lo90", "hi90"):
        if len(r[k].split(".")[-1]) != dp:
            bad(f"underreporting: {r['quantity']} {k}={r[k]} not {dp}dp")
    ur[(r["country"], r["metric"], r["quantity"])] = {
        k: float(r[k]) for k in ("median", "lo50", "hi50", "lo90", "hi90")}
for c, m in product(COUNTRIES, ("cases", "deaths")):
    rr = ur[(c, m, "reporting_rate")]
    urr = ur[(c, m, "underreporting_rate")]
    uf = ur[(c, m, "underreporting_factor")]
    if not 0.0 < rr["median"] <= 1.0:
        bad(f"underreporting: reporting_rate median out of (0,1] for {c}/{m}")
    if rr["hi90"] >= 1.0:
        warn(f"underreporting: reporting_rate hi90 = {rr['hi90']} at/above 1.0 for {c}/{m}")
    # coherence: same underlying distribution, transforms flip the quantiles
    for a, b in (("median", "median"), ("lo50", "hi50"), ("hi50", "lo50"),
                 ("lo90", "hi90"), ("hi90", "lo90")):
        if abs(urr[a] - (1 - rr[b])) > 0.0015:
            bad(f"underreporting: underreporting_rate {a} incoherent for {c}/{m}: "
                f"{urr[a]} vs 1-{rr[b]}={1 - rr[b]:.3f}")
        if abs(uf[a] - 1 / rr[b]) > 0.006:
            bad(f"underreporting: underreporting_factor {a} incoherent for {c}/{m}: "
                f"{uf[a]} vs 1/{rr[b]}={1 / rr[b]:.3f}")
# Uganda underreporting <= DRC underreporting (i.e. reporting_rate >=)
for m in ("cases", "deaths"):
    u = ur[("Uganda", m, "underreporting_rate")]["median"]
    d = ur[("Democratic Republic of the Congo", m, "underreporting_rate")]["median"]
    if u > d:
        bad(f"underreporting: Uganda underreporting {u} > DRC {d} for {m}")
    print(f"  underreporting_rate {m:6s}: DRC {d:.3f}  Uganda {u:.3f}")

# ------------------------------------------------- 5. future underreporting
rows, path = load("future_underreporting")
check_header(rows, path, ["forecast_date", "anchor_date", "current_week_ending",
                          "country", "metric", "quantity", "horizon",
                          "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"])
for c in COUNTRIES:
    n = sum(1 for r in rows if r["country"] == c)
    if n != 18:
        bad(f"future_underreporting: {c} has {n} rows, expected 18")
fu = {}
for r in rows:
    if r["forecast_date"] != STAMP or r["anchor_date"] != ANCHOR:
        bad(f"future_underreporting: frame mismatch in {r}")
    if r["current_week_ending"] != "2026-07-26":
        bad(f"future_underreporting: current_week_ending {r['current_week_ending']}")
    if r["quantity"] == "unreported_this_week":
        if r["horizon"] != "0":
            bad("future_underreporting: unreported_this_week must be horizon 0")
        if r["horizon_week_ending"] != "2026-07-26":
            bad(f"future_underreporting: h0 week_ending {r['horizon_week_ending']}")
    else:
        if r["horizon"] not in HDATES:
            bad(f"future_underreporting: bad horizon {r['horizon']}")
        elif r["horizon_week_ending"] != HDATES[r["horizon"]]:
            bad(f"future_underreporting: week_ending {r['horizon_week_ending']} "
                f"wrong for {r['horizon']}")
    asc(r, path, f"{r['country']}/{r['metric']}/{r['quantity']}/{r['horizon']}")
    for k in ("median", "lo50", "hi50", "lo90", "hi90"):
        v = float(r[k])
        if not 0.0 <= v <= 1.0:
            bad(f"future_underreporting: fraction {k}={v} outside [0,1]")
        if len(r[k].split(".")[-1]) != 3:
            bad(f"future_underreporting: {k}={r[k]} not 3dp")
    fu[(r["country"], r["metric"], r["quantity"], r["horizon"])] = float(r["median"])
for c, m in product(COUNTRIES, ("cases", "deaths")):
    u0 = fu[(c, m, "unreported_this_week", "0")]
    late = [fu[(c, m, "late_report_fraction", f"+{k}")] for k in (1, 2, 3, 4)]
    still = [fu[(c, m, "still_unreported_fraction", f"+{k}")] for k in (1, 2, 3, 4)]
    if abs(u0 - (sum(late) + still[3])) > 0.002:
        bad(f"future_underreporting: {c}/{m} u0={u0} != sum(late)={sum(late):.3f} "
            f"+ still+4={still[3]}")
    for k in range(4):
        expect = u0 - sum(late[:k + 1])
        if abs(still[k] - expect) > 0.002:
            bad(f"future_underreporting: {c}/{m} still+{k + 1}={still[k]} != {expect:.3f}")
    if any(still[i] < still[i + 1] - 1e-9 for i in range(3)):
        bad(f"future_underreporting: {c}/{m} still_unreported not non-increasing: {still}")
    # median residual should converge on the permanent undercount
    perm = ur[(c, m, "underreporting_rate")]["median"]
    if abs(still[3] - perm) > 0.02:
        warn(f"future_underreporting: {c}/{m} still+4={still[3]} vs permanent "
             f"undercount {perm:.3f} (should roughly agree)")
    print(f"  backfill {c[:24]:24s} {m:6s}: u0={u0:.3f} -> still+4={still[3]:.3f} "
          f"(permanent {perm:.3f})")

print()
for w in warns:
    print(f"WARN  {w}")
if errs:
    print(f"\n{len(errs)} ERROR(S):")
    for e in errs:
        print(f"  FAIL  {e}")
    sys.exit(1)
print(f"\nAll checks passed ({len(warns)} warning(s)).")
