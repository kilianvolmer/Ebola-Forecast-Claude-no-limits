#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run of 2026-11-17, anchor Sat 2026-11-14.

Seventeenth weekly run.  Every judgment call in this run is a NAMED PARAMETER
below with the dated evidence it rests on in the comment above it.  The engine
is `bdbv_model.py` (unchanged); this file is nothing but inputs.

    python3 reasoning/code/run_2026_11_17.py        # build the five CSVs
    python3 reasoning/code/validate_2026_11_17.py   # re-check every constraint

THE WEEK CONVENTION IS UNCHANGED: SUNDAY-SATURDAY weeks ending on a Saturday,
INSP's own epi-week convention.  THIS WEEK EVERY SINGLE DAY HAS A REPORT -
SitReps N-0178 to N-0184, reporting dates 8 to 14 November, all seven published
and all seven internally consistent.  That is the first complete, unqueried
seven-day chain since the week ending 24 October: last run had a missing Monday
and a baseline report carrying unresolved editorial queries, and neither defect
recurs here.  NOTHING IS IMPUTED ANYWHERE IN THIS RUN.

THE WEEK IS 456 CONFIRMED CASES AND 245 CONFIRMED DEATHS.  Cases are FLAT on the
anchor week (453, +0.7 %); deaths REBOUNDED 11.4 % from 220.  The substance of
the week is not the headline but the three things underneath it: THE TESTING NET
WIDENED 28 % AT A FALLING YIELD AND FOUND THE SAME NUMBER OF CASES; THE
GEOGRAPHY INVERTED AGAIN (Ituri +244 against Nord-Kivu +163, the exact reverse
of last week); and TWO NEW REPORTING SHOCKS LANDED INSIDE THE WEEK - the
Cantine-Aloya massacres of 5 and 11 November, which cost more than a thousand
contacts and three confirmed cases, and an indefinite nurses' strike in
Butembo / Katwa / Musienene from 12 November.  Section 2 sets out how each of
those enters the parameters.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdbv_model as M  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "forecasts", "all")

# ===========================================================================
# 0. FRAME
# ===========================================================================
# Reporting calendar: SUNDAY-SATURDAY weeks, week-ending Saturday - INSP's own
# epi-week convention.  Week ending Sat 14 Nov 2026 = Sun 8 Nov - Sat 14 Nov.
FORECAST_DATE = "2026-11-17"
ANCHOR_DATE = "2026-11-14"          # end of the week ending Sat 14 Nov
CURRENT_WEEK_ENDING = "2026-11-14"  # the late-reporting cohort week
HORIZON_DATES = ["2026-11-21", "2026-11-28", "2026-12-05", "2026-12-12"]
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
# Cumulative confirmed at each reporting date, INSP SitReps N-0178..N-0184,
# insp.cd, each read from its own PDF with `pdftotext -layout`.  "stated 24h" is
# that report's own FAITS SAILLANTS headline count; deaths are split
# (community + intra-CTE) in the source.
#
#  date      SitRep  published   uploaded(GMT)        cum cases cum deaths  stated 24h        samples pos.
#  Sat 07/11  N-0177  08/11      2026-11-09T05:17:44   10,920     5,323    (anchor of last run)  423  9.7%
#  Sun 08/11  N-0178  09/11      2026-11-10T07:53:13   10,990     5,354    +70 / +31(22+9)       614 11.4%
#  Mon 09/11  N-0179  10/11      2026-11-10T21:50:09   11,042     5,387    +52 / +33(19+14)      557  9.3%
#  Tue 10/11  N-0180  11/11      2026-11-12T05:33:36   11,114     5,433    +72 / +46(30+16)      603 11.9%
#  Wed 11/11  N-0181  12/11      2026-11-12T22:56:05   11,197     5,471    +83 / +38(28+10)      647 12.8%
#  Thu 12/11  N-0182  13/11      2026-11-14T14:16:46   11,254     5,505    +57 / +34(19+15)      602  9.5%
#  Fri 13/11  N-0183  14/11      2026-11-15T22:04:46   11,316     5,532    +62 / +27(14+13)      485 12.8%
#  Sat 14/11  N-0184  15/11      2026-11-15T22:11:33   11,376     5,568    +60 / +36(14+22)      634  9.5%
#
# FILE NAMES, all under https://insp.cd/wp-content/uploads/2026/11/ :
#   SitRep_MVE_RDC_N178_08-11-2026_corrige.pdf · SitRep_N179_09-11-2026_corrige.pdf
#   SitRep_N180_10-11-2026_corrige-1.pdf · SitRep_N181_11-11-2026_corrige_2.pdf
#   SitRep_N182_12-11-2026_corrige.pdf · SitRep_N183_13-11-2026_corrige-VF.pdf
#   SitRep_N184_14-11-2026_VF.pdf   <-- THE ANCHOR
#
# NO REPORT EXISTS YET FOR 15 OR 16 NOVEMBER.  N-0184, uploaded
# 2026-11-15T22:11:33, is the newest INSP SitRep asset of any kind; the newest
# media item of ANY type is a JPEG of 2026-11-16T19:10:28, so the listing is
# current through the evening of 16 November.  `?search=185`, `186`, `187`,
# `15-11-2026` and `16-11-2026` all return nothing.  The insp.cd homepage banner
# reads "SitRep N-0184 - donnees du 14 novembre 2026".  N-0183 and N-0184 were
# uploaded seven minutes apart on 15 November, i.e. a catch-up batch.
#
# AUDIT OF THE SEVEN DAILY TRANSITIONS 7 - 14 NOVEMBER.  ALL SEVEN DAYS HAVE A
# REPORT AND ALL SEVEN PASS:
#   * ALL SEVEN CASE TRANSITIONS EQUAL THAT REPORT'S OWN STATED 24h COUNT
#     EXACTLY: 70, 52, 72, 83, 57, 62, 60.  All seven DEATH transitions likewise:
#     31, 33, 46, 38, 34, 27, 36.
#   * They sum to the observed week on both metrics:
#     70+52+72+83+57+62+60 = 456 = 11,376 - 10,920 and
#     31+33+46+38+34+27+36 = 245 = 5,568 - 5,323.
#   * The eight-province Tableau 1 sums EXACTLY to the stated national cumulative
#     on EVERY ONE of the seven days, and every province's day-on-day increment
#     equals that province's own stated 24h figure.
#   * Every zone column in Tableau 2 sums exactly to its printed province row in
#     BOTH bracketing reports (N-0177 and N-0184).
#   * Printed positivity = positives / samples on all seven days
#     (70/614 = 11.4 %, 52/557 = 9.3 %, 72/603 = 11.9 %, 83/647 = 12.8 %,
#      57/602 = 9.5 %, 62/485 = 12.8 %, 60/634 = 9.5 %).
#   * NO EDITORIAL QUERIES, tracked-change markers or placeholder text appear in
#     any of the seven PDFs.  THIS IS THE CLEANEST WEEK OF SOURCE DATA THE SERIES
#     HAS HAD: last run's baseline (N-0177) was published with six unresolved
#     "(A l'equipe : ...)" queries in its narrative, and the run before that was
#     missing a day outright.
#   * THE 493 UNALLOCATED ITURI DEATHS ARE STILL FROZEN.  Tableau 2 of N-0177 and
#     of N-0184 both print Ituri "A ventiler | 0 cases | 493 deaths | NA", and
#     the row is identical on ALL SEVEN intervening days.  It contributed exactly
#     zero to the anchor week.  493 is 13.3 % of Ituri's 3,715 cumulative deaths
#     and 2.0 weeks of national deaths at the anchor week's rate, unattributed to
#     any health zone for at least seventeen days.  Used in sections 6 and 7,
#     never in the anchor.
#
# THE ANCHOR IS TRIPLE-SOURCED, all three published 16 November 2026:
#   * ECDC event page 2026-EIP-00026/2026-11-16: DRC 11,376 confirmed cases /
#     5,568 confirmed deaths as of 14 November, with the identical eight-province
#     table (Ituri 7,858/3,715; Nord-Kivu 2,860/1,590; Haut-Uele 523/223;
#     Tshopo 107/33; Bas-Uele 13/4; Nord-Ubangi 10/1; Sud-Kivu 3/1;
#     Sud-Ubangi 2/1) and 68 of 178 health zones.
#   * US CDC "Ebola Outbreak: Current Situation", updated 16 November: DRC
#     11,376 / 5,568 as of 14 November; all-country total 11,407 / 5,572.
#   * NICD South Africa, updated 16 November: DRC 11,376 / 5,568 / 3,083
#     recovered, CFR 48.9 %.
#   These are three renderings of one DRC source, not three independent counts.
CUM_AT_SAT_07_NOV = {"cases": 10920, "deaths": 5323}  # N-0177
CUM_AT_SAT_14_NOV = {"cases": 11376, "deaths": 5568}  # N-0184  <-- THE ANCHOR

WK_CASES = CUM_AT_SAT_14_NOV["cases"] - CUM_AT_SAT_07_NOV["cases"]      # 456
WK_DEATHS = CUM_AT_SAT_14_NOV["deaths"] - CUM_AT_SAT_07_NOV["deaths"]   # 245
ANCHOR = dict(CUM_AT_SAT_14_NOV)
#  -> ANCHOR 11,376 confirmed cases / 5,568 confirmed deaths at Sat 14 Nov 2026,
#     implied CFR 48.95 %, exactly the 48.9 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally and US CDC records
#     suspected cases and deaths as "temporarily excluded from the count", so
#     confirmed = total on the published basis.

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Saturday cumulative anchors read from their own SitReps: 29/08 N-0107 6,041 /
# 2,911; 05/09 N-0114 6,604 / 3,175; 12/09 N-0121 7,200 / 3,475; 19/09 N-0128
# 7,672 / 3,699; 26/09 N-0135 8,067 / 3,901; 10/10 N-0149 8,978 / 4,336; 17/10
# N-0156 9,455 / 4,561; 24/10 N-0163 9,964 / 4,841; 31/10 N-0170 10,467 / 5,103;
# 07/11 N-0177 10,920 / 5,323; 14/11 N-0184 11,376 / 5,568.
#
# ONE HISTORICAL SATURDAY IS STILL MISSING: 3 October (N-0142 was never
# published).  It is NOT imputed.  The pair is SPLIT USING INSP'S OWN PUBLISHED
# WEEKLY FIGURE: the SE40 bulletin prints 434 / 222 for the week ending
# 10 October, so the week ending 3 October is the observed two-week total minus
# that.  The two-week total is observed exactly, so this split cannot move any
# window that contains both weeks, and no window used below starts inside the
# pair.
WEEKLY_HISTORY = [          # (week_ending, cases, deaths)
    ("2026-09-05", 563, 264),   # cumulative chain 6,041 -> 6,604 / 2,911 -> 3,175
    ("2026-09-12", 596, 300),   # 6,604 -> 7,200 / 3,175 -> 3,475
    ("2026-09-19", 472, 224),   # 7,200 -> 7,672 / 3,475 -> 3,699
    ("2026-09-26", 395, 202),   # 7,672 -> 8,067 / 3,699 -> 3,901
    ("2026-10-03", 477, 213),   # two-week total minus INSP's published SE40
    ("2026-10-10", 434, 222),   # INSP SE40 bulletin, published 19 Oct
    ("2026-10-17", 477, 225),   # 8,978 -> 9,455 / 4,336 -> 4,561 (INSP SE41/SE42: 478/225)
    ("2026-10-24", 509, 280),   # 9,455 -> 9,964 / 4,561 -> 4,841 (INSP SE42: 509/280)
    ("2026-10-31", 503, 262),   # 9,964 -> 10,467 / 4,841 -> 5,103
    ("2026-11-07", 453, 220),   # 10,467 -> 10,920 / 5,103 -> 5,323
    ("2026-11-14", 456, 245),   # 10,920 -> 11,376 / 5,323 -> 5,568  <-- ANCHOR WEEK
]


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
#   cases   4wk -0.04346 (se 0.0147)  6wk +0.00230 (se 0.0168)  8wk +0.01494 (se 0.0123)
#   deaths  4wk -0.05753 (se 0.0390)  6wk +0.01026 (se 0.0261)  8wk +0.02653 (se 0.0149)
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_SE = {m: {w: _loglin(s[-w:])[2] for w in (4, 6, 8)}
            for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}

# ---------------------------------------------------------------------------
# PROVINCE AND HEALTH-ZONE TABLES, typed from Tableau 1 and Tableau 2 of the two
# bracketing Saturday SitReps (N-0177, 7 Nov; N-0184, 14 Nov) and DIFFERENCED
# BELOW RATHER THAN TRANSCRIBED.  The zone tables are COMPLETE this week - every
# zone that appears in either report is carried, and each province's zone column
# was verified to sum exactly to its printed province row in BOTH reports.
# (cases, deaths) cumulative.
PROV_07_NOV = {"Ituri": (7614, 3594), "Nord-Kivu": (2697, 1478),
               "Haut-Uele": (486, 213), "Tshopo": (96, 31),
               "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
               "Sud-Ubangi": (2, 1), "Nord-Ubangi": (9, 1)}
PROV_14_NOV = {"Ituri": (7858, 3715), "Nord-Kivu": (2860, 1590),
               "Haut-Uele": (523, 223), "Tshopo": (107, 33),
               "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
               "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
ZONE_07_NOV = {
    # --- Ituri (28 named zones + the frozen "A ventiler" pool)
    "Adja": (11, 1), "Aru": (25, 7), "Ariwara": (8, 2), "Aungba": (12, 5),
    "Bambu": (220, 50), "Boga": (2, 2), "Bunia": (2041, 717), "Damas": (41, 10),
    "Drodro": (15, 7), "Fataki": (85, 31), "Gethy": (11, 7), "Kambala": (2, 0),
    "Kilo": (40, 13), "Komanda": (193, 119), "Lita": (338, 169), "Logo": (14, 10),
    "Lolwa": (37, 11), "Mahagi": (6, 1), "Mambasa": (132, 68), "Mandima": (550, 292),
    "Mangala": (415, 177), "Mongbwalu": (731, 360), "Nia-Nia": (344, 201),
    "Nizi": (866, 318), "Nyankunde": (141, 45), "Rimba": (29, 7),
    "Rwampara": (1219, 444), "Tchomia": (86, 27), "Ituri-A-ventiler": (0, 493),
    # --- Nord-Kivu (17 zones)
    "Beni": (815, 525), "Biena": (27, 11), "Butembo": (349, 204), "Goma": (1, 0),
    "Kalunguta": (110, 47), "Katwa": (684, 423), "Kayna": (3, 2), "Kyondo": (47, 22),
    "Lubero": (43, 16), "Mabalako": (127, 41), "Alimbongo": (6, 4),
    "Manguredjipa": (16, 5), "Masereka": (48, 15), "Musienene": (164, 81),
    "Mutwanga": (95, 22), "Oicha": (104, 40), "Vuhovi": (58, 20),
    # --- Haut-Uele (7 zones at 7 Nov; Watsa is NEW and absent here)
    "Boma-Mangbetu": (46, 20), "Dungu": (1, 1), "Gombari": (3, 1),
    "Isiro": (121, 57), "Watsa": (0, 0), "Pawa": (126, 68), "Rungu": (9, 5),
    "Wamba": (180, 61),
    # --- Tshopo (7 zones)
    "Bafwasende": (18, 3), "Kabondo": (24, 5), "Lubunga": (1, 0),
    "Makiso-Kisangani": (37, 15), "Mangobo": (10, 7), "Tshopo-ZS": (5, 0),
    "Wanie-Rukula": (1, 1),
    # --- Sud-Kivu / Bas-Uele / Sud-Ubangi / Nord-Ubangi
    "Miti-Murhesa": (3, 1),
    "Buta": (1, 1), "Viadana": (6, 1), "Dakwa": (1, 0), "Ganga": (5, 2),
    "Bulu": (2, 1),
    "Wapinda": (5, 1), "Yakoma": (4, 0),
}
ZONE_14_NOV = {
    "Adja": (11, 1), "Aru": (25, 7), "Ariwara": (8, 2), "Aungba": (12, 5),
    "Bambu": (220, 50), "Boga": (2, 2), "Bunia": (2090, 754), "Damas": (41, 10),
    "Drodro": (16, 8), "Fataki": (87, 31), "Gethy": (11, 7), "Kambala": (3, 1),
    "Kilo": (43, 16), "Komanda": (195, 121), "Lita": (350, 173), "Logo": (14, 10),
    "Lolwa": (37, 11), "Mahagi": (6, 1), "Mambasa": (158, 84), "Mandima": (625, 313),
    "Mangala": (450, 180), "Mongbwalu": (738, 363), "Nia-Nia": (346, 207),
    "Nizi": (881, 327), "Nyankunde": (142, 46), "Rimba": (29, 7),
    "Rwampara": (1232, 458), "Tchomia": (86, 27), "Ituri-A-ventiler": (0, 493),
    "Beni": (880, 575), "Biena": (28, 12), "Butembo": (352, 212), "Goma": (1, 0),
    "Kalunguta": (121, 56), "Katwa": (696, 432), "Kayna": (3, 2), "Kyondo": (50, 24),
    "Lubero": (46, 17), "Mabalako": (132, 42), "Alimbongo": (6, 4),
    "Manguredjipa": (16, 5), "Masereka": (55, 17), "Musienene": (169, 86),
    "Mutwanga": (114, 28), "Oicha": (125, 54), "Vuhovi": (66, 24),
    "Boma-Mangbetu": (51, 22), "Dungu": (1, 1), "Gombari": (3, 1),
    "Isiro": (127, 59), "Watsa": (9, 2), "Pawa": (135, 69), "Rungu": (11, 5),
    "Wamba": (186, 64),
    "Bafwasende": (19, 3), "Kabondo": (29, 5), "Lubunga": (1, 0),
    "Makiso-Kisangani": (40, 16), "Mangobo": (11, 8), "Tshopo-ZS": (6, 0),
    "Wanie-Rukula": (1, 1),
    "Miti-Murhesa": (3, 1),
    "Buta": (1, 1), "Viadana": (6, 1), "Dakwa": (1, 0), "Ganga": (5, 2),
    "Bulu": (2, 1),
    "Wapinda": (6, 1), "Yakoma": (4, 0),
}
PROV_NEW = {k: (PROV_14_NOV[k][0] - PROV_07_NOV[k][0],
                PROV_14_NOV[k][1] - PROV_07_NOV[k][1]) for k in PROV_07_NOV}
ZONE_NEW = {k: (ZONE_14_NOV[k][0] - ZONE_07_NOV[k][0],
                ZONE_14_NOV[k][1] - ZONE_07_NOV[k][1]) for k in ZONE_07_NOV}
# The zone tables are COMPLETE, so they must reproduce the national week exactly.
assert sum(v[0] for v in PROV_NEW.values()) == WK_CASES
assert sum(v[1] for v in PROV_NEW.values()) == WK_DEATHS
assert sum(v[0] for v in ZONE_NEW.values()) == WK_CASES
assert sum(v[1] for v in ZONE_NEW.values()) == WK_DEATHS

# The Beni-Butembo-Kasindi axis, i.e. the Nord-Kivu zones on or feeding the road
# to the Ugandan border post at Mpondwe.  Defined once, used by Numbers (as
# evidence) and by Spillover (as the Uganda driver).  Definition unchanged from
# the previous three runs so the share is comparable week to week.
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Lubero", "Musienene", "Biena", "Masereka",
                  "Kyondo", "Vuhovi"]
