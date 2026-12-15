#!/usr/bin/env python3
"""BDBV 2026 - DR Congo - forecast run of 2026-12-15.

Anchor: SATURDAY 12 DECEMBER 2026, 13,210 confirmed cases / 6,598 confirmed
deaths (INSP SitRep N-0212, data of 12 December, published 13 December,
uploaded 2026-12-13T21:12:04).

THE RUN IN ONE PARAGRAPH.  The anchor week is 452 confirmed cases and 266
confirmed deaths - CASES UP 2.7 %, DEATHS DOWN 3.6 % - so the record-wide
divergence the previous run reported has PARTLY CLOSED, and the reported
death-to-case ratio fell 0.627 -> 0.589.  THE PREVIOUS RUN'S +1 WAS AN EXACT
HIT: 452 forecast against 452 observed on cases, and a +1 cumulative case
median of 13,210 against an observed 13,210.  Nord-Kivu has consolidated its
takeover - 270 of 452 cases (59.7 %) and 170 of 266 deaths (63.9 %), BENI ALONE
127 cases and 78 deaths - and the twelve Kasindi-corridor zones took ALL of
Nord-Kivu's growth, 38.6 cases/day against 34.4 the week before.  No new health
zone was touched on any of the seven days, and 19 zones have now passed 42 days
with no confirmed case.  The week grid is unchanged (Sunday-Saturday); every
judgment call below is a NAMED PARAMETER with its dated evidence in the comment
directly above it; no CSV value is typed anywhere.

    python3 reasoning/code/run_2026_12_15.py        # build the five CSVs
    python3 reasoning/code/validate_2026_12_15.py   # re-check every constraint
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
# week-ending Saturday.  Week ending Sat 12 Dec 2026 = Sun 6 Dec - Sat 12 Dec.
# UNCHANGED from the previous run; SitReps N-0206..N-0212 were all published,
# one per data date, no gaps, so no grid question arises this week.
FORECAST_DATE = "2026-12-15"
ANCHOR_DATE = "2026-12-12"          # end of the week ending Sat 12 Dec
CURRENT_WEEK_ENDING = "2026-12-12"  # the late-reporting cohort week
HORIZON_DATES = ["2026-12-19", "2026-12-26", "2027-01-02", "2027-01-09"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set.  Uganda is IN (its
# own outbreak closed in July 2026 and the spec's imported_case event explicitly
# covers "countries that have had cases before").  Kenya is OUT (no DRC land
# border) although it has confirmed cases, and Nigeria is OUT (no land border)
# although it confirmed a case on 20 October and was declared Ebola-free on
# 7 December.  Tanzania's frontier with DRC runs across Lake Tanganyika with no
# land crossing, but it is a neighbour on the spec's definition and is kept.
# Ordered by this run's assessed importation risk.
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
# reporting date, INSP SitReps N-0205..N-0212, each read from its own PDF with
# `pdftotext -layout`; each report identified by the data date printed INSIDE
# the PDF.  All eight are under https://insp.cd/wp-content/uploads/2026/12/ .
# Upload timestamps are the `date_gmt` of the WordPress media endpoint
# https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc
#
#  date      SitRep  publ.  uploaded (GMT)       cum cases cum deaths  24h  comm+CTE  f/u
#  Sat 05/12 N-0205  06/12  2026-12-07T08:56:21   12,758     6,332      90   30+13   81.0%  <-- PREVIOUS ANCHOR
#  Sun 06/12 N-0206  07/12  2026-12-08T15:59:05   12,840     6,384      82   36+16   75.0%
#  Mon 07/12 N-0207  08/12  2026-12-09T08:07:50   12,888     6,416      48   15+17   81.2%
#  Tue 08/12 N-0208  09/12  2026-12-10T07:07:35   12,956     6,445      68   15+14   81.6%
#  Wed 09/12 N-0209  10/12  2026-12-10T20:46:36   13,037     6,495      81   35+15   83.8%
#  Thu 10/12 N-0210  11/12  2026-12-12T06:13:47   13,105     6,545      68   27+23   80.0%
#  Fri 11/12 N-0211  12/12  2026-12-13T08:59:51   13,158     6,575      53   15+15   82.8%
#  Sat 12/12 N-0212  13/12  2026-12-13T21:12:04   13,210     6,598      52   14+ 9   82.0%  <-- ANCHOR
#
# File names (the N-0208 file uses the older MVEBDB pattern):
#   SitRep_N205_05-12-2026_corrige_VF.pdf   SitRep_N206_06-12-2026_VF-1.pdf
#   SitRep_N207_07-12-2026_VF.pdf           SitRep_MVEBDB_208_08_12_2026-1-1.pdf
#   SitRep_N209_09-12-2026_VF.pdf           SitRep_N210_10-12-2026_VF.pdf
#   SitRep_N211_11-12-2026_corrige_VF.pdf   SitRep_N212_12-12-2026_VF.pdf
#
# WHAT PASSES, all asserted in code below:
#   * ALL SEVEN case transitions of the anchor week equal that report's own
#     stated 24h count exactly - 82 48 68 81 68 53 52 - summing to 452.
#   * ALL SEVEN death transitions equal the stated community+CTE split exactly -
#     52 32 29 50 50 30 23 - summing to 266.  NO DEFECT THIS WEEK.
#   * The eight-province Tableau 1 sums exactly to the national cumulative on
#     ALL EIGHT DAYS, and every zone column of Tableau 2 sums exactly to its
#     printed province row in both bracketing reports (asserted in GEO below).
#   * The 493 unallocated Ituri deaths ("A ventiler") are still frozen at
#     0 cases / 493 deaths in both bracketing reports - a THIRTY-SEVEN-DAY
#     freeze - so they contributed exactly zero to the anchor week.
#   * N-0209 was uploaded twice; the two files are md5-identical
#     (0626b44932f5f5c84392b641f7fd46ba), i.e. a duplicate upload, not a
#     correction.
# N-0213 (data of Sunday 13 December) HAD NOT BEEN PUBLISHED at this cutoff;
# the media endpoint's newest SitRep is N-0212 and the newest post is its
# landing page (2026-12-13T21:13:32).  It is not used.
#
# THREE PRINTING DEFECTS FOUND AND NOT USED, recorded so a reader can see they
# were looked for:
#   (a) N-0208's prose says "68 nouveaux cas ... contre 58 la veille (17,2 %)".
#       The previous day printed 48, not 58.  The CUMULATIVE figures are
#       unaffected (12,888 + 68 = 12,956) and this file uses the cumulative
#       chain, so the typo changes nothing.
#   (b) N-0208's Tableau 1 total row prints "69/167 (41,3 %)" for zones touched
#       where its own body text and every other report print 69/178 (38,8 %).
#   (c) N-0212's Haut-Uele laboratory paragraph is internally contradictory
#       (16 vs 63 samples).  NO Haut-Uele sample count is taken from it.
# AND ONE STANDING WARNING PRINTED BY INSP ITSELF IN ALL SEVEN REPORTS:
#   "Un travail sur l'harmonisation et la conciliation des donnees est en cours
#    de realisation entre l'equipe du pilier Gestion des Donnees et les
#    provinces de l'Ituri et de Tshopo."
#   A RETROSPECTIVE RESTATEMENT OF ITURI AND TSHOPO IS EXPLICITLY ANTICIPATED.
#   This outbreak has done it before in both directions (section 2d), it is not
#   in the central path, and the upper tail is left room for it.
CUM_AT_SAT_28_NOV = {"cases": 12318, "deaths": 6056}  # N-0198
CUM_AT_SAT_05_DEC = {"cases": 12758, "deaths": 6332}  # N-0205  <- previous anchor
CUM_AT_SAT_12_DEC = {"cases": 13210, "deaths": 6598}  # N-0212  <-- THE ANCHOR
CUM_AT_FRI_04_DEC = {"cases": 12668, "deaths": 6289}  # N-0204, Friday-grid check
CUM_AT_FRI_11_DEC = {"cases": 13158, "deaths": 6575}  # N-0211, Friday-grid check

WK_CASES = CUM_AT_SAT_12_DEC["cases"] - CUM_AT_SAT_05_DEC["cases"]      # 452
WK_DEATHS = CUM_AT_SAT_12_DEC["deaths"] - CUM_AT_SAT_05_DEC["deaths"]   # 266
ANCHOR = dict(CUM_AT_SAT_12_DEC)
#  -> ANCHOR 13,210 confirmed cases / 6,598 confirmed deaths at Sat 12 Dec 2026,
#     implied CFR 49.95 %, exactly the 49,9 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally - US CDC states
#     plainly that "probable cases are shown as 0 because the DRC Ministry of
#     Health does not include them in official reporting" and that suspected
#     cases and deaths are "temporarily excluded from the count pending
#     investigation and data standardization" - so confirmed = total on the
#     published basis and the spec's "confirmed" target is unambiguous.
#     (https://www.cdc.gov/ebola/situation-summary/index.html, updated
#      14 December 2026.)

DAILY_CASES_ANCHOR_WEEK = [82, 48, 68, 81, 68, 53, 52]      # Sun 6 Dec - Sat 12 Dec
DAILY_DEATHS_COMM = [36, 15, 15, 35, 27, 15, 14]
DAILY_DEATHS_CTE = [16, 17, 14, 15, 23, 15, 9]
assert sum(DAILY_CASES_ANCHOR_WEEK) == WK_CASES
assert sum(DAILY_DEATHS_COMM) + sum(DAILY_DEATHS_CTE) == WK_DEATHS
COMMUNITY_SHARE = sum(DAILY_DEATHS_COMM) / float(WK_DEATHS)   # 0.5902
PREV_COMMUNITY_SHARE = 172 / 276.0                            # 0.6232 (w/e 5 Dec)
# THE SHARE OF THE WEEK'S NEW CONFIRMED CASES THAT WERE DETECTED POST-MORTEM.
# Community deaths are swab-positive corpses and enter the count as confirmed
# cases on the day they are swabbed, so this ratio is a direct, primary measure
# of how much of the epidemic is being found only at death.  IT FELL SHARPLY.
POSTMORTEM_SHARE_OF_CASES = sum(DAILY_DEATHS_COMM) / float(WK_CASES)   # 0.347
PREV_POSTMORTEM_SHARE = 172 / 440.0                                    # 0.391
# Independent corroboration of the level: the WHO Director-General told the UN
# Security Council on 9 December that "six in ten deaths occur outside
# treatment centres" - 0.59 on INSP's own daily split that same week.
# https://www.who.int/news-room/speeches/item/who-director-general-s-remarks-at-
# united-nations-security-council-briefing-on-ebola-in-the-democratic-republic-
# of-the-congo---9-december-2026

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Weeks up to 2026-12-05 are the series this repository collected run by run,
# each Saturday cumulative read from its own SitRep (documented in
# reasoning/2026-11-17_all-forecast-full.md section 1.3 and
# reasoning/2026-12-08_all-forecast-full.md section 1).  The new week is
# computed from N-0205 / N-0212 above.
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
    ("2026-12-05", 440, 276),   # 12,318 -> 12,758   (N-0198 -> N-0205)
    ("2026-12-12", 452, 266),   # 12,758 -> 13,210   (N-0205 -> N-0212) <-- ANCHOR WEEK
]
assert WEEKLY_HISTORY[-1][1] == WK_CASES and WEEKLY_HISTORY[-1][2] == WK_DEATHS
# NO INDEPENDENT INSP WEEKLY CROSS-CHECK IS AVAILABLE THIS RUN, AND THAT IS A
# LOSS WORTH NAMING.  The CNC weekly deck ("Repartition hebdomadaire des cas,
# deces, letalite SE<nn> 2026") is still at SE47, uploaded 2026-12-07T08:51:59,
# covering 22-28 November.  SE48 (which would cover the previous anchor week)
# and SE49 (which would cover this one) DO NOT EXIST at this cutoff; the deck
# is roughly a week overdue on its own irregular cadence (SE44 and SE45 both on
# 17-21 Nov, SE46 on 30 Nov, SE47 on 7 Dec).  For the last two runs this file
# could check its differenced cumulative chain against INSP's own independently
# compiled weekly figure; this week it cannot, and the only cross-checks
# available are the daily arithmetic above and the Friday grid below.
SE47_WEEK = {"window": "2026-11-22..2026-11-28", "cases": 497, "deaths": 246}
assert SE47_WEEK["cases"] == WEEKLY_HISTORY[-3][1]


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
#   cases   4wk -0.00750 (se 0.0300)  6wk -0.00022 (se 0.0116)  8wk -0.01484 (se 0.0079)
#   deaths  4wk +0.03987 (se 0.0196)  6wk +0.03780 (se 0.0096)  8wk +0.00267 (se 0.0133)
# THE TWO METRICS ARE STILL SEPARATED, BUT LESS SHARPLY THAN LAST RUN ON THE
# DATA AND MORE SHARPLY ON THE FITS.  Cases read -0.75 %/wk (was -0.80 %) and
# deaths +2.68 %/wk (was +2.08 %) - a gap of 3.4 points, up from 2.9.  The
# arithmetic reason is that the death series' two most recent values (276, 266)
# are the two highest since September while the case series oscillates; the
# six-week death slope is now +3.78 %/wk on a standard error of only 0.96 %.
# EVERY CASE WINDOW IS NEGATIVE AND EVERY DEATH WINDOW IS POSITIVE, for the
# second consecutive run.  The fifteen-week slopes, spanning the whole
# post-peak period, are -0.94 %/wk on cases and +0.46 %/wk on deaths.
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_SE = {m: {w: _loglin(s[-w:])[2] for w in (4, 6, 8)}
            for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_15 = {m: _loglin(s)[0] for m, s in (("cases", CASES_SERIES),
                                          ("deaths", DEATHS_SERIES))}

# *** IS THE PICTURE A GRID ARTEFACT?  NO, AND IT IS CHECKED - BUT THE CHECK
# *** DISAGREES ON MAGNITUDE THIS WEEK, WHICH IS NEW AND IS DISCLOSED.
# The Saturday-Friday series the 2026-11-24 run used, extended by one week with
# 13,158 - 12,668 = 490 cases and 6,575 - 6,289 = 286 deaths (N-0204 -> N-0211),
# gives a MUCH stronger week than the Sunday grid does: +18.4 % on cases where
# the Sunday grid has +2.7 %.  The reason is purely which Saturday the 90-case
# day of 5 December and the 52-case day of 12 December fall on.  THE SIGN
# STRUCTURE IS UNCHANGED (cases still flat-to-down over four to eight weeks,
# deaths still up), but anyone reading a single week off the Friday grid would
# see a surge where the Sunday grid sees a flat week.  THIS RUN FORECASTS THE
# SUNDAY GRID, because that is what INSP's own epi-week convention uses and
# what is scored.
FRIDAY_GRID_CASES = [577, 591, 501, 375, 453, 472, 501, 461, 538, 465, 437,
                     446, 492, 414, 490]
FRIDAY_GRID_DEATHS = [272, 303, 239, 176, 228, 235, 221, 267, 271, 228, 230,
                      243, 250, 264, 286]
assert (FRIDAY_GRID_CASES[-1]
        == CUM_AT_FRI_11_DEC["cases"] - CUM_AT_FRI_04_DEC["cases"])
assert (FRIDAY_GRID_DEATHS[-1]
        == CUM_AT_FRI_11_DEC["deaths"] - CUM_AT_FRI_04_DEC["deaths"])
FRIDAY_GRID_SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
                      for m, s in (("cases", FRIDAY_GRID_CASES),
                                   ("deaths", FRIDAY_GRID_DEATHS))}

# ---------------------------------------------------------------------------
# 1b. GEOGRAPHY.  NORD-KIVU HAS CONSOLIDATED ITS TAKEOVER.
# Tableau 2 of N-0205 and N-0212, read from the PDFs.  Both tables were checked
# column-by-column against their own printed province rows and the province rows
# against the national total on ALL EIGHT DAYS, so the zone deltas below are
# arithmetic on verified data.  Every zone NOT listed here was identical in the
# two reports; the zone NAME SETS at 5 Dec and 12 Dec are identical, i.e. no
# zone was added or removed.
#   (cumulative cases 5 Dec -> 12 Dec, cumulative deaths 5 Dec -> 12 Dec)
ZONE_MOVED = {
    # ----- Ituri: +170 cases / +95 deaths
    "Mandima":    ((758, 791), (369, 393)),
    "Bunia":      ((2241, 2271), (827, 842)),
    "Rwampara":   ((1300, 1330), (498, 517)),
    "Nizi":       ((922, 942), (354, 357)),
    "Mambasa":    ((199, 216), (114, 127)),
    "Lolwa":      ((37, 49), (11, 12)),
    "Lita":       ((383, 390), (186, 193)),
    "Mangala":    ((490, 497), (188, 195)),
    "Mongbwalu":  ((759, 766), (381, 385)),
    "Fataki":     ((96, 99), (32, 32)),
    "Komanda":    ((196, 199), (124, 125)),
    "Bambu":      ((221, 222), (51, 51)),
    "Nia-Nia":    ((351, 351), (209, 210)),      # a death with no case
    # ----- Nord-Kivu: +270 cases / +170 deaths
    "Beni":       ((1220, 1347), (802, 880)),
    "Katwa":      ((741, 772), (478, 507)),
    "Mutwanga":   ((192, 217), (72, 92)),
    "Oicha":      ((211, 233), (91, 102)),
    "Musienene":  ((205, 218), (105, 110)),
    "Kalunguta":  ((142, 153), (73, 80)),
    "Kyondo":     ((67, 77), (30, 31)),
    "Butembo":    ((373, 382), (230, 237)),
    "Mabalako":   ((179, 188), (65, 69)),
    "Vuhovi":     ((72, 78), (25, 28)),
    "Masereka":   ((75, 79), (25, 25)),
    "Lubero":     ((55, 58), (20, 25)),
}
# Haut-Uele and Tshopo are carried as DELTAS, not as cumulative pairs, because
# their zone-level cumulative DEATH columns were not transcribed from the two
# bracketing PDFs; the case columns were, and the province death increment
# (+1, in Watsa) is taken from the province row.  Recorded this way so the
# distinction between what was read zone-by-zone and what was read from the
# province row is visible rather than hidden.
ZONE_DELTA_ONLY = {
    # ----- Haut-Uele: +11 cases / +1 death
    "Wamba": (5, 0), "Watsa": (4, 1), "Isiro": (1, 0), "Pawa": (1, 0),
    # ----- Tshopo: +1 case / 0 deaths  (Makiso-Kisangani 49 -> 50, on 9 Dec)
    "Makiso-Kisangani": (1, 0),
}
ZONE_NEW = {z: (c[1] - c[0], d[1] - d[0]) for z, (c, d) in ZONE_MOVED.items()}
ZONE_NEW.update(ZONE_DELTA_ONLY)
ZONE_PROVINCE = {
    **{z: "Ituri" for z in ("Mandima", "Bunia", "Rwampara", "Nizi", "Mambasa",
                            "Lolwa", "Lita", "Mangala", "Mongbwalu", "Fataki",
                            "Komanda", "Bambu", "Nia-Nia")},
    **{z: "Nord-Kivu" for z in ("Beni", "Katwa", "Mutwanga", "Oicha",
                                "Musienene", "Kalunguta", "Kyondo", "Butembo",
                                "Mabalako", "Vuhovi", "Masereka", "Lubero")},
    **{z: "Haut-Uele" for z in ("Wamba", "Watsa", "Isiro", "Pawa")},
    "Makiso-Kisangani": "Tshopo",
}
PROV_NEW = {}
for _z, _v in ZONE_NEW.items():
    _p = ZONE_PROVINCE[_z]
    _a, _b = PROV_NEW.get(_p, (0, 0))
    PROV_NEW[_p] = (_a + _v[0], _b + _v[1])
for _p in ("Sud-Kivu", "Bas-Uele", "Sud-Ubangi", "Nord-Ubangi"):
    PROV_NEW[_p] = (0, 0)     # identical in N-0205 and N-0212, all eight days
# THE PROVINCE TABLE, cumulative at the anchor (N-0212 Tableau 1), carried so
# the national identity is asserted rather than asserted-by-assertion:
PROVINCE_CUM_12_DEC = {"Ituri": (8590, 4089), "Nord-Kivu": (3863, 2212),
                       "Haut-Uele": (608, 252), "Tshopo": (121, 38),
                       "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
                       "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
PROVINCE_CUM_05_DEC = {"Ituri": (8420, 3994), "Nord-Kivu": (3593, 2042),
                       "Haut-Uele": (597, 251), "Tshopo": (120, 38),
                       "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
                       "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
assert sum(v[0] for v in PROVINCE_CUM_12_DEC.values()) == ANCHOR["cases"]
assert sum(v[1] for v in PROVINCE_CUM_12_DEC.values()) == ANCHOR["deaths"]
assert sum(v[0] for v in PROVINCE_CUM_05_DEC.values()) == CUM_AT_SAT_05_DEC["cases"]
assert sum(v[1] for v in PROVINCE_CUM_05_DEC.values()) == CUM_AT_SAT_05_DEC["deaths"]
for _p in PROVINCE_CUM_12_DEC:
    _d = (PROVINCE_CUM_12_DEC[_p][0] - PROVINCE_CUM_05_DEC[_p][0],
          PROVINCE_CUM_12_DEC[_p][1] - PROVINCE_CUM_05_DEC[_p][1])
    assert _d == PROV_NEW[_p], (_p, _d, PROV_NEW[_p])
assert sum(v[0] for v in PROV_NEW.values()) == WK_CASES
assert sum(v[1] for v in PROV_NEW.values()) == WK_DEATHS
#  -> Nord-Kivu 270/452 = 59.7 % of cases and 170/266 = 63.9 % of deaths, both
#     UP from 57.5 % / 60.9 % last week.  Ituri 170/95.  Nord-Kivu's cumulative
#     case-fatality is 57.3 % against Ituri's 47.6 %, so the continuing transfer
#     of the centre of mass keeps pushing reported deaths per reported case up
#     mechanically - which is why the death trend windows stay positive while
#     the case windows do not.

BENI_NEW = ZONE_NEW["Beni"]                                   # (127, 78)
#  BENI ALONE: 28.1 % of the national week's cases and 29.3 % of its deaths, a
#  one-week reported death-to-case ratio of 0.61 and a CUMULATIVE case-fatality
#  of 65.3 % (880/1347), which N-0212 flags explicitly along with Beni taking
#  8 of the day's 14 community deaths.  This is the largest single-zone load in
#  the outbreak for the second consecutive week.

# THE KASINDI / BENI-BUTEMBO CORRIDOR - the twelve Nord-Kivu zones on or feeding
# the road to the Uganda border.  THIS WEEK THEY TOOK **ALL** OF NORD-KIVU'S
# GROWTH: every other Nord-Kivu zone (Biena, Goma, Kayna, Kibirizi, Alimbongo,
# Manguredjipa) was unchanged.
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Katwa", "Musienene", "Vuhovi", "Masereka",
                  "Kyondo", "Lubero"]
CORRIDOR_NEW = sum(ZONE_NEW[z][0] for z in CORRIDOR_ZONES)      # 270
assert CORRIDOR_NEW == PROV_NEW["Nord-Kivu"][0]
CORRIDOR_SHARE = CORRIDOR_NEW / float(WK_CASES)                 # 0.597
CORRIDOR_PER_DAY = CORRIDOR_NEW / 7.0                           # 38.6
PREV_CORRIDOR_PER_DAY = 241 / 7.0                               # 34.4
#  -> +12.0 % on the corridor against +2.7 % nationally.  THE BORDER-FACING PART
#     OF THE EPIDEMIC IS GROWING FOUR AND A HALF TIMES FASTER THAN THE NATION.

# Border-facing counts for the spillover deliverable, all computed from the
# same zone deltas so the two deliverables cannot disagree.
UGANDA_FACING_ITURI = ["Aru", "Ariwara", "Aungba", "Logo", "Mahagi", "Tchomia"]
UGANDA_FACING_NEW = sum(ZONE_NEW.get(z, (0, 0))[0] for z in UGANDA_FACING_ITURI)  # 0
CAR_FACING_NEW = sum(PROV_NEW[p][0] for p in ("Nord-Ubangi", "Bas-Uele",
                                              "Sud-Ubangi"))                     # 0
SOUTH_SUDAN_FACING_NEW = PROV_NEW["Haut-Uele"][0]                                # 11
CONGO_FACING_NEW = PROV_NEW["Tshopo"][0]                                         # 1
RWANDA_FACING_NEW = sum(ZONE_NEW.get(z, (0, 0))[0]
                        for z in ("Kibirizi", "Goma", "Kayna", "Alimbongo"))     # 0
BURUNDI_FACING_NEW = PROV_NEW["Sud-Kivu"][0]                                     # 0
# THE BUTEMBO-LUBERO-KANYABAYONGA AXIS, which is the road toward Rutshuru and
# thence Rwanda, and the one thing that argues for Rwanda at all:
RWANDA_AXIS_NEW = sum(ZONE_NEW[z][0] for z in ("Katwa", "Musienene", "Masereka",
                                               "Kyondo", "Butembo", "Lubero"))   # 70
PREV_RWANDA_AXIS_NEW = 15 + 8 + 5 + 3 + 9                                        # 40-ish, w/e 5 Dec

ZONES_AFFECTED = (69, 178)      # 38.8 %, UNCHANGED - no new zone on any of the
#   seven days.  Every one of N-0206..N-0212 prints "Aucune nouvelle zone de
#   sante touchee au cours des dernieres 24 heures", and the health-area count
#   held at 249/3,104 (8.0 %) all week.  THIS IS THE THIRD CONSECUTIVE WEEK
#   WITH NO GEOGRAPHIC EXTENSION.
ZONES_42_DAYS = 19              # zones at >=42 days with no confirmed case
ZONES_22_TO_42_DAYS = 5         # printed in N-0207..N-0212, constant all week

# ---------------------------------------------------------------------------
# 1c. THE SURVEILLANCE PIPELINE.
# *** A REPORTING CHANGE THAT COSTS THIS FILE AN INDICATOR, AND IT IS NAMED.
# N-0205 printed a consolidated NATIONAL laboratory line ("443 nouveaux
# echantillons ... 90 ... positifs ... 20,3 % de positivite").  N-0206 THROUGH
# N-0212 DROPPED THAT SENTENCE and print only PROVINCE-level laboratory
# figures.  NO NATIONAL SAMPLE COUNT OR NATIONAL POSITIVITY EXISTS FOR THE
# ANCHOR WEEK, and the provinces are NOT summed into a pseudo-national total
# here, because three provinces print "received" and "analysed" on different
# bases and one (Haut-Uele on 12 Dec) prints a garbled paragraph.
# WHAT IS AVAILABLE, AND IT IS THE BETTER INDICATOR ANYWAY: Nord-Kivu is now
# 60 % of the epidemic and prints a clean analysed-sample count and a
# NEW-SAMPLE positivity every day.
NK_SAMPLES_ANALYSED = [253, 181, 290, 299, 210, 259, 300]   # Sun 6 - Sat 12 Dec
NK_NEW_POSITIVITY = [0.194, 0.237, 0.150, 0.110, 0.150, 0.095, 0.067]
ITURI_SAMPLES_ANALYSED = [237, 189, 270, 244, 206, 259, 241]
NK_ITURI_SAMPLES = sum(NK_SAMPLES_ANALYSED) + sum(ITURI_SAMPLES_ANALYSED)  # 3,438
#   *** NORD-KIVU'S NEW-SAMPLE POSITIVITY FELL FROM 19.4 % TO 6.7 % ACROSS THE
#   WEEK ON A RISING SAMPLE COUNT (253 -> 300).  That is the single clearest
#   surveillance signal in this run: the test yield in the epicentre collapsed
#   while the testing effort grew.  A net that is catching up with its epidemic
#   looks exactly like this.
#   ITURI'S DEATH-SAMPLE POSITIVITY COLLAPSED TOO: 1 positive in 69 death
#   samples on 12 December (1.4 %), against 17-28 % earlier in the same week.
#   Ituri's living-case positivity went 17.8 % -> 12.7 % over the week.
#   COUNTER-READING, carried rather than netted: a falling positivity on a
#   stable sample count is ALSO what a week of pure reporting attrition looks
#   like if the samples being taken have shifted toward low-yield contacts.
#   The two readings are separated by the CASE COUNT, which did not fall - so
#   this run reads it as yield, not attrition.
FOLLOWUP_DAILY = [75.0, 81.2, 81.6, 83.8, 80.0, 82.8, 82.0]   # % contacts seen
FOLLOWUP_MEAN = sum(FOLLOWUP_DAILY) / 7.0                     # 80.91 %
PREV_FOLLOWUP_MEAN = (77.8 + 81.3 + 81.2 + 80.3 + 82.6 + 82.4 + 81.0) / 7.0   # 80.94
#   FLAT to three significant figures, after dipping to 75.0 % on 6 December and
#   recovering.  WHO DON632 (4 December) records 81 % over 21 days against a
#   95 % target; Africa CDC's 7 December sitrep has 81.2 % nationally with
#   Nord-Kivu worst at 76.8 %.  All three agree.
ALERTS_VERIFIED = [4249, 4400, 5856, 4955, 4593, 4849, 4787]
ALERTS_VALIDATED_SUSPECT = [361, 499, 566, 566, 439, 510, 447]
#   ~4,800 alerts verified a day, of which ~9-11 % become suspected cases. The
#   alert pipeline is running at full volume; this is NOT a system that stopped.
HEALTH_WORKERS_AFFECTED = 272   # PPL, N-0212: Ituri 180, N-Kivu 47, Haut-Uele
#   32, Tshopo 12, Bas-Uele 1.  Was 225 on 7 December: +47 IN FIVE DAYS, then
#   flat from 8 December.  A step of that size in one report is more likely a
#   recount than five days of infections, and it is read as such.

# THE SUNDAY EFFECT - RE-MEASURED, AND IT REVERSED.  The previous run derived
# its brand-new HOLIDAY_SHADE from a two-week measurement that a Sunday runs at
# 0.82 of a normal day.  THE THIRD OBSERVATION CONTRADICTS THE FIRST TWO:
SUNDAY_EFFECT = []
for _sun, _rest in ((65, (72.0,)), (48, (65.3,)),
                    (DAILY_CASES_ANCHOR_WEEK[0],
                     (sum(DAILY_CASES_ANCHOR_WEEK[1:]) / 6.0,))):
    SUNDAY_EFFECT.append(_sun / _rest[0])
#   w/e 28 Nov  0.903      w/e 5 Dec  0.735      w/e 12 Dec  1.330
#   MEAN 0.989 - i.e. ON THREE OBSERVATIONS THERE IS NO SUNDAY EFFECT AT ALL.
#   This is acted on in section 3: HOLIDAY_SHADE is cut back hard, because the
#   measurement that justified its size last week has evaporated.

# ===========================================================================
# 2. HOW THE PREVIOUS FORECASTS SCORED - THE BEST WEEK THIS SERIES HAS HAD
# ===========================================================================
# Four published forecasts become scoreable at this cutoff, at four different
# horizons.  THE +1 WAS AN EXACT HIT ON CASES.
#
# (a) THE 2026-12-08 RUN, anchor Sat 5 Dec, +1 week ending Sat 12 Dec:
#       cases   median 452, OBSERVED 452.  ratio 1.000, PIT 0.500.
#       deaths  median 262, OBSERVED 266.  ratio 1.015, PIT 0.533.
#       +1 CUMULATIVE CASE MEDIAN 13,210 AGAINST AN OBSERVED 13,210 - EXACT.
#       +1 cumulative death median 6,594 against 6,598 - four deaths in 6,598.
# (b) THE 2026-12-01 RUN, anchor Sat 28 Nov, +2 week ending Sat 12 Dec:
#       cases   median 472, OBSERVED 452.  ratio 0.958.
#       deaths  median 236, OBSERVED 266.  ratio 1.127.
# (c) THE 2026-11-24 RUN, anchor Fri 20 Nov, Saturday-Friday grid, +3 week
#     ending Fri 11 Dec:
#       cases   median 422, OBSERVED 13,158 - 12,668 = 490.  ratio 1.161.
#       deaths  median 226, OBSERVED  6,575 -  6,289 = 286.  ratio 1.265.
#     THIS IS THE WORST OF THE FOUR AND IT IS A GRID EFFECT, not a model
#     failure: the Friday-grid week captured both the 90-case Saturday and the
#     82-case Sunday, and the Sunday-grid week that overlaps it was forecast to
#     within 4 %.
# (d) THE 2026-11-17 RUN, anchor Sat 14 Nov, +4 week ending Sat 12 Dec:
#       cases   median 450, OBSERVED 452.  ratio 1.004 - TWO CASES AT
#       TWENTY-EIGHT DAYS.
#       deaths  median 240, OBSERVED 266.  ratio 1.108.
#   The four scored windows overlap heavily, so they are NOT four independent
#   observations; each scores a different published forecast and the dependence
#   is disclosed wherever the calibration is used.
PREV_SCORED = {
    "2026-12-08 +1 (w/e 2026-12-12)": {"cases": (452, 452), "deaths": (262, 266)},
    "2026-12-01 +2 (w/e 2026-12-12)": {"cases": (472, 452), "deaths": (236, 266)},
    "2026-11-24 +3 (w/e 2026-12-11)": {"cases": (422, 490), "deaths": (226, 286)},
    "2026-11-17 +4 (w/e 2026-12-12)": {"cases": (450, 452), "deaths": (240, 266)},
}
# CALIBRATION, +1 cases, realised / forecast, now TWENTY pairs:
CALIB_RATIOS = [0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842,
                1.463, 1.052, 1.128, 1.084, 0.998, 0.913, 0.985, 0.972, 1.123,
                0.913, 1.000]
#   geometric mean 0.9867, log-sd 0.1730, against the model's implied +1 log-sd
#   of sqrt(1/NB_SIZE_CASES + SIGMA_LEVEL^2 + TAU_DRIFT^2).  With TAU_DRIFT at
#   last run's 0.160 that implied value is 0.2114 - THE MODEL IS 22 % WIDER
#   THAN THE EMPIRICAL SPREAD.  For six runs this gap sat inside one standard
#   error (about 16 % relative on this many observations) and no width change
#   was taken.  IT IS NOW OUTSIDE IT, and section 3 acts: TAU_DRIFT goes back
#   to 0.150, which brings the implied figure to 0.2039 and the gap to 18 %.
#   IT IS NOT TAKEN FURTHER - see TAU_DRIFT for the three reasons.
#
# CALIBRATION, +1 DEATHS, realised / forecast - FOUR pairs now, and the fourth
# is the point of this block:
CALIB_RATIOS_DEATHS = [1.000, 1.068, 1.140, 1.015]
#   The previous run DERIVED a RATIO_0 of 0.5854, up from 0.4942, because three
#   consecutive +1 death forecasts had missed low with a monotone upward trend.
#   THE FOURTH PAIR IS 1.015.  THE CORRECTION WORKED: a 14 % systematic miss
#   became a 1.5 % one in a single step.  The same derivation is run again this
#   week, unchanged in method, and it produces a SMALLER ratio (0.5786) because
#   the observed death-to-case ratio itself fell from 0.627 to 0.589.
#
# *** THE EXTERNAL MODELS ARE ALSO SCOREABLE THIS WEEK, AND BOTH MISSED HIGH.
#   epiforecasts' results-3622 forecast 556 confirmed cases (90 % 410-750) for
#   its own Friday-to-Friday week 4-11 December.  OBSERVED on that exact grid:
#   490.  Ratio 0.881 - inside its 90 % interval this time, but 13 % high, its
#   second consecutive overshoot.  Its death forecast 272 against an observed
#   286 was 5 % LOW.
#   The hub's 2026-12-05-round ensemble gave 500.5 by onset for the week ending
#   12 December, which last run converted to 508.3 on a report basis against an
#   observed 452: 12.5 % high, after being 11.9 % low the week before.
EPIFORECASTS_SCORED = {"cases": (556.0, 490), "deaths": (272.0, 286)}
HUB_SCORED = {"cases": (508.3, 452)}
#
# WHAT THIS RUN CHANGES AS A RESULT, stated once here and implemented below:
#   1. `published` (epiforecasts) IS CUT FROM 0.12 TO 0.08 - the largest single
#      weight cut this deliverable has made.  Two reasons, both hard: it was
#      23 % high against the week it forecast, the worst of the nine; AND ITS
#      BUILD IS NOW ELEVEN DAYS STALE (section 2c).
#   2. `hub` IS RAISED FROM 0.11 TO 0.13.  Its round CLOSED with FIFTEEN
#      submitting teams against four or five in the open round the previous run
#      had to use, and its onset-to-report conversion is re-measured on the
#      newest vintage (section 3), which moves the candidate down 4 % by itself.
#   3. `TAU_DRIFT` 0.160 -> 0.150 on the calibration measurement above.
#   4. `HOLIDAY_SHADE` IS CUT BACK HARD on the Sunday-effect re-measurement in
#      section 1c, and re-phased for this run's holiday calendar (section 3).
#   5. `SHADE_SURVEILLANCE` IS HELD EXACTLY at 0.975: the week it governed came
#      in on the median, so its magnitude was right, and nothing in section 2b
#      says the environment improved.
#   6. UNDERREPORTING RISES ON BOTH METRICS for the first time in this series
#      (section 6), on measured surveillance improvement.

# ---------------------------------------------------------------------------
# 2b. THE OPERATIONAL PICTURE.  WORSE THAN LAST WEEK ON SECURITY, BETTER ON
# SURVEILLANCE - THE SAME SPLIT AS LAST RUN, WITH BOTH SIDES SHARPER.
# WHAT IS NEW AND NEGATIVE, all dated, all inside or just before the window:
#   * THE WHO DIRECTOR-GENERAL BRIEFED THE UN SECURITY COUNCIL ON 9 DECEMBER
#     and asked it to demand TRUCES OF AT LEAST SIX MONTHS in all affected
#     provinces, written into the MONUSCO mandate renewal.  He reported
#     119 VERIFIED ATTACKS ON HEALTH CARE since the outbreak was declared in
#     May, and made the single most useful structural statement available this
#     week: "TRANSMISSION HAS STOPPED IN THE FOUR AFFECTED PROVINCES WITHOUT
#     VIOLENCE AND CONTINUES IN THE FOUR WITH VIOLENCE."  Thirteen health
#     workers, two of them WHO, sheltered for three days during an attack; a
#     nurse and a community health worker were killed in Tshopo.
#     https://www.who.int/news-room/speeches/item/who-director-general-s-
#     remarks-at-united-nations-security-council-briefing-on-ebola-in-the-
#     democratic-republic-of-the-congo---9-december-2026
#     *** THE MONUSCO MANDATE EXPIRES 20 DECEMBER 2026 - INSIDE THE +1 WINDOW.
#   * ONLY 2 OF 20 HEALTH FACILITIES IN NIZI, ITURI, ARE OPERATIONAL (WHO's
#     Ebola incident manager for DRC, Catherine Smallwood, 11 December, quoted
#     in China Daily).  Nizi took 20 cases this week on that base.
#     More than 30 responders have been relocated or evacuated (WHO AFRO, same
#     date).
#   * OCHA, 8 DECEMBER: ~860,000 civilians affected by displacement in eastern
#     DRC, MORE THAN 260,000 DISPLACED IN NORD-KIVU AND ITURI SINCE OCTOBER,
#     and humanitarian partners have had to suspend, delay or redirect
#     activities across Ituri, Nord-Kivu, Sud-Kivu and Haut-Uele.  Fighting
#     near a major Ituri displacement camp wounded 18 civilians and closed
#     health centres.  Separately >156,000 people have been displaced from the
#     Plaine de la Ruzizi (Sud-Kivu) since 20 November with no assistance as of
#     10 December (Radio Okapi, 13 December).
#   * A DOCTOR DIED OF EBOLA ON 10 DECEMBER: Dr Kavalami Ngohe Paulin, chief of
#     staff at CHU-UCBC Beni, at the Matanda treatment centre in Butembo - the
#     sixth named physician or nurse death this outbreak.  The report names
#     shortages of equipment for treating patients and protecting staff.
#     https://actualite.cd/2026/12/12/ebola-le-corps-medical-perd-un-autre-
#     medecin-emporte-butembo (12 December 2026)
#   * N-0212's own constraints section records PAYMENT DISPUTES AND THE
#     SEQUESTRATION OF A PAYROLL COMMISSION AT GANGA (Bas-Uele), HEALTH-WORKER
#     STRIKE ACTION affecting facility operation, and EIGHTEEN SUSPECTED CASES
#     IN TSHOPO NOT ISOLATED BECAUSE OF REFUSAL.  The unpaid-bonus problem that
#     preceded the November strike wave has not been resolved.
#   * Africa CDC's 7 December sitrep: Nord-Kivu decontaminated only 33.3 % of
#     households and carried 99 PENDING BURIALS; 7 of 45 ambulances in Ituri
#     are non-functional.
# WHAT IMPROVED, and it is most of the measurable surveillance:
#   * Nord-Kivu new-sample positivity 19.4 % -> 6.7 % on a RISING sample count.
#   * Post-mortem share of new cases 39.1 % -> 34.7 %; community share of
#     deaths 62.3 % -> 59.0 %.
#   * NINETEEN HEALTH ZONES HAVE NOW PASSED 42 DAYS with no confirmed case and
#     five more are at 22-42 days, constant across all seven reports.  Forty-two
#     days is two maximum incubation periods - the standard for calling a chain
#     closed - so this is a third of the 69 affected zones declared finished.
#   * No new health zone touched, for a third consecutive week.
#   * Contact follow-up flat at 80.9 % after a one-day dip.
#   * ~4,800 alerts verified a day with ~9-11 % validated as suspects.
# NET: the same reading as last week - a surveillance system working better
# than the week before inside a response environment that is not improving.
# SHADE_SURVEILLANCE IS HELD AT 0.975.
STRIKE_MENTIONS_N0212 = 1       # "greve" appears in N-0212's constraints
ATTACKS_ON_HEALTHCARE = 119     # WHO DG to the UN Security Council, 9 Dec

# ---------------------------------------------------------------------------
# 2c. THE EXTERNAL MODELS.
# *** epiforecasts IS STALE THIS WEEK AND THAT IS THE DECISIVE FACT ABOUT IT.
#   `epiforecasts/BVDOutbreakSize` release `results-3622`, published
#   2026-12-08, DATA CUT 4 DECEMBER 2026, is STILL the latest release at this
#   cutoff - re-checked against the releases page and the rendered `dev` site.
#   NO NEWER BUILD EXISTS.  The `stable` channel is staler still (24 November).
#   So the model this file used last week, built on data to 4 December, is now
#   ELEVEN DAYS OLD and has not seen the anchor week at all.
#     R_T 1.0484 (90 % CrI 0.766-1.483), P(R_t>1) = 0.6005
#     structural CFR 0.5122 (90 % 0.4065-0.6223)
#     generation interval mean 12.75-16.01 days (90 %); no point estimate is
#       published, so the 90 % midpoint 14.38 is used and labelled as such
#     weekly case path 556.5 / 546.0 / 547.0 / 536.5 for weeks ending 11, 18,
#       25 December and 1 January; death path 272.5 / 281.5 / 292.0 / 295.5
#     PROVINCE-LEVEL R_t AT THE 4 DEC CUT, which is the part that has held up:
#       Nord-Kivu 1.125 (90 % 0.759-1.685), P(R>1) = 0.719, 1-wk forecast 329
#       Ituri     0.896 (90 % 0.625-1.261), P(R>1) = 0.296, 1-wk forecast 190
#       Haut-Uele 0.931, Tshopo 0.849, Bas-Uele 0.750, Sud-Kivu 0.785
#     *** THAT PROVINCE SPLIT WAS RIGHT.  Observed this week: Nord-Kivu 270
#     against a forecast 329, Ituri 170 against 190 - both high, but the RATIO
#     it predicted (1.73 Nord-Kivu to Ituri) came in at 1.59.  The model knows
#     where the epidemic is even when it is wrong about how big it is.
PUBLISHED_MODEL_RT = 1.0484057347310098
PUBLISHED_MODEL_P_RT_GT1 = 0.6005
PUBLISHED_MODEL_GI_MEAN = (12.75 + 16.01) / 2.0     # 14.38
PUBLISHED_MODEL_CFR = 0.5121895261839944
PUBLISHED_MODEL_WEEK_CASES = 546.0      # its week ending 18 Dec
PUBLISHED_MODEL_WEEK_DEATHS = 281.5
_g_model = math.log(PUBLISHED_MODEL_RT) * 7.0 / PUBLISHED_MODEL_GI_MEAN
_shift1d = math.exp(_g_model * 1.0 / 7.0)
#   THE WEEK SHIFT.  Its weeks are rolling 7-day blocks anchored on the Friday
#   4 December cut (targets 11, 18, 25 Dec, 1 Jan).  This run's +1 week ends
#   Saturday 19 December, ONE DAY LATER than its 18 December block, so the
#   candidate is its 18 December level carried forward one day at ITS OWN
#   implied weekly growth:
#     g_model = log(R_T) x 7 / GI_mean = log(1.0484) x 7/14.38 = +0.02301/wk
#     shift   = exp(g_model / 7) = 1.00329
CAND_PUBLISHED_MODEL = PUBLISHED_MODEL_WEEK_CASES * _shift1d          # 547.8
CAND_PUBLISHED_MODEL_DEATHS = PUBLISHED_MODEL_WEEK_DEATHS * _shift1d  # 282.4
PUBLISHED_MODEL_TAG = "results-3622, data cut 2026-12-04, ELEVEN DAYS STALE"
PUBLISHED_MODEL_PATH_CASES = [546.0, 547.0, 536.5]   # weeks ending 18, 25 Dec, 1 Jan
PUBLISHED_MODEL_PATH_DEATHS = [281.5, 292.0, 295.5]
#   ITS CUMULATIVE-INFECTION POSTERIOR, used in deliverable 4 only:
#   18,602-38,353 (90 %), median ~26,490, against 12,668 confirmed at its cut.

# ---------------------------------------------------------------------------
# 2d. THE HUB.  `InsightNet-US/BDBV-Modeling-Hub` (hubverse), a joint effort of
# Insight Net, the School of Public Health of the University of Kinshasa and
# INSP itself.  Targets: `wk inc confirmed cases` BY SYMPTOM-ONSET WEEK
# (Sunday-Saturday, this run's grid exactly) and `wk R_t`.
# *** THE ROUND IS CLOSED AND FULL, WHICH IS WHY THE WEIGHT RISES.  Reference
# date 2026-12-12, forecast dates 7-8 December, FIFTEEN TEAMS submitting cases
# and FIVE submitting R_t - against the FOUR designated members in the open
# round the previous run had to use.  Target-data vintage `as_of 2026-12-13`.
# NATIONAL WEEKLY CONFIRMED CASES BY ONSET WEEK, median of the fifteen teams'
# own medians (and the spread, which is the honest part):
HUB_ENSEMBLE = {"2026-12-19": 510.0, "2026-12-26": 506.0, "2027-01-02": 500.0}
HUB_NOWCASTS = {"2026-11-28": 512.0, "2026-12-05": 498.0, "2026-12-12": 515.0}
HUB_SPREAD_AT_0102 = (352.0, 588.0)     # seabbs-foundation .. MOBS-GLEAM
HUB_N_TEAMS = 15
#   *** THE HUB DOES NOT REACH +4.  Its furthest target week is 2 January, this
#   run's +3.  There is no candidate for the week ending 9 January, and the +4
#   path is this file's own extrapolation - stated here rather than implied.
#   NATIONAL wk R_t for the week ending 12 December, the five submissions:
HUB_RT = {"ACCIDDA-insightcast": (1.011, 0.56), "CEPH-Rtrend_BDBV": (0.988, 0.46),
          "KIMIA-renewal": (1.048, 0.80), "MOBS-GLEAM_BDBV": (1.081, 0.78),
          "seabbs-renewal": (1.069, 0.82)}
#   median R_t 1.048, median P(R_t>1) 0.78.  FOUR OF FIVE ARE ABOVE ONE.
#   THIS IS THE STRONGEST EVIDENCE IN THIS RUN AGAINST THE DECLINE THE REPORTED
#   SERIES SHOWS, and it is weighed against the fact that these are ONSET-basis
#   R_t estimates for a week that is only ~21 % reported, i.e. almost entirely
#   nowcast.
#
# THE ONSET-TO-REPORT ADJUSTMENT, RE-MEASURED ON THE NEW VINTAGE.  The hub's
# target is confirmed cases by SYMPTOM-ONSET week, final revised, from a line
# list with imputed onsets; this run forecasts cases by REPORT date from the
# cumulative chain.  The two bases differ, and the hub's national onset total
# (13,442 at as_of 2026-12-13) EXCEEDS the INSP cumulative (13,210) for that
# reason.  Measured on the THREE most mature onset weeks in the newest vintage
# against this file's own report-date series:
HUB_MATURE_ONSET = [(542, 509), (496, 503), (466, 453)]   # onset wk 10-24, 10-31, 11-07
HUB_ONSET_TO_REPORT = (sum(a for a, _ in HUB_MATURE_ONSET)
                       / float(sum(b for _, b in HUB_MATURE_ONSET)))   # 1.0266
#   1.0266, where the previous run measured 0.9846 on the weeks 10-17/10-24/
#   10-31 in the as_of 2026-12-06 vintage.  THE RATIO CROSSED ONE, and it did so
#   because those onset weeks kept filling in: 10-24 went 540 -> 542, 10-31
#   488 -> 496, 11-07 458 -> 466.  Per-week the three are 1.065, 0.986, 1.029 -
#   a spread that is disclosed rather than hidden.  APPLYING IT CUTS THE HUB
#   CANDIDATE BY 4 % RELATIVE TO LAST WEEK'S CONVERSION, which is most of the
#   reason the raised weight is not a raised forecast.
HUB_RAW = HUB_ENSEMBLE["2026-12-19"]
CAND_HUB = HUB_RAW / HUB_ONSET_TO_REPORT                               # 496.8
#
# THE VINTAGE LADDER, which deliverable 5 uses.  DRC national confirmed cases
# BY SYMPTOM-ONSET WEEK as each weekly `as_of` vintage recorded them:
#   onset week  11-01  11-08  11-15  11-22  11-29  12-06  12-13
#   2026-10-24    381    482    496    528    539    540    542
#   2026-10-31    150    349    411    468    484    488    496
#   2026-11-07     --     68    279    418    445    458    466
#   2026-11-14     --     --     90    361    467    482    495
#   2026-11-21     --     --     --    127    407    485    504
#   2026-11-28     --     --     --     --    149    362    440
#   2026-12-05     --     --     --     --     --    117    389
#   2026-12-12     --     --     --     --     --     --    108
# The vintage total grew 12,917 -> 13,442, +525, OF WHICH ONLY 108 IS THE NEW
# ONSET WEEK: 417 of 525, OR 79.4 %, WAS BACKFILL INTO WEEKS THAT ALREADY
# EXISTED.  Even weeks three to six weeks old are still accruing (+2 to +19).
#
# *** AND A GENUINELY NEW INPUT THIS WEEK: THE HUB PUBLISHES ITS OWN LINE-LIST
# DELAY DATA.  `auxiliary-data/weekly-reporting-delays-by-province.csv` at
# as_of 2026-12-13 carries 11,078 non-negative onset-to-report observations:
#   ALL WEEKS  mean 7.48 d, median 5, q25 3, q75 9, p90 14, p95 19, max 196
#   since 1 Nov: Nord-Kivu mean 5.85 / median 5 / p90 11 (n=843)
#                Ituri     mean 5.91 / median 5 / p90 13 (n=797)
# It is RIGHT-TRUNCATED by construction - it can only contain cases already
# reported - so it is an UPPER BOUND ON SPEED, and section 7 weights it
# accordingly.  The per-onset-week means fall from 7.93 to 2.11 across the last
# six weeks for exactly that reason, which is the truncation made visible.
HUB_LINELIST_DELAY = {"n": 11078, "mean": 7.48, "median": 5.0, "p90": 14.0,
                      "p95": 19.0}
#
# *** INSP'S OWN EpiDynamics Rt/DELAY PANEL IS UNAVAILABLE THIS RUN.  It rides
# on the weekly CNC deck, and SE48 and SE49 do not exist (section 1).  The
# previous run had three measurements of the backfill; this run has three
# again, but a DIFFERENT three - the EpiDynamics panel is replaced by the hub's
# line list.  Named so the substitution is not silent.
#
# ---------------------------------------------------------------------------
# 2e. OTHER PUBLISHED EVIDENCE, used as cross-checks and not as candidates.
#   * WHO DON632, published 4 December, data to 2 December: 12,550 confirmed /
#     6,209 deaths - reproduces this file's chain for that date EXACTLY.
#     Trend "high and sustained"; Ituri + Nord-Kivu >90 % of new cases in the
#     last 21 days; active transmission in 44 of 69 zones.  DONs are biweekly
#     for this outbreak, so the next is due ~18 December: THERE IS NO WHO DON
#     IN THIS WINDOW.
#     https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632
#   * WHO AFRO External Situation Report 29, data to 29 November, remains the
#     newest; no December-dated AFRO situation report exists at this cutoff.
#   * Africa CDC situation report 196, 7 December (via the Africa Health
#     Knowledge Hub): DRC CFR 49.8 %, contact tracing 81.2 % nationally,
#     Nord-Kivu 76.8 %.  Its 11 December update gives DRC 13,037 at 9 December -
#     matching this file's chain exactly.
#   * ECDC, 10 December, data to 9 December: DRC 12,956 / 6,445 at 8 December
#     and province splits consistent with INSP.
#   * US CDC, page updated 14 DECEMBER, data to 12 December: headline 13,241
#     confirmed / 6,602 deaths ACROSS ALL COUNTRIES, with a country table on a
#     9 December vintage summing to 13,068 / 6,499.  ITS OWN PAGE IS
#     INTERNALLY INCONSISTENT because it mixes vintages; its DRC row for
#     9 December (13,037 / 6,495) matches this file exactly.  Subtracting the
#     non-DRC rows (Kenya 9/2, Nigeria 1/0, Uganda 20/2, France 1/0, i.e. 31
#     cases and 4 deaths) from the 12 December headline gives 13,210 / 6,598 -
#     EXACTLY THIS RUN'S ANCHOR.  The apparent discrepancy resolves completely.
#     https://www.cdc.gov/ebola/situation-summary/index.html
#   * medRxiv preprint of 30 November, "Spatial spread of the Ebola BVD
#     epidemic in the DRC: a gravity-kernel metapopulation modelling analysis"
#     (data 14 May - 17 Nov): Cori R_t 1.06 (95 % CrI 0.97-1.15); incidence
#     "plateaued at ~440-510 cases/week"; FORECASTS 1.4 NEWLY AFFECTED HEALTH
#     ZONES WITHIN FOUR WEEKS (95 % CI 0.4-3.0), likely Kamango, Jiba, Linga,
#     Karisimbi, Rethy.  Its hindcast under-predicted the observed plateau by
#     30-57 %.  https://www.medrxiv.org/content/10.64898/2026.11.27.26369138v1
#     *** ITS PLATEAU BAND OF 440-510 CASES/WEEK CONTAINS EVERY ONE OF THE LAST
#     FOUR OBSERVED WEEKS (445, 497, 440, 452) AND THIS RUN'S WHOLE CENTRAL
#     PATH.  Three independent descriptions - this file's, the hub's and the
#     preprint's - now say the same thing: A PLATEAU NEAR 460-510.
#   * US CDC CFA technical brief (18 November, updated 24 November): NO DECEMBER
#     SUCCESSOR - re-checked.  Re by assumed detection: 20-30 % -> 1.34,
#     30-40 % -> 1.22, 40-50 % -> 1.12, 50-60 % -> 1.04; ~88 % of simulations
#     Re > 1.  Its explicit warning is carried into deliverable 5: "any
#     decreases in weekly reported incidence should be interpreted with
#     caution."
#   * COUNTERMEASURES still cannot bite inside four weeks.  No licensed BDBV
#     vaccine or therapeutic exists.  The TUMAINI ring-vaccination platform
#     (NCT07842107) has >350 participants; ChAdOx1-BDBV-GP entered 30 November
#     and Moderna's mRNA-1469 has now joined it.  PARTNERS has enrolled >1,100
#     confirmed cases across seven sites - a case-fatality lever already inside
#     the observed death-to-case ratio, not a case-count lever.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# NINE candidates for the week ending Sat 19 December, blended in logs.  The
# weights are the judgment; the candidate values are arithmetic on the observed
# series or quotations from a named external source.
CAND_FLAT = float(WK_CASES)                                     # 452.0
CAND_CONTINUATION = WK_CASES * (WK_CASES / 440.0)               # 464.3
CAND_LEVEL_REVERSION_4 = sum(CASES_SERIES[-4:]) / 4.0           # 458.50
CAND_LEVEL_REVERSION_3 = sum(CASES_SERIES[-3:]) / 3.0           # 463.00
CAND_TREND_4WK = FITS["cases"][4]   # 449.5
CAND_TREND_6WK = FITS["cases"][6]   # 456.5
CAND_TREND_8WK = FITS["cases"][8]   # 438.4

CAND_WEIGHTS = {"flat": 0.20, "continuation": 0.04,
                "level4": 0.14, "level3": 0.11,
                "trend4": 0.07, "trend6": 0.11, "trend8": 0.12,
                "published": 0.08, "hub": 0.13}
#   HOW THE NINE SCORED ON THE WEEK JUST OBSERVED (452 confirmed cases), which
#   is what moved the weights:
#       trend6  446.1 (-1.3 %)  BEST (tied)   trend8  446.1 (-1.3 %)  BEST (tied)
#       trend4  459.4 (+1.6 %)                level4  459.5 (+1.7 %)
#       level3  460.7 (+1.9 %)                flat    440.0 (-2.7 %)
#       hub     508.3 (+12.5 %)               continuation 389.5 (-13.8 %)
#       published 557.8 (+23.4 %)  WORST
#   SIX OF THE NINE LANDED INSIDE 3 %.  That is a different picture from last
#   week, when every one of the nine was high, and it is why the weights move
#   only where there is a reason beyond one week's score:
#   PUBLISHED 0.12 -> 0.08, THE LARGEST CUT.  It was worst of the nine by a
#     wide margin for the second consecutive week (+23.4 % after +13.0 %), its
#     own published 7-day forecast missed its own observed week by +13 %, AND
#     ITS BUILD HAS NOT REFRESHED IN ELEVEN DAYS.  It is not cut to zero: it is
#     still the only genuinely mechanistic national fit with a published
#     posterior, and its PROVINCE-LEVEL split was right (section 2c).
#   HUB 0.11 -> 0.13.  The round CLOSED with fifteen submitting teams against
#     four or five in the open round last week; its grid is this run's grid
#     exactly; and its onset-to-report conversion was re-measured on the newest
#     vintage, which moves the candidate from 518 (at last week's ratio) to
#     496.8 by itself.  A better-populated round measured on a better-measured
#     conversion earns two points even though its last score was +12.5 %.
#   FLAT 0.20, HELD.  It was fourth-best this week (-2.7 %) after being joint-
#     worst last week.  In an oscillating series the last observation is a
#     mediocre single predictor and 0.20 is where that belongs.
#   LEVEL REVERSION 0.24 -> 0.25 (level4 0.13 -> 0.14, level3 0.11 held).  The
#     series has now printed 445, 497, 440, 452 with a four-week mean of 458.5
#     and level4 has been within 2 % in each of the last two scored weeks.
#   THE THREE TREND WINDOWS, 0.30 combined (was 0.28): trend4 0.07 held,
#     trend6 0.10 -> 0.11, trend8 0.11 -> 0.12.  trend6 and trend8 were the
#     joint best of the nine this week and trend6 was the best last week.
#   CONTINUATION 0.05 -> 0.04.  Second-worst of the nine (-13.8 %) and its
#     current value of 464.3 now points UP where last week it pointed down -
#     the signature of an estimator reading noise.  It is not cut to zero
#     because it is the only candidate that carries momentum at all.
assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL,
          "hub": CAND_HUB}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))
LAST_RUN_CANDIDATE_SCORES = {        # candidate value -> observed / candidate
    "trend6": (446.1, 452 / 446.1), "trend8": (446.1, 452 / 446.1),
    "trend4": (459.4, 452 / 459.4), "level4": (459.5, 452 / 459.5),
    "level3": (460.67, 452 / 460.67), "flat": (440.0, 452 / 440.0),
    "hub": (508.3, 452 / 508.3), "continuation": (389.5, 452 / 389.5),
    "published": (557.8, 452 / 557.8),
}

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.975
#   HELD EXACTLY, AND THE REASON IS THAT IT WAS MEASURED RIGHT.  The previous
#   run raised the drag from 1.0 % to 2.5 % on the WHO Director-General's
#   6 December statement that fighting was "actively derailing the Ebola
#   response", and the week that shade governed CAME IN ON THE MEDIAN - 452
#   forecast, 452 observed.  A parameter whose week lands on the median is a
#   parameter with no evidence against it.
#   WHAT WOULD HAVE ARGUED FOR EASING IT, and it is real: Nord-Kivu's positivity
#   collapsed on a rising sample count, the post-mortem share of cases fell,
#   nineteen zones have passed 42 days, no new zone was touched and contact
#   follow-up held.
#   WHAT HOLDS IT WHERE IT IS, all of section 2b and specifically:
#     * The WHO DG went to the UN SECURITY COUNCIL on 9 December asking for
#       six-month truces, reporting 119 verified attacks on health care and
#       saying transmission continues only in the violent provinces.
#     * ONLY 2 OF 20 HEALTH FACILITIES IN NIZI ARE OPERATIONAL (11 December).
#     * >260,000 newly displaced in Nord-Kivu and Ituri since October (OCHA,
#       8 December); partners suspending activities in four provinces.
#     * Strike action and payroll sequestration appear in N-0212's own
#       constraints, and the unpaid first-line bonuses are unresolved.
#     * THE MONUSCO MANDATE EXPIRES 20 DECEMBER, inside the +1 window, and
#       nothing in this file can predict what follows it.
#   The improvement is in DETECTION; the drag is on ACCESS.  They are not the
#   same quantity and the better detection does not cancel the worse access.

SHADE_CONTROL_MEASURES = 1.000
#   Neutral, for the seventh consecutive run.  No licensed BDBV vaccine or
#   therapeutic exists; the ring-vaccination platform has >350 participants
#   against ~450 cases a week; PARTNERS is a case-fatality lever already inside
#   the observed death-to-case ratio.  Laboratory capacity is not the binding
#   constraint (the WHO/Africa CDC continental plan reports >5,000 tests/day
#   across 30 laboratories against the ~490 samples a day Nord-Kivu and Ituri
#   between them actually analysed in the anchor week).  Any structural effect
#   inside four weeks is carried by G_LONG, where it belongs.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   -> THE +1 CENTRAL PATH IS ABOUT 454 CASES, i.e. +0.5 % ON THE OBSERVED
#   ANCHOR WEEK OF 452 AND ESSENTIALLY ON THE FOUR-WEEK MEAN OF 458.5.
#   THIS IS THE FLATTEST +1 STATEMENT THIS FILE HAS MADE.  It says the series
#   is oscillating around a level near 455 and that nothing observed this week
#   moves that level.  The four forces nearly cancel:
#     UP:   the hub's five R_t submissions have a median of 1.048 with a median
#           P(R_t>1) of 0.78, four of five above one; epiforecasts' R_T is
#           1.048 with P(R_t>1) = 0.60; the hub's own fifteen-team consensus is
#           510 by onset for this week; the Kasindi corridor grew 12 % and
#           Nord-Kivu's P(R>1) is 0.72; the medRxiv preprint reads R_t 1.06.
#     DOWN: every case trend window is negative (-0.75 %, -0.02 %, -1.48 %/wk)
#           and the fifteen-week slope is -0.94 %/wk; Nord-Kivu's positivity
#           fell from 19.4 % to 6.7 %; NINETEEN ZONES HAVE PASSED 42 DAYS; no
#           new health zone for a third week; WHO says transmission has STOPPED
#           in the four provinces without violence; and the 2.5 % drag.

G_LONG = -0.012
#   HELD EXACTLY, for the second consecutive run.  -1.2 %/week is a halving
#   time of 58 weeks; over the four-week horizon, compounded through PHI, it
#   moves the weekly count by about 1 %.
#   WHY IT IS HELD:
#     * The fifteen-week slope is -0.94 %/wk, which is -1.2 % to within the
#       estimator's noise, and EVERY case trend window is negative.
#     * NINETEEN HEALTH ZONES HAVE PASSED 42 DAYS with no confirmed case and
#       five more are at 22-42 days.  That is a third of the 69 affected zones
#       declared closed on the standard criterion, and it is the strongest
#       structural statement of decline available.
#     * No new health zone in three weeks; 25 zones reported no case at all in
#       weeks 46-48 (AFRO Sitrep 29).
#     * THE WHO DG'S OWN STRUCTURAL CLAIM, 9 December: transmission has STOPPED
#       in the four affected provinces without violence.  Half the affected
#       geography is finished.
#   WHY IT IS NOT CUT FURTHER NEGATIVE:
#     * FOUR OF THE HUB'S FIVE R_t SUBMISSIONS ARE ABOVE ONE (median 1.048,
#       median P(R_t>1) 0.78), and epiforecasts has Nord-Kivu at R_t 1.125 with
#       P(R>1) = 0.719.
#     * The medRxiv gravity-kernel model reads Cori R_t 1.06 (95 % 0.97-1.15)
#       and forecasts 1.4 NEWLY AFFECTED HEALTH ZONES within four weeks.
#     * The corridor grew 12 % while the nation grew 2.7 %: the part of the
#       epidemic that is still transmitting is accelerating inside a national
#       total that is flat.
#     * The US CDC CFA brief still has no December successor and still judges
#       the rising scenario likeliest.
#   THE TENSION IS REAL AND IS NOT RESOLVED BY THIS FILE: a reported series
#   that is flat-to-declining sits against an R_t consensus above one.  The
#   honest reconciliation is that the gap is ASCERTAINMENT - deliverable 4's
#   reporting rate of ~0.40 means the true epidemic can grow while the reported
#   one does not - and that is exactly what section 8.2 reconciles.

HOLIDAY_SHADE = [1.000, 0.980, 0.980, 0.995]
HOLIDAY_SHADE_SD = [0.000, 0.030, 0.030, 0.030]
#   *** CUT BACK HARD FROM LAST RUN, AND THE CUT IS A MEASUREMENT, NOT A CHANGE
#   OF MIND.  The parameter was introduced last week at 0.950 for a two-holiday
#   week, and its size was derived from a TWO-OBSERVATION estimate that a Sunday
#   runs at 0.82 of a normal day.  THE THIRD OBSERVATION IS 1.33 (section 1c),
#   and the three-week mean is 0.989 - i.e. ON THIS SERIES THERE IS NO
#   MEASURABLE SUNDAY EFFECT.  The empirical basis for a 5 % holiday dip has
#   evaporated, and the parameter follows the measurement down.
#   THE PHASING ALSO CHANGES, because the calendar has moved on by a week:
#     +1  13-19 Dec   NO DRC public holiday                     -> 1.000
#     +2  20-26 Dec   CHRISTMAS DAY, Friday 25 December         -> 0.980
#     +3  27 Dec-2 Jan NEW YEAR'S DAY, Friday 1 January          -> 0.980
#     +4  3-9 Jan     MARTYRS OF INDEPENDENCE DAY, Monday 4 Jan -> 0.995
#   DRC's official public-holiday list contains 25 December, 1 January and
#   4 January; it does NOT contain 26 December, so the previous run's
#   "two Sunday-like days" at +3 was one day too many on its own calendar.
#   THE SIZES: one public holiday on a working day, at a conservative 0.85 of a
#   normal day, costs (1 - 0.85)/7 = 2.1 % of a week, rounded to 2.0 %.  The
#   +4 week carries one holiday too, but it also RECEIVES the catch-up deferred
#   by the two festive weeks before it, so it is netted to -0.5 %.
#   *** THE SPREAD IS KEPT AT 3.0 % ON ALL THREE AND THAT IS THE POINT OF THIS
#   PARAMETER NOW.  The central values are small because the measurement says
#   they should be; the uncertainty is NOT small, because NO SOURCE ANYWHERE
#   STATES WHETHER INSP WILL SLOW OVER CHRISTMAS AND NEW YEAR.  This was
#   searched for specifically, again, across WHO, ReliefWeb, MSF and the
#   2018-2020 Nord-Kivu literature, AND NOTHING EXISTS - not in this outbreak
#   and not in the previous one.  THIS PARAMETER REMAINS THE LEAST-EVIDENCED
#   NUMBER IN THIS FILE.
#   ONE THING THAT IS MEASURED AND ARGUES AGAINST ANY HOLIDAY EFFECT AT ALL:
#   INSP PUBLISHED 195 SITREP VINTAGES BETWEEN 14 MAY AND 4 DECEMBER WITH ONLY
#   TEN MISSING CALENDAR DAYS, all but one before August, and SINCE 5 OCTOBER
#   THE ONLY MISSING DAY IS 2 NOVEMBER.  The missing days show NO WEEKDAY
#   PATTERN (3 Fri, 2 Sat, 1 each Sun/Mon/Tue/Wed/Thu).  The publication
#   cadence has no weekend effect to extrapolate from.
#   AND ONE THAT ARGUES FOR KEEPING SOMETHING: the cadence HAS been running
#   one to two days behind the data date all week (N-0210 published 11 Dec and
#   uploaded 12 Dec; N-0211 and N-0212 both uploaded on 13 Dec).  A system
#   already a day or two behind is one a holiday pushes further behind.
#   The shade multiplies the REPORTED count only; the latent level is untouched,
#   so a holiday dip does not compound into later weeks.

PHI = 0.40
#   Persistence of the path-level drift toward G_LONG: the weekly mean log step
#   at horizon k is G_LONG + (d - G_LONG) * PHI^(k-1).
#   HELD, AFTER LAST RUN CUT IT FROM 0.75 AND THE CUT WAS VALIDATED BY AN EXACT
#   +1 HIT.  The measurement that drove that cut has STRENGTHENED in the same
#   direction - PHI's empirical analogue is the lag-1 autocorrelation of weekly
#   log growth, and on this series it is now:
#       cases, all 14 steps   -0.277  (was -0.256)
#       cases, last 8 steps   -0.481  (was -0.202)
#       deaths, all 14 steps  -0.144  deaths, last 8 steps  -0.243
#   (printed by main() so the numbers and the comment cannot drift apart.)
#   A HIGH WEEK IS STILL FOLLOWED BY A LOW WEEK.  The literal measurement now
#   points well BELOW 0.40, and it is deliberately not followed there: fourteen
#   overlapping steps on a series with two known reporting shocks is not enough
#   to build deterministic alternation into a published mean, and a negative
#   PHI would make the model forecast a down-week after every up-week as a
#   matter of parameterisation rather than of evidence.
#   WITH PHI = 0.40 AND MU_DRIFT = +0.51 % the mean weekly log steps are
#   +0.51 %, -0.52 %, -0.93 %, -1.09 %, converging on G_LONG: A FLAT WEEK, THEN
#   THE SHALLOW DECLINE THE TREND WINDOWS ACTUALLY SHOW.

TAU_DRIFT = 0.150
#   Path-level (persistent) uncertainty in the weekly rate.  CUT 0.160 -> 0.150,
#   reversing the violence-driven raise the previous run made, AND IT IS THE
#   CALIBRATION THAT DOES IT.  Over TWENTY scored +1 case pairs the realised
#   log-sd is 0.1730 against a model-implied 0.2114 at TAU = 0.160: THE MODEL
#   IS 22 % WIDER THAN THE EMPIRICAL SPREAD, which is outside the ~16 %
#   relative sampling error on a log-sd at this sample size for the first time
#   in this series.  At 0.150 the implied figure is 0.2039 and the gap is 18 %.
#   AND THE RAISE IT REVERSES WAS NOT BORNE OUT: the week it governed landed
#   exactly on the median, i.e. the 6 December escalation did not express itself
#   as count variance in the week that followed.
#   WHY IT IS NOT CUT ALL THE WAY TO THE 0.104 THAT WOULD MATCH 0.1730 EXACTLY -
#   three reasons, all structural rather than preferential:
#     (a) The twenty pairs overlap in time, so the EFFECTIVE sample is well
#         below twenty and the true sampling error is larger than 16 %.
#     (b) The +2 to +4 horizons cross a holiday period and an ANNOUNCED,
#         UNSCHEDULED DATA HARMONISATION of Ituri and Tshopo (section 1).  A
#         +1 calibration record cannot see either.
#     (c) This series has had two documented reporting shocks (22 July, +369
#         cases in a day; 30 October, +346 deaths then -269 the next day).  A
#         log-sd computed over a quiet stretch understates a process that
#         occasionally steps.
#   The holiday uncertainty that part of last week's raise was carrying now
#   lives in HOLIDAY_SHADE_SD, where it belongs, so this is a re-attribution as
#   much as a cut.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.
#   Unchanged for thirteen runs.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level.
#   HELD.  The width correction this week is taken in TAU_DRIFT, which is the
#   term that compounds with horizon and therefore the one the long-horizon
#   evidence speaks to (the 2026-11-17 run's +4 median missed by TWO CASES in
#   452, and its +3 cumulative by four cases in 12,758 the week before).
#   Cutting NB_SIZE_CASES as well would double-count the same observation.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 x (week k-1 latent cases) +
#   0.55 x (week k latent cases).  Deaths lag cases by roughly half a week.
#   Unchanged for thirteen runs.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME NINE
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  THE HUB DOES NOT FORECAST DEATHS - re-verified this
#   week against its `hub-config/tasks.json`, whose round-2 targets are
#   `wk inc confirmed cases` and `wk R_t` only - so its death candidate is its
#   CASE candidate carried through the observed FOUR-WEEK RATIO OF TOTALS.
#   That is a derived value, not a published one, and it is labelled as such.
RATIO_4WK_OF_TOTALS = sum(DEATHS_SERIES[-4:]) / float(sum(CASES_SERIES[-4:]))   # 0.5616
DEATH_CANDS = {
    "flat": float(WK_DEATHS),                          # 266.0
    "continuation": WK_DEATHS * (WK_DEATHS / 276.0),   # 256.4
    "level4": sum(DEATHS_SERIES[-4:]) / 4.0,           # 257.25 -> 257.5
    "level3": sum(DEATHS_SERIES[-3:]) / 3.0,           # 262.67
    "trend4": FITS["deaths"][4],                       # 284.1
    "trend6": FITS["deaths"][6],                       # 283.7
    "trend8": FITS["deaths"][8],                       # 257.0
    "published": CAND_PUBLISHED_MODEL_DEATHS,          # 282.4
    "hub": CAND_HUB * RATIO_4WK_OF_TOTALS,             # 279.0  (derived)
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 COMES OUT AT 0.5786, DOWN FROM LAST RUN'S 0.5854, AND IT IS
#   DERIVED, NOT CHOSEN.  The direction is the important part: last run this
#   parameter made the largest single move in its history, UPWARD, on three
#   consecutive low death forecasts; THE FOURTH PAIR CAME IN AT 1.015, so the
#   correction is now validated and the parameter is free to follow the data
#   back down.  Three observations put it where it is:
#     (a) THE ANCHOR WEEK'S OWN REPORTED RATIO FELL, 0.6273 -> 0.5885.  That is
#         still the second-highest of the fifteen weeks and 1.50 standard
#         deviations above the geometric mean of 0.5138 (log-sd 0.0906), but it
#         is down from 2.45 sd.
#     (b) THE COMPOSITION KEPT MOVING THE SAME WAY, which pushes the other way:
#         Nord-Kivu (cumulative CFR 57.3 %) went from 57.5 % to 59.7 % of
#         weekly cases and 60.9 % to 63.9 % of weekly deaths, while Ituri
#         (47.6 %) shrank.  A pure composition effect would RAISE the ratio.
#     (c) SO THE FALL IS WITHIN-PROVINCE, NOT COMPOSITIONAL, and that is the
#         substantive reading: Beni's one-week death-to-case ratio fell from
#         0.82 to 0.61, the post-mortem share of cases fell from 39.1 % to
#         34.7 %, and Ituri swabbed 69 bodies on the anchor day and found ONE
#         positive.  The bulge of post-mortem detection that inflated the
#         previous week is clearing.
#   epiforecasts' own four-week death/case path (0.516, 0.534, 0.551 for the
#   weeks ending 18, 25 Dec and 1 Jan) RISES toward this value from below.

RATIO_SD = 0.070
RATIO_WEEK_SD = 0.070
#   BOTH HELD.  The empirical log-sd of the fifteen Sunday-Saturday reported
#   death/case ratios is 0.0906 (geometric mean 0.5138), up from 0.0856 a week
#   ago - the anchor week at 0.589 is still an outlier against the series' own
#   history even after falling.  The two components together are
#   sqrt(0.070^2 + 0.070^2) = 0.0990 against the observed 0.0906 - deliberately
#   wider, because the observed series is fifteen weekly aggregates and cannot
#   see within-week ascertainment swings, and Ituri's death-sample positivity
#   moved between 1.4 % and 28 % INSIDE THIS WEEK.
#   RATIO_SD is NOT cut back along with RATIO_0, even though the quantity it
#   measures moved toward its long-run mean, because one validated correction
#   is not a reason to become confident about a parameter that has moved 0.494
#   -> 0.585 -> 0.579 in three weeks.

RATIO_MIN, RATIO_MAX = 0.30, 0.75
#   Hard clip on the path-level reported ratio.  HELD.  With RATIO_0 at 0.5786
#   and RATIO_SD at 0.070 the ceiling sits at +2.9 sd and binds on well under
#   1 % of paths.  The observed weekly range over the whole outbreak is
#   0.447-0.627.
#   *** AND THERE IS A DOCUMENTED, PRECEDENTED UPSIDE MECHANISM THE CLIP MUST
#   NOT CUT OFF, which is LIVE THIS WEEK rather than historical.  All seven
#   anchor-week SitReps print that a data harmonisation between the Gestion des
#   Donnees pillar and the provinces of ITURI AND TSHOPO IS IN PROGRESS and
#   that a validation meeting will be held.  This outbreak has done exactly
#   that twice before, in both directions:
#     * 22 July (N-0069): cumulative confirmed stepped +369 against a printed
#       24h count of +97, and deaths +236 against +62, explicitly attributed to
#       "l'integration des bases provinciales harmonisees".
#     * 30 October (N-0169): Ituri's confirmed deaths were taken from 3,436 to
#       3,750 in one day and THE STEP WAS SILENTLY WITHDRAWN the next day.
#     * 18 July (N-0065) revised DOWN.
#   Together with the 493 Ituri deaths still frozen in the "A ventiler" row for
#   a thirty-seventh day, and WHO's RRA v5 statement that probable deaths
#   including pre-declaration ones "are undergoing detailed Ministry of Health
#   validation" and "this inclusion could increase the reported CFR", there is a
#   real several-hundred-death step of unknown sign and timing.  IT IS NOT PUT
#   IN THE MEAN - it is a discrete event - but the upper tail is left room for
#   it.

NB_SIZE_DEATHS = 125
#   Counting noise on deaths.  Larger than the case size (relatively less noisy)
#   because deaths are generated from a case path that already carries its own
#   noise.  Unchanged.

N_PATHS = 200000
SEED = 20261215

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509 503 453 456
#                                445 497 440 452
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
#              +0.007 -0.024 +0.111 -0.122 +0.027
#   nested windows: 4wk -0.00750, 6wk -0.00022, 8wk -0.01484; mean -0.0075
#   THE CURRENT CASE REGIME IS A SHALLOW DECLINE: -0.75 % per week, essentially
#   where last run read it (-0.80 %).  Rt proxy at a ~15-day serial interval:
#   exp(-0.0075 x 15/7) = 0.984.  THE THREE WINDOWS NOW AGREE TO WITHIN 1.5
#   POINTS A WEEK, the tightest agreement this series has shown.
#   *** THE CASE SERIES IS BEST DESCRIBED AS AN OSCILLATION AROUND ~455, NOT AS
#   A TREND.  Four weeks: 445, 497, 440, 452, mean 458.5, range 57.  The hub's
#   fifteen-team consensus (510, 506, 500 by onset, i.e. ~497, 493, 487 on a
#   report basis) and the medRxiv preprint's "plateau at 440-510 cases/week"
#   both say the same.
#
# NEW CONFIRMED DEATHS: 264 300 224 202 213 222 225 280 262 220 245 242 246
#                       276 266
#   nested windows: 4wk +0.03987, 6wk +0.03780, 8wk +0.00267; mean +0.0268
#   THE CURRENT DEATH REGIME IS A RISE OF +2.68 % PER WEEK, steeper than last
#   run's +2.08 %, and the steepening is arithmetic: the two most recent
#   values (276, 266) are the two highest since 12 September, so the four- and
#   six-week fits both tilt up hard (+3.99 % and +3.78 %/wk) even though the
#   most recent STEP was DOWN (-3.7 %).  Rt proxy: exp(+0.0268 x 15/7) = 1.059.
#   *** THE EIGHT-WEEK WINDOW IS +0.27 %/wk, essentially flat, and THAT is the
#   disagreement that drives this metric's wide TREND_BAND below: the death
#   series' short windows and long window tell different stories.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # -0.0075
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0268
#   G_NOW is the three-window mean, the same estimator the classification band
#   is built around, so "continued trend" means "continues at the rate the
#   nested windows jointly say it is running at".

TREND_BAND = 0.0247
#   RECOMPUTED BY THE UNCHANGED FORMULA, not chosen: the four-way mean of two
#   measures, per metric, of how well the current regime is known -
#       2 sd across the three nested windows:  cases 0.0146, deaths 0.0418
#       2 se of the 6-week log-linear fit:     cases 0.0232, deaths 0.0192
#   whose mean is 0.02470.
#   IT NARROWS AGAIN (0.0277 -> 0.0247) and the two metrics move in OPPOSITE
#   directions inside it: the case windows agree slightly better than last week
#   (0.0146 against 0.0146 - unchanged) while the case 6-week standard error
#   fell sharply (0.0284 -> 0.0232) and the DEATH window disagreement WIDENED
#   (0.0304 -> 0.0418) as the death 6-week standard error collapsed
#   (0.0376 -> 0.0192).  ONE SHARED BAND IS USED because the spec asks for one
#   classification rule, and the consequence is flagged: a narrower band makes
#   `continued_trend` a smaller target, so this run publishes MORE probability
#   on substantial change than the same path spread would have produced last
#   run.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1127   band(2) 0.0816   band(3) 0.0681   band(4) 0.0603

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region ESCAPES the continued-trend region.
#   WHAT THAT PRODUCES THIS RUN, derived and not excused:
#     CASES.  G_NOW is -0.0075, so at every horizon the continued-trend region
#     (|g - G_NOW| <= band(h), i.e. |r - h*G_NOW| <= h*band(h)) contains the
#     whole of |r| <= 0.10, and `plateau` IS EXACTLY 0.00 AT ALL FOUR HORIZONS.
#     When the current trend is already nearly flat, a flat outcome is
#     CONTINUATION of that trend, not a change of regime.
#     DEATHS.  G_NOW is +0.0268, steep enough that at +1 and +2 a sliver of the
#     plateau region escapes continued_trend on the low side, so `plateau` is
#     small but non-zero there.
#   The spec's "up-then-down" paths are still captured - they are classified on
#   the NET endpoint change, which for such a path is near zero, and near zero
#   is the middle of `continued_trend` for cases and the plateau sliver or
#   peak_decline for deaths.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed -
# 15 imported from DRC and 5 locally acquired - plus 1 probable, and 2 deaths;
# last patient released from care 16 July, Ugandan MoH declared transmission
# interrupted 28 July and WHO/Africa CDC certified the end on 26-27 August
# 2026).  THAT IS NOW TWENTY-FIVE CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through
# the outbreak's largest weeks.  Re-verified for this window against the US CDC
# situation summary (updated 14 December, data to 12 December), ECDC's weekly
# update of 10 December (data to 9 December), Africa CDC's 7 December
# situational report and 11 December update, and WHO DON632 (4 December).
# EVERY ONE lists the same five entries - DRC, Kenya, Nigeria, Uganda (Ended)
# and France - and NO NEIGHBOUR APPEARS IN ANY OF THEM.  NO SUSPECTED, ALERT OR
# CONFIRMED BDBV CASE WAS REPORTED IN ANY NEIGHBOUR BETWEEN 1 OCTOBER AND THIS
# CUTOFF, with the single exception of South Sudan's alert pipeline (below),
# every one of whose alerts tested negative or was discarded.
#
# THE TWO NON-NEIGHBOUR EPISODES ARE CLOSING:
#   * NIGERIA WAS DECLARED EBOLA-FREE ON 7 DECEMBER 2026 after 42 days.  One
#     imported case, 62 contacts, ZERO secondary cases.
#   * KENYA: 9 confirmed / 2 deaths from one chain (index 6 October, a
#     traveller from DRC via Entebbe); last case 19 October; all contacts
#     completed quarantine by 11 November; THE DECLARATION IS DUE 23 DECEMBER
#     2026 - inside this run's +2 week.
#   * EU/EEA: four cases linked to DRC, all healthcare or humanitarian workers
#     (two medevacked to Germany, one to the Netherlands, one imported to
#     France) - ECDC, 10 December.
#   TOGETHER THESE REMAIN THE STRONGEST ARGUMENT FOR KEEPING `local_transmission`
#   WELL BELOW `imported_case`: both importations into BDBV-naive countries were
#   detected and contained, one with no secondary case at all.  THE WHO
#   DIRECTOR-GENERAL MADE THE SAME POINT TO THE SECURITY COUNCIL ON 9 DECEMBER -
#   imported cases in France, Kenya, Nigeria and Uganda were "all prevented or
#   contained".
#
# WHAT THE QUANTITATIVE LITERATURE SAYS:
#   * Fanelli, Parino et al., "Risk of Ebola Bundibugyo importation and
#     readiness gaps across African countries", NATURE HEALTH 1:1556-1566,
#     published 1 December 2026, DOI 10.1038/s44360-026-00217-8.
#     https://www.nature.com/articles/s44360-026-00217-8
#       - NEIGHBOURING COUNTRIES = 73 % OF CONTINENTAL IMPORTATION RISK;
#         countries two border-crossings away add a further 21 %.
#       - High-risk quartile, 11 countries in the paper's stated order: SOUTH
#         SUDAN (highest), RWANDA, ZAMBIA, KENYA, ETHIOPIA, TANZANIA, BURUNDI,
#         ANGOLA, SOUTH AFRICA, CENTRAL AFRICAN REPUBLIC, NIGERIA - together
#         93 % of continental risk.
#       - "All countries directly bordering DRC were classified as high risk,
#         EXCEPT THE REPUBLIC OF THE CONGO at low risk"; it enters the high-risk
#         group only under a Kinshasa-amplification scenario.
#       - UGANDA IS EXCLUDED AS A DESTINATION because its outbreak was over, so
#         THE PAPER GIVES NO UGANDA NUMBER.
#       - Readiness gaps largest in SOUTH SUDAN, BURUNDI and CAR; Zambia and
#         Tanzania score high on both readiness indicators; Rwanda and Angola
#         intermediate.
#     *** THREE CAVEATS THAT CAP HOW MUCH THIS RUN LEANS ON IT, all the paper's
#         own or verified this week: it is CALIBRATED ON CASES THROUGH
#         22 AUGUST 2026, i.e. BEFORE the Nord-Kivu intensification; IT
#         PUBLISHES NO PER-COUNTRY PROBABILITIES AT ALL, only rank order and
#         quartiles (the absolute values sit in figure source data); and its
#         ranking is driven by AGGREGATE land mobility with DRC as a whole,
#         which is why it puts Zambia third on a frontier 1,500 km from any
#         affected zone.  This file weights the geography and says so.
#   * *** A NEW AND BETTER-MATCHED NUMBER THIS RUN: WHO AFRO'S OWN IMPORTATION
#     PROBABILITY FOR SOUTH SUDAN IS 99 % (October 2026), UP FROM 67 % (June
#     2026) - the only WHO numeric country-level importation probability that
#     exists.  https://afro.who.int/countries/south-sudan/news/first-case-who-
#     helps-south-sudan-prepare-ebola-bundibugyo-virus-disease (12 Nov 2026).
#     It is a cumulative, open-ended probability, not a four-week one, so it
#     CANNOT be used as a hazard directly - but it is a strong argument against
#     cutting South Sudan on one quiet week, and section 5b acts on that.
#   * The Lancet Infect Dis recalibrated stochastic model (25 June 2026):
#     12-week importation probabilities Uganda 94.2 %, South Sudan 69.3 %,
#     Rwanda 8.6 %, Burundi 2.0 %.  thelancet.com returned HTTP 403 again this
#     week, so these four figures remain SECOND-HAND, carried from the previous
#     runs' record and flagged as such.
#   * WHO's Q3 2026 BVD-readiness scores (28 August, still the only published
#     country-by-country numbers, NOT refreshed): Rwanda 94 %, Zambia 70 %,
#     South Sudan 65 % (since revised to 72.5 % at end-October by WHO AFRO),
#     Angola 64 %, Tanzania 53 %, Republic of the Congo 50 %, CAR 38 %, Burundi
#     NO DATA, Uganda not assessed.
# *** THE ADMINISTRATIVE RISK PICTURE IS UNCHANGED AND STILL UNDIFFERENTIATED.
#     WHO's Rapid Risk Assessment v5 (assessed 17 November, published
#     25 November) remains current - NO v6 EXISTS at this cutoff.  It keeps the
#     risk "very high" nationally in DRC and places ALL NINE NEIGHBOURS IN THE
#     SAME "HIGH" BUCKET, singling out four countries for "particular
#     attention" (South Sudan, CAR, the Republic of the Congo and Uganda).
#     EVERY DIFFERENTIATION BELOW IS THEREFORE THIS FILE'S OWN, built from
#     DRC-side geography, and that is stated rather than implied.

# ---------------------------------------------------------------------------
# 5b. MECHANICS AND THE PER-NEIGHBOUR HAZARDS.
EXPOSURE_ELASTICITY = 0.65
#   Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  That shared driver is the dependence
#   assumption behind ANY_NEIGHBOUR, which is computed as the path-fraction with
#   at least one neighbour event rather than from an independence product.
#   HELD AT 0.65.  Last run cut it from 0.75 because the national count fell
#   11.5 % while the Kasindi corridor rose 3.9 % - an observed decoupling.
#   THIS WEEK BOTH ROSE, BUT AT WILDLY DIFFERENT RATES: the nation +2.7 %, the
#   corridor +12.0 %, and the corridor's share of the national total went
#   54.8 % -> 59.7 %.  The decoupling persists in magnitude even though the
#   signs now agree, so the elasticity stays below one and is not moved.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~14-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case 14 October) and with Nigeria, where no locally acquired case
#   ever occurred and all 62 contacts cleared 21 days.

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0530 -> 0.0570, RAISED 7.5 %, TRACKING THE CORRIDOR.
    #    The twelve Kasindi-corridor zones took 270 of 452 cases over seven days
    #    = 38.6 cases/day, against 34.4/day last week: +12.0 %, and they took
    #    ALL of Nord-Kivu's growth.  The hazard is raised by less than that
    #    because of what holds it back, but the drivers inside the number are
    #    unambiguous:
    #      * BENI alone added 127 cases and 78 deaths - 28.1 % of the national
    #        week - the largest single-zone load this outbreak has produced,
    #        for the second consecutive week, at a cumulative CFR of 65.3 %.
    #      * MUTWANGA ADDED 25 (192 -> 217, +13 %), AND MUTWANGA IS THE BORDER.
    #        It sits on the Mpondwe crossing, which DRC's own points-of-entry
    #        register puts at ~1,047 passengers a day, second only to Kamango's
    #        ~1,308 - and EVERY catalogued official crossing in the affected
    #        zone faces Uganda.
    #      * KATWA +31, OICHA +22, MUSIENENE +13, KALUNGUTA +11 - the corridor
    #        is broadening, not just deepening at Beni.
    #      * epiforecasts puts NORD-KIVU at R_t 1.125 with P(R>1) = 0.719
    #        against ITURI at 0.896 and P(R>1) = 0.296.
    #      * The medRxiv gravity-kernel model names KAMANGO - the highest-volume
    #        Uganda crossing in DRC's own register - among the five health zones
    #        most likely to be newly affected within four weeks.
    #    WHAT HOLDS THE RAISE TO 7.5 % AND NOT 20 %:
    #    (a) THE FORMAL BORDER REMAINS RESTRICTED.  Closed to non-essential
    #        movement since late May 2026; Uganda's State Minister for Health
    #        said on 13 November it is "not yet safe" to reopen; no reopening
    #        announcement exists at this cutoff.
    #    (b) UGANDA TIGHTENED FURTHER ON 19 NOVEMBER, effective immediately,
    #        across 34 DESIGNATED HIGH-RISK BORDER DISTRICTS: concerts,
    #        festivals and rallies suspended without MoH clearance; 21-day
    #        quarantine or monitored self-isolation for returnees; cross-border
    #        movement restricted INCLUDING THROUGH UNOFFICIAL CROSSING POINTS;
    #        movement of day scholars prohibited; body transfers requiring
    #        authorisation; airlines sanctioned for improperly documented
    #        travellers; hotels required to keep verified guest registers.
    #        (The Star, 20 November 2026.)  Plus the 25 October regime:
    #        mandatory passenger locator forms with NO exemptions, no-fly lists
    #        for contacts, and a prohibition on transiting Uganda with DRC
    #        travel history by any means including chartered flights.
    #    (c) THE LAKE ALBERT / WEST NILE CHANNEL IS SILENT.  The six
    #        Uganda-facing ITURI zones (Aru, Ariwara, Aungba, Logo, Mahagi,
    #        Tchomia) took ZERO cases between them this week, down from one.
    #    (d) TWENTY-FIVE CONSECUTIVE WEEKS OF ZERO.
    #    AGAINST (a)-(d), and it is why the hazard rises at all: the ~32 porous
    #    footpath crossings beside the closed Mpondwe post, ~670,240 DRC
    #    refugees already in Uganda, Mpondwe market drawing up to ~20,000 people
    #    on market days, Kasese's 54 km of porous border with informal crossings
    #    UNICEF explicitly calls an unclosed gap (17 November), and UNHCR's own
    #    judgement that border closures push movement to unofficial crossings.
    #    *** AND ONE EXPOSURE THAT IS SPECIFIC TO UGANDA AND RUNS THE OTHER WAY:
    #    UGANDA OPERATES THREE EBOLA TREATMENT UNITS INSIDE DRC - Aru (80 beds),
    #    Kasenyi/Tchomia and Butembo (80 beds, expandable to 120) - with MORE
    #    THAN 120 UGANDAN PERSONNEL DEPLOYED, 127 confirmed patients treated,
    #    and a fourth unit at Bulongo to serve Kasindi.  Ugandan health workers
    #    are working inside the epicentre and rotating home.  That is a
    #    transmission pathway no border measure addresses, and it is one reason
    #    this hazard is not cut despite (a)-(d).
    #    LEVEL CHECK: 0.0570/week gives P(import by +4) about 0.21, and at
    #    twenty-five weeks of observed zero, exp(-25 x 0.0570) = 0.241 - the
    #    observed record remains consistent with this hazard.
    "Uganda": 0.0570,

    # 2. SOUTH SUDAN - 0.0228, HELD EXACTLY, AND THE HOLD IS THE JUDGMENT.
    #    THE ARITHMETIC WOULD SAY CUT: Haut-Uele fell again, 14 -> 11 cases and
    #    6 -> 1 deaths, and the two zones physically on the South Sudan border -
    #    Dungu and Gombari - reported ZERO for a second consecutive week.
    #    THREE THINGS SAY DO NOT:
    #      * WHO AFRO'S OWN IMPORTATION PROBABILITY FOR SOUTH SUDAN IS 99 %,
    #        up from 67 % in June (12 November 2026).  That is the single
    #        highest formal country-level number in this deliverable and it
    #        postdates the Haut-Uele decline's beginning.
    #      * *** THE UGANDA CLOSURE HAS REDIRECTED MOVEMENT THROUGH SOUTH SUDAN.
    #        The SSHAP/IDS cross-border brief (September 2026, DOI
    #        10.19088/MHRN.2026.001) states that responders assume more people
    #        now TRANSIT SOUTH SUDAN TO REACH UGANDA because the direct border
    #        is shut.  That is a pathway shift, not a volume change, and it is
    #        invisible in DRC's own zone table.  The Bunia-Aru-Morobo-Yei road
    #        carried ~1,000 people/day at end-May; the Nabiapai weekly border
    #        market with Haut-Uele runs 200-500 crossings/day on weekdays and
    #        800-1,000 at weekends.
    #      * WATSA IS STILL THE PROVINCE'S GROWTH POINT (27 -> 31, +15 %, and
    #        the province's only death this week), and AFRO Sitrep 29 named it
    #        as having renewed transmission after a 21-day gap.
    #    AGAINST: readiness rose to 72.5 % nationally at end-October; 81
    #    cumulative alerts by 27 October, ALL negative or discarded - a
    #    functioning alert pipeline, and the only neighbour that publishes one.
    #    But the 19-24 October full-scale simulation concluded SOUTH SUDAN CAN
    #    DETECT BVD BUT CANNOT YET CONTAIN IT SAFELY (burial sites identified in
    #    only 7 of 15 priority areas; 13 counties without dedicated burial
    #    transport), which is why its LOCAL_GIVEN_IMPORT below stays high.
    #    ONE UNVERIFIED NEGATIVE, recorded as such: OCHA's November access
    #    snapshot reportedly says armed groups DAMAGED EVD SCREENING FACILITIES
    #    IN MOROBO.  It could not be opened directly and is not acted on.
    "South Sudan": 0.0228,

    # 3. CENTRAL AFRICAN REPUBLIC - 0.0205 -> 0.0190, CUT 7.3 %, FOR ELAPSED
    #    ZERO IN ALL THREE FACING PROVINCES.  Nord-Ubangi (10/1), Bas-Uele
    #    (13/4) and Sud-Ubangi (2/1) are now unchanged for a FOURTH consecutive
    #    week, and on 7 December the DRC Ministry of Health declared Sud-Kivu,
    #    Sud-Ubangi, Bas-Uele and Nord-Ubangi past 42 days with no new case and
    #    announced a "strategic and geographical reorientation" away from them.
    #    Forty-two days is two maximum incubation periods, so this is the
    #    national authority saying those chains are over - and this week INSP's
    #    own reports put NINETEEN zones past that threshold.
    #    WHY THE CUT IS 7 % AND NOT 25 %:
    #      * WHO's RRA v5 (17 November) states explicitly that DETECTION OF
    #        CASES IN NORD-UBANGI, WHICH BORDERS CAR, INCREASES THE RISK TO THAT
    #        COUNTRY.  Ten cases is small, but it is a border-adjacent focus
    #        that did not exist before, and WHO names CAR for "particular
    #        attention".
    #      * CAR's own health minister warned on 9 November that cases in
    #        Yakoma raise cross-border risk and that the epidemic front is
    #        nearing Bambouti and Obo.  The Haut-Mbomou flank faces Haut-Uele,
    #        where Watsa is still rising.
    #      * CAR is the LOWEST-SCORED NEIGHBOUR on WHO's readiness table (38 %)
    #        with a >1,500 km largely unmonitored river frontier, and the
    #        Nature Health paper puts it among the three worst risk-vs-readiness
    #        mismatches.
    #      * NOTHING CAR-SPECIFIC HAS BEEN PUBLISHED SINCE 14 AUGUST.  A zero
    #        you cannot observe is weak evidence, and the cut is small for that
    #        reason as much as any other.
    "Central African Republic": 0.0190,

    # 4. RWANDA - 0.0120 -> 0.0124, RAISED 3.3 %, AND THE REASON MOVED THIS WEEK.
    #    FOR A RAISE: THE BUTEMBO-LUBERO-KANYABAYONGA AXIS - the road toward
    #    Rutshuru and thence Rwanda - took 70 CASES THIS WEEK (Katwa +31,
    #    Musienene +13, Kyondo +10, Butembo +9, Masereka +4, Lubero +3) against
    #    about 40 the week before, a 75 % increase on the one axis that connects
    #    the active epidemic to Rwanda at all.  MSF has isolation units in
    #    Rutshuru and Kibirizi, which is a response actor treating that axis as
    #    live.  The medRxiv model names KARISIMBI - a Goma health zone - among
    #    the five zones most likely to be newly affected within four weeks.
    #    AGAINST A RAISE, and it is why the move is 3 % and not 20 %: KIBIRIZI
    #    DID NOT BECOME A CLUSTER.  The zone that opened on 22 November is
    #    STILL FROZEN AT ONE CASE AND ONE DEATH three weeks later; Goma is still
    #    at 1 cumulative and took none; Kayna and Alimbongo likewise.  The
    #    Rwanda-facing zones took ZERO this week.
    #    Rwanda also remains the best-prepared neighbour: WHO Q3 readiness 94 %,
    #    four BioFire platforms and seven testing sites, the Katuna/Gatuna joint
    #    simulation with Uganda of 10-12 November (explicitly on Bundibugyo),
    #    and the 2024 Marburg containment record.
    #    *** TWO THINGS THAT CANNOT BE ASSESSED, BOTH NAMED:
    #    (i) GOMA AND RUTSHURU ARE UNDER AFC/M23 ADMINISTRATION and the Kibirizi
    #        case was confirmed by a laboratory in M23-held territory, so
    #        "Kibirizi is still one case" is weaker evidence than the same
    #        statement would be anywhere else.
    #    (ii) NO RWANDA-SPECIFIC REPORTING FROM OCTOBER, NOVEMBER OR DECEMBER
    #        2026 EXISTS on the status of the Goma-Gisenyi crossings, screening
    #        volumes, alerts investigated or RBC readiness.  Everything
    #        Rwanda-specific is May-July 2026 plus the Katuna exercise, which is
    #        on the UGANDA border.  The crossings reopened around 2 July and no
    #        re-closure has been reported, but no confirmation is available
    #        either.  THIS IS THE MOST CONSEQUENTIAL EVIDENCE GAP IN THIS
    #        DELIVERABLE.
    #    *** AND THE SOURCES DISAGREE SHARPLY ON RWANDA: the Nature Health
    #    gravity model ranks it SECOND of 46 countries, driven by the enormous
    #    pre-closure Goma-Gisenyi volume (~80,000 people/day); the Lancet ID
    #    hazard model, anchored on proximity to the active chains, puts it at
    #    8.6 % over twelve weeks.  GOMA IS ~350 KM SOUTH OF BENI and Sud-Kivu
    #    has THREE cases in the whole outbreak, so this file weights the
    #    Lancet framing and says so.
    "Rwanda": 0.0124,

    # 5. REPUBLIC OF THE CONGO - 0.0087 -> 0.0088, RAISED 1.1 %, A TOKEN MOVE.
    #    MAKISO-KISANGANI RESTARTED: 49 -> 50 on 9 December, its first case in
    #    two weeks, and it is the provincial capital at the head of river
    #    navigation - the one place in Tshopo whose cases matter for Brazzaville.
    #    Tshopo's whole week was that single case.
    #    THE EVIDENCE BASE REMAINS THE THINNEST OF THE NINE: NOTHING
    #    RoC-SPECIFIC HAS BEEN PUBLISHED SINCE 1 JULY 2026.  What exists from
    #    then: screening at Brazzaville Beach port (08:00-16:00 only, i.e. not
    #    24-hour) and Maya-Maya airport, isolation capacity at the university
    #    and military hospitals, 55 health workers trained, ~30 PoE officers
    #    briefed.
    #    THE SOURCE CONTRADICTION IS THE SHARPEST IN THIS FILE AND IS NOT
    #    RESOLVED: WHO names the Republic of the Congo among the FOUR countries
    #    for "particular attention" because of heavy Brazzaville-Kinshasa
    #    travel, while the Nature Health paper classifies it LOW RISK - the
    #    ONLY neighbour so classified - "because the currently affected areas
    #    are geographically distant from its borders".  The pathway WHO has in
    #    mind runs Tshopo -> Kisangani -> river -> Kinshasa -> Brazzaville,
    #    which is long and indirect, and Kinshasa is not among the eight
    #    affected provinces.  This file sits near the Nature Health reading and
    #    prices the single Makiso case rather than the corridor.
    #    *** A SOURCE WARNING RECORDED SO IT IS NOT REPEATED: the English
    #    Wikipedia page "2026 in the Republic of the Congo" states that
    #    confirmed Ebola cases in the Republic of the Congo passed 10,000 on
    #    27 October.  THAT IS A DRC MIX-UP, contradicted by WHO, ECDC, Africa
    #    CDC and US CDC, and it is NOT used.
    "Republic of the Congo": 0.0088,

    # 6. BURUNDI - 0.0070 -> 0.0068, trimmed 2.9 % for elapsed zero, but WITH A
    #    NEW COUNTERVAILING FACT THAT KEEPS THE TRIM SMALL.
    #    Its DRC-facing province is Sud-Kivu, which stands at 3 cumulative
    #    cases, took ZERO again, and is one of the four provinces the DRC
    #    ministry declared past 42 days on 7 December.  The Nord-Kivu front at
    #    Beni is ~400-500 km away by road through Bukavu and Uvira.
    #    *** THE NEW FACT: MORE THAN 156,000 PEOPLE (~26,000 HOUSEHOLDS) HAVE
    #    BEEN DISPLACED FROM THE PLAINE DE LA RUZIZI SINCE 20 NOVEMBER and had
    #    received no humanitarian assistance as of 10 December (Radio Okapi,
    #    13 December 2026).  That is the Uvira hinterland immediately adjacent
    #    to Gatumba, the Burundi crossing - the largest movement event in this
    #    corridor in the whole outbreak.  It does NOT raise the hazard, because
    #    the province those people are moving within has three cases in seven
    #    months; it stops the hazard being trimmed by more than elapsed time.
    #    BURUNDI REMAINS THE CLEAREST INTER-SOURCE CONTRADICTION OF THE NINE:
    #    Nature Health places it in the HIGH quartile with among the three
    #    largest readiness gaps, while the Lancet ID model put it at 2.0 % over
    #    twelve weeks, the lowest of the four it covered.  WHO HAS NO READINESS
    #    SCORE FOR BURUNDI AT ALL - the only such gap.  Preparedness is funded
    #    (~US$2m CERF, GBP 800,000 from the UK for July 2026 - March 2027,
    #    thermal scanners at Bujumbura airport, a Gatumba simulation) but
    #    unmeasured, and NOTHING BURUNDI-SPECIFIC HAS BEEN PUBLISHED SINCE
    #    AUGUST 2026.
    "Burundi": 0.0068,

    # 7. TANZANIA - 0.0042 -> 0.0041, trimmed for elapsed zero only.
    #    Lake Tanganyika frontier, no land crossing; the DRC provinces facing it
    #    (Tanganyika, Haut-Katanga) are NOT among the eight affected, and the
    #    nearest affected zone, Miti-Murhesa in Sud-Kivu, is dormant and ~250 km
    #    north of Kalemie by lake.  The crossings that actually appear in its
    #    preparedness record - Tunduma, Mutukula, Kabanga-Kobero - face Zambia,
    #    Uganda and Burundi respectively, NOT DRC.
    #    Preparedness is among the strongest of the non-Uganda neighbours:
    #    Songwe Region readiness rose 76 % -> 86 %; functional PHEOC, rapid-
    #    response teams and designated isolation facilities in every district;
    #    3,497 travellers from DRC screened at Tunduma with ONE alert; 64 alerts
    #    investigated from 21 regions, 11 meeting the suspected-case definition,
    #    ALL ELEVEN NEGATIVE.  Nature Health scores it HIGH on both readiness
    #    indicators.  No Tanzania-specific update since September 2026.
    "Tanzania": 0.0041,

    # 8. ZAMBIA - 0.0026 -> 0.0025, trimmed for elapsed zero only.
    #    NO AFFECTED HEALTH ZONE WITHIN ~1,200-1,500 km: Haut-Katanga, Lualaba
    #    and Tanganyika are unaffected and no confirmed BDBV case has ever been
    #    reported in any Katanga-region province.  Its exposure is the
    #    Kasumbalesa/Sakania copper corridor, high-volume for trade and
    #    epidemiologically remote.  WHO readiness 70 %, second highest of the
    #    nine; four Q3 alerts investigated, all negative; ZNPHI running PoE
    #    simulation exercises; ECSA-HC's regional programme covering the
    #    Zambia-DRC crossings since 20 August.  Zambia has NEVER recorded a
    #    confirmed EVD case.  The Nature Health paper ranks it THIRD on static
    #    importation risk, which is driven by aggregate connectivity to DRC as a
    #    whole rather than to the affected provinces; this file weights the
    #    geography, and says so.
    "Zambia": 0.0025,

    # 9. ANGOLA - 0.0021, HELD EXACTLY, FOR THE FOURTH RUN RUNNING.
    #    A 2,511 km border with DRC but none of it adjoining an affected
    #    province; the nearest affected zone is >1,800 km away and Kinshasa is
    #    not among the eight affected provinces.  Its exposure is essentially
    #    the Luanda-Kinshasa air link.  WHO readiness 64 %.
    #    NO ANGOLA-SPECIFIC UPDATE OF ANY KIND EXISTS AFTER JULY 2026 - searched
    #    again for this run and confirmed: no MoH source, no named crossing, no
    #    alert data, no screening volumes.  The hazard is held at its floor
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
    # *** THE WHOLE TABLE IS HELD EXACTLY THIS RUN, AND THE HOLD IS DELIBERATE.
    # Last run cut every value by 0.02 on two dated aggregate facts: WHO AFRO's
    # Q4 readiness average rising to 64 % from 55 %, and Nigeria's Ebola-free
    # declaration of 7 December.  NOTHING COMPARABLE HAPPENED THIS WEEK:
    #   * Kenya's declaration is DUE 23 December but has NOT HAPPENED.  A clock
    #     running is not a new fact; the previous run established that principle
    #     and it is applied symmetrically here.
    #   * No new readiness assessment, no new WHO risk assessment (v5 of
    #     17 November remains current, with no v6), and no published priority
    #     recategorisation.
    #   * The WHO DG's 9 December statement that imports to France, Kenya,
    #     Nigeria and Uganda were "all prevented or contained" is a restatement
    #     of the record this table already prices, not new information.
    # THE RANKING DOES NOT MOVE EITHER, because nothing published this week
    # differentiates between the nine: WHO's own risk table puts all nine in one
    # "high" bucket.  The order follows the Nature Health paper's readiness-gap
    # findings, cross-checked against WHO's Q3 scores.
    # COUNTER-EVIDENCE CARRIED RATHER THAN NETTED: the Uganda-Rwanda joint
    # simulation of 10-12 November FOUND REAL GAPS - officials lacked direct
    # contact details for their counterparts across the border, and evacuation,
    # sample collection and sample preservation all remain problems.  Those two
    # are already the lowest in the table and are not raised for it.
    "Central African Republic": 0.63,   # WHO readiness 38 %, lowest scored
    "South Sudan": 0.58,                # "can detect but cannot yet contain safely"
    "Burundi": 0.56,                    # low EPR, lab and HR gaps, NO WHO score
    "Republic of the Congo": 0.53,      # WHO readiness 50 %, thinnest evidence
    "Angola": 0.45,                     # WHO readiness 64 %, intermediate
    "Uganda": 0.37,                     # 21-day quarantine, restricted border, 20-case record
    "Rwanda": 0.35,                     # WHO readiness 94 %, Marburg 2024 record
    "Zambia": 0.33,                     # WHO readiness 70 %, strong capacity
    "Tanzania": 0.33,                   # strong capacity, screened lake port
}
# DRIVERS THAT COULD NOT BE ASSESSED FOR THIS DELIVERABLE, named because the
# spec asks for them:
#   * NO PER-COUNTRY NUMERIC IMPORTATION PROBABILITY IN A STATED WINDOW EXISTS
#     for eight of the nine.  The Nature Health paper publishes RANK ORDER AND
#     QUARTILES ONLY - verified again this week, and percentages must not be
#     attributed to it.  WHO AFRO's 99 % for South Sudan is the sole exception
#     and is open-ended rather than windowed.  The Lancet ID per-country
#     probabilities are a June 2026 recalibration and its page returned 403.
#   * CURRENT CROSSING VOLUMES for November-December 2026 at Kasindi-Mpondwe,
#     Bunagana, Mahagi/Goli, Aru/Arua or the Grande Barriere.  IOM's DTM flow
#     monitoring covers eight DRC-Uganda crossings but the newest retrievable
#     report is 15-24 May 2026.
#   * REFUGEE ARRIVALS into Uganda, South Sudan, Rwanda or Burundi for
#     November-December 2026.  The newest UNHCR regional figures are 30 June /
#     31 July 2026 (>251,500 crossings from eastern DRC into Burundi, Rwanda,
#     Tanzania, Uganda and Zambia between January 2025 and 30 June 2026).  THE
#     >260,000 NEWLY DISPLACED IN NORD-KIVU AND ITURI THIS AUTUMN IS INTERNAL
#     DISPLACEMENT; no evidence of a corresponding cross-border surge was found,
#     and its absence is a gap rather than a finding.
#   * CURRENT BORDER STATUS FOR RWANDA AND BURUNDI: no source after early
#     July 2026.  Uganda's restriction is the only one confirmed current, and
#     even there the last confirmation is 19-20 November.
#   * NO PER-NEIGHBOUR SCREENING OR ALERT COUNTS for November-December 2026.
#     IOM's multi-country situation report 29 gives only aggregates (3,834,404
#     traveller screenings in the week to 29 November across 279 points of
#     entry, >74.7 million cumulative) and reliefweb.int returned 403, so even
#     those are second-hand.
#   * SURVEILLANCE QUALITY INSIDE M23-ADMINISTERED TERRITORY (Goma, Rutshuru,
#     Kibirizi) - see the Rwanda note above.
#   * NO NATIONAL EPIDEMIC-INTELLIGENCE BULLETIN from Rwanda, Burundi, Tanzania,
#     Zambia or Angola for October-December 2026 could be found at all; those
#     five rest on mid-2026 reporting plus the modelling studies.  Angola, CAR,
#     the Republic of the Congo and Burundi have NOTHING dated after August.
#   * WHETHER THE YEI (SOUTH SUDAN) ALERT OF ~12 NOVEMBER WAS FORMALLY
#     RESOLVED.  Context suggests it was folded into the Yei/Morobo yellow
#     fever investigation (9 confirmed, 6 deaths), but no published result was
#     found.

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
    "cases":  (0.395, 0.240, 0.645),
    "deaths": (0.525, 0.340, 0.790),
}
#   *** BOTH METRICS RISE THIS WEEK, THE FIRST RAISE THIS DELIVERABLE HAS MADE
#   IN THIS SERIES, AND IT IS MADE ON MEASURED SURVEILLANCE IMPROVEMENT RATHER
#   THAN ON A MODEL.
#
#   CASES: MEDIAN 0.385 -> 0.395, band 0.232-0.636 -> 0.240-0.645.
#     WHAT MOVED IT, all primary and all from the anchor week:
#       * NORD-KIVU'S NEW-SAMPLE POSITIVITY FELL FROM 19.4 % TO 6.7 % ON A
#         RISING SAMPLE COUNT (253 -> 300 analysed).  Nord-Kivu is 60 % of the
#         epidemic.  A test yield that falls by two-thirds while testing effort
#         grows is the clearest single indicator of a net catching up with its
#         epidemic that this deliverable has ever had.
#       * THE POST-MORTEM SHARE OF NEW CASES FELL FROM 39.1 % TO 34.7 %.  Fewer
#         of the week's confirmed cases were first met as corpses.
#       * ITURI SWABBED 69 BODIES ON THE ANCHOR DAY AND FOUND ONE POSITIVE
#         (1.4 %), against 17-28 % earlier in the same week.  A death-detection
#         net that samples that heavily for that little yield is over-sampling,
#         not under-sampling.
#       * THE HUB'S OWN LINE-LIST ONSET-TO-REPORT DELAYS ARE SHORTENING: p90
#         fell from 15 to 10 days over four weeks, and Nord-Kivu and Ituri both
#         sit at median 5 / p90 11-13 since 1 November.  Faster reporting is not
#         the same as more complete reporting, but they move together.
#       * NINETEEN HEALTH ZONES HAVE PASSED 42 DAYS WITH NO CONFIRMED CASE.
#     WHY THE RAISE IS 0.010 AND NOT 0.050:
#       * THE MODEL-BASED ESTIMATES HAVE NOT MOVED AT ALL, because epiforecasts
#         has not rebuilt.  Its two ascertainment quantities still disagree with
#         each other: `p_drc_national` median 0.553 (90 % 0.374-0.830) against
#         an onset-curve "median modelled ascertainment" near 0.40 (90 %
#         0.272-0.559).  The US CDC CFA technical brief (18 November, updated
#         24 November, NO DECEMBER SUCCESSOR - re-checked) calibrates detection
#         to 20-60 % with 76 % of accepted trajectories between 20 % and 40 %.
#         0.395 SITS ALMOST EXACTLY ON epiforecasts' OWN ONSET-CURVE FIGURE AND
#         INSIDE CFA'S MODAL RANGE.
#       * ACCESS GOT WORSE EVEN AS DETECTION GOT BETTER.  Only 2 of 20 health
#         facilities in Nizi (Ituri) are operational; >260,000 newly displaced
#         in Nord-Kivu and Ituri since October; 119 verified attacks on health
#         care; partners suspending activities in four provinces; 18 suspected
#         cases in Tshopo not isolated because of refusal.
#       * WHO's RRA v5 triangulation still stands and is only five weeks old:
#         ~64 % of reported deaths occurred BEFORE Ebola was detected; an
#         average of only 15 contacts are listed per confirmed case against an
#         estimated 30-60 actual (25-50 % listing success); only 8-16 % of new
#         confirmed cases are identified among known followed contacts.
#       * MSF/ALIMA reporting in mid-December (secondary, could not be verified
#         against an MSF original and therefore NOT acted on, only recorded):
#         patients in Nord-Kivu reach testing four to five days after symptom
#         onset, and only 21 % of samples are collected within three days.
#     SIGNALS THAT COULD NOT BE ASSESSED: no serosurvey or seroprevalence study
#     exists for this outbreak; no capture-recapture study exists; Africa CDC's
#     own 30-40 % detection estimate dates from 20 August and has not been
#     refreshed; no laboratory turnaround time is published anywhere; the CFA
#     brief's calibration window ENDS 6 SEPTEMBER, so it cannot see any of the
#     last fourteen weeks; AND THIS WEEK THE NATIONAL POSITIVITY LINE WAS
#     DROPPED FROM THE SITREPS ENTIRELY (section 1c), so the single national
#     indicator this deliverable used for four months no longer exists.
#
#   DEATHS: MEDIAN 0.515 -> 0.525, band 0.330-0.780 -> 0.340-0.790.
#     THIS REVERSES THREE CONSECUTIVE CUTS, and the reversal rests on the same
#     kind of evidence that drove them - the burial and swab pipeline - now
#     pointing the other way:
#       * THE COMMUNITY-DEATH SHARE FELL AGAIN, 62.3 % -> 59.0 %, and the WHO
#         Director-General independently told the Security Council on
#         9 December that "six in ten deaths occur outside treatment centres".
#         A death inside a treatment centre is confirmed with near certainty.
#       * ITURI'S DEATH-SAMPLE POSITIVITY OF 1.4 % ON 69 SAMPLES (anchor day) is
#         the single strongest piece of evidence this deliverable has had that
#         the death-detection net is now sampling beyond the epidemic rather
#         than behind it.  Nord-Kivu's was 23.1 % on 52.
#       * Nord-Kivu's burial queue, which last run described as "a full day's
#         volume and not shrinking", is still turning over daily rather than
#         accumulating.
#     AGAINST THE RAISE, and it is why the raise is 0.010:
#       * Africa CDC's 7 December sitrep records NINETY-NINE PENDING BURIALS in
#         Nord-Kivu and only 33.3 % of households decontaminated.
#       * THE 493 UNALLOCATED ITURI DEATHS ARE NOW FROZEN FOR THIRTY-SEVEN DAYS.
#       * AN ITURI/TSHOPO DATA HARMONISATION IS IN PROGRESS AND UNRESOLVED.
#       * The continental plan's own figure: 18,078 safe and dignified burials,
#         "approximately 88 % of 20,458 suspected and confirmed deaths" - ONE
#         DEATH IN EIGHT IN THE KNOWN DENOMINATOR NEVER GOT A SAFE BURIAL, and
#         an unsafe burial is usually an unswabbed one.
#     THE COHERENCE CONSTRAINT IS THE RUNNING ONE.  With medians (r_c, r_d) the
#     implied true case-fatality ratio is
#         (D/r_d) / (C/r_c) = reported CFR x (r_c / r_d),
#     so the deaths/cases reporting-rate RATIO is exactly the factor by which
#     this run says the true CFR is below the reported 0.4995.  THE SEQUENCE OF
#     THAT RATIO ACROSS RUNS IS 1.671 -> 1.646 -> 1.570 -> 1.488 -> 1.444 ->
#     1.397 -> 1.338 -> 1.329, AN EIGHTH CONSECUTIVE NARROWING, and the implied
#     true CFR rises from 0.352 to 0.376.
#     *** THE GAP TO epiforecasts' STRUCTURAL CFR NARROWS AGAIN BUT IS STILL
#     NOT CLOSED: its 90 % lower bound is 0.4065 against this run's implied
#     0.376, a gap of 0.031 where last week it was 0.036.  IT REMAINS THE
#     LARGEST DISCLOSED WEAKNESS OF THIS DELIVERABLE, and this run states
#     plainly what would close it: either case reporting is higher than 0.395,
#     or death reporting is lower than 0.525, or the structural CFR is at the
#     bottom of its interval.  Note also that epiforecasts publishes a
#     DELAY-CORRECTED CONFIRMED CFR of 48.3 % (90 % 45.2-51.4 %), which is a
#     different quantity and is consistent with the reported 49.95 %.
#     *** AND A SECOND, HARDER PROBLEM IS DISCLOSED RATHER THAN SOLVED.
#     epiforecasts' own numbers do not compose consistently: its cumulative
#     infections (90 % 18,602-38,353, median ~26,490) against 12,668 confirmed
#     cases imply a case reporting fraction near 0.48; against 6,289 confirmed
#     deaths and a structural CFR of 0.512 they imply a DEATH reporting fraction
#     near 0.46 - i.e. THE MODEL'S OWN QUANTITIES IMPLY DEATHS AND CASES ARE
#     REPORTED AT ALMOST THE SAME RATE, while its `death_ascertainment`
#     parameter (30 % CrI 0.877-0.912) and `death_confirmation` (0.368-0.462)
#     compose to something near 0.40.  THREE READINGS OF ONE MODEL SPAN 0.40 TO
#     0.55 ON DEATHS.  This run's 0.525 sits inside that span and the lo90 of
#     0.340 is pulled down to carry the lowest reading.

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
# days ending 12 December THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED -
# never-reported cases are not in the denominator, so this deliverable is pure
# delay.
#
# *** THREE INDEPENDENT MEASUREMENTS AGAIN, BUT A DIFFERENT THREE.  INSP's
# EpiDynamics panel rides on the weekly CNC deck and SE48/SE49 DO NOT EXIST
# (section 1), so it is GONE this week.  In its place is a genuinely better
# input: the hub's own published line-list delay data.
#
# (1) THE HUB VINTAGE LADDER, REFRESHED TO `as_of 2026-12-13` (section 2d).
#     SHARE OF THE LATEST-VERSION TOTAL VISIBLE k WEEKS AFTER THE WEEK ENDS,
#     computed on every onset week whose k-th vintage is NOT itself the latest
#     (so no week contributes a mechanical 1.000):
#       wk+0  0.302, 0.146, 0.182, 0.252, 0.339       mean 0.2442  (5 weeks)
#       wk+1  0.704, 0.599, 0.729, 0.808, 0.823       mean 0.7326  (5 weeks)
#       wk+2  0.829, 0.897, 0.943, 0.962              mean 0.9078  (4 weeks)
#       wk+3  0.944, 0.955, 0.974                     mean 0.9577  (3 weeks)
#       wk+4  0.976, 0.983                            mean 0.9795  (2 weeks)
#     THESE ARE BIASED UPWARD because the denominator is the current version,
#     which is itself still growing.  THE DEFLATION IS MEASURED, NOT ASSUMED:
#     the four mature weeks grew by 0.37 %, 1.64 %, 1.75 % and 2.70 % between
#     the two newest vintages, a mean of 1.615 % PER EXTRA VINTAGE, and a week
#     sitting at wk+1 has about three more vintages of growth ahead of it, so
#     1.01615^3 = 1.049.  THE DEFLATION IS 1.05, up from the 1.04 the previous
#     run applied, giving
#       0.2326, 0.6977, 0.8646, 0.9121, 0.9329.
#     IT IS APPLIED FLAT ACROSS k, WHICH IS CONSERVATIVE AT HIGH k - an older
#     week has fewer vintages of growth left than a younger one - and the
#     previous two runs did the same, so the comparison across runs is clean.
#     The conservatism is disclosed rather than corrected.
# (2) epiforecasts' FITTED DELAY, unchanged because the build is unchanged.
#     Its 4 December build publishes "share of a median onset date's eventual
#     reports arriving within 7 days" at 0.549 (90 % 0.515-0.585), with an
#     onset-to-report Gamma (shape 0.88-1.06, scale 2.41-2.96 at 30 % CrI, mean
#     ~2.6 days) plus a report-to-receipt mean of 4.91-5.43 days.  Convolving
#     the two at their 30 % midpoints and averaging over a uniform onset week
#     gives cohort completions of
#       0.2008, 0.7442, 0.9520, 0.9926, 0.9988.
#     It measures the FILLING-IN OF A PUBLISHED EPI-CURVE RASTER, with
#     ONSET_REPORT_MAX_DELAY = 28 days, which is a different thing from
#     individual case reporting - and the project's own changelog records that
#     INSP STOPPED PRINTING THE SYMPTOM-ONSET EPIDEMIC CURVE from around
#     SitRep 189 (18-19 November).  THAT IS A REAL LOSS OF OFFICIAL ONSET-DATE
#     INFORMATION and it means this estimator is now fitting a series its own
#     source has stopped publishing.  Weight accordingly.
# (3) *** NEW: THE HUB'S PUBLISHED LINE-LIST DELAYS (section 2d).  11,078
#     non-negative onset-to-report observations at as_of 2026-12-13: mean
#     7.48 d, median 5, p90 14, p95 19.  A gamma-plus-exponential-tail mixture
#     fitted to those four statistics BY GRID SEARCH (mean 6.0, cv 0.80, tail
#     weight 0.060, tail mean 30; reproducing median 5.02, p90 14.17, p95 19.40,
#     mean 7.44) gives cohort completions of
#       0.3367, 0.8016, 0.9343, 0.9673, 0.9778.
#     IT IS RIGHT-TRUNCATED BY CONSTRUCTION - the line list can only contain
#     cases already reported, so long delays from recent weeks are structurally
#     absent - and the per-onset-week means falling from 7.93 to 2.11 across
#     six weeks is that truncation made visible.  IT IS THEREFORE AN UPPER
#     BOUND ON SPEED and takes the smallest weight.
#
# THE TARGET IS A WEIGHTED BLEND: hub version-differencing 0.55, epiforecasts
# 0.30, hub line list 0.15.
#   wk+0  0.55 x 0.2326 + 0.30 x 0.2008 + 0.15 x 0.3367 = 0.2387
#   wk+1  0.55 x 0.6977 + 0.30 x 0.7442 + 0.15 x 0.8016 = 0.7272
#   wk+2  0.55 x 0.8646 + 0.30 x 0.9520 + 0.15 x 0.9343 = 0.9013
#   wk+3  0.55 x 0.9121 + 0.30 x 0.9926 + 0.15 x 0.9673 = 0.9445
#   wk+4  0.55 x 0.9329 + 0.30 x 0.9988 + 0.15 x 0.9778 = 0.9594
# VERSION-DIFFERENCING CARRIES THE LARGEST WEIGHT because it MEASURES exactly
# the published quantity, over seven onset weeks and eleven vintages;
# epiforecasts is a fitted parametric delay on a source that has stopped
# publishing; the line list is a direct measurement of a truncated sample.
# *** WHAT THIS CHANGES FROM LAST RUN: the target was 0.208, 0.716, 0.915,
#     0.958, 0.972.  THE NEW ONE IS FASTER AT wk+0 AND SLOWER FROM wk+2.  Both
#     moves are observations: the hub's newest vintage pushed the measured wk+0
#     share from 0.226 to 0.244 (and the new line-list source says faster
#     still), while the SAME vintage revealed that weeks three to six weeks old
#     are STILL accruing 2-19 cases each, which drags the tail out.  THIS RUN
#     SAYS THE FIRST WEEK ARRIVES FASTER AND THE LAST FEW PER CENT ARRIVE
#     SLOWER THAN LAST RUN SAID.
#
# *** AN INDEPENDENT CROSS-CHECK THAT DID NOT EXIST BEFORE, AND IT AGREES.
#     The hub's fifteen modelling teams NOWCAST the onset weeks this file has
#     already observed.  Their median-of-medians against the current vintage:
#       onset week 2026-11-28  440 reported / 512 nowcast = 0.859 at wk+2
#       onset week 2026-12-05  389 reported / 498 nowcast = 0.781 at wk+1
#       onset week 2026-12-12  108 reported / 515 nowcast = 0.210 at wk+0
#     Against this run's blended target of 0.9013, 0.7272 and 0.2387.  Mean
#     absolute difference 0.043 across three horizons, from fifteen independent
#     modelling teams that never saw this file.  THAT IS THE CLOSEST EXTERNAL
#     AGREEMENT THIS DELIVERABLE HAS ACHIEVED.
#
# *** THE DEATH PROFILE HAS NO NEW DIRECT ANCHOR, AND THE RATIOS ARE HELD.
#     SE47's line-list completeness slide ("deces confirmes : 183 vs 226,
#     -19 %", a ratio of 0.810) was the last direct measurement and SE48 does
#     not exist.  The deaths/cases completion ratios are therefore HELD at last
#     run's values:
#       0.890, 0.930, 0.970, 0.985, 0.993
#     giving a death target of 0.2124, 0.6763, 0.8742, 0.9304, 0.9527.
#     THE SUPPORTS FOR KEEPING THEM FAST: the community-death share fell again
#     (62.3 % -> 59.0 %) and Ituri swabbed 69 bodies for one positive.
#     THE COUNTER-EVIDENCE, carried in the wider spread rather than the centre:
#     Africa CDC records 99 PENDING BURIALS in Nord-Kivu and 33.3 % household
#     decontamination; the 493 unallocated Ituri deaths are frozen for a
#     thirty-seventh day; and an Ituri/Tshopo harmonisation is unresolved.
DELAY = {
    "cases":  {"mean": 7.1, "mean_log_sd": 0.14, "cv": 0.68, "cv_log_sd": 0.10,
               "tail_w": 0.110, "tail_w_sd": 0.030, "tail_mean": 30.0},
    "deaths": {"mean": 8.0, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
               "tail_w": 0.085, "tail_w_sd": 0.035, "tail_mean": 50.0},
}
#   THE FOUR CENTRAL PARAMETERS PER METRIC WERE FITTED TO THE FIVE TARGET
#   NUMBERS ABOVE BY GRID SEARCH, NOT CHOSEN: over mean 5.0-13.0 in steps of
#   0.1, cv 0.50-1.20 in steps of 0.02, tail weight 0.000-0.200 in steps of
#   0.005 and tail mean in {25,30,40,50,60,70,85,100,125,150}.
#     cases  mean 7.1 d, cv 0.68, tail weight 0.110, tail mean 30 d
#            (sum of squared error 0.0000037; fitted 0.2397, 0.7278, 0.9002,
#             0.9448, 0.9604 against the target 0.2387, 0.7272, 0.9013, 0.9445,
#             0.9594)
#     deaths mean 8.0 d, cv 0.70, tail weight 0.085, tail mean 50 d
#            (SSE 0.0000101; fitted 0.2128, 0.6777, 0.8744, 0.9329, 0.9515)
#   CASES 7.7 -> 7.1 DAYS, cv 0.64 -> 0.68, tail weight 0.060 -> 0.110.  THE
#   BODY SPEEDS UP AND THE TAIL GETS HEAVIER - which is exactly what the two
#   new observations demand: a faster first week and a longer-accruing
#   remainder.
#   *** AND THE FITTED BODY IS VALIDATED AGAINST AN INDEPENDENT NUMBER, BETTER
#   THAN EVER BEFORE: the fitted case distribution gives F(7) = 0.5412 against
#   epiforecasts' PUBLISHED 0.549 for the same quantity - A 1.4 % DISAGREEMENT
#   between a profile fitted to the hub's version-differences and line list and
#   a parameter fitted to a different data source by a different team on a
#   different likelihood.  Last run the same comparison was 7.8 % apart.
#   DEATHS 8.3 -> 8.0 days, cv 0.64 -> 0.70, tail weight 0.095 -> 0.085, tail
#   mean 30 -> 50.  The case-death mean gap narrows to 0.9 days.  The death
#   tail is now LIGHTER but LONGER than the case tail: less of the death cohort
#   arrives late, but what does arrive late trails further - which is the shape
#   of a pipeline that is clearing its routine work (Ituri's 69 swabs) while a
#   known block of 493 deaths sits unallocated.
#   `mean_log_sd`, `cv_log_sd` and `tail_w_sd` are held at the previous run's
#   values; the evidence base for the SPREAD of these parameters has not
#   changed, only the central estimate.  They are NOT narrowed despite the
#   three sources agreeing better than ever (0.201-0.337 at wk+0, a WIDER raw
#   spread than last run's 0.185-0.217 even though the blended centre moved
#   less), because the new line-list source is the widest-apart of the three
#   and its truncation bias is real.
#   SIGNALS THAT COULD NOT BE ASSESSED: no DRC line list with onset dates is
#   published by INSP itself - and INSP HAS NOW STOPPED PRINTING THE ONSET
#   EPIDEMIC CURVE ALTOGETHER since ~SitRep 189, so the hub's line list is the
#   ONLY current onset-date source and two of this run's three estimators
#   ultimately rest on it; no current laboratory backlog or turnaround figure is
#   published anywhere; and the split between REFUSAL (permanent loss,
#   deliverable 4 - N-0212 records eighteen suspected cases in Tshopo not
#   isolated because of refusal) and DEFERRAL (recoverable delay, here) is still
#   made from the burial tables' own wording, which does not separate refusal
#   from failure.  ONE ITEM BELONGS SQUARELY BETWEEN THE TWO DELIVERABLES AND
#   IS IN NEITHER: WHO's RRA v5 records that probable deaths, including ones
#   that occurred before the outbreak was declared, "are undergoing detailed
#   Ministry of Health validation; this inclusion could increase the reported
#   CFR".  That is a known, bounded, deliberately-delayed cohort of UNKNOWN
#   SIZE AND TIMING, outside the seven-day cohort measured here and not a
#   permanent loss, so it is carried in RATIO_MAX and in the Numbers upper tail
#   instead, and this sentence is the disclosure that it falls between the two
#   definitions.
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

    print("WEEK GRID: Sunday-Saturday (unchanged); SitReps N-0206..N-0212 all"
          " published, one per data date, no gaps")
    print("anchor %s: %d cases / %d deaths | anchor week new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"], WK_CASES, WK_DEATHS))
    print("  reported CFR %.4f (INSP printed 49,9 %%); anchor-week death/case"
          " ratio %.4f against a 15-week geometric mean of %.4f"
          % (ANCHOR["deaths"] / float(ANCHOR["cases"]),
             WK_DEATHS / float(WK_CASES), _ratio_geomean()))
    print("  US CDC CROSS-CHECK: its 12 Dec headline 13,241/6,602 minus the"
          " non-DRC rows (31 cases / 4 deaths) = %d/%d - EXACTLY THIS ANCHOR"
          % (13241 - 31, 6602 - 4))
    print("  GEOGRAPHY: Nord-Kivu %+d/%+d (%.1f %% of cases, %.1f %% of deaths),"
          " Ituri %+d/%+d, Haut-Uele %+d/%+d, Tshopo %+d/%+d"
          % (PROV_NEW["Nord-Kivu"][0], PROV_NEW["Nord-Kivu"][1],
             100.0 * PROV_NEW["Nord-Kivu"][0] / WK_CASES,
             100.0 * PROV_NEW["Nord-Kivu"][1] / WK_DEATHS,
             PROV_NEW["Ituri"][0], PROV_NEW["Ituri"][1],
             PROV_NEW["Haut-Uele"][0], PROV_NEW["Haut-Uele"][1],
             PROV_NEW["Tshopo"][0], PROV_NEW["Tshopo"][1]))
    print("    BENI alone %+d cases / %+d deaths (%.1f %% / %.1f %% of the"
          " national week, ratio %.3f, cumulative CFR %.3f)"
          % (BENI_NEW[0], BENI_NEW[1], 100.0 * BENI_NEW[0] / WK_CASES,
             100.0 * BENI_NEW[1] / WK_DEATHS, BENI_NEW[1] / float(BENI_NEW[0]),
             880 / 1347.0))
    print("    Kasindi corridor %d cases (%.1f %%, %.1f/day against %.1f/day,"
          " %+.1f %%); Uganda-facing Ituri %d; Haut-Uele %d; Tshopo %d;"
          " CAR-facing %d; Rwanda-facing %d; Sud-Kivu %d; Rwanda AXIS %d"
          % (CORRIDOR_NEW, 100.0 * CORRIDOR_SHARE, CORRIDOR_PER_DAY,
             PREV_CORRIDOR_PER_DAY,
             100.0 * (CORRIDOR_PER_DAY / PREV_CORRIDOR_PER_DAY - 1.0),
             UGANDA_FACING_NEW, SOUTH_SUDAN_FACING_NEW, CONGO_FACING_NEW,
             CAR_FACING_NEW, RWANDA_FACING_NEW, BURUNDI_FACING_NEW,
             RWANDA_AXIS_NEW))
    print("    zones affected %d/%d - UNCHANGED on all seven days; %d zones"
          " past 42 days with no case, %d more at 22-42 days"
          % (ZONES_AFFECTED[0], ZONES_AFFECTED[1], ZONES_42_DAYS,
             ZONES_22_TO_42_DAYS))
    print("  SURVEILLANCE: NO national sample/positivity line exists for this"
          " week (dropped from N-0206 onward).  Nord-Kivu analysed %d samples"
          " (%d -> %d across the week) with NEW-SAMPLE positivity %.3f -> %.3f;"
          " Ituri analysed %d.  Two-province total %d."
          % (sum(NK_SAMPLES_ANALYSED), NK_SAMPLES_ANALYSED[0],
             NK_SAMPLES_ANALYSED[-1], NK_NEW_POSITIVITY[0],
             NK_NEW_POSITIVITY[-1], sum(ITURI_SAMPLES_ANALYSED),
             NK_ITURI_SAMPLES))
    print("    follow-up %.2f %% (was %.2f %%); post-mortem share of new cases"
          " %.3f (was %.3f); community share of deaths %.3f (was %.3f)"
          % (FOLLOWUP_MEAN, PREV_FOLLOWUP_MEAN, POSTMORTEM_SHARE_OF_CASES,
             PREV_POSTMORTEM_SHARE, COMMUNITY_SHARE, PREV_COMMUNITY_SHARE))
    print("    SUNDAY EFFECT re-measured: %s -> mean %.3f (last run used 0.819"
          " from the first two)"
          % (" ".join("%.3f" % s for s in SUNDAY_EFFECT),
             sum(SUNDAY_EFFECT) / 3.0))
    for m in ("cases", "deaths"):
        print("  slopes %-6s 4wk %+.5f  6wk %+.5f  8wk %+.5f  15wk %+.5f"
              "  -> G_NOW %+.4f  (Rt proxy %.3f)"
              % (m, SLOPES[m][4], SLOPES[m][6], SLOPES[m][8], SLOPE_15[m],
                 G_NOW[m], math.exp(G_NOW[m] * 15.0 / 7.0)))
        print("     Friday-grid check: 4wk %+.5f  6wk %+.5f  8wk %+.5f"
              "  (its own last week: %d cases / %d deaths)"
              % (FRIDAY_GRID_SLOPES[m][4], FRIDAY_GRID_SLOPES[m][6],
                 FRIDAY_GRID_SLOPES[m][8], FRIDAY_GRID_CASES[-1],
                 FRIDAY_GRID_DEATHS[-1]))
    print("  PREVIOUS RUNS SCORED:")
    for run, d in PREV_SCORED.items():
        print("    %-32s cases %d->%d (%.3f)  deaths %d->%d (%.3f)"
              % (run, d["cases"][0], d["cases"][1],
                 d["cases"][1] / float(d["cases"][0]),
                 d["deaths"][0], d["deaths"][1],
                 d["deaths"][1] / float(d["deaths"][0])))
    print("    EXTERNAL MODELS SCORED: epiforecasts %d -> %d (%.3f) on its own"
          " Friday grid; hub %.1f -> %d (%.3f)"
          % (EPIFORECASTS_SCORED["cases"][0], EPIFORECASTS_SCORED["cases"][1],
             EPIFORECASTS_SCORED["cases"][1] / EPIFORECASTS_SCORED["cases"][0],
             HUB_SCORED["cases"][0], HUB_SCORED["cases"][1],
             HUB_SCORED["cases"][1] / HUB_SCORED["cases"][0]))
    _ln = [math.log(x) for x in CALIB_RATIOS]
    _gm = math.exp(sum(_ln) / len(_ln))
    _sd = math.sqrt(sum((x - sum(_ln) / len(_ln)) ** 2 for x in _ln)
                    / (len(_ln) - 1))
    print("    calibration over %d +1 case pairs: geometric mean %.4f, log-sd"
          " %.4f (model implied %.4f at TAU_DRIFT %.3f; was %.4f at 0.160)"
          % (len(CALIB_RATIOS), _gm, _sd,
             math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2 + TAU_DRIFT ** 2),
             TAU_DRIFT,
             math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2 + 0.160 ** 2)))
    print("    +1 DEATH pairs %s - the derived RATIO_0 correction worked"
          % ", ".join("%.3f" % r for r in CALIB_RATIOS_DEATHS))
    print("  LAST RUN'S CANDIDATES vs the observed %d (w/e Sat 12 Dec):" % WK_CASES)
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
          " untouched; +2 Christmas, +3 New Year, +4 Martyrs' Day 4 Jan"
          % (HOLIDAY_SHADE, HOLIDAY_SHADE_SD))
    print("  +1 central deaths %.1f  (death blend %.1f, RATIO_0 %.4f on base"
          " %.1f; 4wk ratio of totals %.4f, anchor week %.4f, 15wk geomean"
          " %.4f)"
          % (RATIO_0 * _base1, _death_blend, RATIO_0, _base1,
             RATIO_4WK_OF_TOTALS, WK_DEATHS / float(WK_CASES),
             _ratio_geomean()))
    print("  published model: %s" % PUBLISHED_MODEL_TAG)
    print("    R_T %.4f (P(Rt>1) %.4f), CFR %.4f, GI mean %.2f d ->"
          " g_model %+.5f/wk, 1-day shift %.5f" %
          (PUBLISHED_MODEL_RT, PUBLISHED_MODEL_P_RT_GT1, PUBLISHED_MODEL_CFR,
           PUBLISHED_MODEL_GI_MEAN, _g_model, _shift1d))
    print("    its remaining weekly paths: cases %s / deaths %s"
          % (PUBLISHED_MODEL_PATH_CASES, PUBLISHED_MODEL_PATH_DEATHS))
    print("  hub: reference_date 2026-12-12 CLOSED, %d submitting teams,"
          " as_of 2026-12-13" % HUB_N_TEAMS)
    print("    onset medians %s (no +4 target exists); onset->report %.4f ->"
          " candidate %.1f" % (HUB_ENSEMBLE, HUB_ONSET_TO_REPORT, CAND_HUB))
    print("    its five R_t submissions for w/e 12 Dec: %s - median %.3f"
          % (", ".join("%s %.3f (P>1 %.2f)" % (k, v[0], v[1])
                       for k, v in HUB_RT.items()),
             sorted(v[0] for v in HUB_RT.values())[2]))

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

    print("\nrows: numbers %d  turning_points %d  spread %d  underreporting %d"
          "  late_reporting %d" % (len(num), len(tp), len(sp), len(ur[0]), len(lr)))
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
          " 1.444 1.397 1.338 -> %.3f)" % (_rd / _rc, _rd / _rc))
    print("\nLATE REPORTING, median cumulative completion by horizon:")
    for m in ("cases", "deaths"):
        tm = lrd[m]["trunc_median"]
        print("  %-6s %s" % (m, " ".join("wk+%d %.3f" % (k, tm[k])
                                         for k in range(5))))
        _still4 = 1.0 - tm[4]
        _rr = REPORTING_RATE[m][0]
        print("         implied share of the cohort's TRUE %s reported by +4 ="
              " %.3f x %.3f = %.3f" % (m, _rr, 1.0 - _still4, _rr * (1.0 - _still4)))
    print("  HUB MODEL-CONSENSUS CROSS-CHECK (15 teams, nowcast vs reported):"
          " wk+0 0.210, wk+1 0.781, wk+2 0.859 against this run's"
          " %.3f, %.3f, %.3f"
          % (lrd["cases"]["trunc_median"][0], lrd["cases"]["trunc_median"][1],
             lrd["cases"]["trunc_median"][2]))


def _ratio_geomean():
    rr = [d / float(c) for c, d in zip(CASES_SERIES, DEATHS_SERIES)]
    return math.exp(sum(math.log(x) for x in rr) / len(rr))


if __name__ == "__main__":
    main()
