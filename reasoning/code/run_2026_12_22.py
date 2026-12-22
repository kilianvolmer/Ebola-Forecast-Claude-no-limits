#!/usr/bin/env python3
"""BDBV 2026 - DR Congo - forecast run of 2026-12-22.

Anchor: SATURDAY 19 DECEMBER 2026, 13,637 confirmed cases / 6,843 confirmed
deaths (INSP SitRep N-0219, data of 19 December, published 20 December,
uploaded 2026-12-21T13:07:51).

THE RUN IN ONE PARAGRAPH.  The anchor week is 427 confirmed cases and 245
confirmed deaths - CASES DOWN 5.5 %, DEATHS DOWN 7.9 % - and ALL NINE of the
previous run's candidates missed HIGH, by between 2.6 % and 22 %.  THE WEEK
CONTAINS A DOCUMENTED REPORTING SHOCK: a response-pillar strike in Nord-Kivu
over more than three months of unpaid bonuses ran 15-17 December and a
seven-point-of-control strike at Beni, Oicha and Mabalako has run SINCE
14 DECEMBER AND WAS STILL RUNNING AT THE ANCHOR.  The daily case series is a V
- 67, 68, [46, 53, 48], 73, 71 - contact follow-up fell 82.0 % to a 73.5 %
trough and recovered only to 78.9 %, and Nord-Kivu's point-of-control report
completeness fell to 60.9 %.  So this run does NOT read the 427 as a clean
5.5 % decline: it prices a NAMED, BOUNDED CATCH-UP at +1 and deepens the
surveillance drag, and it CUTS both reporting rates because every one of the
four ascertainment indicators moved the wrong way.  THE TWO METRICS HAVE
CONVERGED for the first time since October: the case windows are all negative
and the death windows, which were all positive last run, now straddle zero.
The week grid is unchanged (Sunday-Saturday); every judgment call below is a
NAMED PARAMETER with its dated evidence in the comment directly above it; no
CSV value is typed anywhere.

    python3 reasoning/code/run_2026_12_22.py        # build the five CSVs
    python3 reasoning/code/validate_2026_12_22.py   # re-check every constraint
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
# week-ending Saturday.  Week ending Sat 19 Dec 2026 = Sun 13 Dec - Sat 19 Dec.
# UNCHANGED from the previous run; SitReps N-0213..N-0219 were all published,
# one per data date, no gaps, so no grid question arises this week either.
FORECAST_DATE = "2026-12-22"
ANCHOR_DATE = "2026-12-19"          # end of the week ending Sat 19 Dec
CURRENT_WEEK_ENDING = "2026-12-19"  # the late-reporting cohort week
HORIZON_DATES = ["2026-12-26", "2027-01-02", "2027-01-09", "2027-01-16"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set.  Uganda is IN (its
# own outbreak was declared over by WHO and Africa CDC on 27 AUGUST 2026 - the
# previous runs of this series dated that closure to July, which was the
# Ugandan MoH's own 28 July declaration; the WHO/Africa CDC date is the one
# every current tracker uses and it is corrected here) and the spec's
# imported_case event explicitly covers "countries that have had cases before".
# Kenya is OUT (no DRC land border) although it has confirmed cases, and
# Nigeria is OUT (no land border) although it confirmed a case on 20 October
# and was declared Ebola-free on 7 December.  Tanzania's frontier with DRC runs
# across Lake Tanganyika with no land crossing, but it is a neighbour on the
# spec's definition and is kept.  Ordered by this run's assessed importation
# risk.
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
# reporting date, INSP SitReps N-0212..N-0219, each read from its own PDF with
# `pdftotext -layout`; each report identified by the data date printed INSIDE
# the PDF.  All eight are under https://insp.cd/wp-content/uploads/2026/12/ .
# Upload timestamps are the `date_gmt` of the WordPress media endpoint
# https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc
#
#  date      SitRep  publ.  uploaded (GMT)       cum cases cum deaths  24h  comm+CTE  f/u
#  Sat 12/12 N-0212  13/12  2026-12-13T21:12:04   13,210     6,598      52   14+ 9   82.0%  <-- PREVIOUS ANCHOR
#  Sun 13/12 N-0213  14/12  2026-12-15T09:52:06   13,278     6,635      67   29+ 7   79.0%
#  Mon 14/12 N-0214  15/12  2026-12-16T06:09:41   13,346     6,678      68   26+17   74.4%
#  Tue 15/12 N-0215  16/12  2026-12-17T08:06:01   13,392     6,710      46   19+13   74.4%  <-- STRIKE
#  Wed 16/12 N-0216  17/12  2026-12-18T15:31:51   13,445     6,741      53   20+11   74.4%  <-- STRIKE
#  Thu 17/12 N-0217  18/12  2026-12-18T15:35:23   13,493     6,767      48   14+12   73.5%  <-- STRIKE
#  Fri 18/12 N-0218  19/12  2026-12-20T04:59:29   13,566     6,800      73   22+11   77.8%
#  Sat 19/12 N-0219  20/12  2026-12-21T13:07:51   13,637     6,843      71   28+15   78.9%  <-- ANCHOR
#
# File names (N-0217 carries no _VF suffix and was uploaded twice):
#   SitRep_N212_12-12-2026_VF.pdf   SitRep_N213_13-12-2026_VF.pdf
#   SitRep_N214_14-12-2026_VF.pdf   SitRep_N215_15-12-2026_VF.pdf
#   SitRep_N216_16-12-2026_VF.pdf   SitRep_N217_17-12-2026.pdf
#   SitRep_N218_18-12-2026_VF.pdf   SitRep_N219_19-12-2026_VF.pdf
#
# WHAT PASSES, all asserted in code below:
#   * SIX OF THE SEVEN case transitions equal that report's own stated 24h
#     count exactly - 68 46 53 48 73 71 - and the seventh (13 December) is one
#     higher than its stated 67.
#   * SIX OF THE SEVEN death transitions equal the stated community+CTE split
#     exactly, and the same 13 December day is one higher than its stated 36.
#   * THE ONE-CASE / ONE-DEATH RESIDUAL IS LOCATED EXACTLY AND IT IS A
#     RESTATEMENT, NOT AN ERROR: between N-0212 and N-0213 Nord-Ubangi moved
#     10 cases / 1 death -> 11 / 2 WHILE ITS OWN 24h COLUMNS BOTH READ ZERO,
#     and Tableau 2 puts it in ZS WAPINDA (6/1 -> 7/2).  It was never flagged
#     in prose.  It then held at 11/2 through 19 December.  THIS RUN FORECASTS
#     THE CUMULATIVE CHAIN, so the restatement is INSIDE the anchor week by
#     construction: 427 cases and 245 deaths, not 426 and 244.
#   * The eight-province Tableau 1 sums exactly to the national cumulative on
#     ALL EIGHT DAYS, and every zone column of Tableau 2 sums exactly to its
#     printed province row in both bracketing reports (asserted in GEO below).
#   * The zone NAME SETS at 12 Dec and 19 Dec are identical - 79 rows each -
#     so NO NEW HEALTH ZONE was touched, for a FOURTH consecutive week.
#   * The 493 unallocated Ituri deaths ("A ventiler") are still frozen at
#     0 cases / 493 deaths on every one of the eight days - a FORTY-FOUR-DAY
#     freeze - so they contributed exactly zero to the anchor week.
#   * N-0217 was uploaded twice; the two files are md5-identical
#     (28e01e0f034f1a9635d125c69d6b0a84), i.e. a duplicate upload, not a
#     correction.
# N-0220 (data of Sunday 20 December) HAD NOT BEEN PUBLISHED at this cutoff;
# the media endpoint's newest SitRep is N-0219 and the newest post is its
# landing page (2026-12-21T13:14:10).  Direct probes for N220/N221 filenames
# returned HTTP 404 on both the insp.cd and the sante.gouv.cd paths.
#
# *** AND THE STANDING ITURI/TSHOPO HARMONISATION WARNING DISAPPEARED WITHOUT
# *** BEING RESOLVED, WHICH IS A WORSE STATE THAN IT BEING PRINTED.
# The bullet "Un travail sur l'harmonisation et la conciliation des donnees est
# en cours de realisation entre l'equipe du pilier Gestion des Donnees et les
# provinces de l'Ituri et de Tshopo" appears in the FAITS SAILLANTS of N-0212
# through N-0217 and is ABSENT from N-0218 and N-0219, where its slot is taken
# by a bullet about the arrival of the MoH/partner delegation.  NEITHER REPORT
# STATES THAT THE HARMONISATION MEETING WAS HELD OR THAT DATA WERE VALIDATED.
# Ituri and Tshopo did NOT move retrospectively in the window (Tshopo is pinned
# at 121/38 at every zone for all eight days and every Ituri daily delta is
# exactly its stated 24h count), so the restatement HAS NOT HAPPENED YET.  It
# is treated here as STILL PENDING, and the upper tail is left room for it.
#
# PRINTING DEFECTS FOUND AND NOT USED, recorded so a reader can see they were
# looked for:
#   (a) N-0219's Haut-Uele laboratory paragraph prints "62 echantillons ...
#       55 positifs", which is impossible on its own denominator and
#       contradicts Haut-Uele's ZERO new confirmed cases that day.  NO
#       Haut-Uele laboratory figure is taken from it.
#   (b) The "Tableau 4" caption is missing from N-0214 through N-0219, and
#       N-0217 prints a duplicated "Tableau 2. Repa|Tableau 2. Repartition"
#       caption fragment.  Layout only; no figure is affected.
#   (c) N-0213's own EDS section flags that the provincial decks disagree with
#       themselves on swab/EDS counts ("flux a verifier"), for both Nord-Kivu
#       and Ituri.  The EDS pillar counts are therefore used qualitatively
#       only and are never divided into the laboratory pillar's denominators.
#   (d) N-0216's Bas-Uele EDS prose and table disagree (1 alert vs 0).
#   (e) N-0218's Ituri vaccination prints a RANGE, "6 235-6 239 vaccines".
#   (f) N-0219 relabels Nord-Kivu's third positivity stratum "suivis" rather
#       than "deces"; the 20/59 figure is carried with that caveat attached.
CUM_AT_SAT_05_DEC = {"cases": 12758, "deaths": 6332}  # N-0205
CUM_AT_SAT_12_DEC = {"cases": 13210, "deaths": 6598}  # N-0212  <- previous anchor
CUM_AT_SAT_19_DEC = {"cases": 13637, "deaths": 6843}  # N-0219  <-- THE ANCHOR
CUM_AT_FRI_11_DEC = {"cases": 13158, "deaths": 6575}  # N-0211, Friday-grid check
CUM_AT_FRI_18_DEC = {"cases": 13566, "deaths": 6800}  # N-0218, Friday-grid check

WK_CASES = CUM_AT_SAT_19_DEC["cases"] - CUM_AT_SAT_12_DEC["cases"]      # 427
WK_DEATHS = CUM_AT_SAT_19_DEC["deaths"] - CUM_AT_SAT_12_DEC["deaths"]   # 245
ANCHOR = dict(CUM_AT_SAT_19_DEC)
#  -> ANCHOR 13,637 confirmed cases / 6,843 confirmed deaths at Sat 19 Dec 2026,
#     implied CFR 50.18 %, exactly the 50,2 % INSP printed that day.  DRC
#     reports ZERO probable cases and ZERO probable deaths nationally, so
#     confirmed = total on the published basis and the spec's "confirmed"
#     target is unambiguous.
#     *** CORROBORATED EXACTLY AND INDEPENDENTLY.  The US CDC situation summary
#     page, UPDATED 21 DECEMBER 2026 with counts as of 19 December, gives a
#     five-country total of 13,668 confirmed cases and 6,847 confirmed deaths
#     with a non-DRC block of 31 cases and 4 deaths (Uganda 20/2, Kenya 9/2,
#     Nigeria 1/0, France 1/0).  13,668 - 31 = 13,637 and 6,847 - 4 = 6,843.
#     https://www.cdc.gov/ebola/situation-summary/index.html
#     Two further independent confirmations of interior points of the chain:
#     WHO DON636 (published 18 December, data to 15 December) gives
#     13,392 / 6,710, and the WHO news release of 20 December states "As of
#     18 December, DRC had reported 13,566 confirmed Ebola cases and 6,800
#     deaths" - BOTH EXACTLY ON THIS CHAIN.
#     https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636
#     https://who.int/news/item/20-12-2026-who-chief-concludes-dr-congo-visit-
#     with-urgent-appeal-for-peace-to-stop-ebola

DAILY_CASES_ANCHOR_WEEK = [68, 68, 46, 53, 48, 73, 71]      # Sun 13 - Sat 19 Dec
DAILY_CASES_STATED = [67, 68, 46, 53, 48, 73, 71]           # printed 24h counts
DAILY_DEATHS_COMM = [29, 26, 19, 20, 14, 22, 28]
DAILY_DEATHS_CTE = [7, 17, 13, 11, 12, 11, 15]
WAPINDA_RESTATEMENT = (1, 1)   # Nord-Ubangi ZS Wapinda, 13 Dec, cases/deaths
assert sum(DAILY_CASES_ANCHOR_WEEK) == WK_CASES
assert sum(DAILY_CASES_STATED) + WAPINDA_RESTATEMENT[0] == WK_CASES
assert (sum(DAILY_DEATHS_COMM) + sum(DAILY_DEATHS_CTE)
        + WAPINDA_RESTATEMENT[1]) == WK_DEATHS
COMMUNITY_SHARE = (sum(DAILY_DEATHS_COMM)
                   / float(sum(DAILY_DEATHS_COMM) + sum(DAILY_DEATHS_CTE)))
PREV_DEATHS_COMM_12_DEC, PREV_WK_DEATHS, PREV_WK_CASES = 157, 266, 452
PREV_COMMUNITY_SHARE = PREV_DEATHS_COMM_12_DEC / float(PREV_WK_DEATHS)   # 0.5902
# THE SHARE OF THE WEEK'S NEW CONFIRMED CASES THAT WERE DETECTED POST-MORTEM.
# Community deaths are swab-positive corpses and enter the count as confirmed
# cases on the day they are swabbed, so this ratio is a direct, primary measure
# of how much of the epidemic is being found only at death.  IT ROSE AGAIN.
POSTMORTEM_SHARE_OF_CASES = sum(DAILY_DEATHS_COMM) / float(WK_CASES)   # 0.370
PREV_POSTMORTEM_SHARE = PREV_DEATHS_COMM_12_DEC / float(PREV_WK_CASES)  # 0.3473
# Independent corroboration of the level: the WHO Director-General repeated on
# 20 December, at the end of his DRC mission, that "six in ten deaths occur
# outside treatment centres" - 0.648 on INSP's own daily split this week - and
# WHO's Continental Preparedness and Response Plan of 18 December records that
# "approximately 33 % of cases" were found as community deaths at 9 December,
# against 37.0 % in the anchor week.

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Weeks up to 2026-12-12 are the series this repository collected run by run,
# each Saturday cumulative read from its own SitRep (documented in
# reasoning/2026-11-17_all-forecast-full.md section 1.3 and
# reasoning/2026-12-15_all-forecast-full.md section 1).  The new week is
# computed from N-0212 / N-0219 above.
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
    ("2026-12-12", 452, 266),   # 12,758 -> 13,210   (N-0205 -> N-0212)
    ("2026-12-19", 427, 245),   # 13,210 -> 13,637   (N-0212 -> N-0219) <-- ANCHOR WEEK
]
assert WEEKLY_HISTORY[-1][1] == WK_CASES and WEEKLY_HISTORY[-1][2] == WK_DEATHS
# NO INDEPENDENT INSP WEEKLY CROSS-CHECK IS AVAILABLE, FOR A SECOND RUN.
# The CNC weekly deck ("Repartition hebdomadaire des cas, deces, letalite
# SE<nn> 2026") is STILL at SE47, uploaded 2026-12-07T08:51:59, covering
# 22-28 November.  SE48, SE49 and SE50 DO NOT EXIST at this cutoff - verified
# both against the media endpoint's full series and by direct HEAD probes on
# the expected paths, all of which returned HTTP 404.  The deck is now
# FIFTEEN DAYS without an update on a cadence that had been roughly weekly.
# THE INDEPENDENT WEEKLY CROSS-CHECK THAT DOES EXIST THIS RUN comes from WHO
# instead: WHO AFRO External Situation Report 30 (data to 6 December, posted
# 16 December) publishes week 49 at 474 cases / 302 deaths and week 48 at
# 480 / 250 ON ITS OWN WEEK DEFINITION (Monday-Sunday WHO epi-weeks), which is
# NOT this file's grid, so it corroborates the LEVEL (~450-500 a week) and the
# DIRECTION but cannot be differenced against the series above.
# https://iris.who.int/bitstreams/6ce445c7-f259-4196-b0d8-503bd9677e04/download
SE47_WEEK = {"window": "2026-11-22..2026-11-28", "cases": 497, "deaths": 246}
assert SE47_WEEK["cases"] == WEEKLY_HISTORY[-4][1]
AFRO30_WEEK49 = {"cases": 474, "deaths": 302}   # WHO weeks, NOT this grid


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
#   cases   4wk -0.04285 (se 0.0194)  6wk -0.01153 (se 0.0125)  8wk -0.01374 (se 0.0078)
#   deaths  4wk -0.00491 (se 0.0321)  6wk +0.01139 (se 0.0134)  8wk +0.01016 (se 0.0109)
# *** THE TWO METRICS HAVE CONVERGED, AND THAT IS THE BIGGEST SINGLE CHANGE IN
# *** THIS RUN'S READ OF THE DYNAMICS.  For two consecutive runs EVERY case
# window was negative and EVERY death window was positive; the gap was 3.4
# points a week last run.  It is now 2.8 points, but the structure underneath
# has changed completely: the DEATH four-week window has CROSSED ZERO
# (+3.99 %/wk -> -0.49 %/wk) because the two highest weeks since September
# (276, 266) have rolled out of the short window and been replaced by 245.
# Cases read -2.27 %/wk (was -0.75 %) and deaths +0.55 %/wk (was +2.68 %).
# BOTH METRICS MOVED DOWN; the case movement is larger.
# The sixteen-week slopes, spanning the whole post-peak period, are -1.01 %/wk
# on cases and +0.39 %/wk on deaths.
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_SE = {m: {w: _loglin(s[-w:])[2] for w in (4, 6, 8)}
            for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_16 = {m: _loglin(s)[0] for m, s in (("cases", CASES_SERIES),
                                          ("deaths", DEATHS_SERIES))}

# *** IS THE PICTURE A GRID ARTEFACT?  NO, AND THIS WEEK THE CHECK AGREES.
# The Saturday-Friday series the 2026-11-24 run used, extended by one week with
# 13,566 - 13,158 = 408 cases and 6,800 - 6,575 = 225 deaths (N-0211 -> N-0218),
# falls 490 -> 408 on cases (-16.7 %) and 286 -> 225 on deaths (-21.3 %).  The
# Sunday grid falls 5.5 % and 7.9 %.  BOTH GRIDS NOW AGREE ON THE SIGN AND ON
# THE ORDERING (deaths falling faster than cases on the Friday grid, cases
# falling faster on the Sunday grid), where last week they disagreed sharply on
# magnitude.  THIS RUN FORECASTS THE SUNDAY GRID, because that is what INSP's
# own epi-week convention uses and what is scored.
FRIDAY_GRID_CASES = [577, 591, 501, 375, 453, 472, 501, 461, 538, 465, 437,
                     446, 492, 414, 490, 408]
FRIDAY_GRID_DEATHS = [272, 303, 239, 176, 228, 235, 221, 267, 271, 228, 230,
                      243, 250, 264, 286, 225]
assert (FRIDAY_GRID_CASES[-1]
        == CUM_AT_FRI_18_DEC["cases"] - CUM_AT_FRI_11_DEC["cases"])
assert (FRIDAY_GRID_DEATHS[-1]
        == CUM_AT_FRI_18_DEC["deaths"] - CUM_AT_FRI_11_DEC["deaths"])
FRIDAY_GRID_SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
                      for m, s in (("cases", FRIDAY_GRID_CASES),
                                   ("deaths", FRIDAY_GRID_DEATHS))}

# ---------------------------------------------------------------------------
# 1b. GEOGRAPHY.  NORD-KIVU NOW OUT-ADDS ITURI BY BETTER THAN TWO TO ONE.
# Tableau 2 of N-0212 and N-0219, read from the PDFs.  Both tables were checked
# column-by-column against their own printed province rows and the province rows
# against the national total on ALL EIGHT DAYS, so the zone deltas below are
# arithmetic on verified data.  Every zone NOT listed here was identical in the
# two reports; the zone NAME SETS at 12 Dec and 19 Dec are identical (79 rows),
# i.e. no zone was added or removed.
#   (cumulative cases 12 Dec -> 19 Dec, cumulative deaths 12 Dec -> 19 Dec)
ZONE_MOVED = {
    # ----- Ituri: +133 cases / +81 deaths
    "Bunia":      ((2271, 2302), (842, 856)),
    "Mandima":    ((791, 814), (393, 403)),
    "Rwampara":   ((1330, 1352), (517, 535)),
    "Mangala":    ((497, 512), (195, 206)),
    "Mambasa":    ((216, 230), (127, 136)),
    "Nizi":       ((942, 952), (357, 365)),
    "Mongbwalu":  ((766, 772), (385, 389)),
    "Kilo":       ((44, 47), (16, 18)),
    "Lita":       ((390, 393), (193, 195)),
    "Lolwa":      ((49, 51), (12, 12)),
    "Ariwara":    ((11, 12), (2, 3)),
    "Bambu":      ((222, 223), (51, 52)),
    "Fataki":     ((99, 100), (32, 33)),
    "Komanda":    ((199, 200), (125, 125)),
    # ----- Nord-Kivu: +287 cases / +161 deaths
    "Beni":       ((1347, 1460), (880, 955)),
    "Mutwanga":   ((217, 262), (92, 118)),
    "Oicha":      ((233, 263), (102, 120)),
    "Katwa":      ((772, 798), (507, 524)),
    "Kalunguta":  ((153, 172), (80, 83)),
    "Mabalako":   ((188, 202), (69, 75)),
    "Musienene":  ((218, 231), (110, 117)),
    "Butembo":    ((382, 393), (237, 243)),
    "Kyondo":     ((77, 83), (31, 32)),
    "Vuhovi":     ((78, 84), (28, 29)),
    "Masereka":   ((79, 83), (25, 25)),
    "Lubero":     ((58, 58), (25, 26)),       # a death with no case
    # ----- Haut-Uele: +6 cases / +2 deaths
    "Watsa":      ((31, 35), (7, 8)),
    "Wamba":      ((210, 211), (73, 74)),
    "Pawa":       ((163, 164), (77, 77)),
    # ----- Nord-Ubangi: the 13 December RESTATEMENT, not a new case
    "Wapinda":    ((6, 7), (1, 2)),
}
ZONE_NEW = {z: (c[1] - c[0], d[1] - d[0]) for z, (c, d) in ZONE_MOVED.items()}
ZONE_PROVINCE = {
    **{z: "Ituri" for z in ("Bunia", "Mandima", "Rwampara", "Mangala",
                            "Mambasa", "Nizi", "Mongbwalu", "Kilo", "Lita",
                            "Lolwa", "Ariwara", "Bambu", "Fataki", "Komanda")},
    **{z: "Nord-Kivu" for z in ("Beni", "Mutwanga", "Oicha", "Katwa",
                                "Kalunguta", "Mabalako", "Musienene",
                                "Butembo", "Kyondo", "Vuhovi", "Masereka",
                                "Lubero")},
    **{z: "Haut-Uele" for z in ("Watsa", "Wamba", "Pawa")},
    "Wapinda": "Nord-Ubangi",
}
PROV_NEW = {}
for _z, _v in ZONE_NEW.items():
    _p = ZONE_PROVINCE[_z]
    _a, _b = PROV_NEW.get(_p, (0, 0))
    PROV_NEW[_p] = (_a + _v[0], _b + _v[1])
for _p in ("Tshopo", "Sud-Kivu", "Bas-Uele", "Sud-Ubangi"):
    PROV_NEW[_p] = (0, 0)     # identical in N-0212 and N-0219, all eight days
# THE PROVINCE TABLE, cumulative at the anchor (N-0219 Tableau 1), carried so
# the national identity is asserted rather than asserted-by-assertion:
PROVINCE_CUM_19_DEC = {"Ituri": (8723, 4170), "Nord-Kivu": (4150, 2373),
                       "Haut-Uele": (614, 254), "Tshopo": (121, 38),
                       "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
                       "Sud-Ubangi": (2, 1), "Nord-Ubangi": (11, 2)}
PROVINCE_CUM_12_DEC = {"Ituri": (8590, 4089), "Nord-Kivu": (3863, 2212),
                       "Haut-Uele": (608, 252), "Tshopo": (121, 38),
                       "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
                       "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
assert sum(v[0] for v in PROVINCE_CUM_19_DEC.values()) == ANCHOR["cases"]
assert sum(v[1] for v in PROVINCE_CUM_19_DEC.values()) == ANCHOR["deaths"]
assert sum(v[0] for v in PROVINCE_CUM_12_DEC.values()) == CUM_AT_SAT_12_DEC["cases"]
assert sum(v[1] for v in PROVINCE_CUM_12_DEC.values()) == CUM_AT_SAT_12_DEC["deaths"]
for _p in PROVINCE_CUM_19_DEC:
    _d = (PROVINCE_CUM_19_DEC[_p][0] - PROVINCE_CUM_12_DEC[_p][0],
          PROVINCE_CUM_19_DEC[_p][1] - PROVINCE_CUM_12_DEC[_p][1])
    assert _d == PROV_NEW[_p], (_p, _d, PROV_NEW[_p])
assert sum(v[0] for v in PROV_NEW.values()) == WK_CASES
assert sum(v[1] for v in PROV_NEW.values()) == WK_DEATHS
#  -> Nord-Kivu 287/427 = 67.2 % of cases and 161/245 = 65.7 % of deaths, UP
#     from 59.7 % / 63.9 % last week.  Ituri 133/81, down from 170/95.
#     ITURI'S SHARE OF CUMULATIVE CASES FELL 65.0 % -> 64.0 % IN ONE WEEK.
#     Nord-Kivu's cumulative case-fatality is 57.2 % against Ituri's 47.8 %, so
#     the continuing transfer of the centre of mass keeps pushing reported
#     deaths per reported case up mechanically - which is why the death trend
#     windows have not fallen as far as the case ones.

BENI_NEW = ZONE_NEW["Beni"]                                   # (113, 75)
#  BENI ALONE: 26.5 % of the national week's cases and 30.6 % of its deaths, a
#  one-week reported death-to-case ratio of 0.66 and a CUMULATIVE case-fatality
#  of 65.4 % (955/1460).  The IRC called Beni "the new epicentre" on
#  16 December.  This is the largest single-zone load in the outbreak for the
#  THIRD consecutive week.
MUTWANGA_NEW = ZONE_NEW["Mutwanga"]                           # (45, 26)
#  *** AND MUTWANGA IS THE SINGLE MOST IMPORTANT ZONE IN THIS RUN'S SPILLOVER
#  DELIVERABLE.  It sits on the Mpondwe/Kasindi crossing - the main DRC-Uganda
#  road - and it took 45 cases against 25 last week, +80 %, with 26 deaths on
#  45 cases.  N-0219 singles it out: Mutwanga supplied 9 of the day's 28
#  community deaths (32.1 %).

# THE KASINDI / BENI-BUTEMBO CORRIDOR - the twelve Nord-Kivu zones on or feeding
# the road to the Uganda border.  FOR A SECOND WEEK THEY TOOK **ALL** OF
# NORD-KIVU'S GROWTH: every other Nord-Kivu zone (Biena, Goma, Kayna, Kibirizi,
# Alimbongo, Manguredjipa) was unchanged on both cases and deaths.
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Katwa", "Musienene", "Vuhovi", "Masereka",
                  "Kyondo", "Lubero"]
CORRIDOR_NEW = sum(ZONE_NEW[z][0] for z in CORRIDOR_ZONES)      # 287
assert CORRIDOR_NEW == PROV_NEW["Nord-Kivu"][0]
CORRIDOR_SHARE = CORRIDOR_NEW / float(WK_CASES)                 # 0.672
CORRIDOR_PER_DAY = CORRIDOR_NEW / 7.0                           # 41.0
PREV_CORRIDOR_PER_DAY = 270 / 7.0                               # 38.6
#  -> +6.3 % on the corridor against -5.5 % nationally.  THE BORDER-FACING PART
#     OF THE EPIDEMIC GREW WHILE THE NATIONAL TOTAL FELL, for the second
#     consecutive week, and its share of the national week went 59.7 % -> 67.2 %.

# Border-facing counts for the spillover deliverable, all computed from the
# same zone deltas so the two deliverables cannot disagree.
UGANDA_FACING_ITURI = ["Aru", "Ariwara", "Aungba", "Logo", "Mahagi", "Tchomia"]
UGANDA_FACING_NEW = sum(ZONE_NEW.get(z, (0, 0))[0] for z in UGANDA_FACING_ITURI)  # 1
CAR_FACING_NEW = sum(PROV_NEW[p][0] for p in ("Nord-Ubangi", "Bas-Uele",
                                              "Sud-Ubangi"))                     # 1 (restatement)
SOUTH_SUDAN_FACING_NEW = PROV_NEW["Haut-Uele"][0]                                # 6
CONGO_FACING_NEW = PROV_NEW["Tshopo"][0]                                         # 0
RWANDA_FACING_NEW = sum(ZONE_NEW.get(z, (0, 0))[0]
                        for z in ("Kibirizi", "Goma", "Kayna", "Alimbongo"))     # 0
BURUNDI_FACING_NEW = PROV_NEW["Sud-Kivu"][0]                                     # 0
# THE BUTEMBO-LUBERO-KANYABAYONGA AXIS, which is the road toward Rutshuru and
# thence Rwanda, and the one thing that argues for Rwanda at all:
RWANDA_AXIS_NEW = sum(ZONE_NEW[z][0] for z in ("Katwa", "Musienene", "Masereka",
                                               "Kyondo", "Butembo", "Lubero"))   # 60
PREV_RWANDA_AXIS_NEW = 70                                                        # w/e 12 Dec

ZONES_AFFECTED = (69, 178)      # 38.8 %, UNCHANGED on all eight days - every
#   one of N-0213..N-0219 prints "Aucune nouvelle zone de sante touchee", and
#   the health-area count held at 249/3,104 (8.0 %) all week.  THIS IS THE
#   FOURTH CONSECUTIVE WEEK WITH NO GEOGRAPHIC EXTENSION.
# *** THE 42-DAY COUNT CANNOT BE REFRESHED THIS RUN, AND THAT IS A LOSS.
# N-0212..N-0216 print, verbatim and identically, "19 zones de sante ont
# atteint au moins 42 jours sans nouveau cas confirme, tandis que 5 autres
# totalisent entre 22 et 42 jours" - a frozen boilerplate, not a refreshed
# count.  N-0217, N-0218 AND N-0219 DROP THE SENTENCE ENTIRELY and replace it
# with a province-level countdown.  So 19 is the last published figure, at
# 16 December, and carrying it forward would be an assumption.  It is carried
# as a LAST-KNOWN value and labelled as such, never asserted for the anchor.
ZONES_42_DAYS_LAST_PUBLISHED = (19, "2026-12-16")
# WHAT THE PROVINCE COUNTDOWN DOES SAY, and it is new and checkable:
#   Sud-Ubangi    last case 22/09/2026 - 88 days at the anchor
#   Bas-Uele      last case 09/10/2026 - 71 days at the anchor
#   Nord-Ubangi   DAY 38 OF 42 at the anchor; it clears on or about 23 DECEMBER,
#                 INSIDE THE +1 WINDOW.
NORD_UBANGI_DAYS_AT_ANCHOR = 38

# ---------------------------------------------------------------------------
# 1c. THE SURVEILLANCE PIPELINE.  *** EVERY ONE OF THE FOUR ASCERTAINMENT
# *** INDICATORS THIS FILE TRACKS MOVED THE WRONG WAY THIS WEEK.  Last run all
# four moved the right way and the reporting rates were raised for the first
# time in the series.  They are cut back in section 6.
# Nord-Kivu is now 67 % of the epidemic and prints a clean analysed-sample
# count and a NEW-SAMPLE positivity every day.  The national laboratory line is
# still absent (it was dropped from N-0206 onward and has not returned).
NK_SAMPLES_RECEIVED = [306, 260, 274, 384, 275, 462, 311]   # Sun 13 - Sat 19 Dec
NK_SAMPLES_ANALYSED = [300, 229, 273, 376, 277, 435, 292]
NK_NEW_POSITIVITY = [0.07, 0.19, 0.11, 0.08, 0.19, 0.18, 0.14]
ITURI_SAMPLES_RECEIVED = [199, 245, 203, 228, 244, 266, 231]
ITURI_NEW_POSITIVITY = [0.063, 0.172, None, 0.112, 0.103, 0.115, 0.168]
NK_ITURI_SAMPLES = sum(NK_SAMPLES_ANALYSED) + sum(ITURI_SAMPLES_RECEIVED)  # 3,755
NK_POSITIVITY_MEAN = sum(NK_NEW_POSITIVITY) / 7.0                          # 0.1371
PREV_NK_POSITIVITY_END = 0.067      # Sat 12 Dec, the previous anchor day
#   *** NORD-KIVU'S NEW-SAMPLE POSITIVITY WENT 6.7 % (12 Dec) -> 14.0 % (19 Dec)
#   WITH A WEEK MEAN OF 13.7 %.  Last run's single clearest surveillance signal
#   was the collapse of this number from 19.4 % to 6.7 % on a rising sample
#   count, and it was the main evidence for raising the case reporting rate.
#   IT HAS REVERSED INSIDE ONE WEEK, on a sample count that rose further
#   (2,182 analysed against 1,792).  A net that is FALLING BEHIND its epidemic
#   looks exactly like this.
#   ITURI'S DEATH-SAMPLE POSITIVITY ALSO REVERSED: 1 positive in 69 bodies on
#   12 December (1.4 %) became 9 in 61 (14.8 %) on 19 December, having run
#   7.2-18.2 % through the week.  Nord-Kivu's death-sample stratum ran
#   16-34 % and ENDED AT ITS WEEK HIGH, 20/59.
#   THE COUNTER-READING IS CARRIED RATHER THAN NETTED: a RISING positivity on
#   a rising sample count is also what you see if a strike removed the
#   low-yield routine sampling and left only the high-yield symptomatic
#   referrals.  That reading is consistent with the strike (below) and it is
#   why section 6 cuts the reporting rates by 0.010-0.015 rather than 0.040.
FOLLOWUP_DAILY = [79.0, 74.4, 74.4, 74.4, 73.5, 77.8, 78.9]   # % contacts seen
FOLLOWUP_MEAN = sum(FOLLOWUP_DAILY) / 7.0                     # 76.06 %
PREV_FOLLOWUP_MEAN = (75.0 + 81.2 + 81.6 + 83.8 + 80.0 + 82.8 + 82.0) / 7.0   # 80.91
#   DOWN 4.85 POINTS, the largest one-week fall this file has recorded, with a
#   73.5 % TROUGH on 17 December against a 95 % target.  WHO DON636 of
#   18 December reports the same number from its own pipeline - 74.4 %
#   (23,713/31,873) on 15 December, with Nord-Kivu lowest at 66.0 % "amid a
#   strike by response workers".
#   *** TWO DENOMINATOR CAVEATS, BOTH NAMED, BOTH ARGUING THE TRUE FALL IS
#   SMALLER THAN 4.85 POINTS: N-0218 says Ituri's figure covers only 12 health
#   zones, "sans Bunia ni Rwampara", and N-0219 says 14 zones, "desormais avec
#   Rwampara (92,1 %) mais toujours sans Bunia".  Ituri's two largest zones are
#   partly or wholly missing from the denominator on several days.  And
#   Tshopo's 590 -> 330 fall on 19 December is explained in the report itself -
#   "264 contacts etant sortis du suivi au terme des 21 jours" - i.e. a
#   completion, not a failure.
ALERTS_VERIFIED = [4298, 4724, 5793, 4531, 5533, 5361, 5172]
ALERTS_VALIDATED_SUSPECT = [435, 473, 556, 492, 459, 542, 447]
#   ~5,060 alerts verified a day - UP 5.7 % on last week's ~4,800 - of which
#   8.3-10.9 % become suspected cases.  THE ALERT PIPELINE DID NOT STOP, AND
#   THAT IS THE SINGLE STRONGEST ARGUMENT AGAINST READING THE WHOLE WEEK AS A
#   REPORTING FAILURE.  What fell was contact FOLLOW-UP and point-of-control
#   completeness, not alert VERIFICATION.
HEALTH_WORKERS_AFFECTED = 297   # PPL, N-0219: Ituri 180, Haut-Uele 57,
#   N-Kivu 47, Tshopo 12, Bas-Uele 1.  Was 272 on 15 December; the whole +25
#   is Haut-Uele 32 -> 57 in one report, which is a recount, not 25 infections
#   in a day, and it is read as such.

# *** THE STRIKE.  THIS IS THE DEFINING FACT OF THE ANCHOR WEEK AND IT IS
# *** PRICED, NOT NARRATED.
# TWO SEPARATE STOPPAGES, both over unpaid bonuses, both documented in INSP's
# own reports:
#   (1) A RESPONSE-PILLAR STRIKE IN NORD-KIVU, cited in N-0215, N-0216 and
#       N-0217 (data 15-17 December) and LIFTED on the evening of 17 December -
#       N-0218 states "La greve des prestataires de la riposte a ete levee dans
#       la soiree du 17 decembre".
#   (2) A SEVEN-POINT-OF-CONTROL STRIKE AT BENI, OICHA AND MABALAKO, "depuis le
#       14 decembre en raison d'arrieres de primes de plus de 3 mois", recorded
#       in N-0219 - i.e. STILL RUNNING AT THE ANCHOR.  Nord-Kivu's
#       point-of-entry/control report completeness fell to 60.9 % (14/23).
# WHAT IT DID TO THE DAILY SERIES, which is the measurement:
STRIKE_IDX = (2, 3, 4)          # Tue 15, Wed 16, Thu 17 December
PRE_STRIKE_MEAN = sum(DAILY_CASES_ANCHOR_WEEK[:2]) / 2.0        # 68.0
STRIKE_MEAN = sum(DAILY_CASES_ANCHOR_WEEK[i] for i in STRIKE_IDX) / 3.0   # 49.0
POST_STRIKE_MEAN = sum(DAILY_CASES_ANCHOR_WEEK[5:]) / 2.0       # 72.0
#   67/68 | 46 53 48 | 73 71.  A V, with the trough exactly on the three strike
#   days and the recovery exactly when the strike lifted.  Beni health zone's
#   own contact follow-up traces the same shape: 32 % on 17 December
#   (2,059/6,465), 43 % on 18 December, 55 % on 19 December - still less than
#   two-thirds of the national rate, with 1,341 contacts lost to follow-up for
#   more than 72 hours (down from 2,293 on 17 December).  Excluding Beni,
#   Nord-Kivu reached 86.3 % on 19 December.
#   TWO INDEPENDENT ESTIMATES OF THE SIZE OF THE DEFICIT, BOTH COMPUTED HERE:
#     (a) DAY-SHAPE.  Against a counterfactual of the pre-strike level, the
#         three strike days are short by 3 x (68.0 - 49.0) = 57 cases, of which
#         the two post-strike days have already returned 2 x (72.0 - 68.0) = 8.
#         Net outstanding ~49 cases, about 11 % of the week.
#     (b) FOLLOW-UP ELASTICITY.  Contact follow-up fell 80.91 % -> 76.06 %, a
#         6.0 % relative fall.  At an elasticity of 0.5 of case detection to
#         follow-up completeness - the midpoint of the range implied by the
#         8-16 % of confirmed cases that arise among followed contacts (WHO
#         RRA v5) - that is a 3.0 % suppression, about 13 cases.
STRIKE_DEFICIT_DAYSHAPE = (3 * (PRE_STRIKE_MEAN - STRIKE_MEAN)
                           - 2 * (POST_STRIKE_MEAN - PRE_STRIKE_MEAN))
STRIKE_DEFICIT_ELASTICITY = WK_CASES * 0.5 * (1.0 - FOLLOWUP_MEAN
                                              / PREV_FOLLOWUP_MEAN)
#   THE TWO DISAGREE BY A FACTOR OF FOUR (49 against 13) AND THAT DISAGREEMENT
#   IS THE REASON STRIKE_CATCHUP IN SECTION 3 IS SET AT THE LOW END.

# THE SUNDAY EFFECT - RE-MEASURED A FOURTH TIME, AND IT STILL ISN'T THERE.
SUNDAY_EFFECT = []
for _sun, _rest in ((65, 72.0), (48, 65.3), (82, 433 / 6.0),
                    (DAILY_CASES_ANCHOR_WEEK[0],
                     sum(DAILY_CASES_ANCHOR_WEEK[1:]) / 6.0)):
    SUNDAY_EFFECT.append(_sun / _rest)
#   w/e 28 Nov 0.903   w/e 5 Dec 0.735   w/e 12 Dec 1.137   w/e 19 Dec 1.137
#   (the w/e 12 Dec figure is recomputed here on the same rest-of-week basis as
#   the others, where the previous run used a slightly different denominator
#   and printed 1.330; the correction is noted rather than hidden.)
#   MEAN ~0.98 ON FOUR OBSERVATIONS - i.e. STILL NO MEASURABLE SUNDAY EFFECT.
#   HOLIDAY_SHADE therefore stays small and keeps its wide spread (section 3).

# ===========================================================================
# 2. HOW THE PREVIOUS FORECASTS SCORED - EVERY ONE OF THEM MISSED HIGH
# ===========================================================================
# Four published forecasts become scoreable at this cutoff, at four different
# horizons.  THREE OF THE FOUR MISSED HIGH ON CASES AND THE FOURTH IS A
# FRIDAY-GRID +4 THAT LANDED ALMOST EXACTLY.
#
# (a) THE 2026-12-15 RUN, anchor Sat 12 Dec, +1 week ending Sat 19 Dec:
#       cases   median 452, OBSERVED 427.  ratio 0.945.
#       deaths  median 262, OBSERVED 245.  ratio 0.935.
#       +1 cumulative case median 13,662 against an observed 13,637 - TWENTY-
#       FIVE CASES IN 13,637 (0.18 %).  +1 cumulative death median 6,860
#       against 6,843 - SEVENTEEN IN 6,843 (0.25 %).  The cumulative level is
#       right to a fifth of a per cent even where the weekly increment is 6 %
#       high, which is the usual pattern and is worth stating plainly.
# (b) THE 2026-12-08 RUN, anchor Sat 5 Dec, +2 week ending Sat 19 Dec:
#       cases   median 454, OBSERVED 427.  ratio 0.941.
#       deaths  median 265, OBSERVED 245.  ratio 0.925.
# (c) THE 2026-12-01 RUN, anchor Sat 28 Nov, +3 week ending Sat 19 Dec:
#       cases   median 462, OBSERVED 427.  ratio 0.924.
#       deaths  median 231, OBSERVED 245.  ratio 1.061 - LOW, the only one.
# (d) THE 2026-11-24 RUN, anchor Fri 20 Nov, Saturday-Friday grid, +4 week
#     ending Fri 18 Dec:
#       cases   median 414, OBSERVED 13,566 - 13,158 = 408.  ratio 0.986.
#       deaths  median 222, OBSERVED  6,800 -  6,575 = 225.  ratio 1.014.
#     *** THE BEST +4 THIS SERIES HAS PRODUCED ON BOTH METRICS AT ONCE: six
#     cases in 408 and three deaths in 225, at twenty-eight days.  It is the
#     same run whose +3 was the worst of the previous cutoff - a grid effect in
#     both directions, and it is the reason this file does not re-weight on a
#     single scored window.
#   The four scored windows overlap heavily, so they are NOT four independent
#   observations; each scores a different published forecast and the dependence
#   is disclosed wherever the calibration is used.
PREV_SCORED = {
    "2026-12-15 +1 (w/e 2026-12-19)": {"cases": (452, 427), "deaths": (262, 245)},
    "2026-12-08 +2 (w/e 2026-12-19)": {"cases": (454, 427), "deaths": (265, 245)},
    "2026-12-01 +3 (w/e 2026-12-19)": {"cases": (462, 427), "deaths": (231, 245)},
    "2026-11-24 +4 (w/e 2026-12-18)": {"cases": (414, 408), "deaths": (222, 225)},
}
# CALIBRATION, +1 cases, realised / forecast, now TWENTY-ONE pairs:
CALIB_RATIOS = [0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842,
                1.463, 1.052, 1.128, 1.084, 0.998, 0.913, 0.985, 0.972, 1.123,
                0.913, 1.000, 0.945]
#   geometric mean 0.9847, log-sd 0.1689, against the model's implied +1 log-sd
#   of sqrt(1/NB_SIZE_CASES + SIGMA_LEVEL^2 + TAU_DRIFT^2).  At last run's
#   TAU_DRIFT of 0.150 that implied value is 0.2039 - THE MODEL IS 21 % WIDER
#   THAN THE EMPIRICAL SPREAD, essentially where it was last week (22 %) after
#   a cut.  TAU_DRIFT takes a HALF STEP this run, to 0.145, for the reasons at
#   that parameter.
#
# CALIBRATION, +1 DEATHS, realised / forecast - FIVE pairs now:
CALIB_RATIOS_DEATHS = [1.000, 1.068, 1.140, 1.015, 0.935]
#   The derived RATIO_0 correction of two runs ago took a 14 % systematic miss
#   to 1.5 %; the fifth pair is 0.935, i.e. the FIRST HIGH MISS on deaths in
#   this record.  The series now straddles one (geometric mean 1.030) rather
#   than sitting above it, which is what a corrected parameter looks like.
#   The same derivation is run again this week, unchanged in method.
#
# *** THE EXTERNAL MODELS ARE SCOREABLE TOO, AND BOTH MISSED HIGH AGAIN.
#   epiforecasts' `results-3628` build (data cut 12 December, published
#   15 December) forecast ~565 confirmed cases (90 % CrI 407-771) and ~265
#   confirmed deaths (90 % 205-332) for the week ending 19 December.  OBSERVED
#   427 and 245.  Ratio 0.756 on cases - 32 % HIGH, ITS THIRD CONSECUTIVE
#   OVERSHOOT AND THE WORST OF THE THREE - and 0.925 on deaths.  427 sits just
#   INSIDE its 90 % lower bound of 407.
#   The hub's 2026-12-12-round ensemble gave 510 by onset for the week ending
#   19 December, which last run converted to 496.8 on a report basis against an
#   observed 427: 16.3 % high, after 12.5 % high the week before.
EPIFORECASTS_SCORED = {"cases": (565.0, 427), "deaths": (265.0, 245)}
HUB_SCORED = {"cases": (496.8, 427)}
#
# *** AND THE FACT THAT MATTERS MOST: ALL NINE OF THE PREVIOUS RUN'S
# *** CANDIDATES MISSED HIGH, by between 2.6 % and 22.0 %.
LAST_RUN_CANDIDATE_SCORES = {        # candidate value -> observed / candidate
    "trend8": (438.4, 427 / 438.4), "trend4": (449.5, 427 / 449.5),
    "flat": (452.0, 427 / 452.0), "trend6": (456.5, 427 / 456.5),
    "level4": (458.5, 427 / 458.5), "level3": (463.0, 427 / 463.0),
    "continuation": (464.3, 427 / 464.3), "hub": (496.8, 427 / 496.8),
    "published": (547.8, 427 / 547.8),
}
#   When every candidate in a nine-member blend misses the same way, there are
#   only two explanations: the level genuinely stepped down, or something
#   suppressed the reported count.  THIS RUN SAYS IT WAS BOTH, and section 3
#   splits the difference explicitly rather than choosing.

# ---------------------------------------------------------------------------
# 2b. THE OPERATIONAL PICTURE.  WORSE ON EVERY AXIS THIS FILE MEASURES, AND
# BETTER ON TWO IT DOES NOT - FUNDING AND VACCINATION.
# WHAT IS NEW AND NEGATIVE, all dated, all inside or just before the window:
#   * THE STRIKES (section 1c).  A response-pillar stoppage in Nord-Kivu on
#     15-17 December, lifted the evening of 17 December, and a SEVEN-POINT-OF-
#     CONTROL strike at Beni, Oicha and Mabalako running SINCE 14 DECEMBER AND
#     STILL RUNNING AT THE ANCHOR, over more than three months of unpaid
#     bonuses.  Nord-Kivu point-of-control report completeness 60.9 % (14/23).
#   * ATTACKS ON HEALTH CARE ACCELERATED SHARPLY: 119 verified at 9 December,
#     125 at 17 December (WHO DON636), 138 at 20 December (WHO news release) -
#     NINETEEN IN ELEVEN DAYS, against 119 in the preceding seven months.
#     Seven health workers killed, 42 injured.
#     https://who.int/news/item/20-12-2026-who-chief-concludes-dr-congo-visit-
#     with-urgent-appeal-for-peace-to-stop-ebola
#   * THE CANTINE-ALOYA ATTACKS KILLED 94 PEOPLE AND DISPLACED 34,000,
#     INCLUDING FIVE CONFIRMED PATIENTS AND MORE THAN 1,000 HIGH-RISK CONTACTS
#     WHO WERE NOT RELOCATED (WHO AFRO External Situation Report 30, data to
#     6 December).  A further 74,000 were displaced in Nord-Kivu and 40,000 in
#     Ituri; WHO evacuated or repositioned 31 staff cut off from SEVEN Ituri
#     health zones; the control points Avakubi, Iga-Barriere and Butuhe are
#     closed or intermittently closed.
#   * IN HAUT-UELE'S RUNGU ZONE ONLY 32 OF 131 CONTACTS (24.4 %) WERE SEEN ON
#     19 DECEMBER, 97 HAVING FLED ARMED EXACTIONS; Boma Mangbetu transmitted no
#     follow-up data at all.
#   * TSHOPO'S SAFE-BURIAL PILLAR TOOK **ZERO** SWABS ON 19 DECEMBER from 54
#     alerts (62 with carry-over) "en raison de l'inaccessibilite des corps et
#     du refus des familles", with 14 failures and 48 deferrals.  Nord-Kivu
#     carried 101 deferred burials at the end of the same day; Ituri completed
#     57 of 73 with 9 swab failures.
#   * MSF, 19 December: accusations against health workers at Wamba are
#     impeding the response.
#     https://actualite.cd/2026/12/19/ebola-en-rdc-wamba-les-accusations-contre-
#     les-soignants-compliquent-la-riposte-sanitaire
#   * ONLY 49.1 % OF INVESTIGATED SUSPECTED CASES WERE ISOLATED AND TRANSFERRED
#     WITHIN 24 HOURS in WHO week 49 (49.2 % in week 48), which WHO AFRO calls
#     "the main weakness of the alert-management cascade".
#   * ON 19 DECEMBER ONLY 356 OF 447 VALIDATED SUSPECTS (79.6 %) WERE
#     INVESTIGATED THAT DAY - about 91 validated suspects left uninvestigated.
# WHAT IMPROVED, and it is real but slow-acting:
#   * THE IMF BOARD APPROVED ABOUT US$755 MILLION ON 18 DECEMBER (368.1m SDR
#     under the ECF and 199.9m SDR under the RSF, with access increases of
#     266.5m and 133.25m SDR), explicitly linked to the epidemic and the
#     government's response plan.  THE BINDING CONSTRAINT ON THE STRIKE IS
#     UNPAID BONUSES, SO THIS IS THE RIGHT INSTRUMENT - but money approved on
#     18 December does not reach a point-of-control worker inside the +1 week.
#     https://actualite.cd/2026/12/19/rdc-le-fmi-approuve-de-nouveaux-
#     financements-de-plus-de-700-millions-usd-pour-soutenir
#   * PRESIDENT TSHISEKEDI INSTRUCTED THE DEFENCE MINISTER TO SECURE RESPONSE
#     TEAMS at the 105th Council of Ministers on 18 December.
#   * TUMAINI RING VACCINATION LAUNCHED AT BENI ON 19 DECEMBER - the anchor day -
#     with the INSP and INRB directors-general, the WHO Director-General and
#     the Africa CDC deputy director-general present; a fifth Ituri site opened
#     at Rwampara on 20 December.  Nord-Kivu's doses received went 10,500 ->
#     14,500 between 17 and 18 December, ending a compassionate-use stock-out
#     and taking stock from 157 to 4,044.
#   * WHO's Continental Preparedness and Response Plan for Nov 2026 - May 2027
#     was published on 18 December with a US$180 million ask.
#     https://www.who.int/publications/m/item/who-s-contribution-to-the-updated-
#     bundibugyo-virus-continental-preparedness-and-response-plan
#   * NORD-UBANGI REACHES 42 DAYS ON OR ABOUT 23 DECEMBER, inside the +1 week,
#     which would make FIVE provinces cleared.  Transmission remains interrupted
#     in the four provinces without armed conflict and continues in the four
#     with it - WHO's structural claim, restated on 18 and 20 December.
# NET: the surveillance environment DETERIORATED.  SHADE_SURVEILLANCE deepens
# from 0.975 to 0.968 (section 3), and the strike's recoverable part is carried
# SEPARATELY in STRIKE_CATCHUP so the two are not confused.
ATTACKS_ON_HEALTHCARE = [(119, "2026-12-09"), (125, "2026-12-17"),
                         (138, "2026-12-20")]
ISOLATION_WITHIN_24H = 0.491      # WHO AFRO SR30, week 49
SUSPECTS_INVESTIGATED_19_DEC = 356 / 447.0     # 0.796, N-0219

# ---------------------------------------------------------------------------
# 2d. THE HUB.  `InsightNet-US/BDBV-Modeling-Hub` (hubverse), a joint effort of
# Insight Net (ACCIDDA, epiEngage), the School of Public Health of the
# University of Kinshasa and INSP itself.  Targets: `wk inc confirmed cases`
# BY SYMPTOM-ONSET WEEK (Sunday-Saturday, this run's grid exactly) and
# `wk R_t`.  THERE IS NO DEATHS TARGET AND NO CUMULATIVE TARGET in the current
# round - re-verified against `hub-config/tasks.json` - so the hub's death
# candidate below is DERIVED from its case candidate and is labelled as such.
#
# *** A CORRECTION THIS RUN MAKES TO ITS OWN PREDECESSORS, AND IT MATTERS.
# THE HUB PUBLISHES NO OFFICIAL ENSEMBLE.  `model-output/` contains only
# `BDBVHub-baseline`, the hub's own reference model, and no `*-ensemble`
# directory; the Reich Lab dashboard was retired on 24 October 2026 and its
# replacement renders no values.  Previous runs of this file called their
# figure "the hub ensemble".  IT WAS NEVER AN OFFICIAL HUB PRODUCT - it was a
# pooling of the submissions, and from this run on it is named as one.
# THE FIGURE USED HERE is an EQUAL-WEIGHT POOLING OF ALL SUBMITTED NATIONAL
# SAMPLE TRAJECTORIES in the 2026-12-19 round, computed for this run.
HUB_ROUND = "2026-12-19"
HUB_N_MODELS, HUB_N_TEAMS = 15, 11
#   Fifteen model submissions from eleven teams: ACCIDDA-Chromantis,
#   ACCIDDA-insightcast, BDBVHub-baseline, CEPH-Rtrend_BDBV, KIMIA-KFDA,
#   KIMIA-renewal, MOBS-GLEAM_BDBV, NAU-EpiPathsty, NTUCPH-LLM, OHTJHU-BM,
#   UQPSU-SEIHRD_CTMC, pedro-zonemix, seabbs-foundation, seabbs-renewal,
#   seabbs-rwnowcast.  Target-data vintage `as_of 2026-12-20`.
HUB_POOLED = {"2026-12-19": 473.0, "2026-12-26": 472.0,
              "2027-01-02": 469.0, "2027-01-09": 466.0}
HUB_POOLED_90 = {"2026-12-19": (290.0, 726.0), "2026-12-26": (262.0, 754.0),
                 "2027-01-02": (240.0, 797.0), "2027-01-09": (215.0, 819.0)}
#   *** THE HUB IS FLAT AT ~470 BY ONSET ACROSS ALL FOUR WEEKS, and it REVISED
#   ITSELF DOWN HARD: the same crowd gave 510 for the week ending 19 December
#   in the previous round and now gives 473 for it.  The spread of the fifteen
#   model medians at the first horizon is 372 (CEPH-Rtrend) to 568
#   (NAU-EpiPathsty), which is the honest part.
#   *** THE HUB STILL DOES NOT REACH +4.  Its furthest target week is
#   9 January, this run's +3.  NO MODEL SUBMITS A TARGET END DATE OF
#   16 JANUARY, so the +4 path is this file's own extrapolation - stated here
#   rather than implied.
#
# THE ONSET-TO-REPORT ADJUSTMENT, RE-MEASURED ON THE as_of 2026-12-20 VINTAGE.
# The hub's target is confirmed cases by SYMPTOM-ONSET week, final revised,
# from a line list with imputed onsets; this run forecasts cases by REPORT date
# from the cumulative chain.  Measured on the SAME THREE most mature onset
# weeks the previous two runs used, so the series of this ratio is comparable:
HUB_MATURE_ONSET = [(542, 509), (496, 503), (478, 453)]  # onset wk 10-24, 10-31, 11-07
HUB_ONSET_TO_REPORT = (sum(a for a, _ in HUB_MATURE_ONSET)
                       / float(sum(b for _, b in HUB_MATURE_ONSET)))   # 1.0348
#   1.0348, after 1.0266 (as_of 12-13) and 0.9846 (as_of 12-06).  IT HAS RISEN
#   FOR A SECOND CONSECUTIVE VINTAGE, because those onset weeks keep filling
#   in: 10-24 went 540 -> 542 -> 542, 10-31 488 -> 496 -> 496, 11-07
#   458 -> 466 -> 478.  Per-week the three are 1.065, 0.986, 1.055.
#   A WIDER WINDOW WOULD GIVE A LARGER NUMBER AND IT IS DISCLOSED: the five
#   most mature weeks (adding 11-14 and 11-21) give 2,533/2,366 = 1.0706,
#   because onset week 11-21 alone reads 515 against a reported 445 (1.157).
#   THE THREE-WEEK DEFINITION IS KEPT FOR COMPARABILITY WITH THE PREVIOUS TWO
#   RUNS, and using the five-week figure instead would move the hub candidate
#   DOWN a further 3 %, i.e. toward this run's central path, not away from it.
HUB_RAW = HUB_POOLED["2026-12-26"]
CAND_HUB = HUB_RAW / HUB_ONSET_TO_REPORT                               # 456.1
HUB_ONSET_LATEST = {        # as_of 2026-12-20, DRC national, by onset week
    "2026-10-24": 542, "2026-10-31": 496, "2026-11-07": 478,
    "2026-11-14": 502, "2026-11-21": 515, "2026-11-28": 460,
    "2026-12-05": 461, "2026-12-12": 317, "2026-12-19": 108,
}
#
# *** THE REVISION TRIANGLE.  THE SINGLE BIGGEST METHODOLOGICAL UPGRADE IN
# *** THIS RUN, AND IT BELONGS TO DELIVERABLE 5.
# `target-data/time-series.csv` is SELF-VERSIONING and carries TWELVE dated
# `as_of` vintages (2026-08-18, 10-09, 10-17, 10-24, 11-01, 11-08, 11-15,
# 11-22, 11-29, 12-06, 12-13, 12-20), each a full restatement by onset week.
# That is a DIRECT MEASUREMENT of backfill and it strictly dominates inferring
# it from a delay distribution, which is what this file did for five runs.
# Vintages fall on Sundays and onset weeks end on Saturdays, so the lag
# as_of - week_end takes the values 1, 8, 15, 22, 29, 36 days - EXACTLY the
# wk+0..wk+4 grid deliverable 5 publishes.
# COMPLETENESS RELATIVE TO THE 2026-12-20 VINTAGE (the raw triangle):
#   onset wk end  latest   +1d    +8d    +15d   +22d   +29d   +36d
#   2026-10-24     542      --   0.703  0.889  0.915  0.974  0.994
#   2026-10-31     496    0.302  0.704  0.829  0.944  0.976  0.984
#   2026-11-07     478    0.142  0.584  0.874  0.931  0.958  0.975
#   2026-11-14     502    0.179  0.719  0.930  0.960  0.986  1.000*
#   2026-11-21     515    0.247  0.790  0.942  0.979  1.000*   --
#   2026-11-28     460    0.324  0.787  0.957    --     --     --
#   2026-12-05     461    0.254  0.844    --     --     --     --
#   2026-12-12     317    0.341    --     --     --     --     --
#   2026-12-19     108      --     --     --     --     --     --
#   (* mechanical 1.000 - that cell IS the latest vintage - and excluded below.)
# VOLUME-WEIGHTED CHAIN-LADDER DEVELOPMENT FACTORS, national:
HUB_CHAIN_LADDER = [3.046, 1.252, 1.052, 1.030, 1.012, 1.008, 1.003]
#   +1d->+8d, ->+15d, ->+22d, ->+29d, ->+36d, ->+43d, ->+50d.  Their product
#   is 4.228, so a cohort is 1/4.228 = 23.65 % complete one day after its week
#   ends.  THE CHAIN LADDER PROJECTS TO ULTIMATE, so unlike the raw triangle it
#   does NOT suffer from a still-growing denominator, and the 1.05 deflation
#   the previous two runs applied by hand is no longer needed - IT IS REPLACED
#   BY A MEASUREMENT.
HUB_COHORT_OBSERVED = 108      # cases with onset 13-19 Dec reported by 20 Dec

# ---------------------------------------------------------------------------
# 2c. THE PUBLISHED MECHANISTIC MODEL.
# *** epiforecasts HAS REBUILT, AND ITS R_T HAS CROSSED BELOW ONE.  THAT IS
# *** THE MOST IMPORTANT EXTERNAL FACT IN THIS RUN.
#   `epiforecasts/BVDOutbreakSize` release `results-3628`, published
#   15 December 2026, DATA CUT 12 DECEMBER 2026 - i.e. it has seen the whole
#   of the PREVIOUS anchor week but none of this one.  Seven days stale
#   against eleven last run.  No newer release exists (re-checked; `latest`
#   resolves to results-3628).  Its laboratory-confirmed count at the cut is
#   13,210, EXACTLY this file's 12 December anchor.
#     R_T          0.9914  (90 % CrI 0.7032-1.3849; 30 % 0.9205-1.0695)
#     P(R_t > 1)   0.4795  -- PUBLISHED, not derived
#     structural CFR 0.5121 (90 % 0.4019-0.6270)
#     generation interval mean: 90 % range 12.87-16.08 days; NO MEDIAN IS
#       PUBLISHED, so the 90 % midpoint 14.475 is used and labelled as such
#     delay-corrected confirmed CFR 48.3 % (90 % 45.4-51.2 %)
#     cumulative infections 28,054 (90 % 19,562-40,869), "about 1.5-3.1 times
#       the 13,210 laboratory-confirmed cases by the cut-off"
#   LAST RUN THE SAME MODEL READ R_T = 1.0484 WITH P(R_t>1) = 0.6005.  It has
#   moved to 0.9914 with P(R_t>1) = 0.4795 - FROM ABOVE ONE TO BELOW IT.  The
#   single strongest external argument against the reported decline has
#   weakened, and section 3 records that where it bears (G_LONG).
PUBLISHED_MODEL_RT = 0.9913859701756902
PUBLISHED_MODEL_P_RT_GT1 = 0.4795
PUBLISHED_MODEL_GI_MEAN = (12.87 + 16.08) / 2.0     # 14.475, 90 % midpoint
PUBLISHED_MODEL_CFR = 0.5120998205126942
PUBLISHED_MODEL_CFR_90 = (0.4018950355999454, 0.6270097323447897)
PUBLISHED_MODEL_INFECTIONS = (19561.85, 28053.84, 40868.72)
PUBLISHED_MODEL_TAG = "results-3628, data cut 2026-12-12, published 2026-12-15"
#   *** AND ITS GRID NOW COINCIDES WITH THIS RUN'S, SO NO WEEK SHIFT IS
#   *** NEEDED FOR THE FIRST TIME IN THIS SERIES.  Its `made_date` is Saturday
#   12 December and its horizons are +7/+14/+21/+28 days, i.e. target weeks
#   ending Saturday 19 and 26 December and 2 and 9 January - exactly this run's
#   observed anchor week and its +1, +2 and +3.  The previous runs had to carry
#   its Friday-anchored blocks forward by a day at the model's own implied
#   growth; that correction is RETIRED here.
#   ITS PUBLISHED VALUES ARE CUMULATIVE-SINCE-CUT-OFF; the weekly increments
#   below are obtained by differencing consecutive horizons draw by draw over
#   its 400 archived draws, which is a derivation and is labelled as one.  Its
#   own rendered site publishes only the first week (565 cases, 90 % 407-771;
#   265 deaths, 90 % 205-332), and those published figures are used for the
#   scoring in section 2.
PUBLISHED_MODEL_PATH_CASES = {"2026-12-19": 565.0, "2026-12-26": 555.5,
                              "2027-01-02": 580.0, "2027-01-09": 592.5}
PUBLISHED_MODEL_PATH_DEATHS = {"2026-12-19": 264.0, "2026-12-26": 264.5,
                               "2027-01-02": 262.0, "2027-01-09": 266.5}
CAND_PUBLISHED_MODEL = PUBLISHED_MODEL_PATH_CASES["2026-12-26"]          # 555.5
CAND_PUBLISHED_MODEL_DEATHS = PUBLISHED_MODEL_PATH_DEATHS["2026-12-26"]  # 264.5
#   *** ITS PROVINCE SPLIT IS RIGHT AGAIN, AND IT IS THE PART OF THIS MODEL
#   *** THIS FILE TRUSTS.  At the 12 December cut:
#     Nord-Kivu R_t 1.0518 (90 % 0.710-1.538), P(R>1) = 0.593, 1-wk 345 cases
#     Ituri     R_t 0.8715 (90 % 0.592-1.232), P(R>1) = 0.257, 1-wk 192 cases
#     Haut-Uele 0.7802 (P 0.212, 1-wk 14)   Tshopo 0.7135 (P 0.094, 1-wk 2)
#     Bas-Uele  0.6524 (P 0.101, 1-wk 0)    Sud-Kivu 0.7567 (P 0.225, 1-wk 0)
#   OBSERVED THIS WEEK: Nord-Kivu 287 against a forecast 345, Ituri 133
#   against 192 - both 17-31 % high, but the RATIO it predicted (1.80
#   Nord-Kivu to Ituri) came in at 2.16, i.e. the concentration it called is
#   HAPPENING FASTER than it said.  ITS ONLY ABOVE-ONE PROVINCE IS NORD-KIVU,
#   WHICH IS THE ONE FACING UGANDA, and deliverable 3 uses exactly that.
PUBLISHED_PROV_RT = {"Nord-Kivu": (1.0518, 0.593), "Ituri": (0.8715, 0.257),
                     "Haut-Uele": (0.7802, 0.212), "Tshopo": (0.7135, 0.0935),
                     "Bas-Uele": (0.6524, 0.101), "Sud-Kivu": (0.7567, 0.2245)}
PUBLISHED_PROV_1WK = {"Nord-Kivu": 345, "Ituri": 192, "Haut-Uele": 14,
                      "Tshopo": 2, "Bas-Uele": 0, "Sud-Kivu": 0}
#   ITS PROVINCE RELATIVE ASCERTAINMENT, which deliverable 4 uses:
#     Ituri 0.977, NORD-KIVU 0.830, Haut-Uele 1.015, Tshopo 1.120.
#   NORD-KIVU DETECTS ABOUT 15 % WORSE THAN ITURI ON THIS MODEL'S OWN FIT, AND
#   NORD-KIVU'S SHARE OF THE EPIDEMIC WENT 59.7 % -> 67.2 % THIS WEEK.  The
#   national ascertainment therefore falls by composition even if nothing
#   inside either province changes, and section 6 prices that.
PUBLISHED_PROV_REL_ASCERT = {"Ituri": 0.9772, "Nord-Kivu": 0.8303,
                             "Haut-Uele": 1.0151, "Tshopo": 1.1203}

# THE HUB'S OWN R_t, round 2026-12-19, national, week ending 19 December.
# Only FIVE of the fifteen models submit this target, all as quantile ladders;
# NO MODEL PUBLISHES P(R_t>1), so the values below are DERIVED by linear
# interpolation of each model's own ladder at 1.0 and are labelled as derived.
HUB_RT = {"ACCIDDA-insightcast": (0.9938, 0.469),
          "CEPH-Rtrend_BDBV": (0.8760, 0.171),
          "KIMIA-renewal": (1.0020, 0.517),
          "MOBS-GLEAM_BDBV": (1.0740, 0.826),
          "seabbs-renewal": (1.1107, 0.787)}
#   MEDIAN R_t 1.0020, MEDIAN P(R_t>1) 0.517.  LAST RUN THE SAME FIVE TEAMS
#   GAVE A MEDIAN OF 1.048 WITH A MEDIAN P(R_t>1) OF 0.78 AND FOUR OF FIVE
#   ABOVE ONE; NOW THE MEDIAN IS 1.002, THE MEDIAN P IS 0.52, AND ONLY THREE
#   OF FIVE ARE ABOVE ONE.  *** BOTH INDEPENDENT R_t CONSENSUSES HAVE MOVED
#   TO ONE.  The tension that previous runs could not resolve - a reported
#   series falling against an R_t consensus above one - HAS LARGELY CLOSED,
#   and it closed from the model side, not the data side.

# ---------------------------------------------------------------------------
# 2e. OTHER PUBLISHED EVIDENCE, used as cross-checks and not as candidates.
#   * WHO DON636, published 18 December, data to 15 December: 13,392 confirmed
#     / 6,710 deaths, CFR 50.1 %, 3,782 recovered, 1,135 in isolation -
#     REPRODUCES THIS FILE'S CHAIN FOR THAT DATE EXACTLY.  +842 cases and +501
#     deaths since the 4 December DON.  Last 21 days: Nord-Kivu 801 (58.4 %),
#     Ituri 507, Haut-Uele 52, Tshopo 10.  Contact follow-up 74.4 %, Nord-Kivu
#     66.0 % "amid a strike by response workers" - WHO NAMING THE STRIKE IN ITS
#     OWN WORDS.  125 verified attacks on health care at 17 December.
#     https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636
#   * WHO news release, 20 December, at the end of the Director-General's DRC
#     mission: 13,566 / 6,800 as of 18 December - AGAIN EXACTLY THIS CHAIN;
#     138 attacks on health care, 7 killed, 42 injured; "six in 10 Ebola deaths
#     occur outside treatment centres"; community engagement has reached more
#     than 5 million people; AND THE NUMBER THIS FILE USES IN DELIVERABLE 4:
#     "WITH TIMELY CARE, SURVIVAL RATES CAN REACH 80 %", i.e. a CFR near 20 %
#     under good care against a reported 50.2 %.
#   * WHO AFRO External Situation Report 30, data to 6 December, posted
#     16 December - THE NEWEST AFRO SITREP; number 31 does not exist.  Week 49
#     474 cases / 302 deaths against week 48's 480 / 250.  Community deaths
#     64 % of deaths (194/302).  Nord-Kivu outpaced Ituri for a THIRD
#     consecutive week (271 against 187).  32 laboratories, capacity
#     >5,300 samples/day; week 49 tested 4,107 with 713 positive (17.4 %);
#     POST-MORTEM SWAB POSITIVITY 24.0 % (209/870) AGAINST 13.8 % (290/2,099)
#     FOR LIVE NEW SAMPLES.  Only 49.1 % of investigated suspected cases were
#     isolated within 24 hours, which AFRO calls "the main weakness of the
#     alert-management cascade".  Q4 readiness: 34 of 47 countries assessed,
#     average 64 % (55 % in Q2 and Q3).
#     https://iris.who.int/bitstreams/6ce445c7-f259-4196-b0d8-503bd9677e04/download
#     *** AFRO CONSTRUCTS THIS FILE'S OWN POST-MORTEM INDICATOR AND NAMES IT:
#     "community deaths represented 41 % of the cases reported in week 49
#     (33 % in week 48 and 35 % in week 47), the highest share since the start
#     of the outbreak ... A DETERIORATION OF CASE DETECTION THAT IS INDEPENDENT
#     OF THE QUALITY OF CARE IN TREATMENT CENTRES."  Extending AFRO's own
#     series with this file's INSP computation: wk47 35 %, wk48 33 %, wk49
#     41 %, w/e 12 Dec 34.7 %, w/e 19 Dec 37.0 %.
#   * WHO's Continental Preparedness and Response Plan contribution, published
#     18 December, figures as at 9 December (13,037 / 6,495 - this chain
#     again): approximately 33 % of cases found as community deaths; 119
#     attacks; a US$180 million ask of which 15.35 % is preparedness.  ITS
#     COUNTRY-OFFICE ALLOCATIONS ARE WHO'S OWN REVEALED PRIORITY RANKING AND
#     DELIVERABLE 3 USES THEM: DRC 98.0, CAR 5.2, SOUTH SUDAN 5.2, Kenya 5.0,
#     Nigeria 5.0, UGANDA 5.0, REPUBLIC OF THE CONGO 3.6, "all other
#     preparedness countries" 17.0 (US$ millions).  RWANDA, BURUNDI, TANZANIA,
#     ZAMBIA AND ANGOLA ARE NOT NAMED AT ALL.
WHO_CPRP_ALLOCATION = {"Central African Republic": 5.2, "South Sudan": 5.2,
                       "Uganda": 5.0, "Republic of the Congo": 3.6}
#   * ECDC, 17 December, data to 15/16 December: 13,392 / 6,710 and an
#     identical province table; EU/EEA risk very low.
#   * US CDC, page updated 21 DECEMBER, counts as of 19 December - the anchor
#     corroboration in section 1.
#   * *** AFRICA CDC HAS NO DECEMBER EPIDEMIC INTELLIGENCE WEEKLY REPORT.  The
#     published archive stops at October 2026 and the expected December URL
#     returns HTTP 404.  For three runs this file used Africa CDC's weekly
#     situational report as an independent contact-tracing and burial cross-
#     check; THAT SOURCE IS GONE, and together with the stalled CNC deck and
#     the absent AFRO SitRep 31 it means THREE of this file's weekly
#     cross-checks are unavailable at once.  Only the US CDC page, WHO DON636
#     and the WHO news release remain current, and all three agree exactly.
#   * IRC, 16 December: approximately 45 % OF SURVEYED HOUSEHOLDS DELAY OR
#     AVOID CARE OUT OF FEAR, and Beni is described as the new epicentre.  This
#     is the only care-seeking survey figure that exists for this outbreak and
#     deliverable 4 uses it.
#     https://reliefweb.int/report/democratic-republic-congo/drc-fastest-
#     growing-ebola-outbreak-record-spreads-nearly-45-irc-surveyed-households-
#     delay-or-avoid-care-out-fear
#   * MSF, December: the Nord-Kivu response is too slow for the scale and
#     Haut-Uele is "dramatically overlooked".
#
# *** TWO HISTORICAL ANCHORS THIS SERIES HAD WRONG, CORRECTED HERE.
#   (i) THE BDBV-SPECIFIC CFR AND ASCERTAINMENT BENCHMARK NOW EXISTS.
#       de Padua & Akhmetzhanov, "Transmission dynamics and case fatality of
#       Bundibugyo virus disease, Uganda, 2007", Emerging Infectious Diseases
#       32(10), online 16 September 2026, DOI 10.3201/eid3210.261175.
#       ADJUSTED CFR 31.4 % (95 % CrI 21.8-42.8) PRE-INTERVENTION and 25.1 %
#       (16.3-34.6) POST-INTERVENTION, against a crude 34 % (39/116).  It also
#       estimates UNDER-ASCERTAINMENT OF ABOUT 15 % (95 % CrI 2.7-31.7 %), with
#       a serosurvey cross-check that 21 % of symptomatic infections went
#       unrecorded - i.e. A REPORTING RATE NEAR 0.79-0.85 IN THE ONLY PREVIOUS
#       BDBV OUTBREAK OF ANY SIZE.  That is far above anything this deliverable
#       has published, and section 6 widens the UPPER tail for it rather than
#       moving the median, because 2007 Bundibugyo was 116 cases in a district
#       with no armed conflict.
BDBV_2007_CFR_ADJ = (0.218, 0.314, 0.428)      # 95 % CrI, pre-intervention
BDBV_2007_UNDERASCERTAINMENT = (0.027, 0.15, 0.317)
#   (ii) THE 2018-2020 NORD-KIVU UNDERREPORTING PRIOR OF "1.2-1.5x" THAT
#       EARLIER RUNS CARRIED DOES NOT SURVIVE CHECKING.  What exists is:
#       EWARS SENSITIVITY 84.6 % (95 % CI 84.1-85.1) against the suspected-case
#       definition, i.e. about 1.18x (Keita et al., Emerg Infect Dis 27(12):
#       2988-2998, December 2021, DOI 10.3201/eid2712.210290) - and the
#       zone-level figures are the striking part, BENI 94.8 %, OICHA 64.3 %,
#       MUTWANGA 54.9 %, ALL THREE OF WHICH ARE ACTIVE HOTSPOTS AGAIN NOW; and
#       a Bayesian reconstruction whose posterior outbreak size, 3,481.4
#       (95 % CrI 2,877-4,156), equals the 3,481 reported, i.e. A FITTED
#       MULTIPLIER OF 1.00 (Vossler et al., Sci Rep 12:5534, 1 April 2022,
#       DOI 10.1038/s41598-022-09564-4), which also found that about ONE THIRD
#       of fatalities were not identified until death.
#       NOTHING IN THE 2018-2020 LITERATURE SUPPORTS 1.5x.  The honest
#       statement is that the historical comparators sit around 1.2x and this
#       file publishes about 2.6x, and section 6 says why it still does.
EWARS_2018_SENSITIVITY = 0.846
EWARS_2018_ZONE = {"Beni": 0.948, "Oicha": 0.643, "Mutwanga": 0.549}
#   (iii) A THIRD CORRECTION, SMALLER: the medRxiv gravity-kernel preprint of
#       30 November (Tamuzi & Luyindula, 2026.11.27.26369138) contains NO
#       underreporting or ascertainment estimate.  The previous run quoted its
#       hindcast as having "under-predicted the observed plateau by 30-57 %";
#       that is MODEL PERFORMANCE, not an ascertainment statement, and it is
#       not reused here.  Its crude CFR to 17 November is 48.9 % (95 % CI
#       48.0-49.8) and its plateau band of 440-510 cases/week NO LONGER
#       CONTAINS THE OBSERVED WEEK (427).
#   * COUNTERMEASURES still cannot bite inside four weeks.  No licensed BDBV
#     vaccine or therapeutic exists (WHO DON636, 18 December).  TUMAINI had
#     >600 participants by 16 December and launched at Beni on 19 December;
#     ChAdOx1-BDBV-GP entered 30 November and Moderna's mRNA-1469 on
#     7 December; PARTNERS has enrolled >1,100 confirmed cases across seven
#     sites - a case-fatality lever already inside the observed death-to-case
#     ratio, not a case-count lever.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# NINE candidates for the week ending Sat 26 December, blended in logs.  The
# weights are the judgment; the candidate values are arithmetic on the observed
# series or quotations from a named external source.
CAND_FLAT = float(WK_CASES)                                     # 427.0
CAND_CONTINUATION = WK_CASES * (WK_CASES / 452.0)               # 403.4
CAND_LEVEL_REVERSION_4 = sum(CASES_SERIES[-4:]) / 4.0           # 454.00
CAND_LEVEL_REVERSION_3 = sum(CASES_SERIES[-3:]) / 3.0           # 439.67
CAND_TREND_4WK = FITS["cases"][4]   # 407.2
CAND_TREND_6WK = FITS["cases"][6]   # 434.4
CAND_TREND_8WK = FITS["cases"][8]   # 431.0

CAND_WEIGHTS = {"flat": 0.21, "continuation": 0.03,
                "level4": 0.16, "level3": 0.11,
                "trend4": 0.06, "trend6": 0.12, "trend8": 0.13,
                "published": 0.05, "hub": 0.13}
#   HOW THE NINE SCORED ON THE WEEK JUST OBSERVED (427 confirmed cases), which
#   is what moved the weights - AND EVERY ONE OF THEM MISSED HIGH:
#       trend8  438.4 (-2.6 %)  BEST          trend4  449.5 (-5.0 %)
#       flat    452.0 (-5.5 %)                trend6  456.5 (-6.5 %)
#       level4  458.5 (-6.9 %)                level3  463.0 (-7.8 %)
#       continuation 464.3 (-8.0 %)           hub     496.8 (-14.0 %)
#       published 547.8 (-22.0 %)  WORST
#   PUBLISHED 0.08 -> 0.05, THE ONLY CUT AND THE LARGEST THIS DELIVERABLE HAS
#     MADE.  It was worst of the nine by a wide margin for a THIRD consecutive
#     week and the margin is WIDENING (+13.0 %, +23.4 %, +22.0 % against the
#     blend; and its own published one-week forecast missed its own week by
#     +13 %, then +32 %).  It is NOT cut to zero and it is not cut further,
#     for three reasons that all got stronger this week: its build is now only
#     seven days stale rather than eleven; its R_T crossed below one, so it is
#     no longer the outlier it was on direction; and ITS PROVINCE SPLIT WAS
#     RIGHT AGAIN, with the single above-one province being the one facing
#     Uganda.  A model that is wrong about the level and right about the
#     structure earns a small weight, not none.
#   TREND4 0.07 -> 0.06, AND THE REASON IS FORWARD-LOOKING, NOT ITS SCORE.  It
#     was SECOND BEST of the nine this week.  But its VALUE has swung from
#     449.5 to 407.2 in one step, because the 497 of w/e 28 November rolled
#     into the window at the same time as the strike-suppressed 427 arrived at
#     the end.  A four-point log-linear fit with a documented reporting shock
#     on its last point is reading an artefact as a trend, and it is trimmed
#     for that and not for its score.
#   TREND6 0.11 -> 0.12 AND TREND8 0.12 -> 0.13.  trend8 was best of the nine
#     for the second consecutive week and both are long enough that one strike
#     week moves them by about a point of weekly growth, not four.
#   FLAT 0.20 -> 0.21 AND LEVEL4 0.14 -> 0.16.  These two carry the run's
#     central reading between them: FLAT says the new level is 427, LEVEL4 says
#     the four-week mean of 454 is the level and 427 was a dip.  THE STRIKE
#     MAKES LEVEL REVERSION MORE CREDIBLE THAN IT WAS, which is why level4
#     takes the largest single raise.
#   LEVEL3 0.11 HELD; CONTINUATION 0.04 -> 0.03 (seventh of nine, and its value
#     of 403.4 now EXTRAPOLATES THE STRIKE, which is exactly the error this run
#     is trying not to make).  HUB 0.13 HELD - see below.
assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL,
          "hub": CAND_HUB}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))
#   HUB HELD AT 0.13 AND THE HOLD IS A JUDGMENT WITH TWO SIDES.  Against it:
#   it was second-worst of the nine (-14.0 %) after being third-worst
#   (-12.5 %) - a repeated HIGH bias.  For it: its round is CLOSED with fifteen
#   models from eleven teams; its grid is this run's grid exactly; IT REVISED
#   ITSELF DOWN 510 -> 473 FOR THE VERY WEEK IT HAD FORECAST, i.e. it corrected
#   in the right direction; and its onset-to-report conversion rose again
#   (1.0266 -> 1.0348), so its candidate falls 496.8 -> 456.1 without any
#   change of weight.  A source that corrects itself is not the same as a
#   source that was right, so it is held rather than raised.

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.968
#   DEEPENED FROM 0.975 - a drag of 3.2 % rather than 2.5 % - AND THE SIZE IS
#   DISCIPLINED BY A MEASUREMENT RATHER THAN BY THE MOOD OF SECTION 2b.
#   WHAT THE WEEK ACTUALLY SAID: the previous run's unshaded blend was 465.6
#   and the observed week was 427, so the REALISED drag was 8.3 %, against the
#   2.5 % assumed.  THAT GAP IS NOT ALL ENVIRONMENT.  Removing the strike's
#   recoverable part (13 to 49 cases, section 1c) puts the counterfactual
#   observed week at 440-476 and the realised drag at 5.5 % to -2.2 %.  SO THE
#   ENVIRONMENTAL DRAG IS SOMEWHERE AROUND 2.5-5.5 % AND 3.2 % IS INSIDE IT.
#   WHAT JUSTIFIES THE DEEPENING, all dated and all in section 2b:
#     * ATTACKS ON HEALTH CARE WENT 119 -> 125 -> 138 IN ELEVEN DAYS, having
#       taken seven months to reach 119.
#     * CONTACT FOLLOW-UP FELL 4.85 POINTS to 76.1 %, the largest one-week fall
#       recorded here, with a 73.5 % trough.
#     * TSHOPO'S BURIAL PILLAR TOOK ZERO SWABS ON THE ANCHOR DAY from 54
#       alerts; Nord-Kivu carried 101 deferred burials.
#     * ONLY 49.1 % of investigated suspects were isolated within 24 hours, and
#       only 79.6 % of validated suspects were investigated at all.
#     * THE POINT-OF-CONTROL STRIKE IS STILL RUNNING AT THE ANCHOR, with
#       Nord-Kivu PoC report completeness at 60.9 %.
#   WHAT HOLDS IT BACK FROM 0.95: the alert pipeline did NOT stop (~5,060
#   verified a day, UP 5.7 %); no new health zone for a fourth week; the
#   response-pillar strike WAS lifted on 17 December and the daily series
#   recovered immediately; the IMF approved ~US$755m on 18 December against the
#   exact constraint (unpaid bonuses); and Nord-Kivu's vaccine stock went 157
#   to 4,044 doses.

STRIKE_CATCHUP = 1.0 + STRIKE_DEFICIT_ELASTICITY / float(WK_CASES)
#   *** A NEW, ONE-OFF, +1-ONLY PARAMETER, AND IT IS DERIVED RATHER THAN
#   *** CHOSEN: 1.030, i.e. +3.0 % on the +1 REPORTED count only.
#   WHAT IT IS.  Confirmations deferred by the 15-17 December stoppage that
#   arrive inside the week ending 26 December.  It multiplies the REPORTED
#   count at +1 and nothing else - it is NOT in MU_DRIFT, so it does not
#   compound through PHI into +2, +3 and +4, which is the whole point: A
#   BACKLOG ARRIVES ONCE.
#   WHY THE LOW ESTIMATE.  Section 1c computes two: the day-shape estimate is
#   49 cases (11.5 % of the week) and the follow-up-elasticity estimate is
#   12.8 cases (3.0 %).  THE ELASTICITY ESTIMATE IS TAKEN, for three reasons:
#     (a) THE POINT-OF-CONTROL STRIKE IS STILL RUNNING AT THE ANCHOR, so the
#         +1 week inherits continuing suppression and not only catch-up.
#     (b) PART OF THE DEFICIT IS PERMANENT LOSS, NOT DEFERRAL - a contact not
#         visited during a stoppage is partly a case that will never be
#         confirmed - and that part belongs in deliverable 4, where section 6
#         cuts both reporting rates.
#     (c) THE 73 AND 71 OF 18-19 DECEMBER MAY THEMSELVES BE THE CATCH-UP.  Two
#         days is a thin basis and the series' lag-1 autocorrelation of weekly
#         log growth is -0.60 over the last eight steps, i.e. high prints are
#         routinely followed by low ones.
#   THE DAY-SHAPE ALTERNATIVE IS NOT DISCARDED - it is carried in the UPPER
#   TAIL.  At the published +1 spread a 11.5 % catch-up week (about 490) sits
#   near the 68th percentile, well inside the interval.
#   THIS IS THE LEAST-PRECEDENTED PARAMETER IN THIS FILE AND IT IS NAMED AS
#   SUCH: no previous run has had a documented strike inside its anchor week.

SHADE_CONTROL_MEASURES = 1.000
#   Neutral, for the eighth consecutive run.  No licensed BDBV vaccine or
#   therapeutic exists.  TUMAINI launched at Beni on the anchor day with >600
#   participants against ~430 cases a week, and a fifth Ituri site opened on
#   20 December; PARTNERS is a case-fatality lever already inside the observed
#   death-to-case ratio.  Laboratory capacity is not the binding constraint
#   (WHO AFRO reports 32 laboratories with >5,300 tests/day against the ~536
#   samples a day Nord-Kivu and Ituri between them actually handled in the
#   anchor week).  Any structural effect inside four weeks is carried by
#   G_LONG, where it belongs.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   -> THE PERSISTENT PART OF THE +1 PATH IS ABOUT 427 CASES, i.e. MU_DRIFT IS
#   ESSENTIALLY ZERO (+0.1 %).  WITH THE ONE-OFF STRIKE CATCH-UP AND THE
#   CHRISTMAS SHADE APPLIED TO THE REPORTED COUNT, THE +1 MEDIAN LANDS NEAR
#   436 - about +2 % on the observed anchor week and 4 % below the four-week
#   mean of 454.  THIS IS A DELIBERATE MIDDLE POSITION between two readings
#   this run cannot separate:
#     IF THE WEEK WAS A GENUINE STEP DOWN, the right answer is near 410-427
#     (every trend window, continuation, and flat).
#     IF THE WEEK WAS STRIKE-SUPPRESSED, the right answer is near 470-500
#     (level reversion, the hub, the post-strike daily rate of 72/day).
#   The four forces at the latent level nearly cancel:
#     UP:   Nord-Kivu is at R_t 1.0518 with P(R>1) = 0.593 and takes 67 % of
#           the epidemic; the Kasindi corridor grew 6.3 % while the nation fell
#           5.5 %; MUTWANGA ALMOST DOUBLED; the hub's fifteen models are flat
#           at ~470 by onset for four weeks; epiforecasts says 555-592.
#     DOWN: every case trend window is negative (-4.29 %, -1.15 %, -1.37 %/wk)
#           and the sixteen-week slope is -1.01 %/wk; BOTH R_t CONSENSUSES HAVE
#           FALLEN TO ONE (epiforecasts 0.991, hub median 1.002, from 1.048 and
#           1.048 a week ago); no new health zone for a fourth week; Nord-Ubangi
#           clears 42 days inside the +1 week; WHO says transmission has stopped
#           in the four provinces without violence; and the 3.2 % drag.

G_LONG = -0.012
#   HELD EXACTLY, for the third consecutive run, AND THIS WEEK THE HOLD IS
#   BETTER EVIDENCED THAN IT HAS EVER BEEN.  -1.2 %/week is a halving time of
#   58 weeks; over four weeks, compounded through PHI, it moves the weekly
#   count by about 1 %.
#   THE THREE INDEPENDENT DESCRIPTIONS OF THE UNDERLYING RATE NOW AGREE:
#     * THE SIXTEEN-WEEK LOG-LINEAR SLOPE IS -1.01 %/wk - within noise of
#       -1.2 % - and every one of the three nested case windows is negative.
#     * epiforecasts' R_T IS 0.9914 WITH P(R_t>1) = 0.4795.  At a generation
#       interval of 14.475 days that is -0.42 %/week.
#     * THE HUB'S FIVE R_t SUBMISSIONS HAVE A MEDIAN OF 1.0020 AND A MEDIAN
#       P(R_t>1) OF 0.517, i.e. +0.10 %/week.
#   A MONTH AGO THESE THREE SAID -0.9 %, +2.3 % AND +2.3 %.  THEY NOW SAY
#   -1.0 %, -0.4 % AND +0.1 %.  G_LONG AT -1.2 % SITS JUST BELOW THE BOTTOM OF
#   THAT RANGE, WHICH IS WHERE A LONG-RUN PARAMETER SHOULD SIT WHEN THE
#   STRUCTURAL FACTS - nineteen zones past 42 days at the last publication, no
#   new zone in four weeks, five provinces cleared or clearing, transmission
#   stopped in the four peaceful provinces - all point the same way.
#   WHY IT IS NOT CUT FURTHER NEGATIVE DESPITE ALL THAT:
#     * NORD-KIVU IS STILL ABOVE ONE (R_t 1.0518, P(R>1) 0.593) AND IS NOW
#       TWO THIRDS OF THE EPIDEMIC.  A national rate is an average over a
#       shrinking peaceful part and a growing violent part, and the growing
#       part is gaining weight every week.
#     * MUTWANGA WENT +25 -> +45 AND OICHA +22 -> +30 in a week.
#     * The environment deteriorated sharply (section 2b), and -1.2 % already
#       assumes a response that keeps working.

HOLIDAY_SHADE_BASE = [0.990, 0.990, 0.997, 1.000]
HOLIDAY_SHADE_SD = [0.035, 0.035, 0.035, 0.025]
#   *** THE TILT IS HALVED AND THE SPREAD IS WIDENED, AND BOTH MOVES ARE
#   *** ANSWERS TO A SEARCH THAT CAME BACK EMPTY IN BOTH DIRECTIONS.
#   THE PHASING, on DRC's official public-holiday list:
#     +1  20-26 Dec   CHRISTMAS DAY, Friday 25 December          -> 0.990
#     +2  27 Dec-2 Jan NEW YEAR'S DAY, Friday 1 January           -> 0.990
#     +3  3-9 Jan     MARTYRS OF INDEPENDENCE DAY, Monday 4 Jan   -> 0.997
#     +4  10-16 Jan   NO PUBLIC HOLIDAY                           -> 1.000
#   THE SIZE: one public holiday on a working day at 0.93 of a normal day
#   costs (1 - 0.93)/7 = 1.0 % of a week.  The previous run assumed 0.85 and
#   therefore 2.0 %.  THE ASSUMPTION IS WEAKENED BECAUSE THE EVIDENCE WENT
#   AGAINST IT: all fourteen December SitReps were searched for "Noel",
#   "fetes", "ferie", "martyrs", "1er janvier", "4 janvier" and "conge" and
#   THERE ARE ZERO HITS; WHO AFRO's situation report likewise has no hit for
#   Christmas, holiday, New Year or festive; and in the 2018-2020 Nord-Kivu
#   outbreak the DRC Ministry of Health's daily bulletins and WHO's updates RAN
#   STRAIGHT THROUGH THE HOLIDAYS (a WHO DON of 28 December 2018 covering
#   5-26 December, its successor covering 27 December - 2 January, and a UK
#   HPR of 4 January 2019 citing a MoH daily update dated 28 December 2018).
#   THE DOCUMENTED LATE-DECEMBER DISRUPTION IN 2018 WAS ELECTION-RELATED
#   UNREST AROUND THE 30 DECEMBER POLL, NOT THE HOLIDAYS, AND THERE IS NO 2026
#   ELECTION ANALOGUE.  The four-observation Sunday effect (section 1c) says
#   the same: ~0.98, i.e. nothing.
#   THE SPREAD GOES 0.030 -> 0.035 AND THAT IS THE SUBSTANTIVE MOVE.  No source
#   anywhere states whether INSP will slow, and this run has its FIRST
#   observable cadence degradation: NOTHING WAS PUBLISHED ON 17 OR 20 DECEMBER,
#   N-0216 AND N-0217 WERE BOTH UPLOADED ON 18 DECEMBER, AND N-0219 WAS
#   UPLOADED TWO DAYS AFTER ITS DATA DATE.  A publication system already two
#   days behind entering a holiday fortnight is one with a wide, two-sided
#   uncertainty - and the two sides genuinely differ in sign, because a report
#   WRITTEN LATE can be MORE complete for its data date, not less.
#   THE SHADE MULTIPLIES THE REPORTED COUNT ONLY; the latent level is
#   untouched, so a holiday dip does not compound into later weeks.
HOLIDAY_SHADE = [HOLIDAY_SHADE_BASE[0] * STRIKE_CATCHUP] + HOLIDAY_SHADE_BASE[1:]
#   The model takes ONE per-horizon reported-count multiplier, so the one-off
#   strike catch-up and the Christmas shade are multiplied together at +1 and
#   passed as that vector.  Both act on the REPORTED count with the latent
#   level untouched, which is exactly the right semantics for both.

PHI = 0.40
#   Persistence of the path-level drift toward G_LONG: the weekly mean log step
#   at horizon k is G_LONG + (d - G_LONG) * PHI^(k-1).
#   HELD FOR A THIRD RUN.  PHI's empirical analogue is the lag-1
#   autocorrelation of weekly log growth, and on this series it is now:
#       cases, all 15 steps   -0.286  (was -0.277)
#       cases, last 8 steps   -0.602  (was -0.481)
#       deaths, all 15 steps  -0.130  deaths, last 8 steps  -0.122
#   (printed by main() so the numbers and the comment cannot drift apart.)
#   THE CASE MEASUREMENT HAS GONE FURTHER NEGATIVE AGAIN and is now -0.60 over
#   the last eight steps.  It is STILL deliberately not followed there, for the
#   same reason as before: fifteen overlapping steps on a series with three
#   documented reporting shocks is not enough to build deterministic
#   alternation into a published mean.  IT IS WORTH SAYING PLAINLY WHAT A
#   NEGATIVE PHI WOULD DO THIS WEEK - it would forecast a REBOUND after the low
#   week, i.e. it would push the +1 UP, in the same direction as
#   STRIKE_CATCHUP.  The run takes that effect once, through the explicitly
#   evidenced parameter, and not twice.

TAU_DRIFT = 0.145
#   Path-level (persistent) uncertainty in the weekly rate.  A HALF STEP from
#   0.150, where last run took a full one from 0.160.
#   THE MEASUREMENT: over TWENTY-ONE scored +1 case pairs the realised log-sd
#   is 0.1689 against a model-implied 0.2039 at TAU = 0.150 - THE MODEL IS
#   21 % WIDER THAN THE EMPIRICAL SPREAD, essentially unchanged after last
#   week's cut.  At 0.145 the implied figure is 0.2003 and the gap is 19 %.
#   WHY ONLY HALF A STEP, AND WHY NOT THE 0.095 THAT WOULD MATCH EXACTLY:
#     (a) The twenty-one pairs overlap in time, so the EFFECTIVE sample is well
#         below twenty-one and the true sampling error exceeds the nominal
#         ~15 % relative.
#     (b) THE +1..+4 WINDOW CONTAINS AN UNRESOLVED, UNSCHEDULED ITURI/TSHOPO
#         HARMONISATION WHOSE STANDING WARNING VANISHED FROM THE REPORTS
#         WITHOUT ANY STATEMENT OF RESOLUTION (section 1), AN ONGOING STRIKE OF
#         UNKNOWN DURATION, AND TWO PUBLIC HOLIDAYS.  A +1 calibration record
#         cannot see any of the three.
#     (c) This series has three documented reporting shocks (22 July, +369
#         cases in a day; 30 October, +346 deaths then -269; and now the
#         15-17 December stoppage).  A log-sd computed over quiet stretches
#         understates a process that steps.
#   THE EMPIRICAL LOG-SD ITSELF FELL (0.1730 -> 0.1689) BECAUSE THE NEWEST PAIR
#   IS 0.945, NEAR THE CENTRE.  A parameter is not narrowed to chase one
#   central observation, which is the other reason the step is half.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.
#   Unchanged for fourteen runs.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level.
#   HELD.  The width correction is taken in TAU_DRIFT, which is the term that
#   compounds with horizon and therefore the one the long-horizon evidence
#   speaks to - and this week the long-horizon evidence is the best this file
#   has had: the 2026-11-24 run's +4 median missed by SIX CASES IN 408 and
#   THREE DEATHS IN 225.  Cutting NB_SIZE_CASES as well would double-count.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 x (week k-1 latent cases) +
#   0.55 x (week k latent cases).  Deaths lag cases by roughly half a week.
#   Unchanged for fourteen runs.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME NINE
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  THE HUB DOES NOT FORECAST DEATHS - re-verified this
#   week against `hub-config/tasks.json`, whose round-2 targets are
#   `wk inc confirmed cases` and `wk R_t` only, and whose target-data file
#   likewise contains only confirmed cases - so its death candidate is its CASE
#   candidate carried through the observed FOUR-WEEK RATIO OF TOTALS.  That is
#   a derived value, not a published one, and it is labelled as such.
RATIO_4WK_OF_TOTALS = sum(DEATHS_SERIES[-4:]) / float(sum(CASES_SERIES[-4:]))  # 0.5688
DEATH_CANDS = {
    "flat": float(WK_DEATHS),                          # 245.0
    "continuation": WK_DEATHS * (WK_DEATHS / 266.0),   # 225.7
    "level4": sum(DEATHS_SERIES[-4:]) / 4.0,           # 258.25
    "level3": sum(DEATHS_SERIES[-3:]) / 3.0,           # 262.33
    "trend4": FITS["deaths"][4],                       # 254.8
    "trend6": FITS["deaths"][6],                       # 263.3
    "trend8": FITS["deaths"][8],                       # 261.4
    "published": CAND_PUBLISHED_MODEL_DEATHS,          # 264.5
    "hub": CAND_HUB * RATIO_4WK_OF_TOTALS,             # 259.4  (derived)
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 COMES OUT AT ABOUT 0.580, essentially where last run's 0.5786
#   was, AND IT IS DERIVED, NOT CHOSEN.  The stability is the finding:
#     (a) THE ANCHOR WEEK'S OWN REPORTED RATIO FELL AGAIN, 0.5885 -> 0.5738,
#         a third consecutive fall from the 0.6273 peak.  It is now 1.13
#         standard deviations above the sixteen-week geometric mean of 0.5173
#         (log-sd 0.0918), against 1.50 sd last week and 2.45 sd two weeks ago.
#         THE DEATH-TO-CASE OUTLIER IS CLOSING.
#     (b) THE COMPOSITION KEPT MOVING THE SAME WAY AND PUSHES THE OTHER WAY:
#         Nord-Kivu (cumulative CFR 57.2 %) went from 59.7 % to 67.2 % of
#         weekly cases and 63.9 % to 65.7 % of weekly deaths, while Ituri
#         (47.8 %) shrank.  A pure composition effect would RAISE the ratio.
#     (c) SO THE FALL IS AGAIN WITHIN-PROVINCE.  But this week there is a
#         counter-fact that did not exist before and it is why RATIO_0 does
#         NOT follow the ratio down: THE POST-MORTEM SHARE OF CASES ROSE
#         (34.7 % -> 37.0 %) AND THE COMMUNITY SHARE OF DEATHS ROSE SHARPLY
#         (59.0 % -> 64.8 %).  More of the week's deaths were found in the
#         community, which is the mechanism that INFLATES the reported ratio,
#         and it is pointing up while the ratio itself points down.  The two
#         cancel, and the derivation lands flat.
#   epiforecasts' own four-week death/case path at its 12 December cut (0.467,
#   0.476, 0.452, 0.450 on its weekly increments) sits WELL BELOW this value,
#   and that disagreement is disclosed rather than split: its denominator is a
#   case path 30 % above the observed one.

RATIO_SD = 0.070
RATIO_WEEK_SD = 0.070
#   BOTH HELD, for a fourth run.  The empirical log-sd of the sixteen
#   Sunday-Saturday reported death/case ratios is 0.0918 (geometric mean
#   0.5173), against 0.0906 a week ago.  The two components together are
#   sqrt(0.070^2 + 0.070^2) = 0.0990 against the observed 0.0918 - deliberately
#   wider, because the observed series is sixteen weekly aggregates and cannot
#   see within-week ascertainment swings, and Ituri's death-sample positivity
#   moved between 7.2 % and 18.2 % INSIDE THIS WEEK while Nord-Kivu's moved
#   between 16 % and 34 %.

RATIO_MIN, RATIO_MAX = 0.30, 0.75
#   Hard clip on the path-level reported ratio.  HELD.  With RATIO_0 near 0.580
#   and RATIO_SD at 0.070 the ceiling sits at about +3.7 sd and binds on far
#   under 1 % of paths.  The observed weekly range over the whole outbreak is
#   0.447-0.627.
#   *** THE DOCUMENTED UPSIDE MECHANISM THE CLIP MUST NOT CUT OFF IS NOW IN A
#   *** WORSE STATE THAN WHEN IT WAS BEING PRINTED.  The standing Ituri/Tshopo
#   harmonisation bullet appears in N-0212..N-0217 and then VANISHES from
#   N-0218 and N-0219 WITHOUT EITHER REPORT SAYING THE MEETING WAS HELD OR THE
#   DATA VALIDATED, and neither province moved retrospectively in the window.
#   So the restatement is still pending, its timing is now completely unsignposted,
#   and the 493 unallocated Ituri deaths have been frozen for forty-four days.
#   This outbreak has done exactly this twice before, in both directions:
#     * 22 July (N-0069): cumulative confirmed stepped +369 against a printed
#       24h count of +97, and deaths +236 against +62, explicitly attributed to
#       "l'integration des bases provinciales harmonisees".
#     * 30 October (N-0169): Ituri's confirmed deaths were taken from 3,436 to
#       3,750 in one day and THE STEP WAS SILENTLY WITHDRAWN the next day.
#     * 18 July (N-0065) revised DOWN.
#   Together with WHO's RRA v5 statement that probable deaths including
#   pre-declaration ones "are undergoing detailed Ministry of Health validation"
#   and that "this inclusion could increase the reported CFR", there is a real
#   several-hundred-death step of unknown sign and timing.  IT IS NOT PUT IN
#   THE MEAN - it is a discrete event - but the upper tail is left room for it.
#   ONE SMALL PIECE OF REASSURANCE MEASURED THIS WEEK: over the whole anchor
#   week the INSP cumulative chain contained EXACTLY ONE silent revision,
#   +1 case and +1 death at Wapinda, and every other transition reconciled to
#   the digit.  The series is a running sum, not a restated one - for now.

NB_SIZE_DEATHS = 125
#   Counting noise on deaths.  Larger than the case size (relatively less noisy)
#   because deaths are generated from a case path that already carries its own
#   noise.  Unchanged.

N_PATHS = 200000
SEED = 20261222

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.  The spec says explicitly that the
# regimes live on the REPORTED series and that reporting artefacts may change
# them, so THE STRIKE WEEK IS IN THE ESTIMATOR BY DESIGN, not by oversight.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509 503 453 456
#                                445 497 440 452 427
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
#              +0.007 -0.024 +0.111 -0.122 +0.027 -0.057
#   nested windows: 4wk -0.04285, 6wk -0.01153, 8wk -0.01374; mean -0.0227
#   THE CURRENT CASE REGIME IS A DECLINE OF 2.27 % PER WEEK, THREE TIMES LAST
#   RUN'S READ OF -0.75 %.  Rt proxy at a ~15-day serial interval:
#   exp(-0.0227 x 15/7) = 0.952.
#   *** THE THREE WINDOWS DISAGREE FAR MORE THAN LAST WEEK (-4.29 %, -1.15 %,
#   -1.37 %) AND THE REASON IS THE FOUR-WEEK WINDOW, which runs from the 497 of
#   28 November to the strike-suppressed 427.  The six- and eight-week windows,
#   which cannot be dominated by either, both read about -1.2 %/wk - WHICH IS
#   EXACTLY G_LONG.  The honest description is still an oscillation, but around
#   a level that has moved down from ~455 to ~440: the last four weeks are
#   497, 440, 452, 427, mean 454, range 70.
#
# NEW CONFIRMED DEATHS: 264 300 224 202 213 222 225 280 262 220 245 242 246
#                       276 266 245
#   nested windows: 4wk -0.00491, 6wk +0.01139, 8wk +0.01016; mean +0.0055
#   *** THE DEATH REGIME HAS GONE FLAT, AND THAT IS THE LARGEST SINGLE CHANGE
#   IN THIS DELIVERABLE.  Last run it read +2.68 %/wk with EVERY window
#   positive and the four-week window at +3.99 %.  THE FOUR-WEEK WINDOW HAS
#   CROSSED ZERO to -0.49 %, because the two highest weeks since September
#   (276, 266) have rolled out and been replaced by 245.  Rt proxy:
#   exp(+0.0055 x 15/7) = 1.012.
#   THE TWO METRICS HAVE CONVERGED FROM A 3.4-POINT GAP TO A 2.8-POINT ONE,
#   and more importantly BOTH NOW STRADDLE OR SIT BELOW ZERO rather than
#   pointing in opposite directions.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # -0.0227
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0055
#   G_NOW is the three-window mean, the same estimator the classification band
#   is built around, so "continued trend" means "continues at the rate the
#   nested windows jointly say it is running at".

def _trend_band():
    """TREND_BAND, recomputed by the unchanged formula rather than chosen.

    The four-way mean of two measures, per metric, of how well the current
    regime is known: 2 standard deviations across the three nested window
    slopes, and 2 standard errors of the six-week log-linear fit.
    """
    parts = []
    for m in ("cases", "deaths"):
        ws = [SLOPES[m][w] for w in (4, 6, 8)]
        mu = sum(ws) / 3.0
        sd = math.sqrt(sum((w - mu) ** 2 for w in ws) / 2.0)
        parts.append(2.0 * sd)
        parts.append(2.0 * SLOPE_SE[m][6])
    return round(sum(parts) / len(parts), 4)


TREND_BAND = _trend_band()
#   -> 0.0263, UP from 0.0247.  The four components are
#       2 sd across the three nested windows:  cases 0.0350, deaths 0.0182
#       2 se of the 6-week log-linear fit:     cases 0.0250, deaths 0.0268
#   AND THE TWO METRICS HAVE SWAPPED PLACES INSIDE IT.  Last run the DEATH
#   windows disagreed most (0.0418) and the case windows least (0.0146); this
#   run the CASE windows disagree most (0.0350) and the death windows least
#   (0.0182).  That swap is the strike week entering the four-week case
#   window.  ONE SHARED BAND IS USED because the spec asks for one
#   classification rule, and the consequence is flagged: a wider band makes
#   `continued_trend` a LARGER target, so this run publishes LESS probability
#   on substantial change than the same path spread would have produced last
#   run.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1131   band(2) 0.0821   band(3) 0.0687   band(4) 0.0609
#   HELD.  If anything the anchor week argues for raising it - a documented
#   stoppage moved one week by 3-11 % - but SIGMA_OBS is the parameter that
#   protects `continued_trend` from exactly that kind of noise, and raising it
#   after the noise has been observed would be fitting the band to the event.

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region ESCAPES the continued-trend region.
#   WHAT THAT PRODUCES THIS RUN, derived and not excused:
#     CASES.  G_NOW is -0.0227, so the continued-trend region at horizon h is
#     |r - h x (-0.0227)| <= h x band(h).  At h=1 that is [-0.1358, +0.0904],
#     which does NOT contain the whole of |r| <= 0.10: a sliver from +0.0904 to
#     +0.100 escapes on the UP side, so `plateau` is small but NON-ZERO at +1
#     for the first time in several runs.  At h=2,3,4 the region widens faster
#     than the plateau band and `plateau` returns to 0.00.
#     DEATHS.  G_NOW is +0.0055, essentially zero, so the continued-trend
#     region is centred on zero at every horizon and CONTAINS the whole plateau
#     region.  `plateau` IS EXACTLY 0.00 AT ALL FOUR HORIZONS - which is the
#     right answer: when the current trend IS flat, a flat outcome is
#     CONTINUATION of that trend, not a change of regime.  Last run it was the
#     cases that had the structural zero and the deaths that had the sliver;
#     the convergence of the two metrics has swapped them.
#   The spec's "up-then-down" paths are still captured - they are classified on
#   the NET endpoint change, which for such a path is near zero, and near zero
#   is inside `continued_trend` for deaths and either the plateau sliver or
#   `reacceleration` for cases.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed -
# 15 imported from DRC and 5 locally acquired - plus 1 probable, and 2 deaths).
# *** A DATE THIS SERIES HAD WRONG AND CORRECTS HERE: the previous runs dated
# the closure to July 2026, which was the UGANDAN MINISTRY OF HEALTH's own
# declaration of 28 July.  WHO AND AFRICA CDC DECLARED IT OVER ON 27 AUGUST
# 2026, and that is the date WHO, ECDC, the US CDC and every tracker use.  The
# quantity this deliverable actually uses is time since the LAST CONFIRMED CASE
# (21 June 2026), which is unaffected: 21 June to 19 December is 181 days,
# TWENTY-SIX CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through the outbreak's
# largest weeks.
WEEKS_NEIGHBOUR_ZERO = 26
# Re-verified for this window against the US CDC situation summary (updated
# 21 December, counts to 19 December), ECDC's update of 17 December (data to
# 15 December) and WHO DON636 (18 December).  EVERY ONE lists the same five
# entries - DRC, Kenya, Nigeria, Uganda (Ended) and France - and NO NEIGHBOUR
# APPEARS IN ANY OF THEM.  NO SUSPECTED, ALERT OR CONFIRMED BDBV CASE WAS
# REPORTED IN ANY NEIGHBOUR BETWEEN 1 NOVEMBER AND THIS CUTOFF.  The non-DRC
# block has been FROZEN AT 31 CASES AND 4 DEATHS for two consecutive weeks.
#
# THE TWO NON-NEIGHBOUR EPISODES:
#   * NIGERIA WAS DECLARED EBOLA-FREE ON 7 DECEMBER 2026 after 42 days.  One
#     imported case, 62 contacts, ZERO secondary cases.  *** A CORRECTION: its
#     exposure was UGANDA-LINKED (the patient arrived from Uganda on
#     3 October), not a direct DRC importation, so it is weaker evidence about
#     DRC-origin importation than previous runs implied.
#   * KENYA: 9 confirmed / 2 deaths from one chain (index 6 October, a
#     traveller from DRC via Entebbe); last case 19 October; all contacts
#     completed quarantine by 11 November; THE DECLARATION IS DUE 23 DECEMBER
#     2026 - INSIDE THIS RUN'S +1 WEEK - AND HAS NOT HAPPENED.  Kenya is still
#     listed as active by WHO AFRO and by the US CDC on 21 December.
#   * EU/EEA: four cases linked to DRC, all healthcare or humanitarian workers.
#   TOGETHER THESE REMAIN THE STRONGEST ARGUMENT FOR KEEPING `local_transmission`
#   WELL BELOW `imported_case`: both importations into BDBV-naive countries
#   were detected and contained, one with no secondary case at all.
#
# WHAT THE QUANTITATIVE LITERATURE SAYS:
#   * Fanelli, Parino et al., "Risk of Ebola Bundibugyo importation and
#     readiness gaps across African countries", NATURE HEALTH 1:1556-1566,
#     published 1 December 2026, DOI 10.1038/s44360-026-00217-8.
#       - NEIGHBOURING COUNTRIES = 73 % OF CONTINENTAL IMPORTATION RISK;
#         11 high-risk countries account for 93 %.
#       - SOUTH SUDAN IS THE SINGLE HIGHEST-RISK OF 46 COUNTRIES.
#       - "All countries directly bordering DRC were classified as high risk,
#         EXCEPT THE REPUBLIC OF THE CONGO at low risk".
#       - UGANDA IS EXCLUDED AS A DESTINATION because its outbreak was over, so
#         THE PAPER GIVES NO UGANDA NUMBER.
#       - Readiness placement: South Sudan low HSC / intermediate-to-low EPR;
#         CAR low on both; Burundi intermediate-to-low HSC / low EPR; Rwanda
#         and Angola intermediate; Tanzania and Zambia HIGH on both.
#     *** THREE CAVEATS THAT CAP HOW MUCH THIS RUN LEANS ON IT, re-verified:
#         it is CALIBRATED ON CASES THROUGH 22 AUGUST 2026, i.e. BEFORE the
#         Nord-Kivu takeover; IT PUBLISHES NO PER-COUNTRY PROBABILITIES AT ALL,
#         only rank order and quartiles (the article is SSO-gated and the open
#         summary carries only the 73 %/93 % aggregates); and its ranking is
#         driven by AGGREGATE land mobility with DRC as a whole, which is why
#         it puts Zambia third on a frontier 1,500 km from any affected zone.
#   * WHO AFRO'S OWN IMPORTATION PROBABILITY FOR SOUTH SUDAN IS 99 %
#     (October 2026), up from 67 % (June 2026) - RE-VERIFIED THIS RUN against
#     the AFRO page of 12 November 2026.  It is the ONLY numeric country-level
#     importation probability WHO has published for any country, and it is a
#     cumulative, open-ended probability rather than a four-week one, so it
#     CANNOT be used as a hazard directly.
#     https://afro.who.int/countries/south-sudan/news/first-case-who-helps-
#     south-sudan-prepare-ebola-bundibugyo-virus-disease
#   * The Lancet Infect Dis recalibrated stochastic model (25 June 2026):
#     12-week importation probabilities Uganda 94.2 %, South Sudan 69.3 %,
#     Rwanda 8.6 %, Burundi 2.0 %.  thelancet.com returned HTTP 403 AGAIN this
#     week, so these four figures remain SECOND-HAND and are flagged as such.
#   * WHO's Q3 2026 BVD-readiness scores (29 August, still the only published
#     country-by-country numbers, NOT refreshed - re-checked): Rwanda 94 %,
#     Zambia 70 %, South Sudan 65 % (revised to 72.5 % at end-October by WHO
#     AFRO), Angola 64 %, Tanzania 53 %, Republic of the Congo 50 %, CAR 38 %,
#     Burundi NO DATA, Uganda not assessed.  THEY ARE NOW FOUR MONTHS OLD.
#   * WHO AFRO Q4 2026 readiness (SitRep 30, data to 6 December): 34 of 47
#     countries assessed (72 %), ALL-MEMBER-STATE AVERAGE 64 %, up from 55 %
#     in Q2 and Q3, with countries "recategorised by priority based on regional
#     cross-border risk modelling" - BUT THE RECATEGORISATION ITSELF IS NOT
#     PUBLISHED, so it cannot be used to differentiate the nine.
# *** THE ADMINISTRATIVE RISK PICTURE IS UNCHANGED AND STILL UNDIFFERENTIATED.
#     WHO's Rapid Risk Assessment v5 (assessed 17 November, published
#     25 November) remains current - NO v6 EXISTS - and places ALL NINE
#     NEIGHBOURS IN THE SAME "HIGH" BUCKET.
#     *** BUT THIS RUN HAS ONE NEW, GENUINELY DIFFERENTIATING WHO SOURCE: THE
#     CONTINENTAL PLAN'S COUNTRY-OFFICE BUDGET OF 18 DECEMBER (section 2e).
#     WHO put US$5.2m each into CAR and South Sudan, US$5.0m into Uganda,
#     US$3.6m into the Republic of the Congo, and NAMED NO OTHER NEIGHBOUR.
#     That is WHO spending its own money against its own ranking, which is
#     better evidence than a risk table that calls nine countries "high".  The
#     hazard ordering below matches it for the four named countries.
#
# *** HOW THE DRC TRAJECTORY ENTERS EACH NEIGHBOUR, which is the spec's
# *** explicit requirement and is answered province by province from the SAME
# *** zone deltas Numbers and Turning points use:
#     UGANDA        <- Nord-Kivu corridor: 287 cases (67.2 % of the national
#                      week), 41.0/day against 38.6, R_t 1.0518, P(R>1) 0.593.
#                      MUTWANGA, THE MPONDWE BORDER ZONE, WENT +25 -> +45.
#                      Uganda-facing Ituri (Aru/Ariwara/Aungba/Logo/Mahagi/
#                      Tchomia) took ONE case.
#     SOUTH SUDAN   <- Haut-Uele: 6 cases (was 11), R_t 0.7802, P(R>1) 0.212;
#                      Watsa +4 is still the province's growth point; the two
#                      zones ON the border, Dungu and Gombari, took ZERO for a
#                      THIRD consecutive week.
#     CAR           <- Nord-Ubangi/Bas-Uele/Sud-Ubangi: ZERO genuine cases (the
#                      one movement was the Wapinda RESTATEMENT); Bas-Uele
#                      R_t 0.6524, the lowest of the eight.
#     RWANDA        <- Rwanda-facing Nord-Kivu (Kibirizi/Goma/Kayna/Alimbongo):
#                      ZERO; the Butembo-Lubero axis 60 (was 70); Sud-Kivu
#                      R_t 0.7567 and zero cases.
#     RoC           <- Tshopo: ZERO (Makiso-Kisangani frozen at 50),
#                      R_t 0.7135, P(R>1) 0.094.
#     BURUNDI       <- Sud-Kivu: ZERO, transmission interrupted, past 42 days.
#     TANZANIA/ZAMBIA/ANGOLA <- no affected province adjoins any of them.
#   THE PATTERN IS THE POINT: EVERY BORDER EXCEPT UGANDA'S WENT QUIETER THIS
#   WEEK, AND UGANDA'S GOT LOUDER.  Six of the nine hazards are trimmed, one is
#   raised, and the raise is larger than all six trims together.

# ---------------------------------------------------------------------------
# 5b. MECHANICS AND THE PER-NEIGHBOUR HAZARDS.
EXPOSURE_ELASTICITY = 0.60
#   Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  That shared driver is the dependence
#   assumption behind ANY_NEIGHBOUR, which is computed as the path-fraction with
#   at least one neighbour event rather than from an independence product.
#   CUT 0.65 -> 0.60.  The national total and the border-facing corridor have
#   now moved at very different rates for THREE consecutive weeks, and THIS
#   WEEK THEY MOVED IN OPPOSITE DIRECTIONS: the nation -5.5 %, the corridor
#   +6.3 %, with the corridor's share going 59.7 % -> 67.2 %.  A national case
#   path is therefore a progressively weaker proxy for border exposure, and the
#   elasticity that links them is cut a third time.  IT IS NOT CUT TO ZERO
#   because the correlation is still positive over longer windows and because
#   zero would remove the only mechanism that makes the neighbours dependent.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~14-15 days, and epiforecasts' generation-interval mean is
#   12.87-16.08 days at 90 %) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case 14 October) and with Nigeria, where no locally acquired case
#   ever occurred and all 62 contacts cleared 21 days.

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0570 -> 0.0605, RAISED 6.1 %, AND MUTWANGA IS THE REASON.
    #    MUTWANGA WENT FROM +25 TO +45 CASES IN ONE WEEK (+80 %), WITH 26
    #    DEATHS ON 45 CASES, AND MUTWANGA IS THE MPONDWE/KASINDI CROSSING.
    #    N-0219 singles it out by name: Mutwanga supplied 9 of the day's 28
    #    community deaths (32.1 %), the highest share of any zone.  Around it:
    #      * The twelve corridor zones took 287 of 427 cases = 67.2 % of the
    #        national week, 41.0/day against 38.6, AND ALL OF NORD-KIVU'S
    #        GROWTH for a second week - Biena, Goma, Kayna, Kibirizi, Alimbongo
    #        and Manguredjipa were all unchanged.
    #      * BENI alone added 113 cases and 75 deaths (26.5 % of the national
    #        week) at a cumulative CFR of 65.4 %; the IRC called it the new
    #        epicentre on 16 December.  OICHA went +22 -> +30.
    #      * epiforecasts puts NORD-KIVU at R_t 1.0518 with P(R>1) = 0.593,
    #        ITS ONLY ABOVE-ONE PROVINCE, against Ituri at 0.8715 / 0.257.
    #      * The national total FELL 5.5 % while this corridor ROSE 6.3 %.
    #    WHAT HOLDS THE RAISE TO 6 % AND NOT 25 %:
    #    (a) THE FORMAL BORDER REMAINS RESTRICTED.  Cross-border movement with
    #        DRC was suspended by Uganda's National Ebola Response Task Force on
    #        27 May 2026 and since then only cargo moves, under screening; cross-
    #        border markets and public transport are suspended.
    #    (b) UGANDA RESTATED ITS POSITION FROM THE CROSSING ITSELF ON OR ABOUT
    #        20 DECEMBER: NTV Uganda, reporting from Mpondwe in Kasese, quotes
    #        the Ministry of Health saying Uganda has NO Ebola cases and that
    #        border security and screening have been STRENGTHENED.  That is the
    #        most recent Uganda-side statement that exists and it is INSIDE this
    #        run's window.
    #    (c) THE LAKE ALBERT / WEST NILE CHANNEL IS STILL ALMOST SILENT.  The
    #        six Uganda-facing ITURI zones took ONE case between them (Ariwara),
    #        against zero last week.
    #    (d) TWENTY-SIX CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, now through the
    #        corridor's two strongest weeks.
    #    AGAINST (a)-(d): the ~32 porous footpath crossings beside the closed
    #    Mpondwe post, ~670,240 DRC refugees already in Uganda, Mpondwe market
    #    drawing up to ~20,000 people on market days, Kasese's 54 km of porous
    #    border, Nord-Kivu's OWN point-of-control network ON STRIKE SINCE
    #    14 DECEMBER with report completeness at 60.9 % (i.e. the DRC-side
    #    screening that would catch an outbound traveller is degraded exactly
    #    now), and UGANDA OPERATING THREE EBOLA TREATMENT UNITS INSIDE DRC -
    #    Aru, Kasenyi/Tchomia and Butembo - with more than 120 Ugandan personnel
    #    rotating home.  WHO has also publicly called for the Ebola-related
    #    travel restrictions on Uganda to be LIFTED, which is a live downside
    #    risk to (a).
    #    LEVEL CHECK: 0.0605/week gives P(import by +4) about 0.216, and at
    #    twenty-six weeks of observed zero, exp(-26 x 0.0605) = 0.207 - the
    #    observed record remains consistent with this hazard, though less
    #    comfortably than at 0.0570.
    "Uganda": 0.0605,

    # 2. SOUTH SUDAN - 0.0228 -> 0.0222, TRIMMED 2.6 %, AND THE TRIM IS SMALL
    #    FOR THE SAME REASON IT WAS ZERO LAST WEEK.
    #    THE ARITHMETIC SAYS CUT: Haut-Uele fell again, 11 -> 6 cases and
    #    2 -> 2 deaths; DUNGU AND GOMBARI, THE TWO ZONES PHYSICALLY ON THE
    #    BORDER, REPORTED ZERO FOR A THIRD CONSECUTIVE WEEK; epiforecasts puts
    #    Haut-Uele at R_t 0.7802 with P(R>1) = 0.212; and 89,693 travellers
    #    were screened at Haut-Uele points of entry on the anchor day (97 %)
    #    WITH ZERO ALERTS.
    #    THREE THINGS KEEP THE TRIM TO 2.6 %:
    #      * WHO AFRO'S OWN IMPORTATION PROBABILITY FOR SOUTH SUDAN IS 99 %,
    #        the highest formal country-level number in this deliverable.
    #      * WHO PUT US$5.2 MILLION INTO ITS SOUTH SUDAN COUNTRY OFFICE ON
    #        18 DECEMBER, equal-highest of any preparedness country.
    #      * WATSA IS STILL THE PROVINCE'S GROWTH POINT (+4, 31 -> 35, and one
    #        of its two deaths), and the SSHAP/IDS cross-border brief
    #        (September 2026, DOI 10.19088/MHRN.2026.001) states that
    #        responders assume more people now TRANSIT SOUTH SUDAN TO REACH
    #        UGANDA because the direct border is shut - a pathway shift that is
    #        invisible in DRC's own zone table and that the Uganda raise above
    #        makes MORE relevant, not less.
    #    AGAINST: readiness 72.5 % at end-October; 76 cumulative alerts by
    #    30 October, ALL negative or discarded - a functioning alert pipeline,
    #    and the only neighbour that publishes one.  But the 19-24 October
    #    full-scale simulation concluded SOUTH SUDAN CAN DETECT BVD BUT CANNOT
    #    YET CONTAIN IT SAFELY, which is why its LOCAL_GIVEN_IMPORT stays high.
    "South Sudan": 0.0222,

    # 3. CENTRAL AFRICAN REPUBLIC - 0.0190 -> 0.0180, CUT 5.3 %, BECAUSE THE
    #    ONE THING THAT MOVED IN ITS FACING PROVINCES WAS A RESTATEMENT.
    #    Nord-Ubangi went 10/1 -> 11/2 and Tableau 2 puts the whole move in ZS
    #    Wapinda on 13 December WITH BOTH 24h COLUMNS READING ZERO - a
    #    retrospective correction, not a new case.  On INSP's own province
    #    countdown Nord-Ubangi stood at DAY 38 OF 42 at the anchor and clears on
    #    or about 23 DECEMBER, INSIDE THE +1 WEEK; Bas-Uele is at 71 days and
    #    Sud-Ubangi at 88.  Bas-Uele's R_t is 0.6524, the lowest of the eight
    #    provinces.
    #    WHY THE CUT IS 5 % AND NOT 25 %:
    #      * WHO PUT US$5.2 MILLION INTO ITS CAR COUNTRY OFFICE ON 18 DECEMBER -
    #        EQUAL-HIGHEST WITH SOUTH SUDAN - and in mid-December deployed
    #        SEVEN EPIDEMIOLOGISTS to Mbomou and Haut-Mbomou, with a treatment
    #        centre planned at Bema and isolation tents at Ouango.  WHO is
    #        spending against this risk right now; a zero week does not cancel
    #        that.
    #      * CAR is the LOWEST-SCORED NEIGHBOUR on WHO's readiness table (38 %)
    #        with a >1,500 km largely unmonitored river frontier, and WHO's
    #        RRA v5 names it for "particular attention".
    #      * NOTHING CAR-SPECIFIC HAD BEEN PUBLISHED SINCE 14 AUGUST UNTIL THE
    #        MID-DECEMBER DEPLOYMENT.  A zero you cannot observe is weak
    #        evidence, and the cut is small for that reason as much as any.
    "Central African Republic": 0.0180,

    # 4. RWANDA - 0.0124 -> 0.0120, CUT 3.2 %, AND THE BIGGEST EVIDENCE GAP IN
    #    THIS DELIVERABLE HAS PARTLY CLOSED.
    #    THE DRC SIDE WENT QUIETER: the Butembo-Lubero-Kanyabayonga axis took 60
    #    cases against 70; the four Rwanda-facing zones took ZERO; KIBIRIZI IS
    #    STILL FROZEN AT ONE CASE AND ONE DEATH FIVE WEEKS after it opened; Goma
    #    is still at 1 cumulative; Sud-Kivu has 3 cases in the whole outbreak,
    #    is past 42 days, and epiforecasts gives it R_t 0.7567.
    #    *** AND THE GAP CLOSES: UNICEF RWANDA PUBLISHED A PREPAREDNESS PIECE ON
    #    14 DECEMBER 2026 - the first Rwanda-specific operational reporting
    #    since July.  It documents screening of ALL travellers arriving from or
    #    transiting DRC (travel history, fever and symptom checks, hand
    #    hygiene), a quarantine site identified and equipped at RUBAVU
    #    COMMUNITY CENTRE, IPC supplies reaching up to 10,000 people, a free
    #    114 hotline, and NO confirmed cases.  It names the Rubavu cross-border
    #    marketplace, a few hundred metres from the DRC border.
    #    https://www.unicef.org/rwanda/stories/ready-it-begins-ebola-
    #    preparedness-rwanda
    #    Rwanda also remains the best-prepared neighbour: WHO Q3 readiness 94 %,
    #    the Katuna/Gatuna joint simulation with Uganda of 10-12 November
    #    (explicitly on Bundibugyo, and WHO AFRO confirms a FULL-SCALE exercise
    #    there), and the 2024 Marburg containment record.
    #    *** TWO THINGS STILL CANNOT BE ASSESSED, BOTH NAMED:
    #    (i) GOMA AND RUTSHURU ARE UNDER AFC/M23 ADMINISTRATION and the Kibirizi
    #        case was confirmed by a laboratory in M23-held territory, so
    #        "Kibirizi is still one case" is weaker evidence than the same
    #        statement would be anywhere else.
    #    (ii) THE CURRENT STATUS OF THE GOMA-GISENYI CROSSING IS STILL UNKNOWN.
    #        Rwanda reportedly closed it in May 2026 and no December source
    #        confirms whether that closure stands.  BUKAVU-CYANGUGU: NOTHING
    #        FOUND AT ALL, at any date.
    #    *** AND THE SOURCES STILL DISAGREE SHARPLY: the Nature Health gravity
    #    model ranks Rwanda SECOND of 46 countries on the pre-closure
    #    Goma-Gisenyi volume (~80,000 people/day); the Lancet ID hazard model,
    #    anchored on proximity to the active chains, puts it at 8.6 % over
    #    twelve weeks.  GOMA IS ~350 KM SOUTH OF BENI, so this file weights the
    #    Lancet framing and says so.  WHO NAMED NO RWANDA ALLOCATION IN ITS
    #    18 DECEMBER CONTINENTAL BUDGET, which is weak corroboration of the
    #    lower reading.
    "Rwanda": 0.0120,

    # 5. REPUBLIC OF THE CONGO - 0.0088 -> 0.0085, CUT 3.4 %, FOR A FULLY
    #    DORMANT TSHOPO.  Makiso-Kisangani is FROZEN AT 50 CASES - its single
    #    9 December case was the province's only movement in a fortnight - and
    #    Tshopo took ZERO cases and ZERO deaths across all eight days, at
    #    R_t 0.7135 with P(R>1) = 0.094.  Sud-Ubangi is at 88 days clear and a
    #    joint mission has been deployed to activate the BOYADEMELE control
    #    point.  38,762 travellers were screened in Tshopo on the anchor day
    #    (99.1 %), with two Makiso-Kisangani alerts, one invalidated and one
    #    referred.
    #    THE EVIDENCE BASE REMAINS THE THINNEST OF THE NINE: NOTHING
    #    RoC-SPECIFIC HAS BEEN PUBLISHED SINCE 1 JULY 2026 - searched again.
    #    What exists from then: screening at Brazzaville Beach port
    #    (08:00-16:00 only) and Maya-Maya airport, isolation capacity at the
    #    university and military hospitals, 55 health workers trained.
    #    THE SOURCE CONTRADICTION IS THE SHARPEST IN THIS FILE AND IS NOT
    #    RESOLVED: WHO names the Republic of the Congo for "particular
    #    attention" because of heavy Brazzaville-Kinshasa travel AND GAVE IT
    #    US$3.6 MILLION ON 18 DECEMBER, while the Nature Health paper
    #    classifies it LOW RISK - the ONLY neighbour so classified.  WHO'S OWN
    #    ALLOCATION IS THE SMALLEST IT NAMED, which is itself a ranking: WHO
    #    puts it fourth of the four neighbours it funded.  This file sits near
    #    the Nature Health reading and prices a dormant Tshopo.
    "Republic of the Congo": 0.0085,

    # 6. BURUNDI - 0.0070 -> 0.0068 -> 0.0066, trimmed 2.9 % for elapsed zero.
    #    Its DRC-facing province is Sud-Kivu, which stands at 3 cumulative
    #    cases, took ZERO again, is one of the four provinces WHO says has
    #    INTERRUPTED TRANSMISSION, and carries R_t 0.7567.  The Nord-Kivu front
    #    at Beni is ~400-500 km away by road through Bukavu and Uvira.
    #    The >156,000 people displaced from the Plaine de la Ruzizi since
    #    20 November - the Uvira hinterland next to the Gatumba crossing -
    #    remain the one movement argument, and they are moving WITHIN a province
    #    that has three cases in seven months.
    #    BURUNDI REMAINS THE CLEAREST INTER-SOURCE CONTRADICTION OF THE NINE:
    #    Nature Health places it in the HIGH quartile with low EPR, while the
    #    Lancet ID model put it at 2.0 % over twelve weeks, the lowest of the
    #    four it covered.  WHO HAS NO READINESS SCORE FOR BURUNDI AT ALL - the
    #    only such gap - AND NAMED NO BURUNDI ALLOCATION ON 18 DECEMBER.
    #    Preparedness is funded (~US$2m CERF, GBP 800,000 from the UK, thermal
    #    scanners at Bujumbura airport, a Gatumba simulation) but unmeasured,
    #    and NOTHING BURUNDI-SPECIFIC HAS BEEN PUBLISHED SINCE AUGUST 2026.
    "Burundi": 0.0066,

    # 7. TANZANIA - 0.0041 -> 0.0040, trimmed for elapsed zero only.
    #    Lake Tanganyika frontier, no land crossing; the DRC provinces facing it
    #    (Tanganyika, Haut-Katanga) are NOT among the eight affected, and the
    #    nearest affected zone, Miti-Murhesa in Sud-Kivu, is dormant and ~250 km
    #    north of Kalemie by lake.  The crossings in its preparedness record -
    #    Tunduma, Mutukula, Kabanga-Kobero - face Zambia, Uganda and Burundi,
    #    NOT DRC.  Since May 2026 travellers from DRC or Uganda must complete a
    #    digital screening questionnaire before arrival, and ECSA-HC is rolling
    #    out harmonised screening with 21-day contact tracking.  Nature Health
    #    scores it HIGH on both readiness indicators while WHO's Q3 table gives
    #    it 53 %, second-lowest of the nine - a disagreement about capacity that
    #    this file resolves in favour of geography, since neither affects a
    #    frontier with no affected province behind it.  No Tanzania-specific
    #    update since September 2026; not named in WHO's 18 December budget.
    "Tanzania": 0.0040,

    # 8. ZAMBIA - 0.0025 -> 0.0024, trimmed for elapsed zero only.
    #    NO AFFECTED HEALTH ZONE WITHIN ~1,200-1,500 km: Haut-Katanga, Lualaba
    #    and Tanganyika are unaffected and no confirmed BDBV case has ever been
    #    reported in any Katanga-region province.  Its exposure is the
    #    Kasumbalesa/Sakania copper corridor - high-volume for trade and
    #    epidemiologically remote - plus Kashiba, Mokambo, Jimbe and Chembe,
    #    with six bordering provinces prioritised.  WHO readiness 70 %, second
    #    highest of the nine; four Q3 alerts, all negative.  Zambia has NEVER
    #    recorded a confirmed EVD case.  The Nature Health paper ranks it THIRD
    #    on static importation risk, driven by aggregate connectivity to DRC as
    #    a whole rather than to the affected provinces; this file weights the
    #    geography, and says so.  Not named in WHO's 18 December budget.
    "Zambia": 0.0024,

    # 9. ANGOLA - 0.0021, HELD EXACTLY, FOR THE FIFTH RUN RUNNING.
    #    A 2,511 km border with DRC but none of it adjoining an affected
    #    province; the nearest affected zone is >1,800 km away and Kinshasa is
    #    not among the eight affected provinces.  Its exposure is essentially
    #    the Luanda-Kinshasa air link.  WHO readiness 64 %.
    #    NO ANGOLA-SPECIFIC UPDATE OF ANY KIND EXISTS AFTER JULY 2026 - searched
    #    again for this run and confirmed: no MoH source, no named crossing, no
    #    alert data, no screening volumes, and no WHO allocation.  The hazard is
    #    held at its floor BECAUSE THE ABSENCE IS OF INFORMATION, NOT OF RISK:
    #    it is not trimmed for elapsed zero, because a zero you cannot observe
    #    is not evidence.
    "Angola": 0.0021,
}

LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones best able to hold it.
    #
    # TWO VALUES MOVE THIS RUN AND SEVEN ARE HELD.  The principle the previous
    # run established is applied again - a clock running is not a new fact, and
    # KENYA'S DECLARATION IS STILL ONLY DUE (23 December), NOT MADE - so nothing
    # moves on aggregate news.  The two that move have dated, country-specific
    # operational evidence published inside this window:
    "Central African Republic": 0.62,   # 0.63 -> 0.62: SEVEN WHO EPIDEMIOLOGISTS
    #   deployed to Mbomou and Haut-Mbomou in mid-December, a treatment centre
    #   planned at Bema and isolation tents at Ouango.  Still the lowest-scored
    #   neighbour on readiness (38 %) and still first in this table.
    "South Sudan": 0.58,                # held: "can detect but cannot yet
    #   contain safely" (19-24 October full-scale exercise) is the most recent
    #   assessment and nothing has superseded it.
    "Burundi": 0.56,                    # held: low EPR, lab and HR gaps, NO WHO
    #   score, nothing published since August.
    "Republic of the Congo": 0.53,      # held: WHO readiness 50 %, thinnest
    #   evidence base, nothing published since 1 July.
    "Angola": 0.45,                     # held: WHO readiness 64 %, intermediate.
    "Uganda": 0.37,                     # held: 21-day quarantine regime,
    #   restricted border, and a 20-case record in which 5 of 20 were locally
    #   acquired - i.e. it HAS contained before, twice.
    "Rwanda": 0.34,                     # 0.35 -> 0.34: UNICEF documents an
    #   equipped quarantine site at Rubavu, screening of all DRC arrivals and a
    #   free hotline, published 14 December - the first operational detail since
    #   July, and it is all on the containment side.
    "Zambia": 0.33,                     # held: WHO readiness 70 %, strong
    #   capacity, ECSA-HC harmonised screening with 21-day contact tracking.
    "Tanzania": 0.33,                   # held: strong capacity, screened lake
    #   port, pre-arrival digital screening since May.
    # COUNTER-EVIDENCE CARRIED RATHER THAN NETTED: the Uganda-Rwanda joint
    # simulation of 10-12 November FOUND REAL GAPS - officials lacked direct
    # contact details for their counterparts across the border, and evacuation,
    # sample collection and sample preservation all remain problems.  Those two
    # are already the lowest in the table and are not raised for it.
}
# DRIVERS THAT COULD NOT BE ASSESSED FOR THIS DELIVERABLE, named because the
# spec asks for them:
#   * NO PER-COUNTRY NUMERIC IMPORTATION PROBABILITY IN A STATED WINDOW EXISTS
#     for eight of the nine.  The Nature Health article is SSO-gated and its
#     open summary publishes only the 73 %/93 % aggregates and quartile
#     placements; percentages must not be attributed to it.  WHO AFRO's 99 %
#     for South Sudan is the sole exception and is open-ended.  The Lancet ID
#     per-country probabilities are a June 2026 recalibration and its page
#     returned 403 again.
#   * THE CURRENT OPEN/CLOSED STATUS OF MPONDWE-KASINDI AND OF GOMA-GISENYI.
#     Both were restricted in May 2026; the most recent Uganda-side statement
#     (NTV, ~20 December) says measures were "strengthened" but does NOT say
#     whether general passage has resumed, and no December source addresses
#     Goma-Gisenyi at all.  THIS IS THE MOST CONSEQUENTIAL REMAINING GAP, and
#     it bears directly on the one hazard this run raised.
#   * CURRENT CROSSING VOLUMES for November-December 2026 at Kasindi-Mpondwe,
#     Bunagana, Mahagi/Goli, Aru/Arua or the Grande Barriere.  IOM's DTM flow
#     monitoring covers eight DRC-Uganda crossings but the newest retrievable
#     report is 15-24 May 2026.  (DRC-SIDE throughput IS published daily and is
#     used above: Ituri 154,774 and Nord-Kivu 67,382 travellers on 19 December.)
#   * REFUGEE ARRIVALS into Uganda, South Sudan, Rwanda or Burundi for
#     November-December 2026.  The newest UNHCR regional figures are 30 June /
#     31 July 2026.  The >260,000 newly displaced in Nord-Kivu and Ituri this
#     autumn is INTERNAL displacement; no evidence of a corresponding
#     cross-border surge was found, and its absence is a gap, not a finding.
#   * NO PER-NEIGHBOUR SCREENING OR ALERT COUNTS for November-December 2026
#     except South Sudan's (to 30 October).
#   * SURVEILLANCE QUALITY INSIDE M23-ADMINISTERED TERRITORY (Goma, Rutshuru,
#     Kibirizi).
#   * NO NATIONAL EPIDEMIC-INTELLIGENCE BULLETIN from Rwanda, Burundi,
#     Tanzania, Zambia or Angola for October-December 2026 could be found at
#     all.  Angola, the Republic of the Congo and Burundi have NOTHING dated
#     after August; Rwanda now has the 14 December UNICEF piece and CAR the
#     mid-December WHO deployment, which is why those two moved.
#   * WHO'S Q4 PRIORITY RECATEGORISATION IS REFERENCED BUT NOT PUBLISHED, so
#     the only WHO differentiation available is the 18 December budget.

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
    "cases":  (0.385, 0.232, 0.660),
    "deaths": (0.510, 0.330, 0.785),
}
#   *** BOTH MEDIANS ARE CUT, REVERSING LAST RUN'S RAISE, AND THE REVERSAL IS
#   *** FORCED BY THE SAME INDICATORS THAT DROVE THE RAISE - ALL FOUR OF WHICH
#   *** MOVED BACK THE OTHER WAY.  The previous run made the first raise in
#   this series on measured detection improvement.  One week later:
#       indicator                        w/e 5 Dec  w/e 12 Dec  w/e 19 Dec
#       Nord-Kivu new-sample positivity    0.194      0.067       0.140
#         (anchor-day value; week mean this week 0.137)
#       post-mortem share of new cases     0.391      0.347       0.370
#       community share of deaths          0.623      0.590       0.648
#       contact follow-up (week mean)      0.809      0.809       0.761
#   THE RAISE IS GIVEN BACK ON CASES AND MORE THAN GIVEN BACK ON DEATHS.
#
#   CASES: MEDIAN 0.395 -> 0.385, band 0.240-0.645 -> 0.232-0.660.
#     WHAT MOVED THE MEDIAN DOWN, all primary and all from the anchor week:
#       * NORD-KIVU'S NEW-SAMPLE POSITIVITY WENT 6.7 % -> 14.0 % ON A LARGER
#         SAMPLE COUNT (2,182 analysed against 1,792).  Last run called the
#         collapse from 19.4 % to 6.7 % "the clearest single indicator of a net
#         catching up with its epidemic that this deliverable has ever had".
#         It was a one-week value and it did not hold.  THE LESSON IS RECORDED:
#         a single anchor-day positivity is a noisy statistic, and this run
#         uses the WEEK MEAN (13.7 %) as well as the endpoint.
#       * THE POST-MORTEM SHARE OF CASES ROSE 34.7 % -> 37.0 %, and WHO AFRO
#         constructs the identical indicator and calls a rise in it "A
#         DETERIORATION OF CASE DETECTION THAT IS INDEPENDENT OF THE QUALITY OF
#         CARE IN TREATMENT CENTRES".  AFRO's own series is wk47 35 %, wk48
#         33 %, wk49 41 %; this file's continuation is 34.7 % then 37.0 %.
#       * CONTACT FOLLOW-UP FELL 4.85 POINTS, with a 73.5 % trough, during a
#         strike WHO names in DON636.
#       * ONLY 49.1 % OF INVESTIGATED SUSPECTS WERE ISOLATED WITHIN 24 HOURS
#         and only 79.6 % of validated suspects were investigated at all on the
#         anchor day - about 91 validated suspects left uninvestigated in one
#         day.
#       * *** A COMPOSITION EFFECT THAT IS NEW AND MEASURED: epiforecasts fits
#         NORD-KIVU'S RELATIVE ASCERTAINMENT AT 0.830 AGAINST ITURI'S 0.977,
#         i.e. Nord-Kivu detects about 15 % worse - AND NORD-KIVU'S SHARE OF
#         THE EPIDEMIC WENT 59.7 % -> 67.2 % IN ONE WEEK.  Holding both
#         provinces fixed, that shift alone cuts national ascertainment by
#         about 1.2 %.  This is the first run in which the national reporting
#         rate falls for a reason that requires NO deterioration anywhere.
#       * IRC, 16 December: APPROXIMATELY 45 % OF SURVEYED HOUSEHOLDS DELAY OR
#         AVOID CARE OUT OF FEAR.  This is the ONLY care-seeking survey figure
#         that exists for this outbreak, and it is the strongest direct
#         evidence of a large undetected denominator that this deliverable has
#         ever had.
#     WHY THE CUT IS ONLY 0.010, AND WHY THE UPPER BOUND RISES AT THE SAME TIME:
#       * THE MODEL EVIDENCE MOVED **UP**, NOT DOWN.  epiforecasts rebuilt, and
#         its `p_drc_national` - the national suspected-case ascertainment, the
#         closest published analogue to this quantity - now has a MEDIAN OF
#         0.5647 with a 30 % CrI of 0.510-0.617 and a 90 % CrI of 0.372-0.808.
#         Its onset-curve "median modelled ascertainment" is a different and
#         lower quantity, 90 % 0.263-0.548 and 30 % 0.359-0.434, which brackets
#         0.385 almost exactly.  THE SAME MODEL STILL SUPPORTS TWO READINGS
#         THAT DIFFER BY 0.18, and this run sits on the lower one while widening
#         the tail toward the higher one.
#       * ITS CUMULATIVE-INFECTION POSTERIOR IS 19,562-40,869 (90 %, median
#         28,054) against 13,210 confirmed, i.e. "about 1.5-3.1 times" -
#         A REPORTING FRACTION OF 0.32-0.68 FOR INFECTIONS.  Infections include
#         subclinical ones, so the rate for SYMPTOMATIC cases, which is what
#         this deliverable publishes, must be HIGHER than that range implies.
#       * *** AND THE HISTORICAL ANCHOR THIS SERIES WAS USING WAS WRONG IN THE
#         SAME DIRECTION (section 2e).  The only previous BDBV outbreak of any
#         size, Bundibugyo 2007, is now estimated at ABOUT 15 % UNDER-
#         ASCERTAINMENT (95 % CrI 2.7-31.7 %) with a serosurvey cross-check of
#         21 % of symptomatic infections unrecorded - a reporting rate near
#         0.79-0.85.  The 2018-2020 Nord-Kivu comparators are EWARS sensitivity
#         84.6 % and a Bayesian reconstruction with a fitted multiplier of
#         1.00.  NOTHING IN THE PUBLISHED RECORD SUPPORTS A FACTOR AS LARGE AS
#         THE 2.6x THIS FILE PUBLISHES.
#         WHY THIS RUN STILL PUBLISHES 0.385 RATHER THAN 0.6: Bundibugyo 2007
#         was 116 cases in one district with no armed conflict; this is 13,637
#         cases across eight provinces with 138 verified attacks on health
#         care, 45 % of households avoiding care, and 37 % of confirmed cases
#         first met as corpses.  AND THE 2018-2020 ZONE-LEVEL FIGURES ARE THE
#         WARNING, NOT THE REASSURANCE: EWARS sensitivity was 94.8 % in Beni
#         but 64.3 % IN OICHA AND 54.9 % IN MUTWANGA - the two zones that are
#         accelerating fastest right now.  A national average hides exactly the
#         heterogeneity that matters.
#         THE HONEST RESPONSE IS THE ASYMMETRIC BAND: hi90 goes 0.645 -> 0.660
#         so that epiforecasts' `p_drc_national` 30 % CrI and the BDBV-2007
#         anchor are inside the published distribution rather than outside it.
#     SIGNALS THAT COULD NOT BE ASSESSED: THE PROPORTION OF NEW CONFIRMED CASES
#     ARISING AMONG REGISTERED CONTACTS IS NOT PUBLISHED BY ANYONE - not INSP,
#     not WHO, not ECDC, not Africa CDC, not the hub - and it is the single most
#     informative missing indicator; no national count of contacts lost to
#     follow-up exists (only Beni's 1,341 over 72 hours); no serosurvey or
#     capture-recapture study exists for this outbreak; no laboratory turnaround
#     time is published anywhere; Africa CDC's own 30-40 % detection estimate
#     dates from 20 August and Africa CDC has published NO December weekly
#     report at all; the national positivity line is still absent from the
#     SitReps; and NO DECEMBER 2026 PREPRINT OR PAPER ON ASCERTAINMENT FOR THIS
#     OUTBREAK EXISTS - searched medRxiv, bioRxiv and the journals.
#
#   DEATHS: MEDIAN 0.525 -> 0.510, band 0.340-0.790 -> 0.330-0.785.
#     A LARGER CUT THAN CASES, AND IT RESTS ON THE BURIAL PIPELINE:
#       * THE COMMUNITY-DEATH SHARE JUMPED 59.0 % -> 64.8 %, the largest
#         one-week rise this file has recorded, and WHO AFRO independently
#         reports 64 % (194/302) for its week 49 while the Director-General
#         restated "six in 10" on 20 December.  A death inside a treatment
#         centre is confirmed with near certainty; a death in the community is
#         confirmed only if a team reaches the body and the swab works.
#       * ON THE ANCHOR DAY TSHOPO'S BURIAL PILLAR TOOK **ZERO** SWABS FROM 54
#         ALERTS (62 with carry-over) "en raison de l'inaccessibilite des corps
#         et du refus des familles", with 14 failures and 48 deferrals.  That
#         is an entire province's death-detection failing for one day for
#         reasons that are permanent losses, not delays.
#       * NORD-KIVU CARRIED 101 DEFERRED BURIALS at the end of the anchor day,
#         up from the 99 pending Africa CDC reported on 7 December; Ituri
#         recorded 9 swab failures out of 71 bodies.
#       * THE 493 UNALLOCATED ITURI DEATHS ARE FROZEN FOR FORTY-FOUR DAYS.
#     *** AND A CORRECTION TO THIS FILE'S OWN PAST REASONING, WHICH IS WHY THE
#     *** CUT IS 0.015 AND NOT 0.005.  Previous runs cited epiforecasts'
#     `death_ascertainment` (90 % 0.790-0.951) as model evidence for a high
#     death reporting rate.  IT IS PRIOR-DOMINATED AND MUST NOT BE USED: the
#     model's prior is Normal(logit(0.9), 0.5), whose 90 % prior interval is
#     ABOUT 0.80-0.95 - identical to the posterior - and the model's own
#     documentation states that this parameter "is weakly identified on its own,
#     trading off with the CFR for the suspected-death level, so it leans on
#     this prior".  WHAT IS DATA-MOVED IS `death_confirmation`, 90 % 0.265-0.680
#     and 30 % 0.380-0.474.  Composing the two at their 30 % midpoints gives a
#     death reporting fraction near 0.38, WELL BELOW this run's 0.510, and the
#     lo90 of 0.330 is set to carry that reading.
#     THE COHERENCE CONSTRAINT IS THE RUNNING ONE AND THIS WEEK IT IS BRACKETED
#     FROM BOTH SIDES FOR THE FIRST TIME.  With medians (r_c, r_d) the implied
#     true case-fatality ratio is
#         (D/r_d) / (C/r_c) = reported CFR x (r_c / r_d),
#     so the deaths/cases reporting-rate RATIO is exactly the factor by which
#     this run says the true CFR is below the reported 0.5018.  THE SEQUENCE OF
#     THAT RATIO ACROSS RUNS IS 1.671 -> 1.646 -> 1.570 -> 1.488 -> 1.444 ->
#     1.397 -> 1.338 -> 1.329 -> 1.325, A NINTH CONSECUTIVE NARROWING, and the
#     implied true CFR rises to about 0.379.
#     *** THAT 0.379 NOW SITS BETWEEN TWO INDEPENDENT BENCHMARKS RATHER THAN
#     *** OUTSIDE ONE: ABOVE the only BDBV clinical estimate that exists
#     (Bundibugyo 2007 adjusted CFR 31.4 %, 95 % CrI 21.8-42.8, falling to
#     25.1 % post-intervention) and BELOW epiforecasts' structural CFR of
#     0.5121 (90 % 0.4019-0.6270).  For eight runs this file could only report
#     a gap to epiforecasts; it can now report a bracket, and the gap to
#     epiforecasts' 90 % lower bound has narrowed from 0.031 to 0.023.
#     WHAT WOULD CLOSE IT COMPLETELY, stated plainly: either case reporting is
#     higher than 0.385, or death reporting is lower than 0.510, or the
#     structural CFR is at the bottom of its interval.  Note also that
#     epiforecasts publishes a DELAY-CORRECTED CONFIRMED CFR of 48.3 % (90 %
#     45.4-51.2 %), a different quantity, consistent with the reported 50.2 %.
#     AND THE WHO DIRECTOR-GENERAL'S OWN 20 DECEMBER STATEMENT - "with timely
#     care, survival rates can reach 80 %", i.e. a CFR near 20 % - IS A FOURTH
#     BENCHMARK, the lowest of all, and it is a statement about care under good
#     conditions rather than about this outbreak's average.

# ===========================================================================
# 7. DELIVERABLE 5 - LATE REPORTING (recent-week backfill)
# ===========================================================================
# THE TWO-BASIS TRAP, restated because it determines the answer, and this week
# it is MEASURED rather than argued:
#   (a) REPORT-DATE BASIS.  Right-truncation of a COMPLETED week is ~zero.
#       *** AND THIS RUN CAN NOW PROVE IT: over the eight-day anchor window the
#       INSP cumulative chain contained EXACTLY ONE silent revision (+1 case,
#       +1 death, Wapinda, 13 December) and every other transition reconciled
#       to the digit.  The INSP series by report date is a running sum.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for.  It IS right-truncated, severely.
# The cohort is the cases (by onset) and deaths (by date of death) in the seven
# days ending 19 December THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED -
# never-reported cases are not in the denominator, so this deliverable is pure
# delay.  THE TWO BASES ARE DIFFERENT OBJECTS AND DELIVERABLES 1 AND 5 DO NOT
# SHARE A CORRECTION.
#
# *** THE METHOD CHANGES THIS RUN AND THE CHANGE IS AN UPGRADE FROM INFERENCE
# *** TO MEASUREMENT.  For five runs the leading estimator was version-
# differencing with a hand-computed deflation for the still-growing denominator.
# The hub's `target-data/time-series.csv` carries TWELVE dated vintages, which
# supports a proper CHAIN LADDER that projects to ULTIMATE and therefore needs
# no deflation at all.
#
# (1) THE CHAIN LADDER ON THE 12-VINTAGE TRIANGLE (section 2d), 0.60 weight.
#     Volume-weighted development factors 3.046, 1.252, 1.052, 1.030, 1.012,
#     1.008, 1.003 give an ultimate-to-+1d factor of 4.228 and completions
#       0.2365, 0.7204, 0.9020, 0.9489, 0.9774.
#     *** AND IT IS MIX-ADJUSTED, WHICH IS NEW AND MATTERS.  The two provinces
#     backfill at very different speeds - at +1d ITURI IS 30.1 % COMPLETE AND
#     NORD-KIVU ONLY 17.6 % - and Nord-Kivu's share of incidence went from
#     about 52 % averaged over the triangle's cohorts to 67.2 % in THIS cohort.
#     Standardising the national curve from the historical mix to the current
#     one multiplies it by
MIX_ADJ = [0.9200, 0.9843, 0.9963, 0.9965, 0.9965]
#     giving 0.2176, 0.7092, 0.8987, 0.9456, 0.9739.  THE ADJUSTMENT IS -8.0 %
#     AT wk+0 AND NEGLIGIBLE BEYOND wk+1, which is the right shape: a mix
#     difference in SPEED shows up early and washes out late.
#     The province gap is not a longer clinical delay - Nord-Kivu's
#     onset-to-report median is 5 days, the same as Ituri's - it is pipeline
#     lag reaching the hub, which one submitting team fits explicitly at 3.5
#     days for Nord-Kivu against 1.5 elsewhere.
# (2) epiforecasts' FITTED DELAY, 0.25 weight (cut from 0.30).
#     Its 12 December build publishes an onset-to-report Gamma (shape 30 % CrI
#     0.89-1.06, scale 2.48-3.05) plus a report-to-receipt delay (mean 4.90-5.42,
#     sd 3.63-4.18 at 30 %).  Convolving the two at their 30 % midpoints and
#     averaging over a uniform onset week gives cohort completions of
#       0.1960, 0.7392, 0.9507, 0.9926, 0.9990.
#     THE WEIGHT IS CUT because it measures the FILLING-IN OF A PUBLISHED
#     EPI-CURVE RASTER, and INSP STOPPED PRINTING THE SYMPTOM-ONSET EPIDEMIC
#     CURVE around SitRep 189 (18-19 November) - so this estimator is fitting a
#     series its own source no longer publishes, and has been for five weeks.
# (3) THE HUB'S PUBLISHED LINE-LIST DELAYS, 0.15 weight (held).
#     `auxiliary-data/weekly-reporting-delays-by-province.csv` at as_of
#     2026-12-20 carries 11,481 rows, of which 11,435 have a non-negative
#     onset-to-report delay: mean 7.4574 d, median 5, q25 3, q75 9, p90 14,
#     p95 19, max 196.  (Last run's vintage had 11,078 observations with
#     essentially identical quantiles, so the distribution is stable on a 3 %
#     larger sample.)  WHO AFRO INDEPENDENTLY STATES THE SAME NUMBERS - "median
#     five days, 90th percentile 14 days".  A gamma-plus-exponential-tail
#     mixture fitted to the four statistics BY GRID SEARCH (mean 6.1, cv 0.82,
#     tail weight 0.040, tail mean 40; reproducing median 4.98, p90 14.08,
#     p95 18.88, mean 7.46) gives cohort completions of
#       0.3413, 0.8021, 0.9368, 0.9705, 0.9802.
#     IT IS RIGHT-TRUNCATED BY CONSTRUCTION - the line list can only contain
#     cases already reported - and the per-onset-week mean delay falling from
#     8.44 to 2.32 days across the last six weeks IS that truncation made
#     visible.  IT IS AN UPPER BOUND ON SPEED and keeps the smallest weight.
LATE_WEIGHTS = {"chain_ladder": 0.60, "epiforecasts": 0.25, "line_list": 0.15}
LATE_TARGET_CASES = [0.2307, 0.7306, 0.9174, 0.9610, 0.9811]
#   wk+0  0.60 x 0.2176 + 0.25 x 0.1960 + 0.15 x 0.3413 = 0.2307
#   wk+1  0.60 x 0.7092 + 0.25 x 0.7392 + 0.15 x 0.8021 = 0.7306
#   wk+2  0.60 x 0.8987 + 0.25 x 0.9507 + 0.15 x 0.9368 = 0.9174
#   wk+3  0.60 x 0.9456 + 0.25 x 0.9926 + 0.15 x 0.9705 = 0.9610
#   wk+4  0.60 x 0.9739 + 0.25 x 0.9990 + 0.15 x 0.9802 = 0.9811
# *** WHAT THIS CHANGES FROM LAST RUN: the target was 0.2387, 0.7272, 0.9013,
#     0.9445, 0.9594.  THE NEW ONE IS SLIGHTLY SLOWER AT wk+0 AND CLEARLY
#     FASTER FROM wk+2 - the exact opposite of last week's move, and both legs
#     are consequences of replacing the hand-deflated version-differencing with
#     the chain ladder.  The old method applied a flat 1.05 deflation at every
#     lag, which the previous run itself flagged as "conservative at high k";
#     the chain ladder prices the remaining development properly and the tail
#     comes in.
#
# *** AN INDEPENDENT CROSS-CHECK THAT LANDS WITHIN 0.0024.
#     The hub's fifteen models NOWCAST the anchor onset week.  Their pooled
#     median for the week ending 19 December is 473 cases; the as_of
#     2026-12-20 vintage has 108 of them reported.  108/473 = 0.2283 AGAINST
#     THIS RUN'S BLENDED wk+0 TARGET OF 0.2307.  Fifteen modelling teams that
#     never saw this file agree with it to a quarter of a percentage point.
HUB_CROWD_WK0 = HUB_COHORT_OBSERVED / HUB_POOLED["2026-12-19"]      # 0.2283
#
# *** THE DEATH PROFILE STILL HAS NO DIRECT ANCHOR AND THE RATIOS ARE HELD.
#     SE47's line-list completeness slide ("deces confirmes : 183 vs 226,
#     -19 %", a ratio of 0.810) was the last direct measurement and SE48, SE49
#     AND SE50 ALL DO NOT EXIST.  THE HUB PUBLISHES NO DEATHS TARGET AND NO
#     DEATH DELAY DISTRIBUTION, and no death-by-date-of-death series is
#     published by anyone - so any number assigned here is an assumption, and
#     this sentence is the disclosure.  The deaths/cases completion ratios are
#     HELD at last run's values:
DEATH_COMPLETION_RATIO = [0.890, 0.930, 0.970, 0.985, 0.993]
#     giving a death target of 0.2054, 0.6795, 0.8899, 0.9466, 0.9743.
#     THE SUPPORTS FOR KEEPING THE DEATH PROFILE FASTER THAN THE CASE ONE:
#     64.8 % of the week's deaths were community deaths confirmed by
#     post-mortem swab and entering the count on the SWAB date; safe-burial
#     teams swab same-day at scale (Ituri 62 of 68 bodies, Nord-Kivu 65 on the
#     anchor day); and post-mortem swab positivity (24.0 %) runs well above
#     live new-sample positivity (13.8 %), i.e. it is a high-yield,
#     short-latency confirmation route.
#     THE COUNTER-EVIDENCE, carried in the wider spread rather than the centre,
#     AND IT GOT WORSE THIS WEEK: Nord-Kivu carried 101 deferred burials,
#     TSHOPO TOOK ZERO SWABS FROM 54 ALERTS on the anchor day, Ituri had 9 swab
#     failures, and the 493 unallocated Ituri deaths are frozen for a
#     forty-fourth day.
DELAY = {
    "cases":  {"mean": 7.5, "mean_log_sd": 0.14, "cv": 0.68, "cv_log_sd": 0.10,
               "tail_w": 0.060, "tail_w_sd": 0.030, "tail_mean": 30.0},
    "deaths": {"mean": 8.2, "mean_log_sd": 0.15, "cv": 0.68, "cv_log_sd": 0.12,
               "tail_w": 0.090, "tail_w_sd": 0.040, "tail_mean": 25.0},
}
#   THE FOUR CENTRAL PARAMETERS PER METRIC WERE FITTED TO THE FIVE TARGET
#   NUMBERS ABOVE BY GRID SEARCH, NOT CHOSEN: over mean 5.0-13.0 in steps of
#   0.1, cv 0.50-1.20 in steps of 0.02, tail weight 0.000-0.200 in steps of
#   0.005 and tail mean in {25,30,40,50,60,70,85,100,125,150}.
#     cases  mean 7.5 d, cv 0.68, tail weight 0.060, tail mean 30 d
#            (sum of squared error 3.12e-05; fitted 0.2306, 0.7280, 0.9162,
#             0.9640, 0.9773 against the target 0.2307, 0.7306, 0.9174, 0.9610,
#             0.9811)
#     deaths mean 8.2 d, cv 0.68, tail weight 0.090, tail mean 25 d
#            (SSE 3.72e-05; fitted 0.2041, 0.6783, 0.8878, 0.9511, 0.9713)
#   CASES 7.1 -> 7.5 DAYS AND THE TAIL WEIGHT 0.110 -> 0.060.  THE BODY SLOWS
#   AND THE TAIL LIGHTENS, which is exactly what removing the flat deflation
#   does: the old target had too much mass arriving after four weeks and the
#   fit was buying it with a heavy tail.
#   *** AND THE FITTED BODY IS VALIDATED AGAINST AN INDEPENDENT NUMBER: the
#   fitted case distribution gives F(7) = 0.5309 against epiforecasts'
#   PUBLISHED 0.517-0.584 (90 % CrI) for the same quantity - INSIDE ITS
#   INTERVAL, 3.6 % below the midpoint of its 30 % CrI.  Last run the same
#   comparison was 1.4 % apart on a different vintage of both.
#   `mean_log_sd`, `cv_log_sd` and `tail_w_sd` are held except that the DEATH
#   tail-weight spread rises 0.035 -> 0.040, for the Tshopo zero-swab day and
#   the 101 deferred Nord-Kivu burials: the quantity least well known about the
#   death profile is how much of it drags, and this week produced direct
#   evidence that a province's whole death-detection can stop for a day.
#   THE SPREADS ARE NOT NARROWED despite the three estimators agreeing better
#   than ever at wk+1..wk+4, because THEY DISAGREE MORE THAN EVER AT wk+0
#   (0.1960 to 0.3413, a range of 0.145 against 0.136 last run) and wk+0 is the
#   quantity the spec publishes as `unreported_this_week`.
#   SIGNALS THAT COULD NOT BE ASSESSED: no DRC line list with onset dates is
#   published by INSP itself, and INSP HAS STOPPED PRINTING THE ONSET EPIDEMIC
#   CURVE since ~SitRep 189, so the hub's line list and target data are the ONLY
#   current onset-date sources and two of this run's three estimators ultimately
#   rest on them; 17.3 % of confirmed cases (2,408 of 13,889) HAVE NO RECORDED
#   ONSET DATE and the hub IMPUTES them from a generalised-gamma fit, so the
#   delay file (11,481 observed onsets) and the target series (13,889 including
#   imputed) are NOT drawn from the same case set; no current laboratory
#   turnaround or backlog figure is published anywhere, only WHO's qualitative
#   note that "the backlog of samples in Ituri and turnaround times" is the lab
#   pillar's main challenge; and the split between REFUSAL (permanent loss,
#   deliverable 4 - Tshopo's families refusing swabs, Ituri's CTE transfer
#   refusal at Mongbwalu) and DEFERRAL (recoverable delay, here) is still made
#   from the burial tables' own wording, which does not separate them.
#   ONE ITEM BELONGS SQUARELY BETWEEN THE TWO DELIVERABLES AND IS IN NEITHER:
#   WHO's RRA v5 records that probable deaths, including ones that occurred
#   before the outbreak was declared, "are undergoing detailed Ministry of
#   Health validation; this inclusion could increase the reported CFR".  That is
#   a known, bounded, deliberately-delayed cohort of UNKNOWN SIZE AND TIMING,
#   outside the seven-day cohort measured here and not a permanent loss, so it
#   is carried in RATIO_MAX and in the Numbers upper tail instead.
N_SCENARIOS = 60000


def _ratio_geomean():
    rr = [d / float(c) for c, d in zip(CASES_SERIES, DEATHS_SERIES)]
    return math.exp(sum(math.log(x) for x in rr) / len(rr))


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

    print("WEEK GRID: Sunday-Saturday (unchanged); SitReps N-0213..N-0219 all"
          " published, one per data date, no gaps; N-0220 does not exist")
    print("anchor %s: %d cases / %d deaths | anchor week new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"], WK_CASES, WK_DEATHS))
    print("  reported CFR %.4f (INSP printed 50,2 %%); anchor-week death/case"
          " ratio %.4f against a 16-week geometric mean of %.4f (%.2f sd)"
          % (ANCHOR["deaths"] / float(ANCHOR["cases"]),
             WK_DEATHS / float(WK_CASES), _ratio_geomean(),
             (math.log(WK_DEATHS / float(WK_CASES)) - math.log(_ratio_geomean()))
             / 0.0918))
    print("  US CDC CROSS-CHECK (page updated 21 Dec, counts to 19 Dec): its"
          " five-country total 13,668/6,847 minus the non-DRC rows (31/4) ="
          " %d/%d - EXACTLY THIS ANCHOR" % (13668 - 31, 6847 - 4))
    print("  WHO CROSS-CHECKS: DON636 (18 Dec, data to 15 Dec) 13,392/6,710;"
          " WHO news release 20 Dec '13,566 / 6,800 as of 18 December' - both"
          " exactly on this chain")
    print("  DAILY CHAIN: cases %s (stated %s, +1 Wapinda restatement on 13 Dec)"
          % (DAILY_CASES_ANCHOR_WEEK, DAILY_CASES_STATED))
    print("    THE STRIKE V: pre %.1f/day | strike 15-17 Dec %.1f/day | post"
          " %.1f/day.  Deficit estimates: day-shape %.0f cases (%.1f %%),"
          " follow-up elasticity %.1f cases (%.1f %%)"
          % (PRE_STRIKE_MEAN, STRIKE_MEAN, POST_STRIKE_MEAN,
             STRIKE_DEFICIT_DAYSHAPE, 100.0 * STRIKE_DEFICIT_DAYSHAPE / WK_CASES,
             STRIKE_DEFICIT_ELASTICITY,
             100.0 * STRIKE_DEFICIT_ELASTICITY / WK_CASES))
    print("  GEOGRAPHY: Nord-Kivu %+d/%+d (%.1f %% of cases, %.1f %% of deaths),"
          " Ituri %+d/%+d, Haut-Uele %+d/%+d, Nord-Ubangi %+d/%+d (RESTATEMENT),"
          " Tshopo %+d/%+d"
          % (PROV_NEW["Nord-Kivu"][0], PROV_NEW["Nord-Kivu"][1],
             100.0 * PROV_NEW["Nord-Kivu"][0] / WK_CASES,
             100.0 * PROV_NEW["Nord-Kivu"][1] / WK_DEATHS,
             PROV_NEW["Ituri"][0], PROV_NEW["Ituri"][1],
             PROV_NEW["Haut-Uele"][0], PROV_NEW["Haut-Uele"][1],
             PROV_NEW["Nord-Ubangi"][0], PROV_NEW["Nord-Ubangi"][1],
             PROV_NEW["Tshopo"][0], PROV_NEW["Tshopo"][1]))
    print("    BENI alone %+d cases / %+d deaths (%.1f %% / %.1f %% of the"
          " national week, cumulative CFR %.3f); MUTWANGA (the Mpondwe border"
          " zone) %+d cases / %+d deaths, against +25/+20 last week (%+.0f %%)"
          % (BENI_NEW[0], BENI_NEW[1], 100.0 * BENI_NEW[0] / WK_CASES,
             100.0 * BENI_NEW[1] / WK_DEATHS, 955 / 1460.0,
             MUTWANGA_NEW[0], MUTWANGA_NEW[1],
             100.0 * (MUTWANGA_NEW[0] / 25.0 - 1.0)))
    print("    Kasindi corridor %d cases (%.1f %%, %.1f/day against %.1f/day,"
          " %+.1f %%) while the NATION FELL %.1f %%; Uganda-facing Ituri %d;"
          " Haut-Uele %d; Tshopo %d; CAR-facing %d; Rwanda-facing %d;"
          " Sud-Kivu %d; Rwanda AXIS %d (was %d)"
          % (CORRIDOR_NEW, 100.0 * CORRIDOR_SHARE, CORRIDOR_PER_DAY,
             PREV_CORRIDOR_PER_DAY,
             100.0 * (CORRIDOR_PER_DAY / PREV_CORRIDOR_PER_DAY - 1.0),
             100.0 * (1.0 - WK_CASES / 452.0),
             UGANDA_FACING_NEW, SOUTH_SUDAN_FACING_NEW, CONGO_FACING_NEW,
             CAR_FACING_NEW, RWANDA_FACING_NEW, BURUNDI_FACING_NEW,
             RWANDA_AXIS_NEW, PREV_RWANDA_AXIS_NEW))
    print("    zones affected %d/%d - UNCHANGED on all eight days, FOURTH week"
          " with no new zone; the 42-day count was last published as %d on %s"
          " and N-0217..N-0219 DROP THE SENTENCE; Nord-Ubangi at day %d of 42"
          % (ZONES_AFFECTED[0], ZONES_AFFECTED[1],
             ZONES_42_DAYS_LAST_PUBLISHED[0], ZONES_42_DAYS_LAST_PUBLISHED[1],
             NORD_UBANGI_DAYS_AT_ANCHOR))
    print("  SURVEILLANCE - ALL FOUR INDICATORS REVERSED:")
    print("    Nord-Kivu analysed %d samples (%d -> %d across the week) with"
          " NEW-SAMPLE positivity %.3f -> %.3f (week mean %.4f, was 0.067 at"
          " the previous anchor); Ituri received %d."
          % (sum(NK_SAMPLES_ANALYSED), NK_SAMPLES_ANALYSED[0],
             NK_SAMPLES_ANALYSED[-1], NK_NEW_POSITIVITY[0],
             NK_NEW_POSITIVITY[-1], NK_POSITIVITY_MEAN,
             sum(ITURI_SAMPLES_RECEIVED)))
    print("    follow-up %.2f %% (was %.2f %%, trough %.1f %%); post-mortem"
          " share of new cases %.3f (was %.3f); community share of deaths"
          " %.3f (was %.3f); alerts verified %.0f/day (was ~4,800)"
          % (FOLLOWUP_MEAN, PREV_FOLLOWUP_MEAN, min(FOLLOWUP_DAILY),
             POSTMORTEM_SHARE_OF_CASES, PREV_POSTMORTEM_SHARE,
             COMMUNITY_SHARE, PREV_COMMUNITY_SHARE,
             sum(ALERTS_VERIFIED) / 7.0))
    print("    SUNDAY EFFECT re-measured a fourth time: %s -> mean %.3f"
          % (" ".join("%.3f" % s for s in SUNDAY_EFFECT),
             sum(SUNDAY_EFFECT) / len(SUNDAY_EFFECT)))
    for m in ("cases", "deaths"):
        print("  slopes %-6s 4wk %+.5f  6wk %+.5f  8wk %+.5f  16wk %+.5f"
              "  -> G_NOW %+.4f  (Rt proxy %.3f)"
              % (m, SLOPES[m][4], SLOPES[m][6], SLOPES[m][8], SLOPE_16[m],
                 G_NOW[m], math.exp(G_NOW[m] * 15.0 / 7.0)))
        print("     Friday-grid check: 4wk %+.5f  6wk %+.5f  8wk %+.5f"
              "  (its own last week: %d cases / %d deaths)"
              % (FRIDAY_GRID_SLOPES[m][4], FRIDAY_GRID_SLOPES[m][6],
                 FRIDAY_GRID_SLOPES[m][8], FRIDAY_GRID_CASES[-1],
                 FRIDAY_GRID_DEATHS[-1]))
    print("  TREND_BAND recomputed = %.4f (was 0.0247)" % TREND_BAND)
    print("  PREVIOUS RUNS SCORED - EVERY CASE FORECAST MISSED HIGH:")
    for run, d in PREV_SCORED.items():
        print("    %-32s cases %d->%d (%.3f)  deaths %d->%d (%.3f)"
              % (run, d["cases"][0], d["cases"][1],
                 d["cases"][1] / float(d["cases"][0]),
                 d["deaths"][0], d["deaths"][1],
                 d["deaths"][1] / float(d["deaths"][0])))
    print("    EXTERNAL MODELS SCORED: epiforecasts %.0f -> %d (%.3f);"
          " hub %.1f -> %d (%.3f)"
          % (EPIFORECASTS_SCORED["cases"][0], EPIFORECASTS_SCORED["cases"][1],
             EPIFORECASTS_SCORED["cases"][1] / EPIFORECASTS_SCORED["cases"][0],
             HUB_SCORED["cases"][0], HUB_SCORED["cases"][1],
             HUB_SCORED["cases"][1] / HUB_SCORED["cases"][0]))
    _ln = [math.log(x) for x in CALIB_RATIOS]
    _mu = sum(_ln) / len(_ln)
    _sd = math.sqrt(sum((x - _mu) ** 2 for x in _ln) / (len(_ln) - 1))
    print("    calibration over %d +1 case pairs: geometric mean %.4f, log-sd"
          " %.4f (model implied %.4f at TAU_DRIFT %.3f; was %.4f at 0.150)"
          % (len(CALIB_RATIOS), math.exp(_mu), _sd,
             math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2 + TAU_DRIFT ** 2),
             TAU_DRIFT,
             math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2 + 0.150 ** 2)))
    _lnd = [math.log(x) for x in CALIB_RATIOS_DEATHS]
    print("    +1 DEATH pairs %s - geometric mean %.3f, now straddling one"
          % (", ".join("%.3f" % r for r in CALIB_RATIOS_DEATHS),
             math.exp(sum(_lnd) / len(_lnd))))
    print("  LAST RUN'S NINE CANDIDATES vs the observed %d (w/e Sat 19 Dec)"
          " - ALL NINE HIGH:" % WK_CASES)
    for k, (v, r) in sorted(LAST_RUN_CANDIDATE_SCORES.items(),
                            key=lambda kv: abs(math.log(kv[1][1]))):
        print("    %-13s %6.1f  observed/candidate %.3f" % (k, v, r))
    print("  candidates cases: %s"
          % ", ".join("%s %.1f@%.2f" % (k, v, CAND_WEIGHTS[k])
                      for k, v in _CANDS.items()))
    print("  +1 PERSISTENT path %.1f  (blend %.1f, surveillance shade %.3f,"
          " MU_DRIFT %+.5f = x%.4f)"
          % (PLUS1_CENTRAL, _blend, SHADE_SURVEILLANCE, MU_DRIFT,
             math.exp(MU_DRIFT)))
    print("  REPORTED-COUNT MULTIPLIERS %s (sd %s): +1 = Christmas %.3f x"
          " STRIKE_CATCHUP %.4f; +2 New Year, +3 Martyrs' Day 4 Jan, +4 none."
          "  Latent level untouched."
          % (["%.4f" % v for v in HOLIDAY_SHADE], HOLIDAY_SHADE_SD,
             HOLIDAY_SHADE_BASE[0], STRIKE_CATCHUP))
    print("  +1 central deaths %.1f  (death blend %.1f, RATIO_0 %.4f on base"
          " %.1f; 4wk ratio of totals %.4f, anchor week %.4f, 16wk geomean"
          " %.4f)"
          % (RATIO_0 * _base1, _death_blend, RATIO_0, _base1,
             RATIO_4WK_OF_TOTALS, WK_DEATHS / float(WK_CASES),
             _ratio_geomean()))
    print("  published model: %s" % PUBLISHED_MODEL_TAG)
    print("    R_T %.4f (90 %% %.4f-%.4f), P(Rt>1) %.4f, structural CFR %.4f"
          " (90 %% %.4f-%.4f), GI mean %.3f d (90 %% midpoint)"
          % (PUBLISHED_MODEL_RT, 0.7032, 1.3849, PUBLISHED_MODEL_P_RT_GT1,
             PUBLISHED_MODEL_CFR, PUBLISHED_MODEL_CFR_90[0],
             PUBLISHED_MODEL_CFR_90[1], PUBLISHED_MODEL_GI_MEAN))
    print("    ITS GRID COINCIDES WITH THIS RUN'S - no week shift needed."
          "  weekly increments cases %s / deaths %s"
          % (PUBLISHED_MODEL_PATH_CASES, PUBLISHED_MODEL_PATH_DEATHS))
    print("    province R_t: %s"
          % ", ".join("%s %.3f (P>1 %.3f)" % (k, v[0], v[1])
                      for k, v in PUBLISHED_PROV_RT.items()))
    print("  hub: round %s CLOSED, %d models from %d teams, as_of 2026-12-20;"
          " NO OFFICIAL ENSEMBLE EXISTS - this is an equal-weight pooling"
          % (HUB_ROUND, HUB_N_MODELS, HUB_N_TEAMS))
    print("    pooled onset medians %s (no +4 target exists); onset->report"
          " %.4f -> candidate %.1f" % (HUB_POOLED, HUB_ONSET_TO_REPORT, CAND_HUB))
    print("    its five R_t submissions for w/e 19 Dec: %s - median %.4f,"
          " median P(R>1) %.3f (both DERIVED, not published)"
          % (", ".join("%s %.4f (P>1 %.3f)" % (k, v[0], v[1])
                       for k, v in HUB_RT.items()),
             sorted(v[0] for v in HUB_RT.values())[2],
             sorted(v[1] for v in HUB_RT.values())[2]))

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
            _mu2 = sum(_g) / len(_g)
            _ac = (sum((_g[i] - _mu2) * (_g[i + 1] - _mu2)
                       for i in range(len(_g) - 1))
                   / sum((x - _mu2) ** 2 for x in _g))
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
          % (_cfr, _rc / _rd, _cfr * _rc / _rd))
    print("    BRACKETED: BDBV 2007 adjusted CFR %.3f (95 %% %.3f-%.3f) BELOW,"
          " epiforecasts structural CFR %.4f (90 %% %.4f-%.4f) ABOVE"
          % (BDBV_2007_CFR_ADJ[1], BDBV_2007_CFR_ADJ[0], BDBV_2007_CFR_ADJ[2],
             PUBLISHED_MODEL_CFR, PUBLISHED_MODEL_CFR_90[0],
             PUBLISHED_MODEL_CFR_90[1]))
    print("  r_d/r_c = %.3f  (sequence across runs: 1.671 1.646 1.570 1.488"
          " 1.444 1.397 1.338 1.329 -> %.3f)" % (_rd / _rc, _rd / _rc))
    print("\nLATE REPORTING, median cumulative completion by horizon:")
    for m in ("cases", "deaths"):
        tm = lrd[m]["trunc_median"]
        print("  %-6s %s" % (m, " ".join("wk+%d %.3f" % (k, tm[k])
                                         for k in range(5))))
        _rr = REPORTING_RATE[m][0]
        print("         implied share of the cohort's TRUE %s reported by +4 ="
              " %.3f x %.3f = %.3f" % (m, _rr, tm[4], _rr * tm[4]))
    print("  HUB CROWD CROSS-CHECK at wk+0: %d reported / %.0f pooled nowcast"
          " = %.4f against this run's %.4f"
          % (HUB_COHORT_OBSERVED, HUB_POOLED["2026-12-19"], HUB_CROWD_WK0,
             lrd["cases"]["trunc_median"][0]))


if __name__ == "__main__":
    main()
