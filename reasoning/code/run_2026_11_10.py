#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run of 2026-11-10, anchor Sat 2026-11-07.

Sixteenth weekly run.  Every judgment call in this run is a NAMED PARAMETER
below with the dated evidence it rests on in the comment above it.  The engine
is `bdbv_model.py` (unchanged); this file is nothing but inputs.

    python3 reasoning/code/run_2026_11_10.py        # build the five CSVs
    python3 reasoning/code/validate_2026_11_10.py   # re-check every constraint

THE WEEK CONVENTION IS UNCHANGED: SUNDAY-SATURDAY weeks ending on a Saturday,
which is INSP's own epi-week convention.  SitRep N-0177 for Saturday 7 November
was published on 8 November and uploaded on 9 November, so THE ANCHOR CUMULATIVE
IS OBSERVED.  ONE DAY INSIDE THE ANCHOR WEEK HAS NO REPORT AT ALL - Monday
2 November, SitRep N-0172, which does not exist on insp.cd in any form - but the
week total is a DIFFERENCE OF TWO OBSERVED SATURDAY CUMULATIVES and is therefore
exact; the missing day's increment is recovered by subtraction and nothing is
imputed anywhere in this run.

THE WEEK ITSELF IS THE STORY: 453 confirmed cases and 220 confirmed deaths, the
lowest week since 26 September, against 503 / 262.  SECTION 2 SETS OUT WHY THIS
RUN READS IT AS MOSTLY REAL rather than as a reporting artefact - the net WIDENED
(alerts +13.6 %, samples +3.5 %) and found FEWER cases (positivity 16.2 % ->
13.7 %), which is the exact mirror image of last week's narrower-net-higher-yield
finding - and why the central path is nevertheless placed ABOVE the observed week.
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
# epi-week convention (its SE bulletins run "25 au 31 octobre" for SE43).
# Week ending Sat 7 Nov 2026 = Sun 1 Nov - Sat 7 Nov.
FORECAST_DATE = "2026-11-10"
ANCHOR_DATE = "2026-11-07"          # end of the week ending Sat 7 Nov
CURRENT_WEEK_ENDING = "2026-11-07"  # the late-reporting cohort week
HORIZON_DATES = ["2026-11-14", "2026-11-21", "2026-11-28", "2026-12-05"]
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
# Cumulative confirmed at each reporting date, INSP SitReps N-0170..N-0177,
# insp.cd, each read from its own PDF with `pdftotext -layout`.  "stated 24h" is
# that report's own FAITS SAILLANTS headline count; deaths are split
# (community + intra-CTE) in the source.
#
#  date      SitRep  published   cum cases  cum deaths  stated 24h      samples  pos.
#  Sat 31/10  N-0170  01/11        10,467      5,103    +53 / +45(26+19)   421  12.6%
#  Sun 01/11  N-0171  02/11        10,532      5,126    +65 / +23(20+3)    464  14.0%
#  Mon 02/11  ---      NONE         [none]     [none]    ---               ---   ---
#  Tue 03/11  N-0173  04/11        10,668      5,198    +62 / +34(18+16)   441  14.1%
#  Wed 04/11  N-0174  05/11        10,741      5,230    +73 / +32(23+9)    526  13.8%
#  Thu 05/11  N-0175  06/11        10,803      5,267    +62 / +37(22+15)   454  13.7%
#  Fri 06/11  N-0176  07/11        10,879      5,302    +76 / +35(22+13)   456  16.7%
#  Sat 07/11  N-0177  08/11        10,920      5,323    +41 / +21(12+9)    423   9.7%
#
# THE MISSING MONDAY.  SitRep N-0172 for 2 November EXISTS NOWHERE.  The
# WordPress media REST API
# (`https://insp.cd/wp-json/wp/v2/media?per_page=100&orderby=date&order=desc`)
# jumps straight from `SitRep_MVE_RDC_N_171_01-11-2026_1.pdf` (uploaded
# 2026-11-03T09:41:23) to `final_draft_SitRep_MVE_RDC_N_173_03-11-2026.pdf`
# (2026-11-05T07:16:32), and the posts API likewise lists N-0171 then N-0173 with
# no N-0172 between them.  No asset or post anywhere on insp.cd contains "172".
# THIS COSTS THE RUN NOTHING: the anchor week is cum(7 Nov) - cum(31 Oct), both
# observed, and the missing day's increment is recovered exactly by subtraction
# (+74 cases, +38 deaths on Monday 2 November, from 10,532 -> 10,668 over two
# days against N-0173's own stated 62, and 5,126 -> 5,198 against its stated 34).
#
# AUDIT OF THE SEVEN DAILY TRANSITIONS 31 OCTOBER - 7 NOVEMBER.
#   * SIX OF THE SEVEN DAYS HAVE A REPORT, AND ALL SIX CASE TRANSITIONS EQUAL
#     THAT REPORT'S OWN STATED 24h COUNT EXACTLY: 65, 62, 73, 62, 76, 41.  All
#     six DEATH transitions likewise: 23, 34, 32, 37, 35, 21.  There is no
#     repeat of last week's Wednesday discrepancy and no new health zone entered
#     the table retrospectively (every daily report states "Aucune nouvelle zone
#     de sante n'a ete touchee").
#   * The stated/recovered increments sum to the observed week on both metrics:
#     65+74+62+73+62+76+41 = 453 = 10,920 - 10,467 and
#     23+38+34+32+37+35+21 = 220 = 5,323 - 5,103.
#   * The eight-province Tableau 1 of N-0177 sums EXACTLY to the stated national
#     cumulative on both metrics: 7,614+2,697+486+96+3+13+2+9 = 10,920 and
#     3,594+1,478+213+31+1+4+1+1 = 5,323.  Printed CFR 48.7 % = 5,323/10,920.
#   * THE 493 UNALLOCATED ITURI DEATHS ARE A STANDING LINE, NOT A NEW EVENT.
#     Tableau 2 of BOTH N-0170 and N-0177 carries an Ituri row "A ventiler" with
#     cases NA and deaths 493 - "deces confirmes survenus dans les differents CTE
#     de la province qui sont en cours de ventilation pour etre classifies par
#     zone de sante".  IT IS IDENTICAL ON THE TWO DATES, so it contributed
#     exactly ZERO to the anchor week and Ituri's +111 deaths are all in named
#     zones.  Last run inferred this pool from the 29 October harmonisation
#     episode; it is now printed as a line item on both ends of the week, which
#     CONFIRMS the inference and removes it as a source of anchor error.  It is
#     cited in deliverables 4 and 5, not in the anchor.
#   * Laboratory arithmetic checks on all six reporting days: positives /
#     samples reproduces the stated positivity to the printed decimal.
#
# NO INSP WEEKLY BULLETIN FOR SE43 (25-31 Oct) OR SE44 (1-7 Nov) HAS BEEN
# PUBLISHED.  The newest `Repartition_hebdomadaire_des_cas_deces_letalite_SE*`
# asset is SE42, uploaded 2026-10-30T07:23:51, and the newest "Semaine
# Epidemiologique" post is SE42 / meeting of 28 October.  So the independent
# weekly cross-check of the Sunday-Saturday construction that validated the last
# two runs IS NOT AVAILABLE THIS WEEK, and with it go the EpiEstim zone panel
# and the published line-list right-truncation statement.  Section 2(h) and
# deliverable 5 say what that costs.
CUM_AT_SAT_31_OCT = {"cases": 10467, "deaths": 5103}  # N-0170
CUM_AT_SAT_07_NOV = {"cases": 10920, "deaths": 5323}  # N-0177  <-- THE ANCHOR

WK_CASES = CUM_AT_SAT_07_NOV["cases"] - CUM_AT_SAT_31_OCT["cases"]      # 453
WK_DEATHS = CUM_AT_SAT_07_NOV["deaths"] - CUM_AT_SAT_31_OCT["deaths"]   # 220
ANCHOR = dict(CUM_AT_SAT_07_NOV)
#  -> ANCHOR 10,920 confirmed cases / 5,323 confirmed deaths at Sat 7 Nov 2026,
#     implied CFR 48.74 %, exactly the 48.7 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally and US CDC records
#     suspected cases and deaths as "temporarily excluded from the count", so
#     confirmed = total on the published basis.

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Saturday cumulative anchors read from their own SitReps: 29/08 N-0107 6,041 /
# 2,911; 05/09 N-0114 6,604 / 3,175; 12/09 N-0121 7,200 / 3,475; 19/09 N-0128
# 7,672 / 3,699; 26/09 N-0135 8,067 / 3,901; 10/10 N-0149 8,978 / 4,336; 17/10
# N-0156 9,455 / 4,561; 24/10 N-0163 9,964 / 4,841; 31/10 N-0170 10,467 / 5,103;
# 07/11 N-0177 10,920 / 5,323.
#
# ONE HISTORICAL SATURDAY IS STILL MISSING: 3 October (N-0142 was never
# published).  It is NOT imputed.  The pair is SPLIT USING INSP'S OWN PUBLISHED
# WEEKLY FIGURE: the SE40 bulletin prints 434 / 222 for the week ending
# 10 October, so the week ending 3 October is the observed two-week total minus
# that: (8,978-8,067) - 434 = 477 cases and (4,336-3,901) - 222 = 213 deaths.
# The two-week total is observed exactly, so this split cannot move any window
# that contains both weeks, and no window used below starts inside the pair.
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
    ("2026-11-07", 453, 220),   # 10,467 -> 10,920 / 5,103 -> 5,323  <-- ANCHOR WEEK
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
#   cases   4wk -0.01667 (se 0.0268)  6wk +0.00713 (se 0.0159)  8wk +0.01441 (se 0.0125)
#   deaths  4wk -0.01339 (se 0.0634)  6wk +0.02507 (se 0.0269)  8wk +0.02391 (se 0.0153)
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}

# ---------------------------------------------------------------------------
# PROVINCE AND HEALTH-ZONE TABLES, typed from Tableau 1 and Tableau 2 of the two
# bracketing Saturday SitReps (N-0170, 31 Oct; N-0177, 7 Nov) and DIFFERENCED
# BELOW RATHER THAN TRANSCRIBED.  Only zones that moved in either of the last two
# weeks are carried.  (cases, deaths) cumulative.
PROV_31_OCT = {"Ituri": (7412, 3483), "Nord-Kivu": (2479, 1382),
               "Haut-Uele": (460, 204), "Tshopo": (92, 27),
               "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
               "Sud-Ubangi": (2, 1), "Nord-Ubangi": (6, 1)}
PROV_07_NOV = {"Ituri": (7614, 3594), "Nord-Kivu": (2697, 1478),
               "Haut-Uele": (486, 213), "Tshopo": (96, 31),
               "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
               "Sud-Ubangi": (2, 1), "Nord-Ubangi": (9, 1)}
ZONE_31_OCT = {
    # Nord-Kivu, the Beni-Butembo-Kasindi corridor first
    "Beni": (703, 467), "Mutwanga": (55, 14), "Oicha": (89, 38),
    "Kalunguta": (97, 44), "Mabalako": (116, 39), "Butembo": (343, 200),
    "Katwa": (677, 415), "Musienene": (161, 77), "Masereka": (41, 13),
    "Biena": (26, 9), "Kyondo": (46, 22), "Vuhovi": (56, 18),
    "Lubero": (43, 15), "Goma": (1, 0),
    # Ituri
    "Bunia": (2007, 699), "Mandima": (488, 262), "Mambasa": (101, 53),
    "Mangala": (398, 172), "Rwampara": (1203, 433), "Nizi": (853, 312),
    "Lita": (329, 165), "Mongbwalu": (722, 348), "Nia-Nia": (341, 197),
    "Rimba": (25, 6), "Fataki": (84, 31), "Nyankunde": (139, 43),
    "Mahagi": (5, 1), "Aru": (25, 7), "Ariwara": (8, 2), "Tchomia": (86, 27),
    "Komanda": (193, 118), "Bambu": (220, 49), "Logo": (14, 9),
    # Haut-Uele / Tshopo / Nord-Ubangi
    "Pawa": (113, 65), "Isiro": (114, 53), "Wamba": (176, 61),
    "Rungu": (7, 4), "Dungu": (1, 1),
    "Kabondo": (20, 2), "Makiso-Kisangani": (37, 14), "Mangobo": (10, 7),
    "Lubunga": (1, 0), "Tshopo-ZS": (5, 0), "Bafwasende": (18, 3),
    "Wapinda": (3, 1), "Yakoma": (3, 0),
}
ZONE_07_NOV = {
    "Beni": (815, 525), "Mutwanga": (95, 22), "Oicha": (104, 40),
    "Kalunguta": (110, 47), "Mabalako": (127, 41), "Butembo": (349, 204),
    "Katwa": (684, 423), "Musienene": (164, 81), "Masereka": (48, 15),
    "Biena": (27, 11), "Kyondo": (47, 22), "Vuhovi": (58, 20),
    "Lubero": (43, 16), "Goma": (1, 0),
    "Bunia": (2041, 717), "Mandima": (550, 292), "Mambasa": (132, 68),
    "Mangala": (415, 177), "Rwampara": (1219, 444), "Nizi": (866, 318),
    "Lita": (338, 169), "Mongbwalu": (731, 360), "Nia-Nia": (344, 201),
    "Rimba": (29, 7), "Fataki": (85, 31), "Nyankunde": (141, 45),
    "Mahagi": (6, 1), "Aru": (25, 7), "Ariwara": (8, 2), "Tchomia": (86, 27),
    "Komanda": (193, 119), "Bambu": (220, 50), "Logo": (14, 10),
    "Pawa": (126, 68), "Isiro": (121, 57), "Wamba": (180, 61),
    "Rungu": (9, 5), "Dungu": (1, 1),
    "Kabondo": (24, 5), "Makiso-Kisangani": (37, 15), "Mangobo": (10, 7),
    "Lubunga": (1, 0), "Tshopo-ZS": (5, 0), "Bafwasende": (18, 3),
    "Wapinda": (5, 1), "Yakoma": (4, 0),
}
PROV_NEW = {k: (PROV_07_NOV[k][0] - PROV_31_OCT[k][0],
                PROV_07_NOV[k][1] - PROV_31_OCT[k][1]) for k in PROV_31_OCT}
