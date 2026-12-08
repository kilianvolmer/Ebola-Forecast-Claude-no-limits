#!/usr/bin/env python3
"""Monte-Carlo engine for the five BDBV forecast deliverables.

Pure Python standard library only (no numpy/scipy), fixed seed, so any reader
can reproduce every published CSV value exactly with `python3 run_<date>.py`.

ONE joint simulation drives four of the five deliverables:

    * NUMBERS         quantiles of weekly-new and cumulative reported confirmed
                      counts, taken from the same N paths, so cumulative =
                      anchor + sum(new) holds ON EVERY PATH (quantiles of
                      course do not add).
    * TURNING POINTS  each path's reported new-case / new-death series is
                      classified into exactly one of four regimes and the path
                      weights are summed - i.e. the regime probabilities ARE the
                      Numbers distribution, re-read.
    * SPREAD          per-neighbour weekly importation hazards are scaled by the
                      SAME simulated DRC incidence path, so a path on which the
                      DRC epidemic reaccelerates is also a path on which every
                      neighbour's importation hazard is higher. That shared
                      driver is the dependence assumption behind ANY_NEIGHBOUR,
                      which is computed as the path-fraction with >=1 neighbour
                      event rather than from an independence product.
    * LATE REPORTING  a delay distribution is drawn per scenario and the three
                      reported quantities are computed on each scenario, so the
                      spec's identities hold exactly per scenario and only
                      approximately after quantiles are taken.

UNDERREPORTING is a separate present-state nowcast: one reporting-rate
distribution per metric, from which the other two quantities are exact monotone
transforms. It is linked to late reporting through the reconciliation
`reporting_rate * (1 - still_unreported_+k)` reported in the methods file, and
to Numbers through the stable-ascertainment assumption stated there.

The model itself:

  Weekly-new reported confirmed CASES, in logs, for horizon k = 1..4

      g_k      = G_LONG + (d - G_LONG) * PHI**(k-1)          persistent drift,
                                                             mean-reverting to
                                                             G_LONG
      d        ~ Normal(MU_DRIFT, TAU_DRIFT)                  path-level regime
      log L_k  = log L_{k-1} + g_k + eta_k,  eta ~ N(0, SIGMA_LEVEL)
      C_k      ~ NegBin(mean = L_k, log-sd inflation SIGMA_OBS)  reported count

  Weekly-new reported confirmed DEATHS are tied to cases through the REPORTED
  death-to-case ratio, not modelled independently, so the reported CFR stays
  inside its historical band by construction:

      R        ~ LogNormal(log(RATIO_0), RATIO_SD)            path-level ratio
      base_k   = LAG_W * C_{k-1} + (1 - LAG_W) * C_k          deaths lag cases
      D_k      ~ NegBin(mean = R * r_k * base_k, ...)         r_k = weekly wobble

`C_0` / `D_0` are the OBSERVED anchor-week counts, not simulated.
"""

import csv
import math
import os
import random
from statistics import NormalDist

# ---------------------------------------------------------------- quantiles
# The spec's 19 columns. loXX / hiXX name a central XX% interval, so lo90 is the
# 5th percentile and hi90 the 95th.
QUANTILE_COLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20",
                 "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50",
                 "hi60", "hi70", "hi80", "hi90"]
QUANTILE_LEVELS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50,
                   0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
HORIZONS = [1, 2, 3, 4]


def quantiles(sorted_vals, levels=QUANTILE_LEVELS):
    """Type-7 (linear interpolation) quantiles of an already-sorted sequence."""
    n = len(sorted_vals)
    out = []
    for p in levels:
        h = (n - 1) * p
        lo = int(math.floor(h))
        hi = min(lo + 1, n - 1)
        out.append(sorted_vals[lo] + (h - lo) * (sorted_vals[hi] - sorted_vals[lo]))
    return out


def monotone(vals):
    """Enforce a non-decreasing sequence without reordering (guards against
    ties/rounding turning a flat quantile curve into a decreasing one)."""
    out = list(vals)
    for i in range(1, len(out)):
        if out[i] < out[i - 1]:
            out[i] = out[i - 1]
    return out


def int_quantiles(sorted_vals):
    return [max(0, int(round(v))) for v in monotone(quantiles(sorted_vals))]


# ---------------------------------------------------------------- samplers
def rand_normal(rng, mu, sd):
    return rng.gauss(mu, sd)


def rand_gamma(rng, shape, scale):
    return rng.gammavariate(shape, scale)


