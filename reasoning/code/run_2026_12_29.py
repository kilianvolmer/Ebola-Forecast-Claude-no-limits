#!/usr/bin/env python3
"""BDBV 2026 - DR Congo - forecast run of 2026-12-29.

Anchor: SATURDAY 26 DECEMBER 2026, 14,082 confirmed cases / 7,114 confirmed
deaths (INSP SitRep N-0226, data of 26 December, published 27 December).

THE RUN IN ONE PARAGRAPH.  The anchor week is 445 confirmed cases and 271
confirmed deaths on the cumulative chain - the basis that is scored - BUT
34 OF THOSE CASES AND 18 OF THOSE DEATHS NEVER PASSED THROUGH ANY 24h COLUMN.
They are a RESTATEMENT, and for the first time in this series the largest part
of it is DECLARED IN PROSE: N-0226's faits saillants say "Les donnees des zones
de sante de Kayna et d'Alimbongo ont ete harmonisees", and those two Nord-Kivu
zones jump 3/2 -> 20/7 and 6/4 -> 22/13 on a day whose 24h columns both read
zero.  The remainder is located exactly: +4 silent Ituri deaths in N-0224
(Bunia, Komanda, Nizi, Rwampara) and +1 silent Bunia case in N-0226.  So the
WEEK AS REPORTED is 445/271 and the WEEK AS INCIDENCE is 411/253 - against
427/245 the week before.  THE INCIDENT SERIES IS FLAT-TO-DOWN AND THE SCORED
SERIES IS UP 4.2 %, and this run prices the difference with a named,
DERIVED unwind rather than picking one of the two readings.
THE STRIKE THAT DEFINED THE PREVIOUS RUN IS GONE: the Nord-Kivu point-of-
control stoppage is last mentioned in N-0221 and never again, Nord-Kivu paid
its October-November arrears (N-0223), and PoC report completeness recovered
60.9 % -> 87.0 %.  Last run's forecast was its best yet - cases landed at the
55th percentile (+2.5 % on the median) and deaths at the 67th (+8.4 %) - after
a run of over-predictions, and the weights move only a little as a result.
The week grid is unchanged (Sunday-Saturday); every judgment call below is a
NAMED PARAMETER with its dated evidence in the comment directly above it; no
CSV value is typed anywhere.

    python3 reasoning/code/run_2026_12_29.py        # build the five CSVs
    python3 reasoning/code/validate_2026_12_29.py   # re-check every constraint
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
# week-ending Saturday.  Week ending Sat 26 Dec 2026 = Sun 20 Dec - Sat 26 Dec.
# UNCHANGED from the previous run; SitReps N-0220..N-0226 were ALL published,
# one per data date, NO GAPS, straight through Christmas Day - so the holiday
# publication pause this file's previous run priced as a two-sided risk DID NOT
# HAPPEN on the publication side, and no grid question arises this week either.
FORECAST_DATE = "2026-12-29"
ANCHOR_DATE = "2026-12-26"          # end of the week ending Sat 26 Dec
CURRENT_WEEK_ENDING = "2026-12-26"  # the late-reporting cohort week
HORIZON_DATES = ["2027-01-02", "2027-01-09", "2027-01-16", "2027-01-23"]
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
# reporting date, INSP SitReps N-0219..N-0226, each read from its own PDF with
# `pdftotext -layout`; each report identified by the data date printed INSIDE
# the PDF.  All eight are under https://insp.cd/wp-content/uploads/2026/12/ .
# Upload timestamps are the `date_gmt` of the WordPress media endpoint
# https://insp.cd/wp-json/wp/v2/media?search=SitRep&per_page=60&orderby=date&order=desc
#
#  date      SitRep  publ.  uploaded (GMT)       cum cases cum deaths  24h  comm+CTE  f/u
#  Sat 19/12 N-0219  20/12  2026-12-21T13:07:51   13,637     6,843      71   28+15   78.9%  <-- PREVIOUS ANCHOR
#  Sun 20/12 N-0220  21/12  2026-12-22T19:58:27   13,709     6,879      72   26+10   77.4%
#  Mon 21/12 N-0221  22/12  2026-12-22T20:06:38   13,759     6,917      50   24+14   78.6%
#  Tue 22/12 N-0222  23/12  2026-12-24T08:47:50   13,828     6,955      69   26+12   80.9%
#  Wed 23/12 N-0223  24/12  2026-12-24T19:55:01   13,875     6,974      47   12+ 7   78.9%
#  Thu 24/12 N-0224  25/12  2026-12-26T08:10:03   13,946     7,021      71   28+15   80.2%  <-- +4 SILENT ITURI DEATHS
#  Fri 25/12 N-0225  26/12  2026-12-27T07:57:39   14,001     7,066      55   25+20   84.5%* CHRISTMAS DAY
#  Sat 26/12 N-0226  27/12  2026-12-28T07:15:19   14,082     7,114      47   14+20   80.0%* <-- THE ANCHOR
#  (* 25 Dec excludes Nord-Kivu, 26 Dec excludes Haut-Uele - see FOLLOWUP below)
#
# File names.  N-0225's plain `_VF.pdf` path serves an HTML error document, not
# a PDF (verified with `file`: "HTML document, UTF-8 text"); the real report is
# `_VF-2.pdf`.  N-0226 was uploaded twice and the two files are md5-identical
# (949ab4dc49759c6b93b623e99d701211), i.e. a duplicate upload, not a correction.
#   SitRep_N219_19-12-2026_VF.pdf     SitRep_N220_20-12-2026_VF.pdf
#   SitRep_N221_21-12-2026_VF.pdf     SitRep_N222_22-12-2026_VF.pdf
#   SitRep_N223_23-12-2026_VF.pdf     SitRep_N224_24-12-2026_VF.pdf
#   SitRep_N225_25-12-2026_VF-2.pdf   SitRep_N226_26-12-2026_VF.pdf (and _VF-1)
#
# *** THE DEFINING FACT OF THIS ANCHOR WEEK IS A RESTATEMENT OF 34 CASES AND
# *** 18 DEATHS, AND UNLIKE EVERY PREVIOUS ONE IN THIS SERIES THE LARGEST PART
# *** OF IT IS DECLARED IN PROSE.
#   The seven printed 24h case counts sum to 411 and the cumulative chain moves
#   445.  The seven printed community+CTE death splits sum to 253 and the chain
#   moves 271.  BOTH GAPS ARE LOCATED EXACTLY, zone by zone, by diffing every
#   Tableau 2 row across the eight reports:
#     (a) N-0226, DECLARED.  Its FAITS SAILLANTS read, verbatim: "Les donnees
#         des zones de sante de Kayna et d'Alimbongo ont ete harmonisees."
#         KAYNA  3 cases / 2 deaths -> 20 / 7   (+17 / +5)
#         ALIMBONGO 6 / 4          -> 22 / 13  (+16 / +9)
#         Both are Nord-Kivu zones; both 24h columns read ZERO on that day; the
#         Nord-Kivu province row prints 37 cases / 29 deaths while its own
#         cumulative moves +70 / +43.  TOGETHER +33 CASES / +14 DEATHS.
#     (b) N-0226, SILENT.  Bunia (Ituri) 2,337 -> 2,340 (+3) with a 24h column
#         of 2; the Ituri row prints 10 while its cumulative moves +11. +1 CASE.
#     (c) N-0224, SILENT, FOUR ITURI ZONES.  The national cumulative deaths move
#         +47 against a printed 43.  Bunia 864 -> 866 (24h 1), Komanda
#         126 -> 127 (24h 0, and zero new cases), Nizi 372 -> 375 (24h 2),
#         Rwampara 538 -> 540 (24h 1).  +4 DEATHS.
#   33 + 1 = 34 cases and 14 + 4 = 18 deaths.  NOTHING ELSE IN THE WEEK MOVED
#   SILENTLY.  THIS RUN FORECASTS THE CUMULATIVE CHAIN, which is what is
#   scored, so the restatement is INSIDE the anchor week by construction:
#   445 cases and 271 deaths, not 411 and 253.  Section 3 then removes the
#   NON-RECURRING part of it from the forward level, by a named parameter.
#
# WHAT ELSE PASSES, all asserted in code below:
#   * The eight-province Tableau 1 sums exactly to the national cumulative on
#     ALL EIGHT DAYS.
#   * The zone NAME SETS at 19 Dec and 26 Dec are identical - "Aucune nouvelle
#     zone de sante touchee" is printed on all seven days, and the counter is
#     pinned at 69/178 zones (38.8 %) and 249/3,104 health areas EVERY DAY, for
#     a FIFTH consecutive week.
#   * The 493 unallocated Ituri deaths ("A ventiler") are still frozen at
#     0 cases / 493 deaths on every one of the eight days - a FIFTY-ONE-DAY
#     freeze - so they contributed exactly zero to the anchor week.
#   * DRC reports ZERO probable cases and ZERO probable deaths: the word
#     "probable" does not occur in any of the eight PDFs.
# N-0227 (data of Sunday 27 December) and N-0228 HAD NOT BEEN PUBLISHED at this
# cutoff; direct probes on every filename variant returned HTTP 404.
#
# PRINTING DEFECTS FOUND AND NOT USED, recorded so a reader can see they were
# looked for:
#   (a) N-0224's FAITS SAILLANTS sentence is VERBATIM IDENTICAL to N-0219's -
#       "71 cas confirmes dont 43 deces (28 communautaires et 15 intra-CTE)",
#       the same 71/43/28/15 quadruple five days apart.  Its CUMULATIVE
#       reconciles with its own province rows and is used; ITS 24h DEATH SPLIT
#       IS TREATED AS UNRELIABLE and is used only in aggregate.
#   (b) N-0226 relabels "PATIENTS EN ISOLEMENT/CTE" as "(hors Nord-Kivu)" and
#       prints 229 against 846 the day before.  THIS IS A SERIES BREAK, NOT A
#       COLLAPSE IN ADMISSIONS, and no admissions figure is taken from it.
#   (c) N-0226's Nord-Kivu clinical, security and PSEA blocks print "Donnees du
#       jour non disponibles".
#   (d) N-0221's Ituri contact denominator (11,549) is inflated by Mandima
#       double-counting, which the report itself flags; the corrected rate is
#       81.7 % (7,830/9,582).
#   (e) N-0222's Ituri follow-up improvement is an artefact of six zones plus
#       Bunia dropping out of that day's data - again flagged in the report.
#   (f) N-0225's Ituri point-of-entry passage count (185,560) is identical to
#       N-0224's, i.e. carried over.
#   (g) N-0226's narrative says the national follow-up rate covers "les trois
#       provinces ayant transmis leurs donnees (hors Haut-Uele)" while its own
#       table lists four rows.
CUM_AT_SAT_12_DEC = {"cases": 13210, "deaths": 6598}  # N-0212
CUM_AT_SAT_19_DEC = {"cases": 13637, "deaths": 6843}  # N-0219  <- previous anchor
CUM_AT_SAT_26_DEC = {"cases": 14082, "deaths": 7114}  # N-0226  <-- THE ANCHOR
CUM_AT_FRI_18_DEC = {"cases": 13566, "deaths": 6800}  # N-0218, Friday-grid check
CUM_AT_FRI_25_DEC = {"cases": 14001, "deaths": 7066}  # N-0225, Friday-grid check

WK_CASES = CUM_AT_SAT_26_DEC["cases"] - CUM_AT_SAT_19_DEC["cases"]      # 445
WK_DEATHS = CUM_AT_SAT_26_DEC["deaths"] - CUM_AT_SAT_19_DEC["deaths"]   # 271
ANCHOR = dict(CUM_AT_SAT_26_DEC)
#  -> ANCHOR 14,082 confirmed cases / 7,114 confirmed deaths at Sat 26 Dec 2026,
#     implied CFR 50.52 %, exactly the 50,5 % INSP printed that day.  DRC
#     reports ZERO probable cases and ZERO probable deaths nationally, so
#     confirmed = total on the published basis and the spec's "confirmed"
#     target is unambiguous.

DAILY_CASES_ANCHOR_WEEK = [72, 50, 69, 47, 71, 55, 81]      # Sun 20 - Sat 26 Dec
DAILY_CASES_STATED = [72, 50, 69, 47, 71, 55, 47]           # printed 24h counts
DAILY_DEATHS_COMM = [26, 24, 26, 12, 28, 25, 14]
DAILY_DEATHS_CTE = [10, 14, 12, 7, 15, 20, 20]
# The restatement, split exactly as located above.
RESTATE_HARMONISED = (33, 14)   # Kayna + Alimbongo, N-0226, DECLARED
RESTATE_SILENT_CASES = 1        # Bunia, N-0226
RESTATE_SILENT_DEATHS = 4       # Bunia/Komanda/Nizi/Rwampara, N-0224
RESTATE_CASES = RESTATE_HARMONISED[0] + RESTATE_SILENT_CASES      # 34
RESTATE_DEATHS = RESTATE_HARMONISED[1] + RESTATE_SILENT_DEATHS    # 18
assert sum(DAILY_CASES_ANCHOR_WEEK) == WK_CASES
assert sum(DAILY_CASES_STATED) + RESTATE_CASES == WK_CASES
assert (sum(DAILY_DEATHS_COMM) + sum(DAILY_DEATHS_CTE)
        + RESTATE_DEATHS) == WK_DEATHS
# THE WEEK ON THE INCIDENCE BASIS - the seven printed 24h counts, i.e. the week
# stripped of every restatement.  THIS IS NOT THE SCORED QUANTITY; it is the
# quantity the forward level has to be built from.
WK_CASES_INCIDENT = sum(DAILY_CASES_STATED)          # 411, against 427 last week
WK_DEATHS_INCIDENT = (sum(DAILY_DEATHS_COMM)
                      + sum(DAILY_DEATHS_CTE))       # 253, against 244 last week
# THE DAILY SHAPE IS THE OTHER HALF OF THE READ: 72, 50, 69, 47, 71, 55, 47.
# There is no Christmas cliff - 25 December printed 55 and 26 December 47,
# against a week mean of 58.7 on the incidence basis - and no acceleration.
# The alternating high/low pattern (72/50/69/47/71/55/47) has a lag-1
# autocorrelation of about -0.74 and is the familiar batch-release rhythm of
# this series, not signal.
COMMUNITY_SHARE = (sum(DAILY_DEATHS_COMM)
                   / float(sum(DAILY_DEATHS_COMM) + sum(DAILY_DEATHS_CTE)))
PREV_DEATHS_COMM_19_DEC, PREV_WK_DEATHS, PREV_WK_CASES = 158, 245, 427
PREV_COMMUNITY_SHARE = PREV_DEATHS_COMM_19_DEC / float(PREV_WK_DEATHS)   # 0.6449
# THE SHARE OF THE WEEK'S NEW CONFIRMED CASES THAT WERE DETECTED POST-MORTEM.
# Community deaths are swab-positive corpses and enter the count as confirmed
# cases on the day they are swabbed, so this ratio is a direct, primary measure
# of how much of the epidemic is being found only at death.  IT IS COMPUTED ON
# THE INCIDENCE BASIS, because a restated case from a harmonisation exercise was
# never detected post-mortem this week at all.  IT FELL BACK.
POSTMORTEM_SHARE_OF_CASES = (sum(DAILY_DEATHS_COMM)
                             / float(WK_CASES_INCIDENT))              # 0.3771
PREV_POSTMORTEM_SHARE = PREV_DEATHS_COMM_19_DEC / float(PREV_WK_CASES)  # 0.3700
# Independent corroboration of the level: the WHO Director-General stated on
# 20 December, at the end of his DRC mission, that "six in ten deaths occur
# outside treatment centres"; INSP's own daily split gives 0.645 for the week
# ending 19 December and 0.613 for the anchor week.  WHO's Continental
# Preparedness and Response Plan of 18 December records that "approximately
# 33 % of cases" were found as community deaths at 9 December, against 37.7 %
# in the anchor week on the incidence basis.

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Weeks up to 2026-12-12 are the series this repository collected run by run,
# each Saturday cumulative read from its own SitRep (documented in
# reasoning/2026-11-17_all-forecast-full.md section 1.3 and
# reasoning/2026-12-15_all-forecast-full.md section 1).  The new week is
# computed from N-0219 / N-0226 above.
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
    ("2026-12-19", 427, 245),   # 13,210 -> 13,637   (N-0212 -> N-0219)
    ("2026-12-26", 445, 271),   # 13,637 -> 14,082   (N-0219 -> N-0226) <-- ANCHOR WEEK
]
assert WEEKLY_HISTORY[-1][1] == WK_CASES and WEEKLY_HISTORY[-1][2] == WK_DEATHS
# THE WEEKLY SERIES WITH THE ANCHOR WEEK PUT ON THE INCIDENCE BASIS.  Used ONLY
# to build the +1 candidates in section 3; the scored series above is unchanged.
# Previous weeks are left alone: the only restatement this series has audited
# before the anchor week is a single case/death (Wapinda, 13 December), so the
# earlier values are already on both bases to within one unit.
INCIDENT_HISTORY = ([(d, c, k) for d, c, k in WEEKLY_HISTORY[:-1]]
                    + [("2026-12-26", WK_CASES_INCIDENT, WK_DEATHS_INCIDENT)])
# NO INDEPENDENT INSP WEEKLY CROSS-CHECK IS AVAILABLE, FOR A THIRD RUN.
# The CNC weekly deck ("Repartition hebdomadaire des cas, deces, letalite
# SE<nn> 2026") is STILL at SE47, uploaded 2026-12-07T08:51:59, covering
# 22-28 November.  SE48 through SE52 DO NOT EXIST at this cutoff - re-verified
# against the media endpoint's full non-SitRep series, whose newest PDF of any
# kind is that same SE47 deck.  It is now TWENTY-TWO DAYS without an update on
# a cadence that had been roughly weekly.
# THE INDEPENDENT WEEKLY CROSS-CHECK THAT DOES EXIST THIS RUN comes from WHO
# instead: WHO AFRO External Situation Report 30 (data to 6 December, posted
# 16 December) publishes week 49 at 474 cases / 302 deaths and week 48 at
# 480 / 250 ON ITS OWN WEEK DEFINITION (Monday-Sunday WHO epi-weeks), which is
# NOT this file's grid, so it corroborates the LEVEL (~450-500 a week) and the
# DIRECTION but cannot be differenced against the series above.
# https://iris.who.int/bitstreams/6ce445c7-f259-4196-b0d8-503bd9677e04/download
SE47_WEEK = {"window": "2026-11-22..2026-11-28", "cases": 497, "deaths": 246}
assert SE47_WEEK["cases"] == WEEKLY_HISTORY[-5][1]
AFRO31_WEEK50 = {"cases": 437, "deaths": 250}   # WHO weeks, NOT this grid
AFRO31_WEEK49 = {"cases": 474, "deaths": 302}
OCHA_WEEK51 = {"cases": 431, "deaths": 244}     # OCHA weeks, NOT this grid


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

# Nested log-linear windows, computed rather than typed, ON BOTH BASES.
#   REPORTED (scored) basis - the series above:
#     cases   4wk -0.00230 (se 0.0131)  6wk -0.01224 (se 0.0124)  8wk -0.00629 (se 0.0069)
#     deaths  4wk -0.01371 (se 0.0271)  6wk +0.01477 (se 0.0137)  8wk +0.02212 (se 0.0084)
#   INCIDENCE basis - the same series with the anchor week at 411/253:
#     cases   4wk -0.02614  6wk -0.02360  8wk -0.01291
#     deaths  4wk -0.03433  6wk +0.00495  8wk +0.01639
# *** THE TWO BASES DISAGREE ABOUT THE SIGN OF THE WEEK AND THAT IS THE WHOLE
# *** PROBLEM THIS RUN HAS TO SOLVE.  On the reported basis the anchor week is
# UP 4.2 % on cases and UP 10.6 % on deaths; on the incidence basis it is DOWN
# 3.5 % on cases and UP 3.7 % on deaths.  The 34-case / 18-death restatement is
# the entire difference.  THE SCORED SERIES IS THE REPORTED ONE, so the
# WEEKLY_HISTORY above and the turning-point classification below both use it;
# the CANDIDATES in section 3 use the incidence series, because a candidate is
# a statement about the LEVEL the next week will be drawn from and a one-off
# harmonisation is not part of that level.
# WHAT IS COMMON TO BOTH READINGS: the case windows are negative on every
# window on both bases, and the death windows straddle zero on both.  The
# convergence this file reported last run HELD, and the deaths moved back up:
# the death four-week window is negative on both bases while the six- and
# eight-week windows are positive, i.e. the deaths are flat with a recent dip
# that the anchor week partly reversed.
# The seventeen-week slopes, spanning the whole post-peak period, are
# -0.96 %/wk on reported cases (-1.11 %/wk on the incidence series) and
# +0.53 %/wk on reported deaths (+0.39 %/wk incident).
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_SE = {m: {w: _loglin(s[-w:])[2] for w in (4, 6, 8)}
            for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_16 = {m: _loglin(s)[0] for m, s in (("cases", CASES_SERIES),
                                          ("deaths", DEATHS_SERIES))}

# *** IS THE PICTURE A GRID ARTEFACT?  THE TWO GRIDS NOW DISAGREE, AND THE
# *** DISAGREEMENT IS ITSELF INFORMATIVE RATHER THAN A WARNING.
# The Saturday-Friday series this file has carried since the 2026-11-24 run,
# extended by one week with 14,001 - 13,566 = 435 cases and 7,066 - 6,800 = 266
# deaths (N-0218 -> N-0225), RISES 408 -> 435 on cases (+6.6 %) and 225 -> 266
# on deaths (+18.2 %).  The Sunday grid rises 4.2 % and 10.6 % on the reported
# basis and FALLS 3.5 % / rises 3.7 % on the incidence basis.
# WHY THE FRIDAY GRID IS SO MUCH STRONGER, and it is not a mystery:
#   * ITS PREVIOUS WEEK (Sat 12 - Fri 18 Dec) CONTAINED ALL THREE STRIKE DAYS
#     (15, 16, 17 December) and was the lowest Friday-grid week in the series.
#     It is a depressed base, so the week-on-week rise is mostly base effect.
#   * ITS NEW WEEK (Sat 19 - Fri 25 Dec) CONTAINS NO CASE RESTATEMENT AT ALL -
#     the Kayna/Alimbongo harmonisation and the Bunia silent case both land on
#     SATURDAY 26 DECEMBER, outside it - so 435 IS PURE INCIDENCE, carrying only
#     the +4 silent Ituri deaths of 24 December.
#   * SO THE TWO GRIDS AGREE ONCE BOTH ARE PUT ON THE INCIDENCE BASIS AND THE
#     STRIKE IS ALLOWED FOR: Friday-grid incidence 435, Sunday-grid incidence
#     411, four-week reported mean 441.  THE UNDERLYING WEEKLY LEVEL IS
#     SOMEWHERE AROUND 410-440 AND THAT IS WHERE THIS RUN PUTS IT.
# THIS RUN FORECASTS THE SUNDAY GRID, because that is what INSP's own epi-week
# convention uses and what is scored.
FRIDAY_GRID_CASES = [577, 591, 501, 375, 453, 472, 501, 461, 538, 465, 437,
                     446, 492, 414, 490, 408, 435]
FRIDAY_GRID_DEATHS = [272, 303, 239, 176, 228, 235, 221, 267, 271, 228, 230,
                      243, 250, 264, 286, 225, 266]
assert (FRIDAY_GRID_CASES[-1]
        == CUM_AT_FRI_25_DEC["cases"] - CUM_AT_FRI_18_DEC["cases"])
assert (FRIDAY_GRID_DEATHS[-1]
        == CUM_AT_FRI_25_DEC["deaths"] - CUM_AT_FRI_18_DEC["deaths"])
FRIDAY_GRID_SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
                      for m, s in (("cases", FRIDAY_GRID_CASES),
                                   ("deaths", FRIDAY_GRID_DEATHS))}

# ---------------------------------------------------------------------------
# 1b. GEOGRAPHY.  NORD-KIVU IS NOW 72 % OF THE WEEK AND BENI ALONE IS 30 %.
# Tableau 2 of N-0219 and N-0226, read from the PDFs.  Both tables were checked
# column-by-column against their own printed province rows and the province rows
# against the national total on ALL EIGHT DAYS, so the zone deltas below are
# arithmetic on verified data.  Every zone NOT listed here was identical in the
# two reports; the zone NAME SETS at 19 Dec and 26 Dec are identical, i.e. no
# zone was added or removed, and "Aucune nouvelle zone de sante touchee" is
# printed on all seven days.
#   (cumulative cases 19 Dec -> 26 Dec, cumulative deaths 19 Dec -> 26 Dec)
ZONE_MOVED = {
    # ----- Ituri: +118 cases / +70 deaths
    "Bunia":      ((2302, 2340), (856, 871)),    # +1 case SILENT (N-0226)
    "Nizi":       ((952, 970), (365, 378)),      # +1 death SILENT (N-0224)
    "Mambasa":    ((230, 247), (136, 151)),
    "Mandima":    ((814, 829), (403, 410)),
    "Lita":       ((393, 404), (195, 199)),
    "Rwampara":   ((1352, 1359), (535, 542)),    # +1 death SILENT (N-0224)
    "Lolwa":      ((51, 56), (12, 13)),
    "Mangala":    ((512, 515), (206, 208)),
    "Mongbwalu":  ((772, 774), (389, 392)),
    "Komanda":    ((200, 201), (125, 127)),      # +1 death SILENT (N-0224)
    "Nia-Nia":    ((351, 352), (210, 211)),
    # ----- Nord-Kivu: +319 cases / +196 deaths
    "Beni":       ((1460, 1595), (955, 1044)),
    "Oicha":      ((263, 305), (120, 130)),
    "Mutwanga":   ((262, 299), (118, 145)),
    "Kalunguta":  ((172, 198), (83, 94)),
    "Katwa":      ((798, 815), (524, 536)),
    "Kayna":      ((3, 20), (2, 7)),             # DECLARED HARMONISATION
    "Alimbongo":  ((6, 22), (4, 13)),            # DECLARED HARMONISATION
    "Mabalako":   ((202, 209), (75, 77)),
    "Musienene":  ((231, 238), (117, 125)),
    "Butembo":    ((393, 399), (243, 254)),
    "Kyondo":     ((83, 86), (32, 39)),
    "Vuhovi":     ((84, 88), (29, 33)),
    "Masereka":   ((83, 85), (25, 26)),
    # ----- Haut-Uele: +4 cases / +2 deaths
    "Isiro":      ((131, 133), (62, 63)),
    "Watsa":      ((35, 37), (8, 9)),
    # ----- Tshopo: +4 cases / +3 deaths - THE PROVINCE THAT RESTARTED
    "Kabondo":            ((33, 36), (6, 9)),
    "Makiso-Kisangani":   ((50, 51), (20, 20)),
}
ZONE_NEW = {z: (c[1] - c[0], d[1] - d[0]) for z, (c, d) in ZONE_MOVED.items()}
ZONE_PROVINCE = {
    **{z: "Ituri" for z in ("Bunia", "Nizi", "Mambasa", "Mandima", "Lita",
                            "Rwampara", "Lolwa", "Mangala", "Mongbwalu",
                            "Komanda", "Nia-Nia")},
    **{z: "Nord-Kivu" for z in ("Beni", "Oicha", "Mutwanga", "Kalunguta",
                                "Katwa", "Kayna", "Alimbongo", "Mabalako",
                                "Musienene", "Butembo", "Kyondo", "Vuhovi",
                                "Masereka")},
    **{z: "Haut-Uele" for z in ("Isiro", "Watsa")},
    **{z: "Tshopo" for z in ("Kabondo", "Makiso-Kisangani")},
}
PROV_NEW = {}
for _z, _v in ZONE_NEW.items():
    _p = ZONE_PROVINCE[_z]
    _a, _b = PROV_NEW.get(_p, (0, 0))
    PROV_NEW[_p] = (_a + _v[0], _b + _v[1])
for _p in ("Sud-Kivu", "Bas-Uele", "Sud-Ubangi", "Nord-Ubangi"):
    PROV_NEW[_p] = (0, 0)     # identical in N-0219 and N-0226, all eight days
# THE PROVINCE TABLE, cumulative at the anchor (N-0226 Tableau 1), carried so
# the national identity is asserted rather than asserted-by-assertion:
PROVINCE_CUM_26_DEC = {"Ituri": (8841, 4240), "Nord-Kivu": (4469, 2569),
                       "Haut-Uele": (618, 256), "Tshopo": (125, 41),
                       "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
                       "Sud-Ubangi": (2, 1), "Nord-Ubangi": (11, 2)}
PROVINCE_CUM_19_DEC = {"Ituri": (8723, 4170), "Nord-Kivu": (4150, 2373),
                       "Haut-Uele": (614, 254), "Tshopo": (121, 38),
                       "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
                       "Sud-Ubangi": (2, 1), "Nord-Ubangi": (11, 2)}
assert sum(v[0] for v in PROVINCE_CUM_26_DEC.values()) == ANCHOR["cases"]
assert sum(v[1] for v in PROVINCE_CUM_26_DEC.values()) == ANCHOR["deaths"]
assert sum(v[0] for v in PROVINCE_CUM_19_DEC.values()) == CUM_AT_SAT_19_DEC["cases"]
assert sum(v[1] for v in PROVINCE_CUM_19_DEC.values()) == CUM_AT_SAT_19_DEC["deaths"]
for _p in PROVINCE_CUM_26_DEC:
    _d = (PROVINCE_CUM_26_DEC[_p][0] - PROVINCE_CUM_19_DEC[_p][0],
          PROVINCE_CUM_26_DEC[_p][1] - PROVINCE_CUM_19_DEC[_p][1])
    assert _d == PROV_NEW[_p], (_p, _d, PROV_NEW[_p])
assert sum(v[0] for v in PROV_NEW.values()) == WK_CASES
assert sum(v[1] for v in PROV_NEW.values()) == WK_DEATHS
#  -> Nord-Kivu 319/445 = 71.7 % of cases and 196/271 = 72.3 % of deaths, UP
#     from 67.2 % / 65.7 % last week.  Ituri 118/70, down from 133/81.
#     ITURI'S SHARE OF CUMULATIVE CASES FELL 64.0 % -> 62.8 % IN ONE WEEK, and
#     INSP's own prose changed with it: N-0226 says "la transmission demeure
#     soutenue AU NORD-KIVU" where every earlier report said "en Ituri et au
#     Nord-Kivu".  Nord-Kivu's cumulative case-fatality is 57.5 % against
#     Ituri's 48.0 %, so the continuing transfer of the centre of mass keeps
#     pushing reported deaths per reported case up mechanically - which is why
#     the anchor week's reported death-to-case ratio is 1.67 sd high.
#     NET OF THE HARMONISATION Nord-Kivu added 286 cases / 182 deaths, i.e.
#     69.6 % of the incident week - still a rise on 67.2 %.
NK_NEW_INCIDENT = (PROV_NEW["Nord-Kivu"][0] - RESTATE_HARMONISED[0],
                   PROV_NEW["Nord-Kivu"][1] - RESTATE_HARMONISED[1])  # (286, 182)

BENI_NEW = ZONE_NEW["Beni"]                                   # (135, 89)
#  BENI ALONE: 30.3 % of the national week's cases and 32.8 % of its deaths
#  (32.8 % / 35.2 % of the INCIDENT week), a one-week reported death-to-case
#  ratio of 0.659 and a CUMULATIVE case-fatality of 65.5 % (1044/1595).  This
#  is the largest single-zone load in the outbreak for a FOURTH consecutive
#  week and the gap is widening.  N-0226: Beni (15), Oicha (11), Katwa (5) and
#  Kalunguta (3) supplied 72.3 % of that day's new cases.
#  *** AND BENI IS WHERE THE SURVEILLANCE IS BREAKING.  N-0226 puts Beni's
#  contact follow-up at 71.6 % (4,198/5,867) - IMPROVED from 63.3 % - but Beni
#  still holds 47 % of Nord-Kivu's unseen contacts, 1,567 people lost to
#  follow-up or never seen.
OICHA_NEW = ZONE_NEW["Oicha"]                                 # (42, 10)
#  OICHA ACCELERATED: +30 -> +42 (+40 %), with its biggest single day (11) on
#  the anchor day itself, and its follow-up fell 88.1 % -> 78.9 %.
MUTWANGA_NEW = ZONE_NEW["Mutwanga"]                           # (37, 27)
#  *** MUTWANGA IS AGAIN THE SINGLE MOST IMPORTANT ZONE IN THIS RUN'S SPILLOVER
#  DELIVERABLE, AND ITS PATTERN THIS WEEK IS A WARNING RATHER THAN A FALL.  It
#  sits on the Mpondwe/Kasindi crossing - the main DRC-Uganda road; "Kasindi"
#  is not itself a health zone and the SitReps locate the border post as
#  "Bulongo/Mutwanga".  Its cases went +45 -> +37, BUT ITS CASE COUNT FROZE AT
#  299 FROM 24 DECEMBER WHILE ITS DEATHS KEPT CLIMBING (+12 over 24-26 Dec, all
#  intra-CTE), AND ITS CONTACT FOLLOW-UP COLLAPSED FROM 67.4 % TO 45.9 %
#  (765/1,668) ON THE ANCHOR DAY.  A zone whose deaths rise while its cases
#  stop moving and whose follow-up halves is not a zone that is getting better.
#  Mutwanga holds 26 % of Nord-Kivu's unseen contacts.

# THE KASINDI / BENI-BUTEMBO CORRIDOR - the twelve Nord-Kivu zones on or feeding
# the road to the Uganda border.  The two zones that moved this week outside it,
# KAYNA AND ALIMBONGO, moved ONLY by the declared harmonisation, so on the
# incidence basis the corridor again took ALL of Nord-Kivu's growth.
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Katwa", "Musienene", "Vuhovi", "Masereka",
                  "Kyondo", "Lubero"]
CORRIDOR_NEW = sum(ZONE_NEW.get(z, (0, 0))[0] for z in CORRIDOR_ZONES)   # 286
assert CORRIDOR_NEW == NK_NEW_INCIDENT[0]
CORRIDOR_SHARE = CORRIDOR_NEW / float(WK_CASES_INCIDENT)        # 0.696
CORRIDOR_PER_DAY = CORRIDOR_NEW / 7.0                           # 40.9
PREV_CORRIDOR_PER_DAY = 287 / 7.0                               # 41.0
#  -> THE CORRIDOR IS FLAT IN ABSOLUTE TERMS (287 -> 286, 41.0 -> 40.9 a day)
#     AND UP IN SHARE (67.2 % -> 69.6 % of the incident week).  The national
#     incident week fell 3.5 % and the corridor fell 0.3 %.  This is the THIRD
#     consecutive week in which the border-facing part of the epidemic holds up
#     better than the national total.

# Border-facing counts for the spillover deliverable, all computed from the
# same zone deltas so the two deliverables cannot disagree.
UGANDA_FACING_ITURI = ["Aru", "Ariwara", "Aungba", "Logo", "Mahagi", "Tchomia"]
UGANDA_FACING_NEW = sum(ZONE_NEW.get(z, (0, 0))[0] for z in UGANDA_FACING_ITURI)  # 0
CAR_FACING_NEW = sum(PROV_NEW[p][0] for p in ("Nord-Ubangi", "Bas-Uele",
                                              "Sud-Ubangi"))                     # 0
SOUTH_SUDAN_FACING_NEW = PROV_NEW["Haut-Uele"][0]                                # 4
CONGO_FACING_NEW = PROV_NEW["Tshopo"][0]                                         # 4
RWANDA_FACING_NEW = sum(ZONE_NEW.get(z, (0, 0))[0]
                        for z in ("Kibirizi", "Goma"))                           # 0
BURUNDI_FACING_NEW = PROV_NEW["Sud-Kivu"][0]                                     # 0
# THE BUTEMBO-LUBERO-KANYABAYONGA AXIS, which is the road toward Rutshuru and
# thence Rwanda, and the one thing that argues for Rwanda at all:
RWANDA_AXIS_NEW = sum(ZONE_NEW.get(z, (0, 0))[0]
                      for z in ("Katwa", "Musienene", "Masereka", "Kyondo",
                                "Butembo", "Lubero"))                            # 35
PREV_RWANDA_AXIS_NEW = 60                                                        # w/e 19 Dec
# *** AND THE ONE GENUINELY NEW GEOGRAPHIC FACT OF THE WEEK IS THE
# *** HARMONISATION ITSELF, WHICH IS A STATEMENT ABOUT THE SOUTHERN AXIS.
# Kayna and Alimbongo are Lubero-territory zones south of the corridor, on the
# road toward Rutshuru and Goma.  They were carried at 3 and 6 cumulative cases
# for weeks and are now carried at 20 and 22 - understated by 6.7x and 3.7x.
# THIS IS DIRECT, MEASURED EVIDENCE THAT THE SOUTHERN AXIS HAD MORE
# TRANSMISSION THAN THE PUBLISHED SERIES SHOWED, and it is why Rwanda's hazard
# is only trimmed for elapsed zero rather than cut.  It is NOT new
# transmission: both zones' 24h columns read zero and their cases are
# historical, which is why they are excluded from CORRIDOR and AXIS arithmetic.
TSHOPO_RESTART = ZONE_NEW["Kabondo"][0] + ZONE_NEW["Makiso-Kisangani"][0]   # 4
# *** TSHOPO RESTARTED AFTER BEING FROZEN, AND IT IS THE ONE BORDER THAT GOT
# *** LOUDER THIS WEEK.  N-0222 (22 December) names it in the faits saillants:
# "La reprise de la transmission dans la Tshopo (3 deces communautaires
# confirmes a Kabondo, AS Gloria)".  N-0224 adds Tshopo case n-0128 at
# MAKISO-KISANGANI, which is the Kisangani river-port zone - exactly the
# corridor WHO's Rapid Risk Assessment v5 names as the route to the Republic of
# the Congo.  Tshopo had been pinned at 121/38 at every zone for the whole
# previous anchor week.
ZONES_AFFECTED = (69, 178)      # 38.8 %, UNCHANGED on all eight days - every
#   one of N-0220..N-0226 prints "Aucune nouvelle zone de sante touchee", and
#   the health-area count held at 249/3,104 (8.0 %) all week.  THIS IS THE
#   FIFTH CONSECUTIVE WEEK WITH NO GEOGRAPHIC EXTENSION, and WHO AFRO's
#   External Situation Report 31 (data to 13 December, posted 24 December)
#   states the same thing from its own pipeline: "No new health zone was
#   reported as affected during the reporting period."
# *** THE 42-DAY COUNT STILL CANNOT BE REFRESHED, FOR A SECOND RUN.  The
# sentence "19 zones de sante ont atteint au moins 42 jours..." has not
# returned to any of N-0220..N-0227.  19 at 16 December remains the last
# published figure and is carried as LAST-KNOWN, never asserted for the anchor.
ZONES_42_DAYS_LAST_PUBLISHED = (19, "2026-12-16")
# WHAT THE PROVINCE COUNTDOWN DOES SAY, read from N-0226 and checkable:
#   Sud-Ubangi    last case 22/09/2026 - 95 days at the anchor
#   Bas-Uele      last case 09/10/2026 - 78 days at the anchor
#   NORD-UBANGI   CLEARED 42 DAYS INSIDE THE PREVIOUS +1 WINDOW AND IS AT DAY
#                 45 AT THE ANCHOR - exactly as the previous run forecast.
#   Sud-Kivu      last case 29/05/2026 - about 30 weeks
NORD_UBANGI_DAYS_AT_ANCHOR = 45
PROVINCES_PAST_42D = 4          # of eight; WHO repeated this on 26 December

# ---------------------------------------------------------------------------
# 1c. THE SURVEILLANCE PIPELINE.  TWO INDICATORS IMPROVED AND TWO WORSENED,
# *** AND THE TWO THAT IMPROVED DID SO INSIDE THE WEEK WHILE THE WEEK ENDED
# *** WITH A NEW STOPPAGE.  Last run all four moved the wrong way.  Section 6
# therefore HOLDS both reporting rates and widens their bands rather than
# moving the medians.
NK_SAMPLES_RECEIVED = [236, 249, 321, 335, 372, 289, 237]   # Sun 20 - Sat 26 Dec
NK_SAMPLES_ANALYSED = [236, 249, 321, 309, 315, 287, 230]
NK_NEW_POS = [(31, 112), (20, 112), (30, 192), (25, 190), (34, 177),
              (23, 178), (16, 96)]       # positives / new samples
ITURI_SAMPLES_RECEIVED = [245, 241, 183, 216, 192, 186, 217]
ITURI_NEW_POS = [(18, 109), (9, 105), (15, 89), (13, 100), (11, 91),
                 (7, 59), (8, 84)]
NK_NEW_POSITIVITY = [a / float(b) for a, b in NK_NEW_POS]
ITURI_NEW_POSITIVITY = [a / float(b) for a, b in ITURI_NEW_POS]
NK_ITURI_SAMPLES = sum(NK_SAMPLES_ANALYSED) + sum(ITURI_SAMPLES_RECEIVED)  # 3,227
# POOLED positivity over the week, which is the right statistic: a single
# anchor-day value is noisy, a lesson this file recorded the hard way last run.
NK_POSITIVITY_POOLED = (sum(a for a, _ in NK_NEW_POS)
                        / float(sum(b for _, b in NK_NEW_POS)))      # 0.1694
ITURI_POSITIVITY_POOLED = (sum(a for a, _ in ITURI_NEW_POS)
                           / float(sum(b for _, b in ITURI_NEW_POS)))  # 0.1272
PREV_NK_POSITIVITY_POOLED = 0.1371     # w/e 19 Dec, same construction
PREV_ITURI_POSITIVITY_POOLED = 0.1222  # w/e 19 Dec
#   *** NORD-KIVU'S POOLED NEW-SAMPLE POSITIVITY ROSE AGAIN, 13.7 % -> 16.9 %,
#   ON A SMALLER SAMPLE COUNT (1,057 new samples against 1,186).  Two readings
#   and this run does not choose between them: either the net is falling
#   further behind its epidemic, or the stoppage has stripped out low-yield
#   routine sampling and left high-yield symptomatic referrals.  BOTH READINGS
#   ARGUE AGAINST RAISING THE CASE REPORTING RATE, which is why section 6
#   holds it.
#   ITURI'S POOLED POSITIVITY IS ESSENTIALLY FLAT (12.2 % -> 12.7 %) AND ITS
#   DAILY SERIES DRIFTS DOWN WITHIN THE WEEK, 16.5 % -> 9.5 %, with its
#   death-sample positivity ending at 2.6 % (2/77) against 14.8 % a week
#   earlier.  ITURI AND NORD-KIVU ARE DIVERGING ON THIS INDICATOR AS WELL AS
#   ON INCIDENCE.
#   Nord-Kivu carried a laboratory BACKLOG for the first time in this series -
#   26 samples pending on 23 December and 38 on 24 December, cleared to 2 by
#   25 December.  THE 71 CASES OF 24 DECEMBER ARE PARTLY THAT BACKLOG
#   CLEARING, which is one reason the daily series is not read as signal.
FOLLOWUP_DAILY = [77.4, 78.6, 80.9, 78.9, 80.2, None, None]  # % contacts seen
#   *** THE NATIONAL FOLLOW-UP SERIES BREAKS ON THE LAST TWO DAYS AND MUST NOT
#   BE MODELLED AS CONTINUOUS.  25 December prints 84.5 % but EXCLUDES
#   NORD-KIVU entirely ("les dernieres donnees disponibles remontent au
#   24 decembre"); 26 December prints 80.0 % but EXCLUDES HAUT-UELE.  The
#   denominators swing 26,150 -> 31,038 -> 7,698 -> 24,106 as provinces drop in
#   and out.  N-0226 gives the only like-for-like comparison that exists and it
#   is the number used: "80,0 % ... contre 80,1 % le 24 decembre A PERIMETRE
#   EGAL, derniere date ou les donnees du Nord-Kivu etaient disponibles."
FOLLOWUP_LIKE_FOR_LIKE = 0.800          # anchor day, equal perimeter
PREV_FOLLOWUP_MEAN = 0.7606             # w/e 19 Dec, seven-day mean
FOLLOWUP_MEAN = sum(x for x in FOLLOWUP_DAILY if x is not None) / 5.0 / 100.0
#   -> 0.7920 over the five comparable days, against 0.7606 last week: UP ABOUT
#   3 POINTS, recovering most of last week's 4.85-point strike fall but still
#   15 points below the 95 % target.  THE PROVINCE DETAIL IS WHERE THE DANGER
#   IS: Beni IMPROVED 63.3 % -> 71.6 % but still holds 1,567 contacts lost or
#   never seen (47 % of Nord-Kivu's total); MUTWANGA COLLAPSED 67.4 % -> 45.9 %
#   and holds another 26 %; Oicha fell 88.1 % -> 78.9 %.
ALERTS_VERIFIED = [4553, 5649, 5665, 5949, 5362, 4150, 5006]
ALERTS_VALIDATED_SUSPECT = [291, 493, 462, 517, 585, 291, 466]
ALERTS_MEAN = sum(ALERTS_VERIFIED) / 7.0                     # 5,190.6
PREV_ALERTS_MEAN = (4298 + 4724 + 5793 + 4531 + 5533 + 5361 + 5172) / 7.0  # 5,058.9
#   ~5,191 alerts verified a day - UP 2.6 % on last week - of which 5.4-10.9 %
#   become suspected cases.  THE ALERT PIPELINE RAN STRAIGHT THROUGH CHRISTMAS
#   AND IS THE SINGLE STRONGEST ARGUMENT THAT THIS WAS NOT A HOLIDAY REPORTING
#   FAILURE.  Only six of eight provinces transmitted alert data on the anchor
#   day (Bas-Uele ND), so 5,006 is a floor, not a fall.
SUSPECTS_INVESTIGATED_26_DEC = 382 / 466.0     # 0.820, N-0226
HEALTH_WORKERS_AFFECTED = 297   # PPL, N-0226 and N-0227: Ituri 180,
#   Haut-Uele 57, Nord-Kivu 47, Tshopo 12, Bas-Uele 1.  UNCHANGED from the
#   previous anchor - ZERO new frontline-worker infections booked in the week.

# *** THE STRIKE DID NOT END.  IT MOVED, PAUSED AND RESTARTED LARGER, AND THE
# *** RESTART IS THE DEFINING OPERATIONAL FACT OF THE +1 WEEK.
# WHAT THE SITREPS SAY.  The seven-point-of-control stoppage at Beni, Oicha and
# Mabalako that was running at the previous anchor is last named in N-0221
# (21 December): "Le dispositif reste fragilise par la greve des PoC a Beni,
# Oicha et Mabalako (primes impayees depuis plus de 3 mois)".  FROM N-0222
# ONWARD IT IS NEVER MENTIONED AGAIN, AND NO REPORT STATES THAT IT WAS LIFTED.
# Nord-Kivu point-of-control report completeness recovered 60.9 % (14/23) on
# 19 and 21 December to 82.6 % (19/23) on 22 December and 87.0 % (20/23) on the
# anchor day, and N-0223 records "paiement effectif des prestataires
# d'octobre-novembre 2026" in Nord-Kivu.  SO THE MID-WEEK RECOVERY IS REAL AND
# IT IS PAID FOR - BUT ONLY OCTOBER AND NOVEMBER WERE PAID.
POC_COMPLETENESS = [None, 0.609, 0.826, 0.696, 0.696, 0.696, 0.870]  # Nord-Kivu
# *** AND THEN, ON FRIDAY 25 DECEMBER, THE SURVEILLANCE AGENTS AT BENI STOPPED
# *** WORK AGAIN, AND THIS TIME THE POSTS WERE PHYSICALLY ABANDONED.
# Radio Okapi, published Monday 28 December 2026 at 17:32, "Ebola a Beni :
# plusieurs points de controle sanitaire abandonnes faute de paiement des
# primes des agents":
#   "Cette situation fait suite a l'arret de travail observe DEPUIS VENDREDI
#    DERNIER par les agents de surveillance" - Friday 25 December -
#   "plusieurs postes de controle sanitaire sont actuellement abandonnes,
#    notamment ceux de MAVIVI, d'OICHA et de KATSANA".
#   The standfirst says seven months of arrears and the body says six; the
#   article does not reconcile them, and neither does this file.  Travellers
#   pass without temperature checks or systematic handwashing.  The article
#   notes that the Health Minister and the WHO Director-General had promised a
#   week earlier, during the 20-21 December visit, to settle the agents'
#   demands, and that nothing has changed on the ground.
#   https://www.radiookapi.net/2026/12/28/actualite/sante/ebola-beni-plusieurs-
#   points-de-controle-sanitaire-abandonnes-faute-de
# AND IT IS NOT ONLY BENI:
#   * NIZI (ITURI), the fourth-largest health zone by caseload: MORE THAN 300
#     response workers - doctors, nurses and community health workers - on
#     strike over unpaid wages, reported 22 December and updated 25 December
#     (AFREEQUE, sourcing Le Potentiel).  Nizi added 18 cases and 13 deaths in
#     the anchor week.
#     https://afreeque.com/en/news/ebola-in-dr-congo-300-response-workers-
#     strike-in-nizi
#   * BIENA (LUBERO, NORD-KIVU): eight months of salary arrears for response
#     contractors; REDHO warned on 27 December that a stoppage is being
#     prepared (Radio Okapi, 28 December).
#   * BAS-UELE: IPC supervisors on strike, named in N-0223 through N-0227.
#   * TSHOPO: health-worker strike and five months of PECH arrears (N-0224,
#     N-0226, N-0227).
#   * OICHA: "une greve timide de l'equipe de decontamination" (N-0227).
STRIKE_RESTART_DATE = "2026-12-25"
STRIKE_DAYS_IN_ANCHOR_WEEK = 2          # 25 and 26 December
STRIKE_DAYS_IN_PLUS1_WEEK = 7           # the whole +1 week, unless settled
#   WHAT IT HAS DONE SO FAR, measured rather than asserted.  The two anchor-week
#   days inside the restart printed 55 and 47 cases, against a week mean of
#   58.7 on the incidence basis - BELOW, BUT INSIDE THE WEEK'S OWN RANGE
#   (47-72), and 47 is exactly what 23 December printed before any restart.
#   THE CLEAR SIGNAL IS NOT IN THE CASE COUNT, IT IS IN CONTACT FOLLOW-UP:
#   NORD-KIVU WENT 77.4 % ON 26 DECEMBER TO 65.4 % (11,362/17,369) ON
#   27 DECEMBER, A TWELVE-POINT FALL IN ONE DAY (N-0227).
NK_FOLLOWUP_26_DEC = 0.774
NK_FOLLOWUP_27_DEC = 0.654

# *** ONE DAY OF THE +1 WEEK IS ALREADY OBSERVED, AND THIS RUN USES IT AS A
# *** CROSS-CHECK RATHER THAN AS A CANDIDATE.
# INSP SitRep N-0227, data of SUNDAY 27 DECEMBER, published 28 December, was
# NOT yet on the WordPress media index at this cutoff but IS live at the
# canonical uploads path and was downloaded and parsed:
#   https://insp.cd/wp-content/uploads/2026/12/SitRep_N227_27-12-2026_VF.pdf
#   cumulative 14,141 cases / 7,139 deaths, i.e. +59 CASES and +25 DEATHS on
#   the chain, against a printed 24h of 59 cases and 26 deaths (17 community,
#   9 intra-CTE).  The one-death gap is a downward restatement and is the first
#   NEGATIVE restatement this file has recorded.  Province deltas reconcile
#   exactly: Ituri +12/+5, Nord-Kivu +46/+19, Haut-Uele +1/+1.
#   N-0227 REPEATS THE KAYNA/ALIMBONGO HARMONISATION SENTENCE VERBATIM in its
#   faits saillants while its own zone rows show no further movement in either
#   zone - the third duplicated-prose instance in nine reports - so the
#   sentence is read as carried-over text, not a second harmonisation.
PLUS1_DAY1 = (59, 25)      # Sun 27 Dec, chain deltas
#   59 cases on day one of seven.  THE +1 CENTRAL PATH BELOW LANDS AT ABOUT
#   412 CASES, WHICH IS 58.8 A DAY.  That agreement is a coincidence of one
#   observation against a seven-day forecast and is reported as a check, not
#   used as evidence: the daily series' lag-1 autocorrelation is -0.59 over the
#   anchor week, so a high Sunday is routinely followed by a low Monday.
#   N-0228 (data of 28 December) DOES NOT EXIST at this cutoff; direct probes
#   on every filename variant returned HTTP 404.

# THE SUNDAY EFFECT - RE-MEASURED A FIFTH TIME, AND IT STILL ISN'T THERE.
SUNDAY_EFFECT = []
for _sun, _rest in ((65, 72.0), (48, 65.3), (82, 433 / 6.0), (68, 359 / 6.0),
                    (DAILY_CASES_STATED[0],
                     sum(DAILY_CASES_STATED[1:]) / 6.0)):
    SUNDAY_EFFECT.append(_sun / _rest)
#   w/e 28 Nov 0.903  w/e 5 Dec 0.735  w/e 12 Dec 1.137  w/e 19 Dec 1.137
#   w/e 26 Dec 1.273 (72 against a rest-of-week mean of 56.5)
#   MEAN ~1.04 ON FIVE OBSERVATIONS - i.e. STILL NO USABLE SUNDAY EFFECT, and
#   the sign has now flipped twice.  HOLIDAY_SHADE therefore stays near one.

# *** AND THE CHRISTMAS QUESTION IS NOW ANSWERED BY OBSERVATION RATHER THAN BY
# *** ASSUMPTION, WHICH IS THE SINGLE CLEANEST METHODOLOGICAL GAIN OF THIS RUN.
# The previous run assumed a 1.0 % reported-count drag at +1 for Christmas Day
# and carried a wide two-sided spread because no source stated whether INSP
# would slow.  THE WEEK HAS NOW HAPPENED:
#   * ALL SEVEN SITREPS WERE PUBLISHED, one per data date, no gaps, straight
#     through Christmas Day and Boxing Day.
#   * CHRISTMAS DAY ITSELF PRINTED 55 CASES and Boxing Day 47, against a week
#     mean of 58.7 - inside the week's own range and above 23 December's 47.
#   * The alert pipeline ran at 4,150 and 5,006 verified alerts on those two
#     days, against a week mean of 5,191.
#   * Nord-Kivu's laboratory analysed 287 and 230 samples on those two days.
# SO THERE WAS NO CHRISTMAS CLIFF IN EITHER PUBLICATION OR DETECTION, and the
# holiday tilt in section 3 is cut to almost nothing.  WHAT DID DEGRADE IS THE
# PUBLICATION LAG - N-0224 appeared on Boxing Day morning, N-0226 on 28
# December, and N-0227 only on 28 December without reaching the media index -
# and the per-province COMPLETENESS of individual tables, which is a different
# failure and is priced in section 6.
CHRISTMAS_DAY_CASES = DAILY_CASES_STATED[5]      # 55
BOXING_DAY_CASES = DAILY_CASES_STATED[6]         # 47
WEEK_MEAN_INCIDENT = WK_CASES_INCIDENT / 7.0     # 58.71

# ===========================================================================
# 2. HOW THE PREVIOUS FORECASTS SCORED - THE BEST WEEK THIS SERIES HAS HAD
# ===========================================================================
# Four published forecasts become scoreable at this cutoff, at four different
# horizons.  ON THE SCORED (REPORTED) BASIS ALL FOUR LANDED WELL AND THREE OF
# THE FOUR MISSED LOW, reversing a long run of high misses.  Every ratio below
# is also given on the INCIDENCE basis, because a reader has to see that the
# verdict depends on which basis is used.
#
# (a) THE 2026-12-22 RUN, anchor Sat 19 Dec, +1 week ending Sat 26 Dec:
#       cases   median 434, OBSERVED 445 reported (411 incident).
#               ratio 1.025 reported / 0.947 incident.  THE OBSERVATION SAT AT
#               THE 55TH PERCENTILE of the published predictive distribution.
#       deaths  median 250, OBSERVED 271 reported (253 incident).
#               ratio 1.084 / 1.012.  67TH PERCENTILE.
#       +1 cumulative case median 14,071 against an observed 14,082 - ELEVEN
#       CASES IN 14,082 (0.08 %), the best cumulative call in this record.
#       +1 cumulative death median 7,093 against 7,114 - TWENTY-ONE IN 7,114
#       (0.30 %).
#       *** THE ONE-OFF `STRIKE_CATCHUP` OF 1.030 THAT RUN INTRODUCED WAS
#       VINDICATED ON THE REPORTED BASIS AND WAS IF ANYTHING TOO SMALL: the
#       competing day-shape estimate of 11.5 % would have put +1 near 470,
#       which overshoots the reported 445 by 5.6 % but is much further from the
#       incident 411.  TAKING THE LOW ESTIMATE WAS RIGHT.
# (b) THE 2026-12-15 RUN, anchor Sat 12 Dec, +2 week ending Sat 26 Dec:
#       cases   median 441, OBSERVED 445.  ratio 1.009 - A 0.9 % MISS AT
#               FOURTEEN DAYS, the best +2 in this record.
#       deaths  median 257, OBSERVED 271.  ratio 1.054.
# (c) THE 2026-12-08 RUN, anchor Sat 5 Dec, +3 week ending Sat 26 Dec:
#       cases   median 448, OBSERVED 445.  ratio 0.993.
#       deaths  median 262, OBSERVED 271.  ratio 1.034.
# (d) THE 2026-12-01 RUN, anchor Sat 28 Nov, +4 week ending Sat 26 Dec:
#       cases   median 456, OBSERVED 445.  ratio 0.976.
#       deaths  median 227, OBSERVED 271.  ratio 1.194 - the worst of the
#               sixteen numbers here, and it is a DEATH call made before the
#               derived-RATIO_0 correction, which is the known defect it is
#               evidence for.
#   The four scored windows all end on the SAME Saturday, so they are NOT four
#   independent observations - they are four horizons onto one week.  The
#   dependence is disclosed wherever the calibration is used.
#   *** AND THE WHOLE TABLE FLIPS ON THE INCIDENCE BASIS: against 411 the four
#   case medians read 0.947, 0.932, 0.917 and 0.901, i.e. ALL FOUR MISSED HIGH
#   BY 5-10 %.  THE RESTATEMENT IS WORTH ABOUT 8 % OF A WEEK AND IT IS THE
#   DIFFERENCE BETWEEN "the best week this series has had" AND "a fifth
#   consecutive high miss".  THIS RUN'S CENTRAL JUDGMENT - that the forward
#   level should be built on the incidence series and then given back a priced
#   expected restatement - FOLLOWS DIRECTLY FROM THAT.
PREV_SCORED = {
    "2026-12-22 +1 (w/e 2026-12-26)": {"cases": (434, 445), "deaths": (250, 271)},
    "2026-12-15 +2 (w/e 2026-12-26)": {"cases": (441, 445), "deaths": (257, 271)},
    "2026-12-08 +3 (w/e 2026-12-26)": {"cases": (448, 445), "deaths": (262, 271)},
    "2026-12-01 +4 (w/e 2026-12-26)": {"cases": (456, 445), "deaths": (227, 271)},
}
PREV_SCORED_PERCENTILE = {"cases": 0.550, "deaths": 0.671}   # 2026-12-22 +1
# CALIBRATION, +1 cases, realised / forecast, now TWENTY-TWO pairs:
CALIB_RATIOS = [0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842,
                1.463, 1.052, 1.128, 1.084, 0.998, 0.913, 0.985, 0.972, 1.123,
                0.913, 1.000, 0.945, 1.025]
#   geometric mean 0.9865, log-sd 0.1655, against the model's implied +1 log-sd
#   of sqrt(1/NB_SIZE_CASES + SIGMA_LEVEL^2 + TAU_DRIFT^2).  At last run's
#   TAU_DRIFT of 0.145 that implied value is 0.1991 - THE MODEL IS 20 % WIDER
#   THAN THE EMPIRICAL SPREAD, essentially unchanged after last run's cut.
#   TAU_DRIFT IS HELD THIS RUN rather than cut a third time, and the reason is
#   at that parameter: the restatement adds a lumpy, strictly-positive shock
#   that the empirical ratio series does not yet contain enough of.
#
# CALIBRATION, +1 DEATHS, realised / forecast - SIX pairs now:
CALIB_RATIOS_DEATHS = [1.000, 1.068, 1.140, 1.015, 0.935, 1.084]
#   geometric mean 1.0387.  The derived RATIO_0 correction of three runs ago
#   took a 14 % systematic miss down to about 4 %, and the record now straddles
#   one (two below, four above).  The same derivation is run again this week,
#   unchanged in method.
#
# *** THE EXTERNAL MODELS ARE SCOREABLE TOO, AND BOTH IMPROVED SHARPLY.
#   epiforecasts' `results-3628` build (data cut 12 December) put the week
#   ending 26 December at 555.5 confirmed cases on this file's reading of its
#   path.  OBSERVED 445 reported.  Ratio 0.801 - 25 % HIGH, ITS FOURTH
#   CONSECUTIVE OVERSHOOT, and 35 % high against the incident 411.
#   BUT ITS NEW BUILD IS A DIFFERENT OBJECT (section 2f): `results-3635`, data
#   cut 18 December, forecasts 473 confirmed cases for the seven days to
#   25 December.  THAT IS A FRIDAY-GRID WINDOW AND THIS FILE CAN SCORE IT
#   DIRECTLY: 14,001 - 13,566 = 435 OBSERVED.  Ratio 0.920, i.e. 8.7 % high -
#   its best one-week call since this file began scoring it, and a third of its
#   previous error.
#   The hub's 2026-12-19-round pooling gave 473 by onset for the week ending
#   26 December, which last run converted to 456.1 on a report basis against an
#   observed 445: 2.5 % HIGH, after 16.3 % and 12.5 %.  THE HUB'S ERROR HAS
#   FALLEN BY A FACTOR OF SIX IN TWO WEEKS.
EPIFORECASTS_SCORED = {"cases_sunday_grid": (555.5, 445),
                       "cases_friday_grid_new_build": (473.0, 435)}
HUB_SCORED = {"cases": (456.1, 445)}
#
# *** HOW THE NINE CANDIDATES SCORED, ON BOTH BASES, AND THEY RANK ALMOST
# *** EXACTLY OPPOSITELY.  This is the single most important table in the run.
LAST_RUN_CANDIDATE_SCORES = {        # candidate -> (value, obs/cand reported,
                                     #               obs/cand incident)
    "level3": (439.67, 445 / 439.67, 411 / 439.67),
    "level4": (454.0, 445 / 454.0, 411 / 454.0),
    "hub": (456.1, 445 / 456.1, 411 / 456.1),
    "trend6": (434.4, 445 / 434.4, 411 / 434.4),
    "trend8": (431.0, 445 / 431.0, 411 / 431.0),
    "flat": (427.0, 445 / 427.0, 411 / 427.0),
    "trend4": (407.2, 445 / 407.2, 411 / 407.2),
    "continuation": (403.4, 445 / 403.4, 411 / 403.4),
    "published": (555.5, 445 / 555.5, 411 / 555.5),
}
#   ON THE REPORTED BASIS, best to worst:  level3 +1.2 %, level4 -2.0 %,
#     hub -2.4 %, trend6 +2.4 %, trend8 +3.2 %, flat +4.2 %, trend4 +9.3 %,
#     continuation +10.3 %, published -19.9 %.
#   ON THE INCIDENCE BASIS, best to worst:  trend4 +0.9 %, continuation +1.9 %,
#     flat -3.7 %, trend8 -4.6 %, trend6 -5.4 %, level3 -6.5 %, level4 -9.5 %,
#     hub -9.9 %, published -26.0 %.
#   THE ORDER IS VERY NEARLY REVERSED.  The level-reversion candidates win on
#   the basis that contains the restatement and the short-trend candidates win
#   on the basis that does not.  THE ONLY DEFENSIBLE RESPONSE IS SMALL WEIGHT
#   MOVES, and section 3 makes four of them, none larger than one point.
#   `published` is last on BOTH bases for a fourth consecutive week and is the
#   only candidate whose weight is not raised.

# ---------------------------------------------------------------------------
# 2b. THE OPERATIONAL PICTURE.  THE SURVEILLANCE ENVIRONMENT IS WORSE AT THE
# END OF THE WINDOW THAN AT ITS START, AND THE DETERIORATION IS CONCENTRATED
# IN EXACTLY THE ZONES THAT CARRY THE EPIDEMIC.
# WHAT IS NEW AND NEGATIVE, all dated:
#   * THE BENI SURVEILLANCE STOPPAGE RESTARTED ON FRIDAY 25 DECEMBER AND THE
#     POSTS AT MAVIVI, OICHA AND KATSANA ARE PHYSICALLY ABANDONED (section 1c;
#     Radio Okapi, 28 December).  Six to seven months of arrears.  THIS RUNS
#     THROUGH THE WHOLE +1 WEEK unless settled.
#   * NORD-KIVU'S CONTACT FOLLOW-UP FELL 77.4 % -> 65.4 % BETWEEN 26 AND
#     27 DECEMBER (N-0226, N-0227) - a twelve-point fall in one day.
#   * MORE THAN 300 RESPONSE WORKERS ARE ON STRIKE IN NIZI (ITURI), the fourth
#     largest zone by caseload, over two to four months of unpaid wages
#     (reported 22 December, updated 25 December).
#   * MUTWANGA'S CONTACT FOLLOW-UP COLLAPSED 67.4 % -> 45.9 % and Oicha's fell
#     88.1 % -> 78.9 % (N-0226).  Beni holds 1,567 contacts lost or never seen.
#   * ERVEBO COMPASSIONATE-USE VACCINATION HAS STOPPED IN TWO OF THE FOUR
#     TRANSMITTING PROVINCES.  Haut-Uele: "arret de la vaccination lie au
#     depassement du budget prevu", 10,100 doses received and ZERO remaining.
#     Ituri: campaign CLOSED on 24 December at 6,360 of an 8,000 target
#     (79.5 %), with MSF.  Nord-Kivu has 728 doses left of 14,500.  The
#     vaccination pillar's own "defi majeur" on the anchor day is "Arret des
#     operations lie au depassement du budget prevu".
#   * ITURI LOST DRINKING WATER AT 21 POINTS OF CONTROL on the anchor day after
#     the IOM-supplier contract was terminated (N-0226).  Pre-rupture of
#     PPE (Tyvek/Tychem) nationally.
#   * FARDC SOLDIERS ASSAULTED POINT-OF-CONTROL STAFF AT FONER, MAMBASA
#     (N-0225); CS Butsili in Beni was vandalised and nurses at Masereka
#     received armed threats (N-0226).
#   * EIGHT ITURI HEALTH ZONES - Fataki, Nizi, Mangala, Bambu, Kilo, Mongbwalu,
#     Lita, Damas - had humanitarian AND Ebola-response activities suspended or
#     restricted on security grounds, and about 80,000 people were newly
#     displaced in Djugu territory (OCHA Ituri Situation Report 12, published
#     24 December, covering November).  SEVEN AID ORGANISATIONS HAVE SUSPENDED
#     WORK OR RELOCATED STAFF IN ITURI SINCE 18 DECEMBER.
#   * ATTACKS ON HEALTH CARE: 138 verified at 16 December, 7 killed, 42 injured
#     (WHO news release, 20 December).  More than 130 per AP on 26 December.
#   * BARRIER MEASURES WERE VISIBLY ABANDONED OVER THE HOLIDAY IN BUNIA -
#     crowded markets, motorcycle taxis carrying three or four passengers,
#     vehicles carrying seven to nine (Radio Okapi, 27 December 18:35).  THIS
#     IS A TRANSMISSION RISK, NOT A REPORTING ONE, and its effect would appear
#     in confirmed counts around 8-18 January, i.e. at +2 and +3.
#     https://www.radiookapi.net/2026/12/27/actualite/sante/ebola-mepris-des-
#     mesures-barrieres-pendant-la-periode-des-festivites
#   * THE RESPONSE PLAN IS 56.3 % FUNDED against a US$2.13bn estimate, and MSF
#     stated on 21 December that "in North Kivu, despite the funding, WHO has
#     very little presence on the ground, and many community health workers are
#     absent".
#   * MSF ENDS ITS ACTIVITIES IN YAKOMA AND WAPINDA (NORD-UBANGI) ON
#     31 DECEMBER - inside the +1 week, on the CAR border.
# WHAT IMPROVED, and some of it is substantial:
#   * NORD-KIVU'S OCTOBER-NOVEMBER ARREARS WERE PAID (N-0223, repeated in
#     N-0226), and point-of-control report completeness recovered 60.9 % ->
#     87.0 % across the week.  December is still owed, which is why the
#     stoppage restarted.
#   * NATIONAL CONTACT FOLLOW-UP RECOVERED about three points on a like-for-like
#     basis, and BENI'S OWN RATE ROSE 63.3 % -> 71.6 %.
#   * 24-HOUR ISOLATION OF INVESTIGATED SUSPECTS ROSE 48.6 % -> 59.7 % between
#     WHO weeks 49 and 50 - the largest single-week gain in that indicator.
#   * NO NEW HEALTH ZONE FOR A FIFTH WEEK; NORD-UBANGI CLEARED 42 DAYS exactly
#     as the previous run forecast, making FOUR provinces past the threshold.
#   * THE BUNDIBUGYO-STRAIN VACCINE TRIAL LAUNCHED AT BENI ON 20 DECEMBER,
#     chaired by the national Health Minister with the WHO Director-General
#     present; a fifth Ituri TUMAINI site opened at Rwampara the same day;
#     ChAdOx1-BDBV entered on 30 November and mRNA-1469 is due.  PARTNERS has
#     enrolled more than 1,100 confirmed cases across seven sites.
#   * KENYA WAS DECLARED EBOLA-FREE ON 23 DECEMBER, leaving DRC as the only
#     country with active transmission.
#   * MSF, 21 December: "our centres in Butembo are not full... We have the
#     capacity to admit patients" - treatment capacity is not the binding
#     constraint.
# NET: the surveillance drag DEEPENS from 0.968 to 0.962 (section 3).  It is
# NOT deepened further because the alert pipeline ran at 5,191 a day through
# Christmas, follow-up recovered three points, and 24-hour isolation improved
# eleven points.  THERE IS NO `STRIKE_CATCHUP` THIS RUN, because this time the
# stoppage BEGINS inside the forecast window rather than ending before it.
ATTACKS_ON_HEALTHCARE = [(119, "2026-12-09"), (125, "2026-12-17"),
                         (138, "2026-12-16")]
ISOLATION_WITHIN_24H = (0.486, 0.597)   # WHO AFRO SR31, weeks 49 and 50
RESPONSE_PLAN_FUNDED = 0.563            # OCHA FTS via MSF, 21 December

# ---------------------------------------------------------------------------
# 2d. THE HUB.  `InsightNet-US/BDBV-Modeling-Hub` (hubverse), a joint effort of
# Insight Net (ACCIDDA, epiEngage), the School of Public Health of the
# University of Kinshasa and INSP itself.  Targets: `wk inc confirmed cases`
# BY SYMPTOM-ONSET WEEK (Sunday-Saturday, this run's grid exactly) and
# `wk R_t`.  THERE IS NO DEATHS TARGET AND NO CUMULATIVE TARGET - re-verified
# against `hub-config/tasks.json` - so the hub's death candidate below is
# DERIVED from its case candidate and is labelled as such.  The hub publishes
# NO OFFICIAL ENSEMBLE (no `*-ensemble` directory exists); the figure used here
# is an EQUAL-WEIGHT POOLING OF ALL SUBMITTED NATIONAL SAMPLE TRAJECTORIES,
# computed for this run from the repository at commit
# 7d91790ea250ac12d4b554bb2645ef07f74edc7a (2026-12-28 14:06:13 -0500).
# *** A SOURCING CORRECTION: `sjfox/BDBV-Modeling-Hub` is a STALE MIRROR
# (pinned at 2026-12-22, twelve vintages, six submissions in the last round).
# The canonical repository is `InsightNet-US/BDBV-Modeling-Hub` and this run
# uses only that one.
HUB_ROUND = "2026-12-26"
HUB_N_MODELS, HUB_N_TEAMS = 13, 13
#   Thirteen submissions in the 2026-12-26 round: ACCIDDA-Chromantis,
#   ACCIDDA-insightcast, CEPH-Rtrend_BDBV, KIMIA-renewal, MOBS-GLEAM_BDBV,
#   NAU-EpiPathsty, NTUCPH-LLM, OHTJHU-BM, UQPSU-SEIHRD_CTMC, pedro-zonemix,
#   seabbs-foundation, seabbs-renewal, seabbs-rwnowcast.  BDBVHub-baseline and
#   KIMIA-KFDA submitted in the 2026-12-19 round but NOT in this one, so the
#   count falls 15 -> 13 and that is a thinning, not a disagreement.
#   Target-data vintage `as_of 2026-12-27`.
HUB_POOLED = {"2026-12-26": 458.0, "2027-01-02": 457.0,
              "2027-01-09": 455.5, "2027-01-16": 456.0}
HUB_POOLED_90 = {"2026-12-26": (301.6, 646.1), "2027-01-02": (271.9, 673.1),
                 "2027-01-09": (246.9, 710.0), "2027-01-16": (232.9, 767.1)}
#   *** THE HUB IS FLAT AT ~456 BY ONSET ACROSS ALL FOUR OF ITS WEEKS, for a
#   second consecutive round, and it revised the week ending 26 December DOWN
#   again, 472 -> 458.  THE CROWD HAS NOW CORRECTED ITSELF DOWNWARD IN THREE
#   CONSECUTIVE ROUNDS and its scored error fell 16.3 % -> 12.5 % -> 2.5 %.
#   *** AND THIS ROUND IT REACHES +3 BUT STILL NOT +4.  Its furthest target
#   week is 16 January, this run's +3.  NO MODEL SUBMITS A TARGET END DATE OF
#   23 JANUARY, so the +4 path remains this file's own extrapolation.
#   (The previous run had to extrapolate from +2.)
#
# THE ONSET-TO-REPORT ADJUSTMENT, RE-MEASURED ON THE as_of 2026-12-27 VINTAGE
# AND ON A LONGER WINDOW, WHICH IS A DELIBERATE CHANGE.
# The hub's target is confirmed cases by SYMPTOM-ONSET week from a line list
# with imputed onsets; this run forecasts cases by REPORT date from the
# cumulative chain.  The previous three runs used the THREE most mature onset
# weeks and the ratio moved 0.9846 -> 1.0266 -> 1.0348 across vintages, i.e.
# it was still drifting because three weeks is too few and those weeks were
# still filling in.  THIS RUN USES THE EIGHT MOST MATURE WEEKS (all at lag
# >= 36 days at this vintage), which is stable:
HUB_MATURE_WEEKS = ["2026-10-03", "2026-10-10", "2026-10-17", "2026-10-24",
                    "2026-10-31", "2026-11-07", "2026-11-14", "2026-11-21"]
HUB_MATURE_ONSET = [(514, 477), (485, 434), (446, 477), (544, 509),
                    (501, 503), (481, 453), (509, 456), (529, 445)]
HUB_ONSET_TO_REPORT = (sum(a for a, _ in HUB_MATURE_ONSET)
                       / float(sum(b for _, b in HUB_MATURE_ONSET)))   # 1.0679
#   4,009 onset-week cases against 3,754 report-week cases = 1.0679.  The ratio
#   EXCEEDS ONE BECAUSE THE EPIDEMIC IS DECLINING: a case with onset in week W
#   is reported in week W or later, so in a falling epidemic the report-week
#   count sits below the onset-week count.  The three-week definition on this
#   same vintage would give 1.0416 and the four-week 1.0878, so 1.0679 is
#   inside the range its own neighbours bracket, which is the point of using a
#   longer window.
#   THE CONSEQUENCE IS DISCLOSED: the hub candidate is 457.0/1.0679 = 427.9,
#   where the three-week definition would have given 438.8.  USING THE LONGER
#   WINDOW MOVES THE HUB CANDIDATE TOWARD THIS RUN'S CENTRAL PATH BY ABOUT
#   11 CASES, and that is a 2.5 % effect on one candidate carrying 13 % weight,
#   i.e. about 0.3 % on the published median.
HUB_RAW = HUB_POOLED["2027-01-02"]
CAND_HUB = HUB_RAW / HUB_ONSET_TO_REPORT                               # 427.9
HUB_ONSET_LATEST = {        # as_of 2026-12-27, DRC national, by onset week
    "2026-10-24": 544, "2026-10-31": 501, "2026-11-07": 481,
    "2026-11-14": 509, "2026-11-21": 529, "2026-11-28": 469,
    "2026-12-05": 500, "2026-12-12": 422, "2026-12-19": 382,
    "2026-12-26": 130,
}
#
# *** THE REVISION TRIANGLE, NOW THIRTEEN VINTAGES, AND MIX-ADJUSTED.
# `target-data/time-series.csv` is SELF-VERSIONING and carries THIRTEEN dated
# `as_of` vintages (2026-08-18, 10-09, 10-17, 10-24, 11-01, 11-08, 11-15,
# 11-22, 11-29, 12-06, 12-13, 12-20, 12-27), each a full restatement by onset
# week.  Vintages fall on Sundays and onset weeks end on Saturdays, so the lag
# as_of - week_end takes the values 1, 8, 15, 22, 29, 36 days - EXACTLY the
# wk+0..wk+4 grid deliverable 5 publishes.
# THE NATIONAL TRIANGLE, read from the file (rows = onset week end, columns =
# vintage; the last eight vintages shown):
#   week end     11-08  11-15  11-22  11-29  12-06  12-13  12-20  12-27
#   2026-10-24     482    496    528    539    540    542    542    544
#   2026-10-31     349    411    468    484    488    496    496    501
#   2026-11-07      68    279    418    445    458    466    478    481
#   2026-11-14       .     90    361    467    482    495    502    509
#   2026-11-21       .      .    127    407    485    504    515    529
#   2026-11-28       .      .      .    149    362    440    460    469
#   2026-12-05       .      .      .      .    117    389    461    500
#   2026-12-12       .      .      .      .      .    108    317    422
#   2026-12-19       .      .      .      .      .      .    108    382
#   2026-12-26       .      .      .      .      .      .      .    130
# VOLUME-WEIGHTED CHAIN-LADDER DEVELOPMENT FACTORS (first seven), recomputed
# on the new vintage:
HUB_CHAIN_LADDER = [3.1036, 1.2605, 1.0565, 1.0291, 1.0139, 1.0092, 1.0034]
#   +1d->+8d, ->+15d, ->+22d, ->+29d, ->+36d, ->+43d, ->+50d.  Their product is
#   4.3671, so a cohort is 1/4.3671 = 22.90 % complete one day after its week
#   ends, against 23.65 % last vintage.  THE PIPELINE GOT SLIGHTLY SLOWER.
HUB_CL_NATIONAL = [0.2290, 0.7107, 0.8958, 0.9464, 0.9740]
HUB_CL_ITURI = [0.3116, 0.7617, 0.9169, 0.9618, 0.9892]
HUB_CL_NORDKIVU = [0.1626, 0.6504, 0.8650, 0.9203, 0.9526]
#   *** THE PROVINCE GAP IS NOW ENORMOUS AND IT IS THE REASON THE MIX
#   *** ADJUSTMENT MATTERS MORE THAN LAST RUN.  At one day after the week ends
#   ITURI IS 31.2 % COMPLETE AND NORD-KIVU ONLY 16.3 %; at fifteen days 91.7 %
#   against 86.5 %; and NORD-KIVU IS STILL ONLY 95.3 % COMPLETE AT TWENTY-NINE
#   DAYS against Ituri's 98.9 %.  Concretely, the onset week ending
#   19 December went 57 -> 276 in Nord-Kivu between the 12-20 and 12-27
#   vintages (x4.8) against 51 -> 101 in Ituri (x2.0).
#   The province gap is NOT a longer clinical delay - both provinces' line-list
#   onset-to-report medians are 5 days - it is pipeline lag reaching the hub.
HUB_COHORT_OBSERVED = 130      # cases with onset 20-26 Dec reported by 27 Dec
HUB_COHORT_ITURI, HUB_COHORT_NK = 37, 91
HUB_NK_SHARE_COHORT = HUB_COHORT_NK / float(HUB_COHORT_OBSERVED)   # 0.700
#   *** AND THAT 0.700 IS CORROBORATED INDEPENDENTLY BY INSP: Nord-Kivu took
#   286 of the 411 incident cases in the anchor week = 0.696.  TWO SEPARATE
#   DATA SYSTEMS AGREE ON THE CURRENT MIX TO FOUR THOUSANDTHS, which is what
#   makes the mix adjustment in section 7 safe to apply.
#
# THE HUB'S R_t SUBMISSIONS, 2026-12-26 round, location CD, target end date
# 2026-12-26 - FIVE of the thirteen teams submit this target:
HUB_RT = {"ACCIDDA-insightcast": (1.0023, 0.511),
          "CEPH-Rtrend_BDBV": (0.9210, 0.277),
          "KIMIA-renewal": (1.0002, 0.502),
          "MOBS-GLEAM_BDBV": (1.0600, 0.746),
          "seabbs-renewal": (1.0308, 0.583)}
HUB_RT_MEDIAN = 1.0023
HUB_RT_P_MEDIAN = 0.511
#   MEDIAN R_t 1.0023 WITH A MEDIAN P(R_t>1) OF 0.511, against 1.0020 and
#   0.5172 in the previous round.  THE HUB CROWD IS EXACTLY FLAT, FOR A SECOND
#   CONSECUTIVE WEEK, AND IT IS SITTING EXACTLY ON ONE.
#   `P(R_t>1)` is not a hub target; it is derived here by linear interpolation
#   of each team's submitted 23-level quantile function at R = 1, then the
#   median across the five teams.  That derivation is disclosed, not hidden.
HUB_CROWD_NOWCAST = 450.0      # median of the 13 teams' medians, w/e 26 Dec
HUB_CROWD_NOWCAST_POOLED = 458.0
#   The crowd's nowcast of the ANCHOR onset week is 450 (median of medians) or
#   458 (pooled), against 130 reported at the 12-27 vintage - an already-
#   reported fraction of 0.289 or 0.284.  Section 7 shows that this disagrees
#   with the chain ladder by about four points, where last run the two agreed
#   to a quarter of a point, and prices the disagreement rather than hiding it.

# ---------------------------------------------------------------------------
# 2c. THE PUBLISHED MECHANISTIC MODEL.
# *** epiforecasts HAS REBUILT AGAIN, ITS R_T HAS FALLEN FURTHER BELOW ONE,
# *** AND ITS FORECAST HAS COME DOWN BY A SIXTH.  Release `results-3635`,
#   commit 320360c100275976afa078f670eeb6d8b3d03769 "data: advance to SitRep
#   218 (18 December)" of 2026-12-21 16:25:11 +0000, docs built 22 December,
#   DATA CUT 18 DECEMBER 2026 (`observations.toml`: as_of_date = 2026-12-18).
#   Eleven days stale at this cutoff, against seven last run.
#     R_T          90 % CrI 0.64-1.33, 60 % 0.77-1.12, 30 % 0.85-1.01
#     R_T median   0.9202 from the 200 thinned `posterior_draws.csv`;
#                  0.9427 from the 400 joint-stream draws in `stream_draws.csv`
#     P(R_t > 1)   0.345 (posterior_draws) / 0.3975 (stream_draws)
#     *** NEITHER THE POINT ESTIMATE NOR P(R>1) IS PUBLISHED AS A NUMBER on
#     the project's pages; both are DERIVED here from the released draws, and
#     the two files are different thinnings of one chain, so the honest
#     statement is R_T about 0.92-0.94 with P(R_t>1) about 0.35-0.40 and a
#     Monte-Carlo error of +-0.03-0.04 on P.
#     growth rate   median -0.0062/day (90 % -0.0277 to +0.0224), i.e. about
#                   -4.3 %/week with a 90 % range of -17.6 % to +16.9 %/week
#     structural CFR median 0.5195 (90 % 0.40-0.62; 30 % 0.49-0.54)
#     delay-corrected confirmed CFR 48.3 % (90 % 45.3-51.2 %)
#     cumulative infections 90 % 19,996-39,907, median 27,950, against 13,566
#       laboratory-confirmed at the cut: "about 1.5-2.9 times"
#   THE TRAJECTORY ACROSS ITS OWN RELEASES, all recomputed from each release's
#   draws on one consistent definition, so they are comparable to each other
#   (and NOT exactly to the figures previous runs of this file recorded, which
#   came from a different thinning - that discrepancy is disclosed, not hidden):
#     results-3605  R_T 1.0884  P 0.670
#     results-3614  R_T 1.0649  P 0.640
#     results-3622  R_T 1.0454  P 0.625
#     results-3628  R_T 0.9705  P 0.415    <- the build the previous run used
#     results-3635  R_T 0.9202  P 0.345    <- THIS RUN
#   SIX CONSECUTIVE FALLS.  P(R_t>1) HAS HALVED IN FOUR BUILDS.
PUBLISHED_MODEL_RT = 0.9202
PUBLISHED_MODEL_RT_STREAM = 0.9427
PUBLISHED_MODEL_P_RT_GT1 = 0.345
PUBLISHED_MODEL_P_RT_GT1_STREAM = 0.3975
PUBLISHED_GI_MEAN = 14.475      # 90 % midpoint 12.87-16.08 d, unchanged build to build
PUBLISHED_MODEL_GROWTH_PER_DAY = -0.0062
PUBLISHED_MODEL_GROWTH_PER_WEEK = 7.0 * PUBLISHED_MODEL_GROWTH_PER_DAY  # -0.0434
PUBLISHED_MODEL_CFR = 0.5195
PUBLISHED_MODEL_CFR_90 = (0.40, 0.62)
PUBLISHED_MODEL_INFECTIONS = (19996.0, 27950.0, 39907.0)
PUBLISHED_MODEL_TAG = "results-3635, data cut 2026-12-18, built 2026-12-22"
#   ITS FORWARD PATH, from `results-3635/forecast.csv` (400 draws, made
#   18 December).  The published values are CUMULATIVE over the horizon; the
#   weekly increments below are obtained by differencing consecutive horizons:
#     7 d to 25 Dec   473 cases (90 % 346-628)   245 deaths (90 % 190-305)
#    14 d to  1 Jan   933 cumulative  ->  week 2 = 460 cases, 232 deaths
#    21 d to  8 Jan  1422 cumulative  ->  week 3 = 489 cases, 226 deaths
#    28 d to 15 Jan  1891 cumulative  ->  week 4 = 469 cases, 229 deaths
#   *** ITS GRID IS FRIDAY-ANCHORED AGAIN (cut 18 December, a Friday), so its
#   week boundaries sit one day before this run's.  Its "14 d to 1 January"
#   block is the closest match to this run's +1 week ending 2 January and is
#   used as the candidate; the one-day offset is a sub-1 % effect at these
#   growth rates and is not corrected, which is stated rather than implied.
PUBLISHED_MODEL_PATH_CASES = {"2026-12-25": 473.0, "2027-01-01": 460.0,
                              "2027-01-08": 489.0, "2027-01-15": 469.0}
PUBLISHED_MODEL_PATH_DEATHS = {"2026-12-25": 245.0, "2027-01-01": 232.0,
                               "2027-01-08": 226.0, "2027-01-15": 229.0}
CAND_PUBLISHED_MODEL = PUBLISHED_MODEL_PATH_CASES["2027-01-01"]          # 460.0
CAND_PUBLISHED_MODEL_DEATHS = PUBLISHED_MODEL_PATH_DEATHS["2027-01-01"]  # 232.0
#   *** THIS IS A COLLAPSE IN ITS OWN LEVEL: the previous build put this run's
#   +1 week at 580 and this one puts it at 460, a fall of 21 % from one build
#   to the next with only six days of extra data.  A SOURCE THAT MOVES THAT FAR
#   IS EITHER CORRECTING A REAL ERROR OR IS UNSTABLE, and this file cannot tell
#   which, so the weight stays small (0.05) even though the new value is far
#   more plausible than the old one.
#   ITS FIRST HORIZON IS DIRECTLY SCOREABLE ON THE FRIDAY GRID: 473 against an
#   observed 14,001 - 13,566 = 435, i.e. 8.7 % high.  That is its best one-week
#   call in this record and a third of its previous error.
#   *** ITS PROVINCE SPLIT, at the 18 December cut:
#     Nord-Kivu R 90 % 0.65-1.48, P(R>1) = 0.49, 276 confirmed in the latest
#       week, 30-41 % of infections, RELATIVE ASCERTAINMENT 90 % 0.64-1.04
#     Ituri     R 90 % 0.52-1.13, P(R>1) = 0.14, 122 confirmed, 54-65 % of
#       infections, relative ascertainment 0.78-1.16
#     Haut-Uele P 0.09 | Tshopo P 0.03 | Nord-Ubangi P 0.30 | Bas-Uele P 0.06
#     Sud-Ubangi P 0.12 | Sud-Kivu P 0.18
#   AND ITS OWN SUMMARY SENTENCE IS THE ONE WORTH QUOTING: "0 of 8 provinces
#   are more likely than not to be growing."  LAST RUN NORD-KIVU WAS ITS ONE
#   ABOVE-ONE PROVINCE AT P = 0.593; IT IS NOW AT P = 0.49, i.e. the model no
#   longer says any province is growing.  THIS IS THE LARGEST SINGLE CHANGE IN
#   EXTERNAL EVIDENCE THIS RUN HAS, and G_LONG moves because of it.
PUBLISHED_PROV_P_GROWING = {"Nord-Kivu": 0.49, "Ituri": 0.14,
                            "Haut-Uele": 0.09, "Tshopo": 0.03,
                            "Nord-Ubangi": 0.30, "Bas-Uele": 0.06,
                            "Sud-Ubangi": 0.12, "Sud-Kivu": 0.18}
PUBLISHED_PROV_1WK = {"Nord-Kivu": 276, "Ituri": 122}
#   ITS HEALTH-ZONE TABLE AGREES WITH INSP'S ON WHERE THE EPIDEMIC IS AND
#   DISAGREES ON WHETHER IT IS GROWING: Beni 243 cases in two weeks at
#   P(R>1) = 0.30, Mutwanga 69 at 0.42, Katwa 56 at 0.54, Oicha 51 at 0.42,
#   Kalunguta 30 at 0.53.  THE FOUR ZONES IT PUTS NEAR OR ABOVE A COIN TOSS -
#   Katwa, Kalunguta, Mutwanga, Oicha - ARE ALL CORRIDOR ZONES, and deliverable
#   3 uses exactly that.
PUBLISHED_ZONE_P_GROWING = {"Beni": 0.30, "Mutwanga": 0.42, "Katwa": 0.54,
                            "Oicha": 0.42, "Kalunguta": 0.53, "Bunia": 0.13,
                            "Mandima": 0.18, "Rwampara": 0.15, "Nizi": 0.21,
                            "Mangala": 0.34}
#   ITS PROVINCE RELATIVE ASCERTAINMENT, which deliverable 4 uses: NORD-KIVU
#   90 % 0.64-1.04 against ITURI 0.78-1.16, i.e. Nord-Kivu still detects worse,
#   AND NORD-KIVU'S SHARE OF THE EPIDEMIC WENT 67.2 % -> 69.6 % (incident) THIS
#   WEEK.  The composition effect on national ascertainment continues.
PUBLISHED_PROV_REL_ASCERT_90 = {"Ituri": (0.78, 1.16), "Nord-Kivu": (0.64, 1.04)}
#   ITS SURVEILLANCE PARAMETERS, which section 6 uses:
#     p_drc_national (case reporting fraction)  90 % 0.387-0.812, 30 % 0.525-0.636,
#       MEDIAN 0.588 (was 0.5647 at results-3628) - IT MOVED UP AGAIN
#     median modelled ascertainment (onset curve) 90 % 0.270-0.542,
#       30 % 0.364-0.431
#     death_confirmation 90 % 0.251-0.651, 30 % 0.364-0.460 (was 0.265-0.680 /
#       0.380-0.474) - IT MOVED DOWN
#     death_ascertainment 90 % 0.795-0.950 - STILL PRIOR-DOMINATED, and this
#       file does not use it as evidence (the correction made last run stands)
#     share of eventual reports arriving within 7 days of the median onset
#       date: 90 % 0.518-0.583, 30 % 0.544-0.560 - used in section 7
PUBLISHED_P_DRC_NATIONAL = (0.387, 0.525, 0.588, 0.636, 0.812)
PUBLISHED_ONSET_ASCERT = (0.270, 0.364, 0.431, 0.542)
PUBLISHED_DEATH_CONFIRMATION = (0.251, 0.364, 0.460, 0.651)
PUBLISHED_F7 = 0.552            # 30 % midpoint of 0.544-0.560
#
# *** THE TWO R_t CONSENSUSES HAVE DIVERGED AGAIN, HAVING AGREED LAST RUN, AND
# *** THE DIVERGENCE IS THE CENTRAL UNRESOLVED QUESTION OF THIS RUN.
#   epiforecasts  R_T 0.92-0.94, P(R_t>1) 0.35-0.40, growth -4.3 %/week
#   hub crowd     R_t median 1.0023, median P(R_t>1) 0.511, i.e. +0.0 %/week
#   this file's own seventeen-week log-linear slope: -0.96 %/week reported,
#     -1.11 %/week incident
# LAST RUN THE THREE READ -0.42 %, +0.10 % AND -1.01 % - a span of 1.1 points.
# THEY NOW READ -4.3 %, +0.0 % AND -1.0 % - A SPAN OF 4.3 POINTS.  The hub is
# thirteen teams with a data cut of 26 December; epiforecasts is one model with
# a data cut of 18 December.  G_LONG moves ONE TICK toward epiforecasts rather
# than four, and section 3 says why.

# ---------------------------------------------------------------------------
# 2e. OTHER PUBLISHED EVIDENCE, used as cross-checks and not as candidates.
# *** THE ANCHOR IS CORROBORATED EXACTLY BY FOUR INDEPENDENT ORGANISATIONS,
# *** EACH OF WHICH IS A LAGGED MIRROR OF A DIFFERENT DAY OF THIS CHAIN:
#     OCHA weekly overview wk 51, created 23 December: 13,709 / 6,879 at
#       20 December = N-0220 EXACTLY.
#     ECDC event page, 23 December, data to 21 December: 13,759 / 6,917 =
#       N-0221 EXACTLY; EU/EEA risk very low; "it is likely that the outbreak
#       in DRC is larger than currently reported"; "DRC data remain under
#       continuous review and harmonisation".  ECDC HAS ANNOUNCED A HOLIDAY
#       PAUSE - next update 7 January 2027 - the ONLY explicit reporting pause
#       any source announced.
#       https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-23
#     Africa CDC BVD situation update, 24 December, data to 22 December:
#       13,828 / 6,955 = N-0222 EXACTLY, with a five-country total of
#       13,859 / 6,959.
#     US CDC situation summary, UPDATED 28 DECEMBER, counts as of 25 December:
#       DRC 14,001 / 7,066 = N-0225 EXACTLY, five-country total 14,032 cases.
#       *** ITS DEATH HEADLINE IS WRONG AND IS NOT USED: the page prints 7,040
#       total confirmed deaths while its own country rows sum to 7,070
#       (7,066 + Kenya 2 + Uganda 2).  Africa CDC's figure for the same data
#       date is 7,070.  The 7,040 is read as a typographical error.
#       https://www.cdc.gov/ebola/situation-summary/index.html
#     THE NON-DRC BLOCK IS FROZEN AT 31 CASES / 4 DEATHS in every one of them,
#     for a FOURTH consecutive week.
#   * WHO AFRO External Situation Report 31, DATA TO 13 DECEMBER, POSTED
#     24 DECEMBER - an eleven-day lag, against ten days for SitRep 30.  Week 50
#     437 confirmed cases / 250 confirmed deaths against week 49's 474 / 302,
#     i.e. -7.8 % and -17.2 % on WHO's Monday-Sunday weeks, which are NOT this
#     file's grid.  Weeks 48-50 against 45-47: CASES +2.7 %, DEATHS +13.3 %,
#     and "the increase was driven entirely by Nord-Kivu", which reported more
#     cases than Ituri FOR THE FOURTH CONSECUTIVE WEEK (272 against 153) and
#     61.5 % of the deaths.  THE SENTENCE THIS RUN WEIGHS MOST: the seven-day
#     moving average was "62 cases/day on 13 December against 68 on 6 December"
#     with "NO SUSTAINED DOWNWARD TREND OBSERVED OVER THE PRECEDING TEN WEEKS".
#     Intensifying: Beni, Katwa, Musienene, Mabalako, Rwampara, Lolwa.
#     Declining: Bunia, Haut-Uele, Mandima, Mangala, Mambasa, Tshopo.
#     41 health zones with active transmission; 19 past 42 days, 5 more at
#     22-42; community deaths 60 % (150/250), down from 64 %; 454 frontline-
#     worker cases and 73 deaths; bed occupancy 61.5 % of 1,792; 32
#     laboratories; 90 treatment/isolation facilities.  ALERTS WEEK 50: 33,826
#     (4,832/day, -4.5 %), 10.5 % validated as suspect, AND 59.7 % ISOLATED AND
#     TRANSFERRED WITHIN 24 HOURS, UP FROM 48.6 % IN WEEK 49 - the largest
#     single-week gain in that indicator in this record.  It also records that
#     "the national data-management pillar BEGAN HARMONIZING AND RECONCILING
#     DATA WITH ITURI AND TSHOPO PROVINCES" - a process started, with NO
#     figures and NO output date, which section 3 prices as a forward hazard.
#     https://reliefweb.int/attachments/fe3ccb64-572a-5264-ba78-2a69e05c1c6e/Wk_Ext_SitRep_3113122026.pdf
#   * OCHA weekly overview, week 51, created 23 December: WEEK 51 (14-20 Dec)
#     431 new confirmed cases and 244 deaths on OCHA's own week definition,
#     with a S.35-S.51 series of 516, 504, 654, 383, 475, 462, 487, 472, 458,
#     442, 454, 508, 487, 480, 474, 438, 431 - A SLOW, NOISY DECLINE FROM THE
#     ~500/WEEK PLATEAU WITH NO BREAK IN TREND.  AND IT CARRIES THE WARNING
#     THIS RUN IS BUILT AROUND, verbatim: "Les variations observees integrent
#     des HARMONISATIONS RETROSPECTIVES.  Les donnees ont egalement ete
#     revisees, entrainant une legere hausse des cumuls.  Ces ecarts ne
#     refletent donc pas uniquement une augmentation recente de la
#     transmission."  OCHA is saying, in its own words, exactly what section 1
#     measured.
#   * *** THREE WEEKLY CROSS-CHECKS ARE STALE OR GONE AT THIS CUTOFF AND THAT
#     IS ITSELF A FINDING.  WHO AFRO SitRep 32 (data to 20 December) does not
#     exist; no WHO Disease Outbreak News on Ebola has appeared since DON636 of
#     18 December (DON637 is yellow fever, DON638 is MERS); the Africa CDC
#     Epidemic Intelligence Weekly posted on 24 December carries 13 December
#     data and is a scanned image with no text layer; IOM's Multi-Country BVD
#     SitRep stops at number 31 (7-13 December); and the INSP CNC weekly deck
#     is twenty-two days stale.  ECDC has formally paused until 7 January.
#     EVERY INDEPENDENT WEEKLY SERIES THIS FILE USES IS NOW BEHIND THE DAILY
#     SITREP CHAIN, which is why the chain is the anchor and everything else is
#     corroboration.
#   * IRC, 16 December: approximately 45 % OF SURVEYED HOUSEHOLDS DELAY OR
#     AVOID CARE OUT OF FEAR, and Beni is described as the new epicentre.  This
#     is the only care-seeking survey figure that exists for this outbreak and
#     deliverable 4 uses it.
#   * MSF, 21 December: the response plan is 56.3 % FUNDED against a US$2.13bn
#     estimate; "in North Kivu, despite the funding, WHO has very little
#     presence on the ground, and many community health workers are absent";
#     "our centres in Butembo are not full ... we have the capacity to admit
#     patients"; nearly two thirds of reported deaths in the Butembo area occur
#     in communities rather than treatment centres.
#   * WHO's Continental Preparedness and Response Plan contribution, published
#     18 December, figures as at 9 December (13,037 / 6,495 - this chain
#     again): approximately 33 % of cases found as community deaths; a US$180
#     million ask.  ITS COUNTRY-OFFICE ALLOCATIONS ARE WHO'S OWN REVEALED
#     PRIORITY RANKING AND DELIVERABLE 3 USES THEM: DRC 98.0, CAR 5.2, SOUTH
#     SUDAN 5.2, Kenya 5.0, Nigeria 5.0, UGANDA 5.0, REPUBLIC OF THE CONGO 3.6,
#     "all other preparedness countries" 17.0 (US$ millions).  RWANDA, BURUNDI,
#     TANZANIA, ZAMBIA AND ANGOLA ARE NOT NAMED AT ALL.
WHO_CPRP_ALLOCATION = {"Central African Republic": 5.2, "South Sudan": 5.2,
                       "Uganda": 5.0, "Republic of the Congo": 3.6}
#
# *** US CDC'S OWN ASCERTAINMENT WORK IS NEW EVIDENCE IN THIS RUN AND IT IS
# *** THE FIRST INDEPENDENT NUMBER THAT BRACKETS THIS FILE'S CASE REPORTING
# *** RATE FROM BELOW.  The CDC Center for Forecasting and Outbreak Analytics
# technical brief, updated 24 November 2026, fits 2,500 simulated outbreaks to
# 1 June - 6 September 2026 with detection constrained to 20-60 %, and reports
# that 76 % OF ACCEPTED TRAJECTORIES HAD OVERALL DETECTION OF 20-40 %.  Its
# cumulative symptomatic-case estimates at 6 September by detection band are
# 32,200 (20-30 %), 22,100 (30-40 %), 16,900 (40-50 %) and 13,600 (50-60 %).
# Africa CDC separately told the press on 20 August that "an estimated 30-40 %
# of cases are detected".  THIS FILE PUBLISHES 0.385, i.e. AT THE TOP OF THE
# BAND CDC CALLS MOST LIKELY AND INSIDE AFRICA CDC'S RANGE.
#   https://www.cdc.gov/cfa-modeling-and-forecasting/technical-briefs/ebola-trajectory-drc2026.html
CDC_CFA_DETECTION_BAND = (0.20, 0.40)
CDC_CFA_P_IN_BAND = 0.76
AFRICA_CDC_DETECTION = (0.30, 0.40)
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
#       48.0-49.8) and its plateau band of 440-510 cases/week CONTAINS THE
#       OBSERVED REPORTED WEEK (445) BUT NOT THE INCIDENT ONE (411) - the same
#       basis problem that runs through this whole file.  Its forecast of 1.4
#       newly affected health zones within four weeks (95 % CI 0.4-3.0) is
#       SCOREABLE AND HAS NOW MISSED FOR FIVE CONSECUTIVE WEEKS: zero new zones.
#   * COUNTERMEASURES still cannot bite inside four weeks, AND THIS WEEK TWO
#     OF THEM WENT BACKWARDS.  No licensed BDBV vaccine or therapeutic exists.
#     The off-label Ervebo compassionate-use campaign - which is Zaire-specific
#     and is given to frontline workers rather than as a BDBV control measure -
#     HAS STOPPED IN HAUT-UELE FOR BUDGET REASONS AND CLOSED IN ITURI ON
#     24 DECEMBER, with 728 doses left in Nord-Kivu.  The actual BDBV candidate
#     trials moved the other way: the Bundibugyo-strain vaccine trial launched
#     at BENI on 20 December with the national Health Minister and the WHO
#     Director-General present, a fifth Ituri TUMAINI site opened at Rwampara
#     the same day, ChAdOx1-BDBV-GP entered on 30 November and mRNA-1469 is
#     due; PARTNERS has enrolled >1,100 confirmed cases across seven sites.
#     WHO expects PRELIMINARY VACCINE EFFICACY DATA IN EARLY 2027 - i.e. after
#     this run's +4.  None of this is a case-count lever inside four weeks, and
#     PARTNERS is a case-fatality lever already inside the observed
#     death-to-case ratio.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# *** THE CENTRAL CONSTRUCTION OF THIS RUN, STATED ONCE AND THEN IMPLEMENTED.
# The anchor week is 445 reported cases, of which 34 are a restatement of
# historical cases in two Nord-Kivu zones.  The level the NEXT week will be
# drawn from is therefore NOT 445.  But the scored series is the reported one,
# and restatements will keep happening, so the forecast is not 411 either.
# THE RUN THEREFORE:
#   (1) builds the nine candidates on the INCIDENCE series (anchor week 411),
#   (2) shades them for the surveillance environment,
#   (3) adds back a PRICED EXPECTED RESTATEMENT for the forecast weeks,
#   (4) converts back to the reported basis with a CONSTANT, NON-COMPOUNDING
#       multiplier, so the one-off does not propagate into +2, +3 and +4.
# Steps (3) and (4) ride on the model's existing per-horizon reported-count
# multiplier (`HOLIDAY_SHADE`), which multiplies the REPORTED count and never
# the latent level - which is exactly the right place for a basis correction
# and a backlog, and exactly where last run put `STRIKE_CATCHUP`.
BASIS_SHADE = WK_CASES_INCIDENT / float(WK_CASES)          # 0.9236
#   The one-off conversion from the reported anchor to the incident anchor.
#   It is applied at ALL FOUR horizons so that it cancels out of the
#   week-on-week growth and changes only the level, never the trajectory.

# ------------------------------- the +1 central path, as a weighted log-blend
# NINE candidates for the week ending Sat 2 January, blended in logs, ALL
# COMPUTED ON `INCIDENT_HISTORY`.  The weights are the judgment; the candidate
# values are arithmetic on the observed series or quotations from a named
# external source.
INC_CASES = [w[1] for w in INCIDENT_HISTORY]
INC_DEATHS = [w[2] for w in INCIDENT_HISTORY]
PREV_WK_CASES_INCIDENT = 426        # w/e 19 Dec, 427 less the Wapinda case
PREV_WK_DEATHS_INCIDENT = 244       # w/e 19 Dec, 245 less the Wapinda death
CAND_FLAT = float(WK_CASES_INCIDENT)                                   # 411.0
CAND_CONTINUATION = (WK_CASES_INCIDENT
                     * (WK_CASES_INCIDENT / float(PREV_WK_CASES_INCIDENT)))  # 396.5
CAND_LEVEL_REVERSION_4 = sum(INC_CASES[-4:]) / 4.0                     # 432.50
CAND_LEVEL_REVERSION_3 = sum(INC_CASES[-3:]) / 3.0                     # 430.00
CAND_TREND_4WK = _fit_next(INC_CASES[-4:])     # 404.9
CAND_TREND_6WK = _fit_next(INC_CASES[-6:])     # 409.3
CAND_TREND_8WK = _fit_next(INC_CASES[-8:])     # 421.8

CAND_WEIGHTS = {"flat": 0.20, "continuation": 0.04,
                "level4": 0.15, "level3": 0.11,
                "trend4": 0.07, "trend6": 0.12, "trend8": 0.13,
                "published": 0.05, "hub": 0.13}
#   FOUR WEIGHTS MOVE, EACH BY ONE POINT, AND THE REASON IS THE DOUBLE-RANKED
#   SCORE TABLE IN SECTION 2.  When the nine candidates rank almost exactly
#   oppositely on the two bases, the evidence does not support large moves in
#   either direction, and the honest response is to nudge the candidates that
#   won on the basis this run has decided to BUILD ON (incidence) while leaving
#   the ones that won on the basis it SCORES AGAINST (reported) alone.
#   TREND4 0.06 -> 0.07.  BEST OF THE NINE ON THE INCIDENCE BASIS (+0.9 %).
#     Its value also stops being an artefact this week: last run it was reading
#     a strike-suppressed point as a trend and was trimmed for exactly that;
#     the strike week has now rolled to the middle of its window.
#   CONTINUATION 0.03 -> 0.04.  SECOND BEST ON THE INCIDENCE BASIS (+1.9 %)
#     after being seventh of nine on the reported basis last run.  It is still
#     the lowest-weighted candidate because a two-point extrapolation is the
#     most fragile construction in the set.
#   FLAT 0.21 -> 0.20 AND LEVEL4 0.16 -> 0.15.  Both were in the top half on
#     the REPORTED basis and the bottom half on the INCIDENCE basis.  They are
#     trimmed by a point each because the level they revert to is a reported
#     level that this run has decided contains a one-off.
#   LEVEL3 0.11, TREND6 0.12, TREND8 0.13, HUB 0.13 ALL HELD.  level3 was the
#     best candidate of the nine on the reported basis (+1.2 %) and sixth on
#     the incidence basis; trend6 and trend8 were mid-table on both, which is
#     what a stable candidate looks like.  HUB IS HELD AND THE HOLD IS NOW
#     WELL EARNED: its scored error fell 16.3 % -> 12.5 % -> 2.5 % across three
#     rounds, it revised itself down in the right direction for a third
#     consecutive round, its grid is this run's grid exactly, and thirteen
#     teams are not one model.  It is not RAISED because the better score comes
#     partly from a conversion ratio this run itself changed.
#   PUBLISHED 0.05 HELD, AND IT IS THE ONLY CANDIDATE NOT RAISED OR TRIMMED FOR
#     SCORE.  epiforecasts was LAST OF THE NINE ON BOTH BASES for a fourth
#     consecutive week (-19.9 % reported, -26.0 % incident).  Against that: its
#     new build is a different object - R_T 0.92 against 0.99, forecast 460
#     against 580, and a first horizon that scored 8.7 % high on the Friday
#     grid rather than 25-32 % high.  A SOURCE THAT MOVES 21 % BETWEEN BUILDS
#     ON SIX DAYS OF DATA IS EITHER CORRECTING OR UNSTABLE AND THIS FILE CANNOT
#     TELL WHICH, so it is neither cut to zero nor raised.
assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL,
          "hub": CAND_HUB}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))
#   -> 420.9 on the incidence basis.  The nine run 396.5 to 460.0, a span of
#      16 %, which is the narrowest this file has published: last run they ran
#      403 to 556, a span of 38 %.  THE SOURCES HAVE CONVERGED, mostly because
#      epiforecasts came down 21 % and the hub came down 3 %.

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.962
#   DEEPENED FROM 0.968 - a drag of 3.8 % rather than 3.2 % - AND THE DEEPENING
#   IS ABOUT THE END OF THE WINDOW, NOT ITS AVERAGE.  The +1 week is Sunday
#   27 December to Saturday 2 January; the stoppage that defines it began on
#   Friday 25 December, so unlike last run the suppression is IN FRONT of the
#   forecast rather than behind it.
#   WHAT JUSTIFIES THE DEEPENING, all dated and all in sections 1c and 2b:
#     * THE BENI SURVEILLANCE POSTS AT MAVIVI, OICHA AND KATSANA ARE
#       PHYSICALLY ABANDONED, over six to seven months of arrears, as of
#       28 December.  That is a harder fact than "a strike is reported": the
#       posts are not staffed.
#     * NORD-KIVU'S CONTACT FOLLOW-UP FELL TWELVE POINTS IN ONE DAY, 77.4 % to
#       65.4 %, between the anchor and N-0227.
#     * MORE THAN 300 RESPONSE WORKERS ARE OUT IN NIZI, the fourth-largest
#       zone, and Bas-Uele's IPC supervisors and Tshopo's health workers are
#       out too.
#     * MUTWANGA'S FOLLOW-UP COLLAPSED TO 45.9 % AND ITS CASE COUNT FROZE FOR
#       THREE DAYS WHILE ITS DEATHS KEPT RISING.
#     * ERVEBO VACCINATION HAS STOPPED IN HAUT-UELE AND CLOSED IN ITURI; Ituri
#       lost drinking water at 21 points of control; PPE is in pre-rupture.
#     * EIGHT ITURI HEALTH ZONES HAVE RESPONSE ACTIVITIES SUSPENDED OR
#       RESTRICTED AND SEVEN AID ORGANISATIONS HAVE PULLED BACK SINCE
#       18 DECEMBER.
#   WHAT HOLDS IT BACK FROM 0.94 - and this is why the move is 0.6 points and
#   not 3:
#     * THE ALERT PIPELINE RAN AT 5,191 VERIFIED ALERTS A DAY THROUGH
#       CHRISTMAS, UP 2.6 %, and 82.0 % of validated suspects were investigated
#       on the anchor day against 79.6 % a week earlier.
#     * NATIONAL CONTACT FOLLOW-UP ROSE about three points like-for-like and
#       BENI'S OWN RATE ROSE 63.3 % -> 71.6 %.
#     * 24-HOUR ISOLATION OF INVESTIGATED SUSPECTS ROSE 48.6 % -> 59.7 %.
#     * NORD-KIVU'S POINT-OF-CONTROL COMPLETENESS RECOVERED 60.9 % -> 87.0 %
#       ACROSS THE WEEK and October-November arrears WERE paid.
#     * THE FIRST OBSERVED DAY OF THE +1 WEEK PRINTED 59 CASES, the highest
#       since 24 December, which is not what a collapsing net looks like.
#     * NO NEW HEALTH ZONE FOR A FIFTH WEEK.
#   REALISED-DRAG CHECK, which is how this parameter is kept honest: the
#   previous run's unshaded blend was 448.3 and the observed incident week was
#   411, so the REALISED drag on the incidence basis was 8.3 %.  Against the
#   REPORTED 445 it was -0.7 %, i.e. no drag at all.  THE TRUE VALUE IS
#   SOMEWHERE BETWEEN AND 3.8 % IS INSIDE IT, nearer the reported end because
#   part of the 8.3 % is the step down in level that the candidates have
#   already absorbed.

# *** THERE IS NO `STRIKE_CATCHUP` THIS RUN, AND ITS ABSENCE IS DELIBERATE.
# Last run introduced a one-off +3.0 % at +1 for confirmations deferred by a
# stoppage that had ENDED before the forecast week.  This run's stoppage BEGINS
# inside the forecast week.  There is nothing to catch up on; if anything the
# sign is the other way, and that is already in SHADE_SURVEILLANCE.  The
# catch-up from the 15-17 December stoppage has been observed and is INSIDE the
# anchor week's 411.

RESTATE_EVENT_P = 0.25
#   *** THE NEW PARAMETER OF THIS RUN, AND IT IS THE MIRROR IMAGE OF LAST RUN'S
#   *** `STRIKE_CATCHUP`: the probability that a restatement event comparable to
#   the Kayna/Alimbongo harmonisation lands in any given forecast week.
#   WHAT IT RESTS ON:
#     * TWO RESTATEMENTS IN TWO AUDITED WEEKS, of wildly different size: 1 case
#       (Wapinda, 13 December) and 34 cases (26 December).  Two observations
#       cannot identify a rate, so the parameter is set from the PIPELINE
#       rather than from the frequency.
#     * THE PIPELINE IS DOCUMENTED AND OPEN.  WHO AFRO SitRep 31 records that
#       "the national data-management pillar BEGAN harmonizing and reconciling
#       data with ITURI AND TSHOPO provinces" - started, no figures, no date.
#       INSP's own reports flag "ecarts de compteurs entre tableaux" and
#       "tableaux figes au 10/12 ou 19/12" on most days of the window, and
#       N-0226 records "la vulgarisation de la note circulaire sur les donnees
#       de la riposte" in Ituri.  OCHA states in its own caveat that cumulative
#       variations "integrent des harmonisations retrospectives".
#     * AND THERE IS A NAMED, BOUNDED TARGET SITTING THERE: THE 493 UNALLOCATED
#       ITURI DEATHS, frozen for fifty-one days.  Those are already inside the
#       national total, so reallocating them would NOT move the national chain
#       - but the Ituri/Tshopo reconciliation that would move them is the same
#       exercise that could move the chain.
#     * A ONE-IN-FOUR WEEKLY RATE MEANS ABOUT ONE SUCH EVENT PER MONTH, which
#       is slower than the observed two-in-two and faster than the one-in-
#       seventeen the series' earlier audits suggest.  IT IS A MIDDLE POSITION
#       AND IT IS NAMED AS A JUDGMENT.
RESTATE_EXPECTED_CASES = RESTATE_EVENT_P * RESTATE_CASES      # 8.5
RESTATE_EXPECTED_DEATHS = RESTATE_EVENT_P * RESTATE_DEATHS    # 4.5
#   The expectation is added to EVERY horizon, not only +1, because the hazard
#   is ongoing rather than a backlog that arrives once.  It is worth about
#   +2.1 % on cases and +1.8 % on deaths per week.
#   *** AND ITS LUMPINESS IS PRICED SEPARATELY, IN `HOLIDAY_SHADE_SD`.  A
#   Bernoulli(0.25) x 34 is not a smooth +8.5: three weeks in four it is zero
#   and one week in four it is +8 % on the week.  A log-normal multiplier
#   cannot reproduce that shape, but widening its spread does reproduce the
#   right amount of mass in the upper tail, and that is what is done.

SHADE_CONTROL_MEASURES = 1.000
#   Neutral, for the ninth consecutive run.  No licensed BDBV vaccine or
#   therapeutic exists, and this week the only licensed product in use anywhere
#   in the response - off-label Ervebo for frontline workers - STOPPED in
#   Haut-Uele for budget reasons and CLOSED in Ituri.  The BDBV candidate
#   trials launched at Beni on 20 December but WHO expects preliminary efficacy
#   data only in early 2027, after this run's +4.  Laboratory capacity is not
#   the binding constraint (32 laboratories, >5,300 tests/day, against the ~536
#   samples a day Nord-Kivu and Ituri actually handled), and MSF states its
#   Butembo treatment centres are not full.  Any structural effect inside four
#   weeks is carried by G_LONG, where it belongs.

PLUS1_LATENT = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES   # 404.9
MU_DRIFT = math.log(PLUS1_LATENT / float(WK_CASES_INCIDENT))          # -0.0149
#   *** MU_DRIFT IS MEASURED INCIDENCE-TO-INCIDENCE, which is the only way the
#   basis correction can be kept out of the drift.  -1.49 % a week is the
#   persistent part of the +1 step; the model's own mean-reversion then pulls
#   it toward G_LONG through PHI, and because MU_DRIFT and G_LONG are now close
#   (-0.0149 against -0.013) the whole path is nearly a constant mild decline,
#   which is the shape every trend window on both bases supports.
RESTATE_UPLIFT = 1.0 + RESTATE_EXPECTED_CASES / PLUS1_LATENT          # 1.0210
PLUS1_REPORTED = PLUS1_LATENT * RESTATE_UPLIFT                        # 413.4
#   -> THE +1 MEDIAN LANDS NEAR 412 REPORTED CASES: -7.4 % ON THE ANCHOR'S 445
#   AND +0.2 % ON THE INCIDENT 411.  THAT IS THE WHOLE JUDGMENT OF THE RUN IN
#   ONE NUMBER: the forecast says the reported series falls back, and it falls
#   back because the thing that lifted it was a one-off, not because the
#   epidemic is shrinking fast.
#   *** AND IT HAS A CHECK THAT NO PREVIOUS RUN OF THIS FILE HAS HAD.  412
#   cases over seven days is 58.8 A DAY.  THE FIRST DAY OF THE +1 WEEK IS
#   ALREADY OBSERVED AND IT PRINTED 59 (N-0227, Sunday 27 December).  One day
#   against a seven-day forecast is a coincidence, not evidence - the daily
#   lag-1 autocorrelation is -0.59 - but it is reported because it is the only
#   direct observation inside the forecast window that exists.
#   THE FOUR FORCES AT THE LATENT LEVEL, and this week they do NOT cancel:
#     DOWN: epiforecasts says R_T 0.92 with P(R_t>1) = 0.35 and "0 of 8
#           provinces are more likely than not to be growing"; every case trend
#           window on both bases is negative; the seventeen-week slope is
#           -0.96 %/wk; NO NEW HEALTH ZONE FOR A FIFTH WEEK; four provinces
#           past 42 days; Kenya closed on 23 December leaving DRC alone; the
#           Butembo-Lubero axis halved (60 -> 35).
#     UP:   the hub's thirteen models are flat at ~456 by onset for FOUR
#           consecutive weeks and their R_t median is exactly 1.00; WHO AFRO
#           says there is "no sustained downward trend over the preceding ten
#           weeks"; Beni took 30 % of the week on its own and Oicha accelerated
#           40 %; the corridor is flat in absolute terms while the nation
#           falls; and the holiday crowding documented in Bunia on 27 December
#           is an infection-side risk that would appear at +2 and +3.
#     THE NET IS MILDLY DOWN, which is where -1.49 % a week sits.

G_LONG = -0.013
#   ONE TICK MORE NEGATIVE, from -0.012, AFTER THREE RUNS HELD EXACTLY.
#   -1.3 %/week is a halving time of 53 weeks; over four weeks, compounded
#   through PHI, it moves the weekly count by about 1 %.
#   THE THREE INDEPENDENT DESCRIPTIONS OF THE UNDERLYING RATE HAVE DIVERGED
#   AGAIN, HAVING AGREED LAST RUN, AND THE MOVE IS SIZED BY THAT DIVERGENCE:
#     * THE SEVENTEEN-WEEK LOG-LINEAR SLOPE IS -0.96 %/wk on the reported
#       series and -1.11 %/wk on the incidence series.  Every one of the three
#       nested case windows is negative on both bases.
#     * epiforecasts' R_T IS 0.92-0.94 WITH P(R_t>1) = 0.35-0.40, and its own
#       published growth rate is -0.0062/day, i.e. -4.3 %/week.  ITS SUMMARY
#       SENTENCE IS "0 of 8 provinces are more likely than not to be growing",
#       where last run Nord-Kivu was above one at P = 0.593.
#     * THE HUB'S FIVE R_t SUBMISSIONS HAVE A MEDIAN OF 1.0023 AND A MEDIAN
#       P(R_t>1) OF 0.511 - EXACTLY FLAT, for a second consecutive round.
#   LAST RUN THESE THREE SAID -1.0 %, -0.4 % AND +0.1 %, A SPAN OF 1.1 POINTS.
#   THEY NOW SAY -1.0 %, -4.3 % AND +0.0 %, A SPAN OF 4.3 POINTS.  G_LONG MOVES
#   ONE TICK TOWARD epiforecasts RATHER THAN FOUR, because thirteen teams with
#   a 26 December data cut disagreeing with one model with an 18 December cut
#   is not evidence that the one model is right - and because epiforecasts' own
#   growth-rate 90 % interval runs from -17.6 % to +16.9 % a week, i.e. it is
#   not claiming to know.
#   WHY IT IS NOT MOVED FURTHER NEGATIVE DESPITE THE STRUCTURAL FACTS:
#     * WHO AFRO, with the most recent independent weekly series that exists,
#       says in terms that there has been "NO SUSTAINED DOWNWARD TREND OBSERVED
#       OVER THE PRECEDING TEN WEEKS", and its own seven-day moving average
#       went 68 -> 62 cases/day over the week to 13 December.
#     * THE OPERATIONAL ENVIRONMENT GOT WORSE INSIDE THE WINDOW, not better:
#       the Beni posts are abandoned, Nizi is out, vaccination has stopped in
#       two provinces, and eight Ituri zones have suspended activities.  A
#       long-run decline rate assumes a response that keeps working.
#     * HOLIDAY CROWDING IS DOCUMENTED AND IS AN INFECTION-SIDE RISK whose
#       effect would appear exactly inside this run's +2 and +3.
#     * BENI AND OICHA ARE STILL ADDING, and Nord-Kivu is now 70 % of the
#       incident epidemic with the worse of the two provinces' ascertainment.

HOLIDAY_SHADE_BASE = [0.997, 0.998, 1.000, 1.000]
HOLIDAY_SHADE_SD = [0.045, 0.040, 0.035, 0.030]
#   *** THE TILT IS ALMOST ELIMINATED AND THE SPREAD IS WIDENED, AND BOTH MOVES
#   *** ARE NOW DRIVEN BY AN OBSERVATION RATHER THAN BY AN ASSUMPTION.
#   THE PHASING, on DRC's official public-holiday list:
#     +1  27 Dec-2 Jan  NEW YEAR'S DAY, Friday 1 January          -> 0.997
#     +2  3-9 Jan       MARTYRS OF INDEPENDENCE DAY, Monday 4 Jan -> 0.998
#     +3  10-16 Jan     NO PUBLIC HOLIDAY                         -> 1.000
#     +4  17-23 Jan     NO PUBLIC HOLIDAY                         -> 1.000
#   THE TILT GOES 0.990 -> 0.997 BECAUSE THE CHRISTMAS WEEK HAS NOW HAPPENED
#   AND IT CONTAINED NO HOLIDAY EFFECT AT ALL (section 1c):
#     * ALL SEVEN SITREPS WERE PUBLISHED, one per data date, no gaps, straight
#       through Christmas Day and Boxing Day.
#     * CHRISTMAS DAY PRINTED 55 CASES and Boxing Day 47, against an incident
#       week mean of 58.7 and a week range of 47-72.  27 December then printed
#       59.
#     * The alert pipeline ran at 4,150 and 5,006 verified alerts on those two
#       days against a week mean of 5,191; Nord-Kivu's laboratory analysed 287
#       and 230 samples.
#     * Five measurements of a Sunday effect now average 1.04.
#   THE PREVIOUS RUN ASSUMED A 1.0 % DRAG FOR ONE PUBLIC HOLIDAY AND SEARCHED
#   FOURTEEN SITREPS FOR "Noel", "fetes", "ferie" and "conge" WITHOUT A SINGLE
#   HIT.  THE WEEK HAS NOW CONFIRMED THE SEARCH.  A residual 0.3 % is kept at
#   +1 for New Year's Day because a single Friday holiday plausibly costs a
#   fraction of a day's confirmations, and 0.2 % at +2 for Martyrs' Day.
#   THE SPREAD GOES 0.035 -> 0.045 AT +1 AND THAT IS THE SUBSTANTIVE MOVE, FOR
#   TWO REASONS THAT BOTH BELONG HERE RATHER THAN IN THE LATENT LEVEL:
#     (1) THE RESTATEMENT IS A BERNOULLI, NOT A CONSTANT.  `RESTATE_EVENT_P`
#         adds a smooth +2.1 % to every week, but the real process is zero
#         three weeks in four and about +8 % one week in four.  Widening this
#         spread is the available way to put the right amount of mass in the
#         upper tail; the shape is wrong and that is stated.
#     (2) THE PUBLICATION CADENCE IS SLIPPING MEASURABLY.  N-0224 appeared on
#         Boxing Day morning, N-0226 on 28 December, N-0227 on 28 December
#         WITHOUT REACHING THE WORDPRESS MEDIA INDEX AT ALL, and N-0228 does
#         not exist at this cutoff.  Per-province completeness failed on three
#         separate tables inside the anchor week (Nord-Kivu clinical and
#         logistics, Haut-Uele contacts, Bas-Uele alerts).  A system that is
#         one to two days behind and dropping provinces from individual tables
#         has a wide, TWO-SIDED error: a report written late can be MORE
#         complete for its data date, not less.
#   THE SHADE MULTIPLIES THE REPORTED COUNT ONLY; the latent level is
#   untouched, so neither a holiday dip nor a restatement compounds into later
#   weeks.
HOLIDAY_SHADE = [BASIS_SHADE * RESTATE_UPLIFT * h for h in HOLIDAY_SHADE_BASE]
#   The model takes ONE per-horizon reported-count multiplier, so the basis
#   conversion, the expected restatement and the holiday tilt are multiplied
#   together and passed as that vector: [0.9393, 0.9411, 0.9430, 0.9430].
#   ALL THREE ACT ON THE REPORTED COUNT WITH THE LATENT LEVEL UNTOUCHED, which
#   is why the vector is nearly constant across horizons - it is a level
#   conversion, not a trajectory.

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
#   Path-level (persistent) uncertainty in the weekly rate.  HELD, after two
#   consecutive cuts (0.160 -> 0.150 -> 0.145).
#   THE MEASUREMENT: over TWENTY-TWO scored +1 case pairs the realised log-sd
#   is 0.1655 against a model-implied 0.1991 at TAU = 0.145 - THE MODEL IS
#   20 % WIDER THAN THE EMPIRICAL SPREAD, essentially where it was after last
#   run's cut.  A third cut would be the obvious move and IT IS NOT TAKEN,
#   for four reasons, three of which are specific to this week:
#     (a) The twenty-two pairs overlap in time, so the EFFECTIVE sample is well
#         below twenty-two and the true sampling error exceeds the nominal
#         ~15 % relative.
#     (b) *** THE EMPIRICAL RECORD DOES NOT YET CONTAIN THE RESTATEMENT
#         PROCESS.  The anchor week moved 8 % on a single data-cleaning
#         exercise.  A calibration series computed over weeks in which that did
#         not happen cannot price a week in which it might, and the +1..+4
#         window contains an OPEN, UNDATED Ituri/Tshopo reconciliation that WHO
#         says has begun.  Narrowing the distribution now would be fitting to
#         the quiet part of a process that is known to step.
#     (c) THE STOPPAGE IS LIVE AND ITS DURATION IS UNKNOWN.  Last run's +1
#         contained a strike that had ended; this one contains a strike that
#         has started, over six to seven months of arrears, with no settlement
#         reported.  It could end next week or run for a month.
#     (d) The two R_t consensuses disagree by 4.3 points of weekly growth
#         (section 2c), the widest gap this file has recorded.
#   SOME OF THE WIDTH IS BEING ADDED ELSEWHERE THIS RUN RATHER THAN HERE:
#   `HOLIDAY_SHADE_SD` rises 0.035 -> 0.045 at +1, which widens the +1
#   distribution specifically, where the restatement hazard lives, instead of
#   widening every horizon.  That is the right place for it: a restatement is a
#   reported-count event, not a change in the epidemic's rate, so it should not
#   compound through PHI into +2, +3 and +4 the way TAU_DRIFT does.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.
#   Unchanged for fifteen runs.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level.
#   HELD.  The width correction is taken in TAU_DRIFT, which is the term that
#   compounds with horizon and therefore the one the long-horizon evidence
#   speaks to - and this week the long-horizon evidence is again good: the
#   2026-12-08 run's +3 median missed by THREE CASES IN 445 and the
#   2026-12-15 run's +2 by FOUR IN 445.  Cutting NB_SIZE_CASES as well would
#   double-count.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 x (week k-1 latent cases) +
#   0.55 x (week k latent cases).  Deaths lag cases by roughly half a week.
#   Unchanged for fifteen runs.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME NINE
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  THE HUB DOES NOT FORECAST DEATHS - re-verified this
#   week against `hub-config/tasks.json`, whose round-2 targets are
#   `wk inc confirmed cases` and `wk R_t` only, and whose target-data file
#   likewise contains only confirmed cases - so its death candidate is its CASE
#   candidate carried through the observed FOUR-WEEK RATIO OF TOTALS.  That is
#   a derived value, not a published one, and it is labelled as such.
RATIO_4WK_OF_TOTALS = sum(INC_DEATHS[-4:]) / float(sum(INC_CASES[-4:]))  # 0.6012
DEATH_CANDS = {
    "flat": float(WK_DEATHS_INCIDENT),                              # 253.0
    "continuation": (WK_DEATHS_INCIDENT
                     * (WK_DEATHS_INCIDENT / float(PREV_WK_DEATHS_INCIDENT))),  # 262.3
    "level4": sum(INC_DEATHS[-4:]) / 4.0,                           # 260.00
    "level3": sum(INC_DEATHS[-3:]) / 3.0,                           # 254.67
    "trend4": _fit_next(INC_DEATHS[-4:]),                           # 238.4
    "trend6": _fit_next(INC_DEATHS[-6:]),                           # 258.8
    "trend8": _fit_next(INC_DEATHS[-8:]),                           # 267.7
    "published": CAND_PUBLISHED_MODEL_DEATHS,                       # 232.0
    "hub": CAND_HUB * RATIO_4WK_OF_TOTALS,                          # 257.3 (derived)
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_death_uplift = 1.0 + RESTATE_EXPECTED_DEATHS / _death_blend        # 1.0183
_death_target = _death_blend * _death_uplift * HOLIDAY_SHADE_BASE[0]
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * (PLUS1_REPORTED
                                             * HOLIDAY_SHADE_BASE[0])
RATIO_0 = round(_death_target / _base1, 4)
#   -> RATIO_0 COMES OUT AT ABOUT 0.584, up from 0.5835 last run, AND IT IS
#   DERIVED, NOT CHOSEN.  The death candidates are run on the INCIDENCE death
#   series (anchor week 253) for the same reason as the case candidates, and
#   the expected restatement is added back on the death side separately,
#   because the observed restatement ratio (18 deaths per 34 cases = 0.53) is
#   NOT the same as RATIO_0 itself (0.58).  The difference is small and is
#   named rather than netted.
#   THE FOUR FACTS BEHIND THE NUMBER:
#     (a) THE ANCHOR WEEK'S OWN REPORTED RATIO ROSE SHARPLY, 0.5738 -> 0.6090,
#         reversing three consecutive falls and returning almost to the 0.6273
#         peak.  It is 1.67 standard deviations above the seventeen-week
#         geometric mean of 0.5223 (log-sd 0.0918), against 1.13 sd last week.
#         ON THE INCIDENCE BASIS IT IS HIGHER STILL, 253/411 = 0.6156, because
#         the restatement was slightly case-heavy.  THE DEATH-TO-CASE OUTLIER
#         HAS RE-OPENED.
#     (b) THE COMPOSITION EXPLAINS PART OF IT AND IS MEASURED: Nord-Kivu
#         (cumulative CFR 57.5 %) went from 67.2 % to 71.7 % of weekly cases
#         and 65.7 % to 72.3 % of weekly deaths while Ituri (48.0 %) shrank.
#         Holding the two provinces' own ratios fixed, that shift alone raises
#         the national reported ratio by about 0.4 points.  The observed rise
#         is 3.5 points, so COMPOSITION IS ABOUT AN EIGHTH OF IT.
#     (c) THE REST IS WITHIN-PROVINCE AND IT IS CONCENTRATED: BENI ALONE
#         ADDED 135 CASES AND 89 DEATHS, a one-week ratio of 0.659 on 30 % of
#         the national week, at a cumulative case-fatality of 65.5 %.
#         MUTWANGA ADDED 37 CASES AND 27 DEATHS (0.73) WITH ITS CASE COUNT
#         FROZEN FOR THE LAST THREE DAYS - i.e. its deaths were being booked
#         while its cases were not, which is a REPORTING asymmetry inside a
#         single zone and is exactly the kind of thing that moves this ratio.
#     (d) AGAINST (a)-(c): THE COMMUNITY SHARE OF DEATHS FELL, 64.5 % -> 61.3 %,
#         and the intra-CTE share rose correspondingly.  Community deaths are
#         swab-confirmed corpses that enter BOTH counts on the same day, so a
#         FALLING community share pushes the reported ratio DOWN.  This is the
#         one indicator pointing the other way and it is why the derivation
#         lands at 0.584 rather than at the 0.61 the raw week would imply.
#   epiforecasts' own four-week death/case path at its 18 December cut
#   (245/473 = 0.518, 232/460 = 0.504, 226/489 = 0.462, 229/469 = 0.488) sits
#   WELL BELOW this value, and that disagreement is disclosed rather than
#   split: its denominator is a case path 12 % above this run's.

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
# *** THE CURRENT DYNAMICS, MEASURED ON THE REPORTED SERIES, WHICH IS WHAT THE
# *** SPEC REQUIRES ("the regimes are defined on the reported series, so
# *** reporting artefacts can change them").  THE REPORTED SERIES IS THE ONE
# *** THAT CONTAINS THE RESTATEMENT, so this deliverable reads a week that went
# *** UP where section 3 builds on a week that went DOWN, and that is correct
# *** rather than inconsistent - but it is the single most important thing a
# *** reader of these numbers has to understand, so it is stated first.
#
# NEW CONFIRMED CASES, reported basis: 563 596 472 395 477 434 477 509 503 453
#                                456 445 497 440 452 427 445
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
#              +0.007 -0.024 +0.111 -0.122 +0.027 -0.057 +0.041
#   nested windows: 4wk -0.00230, 6wk -0.01224, 8wk -0.00629; mean -0.0069
#   THE CURRENT CASE REGIME ON THE REPORTED SERIES IS A DECLINE OF 0.69 % PER
#   WEEK - a THIRD of last run's read of -2.27 %, because the four-week window
#   has gone from -4.29 % to -0.23 % as the strike week rolled to the middle of
#   it and a +4.2 % week arrived at the end.  Rt proxy at a ~15-day serial
#   interval: exp(-0.0069 x 15/7) = 0.985.
#   THE THREE WINDOWS NOW AGREE FAR BETTER THAN LAST WEEK (-0.23 %, -1.22 %,
#   -0.63 % against -4.29 %, -1.15 %, -1.37 %), which is what happens when a
#   shock moves out of the short window's endpoint.  THE HONEST DESCRIPTION IS
#   AN OSCILLATION AROUND A SLOWLY FALLING LEVEL: the last four reported weeks
#   are 452, 427, 445 and before them 440, mean 441, range 25 - THE NARROWEST
#   FOUR-WEEK RANGE IN THE WHOLE SERIES.
#   ON THE INCIDENCE SERIES the same three windows read -2.61 %, -2.36 % and
#   -1.29 %, mean -2.09 %, i.e. THREE TIMES STEEPER.  That alternative is NOT
#   used for classification - the spec is explicit - but it is why section 3's
#   central path falls while this section's `continued_trend` region is centred
#   on a nearly flat rate, and the consequence is spelled out at PLATEAU_BAND.
#
# NEW CONFIRMED DEATHS, reported basis: 264 300 224 202 213 222 225 280 262
#                       220 245 242 246 276 266 245 271
#   nested windows: 4wk -0.01371, 6wk +0.01477, 8wk +0.02212; mean +0.0077
#   THE DEATH REGIME IS FLAT-TO-MILDLY-RISING AND HAS BARELY MOVED (+0.55 % ->
#   +0.77 %), but its INTERNAL STRUCTURE CHANGED: the four-week window went
#   -0.49 % -> -1.37 % while the eight-week window went +1.02 % -> +2.21 %.
#   The short window is reading the 276/266 pair rolling out; the long window
#   is reading the 271 arriving.  Rt proxy: exp(+0.0077 x 15/7) = 1.017.
#   THE GAP BETWEEN THE METRICS WIDENED AGAIN, 2.8 points -> 1.5 points at the
#   mean but with the windows crossing: CASES ARE NEGATIVE ON ALL THREE WINDOWS
#   AND DEATHS ARE NEGATIVE ON ONE OF THREE.  The mechanism is in section 3:
#   Nord-Kivu, whose cumulative case-fatality is 57.5 % against Ituri's 48.0 %,
#   is now 72 % of the week.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # -0.0069
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0077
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
#   -> 0.0250, DOWN from 0.0263.  The four components are
#       2 sd across the three nested windows:  cases 0.0100, deaths 0.0379
#       2 se of the 6-week log-linear fit:     cases 0.0248, deaths 0.0274
#   AND THE TWO METRICS HAVE SWAPPED BACK.  Last run the CASE windows
#   disagreed most (0.0350) and the death windows least (0.0182); this run the
#   case windows agree to a hundredth (0.0100, the tightest this file has
#   recorded) and the DEATH windows disagree most (0.0379).  Both swaps are the
#   same event seen twice: the 15-17 December stoppage entering, and then
#   leaving, the endpoint of the four-week window.  ONE SHARED BAND IS USED
#   because the spec asks for one classification rule, and the consequence is
#   flagged in both directions: the shared band is now WIDER than the case
#   windows alone would justify and NARROWER than the death windows would, so
#   `continued_trend` is a slightly larger target for cases and a slightly
#   smaller one for deaths than a per-metric band would give.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1128   band(2) 0.0817   band(3) 0.0682   band(4) 0.0604
#   HELD, for a second run with the same reasoning and a stronger case for it:
#   the anchor week contains a documented 7.6 % restatement and the week before
#   it a documented 3-11 % stoppage, i.e. TWO CONSECUTIVE WEEKS IN WHICH THE
#   REPORTED COUNT MOVED FOR NON-EPIDEMIOLOGICAL REASONS.  SIGMA_OBS is exactly
#   the parameter that protects `continued_trend` from that, and raising it
#   after the noise has been observed would be fitting the band to the events
#   it is meant to absorb.

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region ESCAPES the continued-trend region.
#   *** THIS RUN IT ESCAPES NOWHERE, AND `plateau` IS EXACTLY 0.00 IN ALL
#   *** EIGHT CELLS.  That is a derived consequence, not a modelling choice,
#   and it is worth showing the arithmetic:
#     CASES.  G_NOW is -0.0069, so the continued-trend region at horizon h is
#     |r + 0.0069h| <= h x band(h).  At h=1 that is [-0.1197, +0.1059], which
#     STRICTLY CONTAINS |r| <= 0.10.  At h=2 it is [-0.1772, +0.1496], at h=3
#     [-0.2253, +0.1839] and at h=4 [-0.2692, +0.2140] - all strictly
#     containing the plateau region, and widening faster than it.
#     DEATHS.  G_NOW is +0.0077, so the regions are [-0.1051, +0.1205],
#     [-0.1480, +0.1788], [-0.1815, +0.2277] and [-0.2108, +0.2724] - again
#     all strictly containing |r| <= 0.10.
#   THE REASON IS THAT BOTH CURRENT REGIMES ARE NOW NEARLY FLAT: -0.69 %/week
#   on cases and +0.77 %/week on deaths.  WHEN THE CURRENT TREND IS ITSELF
#   FLAT, A FLAT OUTCOME IS A CONTINUATION OF THAT TREND, NOT A CHANGE OF
#   REGIME.  Last run cases had a small sliver (0.02 at +1) and deaths had the
#   structural zero; this run both have the structural zero, because the case
#   regime moved from -2.27 %/week to -0.69 %/week.
#   *** AND THE ASYMMETRY THIS CREATES AT +1 IS THE OTHER THING A READER MUST
#   *** UNDERSTAND.  The +1 case median is 412 against an anchor of 445, i.e.
#   a net log change of -0.077, which sits INSIDE continued_trend but well
#   LEFT OF ITS CENTRE.  So a larger share of the path distribution falls out
#   of the LEFT edge (r < -0.1197) than out of the right, and `peak_decline`
#   is correspondingly elevated at +1.  THAT IS THE CORRECT READING OF THE
#   REPORTED SERIES: this run forecasts that the reported count steps back down
#   from a restatement-inflated week, and on the reported series a step down IS
#   a decline, whatever its cause.  The spec's own words - "the regimes are
#   defined on the reported series, so reporting artefacts can change them" -
#   authorise exactly this, and the alternative reading is published alongside:
#   on the INCIDENCE basis the +1 median is +0.2 % on the anchor week and the
#   same paths would classify overwhelmingly as `continued_trend`.
#   The spec's "up-then-down" paths are still captured - they are classified on
#   the NET endpoint change, which for such a path is near zero, and near zero
#   is inside `continued_trend` for both metrics this run.

# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed -
# 15 imported from DRC and 5 locally acquired - plus 1 probable, and 2 deaths),
# declared over by WHO and Africa CDC on 27 August 2026.  The quantity this
# deliverable uses is time since the LAST CONFIRMED CASE IN A NEIGHBOUR
# (21 June 2026): 21 June to 26 December is 188 days, TWENTY-SEVEN CONSECUTIVE
# WEEKS OF NEIGHBOUR-ZERO, through the whole of the outbreak's largest period.
WEEKS_NEIGHBOUR_ZERO = 27
# Re-verified for this window against FOUR independent trackers, all of which
# list the SAME FIVE entries and NO NEIGHBOUR: the US CDC situation summary
# (updated 28 December, counts to 25 December), Africa CDC's situation update
# of 24 December, ECDC's event page of 23 December, and WHO AFRO's External
# Situation Report 31 of 24 December.  NO SUSPECTED, ALERT OR CONFIRMED BDBV
# CASE WAS REPORTED IN ANY NEIGHBOUR BETWEEN 1 NOVEMBER AND THIS CUTOFF.  The
# non-DRC block has been FROZEN AT 31 CASES AND 4 DEATHS FOR FOUR CONSECUTIVE
# WEEKS.
#
# *** AND THE SINGLE BEST PIECE OF EVIDENCE FOR THE BASE RATE IS NEW THIS RUN:
# IOM's Multi-Country BVD Situation Report 31 (7-13 December) publishes
# traveller screening and alert outcomes by country.  IN THAT WEEK:
#   South Sudan  228,833 screenings -> 80 alerts -> ZERO verified or referred
#   Ethiopia     184,669 screenings -> ZERO alerts
#   Kenya         97,904 screenings -> ZERO alerts
#   Burundi       42,096 screenings -> ZERO alerts
#   Uganda        NOT AVAILABLE - the one country in the table with no data
#   DRC        3,198,406 screenings -> 208 alerts, 50 verified, ONE CONFIRMED
# ACROSS ABOUT 550,000 SCREENINGS IN THE NEIGHBOURING AND AT-RISK COUNTRIES
# THAT REPORT, ZERO ALERTS WERE VERIFIED ANYWHERE OUTSIDE DRC.  Cumulative
# since the outbreak began: 94.7 million screenings, 1,512 alerts, 75 confirmed
# cases detected, 374 deceased persons intercepted, 292 points supported.
# THAT UGANDA IS THE ONE BLANK ROW IS ITSELF A CAVEAT AND IS CARRIED AS ONE.
#   https://crisisresponse.iom.int/sites/g/files/tmzbdl1481/files/uploaded-files/IOM_Multi-Country_BVD_SitRep_31_07-13Dec_2026.pdf
#
# THE NON-NEIGHBOUR EPISODES, UPDATED:
#   * KENYA WAS DECLARED EBOLA-FREE ON 23 DECEMBER 2026, 42 days after the last
#     patient was discharged on 11 November; last confirmed case 19 October.
#     9 confirmed / 2 deaths from ONE chain begun by a traveller from DRC via
#     Entebbe.  *** THE PREVIOUS RUN FORECAST THIS DECLARATION FOR 23 DECEMBER
#     AND IT HAPPENED ON 23 DECEMBER.  DRC IS NOW THE ONLY COUNTRY ON EARTH
#     WITH ACTIVE BDBV TRANSMISSION.
#   * NIGERIA declared over 7 December after one Uganda-linked imported case,
#     62 contacts, ZERO secondary cases.
#   * FRANCE one case, a returning doctor, June; EU/EEA four cases in all, all
#     healthcare or humanitarian workers.
#   * A FIFTH IMPORTATION EVENT THAT APPEARS IN NO COUNTRY TABLE: WHO's Rapid
#     Risk Assessment v3 records a Congolese national who travelled DRC ->
#     Uganda -> UNITED ARAB EMIRATES -> Uganda; the case was counted as
#     Ugandan.  No secondary cases in the UAE.  It is recorded here because it
#     demonstrates the air-transit pathway that none of the land-border
#     arithmetic below captures.
#   * ISRAEL investigated a SUSPECTED case around 25 December in a traveller
#     returning from the Uganda-DRC border area; its Health Ministry stated no
#     confirmed case has been diagnosed.  NOT a confirmed case; recorded as an
#     alert data point only.
#   TOGETHER THESE REMAIN THE STRONGEST ARGUMENT FOR KEEPING `local_transmission`
#   WELL BELOW `imported_case`: FOUR importations into BDBV-naive countries
#   (Kenya, Nigeria, France, UAE) produced local transmission in exactly ONE,
#   and all four were detected and contained.
#
# *** WHO'S FORMAL RISK ASSESSMENT IS UNCHANGED AND STILL PUTS ALL NINE
# *** NEIGHBOURS IN ONE BUCKET, BUT ITS PROSE DIFFERENTIATES FOUR OF THEM.
#   Rapid Risk Assessment v5, assessed 17 November, published 25 November - NO
#   v6 EXISTS at this cutoff.  Its tiers: DRC "Very high"; Kenya and Nigeria
#   "High"; and a "High" tier containing ALL NINE LAND NEIGHBOURS plus Ethiopia
#   and three Eastern Mediterranean states.  Likelihood "Likely", impact
#   "Moderate", confidence "Moderate".
#   THE SENTENCE THIS DELIVERABLE'S ORDERING FOLLOWS, verbatim: "UGANDA, THE
#   CENTRAL AFRICAN REPUBLIC, REPUBLIC OF THE CONGO, AND SOUTH SUDAN ARE OF
#   PARTICULAR CONCERN FOR IMPORTATION given their proximity, high population
#   mobility and connectivity with areas of the Democratic Republic of the
#   Congo currently experiencing intense transmission."
#   AND ITS GEOGRAPHIC PARAGRAPH NAMES THE EXACT CORRIDORS THIS RUN MEASURES:
#   "The proximity of provinces with higher transmission, ITURI, NORTH KIVU AND
#   HAUT UELE, WITH UGANDA AND SOUTH SUDAN ... the detection of cases in NORD
#   UBANGI, BORDERING THE CENTRAL AFRICAN REPUBLIC, increases this risk to that
#   country ... the continued reporting of cases in TSHOPO province, and the
#   RIVER CONNECTION OF ITS CAPITAL KISANGANI ... further expands the links ...
#   INCLUDING TO THE REPUBLIC OF THE CONGO."
#   IT ALSO FLAGS THE FESTIVE SEASON EXPLICITLY: "Increased travel and
#   gatherings during the end-of-year festive season may further intensify
#   movement between affected areas, major cities and neighbouring countries."
#   THAT WINDOW IS THIS RUN'S +1.
#   https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v5
#   THE ONLY WHO INSTRUMENT CHANGE IN THE WINDOW is a 22 DECEMBER AMENDMENT to
#   the IHR Temporary Recommendations renaming "entry screening" as "risk-based
#   monitoring" - terminology, not substance - and the country list is
#   unchanged.  WHO continues to advise AGAINST travel or trade restrictions.
#
# WHAT THE QUANTITATIVE LITERATURE SAYS - WITH ONE CORRECTION TO THIS FILE'S
# OWN PREVIOUS READING:
#   * Fanelli, Parino et al., "Importation risk and preparedness priorities
#     across Africa in the 2026 Bundibugyo Ebola outbreak", Nature
#     Communications Medicine, DOI 10.1038/s44360-026-00217-8 (medRxiv v2,
#     4 September 2026; numerical values at
#     https://github.com/EPIcx-lab/2026-Bundibugyo-Ebola-importation-risk-and-readiness).
#       - *** CORRECTION: NEIGHBOURING COUNTRIES ACCOUNT FOR 93 % OF ESTIMATED
#         CONTINENTAL IMPORTATION RISK, NOT 73 %.  The previous run recorded
#         73 %, which came from a search-index rendering; the preprint text
#         says 93 %.  The correction STRENGTHENS the case for concentrating
#         probability on the nine, which is what this deliverable already does.
#       - High-risk destinations named: South Sudan, Rwanda, Zambia, Kenya,
#         Ethiopia, Tanzania, Burundi, Angola, South Africa, CAR, Nigeria.
#       - "READINESS GAPS WERE LARGEST IN SOUTH SUDAN, BURUNDI AND THE CENTRAL
#         AFRICAN REPUBLIC."
#     *** THE CAVEATS THAT CAP HOW MUCH THIS RUN LEANS ON IT ARE UNCHANGED: it
#     is calibrated on cases through 22 August 2026, i.e. BEFORE the Nord-Kivu
#     takeover; it publishes no per-country probabilities, only rank order; and
#     its ranking is driven by AGGREGATE land mobility with DRC as a whole,
#     which is why it puts Zambia third on a frontier 1,500 km from any
#     affected zone.
#   * WHO AFRO'S OWN IMPORTATION PROBABILITY FOR SOUTH SUDAN IS 99 %
#     (October 2026), up from 67 % (June 2026).  It is the ONLY numeric
#     country-level importation probability WHO has published for any country,
#     and it is a cumulative, open-ended probability rather than a four-week
#     one, so it CANNOT be used as a hazard directly.
#   * The Lancet Infect Dis recalibrated stochastic model (25 June 2026):
#     12-week importation probabilities Uganda 94.2 %, South Sudan 69.3 %,
#     Rwanda 8.6 %, Burundi 2.0 %.  thelancet.com returned HTTP 403 AGAIN, so
#     these four figures remain SECOND-HAND and are flagged as such.  Indexed
#     fragments also rate RWANDA AS LOW importation risk with strong readiness,
#     which DIRECTLY CONTRADICTS the Nature ranking - a disagreement this file
#     cannot resolve and therefore splits, keeping Rwanda fourth of nine.
#   * WHO's Q3 2026 BVD-readiness scores (29 August, still the only published
#     country-by-country numbers): Rwanda 94 %, Zambia 70 %, South Sudan 65 %
#     (revised to 72.5 % at end-October), Angola 64 %, Tanzania 53 %, Republic
#     of the Congo 50 %, CAR 38 %, Burundi NO DATA, Uganda not assessed.  THEY
#     ARE NOW FOUR MONTHS OLD.  *** ONE OF THEM IS SUPERSEDED: WHO AFRO's
#     feature of 22 DECEMBER puts CAR's readiness at 76 % (from 50 % in May),
#     i.e. CAR HAS DOUBLED ITS SCORE and is no longer the weakest of the nine.
#   * CROSS-BORDER MOVEMENT, measured: IOM's DTM flow monitoring (2-29 November,
#     52 points, 40,398 travellers) counted 3,245,441 crossings, of which 9 %
#     ran from a health zone WITH new cases to one WITHOUT, and *** 1 % WERE
#     FROM A HEALTH ZONE WITH NEW CASES DESTINED FOR OUTSIDE DRC - about 32,000
#     such movements a month, roughly 1,000 a day.  That is the single most
#     directly relevant exposure number that exists and it is new to this run.
#
# *** HOW THE DRC TRAJECTORY ENTERS EACH NEIGHBOUR, which is the spec's
# *** explicit requirement and is answered province by province from the SAME
# *** zone deltas Numbers and Turning points use:
#     UGANDA        <- Nord-Kivu corridor: 286 incident cases, 69.6 % of the
#                      incident national week (was 67.2 %), 40.9/day against
#                      41.0.  BENI ALONE TOOK 135 CASES (30 % of the week) AND
#                      OICHA ACCELERATED 40 % (+30 -> +42).  Mutwanga, the
#                      Mpondwe/Kasindi border zone, took 37 (was 45) BUT ITS
#                      CASE COUNT FROZE FOR THREE DAYS WHILE ITS DEATHS ROSE 12
#                      AND ITS CONTACT FOLLOW-UP HALVED TO 45.9 %.
#                      Uganda-facing Ituri (Aru/Ariwara/Aungba/Logo/Mahagi/
#                      Tchomia) took ZERO, against one last week.
#                      *** AND THE DRC-SIDE SCREENING ON THAT EXACT AXIS IS
#                      GONE: the Mavivi, Oicha and Katsana posts are abandoned.
#     SOUTH SUDAN   <- Haut-Uele: 4 cases (was 6, was 11).  THE TWO ZONES ON
#                      THE BORDER, DUNGU AND GOMBARI, TOOK ZERO FOR A FOURTH
#                      CONSECUTIVE WEEK.  But Haut-Uele's Ervebo stock is
#                      exhausted, Rungu's follow-up is 45.6 % with 99 contacts
#                      never seen, and the province transmitted NO contact data
#                      on the anchor day amid ADF-driven displacement.
#     CAR           <- Nord-Ubangi/Bas-Uele/Sud-Ubangi: ZERO, and all three are
#                      now past or near clearance (45, 78 and 95 days).  BUT
#                      MSF ENDS ITS ACTIVITIES IN YAKOMA AND WAPINDA ON
#                      31 DECEMBER, inside the +1 week, on that border.
#     RWANDA        <- Rwanda-facing Nord-Kivu (Kibirizi, Goma): ZERO, both
#                      frozen at 1 case.  The Butembo-Lubero axis HALVED,
#                      60 -> 35.  Sud-Kivu zero for 30 weeks.  AGAINST THAT:
#                      the Kayna/Alimbongo harmonisation revealed those two
#                      southern-axis zones at 20 and 22 cases rather than 3 and
#                      6, i.e. the southern axis carried 6.7x and 3.7x more
#                      historical transmission than the published series showed.
#     RoC           <- TSHOPO RESTARTED: +4 cases and +3 deaths after weeks
#                      frozen, with three community deaths confirmed at KABONDO
#                      (AS Gloria) on 22 December and Tshopo case n-0128 at
#                      MAKISO-KISANGANI, THE KISANGANI RIVER-PORT ZONE, on
#                      24 December.  That is precisely the corridor WHO's RRA
#                      v5 names for the Republic of the Congo.
#     BURUNDI       <- Sud-Kivu: ZERO, transmission interrupted since 29 May.
#                      42,096 IOM screenings produced zero alerts.  The Gatumba
#                      crossing closed 30 Nov - 2 Dec AND REOPENED, and the
#                      closure was SECURITY-DRIVEN, NOT EBOLA-DRIVEN.
#     TANZANIA/ZAMBIA/ANGOLA <- no affected province adjoins any of them.
#   THE PATTERN IS THE POINT AND IT HAS CHANGED FROM LAST WEEK: last week every
#   border except Uganda's went quieter.  THIS WEEK UGANDA'S IS FLAT-BUT-
#   DEGRADED AND THE REPUBLIC OF THE CONGO'S IS THE ONE THAT GOT LOUDER.  Two
#   hazards are raised, six are trimmed, one is held.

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
#   HELD at 0.60 after three consecutive cuts, and the hold is evidenced: the
#   national incident week fell 3.5 % and the corridor fell 0.3 %, so the two
#   moved in the SAME DIRECTION for the first time in four weeks, where last
#   week they moved in opposite directions.  The corridor's share still rose
#   (67.2 % -> 69.6 %), so the divergence has not closed, only paused - which
#   is why the elasticity is held rather than restored.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~14-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case 14 October) and with Nigeria, where no locally acquired case
#   ever occurred and all 62 contacts cleared 21 days.

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0605 -> 0.0632, RAISED 4.5 %, AND THE REASON IS THE
    #    ABANDONED POSTS RATHER THAN THE CASE COUNT.
    #    The corridor itself was FLAT: 287 -> 286 incident cases, 41.0 -> 40.9
    #    a day, and Mutwanga's own count fell 45 -> 37.  On incidence alone
    #    this hazard would be trimmed.  THREE FACTS OVERRIDE THAT:
    #    (a) *** THE DRC-SIDE SCREENING ON THE BENI-OICHA AXIS IS PHYSICALLY
    #        ABSENT.  Radio Okapi, 28 December: the posts at MAVIVI, OICHA and
    #        KATSANA are abandoned after surveillance agents stopped work on
    #        25 December over six to seven months of arrears, and travellers
    #        pass without temperature checks or handwashing.  THE MECHANISM
    #        THIS HAZARD MODELS IS AN INFECTED TRAVELLER CROSSING UNDETECTED,
    #        AND THE DETECTION LAYER ON THAT ROAD HAS BEEN REMOVED.  No
    #        previous run has had a fact this directly on the causal path.
    #    (b) MUTWANGA'S CASE COUNT FROZE AT 299 FROM 24 DECEMBER WHILE ITS
    #        DEATHS ROSE TWELVE AND ITS CONTACT FOLLOW-UP HALVED TO 45.9 %.
    #        A border zone whose deaths rise while its cases stop being booked
    #        and whose contact tracing halves is a zone with MORE undetected
    #        movement, not less.  Mutwanga holds 26 % of Nord-Kivu's unseen
    #        contacts; Beni holds 47 % (1,567 people).
    #    (c) BENI TOOK 30 % OF THE NATIONAL WEEK AND OICHA ACCELERATED 40 %,
    #        and epiforecasts puts Katwa, Kalunguta, Mutwanga and Oicha - all
    #        corridor zones - at P(R>1) of 0.42-0.54, its four highest.
    #    WHAT HOLDS THE RAISE TO 4.5 % AND NOT 20 %:
    #    (i)   THE FORMAL BORDER REMAINS RESTRICTED.  Uganda's National Ebola
    #          Response Task Force suspended cross-border movement with DRC on
    #          27 May 2026; only cargo moves, under screening; cross-border
    #          markets and public transport are suspended; Vurra is cargo-only.
    #    (ii)  UGANDA'S NOVEMBER MEASURES ARE STILL IN FORCE AND ARE SEVERE:
    #          mass gatherings stopped in 34 high-risk border districts,
    #          21 days of quarantine or monitored isolation for returnees from
    #          DRC, prosecution for illegal crossing, a mandatory passenger
    #          locator form, and a BAN ON DAY SCHOLARS CROSSING.  *** A
    #          SOURCING CORRECTION: these appear on Uganda's MoH site with a
    #          19 DECEMBER listing date, but the PDF itself is dated
    #          19 NOVEMBER 2026 and matches contemporaneous reporting of
    #          20 November.  THEY ARE NOVEMBER MEASURES STILL IN FORCE, NOT A
    #          NEW DECEMBER ESCALATION, and this file says so rather than
    #          counting them twice.
    #    (iii) THE UGANDA SIDE IS STAFFED EVEN WHERE THE DRC SIDE IS NOT: IFRC,
    #          27 December, reports Uganda Red Cross screening and IPC at the
    #          MPONDWE crossing with 853 trained volunteers across 23 branches
    #          in ten border districts and 14 ambulances deployed; UNICEF
    #          documents temperature checks at the Aporus and Busunga crossings
    #          in Bundibugyo district on 18 December; IOM has 48 MoH screeners
    #          at Entebbe.
    #    (iv)  THE LAKE ALBERT / WEST NILE CHANNEL IS SILENT: the six
    #          Uganda-facing ITURI zones took ZERO cases, against one last week.
    #    (v)   TWENTY-SEVEN CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO.
    #    AGAINST (i)-(v): the ~32 porous footpath crossings beside the closed
    #    Mpondwe post and roughly 300 informal contraband routes in Kasese
    #    alone; ~670,240 DRC refugees already in Uganda; Mpondwe market drawing
    #    up to ~20,000 people on market days; ~1,000 outbound international
    #    movements a day originating in health zones with new cases (IOM DTM);
    #    Uganda operating treatment units INSIDE DRC with personnel rotating
    #    home; a DIPLOMATIC RIFT between Kampala and Kinshasa since late
    #    November that threatens information sharing; AND UGANDA BEING THE ONE
    #    COUNTRY WITH NO SCREENING DATA IN IOM's WEEKLY TABLE.
    #    LEVEL CHECK: 0.0632/week gives P(import by +4) about 0.225, and at
    #    twenty-seven weeks of observed zero, exp(-27 x 0.0632) = 0.181 - the
    #    observed record remains consistent with this hazard, though it is
    #    getting harder to sustain, and that tension is stated rather than
    #    resolved by fiat.
    "Uganda": 0.0632,
    # 2. SOUTH SUDAN - 0.0222 -> 0.0214, TRIMMED 3.6 %, THE SECOND CONSECUTIVE
    #    TRIM, AND IT IS A TRIM DESPITE THE WORST PREPAREDNESS EVIDENCE OF THE
    #    NINE.  WHAT TRIMS IT: Haut-Uele took 4 cases, down from 6 and from 11
    #    a fortnight ago; the TWO ZONES ACTUALLY ON THE BORDER, DUNGU AND
    #    GOMBARI, TOOK ZERO FOR A FOURTH CONSECUTIVE WEEK and sit at 1 and 3
    #    cumulative cases; Aba, the joint DRC-South Sudan surveillance focus
    #    18 km from the border, has recorded NO cases; and IOM counted 228,833
    #    screenings with 80 alerts and ZERO verified in a single week.
    #    WHAT STOPS A LARGER TRIM: South Sudan is WHO's highest-numbered
    #    importation probability anywhere (99 %, October) and is named in RRA
    #    v5's "particular concern" list; the Nature model ranks it first of
    #    forty-six; a simulation exercise found detection possible at only ONE
    #    OF TWENTY-SIX priority points of entry; readiness is 72.5 %;
    #    Kajo-Keji's screening does not run at night; and Haut-Uele's own
    #    response is degrading - Ervebo stock exhausted on budget grounds,
    #    Rungu at 45.6 % follow-up with 99 contacts never seen, and no contact
    #    data transmitted at all on the anchor day amid ADF displacement.
    "South Sudan": 0.0214,
    # 3. CENTRAL AFRICAN REPUBLIC - 0.0180 -> 0.0170, CUT 5.6 %, THE LARGEST
    #    CUT OF THE NINE, AND IT IS EVIDENCED FROM BOTH SIDES OF THE BORDER.
    #    DRC SIDE: Nord-Ubangi, Bas-Uele and Sud-Ubangi took ZERO cases for a
    #    second consecutive week and stand at 45, 78 and 95 DAYS since their
    #    last confirmed case - Nord-Ubangi crossed 42 days inside the previous
    #    +1 window exactly as forecast.  The only movement any of them has made
    #    in six weeks was the Wapinda RESTATEMENT.
    #    CAR SIDE: WHO AFRO's feature of 22 DECEMBER reports READINESS UP FROM
    #    50 % IN MAY TO 76 % IN OCTOBER, 47 suspected cases investigated and
    #    ALL NEGATIVE to 7 December, 40 border screening points operational
    #    with all 40 official points of entry reactivated, three treatment
    #    centres meeting standard WITH UGANDAN EXPERTS SUPPORTING, >350 health
    #    professionals trained, and Institut Pasteur de Bangui able to run up
    #    to 1,500 Bundibugyo tests.
    #    WHAT STOPS A LARGER CUT: MSF ENDS ITS ACTIVITIES IN YAKOMA AND WAPINDA
    #    ON 31 DECEMBER, inside the +1 week, removing capacity from the two
    #    zones nearest that border; only 12 of 160 informal crossing points are
    #    monitored; health facilities at Banangui and Tabane were looted after
    #    operations of 7-10 December; CAR's RCCE reach was 76 PEOPLE in IOM's
    #    reporting week, by far the lowest of any country; and RRA v5 names CAR
    #    in its "particular concern" list and WHO put US$5.2m into it.
    "Central African Republic": 0.0170,
    # 4. RWANDA - 0.0120 -> 0.0118, TRIMMED 1.7 %, THE SMALLEST TRIM, AND THE
    #    SMALLNESS IS THE JUDGMENT.  On incidence alone Rwanda deserves a
    #    larger cut: the Butembo-Lubero axis toward Rutshuru HALVED (60 -> 35),
    #    Kibirizi and Goma are frozen at one case each, Sud-Kivu has been at
    #    3/1 since 29 May - thirty weeks - and the active zones are 250-350 km
    #    north of Goma on the Uganda-facing axis.
    #    *** WHAT STOPS IT IS THE HARMONISATION ITSELF.  Kayna and Alimbongo,
    #    both on the southern axis toward Rutshuru, were carried at 3 and 6
    #    cumulative cases and are now carried at 20 and 22 - understated by
    #    6.7x and 3.7x.  THAT IS MEASURED EVIDENCE THAT THIS FILE'S READ OF THE
    #    SOUTHERN AXIS WAS TOO LOW, and it arrived in the same week that the
    #    axis's reported incidence halved.  The two cancel almost exactly.
    #    RWANDA ALSO HAS THE BIGGEST EVIDENCE GAP OF THE NINE: its Ministry of
    #    Health has published NO Ebola item since 16 June 2026, so there is no
    #    current national statement of any kind.  Its standing measures are the
    #    May-June regime - screening at Petite Barriere, Grande Barriere,
    #    Kabuhanga, Rusizi I and II; mandatory quarantine for returnees;
    #    isolation centres in six districts; frontline workers vaccinated - and
    #    its WHO readiness score of 94 % is the highest of the nine.  The
    #    Nature model puts Rwanda in its high-importation group while the
    #    Lancet model rates it LOW; this file splits that disagreement.
    "Rwanda": 0.0118,
    # 5. REPUBLIC OF THE CONGO - 0.0085 -> 0.0094, RAISED 10.6 %, THE LARGEST
    #    PROPORTIONAL MOVE OF THE NINE IN EITHER DIRECTION, AND IT IS A CLEAN
    #    EVIDENCE-DRIVEN RAISE.
    #    TSHOPO RESTARTED.  It had been pinned at 121 cases / 38 deaths at
    #    every zone for the whole previous anchor week.  In this one:
    #      * N-0222 names it in the FAITS SAILLANTS: "La reprise de la
    #        transmission dans la Tshopo (3 deces communautaires confirmes a
    #        KABONDO, AS Gloria)" - 22 December.
    #      * N-0224 books Tshopo case n-0128 at MAKISO-KISANGANI, taking that
    #        zone 50 -> 51.  MAKISO-KISANGANI IS THE KISANGANI RIVER-PORT ZONE.
    #      * RRA v5 names exactly this pathway: "the continued reporting of
    #        cases in Tshopo province, and the RIVER CONNECTION OF ITS CAPITAL
    #        KISANGANI, with several other provinces, including the capital,
    #        Kinshasa, further expands the links ... INCLUDING TO THE REPUBLIC
    #        OF THE CONGO."
    #      * Tshopo is also where the response is weakest on the data side:
    #        a health-worker strike, five months of PECH arrears, 2 of 14
    #        bodies swabbed on 13 December, and 38 suspected cases not isolated
    #        over three days.
    #    WHAT HOLDS THE RAISE TO 10.6 % AND NOT 50 %: the absolute numbers are
    #    tiny (125 cumulative cases in a province of 2.6 million); epiforecasts
    #    puts Tshopo at P(R>1) = 0.03, its lowest province; AND TSHOPO HAS JUST
    #    IMPOSED THE ONLY NEW TRAVEL CONTROL ANY ACTOR ANNOUNCED IN THE WINDOW -
    #    from 24 December, travellers leaving affected areas of Tshopo via
    #    KISANGANI INTERNATIONAL AIRPORT AND THE RIVER PORTS must present to
    #    health services at least 24 hours before boarding, with an official
    #    health certificate, and contacts under surveillance are barred from
    #    boarding.  That is a counter-measure aimed precisely at the corridor
    #    this raise is about, and it is why the raise is one notch not three.
    #    The Republic of the Congo is the one neighbour the Nature model rates
    #    LOW, is named in RRA v5's "particular concern" list, received US$3.6m
    #    from WHO, and has NO IOM point-of-entry screening programme at all.
    "Republic of the Congo": 0.0094,
    # 6. BURUNDI - 0.0066 -> 0.0064, trimmed 3.0 % for elapsed zero.  Sud-Kivu
    #    has been at 3 cases / 1 death since 29 May - THIRTY WEEKS - and is the
    #    only affected province adjoining Burundi.  IOM counted 42,096
    #    screenings at Gatumba, Rumonge and Mugina with ZERO alerts in a single
    #    week.  The Gatumba crossing WAS closed to Congolese nationals
    #    30 November - 2 December and reopened; THAT CLOSURE WAS SECURITY-
    #    DRIVEN (Rusizi plain tensions near Uvira), NOT EBOLA-DRIVEN, and is
    #    not treated as a control measure.  Burundi remains one of the three
    #    countries the Nature model names as having the largest readiness gaps,
    #    has NO WHO readiness score at all, and is not named in RRA v5's
    #    concern list - so the hazard stays above Tanzania's but well below the
    #    four named countries'.
    "Burundi": 0.0064,
    # 7. TANZANIA - 0.0040 -> 0.0039, trimmed for elapsed zero only.  No
    #    affected province adjoins it; the frontier runs across Lake Tanganyika.
    #    IOM upgraded and handed over prefabricated screening units at MABAMBA
    #    (Kigoma) and KYAKA (Kagera) inside the window, with the Chief Medical
    #    Officer present, and deployed the Afyamsafiri traveller-surveillance
    #    system at all three international airports.  Readiness 53 %.
    "Tanzania": 0.0039,
    # 8. ZAMBIA - 0.0024 -> 0.0023, trimmed for elapsed zero only.  No affected
    #    province adjoins it; the nearest, Sud-Kivu, has three cases and is far
    #    from the frontier.  Screening at five formal crossings; readiness
    #    70 %; two suspected cases in May both negative; nothing since.  The
    #    Nature model ranks it third of forty-six on AGGREGATE land mobility
    #    with DRC as a whole, which this file continues to treat as a limitation
    #    of that model rather than as evidence about Zambia.
    "Zambia": 0.0023,
    # 9. ANGOLA - 0.0021, HELD EXACTLY, FOR THE SIXTH RUN RUNNING.  No affected
    #    province adjoins its 2,511 km frontier; WHO-supported training at
    #    Tchissanda, Fortuna and Nachire in Lunda Norte; readiness 64 %; border
    #    provinces on "maximum health alert"; no suspected case at any point.
    #    IT IS THE FLOOR OF THIS LADDER AND NOTHING THIS WEEK TOUCHED IT.
    "Angola": 0.0021,
}
LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones best able to hold it.
    #
    # TWO VALUES MOVE THIS RUN AND SEVEN ARE HELD, and both moves are downward
    # on dated, country-specific operational evidence published inside the
    # window.  Nothing moves on aggregate news.
    "Central African Republic": 0.60,   # 0.62 -> 0.60, THE LARGEST SINGLE MOVE
    #   THIS TABLE HAS MADE, AND IT IS A MEASURED ONE.  WHO AFRO, 22 December:
    #   CAR's readiness has gone from 50 % in May to 76 % IN OCTOBER; THREE
    #   TREATMENT CENTRES NOW MEET REQUIRED STANDARDS, with more planned in
    #   districts bordering DRC AND WITH EXPERTS FROM UGANDA SUPPORTING; more
    #   than 350 health professionals trained in case management; Institut
    #   Pasteur de Bangui can run up to 1,500 Bundibugyo tests; three mobile
    #   laboratories deployed with Institut Pasteur de Dakar to Haut-Mbomou,
    #   Mbomou and Basse-Kotto.  47 suspected cases investigated, all negative.
    #   CAR WAS THE WEAKEST OF THE NINE ON WHO'S Q3 SCORE (38 %) AND IS NO
    #   LONGER.  It stays first in this table because the Nature model still
    #   names it among the three largest readiness gaps, WHO's stated gaps are
    #   funding, water and handwashing in health centres, only 12 of 160
    #   informal crossings are monitored, and facilities at Banangui and Tabane
    #   were looted after operations of 7-10 December.
    "South Sudan": 0.58,                # held: the 19-24 October full-scale
    #   exercise found it "can detect but cannot yet contain safely", and the
    #   newer finding points the same way - detection was possible at only ONE
    #   OF TWENTY-SIX priority points of entry.  Readiness 72.5 %.  Nothing in
    #   the window supersedes either.
    "Burundi": 0.56,                    # held: low EPR, lab and human-resource
    #   gaps, NO WHO readiness score at all, and named by the Nature model as
    #   one of the three largest readiness gaps.  Its only in-window item is a
    #   UNICEF psychosocial-support story at Gatumba (18 December), which is
    #   preparedness of a kind but not containment capacity.
    "Republic of the Congo": 0.53,      # held: WHO readiness 50 %, thinnest
    #   evidence base of the nine, nothing published since 1 July, and *** NO
    #   IOM POINT-OF-ENTRY SCREENING PROGRAMME AT ALL - it does not appear in
    #   IOM's country table, unlike South Sudan, Burundi, Kenya, Ethiopia and
    #   Tanzania.  Its hazard rose this run; its containment did not.
    "Angola": 0.45,                     # held: WHO readiness 64 %, intermediate;
    #   WHO-supported training of 140 officials and >150 community leaders
    #   across five Lunda Norte municipalities; eight points of entry supported.
    "Uganda": 0.37,                     # held: 21-day quarantine regime,
    #   restricted border, and a 20-case record in which 5 of 20 were locally
    #   acquired - i.e. it HAS contained before.  Held rather than cut despite
    #   853 trained Red Cross volunteers and 14 ambulances in ten border
    #   districts, because the same window carries a DIPLOMATIC RIFT WITH
    #   KINSHASA that threatens cross-border cooperation and because Uganda is
    #   the one country reporting no screening data to IOM.
    "Rwanda": 0.32,                     # 0.34 -> 0.32.  A WHO-SUPPORTED
    #   FULL-SCALE CROSS-BORDER SIMULATION EXERCISE WAS CONDUCTED AT
    #   GATUNA/KATUNA on the Uganda-Rwanda border (WHO AFRO SitRep 31; Uganda
    #   MoH statement of 8 November), and IFRC published its RWANDA BVD
    #   READINESS DREF FINAL REPORT (MDRRW027) ON 22 DECEMBER - a completed,
    #   closed-out readiness operation.  Rwanda already had the highest WHO
    #   readiness score of the nine (94 %) and now has a tested cross-border
    #   protocol and a formally concluded preparedness operation.  IT BECOMES
    #   THE LOWEST OF THE NINE.
    "Zambia": 0.33,                     # held: WHO readiness 70 %, strong
    #   capacity, screening at five formal crossings, ECSA-HC harmonised
    #   screening with 21-day contact tracking.
    "Tanzania": 0.33,                   # held: strong capacity, Afyamsafiri
    #   deployed at all three international airports, upgraded screening units
    #   handed over at Mabamba and Kyaka inside the window.  Held rather than
    #   cut because those are DETECTION measures and this parameter is about
    #   CONTAINMENT after detection.
    # COUNTER-EVIDENCE CARRIED RATHER THAN NETTED: the Uganda-Rwanda joint
    # simulation FOUND REAL GAPS - officials lacked direct contact details for
    # their counterparts across the border, and evacuation, sample collection
    # and sample preservation all remain problems.  Rwanda is cut for the
    # exercise having HAPPENED, not for it having gone well.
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
    "cases":  (0.385, 0.232, 0.670),
    "deaths": (0.510, 0.325, 0.785),
}
#   *** BOTH MEDIANS ARE HELD AND BOTH BANDS ARE WIDENED ON THE SIDE THE
#   *** EVIDENCE ACTUALLY MOVED.  This is the first run in this series to hold
#   both medians, and holding is a decision with a reason, not an omission.
#   THE FOUR TRACKED INDICATORS SPLIT TWO-TWO FOR THE FIRST TIME:
#       indicator                        w/e 12 Dec  w/e 19 Dec  w/e 26 Dec
#       Nord-Kivu pooled new positivity    0.067*      0.137       0.169   WORSE
#       post-mortem share of new cases     0.347       0.370       0.377   WORSE
#       community share of deaths          0.590       0.645       0.613   BETTER
#       contact follow-up (comparable)     0.809       0.761       0.792   BETTER
#       (* the 12 Dec positivity figure is an anchor-day value; the week-mean
#        construction used from this run on gives 0.137 for w/e 19 Dec.)
#   AND THE TWO THAT IMPROVED DID SO INSIDE THE WEEK WHILE THE WEEK ENDED WITH
#   A NEW STOPPAGE.  By 27 December Nord-Kivu's follow-up had fallen from
#   77.4 % to 65.4 % and the Beni posts were abandoned.  A nowcast keyed to
#   26 December has to carry both the in-week recovery and the end-of-week
#   collapse, and they genuinely cancel.
#
#   CASES: MEDIAN 0.385 HELD, band 0.232-0.660 -> 0.232-0.670.
#     WHAT ARGUED FOR RAISING IT:
#       * CONTACT FOLLOW-UP RECOVERED about three points like-for-like, and
#         BENI'S OWN RATE ROSE 63.3 % -> 71.6 %.
#       * 24-HOUR ISOLATION OF INVESTIGATED SUSPECTS ROSE 48.6 % -> 59.7 %
#         (WHO AFRO weeks 49 and 50), the largest one-week gain recorded here,
#         and 82.0 % of validated suspects were investigated on the anchor day
#         against 79.6 % a week earlier.
#       * THE ALERT PIPELINE GREW 2.6 % THROUGH CHRISTMAS.
#       * *** THE HARMONISATION ITSELF IS EVIDENCE FOR A HIGHER REPORTING RATE,
#         AND THIS IS A GENUINELY NEW ARGUMENT.  Thirty-three cases in two
#         zones that had been carried at a sixth and a quarter of their true
#         value were BOOKED.  Cases that eventually arrive are LATE REPORTS,
#         not never-reports; they belong to deliverable 5, not here.  Every
#         such event moves mass from "never reported" to "reported late" and
#         therefore RAISES this deliverable's quantity.
#       * epiforecasts' `p_drc_national` MOVED UP AGAIN, median 0.5647 ->
#         0.588, 90 % 0.387-0.812, 30 % 0.525-0.636.
#     WHAT ARGUED FOR CUTTING IT:
#       * NORD-KIVU'S POOLED NEW-SAMPLE POSITIVITY ROSE AGAIN, 13.7 % -> 16.9 %,
#         ON A SMALLER SAMPLE COUNT (1,057 against 1,186).  Two consecutive
#         rises on falling volume is what a net losing ground looks like.
#       * THE POST-MORTEM SHARE OF CASES ROSE AGAIN, 37.0 % -> 37.7 % on the
#         incidence basis.  WHO AFRO constructs the identical indicator and
#         calls a rise in it "A DETERIORATION OF CASE DETECTION THAT IS
#         INDEPENDENT OF THE QUALITY OF CARE IN TREATMENT CENTRES".
#       * THE COMPOSITION EFFECT CONTINUED: epiforecasts fits Nord-Kivu's
#         relative ascertainment at 90 % 0.64-1.04 against Ituri's 0.78-1.16,
#         and Nord-Kivu's share of incidence went 67.2 % -> 69.6 %.
#       * THE SURVEILLANCE ENVIRONMENT AT THE END OF THE WINDOW IS THE WORST
#         IT HAS BEEN: posts abandoned at Mavivi, Oicha and Katsana; 300+
#         workers out in Nizi; Mutwanga's follow-up at 45.9 %; Beni holding
#         1,567 contacts lost or never seen; vaccination stopped in two
#         provinces; eight Ituri zones with suspended activities.
#       * IRC, 16 December: APPROXIMATELY 45 % OF SURVEYED HOUSEHOLDS DELAY OR
#         AVOID CARE OUT OF FEAR - still the only care-seeking survey figure
#         that exists for this outbreak.
#     *** AND A NEW EXTERNAL BRACKET ARRIVED THAT SITS ALMOST EXACTLY ON 0.385.
#     The US CDC Center for Forecasting and Outbreak Analytics technical brief
#     (updated 24 November) finds that 76 % OF ACCEPTED TRAJECTORIES HAD
#     OVERALL DETECTION OF 20-40 %, and Africa CDC said in August that "an
#     estimated 30-40 % of cases are detected".  0.385 IS AT THE TOP OF THE
#     BAND CDC CALLS MOST LIKELY AND INSIDE AFRICA CDC'S RANGE.  For eight runs
#     this file's case median had no independent bracket from below; it now has
#     two, and they agree with it.
#     THE BAND IS WIDENED UPWARD ONLY (hi90 0.660 -> 0.670) because the model
#     evidence is the thing that moved and it moved up: epiforecasts'
#     `p_drc_national` median of 0.588 and its 30 % CrI lower bound of 0.525
#     both need to sit inside the published distribution rather than outside
#     it.  Its onset-curve "median modelled ascertainment" is a different and
#     lower quantity, 90 % 0.270-0.542 and 30 % 0.364-0.431, which brackets
#     0.385 almost exactly.  THE SAME MODEL STILL SUPPORTS TWO READINGS THAT
#     DIFFER BY 0.20, and this run sits on the lower one while widening the
#     tail toward the higher one.
#     THE HISTORICAL ANCHORS ARE UNCHANGED AND STILL UNCOMFORTABLE: Bundibugyo
#     2007 implies a reporting rate near 0.79-0.85 and the 2018-2020 Nord-Kivu
#     comparators are EWARS sensitivity 84.6 % and a Bayesian reconstruction
#     with a fitted multiplier of 1.00.  THE ZONE-LEVEL EWARS FIGURES REMAIN
#     THE WARNING RATHER THAN THE REASSURANCE: 94.8 % in Beni but 64.3 % IN
#     OICHA AND 54.9 % IN MUTWANGA - and Oicha accelerated 40 % this week while
#     Mutwanga's follow-up halved.
#
#   DEATHS: MEDIAN 0.510 HELD, band 0.330-0.785 -> 0.325-0.785.
#     THE COMMUNITY SHARE OF DEATHS FELL, 64.5 % -> 61.3 %, which is the one
#     clearly favourable death-detection signal of the week: proportionally
#     more deaths occurred in treatment centres, where they are counted
#     promptly and completely, and fewer were found as corpses.  WHO's
#     Director-General's "six in ten deaths occur outside treatment centres"
#     now matches the INSP split almost exactly (0.613).
#     AGAINST THAT: epiforecasts' `death_confirmation` MOVED DOWN, 90 %
#     0.265-0.680 -> 0.251-0.651 and 30 % 0.380-0.474 -> 0.364-0.460.
#     Composing it with `death_ascertainment` at their 30 % midpoints gives a
#     death reporting fraction near 0.36, WELL BELOW this run's 0.510, and the
#     lo90 is widened 0.330 -> 0.325 to carry that reading.  (`death_
#     ascertainment` itself remains PRIOR-DOMINATED - its posterior 90 % of
#     0.795-0.950 is essentially its Normal(logit(0.9), 0.5) prior - and the
#     correction made two runs ago stands: it is not used as evidence.)
#     TWO OPERATIONAL FACTS CUT THE OTHER WAY AND ARE WHY THE MEDIAN DOES NOT
#     MOVE DOWN: Tshopo swabbed 2 of 14 bodies on 13 December because families
#     refused, and MSF reports that nearly two thirds of deaths in the Butembo
#     area occur in communities rather than treatment centres.
#
#   SIGNALS THAT COULD NOT BE ASSESSED, unchanged from last run and worth
#   repeating because the list has not shortened: THE PROPORTION OF NEW
#   CONFIRMED CASES ARISING AMONG REGISTERED CONTACTS IS NOT PUBLISHED BY
#   ANYONE for the current period - the most recent figure of any kind is WHO's
#   "only 8-16 % over six epi weeks" in RRA v5 and CDC's "15-20 % as of
#   12 July" - and it is the single most informative missing indicator; no
#   national count of contacts lost to follow-up is published (only the Beni
#   and Mutwanga zone figures used above); NO SEROSURVEY AND NO CAPTURE-
#   RECAPTURE STUDY EXISTS FOR THIS OUTBREAK (searched: Europe PMC,
#   2026-05-01 to 2026-12-29, 117 hits, none of them an infection-prevalence
#   survey); and no line list with onset dates is published by INSP itself.
#
#   *** THE COHERENCE CONSTRAINT, AND THIS WEEK IT IS BRACKETED MORE TIGHTLY
#   *** THAN IT HAS EVER BEEN.  With medians (r_c, r_d) the implied TRUE
#   case-fatality ratio is
#       (D/r_d) / (C/r_c) = reported CFR x (r_c / r_d),
#   so the deaths/cases reporting-rate RATIO is exactly the factor by which
#   this run says the true CFR sits below the reported one.  THE SEQUENCE OF
#   THAT RATIO ACROSS RUNS IS 1.671 -> 1.646 -> 1.570 -> 1.488 -> 1.444 ->
#   1.397 -> 1.338 -> 1.329 -> 1.325 -> 1.325, i.e. IT HAS STOPPED NARROWING
#   after nine consecutive falls, because both medians are held.  That is the
#   right behaviour: the ratio narrowed while the evidence was moving in one
#   direction and it stops when the evidence splits.
#   The reported CFR rose 0.5018 -> 0.5052, so the implied true CFR rises to
#   about 0.3813.
#   *** IT IS STILL BRACKETED FROM BOTH SIDES, AND THE GAP TO THE UPPER
#   *** BRACKET HAS NARROWED AGAIN: ABOVE the only BDBV clinical estimate that
#   exists (Bundibugyo 2007 adjusted CFR 31.4 %, 95 % CrI 21.8-42.8, falling to
#   25.1 % post-intervention) and BELOW epiforecasts' structural CFR of 0.5195
#   (90 % 0.40-0.62).  The gap to epiforecasts' 90 % LOWER bound has gone
#   0.031 -> 0.023 -> 0.019.
#   WHAT WOULD CLOSE IT COMPLETELY, stated plainly: either case reporting is
#   higher than 0.385, or death reporting is lower than 0.510, or the
#   structural CFR is at the bottom of its interval.  Note also that
#   epiforecasts publishes a DELAY-CORRECTED CONFIRMED CFR of 48.3 % (90 %
#   45.3-51.2 %), a different quantity, consistent with the reported 50.5 %;
#   AND THE WHO DIRECTOR-GENERAL'S 20 DECEMBER STATEMENT - "with timely care,
#   survival rates can reach 80 %", i.e. a CFR near 20 % - IS A FOURTH
#   BENCHMARK, the lowest of all, and it is a statement about care under good
#   conditions rather than about this outbreak's average.
# ===========================================================================
# 7. DELIVERABLE 5 - LATE REPORTING (recent-week backfill)
# ===========================================================================
# THE TWO-BASIS TRAP, restated because it determines the answer, and this week
# it is MEASURED rather than argued:
#   (a) REPORT-DATE BASIS.  Right-truncation of a COMPLETED week is ~zero,
#       BUT IT IS NOT EXACTLY ZERO AND THIS WEEK PROVES IT IN THE OTHER
#       DIRECTION: the anchor window contained 34 CASES AND 18 DEATHS OF
#       RESTATEMENT (section 1).  Those are RETROSPECTIVE ADDITIONS TO EARLIER
#       COHORTS, not late reports of the anchor week, so they belong to
#       deliverable 1's level and to this deliverable's PRIOR cohorts, not to
#       the cohort measured here.  The INSP series by report date remains a
#       running sum that only moves forward.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for.  It IS right-truncated, severely.
# The cohort is the cases (by onset) and deaths (by date of death) in the seven
# days ending 26 December THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED -
# never-reported cases are not in the denominator, so this deliverable is pure
# delay.  THE TWO BASES ARE DIFFERENT OBJECTS AND DELIVERABLES 1 AND 5 DO NOT
# SHARE A CORRECTION.
#
# THE METHOD IS THE ONE ESTABLISHED LAST RUN - a mix-adjusted chain ladder on
# the hub's self-versioning triangle - RE-RUN ON THE NEW VINTAGE.  What changes
# is the inputs, and three of them changed materially.
#
# (1) THE CHAIN LADDER ON THE 13-VINTAGE TRIANGLE (section 2d), 0.55 weight
#     (was 0.60).  Volume-weighted development factors 3.1036, 1.2605, 1.0565,
#     1.0291, 1.0139, 1.0092, 1.0034 give an ultimate-to-+1d factor of 4.3671
#     and national completions
#       0.2290, 0.7107, 0.8958, 0.9464, 0.9740.
#     *** AND THE MIX ADJUSTMENT IS BIGGER THAN LAST RUN BECAUSE THE PROVINCE
#     GAP WIDENED AND THE MIX SHIFTED FURTHER.  Province chain ladders on the
#     same triangle:
#       ITURI      0.3116, 0.7617, 0.9169, 0.9618, 0.9892
#       NORD-KIVU  0.1626, 0.6504, 0.8650, 0.9203, 0.9526
#     AT ONE DAY ITURI IS 31.2 % COMPLETE AND NORD-KIVU 16.3 %; AT TWENTY-NINE
#     DAYS NORD-KIVU IS STILL ONLY 95.3 % COMPLETE AGAINST ITURI'S 98.9 %.
#     The current cohort's Nord-Kivu share is 0.700 from the hub's own lag-1
#     vintage (91 of 130) and 0.696 from INSP's incident week (286 of 411) -
#     TWO INDEPENDENT DATA SYSTEMS AGREEING TO FOUR THOUSANDTHS.  Standardising
#     the national curve to that mix gives
#       0.2073, 0.6838, 0.8806, 0.9327, 0.9636
#     i.e. a multiplicative adjustment of
MIX_ADJ = [0.9053, 0.9622, 0.9830, 0.9855, 0.9893]
#     THE ADJUSTMENT IS -9.5 % AT wk+0 (against -8.0 % last run) AND -3.8 % AT
#     wk+1 (against -1.6 %).  It is larger and reaches further because
#     Nord-Kivu is now 70 % of the cohort and its backfill curve is slower than
#     last vintage showed.
NK_SHARE_COHORT = 0.700
# (2) epiforecasts' FITTED DELAY, 0.27 weight (was 0.25).
#     Its 18 December build publishes, as a direct quantity, the "share of
#     eventual reports arriving within 7 days (median onset date)": 90 % CrI
#     0.518-0.583, 30 % CrI 0.544-0.560.  THE 30 % MIDPOINT, 0.552, IS USED AS
#     A SINGLE ANCHOR and a gamma body with the line-list's own coefficient of
#     variation (0.82) plus a 5 % exponential tail of mean 40 days is solved to
#     reproduce it exactly: mean 7.57 days, F(7) = 0.5522.  Averaging over a
#     uniform onset week gives cohort completions of
#       0.2762, 0.7175, 0.8926, 0.9511, 0.9711.
#     THE WEIGHT RISES because this is now a PUBLISHED SCALAR rather than a
#     convolution this file performed itself: last run it had to compose an
#     onset-to-report gamma with a report-to-receipt delay at their 30 %
#     midpoints, which involved two of its own choices.  The published
#     "share within 7 days" needs none.
#     IT IS STILL CAPPED AT 0.27 because it measures the filling-in of a
#     published epi-curve raster and INSP STOPPED PRINTING THE SYMPTOM-ONSET
#     EPIDEMIC CURVE around SitRep 189 (18-19 November) - so this estimator is
#     fitting a series its own source no longer publishes, and has been for
#     six weeks.
# (3) THE HUB'S PUBLISHED LINE-LIST DELAYS, 0.18 weight (was 0.15).
#     `auxiliary-data/weekly-reporting-delays-by-province.csv` at as_of
#     2026-12-27 carries 11,905 rows (11,481 last vintage, i.e. a 3.7 % larger
#     sample).  Restricted to onset weeks from 1 November, by province:
#       Nord Kivu  n=1366  median 5  mean 6.19  p75 8  p90 12  share<=7d 0.717
#       Ituri      n=1008  median 5  mean 5.63  p75 8  p90 13  share<=7d 0.730
#       Haut-Uele  n= 148  median 5  mean 5.86  p75 8  p90 11  share<=7d 0.696
#       Tshopo     n=  25  median 5  mean 4.60  p75 7  p90  8  share<=7d 0.880
#     *** THE PROVINCES' CLINICAL DELAY DISTRIBUTIONS ARE ESSENTIALLY
#     IDENTICAL - all four medians are 5 days - WHICH IS THE PROOF THAT THE
#     NORD-KIVU / ITURI GAP IN (1) IS PIPELINE LAG REACHING THE HUB AND NOT A
#     LONGER CLINICAL DELAY.  That is why the mix adjustment is applied to the
#     chain ladder and NOT to this estimator.
#     A gamma-plus-tail mixture fitted to the pooled statistics (median 5,
#     mean 5.95, p75 8, p90 12.5) BY GRID SEARCH gives mean 6.0, cv 0.76, tail
#     weight 0.000 - reproducing median 4.89, mean 6.00, p75 8.15, p90 12.08 -
#     and cohort completions of
#       0.3390, 0.8392, 0.9706, 0.9951, 0.9992.
#     IT IS RIGHT-TRUNCATED BY CONSTRUCTION - the line list can only contain
#     cases already reported - so IT IS AN UPPER BOUND ON SPEED and keeps the
#     smallest weight.  The weight rises three points only because the sample
#     grew and the four provinces now agree.
LATE_WEIGHTS = {"chain_ladder": 0.55, "epiforecasts": 0.27, "line_list": 0.18}
LATE_TARGET_CASES = [0.2496, 0.7209, 0.9000, 0.9489, 0.9720]
#   wk+0  0.55 x 0.2073 + 0.27 x 0.2762 + 0.18 x 0.3390 = 0.2496
#   wk+1  0.55 x 0.6838 + 0.27 x 0.7175 + 0.18 x 0.8392 = 0.7209
#   wk+2  0.55 x 0.8806 + 0.27 x 0.8926 + 0.18 x 0.9706 = 0.9000
#   wk+3  0.55 x 0.9327 + 0.27 x 0.9511 + 0.18 x 0.9951 = 0.9489
#   wk+4  0.55 x 0.9636 + 0.27 x 0.9711 + 0.18 x 0.9992 = 0.9720
# *** WHAT THIS CHANGES FROM LAST RUN: the target was 0.2307, 0.7306, 0.9174,
#     0.9610, 0.9811.  THE NEW ONE IS FASTER AT wk+0 (+1.9 points) AND SLOWER
#     EVERYWHERE AFTER (-1.0 to -1.7 points), i.e. MORE ARRIVES IMMEDIATELY AND
#     MORE DRAGS PAST FOUR WEEKS.  Both legs come from the same source: the
#     chain ladder's tail got heavier because Nord-Kivu, which is now 70 % of
#     the cohort, keeps accruing past 29 days where Ituri does not.
#     THE SHARE STILL MISSING AFTER FOUR WEEKS GOES 1.9 % -> 2.8 %.
#
# *** THE INDEPENDENT CROSS-CHECK NO LONGER AGREES, AND THAT IS DISCLOSED
# *** RATHER THAN SPLIT.  The hub's thirteen models nowcast the anchor onset
#     week at a median-of-medians of 450 (pooled median 458); the as_of
#     2026-12-27 vintage has 130 of them reported.  130/450 = 0.2889, or
#     130/458 = 0.2838, AGAINST THIS RUN'S BLENDED wk+0 TARGET OF 0.2496.
#     LAST RUN THE SAME COMPARISON AGREED TO 0.0024; IT NOW DIFFERS BY 0.034
#     TO 0.039.
#     WHICH IS RIGHT?  THE EVIDENCE IS GENUINELY SPLIT AND BOTH CASES ARE PUT:
#       FOR THE CROWD: on the previous cohort (onset week ending 12 December)
#       the crowd nowcast 475 and the mix-adjusted chain ladder now implies
#       422/0.8806 = 479 - AGREEMENT TO 0.8 %.  The crowd has been right once,
#       recently, on a mature cohort.
#       AGAINST THE CROWD: on the cohort ending 19 December the crowd nowcast
#       441, and that cohort has ALREADY reached 382 at lag 8 days.  441 would
#       require a lag-8 completeness of 0.866 against a historical 0.65-0.78.
#       THE CROWD'S 441 IS ALMOST CERTAINLY TOO LOW, and a crowd that
#       under-nowcasts the denominator necessarily OVER-states the
#       already-reported fraction.
#     THE CHAIN LADDER KEEPS THE LARGEST WEIGHT BUT IS CUT 0.60 -> 0.55, and
#     the spreads below are NOT narrowed, so the crowd's reading sits inside
#     the published interval: at the published wk+0 spread, an already-reported
#     fraction of 0.289 is near the 83rd percentile of
#     1 - `unreported_this_week`, i.e. inside but in the upper tail.
HUB_CROWD_WK0 = HUB_COHORT_OBSERVED / HUB_CROWD_NOWCAST       # 0.2889
#
# *** THE DEATH PROFILE STILL HAS NO DIRECT ANCHOR AND THE RATIOS ARE HELD.
#     SE47's line-list completeness slide ("deces confirmes : 183 vs 226,
#     -19 %", a ratio of 0.810) was the last direct measurement and SE48
#     through SE52 ALL DO NOT EXIST - the deck is twenty-two days stale.  THE
#     HUB PUBLISHES NO DEATHS TARGET AND NO DEATH DELAY DISTRIBUTION, and no
#     death-by-date-of-death series is published by anyone - so any number
#     assigned here is an assumption, and this sentence is the disclosure.
#     The deaths/cases completion ratios are HELD at last run's values:
DEATH_COMPLETION_RATIO = [0.890, 0.930, 0.970, 0.985, 0.993]
#     giving a death target of 0.2221, 0.6704, 0.8730, 0.9347, 0.9652.
#     THE SUPPORTS FOR KEEPING THE DEATH PROFILE FASTER THAN THE CASE ONE:
#     61.3 % of the week's deaths were community deaths confirmed by
#     post-mortem swab and entering the count on the SWAB date; safe-burial
#     teams swab same-day at scale; and post-mortem swab positivity (24.0 % in
#     WHO week 49) runs well above live new-sample positivity.
#     *** AND ONE REASON TO QUESTION IT THIS WEEK, RECORDED RATHER THAN ACTED
#     ON: THE COMMUNITY SHARE FELL 64.5 % -> 61.3 %, so slightly less of the
#     death stream came through the fast post-mortem route.  The effect on the
#     wk+0 ratio would be about -0.5 points, which is inside the spread, so the
#     ratios are held rather than nudged.
#     THE COUNTER-EVIDENCE, carried in the wider spread rather than the centre:
#     Tshopo swabbed 2 OF 14 BODIES on 13 December because families refused,
#     and 38 suspected cases went unisolated there over three days; MSF reports
#     nearly two thirds of Butembo-area deaths occur in communities; and the
#     493 unallocated Ituri deaths are frozen for a fifty-first day.
DELAY = {
    "cases":  {"mean": 7.3, "mean_log_sd": 0.14, "cv": 0.72, "cv_log_sd": 0.10,
               "tail_w": 0.100, "tail_w_sd": 0.040, "tail_mean": 25.0},
    "deaths": {"mean": 8.2, "mean_log_sd": 0.15, "cv": 0.74, "cv_log_sd": 0.12,
               "tail_w": 0.110, "tail_w_sd": 0.045, "tail_mean": 25.0},
}
#   THE FOUR CENTRAL PARAMETERS PER METRIC WERE FITTED TO THE FIVE TARGET
#   NUMBERS ABOVE BY GRID SEARCH, NOT CHOSEN: over mean 5.0-13.0 in steps of
#   0.1, cv 0.50-1.20 in steps of 0.02, tail weight 0.000-0.200 in steps of
#   0.005 and tail mean in {25,30,40,50,60,70,85,100,125,150}.
#     cases  mean 7.3 d, cv 0.72, tail weight 0.100, tail mean 25 d
#            (sum of squared error 2.10e-05; fitted 0.2481, 0.7223, 0.9007,
#             0.9521, 0.9696 against the target 0.2496, 0.7209, 0.9000, 0.9489,
#             0.9720)
#     deaths mean 8.2 d, cv 0.74, tail weight 0.110, tail mean 25 d
#            (SSE 3.13e-05; fitted 0.2226, 0.6694, 0.8692, 0.9383, 0.9636
#             against 0.2221, 0.6704, 0.8730, 0.9347, 0.9652)
#   CASES 7.5 -> 7.3 DAYS AND THE TAIL WEIGHT 0.060 -> 0.100.  THE BODY SPEEDS
#   UP AND THE TAIL NEARLY DOUBLES, which is the signature of the mix shift:
#   Nord-Kivu's backfill is not uniformly slower than Ituri's, it is SLOWER TO
#   START AND SLOWER TO FINISH, so putting 70 % weight on it both lowers wk+0
#   relative to the national curve and raises the share still missing at four
#   weeks.  The fitted distribution reproduces that with a faster body and a
#   heavier drag rather than with a uniformly longer mean.
#   *** AND THE FITTED BODY IS VALIDATED AGAINST AN INDEPENDENT NUMBER: the
#   fitted case distribution gives F(7) = 0.5405 against epiforecasts'
#   PUBLISHED 0.518-0.583 (90 % CrI) and 0.544-0.560 (30 %) for the same
#   quantity - INSIDE ITS 90 % INTERVAL AND 2.1 % BELOW THE MIDPOINT OF ITS
#   30 % INTERVAL.  Last run the same comparison was 3.6 % apart, so the
#   agreement improved even though the estimator's weight changed.
#   `mean_log_sd` AND `cv_log_sd` ARE HELD.  BOTH TAIL-WEIGHT SPREADS RISE -
#   cases 0.030 -> 0.040 and deaths 0.040 -> 0.045 - AND THE REASON IS
#   SPECIFIC: the quantity least well known in this deliverable is now how much
#   of the NORD-KIVU stream drags, because Nord-Kivu is 70 % of the cohort and
#   its own chain ladder is still only 95.3 % complete at twenty-nine days
#   against Ituri's 98.9 %.  A heavier tail with a wider spread is the honest
#   representation of a cohort dominated by the slower province.
#   THE SPREADS ARE NOT NARROWED ANYWHERE, because the three estimators
#   DISAGREE MORE THAN EVER AT wk+0 (0.2073 to 0.3390, a range of 0.132) AND
#   the independent crowd cross-check now sits 0.034-0.039 ABOVE the blend
#   where last run it sat 0.0024 below it.  wk+0 is the quantity the spec
#   publishes as `unreported_this_week` and it is the least certain number in
#   this file.
#   SIGNALS THAT COULD NOT BE ASSESSED: no DRC line list with onset dates is
#   published by INSP itself, and INSP HAS STOPPED PRINTING THE ONSET EPIDEMIC
#   CURVE since ~SitRep 189, so the hub's line list and target data are the ONLY
#   current onset-date sources and two of this run's three estimators ultimately
#   rest on them; the hub IMPUTES missing onset dates from a generalised-gamma
#   fit, so the delay file (11,905 rows) and the target series are NOT drawn
#   from the same case set; no current laboratory turnaround figure is
#   published anywhere, though this run at least has a direct backlog
#   observation for the first time (Nord-Kivu 26 samples pending on
#   23 December and 38 on 24 December, cleared to 2 by 25 December - i.e. a
#   TWO-DAY laboratory backlog, which is fast); and the split between REFUSAL
#   (permanent loss, deliverable 4) and DEFERRAL (recoverable delay, here) is
#   still made from the burial tables' own wording, which does not separate
#   them.
#   TWO ITEMS BELONG SQUARELY BETWEEN THE TWO DELIVERABLES AND ARE IN NEITHER:
#   WHO's RRA v5 records that probable deaths, including ones that occurred
#   before the outbreak was declared, "are undergoing detailed Ministry of
#   Health validation; this inclusion could increase the reported CFR"; and WHO
#   AFRO SitRep 31 records that the national data-management pillar "began
#   harmonizing and reconciling data with Ituri and Tshopo provinces".  BOTH
#   ARE KNOWN, BOUNDED, DELIBERATELY-DELAYED COHORTS OF UNKNOWN SIZE AND
#   TIMING, outside the seven-day cohort measured here and not permanent
#   losses, so they are carried in `RESTATE_EVENT_P`, in `RATIO_MAX` and in the
#   Numbers upper tail instead.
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

    print("WEEK GRID: Sunday-Saturday (unchanged); SitReps N-0220..N-0226 ALL"
          " published, one per data date, no gaps, straight through Christmas;"
          " N-0227 (27 Dec) exists off-index; N-0228 does not exist")
    print("anchor %s: %d cases / %d deaths | anchor week new: %d / %d REPORTED"
          " = %d / %d INCIDENT + %d / %d RESTATEMENT"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"], WK_CASES,
             WK_DEATHS, WK_CASES_INCIDENT, WK_DEATHS_INCIDENT,
             RESTATE_CASES, RESTATE_DEATHS))
    print("  reported CFR %.4f (INSP printed 50,5 %%); anchor-week death/case"
          " ratio %.4f reported / %.4f incident against a 17-week geometric"
          " mean of %.4f (%.2f sd)"
          % (ANCHOR["deaths"] / float(ANCHOR["cases"]),
             WK_DEATHS / float(WK_CASES),
             WK_DEATHS_INCIDENT / float(WK_CASES_INCIDENT), _ratio_geomean(),
             (math.log(WK_DEATHS / float(WK_CASES)) - math.log(_ratio_geomean()))
             / 0.0918))
    print("  THE RESTATEMENT, LOCATED EXACTLY: Kayna 3/2 -> 20/7 and Alimbongo"
          " 6/4 -> 22/13 on 26 Dec with both 24h columns at ZERO and the"
          " harmonisation DECLARED in N-0226's faits saillants (+%d/+%d);"
          " Bunia +1 case silent on 26 Dec; Bunia/Komanda/Nizi/Rwampara"
          " +%d deaths silent on 24 Dec"
          % (RESTATE_HARMONISED[0], RESTATE_HARMONISED[1],
             RESTATE_SILENT_DEATHS))
    print("  CROSS-CHECKS, each a lagged mirror of a different day of this"
          " chain: OCHA 23 Dec = N-0220 (13,709/6,879); ECDC 23 Dec = N-0221"
          " (13,759/6,917); Africa CDC 24 Dec = N-0222 (13,828/6,955);"
          " US CDC 28 Dec = N-0225 (14,001/7,066).  Non-DRC block frozen at"
          " 31/4 for a fourth week.")
    print("  DAILY CHAIN: cases %s (stated 24h %s; the 26 Dec gap of +34 is the"
          " harmonisation)"
          % (DAILY_CASES_ANCHOR_WEEK, DAILY_CASES_STATED))
    print("    NO CHRISTMAS CLIFF: 25 Dec printed %d and 26 Dec %d against an"
          " incident week mean of %.1f (range 47-72); 27 Dec printed %d"
          % (CHRISTMAS_DAY_CASES, BOXING_DAY_CASES, WEEK_MEAN_INCIDENT,
             PLUS1_DAY1[0]))
    print("  GEOGRAPHY: Nord-Kivu %+d/%+d (%.1f %% of cases, %.1f %% of deaths;"
          " %+d/%+d = %.1f %% net of the harmonisation), Ituri %+d/%+d,"
          " Haut-Uele %+d/%+d, Tshopo %+d/%+d (RESTARTED), all others ZERO"
          % (PROV_NEW["Nord-Kivu"][0], PROV_NEW["Nord-Kivu"][1],
             100.0 * PROV_NEW["Nord-Kivu"][0] / WK_CASES,
             100.0 * PROV_NEW["Nord-Kivu"][1] / WK_DEATHS,
             NK_NEW_INCIDENT[0], NK_NEW_INCIDENT[1],
             100.0 * NK_NEW_INCIDENT[0] / WK_CASES_INCIDENT,
             PROV_NEW["Ituri"][0], PROV_NEW["Ituri"][1],
             PROV_NEW["Haut-Uele"][0], PROV_NEW["Haut-Uele"][1],
             PROV_NEW["Tshopo"][0], PROV_NEW["Tshopo"][1]))
    print("    BENI alone %+d cases / %+d deaths (%.1f %% / %.1f %% of the"
          " incident week, cumulative CFR %.3f); OICHA %+d (+40 %%);"
          " MUTWANGA (the Mpondwe border zone) %+d cases / %+d deaths with its"
          " case count FROZEN from 24 Dec and follow-up at 45.9 %%"
          % (BENI_NEW[0], BENI_NEW[1],
             100.0 * BENI_NEW[0] / WK_CASES_INCIDENT,
             100.0 * BENI_NEW[1] / WK_DEATHS_INCIDENT, 1044 / 1595.0,
             OICHA_NEW[0], MUTWANGA_NEW[0], MUTWANGA_NEW[1]))
    print("    Kasindi corridor %d cases (%.1f %% of the incident week,"
          " %.1f/day against %.1f/day) while the incident NATION FELL %.1f %%;"
          " Uganda-facing Ituri %d; Haut-Uele %d; Tshopo %d; CAR-facing %d;"
          " Rwanda-facing %d; Sud-Kivu %d; Rwanda AXIS %d (was %d)"
          % (CORRIDOR_NEW, 100.0 * CORRIDOR_SHARE, CORRIDOR_PER_DAY,
             PREV_CORRIDOR_PER_DAY,
             100.0 * (1.0 - WK_CASES_INCIDENT / 426.0),
             UGANDA_FACING_NEW, SOUTH_SUDAN_FACING_NEW, CONGO_FACING_NEW,
             CAR_FACING_NEW, RWANDA_FACING_NEW, BURUNDI_FACING_NEW,
             RWANDA_AXIS_NEW, PREV_RWANDA_AXIS_NEW))
    print("    zones affected %d/%d - UNCHANGED on all eight days, FIFTH week"
          " with no new zone; the 42-day count was last published as %d on %s;"
          " Nord-Ubangi at day %d (CLEARED, as the previous run forecast);"
          " %d of 8 provinces past 42 days"
          % (ZONES_AFFECTED[0], ZONES_AFFECTED[1],
             ZONES_42_DAYS_LAST_PUBLISHED[0], ZONES_42_DAYS_LAST_PUBLISHED[1],
             NORD_UBANGI_DAYS_AT_ANCHOR, PROVINCES_PAST_42D))
    print("  SURVEILLANCE - TWO INDICATORS BETTER, TWO WORSE:")
    print("    Nord-Kivu analysed %d samples with POOLED new-sample positivity"
          " %.4f (was %.4f) - WORSE; Ituri %.4f (was %.4f) - flat.  Lab backlog"
          " 26 then 38 samples on 23-24 Dec, cleared to 2 by 25 Dec."
          % (sum(NK_SAMPLES_ANALYSED), NK_POSITIVITY_POOLED,
             PREV_NK_POSITIVITY_POOLED, ITURI_POSITIVITY_POOLED,
             PREV_ITURI_POSITIVITY_POOLED))
    print("    follow-up %.3f over the five comparable days (was %.3f) -"
          " BETTER, and %.3f like-for-like on the anchor day; post-mortem"
          " share of incident cases %.3f (was %.3f) - WORSE; community share"
          " of deaths %.3f (was %.3f) - BETTER; alerts verified %.0f/day"
          " (was %.0f) - BETTER"
          % (FOLLOWUP_MEAN, PREV_FOLLOWUP_MEAN, FOLLOWUP_LIKE_FOR_LIKE,
             POSTMORTEM_SHARE_OF_CASES, PREV_POSTMORTEM_SHARE,
             COMMUNITY_SHARE, PREV_COMMUNITY_SHARE,
             ALERTS_MEAN, PREV_ALERTS_MEAN))
    print("    *** THE STOPPAGE RESTARTED ON %s: the Mavivi, Oicha and Katsana"
          " posts are ABANDONED (Radio Okapi, 28 Dec), 300+ workers are out in"
          " Nizi, and Nord-Kivu follow-up fell %.3f -> %.3f between 26 and"
          " 27 December."
          % (STRIKE_RESTART_DATE, NK_FOLLOWUP_26_DEC, NK_FOLLOWUP_27_DEC))
    print("    SUNDAY EFFECT re-measured a fifth time: %s -> mean %.3f"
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
    print("  TREND_BAND recomputed = %.4f (was 0.0263)" % TREND_BAND)
    print("  PREVIOUS RUNS SCORED - THE BEST WEEK THIS SERIES HAS HAD ON THE"
          " REPORTED BASIS (incident ratios in brackets):")
    for run, d in PREV_SCORED.items():
        print("    %-32s cases %d->%d (%.3f) [%.3f]  deaths %d->%d (%.3f) [%.3f]"
              % (run, d["cases"][0], d["cases"][1],
                 d["cases"][1] / float(d["cases"][0]),
                 WK_CASES_INCIDENT / float(d["cases"][0]),
                 d["deaths"][0], d["deaths"][1],
                 d["deaths"][1] / float(d["deaths"][0]),
                 WK_DEATHS_INCIDENT / float(d["deaths"][0])))
    print("    the 2026-12-22 +1 landed at the %.0fth percentile on cases and"
          " the %.0fth on deaths of its own published distribution"
          % (100 * PREV_SCORED_PERCENTILE["cases"],
             100 * PREV_SCORED_PERCENTILE["deaths"]))
    print("    EXTERNAL MODELS SCORED: epiforecasts (old build, Sunday grid)"
          " %.1f -> %d (%.3f); epiforecasts (NEW build, Friday grid) %.0f -> %d"
          " (%.3f); hub %.1f -> %d (%.3f)"
          % (EPIFORECASTS_SCORED["cases_sunday_grid"][0],
             EPIFORECASTS_SCORED["cases_sunday_grid"][1],
             EPIFORECASTS_SCORED["cases_sunday_grid"][1]
             / EPIFORECASTS_SCORED["cases_sunday_grid"][0],
             EPIFORECASTS_SCORED["cases_friday_grid_new_build"][0],
             EPIFORECASTS_SCORED["cases_friday_grid_new_build"][1],
             EPIFORECASTS_SCORED["cases_friday_grid_new_build"][1]
             / EPIFORECASTS_SCORED["cases_friday_grid_new_build"][0],
             HUB_SCORED["cases"][0], HUB_SCORED["cases"][1],
             HUB_SCORED["cases"][1] / HUB_SCORED["cases"][0]))
    _ln = [math.log(x) for x in CALIB_RATIOS]
    _mu = sum(_ln) / len(_ln)
    _sd = math.sqrt(sum((x - _mu) ** 2 for x in _ln) / (len(_ln) - 1))
    print("    calibration over %d +1 case pairs: geometric mean %.4f, log-sd"
          " %.4f (model implied %.4f at TAU_DRIFT %.3f) - MODEL %.0f %% WIDER,"
          " HELD not cut: the record does not yet contain the restatement"
          " process"
          % (len(CALIB_RATIOS), math.exp(_mu), _sd,
             math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2 + TAU_DRIFT ** 2),
             TAU_DRIFT,
             100.0 * (math.sqrt(1.0 / NB_SIZE_CASES + SIGMA_LEVEL ** 2
                                + TAU_DRIFT ** 2) / _sd - 1.0)))
    _lnd = [math.log(x) for x in CALIB_RATIOS_DEATHS]
    print("    +1 DEATH pairs %s - geometric mean %.3f"
          % (", ".join("%.3f" % r for r in CALIB_RATIOS_DEATHS),
             math.exp(sum(_lnd) / len(_lnd))))
    print("  LAST RUN'S NINE CANDIDATES, SCORED ON BOTH BASES - THE ORDER IS"
          " NEARLY REVERSED (reported %d / incident %d):"
          % (WK_CASES, WK_CASES_INCIDENT))
    for k, (v, rr, ri) in sorted(LAST_RUN_CANDIDATE_SCORES.items(),
                                 key=lambda kv: abs(math.log(kv[1][1]))):
        print("    %-13s %6.1f   reported %.3f (%+.1f %%)   incident %.3f"
              " (%+.1f %%)" % (k, v, rr, 100 * (rr - 1), ri, 100 * (ri - 1)))
    print("  candidates cases (ALL ON THE INCIDENCE SERIES): %s"
          % ", ".join("%s %.1f@%.2f" % (k, v, CAND_WEIGHTS[k])
                      for k, v in _CANDS.items()))
    print("  +1 LATENT path %.1f  (blend %.1f, surveillance shade %.3f,"
          " MU_DRIFT %+.5f = x%.4f, measured incidence-to-incidence)"
          % (PLUS1_LATENT, _blend, SHADE_SURVEILLANCE, MU_DRIFT,
             math.exp(MU_DRIFT)))
    print("  REPORTED-COUNT MULTIPLIERS %s (sd %s)"
          % (["%.4f" % v for v in HOLIDAY_SHADE], HOLIDAY_SHADE_SD))
    print("    = BASIS_SHADE %.4f (411/445, the one-off conversion from the"
          " restatement-inflated anchor, applied at ALL FOUR horizons so it"
          " cancels out of growth) x RESTATE_UPLIFT %.4f (= 1 + %.2f x %d /"
          " %.1f) x holiday %s.  Latent level untouched; NO STRIKE_CATCHUP"
          " this run."
          % (BASIS_SHADE, RESTATE_UPLIFT, RESTATE_EVENT_P, RESTATE_CASES,
             PLUS1_LATENT, HOLIDAY_SHADE_BASE))
    print("  +1 central REPORTED cases %.1f = %.1f/day; THE FIRST DAY OF THE"
          " +1 WEEK IS ALREADY OBSERVED AND PRINTED %d (N-0227, 27 Dec)"
          % (PLUS1_REPORTED * HOLIDAY_SHADE_BASE[0],
             PLUS1_REPORTED * HOLIDAY_SHADE_BASE[0] / 7.0, PLUS1_DAY1[0]))
    print("  +1 central deaths %.1f  (death blend %.1f incident, uplift %.4f,"
          " RATIO_0 %.4f on base %.1f; 4wk incident ratio of totals %.4f,"
          " anchor week %.4f reported / %.4f incident, 17wk geomean %.4f)"
          % (RATIO_0 * _base1, _death_blend, _death_uplift, RATIO_0, _base1,
             RATIO_4WK_OF_TOTALS, WK_DEATHS / float(WK_CASES),
             WK_DEATHS_INCIDENT / float(WK_CASES_INCIDENT), _ratio_geomean()))
    print("  published model: %s" % PUBLISHED_MODEL_TAG)
    print("    R_T %.4f (draws) / %.4f (stream), P(Rt>1) %.3f / %.3f, growth"
          " %+.4f/day = %+.2f %%/week, structural CFR %.4f (90 %% %.2f-%.2f)"
          % (PUBLISHED_MODEL_RT, PUBLISHED_MODEL_RT_STREAM,
             PUBLISHED_MODEL_P_RT_GT1, PUBLISHED_MODEL_P_RT_GT1_STREAM,
             PUBLISHED_MODEL_GROWTH_PER_DAY,
             100 * PUBLISHED_MODEL_GROWTH_PER_WEEK, PUBLISHED_MODEL_CFR,
             PUBLISHED_MODEL_CFR_90[0], PUBLISHED_MODEL_CFR_90[1]))
    print("    six consecutive falls in R_T: 1.0884 1.0649 1.0454 0.9705"
          " -> %.4f; its own summary is '0 of 8 provinces are more likely than"
          " not to be growing'" % PUBLISHED_MODEL_RT)
    print("    weekly increments cases %s / deaths %s (FRIDAY-anchored grid)"
          % (PUBLISHED_MODEL_PATH_CASES, PUBLISHED_MODEL_PATH_DEATHS))
    print("    province P(R>1): %s"
          % ", ".join("%s %.2f" % (k, v)
                      for k, v in PUBLISHED_PROV_P_GROWING.items()))
    print("  hub: round %s CLOSED, %d submissions from %d teams, as_of"
          " 2026-12-27, THIRTEEN vintages; NO OFFICIAL ENSEMBLE EXISTS - this"
          " is an equal-weight pooling"
          % (HUB_ROUND, HUB_N_MODELS, HUB_N_TEAMS))
    print("    pooled onset medians %s (no +4 target exists); onset->report"
          " %.4f on EIGHT mature weeks -> candidate %.1f"
          % (HUB_POOLED, HUB_ONSET_TO_REPORT, CAND_HUB))
    print("    its five R_t submissions for w/e 26 Dec: %s - median %.4f,"
          " median P(R>1) %.3f (P DERIVED, not published)"
          % (", ".join("%s %.4f (P>1 %.3f)" % (k, v[0], v[1])
                       for k, v in HUB_RT.items()),
             HUB_RT_MEDIAN, HUB_RT_P_MEDIAN))
    print("    THE TWO R_t CONSENSUSES DIVERGED AGAIN: epiforecasts %+.1f %%/wk"
          " vs hub %+.1f %%/wk vs this file's 17-week slope %+.2f %%/wk"
          % (100 * PUBLISHED_MODEL_GROWTH_PER_WEEK,
             100 * math.log(HUB_RT_MEDIAN) * 7.0 / PUBLISHED_GI_MEAN,
             100 * SLOPE_16["cases"]))
    print("    chain ladder (13 vintages): national %s; Ituri %s; Nord-Kivu %s;"
          " cohort NK share %.3f (hub) / %.3f (INSP)"
          % (HUB_CL_NATIONAL, HUB_CL_ITURI, HUB_CL_NORDKIVU,
             HUB_NK_SHARE_COHORT, CORRIDOR_NEW / float(WK_CASES_INCIDENT)))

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
          " 1.444 1.397 1.338 1.329 1.325 -> %.3f, HELD - the narrowing stops"
          " when the evidence splits)" % (_rd / _rc, _rd / _rc))
    print("\nLATE REPORTING, median cumulative completion by horizon:")
    for m in ("cases", "deaths"):
        tm = lrd[m]["trunc_median"]
        print("  %-6s %s" % (m, " ".join("wk+%d %.3f" % (k, tm[k])
                                         for k in range(5))))
        _rr = REPORTING_RATE[m][0]
        print("         implied share of the cohort's TRUE %s reported by +4 ="
              " %.3f x %.3f = %.3f" % (m, _rr, tm[4], _rr * tm[4]))
    print("  HUB CROWD CROSS-CHECK at wk+0: %d reported / %.0f crowd nowcast"
          " = %.4f (or %.4f on the pooled %.0f) AGAINST THIS RUN'S %.4f - a"
          " gap of %.3f, where last run the same comparison agreed to 0.0024."
          "  DISCLOSED, NOT SPLIT: the crowd's own previous-cohort nowcast of"
          " 441 is already exceeded at lag 8 days by 382 reported, which would"
          " require a lag-8 completeness of 0.866 against a historical"
          " 0.65-0.78."
          % (HUB_COHORT_OBSERVED, HUB_CROWD_NOWCAST, HUB_CROWD_WK0,
             HUB_COHORT_OBSERVED / HUB_CROWD_NOWCAST_POOLED,
             HUB_CROWD_NOWCAST_POOLED, lrd["cases"]["trunc_median"][0],
             HUB_CROWD_WK0 - lrd["cases"]["trunc_median"][0]))


if __name__ == "__main__":
    main()