CORRIDOR_NEW = sum(ZONE_NEW[z][0] for z in CORRIDOR_ZONES)      # 151
CORRIDOR_SHARE = CORRIDOR_NEW / float(WK_CASES)                 # 0.331
PREV_CORRIDOR_NEW, PREV_CORRIDOR_SHARE = 211, 211 / 453.0       # 0.466

# The six Uganda-facing Ituri zones (Lake Albert / West Nile channel).  Africa
# CDC's 5 November resurgent list named four of them; WHO's 21-day window to
# 7 November named Tchomia (10 cases) and Mahagi (2).
UGANDA_FACING_ITURI = ["Aru", "Ariwara", "Aungba", "Logo", "Mahagi", "Tchomia"]
UGANDA_FACING_NEW = sum(ZONE_NEW[z][0] for z in UGANDA_FACING_ITURI)   # 0

# ---------------------------------------------------------------------------
# THE SURVEILLANCE PIPELINE, weekly aggregates computed from the dailies above.
# ALL SEVEN DAYS ARE OBSERVED this week, so no seven-day-equivalent scaling is
# needed anywhere - unlike last week, where one day was missing and every weekly
# aggregate had to be scaled from six days.
LAB_SAMPLES_DAILY = [614, 557, 603, 647, 602, 485, 634]    # Sun 8 - Sat 14 Nov
LAB_POSITIVES_DAILY = [70, 52, 72, 83, 57, 62, 60]
FOLLOWUP_DAILY = [79.2, 79.7, 85.5, 80.9, 82.6, 83.8, 83.1]   # % contacts seen
ALERTS_DAILY = [3242, 4726, 4157, 4429, 2390, 4384, 4108]
LAB_SAMPLES_WEEK = sum(LAB_SAMPLES_DAILY)                   # 4,142
LAB_POSITIVITY = sum(LAB_POSITIVES_DAILY) / float(LAB_SAMPLES_WEEK)   # 0.1101
FOLLOWUP_MEAN = sum(FOLLOWUP_DAILY) / 7.0                   # 82.11 %
# Previous week, as computed by run_2026_11_10.py: six observed days scaled to a
# seven-day equivalent of 3,224.7 samples at 13.71 % positivity, contact
# follow-up mean 79.73 % ENDING AT 69.8 %.
PREV_LAB_SAMPLES_7DEQ, PREV_LAB_POSITIVITY = 3224.7, 0.1371
PREV_FOLLOWUP_MEAN, PREV_FOLLOWUP_END = 79.73, 69.8
PREV_ALERTS_LAST_DAY = 3686       # N-0177's daily alert count, 7 Nov

# Community vs intra-CTE split of the week's confirmed deaths, from each day's
# own stated breakdown: community 22+19+30+28+19+14+14 = 146, intra-CTE
# 9+14+16+10+15+13+22 = 99, total 245.
DEATHS_COMMUNITY_DAILY = [22, 19, 30, 28, 19, 14, 14]
DEATHS_CTE_DAILY = [9, 14, 16, 10, 15, 13, 22]
COMMUNITY_SHARE = sum(DEATHS_COMMUNITY_DAILY) / float(WK_DEATHS)   # 0.596
assert sum(DEATHS_COMMUNITY_DAILY) + sum(DEATHS_CTE_DAILY) == WK_DEATHS