def rand_negbin(rng, mean, size):
    """Negative binomial as a Gamma-Poisson mixture.

    `size` is the NB dispersion parameter r: Var = mean + mean^2 / r, i.e. the
    coefficient of variation is sqrt(1/mean + 1/r). `size=None` gives a plain
    Poisson.
    """
    if mean <= 0:
        return 0
    if size is None:
        lam = mean
    else:
        lam = rand_gamma(rng, size, mean / size)
    return poisson(rng, lam)


def poisson(rng, lam):
    """Poisson draw; normal approximation with continuity correction above 200,
    where the exact product method is slow and the approximation error is far
    below the reporting noise already in the model."""
    if lam <= 0:
        return 0
    if lam > 200.0:
        return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))
    el = math.exp(-lam)
    k, p = 0, 1.0
    while True:
        p *= rng.random()
        if p <= el:
            return k
        k += 1


# --------------------------------------------------------------- the paths
class Simulation:
    """N joint paths of reported weekly-new confirmed cases and deaths."""

    def __init__(self, p, n_paths, seed):
        self.p = p
        self.n = n_paths
        rng = random.Random(seed)

        self.cases = []      # per path: [C_1..C_4]
        self.deaths = []     # per path: [D_1..D_4]
        self.drift = []      # per path: the persistent drift d

        c0, d0 = p["anchor_week_cases"], p["anchor_week_deaths"]
        # OPTIONAL, ADDED 2026-12-08 AND BACKWARD-COMPATIBLE BY CONSTRUCTION.
        # A per-horizon multiplier on the REPORTED count only, for calendar
        # effects on reporting (public holidays) that do not change the latent
        # epidemic.  Defaults are all 1.0 with zero spread, and the random
        # stream is only touched when a spread is non-zero, so every run written
        # before this parameter existed reproduces bit-for-bit.
        hol = p.get("HOLIDAY_SHADE", [1.0] * len(HORIZONS))
        hol_sd = p.get("HOLIDAY_SHADE_SD", [0.0] * len(HORIZONS))
        for _ in range(n_paths):
            d = rand_normal(rng, p["MU_DRIFT"], p["TAU_DRIFT"])
            self.drift.append(d)
            # latent level path
            lvl = float(c0)
            cs, lat = [], []
            for k in HORIZONS:
                g = p["G_LONG"] + (d - p["G_LONG"]) * (p["PHI"] ** (k - 1))
                lvl = lvl * math.exp(g + rand_normal(rng, 0.0, p["SIGMA_LEVEL"]))
                s = hol[k - 1]
                if hol_sd[k - 1] > 0.0:
                    s = s * math.exp(rand_normal(rng, 0.0, hol_sd[k - 1]))
                # `lat` carries the REPORTING-ADJUSTED level, because deaths are
                # reported through the same calendar as cases.
                lat.append(lvl * s)
                cs.append(rand_negbin(rng, lvl * s, p["NB_SIZE_CASES"]))
            self.cases.append(cs)

            # deaths, tied to cases through the REPORTED death-to-case ratio
            ratio = p["RATIO_0"] * math.exp(rand_normal(rng, 0.0, p["RATIO_SD"]))
            ratio = min(max(ratio, p["RATIO_MIN"]), p["RATIO_MAX"])
            ds, prev_lat = [], float(c0)
            for k in HORIZONS:
                base = p["LAG_W"] * prev_lat + (1.0 - p["LAG_W"]) * lat[k - 1]
                wob = math.exp(rand_normal(rng, 0.0, p["RATIO_WEEK_SD"]))
                ds.append(rand_negbin(rng, ratio * wob * base, p["NB_SIZE_DEATHS"]))
                prev_lat = lat[k - 1]
            self.deaths.append(ds)

    # ---- accessors -------------------------------------------------------
    def series(self, metric):
        return self.cases if metric == "cases" else self.deaths

    def new_at(self, metric, h):
        return [s[h - 1] for s in self.series(metric)]

    def cumulative_increment_at(self, metric, h):
        return [sum(s[:h]) for s in self.series(metric)]


# ------------------------------------------------------------- 1. NUMBERS
NUMBERS_HEADER = (["forecast_date", "anchor_date", "days_from_anchor", "country",
                   "metric", "type", "horizon", "horizon_date"] + QUANTILE_COLS)


