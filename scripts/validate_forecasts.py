#!/usr/bin/env python3
"""Validate all five BDBV forecast CSVs against the deliverable spec."""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD, AD = "2026-07-24", "2026-07-19"
HD = {"+1": "2026-07-26", "+2": "2026-08-02", "+3": "2026-08-09", "+4": "2026-08-16"}
DFA = {"+1": 7, "+2": 14, "+3": 21, "+4": 28}
ANCHOR = {"DRC": {"cases": 2473, "deaths": 999}, "Uganda": {"cases": 20, "deaths": 2}}
NEI = ["Republic of the Congo", "Central African Republic", "South Sudan", "Rwanda",
       "Burundi", "Tanzania", "Zambia", "Angola", "Kenya"]

errs, oks = [], []
def chk(cond, msg):
    (oks if cond else errs).append(msg)

def load(p):
    with open(os.path.join(ROOT, p)) as f:
        return list(csv.DictReader(f))

def asc(r, keys=("lo90", "lo50", "median", "hi50", "hi90")):
    v = [float(r[k]) for k in keys]
    return all(v[i] <= v[i + 1] + 1e-9 for i in range(len(v) - 1))

# ---- shared-frame consistency across all files ----
files = {
    "numbers": "forecasts/all/numbers/2026-07-24_full.csv",
    "turning_points": "forecasts/all/turning_points/2026-07-24_full.csv",
    "spread": "forecasts/all/spread/2026-07-24_full.csv",
    "underreporting": "forecasts/all/underreporting/2026-07-24_full.csv",
    "future_underreporting": "forecasts/all/future_underreporting/2026-07-24_full.csv",
}
data = {k: load(v) for k, v in files.items()}
for name, rows in data.items():
    for r in rows:
        chk(r["forecast_date"] == FD, f"{name}: forecast_date {r['forecast_date']}")
        chk(r["anchor_date"] == AD, f"{name}: anchor_date {r['anchor_date']}")
        if "days_from_anchor" in r and r.get("horizon") in DFA:
            chk(int(r["days_from_anchor"]) == DFA[r["horizon"]], f"{name}: dfa mismatch {r}")
        if r.get("horizon") in HD and "horizon_date" in r:
            chk(r["horizon_date"] == HD[r["horizon"]], f"{name}: horizon_date {r}")

# ---- 1. NUMBERS ----
N = data["numbers"]
for c in ["DRC", "Uganda"]:
    cr = [r for r in N if r["country"] == c]
    chk(len(cr) == 16, f"numbers: {c} has {len(cr)} rows (want 16)")
for r in N:
    chk(asc(r), f"numbers not ascending: {r['country']} {r['metric']} {r['type']} {r['horizon']}")
    for k in ["median", "lo50", "hi50", "lo90", "hi90"]:
        v = float(r[k]); chk(v >= 0 and v == int(v), f"numbers non-neg-int: {r['country']} {r['metric']} {k}={r[k]}")
# cumulative >= anchor; cumulative = anchor + running sum of weekly-new medians
for c in ["DRC", "Uganda"]:
    for m in ["cases", "deaths"]:
        newm = {r["horizon"]: int(r["median"]) for r in N if r["country"] == c and r["metric"] == m and r["type"] == "new"}
        cumm = {r["horizon"]: int(r["median"]) for r in N if r["country"] == c and r["metric"] == m and r["type"] == "cumulative"}
        run = ANCHOR[c][m]
        for h in ["+1", "+2", "+3", "+4"]:
            run += newm[h]
            chk(cumm[h] == run, f"numbers cum!=anchor+sum(new): {c} {m} {h} cum={cumm[h]} exp={run}")
        for h in ["+1", "+2", "+3", "+4"]:
            for k in ["lo90", "lo50", "median", "hi50", "hi90"]:
                cv = [float(r[k]) for r in N if r["country"] == c and r["metric"] == m and r["type"] == "cumulative" and r["horizon"] == h][0]
                chk(cv >= ANCHOR[c][m] - 1e-9, f"numbers cum<anchor: {c} {m} {h} {k}={cv}")
# in-band CFR on cumulative medians (DRC)
for h in ["+1", "+2", "+3", "+4"]:
    cc = [int(r["median"]) for r in N if r["country"] == "DRC" and r["metric"] == "cases" and r["type"] == "cumulative" and r["horizon"] == h][0]
    dd = [int(r["median"]) for r in N if r["country"] == "DRC" and r["metric"] == "deaths" and r["type"] == "cumulative" and r["horizon"] == h][0]
    chk(0.30 <= dd / cc <= 0.50, f"numbers DRC CFR out of band {h}: {dd/cc:.3f}")