# ===========================================================================
# 2. WHAT THE WEEK SAYS - the evidence the parameters below rest on
# ===========================================================================
# THE ANCHOR WEEK IS 456 CONFIRMED CASES AND 245 CONFIRMED DEATHS: cases FLAT on
# the previous week's 453 (+0.7 %), deaths UP 11.4 % from 220.  THE PREVIOUS RUN
# FORECAST 463 CASES AND 231 DEATHS AT +1 - ratios of 0.985 and 1.061, ITS BEST
# PAIR IN SEVENTEEN RUNS.  The case observation falls inside the +1 CENTRAL 10 %
# INTERVAL (451-475); the death observation falls inside the central 60 %
# interval (216-247).  The cumulative medians were 11,383 and 5,554 against
# observed 11,376 and 5,568 - errors of 0.06 % and 0.25 %.  Section 8.1 of the
# methods file scores the run in full.
#
# (a) TWO WEEKS AT THE SAME LEVEL.  THE STEP DOWN OF 7 NOVEMBER HELD.
#     Sun-Sat cases:  563 596 472 395 477 434 477 509 503 453 456
#     Sun-Sat deaths: 264 300 224 202 213 222 225 280 262 220 245
#     log steps, cases:  +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105 +0.007
#     log steps, deaths: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175 +0.108
#     THE SINGLE MOST IMPORTANT FACT OF THIS RUN IS THAT LAST WEEK'S -9.9 % STEP
#     DID NOT REVERSE.  Last run put 0.20 of its weight on two level-reversion
#     candidates asserting that 453 was a low draw from an unchanged ~490 level;
#     the next observation was 456, not 490.  The level-reversion candidates were
#     wrong and they are down-weighted below.
#     Nested windows: cases 4wk -4.35 %, 6wk +0.23 %, 8wk +1.49 %; deaths 4wk
#     -5.75 %, 6wk +1.03 %, 8wk +2.65 %.  THE WINDOW INVERSION OF LAST WEEK HAS
#     NOT ONLY PERSISTED, IT HAS WIDENED: the four-week slope on cases moved
#     -1.67 % -> -4.35 % while the eight-week slope stayed positive.  That is why
#     TREND_BAND below WIDENS sharply rather than narrowing.
#     The ELEVEN-week slope, spanning the whole post-peak period, is -1.32 %/wk;
#     the ten-week is -0.73 %.
#     Pairing to cancel the fortnightly oscillation:
#         w/e 31 Oct + 7 Nov = 956 cases / 482 deaths
#         w/e  7 Nov + 14 Nov = 909 cases / 465 deaths      -4.9 % / -3.5 %
#
# (b) THE NET WIDENED 28 % AND FOUND THE SAME NUMBER OF CASES.  THIS IS THE
#     CENTRAL SURVEILLANCE FACT OF THE RUN.
#         samples analysed   614 557 603 647 602 485 634 = 4,142 over SEVEN
#           observed days, against a seven-day-equivalent 3,225 last week: +28.4 %
#         positivity         456 / 4,142 = 11.0 %, DOWN from 13.7 % - a 19.7 %
#           relative fall, the THIRD consecutive fall (17.2 % -> 13.2 % -> 11.0 %
#           on WHO's own weekly basis)
#         alerts             4,108 on 14 Nov against 3,686 on 7 Nov, +11.4 %;
#           WHO records 25,369 alerts over 1-7 Nov, +7.4 % on the week before
#         contact follow-up  79.2 79.7 85.5 80.9 82.6 83.8 83.1, mean 82.1 %
#           against 79.7 %, AND ENDING AT 83.1 % AGAINST LAST WEEK'S 69.8 %
#         laboratories       30 reporting (WHO SitRep 25) against 26 a week
#           earlier and 2 at onset; combined capacity >5,000 samples/day
#     LAST WEEK THE ARGUMENT WAS "A WIDER NET AT A LOWER YIELD FOUND TEN PER CENT
#     FEWER CASES, SO THE DECLINE IS REAL".  THIS WEEK THE NET WIDENED FOUR TIMES
#     AS MUCH AND FOUND THE SAME NUMBER.  That is a weaker statement about
#     decline and a STRONGER statement about ascertainment: a 28 % wider net
#     holding the count flat is consistent with a true incidence that is flat to
#     gently falling while the share of it being detected RISES.  It is the main
#     reason the case reporting rate in deliverable 4 moves UP for the first time
#     in four runs, and the main reason the central path below is not pushed down.
#
# (c) BUT TWO NEW REPORTING SHOCKS LANDED INSIDE THE WEEK, AND BOTH RUN ON.
#     (i) THE CANTINE-ALOYA MASSACRES.  An ADF attack at Cantine-Aloya
#         (Nord-Kivu) on 5 NOVEMBER killed 66 civilians including 3 health
#         workers and looted and burned 3 health facilities; A SECOND ATTACK ON
#         THE SAME TOWN WAS REPORTED ON 11 NOVEMBER.  The WHO Director-General's
#         remarks to the Member State briefing of 11 November state the cost to
#         the line list in terms: "More than 1,000 contacts have been lost to
#         follow up, and three confirmed cases are unaccounted for."  Africa
#         CDC's statement of 8 November adds that hundreds of patients with
#         confirmed or suspected Ebola fled in search of safety.  WHO AFRO
#         (15 November) counts MORE THAN 80 ATTACKS ON HEALTH CARE since the
#         outbreak was declared.  SitRep N-0178 records the Aloya massacres as
#         causing loss to follow-up of suspects and contacts.
#    (ii) AN INDEFINITE NURSES' STRIKE IN BUTEMBO, KATWA AND MUSIENENE FROM
#         12 NOVEMBER.  Nurses, hygienists and infection-control supervisors in
#         the three Nord-Kivu zones announced an indefinite strike; Denise
#         Muvughe, head of the ITAV treatment centre, said staff had gone two
#         months without pay.  (A filmed strike poster gives a 5 November start,
#         so the start date is between 5 and 12 November; either way it covers
#         the end of the anchor week and runs into the +1 week.)  The three zones
#         took 12 + 3 + 5 = 20 of the week's 456 cases.
#   (iii) THE OLDER STRIKES PERSIST.  The Kasenyi CTE (Ituri) providers are on
#         strike over unpaid salaries in N-0178 through N-0183 and the centre is
#         explicitly not submitting case reports; a nurses' strike has paralysed
#         care across the whole of Bas-Uele; three Bas-Uele points of control are
#         struck over September/October bonus arrears; Haut-Uele providers are
#         threatening to strike.  September salaries are unpaid in Ituri and
#         Haut-Uele and Nord-Kivu is three months in arrears (N-0179).  THE ONE
#         IMPROVEMENT: the Magambe PoC resumed after an eight-day strike (IOM).
#     NET READ: THE NATIONAL SURVEILLANCE PIPELINE MEASURABLY RECOVERED THIS WEEK
#     (b) WHILE THE DAMAGE BECAME MORE LOCALISED AND MORE SEVERE (c).  That is
#     why SHADE_SURVEILLANCE below is RELAXED from -1.5 % to -1.0 % rather than
#     either removed or deepened.
#
# (d) THE GEOGRAPHY INVERTED AGAIN - EXACTLY REVERSING LAST WEEK.
#     Province-level, Tableau 1 of N-0177 against N-0184 (computed in PROV_NEW):
#         Ituri        7,614 -> 7,858   244 new (was 202, +20.8 %)  53.5 % share
#         Nord-Kivu    2,697 -> 2,860   163 new (was 218, -25.2 %)  35.7 % share
#         Haut-Uele      486 ->   523    37 new (was 26, +42.3 %)
#         Tshopo          96 ->   107    11 new (was 4, x2.75)
#         Nord-Ubangi      9 ->    10     1 new (was 3)
#         Bas-Uele, Sud-Kivu, Sud-Ubangi: 0 for a third consecutive week
#     LAST WEEK NORD-KIVU OVERTOOK ITURI FOR THE FIRST TIME IN THE OUTBREAK; THIS
#     WEEK ITURI TOOK IT STRAIGHT BACK, 244 TO 163.  A province pair that swaps
#     rank in consecutive weeks is not two trends, it is one noisy split, and
#     that is a further reason the trend windows are weighted equally below.
#     DEATHS DID NOT FOLLOW CASES: Nord-Kivu took 112 deaths on 163 cases, a
#     weekly ratio of 0.687, against Ituri's 121 on 244 (0.496).  THAT IS THE
#     MECHANISM BEHIND THE DEATH REBOUND - Nord-Kivu's deaths are being produced
#     by LAST week's 218 Nord-Kivu cases, and Nord-Kivu's cumulative CFR (55.6 %)
#     is nine points above Ituri's (47.3 %).  It is the LAG_W term doing exactly
#     what it is for, and it is why RATIO_0 below rises rather than the death
#     series being modelled independently.
#
# (e) HEALTH-ZONE DETAIL (computed in ZONE_NEW from the COMPLETE Tableau 2 of
#     both reports; every province's zone column was verified to sum to its
#     printed province row).
#         Mandima (Ituri)      75 new,  21 deaths   550 ->   625  (was 62)  *** now #1
#         Beni (Nord-Kivu)     65 new,  50 deaths   815 ->   880  (was 112) *** HALVED
#         Bunia (Ituri)        49 new,  37 deaths 2,041 -> 2,090  (was 34)  *** +44 %
#         Mangala (Ituri)      35 new,   3 deaths   415 ->   450  (was 17)  *** x2
#         Mambasa (Ituri)      26 new,  16 deaths   132 ->   158  (was 31)
#         Oicha (Nord-Kivu)    21 new,  14 deaths   104 ->   125  (was 15)  *** +40 %
#         MUTWANGA (N-Kivu)    19 new,   6 deaths    95 ->   114  (was 40)  *** HALVED
#         Nizi (Ituri)         15 new,   9 deaths
#         Rwampara (Ituri)     13 new,  14 deaths
#         Katwa (N-Kivu)       12 new,   9 deaths
#         Lita (Ituri)         12 new,   4 deaths
#         Kalunguta (N-Kivu)   11 new,   9 deaths
#         WATSA (Haut-Uele)     9 new,   2 deaths     0 ->     9  *** NEW ZONE
#         Pawa (Haut-Uele)      9 new ; Vuhovi 8 ; Mongbwalu 7 ; Masereka 7 ;
#         Isiro 6, Wamba 6, Boma-Mangbetu 5, Mabalako 5, Musienene 5, Kabondo 5,
#         Makiso-Kisangani 3, Butembo 3, Kilo 3, Kyondo 3, Lubero 3, Rungu 2,
#         Komanda 2, Nia-Nia 2, Fataki 2, Bafwasende 1, Wapinda 1, Drodro 1,
#         Kambala 1, Nyankunde 1, Biena 1, Mangobo 1, Tshopo-ZS 1.
#     FIVE READS MATTER FOR THE PARAMETERS BELOW.
#       * THE KASINDI CORRIDOR COLLAPSED.  The twelve Beni-Butembo-Kasindi zones
#         took 151 of 456 (33.1 %) against 211 of 453 (46.6 %) - an ABSOLUTE fall
#         of 28.4 % in a week when the nation was flat.  Beni halved (112 -> 65)
#         and MUTWANGA HALVED (40 -> 19).  Last run raised the Uganda hazard
#         10.1 % - the largest raise it had ever taken - specifically on
#         Mutwanga's tripling and the corridor's growing share.  BOTH DRIVERS
#         HAVE REVERSED, and the Uganda hazard is cut accordingly in section 5.
#       * ALL SIX UGANDA-FACING ITURI ZONES ARE EXACTLY STATIC.  Aru 25/7,
#         Ariwara 8/2, Aungba 12/5, Logo 14/10, Mahagi 6/1, Tchomia 86/27 -
#         UNCHANGED on both metrics from 7 to 14 November (UGANDA_FACING_NEW = 0).
#         Only Kambala moved, 2/0 -> 3/1.  Africa CDC's 5 November resurgent list
#         and WHO's 21-day window to 7 November had named Tchomia (10 cases),
#         Mahagi (2) and Yakoma (4); NONE of them took a case this week.
#         CAVEAT, AND IT IS A REAL ONE: INSP's own SE43 bulletin put ARU AT THE
#         HIGHEST Rt IN THE COUNTRY - 2.98 [1.86-4.40], P(Rt>1) = 100 %, doubling
#         time 5 days, on 17 cases in the 21 days to 25 October.  A zone with that
#         estimate taking an exact zero is better read as a surveillance signal
#         than as a true zero, and section 5 says so.
#       * ITURI'S REBOUND IS MANDIMA, BUNIA AND MANGALA, i.e. the Biakato /
#         Nia-Nia forest axis plus the provincial capital.  Bunia had HALVED last
#         week (66 -> 34) and has now gone back up to 49; Mandima is the largest
#         zone in the country this week at 75.  WHO AFRO (15 November) names
#         Mongbwalu, Nyankunde, Nizi, Rwampara and Butembo as epicentres "brought
#         under control" and those five took 7, 1, 15, 13 and 3 - consistent.
#       * WATSA IS THE ONLY NEW HEALTH ZONE IN THE WINDOW, and it is in
#         HAUT-UELE.  It first appears in N-0181 (11 November) at 2 cases / 2
#         deaths - BOTH INDEX CASES WERE ALREADY COMMUNITY DEATHS, i.e. the zone
#         was detected through corpses, not through care-seeking - then takes 7
#         more on 13 November to reach 9/2.  It raised the national count from
#         67/178 to 68/178 health zones and Haut-Uele from 7/13 to 8/13.  Watsa
#         had been flagged as a priority PoC-activation site in N-0179 and N-0180
#         BEFORE any case was confirmed there.  Haut-Uele is now the second
#         province in the country by P(R_t>1) and ISIRO IS THE SECOND ZONE
#         NATIONALLY at 0.756.  This is the South Sudan driver in section 5.
#       * TSHOPO RESTARTED AND BAFWASENDE BROKE ITS ZERO.  Tshopo 96 -> 107 after
#         a 4-case week: Kabondo +5, Makiso-Kisangani +3, Mangobo +1, Tshopo ZS
#         +1 and BAFWASENDE +1 ON 12 NOVEMBER - its first case since 24 October,
#         when response activities there were suspended.  Response remains
#         suspended and the two confirmed patients who escaped its treatment
#         centre remain untraced.  Tshopo's contact follow-up is the worst in the
#         country (71 % on WHO's basis, 49-86 % daily on INSP's) and its
#         laboratory is in reagent stock-out with two RadiOne modules down.
#
# (f) THE DEATH SIDE: A REBOUND WITH A VISIBLE MECHANISM.
#     245 deaths against 220, +11.4 %.  The reported weekly death-to-case ratio
#     is 0.537, the second-highest of the eleven observed weeks (0.550 at
#     24 October was the highest) against a mean of 0.497.  THREE THINGS EXPLAIN
#     IT AND NONE OF THEM IS A NEW EPIDEMIOLOGICAL REGIME:
#       * THE LAG.  Deaths in the week ending 14 November are generated mostly by
#         cases in the weeks ending 7 and 14 November, and Nord-Kivu - the
#         high-CFR half - had its LARGEST case week (218) in the week ending
#         7 November.  Nord-Kivu duly took 112 deaths this week on 163 cases.
#       * THE MIX.  Nord-Kivu's cumulative CFR is 55.6 % against Ituri's 47.3 %.
#       * WHO'S OWN 21-DAY COMPARISON SAYS THE SAME: 18 Oct - 7 Nov against
#         27 Sep - 17 Oct is 1,472 cases against 1,388 (+5.5 %) but 763 deaths
#         against 660 (+15.5 %), and WHO states "the rise in deaths outpaced the
#         rise in cases and was concentrated in Nord-Kivu" (Nord-Kivu deaths
#         250 -> 323, +28.8 %).
#     COMMUNITY DEATHS FELL AS A SHARE: 146 of 245 (59.6 %) on INSP's
#     swab-confirmed daily split, against WHO's 66.8 % for the previous week and
#     Africa CDC's "over 65 %" (Kaseya, 15 November).  INSP's SE43 LINE LIST, on
#     an occurrence basis, puts the community share at 415/453 = 91.6 % over
#     12-31 October.  THE TWO ARE NOT INTERCHANGEABLE - the SitRep column counts
#     only community deaths confirmed by post-mortem swab on the day, the line
#     list classifies by place of death across the whole record - and the gap
#     between them is itself a measurement of how much of the death stream is
#     recovered late.  Deliverable 5 uses it.
#
# (g) WHAT THE OUTSIDE SAYS, AND IT HAS MOVED DECISIVELY THIS WEEK.
#     * THE PUBLISHED MODEL CROSSED BELOW ONE.  epiforecasts/BVDOutbreakSize
#       build `results-3515`, released 16 November 2026 18:02 UTC, DATA CUT
#       9 NOVEMBER (the `dev` site; the `stable` site is a release behind at
#       v3.1.0, cut 1 November).  R_T 0.978 (90 % CrI 0.685-1.311) and
#       P(R_t > 1) = 0.445, AGAINST 1.12 AND 0.738 AT THE 4 NOVEMBER CUT.  Latest
#       growth rate -0.026 to +0.021 per day at 90 %, an interval that now
#       straddles zero.  Weekly confirmed cases about 520 (90 % 370-714) for the
#       week to 16 November and 514 / 525 / 524 thereafter - FLAT, and down from
#       ~600-650 a week ago.  EVERY ZONE'S P(R_t>1) FELL: Mutwanga 0.831 ->
#       0.634, Beni 0.762 -> 0.339, Oicha 0.675 -> 0.370, Kabondo 0.755 -> 0.466,
#       Bafwasende 0.700 -> 0.358, Wapinda 0.939 -> 0.869, Nord-Kivu province
#       0.814 -> 0.414, Nord-Ubangi 0.914 -> 0.765.  THE MODEL THAT WAS THE ONLY
#       INDEPENDENT INPUT DISAGREEING WITH LAST RUN'S READ HAS COME ACROSS TO IT.
#     * A NEW AND BETTER INPUT: THE BDBV MODELING HUB.  InsightNet-US /
#       ACCIDDA / epiEngage / Kinshasa School of Public Health / INSP run a
#       Hubverse multi-model hub (github.com/InsightNet-US/BDBV-Modeling-Hub)
#       whose round with reference date 2026-11-14 carries ELEVEN models.  Its
#       target is weekly incident confirmed cases by SYMPTOM-ONSET week,
#       Sunday-Saturday - THE SAME WEEK BOUNDARIES AS THIS RUN.  Per-model
#       medians for the week ending 21 November: Chromantis 369, insightcast 422,
#       baseline 482, CEPH-Rtrend 403, MOBS-GLEAM 434, NTUCPH-LLM 480, OHTJHU-BM
#       338, UQPSU-SEIHRD 440, pedro-zonemix 464, seabbs-renewal 571,
#       seabbs-rwnowcast 532.  THE TWO `seabbs` ENTRIES ARE EXCLUDED FROM THE
#       CANDIDATE BELOW because they are the same group as BVDOutbreakSize and
#       `seabbs-renewal` explicitly conditions on its R_t - including them would
#       double-count.  THE MEDIAN OF THE REMAINING NINE IS 434.
#       THE HUB ALSO MOVED DOWN HARD: its previous round (reference 7 November)
#       had a median-of-medians of 562 / 572 / 560 / 558; this round has
#       446 / 440 / 427 / 420.  A ~20 % downward revision by nine mostly
#       independent teams in one week is the strongest corroboration this series
#       has had for the level shift.
#     * WHO AFRO's news release of 15 November puts the outbreak at "400 to 500
#       new cases reported each week"; Africa CDC's Kaseya gave the same range
#       the same day.  The anchor week's 456 is the middle of it.
#     * THE ONE DISSENTER IS US CDC's Center for Forecasting and Outbreak
#       Analytics, whose scenario assessment of 2 NOVEMBER (data to 31 October)
#       still judges Scenario C - a very large, sustained outbreak with RISING
#       case rates and an expanding footprint - most likely through January 2027,
#       at moderate confidence.  It publishes no R_t and is now fifteen days
#       stale, predating both the model's reversal and two flat weeks.
#     * WHO AFRO External Situation Report 25 (data to 7 November, published
#       10 November) confirms the PREVIOUS anchor exactly - 10,920 / 5,323,
#       +388 cases / +197 deaths since SitRep 24 - and reports a 7-day moving
#       average of 64.7 confirmed cases/day on 7 November against 67.0 on
#       1 November and a late-October high of 76.  NO SITREP 26 HAS BEEN
#       PUBLISHED, so there is no independent weekly cross-check of the ANCHOR
#       week's Sunday-Saturday totals.
#
# (h) THE INSP WEEKLY BULLETIN REFRESHED, ONCE.  SE43
#     (`Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf`, uploaded
#     2026-11-10T08:48:53, CNC meeting of 4 November) exists - it did not when
#     the last run was built.  BUT ITS EBOLA TABLES REPRODUCE SITREP N-0170 OF
#     31 OCTOBER, so it adds NO new weekly case/death totals.  What it does add
#     is THREE THINGS THIS RUN USES:
#       (i)  A REFRESHED LINE-LIST RIGHT-TRUNCATION STATEMENT - the only external
#            measurement deliverable 5 has ever had, and it has MOVED.  See
#            section 7.
#       (ii) An EpiEstim panel to 25 October: Aru 2.98 [1.86-4.40] (doubling 5 d),
#            Kabondo 2.38 (6 d), Mutwanga 1.76, Oicha 1.39, Vuhovi 1.37,
#            Bafwasende 1.27, Mambasa 1.27, Isiro 1.27, Mabalako 1.25,
#            Nyankunde 1.20, Beni 1.16 [1.02-1.31], Rwampara 1.10, Mandima 1.08,
#            Wamba 1.07, Bunia 1.06.  STILL THREE WEEKS STALE and explicitly
#            right-censored - "les derniers jours, encore en cours de
#            notification, sont exclus".
#      (iii) A STRUCTURAL SURVEILLANCE FINDING used in deliverable 4: "37 zones
#            de sante sans notification sur > 6 mois (vs 47 en 2025) dont 7 sans
#            notification > 12 mois" and "39 % des ZS sans notification sur
#            > 6 mois sont dans la province de Ituri, province la plus touchee
#            par la MVE".
#     NO SE44 OR SE45 EXISTS (`?search=SE44` and `?search=SE45` both empty).
#
# (i) EVERYTHING ELSE THAT DETERIORATED, ALL OPERATIONAL.
#       * THE BURIAL PIPELINE IS THE CLEAREST DETERIORATION OF THE WEEK.  There
#         is no national EDS table in any SitRep, only per-province free text, so
#         the series is Ituri's: completion 83 % (8 Nov), 66 %, 74 %, 77 %, 63 %,
#         59 %, 59 % (14 Nov), with FAILURES AND REFUSALS RISING FROM 4 OF 77
#         (5 %) TO 23 OF 73 (20 %).  TSHOPO PERFORMED ZERO SAFE BURIALS ON
#         8, 9, 11, 12 AND 13 NOVEMBER (1 of 14 on 8 Nov, then 0/10, 0/7, 0/1,
#         0/5), N-0179 recording "Le pilier se degrade".  BAS-UELE PERFORMED
#         ZERO ALL WEEK with N-0183 recording a "gap complet d'equipes EDS", and
#         N-0184 records four community deaths signalled and none handled.  On
#         WHO's national basis, completion fell 93.2 % -> 85.0 % week on week
#         with refusals up from 75 to 113.
#       * THE ALERT CASCADE'S WEAK LINK GOT WEAKER: WHO records 1,216 of 2,385
#         investigated suspects (51.0 %) isolated and transferred within 24 hours,
#         against 53.1 %, and calls it "the main weakness of the alert-management
#         cascade".
#       * TWO DAYS HAVE PARTIAL ALERT REPORTING: on 12 November Haut-Uele
#         submitted nothing and Nord-Kivu reported 655 alerts against ~2,100-2,500
#         on surrounding days; on 14 November Nord-Ubangi submitted nothing.  THE
#         CASE COUNTS FOR BOTH DAYS ARE STILL INTERNALLY CONSISTENT - only the
#         alert denominators are affected.
#       * TWO CONTACT-TABLE ARTEFACTS, both flagged rather than used: N-0181's
#         Ituri row is byte-identical to N-0178's (16,447 / 13,738 / 83.5 %),
#         almost certainly copy-pasted, and N-0184's Ituri contacts under
#         follow-up collapse 11,510 -> 5,298 (-54 %) in one day with no note.
#       * IPC IS FAILING WHERE THE CASES ARE: Nord-Kivu's IPC-WASH score cards
#         average 32.2 % against an 80 % standard; of 100 facilities assessed
#         nationally in 30 Oct - 5 Nov only SIX scored above 80 %; 206 IPC rings
#         opened against 275 the previous week; Nord-Kivu decontaminated 62.2 %
#         of targeted households against Haut-Uele's 98.6 %.
#       * HEALTH WORKERS: 357 cases and 55 deaths on WHO's count to 7 November.
#       * VACCINATION IS SUPPLY-EXHAUSTED WHERE IT MATTERS MOST.  Nord-Kivu
#         reached 3,352 cumulative vaccinations by 14 November with ONLY 247
#         DOSES LEFT OF 3,600 RECEIVED and an "urgent need for 10,000 additional
#         doses" (N-0184); its stock was fully exhausted on 8 November before a
#         900-dose study consignment arrived at Butembo on 11 November.  Ituri is
#         at 3,930.  Tshopo prints 91.3 % provincial coverage but with
#         over-100 % coverage recorded at Bafwasende (120 %), Tshopo (114.1 %)
#         and Makiso-Kisangani (111.8 %) - a denominator problem, not coverage.
#         Bas-Uele risks losing 195 doses to expiry.  ERVEBO IS A
#         ZAIRE-EBOLAVIRUS VACCINE AND ITS EFFICACY AGAINST BUNDIBUGYO IS UNKNOWN
#         (SAGE, 19 August 2026), so NONE of this is modelled as transmission
#         control.  Africa CDC states ~200,000 doses are available against a
#         stated need of at least 10 million.  MSF (10 November) is publicly
#         calling for the compassionate-use restrictions to be lifted and notes
#         SAGE was to meet on 17 NOVEMBER - the cutoff date, with no published
#         outcome.
#       * FUNDING: Kaseya (15 November) says only US$1.3bn of US$2.9bn pledged
#         has been released and calls donor-DRC coordination "a collective
#         failure"; IOM's multi-country plan is 45.6 % funded (US$50.2m of
#         US$110m); the Africa CDC-WHO continental plan EXPIRES THIS MONTH and is
#         being revised.  DRC's national plan is extended through January 2027.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# NINE candidates for the week ending 21 November, blended in logs.  The weights
# are the judgment; the candidate values are arithmetic on the observed series or
# quotations from a named external source.
#
# *** THE STRUCTURAL CHANGE THIS RUN: A NINTH CANDIDATE, THE BDBV MODELING HUB
#     MULTI-MODEL CONSENSUS, ENTERS AT 0.11 - THE SECOND-LARGEST SINGLE WEIGHT.
#     For sixteen runs the only external forecast available was ONE model
#     (epiforecasts/BVDOutbreakSize), which this file has had to discount heavily
#     for a documented positive bias.  The InsightNet-US BDBV Modeling Hub round
#     with reference date 2026-11-14 provides ELEVEN, nine of them independent of
#     that model, forecasting EXACTLY this run's Sunday-Saturday weeks.  A
#     nine-team consensus is a better external input than any single model and it
#     is weighted accordingly.
CAND_FLAT = 456.0               # the anchor week, fully determined
CAND_CONTINUATION = 456.0 * (456.0 / 453.0)   # 459.0 - one more step of the last log step
CAND_LEVEL_REVERSION_4 = (509 + 503 + 453 + 456) / 4.0   # 480.3
CAND_LEVEL_REVERSION_3 = (503 + 453 + 456) / 3.0         # 470.7
CAND_TREND_4WK = FITS["cases"][4]   # 430.2, the 4-week log-linear fit, next step
CAND_TREND_6WK = FITS["cases"][6]   # 475.0
CAND_TREND_8WK = FITS["cases"][8]   # 493.7