def emit_numbers(sim, f, path):
    rows = []
    for metric in ("cases", "deaths"):
        anchor = f["anchor"][metric]
        for typ in ("new", "cumulative"):
            for h in HORIZONS:
                if typ == "new":
                    draws = sim.new_at(metric, h)
                    vals = int_quantiles(sorted(draws))
                else:
                    draws = [anchor + v for v in sim.cumulative_increment_at(metric, h)]
                    vals = int_quantiles(sorted(draws))
                rows.append([f["stamp"], f["anchor_date"], f["dfa"][h], f["country"],
                             metric, typ, "+%d" % h, f["hdate"][h]] + vals)
    write_csv(path, NUMBERS_HEADER, rows)
    return rows


# ------------------------------------------------------- 2. TURNING POINTS
TP_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country",
             "metric", "event", "horizon", "horizon_date", "probability"]

TP_EVENTS = ["continued_trend", "any_substantial_change", "plateau",
             "peak_decline", "reacceleration"]


def classify(path_series, w0, h, g_now, p):
    """Classify ONE path at horizon h into exactly one of four regimes.

    Everything is read off the REPORTED series (the spec requires it: reporting
    artefacts are allowed to change the regime), on the NET change at the end of
    +h versus now - the endpoint, never the extreme touched.

        r_h   = log(W_h / W_0)          net log change
        g_h   = r_h / h                 realised average weekly log rate
        g_now                           the current regime's weekly log rate,
                                        measured from the observed series

    Precedence, applied in this order:

      1. continued_trend  |g_h - g_now| <= band(h)
         The current regime persists. The band is widened at short horizons by
         the single-week reporting noise, because one noisy week is not a regime
         change:  band(h) = sqrt(TREND_BAND**2 + SIGMA_OBS**2 / h).
      2. plateau          |r_h| <= PLATEAU_BAND
         Net near-zero change: the current regime has stalled, or the path went
         up and came back (the spec's up-then-down case).
      3. reacceleration   r_h > 0        net upward / rebound
      4. peak_decline     r_h < 0        net peak then sustained decline
    """
    wh = path_series[h - 1]
    # a reported zero is not a -inf log; floor at 0.5 of a case
    r = math.log(max(wh, 0.5) / max(w0, 0.5))
    g = r / h
    band = math.sqrt(p["TREND_BAND"] ** 2 + p["SIGMA_OBS"] ** 2 / h)
    if abs(g - g_now) <= band:
        return "continued_trend"
    if abs(r) <= p["PLATEAU_BAND"]:
        return "plateau"
    return "reacceleration" if r > 0 else "peak_decline"


def emit_turning_points(sim, f, path, p):
    rows = []
    counts = {}
    for metric in ("cases", "deaths"):
        w0 = f["anchor_week"][metric]
        g_now = p["G_NOW"][metric]
        series = sim.series(metric)
        for h in HORIZONS:
            tally = dict.fromkeys(["continued_trend", "plateau",
                                   "reacceleration", "peak_decline"], 0)
            for s in series:
                tally[classify(s, w0, h, g_now, p)] += 1
            n = float(sim.n)
            pr = {k: v / n for k, v in tally.items()}
            # 2 dp, forced to close exactly: any_substantial_change is the sum of
            # its three rounded components and continued_trend is 1 minus it.
            plat = round(pr["plateau"], 2)
            peak = round(pr["peak_decline"], 2)
            reac = round(pr["reacceleration"], 2)
            anyc = round(plat + peak + reac, 2)
            cont = round(1.0 - anyc, 2)
            counts[(metric, h)] = dict(raw=pr, plateau=plat, peak_decline=peak,
                                       reacceleration=reac,
                                       any_substantial_change=anyc,
                                       continued_trend=cont)
            for ev, val in (("continued_trend", cont),
                            ("any_substantial_change", anyc),
                            ("plateau", plat), ("peak_decline", peak),
                            ("reacceleration", reac)):
                rows.append([f["stamp"], f["anchor_date"], f["dfa"][h], f["country"],
                             metric, ev, "+%d" % h, f["hdate"][h], "%.2f" % val])
    write_csv(path, TP_HEADER, rows)
    return rows, counts


# -------------------------------------------------------------- 3. SPREAD
SPREAD_HEADER = ["forecast_date", "anchor_date", "days_from_anchor",
                 "source_countries", "neighbour_country", "event",
                 "horizon", "horizon_date", "probability"]