ZONE_NEW = {k: (ZONE_07_NOV[k][0] - ZONE_31_OCT[k][0],
                ZONE_07_NOV[k][1] - ZONE_31_OCT[k][1]) for k in ZONE_31_OCT}
assert sum(v[0] for v in PROV_NEW.values()) == WK_CASES
assert sum(v[1] for v in PROV_NEW.values()) == WK_DEATHS

# The Beni-Butembo-Kasindi axis, i.e. the Nord-Kivu zones on or feeding the road
# to the Ugandan border post at Mpondwe.  Defined once, used by Numbers (as
# evidence) and by Spillover (as the Uganda driver).
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Lubero", "Musienene", "Biena", "Masereka",
                  "Kyondo", "Vuhovi"]
CORRIDOR_NEW = sum(ZONE_NEW[z][0] for z in CORRIDOR_ZONES)      # 211
CORRIDOR_SHARE = CORRIDOR_NEW / float(WK_CASES)                 # 0.466

# ---------------------------------------------------------------------------
# THE SURVEILLANCE PIPELINE, weekly aggregates computed from the dailies above.
# The 2 November gap means the laboratory and contact series have six observed
# days, not seven; six-day means are scaled to a seven-day equivalent where a
# weekly total is compared, and that scaling is stated wherever it is used.
LAB_SAMPLES_DAILY = [464, None, 441, 526, 454, 456, 423]   # Sun 1 - Sat 7 Nov
LAB_POSITIVES_DAILY = [65, 74, 62, 73, 62, 76, 41]         # 2 Nov recovered
FOLLOWUP_DAILY = [84.0, None, 83.9, 82.7, 82.6, 75.4, 69.8]  # % contacts seen
_obs = [s for s in LAB_SAMPLES_DAILY if s is not None]
LAB_SAMPLES_WEEK_EQUIV = sum(_obs) / len(_obs) * 7.0        # 3,224.7
LAB_POSITIVITY = (sum(p for p, s in zip(LAB_POSITIVES_DAILY, LAB_SAMPLES_DAILY)
                      if s is not None) / float(sum(_obs)))  # 0.1371
_fo = [x for x in FOLLOWUP_DAILY if x is not None]
FOLLOWUP_MEAN = sum(_fo) / len(_fo)                         # 79.73 %
PREV_LAB_SAMPLES, PREV_LAB_POSITIVITY = 3114, 503 / 3114.0  # 16.15 %
PREV_FOLLOWUP_MEAN = (81.6 + 84.5 + 85.4 + 87.2 + 84.5 + 85.8 + 86.6) / 7.0  # 85.09