# *** THE PUBLISHED-MODEL CANDIDATE.
#     Build `results-3515` of epiforecasts/BVDOutbreakSize, released
#     2026-11-16 18:02 UTC, DATA CUT 9 NOVEMBER 2026, read from the `dev` site
#     and from the release assets (`national_estimates.csv`, `forecast.csv`,
#     `province_estimates.csv`, `zone_estimates.csv`).  Its weeks run Tuesday to
#     Monday and end 16 / 23 / 30 November and 7 December, with weekly confirmed
#     cases 518 / 514 / 525 / 524 and confirmed deaths 234 / 234 / 230 / 230.
#     THIS RUN'S +1 WEEK (Sun 15 - Sat 21 Nov) OVERLAPS ITS FIRST WEEK BY TWO
#     DAYS AND ITS SECOND BY FIVE, so the candidate is the day-weighted mix
#     (2 x 518 + 5 x 514) / 7 = 515.1 cases and (2 x 234 + 5 x 234) / 7 = 234.0.
#     ITS WEIGHT RISES 0.05 -> 0.06, FOR TWO REASONS AND AGAINST ONE.
#       FOR (i): IT HAS COME ACROSS TO THIS RUN'S READ.  R_T 1.12 -> 0.978,
#         P(R_t>1) 0.738 -> 0.445, weekly cases ~600-650 -> ~520, every zone's
#         P(R_t>1) down.  A model that moves toward the data is more informative
#         than one that does not.
#       FOR (ii): ITS WORST CONVERGENCE PATHOLOGY IS GONE.  At the 4 November cut
#         the DRC onsets fit - which underlies the ascertainment and
#         reporting-delay quantities this file uses in deliverables 4 and 5 - had
#         R-hat 2.145 and bulk ESS 5.  At the 9 November cut it has R-hat 1.050
#         and ESS 41.  Across all twelve fits the worst R-hat is now 1.11
#         (deaths) against 2.14.  THE JOINT FIT STILL FAILS THE PROJECT'S OWN ESS
#         THRESHOLD (34 against 100), so the quantities are still used as bands
#         rather than points - but they are no longer drawn from a broken chain.
#       AGAINST: ITS SCORING IS UNCHANGED AND BAD.  Relative skill against a
#         PERSISTENCE baseline is 5.08 on confirmed cases and 6.47 on confirmed
#         deaths - five to six times WORSE than persistence - with bias +0.4 on
#         cases and a CRPS decomposition that is almost entirely dispersion
#         (548.8 of 678.1) and overprediction (128.4) against underprediction of
#         0.88.  Its own evaluation page says the joint model "beat the baseline
#         on 1 of 5 streams".  What it IS trusted for is unchanged and
#         substantial: 90 % coverage of 0.88 against a nominal 0.90, i.e. HONEST
#         INTERVALS EVEN WHERE THE MEDIAN IS HIGH, and a zone/province panel this
#         file uses throughout section 5.
CAND_PUBLISHED_MODEL = (2 * 518.0 + 5 * 514.0) / 7.0         # 515.1
CAND_PUBLISHED_MODEL_DEATHS = (2 * 234.0 + 5 * 234.0) / 7.0  # 234.0

# *** THE HUB CANDIDATE, AND THE ONE ADJUSTMENT APPLIED TO IT.
#     BDBV Modeling Hub (InsightNet-US), round reference_date 2026-11-14,
#     target `wk inc confirmed cases`, national location CD, horizon = week
#     ending 2026-11-21 - EXACTLY this run's +1 week.  Nine independent model
#     medians: 338, 369, 403, 422, 434, 440, 464, 480, 482.  MEDIAN = 434.
#     (`seabbs-renewal` 571 and `seabbs-rwnowcast` 532 are excluded: same group
#     as BVDOutbreakSize, and `seabbs-renewal` conditions on its R_t.  Including
#     them would raise the median to 440 and double-count the published model.)
#     THE ADJUSTMENT.  The hub's target is confirmed cases by SYMPTOM-ONSET week
#     including onsets imputed from the reporting-delay distribution; this run
#     forecasts cases by REPORT date.  The two are close but not identical, and
#     the hub's own revision history measures the difference: the week ending
#     2026-10-24 was reported as 91 (as of 24 Oct), 381 (1 Nov), 482 (8 Nov) and
#     496 (15 Nov) against a REPORT-DATE total of 509 for the same week.  The
#     settled onset-week figure is therefore about 0.974 of the report-date one,
#     and the candidate is divided by that factor.  IT IS A SINGLE OBSERVED
#     RATIO FROM ONE WEEK AND IT MOVES THE CANDIDATE BY 2.7 %; it is applied
#     rather than ignored because the direction is known and the alternative is
#     to compare two different quantities silently.
HUB_MEDIAN_RAW = 434.0
HUB_ONSET_TO_REPORT = 0.974     # 496 / 509, week ending 2026-10-24
CAND_HUB = HUB_MEDIAN_RAW / HUB_ONSET_TO_REPORT               # 445.6

CAND_WEIGHTS = {"flat": 0.27, "continuation": 0.09,
                "level4": 0.09, "level3": 0.08,
                "trend4": 0.10, "trend6": 0.10, "trend8": 0.10,
                "published": 0.06, "hub": 0.11}
#   FLAT 0.27 (was 0.29).  Still the largest single weight, and it has just been
#     vindicated: the flat candidate said 453 last week and the observation was
#     456.  It gives up 0.02 to make room for the hub, not because it is doubted.
#     IT IS NOT RAISED, because two identical weeks make the flat candidate look
#     better than it is - a series whose mean absolute weekly log step is 0.111
#     will produce consecutive near-equal weeks by chance regularly.
#   CONTINUATION 0.09 (was 0.10).  At 459.0 this candidate has become almost
#     indistinguishable from flat, because the last log step was +0.007.  A
#     candidate carrying no information deserves less weight, so it funds part of
#     the hub's.
#   LEVEL REVERSION, 4-week and 3-week, 0.17 combined (was 0.20), at 480.3 and
#     470.7.  CUT BECAUSE THEY WERE JUST WRONG.  Last run gave them 0.20 on the
#     argument that 453 was a low draw from an unchanged ~490 level; the next
#     observation was 456.  They are not removed - a two-week dip is still
#     capable of reverting, and the series did exactly that after the 395 trough
#     of 26 September - but the evidence for them is one week weaker.
#   THE THREE TREND WINDOWS, 0.30 combined, EQUALLY WEIGHTED at 0.10 each (was
#     0.12 each).  The equal split is HELD for the second run and the reason has
#     strengthened: the windows now disagree by SIGN and by more than five
#     percentage points a week (4wk -4.35 %, 8wk +1.49 %), and the province that
#     drives them swapped rank between Ituri and Nord-Kivu in consecutive weeks.
#     Three windows that disagree this badly carry no directional information,
#     and an unequal split would manufacture some.
#   PUBLISHED MODEL 0.06 (was 0.05), for the reasons above.
#   HUB 0.11, NEW.  Nine independent teams, the correct week boundaries, and a
#     round that moved ~20 % down in one week - the single most informative
#     external input this series has acquired.  IT IS NOT WEIGHTED HIGHER
#     BECAUSE IT IS ALSO THE NEWEST AND LEAST SCORED: this file has no track
#     record for it, the hub publishes no ensemble of its own, the
#     median-of-medians is this run's construction rather than the hub's, and
#     the onset-week/report-date adjustment above rests on a single ratio.

assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL,
          "hub": CAND_HUB}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.990
#   RELAXED from 0.985, i.e. the reporting drag is HALVED but not removed.  IT IS
#   A REPORTING EFFECT, NOT A TRANSMISSION EFFECT, and it is the only
#   ascertainment term this run puts in the mean.
#   WHY IT SHRINKS: THE NATIONAL PIPELINE MEASURABLY RECOVERED.  Last run set
#   -1.5 % on a contact-tracing rate that had fallen to 69.8 % on the last day of
#   the week and a strike with no settlement in sight.  THE +1 WEEK NOW STARTS
#   FROM 83.1 %, NOT 69.8 %.  All seven days of the anchor week have a report
#   (last week had six); samples analysed are up 28.4 %; alerts are up 11.4 %
#   day-on-day and 7.4 % week-on-week on WHO's count; 30 laboratories are
#   reporting against 26; and the Magambe point of control has resumed after its
#   eight-day strike.
#   WHY IT DOES NOT GO TO ZERO, and these are specific and dated: the
#   Cantine-Aloya massacres of 5 and 11 November cost MORE THAN A THOUSAND
#   CONTACTS AND THREE UNACCOUNTED CONFIRMED CASES; an indefinite nurses' strike
#   began in Butembo, Katwa and Musienene on or before 12 November and runs into
#   the +1 week; the Kasenyi CTE is explicitly not submitting case reports;
#   Bas-Uele is paralysed and performed no safe burials all week; Bafwasende's
#   response has been suspended since 24 October with two confirmed escapees
#   untraced; Tshopo's contact follow-up is 71 % and its laboratory is in reagent
#   stock-out; and only 51.0 % of investigated suspects reach a treatment centre
#   within 24 hours, down from 53.1 %.  1.0 % of a 460-case week is five cases.
#   THE SIGN IS TWO-SIDED, which is why most of this is carried in deliverable 5
#   (recoverable delay) rather than deliverable 4 (permanent loss): a strike that
#   settles inside the horizon produces a BACKLOG REBOUND, not a shortfall.

SHADE_CONTROL_MEASURES = 1.000
#   HELD AT EXACTLY NEUTRAL for a third run.  WHO AFRO (15 November) names five
#   epicentres "brought under control" - Mongbwalu, Nyankunde, Nizi, Rwampara and
#   Butembo - and the zone table agrees (they took 7, 1, 15, 13 and 3 cases).
#   THAT IS REAL CONTROL AND IT IS ALREADY IN THE TREND; asserting it again here
#   would double-count it.  The one control lever that could move independently
#   is vaccination and it cannot be counted: Ervebo is a Zaire-ebolavirus vaccine
#   whose efficacy against Bundibugyo SAGE declared unknown on 19 August 2026;
#   it is used compassionately rather than preventively; NORD-KIVU - the
#   high-CFR half of the epidemic - HAS 247 DOSES LEFT OF 3,600 AND AN "URGENT
#   NEED FOR 10,000"; Africa CDC puts continental availability at ~200,000 doses
#   against a stated need of at least 10 million; and the BDBV-specific
#   candidates (ChAdOx1, mRNA-1469) report in early 2027, far outside this
#   horizon.  Whatever downward pressure control exerts inside four weeks is
#   carried by G_LONG, where it belongs.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   -> THE +1 CENTRAL PATH IS ABOUT 460 CASES, i.e. +0.9 % ON THE OBSERVED WEEK.
#   THE STATEMENT IS A LOWER PLATEAU THAT HAS NOW HELD FOR TWO WEEKS, not a
#   decline and not a rebound.  Last run placed the central path 2.6 % above the
#   observed week because it did not want to extrapolate a single -9.9 % step;
#   that step has now been confirmed by a second observation, so there is less to
#   lean against and the central path sits almost exactly on the anchor week.

G_LONG = -0.025
#   HELD, after last run cut it from -0.008.  The cut was the largest this
#   parameter has ever taken and THE WEEK HAS CORROBORATED IT FROM FOUR
#   INDEPENDENT DIRECTIONS:
#     * the published model's R_T crossed below one (1.12 -> 0.978) with
#       P(R_t>1) 0.738 -> 0.445 and its weekly path flattened at ~520;
#     * the nine-team hub consensus revised down ~20 % in one week and now
#       declines gently, 446 -> 440 -> 427 -> 420, a slope of -2.0 %/week;
#     * positivity fell for a third consecutive week on a net 28 % wider;
#     * WHO AFRO named five epicentres brought under control.
#   -0.025/week is a halving time of 28 weeks; over the four-week horizon,
#   compounded through PHI, it moves the weekly count by about 2 %.
#   IT IS NOT CUT FURTHER, and these are the reasons:
#     * DEATHS ROSE 11.4 % and the reported death-to-case ratio is the second
#       highest of eleven weeks.
#     * ITURI REBOUNDED 21 % and Mandima, Bunia and Mangala are all growing.
#     * A NEW HEALTH ZONE OPENED (Watsa, 9 cases, detected through two community
#       deaths) and Haut-Uele grew 42 %.
#     * TSHOPO RESTARTED and Bafwasende broke a nineteen-day zero.
#     * THE ELEVEN-WEEK SLOPE IS -1.3 %/WEEK, i.e. HALF of -0.025; the
#       six- and eight-week windows are still POSITIVE.  -0.025 is already more
#       negative than every window except the four-week one and more negative
#       than both external models.
#     * US CDC's CFA still judges a rising Scenario C most likely.
#   THE HONEST STATEMENT IS UNCHANGED FROM LAST WEEK: THIS RUN FORECASTS A NEW,
#   LOWER PLATEAU, NOT A DECLINE.  The possibility of a sustained decline is
#   carried in the lower quantiles and in `peak_decline`, not in the median.

PHI = 0.75
#   Persistence of the path-level drift toward G_LONG.  Unchanged for nine runs.