def emit_spread(sim, f, path, p, seed):
    """Per-neighbour importation/local-transmission probabilities, simulated on
    the SAME incidence paths as Numbers.

    For neighbour i and week k the importation hazard is

        h_ik = H_i * (C_k / C_0) ** EXPOSURE_ELASTICITY

    so a path on which DRC incidence doubles roughly doubles every neighbour's
    hazard (elasticity 1) - the common driver that makes the neighbours
    positively dependent. ANY_NEIGHBOUR is then the fraction of paths on which
    at least one neighbour has the event, which respects
    max_i p_i <= ANY <= min(1, sum_i p_i) automatically and does NOT assume
    independence.

    Local transmission is modelled conditionally on importation. At the
    importation week j two things are drawn ONCE: whether this importation ever
    produces a confirmed locally acquired case (Bernoulli with probability
    LOCAL_GIVEN_IMPORT_i) and how long that takes (Exponential with mean
    LOCAL_LAG_WK weeks). So

        P(local by +k | import in week j)
            = LOCAL_GIVEN_IMPORT_i * (1 - exp(-(k - j + 1) / LOCAL_LAG_WK)),

    which is <= P(import by +k) by construction and non-decreasing in k.
    """
    rng = random.Random(seed)
    nbs = p["NEIGHBOURS"]
    imp_hits = {nb: [0] * 5 for nb in nbs}
    loc_hits = {nb: [0] * 5 for nb in nbs}
    any_imp, any_loc = [0] * 5, [0] * 5
    c0 = float(f["anchor_week"]["cases"])

    for idx in range(sim.n):
        cs = sim.cases[idx]
        rel = [max(c, 1) / c0 for c in cs]
        path_any_imp = [False] * 5
        path_any_loc = [False] * 5
        for nb in nbs:
            H = p["SPREAD_HAZARD"][nb]
            q = p["LOCAL_GIVEN_IMPORT"][nb]
            first_imp = None
            will_local = False
            local_delay = 0.0
            imported_by = [False] * 5
            local_by = [False] * 5
            for k in HORIZONS:
                lam = H * (rel[k - 1] ** p["EXPOSURE_ELASTICITY"])
                if first_imp is None and rng.random() < 1.0 - math.exp(-lam):
                    first_imp = k
                    # decided ONCE at importation, not re-drawn each week:
                    # whether this importation ever yields a confirmed locally
                    # acquired case, and how long that takes.
                    will_local = rng.random() < q
                    local_delay = -p["LOCAL_LAG_WK"] * math.log(rng.random())
                imported_by[k] = first_imp is not None
                local_by[k] = (first_imp is not None and will_local
                               and local_delay <= (k - first_imp + 1))
            for k in HORIZONS:
                if imported_by[k]:
                    imp_hits[nb][k] += 1
                    path_any_imp[k] = True
                if local_by[k]:
                    loc_hits[nb][k] += 1
                    path_any_loc[k] = True
        for k in HORIZONS:
            if path_any_imp[k]:
                any_imp[k] += 1
            if path_any_loc[k]:
                any_loc[k] += 1

    n = float(sim.n)
    rows = []
    probs = {}
    for nb in nbs:
        imp = monotone([imp_hits[nb][k] / n for k in HORIZONS])
        loc = monotone([loc_hits[nb][k] / n for k in HORIZONS])
        loc = [min(l, i) for l, i in zip(loc, imp)]
        probs[nb] = (imp, loc)
        for ev, ser in (("imported_case", imp), ("local_transmission", loc)):
            for k in HORIZONS:
                rows.append([f["stamp"], f["anchor_date"], f["dfa"][k],
                             f["source_countries"], nb, ev, "+%d" % k,
                             f["hdate"][k], "%.3f" % ser[k - 1]])
    imp = monotone([any_imp[k] / n for k in HORIZONS])
    loc = monotone([any_loc[k] / n for k in HORIZONS])
    loc = [min(l, i) for l, i in zip(loc, imp)]

    # The spec's bound max_i p_i <= ANY <= min(1, sum_i p_i) must hold on the
    # PUBLISHED numbers, and each neighbour's value is rounded to 3 dp before
    # publication. With nine probabilities of ~0.001-0.003 the rounding can
    # shave up to 9 x 0.0005 off the sum, so the simulated ANY - which is
    # correct against the unrounded values - can exceed the printed sum by a
    # rounding artefact. ANY is therefore clipped to the bound computed from the
    # ROUNDED values it will be published alongside.
    def clip_any(ev_idx, series):
        out = []
        for k in HORIZONS:
            rounded = [round(probs[nb][ev_idx][k - 1], 3) for nb in nbs]
            lo, hi = max(rounded), min(1.0, sum(rounded))
            out.append(min(max(series[k - 1], lo), hi))
        return monotone(out)

    imp = clip_any(0, imp)
    loc = clip_any(1, loc)
    loc = [min(l, i) for l, i in zip(loc, imp)]
    probs["ANY_NEIGHBOUR"] = (imp, loc)
    for ev, ser in (("imported_case", imp), ("local_transmission", loc)):
        for k in HORIZONS:
            rows.append([f["stamp"], f["anchor_date"], f["dfa"][k],
                         f["source_countries"], "ANY_NEIGHBOUR", ev, "+%d" % k,
                         f["hdate"][k], "%.3f" % ser[k - 1]])
    write_csv(path, SPREAD_HEADER, rows)
    return rows, probs


