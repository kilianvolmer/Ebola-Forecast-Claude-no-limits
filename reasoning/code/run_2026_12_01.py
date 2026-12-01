#!/usr/bin/env python3
"""BDBV 2026 - DR Congo - forecast run of 2026-12-01.

Anchor: SATURDAY 28 NOVEMBER 2026, 12,318 confirmed cases / 6,056 confirmed
deaths (INSP SitRep N-0198, data of 28 November, published 29 November,
uploaded 2026-11-30T18:45:58).

THE WEEK GRID RETURNS TO SUNDAY-SATURDAY.  Last run was forced onto a
Saturday-Friday grid because SitRep N-0191 (data of Saturday 21 November) did
not exist at its cutoff.  IT EXISTS NOW - uploaded 2026-11-24T23:01:52, i.e.
hours after the previous run was built - and so do N-0192..N-0199.  The INSP
epi-week convention is therefore restored: weeks run Sunday-Saturday, the
anchor is the Saturday, and the twelve-week history collected by the runs up to
2026-11-17 is valid again without re-collection.  Section 1 shows that THE
TREND REVERSAL REPORTED BELOW IS NOT A GRID ARTEFACT: on the Saturday-Friday
grid the same four-week slope is also positive now.

Every judgment call is a NAMED PARAMETER with its dated evidence in the comment
directly above it.  No CSV value is typed anywhere; all five files are produced
by the Monte-Carlo engine in `bdbv_model.py` from the parameters below.

    python3 reasoning/code/run_2026_12_01.py        # build the five CSVs
    python3 reasoning/code/validate_2026_12_01.py   # re-check every constraint
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bdbv_model as M  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "forecasts", "all")

# ===========================================================================
# 0. FRAME
# ===========================================================================
# Reporting calendar: SUNDAY-SATURDAY weeks (INSP's own epi-week convention),
# week-ending Saturday.  Week ending Sat 28 Nov 2026 = Sun 22 - Sat 28 Nov.
FORECAST_DATE = "2026-12-01"
ANCHOR_DATE = "2026-11-28"          # end of the week ending Sat 28 Nov
CURRENT_WEEK_ENDING = "2026-11-28"  # the late-reporting cohort week
HORIZON_DATES = ["2026-12-05", "2026-12-12", "2026-12-19", "2026-12-26"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set.  Uganda is IN (its
# own outbreak closed in July 2026 and the spec's imported_case event explicitly
# covers "countries that have had cases before").  Kenya is OUT (no DRC land
# border) although it has confirmed cases, and Nigeria is OUT (no land border)
# although it confirmed a case on 20 October.  Tanzania's frontier with DRC runs
# across Lake Tanganyika with no land crossing, but it is a neighbour on the
# spec's definition and is kept.  Ordered by this run's assessed importation risk.
NEIGHBOURS = [
    "Uganda",
    "Central African Republic",
    "South Sudan",
    "Rwanda",
    "Republic of the Congo",
    "Burundi",
    "Tanzania",
    "Zambia",
    "Angola",
]

# ===========================================================================
# 1. OBSERVED DATA  (all primary, from INSP daily SitReps)
# ===========================================================================
# THE DAILY CHAIN THROUGH THE ANCHOR WEEK.  Cumulative confirmed at each
# reporting date, INSP SitReps N-0191..N-0199, each read from its own PDF with
# `pdftotext -layout`; each report identified by the data date printed INSIDE
# the PDF.  All nine files are under https://insp.cd/wp-content/uploads/2026/11/
#
#  date      SitRep  publ.  uploaded (GMT)       cum cases cum deaths  24h  comm+CTE  samples  pos.  f/u
#  Sat 21/11 N-0191  22/11  2026-11-24T23:01:52   11,821     5,810      59   23+12      752   7.8%  80.4%
#  Sun 22/11 N-0192  23/11  2026-11-24T23:06:44   11,886     5,832      65   18+4       310  17.1%  75.7%
#  Mon 23/11 N-0193  24/11  2026-11-24T23:11:15   11,955     5,867      69   22+13      505  13.6%  77.6%
#  Tue 24/11 N-0194  25/11  2026-11-26T00:25:07   12,021     5,904      66   18+19      514  12.4%  85.1%
#  Wed 25/11 N-0195  26/11  2026-11-27T06:04:02   12,089     5,943      68   25+14      369  13.5%  82.1%
#  Thu 26/11 N-0196  27/11  2026-11-27T19:25:37   12,176     5,978      87   25+10      750  10.9%  79.2%
#  Fri 27/11 N-0197  28/11  2026-11-29T11:32:08   12,254     6,025      78   32+15      566  12.1%  77.6%
#  Sat 28/11 N-0198  29/11  2026-11-30T18:45:58   12,318     6,056      64   21+10      546  11.7%  74.4%  <-- ANCHOR
#  Sun 29/11 N-0199  30/11  2026-11-30T18:53:44   12,366     6,082      48   14+12      419  11.4%  77.8%
#
# WHAT PASSES, all asserted in code below:
#   * ALL SEVEN case transitions of the anchor week equal that report's own
#     stated 24h count exactly - 65 69 66 68 87 78 64 - summing to 497.
#   * ALL SEVEN death transitions equal the stated community+CTE split exactly -
#     22 35 37 39 35 47 31 - summing to 246.  THERE IS NO DEFECT THIS WEEK;
#     last run had to discard two Tshopo deaths, this one does not.
#   * The eight-province Tableau 1 sums exactly to the national cumulative in
#     both bracketing reports, and every zone column of Tableau 2 sums exactly
#     to its printed province row in both (asserted in GEO below).
#   * Printed positivity = stated new cases / samples on all seven days.
#   * The 493 unallocated Ituri deaths ("A ventiler") are still frozen at
#     0 cases / 493 deaths in both bracketing reports; they contributed exactly
#     zero to the anchor week.
# N-0200 (data of Monday 30 November) HAD NOT BEEN PUBLISHED at this cutoff;
# the media and posts endpoints both stop at N-0199.  It is not used.
CUM_AT_SAT_14_NOV = {"cases": 11376, "deaths": 5568}  # N-0184
CUM_AT_SAT_21_NOV = {"cases": 11821, "deaths": 5810}  # N-0191
CUM_AT_SAT_28_NOV = {"cases": 12318, "deaths": 6056}  # N-0198  <-- THE ANCHOR
CUM_AT_SUN_29_NOV = {"cases": 12366, "deaths": 6082}  # N-0199, one day past

WK_CASES = CUM_AT_SAT_28_NOV["cases"] - CUM_AT_SAT_21_NOV["cases"]      # 497
WK_DEATHS = CUM_AT_SAT_28_NOV["deaths"] - CUM_AT_SAT_21_NOV["deaths"]   # 246
ANCHOR = dict(CUM_AT_SAT_28_NOV)
#  -> ANCHOR 12,318 confirmed cases / 6,056 confirmed deaths at Sat 28 Nov 2026,
#     implied CFR 49.16 %, exactly the 49,2 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally and US CDC records
#     suspected cases and deaths as "temporarily excluded from the count pending
#     investigation and data standardization", so confirmed = total on the
#     published basis and the spec's "confirmed" target is unambiguous.

DAILY_CASES_ANCHOR_WEEK = [65, 69, 66, 68, 87, 78, 64]      # Sun 22 - Sat 28
DAILY_DEATHS_COMM = [18, 22, 18, 25, 25, 32, 21]
DAILY_DEATHS_CTE = [4, 13, 19, 14, 10, 15, 10]
assert sum(DAILY_CASES_ANCHOR_WEEK) == WK_CASES
assert sum(DAILY_DEATHS_COMM) + sum(DAILY_DEATHS_CTE) == WK_DEATHS
COMMUNITY_SHARE = sum(DAILY_DEATHS_COMM) / float(WK_DEATHS)   # 0.654

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Weeks up to 2026-11-14 are the series this repository collected run by run,
# each Saturday cumulative read from its own SitRep (documented in
# reasoning/2026-11-17_all-forecast-full.md section 1.3).  The two new weeks are
# computed from N-0184 / N-0191 / N-0198 above.
#   One historical Saturday is missing - 3 October, N-0142 was never published -
#   and is NOT imputed: the fortnight 26 Sep - 10 Oct is observed at both ends
#   and split using INSP'S OWN PUBLISHED SE40 WEEKLY FIGURE (434 cases / 222
#   deaths for the week ending 10 October), so the pair is observed exactly and
#   NO WINDOW USED BELOW STARTS INSIDE IT.
WEEKLY_HISTORY = [          # (week_ending Saturday, cases, deaths)
    ("2026-09-05", 563, 264),   # 6,041 -> 6,604 / 2,911 -> 3,175
    ("2026-09-12", 596, 300),   # 6,604 -> 7,200 / 3,175 -> 3,475
    ("2026-09-19", 472, 224),   # 7,200 -> 7,672 / 3,475 -> 3,699
    ("2026-09-26", 395, 202),   # 7,672 -> 8,067 / 3,699 -> 3,901
    ("2026-10-03", 477, 213),   # two-week total minus INSP's published SE40
    ("2026-10-10", 434, 222),   # INSP SE40 bulletin
    ("2026-10-17", 477, 225),   # 8,978 -> 9,455
    ("2026-10-24", 509, 280),   # 9,455 -> 9,964
    ("2026-10-31", 503, 262),   # 9,964 -> 10,467
    ("2026-11-07", 453, 220),   # 10,467 -> 10,920
    ("2026-11-14", 456, 245),   # 10,920 -> 11,376
    ("2026-11-21", 445, 242),   # 11,376 -> 11,821   (N-0184 -> N-0191)
    ("2026-11-28", 497, 246),   # 11,821 -> 12,318   (N-0191 -> N-0198) <-- ANCHOR WEEK
]
assert WEEKLY_HISTORY[-1][1] == WK_CASES and WEEKLY_HISTORY[-1][2] == WK_DEATHS


def _loglin(ys):
    """Log-linear slope, intercept and slope standard error."""
    n = len(ys)
    xs = list(range(n))
    ly = [math.log(y) for y in ys]
    mx = sum(xs) / n
    my = sum(ly) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ly))
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sxy / sxx
    a = my - b * mx
    resid = [y - (a + b * x) for x, y in zip(xs, ly)]
    se = math.sqrt((sum(r * r for r in resid) / (n - 2)) / sxx)
    return b, a, se


def _fit_next(ys):
    """The log-linear fit of `ys` evaluated one step beyond its last point."""
    b, a, _ = _loglin(ys)
    return math.exp(a + b * len(ys))


CASES_SERIES = [w[1] for w in WEEKLY_HISTORY]
DEATHS_SERIES = [w[2] for w in WEEKLY_HISTORY]

# Nested log-linear windows, computed rather than typed:
#   cases   4wk +0.02537 (se 0.0202)  6wk -0.01372 (se 0.0146)  8wk +0.00199 (se 0.0101)
#   deaths  4wk +0.03228 (se 0.0178)  6wk -0.02223 (se 0.0186)  8wk +0.00604 (se 0.0138)
# THE SIGN STRUCTURE HAS INVERTED AGAIN AND IN THE OPPOSITE DIRECTION TO LAST
# WEEK.  Last run reported all three case windows negative for the first time in
# the series (-6.25 %, -2.54 %, -0.67 %).  With one more week of data, two of
# three are positive and the mean is +0.45 %/wk.  The thirteen-week slopes,
# spanning the whole post-peak period, are -0.92 %/wk on cases and -0.13 %/wk on
# deaths - i.e. still faintly negative over the long run and flat-to-rising over
# the short run.
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_SE = {m: {w: _loglin(s[-w:])[2] for w in (4, 6, 8)}
            for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_13 = {m: _loglin(s)[0] for m, s in (("cases", CASES_SERIES),
                                          ("deaths", DEATHS_SERIES))}

# *** IS THE REVERSAL A GRID ARTEFACT?  NO, AND THIS IS CHECKED, NOT ASSERTED.
# The Saturday-Friday series last run used, extended by one week with
# 12,254 - 11,762 = 492 cases and 6,025 - 5,775 = 250 deaths (N-0190 -> N-0197),
# gives four/six/eight-week case slopes of +1.90 %, -0.86 %, -0.71 % (mean
# +0.11 %) and death slopes of +3.31 %, -1.85 %, +0.34 % (mean +0.60 %).
# BOTH GRIDS NOW READ FLAT-TO-SLIGHTLY-POSITIVE.  The reversal is in the data.
FRIDAY_GRID_CASES = [577, 591, 501, 375, 453, 472, 501, 461, 538, 465, 437, 446, 492]
FRIDAY_GRID_DEATHS = [272, 303, 239, 176, 228, 235, 221, 267, 271, 228, 230, 243, 250]
FRIDAY_GRID_SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
                      for m, s in (("cases", FRIDAY_GRID_CASES),
                                   ("deaths", FRIDAY_GRID_DEATHS))}

# ---------------------------------------------------------------------------
# 1b. PROVINCE AND HEALTH-ZONE TABLES, typed from Tableau 1 and Tableau 2 of the
# two BRACKETING SitReps (N-0191, 21 Nov; N-0198, 28 Nov) and DIFFERENCED BELOW
# RATHER THAN TRANSCRIBED.  (cases, deaths) cumulative.
# UNLIKE LAST RUN, THE ZONE WINDOW IS THE FULL SEVEN DAYS: the pair brackets
# exactly the anchor week, so the zone deltas sum to 497 / 246 and the code
# asserts it.
ZONE_21_NOV = {
    "Adja": (11, 1), "Aru": (27, 7), "Ariwara": (8, 2), "Aungba": (12, 5),
    "Bambu": (220, 50), "Boga": (2, 2), "Bunia": (2149, 777), "Damas": (41, 10),
    "Drodro": (17, 9), "Fataki": (89, 31), "Gethy": (11, 7), "Kambala": (3, 1),
    "Kilo": (44, 16), "Komanda": (196, 124), "Lita": (358, 176), "Logo": (14, 11),
    "Lolwa": (37, 11), "Mahagi": (6, 1), "Mambasa": (173, 96), "Mandima": (672, 335),
    "Mangala": (468, 180), "Mongbwalu": (740, 365), "Nia-Nia": (348, 208),
    "Nizi": (897, 334), "Nyankunde": (145, 47), "Rimba": (29, 7),
    "Rwampara": (1249, 471), "Tchomia": (86, 27), "A ventiler": (0, 493),
    "Beni": (987, 638), "Biena": (31, 12), "Butembo": (362, 219), "Goma": (1, 0),
    "Kalunguta": (129, 65), "Katwa": (709, 443), "Kayna": (3, 2), "Kyondo": (54, 26),
    "Kibirizi": (0, 0), "Lubero": (46, 17), "Mabalako": (140, 49), "Alimbongo": (6, 4),
    "Manguredjipa": (16, 5), "Masereka": (64, 22), "Musienene": (173, 88),
    "Mutwanga": (139, 42), "Oicha": (159, 73), "Vuhovi": (68, 24),
    "Boma Mangbetu": (51, 24), "Dungu": (1, 1), "Gombari": (3, 1), "Isiro": (129, 62),
    "Watsa": (12, 2), "Pawa": (142, 72), "Rungu": (11, 6), "Wamba": (196, 67),
    "Bafwasende": (19, 3), "Kabondo": (30, 6), "Lubunga": (1, 0),
    "Makiso-Kisangani": (41, 17), "Mangobo": (11, 8), "Tshopo-ZS": (6, 0),
    "Wanie-Rukula": (1, 1), "Miti-Murhesa": (3, 1), "Buta": (1, 1), "Viadana": (6, 1),
    "Dakwa": (1, 0), "Ganga": (5, 2), "Bulu": (2, 1), "Wapinda": (6, 1), "Yakoma": (4, 0),
}
ZONE_28_NOV = {
    "Adja": (11, 1), "Aru": (28, 8), "Ariwara": (11, 2), "Aungba": (12, 5),
    "Bambu": (221, 50), "Boga": (2, 2), "Bunia": (2205, 809), "Damas": (41, 10),
    "Drodro": (17, 9), "Fataki": (96, 31), "Gethy": (11, 7), "Kambala": (4, 1),
    "Kilo": (44, 16), "Komanda": (196, 124), "Lita": (376, 179), "Logo": (14, 11),
    "Lolwa": (37, 11), "Mahagi": (6, 1), "Mambasa": (184, 104), "Mandima": (727, 349),
    "Mangala": (471, 181), "Mongbwalu": (749, 373), "Nia-Nia": (348, 209),
    "Nizi": (907, 345), "Nyankunde": (146, 47), "Rimba": (30, 7),
    "Rwampara": (1269, 483), "Tchomia": (86, 27), "A ventiler": (0, 493),
    "Beni": (1097, 701), "Biena": (32, 12), "Butembo": (368, 227), "Goma": (1, 0),
    "Kalunguta": (136, 70), "Katwa": (729, 462), "Kayna": (3, 2), "Kyondo": (62, 28),
    "Kibirizi": (1, 1), "Lubero": (52, 20), "Mabalako": (164, 58), "Alimbongo": (6, 4),
    "Manguredjipa": (16, 5), "Masereka": (67, 22), "Musienene": (190, 100),
    "Mutwanga": (164, 60), "Oicha": (181, 77), "Vuhovi": (71, 25),
    "Boma Mangbetu": (55, 25), "Dungu": (1, 1), "Gombari": (3, 1), "Isiro": (129, 62),
    "Watsa": (20, 3), "Pawa": (160, 75), "Rungu": (12, 6), "Wamba": (203, 72),
    "Bafwasende": (19, 3), "Kabondo": (31, 6), "Lubunga": (1, 0),
    "Makiso-Kisangani": (49, 17), "Mangobo": (11, 8), "Tshopo-ZS": (6, 0),
    "Wanie-Rukula": (1, 1), "Miti-Murhesa": (3, 1), "Buta": (1, 1), "Viadana": (6, 1),
    "Dakwa": (1, 0), "Ganga": (5, 2), "Bulu": (2, 1), "Wapinda": (6, 1), "Yakoma": (4, 0),
}
PROVINCE_ZONES = {
    "Ituri": ["Adja", "Aru", "Ariwara", "Aungba", "Bambu", "Boga", "Bunia", "Damas",
              "Drodro", "Fataki", "Gethy", "Kambala", "Kilo", "Komanda", "Lita",
              "Logo", "Lolwa", "Mahagi", "Mambasa", "Mandima", "Mangala",
              "Mongbwalu", "Nia-Nia", "Nizi", "Nyankunde", "Rimba", "Rwampara",
              "Tchomia", "A ventiler"],
    "Nord-Kivu": ["Beni", "Biena", "Butembo", "Goma", "Kalunguta", "Katwa", "Kayna",
                  "Kyondo", "Kibirizi", "Lubero", "Mabalako", "Alimbongo",
                  "Manguredjipa", "Masereka", "Musienene", "Mutwanga", "Oicha",
                  "Vuhovi"],
    "Haut-Uele": ["Boma Mangbetu", "Dungu", "Gombari", "Isiro", "Watsa", "Pawa",
                  "Rungu", "Wamba"],
    "Tshopo": ["Bafwasende", "Kabondo", "Lubunga", "Makiso-Kisangani", "Mangobo",
               "Tshopo-ZS", "Wanie-Rukula"],
    "Sud-Kivu": ["Miti-Murhesa"],
    "Bas-Uele": ["Buta", "Viadana", "Dakwa", "Ganga"],
    "Sud-Ubangi": ["Bulu"],
    "Nord-Ubangi": ["Wapinda", "Yakoma"],
}
# Tableau 1 as printed, used only to CHECK the zone tables.
PROV_21_NOV = {"Ituri": (8052, 3804), "Nord-Kivu": (3087, 1729),
               "Haut-Uele": (545, 235), "Tshopo": (109, 35), "Sud-Kivu": (3, 1),
               "Bas-Uele": (13, 4), "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
PROV_28_NOV = {"Ituri": (8249, 3895), "Nord-Kivu": (3340, 1874),
               "Haut-Uele": (583, 245), "Tshopo": (118, 35), "Sud-Kivu": (3, 1),
               "Bas-Uele": (13, 4), "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
for _tbl, _tot, _nat in ((ZONE_21_NOV, PROV_21_NOV, CUM_AT_SAT_21_NOV),
                         (ZONE_28_NOV, PROV_28_NOV, CUM_AT_SAT_28_NOV)):
    _c = _d = 0
    for _p, _zs in PROVINCE_ZONES.items():
        _pc = sum(_tbl[z][0] for z in _zs)
        _pd = sum(_tbl[z][1] for z in _zs)
        assert (_pc, _pd) == _tot[_p], (_p, _pc, _pd, _tot[_p])
        _c += _pc
        _d += _pd
    assert (_c, _d) == (_nat["cases"], _nat["deaths"]), (_c, _d)

ZONE_NEW = {z: (ZONE_28_NOV[z][0] - ZONE_21_NOV[z][0],
                ZONE_28_NOV[z][1] - ZONE_21_NOV[z][1]) for z in ZONE_21_NOV}
PROV_NEW = {p: (sum(ZONE_NEW[z][0] for z in zs), sum(ZONE_NEW[z][1] for z in zs))
            for p, zs in PROVINCE_ZONES.items()}
assert sum(v[0] for v in PROV_NEW.values()) == WK_CASES
assert sum(v[1] for v in PROV_NEW.values()) == WK_DEATHS
#   -> Nord-Kivu +253/+145, Ituri +197/+91, Haut-Uele +38/+10, Tshopo +9/0,
#      and Sud-Kivu, Bas-Uele, Sud-Ubangi, Nord-Ubangi all exactly zero.
#      NORD-KIVU LEADS FOR A SECOND CONSECUTIVE WEEK, now by a wider margin
#      (50.9 % of cases, 59.0 % of deaths).

# The Beni-Butembo-Kasindi axis, i.e. the Nord-Kivu zones on or feeding the road
# to the Ugandan border post at Mpondwe.  Definition unchanged from the previous
# five runs so the share is comparable week to week.
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Lubero", "Musienene", "Biena", "Masereka",
                  "Kyondo", "Vuhovi"]
CORRIDOR_NEW = sum(ZONE_NEW[z][0] for z in CORRIDOR_ZONES)      # 232
CORRIDOR_SHARE = CORRIDOR_NEW / float(WK_CASES)                 # 0.467
PREV_CORRIDOR_SHARE = 188 / 386.0                               # 0.487 (6-day)

# The six Uganda-facing Ituri zones (Lake Albert / West Nile channel).
UGANDA_FACING_ITURI = ["Aru", "Ariwara", "Aungba", "Logo", "Mahagi", "Tchomia"]
UGANDA_FACING_NEW = sum(ZONE_NEW[z][0] for z in UGANDA_FACING_ITURI)   # 4

# *** THE 69th HEALTH ZONE.  SitRep N-0192 (data 22 November) records "Une
#     nouvelle zone de sante (Kibirizi, Nord-Kivu) a ete touchee au cours des
#     dernieres 24 heures" - THE FIRST NEW HEALTH ZONE IN THIS SERIES SINCE
#     EARLY NOVEMBER, after three consecutive weeks frozen at 68 of 178.
#     KIBIRIZI IS IN RUTSHURU TERRITORY, roughly 150 km SOUTH of the Beni-Butembo
#     axis and about 70 km north of Goma - i.e. the first extension of the
#     epidemic TOWARD the Rwandan border and toward the AFC/M23-held corridor.
#     It stands at 1 case / 1 death, so it is a single seeding event, not a
#     cluster; it moves Rwanda's hazard in section 5 and nothing else.
NEW_ZONE = ("Kibirizi", "Nord-Kivu", "2026-11-22", ZONE_28_NOV["Kibirizi"])
ZONES_AFFECTED = (69, 178)      # 38.8 %, against 68/178 (38.2 %) a week earlier

# ---------------------------------------------------------------------------
# THE SURVEILLANCE PIPELINE, weekly aggregates computed from the dailies.
# ALL SEVEN DAYS OF THE ANCHOR WEEK ARE OBSERVED, so no scaling is needed.
LAB_SAMPLES_DAILY = [310, 505, 514, 369, 750, 566, 546]    # Sun 22 - Sat 28 Nov
LAB_POSITIVES_DAILY = list(DAILY_CASES_ANCHOR_WEEK)
FOLLOWUP_DAILY = [75.7, 77.6, 85.1, 82.1, 79.2, 77.6, 74.4]   # % contacts seen
LAB_SAMPLES_WEEK = sum(LAB_SAMPLES_DAILY)                   # 3,560
LAB_POSITIVITY = sum(LAB_POSITIVES_DAILY) / float(LAB_SAMPLES_WEEK)   # 0.1396
FOLLOWUP_MEAN = sum(FOLLOWUP_DAILY) / 7.0                   # 78.81 %
assert sum(LAB_POSITIVES_DAILY) == WK_CASES
# Previous week (Sun-Sat 15-21 Nov), from N-0185..N-0191:
PREV_LAB_SAMPLES_DAILY = [435, 488, 668, 643, 753, 625, 752]
PREV_LAB_POSITIVES_DAILY = [56, 72, 109, 67, 43, 39, 59]
PREV_LAB_SAMPLES = sum(PREV_LAB_SAMPLES_DAILY)              # 4,364
PREV_LAB_POSITIVITY = sum(PREV_LAB_POSITIVES_DAILY) / float(PREV_LAB_SAMPLES)  # 0.1020
PREV_FOLLOWUP_DAILY = [85.1, 81.6, 82.6, 79.2, 85.3, 81.2, 80.4]
PREV_FOLLOWUP_MEAN = sum(PREV_FOLLOWUP_DAILY) / 7.0         # 82.20 %
assert sum(PREV_LAB_POSITIVES_DAILY) == 445
# *** THE CENTRAL SURVEILLANCE FACT OF THIS RUN, AND IT POINTS THE OTHER WAY TO
#     LAST WEEK'S.  SAMPLES FELL 18.4 % (4,364 -> 3,560) WHILE POSITIVITY ROSE
#     37 % (10.20 % -> 13.96 %) AND THE CASE COUNT ROSE 11.7 % (445 -> 497).
#     More cases found on fewer tests is the signature of an epidemic outgrowing
#     its testing, not of a testing expansion inflating counts.  It is the
#     mirror image of last week's "falling yield on a rising volume", which that
#     run called "the strongest decline signal the series has seen".
#     IT IS ALSO PARTLY A BACKLOG REBOUND (section 2), which is why it moves
#     G_NOW and the trend candidates but is damped in SHADE_SURVEILLANCE.
# Contact follow-up DETERIORATED: weekly mean 82.20 % -> 78.81 %, ending at
# 74.4 % on the anchor day, the lowest daily rate in the series.  Nord-Kivu's
# contact list grew 16,126 -> 17,412 (and 19,098 by 29 Nov) with its rate
# falling to 73.7 % (71.5 % on 29 Nov).  Ituri's list continues to swing
# implausibly - 13,214 / 16,529 / 27,955 / 16,746 / 17,027 / 25,268 / 16,447 on
# consecutive days - and is treated as a data-quality warning, not a signal.

# ===========================================================================
# 2. HOW THE PREVIOUS FORECASTS SCORED - TWO NEW SCORED POINTS, NOT ONE
# ===========================================================================
# The missing SitRep N-0191 that forced last run's grid change has since been
# published, so TWO forecasts become scoreable at once.
#
# (a) THE 2026-11-17 RUN, anchor Sat 14 Nov, Sunday-Saturday grid.
#       +1 week ending Sat 21 Nov: forecast median 458 cases / 242 deaths;
#         OBSERVED 445 / 242.  Ratios 0.972 and 1.000.  PIT 0.446 and 0.500 -
#         the single most accurate +1 pair this series has produced.
#       +2 week ending Sat 28 Nov: forecast median 458 cases / 243 deaths;
#         OBSERVED 497 / 246.  Ratios 1.085 and 1.012.  PIT 0.602 and 0.519.
#       Its +2 cumulative median was 12,295 cases / 6,054 deaths against an
#       observed 12,318 / 6,056 - WITHIN 0.2 % AND 0.03 % AT FOURTEEN DAYS.
# (b) THE 2026-11-24 RUN, anchor Fri 20 Nov, Saturday-Friday grid.
#       +1 week ending Fri 27 Nov: forecast median 438 cases / 234 deaths;
#         OBSERVED 12,254 - 11,762 = 492 cases and 6,025 - 5,775 = 250 deaths.
#         Ratios 1.123 and 1.068.  PIT 0.710 and 0.650 - inside the central
#         interval on both metrics but UNDER-FORECAST, and the direction is the
#         point: last run cut its central path BELOW the anchor week for the
#         first time in the series, on three negative trend windows and a
#         three-day positivity collapse, AND THE NEXT WEEK CAME IN 12 % ABOVE
#         ITS MEDIAN.  The decline it read was not there.
#       Its +1 cumulative median 12,200 / 6,009 against an observed
#       12,254 / 6,025.
#   NOTE the two scored weeks overlap by six days (Sat 21 - Fri 27 against
#   Sun 22 - Sat 28), so they are NOT independent observations; they are
#   recorded as two pairs because each scores a different published forecast,
#   and the dependence is disclosed where the calibration is used.
#
# WHAT THIS RUN CHANGES AS A RESULT, stated once here and implemented below:
#   1. THE WEEK GRID RETURNS TO SUNDAY-SATURDAY (section 0).
#   2. `SHADE_SURVEILLANCE` IS RETURNED TO NEUTRAL.  Last run applied a 1.5 %
#      downward reporting drag for strikes and insecurity.  The week it covered
#      came in 12 % ABOVE forecast, and the strike evidence that justified the
#      drag has largely cleared from the SitReps (section 2b).  Shading a
#      reporting system down while it reports more is not defensible.
#   3. `G_LONG` IS CUT TOWARD ZERO, from -0.025 to -0.012 (section 3).  A
#      -2.5 %/week structural decline has now been contradicted by the data in
#      two consecutive scored weeks.
#   4. The decline-reading candidates lose weight to the flat and short-trend
#      candidates (section 3).
#   5. `TREND_BAND` is recomputed by its unchanged formula and comes out
#      MARGINALLY NARROWER (0.0436 -> 0.0401) even though the nested windows
#      have gone back to disagreeing in SIGN: the cross-window disagreement on
#      cases fell more than it rose on deaths (section 4).
PREV_PLUS1 = {"2026-11-17": {"cases": (458, 445), "deaths": (242, 242)},
              "2026-11-24": {"cases": (438, 492), "deaths": (234, 250)}}
# CALIBRATION, +1 cases, realised / forecast, now EIGHTEEN pairs:
CALIB_RATIOS = [0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842,
                1.463, 1.052, 1.128, 1.084, 0.998, 0.913, 0.985, 0.972, 1.123]
#   geometric mean 0.9902, log-sd 0.1818, against the model's implied +1 log-sd
#   of sqrt(1/NB_SIZE_CASES + SIGMA_LEVEL^2 + TAU_DRIFT^2) = 0.2039.
#   THE MODEL IS 12 % WIDER THAN THE EMPIRICAL SPREAD AND 1 % LOW IN THE CENTRE.
#   With eighteen observations the sampling error on a log-sd is about 17 %
#   relative, so the 12 % disagreement is still well inside one standard error
#   and NO WIDTH CHANGE IS TAKEN - the more so because two of the eighteen
#   pairs overlap and the effective sample is smaller than eighteen.

# ---------------------------------------------------------------------------
# 2b. THE OPERATIONAL PICTURE, read from the SitReps themselves.
# LAST RUN'S FOUR SIMULTANEOUS REPORTING FAILURES HAVE LARGELY CLEARED FROM THE
# DAILY REPORTS, and that is checked by counting the word rather than asserted:
# occurrences of "greve"/"grève" per SitRep are
#   N-0191 4, N-0192 1, N-0193 0, N-0194 2, N-0195 1, N-0196 1,
#   N-0197 0, N-0198 0, N-0199 0.
# The Butembo/Katwa/Musienene grève sèche is named in NONE of N-0193..N-0199,
# and all three zones reported cases again in the anchor week (Butembo +6,
# Katwa +20, Musienene +17).  Tchomia's providers' strike is last named in
# N-0194 (24 Nov) and Tchomia still reported zero cases.
# WHAT IS NEW AND NEGATIVE:
#   * 26 Nov (N-0196): "Incident securitaire critique : destruction du PoC PK12
#     Isiro (ZS de Viadana) par des motards en greve" - a point of control
#     destroyed, in Bas-Uele.
#   * 27 Nov (N-0197): the PoCs of Nia-Nia and Iga Barriere (ZS Nizi) stopped
#     temporarily for insecurity; N-0198 records both as STILL NON-FUNCTIONAL.
#   * 29 Nov (N-0199): two bodies intercepted but "non swabes ni securises
#     (0/2 ecart critique)"; a response vehicle stoned; refusals of swabbing
#     after initial family agreement; first-line providers infected.
#   * 27 Nov (N-0197): Nord-Kivu EDS - 122 death alerts to handle, 89 EDS done,
#     79 bodies swabbed, 3 failures for community resistance and refusal of
#     body bags at Musienene.  Ituri EDS 59/81 (72 %), 18 failures (22 %).
# NET: the reporting system is under the same strain it was, but it is NOT
# newly degraded, and the pipeline delivered MORE confirmed cases on FEWER
# samples.  That is why the surveillance shade goes to neutral rather than
# negative, and why the permanent-loss evidence (unswabbed bodies) continues to
# move deliverable 4 rather than the mean of deliverable 1.

# ---------------------------------------------------------------------------
# 2c. INSP'S OWN PUBLISHED Rt PANEL - a primary input this series has never had
# before in this form.  The SE46 weekly bulletin
# (`Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf`, uploaded
# 2026-11-30T09:12:32, CNC meeting of 25 November) carries a table headed
# "Rt et croissance des zones les plus actives, 3 dernieres semaines, au
# 21/11/2026", sourced to `EpiDynamics, Rt_status.zs.table.Weekly_21Nov.csv`:
#
#   zone       cases 7d [delay-corrected]  Rt median  Rt last wk  wks Rt>1  trend
#   Beni            15 [72]                  0.92       0.79        0/3    stable/declining
#   Katwa           15 [29]                  1.06       1.32        3/3    RISING, x2 in 19 d
#   Mandima          9 [39]                  0.92       0.62        1/3    stable/declining
#   Nizi             9 [25]                  1.24       0.98        2/3    stable/declining
#   Rwampara         9 [19]                  0.74       0.74        0/3    stable/declining
#   Mangala          8 [35]                  1.84       1.18        3/3    stable/declining
#   Bunia            6 [30]                  1.07       0.71        2/3    stable/declining
#   Mambasa          5 [19]                  1.02       0.82        2/3    stable/declining
#
# TWO QUANTITIES ARE TAKEN FROM IT, BOTH COMPUTED HERE RATHER THAN QUOTED:
#   (a) THE DELAY-CORRECTED-CASE-WEIGHTED Rt IS 1.096 (unweighted mean 1.101).
#       INSP'S OWN ZONE-LEVEL Rt PANEL IS ABOVE ONE at the end of the week
#       before the anchor week.  At a 15-day serial interval that is +4.3 %
#       per week.  IT IS THE STRONGEST PRIMARY EVIDENCE IN THIS RUN AGAINST A
#       CONTINUING DECLINE, and it is INSP's, not this file's.
#   (b) THE BRACKETED PAIR IS A DIRECT RIGHT-TRUNCATION MEASUREMENT: 76 cases
#       observed in the seven days to 21 November against 268 delay-corrected,
#       i.e. ONLY 28.4 % OF AN ONSET WEEK IS VISIBLE AT THE WEEK'S END on
#       INSP's own correction.  This is used in deliverable 5 (section 7) as a
#       SECOND, INDEPENDENT anchor beside the hub's completion curve.
EPIDYN_21NOV = [("Beni", 15, 72, 0.92), ("Katwa", 15, 29, 1.06),
                ("Mandima", 9, 39, 0.92), ("Nizi", 9, 25, 1.24),
                ("Rwampara", 9, 19, 0.74), ("Mangala", 8, 35, 1.84),
                ("Bunia", 6, 30, 1.07), ("Mambasa", 5, 19, 1.02)]
_ed_obs = sum(z[1] for z in EPIDYN_21NOV)                      # 76
_ed_cor = sum(z[2] for z in EPIDYN_21NOV)                      # 268
EPIDYN_VISIBLE_SHARE = _ed_obs / float(_ed_cor)                # 0.2836
EPIDYN_RT_WEIGHTED = sum(z[2] * z[3] for z in EPIDYN_21NOV) / float(_ed_cor)  # 1.0963
EPIDYN_RT_MEAN = sum(z[3] for z in EPIDYN_21NOV) / len(EPIDYN_21NOV)          # 1.1013

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# NINE candidates for the week ending Sat 5 December, blended in logs.  The
# weights are the judgment; the candidate values are arithmetic on the observed
# series or quotations from a named external source.
CAND_FLAT = float(WK_CASES)                                     # 497.0
CAND_CONTINUATION = WK_CASES * (WK_CASES / 445.0)               # 555.1
CAND_LEVEL_REVERSION_4 = sum(CASES_SERIES[-4:]) / 4.0           # 462.75
CAND_LEVEL_REVERSION_3 = sum(CASES_SERIES[-3:]) / 3.0           # 466.0
CAND_TREND_4WK = FITS["cases"][4]   # 492.6
CAND_TREND_6WK = FITS["cases"][6]   # 454.1
CAND_TREND_8WK = FITS["cases"][8]   # 475.2

# *** THE PUBLISHED-MODEL CANDIDATE.  epiforecasts/BVDOutbreakSize, the newest
#     build available at this cutoff.  ITS WEIGHT RISES SHARPLY, 0.07 -> 0.12,
#     AND THE REASON IS A SCORE, NOT A PREFERENCE.  For the week ending Friday
#     27 November the published model's candidate was 504 against an observed
#     492 - AN ERROR OF -2.4 %, THE BEST OF THE NINE CANDIDATES AND BETTER THAN
#     THIS FILE'S OWN BLEND (440, an error of +11.8 %).  Last run cut its weight
#     to 0.07 partly because "its R_t has been noise around the threshold rather
#     than a crossing"; the week that followed showed the noise-around-one
#     reading was the right one and the decline reading was not.
#     THE BUILD.  `epiforecasts/BVDOutbreakSize`, release `results-v3.3.0`
#     (tag commit c24bc0bc, 2026-11-26T15:01:42Z), DATA CUT 24 NOVEMBER 2026
#     (INSP SitRep N-0194), carrying `as_of` cumulative 12,021 / 5,904 - which
#     reproduces N-0194 exactly.  Site last built 2026-11-30.  Fit passes with
#     warnings: worst R-hat 1.022, min bulk ESS 60, 0 divergences in 2,000 draws
#     (worst R-hat across all twelve fits 1.079, on DRC deaths).
#       R_T 0.9812 (90 % CrI 0.7197-1.3611), P(R_t>1) = 0.4605
#       modelled CFR 0.5162 (90 % 0.40-0.63)
#       generation interval mean 13.03-16.16 days (90 %)
#     *** AND A STRUCTURAL CHANGE THIS RUN HAS TO HANDLE: THE MODEL NOW
#         PUBLISHES ONLY A SEVEN-DAY HORIZON.  Where last run could read four
#         weeks straight off it, the only published week is 25 NOVEMBER -
#         1 DECEMBER:
#           confirmed cases  500 (90 % 368-675)
#           confirmed deaths 237 (90 % 184-299)
#         THIS RUN'S +1 WEEK IS 29 NOVEMBER - 5 DECEMBER, four days later, so
#         the candidate is the model's weekly level carried forward four days at
#         THE MODEL'S OWN IMPLIED WEEKLY GROWTH, computed from its own R_T and
#         its own generation interval - not from this file's trend:
#           g_model = log(R_T) * 7 / GI_mean = log(0.9812) * 7/14.57 = -0.00912/wk
#           shift   = exp(g_model * 4/7) = 0.99480
#         The model is almost exactly flat, so the shift moves the candidate by
#         three cases.  IT IS DONE EXPLICITLY RATHER THAN IGNORED.
#     *** A CORRECTION TO LAST RUN'S REFERENCE.  Last run cited `results-3559`
#         for the 20 November cut; the model's own archive index now labels that
#         cut `results-3564` with slightly different numbers (R_T 0.9606,
#         P(R_t>1) 0.4085).  The sequence of P(R_t>1) across six cuts is
#         0.445 (9 Nov) -> 0.397 (14 Nov) -> 0.489 (16 Nov) -> 0.520 (18 Nov) ->
#         0.409 (20 Nov) -> 0.461 (24 Nov).  STILL NOISE AROUND THE THRESHOLD,
#         AND THE LATEST MOVE IS BACK UP.
PUBLISHED_MODEL_WEEK_CASES = 500.0      # week 25 Nov - 1 Dec, median
PUBLISHED_MODEL_WEEK_DEATHS = 237.0
PUBLISHED_MODEL_RT = 0.9812
PUBLISHED_MODEL_GI_MEAN = 14.57         # midpoint of the 90 % CrI 13.03-16.16
_g_model = math.log(PUBLISHED_MODEL_RT) * 7.0 / PUBLISHED_MODEL_GI_MEAN
_shift4d = math.exp(_g_model * 4.0 / 7.0)
CAND_PUBLISHED_MODEL = PUBLISHED_MODEL_WEEK_CASES * _shift4d          # 497.4
CAND_PUBLISHED_MODEL_DEATHS = PUBLISHED_MODEL_WEEK_DEATHS * _shift4d  # 235.8
PUBLISHED_MODEL_TAG = "results-v3.3.0, data cut 2026-11-24"

# *** THE HUB CANDIDATE.  BDBV Modeling Hub (InsightNet-US).  ITS WEIGHT FALLS
#     0.13 -> 0.11.  For the same scored week its candidate was 433.3 against an
#     observed 492 - AN ERROR OF +13.5 %, the second worst of the nine.  The
#     hub's settled ~410-425 ensemble was settling on the wrong level.  It is
#     not cut further because thirteen independent teams with a collapsing
#     between-model spread remain a genuine outside view, and one scored week
#     is one scored week.
#     THE ROUND.  Reference date 2026-11-28, repo HEAD a02374a7; the dashboard
#     artefact `BDBV-dashboard-ensemble` (generated 2026-11-30T15:04:51Z) pools
#     ELEVEN member models (ten teams plus the ensemble; `BDBVHub-baseline` is
#     excluded from the dashboard).  THE HUB STILL PUBLISHES NO OFFICIAL
#     ENSEMBLE - this is a dashboard artefact and is labelled as such.
#       ensemble medians, weekly incident confirmed cases BY ONSET, DRC national:
#         w/e 2026-11-28  482.0   (nowcast; 95 % 257-832)
#         w/e 2026-12-05  481.5   (95 % 236-900)   <-- THIS RUN'S +1
#         w/e 2026-12-12  476.0
#         w/e 2026-12-19  475.5
#       THERE IS NO w/e 2026-12-26 ENSEMBLE: the round's furthest horizon is +3.
#     *** THE HUB'S LEVEL JUMPED AND THE REASON IS BACKFILL, NOT A NEW VIEW.
#         Last round's ensemble sat at ~420 a week; this round's sits at ~480.
#         Its target data were revised up hard in between - onset week 11-14
#         went 361 -> 467 and 11-21 went 127 -> 407 between the two vintages.
#         The hub was not wrong about the trend; it was reading a
#         right-truncated series.  That is exactly the quantity deliverable 5
#         measures, and it is why the hub's 433 candidate missed last week.
#     *** THE WEEK MAPPING IS NOW EXACT.  The hub's weeks are SUNDAY-SATURDAY,
#         which is this run's restored grid, so NO DAY-WEIGHTING IS NEEDED for
#         the first time in this series.
#     THE ADJUSTMENT.  The hub's target is confirmed cases by SYMPTOM-ONSET
#     week, final revised; this run forecasts cases by REPORT date.  Measured on
#     the two most mature onset weeks against this file's report-date series:
#       onset week 2026-10-17: 432 against a report-date 477  = 0.906
#       onset week 2026-10-24: 539 against a report-date 509  = 1.059
#       aggregate (432+539)/(477+509) = 971/986 = 0.9848
#     0.985 IS USED, UP FROM LAST RUN'S 0.97, and the 0.906-1.059 spread is
#     disclosed rather than hidden.  The ratio moved because onset week 10-24
#     kept growing (496 -> 528 -> 539 across three vintages).
HUB_ENSEMBLE_W1205 = 481.5
HUB_RAW = HUB_ENSEMBLE_W1205
HUB_ONSET_TO_REPORT = 0.985     # 971/986, onset weeks 2026-10-17 and 2026-10-24
CAND_HUB = HUB_RAW / HUB_ONSET_TO_REPORT                            # 488.8

CAND_WEIGHTS = {"flat": 0.26, "continuation": 0.09,
                "level4": 0.08, "level3": 0.07,
                "trend4": 0.08, "trend6": 0.09, "trend8": 0.10,
                "published": 0.12, "hub": 0.11}
#   FLAT 0.26 (was 0.27), at 497.  Trimmed one point only.  The level has now
#     survived two grid changes and ten weeks between 434 and 538 with no trend
#     a human eye can see; it remains the largest single weight.
#   CONTINUATION 0.09 (was 0.08), at 555.1.  RAISED ONE POINT, and the reason is
#     symmetric with last run's reasoning rather than opposed to it: last run
#     cut it because it pointed UP while every trend window pointed down.  This
#     week the short window points up too, so the candidate is no longer the
#     lone contrarian.  It is still the highest of the nine and still carries
#     little information, which is why the raise is one point.
#   LEVEL REVERSION, 4-week and 3-week, 0.15 combined, HELD at 0.08/0.07, now at
#     462.8 and 466.0.  Held rather than cut for the first time in four runs:
#     the 4-week version scored 1.043 on the week just observed, second best of
#     the nine, having been the candidate that said 446 was a low draw.
#   THE THREE TREND WINDOWS, 0.27 combined (was 0.30), NO LONGER EQUALLY
#     WEIGHTED: trend4 0.08, trend6 0.09, trend8 0.10.  THE EQUAL SPLIT IS
#     ABANDONED BECAUSE THE SHORTEST WINDOW HAS NOW BEEN THE WORST CANDIDATE OF
#     THE NINE TWO RUNS RUNNING (402.0 against an observed 492, a 22 % error),
#     and because a four-point log-linear fit that swings -6.25 % -> +2.54 % on
#     one observation is demonstrably the noisiest of the three.  The tilt is
#     deliberately shallow - one point per window - because the ordering is a
#     judgment about estimator variance, not about the direction of the
#     epidemic, and this week trend4 happens to point UP, so the tilt does not
#     push the blend either way.
#   PUBLISHED MODEL 0.12 (was 0.07).  THE LARGEST SINGLE WEIGHT MOVE IN THIS
#     DELIVERABLE FOR SIX RUNS, AND IT IS A SCORE: 504 against an observed 492,
#     the best of the nine and the only one within 5 %.  It is not raised
#     further on one week.
#   HUB 0.11 (was 0.13).  433.3 against an observed 492, +13.5 % low, second
#     worst of the nine.  Cut two points, not more, because thirteen
#     independent teams with a collapsing between-model spread remain a genuine
#     outside view and one scored week is one scored week.

assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL,
          "hub": CAND_HUB}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))

# ---- how last run's nine candidates actually scored, used above ------------
# For the week ending Friday 27 November, observed 492 confirmed cases:
LAST_RUN_CANDIDATE_SCORES = {        # candidate value -> observed / candidate
    "published": (504.0, 492 / 504.0),      # 0.976  BEST
    "level4": (471.5, 492 / 471.5),         # 1.043
    "trend8": (456.7, 492 / 456.7),         # 1.077
    "continuation": (455.2, 492 / 455.2),   # 1.081
    "level3": (449.3, 492 / 449.3),         # 1.095
    "flat": (446.0, 492 / 446.0),           # 1.103
    "hub": (433.3, 492 / 433.3),            # 1.135
    "trend6": (433.2, 492 / 433.2),         # 1.136
    "trend4": (402.0, 492 / 402.0),         # 1.224  WORST
}

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.990
#   THE DRAG IS CUT FROM 1.5 % TO 1.0 %, NOT REMOVED.  Last run applied 0.985
#   for four simultaneous reporting failures and the week it covered came in
#   12 % ABOVE forecast, so the drag was too large - but the evidence has not
#   gone away, it has CHANGED CHARACTER, from strikes (recoverable delay) to
#   armed-conflict access loss (partly permanent, partly delayed).
#   WHAT CLEARED, AND IT IS MOST OF LAST RUN'S CASE:
#     * THE BUTEMBO/KATWA/MUSIENENE GREVE SECHE ENDED 24-25 NOVEMBER.  Radio
#       Moto, 25 November, from a UNICEF-hosted briefing at Butembo: the two
#       health zones confirmed the movement and "les agents ont repris le
#       service... en attendant que leurs revendications... soient prises en
#       compte".  NO SETTLEMENT, NO ARREARS PAID - so recurrence risk is high -
#       but the zones are working, and all three reported cases again (Butembo
#       +6, Katwa +20, Musienene +17).  The SitReps corroborate: BRAVO-study
#       vaccination never stopped at Katwa or Butembo even at the height of the
#       strike (N-0191: 88 doses, 54 Katwa / 34 Butembo), and by N-0197 the
#       daily total was 194 (Beni 97, Katwa 70, Butembo 27).
#     * THE BAS-UELE PK25 KOTELI DRY STRIKE IS RESOLVED: N-0197 records a corpse
#       intercepted at Koteli AND SWABBED, where N-0191 recorded the strike
#       blocking swabs.
#     * "greve" appears 4 times in N-0191 and ZERO times in N-0197, N-0198 and
#       N-0199.
#     * THE PIPELINE DELIVERED: more confirmed cases on 18 % FEWER samples.
#   WHAT IS NEW, UNRESOLVED AND INSIDE THE +1 WINDOW, AND IS WHY THE DRAG IS
#   NOT ZERO - all of it is armed-conflict access loss, which is the one kind
#   of reporting failure that does NOT come back as a backlog:
#     * WHO WITHDREW ITS EBOLA RESPONSE TEAM FROM MONGBWALU (24-26 November)
#       and relocated it to Bunia as FARDC-CRP fighting spread through Djugu;
#       no source reports a return.  Mongbwalu carries 749 cumulative cases.
#     * The CRP (Lubanga's Convention pour la Revolution Populaire) took Lopa,
#       Lindji and advanced on IGA-BARRIERE (Nizi health zone, ~25 km north of
#       Bunia) on 22 November; FARDC retook them 26 November; fighting at Jina
#       continued to 29 November with only "une accalmie precaire" reported.
#       At least 10 dead on 24 November alone.
#     * A WHO/MoH TEAM WAS TRAPPED THREE DAYS in a hospital at Akwe (Djugu) and
#       evacuated to Bunia on 24 November.
#     * SEVEN OF SEVENTEEN HEALTH CENTRES IN MAMBASA-CENTRE closed after ADF
#       incursions (Radio Okapi, 20 November); the Juhudi health centre in
#       Nia-Nia was set on fire.
#     * THE BAFWASENDE (Tshopo) RESPONSE HAS BEEN SUSPENDED SINCE END-OCTOBER
#       after two response workers were killed; a restart was still only being
#       "prepared" on 28 November.
#     * 29 NOVEMBER: the Ngongolio health centre (Beni) was vandalised with an
#       attempted arson by youths acting on Ebola rumours (N-0199 and Radio
#       Moto); 26 window panes and PPE destroyed.
#     * Three points of control remain non-functional for insecurity - Avakubi
#       (Nia-Nia), Iga-Barriere (Nizi) and Butuhe (Nord-Kivu, dark since a
#       provider was killed on 26 September).
#     * Haut-Uele ran at 3 OF 13 LABORATORIES all week.
#   THE ARITHMETIC OF THE 1 %: the Djugu zones directly affected - Mongbwalu,
#   Nizi, Fataki, Mangala - produced 29 of the anchor week's 497 cases.  A
#   one-third loss of reporting in those zones for part of one week is about
#   5 cases, which is 1.0 % of the week.  THAT IS WHERE THE NUMBER COMES FROM.
#   IT IS NOT LARGER BECAUSE displacement into Bunia (>30,000 in Djugu in one
#   week, OCHA via secondary reporting) moves people INTO the best-surveilled
#   part of the province, and Bunia's own PoE screened a record 139,602
#   travellers on 29 November.

SHADE_CONTROL_MEASURES = 1.000
#   HELD AT EXACTLY NEUTRAL for a fifth run.  Whatever downward pressure control
#   exerts inside four weeks is carried by G_LONG, where it belongs.  The one
#   lever that could move independently is vaccination and it still cannot be
#   counted inside this horizon: Ervebo is a Zaire-ebolavirus vaccine used
#   off-label under compassionate use (~11,350 people by mid-November, WHO AFRO
#   Sitrep 27, which states no consolidated national total is published), and
#   the first BDBV-SPECIFIC efficacy trial - ChAdOx1 BDBV Phase 2/3 - BEGAN IN
#   BUNIA ON 30 NOVEMBER 2026, i.e. one day before this forecast date, with
#   results expected in 2027.  A trial that starts the day before the anchor
#   cannot change reported counts inside four weeks.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   -> THE +1 CENTRAL PATH IS ABOUT 485 CASES, i.e. about -2.4 % ON THE OBSERVED
#   ANCHOR WEEK OF 497 BUT ABOVE EVERY WEEK BEFORE IT SINCE 24 OCTOBER.
#   THE STATEMENT IS: 497 WAS A HIGH DRAW FROM A LEVEL NEAR 485, NOT THE START
#   OF A WAVE AND NOT A RETURN TO 445.  Four things put it there and they are
#   worth naming because they nearly cancel:
#     UP:   G_NOW is now positive (+0.45 %/wk); INSP's own Rt panel reads 1.096;
#           the hub ensemble moved up to ~480; the published model's week is 500.
#     DOWN: the anchor week sits 11.7 % above the previous week and 9.2 % above
#           the four-week mean, so some of it is a high draw; the first day of
#           the +1 week, Sunday 29 November, printed 48 cases against an anchor-
#           week daily mean of 71 (N-0199) - ONE DAY, NOT A TREND, and it enters
#           only as a caution, not as a parameter; and the 1 % surveillance drag.

G_LONG = -0.012
#   CUT TOWARD ZERO from -0.025, held for three runs before this.  -0.012/week
#   is a halving time of 58 weeks; over the four-week horizon, compounded
#   through PHI, it moves the weekly count by about 1 %.
#   WHY IT IS CUT, and every item is dated:
#     * A -2.5 %/WEEK STRUCTURAL DECLINE HAS BEEN CONTRADICTED IN TWO
#       CONSECUTIVE SCORED WEEKS (section 2): 445 against a 458 forecast is
#       consistent with it, but 497 against 458 and 492 against 438 are not.
#     * INSP'S OWN Rt PANEL READS 1.096 case-weighted at 21 November
#       (section 2c).  No official document anywhere publishes an Rt below one.
#     * THE WHO DIRECTOR-GENERAL, 17 NOVEMBER: the case count "more than
#       doubled in the three months" since the August EC meeting; "the outbreak
#       is still expanding in some areas... Progress in some places is not
#       control of the outbreak as a whole."
#     * AFRICA CDC, 20 and 25 NOVEMBER: "a sustained plateau and not yet
#       declining", ~460-480 confirmed cases a week since late September; the
#       Continental Plan of 25 November calls the epidemic "in an acute phase,
#       requiring intensified action".
#     * US CDC's CFA still judges the RISING Scenario C most likely, with five
#       of eight indicators C-only and none consistent with a controlled
#       Scenario A.  The PHEIC was maintained on 18 November and the Temporary
#       Recommendations of 25 November open by saying the epidemic's drivers
#       "continue".
#   WHY IT IS NOT CUT TO ZERO OR ABOVE:
#     * The thirteen-week slope is still -0.92 %/wk on cases and the six-week
#       window is -1.37 %.
#     * WHO AFRO's 21-day comparison (weeks 44-46 against 41-43) is -6.7 % on
#       cases and -4.6 % on deaths, and incidence FELL in 28 health zones
#       against rising in 22.
#     * Ituri, still two-thirds of the epidemic, is declining (-12.1 % over
#       21 days on AFRO's comparison) even as Nord-Kivu grows.
#   WHAT THE PARAMETERS ACTUALLY PRODUCE, stated plainly so the comment and the
#   numbers cannot drift apart: with MU_DRIFT = -0.0254 and PHI = 0.75 the mean
#   weekly log steps are -2.54 %, -2.21 %, -1.95 %, -1.75 %, converging on
#   G_LONG.  THIS RUN THEREFORE FORECASTS A MILD, SLOWING PULL-BACK FROM AN
#   ELEVATED WEEK, not a decline regime and not a wave: the +1 median sits at
#   482, below the anchor week's 497 but ABOVE every week since 24 October.
#   The pull-back is in the BLEND (seven of nine candidates sit below 497), not
#   in G_LONG, which was cut in half.

PHI = 0.75
#   Persistence of the path-level drift toward G_LONG.  Unchanged for eleven runs.

TAU_DRIFT = 0.150
#   Path-level (persistent) uncertainty in the weekly rate.  Unchanged.  This is
#   the term that compounds fastest with horizon, and it is the term that
#   carries the risk of a renewed strike wave (N-0199's unpaid bonuses) or a
#   security collapse - neither of which belongs in the mean.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level.
#   HELD.  EIGHTEEN SCORED +1 PAIRS (section 2): geometric mean 0.9902, log-sd
#   0.1818 against the model's implied 0.2039.  The model is 12 % WIDER than the
#   empirical spread; with eighteen observations the sampling error on a log-sd
#   is ~17 % relative, so that is inside one standard error, and two of the
#   eighteen pairs overlap so the effective sample is smaller still.  NO WIDTH
#   CHANGE IS TAKEN.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 x (week k-1 latent cases) +
#   0.55 x (week k latent cases).  Deaths lag cases by roughly half a week.
#   Unchanged for eleven runs.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME NINE
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  THE HUB DOES NOT FORECAST DEATHS - re-verified this
#   week - so its death candidate is its CASE candidate carried through the
#   observed FOUR-WEEK RATIO OF TOTALS.  That is a derived value, not a
#   published one, and it is labelled as such.
RATIO_4WK_OF_TOTALS = sum(DEATHS_SERIES[-4:]) / float(sum(CASES_SERIES[-4:]))   # 0.5149
DEATH_CANDS = {
    "flat": float(WK_DEATHS),                          # 246.0
    "continuation": WK_DEATHS * (WK_DEATHS / 242.0),   # 250.1
    "level4": sum(DEATHS_SERIES[-4:]) / 4.0,           # 238.25
    "level3": sum(DEATHS_SERIES[-3:]) / 3.0,           # 244.33
    "trend4": FITS["deaths"][4],                       # 258.0
    "trend6": FITS["deaths"][6],                       # 229.9
    "trend8": FITS["deaths"][8],                       # 248.7
    "published": CAND_PUBLISHED_MODEL_DEATHS,          # 235.8
    "hub": CAND_HUB * RATIO_4WK_OF_TOTALS,             # 251.7  (derived)
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 comes out at 0.4942, DOWN from last run's 0.5296, and the fall
#   is DERIVED rather than chosen: the anchor week's own reported death/case
#   ratio is 0.4950, the lowest since the week ending 7 November, and the
#   thirteen-week geometric mean is 0.5007.  0.4942 LANDS ESSENTIALLY ON THE
#   ANCHOR WEEK'S OWN RATIO AND JUST BELOW THE LONG-RUN MEAN, having been derived from an independently constructed death
#   blend rather than set to it.
#   WHAT PULLS IT DOWN FROM LAST RUN'S 0.5296: the anchor week added 52 more
#   cases than the week before but only 4 more deaths, so the extra cases came
#   without proportional extra deaths - the signature of a week in which
#   case-finding, not mortality, moved.
#   WHAT KEEPS IT FROM FALLING FURTHER: Nord-Kivu, whose provincial CFR is
#   56.1 % against Ituri's 47.2 %, took 50.9 % of the week's cases and 59.0 % of
#   its deaths, and its 253-case week is still feeding deaths through LAG_W; the
#   four-week ratio of totals is 0.5149; and the published model's own death
#   path (237 against 500) implies 0.474, below this run's.

RATIO_SD = 0.060
RATIO_WEEK_SD = 0.070
#   RATIO_SD HELD for a fifth run; RATIO_WEEK_SD RAISED 0.060 -> 0.070.
#   The empirical log-sd of the thirteen Sunday-Saturday reported death/case
#   ratios is 0.0633 (geometric mean 0.5007), essentially unchanged.  THE RAISE
#   IS NOT FITTED TO THAT; IT IS FITTED TO AN OBSERVED INSTABILITY IN DEATH
#   ASCERTAINMENT.  Ituri's safe-burial swab coverage inside the anchor week ran
#   51/73 (21 Nov), 42 (23 Nov), 9/74 (25 Nov), 17 (26 Nov), 5/81 with 18
#   failures (27 Nov), 56/76 (28 Nov) - the ascertainment of community deaths
#   moved by a factor of ten inside seven days.  That is week-level noise in the
#   REPORTED death-to-case ratio and belongs in RATIO_WEEK_SD (the independent
#   weekly wobble), not in RATIO_SD (the persistent path-level ratio error).
#   The two components together are sqrt(0.060^2 + 0.070^2) = 0.0922, against
#   the observed 0.0633 - deliberately wider, because the observed series is
#   thirteen weekly aggregates and cannot see within-week ascertainment swings.

RATIO_MIN, RATIO_MAX = 0.30, 0.70
#   Hard clip on the path-level reported ratio.  The observed range over the
#   whole outbreak is 0.447-0.550, so the clip binds on essentially no path.

NB_SIZE_DEATHS = 125
#   Counting noise on deaths.  Larger than the case size (relatively less noisy)
#   because deaths are generated from a case path that already carries its own
#   noise.

N_PATHS = 200000
SEED = 20261201

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509 503 453 456 445 497
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
#              +0.007 -0.024 +0.111
#   nested windows: 4wk +0.02537, 6wk -0.01372, 8wk +0.00199; mean +0.0045
#   THE CURRENT REGIME IS A FLAT PLATEAU WITH A FAINT UPWARD TILT: +0.45 % per
#   week, where last run read -3.15 %.  Rt proxy with a ~15-day serial interval:
#   exp(+0.0045 x 15/7) = 1.010.
#   THE OUTSIDE BRACKETS THIS CLOSELY FOR ONCE:
#     * INSP's own EpiDynamics zone panel at 21 November: case-weighted Rt
#       1.096, unweighted 1.101 - ABOVE this estimator.
#     * WHO AFRO's 21-day comparison, weeks 44-46 against 41-43: -6.7 % on
#       cases, i.e. -2.3 %/wk - BELOW this estimator.
#     * Africa CDC: "a sustained plateau and not yet declining", ~460-480 a
#       week since late September - essentially AT this estimator.
#     * The WHO DG, 17 November: "400 to 500 new cases are reported each week".
#     * US CDC's CFA: rising Scenario C, unchanged since 2 November.
#   THIS ESTIMATOR IS NOW IN THE MIDDLE OF THE PUBLISHED RANGE rather than at
#   its pessimistic-for-the-epidemic end, which is where it sat last week.
#
# NEW CONFIRMED DEATHS (Sun-Sat): 264 300 224 202 213 222 225 280 262 220 245 242 246
#   log steps: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175
#              +0.108 -0.012 +0.016
#   nested windows: 4wk +0.03228, 6wk -0.02223, 8wk +0.00604; mean +0.0054
#   THE TWO METRICS HAVE CONVERGED: cases +0.45 %/wk against deaths +0.54 %/wk,
#   a gap of 0.09 points where last week it was 2.1.  Both read "flat".  The
#   anchor week's reported death-to-case ratio, 0.4950, is the LOWEST since the
#   week ending 7 November and below the thirteen-week geometric mean of 0.5007
#   - i.e. the week's extra cases did not come with proportionally extra
#   deaths, which is what a week driven partly by faster case-finding looks
#   like.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # +0.0045
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0054
#   The equal-weighted mean of three NESTED log-linear windows (4, 6 and 8
#   weeks).  Unchanged in definition for six runs.  NOTE that section 3 tilts
#   the three trend CANDIDATES (0.08/0.09/0.10) while G_NOW keeps them equal.
#   That is deliberate and is disclosed: the candidate weights are a judgment
#   about which ESTIMATOR predicts next week best, while G_NOW is a description
#   of the current regime, where using every window equally is the neutral
#   choice.  The two differ by 0.0004 on cases if the tilt is applied to G_NOW
#   as well, which changes no published probability.

TREND_BAND = 0.0401
#   RECOMPUTED BY THE UNCHANGED FORMULA, not chosen: the four-way mean of two
#   measures, per metric, of how well the current regime is known -
#       2 sd across the three nested windows:  cases 0.0393, deaths 0.0545
#       2 se of the 6-week log-linear fit:     cases 0.0292, deaths 0.0372
#   whose mean is 0.04007.
#   IT NARROWS MARGINALLY (0.0436 -> 0.0401) EVEN THOUGH THE WINDOWS HAVE GONE
#   BACK TO DISAGREEING IN SIGN, and the reason is worth stating because it is
#   counter-intuitive: the cross-window disagreement on CASES FELL (0.0568 ->
#   0.0393) by more than it ROSE on deaths (0.0386 -> 0.0545), and both 6-week
#   standard errors fell.  The sign disagreement is about WHERE the windows sit
#   relative to zero; the band measures how far apart they are from EACH OTHER,
#   and this week they are closer together while straddling zero.
#   One shared band is used because the spec asks for one classification rule.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1171   band(2) 0.0875   band(3) 0.0750   band(4) 0.0680

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region ESCAPES the continued-trend region.
#   WITH G_NOW NEARLY ZERO ON BOTH METRICS THIS RUN, THE PLATEAU REGION IS
#   ENTIRELY CONTAINED IN CONTINUED_TREND AT EVERY HORIZON AND ON BOTH METRICS,
#   SO `plateau` PRINTS 0.00 EVERYWHERE.  THIS IS DERIVED, NOT EXCUSED, AND IT
#   IS THE CORRECT ANSWER: when the current trend IS flat, a flat outcome is
#   CONTINUATION of that trend, not a change of regime.  Last run printed a
#   single non-zero plateau cell (0.02 at +1 on cases) precisely because its
#   G_NOW of -0.0315 was steep enough for the two regions to separate; this
#   run's +0.0045 is not.  The spec's "up-then-down" paths are still captured -
#   they are classified on the NET endpoint change, which for such a path is
#   near zero, and near zero is the middle of `continued_trend`.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed -
# 15 imported from DRC and 5 locally acquired - and 2 deaths; last case 21 June,
# last patient discharged 16 July, Uganda declared transmission interrupted on
# 28 July and WHO completed the 42-day countdown on 27-28 August).  THAT IS NOW
# TWENTY-THREE CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through the outbreak's
# largest weeks.  Re-verified for this window against the US CDC situation
# summary (30 Nov, data to 27 Nov), the ECDC event page 2026-EIP-00026
# (26 Nov, data to 24 Nov), WHO AFRO External Situation Report 27, WHO DON630,
# the Africa CDC Six-Month Report and Continental Plan, and UN News (30 Nov).
# EVERY ONE lists the same four non-DRC countries with cases - Uganda (ended),
# France (ended), Kenya and Nigeria - and NO NEIGHBOUR APPEARS IN ANY OF THEM.
# NO SUSPECTED, ALERT OR CONFIRMED BDBV CASE WAS REPORTED IN ANY NEIGHBOUR
# BETWEEN 20 NOVEMBER AND THIS CUTOFF.
#
# THE TWO OPEN NON-NEIGHBOUR EPISODES ARE BOTH CLOSING WITHOUT ONWARD SPREAD,
# and that is the single most important new containment evidence of the week:
#   * KENYA: 9 confirmed / 2 deaths, all one transmission chain from the index
#     case confirmed 6 October; last confirmed case 19 October; last patient
#     discharged 11 November and the FINAL 11 CONTACTS RELEASED FROM QUARANTINE
#     THE SAME DAY; the 42-day countdown began 12 November and ends ~24 December.
#   * NIGERIA: 1 imported case confirmed 20 October, medevaced to Switzerland
#     26 October and discharged 11 November; ALL 62 CONTACTS COMPLETED 21-DAY
#     FOLLOW-UP ON 13 NOVEMBER WITH NO SECONDARY CASES; countdown ends ~8 Dec.
#
# WHAT THE QUANTITATIVE LITERATURE SAYS, and it disagrees with itself (unchanged
# since last run; no new quantitative importation estimate was published):
#   * Lancet Infect Dis recalibrated stochastic model, 12-week importation
#     probabilities: Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %,
#     Burundi 2.0 %.  Covers only four countries.
#   * Fanelli, Parino et al. (medRxiv v2, 4 September 2026): neighbouring
#     countries account for 93 % of estimated continental importation risk.
#     High-risk quartile includes South Sudan, Rwanda, Zambia, Tanzania,
#     Burundi, Angola and CAR.  REPUBLIC OF THE CONGO IS CLASSIFIED LOW RISK.
#     Readiness gaps largest in South Sudan, Burundi and CAR.
#   * WHO's Q3 2026 BVD-readiness scores (28 August, still the only published
#     country-by-country numbers and NOT refreshed): Rwanda 94 %, Zambia 70 %,
#     South Sudan 65 %, Angola 64 %, Tanzania 53 %, Republic of the Congo 50 %,
#     CAR 38 %, Burundi no data, Uganda not assessed.  (South Sudan's own
#     national readiness self-assessment reached 72.5 % by end-October.)
# *** THE ADMINISTRATIVE RISK PICTURE WAS REFRESHED ON 25 NOVEMBER AND IT DID
#     NOT MOVE.  The IHR Temporary Recommendations issued 25 November (risk
#     levels as of 16 November) place ALL NINE NEIGHBOURS in the same "High"
#     connectivity group - Angola, Burundi, CAR, Ethiopia, Republic of Congo,
#     Rwanda, South Sudan, Tanzania, Uganda, Zambia, plus Djibouti, Somalia and
#     Sudan.  WHO therefore still does not differentiate between the nine, and
#     every differentiation below is this file's, built from DRC-side geography.
#     WHO AFRO's own prioritisation (Sitrep 27, as of 18 October) DOES
#     differentiate: Priority 1B = Uganda, CAR, South Sudan, Republic of the
#     Congo, Burundi, Rwanda; Priority 2 = Angola, Tanzania, Zambia.  The
#     ordering below is consistent with that split.

EXPOSURE_ELASTICITY = 0.75
#   HELD at 0.75.  Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  The elasticity says how much of a change in
#   the NATIONAL count passes through to BORDER exposure.
#   HELD BECAUSE CORE AND PERIPHERY MOVED TOGETHER THIS WEEK for the first time
#   in a month: the national count rose 11.7 % and the Kasindi corridor's
#   absolute intensity rose 5.8 % per day (31.3 -> 33.1 cases/day), with its
#   share only slipping 48.7 % -> 46.7 %.  When border and nation move in the
#   same direction, there is no case for trimming the pass-through further, and
#   no case for restoring it to 1.0 either, since the border moved only half as
#   fast as the headline.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~14-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case 14 October).

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0480 -> 0.0505, RAISED 5.2 %, AND THE RAISE IS THE CORRIDOR
    #    INTENSITY, COMPUTED NOT ASSERTED.  The twelve Kasindi-corridor zones
    #    took 232 of 497 cases over seven days = 33.1 cases/day, against
    #    188 over six days = 31.3/day last week: +5.8 %.  The hazard is raised
    #    by slightly less than that.
    #    THE CORRIDOR IS NOW CONFIRMED AS A LEVEL, NOT A SPIKE.  Its share went
    #    33.1 % -> 48.7 % -> 46.7 % over three weeks; last run called the
    #    rebound a reversal of its own 19 % cut and this week it holds.  Beni
    #    alone added 110 cases (22.1 % of the national week) and 63 deaths
    #    (25.6 % of national deaths), on top of +107 the week before - a steady
    #    ~108/week, the largest single-zone load in the country.  Mutwanga +25,
    #    Mabalako +24, Oicha +22 all grew; WHO AFRO's 21-day comparison already
    #    had Beni +19.7 % and Mutwanga +153.6 %.
    #    WHAT HOLDS THE RAISE TO 5 % AND NOT 20 %:
    #    (a) UGANDA'S 19 NOVEMBER CONTROLS ARE NOW IN THEIR THIRD WEEK: health
    #        risk assessment and 21-DAY QUARANTINE or monitored self-isolation
    #        for returning Ugandans across 34 border districts, day scholars
    #        banned from crossing, prior approval to transport bodies, written
    #        MoH authorisation for mass gatherings, enhanced Entebbe screening.
    #    (b) THE MPONDWE-LHUBIRIHA CROSSING REMAINS CLOSED.
    #    (c) THE LAKE ALBERT / WEST NILE CHANNEL IS STILL NEARLY SILENT: the six
    #        Uganda-facing Ituri zones took 4 cases between them (Ariwara +3,
    #        Aru +1); Tchomia and Mahagi took zero.  INSP'S OWN Rt PANEL puts
    #        Beni at 0.92 - BELOW ONE - despite its volume.
    #    (d) TWENTY-THREE CONSECUTIVE WEEKS OF ZERO.
    #    (e) WHO is deploying 80 additional rapid-response health workers MAINLY
    #        TO DRC BORDER AREAS NEAR UGANDA AND SOUTH SUDAN (UN News, 30 Nov) -
    #        a detection improvement on the DRC side of this exact corridor.
    #    AGAINST (a)-(e): the ~32 porous footpath crossings beside the closed
    #    Mpondwe post, IOM's 17 priority points of entry in Kasese district with
    #    13 INFORMAL, and Uganda publishing no routine alert log - so its
    #    silence is weak evidence of absence.
    #    LEVEL CHECK: 0.0505/week gives P(import by +4) about 0.18, and at
    #    twenty-three weeks of observed zero, exp(-23 x 0.0505) = 0.313 - the
    #    observed record remains comfortably consistent with this hazard.
    "Uganda": 0.0505,

    # 2. SOUTH SUDAN - 0.0215 -> 0.0245, RAISED 14.0 %, AND IT MOVES BACK ABOVE
    #    CAR INTO SECOND PLACE.  LAST RUN CUT IT 8.5 % BECAUSE HAUT-UELE HAD
    #    SLOWED ~40 %; HAUT-UELE HAS NOW DOUBLED AGAIN.  It took +38 cases and
    #    +10 deaths over the seven days against SE46's +22 over the previous
    #    seven - +73 % - driven by Pawa +18 (142 -> 160) and WATSA +8
    #    (12 -> 20), the health zone that opened in mid-November and is now the
    #    fastest-growing in the province.  WHO AFRO's 21-day comparison also has
    #    Haut-Uele at +16.9 %, the only province rising on that measure.
    #    AND THE RESPONSE ITSELF HAS FLAGGED THIS BORDER: WHO is deploying
    #    80 additional rapid-response health workers mainly to DRC border areas
    #    NEAR UGANDA AND SOUTH SUDAN (UN News, 30 November).
    #    THE STANDING CASE, unchanged: WHO's own importation estimate was raised
    #    from 67 % (June) to 99 % (October); the IHR EC report calls it the
    #    highest-risk neighbour after Uganda; Fanelli et al. rank it the
    #    highest-importation-risk country on the continent with among the
    #    largest readiness gaps; the Bunia-Aru-Kengezi Base route to Yei carried
    #    ~1,000 people a day at end-May; the Nabiapai market draws 200-500
    #    people a day from DRC on weekdays and 800-1,000 at weekends; ~90,000
    #    South Sudanese refugees live in DRC, mainly at Aba in Haut-Uele; and
    #    response actors believe MORE DRC travellers now transit South Sudan
    #    precisely BECAUSE the DRC-Uganda border is closed.
    #    AGAINST: readiness rose from 29 % (May) to 72.5 % (end-October), with
    #    150 health workers trained and temporary infectious-disease units in
    #    8 of 15 high-risk counties - but the 19-24 October full-scale
    #    simulation concluded SOUTH SUDAN CAN DETECT BVD BUT CANNOT YET CONTAIN
    #    IT SAFELY, which is why its LOCAL_GIVEN_IMPORT below is NOT cut.
    #    ONE CAVEAT THAT CAPS THE RAISE: HAUT-UELE RAN AT 3 OF 13 LABORATORIES
    #    (23 %) ALL WEEK.  Its +38 rests on a very thin testing base and could
    #    be either an undercount or a batch artefact.
    "South Sudan": 0.0245,

    # 3. CENTRAL AFRICAN REPUBLIC - 0.0250 -> 0.0238, CUT 4.8 %, AND IT DROPS TO
    #    THIRD.  ALL THREE CAR-FACING DRC PROVINCES TOOK EXACTLY ZERO CASES AND
    #    ZERO DEATHS for a second consecutive week: Nord-Ubangi (10/1 unchanged),
    #    Bas-Uele (13/4 unchanged) and Sud-Ubangi (2/1 unchanged), with N-0192
    #    recording Sud-Ubangi at FIFTY DAYS WITHOUT A NEW POSITIVE CASE.  ECDC's
    #    26 November province table reproduces the same three frozen rows.
    #    THE CUT IS ONLY 4.8 % BECAUSE THOSE ZEROS ARE PARTLY REPORTING ZEROS
    #    AND GOT MORE SO THIS WEEK: the PoC PK12 Isiro in ZS Viadana (Bas-Uele)
    #    was DESTROYED by striking motorcyclists on 26 November (N-0196), the
    #    province has essentially no contact follow-up (0 contacts on every day
    #    but one), and N-0198 records only 6 deferred samples against a Buta
    #    laboratory running at minimal volume.  A province whose border post has
    #    been destroyed cannot report importations either way.
    #    CAR itself remains the LOWEST-SCORED NEIGHBOUR on WHO's readiness table
    #    (38 %), has a >1,500 km largely unmonitored river frontier, and sits in
    #    WHO AFRO's Priority 1B group.
    "Central African Republic": 0.0238,

    # 4. RWANDA - 0.0102 -> 0.0118, RAISED 15.7 %, THE LARGEST PROPORTIONAL MOVE
    #    OF THE NINE, AND IT RESTS ON ONE NEW FACT: THE EPIDEMIC OPENED A HEALTH
    #    ZONE TOWARD RWANDA FOR THE FIRST TIME.  KIBIRIZI (Nord-Kivu) was
    #    recorded as newly affected in SitRep N-0192 on 22 November - the 69th of
    #    178 zones and the first new zone in three weeks.  KIBIRIZI IS IN
    #    RUTSHURU TERRITORY, roughly 150 km south of the Beni-Butembo axis and
    #    about 70 km north of Goma; every previous Nord-Kivu zone in this
    #    outbreak has been north of Butembo.  This is the first southward
    #    extension toward the Rwandan border and the Goma-Gisenyi crossing, the
    #    busiest land border in the Great Lakes.
    #    THE RAISE IS 16 % AND NOT 50 % FOR THREE REASONS:
    #      * KIBIRIZI IS ONE CASE AND ONE DEATH.  It is a seeding event, not a
    #        cluster, and it may yet be a single imported chain that closes.
    #      * GOMA ITSELF REMAINS AT 1 CUMULATIVE CASE and took zero again.
    #      * RWANDA IS THE BEST-PREPARED NEIGHBOUR BY A WIDE MARGIN: WHO's Q3
    #        readiness score 94 %, the highest of any neighbour; reinforced
    #        screening at land entry points and Kigali airport; tightened
    #        protocols at Rubavu and Rusizi; a five-day joint Uganda-Rwanda
    #        cross-border simulation at Katuna/Gatuna concluded 12 November.
    #        The Lancet ID model puts Rwanda at 8.6 % over twelve weeks.
    #    NOTE the countervailing risk that cannot be quantified: Rutshuru
    #    territory is in the AFC/M23-controlled corridor, where DRC state
    #    surveillance is weakest and cross-border movement to Rwanda is least
    #    observed.  A zone opening THERE is worse news than a zone opening
    #    anywhere else in Nord-Kivu, and that is why the raise is upward at all
    #    rather than being dismissed as a single case.
    "Rwanda": 0.0118,

    # 5. REPUBLIC OF THE CONGO - 0.0088 -> 0.0095, RAISED 8.0 %, REVERSING LAST
    #    RUN'S 4.3 % CUT AND THEN SOME.  Its DRC-facing exposure runs through
    #    Tshopo and the river route to Kinshasa, and TSHOPO RESTARTED: +9 cases
    #    over the seven days (109 -> 118) against +2 over the previous six, with
    #    EIGHT OF THE NINE IN MAKISO-KISANGANI (41 -> 49) - the provincial
    #    capital itself and the head of navigation on the Congo River.  Last run
    #    cut this hazard citing WHO DON630's -47 % over 21 days in Tshopo; that
    #    decline has reversed in the provincial capital, which is the one Tshopo
    #    zone with a direct river link to Brazzaville and Kinshasa.
    #    THE RAISE IS CAPPED AT 8 % BECAUSE THE EVIDENCE BASE REMAINS THE
    #    THINNEST OF THE NINE: no ministry statement, no border-measure
    #    description and no Q4 item could be found at all.  Fanelli et al.
    #    classify Republic of the Congo LOW importation risk outright, the only
    #    neighbour so classified, entering the high-risk group only under a
    #    Kinshasa-amplification scenario that has not occurred.  WHO's
    #    administrative category is "High" and its readiness score 50 %.
    "Republic of the Congo": 0.0095,

    # 6. BURUNDI - 0.0073 -> 0.0072, trimmed only 1.4 %, and the small size of
    #    the trim is itself the judgment.
    #    Its DRC-facing province is Sud-Kivu, which stands at 3 cumulative cases
    #    and took ZERO for a further week; WHO DON630 lists it as having
    #    reported no case for more than 42 days and US CDC records no Sud-Kivu
    #    case since 29 May.  Cross-border movement continues via the Kavimvira
    #    transit centre at Uvira with screening on arrival.
    #    THE KIBIRIZI OPENING IS NOT READ ACROSS TO BURUNDI: Rutshuru is ~200 km
    #    north of the Sud-Kivu border and the intervening territory is unaffected.
    #    BURUNDI REMAINS THE CLEAREST INTER-SOURCE CONTRADICTION OF THE NINE and
    #    the hazard sits between the two readings rather than on either: the
    #    Lancet ID model puts it at 2.0 % over twelve weeks (lowest of the four
    #    modelled) while Fanelli et al. place it in the HIGH-importation quartile
    #    with LOW emergency preparedness.  WHO HAS NO READINESS SCORE FOR BURUNDI
    #    AT ALL - the only such gap - and no November 2026 Burundian case or
    #    alert reporting could be found.
    "Burundi": 0.0072,

    # 7. TANZANIA - 0.0044 -> 0.0043.  Lake Tanganyika frontier, no land
    #    crossing; Sud-Kivu, the province facing it, took zero again.  Travel
    #    Advisory No. 18 of 17 October requires an online health surveillance
    #    form plus temperature checks at airports, land borders and seaports;
    #    Kigoma Lake Port uses thermal scanners with >300 health workers trained.
    #    WHO readiness 53 %; WHO AFRO Priority 2.  Fanelli et al. pair high
    #    exposure with STRONG operational capacity.  No November 2026 Tanzanian
    #    update exists, so the trim is for elapsed zero only.
    "Tanzania": 0.0043,

    # 8. ZAMBIA - 0.0028 -> 0.0027.  Furthest from the active zones; its exposure
    #    is the Kasumbalesa/Sakania copper corridor, ~1,500 km from Ituri.  Five
    #    formal crossings screened; the ECSA-HC 33-border-point programme began
    #    its rollout in Lusaka.  WHO readiness 70 %, second highest; WHO AFRO
    #    Priority 2.  Two suspected cases were investigated in mid-2026, both
    #    negative - the only neighbour besides South Sudan with a published alert
    #    outcome.
    "Zambia": 0.0027,

    # 9. ANGOLA - 0.0021, HELD EXACTLY.  A 2,511 km border with DRC but none of
    #    it adjoining an affected province; the nearest affected zone is
    #    >1,200 km away.  Surveillance teams at Cabinda border posts, border
    #    provinces on maximum health alert, >350 participants trained nationally
    #    in June.  WHO readiness 64 %; WHO AFRO Priority 2.  NO OCTOBER OR
    #    NOVEMBER 2026 ANGOLA-SPECIFIC UPDATE EXISTS, so the hazard is held at
    #    its floor BECAUSE THE ABSENCE IS OF INFORMATION, NOT OF RISK - it is
    #    not trimmed for elapsed zero, because a zero you cannot observe is not
    #    evidence.
    "Angola": 0.0021,
}

LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones best able to hold it.  The ranking follows
    # Fanelli et al. (medRxiv v2, 4 Sep 2026), the one quantitative readiness
    # assessment covering eight of the nine, cross-checked against WHO's Q3
    # readiness scores.
    #
    # *** EVERY VALUE IS HELD THIS RUN.  NOT ONE MOVES, AND THAT IS A DECISION.
    # The temptation was to trim the whole table again on Kenya's and Nigeria's
    # countdowns: Nigeria's 62 contacts all completed 21-day follow-up on
    # 13 November with zero secondary cases, and Kenya's final 11 contacts were
    # released from quarantine on 11 November with its chain closed at nine
    # cases.  BUT LAST RUN ALREADY CUT ALL NINE BY 0.01 ON EXACTLY THAT
    # EVIDENCE - "the closure of the Kenyan and Nigerian importation episodes
    # with zero community transmission" - and the countdowns merely running
    # their clock is not a second, independent fact.  Cutting again would be
    # double-counting.
    # WHAT WOULD HAVE MOVED THEM AND DID NOT EXIST: the IHR Temporary
    # Recommendations of 25 November impose on every "High"-connectivity
    # neighbour a duty to identify highest-risk importation corridors, raise
    # community awareness and train health workers including in private
    # facilities, with quarterly reporting.  THAT IS A MANDATE, NOT AN OBSERVED
    # CAPABILITY, and no neighbour has yet reported against it.
    "Central African Republic": 0.65,   # WHO readiness 38 %, lowest scored
    "South Sudan": 0.60,                # detects but cannot yet contain safely
    "Burundi": 0.58,                    # low EPR, lab and HR gaps, no WHO score
    "Republic of the Congo": 0.55,      # WHO readiness 50 %, thinnest evidence
    "Angola": 0.47,                     # WHO readiness 64 %, intermediate
    "Uganda": 0.39,                     # 21-day quarantine for DRC returnees
    "Rwanda": 0.37,                     # WHO readiness 94 %, highest of the nine
    "Zambia": 0.35,                     # WHO readiness 70 %, strong capacity
    "Tanzania": 0.35,                   # strong capacity, screened lake port
}

# ===========================================================================
# 6. DELIVERABLE 4 - UNDERREPORTING (present-state nowcast)
# ===========================================================================
# ONE reporting-rate distribution per metric, given as (median, lo90, hi90) and
# expanded to the 19 quantiles by a SPLIT LOGIT-NORMAL - a normal on the logit
# scale with a different standard deviation below and above the median, which
# honours all three inputs exactly, lives in (0,1) by construction and is
# monotone in q.  The other two published quantities are exact monotone
# DECREASING transforms, so their quantile columns flip sides:
#     underreporting_rate[q]   = 1 - reporting_rate[1-q]
#     underreporting_factor[q] = 1 / reporting_rate[1-q]
# Reports still pending are NOT underreporting - they belong to deliverable 5.
REPORTING_RATE = {
    # metric: (median, lo90, hi90)
    "cases":  (0.390, 0.235, 0.640),
    "deaths": (0.545, 0.345, 0.805),
}
#   CASES: MEDIAN CUT 0.405 -> 0.390, band 0.245-0.650 -> 0.235-0.640.
#     *** THE REASON IS A NEW, FORMAL, OUTBREAK-SPECIFIC CALIBRATION THAT DID
#         NOT EXIST AT ANY PREVIOUS RUN'S CUTOFF.  The US CDC Center for
#         Forecasting and Outbreak Analytics published a technical brief,
#         "Trajectory of Ebola Outbreak Caused By Bundibugyo Virus - DRC, 2026"
#         (published 2026-11-18, updated and reviewed 2026-11-24), which
#         calibrates a transmission model by ABC against 6,365 confirmed cases
#         to 6 September and reports the POSTERIOR WEIGHT ON OVERALL DETECTION:
#           20-30 % detection  1,280 accepted simulations  (51.2 %)
#           30-40 %              628                        (25.1 %)
#           40-50 %              343                        (13.7 %)
#           50-60 %              249                        (10.0 %)
#         The posterior MEDIAN detection therefore falls inside the 20-30 %
#         band and the posterior MEAN is about 0.33.  Its time-averaged Re by
#         stratum is 1.34 / 1.22 / 1.12 / 1.04 and its R0 2.25-2.32, with ~88 %
#         of simulations having Re > 1.
#         https://www.cdc.gov/cfa-modeling-and-forecasting/technical-briefs/ebola-trajectory-drc2026.html
#     *** AND IT FLATLY CONTRADICTS THE OTHER MODEL.  epiforecasts' joint fit at
#         the 24 November cut carries a DRC national reporting fraction
#         `p_drc_national` of 0.508-0.620 (30 % CrI) and 0.372-0.813 (90 %) -
#         roughly 0.56 against CFA's roughly 0.30.  THE TWO BEST AVAILABLE
#         MODEL-BASED ESTIMATES DIFFER BY A FACTOR APPROACHING TWO.  This file
#         sits between them and moves 0.015 toward the new one, because the CFA
#         brief is a formal posterior over the detection parameter while
#         epiforecasts' is a fitted nuisance parameter in a model whose own
#         90 % CrI spans 0.37-0.81.  THE BAND IS WIDE PRECISELY BECAUSE OF THIS
#         DISAGREEMENT and is not narrowed.
#     AGAINST a higher rate, from this week's primary data:
#       * MORE CASES ON FEWER TESTS.  Samples fell 18.4 % while positivity rose
#         from 10.20 % to 13.96 %.  A rising yield on a shrinking net is what a
#         surveillance system looks like when it is falling behind the epidemic.
#       * CONTACT FOLLOW-UP FELL to a weekly mean of 78.81 % from 82.20 %,
#         ending at 74.4 % - the lowest daily rate in this series - with
#         Nord-Kivu at 73.7 % and still falling as its list grew.
#       * WHO's Rapid Risk Assessment v5 (published 25 November, data to
#         8 November): "More than 80 % of newly reported infections continue to
#         be detected outside known contact lists."  Africa CDC's Six-Month
#         Report (20 November) puts the same statistic at 11 % FROM contact
#         lists - 1,146 of 10,659 onsets in weeks 19-45, against a 95 % target.
#       * WHO AFRO Sitrep 27: only 50.6 % of investigated suspected cases were
#         isolated and transferred within 24 hours, essentially flat on 51.0 %.
#       * MSF (12 November): only 9 % of the Ebola patients it treated in Ituri
#         had previously been identified as contacts by the surveillance system.
#       * ECDC's 26 November assessment states outright that the outbreak is
#         "likely larger than reported".
#     FOR a higher rate, and it is why the cut is 0.015 and not 0.100:
#       * The absolute case count rose, which a collapsing system does not do.
#       * Ituri ran 15 of 15 laboratories on the anchor day after a mid-week
#         suspension of two, and its PoE screened a record 139,602 travellers.
#       * epiforecasts' reporting fraction did not fall (0.513-0.617 at the
#         20 November cut, 0.508-0.620 at the 24 November cut).
#     SIGNALS THAT COULD NOT BE ASSESSED: no serosurvey or seroprevalence study
#     exists for this outbreak; no capture-recapture study exists; Africa CDC's
#     own 30-40 % detection estimate dates from 20 August and has not been
#     refreshed; no laboratory turnaround time is published anywhere; and the
#     CFA brief's calibration window ENDS 6 SEPTEMBER, so it cannot see any of
#     the last twelve weeks.
#
#   DEATHS: MEDIAN CUT 0.585 -> 0.545, band 0.370-0.845 -> 0.345-0.805.
#     THIS IS THE SECOND LARGE CUT IN A ROW AND IT IS MADE FOR TWO REASONS, ONE
#     EMPIRICAL AND ONE COHERENCE-DRIVEN.
#     THE EMPIRICAL ONE IS NEW THIS WEEK AND IT IS THE STRONGEST DEATH-REPORTING
#     EVIDENCE THIS DELIVERABLE HAS HAD:
#       * THE COMMUNITY-DEATH SHARE WENT BACK UP.  On INSP's own daily
#         community/intra-CTE split the anchor week is 161 of 246 = 65.4 %
#         community, against 60.8 % the week before.  WHO AFRO had recorded a
#         fall to 59.4 % in week 46, the lowest since mid-August; THAT
#         IMPROVEMENT HAS REVERSED.  A death inside a treatment centre is
#         confirmed with near certainty; a community death is not.
#       * ITURI'S SAFE-BURIAL SWAB COVERAGE COLLAPSED AND RECOVERED INSIDE ONE
#         WEEK: 51 of 73 bodies swabbed (21 Nov), 42 (23 Nov), 9 OF 74 (25 Nov),
#         17 (26 Nov), 5 OF 81 WITH 18 FAILURES (27 Nov), 56 of 76 (28 Nov).
#         On two of seven days fewer than one body in seven was swabbed.
#       * DATED PRIMARY EVIDENCE OF PERMANENT LOSS, all in N-0199 (29 November):
#         two bodies intercepted at a Haut-Uele point of entry "non swabes ni
#         securises (0/2 ecart critique de securite sanitaire a investiguer)",
#         and one body in Nord-Kivu unswabbed for community resistance.  These
#         are deaths that will never be confirmed, which is why they move THIS
#         deliverable and not deliverable 5.
#       * EDS failures for refusal of body bags at Musienene and Kalunguta
#         (N-0197), and the 493 UNALLOCATED ITURI DEATHS now frozen for at
#         least twenty-two days - 12.7 % of Ituri's confirmed deaths.
#     THE COHERENCE ONE IS THE RUNNING CONSTRAINT OF THIS DELIVERABLE.  With
#     medians (r_c, r_d) the implied true case-fatality ratio is
#         (D/r_d) / (C/r_c) = reported CFR x (r_c / r_d),
#     so the deaths/cases reporting-rate RATIO is exactly the factor by which
#     this run says the true CFR is below the reported 0.4916.  THE SEQUENCE OF
#     THAT RATIO ACROSS RUNS IS 1.671 -> 1.646 -> 1.570 -> 1.488 -> 1.444 ->
#     1.397, A SIXTH CONSECUTIVE NARROWING, and the implied true CFR rises from
#     0.340 to 0.352.  epiforecasts' modelled CFR at the 24 November cut is
#     0.5162 with a 90 % CrI of 0.40-0.63, so THE GAP TO THE STRUCTURAL LOWER
#     BOUND NARROWS FROM 0.063 TO 0.048 BUT IS STILL NOT CLOSED.  IT REMAINS THE
#     LARGEST DISCLOSED WEAKNESS OF THIS DELIVERABLE.
#     THE MODEL ALSO SUPPORTS THE CUT DIRECTLY, IF ITS QUANTITIES COMPOSE:
#     the 24 November build carries death_ascertainment at 0.878-0.915 (30 %)
#     and 0.787-0.954 (90 %); if deaths must be both ascertained AND confirmed,
#     and the previous build's death_confirmation of 0.356-0.443 still holds,
#     the implied share of true deaths reported as CONFIRMED is roughly
#     0.31-0.41 - far BELOW even 0.545.  THE COMPOSITION CANNOT BE VERIFIED
#     (the methods page does not state it), which is why the cut is 0.040 and
#     not 0.200, and why the lo90 is pulled down to 0.345 to carry that reading.
#     AGAINST THE CUT: WHO states "almost 90 % of registered deaths receive a
#     safe and dignified burial", and Nord-Kivu swabbed 79 of 122 bodies on
#     27 November and ran 71 EDS on 29 November with only one failure.

# ===========================================================================
# 7. DELIVERABLE 5 - LATE REPORTING (recent-week backfill)
# ===========================================================================
# THE TWO-BASIS TRAP, restated because it determines the answer.
#   (a) REPORT-DATE BASIS.  Right-truncation of a COMPLETED week is ~zero: a
#       late case enters as a NEW case on its entry date and never revises the
#       week it belongs to.  That is a counting convention, not an absence of
#       delay.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for.  It IS right-truncated.
# The cohort is the cases (by onset) and deaths (by date of death) in the seven
# days ending 28 November THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED -
# never-reported cases are not in the denominator, so this deliverable is pure
# delay.
#
# *** THE COMPLETION CURVE IS RE-MEASURED ON NINE VINTAGES, NOT EIGHT, AND IT
#     MOVED THE WRONG WAY FOR LAST RUN.  The BDBV Modeling Hub publishes dated
#     versions of DRC national confirmed cases BY ONSET WEEK.
#     `target-data/time-series.csv` was NOT refreshed this week - it still ends
#     at `as_of` 2026-11-22 - BUT A NINTH VINTAGE EXISTS in
#     `auxiliary-data/daily-confirmed-case.csv`, which carries `as_of`
#     2026-11-29 and, aggregated into Sunday-Saturday weeks, REPRODUCES THE
#     TARGET DATA EXACTLY FOR EVERY EARLIER VINTAGE.  It is therefore a
#     validated reconstruction, not an estimate.
#
#       onset week  as-of 11-01  11-08  11-15  11-22  (11-29, reconstructed)
#       2026-10-17      409        420    427    429        432
#       2026-10-24      381        482    496    528        539
#       2026-10-31      150        349    411    468        484
#       2026-11-07       --         68    279    418        445
#       2026-11-14       --         --     90    361        467
#       2026-11-21       --         --     --    127        407
#       2026-11-28       --         --     --     --        149
#
#     SHARE OF THE LATEST-VERSION TOTAL VISIBLE k WEEKS AFTER THE WEEK ENDS,
#     on the four weeks with at least three later versions:
#       wk+0  0.174, 0.169, 0.310, 0.153        mean 0.2015
#       wk+1  0.606, 0.707, 0.721, 0.627        mean 0.6653
#       wk+2  0.947, 0.894, 0.849, 0.939        mean 0.9073
#       wk+3  0.972, 0.920, 0.967               mean 0.9530
#       wk+4  0.988, 0.980                      mean 0.9840
#     THESE ARE BIASED UPWARD because the denominator is the current version,
#     which is itself still growing - onset week 10-24 went 496 -> 528 -> 539
#     across three vintages, +8.7 % from the 11-15 version.  THE SAME FLAT
#     DEFLATION OF 1.03 LAST RUN USED IS APPLIED, giving
#       0.196, 0.646, 0.881, 0.925, 0.955.
#
# *** A SECOND, INDEPENDENT AND COMPLETELY NEW MEASUREMENT DISAGREES - UPWARD.
#     INSP's own SE46 bulletin carries an EpiDynamics table for the eight most
#     active zones at 21 November giving observed 7-day cases against
#     DELAY-CORRECTED 7-day cases: 76 against 268, i.e. 28.4 % OF AN ONSET WEEK
#     VISIBLE AT THE WEEK'S END (section 2c) - against the hub's 19.6 %.
#     THE wk+0 TARGET IS THE HUB VALUE AT WEIGHT 0.75 AND INSP'S AT 0.25:
#       0.196 x 0.75 + 0.284 x 0.25 = 0.218, rounded to 0.215.
#     THE HUB CARRIES THE LARGER WEIGHT because version-differencing MEASURES
#     the quantity directly over six onset weeks, while EpiDynamics' figure is
#     a MODEL correction over eight zones at one date, and nowcast corrections
#     are typically conservative at the most recent point.  INSP's figure is
#     used only at wk+0, where it exists; it says nothing about +1 to +4.
#
#     TARGET cohort-averaged completion = 0.215, 0.650, 0.880, 0.925, 0.955
#     NOTE WHAT THIS DOES TO LAST RUN: its target was 0.237, 0.690, 0.880,
#     0.930, 0.955 and its fitted profile delivered 0.236, 0.691, 0.875, 0.933,
#     0.953.  THE NEW MEASUREMENT IS SLOWER AT wk+0 AND wk+1 AND THE SAME
#     THEREAFTER - so the profile is slowed at the FRONT this time, where last
#     run slowed it in the middle and the tail.
#     THE DELAY PARAMETERS BELOW WERE FITTED TO THOSE FIVE NUMBERS BY GRID
#     SEARCH over mean, cv, tail weight and tail mean, not chosen.  (The fit
#     reproduces them as 0.214, 0.660, 0.864, 0.933, 0.955.)
#
# *** THE CASE-LEVEL LINE LIST AGREES WITH THE FITTED MEAN.
#     `auxiliary-data/weekly-reporting-delays-by-province.csv`, as_of
#     2026-11-29, gives per-case onset-to-report days by province and onset
#     week.  Last run measured mean 7.10 days, median 5, p90 14, p95 19, max
#     193 on the 11-22 vintage.  THE FITTED MEAN BELOW IS 8.5 DAYS AND THE GAP
#     IS DELIBERATE: a line list of cases that HAVE been reported cannot see
#     the ones still waiting, so its mean is itself truncated downward.
#     AND THERE IS NOW AN INDEPENDENT CHECK THAT LANDS ALMOST EXACTLY ON 8.5:
#     epiforecasts' joint fit at the 24 November cut gives an onset-to-report
#     Gamma with shape 0.88-1.03 and scale 2.49-3.03 (30 % CrI), i.e. a mean of
#     2.2-3.1 days, PLUS a report-to-receipt mean of 4.86-5.38 days - a total
#     onset-to-receipt mean of 7.1-8.5 DAYS.  THE TOP OF THAT RANGE IS THIS
#     RUN'S VALUE.
#
# *** THE INSP DEATH ANCHOR WAS NOT REFRESHED AND THE OFFSET IS THEREFORE HELD.
#     For three runs the death profile has been anchored on a slide printed in
#     INSP's weekly bulletins - "Liste lineaire (saisie recente incomplete) -
#     deces confirmes : X vs Y... Sitrep ... : A vs B" - which gives a
#     completeness ratio for a 21-day window observed at its end against the
#     same window observed 21-42 days later (SE42 0.5934, SE43 0.6554, SE45
#     0.6665).  SE46 WAS PUBLISHED ON 30 NOVEMBER AND DOES NOT CARRY THAT
#     SLIDE; it prints only "Date du rapport : derniere liste lineaire
#     (22/11/2026)" and the 493-exclusion note.  Checked directly against the
#     PDF.  THE ANCHOR IS THEREFORE STALE AT SE45 AND THE DEATH PROFILE IS
#     BUILT THE OTHER WAY THIS RUN: from the CASE target, using the per-horizon
#     deaths/cases completion ratios of the previous run's own fitted pair
#     (0.870, 0.905, 0.960, 0.982, 0.991 - deaths slower early, catching up
#     late), giving 0.187, 0.588, 0.845, 0.908, 0.946.  A FLAT RATIO WOULD HAVE
#     BEEN WRONG: it would stop deaths ever catching up, which the burial-and-
#     swab queue plainly does.
DELAY = {
    "cases":  {"mean": 8.5, "mean_log_sd": 0.14, "cv": 0.74, "cv_log_sd": 0.10,
               "tail_w": 0.060, "tail_w_sd": 0.030, "tail_mean": 70.0},
    "deaths": {"mean": 9.6, "mean_log_sd": 0.15, "cv": 0.72, "cv_log_sd": 0.12,
               "tail_w": 0.065, "tail_w_sd": 0.035, "tail_mean": 70.0},
}
#   CASES 7.7 -> 8.5 days, cv 0.74 held, tail weight 0.095 -> 0.060, TAIL MEAN
#   40 -> 70.  The shape change is the interesting part: the BODY of the
#   distribution gets slower (a longer mean) while the TAIL gets LIGHTER BUT
#   LONGER.  That is what the new curve demands - a distribution that reaches
#   only 66 % at +1 week but 93 % by +3 cannot have a fat 40-day tail, because
#   a fat near tail would keep arrivals coming after +3 and the data say they
#   largely stop.  The grid search was run over mean 7.0-12.0, cv 0.60-1.10,
#   tail weight 0.05-0.22 and tail mean 25-150; the optimum sits at the
#   tail-mean boundary of the coarse grid and barely improves beyond it (sum of
#   squared error 0.000416 at tail mean 70 against 0.000401 at 100), SO THE
#   MORE CONSERVATIVE 70 IS TAKEN.  The hub line list's max delay of 193 days
#   and p95 of 19 days both support a tail of this shape.
#   DEATHS 8.1 -> 9.6 days, cv 0.73 -> 0.72, tail weight 0.120 -> 0.065, tail
#   mean 50 -> 70.  Same shape change, carried by the deaths/cases completion
#   ratios above rather than fitted independently.  THE CASE-DEATH MEAN GAP
#   WIDENS TO 1.1 DAYS, from 0.4 last run - i.e. this run says deaths are
#   materially slower to arrive than cases, which is what Ituri's swab coverage
#   swinging between 7 % and 74 % inside one week looks like in a delay
#   distribution.
#   `mean_log_sd`, `cv_log_sd` and `tail_w_sd` are held at last run's values;
#   the evidence base for the SPREAD of these parameters (four to six onset
#   weeks) has not changed, only the central estimate.
#   RESULTING PROFILES, as main() prints them: cases F(7) 0.475, F(14) 0.796,
#   F(21) 0.911, F(28) 0.948; deaths F(7) 0.411, F(14) 0.747, F(21) 0.886,
#   F(28) 0.936.
#   SIGNALS THAT COULD NOT BE ASSESSED: no DRC line list with onset dates is
#   published by INSP itself, so the hub's reconstruction and EpiDynamics'
#   correction are the only two views of the delay, and THEY DISAGREE BY HALF
#   AGAIN AT wk+0 (0.196 against 0.284); the SE death slide was not refreshed,
#   so NO DIRECT DEATH-DELAY OBSERVATION EXISTS FOR THIS RUN AT ALL; no current
#   laboratory backlog or turnaround figure exists in any source (Ituri's
#   "231 received, 166 analysed, 65 pending" on 27 November is the only queue
#   observation of the week, and it is one province on one day); and the split
#   between REFUSAL (permanent loss, deliverable 4) and DEFERRAL (recoverable
#   delay, here) is still made from the burial tables' own wording, which does
#   not separate refusal from failure.
N_SCENARIOS = 60000


def main():
    p = dict(
        anchor_week_cases=WK_CASES, anchor_week_deaths=WK_DEATHS,
        MU_DRIFT=MU_DRIFT, TAU_DRIFT=TAU_DRIFT, G_LONG=G_LONG, PHI=PHI,
        SIGMA_LEVEL=SIGMA_LEVEL, NB_SIZE_CASES=NB_SIZE_CASES,
        RATIO_0=RATIO_0, RATIO_SD=RATIO_SD, RATIO_MIN=RATIO_MIN,
        RATIO_MAX=RATIO_MAX, RATIO_WEEK_SD=RATIO_WEEK_SD, LAG_W=LAG_W,
        NB_SIZE_DEATHS=NB_SIZE_DEATHS,
        G_NOW=G_NOW, TREND_BAND=TREND_BAND, SIGMA_OBS=SIGMA_OBS,
        PLATEAU_BAND=PLATEAU_BAND,
        NEIGHBOURS=NEIGHBOURS, SPREAD_HAZARD=SPREAD_HAZARD,
        LOCAL_GIVEN_IMPORT=LOCAL_GIVEN_IMPORT,
        EXPOSURE_ELASTICITY=EXPOSURE_ELASTICITY, LOCAL_LAG_WK=LOCAL_LAG_WK,
        REPORTING_RATE=REPORTING_RATE, DELAY=DELAY,
    )
    f = dict(stamp=FORECAST_DATE, anchor_date=ANCHOR_DATE,
             current_week_ending=CURRENT_WEEK_ENDING, country=COUNTRY,
             source_countries=SOURCE_COUNTRIES, anchor=ANCHOR,
             anchor_week={"cases": WK_CASES, "deaths": WK_DEATHS},
             dfa={h: d for h, d in zip((1, 2, 3, 4), DAYS_FROM_ANCHOR)},
             hdate={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)},
             hweek={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)})

    print("WEEK GRID: Sunday-Saturday RESTORED (SitRep N-0191 was published late,"
          " uploaded 2026-11-24T23:01:52)")
    print("anchor %s: %d cases / %d deaths | anchor week new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"], WK_CASES, WK_DEATHS))
    print("  one day past the anchor (N-0199, 29 Nov): %d / %d cumulative,"
          " +%d cases / +%d deaths"
          % (CUM_AT_SUN_29_NOV["cases"], CUM_AT_SUN_29_NOV["deaths"],
             CUM_AT_SUN_29_NOV["cases"] - ANCHOR["cases"],
             CUM_AT_SUN_29_NOV["deaths"] - ANCHOR["deaths"]))
    for m in ("cases", "deaths"):
        print("  slopes %-6s 4wk %+.5f  6wk %+.5f  8wk %+.5f  13wk %+.5f"
              "  -> G_NOW %+.4f"
              % (m, SLOPES[m][4], SLOPES[m][6], SLOPES[m][8], SLOPE_13[m],
                 G_NOW[m]))
        print("     Friday-grid check (last run's grid, extended): 4wk %+.5f"
              "  6wk %+.5f  8wk %+.5f  -> mean %+.4f"
              % (FRIDAY_GRID_SLOPES[m][4], FRIDAY_GRID_SLOPES[m][6],
                 FRIDAY_GRID_SLOPES[m][8],
                 sum(FRIDAY_GRID_SLOPES[m].values()) / 3.0))
    print("  PREVIOUS RUNS SCORED:")
    for run, d in PREV_PLUS1.items():
        print("    %s +1  cases %d->%d (%.3f)  deaths %d->%d (%.3f)"
              % (run, d["cases"][0], d["cases"][1],
                 d["cases"][1] / float(d["cases"][0]),
                 d["deaths"][0], d["deaths"][1],
                 d["deaths"][1] / float(d["deaths"][0])))
    _ln = [math.log(x) for x in CALIB_RATIOS]
    _gm = math.exp(sum(_ln) / len(_ln))
    _sd = math.sqrt(sum((x - sum(_ln) / len(_ln)) ** 2 for x in _ln)
                    / (len(_ln) - 1))
    print("    calibration over %d +1 pairs: geometric mean %.4f, log-sd %.4f"
          " (model implied %.4f)"
          % (len(CALIB_RATIOS), _gm, _sd,
             math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2 + TAU_DRIFT ** 2)))
    print("  LAST RUN'S CANDIDATES vs the observed 492 (w/e Fri 27 Nov):")
    for k, (v, r) in sorted(LAST_RUN_CANDIDATE_SCORES.items(),
                            key=lambda kv: kv[1][1]):
        print("    %-13s %6.1f  observed/candidate %.3f" % (k, v, r))
    print("  candidates cases: %s"
          % ", ".join("%s %.1f@%.2f" % (k, v, CAND_WEIGHTS[k])
                      for k, v in _CANDS.items()))
    print("  +1 central path %.1f  (blend %.1f, shade %.3f, MU_DRIFT %+.5f"
          " = x%.4f)"
          % (PLUS1_CENTRAL, _blend, SHADE_SURVEILLANCE, MU_DRIFT,
             math.exp(MU_DRIFT)))
    print("  +1 central deaths %.1f  (death blend %.1f, RATIO_0 %.4f on base"
          " %.1f; 4wk ratio of totals %.4f, anchor week %.4f, 13wk geomean"
          " 0.5007)"
          % (RATIO_0 * _base1, _death_blend, RATIO_0, _base1,
             RATIO_4WK_OF_TOTALS, WK_DEATHS / float(WK_CASES)))
    print("  published model: %s | week 25 Nov-1 Dec %.0f cases / %.0f deaths"
          " -> shifted 4 days by exp(%.5f x 4/7) = %.5f -> %.1f / %.1f"
          % (PUBLISHED_MODEL_TAG, PUBLISHED_MODEL_WEEK_CASES,
             PUBLISHED_MODEL_WEEK_DEATHS, _g_model, _shift4d,
             CAND_PUBLISHED_MODEL, CAND_PUBLISHED_MODEL_DEATHS))
    print("  hub: ensemble w/e 2026-12-05 %.1f (onset) / %.3f onset-to-report"
          " = %.1f (report)"
          % (HUB_ENSEMBLE_W1205, HUB_ONSET_TO_REPORT, CAND_HUB))
    print("  INSP EpiDynamics panel at 21 Nov: %d observed / %d delay-corrected"
          " = %.3f visible; case-weighted Rt %.4f (unweighted %.4f)"
          % (_ed_obs, _ed_cor, EPIDYN_VISIBLE_SHARE, EPIDYN_RT_WEIGHTED,
             EPIDYN_RT_MEAN))

    # ---- the geography, computed from the two bracketing SitReps -----------
    print("  PROVINCE new (21 Nov -> 28 Nov, SEVEN days): %s"
          % ", ".join("%s %+d/%+d" % (k, v[0], v[1])
                      for k, v in sorted(PROV_NEW.items(), key=lambda kv: -kv[1][0])
                      if v[0] or v[1]))
    top = sorted(ZONE_NEW.items(), key=lambda kv: -kv[1][0])[:10]
    print("  TOP ZONES new cases: %s"
          % ", ".join("%s %+d (%+d deaths)" % (k, v[0], v[1]) for k, v in top))
    print("  Kasindi corridor %d of %d cases = %.1f%% (last week %.1f%% on six"
          " days); per-day %.1f vs %.1f = %+.1f%%"
          % (CORRIDOR_NEW, WK_CASES, 100 * CORRIDOR_SHARE,
             100 * PREV_CORRIDOR_SHARE, CORRIDOR_NEW / 7.0, 188 / 6.0,
             100 * ((CORRIDOR_NEW / 7.0) / (188 / 6.0) - 1)))
    print("  Uganda-facing Ituri zones (%s): %d new cases"
          % (", ".join(UGANDA_FACING_ITURI), UGANDA_FACING_NEW))
    print("  NEW HEALTH ZONE: %s (%s), first reported %s, now %d case / %d death"
          "; zones affected %d of %d" % (NEW_ZONE[0], NEW_ZONE[1], NEW_ZONE[2],
                                         NEW_ZONE[3][0], NEW_ZONE[3][1],
                                         ZONES_AFFECTED[0], ZONES_AFFECTED[1]))
    print("  surveillance: samples %d (was %d, %+.1f%%), positivity %.2f%% "
          "(was %.2f%%); contact follow-up mean %.2f%% (was %.2f%%), ending"
          " %.1f%%"
          % (LAB_SAMPLES_WEEK, PREV_LAB_SAMPLES,
             100 * (LAB_SAMPLES_WEEK / float(PREV_LAB_SAMPLES) - 1),
             100 * LAB_POSITIVITY, 100 * PREV_LAB_POSITIVITY,
             FOLLOWUP_MEAN, PREV_FOLLOWUP_MEAN, FOLLOWUP_DAILY[-1]))
    print("  deaths: community %d / CTE %d = %.1f%% community (last week"
          " 60.8%%); cumulative difference %d = stated total, no defect"
          % (sum(DAILY_DEATHS_COMM), sum(DAILY_DEATHS_CTE),
             100 * COMMUNITY_SHARE, WK_DEATHS))

    for h in (1, 2, 3, 4):
        band = math.sqrt(TREND_BAND ** 2 + SIGMA_OBS ** 2 / h)
        lo_c = WK_CASES * math.exp(h * (G_NOW["cases"] - band))
        hi_c = WK_CASES * math.exp(h * (G_NOW["cases"] + band))
        lo_d = WK_DEATHS * math.exp(h * (G_NOW["deaths"] - band))
        hi_d = WK_DEATHS * math.exp(h * (G_NOW["deaths"] + band))
        print("  TP band +%d %.4f | cases continued %.0f-%.0f | deaths %.0f-%.0f"
              % (h, band, lo_c, hi_c, lo_d, hi_d))

    sim = M.Simulation(p, N_PATHS, SEED)
    M.emit_numbers(sim, f, os.path.join(OUT, "numbers",
                                        "%s_full.csv" % FORECAST_DATE))
    _, tp = M.emit_turning_points(sim, f, os.path.join(
        OUT, "turning_points", "%s_full.csv" % FORECAST_DATE), p)
    _, sp = M.emit_spread(sim, f, os.path.join(
        OUT, "spread", "%s_full.csv" % FORECAST_DATE), p, SEED + 1)
    _, ur = M.emit_underreporting(f, os.path.join(
        OUT, "underreporting", "%s_full.csv" % FORECAST_DATE), p)
    _, lr = M.emit_late_reporting(f, os.path.join(
        OUT, "future_underreporting", "%s_full.csv" % FORECAST_DATE),
        p, SEED + 2, N_SCENARIOS)
    for metric in ("cases", "deaths"):
        for h in (1, 2, 3, 4):
            c = tp[(metric, h)]
            print("  TP %-6s +%d  cont %.2f  any %.2f  (plat %.2f peak %.2f "
                  "reacc %.2f)" % (metric, h, c["continued_trend"],
                                   c["any_substantial_change"], c["plateau"],
                                   c["peak_decline"], c["reacceleration"]))
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        print("  SPREAD %-26s imp %s  loc %s"
              % (nb, ["%.3f" % v for v in sp[nb][0]],
                 ["%.3f" % v for v in sp[nb][1]]))
    for metric in ("cases", "deaths"):
        tm = lr[metric]["trunc_median"]
        print("  LATE %-6s trunc medians %s"
              % (metric, ["%.3f" % tm[k] for k in range(5)]))

    # ---- cross-deliverable arithmetic, computed rather than asserted -------
    # (1) THE COMPLETION CURVE, the external anchor for cases.
    HUB_OBS = [0.2015, 0.6653, 0.9073, 0.9530, 0.9840]
    HUB_TGT = [0.215, 0.650, 0.880, 0.925, 0.955]
    tmc = lr["cases"]["trunc_median"]
    print("  HUB CHECK cases completion: observed(raw, 4 mature weeks) %s ->"
          " target(deflated 1.03, blended 0.75/0.25 with INSP's %.3f at wk+0)"
          " %s -> this run %s"
          % (["%.3f" % v for v in HUB_OBS], EPIDYN_VISIBLE_SHARE,
             ["%.3f" % v for v in HUB_TGT], ["%.3f" % tmc[k] for k in range(5)]))

    cfg = DELAY["deaths"]
    shape = 1.0 / (cfg["cv"] ** 2)
    scale = cfg["mean"] / shape

    def F(t):
        if t <= 0:
            return 0.0
        return ((1.0 - cfg["tail_w"]) * M.gamma_cdf(t, shape, scale)
                + cfg["tail_w"] * (1.0 - math.exp(-t / cfg["tail_mean"])))

    recent = sum(F(t + 0.5) for t in range(21)) / 21.0
    older = sum(F(t + 21.5) for t in range(21)) / 21.0
    se45 = (434.0 / 564.0) / (762.0 / 660.0)
    print("  SE CHECK deaths: modelled completeness recent %.3f / older %.3f"
          " = %.3f   against INSP SE45 %.3f (SE46 DOES NOT CARRY THE SLIDE, so"
          " the anchor is stale; this run is %.1f%% slower than it)"
          % (recent, older, recent / older, se45,
             100 * (1 - (recent / older) / se45)))
    cfgc = DELAY["cases"]
    shc = 1.0 / (cfgc["cv"] ** 2)
    scc = cfgc["mean"] / shc

    def Fc(t):
        if t <= 0:
            return 0.0
        return ((1.0 - cfgc["tail_w"]) * M.gamma_cdf(t, shc, scc)
                + cfgc["tail_w"] * (1.0 - math.exp(-t / cfgc["tail_mean"])))

    print("  profiles cases  F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          "  (epiforecasts onset-to-report + report-to-receipt mean 7.1-8.5 d"
          " against this run's %.1f d)"
          % (Fc(7), Fc(14), Fc(21), Fc(28), DELAY["cases"]["mean"]))
    print("  profiles deaths F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          % (F(7), F(14), F(21), F(28)))

    # (2) LATE REPORTING <-> UNDERREPORTING.
    for metric in ("cases", "deaths"):
        rr = REPORTING_RATE[metric][0]
        tm = lr[metric]["trunc_median"]
        print("  COHERENCE %-6s reporting_rate %.3f -> true share reported by "
              "week end %.3f, +1 %.3f, +2 %.3f, +3 %.3f, +4 %.3f"
              % (metric, rr, rr * tm[0], rr * tm[1], rr * tm[2], rr * tm[3],
                 rr * tm[4]))

    # (3) NUMBERS <-> UNDERREPORTING.
    tc = ANCHOR["cases"] / REPORTING_RATE["cases"][0]
    td = ANCHOR["deaths"] / REPORTING_RATE["deaths"][0]
    rr_ratio = REPORTING_RATE["deaths"][0] / REPORTING_RATE["cases"][0]
    print("  COHERENCE burden: true cases ~%.0f, true deaths ~%.0f, implied true"
          " CFR %.3f (reported CFR %.4f; deaths/cases reporting ratio %.3f,"
          " was 1.444)"
          % (tc, td, td / tc, ANCHOR["deaths"] / float(ANCHOR["cases"]),
             rr_ratio))
    print("  COHERENCE epiforecasts modelled CFR 0.5162 (90%% 0.40-0.63):"
          " this run's implied true CFR %.3f is %s the 90%% band (gap to the"
          " lower bound %.3f, was 0.063)"
          % (td / tc, "inside" if 0.40 <= td / tc <= 0.63 else "BELOW",
             max(0.0, 0.40 - td / tc)))
    print("  COHERENCE epiforecasts cumulative infections at 24 Nov"
          " 22,492-26,813 (30%%), 17,228-36,013 (90%%) vs this run's implied"
          " %.0f true cases at 28 Nov: %s the 30%% band, %s the 90%% band"
          % (tc, "inside" if 22492 <= tc <= 26813 else "ABOVE",
             "inside" if 17228 <= tc <= 36013 else "OUTSIDE"))

    # (4) NUMBERS <-> TURNING POINTS.
    b1 = math.sqrt(TREND_BAND ** 2 + SIGMA_OBS ** 2)
    for metric, w0 in (("cases", WK_CASES), ("deaths", WK_DEATHS)):
        draws = sorted(sim.new_at(metric, 1))
        n = len(draws)
        lo = w0 * math.exp(G_NOW[metric] - b1)
        hi = w0 * math.exp(G_NOW[metric] + b1)
        below = sum(1 for v in draws if v < lo) / float(n)
        above = sum(1 for v in draws if v > hi) / float(n)
        print("  COHERENCE %-6s +1 continued band %.0f-%.0f against predictive "
              "median %d (P below %.3f, P above %.3f)"
              % (metric, lo, hi, draws[n // 2], below, above))


if __name__ == "__main__":
    main()