# ===========================================================================
# 2. WHAT THE WEEK SAYS - the evidence the parameters below rest on
# ===========================================================================
# THE ANCHOR WEEK IS 453 CONFIRMED CASES AND 220 CONFIRMED DEATHS: cases DOWN
# 9.9 % on the previous week's 503 and deaths DOWN 16.0 % from 262.  BOTH ARE
# THE LOWEST SINCE THE WEEK ENDING 26 SEPTEMBER.  THE PREVIOUS RUN FORECAST 496
# CASES AND 256 DEATHS AT +1 - ratios of 0.913 and 0.859, its first miss outside
# the 10 % band in three runs.  THE CASE OBSERVATION FALLS INSIDE ITS 50 %
# INTERVAL (431-571); THE DEATH OBSERVATION FALLS OUTSIDE ITS 50 % INTERVAL
# (229-287) AND INSIDE ITS 70 % ONE (215-305).  Section 8.1 of the methods file
# scores the run in full.
#
# (a) THE FOUR-WEEK PLATEAU HAS BROKEN DOWNWARD, AND THE NESTED WINDOWS NOW
#     DISAGREE THE OTHER WAY ROUND FROM LAST WEEK.
#     Sun-Sat cases: 563 596 472 395 477 434 477 509 503 453
#     Sun-Sat deaths: 264 300 224 202 213 222 225 280 262 220
#     log steps, cases:  +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
#     log steps, deaths: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175
#     Pairing to cancel the fortnightly oscillation:
#         w/e 24+31 Oct = 1,012 cases / 542 deaths
#         w/e 31 Oct+7 Nov = 956 cases / 482 deaths     -5.5 % / -11.1 %
#     THE FOUR-WEEK SLOPE HAS CROSSED ZERO: cases 4wk -1.67 %/week against +5.08 %
#     a week ago, while the six- and eight-week windows are +0.71 % and +1.44 %
#     (they were +4.28 % and -0.40 %).  LAST WEEK THE SHORT WINDOW WAS THE
#     BULLISH ONE AND THE LONG WINDOW THE BEARISH ONE; THIS WEEK IT IS THE EXACT
#     REVERSE.  That inversion in one week is the clearest possible statement
#     that the three-window mean is measuring a series with no stable trend, and
#     it is why `TREND_BAND` below is computed from the cross-window spread.
#     The ten-week slope, which now spans the whole post-peak period, is
#     -1.39 %/week.
#
# (b) THE DECLINE IS MOSTLY REAL, AND THE EVIDENCE IS THE SHAPE OF THE NET.
#     THIS IS THE CENTRAL JUDGMENT OF THE RUN, so the arithmetic is given in
#     full.  Last week the laboratory net NARROWED and the yield ROSE: samples
#     3,563 -> 3,114 (-12.6 %) with positivity 14.3 % -> 16.2 %.  THIS WEEK IT IS
#     THE MIRROR IMAGE.
#         samples analysed   464 [-] 441 526 454 456 423 = 2,764 over the six
#           reporting days, a six-day mean of 460.7 and a SEVEN-DAY EQUIVALENT
#           OF 3,225, i.e. +3.5 % on last week's observed 3,114
#         positivity         379 positives / 2,764 samples = 13.7 %, DOWN from
#           16.2 % - a 15 % relative fall in yield
#         alerts notified    3,246 (31 Oct) -> 3,686 (7 Nov), +13.6 %, with
#           verification at 100 % on both dates
#         validated suspects 506 -> 457, i.e. MORE alerts producing FEWER
#           validated suspects (15.6 % -> 12.4 % of alerts)
#     A WIDER NET AT A LOWER YIELD FINDING TEN PER CENT FEWER CASES IS A REAL
#     DECLINE.  If the fall were an artefact of testing capacity the positivity
#     would have risen, as it did last week.
#
# (c) BUT A NURSES' STRIKE RAN THROUGH THE WHOLE WEEK, AND IT IS THE LARGEST
#     NEW CONFOUNDER THIS SERIES HAS SEEN.  A "greve seche des prestataires
#     infirmiers" is recorded in every daily report of the anchor week:
#       * N-0171 (1 Nov): "dans un contexte de greve seche des prestataires
#         infirmiers dans l'ensemble de la province"; the Magambe PoC "est a
#         l'arret en raison de la greve des prestataires" - still halted in
#         N-0175 and N-0176.
#       * N-0174 (4 Nov): "la fonctionnalite des ESS face a la greve des
#         professionnels de sante non medecins montre que seuls 188 [ESS
#         fonctionnels]"; in Bas-Uele the strike "prive les 13 HGR de 63,5 % de
#         [leur personnel]".
#       * N-0173: "une menace de greve des prestataires pese sur les CTE, seuls
#         2 CTE sur 8 sont normes"; N-0175: CTE staff threatening to strike
#         "faute de paiement".
#       * The Kasenyi CTE in Ituri did not report at all for the strike on
#         several days (completeness 27/28).
#       * PoE/PoC coverage fell to 22 of 61 sites with 72-76 % of travellers
#         sensitised, explicitly "en raison de la greve".
#     THE FACILITY CHANNEL IS THEREFORE DEGRADED WHILE THE LABORATORY AND ALERT
#     CHANNELS ARE INTACT.  That is exactly the signature of a count that is
#     slightly low rather than badly wrong, and it is why the central path below
#     sits ABOVE the observed week rather than on it.
#
# (d) CONTACT TRACING COLLAPSED - BUT MOSTLY BY COMPOSITION, NOT BY FAILURE.
#     Daily follow-up rate: 86.6 (31 Oct) 84.0 [-] 83.9 82.7 82.6 75.4 69.8,
#     a six-day mean of 79.7 % against 85.1 % the week before, ENDING AT THE
#     LOWEST VALUE OF THE OUTBREAK.  Contacts under follow-up fell 36,517 ->
#     33,346 (-8.7 %).  THE PROVINCE DETAIL EXPLAINS MOST OF IT:
#         Ituri      17,106 -> 10,416 contacts (-39 %), follow-up 94.3 -> 82.9 %
#         Nord-Kivu  15,533 -> 19,138 contacts (+23 %), follow-up 79.3 -> 62.3 %
#         Tshopo        942 ->  1,275, follow-up 73.0 -> 49.3 %
#         Haut-Uele       - ->  2,250, follow-up 80.9 %
#         Bas-Uele      695 ->    267, follow-up 100 -> 99.6 %
#     The national rate is a contact-weighted average, and the weight moved from
#     the province that traces well (Ituri) to the province that traces badly
#     (Nord-Kivu), which on its own moves the national rate several points.  BUT
#     NORD-KIVU'S OWN RATE ALSO FELL 17 POINTS, IN THE PROVINCE THAT IS NOW HALF
#     THE EPIDEMIC, and Tshopo's 49.3 % is recorded as being driven by
#     BAFWASENDE REPORTING NOTHING AT ALL.
#
# (e) BAFWASENDE HAS BEEN A STRUCTURAL ZERO SINCE 24 OCTOBER.  N-0171 states
#     that response activities "restent suspendues dans la ZS de Bafwasende
#     depuis le 24 octobre 2026"; N-0177 adds that a community health worker's
#     house was burned there and that youths tried to recover a corpse.  THE
#     ZONE REPORTED 18 CUMULATIVE CASES ON 31 OCTOBER AND 18 ON 7 NOVEMBER -
#     an exact zero in a zone INSP's own EpiEstim panel put at Rt 1.96
#     (P(Rt>1) = 99 %) three weeks ago.  This is the clearest single piece of
#     evidence that part of the week's shortfall is missing surveillance rather
#     than missing transmission, and it is one of the reasons the case reporting
#     rate in deliverable 4 is trimmed.
#
# (f) GEOGRAPHY: ITURI FELL, NORD-KIVU DID NOT, AND THE BORDER CORRIDOR GREW.
#     Province-level, Tableau 1 of N-0170 against N-0177 (computed in PROV_NEW):
#         Ituri        7,412 -> 7,614   202 new (was 233, -13.3 %)  44.6 % share
#         Nord-Kivu    2,479 -> 2,697   218 new (was 228,  -4.4 %)  48.1 % share
#         Haut-Uele      460 ->   486    26 new (was 24)
#         Tshopo          92 ->    96     4 new (was 15, -73 %)
#         Nord-Ubangi      6 ->     9     3 new (was 3)
#         Bas-Uele, Sud-Kivu, Sud-Ubangi: 0
#     NORD-KIVU HAS OVERTAKEN ITURI for the first time in the outbreak, 218
#     against 202, and the national decline is almost entirely Ituri (-31) and
#     Tshopo (-11).  Nord-Kivu's cumulative CFR is 54.8 % against Ituri's 47.2 %,
#     so the mix shift continues to push the national CFR up even as deaths fall.
#
# (g) HEALTH-ZONE DETAIL (computed in ZONE_NEW from Tableau 2 of both reports).
#         Beni (Nord-Kivu)    112 new,  58 deaths   703 -> 815   (was 117)
#         Mandima (Ituri)      62 new,  30 deaths   488 -> 550   (was 66)
#         MUTWANGA (N-Kivu)    40 new,   8 deaths    55 ->  95   *** was 13, x3
#         Bunia (Ituri)        34 new,  18 deaths 2,007 -> 2,041 (was 66, HALVED)
#         Mambasa (Ituri)      31 new,  15 deaths   101 -> 132   (was 20, +55 %)
#         Mangala (Ituri)      17 new                398 -> 415
#         Rwampara (Ituri)     16 new,  11 deaths 1,203 -> 1,219 (was 20)
#         Oicha (N-Kivu)       15 new                 89 -> 104  (was 23)
#         Nizi (Ituri)         13 new                853 -> 866
#         Kalunguta (N-Kivu)   13 new                 97 -> 110
#         Pawa (Haut-Uele)     13 new                113 -> 126
#         Mabalako (N-Kivu)    11 new                116 -> 127
#     then Lita 9, Mongbwalu 9, Isiro 7, Masereka 7, Katwa 7, Butembo 6,
#     Wamba 4, Rimba 4, Kabondo 4, Nia-Nia 3, Musienene 3.
#     FOUR READS MATTER FOR THE PARAMETERS BELOW.
#       * BENI IS STILL THE ENGINE AND DID NOT DECLINE: 112 of 453 (24.7 %) and
#         58 of 220 deaths (26.4 %), against 117 the week before.  In a week when
#         the national count fell 9.9 %, Beni fell 4.3 %.
#       * MUTWANGA TRIPLED, AND MUTWANGA IS THE BORDER.  55 -> 95 confirmed
#         (+72.7 %), 40 new cases against 13 the week before.  The Kasindi /
#         Mpondwe crossing into Uganda sits inside ZS Mutwanga, and N-0177
#         records an active isolation centre at Kasindi-Lubiriha.  INSP's own
#         (stale) panel had Mutwanga at Rt 1.49, P(Rt>1) = 97 %.  THIS IS THE
#         SINGLE MOST IMPORTANT FACT IN DELIVERABLE 3 THIS WEEK.
#       * THE KASINDI CORRIDOR TOOK A LARGER SHARE OF A SMALLER WEEK: the twelve
#         Beni-Butembo-Kasindi zones took 211 of 453 (46.6 %) against 206 of 503
#         (41.0 %).  The corridor's absolute count ROSE while the national count
#         fell 10 %.
#       * ITURI'S DECLINE IS BUNIA'S.  Bunia halved (+66 -> +34) and Rwampara
#         slowed (+20 -> +16), while MANDIMA AND MAMBASA - the Biakato / Nia-Nia
#         forest axis - stayed high and grew respectively.  The province average
#         conceals a split.
#
# (h) KISANGANI STALLED, WHICH REVERSES LAST WEEK'S HEADLINE.  Tshopo went
#     92 -> 96, and the five Kisangani city health zones went 73 -> 77: KABONDO
#     +4 AND EVERY OTHER CITY ZONE EXACTLY ZERO (Makiso-Kisangani 37 -> 37,
#     Mangobo 10 -> 10, Lubunga 1 -> 1, Tshopo ZS 5 -> 5).  Last run raised the
#     Republic of the Congo hazard on a 26 % Kisangani week; that driver has
#     gone, and the hazard is cut back below.  TWO CAVEATS: Tshopo's contact
#     follow-up is 49.3 %, the worst in the country, and its laboratory has a
#     printed "tampon MVE" reagent rupture plus two broken Radione modules, so a
#     Kisangani zero is a weaker statement than an Ituri zero.
#
# (i) THE UGANDA-FACING ITURI ZONES WOKE UP ONCE.  ZS MAHAGI "a notifie un
#     nouveau cas apres 91 jours sans cas confirme" (N-0174, 4 November) - its
#     sixth cumulative case.  Aru (25) and Ariwara (8) took zero, but INSP's
#     SE42 panel put ARU AT THE HIGHEST Rt IN THE COUNTRY, 2.16 [1.03-3.72],
#     P(Rt>1) = 98 %, on six cases in 21 days.  So the Lake Albert / West Nile
#     channel is not dead, it is intermittent.
#
# (j) NORD-UBANGI KEPT GROWING ON THE CAR FRONTIER.  6 -> 9 confirmed: WAPINDA
#     3 -> 5 and YAKOMA 3 -> 4, the new Yakoma case notified on 6 November.  The
#     province still has NO EBOLA TREATMENT CENTRE, still prints "ND" for alerts,
#     and reports ZERO contacts under follow-up - an affected province with no
#     measured surveillance at all, now in its third consecutive week of growth.
#
# (k) WHAT ELSE DETERIORATED, ALL OPERATIONAL RATHER THAN EPIDEMIOLOGICAL.
#       * NORD-KIVU'S TREATMENT CENTRES ARE AT OR OVER CAPACITY: "les CTE/CT
#         frolent la saturation (94,6 %)" (N-0173), "l'occupation globale
#         depasse la [capacite]" (N-0174).  554 patients in isolation in
#         Nord-Kivu at 7 November, 363 of them suspects, 24 critical.
#       * INFECTION CONTROL IS FAILING WHERE THE CASES ARE: 11 PCI-WASH score
#         cards in Nord-Kivu average 32.2 %; 4 of 17 identified households and
#         6 of 10 health facilities decontaminated; 5 rings open of 6 with "un
#         gap significatif dans la zone de sante de Beni"; ONE FRONT-LINE HEALTH
#         WORKER INFECTED among the confirmed cases in ZS Katwa.
#       * SECURITY: a GRENADE was found at the entrance to the Beni health-zone
#         office; the Avakubi PoC (Ituri) remains non-functional for insecurity;
#         an ambulance was stoned at Oicha on 2 November; threats against PoC
#         staff persist on the Butembo axis and the Bolebole axis in Haut-Uele.
#       * LABORATORY CONSUMABLES: the Kisangani laboratory is in "rupture de
#         reactif (tampon MVE)" with two Radione modules broken and a diesel
#         pre-rupture; Bas-Uele has 45 kg of chlorine left, no diesel, no UPS;
#         PCI kits are missing in Haut-Uele.  16 sampling failures in Ituri.
#       * VACCINATION IS COMPASSIONATE, PARTIAL AND SUPPLY-LIMITED: Nord-Kivu has
#         vaccinated 2,266 of 7,105 target front-line workers (31.9 %) with 334
#         doses left of 2,600 received; Ituri's cumulative is 3,023; Tshopo
#         reports 13,036 (87.1 %) but with a 544-record gap between Excel and
#         DHIS2; Haut-Uele received 3,000 Ervebo doses but has no fuel for the
#         ultra-cold chain.  ERVEBO IS A ZAIRE-EBOLAVIRUS VACCINE AND ITS
#         EFFICACY AGAINST BUNDIBUGYO IS UNKNOWN (SAGE, 19 August 2026), so none
#         of this is modelled as transmission control.
#
# (l) THE 493 UNALLOCATED ITURI DEATHS ARE NOW CONFIRMED AS A STANDING LINE AND
#     ARE FROZEN.  Tableau 2 of N-0170 and of N-0177 both print Ituri
#     "A ventiler ... 493".  Last run inferred a pool of this order from the
#     29 October harmonisation episode and from N-0169's withdrawn 5,372; it is
#     now visible on both ends of the anchor week at the same value.  493 is
#     2.24 weeks of deaths at the anchor week's rate and 9.3 % of the national
#     cumulative confirmed deaths, sitting in the system unattributed to any
#     health zone for at least ten days.  It does not touch the anchor (it is
#     inside both cumulatives) but it is direct evidence for deliverables 4 and 5.
#
# (m) NO INSP WEEKLY BULLETIN THIS WEEK, so three inputs the last two runs had
#     are missing: the independent weekly confirmation of the Sunday-Saturday
#     totals, the EpiEstim zone panel (the newest remains the 21-day window to
#     18 October, now THREE WEEKS STALE), and the published line-list
#     right-truncation statement that gave deliverable 5 its first external
#     validation last week.  Section 7 says what deliverable 5 does without it.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# EIGHT candidates for the week ending 14 November, blended in logs.  The
# weights are the judgment; the candidate values are arithmetic on the observed
# series or quotations from a named external source.
#
# *** THE STRUCTURAL CHANGE THIS RUN: THE THREE NESTED TREND WINDOWS ARE NOW
#     WEIGHTED EQUALLY.  Last run split the trend weight 0.17 / 0.09 / 0.08 in
#     favour of the EIGHT-week window, on the argument that it was the only one
#     spanning a full turn of this series' oscillation - and, at that time, the
#     eight-week window was also the most CONSERVATIVE of the three (-0.4 %/week
#     against +4.3 % and +5.1 %).  THIS WEEK THE ROLES HAVE EXACTLY INVERTED:
#     the eight-week window is +1.44 % and the four-week window is -1.67 %, so
#     keeping last week's split would now assert the most BULLISH of the three
#     while quoting a conservatism argument for it.  An allocation whose sign
#     flips with the data it is applied to is not a prior, it is an accident.
#     The three windows are therefore weighted equally here, exactly as they
#     already are inside `G_NOW`, and the trend block carries no directional
#     view of its own.
CAND_FLAT = 453.0               # the anchor week, fully determined
CAND_CONTINUATION = 453.0 * (453.0 / 503.0)   # 408.0 - one more step of the last log step
CAND_LEVEL_REVERSION_4 = (477 + 509 + 503 + 453) / 4.0   # 485.5
CAND_LEVEL_REVERSION_3 = (509 + 503 + 453) / 3.0         # 488.3
CAND_TREND_4WK = FITS["cases"][4]   # 465.2, the 4-week log-linear fit, next step
CAND_TREND_6WK = FITS["cases"][6]   # 486.8
CAND_TREND_8WK = FITS["cases"][8]   # 494.7

# *** THE PUBLISHED-MODEL CANDIDATE.  Set in section 3b below, after the
#     release actually available at the cutoff is identified; it is a single
#     named constant so that the weight and the value are separable.
# *** THE PUBLISHED-MODEL CANDIDATE, AND WHY ITS WEIGHT IS CUT AGAIN.
#     Build `results-3486` of epiforecasts/BVDOutbreakSize, released
#     2026-11-07 (release assets' Last-Modified 2026-11-07T02:52:45Z; the
#     rendered dev site says "Last updated: 7 November 2026"), DATA CUT
#     4 NOVEMBER 2026 - SitRep N-0174, i.e. three days inside the anchor week.
#     (The `stable` site is one release behind at v3.1.0, cut 1 November; `main`
#     HEAD has advanced to SitRep N-0176 but carries no published build.)
#     Its archived draws give weekly increments of new CONFIRMED cases
#         wk to 11 Nov  598.5  (90 % CrI 434-809)
#         wk to 18 Nov  606    (398-905)
#         wk to 25 Nov  623    (368-1,052)
#         wk to  2 Dec  648    (337-1,234)
#     and of confirmed deaths 263.5 / 275.5 / 291.5 / 311, i.e. A FLAT-TO-RISING
#     ~600-650 CASES A WEEK.  This run's +1 week (Sun 8 - Sat 14 Nov) overlaps
#     its first week by four days and its second by three, so the candidate is
#     the day-weighted mix (4 x 598.5 + 3 x 606) / 7 = 601.7 cases and
#     (4 x 263.5 + 3 x 275.5) / 7 = 268.6 deaths.
#     THE MODEL HAS MOVED DECISIVELY AGAINST THIS RUN'S READ: its latest R_T is
#     1.12 (90 % CrI 0.83-1.58) with P(R_t>1) = 0.738, UP from 1.005 and 0.517
#     at the 25 October cut, and its latest growth rate turned POSITIVE
#     (+0.003 to +0.014 per day at 30 %) where the 1 November cut had it
#     negative.  IT IS THE ONLY INDEPENDENT INPUT THAT DISAGREES WITH THE
#     DECLINE, AND IT IS NOT DISMISSED - it is why the central path below sits
#     above the observed week and why `reacceleration` carries real mass in
#     deliverable 2.
#     BUT ITS WEIGHT FALLS 0.07 -> 0.05, ON THREE DATED GROUNDS.
#       (i) IT HAS NOW OVER-PREDICTED THREE WEEKS RUNNING.  Build results-3306
#           forecast 564.5 confirmed cases for the week to 1 November against an
#           observed 472 (+20 %); the build before it implied 687 against 503
#           (+37 %); and the published scoring table gives relative CRPS 5.19 on
#           confirmed cases and 6.69 on confirmed deaths against a PERSISTENCE
#           baseline across releases, with bias +0.39 on cases - several times
#           WORSE than persistence, over-predicting at every horizon and worst at
#           28 days (relative CRPS 8.25 on cases, 11.69 on deaths).
#      (ii) ITS POSTERIOR FOR THE PRESENT EXCLUDES THE PUBLISHED PRESENT.  Its
#           `expected_confirmed_T` at its own 4 November cut is 11,277-11,552 at
#           30 % and 10,809-12,022 at 90 %.  THE PUBLISHED CUMULATIVE CONFIRMED
#           COUNT ON 4 NOVEMBER WAS 10,741 - below even the 90 % lower bound.  On
#           the natural reading of that parameter's name the model's level is
#           biased high at the cut-off, not merely in the forecast, which is a
#           statement about the present rather than the future and is consistent
#           with its own scoring table.  It is possible the quantity is defined
#           to include modelled-but-unreported confirmations, in which case the
#           comparison does not bind; the methods page does not settle it, so
#           this is recorded as a caveat rather than asserted as an error.
#     (iii) ITS OWN CONVERGENCE WARNING.  The joint fit's worst R-hat is 1.05
#           with a lowest bulk ESS of 55; across all twelve fits the worst R-hat
#           is 2.14 with ESS 5, IN THE DRC ONSETS FIT - which is precisely the
#           fit that underlies the ascertainment and reporting-delay quantities
#           used in deliverables 4 and 5.  Those are therefore used as a band to
#           be covered, never as a point.
#     WHAT THE MODEL IS TRUSTED FOR, AND IT IS A LOT: its 90 % coverage is
#     0.86-0.88 against a nominal 0.90 and every stream of last week's frozen
#     validation fell inside its 90 % interval, so ITS INTERVALS ARE HONEST EVEN
#     WHERE ITS MEDIAN IS HIGH.  And its ZONE AND PROVINCE panel is used in
#     deliverable 3 and in section 2's geography, because it agrees with the
#     INSP tables this run computed independently: Nord-Ubangi P(R_t>1) = 0.914,
#     Nord-Kivu 0.814, Ituri 0.436; zone-level Wapinda 0.939, MUTWANGA 0.831,
#     Beni 0.762, Kabondo 0.755, Bafwasende 0.700, Oicha 0.675, Mambasa 0.612;
#     and a next-week zone forecast of Beni about 128 cases (90 % CrI 65-224)
#     against the 112 Beni actually took in the anchor week.
CAND_PUBLISHED_MODEL = (4 * 598.5 + 3 * 606.0) / 7.0         # 601.7
CAND_PUBLISHED_MODEL_DEATHS = (4 * 263.5 + 3 * 275.5) / 7.0  # 268.6