# ------------------------------------------------------- 4. UNDERREPORTING
UR_HEADER = (["forecast_date", "anchor_date", "country", "metric", "quantity"]
             + QUANTILE_COLS)


def logit(x):
    return math.log(x / (1.0 - x))


def expit(x):
    return 1.0 / (1.0 + math.exp(-x))


def split_logitnormal_quantiles(median, lo90, hi90, levels=QUANTILE_LEVELS):
    """Quantiles of a SPLIT LOGIT-NORMAL matching all three inputs exactly.

    A two-parameter family (Beta, logit-normal) cannot honour a median and BOTH
    90% bounds at once - it has two degrees of freedom against three
    constraints - and the reporting-rate evidence is genuinely asymmetric (the
    upside is bounded by 1, the downside is not bounded away from 0). So the
    distribution is a normal on the LOGIT scale with a different standard
    deviation below and above the median:

        mu     = logit(median)
        sd_lo  = (mu - logit(lo90)) / z95
        sd_hi  = (logit(hi90) - mu) / z95
        Q(q)   = expit(mu + sd_lo * z_q)   for q <  0.5
                 expit(mu + sd_hi * z_q)   for q >= 0.5

    It is monotone in q by construction, lives in (0, 1) by construction, and
    reproduces the median, lo90 and hi90 to machine precision - so every
    published quantile is a direct, checkable transform of three stated numbers.
    """
    nd = NormalDist()
    z95 = nd.inv_cdf(0.95)
    mu = logit(median)
    sd_lo = (mu - logit(lo90)) / z95
    sd_hi = (logit(hi90) - mu) / z95
    out = []
    for q in levels:
        z = nd.inv_cdf(q)
        out.append(expit(mu + (sd_lo if q < 0.5 else sd_hi) * z))
    return out


def emit_underreporting(f, path, p):
    """ONE reporting-rate distribution per metric; the other two quantities are
    exact monotone transforms of it, so the quantile columns FLIP (both
    1 - r and 1 / r are decreasing in r)."""
    rows = []
    fitted = {}
    for metric in ("cases", "deaths"):
        med, lo90, hi90 = p["REPORTING_RATE"][metric]
        rr = split_logitnormal_quantiles(med, lo90, hi90)   # ascending in q
        fitted[metric] = (med, lo90, hi90, rr)
        ur = [1 - v for v in reversed(rr)]             # ascending again
        uf = [1 / v for v in reversed(rr)]
        for quantity, vals, dp in (("reporting_rate", rr, 3),
                                   ("underreporting_rate", ur, 3),
                                   ("underreporting_factor", uf, 2)):
            vv = monotone(vals)
            rows.append([f["stamp"], f["anchor_date"], f["country"], metric,
                         quantity] + ["%.*f" % (dp, v) for v in vv])
    write_csv(path, UR_HEADER, rows)
    return rows, fitted


# -------------------------------------------------------- 5. LATE REPORTING
LR_HEADER = (["forecast_date", "anchor_date", "current_week_ending", "country",
              "metric", "quantity", "horizon", "horizon_week_ending"]
             + QUANTILE_COLS)


