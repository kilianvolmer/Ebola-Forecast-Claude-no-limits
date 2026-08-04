"""BDBV forecast run parameters — forecast_date 2026-07-28.

Preserved verbatim from the original single-file generator so this run stays
byte-reproducible. Full reasoning: forecasts/all/METHODS.md (2026-07-28 section).

NB two figures in this run were later found to be wrong and are corrected in the
2026-08-04 run; they are deliberately NOT edited here, because this module must
reproduce what was actually published on 2026-07-28:
  * ANCHOR 3200/1405 is the 25 Jul INSP figure, not 26 Jul (true 26 Jul =
    3262/1437, per INSP N-073 and WHO AFRO SitRep 11).
  * The week-30 de-contaminated increment was estimated at ~620/~314; WHO AFRO
    SitRep 11 later published 567/296.
"""

from datetime import date

FORECAST_DATE = date(2026, 7, 28)
ANCHOR_DATE = date(2026, 7, 26)
CURRENT_WEEK_ENDING = date(2026, 7, 26)
HORIZON_DATES = [date(2026, 8, 2), date(2026, 8, 9),
                 date(2026, 8, 16), date(2026, 8, 23)]

COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]

# DRC: INSP/COUSP daily SitRep N-072/MVB (rapportage 25/07, publication 26/07),
# quoted by ECDC 27 Jul. Uganda: WHO AFRO Weekly SitRep 10 (data 19 Jul),
# confirmed-only (Uganda also had 1 probable case / 1 probable death).
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 3200, "deaths": 1405},
    "Uganda": {"cases": 20, "deaths": 2},
}

# Growth 1.24 -> 1.06 on an estimated de-contaminated week-30 base of ~620.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        "cases":  {1: 770, 2: 900, 3: 1000, 4: 1060},
        "deaths": {1: 400, 2: 460, 3: 500, 4: 520},
    },
    "Uganda": {
        "cases":  {1: 0, 2: 0, 3: 0, 4: 0},
        "deaths": {1: 0, 2: 0, 3: 0, 4: 0},
    },
}

WEEKLY_FACTORS = {
    1: {"lo90": 0.58, "lo50": 0.83, "hi50": 1.22, "hi90": 1.80},
    2: {"lo90": 0.40, "lo50": 0.74, "hi50": 1.38, "hi90": 2.55},
    3: {"lo90": 0.28, "lo50": 0.65, "hi50": 1.55, "hi90": 3.40},
    4: {"lo90": 0.20, "lo50": 0.58, "hi50": 1.72, "hi90": 4.20},
}

INCREMENT_FACTORS = {
    1: {"lo90": 0.58, "lo50": 0.83, "hi50": 1.22, "hi90": 1.80},
    2: {"lo90": 0.48, "lo50": 0.78, "hi50": 1.30, "hi90": 2.15},
    3: {"lo90": 0.39, "lo50": 0.72, "hi50": 1.42, "hi90": 2.90},
    4: {"lo90": 0.33, "lo50": 0.67, "hi50": 1.55, "hi90": 3.80},
}

# Discrete near-zero processes use explicit count quantiles instead of
# multiplicative factors. (lo90, lo50, median, hi50, hi90).
DISCRETE_COUNTS = {
    "Uganda": {
        "cases": {
            "new":       {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 2),
                          3: (0, 0, 0, 0, 2), 4: (0, 0, 0, 0, 2)},
            "increment": {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 3),
                          3: (0, 0, 0, 1, 4), 4: (0, 0, 0, 1, 5)},
        },
        "deaths": {
            "new":       {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1)},
            "increment": {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 2), 4: (0, 0, 0, 0, 2)},
        },
    },
}

