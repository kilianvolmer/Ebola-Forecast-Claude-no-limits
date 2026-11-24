#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run of 2026-11-24, anchor Fri 2026-11-20.

Eighteenth weekly run.  Every judgment call in this run is a NAMED PARAMETER
below with the dated evidence it rests on in the comment above it.  The engine
is `bdbv_model.py` (unchanged); this file is nothing but inputs.

    python3 reasoning/code/run_2026_11_24.py        # build the five CSVs
    python3 reasoning/code/validate_2026_11_24.py   # re-check every constraint

*** THE WEEK CONVENTION CHANGES THIS RUN, AND IT IS FORCED BY THE SOURCE.
    SITREP N-0191, THE SATURDAY 21 NOVEMBER REPORT, DOES NOT EXIST.  The daily
    chain stops at N-0190 (data of Friday 20 November, uploaded
    2026-11-22T09:31:35).  insp.cd is live and still publishing - the newest
    post of any kind is 2026-11-23T10:18:37 - so this is a real gap in the
    Ebola series, not site-wide staleness.  `?search=191`, `?search=192` and
    nine direct URL / slug guesses all return nothing.
    FOR SEVENTEEN RUNS THIS SERIES HAS USED SUNDAY-SATURDAY WEEKS.  With no
    Saturday report the choice is between a SIX-DAY anchor week (15-20 Nov,
    386 cases) and a SEVEN-DAY anchor week on a shifted grid.  THIS RUN TAKES
    THE SHIFTED GRID: weeks now run SATURDAY-FRIDAY, and the anchor week is the
    FULLY OBSERVED seven days 14-20 November, every one of which has its own
    published SitRep.  NOTHING IS IMPUTED IN THE ANCHOR.
    The whole weekly history has been RE-COLLECTED on the new grid from twelve
    Friday SitReps read individually (section 1), so the series compared below
    is internally consistent rather than spliced.  The one casualty is the
    week ending 30 October, whose DEATH figure is contaminated at source; it is
    handled in section 1 with INSP's own published weekly numbers and the
    handling is visible in the arithmetic.
    THE GRID SHIFT IS ALSO WHAT THE OUTSIDE IS NOW ON: epiforecasts' newest
    build cuts at 20 November and forecasts weeks ending 27 Nov, 4, 11 and 18
    December - EXACTLY this run's four horizons, with no day-weighted blending
    needed for the first time in the series.

THE ANCHOR WEEK IS 446 CONFIRMED CASES AND 243 CONFIRMED DEATHS.  Three things
define the run.  THE WEEK ENDED WITH A COLLAPSE IN POSITIVITY THAT MAY OR MAY
NOT BE REAL - 13.4 % over the first four days against 7.4 % over the last three
AT A HIGHER DAILY SAMPLE VOLUME.  THE GEOGRAPHY INVERTED AGAIN AND HARDER:
Nord-Kivu overtook Ituri in weekly incidence for the first time in this series
(+195 against +170) and the Uganda-facing Kasindi corridor took 48.7 % of the
week's cases against 33.1 %.  AND THE REPORTING SYSTEM IS VISIBLY FAILING AT
FOUR POINTS AT ONCE - a full "greve seche" in three Nord-Kivu zones since
16 November, a providers' strike at Tchomia, a Bas-Uele dry strike that stopped
a corpse being swabbed, and combat from 21 November that trapped an Ituri
response team in a maternity ward for more than 24 hours.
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
# Reporting calendar: SATURDAY-FRIDAY weeks, week-ending Friday (see the
# docstring - forced by the absence of SitRep N-0191).  Week ending Fri 20 Nov
# 2026 = Sat 14 Nov - Fri 20 Nov.
FORECAST_DATE = "2026-11-24"
ANCHOR_DATE = "2026-11-20"          # end of the week ending Fri 20 Nov
CURRENT_WEEK_ENDING = "2026-11-20"  # the late-reporting cohort week
HORIZON_DATES = ["2026-11-27", "2026-12-04", "2026-12-11", "2026-12-18"]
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
# reporting date, INSP SitReps N-0183..N-0190, each read from its own PDF with
# `pdftotext -layout`.  "stated 24h" is that report's own FAITS SAILLANTS
# headline count; deaths are split (community + intra-CTE) in the source.
#
#  date      SitRep  published  uploaded (GMT)       cum cases cum deaths  stated 24h    samples pos.   f/u
#  Fri 13/11 N-0183  14/11      2026-11-15T22:04:46   11,316     5,532    (left bracket)   485 12.8%   n/a
#  Sat 14/11 N-0184  15/11      2026-11-15T22:11:33   11,376     5,568    +60 / +36(14+22) 634  9.5%  83.1%
#  Sun 15/11 N-0185  16/11      2026-11-17T12:02:31   11,432     5,593    +56 / +25(18+7)  435 12.9%  85.1%
#  Mon 16/11 N-0186  17/11      2026-11-17T19:12:38   11,504     5,630    +72 / +39(20+19) 488 14.8%  81.6%
#  Tue 17/11 N-0187  18/11      2026-11-19T12:29:36   11,613     5,678   +109 / +48(34+14) 668 16.3%  82.6%
#  Wed 18/11 N-0188  19/11      2026-11-19T15:18:04   11,680     5,715    +67 / +37(24+13) 643 10.4%  79.2%
#  Thu 19/11 N-0189  20/11      2026-11-21T09:11:44   11,723     5,752    +43 / +37(22+15) 753  5.7%  85.3%
#  Fri 20/11 N-0190  21/11      2026-11-22T09:31:35   11,762     5,775    +39 / +23(17+6)  625  6.2%  81.2%
#
# FILE NAMES, all under https://insp.cd/wp-content/uploads/2026/11/ :
#   SitRep_N183_13-11-2026_corrige-VF.pdf · SitRep_N184_14-11-2026_VF.pdf
#   SitRep_N185_15-11-2026_VF-2.pdf · SitRep_N186_16-11-2026_VF-1.pdf
#   SitRep_N187_17-11-2026_corrige_VF.pdf · SitRep_N188_18-11-2026_corrige_VF.pdf
#   SitRep_N189_19-11-2026_corrige_VF.pdf
#   SitRep_N190_20-11-2026_corrige_VF-1.pdf   <-- THE ANCHOR
# N-0188 was uploaded a SECOND time on 2026-11-20T16:02:08 as
# `SitRep_N188_18-11-2026_corrige_VF-2.pdf`; the two files are md5-identical
# (0687855566a8b8f4e4708cb62183cdc4), i.e. a re-post, not a revision.
#
# AUDIT OF THE SEVEN DAILY TRANSITIONS 13 - 20 NOVEMBER:
#   * ALL SEVEN CASE TRANSITIONS EQUAL THAT REPORT'S OWN STATED 24h COUNT
#     EXACTLY: 60, 56, 72, 109, 67, 43, 39, summing to 446 = 11,762 - 11,316.
#   * SIX OF SEVEN DEATH TRANSITIONS MATCH.  N-0186 IS THE EXCEPTION and it is
#     the one material defect of the week: it states 39 deaths in 24 hours
#     (20 community + 19 intra-CTE, which do sum to 39) but the national
#     cumulative rises only 5,630 - 5,593 = 37.  THE CAUSE IS TRACED: Tshopo's
#     cumulative deaths were SILENTLY REVISED DOWN from 35 to 33 with no
#     corrective note, having been revised UP from 33 to 35 the day before and
#     back up to 35 the day after.  Tshopo's net over the week is +2 while the
#     daily claims total +4.
#     CONSEQUENCE, AND THE CHOICE MADE: the sum of stated daily deaths is 245;
#     THE CUMULATIVE DIFFERENCE IS 243.  THIS RUN USES 243.  The cumulative
#     series is what every mirror reproduces and what the forecast is scored
#     against; the stated-24h series double-counts two Tshopo deaths.
#   * The eight-province Tableau 1 sums EXACTLY to the stated national
#     cumulative on ALL SEVEN DAYS.
#   * Printed positivity = stated new cases / samples on all seven days.
#   * Tableau 4 contact province rows sum to the stated total and the printed
#     rate = seen/under on all seven days.
#   * Cumulative cured increments equal the stated daily recoveries on all six
#     transitions (3,083 -> 3,240).
#   * Every zone column of Tableau 2 sums EXACTLY to its printed province row in
#     BOTH bracketing reports (N-0184 and N-0190) - verified in section 1b.
#   * THE 493 UNALLOCATED ITURI DEATHS ARE STILL FROZEN.  N-0184 and N-0190 both
#     print Ituri "A ventiler | 0 cases | 493 deaths | NA".  It contributed
#     exactly zero to the anchor week.  493 is 13.0 % of Ituri's 3,791
#     cumulative deaths and 2.0 weeks of national deaths at this week's rate.
#
# THE ANCHOR IS TRIPLE-SOURCED:
#   * UN News, 23 November 2026, gives 11,762 / 5,775 as of 20 November.
#   * epiforecasts/BVDOutbreakSize build `results-3559`, released
#     2026-11-23T23:35Z with `as_of` 2026-11-20, carries cum 11,762 / 5,775.
#   * US CDC "Ebola Outbreak: Current Situation", 23 November version, 11,762 /
#     5,775 as of 20 November.
#   Earlier mirrors reproduce earlier points of the same chain exactly: WHO DON630
#   (published 20 Nov, data to 17 Nov) gives 11,613 / 5,678 = N-0187 exactly;
#   ECDC's 19 November event page gives 11,504 / 5,630 = N-0186 exactly.
#   A FIGURE OF 11,793 / 5,779 CIRCULATED BY ARCHYDE AND CIDRAP ON 22-23 NOVEMBER
#   IS NOT USED: it exceeds N-0190 and could not be traced to any primary
#   document.
CUM_AT_FRI_13_NOV = {"cases": 11316, "deaths": 5532}  # N-0183
CUM_AT_FRI_20_NOV = {"cases": 11762, "deaths": 5775}  # N-0190  <-- THE ANCHOR

WK_CASES = CUM_AT_FRI_20_NOV["cases"] - CUM_AT_FRI_13_NOV["cases"]      # 446
WK_DEATHS = CUM_AT_FRI_20_NOV["deaths"] - CUM_AT_FRI_13_NOV["deaths"]   # 243
ANCHOR = dict(CUM_AT_FRI_20_NOV)
#  -> ANCHOR 11,762 confirmed cases / 5,775 confirmed deaths at Fri 20 Nov 2026,
#     implied CFR 49.10 %, exactly the 49,1 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally and US CDC records
#     suspected cases and deaths as "temporarily excluded from the count pending
#     investigation and data standardization", so confirmed = total on the
#     published basis.

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SATURDAY-FRIDAY, REPORT-DATE BASIS.
# RE-COLLECTED FOR THIS RUN: every Friday cumulative below was read from its own
# SitRep PDF, and the report was identified by the data date printed INSIDE the
# PDF rather than by its filename - which mattered twice (the 23/10 file is
# named "163" but its masthead reads N-0162, and N-0141's title line carries a
# 01/10 typo against an 02/10 report date).
#   28/08 N-0106 5,945/2,862 · 04/09 N-0113 6,522/3,134 · 11/09 N-0120 7,113/3,437
#   18/09 N-0127 7,614/3,676 · 25/09 N-0134 7,989/3,852 · 02/10 N-0141 8,442/4,080
#   09/10 N-0148 8,914/4,315 · 16/10 N-0155 9,415/4,536 · 23/10 N-0162 9,876/4,803
#   30/10 N-0169 10,414/5,372(!) · 06/11 N-0176 10,879/5,302 · 13/11 N-0183 11,316/5,532
#   20/11 N-0190 11,762/5,775
#
# *** THE ONE CONTAMINATED POINT, AND HOW IT IS HANDLED.
#     N-0169 (30 October) IS THE ONLY REPORT IN THE SERIES THAT OMITS THE ITURI
#     "A ventiler" ROW, and its Ituri cumulative deaths carry an explicit
#     asterisk footnoted "Un exercice d'harmonisation des donnees non ventilees
#     a ete realise le 29 octobre 2026 entre le pilier Gestion des donnees et le
#     SGI provincial de l'Ituri."  Ituri's death series is non-monotonic only
#     here - 3,338 (23/10) -> 3,769* (30/10) -> 3,584 (06/11) - and the national
#     CFR spikes to 51.58 % on that day alone against 48.0-48.7 % either side.
#     Differencing across it gives +569 deaths on +538 cases (CFR 105.8 %) and
#     then MINUS 70 deaths the week after.  INSP never republished N-0169.
#     THE CASES ARE UNAFFECTED - the "A ventiler" pool is 0 cases - so only the
#     two DEATH figures need handling.  The fortnight 23/10 -> 06/11 is clean at
#     both ends (both on the "A ventiler = 493" basis) and totals 499 deaths.
#     IT IS SPLIT USING INSP'S OWN PUBLISHED SUNDAY-SATURDAY WEEKLY DEATHS for
#     the two overlapping weeks, 262 (w/e 31 Oct) and 220 (w/e 7 Nov):
#         499 x 262/482 = 271   and   499 x 220/482 = 228.
#     This is the same device the series used for the missing 3 October
#     Saturday: an observed two-week total split by INSP's own published weekly
#     figures, never a free-hand guess.  NO WINDOW USED BELOW STARTS INSIDE THE
#     PAIR, so the split cannot move any four-, six- or eight-week aggregate.
_DEATH_FORTNIGHT_23OCT_06NOV = 499          # 5,302 - 4,803, both clean endpoints
_SPLIT_W = (262.0, 220.0)                   # INSP SE44/SE45 Sun-Sat weekly deaths
_D_3010 = int(round(_DEATH_FORTNIGHT_23OCT_06NOV * _SPLIT_W[0] / sum(_SPLIT_W)))
_D_0611 = _DEATH_FORTNIGHT_23OCT_06NOV - _D_3010      # 271 and 228