def emit_late_reporting(f, path, p, seed, n_scen):
    """Scenario-based backfill of the current cohort week.

    The cohort is the cases (by symptom onset) / deaths (by date of death) in the
    7 days ending `current_week_ending` THAT WILL EVENTUALLY BE REPORTED as
    confirmed. Never-reported cases are NOT in the denominator - they belong to
    deliverable 4 - so this deliverable is pure delay.

    Per scenario a delay distribution is drawn (a gamma body plus a heavy
    "dragged backlog" tail component), and the cohort's onset days are averaged
    over, giving the cumulative reported share

        trunc[k] = mean over onset day t in {0..6} of  F(t + 7k)

    where t is days from onset to `current_week_ending`. Then

        unreported_this_week     u0      = 1 - trunc[0]
        late_report_fraction_+k          = trunc[k] - trunc[k-1]
        still_unreported_+k              = 1 - trunc[k]

    so u0 = sum_k late_k + still_4 and still_k = u0 - sum_{j<=k} late_j hold
    EXACTLY on every scenario, and only approximately for the published medians.
    """
    rng = random.Random(seed)
    rows = []
    diag = {}
    for metric in ("cases", "deaths"):
        cfg = p["DELAY"][metric]
        draws = {"u0": [], "late": {k: [] for k in HORIZONS},
                 "still": {k: [] for k in HORIZONS}, "trunc": {k: [] for k in range(5)}}
        for _ in range(n_scen):
            mean_d = cfg["mean"] * math.exp(rand_normal(rng, 0.0, cfg["mean_log_sd"]))
            cv = cfg["cv"] * math.exp(rand_normal(rng, 0.0, cfg["cv_log_sd"]))
            w_tail = min(max(rand_normal(rng, cfg["tail_w"], cfg["tail_w_sd"]),
                             0.0), 0.60)
            tail_mean = cfg["tail_mean"]
            shape = 1.0 / (cv * cv)
            scale = mean_d / shape

            def F(t):
                if t <= 0:
                    return 0.0
                body = gamma_cdf(t, shape, scale)
                tail = 1.0 - math.exp(-t / tail_mean)
                return (1.0 - w_tail) * body + w_tail * tail

            trunc = {}
            for k in range(5):
                acc = 0.0
                # onset days 0..6 before the cohort week's end, taken at the
                # MIDPOINT of each day, so elapsed time at the week end runs
                # 0.5..6.5 days (mean 3.5) rather than 0..6.
                for t in range(7):
                    acc += F(t + 0.5 + 7 * k)
                trunc[k] = acc / 7.0
            for k in range(5):
                draws["trunc"][k].append(trunc[k])
            u0 = 1.0 - trunc[0]
            draws["u0"].append(u0)
            for k in HORIZONS:
                draws["late"][k].append(trunc[k] - trunc[k - 1])
                draws["still"][k].append(1.0 - trunc[k])

        def emit(quantity, horizon, week_ending, sample):
            vv = monotone(quantiles(sorted(sample)))
            vv = [min(1.0, max(0.0, v)) for v in vv]
            rows.append([f["stamp"], f["anchor_date"], f["current_week_ending"],
                         f["country"], metric, quantity, horizon, week_ending]
                        + ["%.3f" % v for v in vv])

        emit("unreported_this_week", "0", f["current_week_ending"], draws["u0"])
        for k in HORIZONS:
            emit("late_report_fraction", "+%d" % k, f["hweek"][k], draws["late"][k])
        for k in HORIZONS:
            emit("still_unreported_fraction", "+%d" % k, f["hweek"][k],
                 draws["still"][k])
        diag[metric] = {"trunc_median": {k: sorted(draws["trunc"][k])[n_scen // 2]
                                         for k in range(5)}}
    write_csv(path, LR_HEADER, rows)
    return rows, diag


def gamma_cdf(x, shape, scale):
    """Regularised lower incomplete gamma P(shape, x/scale)."""
    if x <= 0:
        return 0.0
    a, z = shape, x / scale
    if z < a + 1.0:
        # series
        ap, s, term = a, 1.0 / a, 1.0 / a
        for _ in range(500):
            ap += 1.0
            term *= z / ap
            s += term
            if abs(term) < abs(s) * 1e-14:
                break
        return s * math.exp(-z + a * math.log(z) - math.lgamma(a))
    # continued fraction for Q
    b, c, d = z + 1.0 - a, 1e300, 1.0 / (z + 1.0 - a)
    h = d
    for i in range(1, 500):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < 1e-30:
            d = 1e-30
        c = b + an / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        de = d * c
        h *= de
        if abs(de - 1.0) < 1e-14:
            break
    return 1.0 - math.exp(-z + a * math.log(z) - math.lgamma(a)) * h


# ------------------------------------------------------------------- io
def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print("  wrote %s  (%d rows)" % (path, len(rows)))
