#!/usr/bin/env python3
"""BDBV 2026 - DR Congo - forecast run of 2026-12-08.

Anchor: SATURDAY 5 DECEMBER 2026, 12,758 confirmed cases / 6,332 confirmed
deaths (INSP SitRep N-0205, data of 5 December, published 6 December, uploaded
2026-12-07T08:56:21).

THE RUN IN ONE PARAGRAPH.  The anchor week is 440 confirmed cases and 276
confirmed deaths.  CASES FELL 11.5 % AND DEATHS ROSE 12.2 % IN THE SAME WEEK -
the widest divergence between the two metrics this series has recorded - and the
reason is geographic: NORD-KIVU HAS TAKEN THE EPIDEMIC OVER FROM ITURI.  It
produced 253 of the 440 cases (57.5 %) and 168 of the 276 deaths (60.9 %), and
BENI ALONE PRODUCED 123 CASES AND 101 DEATHS, a one-week reported death-to-case
ratio of 0.82.  Nord-Kivu's cumulative case-fatality is 56.8 % against Ituri's
47.4 %, so a transfer of the epidemic's centre of mass from one to the other
raises reported deaths per reported case mechanically - but BOTH provinces'
ratios also rose on their own, so composition is not the whole story.  The week
grid is unchanged (Sunday-Saturday); every judgment call below is a NAMED
PARAMETER with its dated evidence in the comment directly above it; no CSV value
is typed anywhere.

    python3 reasoning/code/run_2026_12_08.py        # build the five CSVs
    python3 reasoning/code/validate_2026_12_08.py   # re-check every constraint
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
# week-ending Saturday.  Week ending Sat 5 Dec 2026 = Sun 29 Nov - Sat 5 Dec.
# UNCHANGED from the previous run; SitReps N-0200..N-0205 were all published on
# time, so no grid question arises this week.
FORECAST_DATE = "2026-12-08"
ANCHOR_DATE = "2026-12-05"          # end of the week ending Sat 5 Dec
CURRENT_WEEK_ENDING = "2026-12-05"  # the late-reporting cohort week
HORIZON_DATES = ["2026-12-12", "2026-12-19", "2026-12-26", "2027-01-02"]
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
    "South Sudan",
    "Central African Republic",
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
# reporting date, INSP SitReps N-0199..N-0205, each read from its own PDF with
# `pdftotext -layout`; each report identified by the data date printed INSIDE
# the PDF.  N-0199 is under https://insp.cd/wp-content/uploads/2026/11/ and
# N-0200..N-0205 under https://insp.cd/wp-content/uploads/2026/12/.
#
#  date      SitRep  publ.  uploaded (GMT)       cum cases cum deaths  24h  comm+CTE  samples  pos.   f/u
#  Sat 28/11 N-0198  29/11  2026-11-30T18:45:58   12,318     6,056      64   21+10      546  11.7%  74.4%  <-- PREVIOUS ANCHOR
#  Sun 29/11 N-0199  30/11  2026-11-30T18:53:44   12,366     6,082      48   14+12      419  11.4%  77.8%
#  Mon 30/11 N-0200  01/12  2026-12-02T08:12:12   12,426     6,122      60   26+14      514  12.4%  81.3%
#  Tue 01/12 N-0201  02/12  2026-12-03T06:47:42   12,484     6,162      58   25+15      543  10.7%  81.2%
#  Wed 02/12 N-0202  03/12  2026-12-04T10:51:50   12,550     6,209      66   27+20      567  11.6%  80.3%
#  Thu 03/12 N-0203  04/12  2026-12-05T10:32:40   12,617     6,258      67   30+19      491  13.6%  82.6%
#  Fri 04/12 N-0204  05/12  2026-12-05T19:34:47   12,668     6,289      51   20+11      631   8.1%  82.4%
#  Sat 05/12 N-0205  06/12  2026-12-07T08:56:21   12,758     6,332      90   30+13      443  20.3%  81.0%  <-- ANCHOR
#
# WHAT PASSES, all asserted in code below:
#   * ALL SEVEN case transitions of the anchor week equal that report's own
#     stated 24h count exactly - 48 60 58 66 67 51 90 - summing to 440.
#   * ALL SEVEN death transitions equal the stated community+CTE split exactly -
#     26 40 40 47 49 31 43 - summing to 276.  NO DEFECT THIS WEEK.
#   * The eight-province Tableau 1 sums exactly to the national cumulative in
#     both bracketing reports, and every zone column of Tableau 2 sums exactly
#     to its printed province row in both (asserted in GEO below).
#   * Printed positivity = stated new cases / samples on all seven days.
#   * The 493 unallocated Ituri deaths ("A ventiler") are still frozen at
#     0 cases / 493 deaths in both bracketing reports; they contributed exactly
#     zero to the anchor week, a thirty-day freeze.
# N-0206 (data of Sunday 6 December) HAD NOT BEEN PUBLISHED at this cutoff; the
# media endpoint's newest SitRep is N-0205.  It is not used.
CUM_AT_SAT_21_NOV = {"cases": 11821, "deaths": 5810}  # N-0191
CUM_AT_SAT_28_NOV = {"cases": 12318, "deaths": 6056}  # N-0198
CUM_AT_SAT_05_DEC = {"cases": 12758, "deaths": 6332}  # N-0205  <-- THE ANCHOR
CUM_AT_FRI_27_NOV = {"cases": 12254, "deaths": 6025}  # N-0197, Friday-grid check
CUM_AT_FRI_04_DEC = {"cases": 12668, "deaths": 6289}  # N-0204, Friday-grid check

WK_CASES = CUM_AT_SAT_05_DEC["cases"] - CUM_AT_SAT_28_NOV["cases"]      # 440
WK_DEATHS = CUM_AT_SAT_05_DEC["deaths"] - CUM_AT_SAT_28_NOV["deaths"]   # 276
ANCHOR = dict(CUM_AT_SAT_05_DEC)
#  -> ANCHOR 12,758 confirmed cases / 6,332 confirmed deaths at Sat 5 Dec 2026,
#     implied CFR 49.63 %, exactly the 49,6 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally and US CDC records
#     suspected cases and deaths as "temporarily excluded from the count pending
#     investigation and data standardization", so confirmed = total on the
#     published basis and the spec's "confirmed" target is unambiguous.

DAILY_CASES_ANCHOR_WEEK = [48, 60, 58, 66, 67, 51, 90]      # Sun 29 Nov - Sat 5 Dec
DAILY_DEATHS_COMM = [14, 26, 25, 27, 30, 20, 30]
DAILY_DEATHS_CTE = [12, 14, 15, 20, 19, 11, 13]
assert sum(DAILY_CASES_ANCHOR_WEEK) == WK_CASES
assert sum(DAILY_DEATHS_COMM) + sum(DAILY_DEATHS_CTE) == WK_DEATHS
COMMUNITY_SHARE = sum(DAILY_DEATHS_COMM) / float(WK_DEATHS)   # 0.6232
PREV_COMMUNITY_SHARE = 161 / 246.0                            # 0.6545 (w/e 28 Nov)
# THE SHARE OF THE WEEK'S NEW CONFIRMED CASES THAT WERE DETECTED POST-MORTEM.
# Community deaths are swab-positive corpses and enter the count as confirmed
# cases on the day they are swabbed, so this ratio is a direct, primary measure
# of how much of the epidemic is being found only at death.
POSTMORTEM_SHARE_OF_CASES = sum(DAILY_DEATHS_COMM) / float(WK_CASES)   # 0.391
PREV_POSTMORTEM_SHARE = 161 / 497.0                                    # 0.324

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Weeks up to 2026-11-28 are the series this repository collected run by run,
# each Saturday cumulative read from its own SitRep (documented in
# reasoning/2026-11-17_all-forecast-full.md section 1.3 and
# reasoning/2026-12-01_all-forecast-full.md section 1).  The new week is
# computed from N-0198 / N-0205 above.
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
    ("2026-11-28", 497, 246),   # 11,821 -> 12,318   (N-0191 -> N-0198)
    ("2026-12-05", 440, 276),   # 12,318 -> 12,758   (N-0198 -> N-0205) <-- ANCHOR WEEK
]
assert WEEKLY_HISTORY[-1][1] == WK_CASES and WEEKLY_HISTORY[-1][2] == WK_DEATHS
# CROSS-CHECK AGAINST INSP'S OWN WEEKLY BULLETIN.  The SE47 bulletin
# (`Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf`, uploaded
# 2026-12-07T08:51:59, CNC meeting data of 22-28 November) prints "497" cases
# and "246" deaths for 22-28 November - EXACTLY the previous anchor week of this
# series, computed independently from the daily cumulative chain.  The week
# before it, SE46 printed 445 / 244 against this series' 445 / 242; the two-death
# gap is SE46 summing the seven stated daily counts while this series differences
# the cumulative column, and the cumulative basis is kept because that is what is
# scored.
SE47_WEEK = {"window": "2026-11-22..2026-11-28", "cases": 497, "deaths": 246}
assert SE47_WEEK["cases"] == WEEKLY_HISTORY[-2][1]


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
#   cases   4wk +0.00034 (se 0.0302)  6wk -0.01187 (se 0.0142)  8wk -0.01245 (se 0.0083)
#   deaths  4wk +0.03738 (se 0.0207)  6wk +0.01666 (se 0.0188)  8wk +0.00776 (se 0.0143)
# THE TWO METRICS HAVE SEPARATED, AND THAT IS THE DEFINING FEATURE OF THIS RUN.
# Last run both read "flat" within 0.1 percentage points of each other
# (+0.45 %/wk cases, +0.54 %/wk deaths).  This week cases read -0.80 %/wk and
# deaths +2.08 %/wk - a gap of 2.9 points.  EVERY CASE WINDOW IS NEGATIVE OR
# ZERO AND EVERY DEATH WINDOW IS POSITIVE.  The fourteen-week slopes, spanning
# the whole post-peak period, are -0.98 %/wk on cases and +0.29 %/wk on deaths.
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_SE = {m: {w: _loglin(s[-w:])[2] for w in (4, 6, 8)}
            for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_14 = {m: _loglin(s)[0] for m, s in (("cases", CASES_SERIES),
                                          ("deaths", DEATHS_SERIES))}

# *** IS THE CASE FALL / DEATH RISE A GRID ARTEFACT?  NO, AND IT IS CHECKED.
# The Saturday-Friday series the 2026-11-24 run used, extended by one week with
# 12,668 - 12,254 = 414 cases and 6,289 - 6,025 = 264 deaths (N-0197 -> N-0204),
# gives the SAME SIGN STRUCTURE: every case window negative, every death window
# positive.  The divergence is in the data, not in the calendar.
FRIDAY_GRID_CASES = [577, 591, 501, 375, 453, 472, 501, 461, 538, 465, 437,
                     446, 492, 414]
FRIDAY_GRID_DEATHS = [272, 303, 239, 176, 228, 235, 221, 267, 271, 228, 230,
                      243, 250, 264]
assert (FRIDAY_GRID_CASES[-1]
        == CUM_AT_FRI_04_DEC["cases"] - CUM_AT_FRI_27_NOV["cases"])
assert (FRIDAY_GRID_DEATHS[-1]
        == CUM_AT_FRI_04_DEC["deaths"] - CUM_AT_FRI_27_NOV["deaths"])
FRIDAY_GRID_SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
                      for m, s in (("cases", FRIDAY_GRID_CASES),
                                   ("deaths", FRIDAY_GRID_DEATHS))}
#   -> Friday grid: cases -0.64 % / -3.20 % / -1.95 % (mean -1.93 %/wk)
#                   deaths +4.42 % / +0.57 % / +0.71 % (mean +1.90 %/wk)
#      against the Sunday grid's -0.80 %/wk and +2.08 %/wk.  Same sign on both
#      metrics in all six windows.

# ---------------------------------------------------------------------------
# 1b. GEOGRAPHY.  THE EPICENTRE HAS MOVED.
# Tableau 2 of N-0198 and N-0205, every health zone, read from the PDFs.  Both
# tables are checked column-by-column against their own printed province rows
# and the province rows against the national total, so the zone deltas below
# are arithmetic on verified data.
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
ZONE_05_DEC = {
    "Adja": (11, 1), "Aru": (28, 9), "Ariwara": (11, 2), "Aungba": (12, 5),
    "Bambu": (221, 51), "Boga": (2, 2), "Bunia": (2241, 827), "Damas": (41, 10),
    "Drodro": (19, 9), "Fataki": (96, 32), "Gethy": (11, 7), "Kambala": (4, 1),
    "Kilo": (44, 16), "Komanda": (196, 124), "Lita": (383, 186), "Logo": (14, 11),
    "Lolwa": (37, 11), "Mahagi": (7, 2), "Mambasa": (199, 114), "Mandima": (758, 369),
    "Mangala": (490, 188), "Mongbwalu": (759, 381), "Nia-Nia": (351, 209),
    "Nizi": (922, 354), "Nyankunde": (146, 48), "Rimba": (31, 7),
    "Rwampara": (1300, 498), "Tchomia": (86, 27), "A ventiler": (0, 493),
    "Beni": (1220, 802), "Biena": (34, 14), "Butembo": (373, 230), "Goma": (1, 0),
    "Kalunguta": (142, 73), "Katwa": (741, 478), "Kayna": (3, 2), "Kyondo": (67, 30),
    "Kibirizi": (1, 1), "Lubero": (55, 20), "Mabalako": (179, 65), "Alimbongo": (6, 4),
    "Manguredjipa": (16, 5), "Masereka": (75, 25), "Musienene": (205, 105),
    "Mutwanga": (192, 72), "Oicha": (211, 91), "Vuhovi": (72, 25),
    "Boma Mangbetu": (57, 25), "Dungu": (1, 1), "Gombari": (3, 1), "Isiro": (130, 62),
    "Watsa": (27, 6), "Pawa": (162, 77), "Rungu": (12, 6), "Wamba": (205, 73),
    "Bafwasende": (19, 3), "Kabondo": (33, 6), "Lubunga": (1, 0),
    "Makiso-Kisangani": (49, 20), "Mangobo": (11, 8), "Tshopo-ZS": (6, 0),
    "Wanie-Rukula": (1, 1), "Miti-Murhesa": (3, 1), "Buta": (1, 1), "Viadana": (6, 1),
    "Dakwa": (1, 0), "Ganga": (5, 2), "Bulu": (2, 1), "Wapinda": (6, 1), "Yakoma": (4, 0),
}
PROV_28_NOV = {"Ituri": (8249, 3895), "Nord-Kivu": (3340, 1874),
               "Haut-Uele": (583, 245), "Tshopo": (118, 35), "Sud-Kivu": (3, 1),
               "Bas-Uele": (13, 4), "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
PROV_05_DEC = {"Ituri": (8420, 3994), "Nord-Kivu": (3593, 2042),
               "Haut-Uele": (597, 251), "Tshopo": (120, 38), "Sud-Kivu": (3, 1),
               "Bas-Uele": (13, 4), "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
for _tbl, _tot, _nat in ((ZONE_28_NOV, PROV_28_NOV, CUM_AT_SAT_28_NOV),
                         (ZONE_05_DEC, PROV_05_DEC, CUM_AT_SAT_05_DEC)):
    _c = _d = 0
    for _p, _zs in PROVINCE_ZONES.items():
        _pc = sum(_tbl[z][0] for z in _zs)
        _pd = sum(_tbl[z][1] for z in _zs)
        assert (_pc, _pd) == _tot[_p], (_p, _pc, _pd, _tot[_p])
        _c += _pc
        _d += _pd
    assert (_c, _d) == (_nat["cases"], _nat["deaths"]), (_c, _d)

ZONE_NEW = {z: (ZONE_05_DEC[z][0] - ZONE_28_NOV[z][0],
                ZONE_05_DEC[z][1] - ZONE_28_NOV[z][1]) for z in ZONE_28_NOV}
PROV_NEW = {p: (sum(ZONE_NEW[z][0] for z in zs), sum(ZONE_NEW[z][1] for z in zs))
            for p, zs in PROVINCE_ZONES.items()}
assert sum(v[0] for v in PROV_NEW.values()) == WK_CASES
assert sum(v[1] for v in PROV_NEW.values()) == WK_DEATHS
#   -> Nord-Kivu +253/+168, Ituri +171/+99, Haut-Uele +14/+6, Tshopo +2/+3,
#      and Sud-Kivu, Bas-Uele, Sud-Ubangi, Nord-Ubangi all exactly zero again.
#      NORD-KIVU TAKES 57.5 % OF CASES AND 60.9 % OF DEATHS, its largest share
#      of the outbreak; ITURI FALLS BELOW 40 % OF NEW CASES FOR THE FIRST TIME.
#      The three-week provincial sequence is
#        Nord-Kivu  227 / 253 / 253 cases,  139 / 145 / 168 deaths
#        Ituri      194 / 197 / 171 cases,   89 /  91 /  99 deaths
#        Haut-Uele   22 /  38 /  14 cases,   12 /  10 /   6 deaths
#        Tshopo       2 /   9 /   2 cases,    4 /   0 /   3 deaths
#      (the first two weeks are INSP's own SE46 and SE47 provincial tables,
#      which this series reproduces exactly from the daily chain).
BENI_NEW = ZONE_NEW["Beni"]                                   # (123, 101)
#   *** BENI IS THE RUN.  One health zone produced 28.0 % of the national cases
#   and 36.6 % of the national deaths, at a one-week reported death-to-case
#   ratio of 0.821 against a national 0.627 and its own cumulative 65.7 %.
#   SE47's own 21-day community-death table puts Beni at 68 deaths - 50 % of all
#   community deaths in the country - with Oicha (15) and Mabalako (11) next.
#   Three of the four largest community-death zones are in the Beni-Butembo
#   axis.  That is the old 2018-2020 epicentre.

# The Beni-Butembo-Kasindi axis, i.e. the Nord-Kivu zones on or feeding the road
# to the Ugandan border post at Mpondwe.  Definition unchanged from the previous
# six runs so the share is comparable week to week.
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Lubero", "Musienene", "Biena", "Masereka",
                  "Kyondo", "Vuhovi"]
CORRIDOR_NEW = sum(ZONE_NEW[z][0] for z in CORRIDOR_ZONES)      # 241
CORRIDOR_SHARE = CORRIDOR_NEW / float(WK_CASES)                 # 0.548
CORRIDOR_PER_DAY = CORRIDOR_NEW / 7.0                           # 34.4
PREV_CORRIDOR_PER_DAY = 232 / 7.0                               # 33.1
#   THE CORRIDOR'S SHARE GOES 33.1 % -> 48.7 % -> 46.7 % -> 54.8 % over four
#   weeks and its ABSOLUTE intensity 31.3 -> 33.1 -> 34.4 cases/day.  It is the
#   only part of the epidemic that is unambiguously still growing.

# The six Uganda-facing Ituri zones (Lake Albert / West Nile channel).
UGANDA_FACING_ITURI = ["Aru", "Ariwara", "Aungba", "Logo", "Mahagi", "Tchomia"]
UGANDA_FACING_NEW = sum(ZONE_NEW[z][0] for z in UGANDA_FACING_ITURI)   # 1
# The CAR-facing provinces, the South-Sudan-facing province, the
# Republic-of-the-Congo-facing province and the Rwanda/Burundi-facing zones.
CAR_FACING_NEW = sum(PROV_NEW[p][0] for p in ("Nord-Ubangi", "Bas-Uele",
                                              "Sud-Ubangi"))          # 0
SOUTH_SUDAN_FACING_NEW = PROV_NEW["Haut-Uele"][0]                      # 14
CONGO_FACING_NEW = PROV_NEW["Tshopo"][0]                               # 2
RWANDA_FACING_NEW = sum(ZONE_NEW[z][0] for z in ("Kibirizi", "Goma", "Kayna"))  # 0
BURUNDI_FACING_NEW = PROV_NEW["Sud-Kivu"][0]                           # 0
#   EVERY BORDER EXCEPT UGANDA'S WENT QUIET OR QUIETER THIS WEEK.  Haut-Uele
#   (South Sudan) fell 38 -> 14, Tshopo (Republic of the Congo) 9 -> 2 with
#   Makiso-Kisangani flat at 49, the three CAR-facing provinces took zero for a
#   third consecutive week, Sud-Kivu (Burundi) took zero, and KIBIRIZI - the
#   zone that opened toward Rwanda on 22 November - IS STILL FROZEN AT ONE CASE
#   AND ONE DEATH, as are Goma (1/0) and Kayna (3/2).
ZONES_AFFECTED = (69, 178)      # 38.8 %, UNCHANGED - no new zone in seven days
#   *** SEVEN CONSECUTIVE SITREPS SAY "Aucune nouvelle zone de sante n'a ete
#   touchee au cours des dernieres 24 heures" (N-0199 to N-0205).  The epidemic
#   intensified where it already was and did not extend.  That matters for
#   deliverable 3 and is the single clearest piece of good news in the week.

# ---------------------------------------------------------------------------
# THE SURVEILLANCE PIPELINE, weekly aggregates computed from the dailies.
LAB_SAMPLES_DAILY = [419, 514, 543, 567, 491, 631, 443]    # Sun 29 Nov - Sat 5 Dec
LAB_POSITIVES_DAILY = list(DAILY_CASES_ANCHOR_WEEK)
FOLLOWUP_DAILY = [77.8, 81.3, 81.2, 80.3, 82.6, 82.4, 81.0]   # % contacts seen
LAB_SAMPLES_WEEK = sum(LAB_SAMPLES_DAILY)                   # 3,608
LAB_POSITIVITY = sum(LAB_POSITIVES_DAILY) / float(LAB_SAMPLES_WEEK)   # 0.1220
FOLLOWUP_MEAN = sum(FOLLOWUP_DAILY) / 7.0                   # 80.94 %
assert sum(LAB_POSITIVES_DAILY) == WK_CASES
# Previous week (Sun-Sat 22-28 Nov), from N-0192..N-0198:
PREV_LAB_SAMPLES_DAILY = [310, 505, 514, 369, 750, 566, 546]
PREV_LAB_SAMPLES = sum(PREV_LAB_SAMPLES_DAILY)              # 3,560
PREV_LAB_POSITIVITY = 497 / float(PREV_LAB_SAMPLES)         # 0.1396
PREV_FOLLOWUP_DAILY = [75.7, 77.6, 85.1, 82.1, 79.2, 77.6, 74.4]
PREV_FOLLOWUP_MEAN = sum(PREV_FOLLOWUP_DAILY) / 7.0         # 78.81 %
# *** THE SURVEILLANCE SIGNAL INVERTS BACK.  SAMPLES ROSE 1.3 % (3,560 ->
#     3,608) WHILE POSITIVITY FELL 12.6 % (13.96 % -> 12.20 %) AND THE CASE
#     COUNT FELL 11.5 %.  Fewer cases on a slightly larger net is the mirror
#     image of last week's "more cases on fewer tests", and it is the ordinary
#     signature of declining incidence rather than of a testing change.
#     CONTACT FOLLOW-UP IMPROVED for the first time in three weeks: a weekly
#     mean of 80.94 % against 78.81 %, with no day below 77.8 % where last week
#     ended at 74.4 %, the lowest in the series.
#     THE LAST DAY IS THE CAVEAT AND IT IS A LARGE ONE: Saturday 5 December
#     printed 90 CASES ON 443 SAMPLES - 20.3 % POSITIVITY, THE HIGHEST SINGLE-DAY
#     POSITIVITY IN THIS SERIES - a 76.5 % jump on the previous day, which INSP
#     itself flagged in the report's own highlight text.  Nord-Kivu's own lab
#     breakdown that day splits it: 13 % positivity on 191 new living-patient
#     samples, 20 % on 45 re-swabs and 28 % ON 64 DEATH SAMPLES.  The anchor day
#     is a post-mortem-swab day, not a transmission-surge day, and it enters
#     this run as a one-day caution carried in NB_SIZE_CASES and TAU_DRIFT, not
#     as a parameter of its own.
POSITIVITY_LAST_DAY = 90 / 443.0                            # 0.2032

# ===========================================================================
# 2. HOW THE PREVIOUS FORECASTS SCORED - THREE NEW SCORED POINTS
# ===========================================================================
# Three published forecasts become scoreable at this cutoff, at three different
# horizons, and THEY ALL MISS IN THE SAME DIRECTION ON EACH METRIC: cases a
# little high, deaths materially low.
#
# (a) THE 2026-12-01 RUN, anchor Sat 28 Nov, +1 week ending Sat 5 Dec:
#       cases   median 482, OBSERVED 440.  ratio 0.913, PIT 0.329.
#       deaths  median 242, OBSERVED 276.  ratio 1.140, PIT 0.775.
#       +1 cumulative medians 12,800 / 6,298 against an observed 12,758 / 6,332.
# (b) THE 2026-11-24 RUN, anchor Fri 20 Nov, Saturday-Friday grid, +2 week
#     ending Fri 4 Dec:
#       cases   median 430, OBSERVED 12,668 - 12,254 = 414.  ratio 0.963, PIT 0.453.
#       deaths  median 230, OBSERVED  6,289 -  6,025 = 264.  ratio 1.148, PIT 0.690.
# (c) THE 2026-11-17 RUN, anchor Sat 14 Nov, +3 week ending Sat 5 Dec:
#       cases   median 455, OBSERVED 440.  ratio 0.967, PIT 0.466.
#       deaths  median 242, OBSERVED 276.  ratio 1.140, PIT 0.638.
#       ITS +3 CUMULATIVE CASE MEDIAN WAS 12,754 AGAINST AN OBSERVED 12,758 -
#       FOUR CASES, 0.03 %, AT TWENTY-ONE DAYS.  Its +3 cumulative death median
#       was 6,298 against 6,332, 0.54 % low.
#   The three scored windows overlap heavily (two of them end on the same day),
#   so they are NOT three independent observations; they are recorded because
#   each scores a different published forecast, and the dependence is disclosed
#   wherever the calibration is used.
PREV_SCORED = {
    "2026-12-01 +1 (w/e 2026-12-05)": {"cases": (482, 440), "deaths": (242, 276)},
    "2026-11-24 +2 (w/e 2026-12-04)": {"cases": (430, 414), "deaths": (230, 264)},
    "2026-11-17 +3 (w/e 2026-12-05)": {"cases": (455, 440), "deaths": (242, 276)},
}
# CALIBRATION, +1 cases, realised / forecast, now NINETEEN pairs:
CALIB_RATIOS = [0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842,
                1.463, 1.052, 1.128, 1.084, 0.998, 0.913, 0.985, 0.972, 1.123,
                0.913]
#   geometric mean 0.9860, log-sd 0.1777, against the model's implied +1 log-sd
#   of sqrt(1/NB_SIZE_CASES + SIGMA_LEVEL^2 + TAU_DRIFT^2) = 0.2039.
#   THE MODEL IS 15 % WIDER THAN THE EMPIRICAL SPREAD AND 1.4 % HIGH IN THE
#   CENTRE.  With nineteen observations the sampling error on a log-sd is about
#   16 % relative, so a 15 % disagreement is still inside one standard error,
#   and several of the pairs overlap in time so the effective sample is smaller
#   than nineteen.  NO WIDTH CHANGE IS TAKEN, for the sixth run running.
#
# CALIBRATION, +1 DEATHS, realised / forecast, which this run starts tracking
# SEPARATELY because the death miss is now systematic rather than incidental:
CALIB_RATIOS_DEATHS = [1.000, 1.068, 1.140]
#   the three most recent +1 death pairs (2026-11-17, 2026-11-24, 2026-12-01).
#   ALL THREE ARE >= 1.0 AND THE SEQUENCE IS MONOTONE UPWARD.  Three points are
#   not a calibration, but three same-signed misses in a row ARE a reason to
#   stop treating the reported death-to-case ratio as a mean-reverting constant,
#   and section 3 acts on it: RATIO_0 is allowed to come out above the long-run
#   geometric mean rather than being pulled back to it.
#
# WHAT THIS RUN CHANGES AS A RESULT, stated once here and implemented below:
#   1. THE CANDIDATE WEIGHTS TILT TOWARD LEVEL REVERSION AND THE LONGER TREND
#      WINDOWS (section 3).  Over the week just scored the best two of the nine
#      candidates were trend6 (454.1 against 440, +3.2 %) and level4 (462.8,
#      +5.2 %); the worst were continuation (555.1, +26.2 %) and flat/published
#      (497 / 497.4, +13 %).  The series has now oscillated 445 -> 497 -> 440
#      with a four-week mean of 459.5, and mean reversion has been the best
#      description of it for two consecutive weeks.
#   2. `SHADE_SURVEILLANCE` IS EASED FROM 0.990 TO 0.995.  The reporting system
#      improved on every measurable axis this week (samples up, follow-up up,
#      report completeness 96.8 % in Ituri and 100 % in Tshopo) and the week
#      still came in 11 % BELOW the forecast, so the forecast's problem was its
#      level, not a reporting drag.  It is not removed, because the arrears and
#      access problems in section 2b are real and unresolved.
#   3. A NEW PARAMETER, `HOLIDAY_SHADE`, IS INTRODUCED FOR +3 AND +4 ONLY
#      (section 3).  The +3 week is 20-26 December and the +4 week is
#      27 December - 2 January.  No previous run in this series has had to
#      forecast across a public holiday.
#   4. `G_LONG` IS CUT FURTHER TOWARD ZERO, -0.012 -> -0.008 (section 3), on the
#      case side, while the DEATH path is lifted through a derived RATIO_0.
#   5. `TREND_BAND` is recomputed by its unchanged formula and NARROWS
#      (0.0401 -> 0.0277) even though the two metrics have separated, because
#      the band measures within-metric window disagreement and that fell on
#      both metrics (section 4).

# ---------------------------------------------------------------------------
# 2b. THE OPERATIONAL PICTURE, read from the SitReps themselves.
# THE WORD COUNT FIRST, because it is objective: occurrences of "greve"/"grève"
# per SitRep are N-0199 0, N-0200 0, N-0201 0, N-0202 0, N-0203 0, N-0204 0,
# N-0205 1.  The strike wave of early November has not returned; the single
# mention in N-0205 is "une greve des prestataires au CT Masereka", one
# treatment centre in one Nord-Kivu zone.
# WHAT IMPROVED, and it is most of the measurable surveillance:
#   * Report completeness on the anchor day: Ituri 96.8 % (60/62 structures),
#     Tshopo 100 % (18/18), Bas-Uele 86.4 % (19/22), Nord-Kivu 87.0 % (20/23).
#   * Contact follow-up weekly mean 78.81 % -> 80.94 % (above).
#   * Points of entry screened 157,652 travellers in Ituri on the anchor day at
#     96.4 % screening coverage, 103,250 in Nord-Kivu at 97.6 %, 87,668 in
#     Haut-Uele at 99.6 %, 22,385 in Tshopo at 99 %.
#   * Nord-Kivu's burial teams ran 80 safe burials on the anchor day with only
#     2 swab failures.
# WHAT IS NEW AND NEGATIVE, all dated and all inside or just before the +1
# window - this is why the shade is eased rather than removed:
#   * FIRST-LINE PROVIDERS' BONUSES FOR SEPTEMBER AND OCTOBER ARE STILL UNPAID
#     (N-0205, "Retards de paiement des primes des prestataires de premiere
#     ligne (mois de septembre et octobre) provoquant une demotivation
#     globale").  That is two months of arrears carried into the forecast
#     window and it is exactly what preceded the November strike wave.
#   * HAUT-UELE'S REPORT COMPLETENESS IS 71 % (12 of 17 structures) on the
#     anchor day - the worst of any province - and the province's case count
#     fell 38 -> 14 in the same week.  PART OF THAT FALL IS A REPORTING FALL.
#   * TSHOPO'S BURIAL AND SWAB PIPELINE STOPPED COMPLETELY ON 4 DECEMBER:
#     N-0204 records twelve death alerts, "aucune intervention ni prelevement
#     n'a pu etre realise", every one deferred, for want of trained mortuary
#     staff, incinerators and team motivation.  N-0205 managed 2 swabs on 13
#     alerts.  Tshopo's 2 cases this week rest on that pipeline.
#   * NORD-KIVU'S DEATH-ALERT QUEUE IS GROWING: N-0205 records 86 alerts carried
#     over from the previous day plus 88 received, 80 burials performed and
#     87 DEFERRED TO THE NEXT DAY.  The queue is roughly a full day's volume and
#     it is not shrinking.  THAT IS A LATE-REPORTING SIGNAL, NOT A LOSS, and it
#     is carried in deliverable 5.
#   * ITURI'S SAFE-BURIAL SWAB FAILURES RAN 11-23 % ALL WEEK (11 % on 30 Nov,
#     23 % on 3 Dec, 19 % on 5 Dec), and its burial completion ranged 62-86 %.
#   * SECURITY: Tshopo reported "incidents securitaires et operationnels
#     majeurs, incluant des resistances de la population, des menaces ou
#     agressions d'acteurs de la riposte, et l'arrestation arbitraire de deux
#     medecins traitants dans la ZS Lubunga" (N-0205).  Haut-Uele's response
#     team was REFUSED ACCESS TO A MILITARY CAMP at the Aero Matari point of
#     control in Isiro to recover a body (N-0205).  N-0205 records persistent
#     threats against health workers "notamment dans la zone de Butembo" and
#     access "parfois restreints ou refuses par certains services de securite".
#   * Nord and Sud-Ubangi report entrenched false beliefs ("l'eau contient le
#     virus"), fear of internment in treatment centres and stigma on return -
#     the two provinces that have reported zero cases for weeks.
#   * A burial in Beni required an armed escort (N-0205).
# NET: the surveillance pipeline is working better than last week and the
# RESPONSE environment is no better.  The shade eases to 0.995.
STRIKE_MENTIONS = [0, 0, 0, 0, 0, 0, 1]     # N-0199 .. N-0205
REPORT_COMPLETENESS_ANCHOR_DAY = {"Ituri": 60 / 62.0, "Nord-Kivu": 20 / 23.0,
                                  "Tshopo": 18 / 18.0, "Haut-Uele": 12 / 17.0,
                                  "Bas-Uele": 19 / 22.0}

# ---------------------------------------------------------------------------
# 2c. INSP'S OWN PUBLISHED Rt PANEL, REFRESHED.  The SE47 weekly bulletin
# (`Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf`, uploaded
# 2026-12-07T08:51:59) carries the second edition of the EpiDynamics table,
# headed "Rt et croissance des zones les plus actives (3 dernieres semaines, au
# 30/11/2026)" and sourced to `EpiDynamics, Rt_status.zs.table.Weekly_30Nov.csv`:
#
#   zone      cases 7d [delay-corrected]  Rt median  Rt last wk  wks Rt>1  r/day   trend
#   Mandima        13 [58]                  1.05        0.83       2/3    +0.002  en hausse, x2 in 334 d
#   Katwa           7 [25]                  1.35        0.90       2/3    -0.074  stable/declining
#   Rwampara        5 [24]                  1.17        0.71       2/3    -0.031  stable/declining
#   Bunia           5 [21]                  0.80        0.56       1/3    -0.090  stable/declining
#   Beni            4 [56]                  0.88        0.65       1/3    -0.042  stable/declining
#
# THREE QUANTITIES ARE TAKEN FROM IT, ALL COMPUTED HERE RATHER THAN QUOTED:
#   (a) THE DELAY-CORRECTED-CASE-WEIGHTED THREE-WEEK MEDIAN Rt IS 1.026, DOWN
#       FROM 1.096 A WEEK EARLIER.  Still above one, but the fall is 6.4 %.
#   (b) THE LAST-WEEK Rt COLUMN IS BELOW ONE IN EVERY ONE OF THE FIVE ZONES -
#       0.83, 0.90, 0.71, 0.56, 0.65, case-weighted 0.738.  A week earlier that
#       column had Katwa at 1.32 and Mangala at 1.18.  THIS IS THE STRONGEST
#       PRIMARY DECLINE SIGNAL IN THIS RUN, AND IT IS INSP'S, NOT THIS FILE'S.
#       It is discounted - not ignored - because the last epidemiological week
#       of an EpiEstim fit is the most right-truncated point in it, which is
#       exactly what the bracketed column measures.
#   (c) THE BRACKETED PAIR IS A DIRECT RIGHT-TRUNCATION MEASUREMENT: 34 cases
#       observed in the seven days to 30 November against 184 delay-corrected,
#       i.e. ONLY 18.5 % OF AN ONSET WEEK IS VISIBLE AT THE WEEK'S END on INSP's
#       own correction - against 28.4 % a week earlier.  Used in deliverable 5.
#   NOTE that Beni, which produced 123 reported cases in the anchor week, shows
#   only 4 observed onsets in EpiDynamics' seven-day window against 56
#   delay-corrected.  THE TWO BASES ARE DIFFERENT - report date against symptom
#   onset - and the gap between 123 and 56 is the clearest illustration in this
#   run of why deliverable 5 exists.
EPIDYN_30NOV = [("Mandima", 13, 58, 1.05, 0.83), ("Katwa", 7, 25, 1.35, 0.90),
                ("Rwampara", 5, 24, 1.17, 0.71), ("Bunia", 5, 21, 0.80, 0.56),
                ("Beni", 4, 56, 0.88, 0.65)]
_ed_obs = sum(z[1] for z in EPIDYN_30NOV)                      # 34
_ed_cor = sum(z[2] for z in EPIDYN_30NOV)                      # 184
EPIDYN_VISIBLE_SHARE = _ed_obs / float(_ed_cor)                # 0.1848
EPIDYN_RT_WEIGHTED = sum(z[2] * z[3] for z in EPIDYN_30NOV) / float(_ed_cor)  # 1.0261
EPIDYN_RT_LASTWK_WEIGHTED = (sum(z[2] * z[4] for z in EPIDYN_30NOV)
                             / float(_ed_cor))                 # 0.7383
EPIDYN_PREV_WEIGHTED = 1.0963        # SE46, at 21 November
EPIDYN_PREV_VISIBLE = 76 / 268.0     # SE46, 0.2836

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# NINE candidates for the week ending Sat 12 December, blended in logs.  The
# weights are the judgment; the candidate values are arithmetic on the observed
# series or quotations from a named external source.
CAND_FLAT = float(WK_CASES)                                     # 440.0
CAND_CONTINUATION = WK_CASES * (WK_CASES / 497.0)               # 389.5
CAND_LEVEL_REVERSION_4 = sum(CASES_SERIES[-4:]) / 4.0           # 459.50
CAND_LEVEL_REVERSION_3 = sum(CASES_SERIES[-3:]) / 3.0           # 460.67
CAND_TREND_4WK = FITS["cases"][4]   # 459.4
CAND_TREND_6WK = FITS["cases"][6]   # 446.1
CAND_TREND_8WK = FITS["cases"][8]   # 446.1

# *** THE PUBLISHED-MODEL CANDIDATE.  epiforecasts/BVDOutbreakSize.
#     THE BUILD.  Release `results-3622`, commit 8476b5f7170e13990d96ff6891e
#     3112462196fa8 dated 2026-12-07T18:41:40Z, Zenodo record 24963869
#     (published 2026-12-08).  DATA CUT 4 DECEMBER 2026 (INSP SitRep N-0204),
#     carrying `as_of` cumulative 12,668 / 6,289 - which reproduces N-0204
#     exactly.  Docs build 2026-12-08 on the `dev` channel.
#     *** NOTE FOR ANYONE REPRODUCING THIS: the project's `stable` channel is
#         STALE at the 24 November cut used by the previous run.  The newest
#         build exists only on `dev` and in the release assets.
#     Fit passes with warnings: worst R-hat 1.017, lowest bulk ESS 58, lowest
#     tail ESS 97, 0 divergences in 2,000 draws on the joint fit (worst R-hat
#     across all twelve fits 1.748, on the exports fit).
#       R_T 1.0484 (90 % CrI 0.7659-1.4831), P(R_t>1) = 0.6005
#       modelled structural CFR 0.5122 (90 % 0.4065-0.6223)
#       generation interval mean 12.75-16.01 days (90 %); NO POINT ESTIMATE IS
#         PUBLISHED, so the 90 % midpoint 14.38 is used and labelled as such
#       7-day forecast, 4 Dec -> 11 Dec: confirmed cases 556 (90 % 410-750),
#         confirmed deaths 272 (90 % 214-342)
#     *** THE MODEL HAS TURNED UP, AND THAT IS THE SINGLE LARGEST PIECE OF
#         EVIDENCE IN THIS RUN AGAINST THE DECLINE THE INSP SERIES SHOWS.
#         R_T 0.981 -> 1.038 -> 1.048 and P(R_t>1) 0.46 -> 0.58 -> 0.60 across
#         its last three builds.  ITS WEEKLY CASE PATH IS 556 / 546 / 547 / 537
#         AND ITS WEEKLY DEATH PATH 272 / 282 / 292 / 296 - flat cases, rising
#         deaths, which is exactly the structure the observed week shows.
#     *** AND IT IS BIASED HIGH ON CASES RIGHT NOW, BY ITS OWN EVALUATION.
#         Its frozen one-week-back validation for the week to 4 December gave a
#         90 % interval of 416-793 against an OBSERVED 414: outside its own
#         interval, on the low side.  Its cross-release scoring beats the
#         baseline on only 1 of 5 streams (2 of 5 frozen).  THE WEIGHT IS
#         THEREFORE HELD AT 0.12 RATHER THAN RAISED, even though the model is
#         fresher than it has ever been at a cutoff.
#     THE WEEK SHIFT.  The model's weeks are rolling 7-day blocks anchored on
#     its Friday 4 December cut (target dates 11 Dec, 18 Dec, 25 Dec, 1 Jan).
#     This run's +1 week is 6-12 December, ONE DAY LATER, so the candidate is
#     the model's weekly level carried forward one day at THE MODEL'S OWN
#     implied weekly growth, computed from its own R_T and generation interval:
#       g_model = log(R_T) x 7 / GI_mean = log(1.0484) x 7/14.38 = +0.02301/wk
#       shift   = exp(g_model x 1/7) = 1.00329
PUBLISHED_MODEL_WEEK_CASES = 556.0      # week 4 Dec - 11 Dec, median
PUBLISHED_MODEL_WEEK_DEATHS = 272.0
PUBLISHED_MODEL_RT = 1.0484057347310098
PUBLISHED_MODEL_P_RT_GT1 = 0.6005
PUBLISHED_MODEL_GI_MEAN = (12.75 + 16.01) / 2.0     # 14.38, 90 % CrI midpoint
PUBLISHED_MODEL_CFR = 0.5121895261839944
_g_model = math.log(PUBLISHED_MODEL_RT) * 7.0 / PUBLISHED_MODEL_GI_MEAN
_shift1d = math.exp(_g_model * 1.0 / 7.0)
CAND_PUBLISHED_MODEL = PUBLISHED_MODEL_WEEK_CASES * _shift1d          # 557.8
CAND_PUBLISHED_MODEL_DEATHS = PUBLISHED_MODEL_WEEK_DEATHS * _shift1d  # 272.9
PUBLISHED_MODEL_TAG = "results-3622, commit 8476b5f7, data cut 2026-12-04"
# Its full four-horizon weekly paths, read off the release asset `forecast.csv`
# (400 thinned draws, differenced into weekly increments).  USED ONLY AS A
# CROSS-CHECK on the shape of this run's own path, never as a candidate beyond
# +1, because the thinned file's own +7 row (556.5) differs from the published
# full-posterior median (556) and the discrepancy grows with horizon.
PUBLISHED_MODEL_PATH_CASES = [556.5, 546.0, 547.0, 536.5]
PUBLISHED_MODEL_PATH_DEATHS = [272.5, 281.5, 292.0, 295.5]

# *** THE HUB CANDIDATE.  BDBV Modeling Hub (InsightNet-US),
#     `InsightNet-US/BDBV-Modeling-Hub` at HEAD 3e7a3c78986bf517aaffcd0041c458
#     aaf409b468 (2026-12-08T00:39:55Z), dashboard repo at 3ef3bf52
#     (2026-12-08T06:19:25Z), dashboard artefact generated 2026-12-08T06:18:38Z.
#       reference_date 2026-12-12, target data vintage `as_of` 2026-12-06,
#       nowcast_through 2026-12-05.
#     THE HUB STILL PUBLISHES NO OFFICIAL ENSEMBLE: `ensemble_model_id` is
#     `BDBV-dashboard-ensemble` with `ensemble_source = "dashboard"` and there
#     is no ensemble directory in `model-output/`.  Labelled as such.
#     *** THE ROUND IS OPEN AND THIN.  Submissions run Sunday-Tuesday of the
#         reference week and this cutoff (Tuesday 8 December) falls inside it:
#         FIVE submissions, FOUR designated members (ACCIDDA-Chromantis,
#         ACCIDDA-insightcast, NAU-EpiPathsty, UQPSU-SEIHRD_CTMC), against
#         TWELVE in the closed 2026-12-05 round.  THAT IS WHY THE WEIGHT IS
#         HELD AT 0.11 AND NOT RAISED despite the round now reaching all four
#         of this run's horizons for the first time in this series.
#       ensemble medians, weekly incident confirmed cases BY ONSET, DRC national:
#         w/e 2026-12-05  478.0  (nowcast; 95 % 355-795)
#         w/e 2026-12-12  500.5  (95 % 318-813)   <-- THIS RUN'S +1
#         w/e 2026-12-19  487.5
#         w/e 2026-12-26  484.5
#         w/e 2027-01-02  476.0
#     The hub's weeks are SUNDAY-SATURDAY, this run's grid exactly, so no
#     day-weighting is needed.
#     THE ADJUSTMENT.  The hub's target is confirmed cases by SYMPTOM-ONSET
#     week, final revised; this run forecasts cases by REPORT date.  Measured on
#     the THREE most mature onset weeks in the new `as_of 2026-12-06` vintage
#     against this file's report-date series:
#       onset week 2026-10-17: 438 against a report-date 477  = 0.918
#       onset week 2026-10-24: 540 against a report-date 509  = 1.061
#       onset week 2026-10-31: 488 against a report-date 503  = 0.970
#       aggregate (438+540+488)/(477+509+503) = 1466/1489 = 0.9846
#     0.9846 IS USED - essentially the 0.985 of the previous run, now resting on
#     three mature weeks rather than two, and the 0.918-1.061 spread is
#     disclosed rather than hidden.
HUB_ENSEMBLE = {"2026-12-12": 500.5, "2026-12-19": 487.5,
                "2026-12-26": 484.5, "2027-01-02": 476.0}
HUB_RAW = HUB_ENSEMBLE["2026-12-12"]
HUB_MATURE_ONSET = [(438, 477), (540, 509), (488, 503)]
HUB_ONSET_TO_REPORT = (sum(a for a, _ in HUB_MATURE_ONSET)
                       / float(sum(b for _, b in HUB_MATURE_ONSET)))   # 0.9846
CAND_HUB = HUB_RAW / HUB_ONSET_TO_REPORT                               # 508.3

CAND_WEIGHTS = {"flat": 0.20, "continuation": 0.05,
                "level4": 0.13, "level3": 0.11,
                "trend4": 0.07, "trend6": 0.10, "trend8": 0.11,
                "published": 0.12, "hub": 0.11}
#   HOW THE NINE SCORED ON THE WEEK JUST OBSERVED (440 confirmed cases), which
#   is what moved the weights:
#       trend6  454.1 (+3.2 %)  BEST          level4  462.8 (+5.2 %)
#       level3  466.0 (+5.9 %)                trend8  475.2 (+8.0 %)
#       hub     488.8 (+11.1 %)               trend4  492.6 (+12.0 %)
#       flat    497.0 (+13.0 %)               published 497.4 (+13.0 %)
#       continuation 555.1 (+26.2 %)  WORST
#   EVERY ONE OF THE NINE WAS HIGH.  That is not a weighting problem, it is a
#   level problem, and it is why SHADE_SURVEILLANCE moves rather than the
#   weights moving a lot.  The weights move in one direction only:
#   FLAT 0.26 -> 0.20, CUT SIX POINTS, the largest single move in this
#     deliverable for seven runs.  The series has now printed 456, 445, 497,
#     440 - it OSCILLATES around a level near 460 rather than persisting at
#     last week's value, and `flat` has been among the three worst candidates
#     in each of the last two scored weeks (+13.0 % high this week, 10.3 % low
#     the week before).  In an oscillating series the last observation is the
#     worst single predictor of the next, and six points move to the two
#     estimators that say exactly that.
#   LEVEL REVERSION 0.15 -> 0.24 (level4 0.08 -> 0.13, level3 0.07 -> 0.11).
#     THE LARGEST RAISE.  level4 at 459.5 and level3 at 460.7 are the direct
#     statements that 440 was a low draw from a level near 460; level4 has been
#     the second-best candidate in both of the last two scored weeks.
#   CONTINUATION 0.09 -> 0.05.  Worst of the nine this week by a wide margin
#     (+26 %), and its current value of 389.5 would extrapolate a one-week
#     oscillation into a collapse.  It is not cut to zero because it is the
#     only candidate that carries momentum at all.
#   THE THREE TREND WINDOWS, 0.28 combined (was 0.27), tilt UNCHANGED in
#     direction but slightly re-ordered: trend4 0.08 -> 0.07, trend6 0.09 ->
#     0.10, trend8 0.10 -> 0.11.  trend6 was the BEST of the nine this week;
#     trend4 was the fifth worst and remains the noisiest estimator (its
#     four-point slope has swung -6.25 % -> +2.54 % -> +0.03 % on consecutive
#     weeks).
#   PUBLISHED MODEL 0.12, HELD EXACTLY.  It was joint-worst this week (+13.0 %)
#     and best the week before (-2.4 %), and its own frozen validation now
#     misses the observed week outside its 90 % interval on the low side.  A
#     model that is demonstrably high right now, but is the only genuinely
#     current mechanistic fit available, keeps its weight and does not gain.
#   HUB 0.11, HELD EXACTLY.  +11.1 % high this week after being 11.9 % low the
#     week before - i.e. it is tracking a smoothed level near 480 and the
#     weekly noise beats it in both directions.  It would have been raised for
#     reaching all four horizons, and cut for having only four members in an
#     open round; the two cancel.
assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL,
          "hub": CAND_HUB}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))
LAST_RUN_CANDIDATE_SCORES = {        # candidate value -> observed / candidate
    "trend6": (454.1, 440 / 454.1), "level4": (462.75, 440 / 462.75),
    "level3": (466.0, 440 / 466.0), "trend8": (475.2, 440 / 475.2),
    "hub": (488.8, 440 / 488.8), "trend4": (492.6, 440 / 492.6),
    "flat": (497.0, 440 / 497.0), "published": (497.4, 440 / 497.4),
    "continuation": (555.1, 440 / 555.1),
}

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.975
#   THE DRAG IS RAISED FROM 1.0 % TO 2.5 %, REVERSING THE DIRECTION OF THE LAST
#   TWO RUNS, AND IT RESTS ON ONE DATED EVENT THAT POSTDATES THE ANCHOR.
#   ON 6 DECEMBER 2026 - ONE DAY INTO THE +1 WINDOW - THE WHO DIRECTOR-GENERAL
#   SAID THAT "RELENTLESS FIGHTING IN EASTERN DRC IS ACTIVELY DERAILING THE
#   EBOLA RESPONSE IN ITURI, HAUT-UELE AND NORTH KIVU" AND THAT IF THE VIOLENCE
#   DOES NOT STOP, CONTAINMENT BECOMES "NEARLY IMPOSSIBLE".
#   (Al Jazeera, 6 Dec 2026, https://www.aljazeera.com/news/2026/12/6/who-warns-
#   violence-in-drc-making-it-nearly-impossible-to-contain-ebola ; UN News,
#   6 Dec 2026, https://news.un.org/en/story/2026/12/1168941 .)
#   THE SPECIFICS, all from the same two reports:
#     * TWO DRIVERS TRANSPORTING WHO EBOLA SUPPLIES WERE KILLED in overnight
#       armed attacks.
#     * WHO EVACUATED OR REPOSITIONED 31 STAFF CUT OFF FROM SEVEN ITURI HEALTH
#       ZONES in the week to 6 December - i.e. INSIDE THE ANCHOR WEEK.
#     * Fresh fighting displaced A FURTHER 74,000 PEOPLE IN NORD-KIVU AND
#       40,000 IN ITURI.
#     * The Cantine attacks ~3 weeks earlier killed 94 people and displaced
#       34,000, INCLUDING FIVE CONFIRMED EBOLA PATIENTS AND MORE THAN 1,000
#       HIGH-RISK CONTACTS; about 80 % have since returned.
#     * "Contact tracing, patient care, decontamination and safe burials are
#       all disrupted; teams have restricted movement."
#   THE ARITHMETIC OF THE 2.5 %, stated so the number is not a mood:
#     Ituri produced 171 of the week's 440 cases across 28 reporting zones.
#     Seven zones cut off is a quarter of the province's zones; if those zones
#     carry a quarter of its load (43 cases/week) and lose a third of their
#     reporting for half of the +1 week, that is ~7 cases, 1.6 % of the national
#     week.  Add the >1,000 displaced high-risk contacts lost to follow-up in
#     Nord-Kivu (the anchor week found 80.9 % of contacts; losing a thousand
#     from a list of ~38,000 is ~2.6 % of the list) and the Tshopo burial
#     pipeline, which performed ZERO swabs on 4 December and 2 on 5 December.
#     2.5 % is the sum of those, rounded down.
#   WHAT ARGUES AGAINST A LARGER DRAG, and it is why this is 2.5 % and not 6 %:
#     * EVERY MEASURABLE SURVEILLANCE INDICATOR IMPROVED THIS WEEK (section 1b):
#       samples +1.3 %, contact follow-up 78.81 % -> 80.94 %, report completeness
#       96.8 % in Ituri and 100 % in Tshopo, Nord-Kivu burials 80 of 88 with 2
#       swab failures.  A system reporting better is not a system collapsing.
#     * Displacement moves people INTO Bunia and Beni, the two best-surveilled
#       towns in the country; the Cantine displaced have ~80 % returned.
#     * PoE screening ran at 96-99 % coverage on 157,652 travellers in Ituri and
#       103,250 in Nord-Kivu on the anchor day; 75 confirmed cases have been
#       found at Ituri points of entry over the outbreak and 11 in Nord-Kivu
#       (WHO AFRO External Situation Report 29, data to 29 November).
#     * The previous two runs applied drags of 1.5 % and 1.0 % and BOTH weeks
#       came in BELOW their forecasts, so the drag has not been the binding
#       error - the level has.
#   NOTE THE SIGN AMBIGUITY, disclosed rather than hidden: the same violence
#   that suppresses REPORTING raises TRANSMISSION, and the transmission effect
#   arrives two to four weeks later, i.e. at +3 and +4.  It is NOT put in the
#   mean; it is carried in TAU_DRIFT, which is what that parameter is for.

SHADE_CONTROL_MEASURES = 1.000
#   HELD AT EXACTLY NEUTRAL for a sixth run.  Whatever downward pressure control
#   exerts inside four weeks is carried by G_LONG, where it belongs.  The
#   countermeasure picture has moved but still cannot bite inside this horizon:
#     * NO LICENSED VACCINE OR THERAPEUTIC FOR BDBV EXISTS.  Ervebo is a
#       Zaire-ebolavirus vaccine used under research protocol per SAGE.
#     * The TUMAINI platform ring-vaccination trial (NCT07842107) opened in
#       Bunia on 23 October and had enrolled MORE THAN 350 PARTICIPANTS by
#       early December; ChAdOx1-BDBV-GP entered it on 30 November and Moderna's
#       mRNA-1469 is "expected to enter shortly" (WHO DON632, 4 December 2026).
#       350 participants against 440 cases a week cannot move a reported count.
#     * The PARTNERS therapeutic trial has enrolled MORE THAN 1,100 CONFIRMED
#       CASES across seven sites (same source).  That is a case-fatality lever,
#       not a case-count lever, and its effect is already inside the observed
#       death-to-case ratio.
#     * Continental capacity is large and not the binding constraint: the
#       WHO/Africa CDC Continental Plan (24 November) reports laboratories
#       expanded from 2 to 30 with capacity EXCEEDING 5,000 TESTS A DAY, against
#       the 419-631 samples a day actually analysed nationally in the anchor
#       week.  THE CONSTRAINT IS CASE FINDING AND SAMPLE TRANSPORT, NOT
#       LABORATORY THROUGHPUT - which is why this shade is neutral and the
#       surveillance shade is not.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   -> THE +1 CENTRAL PATH IS ABOUT 453 CASES, i.e. about +3.0 % ON THE OBSERVED
#   ANCHOR WEEK OF 440 BUT BELOW THE FOUR-WEEK MEAN OF 459.5 AND FAR BELOW BOTH
#   EXTERNAL MODELS (508 and 558).
#   THE STATEMENT IS THE MIRROR IMAGE OF LAST WEEK'S AND IS MADE BY THE SAME
#   METHOD: 440 WAS A LOW DRAW FROM A LEVEL NEAR 453, JUST AS 497 WAS A HIGH
#   DRAW FROM A LEVEL NEAR 485.  The level itself has drifted down 485 -> 453
#   over the two runs, which is the decline the series actually supports.
#   WHAT PUTS IT THERE, and the four forces nearly cancel:
#     UP:   epiforecasts' R_T is 1.048 with P(R_t>1) = 0.60, both risen for a
#           third build; its 7-day median is 556 and the hub's is 500.5; the
#           four-week mean is 459.5 and the anchor week is the LOWEST of the
#           four; the anchor day itself printed 90 cases at 20.3 % positivity.
#     DOWN: every case trend window is zero or negative (+0.03 %, -1.18 %,
#           -1.24 %/wk) and the fourteen-week slope is -0.98 %/wk; positivity
#           fell 13.96 % -> 12.20 % on MORE samples; INSP'S OWN EpiDynamics
#           panel reads a LAST-WEEK Rt BELOW ONE IN ALL FIVE of its most active
#           zones (case-weighted 0.738); WHO AFRO's 21-day comparison is -4.8 %
#           on cases; NO NEW HEALTH ZONE WAS TOUCHED ON ANY OF THE SEVEN DAYS;
#           and the 2.5 % surveillance drag.

G_LONG = -0.012
#   HELD EXACTLY, after being cut from -0.025 last run.  -1.2 %/week is a
#   halving time of 58 weeks; over the four-week horizon, compounded through
#   PHI, it moves the weekly count by about 1 %.
#   WHY IT IS HELD RATHER THAN CUT AGAIN TOWARD ZERO, which is what
#   epiforecasts' rising R_T would argue for:
#     * THE WEEK IT GOVERNED CAME IN BELOW FORECAST.  A -1.2 %/wk structural
#       attractor was contradicted in the two weeks before last; it was
#       CONFIRMED by the week just scored (440 against 482).
#     * EVERY CASE TREND WINDOW IS NOW NEGATIVE OR ZERO and the fourteen-week
#       slope is -0.98 %/wk, which is -1.2 % to within the estimator's noise.
#     * WHO AFRO External Situation Report 29 (data to 29 November): weeks 46-48
#       against 43-45 is -4.8 % on cases and -3.1 % on deaths.
#     * NO NEW HEALTH ZONE IN SEVEN DAYS, and 25 health zones reported no case
#       at all in weeks 46-48 (AFRO SitRep 29).  A geographically frozen
#       epidemic is a declining one over any long run.
#   WHY IT IS NOT CUT FURTHER NEGATIVE:
#     * epiforecasts R_T 1.048, P(R_t>1) 0.60, and every Nord-Kivu hotspot in
#       its zone table carries P(R>1) >= 0.49 (Beni 0.66, Musienene 0.65,
#       Katwa 0.63, Oicha 0.55, Mabalako 0.52, Mutwanga 0.49) against every
#       Ituri hotspot at <= 0.33.
#     * INSP's own three-week median Rt panel is 1.026 case-weighted.
#     * The WHO DG's 6 December statement is not the statement of an epidemic
#       being brought under control.
#     * The US CDC CFA technical brief (18 November, updated 24 November) still
#       has no December successor and still judges the rising scenario likeliest.

HOLIDAY_SHADE = [1.000, 1.000, 0.950, 1.000]
HOLIDAY_SHADE_SD = [0.000, 0.000, 0.035, 0.035]
#   *** A NEW PARAMETER, AND THE FIRST RUN IN THIS SERIES THAT NEEDS IT.  The
#   +3 week is 20-26 DECEMBER and the +4 week is 27 DECEMBER - 2 JANUARY.  DRC
#   public holidays fall on 25 December and 1 January.  The shade multiplies the
#   REPORTED count only; the latent level is untouched, so a holiday dip does
#   not compound into later weeks.  (The parameter was added to `bdbv_model.py`
#   in a backward-compatible way: defaults of 1.0 with zero spread, and the
#   random stream is only touched when a spread is non-zero, so every earlier
#   run in this repository still reproduces bit-for-bit.  That was verified by
#   re-running `run_2026_12_01.py` against its committed CSVs.)
#   *** THE SIZE IS DERIVED FROM THIS SERIES' OWN SUNDAY EFFECT, NOT ASSUMED.
#   INSP has published a SitRep every day for 205 consecutive days including
#   Sundays, so a holiday is not a gap - it is a low day.  How low is measurable:
#       week to 28 Nov: Sunday 65 against a mean of 72.0 on the other six = 0.903
#       week to  5 Dec: Sunday 48 against a mean of 65.3 on the other six = 0.735
#     mean 0.819, so ONE EXTRA SUNDAY-LIKE DAY COSTS (1 - 0.819)/7 = 2.6 % OF A
#     WEEK.  The +3 week carries Christmas Day (Friday) and Boxing Day
#     (Saturday), i.e. about two such days -> 5.1 %, rounded to 5.0 %.
#   *** +4 IS SET TO EXACTLY 1.000 AND THAT IS A DELIBERATE NET OF TWO EFFECTS:
#     New Year's Day costs about one Sunday-like day (-2.6 %), while roughly
#     half of what Christmas week deferred arrives in the following week
#     (+2.5 %).  The two cancel to within a quarter of a percentage point, so
#     the shade is 1.000 WITH A 3.5 % SPREAD rather than a point estimate - the
#     uncertainty is real even though the central value is neutral.
#   *** WHAT COULD NOT BE ESTABLISHED, AND IT MATTERS: NO SOURCE ANYWHERE STATES
#     WHETHER INSP WILL SLOW OR PAUSE OVER CHRISTMAS AND NEW YEAR.  This was
#     searched for specifically and nothing was found.  THIS PARAMETER IS A
#     PRIOR, NOT A MEASUREMENT, and it is the least-evidenced number in this
#     file.  It is kept small for that reason, and the 3.5 % per-path spread at
#     +3 and +4 means the published intervals widen rather than merely shifting.
#   ONE CORROBORATING FACT, THOUGH NOT ABOUT HOLIDAYS: INSP'S PUBLICATION
#   CADENCE HAS ALREADY SLIPPED.  N-0202 (data 2 Dec) appeared on 4 Dec, N-0203
#   and N-0204 both on 5 Dec, and N-0205 (data 5 Dec) only on 7 Dec - against a
#   historical norm of next-day publication.  N-0206 and N-0207 do not exist at
#   this cutoff.  A system already two days behind is one that a holiday week
#   pushes further behind.

PHI = 0.40
#   Persistence of the path-level drift toward G_LONG: the weekly mean log step
#   at horizon k is G_LONG + (d - G_LONG) * PHI^(k-1).
#   *** CUT FROM 0.75 TO 0.40, AFTER TWELVE RUNS UNCHANGED, AND IT IS THE
#   STRUCTURAL CHANGE OF THIS RUN.  IT IS A MEASUREMENT, NOT A PREFERENCE.
#   PHI's empirical analogue is the LAG-1 AUTOCORRELATION OF THE WEEKLY LOG
#   GROWTH RATE: if a week's deviation from the long-run rate persists, that
#   autocorrelation is positive and large.  COMPUTED ON THIS SERIES IT IS
#   NEGATIVE:
#       cases, all 13 steps   -0.256      deaths, all 13 steps  -0.123
#       cases, last 8 steps   -0.202      deaths, last 8 steps  -0.211
#   (printed by main() so the numbers and the comment cannot drift apart.)
#   A HIGH WEEK IS FOLLOWED BY A LOW WEEK, NOT BY ANOTHER HIGH WEEK, and
#   PHI = 0.75 says the opposite.  The consequence has been visible in both of
#   the last two runs: last run set MU_DRIFT to -2.54 % and PHI carried that
#   into a four-week path of 482/472/462/455; this run's MU_DRIFT is +2.95 %
#   and PHI = 0.75 would have carried it into 453/462/467/470 - A RISING
#   CENTRAL PATH, which contradicts this file's own reading of the trend
#   (G_NOW -0.80 %/wk, G_LONG -1.2 %/wk) and both external models (epiforecasts
#   556/546/547/537, the hub 500/488/485/476, both flat-to-declining).
#   WITH PHI = 0.40 the mean weekly log steps are +2.95 %, +0.46 %, -0.54 %,
#   -0.93 %, converging on G_LONG: A ONE-WEEK BOUNCE BACK FROM A LOW DRAW,
#   THEN THE SHALLOW DECLINE THE TREND WINDOWS ACTUALLY SHOW.
#   WHY NOT ZERO OR NEGATIVE, which is where the measurement literally points:
#   thirteen overlapping steps on a series with two known reporting shocks is
#   not enough to build deterministic alternation into a published mean, and a
#   negative PHI would make the model forecast a down-week after every up-week
#   as a matter of parameterisation rather than of evidence.  0.40 keeps a
#   little persistence and refuses to extrapolate the reversal.
#   SECOND-ORDER CONSEQUENCE, DISCLOSED BECAUSE IT NARROWS PUBLISHED INTERVALS:
#   the path-level drift term contributes (1 + PHI + PHI^2 + PHI^3) x TAU_DRIFT
#   to the +4 log spread, which falls from 2.734 x TAU to 1.624 x TAU.  The +4
#   interval therefore narrows.  THAT IS SUPPORTED BY THE SCORED RECORD: the
#   2026-11-17 run's +3 cumulative case median missed by FOUR CASES in 12,758
#   (0.03 %) and its +3 new-case median by 3.4 %, while the 2026-11-24 run's +2
#   missed by 3.9 % - the longer-horizon point forecasts have been better than
#   the long-horizon intervals imply, which is the signature of a fan that is
#   too wide.  TAU_DRIFT is raised in the same run (0.150 -> 0.160) for the
#   violence, which partly offsets this.

TAU_DRIFT = 0.160
#   Path-level (persistent) uncertainty in the weekly rate.  RAISED 0.150 ->
#   0.160, the first change in twelve runs, and it is the violence that does it.
#   This is the term that compounds fastest with horizon, and the 6 December
#   escalation is genuinely TWO-SIDED over four weeks: it suppresses reporting
#   now (which SHADE_SURVEILLANCE handles) and raises transmission at two to
#   four weeks (which nothing else in this file handles).  114,000 people newly
#   displaced across Nord-Kivu and Ituri, more than 1,000 high-risk contacts
#   scattered, and safe burials disrupted are the mechanism.  It also carries
#   the renewed strike risk: first-line providers' September AND October
#   bonuses are still unpaid (N-0205).

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.
#   Unchanged.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level.
#   HELD.  NINETEEN SCORED +1 PAIRS (section 2): geometric mean 0.9860, log-sd
#   0.1777 against the model's implied
#   sqrt(1/NB_SIZE_CASES + SIGMA_LEVEL^2 + TAU_DRIFT^2) = 0.2104.
#   The model is 18 % WIDER than the empirical spread; with nineteen
#   observations the sampling error on a log-sd is ~16 % relative, so that is
#   just inside one standard error, and several pairs overlap in time so the
#   effective sample is smaller than nineteen.  NO WIDTH CHANGE IS TAKEN - and
#   note that the raise in TAU_DRIFT above has already widened the model by
#   itself, so cutting NB_SIZE_CASES as well would double-count.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 x (week k-1 latent cases) +
#   0.55 x (week k latent cases).  Deaths lag cases by roughly half a week.
#   Unchanged for twelve runs.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME NINE
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  THE HUB DOES NOT FORECAST DEATHS - re-verified this
#   week against `hub-config/tasks.json`, whose round-2 targets are
#   `wk inc confirmed cases` and `wk R_t` only - so its death candidate is its
#   CASE candidate carried through the observed FOUR-WEEK RATIO OF TOTALS.
#   That is a derived value, not a published one, and it is labelled as such;
#   note that it therefore inherits the elevated recent ratio, which is
#   disclosed rather than corrected.
RATIO_4WK_OF_TOTALS = sum(DEATHS_SERIES[-4:]) / float(sum(CASES_SERIES[-4:]))   # 0.5490
DEATH_CANDS = {
    "flat": float(WK_DEATHS),                          # 276.0
    "continuation": WK_DEATHS * (WK_DEATHS / 246.0),   # 309.7
    "level4": sum(DEATHS_SERIES[-4:]) / 4.0,           # 252.25
    "level3": sum(DEATHS_SERIES[-3:]) / 3.0,           # 254.67
    "trend4": FITS["deaths"][4],                       # 276.6
    "trend6": FITS["deaths"][6],                       # 262.8
    "trend8": FITS["deaths"][8],                       # 257.5
    "published": CAND_PUBLISHED_MODEL_DEATHS,          # 272.9
    "hub": CAND_HUB * RATIO_4WK_OF_TOTALS,             # 279.1  (derived)
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 COMES OUT AT 0.5854, UP FROM LAST RUN'S 0.4942 - THE LARGEST
#   SINGLE MOVE THIS PARAMETER HAS MADE, AND IT IS DERIVED, NOT CHOSEN.  Three
#   things put it there and all three are observations:
#     (a) THE ANCHOR WEEK'S OWN REPORTED RATIO IS 0.6273, the highest of the
#         fourteen weeks in the series and 2.45 standard deviations above its
#         geometric mean of 0.5088 (log-sd 0.0856).
#     (b) THE LAST THREE PUBLISHED +1 DEATH FORECASTS ALL MISSED LOW, in
#         sequence: ratios 1.000, 1.068, 1.140 (section 2).  Three same-signed
#         misses with a monotone trend is not noise; it is a level error, and
#         the correction belongs here.
#     (c) THE COMPOSITION HAS CHANGED.  Nord-Kivu's cumulative case-fatality is
#         56.8 % against Ituri's 47.4 %, and Nord-Kivu went from 50.9 % to
#         57.5 % of weekly cases and from 59.0 % to 60.9 % of weekly deaths.
#   WHY IT DOES NOT GO ALL THE WAY TO 0.6273.  A compositional check, run on
#   the two provinces that make 96 % of the epidemic, brackets it:
#     this week's provincial ratios on next week's expected split give ~273;
#     LAST week's provincial ratios on the same split give ~224.
#   The derived 0.5854 puts the +1 death median at 262, between those two and
#   just above the midpoint - i.e. this run says PART of the 276 was a
#   catch-up bulge in Beni's post-mortem swabbing and PART was a real shift in
#   the mix.  epiforecasts' own four-week death/case path (0.490, 0.516, 0.534,
#   0.551) RISES through the horizon too, from below this value toward it.
#   THE MECHANISM, named: 172 of the week's 276 deaths were COMMUNITY deaths
#   found by post-mortem swab, and 101 of the 276 were in BENI ALONE against
#   123 Beni cases.  Beni is finding its epidemic at the graveside.

RATIO_SD = 0.070
RATIO_WEEK_SD = 0.070
#   RATIO_SD RAISED 0.060 -> 0.070; RATIO_WEEK_SD HELD at 0.070.
#   The empirical log-sd of the fourteen Sunday-Saturday reported death/case
#   ratios is 0.0856 (geometric mean 0.5088), up from 0.0633 a week ago BECAUSE
#   OF THE ANCHOR WEEK ITSELF.  The raise is in RATIO_SD - the PERSISTENT,
#   path-level component - and not in the weekly wobble, because the reason to
#   be less certain is structural: RATIO_0 has been extrapolated 15 % above its
#   own fourteen-week mean on three weeks of evidence, and if that extrapolation
#   is wrong it is wrong for the whole path, not for one week.
#   The two components together are sqrt(0.070^2 + 0.070^2) = 0.0990 against
#   the observed 0.0856 - deliberately wider, because the observed series is
#   fourteen weekly aggregates and cannot see within-week ascertainment swings,
#   and Ituri's swab-failure rate moved between 11 % and 23 % inside this week.

RATIO_MIN, RATIO_MAX = 0.30, 0.75
#   Hard clip on the path-level reported ratio.  RATIO_MAX RAISED 0.70 -> 0.75,
#   MECHANICALLY RATHER THAN AS A VIEW: with RATIO_0 at 0.5854 and RATIO_SD at
#   0.070 the old ceiling sat at only +1.9 sd and would have bound on about 1 %
#   of paths, truncating the upper tail of the death distribution.  The observed
#   weekly range over the whole outbreak is now 0.447-0.627.
#   *** AND THERE IS A DOCUMENTED UPSIDE MECHANISM THE CLIP MUST NOT CUT OFF.
#   On 30 October (SitRep N-0169) INSP applied a retrospective harmonisation of
#   Ituri's death data - "le nombre total de deces passe de 3436 a 3750" - which
#   added about 314 deaths in one day beyond the 32 printed as new, and the step
#   was then withdrawn in N-0170 the next day.  THE RECONCILED BATCH THEREFORE
#   EXISTS AND HAS BEEN APPLIED ONCE ALREADY.  Together with the 493 Ituri
#   deaths still frozen in the "A ventiler" row - unchanged for thirty days -
#   and the WHO Rapid Risk Assessment v5's statement that probable deaths
#   including pre-declaration ones "are undergoing detailed Ministry of Health
#   validation" and "this inclusion could increase the reported CFR", there is a
#   real, precedented, several-hundred-death upside step that no smooth model
#   produces.  It is NOT put in the mean - it is a discrete event of unknown
#   timing - but the upper tail is left room for it.

NB_SIZE_DEATHS = 125
#   Counting noise on deaths.  Larger than the case size (relatively less noisy)
#   because deaths are generated from a case path that already carries its own
#   noise.  Unchanged.

N_PATHS = 200000
SEED = 20261208

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509 503 453 456 445 497 440
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
#              +0.007 -0.024 +0.111 -0.122
#   nested windows: 4wk +0.00034, 6wk -0.01187, 8wk -0.01245; mean -0.0080
#   THE CURRENT CASE REGIME IS A SHALLOW DECLINE: -0.80 % per week, where last
#   run read +0.45 %.  Rt proxy at a ~15-day serial interval:
#   exp(-0.0080 x 15/7) = 0.983.
#   THE OUTSIDE DISAGREES WITH ITSELF AROUND THIS ESTIMATOR, as usual:
#     * epiforecasts, 4 December cut: R_T 1.048 (90 % 0.766-1.483),
#       P(R_t>1) = 0.60, growth rate 90 % CrI -0.019 to +0.031 per day - i.e.
#       statistically indistinguishable from flat but centred ABOVE this
#       estimator.
#     * INSP's own EpiDynamics panel at 30 November: three-week median Rt 1.026
#       case-weighted - ABOVE, but its LAST-WEEK column is 0.738 - FAR BELOW.
#     * WHO AFRO Sitrep 29, weeks 46-48 against 43-45: -4.8 % on cases, i.e.
#       -1.6 %/wk - essentially AT this estimator.
#     * The hub's four-member ensemble: 500.5 -> 476.0 across four weeks, i.e.
#       about -1.7 %/wk - also AT this estimator.
#   TWO OF THE FOUR BRACKET IT TIGHTLY AND THE OTHER TWO STRADDLE IT.
#
# NEW CONFIRMED DEATHS (Sun-Sat): 264 300 224 202 213 222 225 280 262 220 245 242 246 276
#   log steps: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175
#              +0.108 -0.012 +0.016 +0.115
#   nested windows: 4wk +0.03738, 6wk +0.01666, 8wk +0.00776; mean +0.0206
#   THE TWO METRICS HAVE SEPARATED BY 2.9 PERCENTAGE POINTS A WEEK, the widest
#   gap in this series, where last run they agreed to within 0.1 point.  EVERY
#   DEATH WINDOW IS POSITIVE AND EVERY CASE WINDOW IS ZERO OR NEGATIVE.  276 is
#   the highest weekly death count since the week ending 12 September.
#   THIS IS WHY THE TWO METRICS' REGIME PROBABILITIES WILL DIFFER SHARPLY, and
#   the spec requires exactly that: each metric's regime is determined from its
#   own series.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # -0.0080
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0206
#   The equal-weighted mean of three NESTED log-linear windows (4, 6 and 8
#   weeks).  Unchanged in definition for seven runs.  NOTE that section 3 tilts
#   the three trend CANDIDATES (0.07/0.10/0.11) while G_NOW keeps them equal.
#   That is deliberate and is disclosed: the candidate weights are a judgment
#   about which ESTIMATOR predicts next week best, while G_NOW is a description
#   of the current regime, where using every window equally is the neutral
#   choice.

TREND_BAND = 0.0277
#   RECOMPUTED BY THE UNCHANGED FORMULA, not chosen: the four-way mean of two
#   measures, per metric, of how well the current regime is known -
#       2 sd across the three nested windows:  cases 0.0144, deaths 0.0304
#       2 se of the 6-week log-linear fit:     cases 0.0284, deaths 0.0376
#   whose mean is 0.02771.
#   IT NARROWS SHARPLY (0.0401 -> 0.0277) AND THE REASON IS WORTH STATING,
#   BECAUSE IT LOOKS BACKWARDS: the two METRICS have separated, but the band
#   measures how far each metric's own nested windows sit from EACH OTHER, and
#   that fell on both - cases from 0.0393 to 0.0144 (all three case windows now
#   agree to within 1.3 points a week) and deaths from 0.0545 to 0.0304.  Each
#   metric now knows its own regime better than it did; the metrics simply
#   disagree with each other, which the shared band is not measuring.
#   ONE SHARED BAND IS USED because the spec asks for one classification rule.
#   THE CONSEQUENCE IS A SUBSTANTIVE ONE AND IS FLAGGED: a narrower band makes
#   `continued_trend` a smaller target, so this run publishes MORE probability
#   on substantial change than last run would have at the same path spread.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1134   band(2) 0.0826   band(3) 0.0693   band(4) 0.0616

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region ESCAPES the continued-trend region.
#   WHAT THAT PRODUCES THIS RUN, derived and not excused:
#     CASES.  G_NOW is -0.0080, so the continued-trend region at every horizon
#     contains the whole of |r| <= 0.10 and `plateau` IS EXACTLY 0.00 AT ALL
#     FOUR HORIZONS.  When the current trend is already nearly flat, a flat
#     outcome is CONTINUATION of that trend, not a change of regime.
#     DEATHS.  G_NOW is +0.0206, steep enough that at +1 - and only at +1,
#     where the band is widest - a sliver of the plateau region
#     (r in [-0.100, -0.093)) escapes continued_trend.  `plateau` is therefore
#     SMALL BUT NON-ZERO at +1 on deaths and 0.00 elsewhere.
#   The spec's "up-then-down" paths are still captured - they are classified on
#   the NET endpoint change, which for such a path is near zero, and near zero
#   is the middle of `continued_trend`.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed -
# 15 imported from DRC and 5 locally acquired - plus 1 probable, and 2 deaths;
# last patient discharged 16 July, Ugandan MoH declared transmission interrupted
# 28 July and WHO certified the end of the outbreak on 26 August 2026; sources
# differ on which of those two dates to call "the end", and both are recorded).
# THAT IS NOW TWENTY-FOUR CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through the
# outbreak's largest weeks.  Re-verified for this window against WHO AFRO
# External Situation Report 29 (data to 29 November), WHO DON632 (4 December,
# data to 2 December), the US CDC situation summary (updated 7 December, data to
# 5 December), ECDC's event page 2026-EIP-00026 (3 December) and Africa CDC's
# BVD situational report 191 (2 December).  EVERY ONE lists the same five
# entries - DRC, Kenya, Nigeria, Uganda (Ended) and France (Ended) - and NO
# NEIGHBOUR APPEARS IN ANY OF THEM.  NO SUSPECTED, ALERT OR CONFIRMED BDBV CASE
# WAS REPORTED IN ANY NEIGHBOUR BETWEEN 25 NOVEMBER AND THIS CUTOFF.
#
# THE TWO NON-NEIGHBOUR EPISODES HAVE NOW BOTH CLOSED OR ARE ABOUT TO:
#   * NIGERIA WAS DECLARED EBOLA-FREE ON 7 DECEMBER 2026 - THE DAY BEFORE THIS
#     CUTOFF - after 42 days (Africa CDC, 7 Dec 2026).  One imported case, 62
#     contacts, ZERO secondary cases.
#   * KENYA: 9 confirmed / 2 deaths, one chain from the index case of 6 October
#     (a traveller from DRC VIA UGANDA); last case 19 October; last patient
#     discharged and final contacts released 11 November; countdown day 1 was
#     12 November and the declaration is due 23 DECEMBER 2026 - i.e. inside
#     this run's +3 week.
#   TOGETHER THESE ARE THE STRONGEST ARGUMENT IN THIS DELIVERABLE FOR KEEPING
#   `local_transmission` WELL BELOW `imported_case`: both importations into
#   countries with no prior BDBV experience were detected and contained, one
#   with no secondary case at all and one with a chain that closed at nine.
#   ONE LIVE REMINDER THAT EXPORTATION PRESSURE CONTINUES, AND IT IS NOT A
#   NEIGHBOUR: a returned worker from DRC was under test in New South Wales,
#   Australia on 7 December 2026, result pending at this cutoff.
#
# WHAT THE QUANTITATIVE LITERATURE SAYS - AND THE KEY PAPER WAS PUBLISHED SEVEN
# DAYS AGO, so this is a genuinely new primary source rather than a re-citation:
#   * Fanelli, Parino et al., "Risk of Ebola Bundibugyo importation and
#     readiness gaps across African countries", NATURE HEALTH 1:1556-1566,
#     PUBLISHED 1 DECEMBER 2026 (received 22 July, accepted 7 October).
#     https://www.nature.com/articles/s44360-026-00217-8 .  This is the peer-
#     reviewed version of the medRxiv preprint the previous five runs cited.
#       - NEIGHBOURING COUNTRIES ACCOUNT FOR 73 % OF CONTINENTAL IMPORTATION
#         RISK (the preprint said 93 %; the published figure is lower).
#       - High-risk quartile, 11 countries in the paper's stated order: SOUTH
#         SUDAN (highest), RWANDA, ZAMBIA, KENYA, ETHIOPIA, TANZANIA, BURUNDI,
#         ANGOLA, SOUTH AFRICA, CENTRAL AFRICAN REPUBLIC, NIGERIA.
#       - REPUBLIC OF THE CONGO IS CLASSIFIED LOW RISK, the only neighbour so
#         classified, "because the currently affected areas are geographically
#         distant from its borders"; it ENTERS the high-risk group only under an
#         epidemic-amplification scenario near its borders.
#       - UGANDA IS EXCLUDED FROM THE ANALYSIS AS A DESTINATION because its
#         outbreak had been declared over, so THE PAPER GIVES NO UGANDA NUMBER.
#       - Largest readiness gaps among high-risk countries: SOUTH SUDAN,
#         BURUNDI, CENTRAL AFRICAN REPUBLIC.
#     *** TWO CAVEATS THAT CAP HOW MUCH THIS RUN LEANS ON IT, both the paper's
#         own: it is CALIBRATED ON CASES THROUGH 22 AUGUST 2026 (5,514 confirmed,
#         an Ituri-centred epidemic), i.e. BEFORE the Nord-Kivu intensification,
#         the Kibirizi extension and the Haut-Uele/Tshopo expansion; and it
#         reports RANK ORDER AND AGGREGATE SHARES, not per-country probabilities
#         in a stated window.  Since the centre of gravity has moved to
#         Nord-Kivu, which is closer to Uganda and Rwanda than Ituri is, the
#         paper's ranking is CONSERVATIVE for those two.
#   * The earlier Lancet Infect Dis recalibrated stochastic model (12-week
#     importation probabilities Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %,
#     Burundi 2.0 %) could not be re-retrieved at this cutoff (HTTP 403) and is
#     carried from the previous runs' record, flagged as second-hand.
#   * WHO's Q3 2026 BVD-readiness scores (28 August, still the only published
#     country-by-country numbers, NOT refreshed): Rwanda 94 %, Zambia 70 %,
#     South Sudan 65 %, Angola 64 %, Tanzania 53 %, Republic of the Congo 50 %,
#     CAR 38 %, Burundi no data, Uganda not assessed.
#     *** WHAT IS NEW IS THE AGGREGATE, NOT THE BREAKDOWN: WHO AFRO Sitrep 29
#         reports that 34 of 47 countries completed the Q4 readiness assessment
#         and THE AVERAGE SCORE ACROSS ALL MEMBER STATES ROSE TO 64 %, FROM 55 %
#         IN Q2 AND Q3.  That is a measured, dated, nine-point improvement in
#         regional readiness and it is the one thing that moves the whole
#         LOCAL_GIVEN_IMPORT table below.
# *** THE ADMINISTRATIVE RISK PICTURE IS UNCHANGED AND STILL UNDIFFERENTIATED.
#     WHO's Rapid Risk Assessment v5 (assessed 17 November, published
#     25 November) keeps the risk "very high" nationally in DRC, "high" for
#     Kenya and Nigeria and for States Parties with substantial connectivity or
#     with moderate connectivity and low response capacity, and "low" elsewhere.
#     ALL NINE NEIGHBOURS SIT IN THE SAME "HIGH" BUCKET, so every
#     differentiation below is this file's, built from DRC-side geography.
#     *** AND THE ONE DIFFERENTIATION WHO DOES PUBLISH HAS JUST BEEN WITHDRAWN:
#     AFRO Sitrep 29 states that "based on regional cross-border risk modelling
#     and the evolving epidemiological situation, countries have been
#     recategorized by priority for response and preparedness" - BUT DOES NOT
#     PUBLISH THE NEW CATEGORISATION, and the successor continental plan
#     (24 November) could not be retrieved.  The June 2026 tiers (Priority 1A
#     DRC and Uganda; 1B South Sudan, Rwanda, Burundi; 2 Angola, CAR, Ethiopia,
#     Kenya, Republic of the Congo, Tanzania, Zambia, Somalia) are therefore
#     STALE and are used only as background.  THIS IS A NAMED GAP.

EXPOSURE_ELASTICITY = 0.65
#   CUT FROM 0.75, the first change in six runs, AND THE REASON IS AN OBSERVED
#   DECOUPLING.  Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  The elasticity says how much of a change in
#   the NATIONAL count passes through to BORDER exposure.
#   LAST RUN HELD IT AT 0.75 BECAUSE "core and periphery moved together".  THIS
#   WEEK THEY MOVED IN OPPOSITE DIRECTIONS: the national count FELL 11.5 %
#   (497 -> 440) while the Kasindi-corridor intensity ROSE 3.9 % (33.1 -> 34.4
#   cases/day) and its share of the national total went 46.7 % -> 54.8 %.  When
#   the border-facing part of the epidemic grows as the national count shrinks,
#   less of the national signal belongs in the border hazard, and 0.65 is the
#   value that says so without saying the two are unrelated.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~14-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case 14 October) and with Nigeria, where no locally acquired case
#   ever occurred and all 62 contacts cleared 21 days.

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0505 -> 0.0530, RAISED 5.0 %, TRACKING THE CORRIDOR.
    #    The twelve Kasindi-corridor zones took 241 of 440 cases over seven days
    #    = 34.4 cases/day, against 33.1/day last week: +3.9 %.  The hazard is
    #    raised by slightly more than that because of what is INSIDE the number:
    #      * BENI alone added 123 cases and 101 deaths - 28.0 % of the national
    #        week - the largest single-zone load this outbreak has produced.
    #      * MUTWANGA ADDED 28 (164 -> 192, +17 %), AND MUTWANGA IS THE BORDER.
    #        It sits on the Mpondwe crossing, which DRC's own points-of-entry
    #        register puts at ~1,047 passengers a day, second only to Kamango's
    #        ~1,308 - and EVERY catalogued official crossing in the affected
    #        zone faces Uganda.  epiforecasts' zone table gives Mutwanga
    #        P(R>1) = 0.49 on 43 cases in two weeks.
    #      * OICHA +30, MABALAKO +15, MUSIENENE +15 - WHO AFRO Sitrep 29 names
    #        Beni, Oicha, Mabalako and Musienene as the four intensifying zones.
    #      * EVERY NORD-KIVU HOTSPOT IN epiforecasts' TABLE CARRIES P(R>1) >=
    #        0.49 (Beni 0.66, Musienene 0.65, Katwa 0.63, Oicha 0.55,
    #        Mabalako 0.52, Mutwanga 0.49); EVERY ITURI HOTSPOT IS <= 0.33.
    #    WHAT HOLDS THE RAISE TO 5 % AND NOT 20 %:
    #    (a) THE MPONDWE-LHUBIRIHA CROSSING AND THE WHOLE FORMAL BORDER REMAIN
    #        CLOSED.  Closed 27 May 2026; Uganda's State Minister for Health
    #        Dr Charles Ayume said on 13 November that it is "not yet safe" to
    #        reopen.  No reopening announcement exists at this cutoff.
    #    (b) UGANDA'S CONTROLS ARE IN THEIR SEVENTH WEEK: 21-day quarantine or
    #        monitored self-isolation for returnees, traveller locator forms and
    #        transit restrictions for travellers with DRC history (23 October),
    #        enhanced Entebbe screening.  A joint Uganda-Rwanda full-scale
    #        simulation ran at the Katuna/Gatuna one-stop post 10-12 November.
    #    (c) THE LAKE ALBERT / WEST NILE CHANNEL IS NOW ESSENTIALLY SILENT: the
    #        six Uganda-facing ITURI zones took ONE case between them (Mahagi
    #        +1), down from 4; Mahagi and Tchomia reported none at all in weeks
    #        46-48.
    #    (d) TWENTY-FOUR CONSECUTIVE WEEKS OF ZERO.
    #    AGAINST (a)-(d): the ~32 porous footpath crossings beside the closed
    #    Mpondwe post, each Kasese border village reportedly having four or more
    #    unofficial routes, ~670,240 DRC refugees already in Uganda, Mpondwe
    #    market drawing up to ~20,000 people on market days, and ten Congolese
    #    nationals intercepted entering through Echuya National Park in the
    #    weekend before 13 November.  Uganda publishes no routine alert log, so
    #    its silence is weak evidence of absence.
    #    LEVEL CHECK: 0.0530/week gives P(import by +4) about 0.19, and at
    #    twenty-four weeks of observed zero, exp(-24 x 0.0530) = 0.280 - the
    #    observed record remains comfortably consistent with this hazard.
    "Uganda": 0.0530,

    # 2. SOUTH SUDAN - 0.0245 -> 0.0228, CUT 6.9 %, REVERSING MOST OF LAST
    #    RUN'S 14 % RAISE.  That raise rested on Haut-Uele doubling to 38 cases;
    #    HAUT-UELE HAS FALLEN BACK TO 14 (-63 %) and its deaths to 6.  The two
    #    zones physically on the South Sudan border - Dungu (1 cumulative) and
    #    Gombari (3) - reported ZERO in weeks 46-48 and zero this week.
    #    THE CUT IS ONLY 6.9 % AND NOT 25 % FOR THREE REASONS:
    #      * WATSA IS THE FASTEST-GROWING ZONE IN THE PROVINCE: 20 -> 27 (+35 %)
    #        in the anchor week, and WHO AFRO Sitrep 29 explicitly names Watsa
    #        as having "renewed transmission" after a 21-day gap.  Pawa is
    #        rising on the same source.
    #      * PART OF THE FALL IS A REPORTING FALL.  Haut-Uele's report
    #        completeness on the anchor day was 71 % (12 of 17 structures), the
    #        worst of any province, and its response team was REFUSED ACCESS TO
    #        A MILITARY CAMP at the Isiro point of control to recover a body.
    #      * THE STANDING CASE IS UNCHANGED: the Nature Health paper of
    #        1 December ranks South Sudan THE HIGHEST-IMPORTATION-RISK COUNTRY
    #        ON THE CONTINENT with among the largest readiness gaps; 26 priority
    #        points of entry and 15 high-risk counties are designated; at Ezo,
    #        local authorities count three major routes into DRC of which ONLY
    #        ONE IS MONITORED; a September joint assessment identified 3,450
    #        people who had crossed into South Sudan from DRC.
    #    AGAINST: readiness rose from 29 % (May) to 72.5 % (end-October) and 76
    #    suspected alerts had been investigated by 30 October, ALL NEGATIVE -
    #    a functioning alert pipeline.  But the 19-24 October full-scale
    #    simulation concluded SOUTH SUDAN CAN DETECT BVD BUT CANNOT YET CONTAIN
    #    IT SAFELY, which is why its LOCAL_GIVEN_IMPORT below stays high.
    "South Sudan": 0.0228,

    # 3. CENTRAL AFRICAN REPUBLIC - 0.0238 -> 0.0205, CUT 13.9 %, THE LARGEST
    #    PROPORTIONAL CUT OF THE NINE, AND IT RESTS ON A DATED MINISTERIAL
    #    STATEMENT RATHER THAN ON THIS FILE'S ARITHMETIC.  On 7 DECEMBER 2026
    #    the DRC Ministry of Health announced that SUD-KIVU, SUD-UBANGI,
    #    BAS-UELE AND NORD-UBANGI HAVE REPORTED NO NEW CASE FOR MORE THAN 42
    #    DAYS, and announced a "strategic and geographical reorientation" of the
    #    response away from them (Xinhua, 7 December, quoting the ministry).
    #    THREE OF THOSE FOUR ARE THE CAR-FACING PROVINCES.  Forty-two days is
    #    two maximum incubation periods - the standard for declaring a chain
    #    closed - so this is not merely a third week of zeros, it is the
    #    national authority saying those chains are over.
    #    The zone table agrees exactly: Nord-Ubangi (10/1), Bas-Uele (13/4) and
    #    Sud-Ubangi (2/1) are unchanged for a third consecutive week, and AFRO
    #    Sitrep 29 lists Yakoma and Bulu among the 25 zones with no case in
    #    weeks 46-48.
    #    WHY IT IS NOT CUT FURTHER:
    #      * CAR'S OWN HEALTH MINISTER PIERRE SOMSE WARNED ON 9 NOVEMBER that
    #        cases in Yakoma, opposite Rwango-Gambo and Bema, raise cross-border
    #        risk and that the epidemic front is nearing Bambouti and Obo.  The
    #        Haut-Mbomou flank faces Haut-Uele, where Watsa and Pawa are rising.
    #      * CAR remains the LOWEST-SCORED NEIGHBOUR on WHO's readiness table
    #        (38 %) with a >1,500 km largely unmonitored river frontier.
    #      * The Bas-Uele zeros are partly REPORTING zeros, although less so
    #        than last week: the province screened 6,601 travellers on the
    #        anchor day at 98.2 % coverage AND NOTIFIED TWO ALERTS WITH SAMPLES
    #        TAKEN, so the pipeline that would detect an importation is alive.
    "Central African Republic": 0.0205,

    # 4. RWANDA - 0.0118 -> 0.0120, RAISED 1.7 %, A DELIBERATELY SMALL MOVE
    #    BETWEEN TWO OPPOSING FACTS.
    #    AGAINST A RAISE: KIBIRIZI DID NOT BECOME A CLUSTER.  The zone that
    #    opened on 22 November toward Rutshuru is STILL FROZEN AT ONE CASE AND
    #    ONE DEATH seven days later; Goma is still at 1 cumulative and reported
    #    none in weeks 46-48; Kayna (3) and Alimbongo (6) likewise.  Last run
    #    raised this hazard 15.7 % on that single seeding event and the event
    #    did not propagate.
    #    FOR A RAISE: THE AXIS BEHIND IT KEEPS MOVING SOUTH.  Musienene +15,
    #    Masereka +8, Kyondo +5, Lubero +3 - the Butembo-Lubero-Kanyabayonga
    #    road, which is the route to Rutshuru - and epiforecasts puts Musienene
    #    at P(R>1) = 0.65, the second highest of any zone.  MSF has set up
    #    isolation units in Rutshuru and Kibirizi, which is a response actor
    #    treating that axis as live.
    #    THE TWO NEARLY CANCEL, so the hazard moves by less than the width of
    #    the evidence.  Rwanda also remains the best-prepared neighbour: WHO Q3
    #    readiness 94 %, four BioFire platforms and seven testing sites, the
    #    Katuna/Gatuna joint simulation of 10-12 November, and the 2024 Marburg
    #    containment record.  The Goma-Gisenyi crossing REOPENED around 2 July
    #    and no re-closure has been reported.
    #    *** THE ONE THING THAT CANNOT BE ASSESSED, AND IT IS NAMED: GOMA AND
    #    RUTSHURU ARE UNDER AFC/M23 ADMINISTRATION, and the Kibirizi case was
    #    confirmed by a laboratory in M23-held territory.  Whether case
    #    ascertainment there is comparable to government-administered zones is
    #    unknown, so "Kibirizi is still one case" is weaker evidence than the
    #    same statement would be anywhere else in Nord-Kivu.
    "Rwanda": 0.0120,

    # 5. REPUBLIC OF THE CONGO - 0.0095 -> 0.0087, CUT 8.4 %, REVERSING LAST
    #    RUN'S 8.0 % RAISE EXACTLY.  That raise rested on Tshopo restarting with
    #    +9 cases of which 8 were in Makiso-Kisangani, the provincial capital at
    #    the head of river navigation.  THIS WEEK TSHOPO TOOK 2 CASES AND
    #    MAKISO-KISANGANI TOOK ZERO (49 -> 49).  Its burial and swab pipeline
    #    also stopped: twelve death alerts on 4 December with no intervention or
    #    sampling at all, and 2 swabs on 13 alerts on 5 December.
    #    THE EVIDENCE BASE REMAINS THE THINNEST OF THE NINE.  The one new item
    #    is a technical briefing for 30 national experts opened in Brazzaville
    #    on 12 November under the Minister of Health, supported by WHO, Africa
    #    CDC and US CDC, with recent assessments flagging gaps in IPC, case
    #    management and safe burials.  The Nature Health paper classifies the
    #    Republic of the Congo LOW RISK outright, the only neighbour so
    #    classified, entering the high-risk group only under a Kinshasa- or
    #    Mbandaka-amplification scenario that has not occurred.
    #    *** A SOURCE WARNING RECORDED SO IT IS NOT REPEATED: the English
    #    Wikipedia page "2026 in the Republic of the Congo" states that
    #    confirmed Ebola cases in the Republic of the Congo passed 10,000 on
    #    27 October.  THAT IS A DRC MIX-UP, contradicted by WHO, ECDC, Africa
    #    CDC and US CDC, and it is NOT used.
    "Republic of the Congo": 0.0087,

    # 6. BURUNDI - 0.0072 -> 0.0070, trimmed 2.8 % for elapsed zero only.
    #    Its DRC-facing province is Sud-Kivu, which stands at 3 cumulative cases,
    #    took ZERO again, and is now one of the four provinces the DRC ministry
    #    declared past 42 days on 7 December.  The Nord-Kivu front at Beni is
    #    ~400-500 km away by road through Bukavu and Uvira.
    #    ONE NEW AND GENUINELY INFORMATIVE DATAPOINT: the alert at Nairobi's
    #    JKIA on 29 November was A TRAVELLER IN TRANSIT FROM KINSHASA TO
    #    BUJUMBURA who fell ill at check-in, was isolated by port health officers
    #    and TESTED NEGATIVE (announced 30 November).  That is direct evidence of
    #    a live Kinshasa-Bujumbura air corridor AND of it being screened - an
    #    importation route that is neither land-based nor unobserved.
    #    BURUNDI REMAINS THE CLEAREST INTER-SOURCE CONTRADICTION OF THE NINE:
    #    the Nature Health paper places it in the HIGH-importation quartile with
    #    among the three largest readiness gaps, while the Lancet ID model put it
    #    at 2.0 % over twelve weeks, the lowest of the four it covered.  WHO HAS
    #    NO READINESS SCORE FOR BURUNDI AT ALL - the only such gap.  Preparedness
    #    is funded (~US$11m from Africa CDC, GBP 800,000 from the UK for
    #    July 2026 - March 2027) but unmeasured.
    "Burundi": 0.0070,

    # 7. TANZANIA - 0.0043 -> 0.0042, trimmed for elapsed zero only.
    #    Lake Tanganyika frontier, no land crossing; the DRC provinces facing it
    #    (Tanganyika, Haut-Katanga) are NOT among the eight affected, and the
    #    nearest affected zone, Miti-Murhesa in Sud-Kivu, is dormant and ~250 km
    #    north of Kalemie by lake.
    #    Preparedness is among the strongest of the non-Uganda neighbours:
    #    Songwe Region readiness rose 76 % -> 86 % after a June assessment;
    #    functional PHEOC, rapid-response teams and designated isolation
    #    facilities in every district; at the Tunduma one-stop border post 3,497
    #    travellers from DRC have been screened since May with ONE alert.  WHO
    #    readiness 53 %.  Remaining gaps: community surveillance, screening
    #    practice, supplies.
    "Tanzania": 0.0042,

    # 8. ZAMBIA - 0.0027 -> 0.0026, trimmed for elapsed zero only.
    #    NO AFFECTED HEALTH ZONE WITHIN ~1,200-1,500 km: Haut-Katanga, Lualaba
    #    and Tanganyika are unaffected.  Its exposure is the Kasumbalesa/Sakania
    #    copper corridor.  WHO readiness 70 %, second highest of the nine.  Two
    #    suspected cases were investigated in late May 2026, both negative - with
    #    South Sudan the only neighbour besides CAR with a published alert
    #    outcome.  The Nature Health paper ranks Zambia THIRD on static
    #    importation risk, which is driven by aggregate connectivity to DRC as a
    #    whole rather than to the affected provinces; this file weights the
    #    geography, and says so.
    "Zambia": 0.0026,

    # 9. ANGOLA - 0.0021, HELD EXACTLY, FOR THE THIRD RUN RUNNING.
    #    A 2,511 km border with DRC but none of it adjoining an affected
    #    province; the nearest affected zone is >1,800 km away and Kinshasa is
    #    not among the eight affected provinces.  WHO readiness 64 %.
    #    NO ANGOLA-SPECIFIC UPDATE OF ANY KIND EXISTS AFTER JUNE 2026 - searched
    #    again for this run and confirmed.  The hazard is held at its floor
    #    BECAUSE THE ABSENCE IS OF INFORMATION, NOT OF RISK: it is not trimmed
    #    for elapsed zero, because a zero you cannot observe is not evidence.
    "Angola": 0.0021,
}

LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones best able to hold it.
    #
    # *** EVERY VALUE FALLS BY EXACTLY 0.02, AND THE CUT IS UNIFORM BECAUSE THE
    # EVIDENCE IS AGGREGATE, NOT PER-COUNTRY.  Two dated facts drive it:
    #   (a) WHO AFRO Sitrep 29: 34 of 47 countries completed the Q4 readiness
    #       assessment and THE AVERAGE SCORE ACROSS MEMBER STATES ROSE TO 64 %
    #       FROM 55 % IN Q2 AND Q3.  A nine-point measured improvement.
    #   (b) NIGERIA WAS DECLARED EBOLA-FREE ON 7 DECEMBER after 62 contacts and
    #       zero secondary cases, and Kenya's chain closed at nine with its
    #       declaration due 23 December.  BOTH IMPORTATIONS INTO BDBV-NAIVE
    #       COUNTRIES WERE CONTAINED.  The previous run declined to cut on the
    #       countdowns alone, correctly, because a clock running is not a new
    #       fact; A COMPLETED DECLARATION IS ONE.
    # THE RANKING ITSELF DOES NOT MOVE, because nothing published this week
    # differentiates between the nine: WHO's own risk table puts all nine in one
    # "high" bucket and its priority recategorisation is unpublished.  The order
    # follows the Nature Health paper's readiness-gap findings, cross-checked
    # against WHO's Q3 scores.
    # COUNTER-EVIDENCE CARRIED RATHER THAN NETTED: the Uganda-Rwanda joint
    # simulation of 10-12 November FOUND REAL GAPS - officials lacked direct
    # contact details for their counterparts across the border, and evacuation,
    # sample collection and sample preservation all remain problems.  Those two
    # are already the lowest in the table and are not cut by more than the rest.
    "Central African Republic": 0.63,   # WHO readiness 38 %, lowest scored
    "South Sudan": 0.58,                # detects but cannot yet contain safely
    "Burundi": 0.56,                    # low EPR, lab and HR gaps, no WHO score
    "Republic of the Congo": 0.53,      # WHO readiness 50 %, thinnest evidence
    "Angola": 0.45,                     # WHO readiness 64 %, intermediate
    "Uganda": 0.37,                     # 21-day quarantine, closed border, 20-case record
    "Rwanda": 0.35,                     # WHO readiness 94 %, Marburg 2024 record
    "Zambia": 0.33,                     # WHO readiness 70 %, strong capacity
    "Tanzania": 0.33,                   # strong capacity, screened lake port
}
# DRIVERS THAT COULD NOT BE ASSESSED FOR THIS DELIVERABLE, named because the
# spec asks for them:
#   * NO PER-COUNTRY NUMERIC IMPORTATION PROBABILITY EXISTS in any current
#     source.  The Nature Health paper publishes rank order and aggregate
#     shares; the Lancet ID per-country probabilities are a year-old
#     recalibration and its page returned 403.
#   * The post-November WHO/Africa CDC priority recategorisation is announced
#     but unpublished, and the 24 November continental plan was not retrievable.
#   * CURRENT BORDER STATUS FOR RWANDA AND BURUNDI: no source after early
#     July 2026 says whether crossings are open, restricted or re-closed
#     following the Kibirizi case.  Uganda's closure is the only one confirmed
#     current, and even there the last confirmation is 13 November.
#   * NO PER-NEIGHBOUR SCREENING OR ALERT COUNTS for November-December 2026.
#     IOM's multi-country situation reports 28 and 29 give only aggregates
#     (~3.83 million traveller screenings in the week to 29 November across 279
#     points of entry, >87 million cumulative) and both ReliefWeb pages returned
#     403 to direct fetch, so even those are index summaries.
#   * NET CROSS-BORDER DISPLACEMENT into Rwanda, Burundi, South Sudan, CAR or
#     the Republic of the Congo during the 114,000-person displacement of early
#     December is unknown; only Uganda's refugee STOCK (670,240 DRC refugees at
#     31 August) is published.
#   * SURVEILLANCE QUALITY INSIDE M23-ADMINISTERED TERRITORY (Goma, Rutshuru,
#     Kibirizi) - see the Rwanda note above.
#   * NO NATIONAL EPIDEMIC-INTELLIGENCE BULLETIN from Rwanda, Burundi, Tanzania,
#     Zambia or Angola for November-December 2026 could be found at all; those
#     five rest on mid-2026 reporting plus the modelling study.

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
    "cases":  (0.385, 0.232, 0.636),
    "deaths": (0.515, 0.330, 0.780),
}
#   CASES: MEDIAN 0.390 -> 0.385, band 0.235-0.640 -> 0.232-0.636.  A SMALL CUT,
#     AND THE SMALLNESS IS THE POINT: the week's primary evidence pulls both
#     ways and the model-based estimates have not moved.
#     *** THE MODEL-BASED PICTURE IS NOW THREE-CORNERED, NOT TWO.  epiforecasts'
#         4 December build publishes TWO different ascertainment quantities and
#         they do not agree with each other:
#           `p_drc_national` (the confirmed-pipeline reporting fraction,
#             province detection probabilities weighted by onsets):
#             MEDIAN 0.553, 30 % CrI 0.509-0.615, 90 % CrI 0.374-0.830
#           onset-curve "median modelled ascertainment":
#             30 % CrI 0.367-0.434, 90 % CrI 0.272-0.559, i.e. median ~0.40
#         The US CDC CFA technical brief (18 November, UPDATED 24 NOVEMBER, NO
#         DECEMBER SUCCESSOR - re-checked for this run) calibrates detection to
#         20-60 % and puts 76 % OF ACCEPTED TRAJECTORIES BETWEEN 20 % AND 40 %,
#         with 20-30 % the modal band (1,280 of 2,500 accepted simulations).
#         THIS RUN'S 0.385 SITS ALMOST EXACTLY ON epiforecasts' OWN ONSET-CURVE
#         FIGURE AND INSIDE CFA'S MODAL RANGE, and well below `p_drc_national`.
#         THE BAND IS WIDE PRECISELY BECAUSE THE TWO epiforecasts QUANTITIES
#         DIFFER BY A THIRD FROM EACH OTHER and from CFA by nearly a factor of
#         two, and it is not narrowed.
#         https://www.cdc.gov/cfa-modeling-and-forecasting/technical-briefs/ebola-trajectory-drc2026.html
#         https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national
#     AGAINST a higher rate, from this week's primary data:
#       * MORE OF THE EPIDEMIC IS BEING FOUND AT DEATH.  172 of the week's 440
#         new confirmed cases were COMMUNITY DEATHS found by post-mortem swab -
#         39.1 % - against 32.4 % the week before.  A surveillance system that
#         meets two-fifths of its cases as corpses is not finding survivors.
#         In Beni the ratio is starker still: 123 cases and 101 deaths.
#       * WHO's Rapid Risk Assessment v5 (25 November, data to 8 November), the
#         strongest triangulation material this deliverable has had:
#           - "AROUND 64 % OF REPORTED DEATHS OCCURRED BEFORE EBOLA WAS
#             DETECTED, either in the community or in non-BVD health facilities."
#           - "AN AVERAGE OF ONLY 15 CONTACTS ARE REPORTED FOR EACH CONFIRMED
#             CASE ... AGAINST AN ESTIMATED 30-60 ACTUAL CONTACTS PER CASE
#             (25-50 % CONTACT LISTING SUCCESS)."
#           - "The proportion of new confirmed cases who are identified among
#             known and followed contacts remains low, RANGING FROM 8 % TO 16 %
#             IN THE LAST SIX EPIDEMIOLOGICAL WEEKS" - i.e. more than four in
#             five infections are found outside the contact system entirely.
#           - "Community deaths >60 % of all reported confirmed deaths;
#             POSITIVITY AMONG TESTED COMMUNITY DEATHS 20-30 %."
#       * THE CONSTRAINT IS NOT LABORATORY CAPACITY.  The WHO/Africa CDC
#         Continental Plan (24 November) reports capacity EXCEEDING 5,000 TESTS
#         A DAY across 30 laboratories against 419-631 samples a day actually
#         analysed.  When a system has ten times the testing capacity it uses,
#         the missing cases are missing because nobody brought them, not because
#         nobody could test them.
#       * 114,000 PEOPLE NEWLY DISPLACED and more than 1,000 high-risk contacts
#         scattered in early December (UN News, 6 December).
#     FOR a higher rate, and it is why the cut is 0.005 and not 0.050:
#       * CONTACT FOLLOW-UP IMPROVED for the first time in three weeks, 78.81 %
#         -> 80.94 % weekly mean, with no day below 77.8 %; WHO DON632 records
#         81 % over 21 days against a 95 % target.
#       * Report completeness 96.8 % in Ituri and 100 % in Tshopo on the anchor
#         day; PoE screening at 96-99 % on 157,652 and 103,250 travellers.
#       * Positivity FELL on slightly MORE samples - the signature of a net that
#         is at least keeping pace rather than falling behind.
#       * 75 confirmed cases have been detected at Ituri points of entry over
#         the outbreak and 11 in Nord-Kivu (AFRO Sitrep 29).
#     SIGNALS THAT COULD NOT BE ASSESSED: no serosurvey or seroprevalence study
#     exists for this outbreak; no capture-recapture study exists; Africa CDC's
#     own 30-40 % detection estimate dates from 20 August and has not been
#     refreshed; no laboratory turnaround time is published anywhere; and the
#     CFA brief's calibration window ENDS 6 SEPTEMBER, so it cannot see any of
#     the last thirteen weeks.
#
#   DEATHS: MEDIAN CUT 0.545 -> 0.515, band 0.345-0.805 -> 0.330-0.780.
#     THIS IS THE THIRD CONSECUTIVE CUT AND IT IS MADE FOR ONE EMPIRICAL REASON
#     AND ONE COHERENCE REASON, as before.
#     THE EMPIRICAL ONE:
#       * THE DEATH PIPELINE IS QUEUEING, NOT CLEARING.  Nord-Kivu on the anchor
#         day: 86 alerts carried over from the previous day, 88 received, 80
#         burials performed, AND 87 DEFERRED TO THE NEXT DAY.  The queue is a
#         full day's volume and it is not shrinking.
#       * TSHOPO'S PIPELINE STOPPED ENTIRELY ON 4 DECEMBER: twelve death alerts,
#         "aucune intervention ni prelevement n'a pu etre realise", all deferred,
#         for want of trained mortuary staff, incinerators and team motivation -
#         and only 2 swabs on 13 alerts the next day.
#       * ITURI'S SWAB FAILURES RAN 11-23 % ALL WEEK and its burial completion
#         62-86 %.
#       * A RESPONSE TEAM WAS REFUSED ACCESS TO A MILITARY CAMP at the Aero
#         Matari point of control (Isiro, Haut-Uele) to recover a body.
#       * SAFE BURIALS ARE DISRUPTED BY THE FIGHTING (WHO, 6 December), and a
#         burial in Beni required an armed escort (N-0205).
#       * THE 493 UNALLOCATED ITURI DEATHS ARE NOW FROZEN FOR THIRTY DAYS.
#       * The Continental Plan's own figure: 18,078 safe and dignified burials,
#         "approximately 88 % of 20,458 suspected and confirmed deaths" - i.e.
#         ONE DEATH IN EIGHT IN THE KNOWN DENOMINATOR NEVER GOT A SAFE BURIAL,
#         and an unsafe burial is usually an unswabbed one.
#     AGAINST THE CUT, and it is real: the COMMUNITY-DEATH SHARE FELL from
#     65.4 % to 62.3 % on INSP's own daily split (AFRO Sitrep 29 independently
#     has 63 % in week 48 against 66 % in week 47), and a death inside a
#     treatment centre is confirmed with near certainty.  Nord-Kivu's own
#     anchor-day burial performance - 80 of 88 with 2 swab failures - is good.
#     THE COHERENCE ONE IS THE RUNNING CONSTRAINT OF THIS DELIVERABLE.  With
#     medians (r_c, r_d) the implied true case-fatality ratio is
#         (D/r_d) / (C/r_c) = reported CFR x (r_c / r_d),
#     so the deaths/cases reporting-rate RATIO is exactly the factor by which
#     this run says the true CFR is below the reported 0.4963.  THE SEQUENCE OF
#     THAT RATIO ACROSS RUNS IS 1.671 -> 1.646 -> 1.570 -> 1.488 -> 1.444 ->
#     1.397 -> 1.338, A SEVENTH CONSECUTIVE NARROWING, and the implied true CFR
#     rises from 0.352 to 0.371.
#     *** AND THE TARGET MOVED CLOSER TOO, WHICH IS NEW.  epiforecasts' 4
#     December build publishes a DELAY-CORRECTED CONFIRMED CFR OF 48.3 %
#     (90 % CrI 45.2-51.4 %) beside its structural infection-based CFR of 0.5122
#     (90 % 0.4065-0.6223).  The structural figure's 90 % LOWER BOUND IS NOW
#     0.4065, against 0.400 a week ago, so THE GAP FROM THIS RUN'S IMPLIED 0.371
#     TO THE STRUCTURAL LOWER BOUND NARROWS FROM 0.048 TO 0.036 BUT IS STILL NOT
#     CLOSED.  IT REMAINS THE LARGEST DISCLOSED WEAKNESS OF THIS DELIVERABLE,
#     and this run states plainly what would close it: either case reporting is
#     higher than 0.385, or death reporting is lower than 0.515, or the
#     structural CFR is at the bottom of its interval.
#     *** A SECOND, HARDER PROBLEM IS DISCLOSED RATHER THAN SOLVED.
#     epiforecasts' own numbers do not compose consistently either.  Its
#     cumulative infections (90 % 18,602-38,353, median ~26,490) against 12,668
#     confirmed cases imply a case reporting fraction near 0.48; against 6,289
#     confirmed deaths and a structural CFR of 0.512 they imply a DEATH
#     reporting fraction near 0.46 - i.e. THE MODEL'S OWN QUANTITIES IMPLY
#     DEATHS AND CASES ARE REPORTED AT ALMOST THE SAME RATE, while its
#     `death_ascertainment` parameter (30 % CrI 0.877-0.912) and
#     `death_confirmation` (0.368-0.462) compose to something near 0.40.
#     THREE READINGS OF ONE MODEL SPAN 0.40 TO 0.55 ON DEATHS.  This run's
#     0.515 sits inside that span and the lo90 of 0.330 is pulled down to carry
#     the lowest reading.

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
# days ending 5 December THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED -
# never-reported cases are not in the denominator, so this deliverable is pure
# delay.
#
# *** THREE INDEPENDENT MEASUREMENTS EXIST THIS WEEK, WHERE PREVIOUS RUNS HAD
#     TWO, AND FOR THE FIRST TIME THEY AGREE.
#
# (1) THE HUB VINTAGE LADDER, REFRESHED.  `target-data/time-series.csv` in
#     `InsightNet-US/BDBV-Modeling-Hub` is versioned by `as_of`; A TENTH VINTAGE
#     (`as_of 2026-12-06`) NOW EXISTS, and unlike last week's reconstruction it
#     is the primary target file itself.  DRC national confirmed cases BY
#     SYMPTOM-ONSET WEEK as each vintage recorded them:
#
#       onset week  11-01  11-08  11-15  11-22  11-29  12-06
#       2026-10-17    409    420    427    429    432    438
#       2026-10-24    381    482    496    528    539    540
#       2026-10-31    150    349    411    468    484    488
#       2026-11-07     --     68    279    418    445    458
#       2026-11-14     --     --     90    361    467    482
#       2026-11-21     --     --     --    127    407    485
#       2026-11-28     --     --     --     --    149    362
#       2026-12-05     --     --     --     --     --    117
#
#     THE WEEK'S REVISIONS ARE LARGE: +213 into onset week 11-28 (x2.43), +78
#     into 11-21 (x1.19), +15 into 11-14.  The vintage total grew 12,414 ->
#     12,917, of which ONLY 117 IS THE NEW WEEK: 386 OF 503, OR 77 %, WAS
#     BACKFILL INTO EARLIER ONSET WEEKS.
#     SHARE OF THE LATEST-VERSION TOTAL VISIBLE k WEEKS AFTER THE WEEK ENDS,
#     on the four weeks with at least three later versions:
#       wk+0  0.307, 0.148, 0.187, 0.262        mean 0.2261
#       wk+1  0.715, 0.609, 0.749, 0.839        mean 0.7281
#       wk+2  0.842, 0.913, 0.969, 1.000        mean 0.9309
#       wk+3  0.959, 0.971, 1.000               mean 0.9769
#       wk+4  0.992, 1.000                      mean 0.9959
#     THESE ARE BIASED UPWARD because the denominator is the current version,
#     which is itself still growing.  THE DEFLATION IS NOW MEASURED RATHER THAN
#     ASSUMED: the four mature weeks grew by 1.39 %, 0.19 %, 0.83 % and 2.92 %
#     between the two newest vintages, a mean of 1.33 % PER EXTRA VINTAGE, and a
#     week sitting at wk+1 has about three more vintages of growth ahead of it,
#     so 1.0133^3 = 1.040.  THE DEFLATION IS 1.04, UP FROM THE 1.03 THE PREVIOUS
#     TWO RUNS APPLIED FLAT, giving
#       0.2174, 0.7001, 0.8951, 0.9393, 0.9576.
#
# (2) INSP's EpiDynamics PANEL, REFRESHED.  The SE47 bulletin's bracketed column
#     gives 34 observed against 184 delay-corrected cases in the seven days to
#     30 November across the five most active zones: 18.5 % OF AN ONSET WEEK
#     VISIBLE AT THE WEEK'S END, against 28.4 % a week earlier.  It exists only
#     at wk+0 and says nothing about +1 to +4.
#
# (3) *** COMPLETELY NEW, AND THE MOST USEFUL: epiforecasts' FITTED DELAY.  Its
#     4 December build publishes "share of a median onset date's eventual
#     reports arriving within 7 days" at 0.549 (30 % CrI 0.541-0.558, 90 %
#     0.515-0.585), together with the components - an onset-to-report Gamma with
#     shape 0.88-1.06 and scale 2.41-2.96 (30 % CrI), i.e. a mean of ~2.6 days,
#     PLUS a report-to-receipt mean of 4.91-5.43 days with sd 3.65-4.21.
#     CONVOLVING THE TWO COMPONENTS AT THEIR 30 % MIDPOINTS AND AVERAGING OVER A
#     UNIFORM ONSET WEEK - done numerically rather than asserted - GIVES COHORT
#     COMPLETIONS OF 0.201, 0.744, 0.952, 0.993, 0.999, and reproduces their own
#     published F(7) as 0.515 against the stated 0.549, i.e. TO WITHIN 6 %.
#     The construction is therefore validated against its own source before
#     being used.
#
# THE TARGET IS A WEIGHTED BLEND OF THE THREE: hub 0.55, epiforecasts 0.30,
# INSP 0.15 at wk+0; hub 0.55 / epiforecasts 0.30 renormalised to 0.85 for
# wk+1..wk+4, where INSP has nothing to say.
#   wk+0  0.2174 x 0.55 + 0.2008 x 0.30 + 0.1848 x 0.15 = 0.208
#   wk+1  (0.7001 x 0.55 + 0.7442 x 0.30) / 0.85        = 0.716
#   wk+2  (0.8951 x 0.55 + 0.9520 x 0.30) / 0.85        = 0.915
#   wk+3  (0.9393 x 0.55 + 0.9926 x 0.30) / 0.85        = 0.958
#   wk+4  (0.9576 x 0.55 + 0.9988 x 0.30) / 0.85        = 0.972
# THE HUB CARRIES THE LARGEST WEIGHT because version-differencing MEASURES the
# quantity directly over six onset weeks and ten vintages; epiforecasts is a
# fitted parametric delay, which is smoother but is an inference; EpiDynamics is
# a model correction over five zones at one date, and nowcast corrections are
# typically conservative at the most recent point.
# *** WHAT THIS CHANGES FROM LAST RUN, stated because it is a real revision:
#     last run's target was 0.215, 0.650, 0.880, 0.925, 0.955.  THE NEW ONE IS
#     THE SAME AT wk+0 AND MATERIALLY FASTER FROM wk+1 ONWARD.  Two things did
#     it and both are observations, not choices: the hub's new vintage put
#     +213 into one onset week in a single week, lifting the measured wk+1 share
#     from 0.665 to 0.728; and epiforecasts' fitted delay, which did not exist
#     as an input before, is faster still.  THIS RUN THEREFORE SAYS BACKFILL IS
#     FASTER THAN LAST RUN SAID - which is also what the SitReps show, with
#     Nord-Kivu's burial queue turning over a full day's volume daily.
#
# *** THE DEATH PROFILE HAS A DIRECT ANCHOR AGAIN, AFTER ONE RUN WITHOUT ONE.
#     SE46 did not carry INSP's line-list completeness slide; SE47 DOES:
#     "Liste lineaire (saisie recente incomplete) - deces confirmes : 183 vs 226
#     (-19 %) ; deces communautaires : 135 vs 197 (-31 %)", comparing the 21 days
#     09/11-29/11 observed at 29/11 against 19/10-08/11 observed 21-42 days
#     later.  THAT RATIO IS 183/226 = 0.810, against 0.5934 (SE42), 0.6554
#     (SE43) and 0.6665 (SE45).  The two windows carry almost the same
#     report-date death totals (~759 against ~762 on this file's own weekly
#     series), so the comparison is close to like-for-like.
#     DEATH COMPLETENESS HAS THEREFORE IMPROVED SHARPLY, and the deaths/cases
#     completion ratios are set FASTER than last run's accordingly:
#       0.890, 0.930, 0.970, 0.985, 0.993   (last run: 0.870, 0.905, 0.960,
#                                            0.982, 0.991)
#     giving a death target of 0.185, 0.666, 0.888, 0.943, 0.965.
#     THE OTHER TWO SUPPORTS FOR THE FASTER DEATH PROFILE: the community-death
#     share fell 65.4 % -> 62.3 %, and Nord-Kivu's burial queue - 87 deferred
#     against 88 received - turns over in about one day rather than accumulating
#     indefinitely.
#     THE COUNTER-EVIDENCE, carried in the wider spread rather than the centre:
#     Tshopo did zero swabs on 4 December, Ituri's failures ran to 23 %, and the
#     SE47 ratio is a comparison of two incomplete windows, not a completeness
#     measurement against a settled total.
DELAY = {
    "cases":  {"mean": 7.7, "mean_log_sd": 0.14, "cv": 0.64, "cv_log_sd": 0.10,
               "tail_w": 0.060, "tail_w_sd": 0.030, "tail_mean": 40.0},
    "deaths": {"mean": 8.3, "mean_log_sd": 0.15, "cv": 0.64, "cv_log_sd": 0.12,
               "tail_w": 0.095, "tail_w_sd": 0.035, "tail_mean": 30.0},
}
#   THE FOUR CENTRAL PARAMETERS PER METRIC WERE FITTED TO THE FIVE TARGET
#   NUMBERS ABOVE BY GRID SEARCH, NOT CHOSEN: over mean 5.0-13.0 in steps of
#   0.1, cv 0.50-1.20 in steps of 0.02, tail weight 0.000-0.200 in steps of
#   0.005 and tail mean in {25,30,40,50,60,70,85,100,125,150}.
#     cases  mean 7.7 d, cv 0.64, tail weight 0.060, tail mean 40 d
#            (sum of squared error 0.000008; fitted profile 0.207, 0.716, 0.913,
#             0.959, 0.971 against the target 0.208, 0.716, 0.915, 0.958, 0.972)
#     deaths mean 8.3 d, cv 0.64, tail weight 0.095, tail mean 30 d
#            (SSE 0.000024; fitted 0.185, 0.668, 0.884, 0.946, 0.965)
#   CASES 8.5 -> 7.7 DAYS, cv 0.74 -> 0.64, tail mean 70 -> 40.  THE WHOLE
#   DISTRIBUTION TIGHTENS AND SPEEDS UP, which is what a faster measured
#   backfill demands.
#   *** AND THE FITTED BODY IS VALIDATED AGAINST AN INDEPENDENT NUMBER: the
#   fitted case distribution gives F(7) = 0.506, against epiforecasts' PUBLISHED
#   0.549 for the same quantity - a 7.8 % disagreement between a profile fitted
#   to the hub's version-differences and a parameter fitted to the line list by
#   a different team on a different likelihood.  That is the closest independent
#   agreement this deliverable has achieved.
#   DEATHS 9.6 -> 8.3 days, cv 0.72 -> 0.64, tail weight 0.065 -> 0.095, tail
#   mean 70 -> 30.  THE CASE-DEATH MEAN GAP NARROWS TO 0.6 DAYS, from 1.1 last
#   run - i.e. this run says deaths are only slightly slower to arrive than
#   cases, which is what SE47's 0.810 line-list ratio and Nord-Kivu's
#   one-day burial queue look like in a delay distribution.  The death tail is
#   HEAVIER but SHORTER than the case tail: more of the death cohort arrives
#   late, but what arrives late arrives within a month rather than trailing for
#   a quarter, which is the shape a burial-and-swab backlog has.
#   `mean_log_sd`, `cv_log_sd` and `tail_w_sd` are held at the previous run's
#   values; the evidence base for the SPREAD of these parameters has not changed,
#   only the central estimate - with one exception noted: THE THREE SOURCES NOW
#   AGREE WITH EACH OTHER FAR BETTER THAN THEY DID (0.185-0.217 at wk+0 against
#   0.196-0.284 last run), which would justify NARROWING the spreads, and they
#   are deliberately NOT narrowed, because three sources agreeing once is not
#   the same as the quantity being stable.
#   RESULTING PROFILES, as main() prints them: cases F(7) 0.506, F(14) 0.857,
#   F(21) 0.947, F(28) 0.967; deaths F(7) 0.457, F(14) 0.818, F(21) 0.927,
#   F(28) 0.958.
#   SIGNALS THAT COULD NOT BE ASSESSED: no DRC line list with onset dates is
#   published by INSP itself, so the hub's version-differencing, EpiDynamics'
#   correction and epiforecasts' fit are the only three views of the delay, and
#   all three ultimately rest on the SAME underlying INSP data - they are not
#   independent samples of the world, only independent estimators on one sample;
#   no current laboratory backlog or turnaround figure is published anywhere;
#   and the split between REFUSAL (permanent loss, deliverable 4) and DEFERRAL
#   (recoverable delay, here) is still made from the burial tables' own wording,
#   which does not separate refusal from failure.  ONE NEW ITEM BELONGS SQUARELY
#   HERE RATHER THAN IN DELIVERABLE 4 AND IS NOT YET IN THE PROFILE: WHO's RRA v5
#   records that probable deaths, including ones that occurred before the
#   outbreak was declared, "have been investigated and are undergoing detailed
#   Ministry of Health validation; this inclusion could increase the reported
#   CFR".  That is a known, bounded, deliberately-delayed cohort of UNKNOWN SIZE
#   AND TIMING, and because it is neither in the seven-day cohort this
#   deliverable measures nor a permanent loss, it appears in NEITHER deliverable
#   4 NOR deliverable 5 - it is carried in RATIO_MAX and in the Numbers upper
#   tail instead, and this sentence is the disclosure that it falls between the
#   two definitions.
N_SCENARIOS = 60000


def main():
    p = dict(
        anchor_week_cases=WK_CASES, anchor_week_deaths=WK_DEATHS,
        MU_DRIFT=MU_DRIFT, TAU_DRIFT=TAU_DRIFT, G_LONG=G_LONG, PHI=PHI,
        SIGMA_LEVEL=SIGMA_LEVEL, NB_SIZE_CASES=NB_SIZE_CASES,
        HOLIDAY_SHADE=HOLIDAY_SHADE, HOLIDAY_SHADE_SD=HOLIDAY_SHADE_SD,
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

    print("WEEK GRID: Sunday-Saturday (unchanged); SitReps N-0199..N-0205 all"
          " published")
    print("anchor %s: %d cases / %d deaths | anchor week new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"], WK_CASES, WK_DEATHS))
    print("  reported CFR %.4f (INSP printed 49,6 %%); anchor-week death/case"
          " ratio %.4f against a 14-week geometric mean of %.4f"
          % (ANCHOR["deaths"] / float(ANCHOR["cases"]),
             WK_DEATHS / float(WK_CASES), _ratio_geomean()))
    print("  GEOGRAPHY: Nord-Kivu %+d/%+d (%.1f %% of cases, %.1f %% of deaths),"
          " Ituri %+d/%+d, Haut-Uele %+d/%+d, Tshopo %+d/%+d"
          % (PROV_NEW["Nord-Kivu"][0], PROV_NEW["Nord-Kivu"][1],
             100.0 * PROV_NEW["Nord-Kivu"][0] / WK_CASES,
             100.0 * PROV_NEW["Nord-Kivu"][1] / WK_DEATHS,
             PROV_NEW["Ituri"][0], PROV_NEW["Ituri"][1],
             PROV_NEW["Haut-Uele"][0], PROV_NEW["Haut-Uele"][1],
             PROV_NEW["Tshopo"][0], PROV_NEW["Tshopo"][1]))
    print("    BENI alone %+d cases / %+d deaths (%.1f %% / %.1f %% of the"
          " national week, ratio %.3f)"
          % (BENI_NEW[0], BENI_NEW[1], 100.0 * BENI_NEW[0] / WK_CASES,
             100.0 * BENI_NEW[1] / WK_DEATHS, BENI_NEW[1] / float(BENI_NEW[0])))
    print("    Kasindi corridor %d cases (%.1f %%, %.1f/day against %.1f/day);"
          " Uganda-facing Ituri %d; Haut-Uele %d; Tshopo %d; CAR-facing %d;"
          " Rwanda-facing %d; Sud-Kivu %d"
          % (CORRIDOR_NEW, 100.0 * CORRIDOR_SHARE, CORRIDOR_PER_DAY,
             PREV_CORRIDOR_PER_DAY, UGANDA_FACING_NEW, SOUTH_SUDAN_FACING_NEW,
             CONGO_FACING_NEW, CAR_FACING_NEW, RWANDA_FACING_NEW,
             BURUNDI_FACING_NEW))
    print("    zones affected %d/%d - UNCHANGED on all seven days" % ZONES_AFFECTED)
    print("  SURVEILLANCE: samples %d (was %d, %+.1f %%), positivity %.4f (was"
          " %.4f), follow-up %.2f %% (was %.2f %%); post-mortem share of new"
          " cases %.3f (was %.3f)"
          % (LAB_SAMPLES_WEEK, PREV_LAB_SAMPLES,
             100.0 * (LAB_SAMPLES_WEEK / float(PREV_LAB_SAMPLES) - 1.0),
             LAB_POSITIVITY, PREV_LAB_POSITIVITY, FOLLOWUP_MEAN,
             PREV_FOLLOWUP_MEAN, POSTMORTEM_SHARE_OF_CASES,
             PREV_POSTMORTEM_SHARE))
    print("    anchor day 5 Dec: 90 cases on 443 samples = %.4f positivity"
          " (highest in the series)" % POSITIVITY_LAST_DAY)
    for m in ("cases", "deaths"):
        print("  slopes %-6s 4wk %+.5f  6wk %+.5f  8wk %+.5f  14wk %+.5f"
              "  -> G_NOW %+.4f"
              % (m, SLOPES[m][4], SLOPES[m][6], SLOPES[m][8], SLOPE_14[m],
                 G_NOW[m]))
        print("     Friday-grid check: 4wk %+.5f  6wk %+.5f  8wk %+.5f"
              "  -> mean %+.4f"
              % (FRIDAY_GRID_SLOPES[m][4], FRIDAY_GRID_SLOPES[m][6],
                 FRIDAY_GRID_SLOPES[m][8],
                 sum(FRIDAY_GRID_SLOPES[m].values()) / 3.0))
    print("  INSP EpiDynamics at 30 Nov: 3-week median Rt %.4f case-weighted"
          " (was %.4f); LAST-WEEK Rt %.4f; %d observed / %d delay-corrected ="
          " %.4f visible (was %.4f)"
          % (EPIDYN_RT_WEIGHTED, EPIDYN_PREV_WEIGHTED,
             EPIDYN_RT_LASTWK_WEIGHTED, _ed_obs, _ed_cor,
             EPIDYN_VISIBLE_SHARE, EPIDYN_PREV_VISIBLE))
    print("  PREVIOUS RUNS SCORED:")
    for run, d in PREV_SCORED.items():
        print("    %-32s cases %d->%d (%.3f)  deaths %d->%d (%.3f)"
              % (run, d["cases"][0], d["cases"][1],
                 d["cases"][1] / float(d["cases"][0]),
                 d["deaths"][0], d["deaths"][1],
                 d["deaths"][1] / float(d["deaths"][0])))
    _ln = [math.log(x) for x in CALIB_RATIOS]
    _gm = math.exp(sum(_ln) / len(_ln))
    _sd = math.sqrt(sum((x - sum(_ln) / len(_ln)) ** 2 for x in _ln)
                    / (len(_ln) - 1))
    print("    calibration over %d +1 case pairs: geometric mean %.4f, log-sd"
          " %.4f (model implied %.4f)"
          % (len(CALIB_RATIOS), _gm, _sd,
             math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2 + TAU_DRIFT ** 2)))
    print("    +1 DEATH pairs %s - all >= 1.0 and monotone upward"
          % ", ".join("%.3f" % r for r in CALIB_RATIOS_DEATHS))
    print("  LAST RUN'S CANDIDATES vs the observed 440 (w/e Sat 5 Dec):")
    for k, (v, r) in sorted(LAST_RUN_CANDIDATE_SCORES.items(),
                            key=lambda kv: abs(math.log(kv[1][1]))):
        print("    %-13s %6.1f  observed/candidate %.3f" % (k, v, r))
    print("  candidates cases: %s"
          % ", ".join("%s %.1f@%.2f" % (k, v, CAND_WEIGHTS[k])
                      for k, v in _CANDS.items()))
    print("  +1 central path %.1f  (blend %.1f, surveillance shade %.3f,"
          " MU_DRIFT %+.5f = x%.4f)"
          % (PLUS1_CENTRAL, _blend, SHADE_SURVEILLANCE, MU_DRIFT,
             math.exp(MU_DRIFT)))
    print("  HOLIDAY_SHADE %s (sd %s) - reported counts only, latent level"
          " untouched" % (HOLIDAY_SHADE, HOLIDAY_SHADE_SD))
    print("  +1 central deaths %.1f  (death blend %.1f, RATIO_0 %.4f on base"
          " %.1f; 4wk ratio of totals %.4f, anchor week %.4f, 14wk geomean"
          " %.4f)"
          % (RATIO_0 * _base1, _death_blend, RATIO_0, _base1,
             RATIO_4WK_OF_TOTALS, WK_DEATHS / float(WK_CASES),
             _ratio_geomean()))
    print("  published model: %s" % PUBLISHED_MODEL_TAG)
    print("    R_T %.4f (P(Rt>1) %.4f), CFR %.4f, GI mean %.2f d ->"
          " g_model %+.5f/wk, 1-day shift %.5f" %
          (PUBLISHED_MODEL_RT, PUBLISHED_MODEL_P_RT_GT1, PUBLISHED_MODEL_CFR,
           PUBLISHED_MODEL_GI_MEAN, _g_model, _shift1d))
    print("    its 4-week weekly paths: cases %s / deaths %s"
          % (PUBLISHED_MODEL_PATH_CASES, PUBLISHED_MODEL_PATH_DEATHS))
    print("  hub: reference_date 2026-12-12, as_of 2026-12-06, 4 designated"
          " members (12 in the closed 12-05 round), dashboard ensemble")
    print("    onset medians %s ; onset->report %.4f -> candidate %.1f"
          % (HUB_ENSEMBLE, HUB_ONSET_TO_REPORT, CAND_HUB))

    sim = M.Simulation(p, N_PATHS, SEED)
    num = M.emit_numbers(sim, f, os.path.join(OUT, "numbers",
                                              "%s_full.csv" % FORECAST_DATE))
    tp, tpc = M.emit_turning_points(
        sim, f, os.path.join(OUT, "turning_points",
                             "%s_full.csv" % FORECAST_DATE), p)
    sp, spp = M.emit_spread(sim, f, os.path.join(OUT, "spread",
                                                 "%s_full.csv" % FORECAST_DATE),
                            p, SEED + 1)
    ur = M.emit_underreporting(f, os.path.join(OUT, "underreporting",
                                               "%s_full.csv" % FORECAST_DATE), p)
    lr, lrd = M.emit_late_reporting(
        f, os.path.join(OUT, "future_underreporting",
                        "%s_full.csv" % FORECAST_DATE), p, SEED + 2, N_SCENARIOS)

    print("\nrows: numbers %d  turning_points %d  spread %d  underreporting 6"
          "  late_reporting %d" % (len(num), len(tp), len(sp), len(lr)))
    print("growth-rate persistence actually measured on this series"
          " (lag-1 autocorrelation of weekly log growth):")
    for _m, _s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES)):
        for _w, _lab in ((len(_s), "all"), (9, "last 8 steps")):
            _g = [math.log(_s[-_w:][i + 1] / _s[-_w:][i])
                  for i in range(len(_s[-_w:]) - 1)]
            _mu = sum(_g) / len(_g)
            _ac = (sum((_g[i] - _mu) * (_g[i + 1] - _mu)
                       for i in range(len(_g) - 1))
                   / sum((x - _mu) ** 2 for x in _g))
            print("  %-6s %-13s %+.4f" % (_m, _lab, _ac))
    print("  -> PHI = %.2f (mean weekly log steps %s)"
          % (PHI, " ".join("%+.4f" % (G_LONG + (MU_DRIFT - G_LONG)
                                      * PHI ** (k - 1)) for k in (1, 2, 3, 4))))
    print("\nNUMBERS, new weekly (lo90 / median / hi90):")
    for r in num:
        if r[5] == "new":
            print("  %-6s %s %s  %5s / %5s / %5s"
                  % (r[4], r[6], r[7], r[8], r[17], r[26]))
    print("NUMBERS, cumulative (median):")
    for r in num:
        if r[5] == "cumulative":
            print("  %-6s %s %s  %s" % (r[4], r[6], r[7], r[17]))
    print("\nTURNING POINTS:")
    for m in ("cases", "deaths"):
        for h in (1, 2, 3, 4):
            c = tpc[(m, h)]
            print("  %-6s +%d  cont %.2f  any %.2f  (plateau %.2f, peak %.2f,"
                  " reacc %.2f)  [raw cont %.4f]"
                  % (m, h, c["continued_trend"], c["any_substantial_change"],
                     c["plateau"], c["peak_decline"], c["reacceleration"],
                     c["raw"]["continued_trend"]))
    print("\nSPREAD, P(imported) / P(local) at +4:")
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        imp, loc = spp[nb]
        print("  %-26s %.3f / %.3f" % (nb, imp[3], loc[3]))
    print("  ANY bounds check at +4: max_i %.3f <= ANY %.3f <= min(1, sum_i)"
          " %.3f"
          % (max(round(spp[nb][0][3], 3) for nb in NEIGHBOURS),
             spp["ANY_NEIGHBOUR"][0][3],
             min(1.0, sum(round(spp[nb][0][3], 3) for nb in NEIGHBOURS))))
    print("\nUNDERREPORTING (median reporting rate): cases %.3f, deaths %.3f"
          % (REPORTING_RATE["cases"][0], REPORTING_RATE["deaths"][0]))
    _rc, _rd = REPORTING_RATE["cases"][0], REPORTING_RATE["deaths"][0]
    _cfr = ANCHOR["deaths"] / float(ANCHOR["cases"])
    print("  implied true CFR = reported %.4f x (r_c/r_d = %.4f) = %.4f"
          "  [epiforecasts structural CFR 0.5122, 90 %% 0.4065-0.6223]"
          % (_cfr, _rc / _rd, _cfr * _rc / _rd))
    print("  r_d/r_c = %.3f  (sequence across runs: 1.671 1.646 1.570 1.488"
          " 1.444 1.397 -> %.3f)" % (_rd / _rc, _rd / _rc))
    print("\nLATE REPORTING, median cumulative completion by horizon:")
    for m in ("cases", "deaths"):
        tm = lrd[m]["trunc_median"]
        print("  %-6s %s" % (m, " ".join("wk+%d %.3f" % (k, tm[k])
                                         for k in range(5))))
        _still4 = 1.0 - tm[4]
        _rr = REPORTING_RATE[m][0]
        print("         implied share of the cohort's TRUE %s reported by +4 ="
              " %.3f x %.3f = %.3f" % (m, _rr, 1.0 - _still4, _rr * (1.0 - _still4)))


def _ratio_geomean():
    rr = [d / float(c) for c, d in zip(CASES_SERIES, DEATHS_SERIES)]
    return math.exp(sum(math.log(x) for x in rr) / len(rr))


if __name__ == "__main__":
    main()