CAND_WEIGHTS = {"flat": 0.29, "continuation": 0.10,
                "level4": 0.11, "level3": 0.09,
                "trend4": 0.12, "trend6": 0.12, "trend8": 0.12,
                "published": 0.05}
#   FLAT 0.29 (was 0.28).  Still the largest single weight.  It takes the 0.02
#     released by the published model, because the anchor week is the single
#     most informative observation about the next one and because the flat
#     candidate has been the best-performing member of this set over fifteen
#     runs.  IT IS NOT RAISED FURTHER: this week the flat candidate asserts that
#     a 9.9 % step down is the new level, and three of the five reasons to doubt
#     that (the strike, Bafwasende, the contact-tracing collapse) are set out in
#     section 2(c)-(e).
#   CONTINUATION 0.10, unchanged, now a strongly DOWN candidate at 408.0 - one
#     more -9.9 % step.  Held rather than raised: the series has produced two
#     consecutive double-digit declines exactly once (the weeks ending 19 and
#     26 September), so this is a real possibility but not the modal one.
#   LEVEL REVERSION, 4-week and 3-week, 0.20 combined (was 0.21).  At 485.5 and
#     488.3 these are the candidates that say the anchor week was a low draw
#     from an unchanged ~490 level.  THE SERIES SUPPORTS THEM MORE THAN IT MAY
#     APPEAR: after the 395 trough of 26 September the very next week was 477,
#     a +19 % rebound, and the mean absolute log step over nine transitions is
#     0.115, i.e. an 11 % week-on-week move is this series' ORDINARY behaviour.
#   THE THREE TREND WINDOWS, 0.36 combined, EQUALLY WEIGHTED at 0.12 each (was
#     0.08 / 0.09 / 0.17 in favour of the longest).  The argument is at the head
#     of this section: the windows' ranking by conservatism inverted in one
#     week, so an unequal split is an accident rather than a prior.  Equal
#     weights make the trend block carry no directional view, which is the
#     honest representation of three windows that disagree by sign.
#   PUBLISHED MODEL 0.05 (was 0.07), for the three reasons above.

assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.985
#   DOWN 1.5 %, a further step in the same direction as last run's -1.0 %, and
#   the largest reporting shade this series has taken.  IT IS A REPORTING EFFECT,
#   NOT A TRANSMISSION EFFECT, and it is the only ascertainment term this run
#   puts in the mean.  THE DRIVER IS THE NURSES' STRIKE AND THE CONTACT-TRACING
#   COLLAPSE, BOTH OF WHICH ARE UNRESOLVED AT THE CUTOFF AND BOTH OF WHICH ARE
#   WORSE AT THE END OF THE ANCHOR WEEK THAN ON AVERAGE ACROSS IT.
#     * The contact follow-up rate ran 84.0, 83.9, 82.7, 82.6, 75.4, 69.8 across
#       the week's six reporting days - a mean of 79.7 % but an ENDING value of
#       69.8 %, the lowest of the outbreak.  The +1 week starts from 69.8, not
#       from 79.7, so on an unchanged trajectory the +1 week's mean is ~12 %
#       below the anchor week's.
#     * The "greve seche des prestataires infirmiers" is recorded in every daily
#       report of the week, has only 188 health facilities functional, deprives
#       Bas-Uele's thirteen reference hospitals of 63.5 % of their staff, has
#       halted the Magambe point of control outright, stops the Kasenyi CTE
#       reporting, and has CTE staff threatening to join it for non-payment.  NO
#       SETTLEMENT IS REPORTED ANYWHERE BY THE CUTOFF.
#     * Bafwasende has been a structural zero since 24 October and remains so.
#     * Point-of-entry coverage is down to 22 of 61 sites with 72-76 % of
#       travellers sensitised, explicitly attributed to the strike.
#   AGAINST, which is why it is -1.5 % and not -5 %: THE LABORATORY AND ALERT
#   CHANNELS ARE INTACT AND WIDENING.  Samples analysed are up 3.5 % on a
#   seven-day-equivalent basis, alerts up 13.6 %, verification 100 %, and the
#   great majority of cases in this outbreak are found in the community rather
#   than among listed contacts (Africa CDC has put that above 70 %), so the
#   pass-through from contact tracing to case ascertainment is a fraction of the
#   headline fall.  AND THE SIGN IS TWO-SIDED: a strike that settles inside the
#   horizon produces a BACKLOG REBOUND rather than a continuing shortfall, which
#   is why most of this is carried in deliverable 5 (delay) rather than
#   deliverable 4 (permanent loss).  1.5 % of a 470-case week is seven cases.

SHADE_CONTROL_MEASURES = 1.000
#   HELD AT EXACTLY NEUTRAL for a second run.  The one control lever that
#   changed in the window is vaccination, and it cannot be counted as
#   transmission control: it is explicitly "mise en oeuvre dans un cadre
#   compassionnel et non preventif" (N-0176, Tshopo), it uses ERVEBO, a
#   Zaire-ebolavirus vaccine whose efficacy against Bundibugyo SAGE declared
#   unknown on 19 August 2026, and it is supply-limited - Nord-Kivu has reached
#   2,266 of 7,105 target front-line workers (31.9 %) with 334 doses left of
#   2,600 received, and Haut-Uele has 3,000 doses it cannot keep cold for want
#   of generator fuel.  Infection prevention is failing where the cases are
#   (Nord-Kivu PCI-WASH score cards average 32.2 %; 4 of 17 identified
#   households decontaminated; one front-line worker infected in Katwa).
#   Whatever downward pressure control exerts inside four weeks is carried by
#   G_LONG, where it belongs, and not asserted twice.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   -> THE +1 CENTRAL PATH IS ABOUT 465 CASES, i.e. +2.6 % ON THE OBSERVED WEEK
#   and -7.6 % on the week before it.  THE STEP DOWN IS ACCEPTED - the central
#   path is nowhere near the ~490 plateau the level-reversion candidates assert -
#   BUT IT IS NOT EXTRAPOLATED.  The statement is: a new, lower level of about
#   465 a week, with the observed 453 inside ordinary noise of it.

G_LONG = -0.025
#   CUT FROM -0.008, THE LARGEST MOVE THIS PARAMETER HAS TAKEN, AND IT IS A
#   RESPONSE TO NEW INFORMATION RATHER THAN TO ONE LOW WEEK.  The arithmetic:
#   the TEN-week slope, which now spans the whole post-peak period, is -0.0139;
#   the four-week slope has crossed zero to -0.0167; and the previous run's
#   -0.008 was set when the eight-week slope was -0.0040 and the short windows
#   were +4 to +5 %.  What has changed beyond the slope is the YIELD: a wider
#   net (alerts +13.6 %, samples +3.5 %) at a lower positivity (16.2 % ->
#   13.7 %) found ten per cent fewer cases, which is the first week of this
#   series in which the surveillance evidence points the same way as the count.
#   WHAT STOPS IT GOING FURTHER, and these are strong:
#     * THE INDEPENDENT MODEL SAYS THE OPPOSITE.  R_T 1.12 (90 % 0.83-1.58),
#       P(R_t>1) = 0.738, growth +0.003 to +0.014 per day at 30 %, all revised
#       UP at the 4 November cut, with a flat-to-rising ~600-650 cases a week.
#     * NORD-KIVU IS NOT DECLINING.  It took 218 of the week's 453 cases against
#       228, overtook Ituri for the first time, and the model puts its
#       P(R_t>1) at 0.814 against Ituri's 0.436.  Beni fell 4 % while the nation
#       fell 10 %, and MUTWANGA TRIPLED.
#     * Nord-Ubangi's P(R_t>1) is 0.914 on a third consecutive week of growth.
#   -0.025/week is a halving time of 28 weeks.  Over the four-week horizon,
#   compounded through PHI, it moves the weekly count by about 2 %.  THE HONEST
#   STATEMENT IS THAT THIS RUN FORECASTS A NEW, LOWER PLATEAU - NOT A DECLINE.
#   The median path is 463, 469, 470, 469; the possibility of a sustained
#   decline is carried in the lower quantiles and in `peak_decline`, not in the
#   median, and section 2 explains why a median that rises slightly after a
#   -9.9 % week is the correct reading of a series whose mean absolute weekly
#   log step is 0.115.

PHI = 0.75
#   Persistence of the path-level drift toward G_LONG.  Unchanged for eight
#   runs.  IT IS NOT LOWERED TO MANUFACTURE A DECLINING MEDIAN: lowering PHI in
#   the week the series turns down would be fitting the reversion speed to its
#   own output, which is the failure mode this file has avoided fifteen times.