# ~0 median upper bound not collapsed (Uganda new)
for r in N:
    if r["country"] == "Uganda" and r["type"] == "new" and r["metric"] == "cases":
        chk(float(r["hi90"]) > 0, f"numbers Uganda new cases hi90 collapsed at {r['horizon']}")

# ---- 2. TURNING POINTS ----
T = data["turning_points"]
for c in ["DRC", "Uganda"]:
    chk(len([r for r in T if r["country"] == c]) == 40, f"tp: {c} row count")
for c in ["DRC", "Uganda"]:
    for m in ["cases", "deaths"]:
        for h in ["+1", "+2", "+3", "+4"]:
            g = {r["event"]: float(r["probability"]) for r in T if r["country"] == c and r["metric"] == m and r["horizon"] == h}
            chk(abs(g["continued_trend"] + g["any_substantial_change"] - 1.0) < 1e-9, f"tp sum!=1 {c} {m} {h}")
            chk(abs(g["any_substantial_change"] - (g["plateau"] + g["peak_decline"] + g["reacceleration"])) < 1e-9, f"tp any!=sum {c} {m} {h}")
            for e, p in g.items():
                chk(0.0 < p < 1.0, f"tp not interior {c} {m} {h} {e}={p}")
for c in ["DRC", "Uganda"]:
    for h in ["+1", "+2", "+3", "+4"]:
        dc = [float(r["probability"]) for r in T if r["country"] == c and r["metric"] == "cases" and r["horizon"] == h and r["event"] == "any_substantial_change"][0]
        dd = [float(r["probability"]) for r in T if r["country"] == c and r["metric"] == "deaths" and r["horizon"] == h and r["event"] == "any_substantial_change"][0]
        chk(dd <= dc + 1e-9, f"tp death change>case change {c} {h}: {dd}>{dc}")
# 2 dp check
for r in T:
    chk(len(r["probability"].split(".")[-1]) == 2, f"tp not 2dp: {r['probability']}")

# ---- 3. SPREAD ----
S = data["spread"]
for n in NEI:
    chk(len([r for r in S if r["neighbour_country"] == n]) == 8, f"spread: {n} row count")
chk(len([r for r in S if r["neighbour_country"] == "ANY_NEIGHBOUR"]) == 8, "spread: ANY row count")
for r in S:
    chk(r["source_countries"] == "DRC;Uganda", f"spread source {r['source_countries']}")
    chk(0.0 < float(r["probability"]) < 1.0, f"spread not interior {r['neighbour_country']} {r['event']} {r['horizon']}={r['probability']}")
# non-decreasing across horizons; local <= imported
for n in NEI + ["ANY_NEIGHBOUR"]:
    for ev in ["imported_case", "local_transmission"]:
        seq = [float([r for r in S if r["neighbour_country"] == n and r["event"] == ev and r["horizon"] == h][0]["probability"]) for h in ["+1", "+2", "+3", "+4"]]
        chk(all(seq[i] <= seq[i + 1] + 1e-9 for i in range(3)), f"spread not non-decreasing {n} {ev}: {seq}")
    for h in ["+1", "+2", "+3", "+4"]:
        imp = float([r for r in S if r["neighbour_country"] == n and r["event"] == "imported_case" and r["horizon"] == h][0]["probability"])
        loc = float([r for r in S if r["neighbour_country"] == n and r["event"] == "local_transmission" and r["horizon"] == h][0]["probability"])
        chk(loc <= imp + 1e-9, f"spread local>imported {n} {h}: {loc}>{imp}")
# ANY = 1-prod(1-p), bounds
for ev in ["imported_case", "local_transmission"]:
    for h in ["+1", "+2", "+3", "+4"]:
        ps = [float([r for r in S if r["neighbour_country"] == n and r["event"] == ev and r["horizon"] == h][0]["probability"]) for n in NEI]
        anyp = float([r for r in S if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == ev and r["horizon"] == h][0]["probability"])
        exp = 1.0 - __import__("math").prod(1 - p for p in ps)
        chk(abs(anyp - exp) <= 1e-3, f"spread ANY!=formula {ev} {h}: {anyp} vs {exp:.4f}")
        chk(max(ps) - 1e-9 <= anyp <= sum(ps) + 1e-9, f"spread ANY bounds {ev} {h}")

# ---- 4. UNDERREPORTING ----
U = data["underreporting"]
for c in ["DRC", "Uganda"]:
    chk(len([r for r in U if r["country"] == c]) == 6, f"under: {c} row count")
for r in U:
    chk(asc(r), f"under not ascending {r['country']} {r['metric']} {r['quantity']}")