WEEKLY_HISTORY = [          # (week_ending Friday, cases, deaths)
    ("2026-09-04", 577, 272),   # 5,945 -> 6,522 / 2,862 -> 3,134
    ("2026-09-11", 591, 303),   # 6,522 -> 7,113 / 3,134 -> 3,437
    ("2026-09-18", 501, 239),   # 7,113 -> 7,614 / 3,437 -> 3,676
    ("2026-09-25", 375, 176),   # 7,614 -> 7,989 / 3,676 -> 3,852
    ("2026-10-02", 453, 228),   # 7,989 -> 8,442 / 3,852 -> 4,080
    ("2026-10-09", 472, 235),   # 8,442 -> 8,914 / 4,080 -> 4,315
    ("2026-10-16", 501, 221),   # 8,914 -> 9,415 / 4,315 -> 4,536
    ("2026-10-23", 461, 267),   # 9,415 -> 9,876 / 4,536 -> 4,803
    ("2026-10-30", 538, _D_3010),   # cases observed; deaths from the split above
    ("2026-11-06", 465, _D_0611),   # cases observed; deaths from the split above
    ("2026-11-13", 437, 230),   # 10,879 -> 11,316 / 5,302 -> 5,532
    ("2026-11-20", 446, 243),   # 11,316 -> 11,762 / 5,532 -> 5,775  <-- ANCHOR WEEK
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
#   cases   4wk -0.06247 (se 0.0263)  6wk -0.02536 (se 0.0166)  8wk -0.00671 (se 0.0110)
#   deaths  4wk -0.03184 (se 0.0373)  6wk -0.00417 (se 0.0228)  8wk +0.00532 (se 0.0125)
# ALL SIX WINDOWS ARE MORE NEGATIVE THAN THEIR SUNDAY-SATURDAY COUNTERPARTS LAST
# WEEK, and five of six are negative outright.  The twelve-week slopes, spanning
# the whole post-peak period, are -1.45 %/wk on cases and -0.52 %/wk on deaths.
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_SE = {m: {w: _loglin(s[-w:])[2] for w in (4, 6, 8)}
            for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
SLOPE_12 = {m: _loglin(s)[0] for m, s in (("cases", CASES_SERIES),
                                          ("deaths", DEATHS_SERIES))}

# ---------------------------------------------------------------------------
# 1b. PROVINCE AND HEALTH-ZONE TABLES, typed from Tableau 1 and Tableau 2 of the
# two bracketing SitReps (N-0184, 14 Nov; N-0190, 20 Nov) and DIFFERENCED BELOW
# RATHER THAN TRANSCRIBED.  (cases, deaths) cumulative.
#
# *** NOTE THE SIX-DAY BASIS.  The zone tables bracket 14 -> 20 November, which
#     is SIX daily transitions, not the seven of the anchor week (which starts
#     at the 13 November cumulative).  The zone deltas therefore sum to 386
#     cases / 207 deaths, NOT to 446 / 243, and the assertions below check
#     exactly that.  Every geographic SHARE quoted in this file is computed on
#     the six-day basis and compared with last week's seven-day shares, which is
#     legitimate because shares are scale-free; no absolute six-day count is
#     ever compared with an absolute seven-day one.
PROV_14_NOV = {"Ituri": (7858, 3715), "Nord-Kivu": (2860, 1590),
               "Haut-Uele": (523, 223), "Tshopo": (107, 33),
               "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
               "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
PROV_20_NOV = {"Ituri": (8028, 3791), "Nord-Kivu": (3055, 1708),
               "Haut-Uele": (542, 234), "Tshopo": (109, 35),
               "Sud-Kivu": (3, 1), "Bas-Uele": (13, 4),
               "Sud-Ubangi": (2, 1), "Nord-Ubangi": (10, 1)}
ZONE_14_NOV = {
    # --- Ituri (28 named zones + the frozen "A ventiler" pool)
    "Adja": (11, 1), "Aru": (25, 7), "Ariwara": (8, 2), "Aungba": (12, 5),
    "Bambu": (220, 50), "Boga": (2, 2), "Bunia": (2090, 754), "Damas": (41, 10),
    "Drodro": (16, 8), "Fataki": (87, 31), "Gethy": (11, 7), "Kambala": (3, 1),
    "Kilo": (43, 16), "Komanda": (195, 121), "Lita": (350, 173), "Logo": (14, 10),
    "Lolwa": (37, 11), "Mahagi": (6, 1), "Mambasa": (158, 84), "Mandima": (625, 313),
    "Mangala": (450, 180), "Mongbwalu": (738, 363), "Nia-Nia": (346, 207),
    "Nizi": (881, 327), "Nyankunde": (142, 46), "Rimba": (29, 7),
    "Rwampara": (1232, 458), "Tchomia": (86, 27), "Ituri-A-ventiler": (0, 493),
    # --- Nord-Kivu (17 zones)
    "Beni": (880, 575), "Biena": (28, 12), "Butembo": (352, 212), "Goma": (1, 0),
    "Kalunguta": (121, 56), "Katwa": (696, 432), "Kayna": (3, 2), "Kyondo": (50, 24),
    "Lubero": (46, 17), "Mabalako": (132, 42), "Alimbongo": (6, 4),
    "Manguredjipa": (16, 5), "Masereka": (55, 17), "Musienene": (169, 86),
    "Mutwanga": (114, 28), "Oicha": (125, 54), "Vuhovi": (66, 24),
    # --- Haut-Uele (8 zones)
    "Boma-Mangbetu": (51, 22), "Dungu": (1, 1), "Gombari": (3, 1),
    "Isiro": (127, 59), "Watsa": (9, 2), "Pawa": (135, 69), "Rungu": (11, 5),
    "Wamba": (186, 64),
    # --- Tshopo (7 zones)
    "Bafwasende": (19, 3), "Kabondo": (29, 5), "Lubunga": (1, 0),
    "Makiso-Kisangani": (40, 16), "Mangobo": (11, 8), "Tshopo-ZS": (6, 0),
    "Wanie-Rukula": (1, 1),
    # --- Sud-Kivu / Bas-Uele / Sud-Ubangi / Nord-Ubangi
    "Miti-Murhesa": (3, 1),
    "Buta": (1, 1), "Viadana": (6, 1), "Dakwa": (1, 0), "Ganga": (5, 2),
    "Bulu": (2, 1),
    "Wapinda": (6, 1), "Yakoma": (4, 0),
}
ZONE_20_NOV = {
    "Adja": (11, 1), "Aru": (27, 7), "Ariwara": (8, 2), "Aungba": (12, 5),
    "Bambu": (220, 50), "Boga": (2, 2), "Bunia": (2141, 772), "Damas": (41, 10),
    "Drodro": (17, 9), "Fataki": (89, 31), "Gethy": (11, 7), "Kambala": (3, 1),
    "Kilo": (44, 16), "Komanda": (196, 124), "Lita": (356, 175), "Logo": (14, 11),
    "Lolwa": (37, 11), "Mahagi": (6, 1), "Mambasa": (172, 96), "Mandima": (666, 332),
    "Mangala": (468, 180), "Mongbwalu": (740, 365), "Nia-Nia": (348, 208),
    "Nizi": (895, 333), "Nyankunde": (145, 47), "Rimba": (29, 7),
    "Rwampara": (1244, 468), "Tchomia": (86, 27), "Ituri-A-ventiler": (0, 493),
    "Beni": (966, 625), "Biena": (31, 12), "Butembo": (361, 219), "Goma": (1, 0),
    "Kalunguta": (128, 65), "Katwa": (703, 442), "Kayna": (3, 2), "Kyondo": (53, 25),
    "Lubero": (46, 17), "Mabalako": (140, 49), "Alimbongo": (6, 4),
    "Manguredjipa": (16, 5), "Masereka": (64, 21), "Musienene": (172, 87),
    "Mutwanga": (139, 42), "Oicha": (158, 69), "Vuhovi": (68, 24),
    "Boma-Mangbetu": (51, 24), "Dungu": (1, 1), "Gombari": (3, 1),
    "Isiro": (129, 62), "Watsa": (12, 2), "Pawa": (142, 72), "Rungu": (11, 6),
    "Wamba": (193, 66),
    "Bafwasende": (19, 3), "Kabondo": (30, 6), "Lubunga": (1, 0),
    "Makiso-Kisangani": (41, 17), "Mangobo": (11, 8), "Tshopo-ZS": (6, 0),
    "Wanie-Rukula": (1, 1),
    "Miti-Murhesa": (3, 1),
    "Buta": (1, 1), "Viadana": (6, 1), "Dakwa": (1, 0), "Ganga": (5, 2),
    "Bulu": (2, 1),
    "Wapinda": (6, 1), "Yakoma": (4, 0),
}
SIXDAY_CASES = CUM_AT_FRI_20_NOV["cases"] - 11376      # 386
SIXDAY_DEATHS = CUM_AT_FRI_20_NOV["deaths"] - 5568     # 207
PROV_NEW = {k: (PROV_20_NOV[k][0] - PROV_14_NOV[k][0],
                PROV_20_NOV[k][1] - PROV_14_NOV[k][1]) for k in PROV_14_NOV}
ZONE_NEW = {k: (ZONE_20_NOV[k][0] - ZONE_14_NOV[k][0],
                ZONE_20_NOV[k][1] - ZONE_14_NOV[k][1]) for k in ZONE_14_NOV}
# The zone tables are COMPLETE, so they must reproduce the six-day window exactly.
assert sum(v[0] for v in PROV_NEW.values()) == SIXDAY_CASES
assert sum(v[1] for v in PROV_NEW.values()) == SIXDAY_DEATHS
assert sum(v[0] for v in ZONE_NEW.values()) == SIXDAY_CASES
assert sum(v[1] for v in ZONE_NEW.values()) == SIXDAY_DEATHS

# The Beni-Butembo-Kasindi axis, i.e. the Nord-Kivu zones on or feeding the road
# to the Ugandan border post at Mpondwe.  Definition unchanged from the previous
# four runs so the share is comparable week to week.
CORRIDOR_ZONES = ["Beni", "Oicha", "Mabalako", "Butembo", "Mutwanga",
                  "Kalunguta", "Lubero", "Musienene", "Biena", "Masereka",
                  "Kyondo", "Vuhovi"]
CORRIDOR_NEW = sum(ZONE_NEW[z][0] for z in CORRIDOR_ZONES)      # 188
CORRIDOR_SHARE = CORRIDOR_NEW / float(SIXDAY_CASES)             # 0.487
PREV_CORRIDOR_SHARE = 151 / 456.0                               # 0.331

# The six Uganda-facing Ituri zones (Lake Albert / West Nile channel).
UGANDA_FACING_ITURI = ["Aru", "Ariwara", "Aungba", "Logo", "Mahagi", "Tchomia"]
UGANDA_FACING_NEW = sum(ZONE_NEW[z][0] for z in UGANDA_FACING_ITURI)   # 2

# ---------------------------------------------------------------------------
# THE SURVEILLANCE PIPELINE, weekly aggregates computed from the dailies above.
# ALL SEVEN DAYS OF THE ANCHOR WEEK ARE OBSERVED, so no scaling is needed.
LAB_SAMPLES_DAILY = [634, 435, 488, 668, 643, 753, 625]    # Sat 14 - Fri 20 Nov
LAB_POSITIVES_DAILY = [60, 56, 72, 109, 67, 43, 39]
FOLLOWUP_DAILY = [83.1, 85.1, 81.6, 82.6, 79.2, 85.3, 81.2]   # % contacts seen
ALERTS_DAILY = [4108, 2755, 4232, 4258, 4495, 4565, 4604]
LAB_SAMPLES_WEEK = sum(LAB_SAMPLES_DAILY)                   # 4,246
LAB_POSITIVITY = sum(LAB_POSITIVES_DAILY) / float(LAB_SAMPLES_WEEK)   # 0.1050
FOLLOWUP_MEAN = sum(FOLLOWUP_DAILY) / 7.0                   # 82.59 %
assert sum(LAB_POSITIVES_DAILY) == WK_CASES
# THE WITHIN-WEEK SPLIT IS THE CENTRAL SURVEILLANCE FACT OF THIS RUN.
FIRST4_POS = sum(LAB_POSITIVES_DAILY[:4]) / float(sum(LAB_SAMPLES_DAILY[:4]))  # 0.1335
LAST3_POS = sum(LAB_POSITIVES_DAILY[-3:]) / float(sum(LAB_SAMPLES_DAILY[-3:])) # 0.0737
LAST3_DAILY_SAMPLES = sum(LAB_SAMPLES_DAILY[-3:]) / 3.0     # 673.7/day
FIRST4_DAILY_SAMPLES = sum(LAB_SAMPLES_DAILY[:4]) / 4.0     # 556.3/day
# Previous week (Sun-Sat 8-14 Nov), as computed by run_2026_11_17.py:
PREV_LAB_SAMPLES, PREV_LAB_POSITIVITY = 4142, 0.1101
PREV_FOLLOWUP_MEAN, PREV_FOLLOWUP_END = 82.11, 83.1

# Community vs intra-CTE split of the week's confirmed deaths, from each day's
# own stated breakdown.  NOTE this sums to the STATED 245, not the cumulative
# 243 - the two-death Tshopo defect lives here - so the share is reported
# against 245 and flagged.
DEATHS_COMMUNITY_DAILY = [14, 18, 20, 34, 24, 22, 17]
DEATHS_CTE_DAILY = [22, 7, 19, 14, 13, 15, 6]
DEATHS_STATED_TOTAL = sum(DEATHS_COMMUNITY_DAILY) + sum(DEATHS_CTE_DAILY)   # 245
COMMUNITY_SHARE = sum(DEATHS_COMMUNITY_DAILY) / float(DEATHS_STATED_TOTAL)  # 0.608
assert DEATHS_STATED_TOTAL == WK_DEATHS + 2

# ===========================================================================
# 2. WHAT THE WEEK SAYS - the evidence the parameters below rest on
# ===========================================================================
# (a) THE LEVEL HELD, THE TAIL DID NOT.
#     Sat-Fri cases:  577 591 501 375 453 472 501 461 538 465 437 446
#     Sat-Fri deaths: 272 303 239 176 228 235 221 267 271 228 230 243
#     The anchor week is +2.1 % on the previous Friday week (437) and -2.2 % on
#     the last Sunday-Saturday week (456).  ON ANY GRID THE LEVEL IS FLAT.
#     BUT THE DAILY CASES INSIDE IT ARE 60 56 72 109 67 43 39: the week opens
#     with a 109-case Tuesday and closes with 43 and 39, the two lowest daily
#     counts since early September.
#
# (b) POSITIVITY COLLAPSED IN THE LAST THREE DAYS AT A HIGHER SAMPLE VOLUME.
#     first four days  2,225 samples, 297 positives = 13.35 %, 556/day
#     last three days  2,021 samples, 149 positives =  7.37 %, 674/day
#     week             4,246 samples, 446 positives = 10.50 % (was 11.01 %)
#     A FALLING YIELD ON A RISING VOLUME IS THE SIGNATURE OF A GENUINELY
#     SHRINKING EPIDEMIC, and it is the single strongest decline signal this
#     series has seen.  IT IS ALSO ONLY THREE DAYS, and two readings argue the
#     other way: the 109-case Tuesday at 16.3 % looks like a lab batch landing,
#     which mechanically depresses the days after it; and the reporting system
#     began to fail in exactly those three days (see (d)).  The run therefore
#     takes the signal into G_NOW and the trend candidates - where three days
#     of a seven-day week belong - and NOT into an extra downward shade.
#
# (c) THE GEOGRAPHY INVERTED AGAIN, AND HARDER THAN LAST WEEK.
#     Six-day province deltas: Nord-Kivu +195/+118, Ituri +170/+76,
#     Haut-Uele +19/+11, Tshopo +2/+2, and ZERO on all four remaining provinces.
#     NORD-KIVU OVERTOOK ITURI IN WEEKLY INCIDENCE FOR THE FIRST TIME IN THIS
#     SERIES and took 57 % of the week's deaths.  WHO DON630 (20 Nov) records
#     Nord-Kivu at 235 cases in the 7 days to 17 November, +40 % on the week
#     before, against Ituri -13 % over 21 days.
#     THE KASINDI CORRIDOR REBOUNDED HARD: 188 of 386 cases = 48.7 %, against
#     33.1 % last week.  Beni +86 (880 -> 966), Oicha +33, Mutwanga +25,
#     Masereka +9, Butembo +9, Mabalako +8.  LAST RUN CUT UGANDA'S HAZARD 19 %
#     ON THIS CORRIDOR COLLAPSING; IT HAS UNDONE ITSELF IN ONE WEEK.
#     THE LAKE ALBERT / WEST NILE CHANNEL IS STILL ALMOST SILENT: the six
#     Uganda-facing Ituri zones took 2 cases between them (Aru +2), and Tchomia
#     took zero - but Tchomia has a providers' strike running, so its zero is
#     partly a reporting zero.
#     HAUT-UELE SLOWED SHARPLY - +19 over six days against +37 over seven last
#     week, i.e. roughly -40 % - reversing the 42 % growth that drove last run's
#     22 % raise to South Sudan.  Watsa, the new zone, went 9 -> 12.
#     CAR'S THREE FACING PROVINCES TOOK ZERO: Nord-Ubangi, Bas-Uele and
#     Sud-Ubangi all unchanged, and N-0190 records Sud-Ubangi at 48 days without
#     a new positive.  Bas-Uele's zero is partly a reporting zero (see (d)).
#
# (d) THE REPORTING SYSTEM IS FAILING AT FOUR POINTS AT ONCE, AND THREE OF THE
#     FOUR ARE NEW THIS WEEK.
#     (i) THE NORD-KIVU STRIKE HARDENED.  The indefinite strike by CTE/CT
#         providers, hygienists and IPC supervisors in BUTEMBO, KATWA and
#         MUSIENENE that began 12 November was suspended to a service minimum on
#         ~13 November against a four-day ultimatum; the governor's health
#         coordinator did not come; and it RESUMED ON MONDAY 16 NOVEMBER AS A
#         FULL "GREVE SECHE" - minimum service withdrawn, "no staff member will
#         be present at the specialised facilities" (mediacongo.net, 17 Nov
#         2026).  A governorate meeting ended without agreement.  NO REPORT OF
#         RESOLUTION EXISTS AS OF 24 NOVEMBER.  The three zones hold 1,236
#         cumulative cases and sit inside the corridor that just rebounded.
#    (ii) A PROVIDERS' STRIKE AT TCHOMIA (Ituri), named in N-0185, N-0187,
#         N-0188 and N-0190 - one of the six Uganda-facing zones, reporting zero.
#   (iii) A BAS-UELE "GREVE SECHE" STOPPED A CORPSE BEING SWABBED.  N-0190
#         records a body intercepted at Pk25 Koteli "non preleve (swab non
#         realise) en raison d'une greve seche des prestataires du centre de
#         sante".  THAT IS A DEATH THAT WILL NEVER BE CONFIRMED - dated,
#         primary evidence of PERMANENT loss, which is why it moves deliverable
#         4 and not deliverable 5.
#    (iv) COMBAT TRAPPED AN ITURI RESPONSE TEAM FROM 21 NOVEMBER.  Tedros stated
#         on 22 November that an Ebola response team was trapped for more than
#         24 hours in a hospital maternity ward by fighting, called for
#         immediate safe passage, and said attacks in eastern DRC HAVE INCREASED
#         SINCE THE END OF OCTOBER.  CONTACT TRACING AND VACCINATION WERE HALTED
#         IN THAT AREA (UN News, 23 Nov 2026).  THIS LANDS INSIDE THE +1 WEEK,
#         not the anchor week.
#     A fifth, planned: a strike in ISIRO (Haut-Uele) from 21 November over four
#     months of unpaid wages, status unconfirmed.
#     AND THE PUBLICATION CHAIN ITSELF IS SLIPPING: N-0189 (data 19 Nov) was
#     uploaded 21 Nov, N-0190 (data 20 Nov) on 22 Nov, and N-0191 has not
#     appeared at all.  A system that cannot publish Saturday's report is a
#     system that may not be counting Saturday's cases either.
#
# (e) AGAINST ALL OF THAT, THE MEASURABLE PIPELINE HELD OR IMPROVED.
#     samples 4,246 against 4,142, +2.5 %; alerts 29,017 over the week with
#     4,604 on the last day against 4,108; contact follow-up mean 82.6 % against
#     82.1 %; Ituri 15 of 15 laboratories operational with ZERO samples pending
#     on 20 November; the Yakoma laboratory (Nord-Ubangi) came online on
#     15 November after being out of service.
#     BUT THE CONTACT DENOMINATOR EXPLODED AND THE RATE FELL WITH IT: contacts
#     under follow-up went 25,864 (14 Nov) -> 35,643 (20 Nov), +38 % in six days,
#     almost entirely Ituri (5,298 -> 16,222), while the rate fell to 81.2 %.
#     ABOUT 6,700 CONTACTS WENT UNSEEN ON 20 NOVEMBER ALONE.  INSP itself calls
#     the rate "toujours inferieur au seuil de 95 %".  The jump is a coverage or
#     definition change, not organic growth, and it is not explained in any
#     report; it is treated as a data-quality warning, not as evidence of
#     improved tracing.
#
# (f) WHAT THE OUTSIDE SAYS.
#     * WHO DG, 17 November, to the third IHR Emergency Committee: "400 to 500
#       new cases are reported each week".  THE PHEIC WAS MAINTAINED on
#       18 November; updated temporary recommendations were still unpublished at
#       this run's cutoff.
#     * Africa CDC Six-Month Situation and Response Report, published
#       20 November (data cut 8 November): a "SUSTAINED PLATEAU, with about 460
#       to 480 confirmed cases a week since late September", and the finding
#       this run weighs most heavily in deliverable 4 - ONLY 11 % OF CONFIRMED
#       CASES (1,146 of 10,659 with onset in weeks 19-45) AROSE FROM EXISTING
#       CONTACT LISTS, against a 95 % target.
#     * WHO AFRO External Situation Report 27 (data to 15 November): week 46 =
#       442 cases / 239 deaths against week 45's 458/228; weeks 44-46 against
#       weeks 41-43 are cases -6.7 %, deaths -4.6 %; COMMUNITY DEATHS FELL TO
#       59 % (142/239), THE LOWEST WEEKLY SHARE SINCE AUGUST.
#     * US CDC's CFA scenario assessment is UNCHANGED SINCE 2 NOVEMBER and is
#       now 22 days stale.  It remains the one read above all the others,
#       judging a rising Scenario C most likely at moderate confidence.
#
# (g) HOW THE PREVIOUS RUN SCORED - PARTIALLY, AND THE REASON IS THE SAME GAP.
#     Last run forecast the week ending Sat 21 November at a median of 458 cases
#     and 242 deaths.  THAT WEEK CAN NEVER BE SCORED: its closing report was
#     never published.  What IS observable is the six days 15-20 November, 386
#     cases and 207 deaths; scaled to a seven-day equivalent that is 450.3 and
#     241.5, i.e. ratios of 0.983 and 0.998 against the forecast.  THE PRO-RATA
#     SCALING IS NOT AN OBSERVATION and is reported as indicative only - a
#     Saturday is not an average day in this series.  On the cumulative side the
#     comparison is exact at the one date both cover: nothing.  Last run's
#     cumulative median at 21 November was 11,834 cases / 5,810 deaths; the
#     observed 20 November cumulative is 11,762 / 5,775, so the forecast implies
#     72 cases and 35 deaths on the missing Saturday, against a weekly mean of
#     63.7 and 34.7.  THE PREVIOUS RUN IS NOT CONTRADICTED BY ANYTHING
#     OBSERVABLE, AND IT IS NOT CONFIRMED EITHER.  No parameter below is moved
#     on the strength of this non-score; the calibration record stands at the
#     sixteen scored pairs documented in run_2026_11_17.py.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# NINE candidates for the week ending Fri 27 November, blended in logs.  The
# weights are the judgment; the candidate values are arithmetic on the observed
# series or quotations from a named external source.
CAND_FLAT = 446.0               # the anchor week, fully determined
CAND_CONTINUATION = 446.0 * (446.0 / 437.0)   # 455.2 - one more step of the last log step
CAND_LEVEL_REVERSION_4 = (538 + 465 + 437 + 446) / 4.0   # 471.5
CAND_LEVEL_REVERSION_3 = (465 + 437 + 446) / 3.0         # 449.3
CAND_TREND_4WK = FITS["cases"][4]   # 402.0, the 4-week log-linear fit, next step
CAND_TREND_6WK = FITS["cases"][6]   # 433.2
CAND_TREND_8WK = FITS["cases"][8]   # 456.7

# *** THE PUBLISHED-MODEL CANDIDATE, AND THE ONE STRUCTURAL GAIN OF THE GRID
#     SHIFT.  Build `results-3559` of epiforecasts/BVDOutbreakSize, released
#     2026-11-23T23:35Z, DATA CUT 20 NOVEMBER 2026 - the same day as this run's
#     anchor, carrying the identical cumulative 11,762 / 5,775.  ITS WEEKS NOW
#     END 27 NOVEMBER, 4, 11 AND 18 DECEMBER, I.E. EXACTLY THIS RUN'S FOUR
#     HORIZON DATES.  For seventeen runs this candidate had to be day-weighted
#     across two of the model's weeks; THIS RUN READS IT OFF DIRECTLY.
#       weekly confirmed cases  504 / 508 / 510 / 518  (90 % 365-694 at +1)
#       weekly confirmed deaths 232 / 228 / 224 / 225
#     (The release's `forecast.csv` is CUMULATIVE from the made_date; these are
#     the per-draw differences, not the raw rows.)
#     ITS WEIGHT RISES 0.06 -> 0.07, FOR ONE REASON AND AGAINST ONE.
#       FOR: the week alignment is now exact, so the candidate no longer carries
#         a blending approximation, and its convergence has continued to improve
#         - the joint fit now "passes with warnings", worst R-hat 1.02, lowest
#         bulk ESS 94, 1 divergent transition in 2,000 draws, against an ESS of
#         5 and R-hat 2.145 three weeks ago.
#       AGAINST, AND IT IS WHY THE RAISE IS ONE POINT AND NOT THREE: ITS R_t HAS
#         BEEN NOISE AROUND THE THRESHOLD, NOT A CROSSING.  Over four successive
#         data cuts P(R_t>1) went 0.445 (9 Nov) -> 0.489 (16 Nov) -> 0.520 and
#         0.538 (18 Nov) -> 0.422 (20 Nov), with R_T 0.978 -> 0.997 -> 1.006 /
#         1.020 -> 0.961.  LAST RUN READ THE 0.978 AS "CROSSED BELOW ONE"; THE
#         TWO CUTS AFTER IT WENT BACK ABOVE ONE.  That is a direct correction to
#         last run's reading and it is recorded as such.  Its scoring against a
#         persistence baseline also remains poor.
CAND_PUBLISHED_MODEL = 504.0
CAND_PUBLISHED_MODEL_DEATHS = 232.0

# *** THE HUB CANDIDATE, AND THE ONE ADJUSTMENT APPLIED TO IT.
#     BDBV Modeling Hub (InsightNet-US, github.com/InsightNet-US/BDBV-Modeling-Hub),
#     round reference_date 2026-11-21, repo HEAD `b0722b6` committed
#     2026-11-23T18:03Z.  THIRTEEN member models this round against eleven last
#     round.  The hub publishes NO official ensemble; the figures used are the
#     DASHBOARD ensemble (`BDBV-dashboard-ensemble`, an equal-weight pool of all
#     member sample trajectories, data generated 2026-11-23T06:24:43Z), which is
#     a dashboard artefact rather than a hub product and is labelled as such.
#       ensemble medians, weekly incident confirmed cases by ONSET, DRC national:
#         w/e 2026-11-21  422   (95 % 231-697)
#         w/e 2026-11-28  420   (95 % 198-736)
#         w/e 2026-12-05  420
#         w/e 2026-12-12  413
#     *** A CORRECTION TO LAST RUN.  Last run described "nine independent model
#         medians" with a "hub median of 434".  THAT WAS WRONG IN TWO WAYS: the
#         11-14 round carried ELEVEN models with an ensemble median of 440 for
#         the week ending 21 November, and 434 was MOBS-GLEAM's individual
#         median, not the hub's.  This run uses the published ensemble.
#     *** AND THE ~20 % COLLAPSE DID NOT CONTINUE.  Round-over-round the
#         ensemble moved only -4.1 % (w/e 11-21), -3.0 % (11-28) and -0.7 %
#         (12-05).  The hub has SETTLED at ~410-425 a week flat through
#         12 December, and its between-model spread has collapsed from a
#         min:max ratio of 1.76 to 1.48.  A settled thirteen-team consensus is a
#         better input than a moving nine-team one, which is why the weight
#         rises 0.11 -> 0.13.
#     THE WEEK MAPPING.  The hub's weeks are SUNDAY-SATURDAY; this run's +1 week
#     is Sat 21 - Fri 27 November, which overlaps the hub's w/e 21 Nov week by
#     one day and its w/e 28 Nov week by six.  The candidate is the day-weighted
#     mix (1 x 422 + 6 x 420) / 7 = 420.3.
#     THE ADJUSTMENT.  The hub's target is confirmed cases by SYMPTOM-ONSET week,
#     FINAL REVISED; this run forecasts cases by REPORT date.  The hub's own
#     `target-data/time-series.csv` at `as_of` 2026-11-22 measures the gap on the
#     two most settled weeks: onset-week 10-17 is 429 against a report-date 477
#     (0.899) and onset-week 10-24 is 528 against 509 (1.037), aggregating to
#     957/986 = 0.971.  THE RATIO IS NOISY AND HAS MOVED: last run used 0.974
#     from a 10-24 figure of 496, which has since grown to 528.  0.97 is used and
#     the 0.90-1.04 spread is disclosed rather than hidden.
HUB_ENSEMBLE_W1121 = 422.0
HUB_ENSEMBLE_W1128 = 420.0
HUB_RAW = (1 * HUB_ENSEMBLE_W1121 + 6 * HUB_ENSEMBLE_W1128) / 7.0   # 420.3
HUB_ONSET_TO_REPORT = 0.97      # 957/986, onset weeks 2026-10-17 and 2026-10-24
CAND_HUB = HUB_RAW / HUB_ONSET_TO_REPORT                            # 433.3

CAND_WEIGHTS = {"flat": 0.27, "continuation": 0.08,
                "level4": 0.08, "level3": 0.07,
                "trend4": 0.10, "trend6": 0.10, "trend8": 0.10,
                "published": 0.07, "hub": 0.13}
#   FLAT 0.27, HELD EXACTLY.  The level has now survived a grid change: 446 on
#     the Friday grid against 456 on the Saturday grid, 437 the Friday before.
#     It is the largest single weight because five consecutive weeks have landed
#     between 437 and 538 with no trend a human eye can see.
#   CONTINUATION 0.08 (was 0.09), at 455.2.  The last log step was +2.1 %, so
#     this candidate now points slightly UP while every trend window points
#     down; it carries little information and funds part of the hub's raise.
#   LEVEL REVERSION, 4-week and 3-week, 0.15 combined (was 0.17), at 471.5 and
#     449.3.  CUT FOR THE THIRD CONSECUTIVE RUN.  They have now been wrong twice
#     running - they asserted reversion to ~490 and the series delivered 456 and
#     then 446 - and the four-week version is dragged up by the 538 of the week
#     ending 30 October, which is the one week this run already distrusts.
#   THE THREE TREND WINDOWS, 0.30 combined, EQUALLY WEIGHTED at 0.10 each.  HELD
#     for a third run, but the reason has INVERTED and that matters.  Last week
#     they were held equal because they disagreed by sign; THIS WEEK ALL THREE
#     AGREE IN SIGN (-6.25 %, -2.54 %, -0.67 %) and disagree only in magnitude.
#     The equal split is kept because the magnitude disagreement is still a
#     factor of nine, and because an unequal split would be a back-door way of
#     choosing how fast the decline is - which is G_LONG's job, stated openly.
#   PUBLISHED MODEL 0.07 (was 0.06), for the exact week alignment above.
#   HUB 0.13 (was 0.11).  Thirteen teams, settled round-over-round, collapsing
#     spread, correct week boundaries.  IT IS STILL NOT WEIGHTED HIGHER because
#     the ensemble is a dashboard artefact rather than a hub product, the
#     onset/report adjustment rests on two weeks, and this file still has no
#     scored track record for it.

assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL,
          "hub": CAND_HUB}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.985
#   TIGHTENED from 0.990, i.e. the reporting drag is restored to 1.5 %.  IT IS A
#   REPORTING EFFECT, NOT A TRANSMISSION EFFECT, and it is the only ascertainment
#   term this run puts in the mean.
#   WHY IT TIGHTENS, and every item is dated and inside or adjacent to the +1
#   week: the Butembo/Katwa/Musienene strike HARDENED into a full greve seche on
#   16 November and has no reported settlement as of 24 November, covering three
#   zones with 1,236 cumulative cases inside the corridor that just rebounded;
#   a providers' strike runs at Tchomia; a Bas-Uele greve seche stopped a corpse
#   being swabbed on 20 November; COMBAT FROM 21 NOVEMBER TRAPPED AN ITURI
#   RESPONSE TEAM FOR OVER 24 HOURS AND HALTED CONTACT TRACING AND VACCINATION
#   IN THAT AREA - that one lands squarely inside the +1 window; a further strike
#   was planned at Isiro from 21 November; and INSP'S OWN PUBLICATION CHAIN IS
#   SLIPPING, with N-0191 absent altogether.
#   WHY IT IS ONLY 1.5 % AND NOT MORE: the measurable pipeline held or improved
#   (samples +2.5 %, alerts up, 15 of 15 Ituri laboratories with zero pending,
#   the Yakoma laboratory back online on 15 November), and MOST OF A STRIKE'S
#   EFFECT IS RECOVERABLE DELAY RATHER THAN PERMANENT LOSS - a settlement inside
#   the horizon produces a BACKLOG REBOUND, which is why the bulk of this
#   evidence is carried in deliverable 5 and only the Bas-Uele unswabbed corpse,
#   a permanent loss, moves deliverable 4.
#   1.5 % of a 446-case week is about seven cases.

SHADE_CONTROL_MEASURES = 1.000
#   HELD AT EXACTLY NEUTRAL for a fourth run.  Whatever downward pressure control
#   exerts inside four weeks is carried by G_LONG, where it belongs, and
#   asserting it again here would double-count it.  The one control lever that
#   could move independently is vaccination and it still cannot be counted:
#   Ervebo is a Zaire-ebolavirus vaccine whose efficacy against Bundibugyo SAGE
#   declared unknown on 19 August 2026, and SitRep N-0190 itself records "un
#   faible engouement a la vaccination des contacts des cas confirmes".  The
#   BDBV-specific candidates report in early 2027, far outside this horizon.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   -> THE +1 CENTRAL PATH IS ABOUT 440 CASES, i.e. -1.5 % ON THE OBSERVED WEEK.
#   THE STATEMENT IS A PLATEAU THAT HAS JUST BEGUN TO TILT DOWNWARD - the first
#   run in this series whose central path sits BELOW the anchor week.  It sits
#   there because the three trend windows now agree in sign and the hub has
#   settled below the observed level, not because of the last three days'
#   positivity, which is carried in G_NOW instead.

G_LONG = -0.025
#   HELD for a third run.  -0.025/week is a halving time of 28 weeks; over the
#   four-week horizon, compounded through PHI, it moves the weekly count by
#   about 2 %.
#   WHAT SUPPORTS IT THIS WEEK: the twelve-week case slope is -1.45 %/wk and all
#   three nested windows are negative for the first time; WHO AFRO's weeks 44-46
#   against 41-43 is -6.7 % on cases, i.e. -2.3 %/wk; the hub ensemble declines
#   -0.7 %/wk and has stopped revising; positivity fell to 10.5 % on a wider net.
#   WHY IT IS NOT CUT FURTHER, and this is the honest tension of the run:
#     * THE PUBLISHED MODEL'S OWN FORECAST RISES, 504 -> 508 -> 510 -> 518, and
#       its R_t has oscillated across one rather than crossing it.
#     * DEATHS ARE NOT FALLING.  The eight-week death slope is still POSITIVE
#       (+0.53 %) and the anchor week's reported death-to-case ratio, 0.5448, is
#       the second highest of the twelve-week series.
#     * NORD-KIVU - the high-CFR half of the epidemic - OVERTOOK ITURI and grew
#       40 % on WHO's seven-day comparison.
#     * Africa CDC, 20 November, calls it a "sustained plateau at 460-480 a
#       week", ABOVE this run's anchor.
#     * US CDC's CFA still judges a rising Scenario C most likely, and WHO
#       MAINTAINED THE PHEIC ON 18 NOVEMBER.
#   THE HONEST STATEMENT: THIS RUN FORECASTS A PLATEAU THAT HAS JUST STARTED TO
#   TILT, NOT A DECLINE.  A genuine sustained decline is carried in the lower
#   quantiles and in `peak_decline`, not in the median.

PHI = 0.75
#   Persistence of the path-level drift toward G_LONG.  Unchanged for ten runs.

TAU_DRIFT = 0.150
#   Path-level (persistent) uncertainty in the weekly rate.  Unchanged.  This is
#   the term that compounds fastest with horizon.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level.
#   HELD, AND THIS RUN ADDS NO NEW CALIBRATION POINT: the week ending
#   21 November can never be scored because its closing SitRep was never
#   published (section 2(g)).  The record therefore stands at the SIXTEEN scored
#   +1 pairs of run_2026_11_17.py - geometric mean 0.9836, log-sd 0.1906 against
#   the model's implied +1 log-sd of sqrt(1/110 + 0.100^2 + 0.150^2) = 0.2039.
#   NO WIDTH CHANGE IS TAKEN.  Narrowing intervals to chase a sixteen-point
#   sample is the easiest way to turn a calibrated forecast into an overconfident
#   one, and a run that has just changed its week convention is the last place to
#   start trimming uncertainty.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 x (week k-1 latent cases) +
#   0.55 x (week k latent cases).  Deaths lag cases by roughly half a week.
#   Unchanged.  This week it is why the death forecast does not follow the
#   cases down: the +1 deaths are generated partly from the anchor week's 446.

#   RATIO_0 IS NOT A FREE PARAMETER.  It is computed below as the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend: the SAME NINE
#   CANDIDATES AT THE SAME WEIGHTS run on the death series, times the same
#   surveillance shade.  THE HUB DOES NOT FORECAST DEATHS - verified again this
#   week, the repository has no deaths target at all - so its death candidate is
#   its CASE candidate carried through the observed FOUR-WEEK RATIO OF TOTALS.
#   That is a derived value, not a published one, and it is labelled as such.
RATIO_4WK_OF_TOTALS = (sum(DEATHS_SERIES[-4:]) / float(sum(CASES_SERIES[-4:])))
DEATH_CANDS = {
    "flat": 243.0,                             # the anchor week
    "continuation": 243.0 * (243.0 / 230.0),   # 256.73
    "level4": sum(DEATHS_SERIES[-4:]) / 4.0,   # 243.00
    "level3": sum(DEATHS_SERIES[-3:]) / 3.0,   # 233.67
    "trend4": FITS["deaths"][4],               # 223.9
    "trend6": FITS["deaths"][6],               # 239.1
    "trend8": FITS["deaths"][8],               # 245.6
    "published": CAND_PUBLISHED_MODEL_DEATHS,  # 232.0
    "hub": CAND_HUB * RATIO_4WK_OF_TOTALS,     # 223.3  (derived, see above)
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 comes out at about 0.5296, essentially UNCHANGED from last run's
#   0.5293 - and that stability is itself informative, because it was DERIVED
#   from a different grid, a different anchor week and a different death series.
#   The observed Saturday-Friday reported death/case ratios are
#       0.471 0.513 0.477 0.469 0.503 0.498 0.441 0.579 0.504 0.490 0.526 0.545
#   geometric mean 0.5002, log-sd 0.0727; the four-week ratio of totals is 0.5154
#   and the anchor week's is 0.5448.  0.5296 LANDS BETWEEN THE FOUR-WEEK RATIO
#   AND THE ANCHOR WEEK'S, having been derived rather than chosen.
#   WHAT PUSHES IT ABOVE THE FOUR-WEEK 0.5154: Nord-Kivu, whose provincial CFR is
#   55.9 % against Ituri's 47.2 %, took 50.5 % of the six-day cases and 57 % of
#   the deaths, and its 195-case week is still feeding deaths through LAG_W.
#   WHAT KEEPS IT BELOW THE ANCHOR WEEK'S 0.5448: 0.5448 has been exceeded once
#   in twelve weeks; WHO AFRO's week 46 ratio is 239/442 = 0.541 but its
#   three-week comparison has deaths falling slightly FASTER than cases
#   (-4.6 % against -6.7 % is the other way, so this is two-sided); and the
#   published model's own death path, 232/228/224/225 against 504/508/510/518,
#   implies a ratio near 0.45, well below this run's.

RATIO_SD = 0.060
RATIO_WEEK_SD = 0.060
#   BOTH HELD for a fourth run.  The empirical log-sd of the twelve Friday-grid
#   ratios is 0.0727, up from 0.0637 on the Saturday grid - but PART OF THAT RISE
#   IS THIS RUN'S OWN SPLIT of the contaminated 30 October fortnight, so it is
#   not treated as new information about volatility.  The two components together
#   still exceed it (sqrt(2) x 0.060 = 0.0849).
#   RATIO_SD is the path-level (persistent) ratio error; RATIO_WEEK_SD is the
#   independent weekly wobble.

RATIO_MIN, RATIO_MAX = 0.30, 0.70
#   Hard clip on the path-level reported ratio.  The observed range over the
#   whole outbreak is 0.441-0.579, so the clip binds on essentially no path.

NB_SIZE_DEATHS = 125
#   Counting noise on deaths.  Larger than the case size (i.e. relatively less
#   noisy) because deaths are generated from a case path that already carries
#   its own noise.

N_PATHS = 200000
SEED = 20261124

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sat-Fri): 577 591 501 375 453 472 501 461 538 465 437 446
#   log steps: +0.024 -0.165 -0.290 +0.189 +0.041 +0.060 -0.083 +0.154 -0.146
#              -0.062 +0.020
#   nested windows: 4wk -0.06247, 6wk -0.02536, 8wk -0.00671; mean -0.0315
#   THE CURRENT REGIME IS A SHALLOW BUT UNAMBIGUOUS DECLINE: -3.15 % per week,
#   the most negative G_NOW this series has produced, and THE FIRST TIME ALL
#   THREE WINDOWS HAVE BEEN NEGATIVE AT ONCE.  Nominal halving time 22 weeks.
#   Rt proxy with a ~15-day serial interval: exp(-0.0315 x 15/7) = 0.933.
#   THE OUTSIDE BRACKETS THIS, BUT NO LONGER TIGHTLY.  The published model, cut
#   20 November, puts R_T at 0.961 (90 % CrI 0.694-1.301) with P(R_t>1) = 0.422
#   and a latest daily growth rate spanning zero (-0.025 to +0.020 at 90 %) -
#   i.e. ABOVE this estimator's 0.933, where last week the two coincided.  The
#   hub ensemble declines at only -0.7 %/wk (Rt proxy 0.985).  WHO AFRO's
#   three-week comparison is -2.3 %/wk, the closest outside read to this one.
#   Africa CDC calls it a flat plateau and US CDC's CFA still calls it rising.
#   THIS ESTIMATOR IS THEREFORE AT THE PESSIMISTIC-FOR-THE-EPIDEMIC END OF THE
#   PUBLISHED RANGE, which is exactly what TREND_BAND exists to absorb.
#
# NEW CONFIRMED DEATHS (Sat-Fri): 272 303 239 176 228 235 221 267 271 228 230 243
#   (the 271/228 pair is this run's split of the contaminated fortnight)
#   log steps: +0.108 -0.237 -0.306 +0.259 +0.030 -0.061 +0.189 +0.015 -0.173
#              +0.009 +0.055
#   nested windows: 4wk -0.03184, 6wk -0.00417, 8wk +0.00532; mean -0.0102
#   THE TWO METRICS HAVE DIVERGED AGAIN AFTER ONE WEEK OF CONVERGENCE: cases
#   -3.15 %/wk against deaths -1.02 %/wk, a gap of 2.1 points where last week it
#   was 0.18.  DEATHS ARE STILL FLAT; CASES HAVE TILTED.  That divergence is the
#   reason the two metrics' regime probabilities below separate sharply, and it
#   is mechanically consistent with LAG_W: this week's deaths belong to last
#   week's cases.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # -0.0315
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # -0.0102
#   The equal-weighted mean of three NESTED log-linear windows (4, 6 and 8
#   weeks).  Unchanged in definition for five runs.  It uses every observation in
#   each window, weights the tightest fit equally with the loosest, and does not
#   let any single week dominate.  Through section 3 it is also the trend read
#   that Numbers uses, at the same equal weights.

TREND_BAND = 0.0436
#   NARROWED from 0.0591, and the narrowing is COMPUTED, not chosen.  It is the
#   four-way mean of two measures, per metric, of how well the current regime is
#   known:
#       2 sd across the three nested windows:  cases 0.0568, deaths 0.0386
#       2 se of the 6-week log-linear fit:     cases 0.0332, deaths 0.0457
#   whose mean is 0.04358.  WHAT MOVED: the cross-window disagreement on DEATHS
#   MORE THAN HALVED (0.0892 -> 0.0386) and on cases fell slightly
#   (0.0614 -> 0.0568), because on the Friday grid the windows no longer
#   disagree by SIGN.  LAST WEEK THIS PARAMETER WIDENED BECAUSE THE WINDOWS
#   CONTRADICTED EACH OTHER; THIS WEEK IT NARROWS BECAUSE THEY AGREE.
#   PART OF THE NARROWING IS THE GRID CHANGE ITSELF rather than new information,
#   and that is disclosed: re-collecting the series on Friday boundaries
#   re-sampled every weekly total and happened to produce a tidier death series.
#   One shared band is used because the spec asks for one classification rule.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1183   band(2) 0.0892   band(3) 0.0770   band(4) 0.0702
#   At +1 this partitions next week's reported case count as
#       below 384      peak_decline
#       384 - 486      continued_trend
#       487 - 493      plateau            <-- a 7-case sliver, see below
#       above 493      reacceleration
#   and next week's reported death count as
#       below 214      peak_decline
#       214 - 271      continued_trend
#       above 271      reacceleration
#   The +1 central paths, 440 cases and 234 deaths, sit inside `continued_trend`
#   on both metrics - the honest statement that A TILTING PLATEAU IS THE CURRENT
#   REGIME and another week near 440 would be its continuation, not a change.

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region ESCAPES the continued-trend region.
#   THIS RUN IS THE FIRST IN THREE WHERE IT DOES, AND ONLY JUST.  With G_NOW at
#   -0.0315 on cases the +1 continued-trend region runs to r = +0.0868, leaving
#   r in (0.0868, 0.10] - reported cases 487 to 493 - classified as `plateau`.
#   That is a seven-case window and it prints as a probability of about 0.01.
#   ON DEATHS, AND ON BOTH METRICS AT +2, +3 AND +4, THE PLATEAU REGION IS STILL
#   ENTIRELY CONTAINED IN CONTINUED_TREND AND `plateau` PRINTS 0.00.
#   THIS IS DERIVED, NOT EXCUSED.  When the current trend is itself nearly flat,
#   a flat outcome IS continuation; plateau becomes reachable only once the
#   current trend is steep enough to separate from zero, which on cases it has
#   now barely become.  The spec's "up-then-down" paths are still captured -
#   they are classified on the NET endpoint change, which for such a path is
#   near zero, and near zero is the middle of `continued_trend`.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed -
# 15 imported from DRC and 5 locally acquired - and 2 deaths; last case 21 June,
# last patient discharged 16 July, Uganda declared transmission interrupted on
# 28 July and WHO completed the 42-day countdown on 27 August).  THAT IS
# TWENTY-TWO CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through the outbreak's largest
# weeks.  Re-verified for this window against WHO DON630 (20 November), WHO AFRO
# External Situation Report 27, the Africa CDC Six-Month Report (20 November),
# ECDC's 19 November event page, UKHSA week 46, and the US CDC and NICD
# situation pages (both 23 November).  Every one lists the same four non-DRC
# countries with cases - Uganda (ended), France (ended), Kenya and Nigeria - and
# NO NEIGHBOUR APPEARS IN ANY OF THEM.
# South Sudan has recorded 76 cumulative BVD alerts to 30 October, ALL NEGATIVE
# by rt-PCR at the National Public Health Laboratory; Zambia investigated two
# suspected cases in mid-2026, both negative; CAR's Ministry of Health stated on
# 30 October "we've not had any cases yet".  Those are the only neighbour alert
# logs that are published at all.
#
# WHAT THE QUANTITATIVE LITERATURE SAYS, and it disagrees with itself:
#   * Lancet Infect Dis recalibrated stochastic model, 12-week importation
#     probabilities: Uganda 94.2 %, South Sudan 69.3 %, Rwanda 8.6 %,
#     Burundi 2.0 %.  (An earlier SSRN version of the same group's work gave
#     79.9 / 37.5 / 3.0 / 0.4 - the two versions disagree materially on South
#     Sudan.)  It covers only four countries.
#   * Fanelli, Parino et al. (medRxiv v2, 4 September 2026, accepted Nature
#     Health): neighbouring countries account for 93 % of estimated continental
#     importation risk.  High-risk quartile includes South Sudan, Rwanda,
#     Zambia, Tanzania, Burundi, Angola and CAR.  REPUBLIC OF THE CONGO IS
#     CLASSIFIED LOW RISK because the affected areas are distant, entering the
#     high-risk group only under a Kinshasa-amplification scenario.  Uganda is
#     EXCLUDED from the flow analysis because it had been declared Ebola-free.
#     Readiness gaps are largest in South Sudan, Burundi and CAR; Zambia and
#     Tanzania combine exposure with strong capacity.
#   * WHO's Q3 2026 BVD-readiness scores (IHR EC meeting report, 28 August, the
#     only published country-by-country numbers and NOT refreshed since):
#     Rwanda 94 %, Zambia 70 %, South Sudan 65 %, Angola 64 %, Tanzania 53 %,
#     Republic of the Congo 50 %, CAR 38 %, Burundi no data, Uganda not assessed.
#   * WHO's 24 August temporary recommendations classify all nine neighbours as
#     "High" regional risk; DON630's 17 November assessment keeps DRC at "very
#     high" and land-border neighbours at "high".  THE PHEIC WAS MAINTAINED ON
#     18 NOVEMBER and the updated temporary recommendations promised "in the
#     coming days" HAD NOT APPEARED BY THIS RUN'S CUTOFF.

EXPOSURE_ELASTICITY = 0.75
#   TRIMMED from 0.80.  Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  The elasticity says how much of a change in
#   the NATIONAL count should be passed through to BORDER exposure.
#   IT IS TRIMMED BECAUSE CORE AND PERIPHERY HAVE DIVERGED AGAIN, in the
#   opposite direction to the divergence that first justified damping: the
#   national count fell 2.2 % on the Saturday grid while the Kasindi corridor's
#   SHARE went 33.1 % -> 48.7 % and Beni grew 32 % in six days.  When the border
#   moves that differently from the nation, passing national changes through at
#   near-unit elasticity overstates how much border exposure tracks the
#   headline.  It is not cut further because the mechanism is genuinely
#   two-sided and reversed completely within one week last time.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (the published model's generation interval is 14.2-15.0 days)
#   plus the confirmation delay.  Unchanged, and still consistent with Kenya
#   (importation confirmed 6 October, first locally acquired case 14 October).

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0440 -> 0.0480, RAISED 9.1 %, REVERSING ROUGHLY HALF OF LAST
    #    RUN'S 19.3 % CUT.  THAT CUT RESTED ON TWO OBSERVATIONS AND BOTH HAVE
    #    REVERSED IN ONE WEEK.
    #    (a) THE KASINDI CORRIDOR REBOUNDED HARD.  Its share of national cases
    #        went 33.1 % -> 48.7 %.  Beni 880 -> 966 (+86 in six days, against
    #        +65 in seven last week), Oicha +33, Mutwanga 114 -> 139 (+25,
    #        against +19), Mabalako +8, Masereka +9.  Last run's headline was
    #        "Mutwanga halved, Beni halved"; both have un-halved.
    #    (b) NORD-KIVU IS NOW THE LEADING PROVINCE, +195 against Ituri's +170 -
    #        the first time in this series - and WHO DON630 records it at +40 %
    #        on the seven days to 17 November.  OCHA puts Nord-Kivu at around
    #        60 % of newly reported national cases.
    #    WHAT HOLDS THE RAISE TO HALF THE CUT, AND IT IS SUBSTANTIAL AND NEW:
    #    (c) UGANDA TIGHTENED SHARPLY ON 19 NOVEMBER, INSIDE THIS WEEK.  A
    #        Ministry of Health advisory approved by the National Task Force and
    #        announced by PS Dr Diana Atwine, effective immediately across 34
    #        high-risk districts bordering DRC: returning Ugandans from DRC face
    #        health risk assessment and 21-DAY QUARANTINE or monitored
    #        self-isolation; DAY SCHOLARS MAY NO LONGER CROSS between Uganda and
    #        DRC; transporting bodies in or out needs prior approval; concerts,
    #        festivals and rallies need written MoH authorisation; humanitarian
    #        workers need DGHS clearance; hotels must keep accurate guest
    #        registers; enhanced Entebbe screening with passenger locator forms;
    #        sanctions on transport operators carrying unauthorised passengers.
    #    (d) THE MPONDWE-LHUBIRIHA CROSSING REMAINS CLOSED and the border
    #        generally so, with limited humanitarian and diplomatic movement.
    #    (e) THE LAKE ALBERT / WEST NILE CHANNEL IS STILL NEARLY SILENT: the six
    #        Uganda-facing Ituri zones took 2 cases between them.
    #    (f) TWENTY-TWO CONSECUTIVE WEEKS OF ZERO.
    #    AGAINST (c)-(f): the ~32 porous footpath crossings beside the closed
    #    Mpondwe post, IOM's 17 priority points of entry in Kasese district with
    #    13 INFORMAL, Kasese's ~54 km of porous border, traders documented
    #    crossing illegally at Arua/Odramacaku and Lia in defiance of the ban,
    #    and Uganda publishing no routine alert log - so its silence is weak
    #    evidence of absence.
    #    LEVEL CHECK: 0.0480/week gives P(import by +4) about 0.175 and, at
    #    twenty-two weeks of observed zero, exp(-22 x 0.0480) = 0.348 - the
    #    observed record remains comfortably consistent with this hazard.
    "Uganda": 0.0480,

    # 2. CENTRAL AFRICAN REPUBLIC - 0.0265 -> 0.0250, CUT 5.7 %.
    #    ALL THREE CAR-FACING DRC PROVINCES TOOK EXACTLY ZERO CASES AND ZERO
    #    DEATHS over the six-day zone window: Nord-Ubangi (10/1 unchanged),
    #    Bas-Uele (13/4 unchanged) and Sud-Ubangi (2/1 unchanged), and SitRep
    #    N-0190 records Sud-Ubangi at 48 DAYS WITHOUT A NEW POSITIVE CASE.  WHO
    #    DON630 records only 4 new confirmed cases in Nord-Ubangi in the 21 days
    #    to 17 November, and lists Sud-Kivu and Sud-Ubangi as having reported no
    #    case for more than 42 days.
    #    THE CUT IS ONLY 5.7 % BECAUSE TWO OF THOSE ZEROS ARE PARTLY REPORTING
    #    ZEROS: Bas-Uele has a providers' greve seche that stopped a corpse being
    #    swabbed on 20 November and recorded 19 samples received against 10
    #    analysed with 7 declared non-conforming, and the province has no contact
    #    follow-up at all (0 contacts, all seven days).  A province that is not
    #    testing cannot report cases.  CAR itself remains the LOWEST-SCORED
    #    neighbour on WHO's readiness table (38 %), has a >1,500 km largely
    #    unmonitored river frontier, and its own health ministry says "we are
    #    never fully prepared"; it attended the 17 November IHR Emergency
    #    Committee, one of only three non-affected neighbours to do so.
    "Central African Republic": 0.0250,

    # 3. SOUTH SUDAN - 0.0235 -> 0.0215, CUT 8.5 %, REVERSING MOST OF LAST RUN'S
    #    22 % RAISE.  THAT RAISE RESTED ON HAUT-UELE GROWING 42 % IN A WEEK;
    #    HAUT-UELE HAS NOW SLOWED ROUGHLY 40 %, taking +19 cases over six days
    #    against +37 over seven.  Watsa, the new health zone that drove the
    #    raise, added only 3 cases (9 -> 12) and no deaths.
    #    EVERYTHING ELSE ABOUT SOUTH SUDAN ARGUES THE OTHER WAY AND IS WHY THE
    #    CUT IS NOT LARGER, AND WHY IT STAYS THIRD: WHO's own importation
    #    estimate was raised from 67 % (June) to 99 % (October); the IHR EC
    #    meeting report calls it the highest-risk neighbour after Uganda;
    #    Fanelli et al. rank it the highest-importation-risk country on the
    #    continent with among the largest readiness gaps; the Bunia-Aru-Kengezi
    #    Base route to Yei carried ~1,000 people a day at end-May and the
    #    Nabiapai market draws 200-500 people a day from DRC on weekdays and
    #    800-1,000 at weekends; ~90,000 South Sudanese refugees live in DRC,
    #    mainly at Aba in Haut-Uele; a September joint assessment identified
    #    3,450 people who had crossed from DRC; and response actors believe MORE
    #    DRC travellers now transit South Sudan precisely BECAUSE the DRC-Uganda
    #    border is closed - i.e. Uganda's tightening partly displaces risk here.
    #    AGAINST: readiness has genuinely improved, 29 % (May) to 72.5 %
    #    (end-October) nationally, with 150 health workers trained and temporary
    #    infectious-disease units in 8 of 15 high-risk counties - but the
    #    19-24 October full-scale simulation concluded SOUTH SUDAN CAN DETECT
    #    BVD BUT CANNOT YET CONTAIN IT SAFELY, which is why its
    #    LOCAL_GIVEN_IMPORT below is NOT cut.
    "South Sudan": 0.0215,

    # 4. RWANDA - 0.0096 -> 0.0102, RAISED 6.3 %, ENTIRELY ON THE NORD-KIVU
    #    INVERSION.  Nord-Kivu is the province that faces Rwanda at Goma-Gisenyi
    #    and it has just become the leading province for the first time, +195
    #    cases and +118 deaths in six days, +40 % on WHO's seven-day comparison.
    #    Goma itself remains at 1 cumulative case and took zero, and the growth
    #    is in the Beni-Butembo axis 300 km north rather than at the Rwandan
    #    border - which is why the raise is 6 % and not 30 %.
    #    RWANDA REMAINS THE BEST-PREPARED NEIGHBOUR BY A WIDE MARGIN: WHO's Q3
    #    readiness score 94 %, the highest of any neighbour; reinforced screening
    #    at land entry points and Kigali airport; a May notice denying entry to
    #    foreign nationals who had been in DRC within 30 days (current status in
    #    November unconfirmed); tightened protocols at Rubavu and Rusizi; and a
    #    five-day joint Uganda-Rwanda cross-border simulation at Katuna/Gatuna
    #    concluding 12 November.  The Lancet ID model puts Rwanda at 8.6 % over
    #    twelve weeks, an order of magnitude below Uganda and South Sudan.
    "Rwanda": 0.0102,

    # 5. REPUBLIC OF THE CONGO - 0.0092 -> 0.0088, CUT 4.3 %.  Its DRC-facing
    #    exposure runs through Tshopo and the river route to Kinshasa, and TSHOPO
    #    TOOK 2 CASES IN SIX DAYS (107 -> 109) after restarting last week; WHO
    #    DON630 records Tshopo at -47 % over 21 days, the steepest provincial
    #    decline in the country.  Fanelli et al. classify Republic of the Congo
    #    LOW importation risk outright, the only neighbour so classified,
    #    entering the high-risk group only under a Kinshasa-amplification
    #    scenario that has not occurred.
    #    THE CUT IS SMALL BECAUSE THE EVIDENCE BASE IS THE THINNEST OF THE NINE:
    #    no ministry statement, no border-measure description and no Q4 item
    #    could be found at all.  WHO's administrative category is "High" and its
    #    readiness score is 50 %.  THE HAZARD IS CUT FOR WHAT TSHOPO DID, NOT FOR
    #    ANYTHING PUBLISHED ABOUT THE COUNTRY, AND THAT IS A DISCLOSED WEAKNESS.
    "Republic of the Congo": 0.0088,

    # 6. BURUNDI - 0.0075 -> 0.0073, trimmed 2.7 % for another week of zero.
    #    Its DRC-facing province is Sud-Kivu, which stands at 3 cumulative cases
    #    and took ZERO again, and which WHO DON630 lists as having reported no
    #    case for more than 42 days.  Cross-border movement continues without
    #    interruption via the Kavimvira transit centre at Uvira with screening on
    #    arrival, and Burundi hosts a large share of the >251,500 people who fled
    #    across borders between January 2025 and June 2026.
    #    BURUNDI IS THE CLEAREST INTER-SOURCE CONTRADICTION OF THE NINE and the
    #    hazard sits between the two readings rather than on either: the Lancet
    #    ID model puts it at 2.0 % over twelve weeks (lowest of the four modelled)
    #    while Fanelli et al. place it in the HIGH-importation quartile with LOW
    #    emergency preparedness and laboratory gaps.  WHO HAS NO READINESS SCORE
    #    FOR BURUNDI AT ALL - the only such gap in the table - and no November
    #    2026 Burundian case or alert reporting could be found.
    "Burundi": 0.0073,

    # 7. TANZANIA - 0.0045 -> 0.0044.  Lake Tanganyika frontier, no land
    #    crossing; Sud-Kivu, the province facing it, took zero again.  Travel
    #    Advisory No. 18 of 17 October requires an online health surveillance
    #    form plus temperature checks at airports, land borders and seaports;
    #    Kigoma Lake Port uses thermal scanners before disembarkation with >300
    #    health workers trained.  WHO readiness 53 %.  Fanelli et al. pair high
    #    exposure with STRONG operational capacity.  No November 2026 Tanzanian
    #    update exists, so the trim is for elapsed zero only.
    "Tanzania": 0.0044,

    # 8. ZAMBIA - 0.0028 -> 0.0027.  Furthest from the active zones; its exposure
    #    is the Kasumbalesa/Sakania copper corridor, 1,500 km from Ituri.  Five
    #    formal crossings screened; the ECSA-HC 33-border-point programme began
    #    its rollout in Lusaka.  WHO readiness 70 %, second highest.  Two
    #    suspected cases were investigated in mid-2026 and both tested negative -
    #    the only neighbour besides South Sudan with a published alert outcome.
    "Zambia": 0.0027,

    # 9. ANGOLA - 0.0022 -> 0.0021.  A 2,511 km border with DRC but none of it
    #    adjoining an affected province; the nearest affected zone is >1,200 km
    #    away.  Surveillance teams at Cabinda border posts, border provinces on
    #    maximum health alert, >350 participants trained nationally in June.  WHO
    #    readiness 64 %.  NO OCTOBER OR NOVEMBER 2026 ANGOLA-SPECIFIC UPDATE
    #    EXISTS, so as last run noted, the hazard is held near its floor BECAUSE
    #    THE ABSENCE IS OF INFORMATION, NOT OF RISK.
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
    # EVERY VALUE IS HELD THIS RUN EXCEPT UGANDA'S.  Last run cut all nine by
    # 0.01 on the closure of the Kenyan and Nigerian importation episodes with
    # zero community transmission.  NO NEW EVIDENCE OF CONTAINMENT CAPACITY
    # ARRIVED THIS WEEK - Kenya's 42-day countdown is simply still running and
    # Nigeria's is too - and trimming again on the same fact would be
    # double-counting it.  The one country with genuinely new evidence is Uganda.
    #
    # UGANDA 0.43 -> 0.39, THE ONLY MOVE.  The 19 November advisory puts
    # RETURNING UGANDANS FROM DRC INTO 21-DAY QUARANTINE OR MONITORED
    # SELF-ISOLATION across 34 border districts, bans day scholars from crossing,
    # and requires approval to transport bodies.  An importation arriving under
    # those conditions is substantially more likely to be detected inside
    # quarantine than in the community - which is precisely the mechanism that
    # produced zero onward transmission in Kenya, where all 8 secondary
    # infections were already quarantined at onset.  Uganda's own outbreak, 15
    # importations producing 5 secondary cases, was interrupted in eight weeks
    # with a 32-bed Kampala ETC now rehabilitated and standing.
    #
    # SOUTH SUDAN IS DELIBERATELY NOT CUT despite readiness rising from 29 % to
    # 72.5 %: its own full-scale simulation of 19-24 October concluded that it
    # CAN DETECT BVD BUT CANNOT YET CONTAIN IT SAFELY, and the exercise covered
    # one of 26 priority points of entry.  Detection capacity and containment
    # capacity are different quantities and this deliverable needs the second.
    "Central African Republic": 0.65,   # WHO readiness 38 %, lowest scored
    "South Sudan": 0.60,                # detects but cannot yet contain safely
    "Burundi": 0.58,                    # low EPR, lab and human-resource gaps, no WHO score
    "Republic of the Congo": 0.55,      # WHO readiness 50 %, thinnest evidence base
    "Angola": 0.47,                     # WHO readiness 64 %, intermediate
    "Uganda": 0.39,                     # 21-day quarantine for DRC returnees from 19 Nov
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
    "cases":  (0.405, 0.245, 0.650),
    "deaths": (0.585, 0.370, 0.845),
}
#   CASES: MEDIAN TRIMMED 0.410 -> 0.405 with the band WIDENED on both sides
#   (0.250 -> 0.245 and 0.645 -> 0.650).  A small move with a specific cause.
#     AGAINST a higher rate, and this is the single most important new fact in
#     this deliverable:
#       * THE AFRICA CDC SIX-MONTH REPORT, PUBLISHED 20 NOVEMBER (data cut
#         8 November), STATES THAT ONLY 11 % OF CONFIRMED CASES - 1,146 OF
#         10,659 WITH ONSET IN WEEKS 19-45 - AROSE FROM EXISTING CONTACT LISTS,
#         AGAINST A 95 % TARGET.  Eighty-nine per cent of the cases the system
#         found, it found outside the networks it was tracking.  That is the
#         most direct published measure of how much of this epidemic is invisible
#         to its own surveillance, it is worse than the ">80 % outside contact
#         lists" figure Africa CDC's DG gave on 15 November, and it is the
#         reason the median moves down rather than up.
#       * OF 573 ALERTS VALIDATED AS SUSPECT CASES ON 20 NOVEMBER, ONLY 292 WERE
#         TRANSFERRED TO A TRANSIT OR TREATMENT CENTRE - 281, OR 49 %, WERE NOT.
#         A suspect who is not transferred is a suspect who may never be tested.
#       * THE CONTACT DENOMINATOR GREW 38 % IN SIX DAYS (25,864 -> 35,643) WHILE
#         THE RATE FELL TO 81.2 %, leaving about 6,700 contacts unseen on
#         20 November alone.  The jump is a coverage or definition change that no
#         report explains, and Ituri's list has swung 14,368 -> 5,298 -> 16,222
#         within four days.  An unexplained denominator is not evidence of
#         better tracing.
#       * THE SHARE OF CONFIRMED CASES WITH AN IMPUTED ONSET DATE IS RISING:
#         September 12.2 %, October 18.9 %, NOVEMBER 23.1 %, with 1,911
#         confirmed cases all-time carrying no onset date at all - and the hub's
#         imputation model has not been refitted since 17 October, so late
#         November onsets are imputed from a five-week-old delay distribution.
#     FOR a higher rate, and it is why the trim is 0.005 rather than 0.030:
#       * THE NET WIDENED AND THE YIELD FELL.  4,246 samples against 4,142
#         (+2.5 %) at 10.50 % positivity against 11.01 %, a fourth consecutive
#         fall; Ituri ran 15 of 15 laboratories with ZERO samples pending on
#         20 November; the Yakoma laboratory came back online on 15 November.
#       * THE PUBLISHED MODEL'S OWN ASCERTAINMENT QUANTITIES NOW COME FROM A
#         CONVERGED FIT.  results-3559 carries a DRC national reporting fraction
#         of 0.513-0.617 (30 % CrI) and 0.371-0.799 (90 %), and a MEDIAN MODELLED
#         SYMPTOM-ONSET ASCERTAINMENT of 0.362-0.426 (30 %) and 0.269-0.551
#         (90 %).  THE TWO ARE NOT THE SAME QUANTITY and the model does not say
#         how they compose.  The spec asks for the share of true cases BY
#         SYMPTOM ONSET ever reported as confirmed, which is the SECOND of them,
#         and 0.405 sits just inside its 30 % band.  THE FIRST, at ~0.56, is the
#         strongest published argument that this deliverable is too pessimistic,
#         and the hi90 is widened to 0.650 to reflect it rather than ignore it.
#       * The model's cumulative infections to 20 November are 22,153-26,208
#         (30 % CrI) and 17,175-35,092 (90 %) against 11,762 confirmed, i.e.
#         1.5-3.0x - but INFECTIONS INCLUDE SUBCLINICAL ONES and are a larger
#         denominator than cases by onset, so that band is an upper bound on the
#         multiplier this deliverable reports, not a direct reading of it.
#     SIGNALS THAT COULD NOT BE ASSESSED: no serosurvey or seroprevalence study
#     exists for this outbreak; no capture-recapture or formal under-ascertainment
#     study exists; Africa CDC's own 30-40 % detection estimate dates from
#     20 August and has not been refreshed; no laboratory turnaround time is
#     published anywhere; and no national laboratory count exists in any SitRep
#     (only Ituri's 15 of 15, and a 12 November press-conference "more than two
#     dozen" processing 500-600 samples a day).
#
#   DEATHS: MEDIAN CUT 0.610 -> 0.585, band 0.390-0.860 -> 0.370-0.845.  THIS IS
#   THE LARGEST SINGLE MOVE IN THIS DELIVERABLE FOR FIVE RUNS AND IT IS MADE TO
#   CLOSE A DISCLOSED INCOHERENCE RATHER THAN BECAUSE DEATH REPORTING GOT WORSE.
#     THE BINDING CONSTRAINT IS THE IMPLIED TRUE CFR.  With medians (r_c, r_d)
#     the implied true case-fatality ratio is
#         (D/r_d) / (C/r_c) = reported CFR x (r_c / r_d),
#     so the deaths/cases reporting-rate RATIO is exactly the factor by which
#     this run says the true CFR is below the reported 0.491.  At last run's
#     1.488 the implied true CFR was 0.329; the published model's structural,
#     infection-based CFR is 0.518 (90 % CrI 0.403-0.635) and its delay-corrected
#     CONFIRMED CFR is 0.478 (0.447-0.511).  A ratio of 1.5 asserts that this
#     epidemic's true lethality is a THIRD below everything the model says.
#     CUTTING THE DEATH RATE TO 0.585 TAKES THE RATIO TO 1.444 - A FIFTH
#     CONSECUTIVE NARROWING, from 1.671 -> 1.646 -> 1.570 -> 1.488 -> 1.444 -
#     AND THE IMPLIED TRUE CFR TO 0.340, against a 90 % lower bound of 0.403.
#     THE GAP NARROWS FROM 0.074 TO 0.063.  IT IS NOT CLOSED, AND IT REMAINS THE
#     LARGEST DISCLOSED WEAKNESS OF THIS DELIVERABLE.
#     THE MODEL ALSO SUPPORTS THE CUT DIRECTLY, IF ITS QUANTITIES COMPOSE:
#     results-3559 carries death_ascertainment at 0.878-0.914 (30 %), and the
#     previous build carried death_confirmation at 0.356-0.443; if deaths must
#     be both ascertained AND confirmed, the implied share of true deaths
#     reported as CONFIRMED is roughly 0.31-0.41 - far BELOW even 0.585.  THE
#     COMPOSITION CANNOT BE VERIFIED (the methods page does not state it, and
#     this build's death_confirmation was not retrievable), which is why the cut
#     is 0.025 and not 0.200.
#     AGAINST THE CUT, and these are real: THE COMMUNITY-DEATH SHARE IMPROVED.
#     WHO AFRO Situation Report 27 puts week 46 at 59 % (142/239), THE LOWEST
#     WEEKLY SHARE SINCE AUGUST; WHO DON630 gives 62.8 % (452 of 720) since
#     28 October; this week's INSP swab-confirmed daily split gives 149 of 245
#     (60.8 %), down from 65.2 % over 15-20 November alone.  A death inside a
#     treatment centre is confirmed with near certainty, so a falling community
#     share argues for BETTER death reporting, not worse.  WHO also records that
#     "almost 90 % of registered deaths receive a safe and dignified burial".
#     THE OTHER SIDE OF THAT: Ituri completed only 59 of 87 EDS alerts on
#     20 November (67.8 %), the Bas-Uele greve seche left a corpse unswabbed
#     (a death that will never be confirmed, and the one piece of dated primary
#     evidence of PERMANENT loss this week), and THE 493 UNALLOCATED ITURI
#     DEATHS have now sat frozen for at least twenty-three days - 13.0 % of
#     Ituri's cumulative confirmed deaths, in the national total but attributable
#     to no health zone.
#     NET: the cut is made on the coherence argument, moderated by the genuine
#     improvement in the community-death share.  The lower tail is widened to
#     0.370 to carry the composed-model reading.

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
# days ending 20 November THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED -
# never-reported cases are not in the denominator, so this deliverable is pure
# delay.
#
# *** THE BIGGEST METHODOLOGICAL GAIN THIS DELIVERABLE HAS EVER HAD: A DIRECTLY
#     OBSERVED COMPLETION CURVE.  For seventeen runs the case profile has been
#     calibrated against a model's fitted 7-day share, with no observation of
#     the quantity the spec actually asks for.  THE BDBV MODELING HUB PUBLISHES
#     EIGHT DATED VERSIONS of `target-data/time-series.csv` (`as_of` 2026-08-18,
#     10-09, 10-17, 10-24, 11-01, 11-08, 11-15 and 11-22), each giving DRC
#     national confirmed cases BY ONSET WEEK as known on that date.  Differencing
#     the versions measures backfill directly:
#
#       onset week   as-of 11-01  11-08  11-15  11-22(latest)
#       2026-10-17       409        420    427      429
#       2026-10-24       381        482    496      528
#       2026-10-31       150        349    411      468
#       2026-11-07        --         68    279      418
#       2026-11-14        --         --     90      361
#
#     SHARE OF THE LATEST-VERSION TOTAL VISIBLE k WEEKS AFTER THE WEEK ENDS:
#       wk+0  32.1 %, 16.3 %, 24.9 %                 mean 24.4 %
#       wk+1  72.2 %, 74.6 %, 66.7 %                 mean 71.2 %
#       wk+2  95.3 %, 91.3 %, 87.8 %                 mean 91.5 %
#       wk+3  97.9 %, 93.9 %                         mean 95.9 %
#       wk+4  99.5 %, 100.0 %                        mean 99.8 %
#
#     THESE ARE BIASED UPWARD because the denominator is the CURRENT version,
#     which is itself still growing - onset week 10-24 went 496 -> 528 (+6.5 %)
#     between two consecutive versions FOUR WEEKS after the week ended.  A flat
#     DEFLATION OF 1.03 is applied to every point, a deliberately conservative
#     reading of that 6.5 %, and the result is smoothed across k:
#         TARGET cohort-averaged completion = 0.237, 0.690, 0.880, 0.930, 0.955
#     THE DELAY PARAMETERS BELOW WERE FITTED TO THOSE FIVE NUMBERS BY GRID
#     SEARCH, not chosen.  (The fit reproduces them as 0.236, 0.691, 0.875,
#     0.933, 0.953.)
#     NOTE WHAT THIS DOES TO LAST RUN: its case profile implied completion of
#     0.223, 0.747, 0.925, 0.964, 0.976.  IT WAS RIGHT AT wk+0 AND TOO FAST
#     EVERYWHERE ELSE - 0.747 against an observed 0.691 at +1, 0.925 against
#     0.880 at +2.  THE PROFILE IS THEREFORE SLOWED IN THE MIDDLE AND THE TAIL,
#     AND THAT IS THE MAIN CHANGE IN THIS DELIVERABLE.
#
# *** A SECOND, INDEPENDENT MEASUREMENT NOW EXISTS TOO, AND IT AGREES.
#     `auxiliary-data/weekly-reporting-delays-by-province.csv`, as_of 2026-11-22,
#     n = 9,904 CASE-LEVEL records: ONSET-TO-REPORT mean 7.10 days, median 5,
#     p25 3, p75 9, p90 14, p95 19, max 193, with roughly 65-70 % reported within
#     seven days on the fully observed weeks.  (Its last two onset weeks, mean
#     4.59 and 2.00 days, are right-truncation artefacts and are not used.)
#     By province for onsets 1-21 November: Ituri n=356 mean 5.88, Nord-Kivu
#     n=261 mean 5.02, Haut-Uele n=68 mean 5.63.
#     THE FITTED MEAN BELOW IS 7.7 DAYS AGAINST THAT OBSERVED 7.10, AND THE GAP
#     IS DELIBERATE: a line list of cases that HAVE been reported cannot see the
#     ones still waiting, so its mean is itself truncated downward.  The
#     completion curve can see them, and it is the quantity the spec asks for.
#     epiforecasts' independent fit puts the 7-day share at 0.542-0.558 (30 %
#     CrI), against this profile's F(7) = 0.512 - just below its band, where last
#     run sat just inside it.  THE PROFILE IS NOW SLOWER THAN THE MODEL AND
#     FASTER THAN NOTHING ELSE; it is anchored on the observed completion curve
#     in preference to either fit, and the disagreement is disclosed.
#
# *** THE DEATH ANCHOR REFRESHED AGAIN, AND MOVED ONLY SLIGHTLY.
#     INSP's SE45 bulletin (uploaded 2026-11-21, CNC meeting of 18 November)
#     carries the same slide SE43 and SE42 did:
#       "Liste lineaire (saisie recente incomplete) - deces confirmes : 434 vs
#        564 (-23 %) ; deces communautaires : 399 vs 510 (-22 %).  Sitrep
#        (18/10-07/11 vs 27/09-17/10) : 762 vs 660."
#     IMPLIED COMPLETENESS RATIO (a 21-day window observed at its end against the
#     same window observed 21-42 days later):
#         (434/564) / (762/660) = 0.7695 / 1.1545 = 0.6665
#     against SE43's 0.6554 and SE42's 0.5934.  THE DEATH BACKFILL IMPROVED
#     AGAIN, BUT ONLY 1.7 % THIS TIME AFTER 10.5 % LAST TIME - it is levelling
#     off.  The death profile is set so this run's value for the same statistic
#     lands at 0.615, i.e. 7.7 % SLOWER THAN THE EXTERNAL ANCHOR, holding last
#     run's 7.3 % conservative offset to within half a point.  THE OFFSET IS
#     HELD, NOT RE-FITTED, and the level moves with the anchor; nothing is
#     fitted to this run's own output.  The offset is retained because SE45's
#     extraction window ends 7 NOVEMBER and therefore cannot see the Bas-Uele
#     greve seche, the Tchomia strike or the 21 November Ituri combat.
#     THE DEATH TARGET IS BUILT FROM THE CASE TARGET rather than invented: the
#     per-horizon deaths/cases completion ratios of the PREVIOUS run's own fitted
#     pair (0.870, 0.905, 0.960, 0.982, 0.991 - deaths slower early, catching up
#     late) are applied to this run's case targets, giving 0.206, 0.624, 0.845,
#     0.914, 0.946, and the parameters were fitted to those jointly with the
#     SE-slide statistic.  A FLAT RATIO WOULD HAVE BEEN WRONG: it would stop
#     deaths ever catching up, which the burial-and-swab queue plainly does.
DELAY = {
    "cases":  {"mean": 7.7, "mean_log_sd": 0.14, "cv": 0.74, "cv_log_sd": 0.10,
               "tail_w": 0.095, "tail_w_sd": 0.035, "tail_mean": 40.0},
    "deaths": {"mean": 8.1, "mean_log_sd": 0.15, "cv": 0.73, "cv_log_sd": 0.12,
               "tail_w": 0.120, "tail_w_sd": 0.040, "tail_mean": 50.0},
}
#   CASES 7.2 -> 7.7 days, cv 0.62 -> 0.74, tail weight 0.080 -> 0.095, TAIL MEAN
#   25 -> 40.  The tail is where most of the change lives, and it is what the
#   observed completion curve demands: a distribution that reaches 69 % at +1
#   week but only 88 % at +2 and 95.5 % at +4 has a long, thin tail that a
#   25-day mean cannot produce.  The hub line list's max delay of 193 DAYS and
#   p95 of 19 days both support a tail this heavy.
#   DEATHS 8.2 -> 8.1 days, cv 0.65 -> 0.73, tail weight 0.090 -> 0.120, tail
#   mean 28 -> 50.  Same shape change, slightly stronger, as the burial queue
#   requires.  THE CASE-DEATH MEAN GAP NARROWS TO 0.4 DAYS while the TAIL gap
#   widens - i.e. this run says deaths are not much slower to arrive on average,
#   but their stragglers straggle considerably longer, which is what an
#   unswabbed corpse and a 20 % refusal rate look like in a delay distribution.
#   `tail_w_sd` is raised on both metrics (0.030 -> 0.035, 0.035 -> 0.040)
#   because the tail weight is now the dominant lever and its evidence base is
#   two to three onset weeks.
#   RESULTING PROFILES, as main() prints them: cases F(7) 0.512, F(14) 0.817,
#   F(21) 0.915, F(28) 0.946; deaths F(7) 0.474, F(14) 0.782, F(21) 0.888,
#   F(28) 0.923.
#   SIGNALS THAT COULD NOT BE ASSESSED: no DRC line list with onset dates is
#   published by INSP itself, so the hub's reconstruction is the only view of
#   the delay; NO FITTED DEATH-TO-REPORT DELAY EXISTS ANYWHERE for this
#   outbreak, so the 0.4-day case-death offset and the death tail weight are
#   this run's judgment on the observed burial queue; NO CURRENT LABORATORY
#   BACKLOG OR TURNAROUND FIGURE EXISTS IN ANY SOURCE (Ituri's "0 pending" on
#   20 November is the only queue observation of any kind, and Nord-Ubangi's 16
#   "reportes" the only contrary one); and the split between REFUSAL (permanent
#   loss, deliverable 4) and DEFERRAL (recoverable delay, here) is still made
#   from the burial tables' own wording, which does not separate refusal from
#   failure.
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

    print("WEEK GRID: Saturday-Friday (SitRep N-0191 was never published)")
    print("anchor %s: %d cases / %d deaths | anchor week new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"],
             WK_CASES, WK_DEATHS))
    print("  contaminated fortnight split: 23/10-06/11 = %d deaths -> %d + %d"
          " (INSP Sun-Sat weekly deaths %g:%g)"
          % (_DEATH_FORTNIGHT_23OCT_06NOV, _D_3010, _D_0611, *_SPLIT_W))
    for m in ("cases", "deaths"):
        print("  slopes %-6s 4wk %+.5f  6wk %+.5f  8wk %+.5f  12wk %+.5f"
              "  -> G_NOW %+.4f"
              % (m, SLOPES[m][4], SLOPES[m][6], SLOPES[m][8], SLOPE_12[m],
                 G_NOW[m]))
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
    print("  PROVINCE new (14 Nov -> 20 Nov, SIX days): %s"
          % ", ".join("%s %+d/%+d" % (k, v[0], v[1])
                      for k, v in sorted(PROV_NEW.items(), key=lambda kv: -kv[1][0])
                      if v[0] or v[1]))
    top = sorted(ZONE_NEW.items(), key=lambda kv: -kv[1][0])[:10]
    print("  TOP ZONES new cases: %s"
          % ", ".join("%s %+d (%+d deaths)" % (k, v[0], v[1]) for k, v in top))
    print("  Kasindi corridor %d of %d six-day cases = %.1f%% (last week %.1f%%)"
          % (CORRIDOR_NEW, SIXDAY_CASES, 100 * CORRIDOR_SHARE,
             100 * PREV_CORRIDOR_SHARE))
    print("  Uganda-facing Ituri zones (%s): %d new cases"
          % (", ".join(UGANDA_FACING_ITURI), UGANDA_FACING_NEW))
    print("  surveillance: samples %d (was %d, %+.1f%%), positivity %.2f%% "
          "(was %.2f%%); FIRST 4 DAYS %.2f%% at %.0f/day vs LAST 3 DAYS %.2f%% "
          "at %.0f/day; contact follow-up mean %.1f%% ending %.1f%%"
          % (LAB_SAMPLES_WEEK, PREV_LAB_SAMPLES,
             100 * (LAB_SAMPLES_WEEK / float(PREV_LAB_SAMPLES) - 1),
             100 * LAB_POSITIVITY, 100 * PREV_LAB_POSITIVITY,
             100 * FIRST4_POS, FIRST4_DAILY_SAMPLES,
             100 * LAST3_POS, LAST3_DAILY_SAMPLES,
             FOLLOWUP_MEAN, FOLLOWUP_DAILY[-1]))
    print("  deaths: community %d / CTE %d = %.1f%% community (swab basis, of the"
          " STATED %d; cumulative difference is %d)"
          % (sum(DEATHS_COMMUNITY_DAILY), sum(DEATHS_CTE_DAILY),
             100 * COMMUNITY_SHARE, DEATHS_STATED_TOTAL, WK_DEATHS))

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
    # (1a) THE HUB COMPLETION CURVE, the new external anchor for cases.
    HUB_OBS = [0.244, 0.712, 0.915, 0.959, 0.998]
    HUB_TGT = [0.237, 0.690, 0.880, 0.930, 0.955]
    tmc = lr["cases"]["trunc_median"]
    print("  HUB CHECK cases completion: observed(raw) %s -> target(deflated,"
          " smoothed) %s -> this run %s"
          % (["%.3f" % v for v in HUB_OBS], ["%.3f" % v for v in HUB_TGT],
             ["%.3f" % tmc[k] for k in range(5)]))

    # (1b) The SE45 line-list cross-check for deaths.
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
    se43 = (453.0 / 574.0) / (767.0 / 637.0)
    se42 = (403.0 / 597.0) / (727.0 / 639.0)
    print("  SE CHECK deaths: modelled completeness recent %.3f / older %.3f"
          " = %.3f   against INSP SE45 %.3f (SE43 %.3f, SE42 %.3f);"
          " run is %.1f%% slower than the anchor (last run held %.1f%%)"
          % (recent, older, recent / older, se45, se43, se42,
             100 * (1 - (recent / older) / se45), 7.3))
    cfgc = DELAY["cases"]
    shc = 1.0 / (cfgc["cv"] ** 2)
    scc = cfgc["mean"] / shc

    def Fc(t):
        if t <= 0:
            return 0.0
        return ((1.0 - cfgc["tail_w"]) * M.gamma_cdf(t, shc, scc)
                + cfgc["tail_w"] * (1.0 - math.exp(-t / cfgc["tail_mean"])))

    print("  profiles cases  F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          "  (model 7d share 30%% 0.542-0.558; hub line list ~0.65-0.70,"
          " itself right-truncated)"
          % (Fc(7), Fc(14), Fc(21), Fc(28)))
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
          " CFR %.3f (reported CFR %.3f; deaths/cases reporting ratio %.3f,"
          " was 1.488)"
          % (tc, td, td / tc, ANCHOR["deaths"] / float(ANCHOR["cases"]),
             rr_ratio))
    print("  COHERENCE model structural infection CFR 0.518 (90%% 0.403-0.635),"
          " delay-corrected confirmed CFR 0.478 (0.447-0.511): this run's"
          " implied true CFR %.3f is %s the 90%% structural band"
          % (td / tc, "inside" if 0.403 <= td / tc <= 0.635 else "BELOW"))
    print("  COHERENCE model cumulative infections 22,153-26,208 (30%%),"
          " 17,175-35,092 (90%%) vs this run's implied %.0f true cases:"
          " %s the 30%% band, %s the 90%% band"
          % (tc, "inside" if 22153 <= tc <= 26208 else "ABOVE",
             "inside" if 17175 <= tc <= 35092 else "outside"))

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