# (reacceleration, plateau, peak_decline) per horizon.
TURNING = {
    "Democratic Republic of the Congo": {
        "cases":  {1: (0.15, 0.15, 0.05), 2: (0.13, 0.21, 0.11),
                   3: (0.11, 0.25, 0.17), 4: (0.10, 0.26, 0.23)},
        "deaths": {1: (0.12, 0.12, 0.04), 2: (0.11, 0.18, 0.08),
                   3: (0.10, 0.22, 0.13), 4: (0.09, 0.25, 0.19)},
    },
    "Uganda": {
        "cases":  {1: (0.09, 0.03, 0.01), 2: (0.12, 0.04, 0.01),
                   3: (0.15, 0.04, 0.01), 4: (0.17, 0.05, 0.01)},
        "deaths": {1: (0.04, 0.02, 0.01), 2: (0.06, 0.02, 0.01),
                   3: (0.07, 0.03, 0.01), 4: (0.08, 0.03, 0.01)},
    },
}

# (imported_case, local_transmission) cumulative probabilities per horizon.
SPREAD = {
    "South Sudan":              ({1: .04, 2: .07, 3: .10, 4: .12},
                                 {1: .02, 2: .04, 3: .07, 4: .09}),
    "Rwanda":                   ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Kenya":                    ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .03}),
    "Burundi":                  ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Tanzania":                 ({1: .01, 2: .01, 3: .01, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Central African Republic": ({1: .01, 2: .01, 3: .01, 4: .01},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Republic of the Congo":    ({1: .01, 2: .01, 3: .01, 4: .01},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Zambia":                   ({1: .01, 2: .01, 3: .01, 4: .01},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Angola":                   ({1: .01, 2: .01, 3: .01, 4: .01},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
}

# (lo90, lo50, median, hi50, hi90) of reporting_rate = reported/true.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        "cases":  (0.270, 0.355, 0.420, 0.495, 0.630),
        "deaths": (0.340, 0.470, 0.550, 0.635, 0.800),
    },
    "Uganda": {
        "cases":  (0.650, 0.790, 0.850, 0.905, 0.960),
        "deaths": (0.700, 0.850, 0.900, 0.945, 0.985),
    },
}

# Fraction of the cohort week's eventual total already reported after k weeks.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        "cases":  {0: 0.640, 1: 0.970, 2: 0.9950, 3: 0.9975, 4: 0.9995},
        "deaths": {0: 0.580, 1: 0.930, 2: 0.9900, 3: 0.9965, 4: 0.9990},
    },
    "Uganda": {
        "cases":  {0: 0.880, 1: 0.970, 2: 0.9920, 3: 0.9970, 4: 0.9990},
        "deaths": {0: 0.920, 1: 0.980, 2: 0.9930, 3: 0.9970, 4: 0.9990},
    },
}

LATE_FACTORS = {
    "u0":    {"lo90": 0.72, "lo50": 0.89, "hi50": 1.09, "hi90": 1.22},
    "late":  {1: {"lo90": 0.42, "lo50": 0.73, "hi50": 1.31, "hi90": 1.82},
              2: {"lo90": 0.34, "lo50": 0.67, "hi50": 1.40, "hi90": 2.10},
              3: {"lo90": 0.28, "lo50": 0.62, "hi50": 1.48, "hi90": 2.35},
              4: {"lo90": 0.24, "lo50": 0.58, "hi50": 1.55, "hi90": 2.60}},
    "still": {1: {"lo90": 0.70, "lo50": 0.88, "hi50": 1.11, "hi90": 1.26},
              2: {"lo90": 0.69, "lo50": 0.87, "hi50": 1.12, "hi90": 1.28},
              3: {"lo90": 0.68, "lo50": 0.87, "hi50": 1.13, "hi90": 1.30},
              4: {"lo90": 0.68, "lo50": 0.86, "hi50": 1.13, "hi90": 1.31}},
}

# Plausible implied cumulative-CFR band per country, checked at every matched
# quantile by the validator.
CFR_BANDS = {
    "Democratic Republic of the Congo": (0.30, 0.60),
    "Uganda": (0.05, 0.35),
}