TAU_DRIFT = 0.150
#   Path-level (persistent) uncertainty in the weekly rate.  Unchanged.  This is
#   the term that compounds fastest with horizon.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level:
#   one week's counting noise, present at every horizon and never accumulating.
#   CALIBRATION OVER FIFTEEN +1 PAIRS (realised / forecast, cases):
#     0.701 1.082 1.208 0.772 0.846 1.177 0.963 0.796 0.842 1.463 1.052 1.128
#     1.084 0.998 0.913
#   geometric mean 0.9835, log-sd 0.1973.  The model's own implied +1 log-sd is
#   sqrt(1/110 + 0.100^2 + 0.150^2) = 0.2039.  THE EMPIRICAL WIDTH IS NOW 3.2 %
#   NARROWER THAN THE MODEL'S AND THE CENTRAL BIAS IS 1.7 % HIGH OVER FIFTEEN
#   RUNS.  A 3 % width disagreement on a fifteen-observation sample is not
#   evidence; no width change is taken and none is justified.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 * (week k-1 latent cases) +
#   0.55 * (week k latent cases).  Deaths lag cases by roughly half a week.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME EIGHT
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  The two routes to the +1 death forecast therefore agree
#   by construction, which is the check that the ratio model is not quietly
#   importing a different view of the death series than the case series.
DEATH_CANDS = {
    "flat": 220.0,                             # the anchor week
    "continuation": 220.0 * (220.0 / 262.0),   # 184.73
    "level4": (225 + 280 + 262 + 220) / 4.0,   # 246.75
    "level3": (280 + 262 + 220) / 3.0,         # 254.00
    "trend4": FITS["deaths"][4],               # 237.4
    "trend6": FITS["deaths"][6],               # 257.4
    "trend8": FITS["deaths"][8],               # 255.9
    "published": CAND_PUBLISHED_MODEL_DEATHS,  # 268.6
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 comes out at about 0.503, DOWN from 0.5127.  The observed
#   Sunday-Saturday reported death/case ratios are
#       0.469 0.503 0.475 0.511 0.447 0.512 0.472 0.550 0.521 0.486
#   mean 0.4945, log-sd 0.0615; the four-week ratio of totals is 0.5082 and the
#   anchor week's is 0.4857.  0.503 LANDS BETWEEN THE TEN-WEEK MEAN AND THE
#   FOUR-WEEK RATIO, having been derived rather than chosen.  THE PREVIOUS RUN'S
#   0.5127 WAS SCORED AT 0.4857 - too high by 5.6 %, its first ratio miss in
#   three runs - so this is a continuation of the same downward move.
#   WHAT KEEPS IT ABOVE THE ANCHOR WEEK'S 0.486: Nord-Kivu, whose cumulative CFR
#   is 54.8 % against Ituri's 47.2 %, has just become the LARGER half of the
#   epidemic (218 cases against 202), and deaths lag cases by about half a week,
#   so a week in which cases fell 9.9 % and deaths fell 16.0 % has over-shot on
#   the death side; the published model's own case-fatality ratio is 0.49-0.54
#   at 30 % CrI.
#   WHAT KEEPS IT BELOW THE FOUR-WEEK 0.508: the ratio has now printed two
#   consecutive falls (0.550 -> 0.521 -> 0.486) and the eight-week death slope
#   (+0.0239) is no longer far above the case slope (+0.0144).

RATIO_SD = 0.060
RATIO_WEEK_SD = 0.060
#   BOTH HELD.  The empirical log-sd of the ten observed weekly ratios is 0.0615
#   (it was 0.0650 on nine), which the two components together already exceed by
#   a wide margin (sqrt(2) x 0.060 = 0.0849).  A SECOND CONSECUTIVE TRIM ON A
#   TEN-OBSERVATION STANDARD DEVIATION WOULD BE FITTING NOISE, and this week's
#   ratio move (-6.7 %) is one empirical standard deviation, i.e. exactly what
#   these parameters are set to expect.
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
SEED = 20261110

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509 503 453
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
#   nested windows: 4wk -0.01667, 6wk +0.00713, 8wk +0.01441; mean +0.0016
#   THE CURRENT REGIME IS, ON THIS ESTIMATOR, EXACTLY FLAT: +0.16 % per week.
#   Nominal doubling time 434 weeks, i.e. none.
#   Rt proxy with a ~15-day serial interval: exp(0.0016 * 15/7) = 1.003.
#   THE OUTSIDE READS STRADDLE THIS, AND WIDELY.  The published model, cut
#   4 November, puts R_T at 1.12 (90 % CrI 0.83-1.58) with P(R_t>1) = 0.738 and
#   a latest growth rate of +0.003 to +0.014 per day at 30 % - i.e. ABOVE this
#   estimator.  WHO AFRO's External Situation Report 24 (data to 1 November)
#   puts the national seven-day moving average at 67-76 confirmed cases a day,
#   "peaking at 76 cases per day on 29-30 October before easing to 67 on
#   1 November, still below the mid-August peak of 94", and says in terms that
#   "transmission is not declining"; its 21-day comparison (12 Oct - 1 Nov
#   against 21 Sep - 11 Oct) is 1,466 against 1,333 cases, +10.0 %.  WHO's
#   Disease Outbreak News of 6 November (cut 3 November) reports 1,463 confirmed
#   cases in the last 21 days - 487.7 a week - and calls the situation
#   "sustained, high-level transmission".  US CDC's Center for Forecasting and
#   Outbreak Analytics (2 November) says only that "the current growth rate of
#   the outbreak may have stabilized based on reported cases" and declines to
#   give a number.  ALL FOUR OUTSIDE READS HAVE CUT-OFFS BEFORE 5 NOVEMBER AND
#   SO CANNOT SEE MOST OF THE ANCHOR WEEK.  The gap between +0.16 %/week here
#   and +10 % per 21 days at WHO is carried in TREND_BAND.
#
# NEW CONFIRMED DEATHS (Sun-Sat): 264 300 224 202 213 222 225 280 262 220
#   log steps: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175
#   nested windows: 4wk -0.01339, 6wk +0.02507, 8wk +0.02391; mean +0.0119
#   THE TWO METRICS STILL DO NOT SHARE A REGIME: cases +0.2 %/week against
#   deaths +1.2 %/week, where a week ago it was +3.0 % against +4.6 %.  BOTH
#   HAVE FALLEN TOWARD ZERO AND THE GAP HAS NARROWED TO ONE POINT.  WHO's
#   21-day death comparison is +14.8 % (745 against 649), concentrated in
#   Nord-Kivu (230 -> 303, +31.7 %), so the death side's outside read is even
#   further above this estimator than the case side's.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # +0.0016
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0119
#   The equal-weighted mean of three NESTED log-linear windows (4, 6 and 8
#   weeks).  Unchanged in definition for three runs.  It uses every observation
#   in each window, weights the tightest fit equally with the loosest, and does
#   not let any single week dominate.  Through section 3 it is now also the
#   trend read that Numbers uses, at the same equal weights.

TREND_BAND = 0.0404
#   NARROWED AGAIN, from 0.0468, and the narrowing is computed, not chosen.  It
#   is the four-way mean of two measures, per metric, of how well the current
#   regime is known:
#       2 sd across the three nested windows:  cases 0.0325, deaths 0.0437
#       2 se of the 6-week log-linear fit:     cases 0.0317, deaths 0.0538
#   whose mean is 0.04043.  NOTE WHAT MOVED: the cross-window disagreement on
#   CASES HALVED (0.0592 -> 0.0325) because all three windows are now within
#   three points of zero, while the DEATH six-week standard error DOUBLED
#   (0.0287 -> 0.0538) because the -17.5 % death step is the largest residual
#   that fit has seen.  The two effects nearly cancel.  One shared band is used
#   because the spec asks for one classification rule.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1172   band(2) 0.0876   band(3) 0.0753   band(4) 0.0682
#   At +1 this partitions next week's reported case count as
#       below 404      peak_decline
#       404 - 510      continued_trend
#       above 510      reacceleration
#   and next week's reported death count as
#       below 198      peak_decline
#       198 - 250      continued_trend
#       above 250      reacceleration
#   The +1 central paths, 465 cases and 231 deaths, sit inside
#   `continued_trend` on both metrics - which is the honest statement that a
#   LOWER PLATEAU IS NOW THE CURRENT REGIME, and that another week near 460
#   would be its continuation rather than a change.  Note how much wider the
#   case band is than last week's (404-510 against 460-584): the band is
#   centred on a flat G_NOW instead of a +3 %/week one, so it is now almost
#   symmetric about the anchor week.

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region escapes the continued-trend region, which requires
#   band(h) < 0.10/h + |G_NOW|.  WITH G_NOW ESSENTIALLY ZERO ON CASES (+0.0016)
#   AND band(1) = 0.1172 > 0.10, THE PLATEAU REGION IS ENTIRELY CONTAINED IN
#   CONTINUED_TREND AT EVERY HORIZON, ON BOTH METRICS, SO `plateau` PRINTS 0.00
#   IN ALL SIXTEEN CELLS.  Last run it printed 0.02 and 0.06 at +1 only.
#   THIS IS DERIVED, NOT EXCUSED, AND IT IS THE DIRECT CONSEQUENCE OF THE
#   REGIME ITSELF BECOMING FLAT: when the current trend IS a plateau, a plateau
#   outcome is continuation, not change.  The "up-then-down" paths the spec
#   assigns to plateau are still captured - they are classified on the NET
#   endpoint change, which for such a path is near zero, and near zero is now
#   the middle of `continued_trend`.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed /
# 2 deaths; the Ministry of Health declared the end of local transmission on
# 28 July and WHO AFRO completed the 42-day countdown on 27 August).  THAT IS
# TWENTY CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through the outbreak's largest
# weeks.  Verified for this window by six independent sources, all published
# 30 Oct - 9 Nov: WHO DON625 (6 Nov, cut 3 Nov), WHO AFRO External Situation
# Report 24 (1 Nov), Africa CDC Executive Brief 159 (30 Oct) and its 5 November
# continental press briefing, ECDC's 9 November update, and the US CDC situation
# summary (updated 9 Nov).  Every one of them lists the same four non-DRC
# countries - Uganda (ended), France (ended), Kenya (active, no case since
# 19 October) and Nigeria (one imported case, no secondary transmission) - and
# no neighbour appears in any of them.  NO CONFIRMED, PROBABLE, SUSPECTED OR
# ALERT BDBV CASE WAS REPORTED IN ANY OF THE NINE IN THE WINDOW.
#
# WHAT CHANGED INSIDE DRC, AND WHY IT MOVES THE NUMBERS ANYWAY:
#   * MUTWANGA TRIPLED, AND MUTWANGA IS THE UGANDAN BORDER.  55 -> 95
#     cumulative confirmed (+72.7 %), 40 new cases against 13 the week before.
#     WHO's independent 21-day comparison puts Mutwanga at 14 -> 43 (+207 %) and
#     lists it among the six largest absolute rises in the country.  The
#     Kasindi / Mpondwe crossing sits inside ZS Mutwanga and SitRep N-0177
#     records an active isolation centre at Kasindi-Lubiriha.  The published
#     model puts Mutwanga's P(R_t>1) at 0.831, second highest of 66 zones;
#     INSP's own (stale) EpiEstim had it at 1.49 with P(R_t>1) = 97 %.
#   * AFRICA CDC'S "RESURGENT" LIST IS MOSTLY THE UGANDA FRONTIER.  Its
#     5 November briefing classifies zones with a >=21-day gap and a rise in the
#     last 21 days as resurgent and names eleven: Damas, Kilo, MAHAGI,
#     Alimbongo, ARIWARA, Boga, Drodro, Fataki, Kambala, LOGO, TCHOMIA.  Mahagi,
#     Ariwara, Tchomia and Logo are the Lake Albert / West Nile zones facing
#     Uganda, and ZS Mahagi "a notifie un nouveau cas apres 91 jours sans cas
#     confirme" (N-0174, 4 November).  LAST RUN RECORDED THESE ZONES AS HAVING
#     GONE QUIET; THEY HAVE COME BACK.
#   * NORD-UBANGI IS NOW THE HOTTEST PROVINCE IN THE COUNTRY BY R_t.  6 -> 9
#     confirmed and its first death; the published model puts the province's
#     P(R_t>1) at 0.914 and ZS Wapinda's at 0.939, the highest of all 66 zones.
#     WHO records Yakoma as "the most recently affected health zone", added
#     28 October.  The province reports "ND" for alerts and ZERO contacts under
#     follow-up, and has no Ebola treatment centre.
#   * KISANGANI STALLED.  Tshopo 92 -> 96 with every city health zone except
#     Kabondo at exactly zero.  Last run raised the Republic of the Congo hazard
#     35 % on a 26 % Kisangani week; that driver has gone.
#   * THE DRC-SIDE BORDER MACHINERY DEGRADED.  The Butuhe point of control
#     (Nord-Kivu) has been closed since the security incident of 26 September;
#     gunfire by unidentified persons stopped health checks at the Iga Barriere
#     PoC in Nizi on 1 November; the Magambe PoC is halted by the nurses'
#     strike; the Avakubi PoC is non-functional for insecurity; THREE SUD-KIVU
#     POINTS OF ENTRY - KAVIMVIRA, KALUNDU PORT AND BARAKA, THE BURUNDI-FACING
#     ONES - HAVE NO ISOLATION FACILITIES AT ALL; and national PoE reporting
#     completeness is 79.5 % (105 of 132), ranging down to 45 % in Bas-Uele.
#     Travellers recorded: 255,806 on 1 November and 276,403 on 6 November,
#     97-98 % screened.
#   * TWO IMPORTATIONS HAVE NOW PRODUCED NO COMMUNITY TRANSMISSION ANYWHERE, FOR
#     A SECOND WEEK.  Kenya: 9 confirmed / 2 deaths, NO NEW CASE SINCE
#     19 OCTOBER, the last 52 contacts' follow-up ending 11 November.  Nigeria:
#     one imported case, evacuated to Switzerland on 26 October, 62 contacts, no
#     secondary case.  This remains the single strongest piece of evidence in
#     this deliverable and it keeps cutting the conditional local-transmission
#     probabilities.
#   * ONE NEW EXPORTATION, BUT NOT TO A NEIGHBOUR: the United Kingdom reported a
#     medically evacuated health worker on 5 November (WHO DON625).  Medical
#     evacuations to Germany, the Netherlands, Switzerland and the UK are
#     exportations of a kind the spec's `imported_case` event would count, but
#     none of them is a neighbour, and they are a controlled channel.
#
# THE OUTSIDE CHECKS ON THE ORDERING.  WHO's regional prioritisation, restated
# unchanged in Situation Report 24 (1 November), is Priority 1A = DRC and Kenya;
# Priority 1B = Uganda, Central African Republic, South Sudan, Republic of the
# Congo, Burundi, Rwanda; Priority 2 = Angola, Ethiopia, Tanzania, Zambia.  THIS
# RUN'S TOP SIX AND BOTTOM THREE MATCH THAT SPLIT EXACTLY, for a third run.
# WHO's formal risk rating is also restated unchanged in DON625 - DRC very high,
# land neighbours HIGH, rest of the African region and global low - and the
# promised Rapid Risk Assessment revision is STILL unpublished (v4 of 20 August
# remains current).  The Lancet Infect Dis recalibrated SEIRD ensemble
# (R0 ~1.71) put the 12-week spillover probabilities at Uganda 94 %, South Sudan
# 69.3 %, Rwanda 8.6 %, Burundi 2.0 % - an ordering this run shares and a LEVEL
# it does not, for the reason in the Uganda note below.  Fanelli et al. (medRxiv
# v2, 4 September) place every DRC land neighbour in the continental high-risk
# quartile EXCEPT the Republic of the Congo, find readiness uncorrelated with
# risk, and the largest readiness gaps in South Sudan, Burundi and CAR - but
# EXCLUDE UGANDA FROM THE ANALYSIS ENTIRELY.

EXPOSURE_ELASTICITY = 0.70
#   LOWERED from 0.75.  Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  The elasticity says how much of a change in
#   the NATIONAL count should be passed through to BORDER exposure.  CORE AND
#   PERIPHERY DIVERGED FOR A THIRD WEEK AND MORE SHARPLY THAN EVER: the national
#   total FELL 9.9 % while the Beni-Butembo-Kasindi corridor's absolute count
#   ROSE (206 -> 211) and took 46.6 % of the week against 41.0 %, Mutwanga
#   tripled, four Uganda-facing Ituri zones came out of a >=21-day silence, and
#   Nord-Ubangi grew for a third week.  A LOWER ELASTICITY PASSES LESS OF ANY
#   NATIONAL DECLINE THROUGH TO THE BORDER, which is exactly what the geography
#   now supports.  It is not lowered further because the mechanism is real in
#   the other direction too: a genuine national reacceleration would raise border
#   exposure, and that coupling is what makes ANY_NEIGHBOUR dependent rather
#   than independent.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case confirmed 14 October).

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0495 -> 0.0545, raised 10.1 %, THE LARGEST RAISE OF THE RUN
    #    AND THE LARGEST THIS PARAMETER HAS TAKEN.
    #    (a) THE BORDER ZONE ITSELF TRIPLED.  Mutwanga 55 -> 95 confirmed, 40
    #        new cases against 13, and WHO's own 21-day window has it at
    #        14 -> 43 (+207 %).  The Kasindi-Mpondwe crossing is INSIDE that
    #        health zone.  The published model's second-highest zone P(R_t>1) of
    #        66 is Mutwanga at 0.831.
    #    (b) THE LAKE ALBERT / WEST NILE CHANNEL REOPENED.  Africa CDC's
    #        resurgent-zone list of 5 November names MAHAGI, ARIWARA, TCHOMIA
    #        and LOGO - all Uganda-facing - and Mahagi notified a case on
    #        4 November after 91 days of silence.  Last run recorded precisely
    #        these zones as having gone quiet and moved the Uganda exposure to
    #        the Kasindi road; BOTH CHANNELS ARE NOW LIVE.
    #    (c) THE CORRIDOR GREW WHILE THE COUNTRY SHRANK: 211 of 453 cases
    #        (46.6 %) on the Beni-Butembo-Kasindi axis, Beni alone 112 with the
    #        model forecasting Beni at about 128 next week (90 % CrI 65-224).
    #    (d) THE UGANDAN SIDE OF THE BORDER IS DOCUMENTED AS LEAKY BY UGANDA'S
    #        OWN MINISTRY.  Permanent Secretary Diana Atwine, 23 October
    #        (Nile Post), said "security at this border is allowing people from
    #        Congo to get into Uganda", put arrivals at about 100 people a day
    #        from DRC despite the restrictions, and described plans to search
    #        cargo after reports of people being concealed in it.  That is
    #        pre-window, but it is the most recent Ugandan border statement in
    #        existence and nothing has superseded it.
    #    (e) THE DRC-SIDE SCREENING ON THAT AXIS IS DEGRADED: the Butuhe PoC has
    #        been closed since 26 September, threats against PoC staff on the
    #        Butembo axis persist, and the Magambe PoC is strike-halted.
    #    AGAINST, and these remain the strongest mitigants of any neighbour:
    #    TWENTY WEEKS OF ZERO; Uganda's outbreak formally closed on the 42-day
    #    countdown on 27 August; a mandatory passenger locator form with "no
    #    exemptions, including for diplomats and United Nations personnel",
    #    essential travel only and a transit ban for travellers with DRC
    #    history (MoH, 25 October); all 60 Ugandan contacts of the Kenyan index
    #    cleared; a planned treatment centre at Bulongo ~45 km from the border;
    #    and three Ugandan treatment units operating INSIDE DRC.
    #    LEVEL CHECK: 0.0545/week gives P(import by +4) = 0.197 and, at twenty
    #    weeks of observed zero, exp(-20 * 0.0545) = 0.336 - the observed record
    #    is comfortably consistent with this hazard, where the ~0.08/week
    #    implied by the Lancet ensemble's 94 % over 12 weeks would give 0.20.
    "Uganda": 0.0545,

    # 2. CENTRAL AFRICAN REPUBLIC - 0.0245 -> 0.0265, raised 8.2 %, on the
    #    strongest quantitative statement this deliverable has had about
    #    Nord-Ubangi.  THE PUBLISHED MODEL NOW RANKS THE CAR-FACING PROVINCE
    #    FIRST IN THE COUNTRY BY P(R_t>1): Nord-Ubangi 0.914 at province level
    #    and ZS WAPINDA 0.939 AT ZONE LEVEL, THE HIGHEST OF ALL SIXTY-SIX
    #    ZONES - on nine cases, so the estimate is noisy, but it is the third
    #    consecutive week of growth (3 -> 6 -> 9) and the province recorded its
    #    first death.  WHO calls Yakoma "the most recently affected health
    #    zone", added 28 October.  The province still prints "ND" for alerts,
    #    reports ZERO contacts under follow-up, has no Ebola treatment centre,
    #    and never appears in the DRC's own point-of-entry screening table.
    #    THE MITIGANT IS NEW AND IT IS MEASURABLE, which is why the raise is
    #    0.0020 and not 0.0060: THE NORD-UBANGI PROVINCIAL PUBLIC HEALTH
    #    LABORATORY BEGAN REPORTING AT THE END OF OCTOBER (WHO SitRep 24) - the
    #    first testing capacity the province has had - and CAR-side active
    #    screening at the M'Poko Bac landing stage at Bimbo, Bangui was filmed
    #    on 29-30 October.  AGAINST IT: Bangui is ~700 km downriver from Yakoma,
    #    the frontier is over 1,500 km and largely unmonitored, and CAR HAS
    #    STILL MADE NO PUBLIC STATEMENT ABOUT THE CLUSTER - no document in this
    #    window assesses Ubangi-river cross-border risk to CAR at all.
    "Central African Republic": 0.0265,

    # 3. SOUTH SUDAN - 0.0185 -> 0.0192, raised 3.8 %, reversing three runs of
    #    trimming.  THE HAUT-UELE DRIVER TURNED UP: the province took 26 new
    #    confirmed against 24, WHO's 21-day comparison has it at 72 -> 84
    #    (+16.7 %), and WAMBA IS AMONG THE SIX LARGEST ABSOLUTE RISES IN THE
    #    COUNTRY ON THAT BASIS (26 -> 49).  Pawa took 13 this week, Isiro 7,
    #    Wamba 4, Rungu 2.  DUNGU, THE BORDER ZONE, STILL TOOK ZERO and still
    #    stands at one cumulative case, now silent for more than six weeks - but
    #    the security threat against PoC staff on the Bolebole axis (Pawa and
    #    Wamba) persists, and Bas-Uele's zero is a weak statement: the nurses'
    #    strike there deprives its thirteen reference hospitals of 63.5 % of
    #    their staff, it has NO FUNCTIONAL CTE with 51 suspects isolated in
    #    ordinary facilities, its PoE reporting completeness is 45 %, and no
    #    safe burial was performed in the province on 1 November.
    #    SOUTH SUDAN IS THE ONLY NEIGHBOUR WITH A WINDOW-DATED PUBLICATION:
    #    UNICEF South Sudan, 3 November, reports a national simulation exercise
    #    led by the National Public Health Institute and the Ministry of Health
    #    and over 50 metric tonnes of PPE and IPC supplies delivered, with its
    #    Representative saying "additional investment is essential to strengthen
    #    community-based surveillance".  Still third, because the corridor volume
    #    is the largest of any DRC land border and Fanelli et al. place South
    #    Sudan among the largest readiness gaps of the nine.
    "South Sudan": 0.0192,

    # 4. RWANDA - 0.0103, HELD EXACTLY.  Nord-Kivu is the Rwanda-facing province
    #    and it has just become the larger half of the epidemic - but the growth
    #    is in the NORTH (Beni, Mutwanga, Oicha, Mabalako, ~350 km from Goma),
    #    GOMA TOOK ZERO NEW CASES AGAIN and still stands at one cumulative, and
    #    Sud-Kivu has been dormant at three cases since 29 May.  THE ONE NEW
    #    DATUM CUTS BOTH WAYS: WHO reports that NONE OF THE 141 CONTACTS IN
    #    KAYNA WERE SEEN on 1 November - Kayna is a southern Nord-Kivu zone on
    #    the Goma axis with three cumulative cases, so that is an ascertainment
    #    hole between the epicentre and the Rwandan border, but it is a hole in
    #    a zone that has reported almost nothing.  The exposure is corridor
    #    volume - Goma-Gisenyi is one of Africa's busiest land crossings - not
    #    adjacent incidence.  NO RWANDA-SPECIFIC ITEM DATED IN THE WINDOW EXISTS
    #    in English or French, and no Rwandan ministry statement of any kind
    #    appears in it.  Held rather than trimmed because a July 2026 mobility
    #    preprint found the Lancet ensemble MISCLASSIFIED Rwanda as low-risk.
    "Rwanda": 0.0103,

    # 5. REPUBLIC OF THE CONGO - 0.0092 -> 0.0080, CUT 13 %, PARTLY REVERSING
    #    LAST RUN'S 35 % RAISE.  That raise rested entirely on Kisangani growing
    #    26 % in a week; THIS WEEK KISANGANI STALLED - Tshopo 92 -> 96, with
    #    Makiso-Kisangani, Mangobo, Lubunga and Tshopo ZS at EXACTLY ZERO and
    #    only Kabondo +4.  The driver is gone, so the raise goes with it.
    #    THE CUT IS ONLY PARTIAL, for three reasons: WHO's 21-day comparison
    #    still has Tshopo at 20 -> 33 (+65.0 %), the largest proportional
    #    provincial rise in the country; the published model still puts all
    #    three Kisangani city zones above an even chance of R_t>1 (Mangobo
    #    0.766, Kabondo 0.755, Makiso-Kisangani 0.748); and A KISANGANI ZERO IS A
    #    WEAK STATEMENT THIS WEEK - the province's contact follow-up is 49.3 %,
    #    the worst in the country, its laboratory is close to a stock-out of
    #    extraction buffer with two RadiOne modules out of service, and
    #    BAFWASENDE HAS REPORTED NOTHING SINCE 24 OCTOBER, with two confirmed
    #    patients who escaped its treatment centre STILL UNTRACED.
    #    AGAINST A HIGHER VALUE: the Brazzaville-Kinshasa flow is conditional on
    #    KINSHASA being seeded, which has not happened in eight months; Fanelli
    #    et al. place the Republic of the Congo OUTSIDE the continental high-risk
    #    quartile, alone among the DRC's land neighbours; and NO
    #    REPUBLIC-OF-THE-CONGO ITEM DATED IN THE WINDOW EXISTS AT ALL.
    "Republic of the Congo": 0.0080,

    # 6. BURUNDI - 0.0072 -> 0.0075, raised 4.2 % on a DRC-side surveillance gap
    #    rather than on incidence.  WHO SitRep 24 records that THE THREE
    #    BURUNDI-FACING SUD-KIVU POINTS OF ENTRY - KAVIMVIRA, KALUNDU PORT AND
    #    BARAKA - HAVE NO ISOLATION FACILITIES, and Sud-Kivu's PoE reporting
    #    completeness is 56 %.  Kavimvira is the Uvira-Gatumba crossing, the
    #    main land route into Burundi.  The nearest transmission is still
    #    Sud-Kivu's three cumulative cases in Miti-Murhesa, ~100 km from
    #    Gatumba, with nothing new since 29 May, so the pathway remains transit
    #    via Goma or Bukavu rather than adjacency - but an unscreened,
    #    isolation-less crossing raises the chance that a transiting case is not
    #    intercepted.  NO BURUNDI-SPECIFIC ITEM DATED IN THE WINDOW EXISTS in
    #    French or English; the most recent national item of any kind is 1 June
    #    2026.  Fanelli et al. place Burundi among the three largest readiness
    #    gaps in Africa, which is reflected in LOCAL_GIVEN_IMPORT rather than
    #    here.
    "Burundi": 0.0075,

    # 7. TANZANIA - 0.0045, HELD.  Its nearest affected DRC province (Sud-Kivu,
    #    3 cases) is ~700 km from its nearest crossing and the frontier is a
    #    lake.  One of Kenya's overseas contacts is in Tanzania, IHR-notified,
    #    and Travel Advisory No. 18 (17 October) requires an online health
    #    declaration from all arrivals by air, land and sea with 21-day
    #    follow-up for high-risk travellers.  NO TANZANIA-SPECIFIC ITEM DATED IN
    #    THE WINDOW EXISTS.  WHO keeps it in Priority 2.
    "Tanzania": 0.0045,

    # 8. ZAMBIA - 0.0028, HELD.  Five formal DRC crossings are screened
    #    (Kasumbalesa, Kashiba, Mokambo, Jimbe, Chembe) but the nearest affected
    #    province is ~1,000 km away, and Zambia's only 2026 event is two
    #    suspected cases on 30 May, BOTH NEGATIVE.  Fanelli et al. place it in
    #    the high-risk quartile on mobility but pair that with HIGH healthcare
    #    capacity and HIGH emergency preparedness.  NO ZAMBIA-SPECIFIC ITEM
    #    DATED IN THE WINDOW EXISTS.
    "Zambia": 0.0028,

    # 9. ANGOLA - 0.0022, HELD.  ANGOLA IS THE LARGEST INFORMATION VOID OF THE
    #    NINE AND THE VOID IS NOT A WEEK LONG BUT A YEAR: no Ebola item for
    #    Angola dated anywhere in 2026 was found in Portuguese, English or
    #    French, and no Angolan ministry statement appears in this window
    #    either.  Africa CDC's 5 November continental readiness assessment
    #    covers 31 countries and places Angola's assessment in Q3 2026 but
    #    PUBLISHES NO COUNTRY-LEVEL SCORE, so even the readiness read is
    #    unavailable.  The hazard is held rather than cut BECAUSE the absence is
    #    of information, not of risk.
    "Angola": 0.0022,
}

LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones least able to hold it.  The ranking
    # follows Fanelli et al. (medRxiv v2, 4 Sep 2026), the one quantitative
    # readiness assessment covering eight of the nine, which finds the readiness
    # gaps largest in South Sudan, Burundi and CAR and identifies Zambia and
    # Tanzania as combining importation risk with high healthcare capacity AND
    # high emergency preparedness.  (It excludes Uganda entirely, which is why
    # Uganda's value is set from the Ugandan evidence instead.)
    #
    # EVERY VALUE EXCEPT UGANDA'S IS TRIMMED BY A FURTHER 0.01.  The reason is
    # the same as last run's and it has simply aged another two weeks: TWO
    # IMPORTATIONS INTO WELL-RESOURCED SYSTEMS HAVE NOW PRODUCED ZERO COMMUNITY
    # TRANSMISSION BETWEEN THEM.  Kenya has had NO NEW CASE SINCE 19 OCTOBER,
    # with the last 52 contacts' follow-up ending 11 November, and all eight of
    # its secondary cases were already in quarantine at onset.  Nigeria's index
    # was evacuated to Switzerland on 26 October with 62 contacts and no
    # secondary case.  THE TRIM IS HALF LAST WEEK'S 0.02 BECAUSE THE INFORMATION
    # IS HALF AS NEW: it is the same two clusters, observed for longer, not two
    # new ones.  And neither country is a low-capacity neighbour.
    #
    # UGANDA IS HELD AT 0.44 rather than trimmed, for the reason in
    # SPREAD_HAZARD: with four Uganda-facing Ituri zones resurgent and Mutwanga
    # tripling, a first confirmed Ugandan case is at least as likely to be found
    # inside an already-running chain as at a border post - i.e. local
    # transmission would already have happened when the importation is recorded.
    "Central African Republic": 0.66,
    "South Sudan": 0.61,
    "Burundi": 0.59,
    "Republic of the Congo": 0.56,
    "Angola": 0.48,
    "Uganda": 0.44,
    "Rwanda": 0.38,
    "Zambia": 0.36,
    "Tanzania": 0.36,
}
#   ONE STRUCTURAL FACT APPLIES TO ALL NINE: there is still no licensed
#   Bundibugyo vaccine.  Ervebo is rVSV-ZEBOV, a Zaire-ebolavirus vaccine, and
#   SAGE concluded on 19 August 2026 that evidence was insufficient to support
#   programmatic use for BVD.  TWO THINGS MOVED IN THIS WINDOW AND NEITHER
#   CHANGES A NUMBER YET.  (i) WHO announced on 4 November that ChAdOx1 (Oxford
#   / Serum Institute of India) and mRNA-1469 (Moderna) will join the TUMAINI
#   platform ring-vaccination trial (INRB / University of Antwerp), launched
#   23 October in Bunia with four rings in place and 55 people vaccinated by
#   3 November; vaccine trial results are expected in EARLY 2027, i.e. far
#   outside this horizon.  (ii) A medRxiv preprint of 4 November
#   (10.64898/2026.11.03.26367168) reports BDBV-reactive CD4+ responses of 9.8 %
#   after single-dose rVSV-ZEBOV and BDBV-binding antibodies after both
#   licensed Zaire regimens, concluding only that this "support[s] further
#   evaluation"; IT CONTAINS NO EFFICACY OR EFFECTIVENESS ESTIMATE.  NO
#   NEIGHBOUR REPORTED ANY BDBV-RELEVANT VACCINATION IN THE WINDOW.
#
#   DRIVERS THAT COULD NOT BE ASSESSED, stated so the absences are not read as
#   zeros:
#     * NO WHO AFRO WEEKLY BULLETIN ON OUTBREAKS AND OTHER EMERGENCIES was
#       published in the window (the latest is Week 41, 5-11 October), and NO
#       WHO EXTERNAL SITUATION REPORT 25 either, so there is no updated
#       neighbour-readiness table.
#     * NO AFRICA CDC EPIDEMIC INTELLIGENCE WEEKLY REPORT (latest 21 October)
#       and no BVD executive brief numbered 160 or above.
#     * NO UPDATED WHO RAPID RISK ASSESSMENT.  v4 of 20 August remains current
#       and DON625 states the revision "is currently being revised".
#     * IOM AND UNHCR PUBLISHED NOTHING IN THE WINDOW, so THERE ARE NO
#       POINT-OF-ENTRY SCREENING VOLUMES, BORDER-ALERT COUNTS OR
#       MOBILITY-CORRIDOR FINDINGS FOR ANY NEIGHBOUR, and no Mpondwe, Bwera or
#       Kasindi throughput figures of any kind.  That is the series' usual
#       quantitative input on cross-border movement and it is missing for a
#       second consecutive week.
#     * NO OCHA, MSF OR IFRC SITUATION REPORT was published in the window and
#       ReliefWeb's API returned HTTP 410, so the access and funding narrative
#       rests entirely on WHO SitRep 24 and Africa CDC.
#     * EIGHT OF THE NINE NEIGHBOURS PRODUCED NO NATIONAL STATEMENT AT ALL in
#       the window - only South Sudan has a window-dated document, and that is
#       UNICEF's rather than the government's.  Their absence of cases is an
#       absence of any statement either way, not a positive denial.
#     * AFRICA CDC ASSESSED FILOVIRUS PREPAREDNESS IN 31 COUNTRIES (11 Limited
#       below 50 %, 17 Moderate, 3 Adequate) BUT PUBLISHED NO COUNTRY-LEVEL
#       SCORES, so the one readiness instrument updated in the window cannot be
#       mapped onto these nine.
#     * CAR has made no statement about the Nord-Ubangi cluster, and no document
#       in the window assesses Ubangi-river cross-border risk.
#     * The Lancet ensemble's per-country probabilities are paywalled and were
#       read from secondary reporting; Uganda's 94 % is secondary-sourced only.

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
    "cases":  (0.395, 0.245, 0.625),
    "deaths": (0.620, 0.400, 0.870),
}
#   CASES: MEDIAN HELD AT 0.395 FOR A THIRD RUN, both tails widened slightly
#   (0.250 -> 0.245, 0.620 -> 0.625).  The week supplied strong new evidence on
#   BOTH sides and the net is a wider band around an unmoved centre.
#     NEW, AND THE HARDEST NUMBERS THIS DELIVERABLE HAS EVER HAD: Africa CDC's
#     continental press briefing of 5 November quantifies contact-listing
#     completeness directly.  "DRC 2018-2020: 57 contacts listed per confirmed
#     case ... 2026 outbreak: Actual contact list: 21.4 % of the historical
#     benchmark" - 137,565 contacts actually listed against 641,940 the
#     2018-2020 ratio would imply for 10,699 confirmed cases.  Its consequences,
#     in its own words: "> 85 % of new cases are coming from outside the contact
#     list" and "on average, 11 % of confirmed cases are linked to known,
#     monitored contacts".  THAT IS A DIRECT, DATED, QUANTIFIED STATEMENT THAT
#     THE TRANSMISSION CHAIN IS MOSTLY UNOBSERVED, and it replaces the softer
#     CDC MMWR "10.6 contacts per case against a target of 20" that this
#     deliverable has leaned on since August.
#     ALSO AGAINST A HIGHER RATE, all dated in the window: BAFWASENDE HAS
#     REPORTED NOTHING SINCE 24 OCTOBER with two confirmed escapees untraced and
#     a treatment-centre building burnt; the nurses' strike leaves only 188
#     health facilities functional nationally and deprives Bas-Uele's thirteen
#     reference hospitals of 63.5 % of their staff; Bas-Uele has NO FUNCTIONAL
#     CTE with 51 suspects isolated in ordinary facilities; 179 of Nord-Kivu's
#     541 patients (33.1 %) are managed OUTSIDE designated treatment centres;
#     national IPC is failing (of 125 facilities assessed 26 Oct - 1 Nov, SIX
#     scored above 80 %; only 49 of 107 Tshopo facilities have a functional
#     triage circuit); contact follow-up fell to 69.8 % with "approximately one
#     in six contacts still not reached each day" even on WHO's better week; and
#     the genomic reconstruction published 5 November puts the tMRCA at
#     19 February 2026 (95 % HPD 4 January - 21 March), i.e. "the virus may have
#     been circulating in humans for roughly two to three months before the
#     first laboratory confirmation" - a demonstration that this outbreak's
#     surveillance has missed long chains before.
#     FOR a higher rate, and it is why the median is not cut: THE TESTING
#     PLATFORM KEEPS EXPANDING AND THE NET WIDENED THIS WEEK.  WHO reports 26
#     laboratories reporting results against two at onset, "a combined reported
#     testing capacity of over 5000 samples per day", over US$1.5 million of
#     WHO-procured laboratory supplies, and THE NORD-UBANGI PROVINCIAL
#     LABORATORY BEGINNING TO REPORT at the end of October.  Alerts rose 13.6 %
#     week on week on INSP's count (24,532 over 26 Oct - 1 Nov on WHO's,
#     +10.1 %) at 98.7-100 % verification, samples analysed rose 3.5 % on a
#     seven-day-equivalent basis, and positivity FELL 16.2 % -> 13.7 %.  And the
#     independent model's national reporting fraction is 0.523-0.643 at 30 %
#     CrI and 0.384-0.839 at 90 %, with its onset-curve ascertainment at
#     0.368-0.442 (30 %) and 0.27-0.569 (90 %), and a cumulative-infection
#     estimate of 15,508-32,571 (90 %) against 10,741 confirmed, i.e. 1.4-3.0x
#     as many infections - a ratio of 0.33-0.70.
#     SO THE MODEL STILL CARRIES THREE DIFFERENT ASCERTAINMENT NUMBERS, ~0.40,
#     ~0.50 AND ~0.58, DEPENDING ON WHICH QUANTITY IS READ, and the onset-curve
#     one comes from the fit whose own convergence diagnostics are worst
#     (R-hat 2.14, bulk ESS 5).  The published median here, 0.395, sits on the
#     lowest of the three; the hi90 of 0.625 covers all three.
#     WHAT KEEPS THE MEDIAN FAR BELOW 1, structural and unchanged: DRC counts
#     ZERO probable cases nationally and US CDC records its suspected cases and
#     deaths as "temporarily excluded from the count"; Africa CDC's own
#     "30-40 % of cases are detected" (20 August, carried forward in the US CDC
#     CFA scenario assessment of 2 November); WHO's 14 July statement that the
#     true toll is "at least double" (a rate of at most 0.50); the IHR Emergency
#     Committee's 28 August conclusion that true infections could be three to
#     four times reported (a rate of 0.25-0.33, which is where the lo90 sits);
#     and Fujiwara & Nishiura (New Microbes New Infect 2026;72:101811, 7 July),
#     who estimate R0 at 3.26 (95 % CI 3.01-3.52) from suspected-plus-confirmed
#     growth against 8.90 (7.17-10.87) from confirmed-only growth and attribute
#     the whole discrepancy to ascertainment, concluding that "the actual
#     incidence is substantially greater than reported count".
#     NO SEROSURVEY, NO CAPTURE-RECAPTURE AND NO BURIAL-BASED BURDEN ESTIMATE
#     EXISTS FOR THIS OUTBREAK; every number above is model- or process-based.
#     NICD records WHO as noting "significant uncertainty regarding the true
#     extent of transmission" and no agency published an under-ascertainment
#     multiplier in the window.
#
#   DEATHS: 0.650 -> 0.620, TRIMMED FOR A SECOND CONSECUTIVE RUN, with the
#   lower tail widened 0.430 -> 0.400 and the upper trimmed 0.885 -> 0.870.
#     AGAINST a higher rate, all dated in the window:
#       * THE BURIAL PIPELINE SLIPPED WHERE IT MATTERS.  National safe-burial
#         completion fell from 1,150 of 1,274 requests (90.3 %) to 1,060 of
#         1,216 (87.2 %) week on week, with 63 REFUSALS; ON 1 NOVEMBER ONLY 117
#         OF 203 REQUESTS (57.6 %) WERE COMPLETED AND 80 WERE CARRIED FORWARD;
#         weekly completion was lowest in NORD-KIVU AT 79.8 % - the province
#         that is now the larger half of the epidemic - and BAS-UELE COMPLETED
#         TWO OF FIVE AND NONE AT ALL ON 1 NOVEMBER.
#       * THE COMMUNITY SHARE IS STUCK HIGH.  WHO: community deaths 184 -> 155,
#         "so that the proportion of deaths occurring in the community was
#         essentially unchanged at 64.9 % (64.3 % the previous week)", and "on
#         1 November alone, 20 of the 23 confirmed deaths (87.0 %) occurred in
#         the community".  DON625: "of the 512 deaths reported since 21 October,
#         335 occurred in communities and 177 in treatment centres" (65.4 %).
#         Africa CDC, 5 November: "on average 63 % of ... BVD deaths still occur
#         in the community demonstrating gaps in early detection and care
#         seeking behavior".  A death outside care has to be found by corpse
#         swab, and INSP's SE42 line list puts the community share of
#         OCCURRENCE-DATED confirmed deaths at 364 of 400 (91 %) over
#         5-25 October - far above the report-date split.
#       * THE INDEPENDENT MODEL'S COMPOSED DEATH REPORTING IS FAR BELOW 0.620.
#         It carries `death_ascertainment` at 0.874-0.914 (30 % CrI) and
#         `death_confirmation` at 0.377-0.475; if they compose multiplicatively
#         the implied share of true deaths reported as CONFIRMED is 0.33-0.43.
#         THE COMPOSITION CANNOT BE VERIFIED - the methods page does not state
#         it - so this is the reason the median is trimmed and the lower tail
#         widened to 0.400 rather than a reason to move the median to 0.40.
#     FOR a higher rate: safe-burial REQUESTS rose from 151 a day in September
#     to 187 in October while completion rose 85.6 % -> 90.5 % over the same
#     months, i.e. the system is finding and burying more bodies than before;
#     and deaths remain intrinsically more visible than infections.
#   THE DEATHS/CASES REPORTING-RATE RATIO IS NOW 1.570, down from 1.646 and
#   1.671 - a third consecutive narrowing, and a deliberate one.  Section 7.2 of
#   the methods file quantifies the tension it is narrowing: with these medians
#   the implied TRUE case-fatality ratio is (5,323/0.620)/(10,920/0.395) =
#   8,585/27,646 = 0.311, against the published model's 0.49-0.54 at 30 % CrI
#   and an observed reported CFR of 0.487.  THAT GAP IS THE LARGEST DISCLOSED
#   WEAKNESS OF THIS DELIVERABLE and it cannot be closed without abandoning
#   either the ~0.40 case reporting rate (which four independent sources
#   support) or the model's structural CFR.  It is narrowed, not hidden.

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
# days ending 7 November THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED - never-
# reported cases are not in the denominator, so this deliverable is pure delay.
#
# *** THE EXTERNAL ANCHOR DID NOT REFRESH.  No SE43 bulletin exists, so INSP's
#     SE42 statement - "Liste lineaire (saisie recente incomplete) - deces
#     confirmes : 403 vs 597 (-32 %) ... Sitrep (04/10-24/10 vs 13/09-03/10) :
#     727 vs 639 deces confirmes (+14 %)" - remains the ONLY published,
#     dated measurement of the death backfill anywhere in this outbreak.  Its
#     implied completeness ratio, (403/597)/1.14 = 0.592 between a 21-day window
#     observed at its end and the same window observed 21-42 days later, is
#     recomputed against this run's profile by main() below.  IT IS NOW SIXTEEN
#     DAYS STALE and SE42 itself warns that the line-list fall must not be read
#     as a downturn: "les deces des derniers jours peuvent encore etre
#     completes".
#
# *** WHAT MOVED THE PROFILE THIS WEEK, in both metrics' direction of SLOWER.
#     * THE STRIKE IS A DELAY MECHANISM BEFORE IT IS A LOSS MECHANISM.  A
#       facility that is not staffed does not stop producing cases; it produces
#       them later.  Only 188 health facilities are functional nationally, the
#       Kasenyi CTE does not report, five Haut-Uele points of control do not
#       report, and Bas-Uele's PoE reporting completeness is 45 %.
#     * THE FRONT END OF THE CASCADE SLOWED.  WHO: of 3,378 investigated
#       suspects in 26 Oct - 1 Nov, 1,793 (53.1 %) were "isolated and
#       transferred to a treatment centre within 24 hours, compared with 54.9 %
#       in the preceding week".  INSP's own daily transfer ratio on 7 November
#       was 232 of 461 (50.3 %).
#     * THE BURIAL QUEUE IS VISIBLE AND MEASURED: 80 safe-burial requests
#       carried forward from 1 November to the next day out of 203, Nord-Kivu
#       completion 79.8 %, Bas-Uele none at all, 63 refusals in the week.  THAT
#       IS THE MECHANISM THAT MAKES DEATHS SLOWER THAN CASES, and it is worse
#       than last week.
#     * LABORATORY EQUIPMENT IS STILL DEGRADED: one of five RadiOne machines in
#       Isiro and two modules of the Kisangani platform out of service, and WHO
#       records the Kisangani laboratory as "close to a stock-out of extraction
#       buffer".
DELAY = {
    "cases":  {"mean": 7.5, "mean_log_sd": 0.14, "cv": 0.62, "cv_log_sd": 0.10,
               "tail_w": 0.085, "tail_w_sd": 0.03, "tail_mean": 25.0},
    "deaths": {"mean": 9.9, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
               "tail_w": 0.125, "tail_w_sd": 0.04, "tail_mean": 30.0},
}
#   CASES SLOWED 7.4 -> 7.5 DAYS, giving F(7) = 0.514, and the tail weight rises
#   0.075 -> 0.085.  THE MOVE IS DELIBERATELY SMALLER THAN LAST WEEK'S BECAUSE
#   THE MODEL'S CUT-OFF HAS CAUGHT UP.  Last run placed F(7) below the model's
#   30 % band on the argument that its 25 October cut could not see the late-
#   October disruption; the current build is cut 4 NOVEMBER and therefore sees
#   the first four days of the anchor week, so that argument now only covers
#   5-7 November - the three days on which contact follow-up fell from 82.6 % to
#   69.8 %.  The model's share of eventual reports arriving within 7 days is
#   0.542-0.559 at 30 % CrI and 0.516-0.585 at 90 %, UNCHANGED from last week.
#   F(7) = 0.514 sits essentially ON its 90 % lower bound - below its central
#   estimate but inside its range to rounding.  THAT PLACEMENT IS THE WHOLE
#   JUDGMENT, and one further fact supports it: THIS QUANTITY COMES FROM THE
#   MODEL'S OWN WORST-CONVERGED FIT (the DRC onsets fit, R-hat 2.14, bulk
#   ESS 5), so it is treated as a band to be touched rather than a point to be
#   matched.  `mean_log_sd` is widened 0.13 -> 0.14, spanning a mean case delay
#   of 6.0-9.4 days at 90 %, i.e. F(7) roughly 0.42-0.62.
#   A SECOND, INDEPENDENT CHECK STILL SAYS 7.5 DAYS IS IF ANYTHING OPTIMISTIC.
#   The only line-list-grounded delay estimate published for this outbreak is
#   ONSET-TO-SAMPLE: mean 7.4 days (95 % CrI 5.3-13.5), median 4.8 days
#   (3.46-7.84), N = 129, a Gamma fitted with double-interval censoring and
#   right-truncation correction (Akilimali et al., NEJM 2026;395(6):610-612,
#   online 24 June 2026).  ONSET-TO-SAMPLE IS A LOWER BOUND ON ONSET-TO-REPORT,
#   and the same published model puts report-to-laboratory-receipt at a further
#   4.83-5.31 days (30 % CrI).  Taken literally that would put onset-to-report
#   above 10 days and F(7) near 0.35.  It is NOT taken literally, because the
#   model's own fitted 7-day share is calibrated against the published onset
#   curve rather than against a 129-case sample from June.
#   DEATHS SLOWED 9.7 -> 9.9 DAYS, tail weight 0.115 -> 0.125, on the burial
#   queue above.  THE COST OF THAT MOVE IS STATED OPENLY: run against INSP's
#   SE42 statement the profile now gives a completeness ratio of 0.550 where
#   INSP's own figures imply 0.592 - this run is about 7 % SLOWER than the only
#   external measurement, against 6 % slower last week.  The move is held to
#   0.2 days precisely because that anchor has NOT been refreshed and cannot
#   confirm the deterioration the daily burial tables show.
#   RESULTING PROFILES, as main() prints them: cases F(7) 0.514, F(14) 0.866,
#   F(21) 0.950, F(28) 0.971; deaths F(7) 0.385, F(14) 0.724, F(21) 0.873,
#   F(28) 0.931.
#   SIGNALS THAT COULD NOT BE ASSESSED: no line list with onset dates is
#   published, so the delay distribution is never observed directly; NO SE43
#   BULLETIN EXISTS, so the one external validation this deliverable has is
#   sixteen days old; NO FITTED DEATH-TO-REPORT DELAY EXISTS ANYWHERE for this
#   outbreak, so the 2.4-day case-death offset and the tail weight are this
#   run's judgment on the observed burial queue; no current laboratory backlog
#   figure exists in any source (capacity, throughput and stock-outs are
#   published, queue length is not); and the split between REFUSAL (permanent
#   loss, deliverable 4) and DEFERRAL (recoverable delay, here) is made from the
#   burial tables' own wording - 63 refusals against 80 deferrals in the week is
#   the closest this series has come to measuring it.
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
    print("  +1 central path %.1f  (blend %.1f, MU_DRIFT %+.5f = x%.4f)"
          % (PLUS1_CENTRAL, _blend, MU_DRIFT, math.exp(MU_DRIFT)))
    print("  +1 central deaths %.1f  (death blend %.1f, RATIO_0 %.4f on base %.1f)"
          % (RATIO_0 * _base1, _death_blend, RATIO_0, _base1))

    # ---- the geography, computed from the two bracketing SitReps -----------
    print("  PROVINCE new (31 Oct -> 7 Nov): %s"
          % ", ".join("%s %+d/%+d" % (k, v[0], v[1])
                      for k, v in sorted(PROV_NEW.items(), key=lambda kv: -kv[1][0])
                      if v[0] or v[1]))
    top = sorted(ZONE_NEW.items(), key=lambda kv: -kv[1][0])[:8]
    print("  TOP ZONES new cases: %s"
          % ", ".join("%s %+d (%+d deaths)" % (k, v[0], v[1]) for k, v in top))
    print("  Kasindi corridor %d of %d cases = %.1f%% (was 206/503 = 41.0%%)"
          % (CORRIDOR_NEW, WK_CASES, 100 * CORRIDOR_SHARE))
    print("  surveillance: samples %.0f (7d-equiv, was %d), positivity %.1f%% "
          "(was %.1f%%), contact follow-up %.1f%% (was %.1f%%)"
          % (LAB_SAMPLES_WEEK_EQUIV, PREV_LAB_SAMPLES, 100 * LAB_POSITIVITY,
             100 * PREV_LAB_POSITIVITY, FOLLOWUP_MEAN, PREV_FOLLOWUP_MEAN))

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
    # (1) The SE42 line-list cross-check for deaths.  INSP's own statement
    # implies a completeness RATIO of (403/597)/1.14 = 0.592 between a 21-day
    # window observed at its end and the same window observed 21-42 days later.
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
    print("  SE42 CHECK deaths: modelled completeness recent %.3f / older %.3f"
          " = %.3f   against INSP's implied %.3f"
          % (recent, older, recent / older, (403.0 / 597.0) / 1.14))
    cfgc = DELAY["cases"]
    shc = 1.0 / (cfgc["cv"] ** 2)
    scc = cfgc["mean"] / shc

    def Fc(t):
        if t <= 0:
            return 0.0
        return ((1.0 - cfgc["tail_w"]) * M.gamma_cdf(t, shc, scc)
                + cfgc["tail_w"] * (1.0 - math.exp(-t / cfgc["tail_mean"])))

    print("  profiles cases  F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          % (Fc(7), Fc(14), Fc(21), Fc(28)))
    print("  profiles deaths F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          % (F(7), F(14), F(21), F(28)))

    # (2) LATE REPORTING <-> UNDERREPORTING.  The implied share of the cohort's
    # TRUE cases/deaths reported as confirmed by +k is
    #     reporting_rate x (1 - still_unreported_+k),
    # assuming the cohort's ascertainment matches the nowcast.  Printed so the
    # reasoning file can quote it rather than recompute it.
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
          " CFR %.3f (reported CFR %.3f; published model structural 0.49-0.54)"
          % (tc, td, td / tc, ANCHOR["deaths"] / float(ANCHOR["cases"])))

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