for c in ["DRC", "Uganda"]:
    for m in ["cases", "deaths"]:
        g = {r["quantity"]: r for r in U if r["country"] == c and r["metric"] == m}
        rr, ur, uf = g["reporting_rate"], g["underreporting_rate"], g["underreporting_factor"]
        # coherence across same quantiles
        chk(abs(float(rr["median"]) + float(ur["median"]) - 1) < 1e-6, f"under rr+ur!=1 {c} {m}")
        chk(abs(float(ur["lo90"]) - (1 - float(rr["hi90"]))) < 1e-6, f"under ur.lo90 {c} {m}")
        chk(abs(float(ur["hi90"]) - (1 - float(rr["lo90"]))) < 1e-6, f"under ur.hi90 {c} {m}")
        chk(abs(float(uf["median"]) - 1 / float(rr["median"])) < 1e-2, f"under uf.median {c} {m}")
        chk(abs(float(uf["lo90"]) - 1 / float(rr["hi90"])) < 1e-2, f"under uf.lo90 {c} {m}")
        chk(abs(float(uf["hi90"]) - 1 / float(rr["lo90"])) < 1e-2, f"under uf.hi90 {c} {m}")
        chk(0 < float(rr["median"]) <= 1, f"under rr range {c} {m}")
        # dp
        chk(all(len(rr[k].split(".")[-1]) == 3 for k in ["median", "lo50", "hi50", "lo90", "hi90"]), f"under rr not 3dp {c} {m}")
        chk(all(len(uf[k].split(".")[-1]) == 2 for k in ["median", "lo50", "hi50", "lo90", "hi90"]), f"under uf not 2dp {c} {m}")
# Uganda underreporting <= DRC
for m in ["cases", "deaths"]:
    ug = float([r for r in U if r["country"] == "Uganda" and r["metric"] == m and r["quantity"] == "underreporting_rate"][0]["median"])
    dr = float([r for r in U if r["country"] == "DRC" and r["metric"] == m and r["quantity"] == "underreporting_rate"][0]["median"])
    chk(ug <= dr, f"under Uganda>DRC underreporting {m}: {ug}>{dr}")
# rarely reporting_rate = 1.0 -> none exactly 1.0
for r in U:
    if r["quantity"] == "reporting_rate":
        chk(all(float(r[k]) < 1.0 for k in ["median", "lo50", "hi50", "lo90", "hi90"]), f"under rr=1.0 {r['country']} {r['metric']}")

# ---- 5. LATE-REPORTING ----
L = data["future_underreporting"]
for c in ["DRC", "Uganda"]:
    chk(len([r for r in L if r["country"] == c]) == 18, f"late: {c} row count")
for r in L:
    chk(asc(r), f"late not ascending {r['country']} {r['metric']} {r['quantity']} {r['horizon']}")
    for k in ["median", "lo50", "hi50", "lo90", "hi90"]:
        chk(0 <= float(r[k]) <= 1, f"late frac out [0,1] {r['country']} {r['metric']} {r['quantity']} {k}")
        chk(len(r[k].split(".")[-1]) == 3, f"late not 3dp {r[k]}")
for c in ["DRC", "Uganda"]:
    for m in ["cases", "deaths"]:
        u0 = float([r for r in L if r["country"] == c and r["metric"] == m and r["quantity"] == "unreported_this_week"][0]["median"])
        late = [float([r for r in L if r["country"] == c and r["metric"] == m and r["quantity"] == "late_report_fraction" and r["horizon"] == h][0]["median"]) for h in ["+1", "+2", "+3", "+4"]]
        still = [float([r for r in L if r["country"] == c and r["metric"] == m and r["quantity"] == "still_unreported_fraction" and r["horizon"] == h][0]["median"]) for h in ["+1", "+2", "+3", "+4"]]
        chk(abs(u0 - (sum(late) + still[-1])) < 1e-6, f"late coherence u0!=sum {c} {m}: {u0} vs {sum(late)+still[-1]}")
        run = u0
        for k in range(4):
            run -= late[k]
            chk(abs(still[k] - run) < 1e-6, f"late still!=u0-cumsum {c} {m} +{k+1}: {still[k]} vs {run}")
        chk(all(still[i] >= still[i + 1] - 1e-9 for i in range(3)), f"late still not non-increasing {c} {m}: {still}")
    chk(len([r for r in L if r["country"] == c and r["quantity"] == "unreported_this_week"]) == 2, f"late u0 count {c}")

print(f"PASSED: {len(oks)} checks")
if errs:
    print(f"\nFAILED: {len(errs)}")
    for e in errs[:60]:
        print("  X", e)
else:
    print("ALL CONSTRAINTS SATISFIED ✓")