TAU_DRIFT = 0.150
#   Path-level (persistent) uncertainty in the weekly rate.  Unchanged.  This is
#   the term that compounds fastest with horizon.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level:
#   one week's counting noise, present at every horizon and never accumulating.
#   CALIBRATION OVER SIXTEEN +1 PAIRS (realised / forecast, cases):
#     0.701 1.082 1.208 0.772 0.846 1.177 0.963 0.796 0.842 1.463 1.052 1.128
#     1.084 0.998 0.913 0.985
#   geometric mean 0.9836, log-sd 0.1906.  The model's own implied +1 log-sd is
#   sqrt(1/110 + 0.100^2 + 0.150^2) = 0.2039, i.e. THE MODEL IS 7 % WIDER THAN
#   THE EMPIRICAL SPREAD AND 1.7 % HIGH IN THE CENTRE OVER SIXTEEN RUNS.  WITH
#   SIXTEEN OBSERVATIONS THE SAMPLING ERROR ON A LOG-SD IS ABOUT 18 % RELATIVE
#   (sd / sqrt(2(n-1))), so a 7 % disagreement is a third of one standard error.
#   NO WIDTH CHANGE IS TAKEN AND NONE IS JUSTIFIED.  Narrowing the intervals to
#   chase a sixteen-point sample is the single easiest way to turn a
#   well-calibrated forecast into an overconfident one.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 * (week k-1 latent cases) +
#   0.55 * (week k latent cases).  Deaths lag cases by roughly half a week.
#   THIS WEEK IS THE CLEANEST DEMONSTRATION OF THE TERM THE SERIES HAS PRODUCED:
#   Nord-Kivu's cases fell 25 % while its deaths ROSE 17 %, because the deaths
#   belong to the previous week's 218 Nord-Kivu cases.  Unchanged.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME NINE
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  The two routes to the +1 death forecast therefore agree
#   by construction, which is the check that the ratio model is not quietly
#   importing a different view of the death series than the case series.
#   THE HUB DOES NOT FORECAST DEATHS, so its death candidate is its CASE
#   candidate carried through the observed FOUR-WEEK RATIO OF TOTALS
#   (1,003 deaths / 1,921 cases over the weeks ending 24 Oct - 14 Nov = 0.5242).
#   That is a derived value, not a published one, and it is labelled as such.
RATIO_4WK_OF_TOTALS = (sum(DEATHS_SERIES[-4:]) / float(sum(CASES_SERIES[-4:])))
DEATH_CANDS = {
    "flat": 245.0,                             # the anchor week
    "continuation": 245.0 * (245.0 / 220.0),   # 272.84
    "level4": (280 + 262 + 220 + 245) / 4.0,   # 251.75
    "level3": (262 + 220 + 245) / 3.0,         # 242.33
    "trend4": FITS["deaths"][4],               # 217.2
    "trend6": FITS["deaths"][6],               # 250.1
    "trend8": FITS["deaths"][8],               # 261.8
    "published": CAND_PUBLISHED_MODEL_DEATHS,  # 234.0
    "hub": CAND_HUB * RATIO_4WK_OF_TOTALS,     # 233.6  (derived, see above)
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 comes out at about 0.529, UP from 0.5027.  The observed
#   Sunday-Saturday reported death/case ratios are
#       0.469 0.503 0.475 0.511 0.447 0.512 0.472 0.550 0.521 0.486 0.537
#   mean 0.4974, log-sd 0.0637; the four-week ratio of totals is 0.5242 and the
#   anchor week's is 0.5373.  0.529 LANDS BETWEEN THE FOUR-WEEK RATIO AND THE
#   ANCHOR WEEK'S, having been DERIVED rather than chosen.  THE PREVIOUS RUN'S
#   0.5027 WAS SCORED AT 0.5373 - too LOW by 6.4 %, its second consecutive ratio
#   miss but in the opposite direction to the one before it, which is what a
#   mean-reverting ratio with a 0.064 log-sd should do.
#   WHAT PUSHES IT ABOVE THE FOUR-WEEK 0.524: Nord-Kivu's weekly ratio was 0.687
#   this week against Ituri's 0.496, and Nord-Kivu's 218-case week (ending
#   7 November) is still feeding deaths through LAG_W; WHO's 21-day comparison
#   has deaths up 15.5 % against cases up 5.5 %, concentrated in Nord-Kivu; and
#   the published model's own infection-based CFR is 0.50-0.55 at 30 % CrI with
#   a delay-corrected CONFIRMED CFR of 0.441-0.509.
#   WHAT KEEPS IT BELOW THE ANCHOR WEEK'S 0.537: Nord-Kivu's case share FELL to
#   35.7 % this week, so the high-CFR input to next week's deaths is smaller;
#   0.537 has been exceeded once in eleven weeks; and the eight-week death slope
#   (+2.65 %) is only a point above the case slope (+1.49 %).

RATIO_SD = 0.060
RATIO_WEEK_SD = 0.060
#   BOTH HELD for a third run.  The empirical log-sd of the ELEVEN observed
#   weekly ratios is 0.0637 (it was 0.0615 on ten), which the two components
#   together still exceed (sqrt(2) x 0.060 = 0.0849).  This week's ratio move
#   (+10.5 % in logs) is 1.6 empirical standard deviations - large, but exactly
#   the kind of move these parameters exist to accommodate, and the second
#   consecutive one in alternating directions.
#   RATIO_SD is the path-level (persistent) ratio error; RATIO_WEEK_SD is the
#   independent weekly wobble.

RATIO_MIN, RATIO_MAX = 0.30, 0.70
#   Hard clip on the path-level reported ratio.  The observed range over the
#   whole outbreak is 0.447-0.550, so the clip binds on essentially no path; it
#   exists to stop the lognormal tail producing a reported CFR outside anything
#   this outbreak has shown.

NB_SIZE_DEATHS = 125
#   Counting noise on deaths.  Larger than the case size (i.e. relatively less
#   noisy) because deaths are generated from a case path that already carries
#   its own noise.

N_PATHS = 200000
SEED = 20261117

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509 503 453 456
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105 +0.007
#   nested windows: 4wk -0.04346, 6wk +0.00230, 8wk +0.01494; mean -0.0087
#   THE CURRENT REGIME IS A SHALLOW DECLINE: -0.87 % per week.  That is the
#   first negative G_NOW on cases this series has produced.  Nominal halving
#   time 79 weeks, i.e. none in any meaningful sense.
#   Rt proxy with a ~15-day serial interval: exp(-0.0087 * 15/7) = 0.981.
#   THE OUTSIDE READS NOW BRACKET THIS CLOSELY, WHICH IS NEW.  The published
#   model, cut 9 November, puts R_T at 0.978 (90 % CrI 0.685-1.311) with
#   P(R_t>1) = 0.445 and a latest growth rate of -0.026 to +0.021 per day at
#   90 % - ESSENTIALLY THE SAME NUMBER as this estimator's 0.981, where a week
#   ago it was 1.12 against 1.003.  The nine-team hub consensus declines at
#   -2.0 %/week (446 -> 440 -> 427 -> 420).  WHO AFRO (15 November) says "400 to
#   500 new cases reported each week", which brackets 456.  WHO's own 21-day
#   comparison to 7 November is +5.5 % on cases, i.e. +1.8 %/week, still ABOVE
#   this estimator but far closer than the +10 % it printed a week ago.  US
#   CDC's CFA (2 November, data to 31 October) remains the one read ABOVE all of
#   these, judging a rising Scenario C most likely at moderate confidence.
#
# NEW CONFIRMED DEATHS (Sun-Sat): 264 300 224 202 213 222 225 280 262 220 245
#   log steps: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175 +0.108
#   nested windows: 4wk -0.05753, 6wk +0.01026, 8wk +0.02653; mean -0.0069
#   THE TWO METRICS HAVE CONVERGED ON A REGIME FOR THE FIRST TIME IN THIS SERIES:
#   cases -0.87 %/week against deaths -0.69 %/week, a gap of 0.18 points, where a
#   week ago it was +0.16 % against +1.19 % and the week before that +3.0 %
#   against +4.6 %.  BOTH ARE NOW SLIGHTLY NEGATIVE.  That convergence is why
#   the two metrics' regime probabilities below are closer than they have been.
#   WHO's 21-day death comparison is +15.5 % (763 against 660), concentrated in
#   Nord-Kivu (250 -> 323, +28.8 %), so the death side's outside read remains
#   well ABOVE this estimator - which is carried in TREND_BAND, not in G_NOW.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # -0.0087
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # -0.0069
#   The equal-weighted mean of three NESTED log-linear windows (4, 6 and 8
#   weeks).  Unchanged in definition for four runs.  It uses every observation
#   in each window, weights the tightest fit equally with the loosest, and does
#   not let any single week dominate.  Through section 3 it is also the trend
#   read that Numbers uses, at the same equal weights.

TREND_BAND = 0.0591
#   WIDENED SHARPLY, from 0.0404, and the widening is COMPUTED, not chosen.  It
#   is the four-way mean of two measures, per metric, of how well the current
#   regime is known:
#       2 sd across the three nested windows:  cases 0.0614, deaths 0.0892
#       2 se of the 6-week log-linear fit:     cases 0.0335, deaths 0.0522
#   whose mean is 0.05908.  WHAT MOVED, AND WHY IT IS HONEST: the cross-window
#   disagreement on CASES NEARLY DOUBLED (0.0325 -> 0.0614) and on DEATHS ROSE BY
#   HALF (0.0437 -> 0.0892), because the four-week windows plunged (cases -1.67 %
#   -> -4.35 %, deaths -1.34 % -> -5.75 %) while the eight-week windows stayed
#   positive.  LAST WEEK THIS PARAMETER NARROWED BECAUSE THE THREE WINDOWS
#   AGREED; THIS WEEK IT WIDENS BECAUSE THEY DO NOT.  THE CONSEQUENCE IS
#   DELIBERATE AND IT IS THE RIGHT ONE: a run that does not know whether the
#   current regime is -4 %/week or +1.5 %/week should call a wider range of
#   outcomes "continuation", not a narrower one.  One shared band is used because
#   the spec asks for one classification rule.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1249   band(2) 0.0977   band(3) 0.0867   band(4) 0.0807
#   At +1 this partitions next week's reported case count as
#       below 399      peak_decline
#       399 - 512      continued_trend
#       above 512      reacceleration
#   and next week's reported death count as
#       below 215      peak_decline
#       215 - 276      continued_trend
#       above 276      reacceleration
#   The +1 central paths, 460 cases and 242 deaths, sit inside `continued_trend`
#   on both metrics - the honest statement that A LOWER PLATEAU IS THE CURRENT
#   REGIME and another week near 456 would be its continuation, not a change.
#   NOTE THE BAND IS NOW WIDER THAN LAST WEEK'S (399-512 against 404-510 on
#   cases, 215-276 against 198-250 on deaths) and almost symmetric about the
#   anchor week, because it is centred on a G_NOW that is now very slightly
#   negative instead of flat.

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region ESCAPES the continued-trend region, which requires
#   band(h) < 0.10/h + |G_NOW|.  WITH G_NOW AT -0.0087 ON CASES AND -0.0069 ON
#   DEATHS AND band(1) = 0.1249 > 0.10, THE PLATEAU REGION IS ENTIRELY CONTAINED
#   IN CONTINUED_TREND AT EVERY HORIZON ON BOTH METRICS, SO `plateau` PRINTS 0.00
#   IN ALL SIXTEEN CELLS FOR A SECOND CONSECUTIVE RUN.
#   THIS IS DERIVED, NOT EXCUSED, AND IT IS THE DIRECT CONSEQUENCE OF THE REGIME
#   ITSELF BEING FLAT: when the current trend IS a plateau, a plateau outcome is
#   CONTINUATION, not change.  The spec's "up-then-down" paths are still
#   captured - they are classified on the NET endpoint change, which for such a
#   path is near zero, and near zero is now the middle of `continued_trend`.
#   IT IS ALSO MORE EMPHATICALLY TRUE THIS WEEK THAN LAST, because TREND_BAND
#   widened: the continued-trend region at +1 is now 113 cases wide against 106.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed -
# 15 imported from DRC and 5 locally acquired - and 2 deaths; last case 21 June,
# last patient discharged 16 July, Uganda declared transmission interrupted on
# 28 July and WHO completed the 42-day countdown on 27 August).  THAT IS
# TWENTY-ONE CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through the outbreak's largest
# weeks.  Verified for this window by ECDC's daily event pages (3, 5, 6, 9, 10,
# 11, 12, 13 and 16 November), WHO AFRO External Situation Report 25
# (10 November), the WHO Director-General's Member State briefing (11 November),
# WHO AFRO's news release of 15 November, Africa CDC's press briefing of
# 15 November, IOM's Multi-country Situation Report 26 (13 November) and the US
# CDC and NICD situation pages (both 16 November).  Every one of them lists the
# same four non-DRC countries with cases - Uganda (ended), France (ended), Kenya
# and Nigeria - and NO NEIGHBOUR APPEARS IN ANY OF THEM.
#
# *** A STRUCTURAL FACT THIS DELIVERABLE HAS BEEN UNDER-WEIGHTING, NOW CORRECTED.
#     UGANDA'S 20 CASES WERE CONFINED TO KAMPALA AND WAKISO DISTRICTS.  The index
#     case was a Congolese man admitted to a private hospital in KAMPALA on
#     11 May and confirmed retrospectively on 15 May; the subsequent cases were
#     his contacts and health workers, five of them nosocomial.  THE DEMONSTRATED
#     IMPORTATION PATHWAY INTO UGANDA WAS LONG-DISTANCE TRAVEL TO THE CAPITAL,
#     NOT A CROSSING AT MPONDWE.  And the Mpondwe / Kasindi-Lubiriha crossing and
#     its market HAVE BEEN CLOSED SINCE 28 MAY 2026 - reaffirmed on 13 NOVEMBER
#     2026 by State Minister for Health Dr Charles Ayume, who said reopening "is
#     not yet safe" with cases 20-30 km from the border.  The last three runs
#     moved the Uganda hazard largely on Mutwanga and the Kasindi corridor; that
#     channel is formally shut, and the one that actually produced Uganda's
#     outbreak is the air and long-road route to Kampala.
#
# WHAT CHANGED INSIDE DRC, AND HOW IT MOVES EACH NEIGHBOUR:
#   * THE KASINDI CORRIDOR COLLAPSED.  151 of 456 cases (33.1 %) against 211 of
#     453 (46.6 %) - an absolute fall of 28.4 % in a flat national week.  BENI
#     HALVED (112 -> 65) and MUTWANGA HALVED (40 -> 19).  The published model cut
#     Mutwanga's P(R_t>1) from 0.831 to 0.634 and Beni's from 0.762 to 0.339.
#   * ALL SIX UGANDA-FACING ITURI ZONES TOOK EXACTLY ZERO (Aru, Ariwara, Aungba,
#     Logo, Mahagi, Tchomia - UGANDA_FACING_NEW = 0).  The three zones Africa CDC
#     and WHO had listed as resurgent a week ago (Tchomia 10, Mahagi 2, Yakoma 4)
#     all took zero.  CAVEAT: INSP's SE43 put ARU AT THE HIGHEST Rt IN THE
#     COUNTRY, 2.98 [1.86-4.40], P(Rt>1) = 100 %, doubling 5 days, on 17 cases in
#     21 days to 25 October.  A zero from that zone is a surveillance signal, not
#     a true zero, and it is why the Uganda cut is 19 % and not 40 %.
#   * HAUT-UELE OPENED A NEW HEALTH ZONE AND GREW 42 %.  WATSA, 9 cases and 2
#     deaths from nothing, DETECTED THROUGH TWO COMMUNITY DEATHS rather than
#     through care-seeking; Isiro +6 and now the SECOND-HIGHEST-P(R_t>1) ZONE IN
#     THE COUNTRY at 0.756; Pawa +9, Wamba +6, Boma-Mangbetu +5, Rungu +2.
#     Haut-Uele is the second province by P(R_t>1) at 0.595.  Its zones feed the
#     Lasu and Nabiapai crossings into South Sudan and the Mbomou frontier with
#     CAR.  THIS IS THE LARGEST SINGLE DRIVER IN THIS DELIVERABLE THIS WEEK.
#   * TSHOPO RESTARTED: 96 -> 107 after a 4-case week, with Kabondo +5,
#     Makiso-Kisangani +3 and BAFWASENDE BREAKING A NINETEEN-DAY ZERO.  Kisangani
#     is the Congo-river port linking to Kinshasa, Brazzaville and, indirectly,
#     CAR and Angola - a pathway WHO's v4 Rapid Risk Assessment names explicitly
#     and the IHR Emergency Committee's 24 August Temporary Recommendations
#     address by calling for surveillance on inland-waterway vessels.  IOM has
#     identified 19 strategic river locations in Tshopo needing surveillance
#     points.  Tshopo's contact follow-up (71 %) is the worst in the country.
#   * NORD-UBANGI STALLED: 9 -> 10, Wapinda +1 and Yakoma zero, after three
#     consecutive weeks of growth.  Wapinda is still the highest-P(R_t>1) zone of
#     all 66 (0.869) but that is down from 0.939.
#   * A GEOGRAPHY CORRECTION THAT MATTERS FOR CAR.  The Nord-Ubangi cluster
#     (Yakoma, Wapinda) sits on the Ubangi UPSTREAM of Bangui, facing CAR's
#     Basse-Kotto and Mbomou prefectures.  ZONGO - the town opposite Bangui - IS
#     IN SUD-UBANGI, which has 2 cases and has taken none for more than three
#     weeks.  CAR's only documented screening post, M'Poko Bac at Bangui (filmed
#     30 October), therefore faces the DORMANT stretch, not the growing one, and
#     NO SCREENING POST, LABORATORY OR ISOLATION CAPACITY IS DOCUMENTED ANYWHERE
#     ON THE CAR SIDE OF THE NORD-UBANGI FRONTIER.
#   * THE DRC-SIDE BORDER MACHINERY, from N-0184's Tableau 5 (14 November):
#     132 of 160 PoE/PoC sites reporting (82.5 %) and 316,554 travellers recorded
#     across seven provinces at 97-99 % screening - but NORD-UBANGI REPORTS "N/A"
#     FOR EVERY FIELD, i.e. an affected province with no point-of-entry
#     surveillance at all; Sud-Kivu is at 5 of 9 sites (56 %), Bas-Uele 17 of 22,
#     Sud-Ubangi 3 of 5.  Butuhe (Nord-Kivu) has been closed since the
#     26 September security incident and N-0184 contains NO statement that it has
#     reopened; Avakubi (Tshopo) remains closed for insecurity.  N-0184 does not
#     mention Kasindi, Lubiriha, Mpondwe or Uganda ANYWHERE.
#     Cumulative confirmed cases detected AT points of entry: Ituri 72,
#     Nord-Kivu 10, everywhere else zero.
#   * TWO IMPORTATIONS HAVE NOW FORMALLY CLOSED WITH ZERO COMMUNITY TRANSMISSION.
#     KENYA: 9 confirmed / 2 deaths, last case 20 October, LAST PATIENT
#     DISCHARGED 11 NOVEMBER AND THE 42-DAY COUNTDOWN BEGUN; all 135 listed
#     contacts completed 21-day quarantine, 8 of whom tested positive and ALL OF
#     WHOM WERE ALREADY IN QUARANTINE AT ONSET.  NIGERIA: one imported case,
#     evacuated to Switzerland 26 October and discharged in Geneva 11 November;
#     ALL 62 CONTACTS COMPLETED 21-DAY MONITORING BY 13 NOVEMBER WITH NO
#     SECONDARY CASE.  THIS IS THE STRONGEST EVIDENCE IN THIS DELIVERABLE AND IT
#     IS NOW A CLOSURE RATHER THAN AN OBSERVATION IN PROGRESS.
#
# THE OUTSIDE CHECKS ON THE ORDERING.  WHO's regional prioritisation, restated
# unchanged in Situation Report 25 (7 November), is Priority 1A = DRC and Kenya;
# Priority 1B = Uganda, Central African Republic, South Sudan, Republic of the
# Congo, Burundi, Rwanda; Priority 2 = Angola, Ethiopia, Tanzania, Zambia.  THIS
# RUN'S TOP SIX AND BOTTOM THREE MATCH THAT SPLIT EXACTLY, for a fourth run.
# WHO's formal risk rating is unchanged - DRC very high, land neighbours HIGH,
# rest of the African region and global low - and the promised Rapid Risk
# Assessment revision is STILL unpublished (v4 of 14 August remains current).
# WHO's v4 RRA names "Uganda, the Central African Republic and South Sudan ... of
# particular concern for importation given their proximity, high population
# mobility and connectivity", adding for CAR and South Sudan "high humanitarian
# needs, population displacement, insecurity and underlying limitations in
# health-system capacity".  Fanelli et al. (medRxiv v2, 4 September) rank SOUTH
# SUDAN THE HIGHEST-IMPORTATION-RISK COUNTRY ON THE CONTINENT and place the
# largest readiness gaps in South Sudan, Burundi and CAR, while identifying
# Zambia and Tanzania as combining importation risk with HIGH healthcare capacity
# AND HIGH emergency preparedness; it excludes Uganda entirely.

EXPOSURE_ELASTICITY = 0.80
#   RAISED from 0.70.  Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  The elasticity says how much of a change in
#   the NATIONAL count should be passed through to BORDER exposure.
#   IT WAS LOWERED TWICE BECAUSE CORE AND PERIPHERY WERE DIVERGING - the national
#   total fell while the border corridor grew.  THAT DIVERGENCE HAS REVERSED
#   COMPLETELY: this week the national count was FLAT (+0.7 %) while the
#   Kasindi corridor fell 28.4 % in absolute terms and its share fell 13.5
#   points, and every Uganda-facing Ituri zone took zero.  The border is now
#   moving FASTER DOWN than the nation, not slower, so there is no longer any
#   case for damping the pass-through and the parameter returns toward neutral.
#   It is not taken to 1.0 because the mechanism that justified damping is real
#   in both directions and will recur: Haut-Uele grew 42 % in the same flat week.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case confirmed 14 October).

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0545 -> 0.0440, CUT 19.3 %, THE LARGEST CUT OF THE RUN AND
    #    THE LARGEST THIS PARAMETER HAS EVER TAKEN.  IT REVERSES LAST RUN'S
    #    +10.1 % RAISE, WHICH RESTED ENTIRELY ON TWO THINGS THAT HAVE BOTH
    #    UNWOUND IN ONE WEEK.
    #    (a) MUTWANGA HALVED, 40 -> 19 new cases, and the Kasindi corridor's
    #        absolute count fell 28.4 % (211 -> 151) with its share down from
    #        46.6 % to 33.1 %.  Beni halved, 112 -> 65.  The published model cut
    #        Mutwanga's P(R_t>1) 0.831 -> 0.634 and Beni's 0.762 -> 0.339.
    #    (b) THE LAKE ALBERT / WEST NILE CHANNEL WENT SILENT AGAIN.  All six
    #        Uganda-facing Ituri zones took EXACTLY ZERO on both metrics, and the
    #        three that Africa CDC and WHO had listed as resurgent a week ago -
    #        Tchomia, Mahagi, Yakoma - all took zero.
    #    (c) THE STRUCTURAL CORRECTION ABOVE: Uganda's own 20 cases occurred in
    #        KAMPALA AND WAKISO, via travel to the capital, not at Mpondwe; and
    #        the Mpondwe / Kasindi-Lubiriha crossing has been CLOSED SINCE
    #        28 MAY, reaffirmed closed on 13 NOVEMBER by Minister Ayume.
    #    (d) UGANDA'S POSTURE TIGHTENED FURTHER AND IS WELL DOCUMENTED: traveller
    #        locator forms for ALL arrivals and a transit ban for travellers with
    #        recent DRC history (25 October); a five-day joint Uganda-Rwanda
    #        cross-border field simulation at Katuna/Gatuna concluding
    #        12 NOVEMBER; a Uganda-DRC joint cross-border coordination meeting at
    #        ARUA CITY on 4 NOVEMBER agreeing joint resolutions on movement of
    #        high-risk and deceased persons, surveillance, RCCE and direct
    #        incident-manager information sharing; Africa CDC unlocking US$25m
    #        from the Pandemic Fund; and Kaseya's assessment on 15 November that
    #        Uganda is "under control".
    #    (e) TWENTY-ONE CONSECUTIVE WEEKS OF ZERO.
    #    WHAT STOPS THE CUT GOING FURTHER, and it keeps Uganda clearly first:
    #    ARU'S SE43 Rt OF 2.98 WITH P(Rt>1) = 100 % AGAINST A REPORTED ZERO; the
    #    ~32 porous footpath crossings beside the closed Mpondwe post and IOM's
    #    count of 17 priority points of entry in Kasese district, 13 OF THEM
    #    INFORMAL; TEN CONGOLESE NATIONALS INTERCEPTED ENTERING ILLEGALLY THROUGH
    #    ECHUYA NATIONAL PARK, REPORTED 13 NOVEMBER, with Kigezi health officials
    #    on high alert; Butuhe PoC still closed on the DRC side with no reopening
    #    statement; and Uganda publishing no routine alert log, so its silence is
    #    weak evidence of absence.
    #    LEVEL CHECK: 0.0440/week gives P(import by +4) = 0.161 and, at twenty-one
    #    weeks of observed zero, exp(-21 * 0.0440) = 0.397 - the observed record
    #    is comfortably consistent with this hazard.
    "Uganda": 0.0440,

    # 2. CENTRAL AFRICAN REPUBLIC - 0.0265, HELD EXACTLY, on genuinely two-sided
    #    evidence that nets to nothing.
    #    AGAINST: the Nord-Ubangi cluster STALLED after three weeks of growth
    #    (9 -> 10, Wapinda +1, Yakoma zero), the published model cut the
    #    province's P(R_t>1) from 0.914 to 0.765 and Wapinda's from 0.939 to
    #    0.869, and Sud-Ubangi - the province facing the Bangui crossing - has
    #    taken nothing for more than three weeks.
    #    FOR: (i) IOM's Situation Report 26 records TWO ALERTS IDENTIFIED AND
    #    VERIFIED/REFERRED IN CAR during 2-8 November - the first CAR-side alert
    #    activity this series has seen; (ii) Africa CDC's Kaseya named CAR a
    #    MAJOR CONCERN on 15 November; (iii) HAUT-UELE GREW 42 % WITH A NEW ZONE,
    #    and Haut-Uele and Bas-Uele face CAR's Mbomou prefecture in the
    #    south-east, so the CAR-facing exposure is no longer only the Ubangi;
    #    (iv) the geography correction above - CAR's only documented screening
    #    post faces the dormant stretch, and NOTHING AT ALL is published for the
    #    prefectures facing Nord-Ubangi: no alert count, no test log, no
    #    isolation bed, no laboratory inventory, no screening throughput; (v)
    #    Nord-Ubangi still prints "N/A" for every point-of-entry field in INSP's
    #    own table and has no Ebola treatment centre; (vi) Fanelli et al. give
    #    CAR LOW healthcare capacity AND LOW emergency preparedness - the worst
    #    pair of the nine.
    #    ONE ASSET THAT MUST NOT BE COUNTED AS PROTECTION: CAR ran a preventive
    #    ERVEBO campaign January-April 2026 across all 35 health districts,
    #    52,010 doses and >41,400 people at 84 % coverage.  ERVEBO IS LICENSED
    #    AGAINST ZAIRE EBOLAVIRUS AND WHO'S OWN RRA STATES AVAILABLE VACCINES ARE
    #    NOT APPROVED FOR BDBV, so this campaign is not BDBV protection and is
    #    not reflected in the number below.  CAR's only documented laboratory
    #    asset is a mobile laboratory at OBO in the far south-east - which is at
    #    least on the Haut-Uele/Bas-Uele frontier, and is the reason this is a
    #    hold rather than a raise.
    "Central African Republic": 0.0265,

    # 3. SOUTH SUDAN - 0.0192 -> 0.0235, RAISED 22.4 %, THE LARGEST RAISE OF THE
    #    RUN, AND IT NARROWS THE GAP TO CAR TO ALMOST NOTHING.
    #    (a) THE HAUT-UELE DRIVER TURNED SHARPLY UP AND OPENED A NEW FRONT.  The
    #        province took 37 new confirmed against 26 (+42.3 %) and A NEW HEALTH
    #        ZONE, WATSA, APPEARED AT 9 CASES AND 2 DEATHS - the only new zone in
    #        the country in the window, and one DETECTED THROUGH TWO COMMUNITY
    #        DEATHS, i.e. found by corpse rather than by care-seeking.  ISIRO IS
    #        NOW THE SECOND-HIGHEST-P(R_t>1) ZONE IN THE COUNTRY (0.756) and
    #        Haut-Uele the second-highest province (0.595).  SSHAP documents the
    #        Lasu crossing as road-linked to Haut-Uele, Nabiapai (with a weekly
    #        border market drawing 800-1,000 crossings at weekends) likewise, and
    #        gold moving from Yei into Aba in Haut-Uele.
    #    (b) WHO HAS PUBLISHED AN EXPLICIT NUMERIC IMPORTATION ESTIMATE FOR THIS
    #        COUNTRY AND ONLY THIS COUNTRY, AND IT HAS RISEN: "the risk of
    #        importation rose from 67 % in June to 99 % in October 2026", and WHO
    #        states the risk is NATIONWIDE, not confined to border counties
    #        (WHO AFRO, 12 November 2026).
    #    (c) THE ALERT STREAM IS REAL AND ONGOING: 76 cumulative BVD alerts by
    #        30 October, all investigated, 33 laboratory-negative; a 48-year-old
    #        farmer in MOROBO COUNTY who had recently travelled to DRC died on
    #        1 November and tested negative twice - CONFIRMED AS YELLOW FEVER ON
    #        10 NOVEMBER; an Aweil alert ruled out on 5 November; AND A YEI ALERT
    #        REPORTED AS PENDING LABORATORY RESULTS AROUND 12-13 NOVEMBER FOR
    #        WHICH NO RESULT IS PUBLISHED AT THE CUTOFF.  IOM additionally
    #        records a suspected case referred for investigation during
    #        2-8 November on 226,682 screenings.
    #    (d) WHO'S OWN VERDICT FROM THE 19-24 OCTOBER FULL-SCALE SIMULATION:
    #        SOUTH SUDAN "CAN DETECT BVD BUT CANNOT YET CONTAIN IT SAFELY".
    #        National readiness 72.5 % at end-October (29 % May, 46 % June, 65 %
    #        July), but pillar-level gaps of laboratory 60 %, POINT-OF-ENTRY
    #        SURVEILLANCE 40 % and IPC 33 %; temporary infectious-disease units
    #        in only 8 of 15 high-risk counties; mobile laboratory deployment
    #        still needed; and ~US$2m secured against US$11.8m required.
    #    (e) THE CORRIDOR IS THE LARGEST OF ANY DRC LAND BORDER AND IT IS OPEN.
    #        SSHAP measured ~1,000 people/day on the Bunia-Aru-Kengezi
    #        Base/Morobo route in late May.  SOUTH SUDAN'S BORDERS WITH BOTH DRC
    #        AND UGANDA REMAIN OPEN WHILE THE DRC-UGANDA BORDER IS CLOSED - so
    #        the closure of one route concentrates movement on this one, a point
    #        SSHAP makes explicitly.  Informal "panya" routes run Moyo-Kajo-Keji,
    #        Morobo-Lasu and around Yei; fighting in Morobo displaced ~6,000
    #        people toward Juba County in late 2026.
    #    (f) Kaseya named South Sudan a MAJOR CONCERN on 15 November; Fanelli et
    #        al. rank it the highest-importation-risk country on the continent.
    #    AGAINST A LARGER RAISE: DUNGU, the Haut-Uele zone actually on the border,
    #    is still at ONE cumulative case and has taken zero for seven weeks, and
    #    Watsa/Isiro/Pawa are 200-400 km inside DRC.
    "South Sudan": 0.0235,

    # 4. RWANDA - 0.0103 -> 0.0096, trimmed 6.8 %.  THE DRIVER THAT HELD IT
    #    STEADY HAS REVERSED: Nord-Kivu was the growing half of the epidemic a
    #    week ago and is now the shrinking one (218 -> 163, -25 %), and what
    #    growth remains is in the FAR NORTH (Beni, Oicha, Mabalako, Kalunguta),
    #    ~350 km from Goma.  GOMA TOOK ZERO AGAIN and still stands at one
    #    cumulative case; KAYNA, the southern Nord-Kivu zone on the Goma axis,
    #    took zero and stands at three; SUD-KIVU HAS BEEN DORMANT AT THREE CASES
    #    SINCE 29 MAY, now nearly six months.  Rwanda's posture is documented and
    #    unchanged: foreign nationals who have been in DRC within 30 days are
    #    DENIED ENTRY, residents are quarantined, land-border and Kigali airport
    #    screening are reinforced, IOM has installed thermal scanners at Rusizi I,
    #    Rusizi II and Gatuna; and Rwanda completed a five-day joint cross-border
    #    simulation with Uganda at Katuna/Gatuna on 12 NOVEMBER.  Kaseya's
    #    15 November warning about the Goma/Bukavu axis is CONDITIONAL on a
    #    southward spread that has not happened.  TRIMMED ONLY SLIGHTLY, because
    #    the exposure is corridor volume - Goma-Gisenyi is one of Africa's busiest
    #    land crossings and the Rwanda-M23 border reopened in July 2026 - not
    #    adjacent incidence, and a July 2026 mobility preprint found the Lancet
    #    ensemble MISCLASSIFIED Rwanda as low-risk.  NO RWANDAN MINISTRY UPDATE
    #    OF ANY KIND EXISTS AFTER JUNE 2026.
    "Rwanda": 0.0096,

    # 5. REPUBLIC OF THE CONGO - 0.0080 -> 0.0092, RAISED 15 %, restoring most of
    #    the cut taken last week when Kisangani stalled.  THE DRIVER CAME BACK:
    #    Tshopo 96 -> 107 after a 4-case week, with KABONDO +5, MAKISO-KISANGANI
    #    +3, MANGOBO +1, TSHOPO ZS +1 AND BAFWASENDE BREAKING A NINETEEN-DAY ZERO
    #    on 12 November.  The pathway is explicitly named in the sources rather
    #    than inferred: WHO's v4 Rapid Risk Assessment flags BDBV cases in
    #    KISANGANI, "a major port linking the Congo River to Kinshasa and
    #    connecting to the Republic of the Congo and indirectly to CAR and
    #    Angola", and warns that many river sites are informal landing stages and
    #    small private ports OUTSIDE FORMAL PUBLIC HEALTH OVERSIGHT; the IHR
    #    Emergency Committee's Temporary Recommendations of 24 August call for
    #    BDBV surveillance on INLAND WATERWAY VESSELS; and IOM has identified 19
    #    STRATEGIC RIVER LOCATIONS IN TSHOPO needing additional surveillance
    #    points.  Tshopo's contact follow-up is the WORST IN THE COUNTRY (71 %),
    #    its laboratory is in reagent stock-out with two RadiOne modules down, it
    #    performed ZERO safe burials on five of the week's seven days, and
    #    Bafwasende's response has been suspended since 24 October with two
    #    confirmed escapees still untraced - so a Tshopo count is a floor.
    #    AGAINST A LARGER RAISE: the Brazzaville-Kinshasa flow is conditional on
    #    KINSHASA being seeded, which has not happened in eight months; Fanelli et
    #    al. place the Republic of the Congo OUTSIDE the continental high-risk
    #    quartile, alone among the DRC's land neighbours; its documented posture
    #    is reasonable (screening at Brazzaville Beach and Maya-Maya, isolation
    #    capacity at the university and military hospitals, 55 health workers and
    #    ~30 PoE officers trained, >25 tonnes of supplies, community engagement at
    #    Betou, Liranga, Boukoulou and Mossaka); and NO REPUBLIC-OF-THE-CONGO
    #    ITEM OF ANY KIND HAS BEEN PUBLISHED SINCE 1 JULY 2026.
    "Republic of the Congo": 0.0092,

    # 6. BURUNDI - 0.0075, HELD.  The week produced the FIRST POSITIVE
    #    MEASUREMENT this deliverable has ever had for Burundi, and it is a clean
    #    zero: IOM records 38,941 SCREENINGS WITH 0 ALERTS AND 0 REFERRALS during
    #    2-8 November.  Sud-Kivu, the only DRC province adjoining Burundi, has
    #    been dormant at three cases since 29 May.  AGAINST TRIMMING ON THAT: a
    #    screening is not a test, and the DRC-side gap is unchanged and serious -
    #    the three Burundi-facing Sud-Kivu points of entry (KAVIMVIRA, KALUNDU
    #    PORT and BARAKA) have NO ISOLATION FACILITIES and Sud-Kivu's PoE
    #    reporting completeness is 56 % (5 of 9 sites in N-0184).  N-0184 records
    #    a body repatriated FROM BURUNDI to Uvira for burial - the wrong
    #    direction for risk, but a demonstration that the corridor carries
    #    deceased persons, which IOM names as the pathway formal screening cannot
    #    see.  NO BURUNDI-SPECIFIC ITEM DATED ANYWHERE IN OCTOBER OR NOVEMBER
    #    EXISTS; the most recent national item of any kind is from August.
    #    Fanelli et al. place Burundi in the lowest readiness tier - high
    #    importation risk with intermediate-low healthcare capacity and LOW
    #    emergency preparedness - which is reflected in LOCAL_GIVEN_IMPORT rather
    #    than here.
    "Burundi": 0.0075,

    # 7. TANZANIA - 0.0045, HELD.  Its nearest affected DRC province (Sud-Kivu,
    #    3 cases, dormant since May) is ~700 km from its nearest crossing and the
    #    frontier is a lake.  Travel Advisory No. 18 (17 October) widened
    #    screening from DRC/Uganda arrivals to ALL incoming travellers at air,
    #    land and sea points of entry, with a mandatory online Traveller Health
    #    Surveillance Form before departure and 21-day follow-up of high-risk
    #    travellers; at Kigoma Lake Port screening begins ON THE WATER, with
    #    thermal and handheld scanners used BEFORE passengers disembark.  Fanelli
    #    et al. place Tanzania among the best-placed high-risk countries - high
    #    healthcare capacity AND high emergency preparedness.  NO
    #    TANZANIA-SPECIFIC ITEM DATED IN THIS WINDOW EXISTS.  WHO keeps it in
    #    Priority 2.
    "Tanzania": 0.0045,

    # 8. ZAMBIA - 0.0028, HELD.  Five formal DRC crossings are screened
    #    (Kasumbalesa, Kashiba, Mokambo, Jimbe, Chembe) under ZNPHI coordination,
    #    but THE AFFECTED PROVINCES DO NOT BORDER ZAMBIA - exposure is via
    #    long-distance road freight through Katanga, ~1,000 km away - and
    #    Zambia's only 2026 event is two suspected cases on 30 May, BOTH
    #    NEGATIVE, plus a Luanshya VHF alert negative for both Ebola and Marburg.
    #    Fanelli et al. place it in the high-risk quartile on mobility but pair
    #    that with HIGH healthcare capacity and HIGH emergency preparedness.  NO
    #    ZAMBIA-SPECIFIC ITEM DATED AFTER AUGUST 2026 EXISTS.
    "Zambia": 0.0028,

    # 9. ANGOLA - 0.0022, HELD.  ANGOLA IS THE LARGEST INFORMATION VOID OF THE
    #    NINE AND IT HAS NOW LASTED FIVE AND A HALF MONTHS: NO EBOLA-RELATED
    #    REPORTING FOR ANGOLA OF ANY KIND AFTER EARLY JUNE 2026 WAS FOUND IN
    #    PORTUGUESE, ENGLISH OR FRENCH.  The border provinces were placed on
    #    "maximum health alert" across a 2,511 km frontier in seven provinces;
    #    Cabinda's governor flagged informal crossings as the principal concern;
    #    the Lunda Norte training item that is usually cited dates from SEPTEMBER
    #    2025, not 2026.  NO AFFECTED DRC PROVINCE BORDERS ANGOLA, so exposure is
    #    via Kinshasa air and river links - the same Kisangani-Kinshasa axis
    #    WHO's v4 RRA names, which is the one reason not to cut it even as
    #    Tshopo's restart argues marginally the other way.  The hazard is held
    #    BECAUSE THE ABSENCE IS OF INFORMATION, NOT OF RISK.
    "Angola": 0.0022,
}

LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones best able to hold it.  The ranking follows
    # Fanelli et al. (medRxiv v2, 4 Sep 2026), the one quantitative readiness
    # assessment covering eight of the nine, which places LOW healthcare capacity
    # AND LOW emergency preparedness in CAR, low capacity with intermediate-low
    # preparedness in South Sudan, LOW preparedness in Burundi, and identifies
    # Zambia and Tanzania as combining importation risk with HIGH capacity AND
    # HIGH preparedness.  (It excludes Uganda, whose value is set from the
    # Ugandan evidence instead.)
    #
    # EVERY VALUE FALLS BY 0.01, INCLUDING UGANDA'S THIS TIME.  THE REASON IS A
    # CLOSURE, NOT MERELY MORE ELAPSED TIME: BOTH IMPORTATION EPISODES OUTSIDE
    # THE NEIGHBOUR SET HAVE NOW FORMALLY ENDED WITH ZERO COMMUNITY TRANSMISSION.
    # Kenya's last patient was discharged on 11 NOVEMBER and the 42-day countdown
    # began; all 135 listed contacts completed 21-day quarantine, and the 8 who
    # tested positive WERE ALL ALREADY IN QUARANTINE AT ONSET, i.e. not one chain
    # escaped into the community.  Nigeria's 62 contacts all completed 21-day
    # monitoring by 13 NOVEMBER with no secondary case, its index having been
    # evacuated to Switzerland and discharged in Geneva on 11 November.  Two
    # independent importations into two different health systems produced, in
    # total, zero community transmission and are now closed.
    # UGANDA IS NO LONGER EXEMPTED FROM THE TRIM.  It was held at 0.44 last week
    # on the argument that, with four Uganda-facing Ituri zones resurgent and
    # Mutwanga tripling, a first Ugandan case would likely be found inside an
    # already-running chain.  ALL SIX OF THOSE ZONES TOOK ZERO THIS WEEK and
    # Mutwanga halved, so that argument no longer holds; and Uganda's own
    # outbreak, 15 importations producing 5 secondary cases, was interrupted in
    # eight weeks.
    "Central African Republic": 0.65,
    "South Sudan": 0.60,
    "Burundi": 0.58,
    "Republic of the Congo": 0.55,
    "Angola": 0.47,
    "Uganda": 0.43,
    "Rwanda": 0.37,
    "Zambia": 0.35,
    "Tanzania": 0.35,
}
#   ONE STRUCTURAL FACT APPLIES TO ALL NINE: there is still no licensed
#   Bundibugyo vaccine or therapeutic.  Ervebo is rVSV-ZEBOV, a Zaire-ebolavirus
#   vaccine, and SAGE concluded on 19 August 2026 that evidence was insufficient
#   to support programmatic use for BVD.  NO NEIGHBOUR HAS A DOCUMENTED
#   BDBV-SPECIFIC STOCKPILE OR RING-VACCINATION PLAN; CAR's 41,400-person Ervebo
#   campaign of January-April 2026 is the only large neighbour vaccination event
#   found and it is Zaire-species and pre-outbreak.  The BDBV-specific candidates
#   added to the TUMAINI platform trial on 4 November (ChAdOx1, Oxford/Serum
#   Institute of India; mRNA-1469, Moderna) report in EARLY 2027, far outside
#   this horizon.  MSF called on 10 November for the compassionate-use
#   restrictions on Ervebo to be lifted and noted that SAGE was to meet on
#   17 NOVEMBER - the information cutoff, with no published outcome.
#
#   DRIVERS THAT COULD NOT BE ASSESSED, stated so the absences are not read as
#   zeros:
#     * NO WHO AFRO EXTERNAL SITUATION REPORT 26 (the latest is 25, data to
#       7 November), NO NEW DISEASE OUTBREAK NEWS (DON625 of 6 November remains
#       current) and NO UPDATED RAPID RISK ASSESSMENT (v4 of 14 August remains
#       current and DON625 says the revision is in progress).  So there is no
#       neighbour-readiness table dated inside the window.
#     * NO AFRICA CDC EXECUTIVE BRIEF NUMBERED 160 OR ABOVE and no Epidemic
#       Intelligence Weekly Report after October; the latest Africa CDC BVD
#       situational report on its knowledge hub is 4 November.  So the Africa CDC
#       death series could not be re-measured against WHO's inside the window.
#     * NO 2026 IHR, JEE OR SPAR CAPACITY SCORE WAS RETRIEVED FOR ANY OF THE
#       NINE.  A country-level readiness percentage is published for SOUTH SUDAN
#       ALONE (72.5 %).
#     * NO GENEXPERT OR PCR SITE INVENTORY EXISTS FOR ANY OF THE NINE; only
#       South Sudan's national laboratory and CAR's Obo mobile laboratory are
#       documented by platform and location.
#     * NO ISOLATION OR TREATMENT-BED COUNT IS PUBLISHED FOR ANY NEIGHBOUR.
#     * NOTHING AT ALL IS PUBLISHED FOR THE CAR PREFECTURES FACING THE
#       NORD-UBANGI CLUSTER - no alert count, no test log, no bed, no laboratory,
#       no screening throughput.  The IFRC Emergency Plan of Action MDRCF026
#       exists on ReliefWeb but returned HTTP 403 to every fetch attempt and is
#       an acknowledged unread source.
#     * FIVE OF THE NINE PRODUCED NO NATIONAL REPORTING OF ANY KIND IN THE
#       WINDOW - Rwanda (nothing since June), Republic of the Congo (nothing
#       since 1 July), Burundi (nothing since August), Zambia (nothing since
#       August) and Angola (nothing since early June).  Their absence of cases is
#       an absence of any statement either way, not a positive denial.
#     * THE SOUTH SUDAN YEI ALERT OF ~12-13 NOVEMBER HAS NO PUBLISHED RESULT at
#       the cutoff, and South Sudan's 15 priority counties are not named.
#     * BOTH PUBLISHED RISK MODELS PRE-DATE THE NORD-UBANGI, TSHOPO AND HAUT-UELE
#       EXPANSION (Fanelli data to 22 August; the Lancet ID ensemble calibrated to
#       Ituri), so their country rankings - notably Republic of the Congo = low -
#       may understate current exposure via the Congo/Ubangi river axis.  The
#       Lancet ensemble's per-country probabilities remain paywalled and were
#       read from secondary reporting.
#     * IOM's latest full multi-country situation report is No. 26 (data 2-8
#       November); no Mpondwe, Bwera or Kasindi throughput figure of any kind
#       exists in it or anywhere else.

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
    "cases":  (0.410, 0.250, 0.645),
    "deaths": (0.610, 0.390, 0.860),
}
#   CASES: MEDIAN RAISED 0.395 -> 0.410, THE FIRST UPWARD MOVE IN FOUR RUNS,
#   with both tails widened slightly (0.245 -> 0.250 and 0.625 -> 0.645).
#     THE REASON IS THE SURVEILLANCE ARITHMETIC OF SECTION 2(b), AND IT IS THE
#     STRONGEST ASCERTAINMENT SIGNAL THIS SERIES HAS PRODUCED FROM ITS OWN DATA:
#     THE NET WIDENED 28.4 % AND THE COUNT DID NOT MOVE.  Samples analysed
#     3,225 (7-day-equivalent) -> 4,142; positivity 13.7 % -> 11.0 %, a third
#     consecutive fall and now 36 % below the 17.2 % of three weeks ago;
#     laboratories reporting 26 -> 30 against 2 at onset, with combined capacity
#     above 5,000 samples/day; alerts +11.4 % day-on-day; contact follow-up
#     recovered from an ending 69.8 % to an ending 83.1 %; and all seven days
#     reported where last week had six.  A SUBSTANTIALLY WIDER NET HOLDING A FLAT
#     COUNT IS THE SIGNATURE OF A RISING DETECTED SHARE.
#     THE SECOND REASON IS THAT THE INDEPENDENT MODEL'S ASCERTAINMENT NUMBERS
#     ARE NOW USABLE.  At the 4 November cut they came from a fit with R-hat
#     2.145 and bulk ESS 5; at the 9 November cut that fit has R-hat 1.050 and
#     ESS 41.  Build 3515 carries onset-curve ascertainment at 0.375-0.445
#     (30 % CrI) and 0.273-0.559 (90 %), a national reporting fraction
#     p_drc_national at 0.530-0.642 (30 %) and 0.384-0.840 (90 %), and cumulative
#     infections of 19,915-23,745 (30 %) and 15,800-32,172 (90 %) against 11,042
#     confirmed at its cut - AN IMPLIED INFECTION-ASCERTAINMENT OF 0.465-0.554 AT
#     30 % AND 0.343-0.699 AT 90 %.  THE MODEL THEREFORE STILL CARRIES THREE
#     DIFFERENT NUMBERS - about 0.41 (onset curve), about 0.51 (infection ratio)
#     and about 0.59 (reporting fraction).  THE PUBLISHED MEDIAN HERE, 0.410,
#     SITS ON THE LOWEST OF THE THREE and the hi90 of 0.645 covers the middle
#     one; the top one is reachable only in the far upper tail.
#   AGAINST A HIGHER RATE, all dated in the window, and they are why the move is
#   0.015 and not 0.05:
#     * AFRICA CDC'S KASEYA, 15 NOVEMBER: "over 80 % of new cases emerged outside
#       contact lists" and the outbreak is "still not under control".  (Africa
#       CDC's 5 November briefing put the same figure above 85 % and quantified
#       the cause: 137,565 contacts actually listed against the 641,940 the
#       2018-2020 ratio of 57 contacts per confirmed case would imply - 21.4 % of
#       the historical benchmark.)
#     * THE CANTINE-ALOYA MASSACRES COST MORE THAN A THOUSAND CONTACTS AND THREE
#       UNACCOUNTED CONFIRMED CASES (WHO DG, 11 November), with hundreds of
#       confirmed and suspected patients fleeing (Africa CDC, 8 November).
#     * ECDC STATES ON EVERY DATED PAGE IN THE WINDOW that the DRC outbreak "is
#       likely larger than currently reported", and MSF (11 November) that "the
#       real figures are likely higher".
#     * INSP'S OWN SE43 BULLETIN REPORTS A STRUCTURAL SURVEILLANCE HOLE: "37
#       zones de sante sans notification sur > 6 mois ... dont 7 sans
#       notification > 12 mois", and "39 % des ZS sans notification sur > 6 mois
#       sont dans la province de Ituri, province la plus touchee par la MVE".
#     * ARU'S SE43 Rt OF 2.98 WITH P(Rt>1) = 100 % AGAINST A REPORTED ZERO THIS
#       WEEK; Bafwasende's response suspended since 24 October with two confirmed
#       escapees untraced; the Kasenyi CTE not submitting case reports; Bas-Uele
#       with no functional treatment centre.
#     * THE STANDING STRUCTURAL ANCHORS, unchanged: DRC counts ZERO probable
#       cases nationally and US CDC records suspected cases and deaths as
#       "temporarily excluded from the count"; Africa CDC's "30-40 % of cases are
#       detected" (20 August, carried forward in the US CDC CFA scenario
#       assessment of 2 November); WHO's 14 July statement that the true toll is
#       "at least double" (a rate of at most 0.50); THE IHR EMERGENCY
#       COMMITTEE'S 28 AUGUST CONCLUSION THAT TRUE INFECTIONS COULD BE THREE TO
#       FOUR TIMES REPORTED (a rate of 0.25-0.33, which is where the lo90 sits);
#       and Fujiwara & Nishiura (New Microbes New Infect 2026;72:101811, 7 July),
#       who estimate R0 at 3.26 (95 % CI 3.01-3.52) from suspected-plus-confirmed
#       growth against 8.90 (7.17-10.87) from confirmed-only growth and attribute
#       the whole discrepancy to ascertainment.
#     NO SEROSURVEY, NO CAPTURE-RECAPTURE AND NO BURIAL-BASED BURDEN ESTIMATE
#     EXISTS FOR THIS OUTBREAK; every number above is model- or process-based,
#     AND NO AGENCY PUBLISHED AN UNDER-ASCERTAINMENT MULTIPLIER IN THE WINDOW.
#
#   DEATHS: 0.620 -> 0.610, TRIMMED FOR A THIRD CONSECUTIVE RUN, with the lower
#   tail widened 0.400 -> 0.390 and the upper trimmed 0.870 -> 0.860.
#     AGAINST a higher rate, all dated in the window:
#       * THE BURIAL PIPELINE IS THE CLEAREST DETERIORATION OF THE WEEK AND IT IS
#         MEASURED.  On WHO's national basis, safe-burial completion fell from
#         1,062 of 1,140 (93.2 %) to 1,155 of 1,359 (85.0 %) with REFUSALS RISING
#         FROM 75 TO 113 and requests up 19 %.  On INSP's own daily Ituri series
#         the week runs 83 %, 66 %, 74 %, 77 %, 63 %, 59 %, 59 % with FAILURES
#         AND REFUSALS RISING FROM 4 OF 77 (5 %) TO 23 OF 73 (20 %).  TSHOPO
#         PERFORMED ZERO SAFE BURIALS ON FIVE OF THE SEVEN DAYS (N-0179: "Le
#         pilier se degrade"), AND BAS-UELE PERFORMED ZERO ON ALL SEVEN, N-0183
#         recording a "gap complet d'equipes EDS" and N-0184 four community
#         deaths signalled and none handled.  A death outside care has to be
#         found by corpse swab; a burial team that does not arrive is a
#         confirmed death that never becomes confirmed.
#       * THE COMMUNITY SHARE REMAINS THE DOMINANT ROUTE.  Africa CDC's Kaseya,
#         15 November: "over 65 % of deaths occur in the community"; WHO AFRO,
#         15 November: "two-thirds of confirmed deaths"; WHO SitRep 25 for
#         1-7 November: 66.8 %, unchanged on the week.  INSP'S SE43 LINE LIST, on
#         an OCCURRENCE basis, puts it at 415 of 453 (91.6 %) over 12 October -
#         1 November.  This week's INSP swab-confirmed daily split gives 146 of
#         245 (59.6 %) - LOWER than all of them, which is itself consistent with
#         a burial pipeline that is swabbing a smaller share of the community
#         deaths that occur.
#       * THE INDEPENDENT MODEL'S COMPOSED DEATH REPORTING FELL.  Build 3515
#         carries `death_ascertainment` at 0.879-0.916 (30 % CrI) and
#         `death_confirmation` at 0.356-0.443 (was 0.377-0.475); if they compose
#         multiplicatively the implied share of true deaths reported as CONFIRMED
#         is 0.313-0.406, down from 0.33-0.43.  THE COMPOSITION CANNOT BE
#         VERIFIED - the methods page does not state it - so this is the reason
#         the median is trimmed and the lower tail widened to 0.390 rather than a
#         reason to move the median to 0.40.
#       * THE 493 UNALLOCATED ITURI DEATHS have now sat frozen for at least
#         seventeen days - 13.3 % of Ituri's cumulative confirmed deaths, in the
#         national total but attributable to no health zone.
#     FOR a higher rate, and it is why the trim is 0.010 rather than 0.030:
#     safe-burial REQUESTS ROSE 19 % week on week, i.e. the system is being
#     ASKED about more bodies than before even as it completes a smaller share;
#     deaths remain intrinsically more visible than infections; and the reported
#     death count ROSE 11.4 % in the week the burial pipeline degraded, which is
#     hard to reconcile with a sharply falling death ascertainment.
#   THE DEATHS/CASES REPORTING-RATE RATIO IS NOW 1.488, down from 1.570, 1.646
#   and 1.671 - A FOURTH CONSECUTIVE NARROWING, AND A DELIBERATE ONE.  Section
#   7.2 of the methods file quantifies the tension it is narrowing: with these
#   medians the implied TRUE case-fatality ratio is (5,568/0.610)/(11,376/0.410)
#   = 9,128/27,746 = 0.329, against the published model's infection-based CFR of
#   0.50-0.55 at 30 % CrI and 0.41-0.63 at 90 %, and an observed reported CFR of
#   0.489.  THE GAP IS NOW 0.329 AGAINST A 90 % LOWER BOUND OF 0.41 - it was
#   0.311 against the same bound last week - SO IT HAS NARROWED BUT HAS NOT
#   CLOSED.  IT REMAINS THE LARGEST DISCLOSED WEAKNESS OF THIS DELIVERABLE and
#   it cannot be closed without abandoning either the ~0.41 case reporting rate
#   (which four independent sources support) or the model's structural CFR.  It
#   is narrowed, not hidden.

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
# days ending 14 November THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED - never-
# reported cases are not in the denominator, so this deliverable is pure delay.
#
# *** THE EXTERNAL ANCHOR REFRESHED, AND IT MOVED.  THIS IS THE MOST IMPORTANT
#     NEW FACT IN THIS DELIVERABLE SINCE IT WAS FIRST BUILT.
#     SE43 (uploaded 2026-11-10, CNC meeting of 4 November, extraction dated
#     01/11/2026) carries the same slide SE42 did, with new numbers:
#       "Liste lineaire (saisie recente incomplete) - deces confirmes : 453 vs
#        574 (-21 %) ; deces communautaires : 415 vs 506 (-18 %).  Sitrep
#        (11/10-31/10 vs 20/09-10/10) : 767 vs 637 deces confirmes (+20 %)."
#     with the windows stated in the slide header as 12/10-01/11 against
#     21/09-11/10, and the footnote "Les deces des derniers jours peuvent encore
#     etre completes."
#     THE IMPLIED COMPLETENESS RATIO - the ratio of how complete a 21-day window
#     is when observed at its end to how complete the same window is when
#     observed 21-42 days later - is
#         (453/574) / (767/637) = 0.7892 / 1.2041 = 0.6554
#     against SE42's (403/597) / (727/639) = 0.6751 / 1.1377 = 0.5934.
#     THE DEATH BACKFILL IS MEASURABLY FASTER THAN IT WAS TWO WEEKS AGO, by
#     10.5 % on this statistic.  The death profile below is sped up to track
#     that move, and section 7's own check prints both numbers.
#
# *** WHAT MOVED THE PROFILE THIS WEEK.
#     CASES - FASTER, for two reasons.
#       * THE MODEL'S REPORTING-DELAY QUANTITY IS NO LONGER DRAWN FROM A BROKEN
#         CHAIN.  Build 3515 puts the share of eventual reports arriving within
#         7 days at 0.543-0.558 (30 % CrI) and 0.518-0.583 (90 %) - essentially
#         unchanged in value, BUT its onsets fit now has R-hat 1.050 and bulk ESS
#         41 against 2.145 and 5 at the previous cut.  Last run placed F(7) at
#         0.514, on its 90 % LOWER BOUND, with the explicit argument that the
#         quantity came from the model's worst-converged fit.  THAT ARGUMENT IS
#         GONE and the profile moves into the band.
#       * THE PIPELINE ITSELF RECOVERED: all seven days reported, contact
#         follow-up ending at 83.1 % against 69.8 %, samples +28.4 %, 30
#         laboratories, and the Magambe PoC back after an eight-day strike.
#       AGAINST a larger speed-up, which is why F(7) lands at the band's lower
#       EDGE rather than its centre: the Butembo/Katwa/Musienene strike began on
#       or before 12 November and covers the last three days of the cohort week;
#       the Kasenyi CTE is not submitting case reports at all; Bas-Uele is
#       paralysed; and WHO records only 51.0 % of investigated suspects reaching
#       a treatment centre within 24 hours, down from 53.1 %.
#     DEATHS - FASTER, tracking the anchor, but keeping the same conservative
#       offset.  The profile is set so that the SE-slide check lands at 0.608
#       against the anchor's 0.6554 - i.e. THIS RUN IS 7.3 % SLOWER THAN THE ONLY
#       EXTERNAL MEASUREMENT, the same offset as last week's 7.3 %.  IT IS HELD
#       CONSTANT AND THE LEVEL MOVES WITH THE ANCHOR; nothing is fitted to the
#       run's own output.  The offset is retained rather than closed because the
#       anchor's extraction is dated 1 NOVEMBER and therefore cannot see the
#       burial-pipeline deterioration of 8-14 November set out in section 6 -
#       Ituri completion 83 % -> 59 % with refusals 5 % -> 20 %, Tshopo zero on
#       five days of seven, Bas-Uele zero on all seven.
DELAY = {
    "cases":  {"mean": 7.2, "mean_log_sd": 0.14, "cv": 0.62, "cv_log_sd": 0.10,
               "tail_w": 0.080, "tail_w_sd": 0.03, "tail_mean": 25.0},
    "deaths": {"mean": 8.2, "mean_log_sd": 0.15, "cv": 0.65, "cv_log_sd": 0.12,
               "tail_w": 0.090, "tail_w_sd": 0.035, "tail_mean": 28.0},
}
#   CASES 7.5 -> 7.2 DAYS, tail weight 0.085 -> 0.080, giving F(7) = 0.539 -
#   just at the lower edge of the model's 30 % band (0.543-0.558) and comfortably
#   inside its 90 % band (0.518-0.583), against last run's 0.514 which sat ON the
#   90 % lower bound.  `mean_log_sd` is held at 0.14, spanning a mean case delay
#   of 5.7-9.1 days at 90 %, i.e. F(7) roughly 0.44-0.64.
#   A SECOND, INDEPENDENT CHECK STILL SAYS THIS IS IF ANYTHING OPTIMISTIC.  The
#   only line-list-grounded delay estimate published for this outbreak is
#   ONSET-TO-SAMPLE: mean 7.4 days (95 % CrI 5.3-13.5), median 4.8 days
#   (3.46-7.84), N = 129, a Gamma fitted with double-interval censoring and
#   right-truncation correction (Akilimali et al., NEJM 2026;395(6):610-612,
#   online 24 June 2026).  ONSET-TO-SAMPLE IS A LOWER BOUND ON ONSET-TO-REPORT.
#   It is not taken literally, because the model's own fitted 7-day share is
#   calibrated against the published onset curve rather than against a 129-case
#   sample from June - but it is the reason the profile is not sped up to the
#   middle of the model's band.
#   DEATHS 9.9 -> 8.2 DAYS, cv 0.70 -> 0.65, tail weight 0.125 -> 0.090, tail
#   mean 30 -> 28.  THIS IS THE LARGEST MOVE THIS PARAMETER HAS TAKEN AND IT IS
#   DERIVED FROM THE ANCHOR'S OWN MOVE, not chosen: the external statistic went
#   0.5934 -> 0.6554 (+10.5 %) and the profile's value for it goes 0.550 ->
#   0.608 (+10.5 %), holding the run's conservative offset at 7.2 %.
#   RESULTING PROFILES, as main() prints them: cases F(7) 0.539, F(14) 0.880,
#   F(21) 0.955, F(28) 0.973; deaths F(7) 0.469, F(14) 0.824, F(21) 0.932,
#   F(28) 0.962.  DEATHS REMAIN SUBSTANTIALLY SLOWER THAN CASES at every
#   horizon, which is the burial-and-swab queue.
#   SIGNALS THAT COULD NOT BE ASSESSED: no line list with onset dates is
#   published, so the delay distribution is never observed directly; the one
#   external anchor is INSP's SE-slide statistic, whose extraction is dated
#   1 November and which measures deaths only; NO FITTED DEATH-TO-REPORT DELAY
#   EXISTS ANYWHERE for this outbreak, so the 1.0-day case-death offset and the
#   tail weight are this run's judgment on the observed burial queue; NO CURRENT
#   LABORATORY BACKLOG FIGURE EXISTS IN ANY SOURCE (capacity, throughput and
#   stock-outs are published, queue length is not); and the split between REFUSAL
#   (permanent loss, deliverable 4) and DEFERRAL (recoverable delay, here) is
#   made from the burial tables' own wording - this week Ituri alone records 23
#   failures-and-refusals against 14-20 deferrals on the days that print both,
#   and the wording does not separate refusal from failure.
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

    print("anchor %s: %d cases / %d deaths | anchor week new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"],
             WK_CASES, WK_DEATHS))
    for m in ("cases", "deaths"):
        print("  slopes %-6s 4wk %+.5f  6wk %+.5f  8wk %+.5f  -> G_NOW %+.4f"
              % (m, SLOPES[m][4], SLOPES[m][6], SLOPES[m][8], G_NOW[m]))
    print("  candidates cases: %s"
          % ", ".join("%s %.1f@%.2f" % (k, v, CAND_WEIGHTS[k])
                      for k, v in _CANDS.items()))
    print("  +1 central path %.1f  (blend %.1f, MU_DRIFT %+.5f = x%.4f)"
          % (PLUS1_CENTRAL, _blend, MU_DRIFT, math.exp(MU_DRIFT)))
    print("  +1 central deaths %.1f  (death blend %.1f, RATIO_0 %.4f on base %.1f;"
          " 4wk ratio of totals %.4f, anchor week %.4f)"
          % (RATIO_0 * _base1, _death_blend, RATIO_0, _base1,
             RATIO_4WK_OF_TOTALS, WK_DEATHS / float(WK_CASES)))

    # ---- the geography, computed from the two bracketing SitReps -----------
    print("  PROVINCE new (7 Nov -> 14 Nov): %s"
          % ", ".join("%s %+d/%+d" % (k, v[0], v[1])
                      for k, v in sorted(PROV_NEW.items(), key=lambda kv: -kv[1][0])
                      if v[0] or v[1]))
    top = sorted(ZONE_NEW.items(), key=lambda kv: -kv[1][0])[:10]
    print("  TOP ZONES new cases: %s"
          % ", ".join("%s %+d (%+d deaths)" % (k, v[0], v[1]) for k, v in top))
    print("  Kasindi corridor %d of %d cases = %.1f%% (was %d/%d = %.1f%%)"
          % (CORRIDOR_NEW, WK_CASES, 100 * CORRIDOR_SHARE, PREV_CORRIDOR_NEW,
             453, 100 * PREV_CORRIDOR_SHARE))
    print("  Uganda-facing Ituri zones (%s): %d new cases"
          % (", ".join(UGANDA_FACING_ITURI), UGANDA_FACING_NEW))
    print("  surveillance: samples %d (7 obs days, was %.0f 7d-equiv, %+.1f%%), "
          "positivity %.1f%% (was %.1f%%), contact follow-up %.1f%% ending %.1f%% "
          "(was %.1f%% ending %.1f%%)"
          % (LAB_SAMPLES_WEEK, PREV_LAB_SAMPLES_7DEQ,
             100 * (LAB_SAMPLES_WEEK / PREV_LAB_SAMPLES_7DEQ - 1),
             100 * LAB_POSITIVITY, 100 * PREV_LAB_POSITIVITY,
             FOLLOWUP_MEAN, FOLLOWUP_DAILY[-1], PREV_FOLLOWUP_MEAN,
             PREV_FOLLOWUP_END))
    print("  deaths: community %d / CTE %d = %.1f%% community (swab basis)"
          % (sum(DEATHS_COMMUNITY_DAILY), sum(DEATHS_CTE_DAILY),
             100 * COMMUNITY_SHARE))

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
    # (1) The SE43 line-list cross-check for deaths.  INSP's own statement
    # implies a completeness RATIO of (453/574)/(767/637) = 0.6554 between a
    # 21-day window observed at its end and the same window observed 21-42 days
    # later.  SE42's version of the same statistic was 0.5934.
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
    se43 = (453.0 / 574.0) / (767.0 / 637.0)
    se42 = (403.0 / 597.0) / (727.0 / 639.0)
    print("  SE CHECK deaths: modelled completeness recent %.3f / older %.3f"
          " = %.3f   against INSP SE43 %.3f (SE42 was %.3f);"
          " run is %.1f%% slower than the anchor (was %.1f%%)"
          % (recent, older, recent / older, se43, se42,
             100 * (1 - (recent / older) / se43), 100 * (1 - 0.550 / se42)))
    cfgc = DELAY["cases"]
    shc = 1.0 / (cfgc["cv"] ** 2)
    scc = cfgc["mean"] / shc

    def Fc(t):
        if t <= 0:
            return 0.0
        return ((1.0 - cfgc["tail_w"]) * M.gamma_cdf(t, shc, scc)
                + cfgc["tail_w"] * (1.0 - math.exp(-t / cfgc["tail_mean"])))

    print("  profiles cases  F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          "  (model 7d share 30%% 0.543-0.558, 90%% 0.518-0.583)"
          % (Fc(7), Fc(14), Fc(21), Fc(28)))
    print("  profiles deaths F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          % (F(7), F(14), F(21), F(28)))

    # (2) LATE REPORTING <-> UNDERREPORTING.  The implied share of the cohort's
    # TRUE cases/deaths reported as confirmed by +k is
    #     reporting_rate x (1 - still_unreported_+k),
    # assuming the cohort's ascertainment matches the nowcast.
    for metric in ("cases", "deaths"):
        rr = REPORTING_RATE[metric][0]
        tm = lr[metric]["trunc_median"]
        print("  COHERENCE %-6s reporting_rate %.3f -> true share reported by "
              "week end %.3f, +1 %.3f, +2 %.3f, +3 %.3f, +4 %.3f"
              % (metric, rr, rr * tm[0], rr * tm[1], rr * tm[2], rr * tm[3],
                 rr * tm[4]))

    # (3) NUMBERS <-> UNDERREPORTING.  The implied true cumulative burden and
    # the implied TRUE case-fatality ratio, against the published model's.
    tc = ANCHOR["cases"] / REPORTING_RATE["cases"][0]
    td = ANCHOR["deaths"] / REPORTING_RATE["deaths"][0]
    print("  COHERENCE burden: true cases ~%.0f, true deaths ~%.0f, implied true"
          " CFR %.3f (reported CFR %.3f; published model infection CFR"
          " 0.50-0.55 at 30%%, 0.41-0.63 at 90%%)"
          % (tc, td, td / tc, ANCHOR["deaths"] / float(ANCHOR["cases"])))
    print("  COHERENCE model cumulative infections 19,915-23,745 (30%%),"
          " 15,800-32,172 (90%%) vs this run's implied %.0f true cases:"
          " %s the 30%% band, %s the 90%% band"
          % (tc, "inside" if 19915 <= tc <= 23745 else "ABOVE",
             "inside" if 15800 <= tc <= 32172 else "outside"))

    # (4) NUMBERS <-> TURNING POINTS.  The +1 classification boundaries against
    # the +1 predictive quantiles, so the two can be read side by side.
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
