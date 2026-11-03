#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run of 2026-11-03, anchor Sat 2026-10-31.

Fifteenth weekly run.  Every judgment call in this run is a NAMED PARAMETER
below with the dated evidence it rests on in the comment above it.  The engine
is `bdbv_model.py` (unchanged); this file is nothing but inputs.

    python3 reasoning/code/run_2026_11_03.py        # build the five CSVs
    python3 reasoning/code/validate_2026_11_03.py   # re-check every constraint

THE WEEK CONVENTION IS UNCHANGED FROM LAST RUN: SUNDAY-SATURDAY weeks ending on
a Saturday, which is INSP's own epi-week convention.  Unlike the three runs
before it, this run needs no justification for the choice and no imputation
anywhere: SitRep N-0170 for Saturday 31 October was published on 1 November and
uploaded on 2 November, so THE ANCHOR WEEK IS OBSERVED ON ALL SEVEN DAYS.

THE ONE STRUCTURAL CHANGE THIS RUN is in the Numbers candidate set: the single
eight-week trend candidate becomes the SAME THREE NESTED WINDOWS (4, 6, 8 weeks)
that already define `G_NOW` in Turning points, so the two deliverables now read
one trend estimate rather than two.  Section 3 documents why.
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
# epi-week convention (its SE bulletins run "18 au 24 octobre" for SE42).
# Week ending Sat 31 Oct 2026 = Sun 25 Oct - Sat 31 Oct.
FORECAST_DATE = "2026-11-03"
ANCHOR_DATE = "2026-10-31"          # end of the week ending Sat 31 Oct
CURRENT_WEEK_ENDING = "2026-10-31"  # the late-reporting cohort week
HORIZON_DATES = ["2026-11-07", "2026-11-14", "2026-11-21", "2026-11-28"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set.  Uganda is IN (its
# own outbreak closed in July 2026 and the spec's imported_case event explicitly
# covers "countries that have had cases before").  Kenya is OUT (no DRC land
# border) although it has 9 confirmed cases and 2 deaths, and Nigeria is OUT (no
# land border) although it confirmed a case on 20 October.  Tanzania's frontier
# with DRC runs across Lake Tanganyika with no land crossing, but it is a
# neighbour on the spec's definition and is kept.  Ordered by this run's
# assessed importation risk.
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
# 1. OBSERVED DATA  (all primary, from INSP daily SitReps; see the methods file)
# ===========================================================================
# *** THE ANCHOR IS FULLY OBSERVED AND NOTHING IS IMPUTED IN IT.
#
# Cumulative confirmed at each reporting date, INSP SitReps N-0164..N-0170,
# insp.cd, each read from its own PDF with `pdftotext -layout`.  "stated 24h" is
# that report's own FAITS SAILLANTS headline count; deaths are split
# (community + intra-CTE) in the source.
#
#  date      SitRep  published   cum cases  cum deaths  stated 24h     samples  pos.
#  Sun 25/10  N-0164  26/10        10,060      4,887    +96 / +46(40+6)   479  20.1%
#  Mon 26/10  N-0165  27/10        10,141      4,928    +81 / +41(28+13)  383  21.1%
#  Tue 27/10  N-0166  28/10        10,193      4,960    +52 / +32(20+12)  474  11.0%
#  Wed 28/10  N-0167  29/10        10,274      4,992    +78 / +32(18+14)  488  16.0%
#  Thu 29/10  N-0168  30/10        10,351      5,026    +77 / +34(20+14)  430  17.9%
#  Fri 30/10  N-0169  31/10        10,414    [5,058]    +63 / +32(23+9)   439  14.4%
#  Sat 31/10  N-0170  01/11        10,467      5,103    +53 / +45(26+19)  421  12.6%
#
# FILENAME NOTE: the convention changed mid-week.  N-0164..N-0167 are
# `SitRep_MVEBDB_<n>_<dd>_10_2026[_VF].pdf`; N-0168 is
# `final_draft_SitRep_MVEBDB_168_29_10_2026.pdf`; N-0169 and N-0170 are
# `final_draft_SitRep_MVE_RDC_N_<n>_<dd>-10-2026.pdf`.  All seven were
# downloaded and read; the reporting dates printed inside the documents are used.
#
# AUDIT OF THE SEVEN DAILY TRANSITIONS 24->31 OCTOBER.
#   * The eight-province Tableau 1 of N-0170 sums EXACTLY to the stated national
#     cumulative on both metrics: 7,412+2,479+460+92+3+13+2+6 = 10,467 and
#     3,483+1,382+204+27+1+4+1+1 = 5,103.  Printed CFR 48.8 % = 5,103/10,467.
#   * SIX of the seven case transitions equal that report's own stated 24h count
#     exactly.  THE EXCEPTION IS WEDNESDAY 28 OCTOBER (N-0167): it states 78 new
#     confirmed in Ituri/Nord-Kivu/Haut-Uele/Tshopo, but the cumulative advances
#     +81.  The whole gap is NORD-UBANGI, 3 -> 6, a province not named in that
#     day's headline - and the three cases arrive as a BRAND-NEW HEALTH ZONE,
#     YAKOMA, which does not exist in N-0163's Tableau 2 and carries 3 cases and
#     0 deaths in N-0170's.  That is a retrospective addition of a new focus, not
#     a counting error.  THE CUMULATIVE BASIS IS USED THROUGHOUT, so the anchor
#     week is 503 rather than the 500 the stated 24h counts sum to.
#   * ALL SEVEN DEATH transitions equal the stated 24h death count exactly:
#     46+41+32+32+34+32+45 = 262 = 5,103 - 4,841.
#   * THE ONE DASHBOARD ANOMALY, and why the anchor survives it.  N-0169 (30/10)
#     prints a national cumulative of 5,372 deaths and a CFR of 51.6 %, with
#     ITURI at 3,769 carrying a footnote: "Un exercice d'harmonisation des
#     donnees non ventilees a ete realise le 29 octobre 2026 entre le pilier
#     Gestion des donnees et le SGI provincial de l'Ituri.  Cet exercice a
#     entraine des ajustements des donnees rapportees dans la province."  Ituri's
#     cumulative deaths run 3,370 / 3,388 / 3,407 / 3,418 / 3,436 / **3,769** /
#     3,483 across 25-31 October: the harmonisation briefly surfaced about 333
#     UNALLOCATED deaths and they were withdrawn the next day.  5,103 is used
#     because (a) it is the sum of the seven stated daily increments on the
#     observed 24 October base and (b) N-0170's own province table reproduces it
#     exactly.  THE EPISODE IS NOT DISCARDED: it is direct evidence of a pool of
#     confirmed deaths not yet attributed, and it is cited in deliverables 4 and
#     5 rather than in the anchor.
#   * Laboratory arithmetic checks on all seven days: positives / samples
#     reproduces the stated positivity to the printed decimal every day.
#
# INDEPENDENT CONFIRMATION OF THE PREVIOUS WEEK BY INSP'S OWN WEEKLY BULLETIN:
#   The SE42 profile ("Situation epidemiologique du 18 au 24 Octobre 2026",
#   published 30 Oct, presented to the CNC meeting of 28 Oct) prints 509 new
#   confirmed cases and 280 deaths for 18-24 October against 478 / 225 for
#   11-17 October - exactly the previous run's anchor week, and one case above
#   the cumulative chain's 477 for the week before it (the known -1 Ituri
#   revision).  The Sunday-Saturday construction used here is therefore
#   validated against INSP's own weekly arithmetic for a second consecutive week.
CUM_AT_SAT_24_OCT = {"cases": 9964, "deaths": 4841}   # N-0163
CUM_AT_SAT_31_OCT = {"cases": 10467, "deaths": 5103}  # N-0170  <-- THE ANCHOR

WK_CASES = CUM_AT_SAT_31_OCT["cases"] - CUM_AT_SAT_24_OCT["cases"]    # 503
WK_DEATHS = CUM_AT_SAT_31_OCT["deaths"] - CUM_AT_SAT_24_OCT["deaths"]  # 262
ANCHOR = dict(CUM_AT_SAT_31_OCT)
#  -> ANCHOR 10,467 confirmed cases / 5,103 confirmed deaths at Sat 31 Oct 2026,
#     implied CFR 48.75 %, exactly the 48.8 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally and US CDC records
#     suspected cases and deaths as "temporarily excluded from the count", so
#     confirmed = total on the published basis.

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Saturday cumulative anchors read from their own SitReps: 29/08 N-0107 6,041 /
# 2,911; 05/09 N-0114 6,604 / 3,175; 12/09 N-0121 7,200 / 3,475; 19/09 N-0128
# 7,672 / 3,699; 26/09 N-0135 8,067 / 3,901; 10/10 N-0149 8,978 / 4,336; 17/10
# N-0156 9,455 / 4,561; 24/10 N-0163 9,964 / 4,841; 31/10 N-0170 10,467 / 5,103.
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
    ("2026-10-31", 503, 262),   # 9,964 -> 10,467 / 4,841 -> 5,103  <-- ANCHOR WEEK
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
#   cases   4wk +0.05076 (se 0.0171)  6wk +0.04279 (se 0.0146)  8wk -0.00403 (se 0.0199)
#   deaths  4wk +0.07157 (se 0.0369)  6wk +0.06098 (se 0.0143)  8wk +0.00634 (se 0.0234)
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}
FITS = {m: {w: _fit_next(s[-w:]) for w in (4, 6, 8)}
        for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}

# ===========================================================================
# 2. WHAT THE WEEK SAYS - the evidence the parameters below rest on
# ===========================================================================
# THE ANCHOR WEEK IS 503 CONFIRMED CASES AND 262 CONFIRMED DEATHS: cases
# essentially FLAT on the previous week's 509 (-1.2 %) and deaths DOWN 6.4 %
# from 280.  THE PREVIOUS RUN FORECAST 504 CASES AND 267 DEATHS AT +1.  Those
# are ratios of 0.998 and 0.981 - the most accurate +1 call of the series.
#
# (a) A HIGH PLATEAU WITH A RISING SHORT-WINDOW TREND.
#     Sun-Sat cases: 563 596 472 395 477 434 477 509 503.
#     Sun-Sat deaths: 264 300 224 202 213 222 225 280 262.
#     log steps, cases:  +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012
#     log steps, deaths: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066
#     Pairing to cancel the fortnightly oscillation:
#         w/e 17+24 Oct =  986 cases / 505 deaths
#         w/e 24+31 Oct = 1,012 cases / 542 deaths     +2.6 % / +7.3 %
#     THE NESTED WINDOWS NOW DISAGREE BY SIGN AND BY A LOT: four- and six-week
#     slopes are +5.1 % and +4.3 % per week on cases and +7.2 % and +6.1 % on
#     deaths, while the eight-week slopes are -0.4 % and +0.6 %, i.e. flat.  The
#     short windows are measuring the climb out of the 26 September trough of
#     395; the eight-week window still contains the mid-September peak.  NEITHER
#     IS WRONG, AND THE GAP IS THE HONEST STATEMENT OF WHERE THE EPIDEMIC IS:
#     a high plateau that stopped falling in late September and has drifted up
#     since, with the last two weeks flat at ~505.
#
# (b) THE DEATH PULLBACK IS REAL BUT PARTIAL, AND THE MIX WORSENED.
#     The reported weekly death/case ratio went 0.550 -> 0.521 against a
#     nine-week mean of 0.495 (log-sd 0.065).  It is the SECOND consecutive week
#     above 0.51 and the four-week mean is now 0.514.  BUT THE CHANNEL MIX MOVED
#     THE WRONG WAY: community deaths 175 and intra-CTE deaths 87 over the week,
#     a COMMUNITY SHARE OF 66.8 % against 61.9 % the week before.  A death that
#     happens outside care is a death that had to be found by corpse swab, so a
#     rising community share is an ascertainment risk even when the total falls.
#
# (c) NORD-KIVU HAS CAUGHT ITURI.  Province-level, Tableau 1 of N-0163 against
#     N-0170 (and SE42 for the week before):
#         Ituri        7,179 -> 7,412   233 new (was 261, -10.7 %)  46.3 % share
#         Nord-Kivu    2,251 -> 2,479   228 new (was 215, +6.0 %)   45.3 % share
#         Haut-Uele      436 ->   460    24 new (was 28)
#         Tshopo          77 ->    92    15 new (was 4)   *** x3.75
#         Nord-Ubangi      3 ->     6     3 new (was 1)   *** DOUBLED
#         Bas-Uele, Sud-Kivu, Sud-Ubangi: 0
#     Nord-Kivu's cumulative CFR is 55.7 % against Ituri's 47.0 %, so the mix
#     shift toward Nord-Kivu is still pushing the national CFR up (48.6 ->
#     48.8 %) even in a week when deaths fell.
#
# (d) HEALTH-ZONE DETAIL, computed from Tableau 2 of N-0163 and N-0170.
#         Beni (Nord-Kivu)   117 new,  70 deaths   586 -> 703   *** +46 % w/w
#         Bunia (Ituri)       66 new,  38 deaths 1,941 -> 2,007
#         Mandima (Ituri)     66 new,  35 deaths   422 ->   488
#         Oicha (N-Kivu)      23 new,   8 deaths    66 ->    89
#         Rwampara (Ituri)    20 new,  16 deaths 1,183 -> 1,203
#         Mambasa (Ituri)     20 new,  16 deaths    81 ->   101
#         Katwa (N-Kivu)      18 new,  13 deaths   659 ->   677
#         Mabalako (N-Kivu)   18 new,   3 deaths    98 ->   116
#     then Butembo 15, Nizi 14, Wamba 13, Mutwanga 13, Mangala 12, Lita 10,
#     Kabondo 9, Kalunguta 7, Lubero 6, Musienene 5, Mongbwalu 5, Isiro 5.
#     THREE READS MATTER FOR THE PARAMETERS BELOW.
#       * BENI IS THE ENGINE OF THE EPIDEMIC: 117 of 503 cases (23.3 %) and 70
#         of 262 deaths (26.7 %) in one health zone, up 46 % week on week.
#       * THE KASINDI-MPONDWE CORRIDOR IS LIT END TO END.  Beni 117, Oicha 23,
#         Mabalako 18, Butembo 15, Mutwanga 13, Kalunguta 7, Lubero 6,
#         Musienene 5, Biena 2 = 206 of 503 (41.0 %) on the Beni-Butembo-Kasindi
#         axis, tens of kilometres from the Ugandan border post at Mpondwe.
#       * ITURI'S OWN UGANDA-FACING ZONES WENT QUIET: Aru +2 (it took 12 the
#         week before), Ariwara 0, Mahagi 0, Tchomia +1.  THE UGANDA EXPOSURE
#         MOVED FROM THE LAKE ALBERT / ARU CROSSINGS TO THE KASINDI ROAD.
#
# (e) KISANGANI.  Tshopo's 15 cases are an urban cluster, not a scatter.  The
#     five Kisangani city health zones went
#         Kabondo 11 -> 20, Makiso-Kisangani 33 -> 37, Mangobo 10 -> 10,
#         Lubunga 1 -> 1, Tshopo ZS 3 -> 5
#     i.e. 58 -> 73, +15 (+25.9 %), after +4 the week before.  KISANGANI IS A
#     RIVER PORT OF ABOUT 1.6 MILLION PEOPLE AND THE HEAD OF NAVIGATION ON THE
#     CONGO.  INSP's own EpiEstim (SE42, window to 18/10) already had Kabondo at
#     Rt 1.67 [0.81-2.85], P(Rt>1) = 92 %, and Makiso-Kisangani at 1.13.  This
#     is the first week in which an urban cluster outside the Ituri/Nord-Kivu
#     core grew faster in percentage terms than the national total.
#
# (f) NORD-UBANGI SPREAD TO A SECOND FOCUS.  The CAR-facing province went 3 -> 6
#     confirmed, and the three new cases are a NEW HEALTH ZONE, YAKOMA, which
#     carries 3 cases and 0 deaths in N-0170 and does not appear in N-0163 at
#     all.  Wapinda, the first focus, is unchanged at 3 / 1.  Yakoma sits on the
#     Ubangi at the Uele/Mbomou confluence, directly opposite the Central
#     African Republic and about 100 km downriver from Wapinda.  THE PROVINCE
#     HAS NO EBOLA TREATMENT CENTRE AND REPORTED "ND" FOR ALERTS ON 31 OCTOBER.
#
# (g) SURVEILLANCE PROCESS INDICATORS: CONTACT TRACING UP, LABORATORY VOLUME
#     SHARPLY DOWN.  From the INSP dailies, 25-31 October:
#         contact follow-up rate  81.6 84.5 85.4 87.2 84.5 85.8 86.6
#           -> weekly mean 85.1 %, against 83.4 % the week before (and SE42
#              prints 87.1 % at 24 Oct against 80.0 % at 17 Oct)
#         contacts under follow-up 36,517 at 31 Oct against 37,552 at 24 Oct,
#           -2.8 % - the first contraction of the contact list in a month
#         suspects investigated / validated  57.0 95.9 97.2 98.4 99.0 78.7 97.6 %
#         transferred / investigated  78.2 52.6 52.1 47.4 65.0 57.9 44.5 %
#           -> weekly mean 56.8 %, but THE LAST DAY IS THE LOWEST OF THE WEEK
#         samples analysed 479 383 474 488 430 439 421 = 3,114, against 3,563
#           the week before: **-12.6 %**
#         positivity 503 / 3,114 = **16.2 %**, against 14.3 %
#     A NARROWER NET AT A HIGHER YIELD FINDING THE SAME NUMBER OF CASES is the
#     mirror image of last week's finding, and it is the single largest measured
#     change in the ascertainment pipeline this week.  It is why
#     SHADE_SURVEILLANCE flips from +1.5 % to -0.5 % below, and why the case
#     reporting rate in deliverable 4 is trimmed rather than raised again.
#
# (h) INSP'S OWN Rt ESTIMATES COOLED SHARPLY - but they are three weeks stale.
#     SE42's EpiEstim panel (21-day window to 18/10, extraction 25/10) puts the
#     five largest zones at or below one: MANDIMA 0.95 [0.79-1.13] P(Rt>1)=29 %
#     (it was 2.10, P=100 %, in SE41), Beni 1.02 P=57 % with r = -0.030
#     (halving in 23 days), Bunia 0.94 P=23 %, Rwampara 0.82 P=3 %, Katwa 0.93.
#     BUT the same panel puts r (the log-linear growth of onset-dated cases) at
#     +0.072 for Bunia (DOUBLING IN 10 DAYS) and +0.093 for Rwampara (DOUBLING
#     IN 7 DAYS) - Rt and r disagree, which the bulletin itself flags as the
#     signature of a recent change in incidence.  Zones above one: ARU 2.16
#     P=98 %, Bafwasende 1.96 P=99 %, KABONDO 1.67 P=92 %, Mutwanga 1.49 P=97 %,
#     Vuhovi 1.42, Rimba 1.41, Mambasa 1.37 P=95 %, Oicha 1.34 P=96 %,
#     Makiso-Kisangani 1.13, Isiro 1.12, Lubero 1.10, Lita 1.09, Nizi 1.07,
#     Mabalako 1.06, Nyankunde 1.05, Wamba 1.01.  TWELVE OF THE SIXTEEN ZONES
#     ABOVE ONE ARE IN NORD-KIVU OR ON THE TSHOPO/URBAN AXIS - the two places
#     that grew this week.  THE ESTIMATE THAT SAID MANDIMA WAS DOUBLING IN SEVEN
#     DAYS WAS WRONG (it delivered 66 against an expected 161), WHICH IS WHY THE
#     ZONE PANEL IS USED FOR GEOGRAPHY AND NOT FOR THE NATIONAL LEVEL.
#
# (i) INSP PUBLISHES ITS OWN RIGHT-TRUNCATION, AND IT IS LARGE.  SE42, on the
#     death line list: "Liste lineaire (saisie recente incomplete) - deces
#     confirmes : 403 vs 597 (-32 %) ; deces communautaires : 367 vs 498
#     (-26 %).  Sitrep (04/10-24/10 vs 13/09-03/10) : 727 vs 639 deces confirmes
#     (+14 %)."  The OCCURRENCE-dated line list for the most recent 21 days runs
#     32 % below the same window three weeks earlier WHILE THE REPORT-DATE
#     SERIES ROSE 14 % over comparable windows.  Combining the two gives a
#     completeness ratio of (403/597)/1.14 = 0.592 for the recent window against
#     the older one.  THIS IS THE ONLY PUBLISHED, DATED MEASUREMENT OF THE DEATH
#     BACKFILL ANYWHERE IN THIS OUTBREAK and deliverable 5 is validated against
#     it in section 7.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# EIGHT candidates for the week ending 7 November, blended in logs.  The
# weights are the judgment; the candidate values are arithmetic on the observed
# series or quotations from a named external source.
#
# *** THE STRUCTURAL CHANGE: the single eight-week trend candidate of the last
#     six runs becomes THE SAME THREE NESTED WINDOWS (4, 6, 8 weeks) THAT
#     DEFINE `G_NOW` IN TURNING POINTS.  The reason is in section 2(a): the
#     windows now disagree by SIGN (+5.1 %, +4.3 %, -0.4 % per week on cases),
#     so representing "the trend" by the eight-week window alone silently
#     asserted the most negative of the three.  Carrying all three, at weights
#     that still favour the longest, keeps Numbers and Turning points reading
#     one trend estimate instead of two.
#
# *** THE WHO 21-DAY CANDIDATE IS DROPPED.  WHO published NO weekly external
#     situation report in this window - No. 23 (data to 19 October) is still the
#     newest - and no new Disease Outbreak News.  Keeping the candidate would
#     weight the identical two-week-old +10.4 % a second time, and the week that
#     immediately followed that read came in at 503 against the 525.8 it
#     implied.  Its weight goes to the three trend windows.
CAND_FLAT = 503.0               # the anchor week, fully observed
CAND_CONTINUATION = 497.07      # 503 * (503/509) - one more step of the last log step
CAND_LEVEL_REVERSION_4 = 480.75  # mean(434, 477, 509, 503)
CAND_LEVEL_REVERSION_3 = 496.33  # mean(477, 509, 503)
CAND_TREND_4WK = FITS["cases"][4]   # 544.7, the 4-week log-linear fit, next step
CAND_TREND_6WK = FITS["cases"][6]   # 539.0
CAND_TREND_8WK = FITS["cases"][8]   # 471.2
CAND_PUBLISHED_MODEL = 560.0    # epiforecasts, see below

CAND_WEIGHTS = {"flat": 0.28, "continuation": 0.10,
                "level4": 0.12, "level3": 0.09,
                "trend4": 0.08, "trend6": 0.09, "trend8": 0.17,
                "published": 0.07}
#   FLAT 0.28 (was 0.30).  Still the largest single weight, and it has just been
#     vindicated: the previous run's flat-weighted central path produced 504
#     against an observed 503.  Trimmed only because the candidate set grew.
#   CONTINUATION 0.10 (was 0.14).  It has changed sign - the last log step is
#     -0.012, so this is now a mildly DOWN candidate rather than an up one.  Its
#     weight is cut because a single -1.2 % step after a +6.7 % step is the
#     series' ordinary fortnightly oscillation, not information.
#   LEVEL REVERSION, 4-week and 3-week, 0.21 combined (was 0.23).  The
#     three-week mean (496.3) and the anchor (503) are now within 1.3 % of each
#     other, so this candidate carries much less disagreement than it used to.
#   THE THREE TREND WINDOWS, 0.34 combined (the old trend8 0.18 plus the dropped
#     WHO candidate's 0.10 plus 0.06 from flat/continuation).  Within that,
#     8-WEEK KEEPS HALF (0.17) and the two short windows share the rest
#     (0.08 + 0.09).  The eight-week window is still weighted most because it is
#     the only one that spans a full turn of this series' oscillation and
#     because the short windows are measuring a recovery from a single low week
#     (395, w/e 26 September) that no longer describes the level.  But they are
#     no longer excluded: four and six weeks of data saying +4 to +5 % per week
#     is evidence, and last run's -0.030 long-run pull has already been shown
#     to be too steep.
#   PUBLISHED MODEL 0.07 (was 0.05).  epiforecasts/BVDOutbreakSize build
#     `results-3306`, released 31 October 2026, data cut 25 October (the
#     rendered site at epiforecasts.io/BVDOutbreakSize/dev was last updated
#     31 October; the national estimates page says 30 October).  Its own
#     one-week-ahead forecast is 556 confirmed cases (90 % CrI 379-785) for the
#     week to 1 November with R_t 1.02 (90 % CrI 0.74-1.43); its posterior
#     cumulative path gives 564 new confirmed to 1 Nov, 1,124 to 8 Nov, 1,694 to
#     15 Nov and 2,273 to 22 Nov, i.e. WEEKLY INCREMENTS OF 564, 560, 570, 579 -
#     A FLAT ~565/WEEK.  The second of those, 560, is the candidate, because it
#     covers 2-8 November, one day offset from this run's +1 week.
#     THE WEIGHT RISES SLIGHTLY, FOR TWO REASONS.  (i) ITS BIAS HAS HALVED:
#     its forecast week 26 Oct-1 Nov implies 477 over the six days that are now
#     observed, against an actual 407 - 17 % high, where the equivalent figure
#     a week ago was 45 %.  (ii) IT NOW AGREES WITH THIS RUN ON SHAPE: flat, not
#     growing, with R_t straddling one (30 % CrI 0.94-1.06, against 1.01-1.15 a
#     week ago - R HAS CROSSED BACK BELOW ONE AT THE 30 % LEVEL).
#     IT IS STILL CAPPED LOW because its published skill is poor and its bias is
#     signed: relative CRPS against a persistence baseline of 5.22 across
#     releases (bias +0.38, 90 % coverage 0.88) and 2.38 frozen (bias +0.31,
#     90 % coverage 0.77) on the confirmed-case stream - several times WORSE
#     than persistence, over-predicting at every horizon beyond 14 days, with
#     intervals that are too narrow.

assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_CANDS = {"flat": CAND_FLAT, "continuation": CAND_CONTINUATION,
          "level4": CAND_LEVEL_REVERSION_4, "level3": CAND_LEVEL_REVERSION_3,
          "trend4": CAND_TREND_4WK, "trend6": CAND_TREND_6WK,
          "trend8": CAND_TREND_8WK, "published": CAND_PUBLISHED_MODEL}
_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v) for k, v in _CANDS.items()))

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 0.990
#   DOWN 1.0 %, REVERSING LAST RUN'S +1.5 %.  A REPORTING effect, not a
#   transmission effect, and the only ascertainment term this run puts in the
#   mean.  THE DRIVER IS THE LABORATORY, AND IT IS A SUPPLY FAILURE WITH A
#   PRINTED CAUSE.  Samples analysed fell 3,563 -> 3,114 (-12.6 %) while
#   positivity rose 14.3 % -> 16.2 %, and N-0170 records the KISANGANI
#   LABORATORY IN "PRE-RUPTURE DE TAMPON MVE" (also on 28 October), two Radione
#   platform modules broken and a failing solar regulator cutting evening power,
#   and the BENI LABORATORY SHORT OF RNA-EXTRACTION KITS AND ALTONA 1.0/2.0 PCR
#   KITS.  Beni is 23 % of the national caseload and Kisangani is the fastest-
#   growing city in the outbreak.  Add a CTE partly burned at Bafwasende with
#   two confirmed cases absconded, a health-worker strike in Tshopo and
#   Bas-Uele on 29-31 October, Ituri's Kasenyi CTE not reporting for a provider
#   strike, 13 swab failures in Ituri (16.7 %), and a contact list that
#   contracted 37,552 -> 36,517.
#   AGAINST, which is why it is -1.0 % and not -3 %: the contact FOLLOW-UP RATE
#   rose (weekly mean 83.4 % -> 85.1 %) and suspect investigation ran at 89 % of
#   validated suspects.  AND THE SIGN IS GENUINELY TWO-SIDED: a reagent
#   stock-out that is resolved inside the horizon produces a BACKLOG REBOUND
#   rather than a continuing shortfall.  1.0 % of a 500-case week is five cases,
#   deliberately small against a documented disruption, because most
#   ascertainment loss from a laboratory queue is DELAY (deliverable 5) rather
#   than permanent non-reporting (deliverable 4).

SHADE_CONTROL_MEASURES = 1.000
#   SET TO EXACTLY NEUTRAL, and that is this run's judgment rather than a
#   default.  Three dated facts.  (i) Nord-Kivu's seven-day ban on entry from
#   Ituri ran 19-26 October and BENI GREW 46 % THROUGH IT (80 -> 117 confirmed);
#   the one measured control intervention of the window visibly did not bind in
#   the zone it was aimed at.  (ii) NO EXTENSION, LAPSE OR LIFTING OF THAT BAN
#   WAS ANNOUNCED ANYWHERE REACHABLE BY THE CUTOFF, so there is nothing to
#   model forward.  (iii) The Africa CDC emergency ministerial of 28 October
#   agreed to KEEP BORDERS OPEN, and its Director-General said in terms "we are
#   not winning"; its US$518 m six-month plan is less than half funded and the
#   DRC's own 180-day plan is costed at US$1.3 bn.  Whatever downward pressure
#   control measures exert inside a four-week horizon is carried by G_LONG,
#   where it belongs, and not asserted twice.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)
#   The +1 central path is therefore ESSENTIALLY FLAT, a little under 500
#   against an observed 503 - a weekly step of about -1 %.  That is almost
#   exactly what the previous run said (-0.55 %) and it is said with more
#   confidence this week, because that call was then scored at 504 against 503.

G_LONG = -0.008
#   RAISED AGAIN, from -0.015, and it is now within a hair of zero.  The
#   arithmetic case: THE EIGHT-WEEK SLOPE IS NOW -0.0040 (it was -0.0224 a week
#   ago) and the nine-week slope is -0.0135, while the four- and six-week slopes
#   are +0.0508 and +0.0428.  A long-run pull of -0.015 was steeper than the
#   LONGEST window supports, let alone the short ones.
#   IT IS NOT SET TO ZERO OR ABOVE, and the reasons are dated.  INSP's own
#   EpiEstim panel puts the five largest zones at or below one (Mandima 0.95,
#   Beni 1.02, Bunia 0.94, Rwampara 0.82, Katwa 0.93); national safe-burial
#   completion reached 95 % by 19 October; the independent real-time model's R_T
#   has crossed BACK BELOW ONE at the 30 % level (0.94-1.06, from 1.01-1.15);
#   and its own latest growth rate is -0.004 to +0.005 per day at 30 %, i.e.
#   indistinguishable from zero.
#   -0.008/week is a halving time of 87 weeks: over the whole four-week horizon
#   it moves the weekly count by about sixteen cases.  THE HONEST STATEMENT IS
#   THAT THIS RUN DOES NOT FORECAST A DECLINE; it forecasts a high plateau with
#   a very slight downward tilt and wide bands on both sides.

PHI = 0.75
#   Persistence of the path-level drift toward G_LONG.  Unchanged for seven runs.

TAU_DRIFT = 0.150
#   Path-level (persistent) uncertainty in the weekly rate.  Unchanged.  This is
#   the term that compounds fastest with horizon.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level:
#   one week's counting noise, present at every horizon and never accumulating.
#   CALIBRATION, AND IT IS NOW ESSENTIALLY EXACT.  Fourteen +1 pairs exist
#   (realised / forecast, cases):
#     0.701 1.082 1.208 0.772 0.846 1.177 0.963 0.796 0.842 1.463 1.052 1.128
#     1.084 0.998
#   geometric mean 0.9888, log-sd 0.2037.  The model's own implied +1 log-sd is
#   sqrt(1/110 + 0.100^2 + 0.150^2) = 0.2039.  THE EMPIRICAL AND MODEL-IMPLIED
#   WIDTHS AGREE TO WITHIN 0.1 % AND THE CENTRAL BIAS IS 1.1 % HIGH OVER
#   FOURTEEN RUNS.  No width change is taken and none is justified.  The run of
#   four consecutive ratios above one that worried the previous run has ended
#   with a 0.998.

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
    "flat": 262.0,                     # the anchor week
    "continuation": 262.0 * (262.0 / 280.0),   # 245.19
    "level4": (222 + 225 + 280 + 262) / 4.0,   # 247.25
    "level3": (225 + 280 + 262) / 3.0,         # 255.67
    "trend4": FITS["deaths"][4],       # 294.2
    "trend6": FITS["deaths"][6],       # 287.7
    "trend8": FITS["deaths"][8],       # 245.8
    "published": 256.0,                # epiforecasts results-3306, week 2 increment
}
_death_blend = math.exp(sum(CAND_WEIGHTS[k] * math.log(v)
                            for k, v in DEATH_CANDS.items())) * SHADE_SURVEILLANCE
_base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
RATIO_0 = round(_death_blend / _base1, 4)
#   -> RATIO_0 comes out at about 0.513, DOWN from 0.527.  The observed
#   Sunday-Saturday reported death/case ratios are
#       0.469 0.503 0.475 0.511 0.447 0.512 0.472 0.550 0.521
#   mean 0.495, log-sd 0.0650; the four-week mean is 0.514 and the anchor week's
#   0.521 is the second consecutive reading above 0.51.  0.513 lands on the
#   four-week mean almost exactly, having been derived rather than chosen.
#   THE PREVIOUS RUN'S 0.527 WAS SCORED AT 0.521 - right direction, right size -
#   so this is a small continuation of the same move, not a reversal.
#   WHAT KEEPS IT ABOVE THE NINE-WEEK MEAN OF 0.495: Nord-Kivu, whose cumulative
#   CFR is 55.7 % against Ituri's 47.0 %, is now 45.3 % of national new cases
#   (MSF puts its CFR at 59 %); the national cumulative CFR rose again, 48.6 % ->
#   48.8 %; and the independent model's structural CFR is 52.3 % (90 % CrI
#   41.0-64.1 %) with a delay-corrected confirmed CFR of 47.2 % (43.5-51.3 %).
#   WHAT KEEPS IT BELOW THE ANCHOR WEEK'S 0.521: the ratio has never stayed two
#   standard deviations high for long in this series and it has already begun to
#   revert (0.550 -> 0.521), and the eight-week death slope is +0.006, i.e. flat.

RATIO_SD = 0.060
RATIO_WEEK_SD = 0.060
#   BOTH TRIMMED from 0.065.  The empirical log-sd of the nine observed weekly
#   ratios is 0.0650, which the two components together already exceed; and the
#   event that widened them last week - the largest single-week ratio move of
#   the series - reverted this week exactly as the previous run forecast.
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
SEED = 20261103

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509 503
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012
#   nested windows: 4wk +0.0508, 6wk +0.0428, 8wk -0.0040; mean +0.0298
#   At +3.0 %/week the nominal doubling time is 23 weeks.
#   Rt proxy with a ~15-day serial interval: exp(0.0298 * 15/7) = 1.066.
#   The published model puts R_T at 0.94-1.06 (30 % CrI, 0.74-1.31 at 90 %) at
#   its 25 October cut and 1.02 (90 % CrI 0.74-1.43) on 1 November - THE SAME
#   SIDE OF ONE BUT LOWER, and its latest growth rate is -0.004 to +0.005 per
#   day at 30 %, i.e. indistinguishable from zero against this estimator's
#   +0.0043/day.  The gap is carried in TREND_BAND.
#   *** THE ESTIMATOR IS UNCHANGED AND ITS RISE IS MOSTLY MECHANICAL.  G_NOW for
#   cases went +0.0103 -> +0.0298 in one week while the observed week fell
#   1.2 %.  The reason is WINDOW ROLL-OFF: the eight-week window dropped the
#   596 of 12 September and the four- and six-week windows now sit entirely on
#   the recovery from the 395 trough.  This is stated rather than corrected,
#   because changing the estimator in the week it moves against the latest
#   observation is exactly how a trend rule gets fitted to its own output.
#
# NEW CONFIRMED DEATHS (Sun-Sat): 264 300 224 202 213 222 225 280 262
#   log steps: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066
#   nested windows: 4wk +0.0716, 6wk +0.0610, 8wk +0.0063; mean +0.0463
#   THE TWO METRICS STILL DO NOT SHARE A REGIME, but the gap narrowed: cases
#   +3.0 %/week against deaths +4.6 %/week, where a week ago it was +1.0 %
#   against +3.8 %.  Both metrics fell in the anchor week; both short-window
#   estimators still point up.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # +0.0298
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0463
#   The equal-weighted mean of three NESTED log-linear windows (4, 6 and 8
#   weeks).  It uses every observation in each window, weights the tightest fit
#   equally with the loosest, and does not let any single week dominate.  It is
#   now also, through section 3, the trend read that Numbers uses.

TREND_BAND = 0.0468
#   NARROWED from 0.059, and the narrowing is computed, not chosen.  It is the
#   four-way mean of two measures, per metric, of how well the current regime is
#   known:
#       2 sd across the three nested windows:  cases 0.0592, deaths 0.0700
#       2 se of the 6-week log-linear fit:     cases 0.0292, deaths 0.0287
#   whose mean is 0.04678.  The six-week fits tightened sharply on both metrics
#   (cases 0.0413 -> 0.0292, deaths 0.0422 -> 0.0287) because the series has
#   spent four weeks in a narrow band, while the cross-window disagreement grew
#   slightly.  One shared band is used because the spec asks for one
#   classification rule.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1196   band(2) 0.0908   band(3) 0.0789   band(4) 0.0722
#   At +1 this partitions next week's reported case count as
#       below 460      peak_decline (or the thin plateau sliver, see below)
#       460 - 584      continued_trend
#       above 584      reacceleration
#   and next week's reported death count as
#       below 244      peak_decline (or plateau)
#       244 - 309      continued_trend
#       above 309      reacceleration
#   The +1 central paths, 499 cases and 257 deaths, sit comfortably inside
#   `continued_trend` on both metrics - which is the honest statement that a
#   high plateau IS the current regime, and that a second flat week would be
#   its continuation rather than a change.

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region escapes the continued-trend region, which requires
#   band(h) < 0.10/h + |G_NOW|.  With band(1) = 0.1196 and G_NOW = +0.0298 on
#   cases, a thin sliver survives at +1 (net log change between -0.100 and
#   -0.0898); for deaths, with G_NOW = +0.0463, the sliver runs -0.100 to
#   -0.0733.  At +2 and beyond, 0.10/h falls faster than the band and the
#   plateau region is entirely contained in continued_trend, SO PLATEAU PRINTS
#   0.00 AT +2, +3 AND +4 ON BOTH METRICS.  This is derived, not excused: WHEN
#   THE CURRENT REGIME IS ITSELF CLOSE TO FLAT, A FLAT OUTCOME IS CONTINUATION,
#   NOT CHANGE.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, whose own outbreak ran May-July 2026 (20 confirmed /
# 2 deaths, last case confirmed 21 June, declared over).  THAT IS NINETEEN
# CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through the outbreak's largest weeks.
# Verified for this window three ways, all published 27 Oct - 2 Nov: the US CDC
# situation summary (updated 2 November, counts as of 31 October), the ECDC
# multi-country page (updated 30 October) and a country-by-country search in
# English, French and Portuguese.  No confirmed, probable, suspected or alert
# BDBV case was reported in any of the nine in the window.
#
# WHAT CHANGED THIS WEEK, AND WHY IT MOVES THE NUMBERS ANYWAY:
#   * THE NIGERIA GENOMICS POINT AT UGANDA.  Nigeria's health minister Pate
#     stated on 23 October (Reuters) that genomic analysis shows the Nigerian
#     virus DIFFERS FROM KENYA'S INDEX CASE BY ONE MUTATION - the first genetic
#     link between two exportations.  Africa CDC's Director-General said the
#     same day that the Nigerian patient stayed in Kampala and "never visited
#     the DRC", and that Africa CDC is investigating whether she and the Kenyan
#     index BOTH TRANSITED ENTEBBE ON 3 OCTOBER.  She had been travelling in
#     Uganda with her husband (France24, 26 October).  Uganda's health ministry
#     disputes the reading (Baryomunsi, 25 October) and NO AFRICA CDC CONCLUSION
#     HAS BEEN PUBLISHED.  If the published evidence is right, an undetected
#     infectious person was in Uganda in early October - ten weeks after Uganda
#     declared its outbreak over - and produced TWO international exportations
#     and ZERO detected Ugandan cases.  That is an argument that Uganda's
#     hazard is much larger than its zero count, and that Ugandan ascertainment
#     of transit cases is poor.
#   * NORD-UBANGI DOUBLED BY OPENING A SECOND FOCUS ON THE CAR RIVER FRONTIER.
#     3 -> 6 confirmed, the new cases forming the new health zone YAKOMA on the
#     Ubangi at the Uele/Mbomou confluence, ~100 km downriver from Wapinda.  The
#     province has NO EBOLA TREATMENT CENTRE, NEVER APPEARS IN THE DRC'S OWN
#     POINT-OF-ENTRY SCREENING TABLE, and reports "ND" in the national alerts
#     table.  The absconded Wapinda patient of 26 October has no published
#     follow-up.  CAR HAS STILL MADE NO PUBLIC STATEMENT ABOUT THE CLUSTER.
#   * KISANGANI GREW 26 %.  Tshopo 77 -> 92, of which the five Kisangani city
#     zones are 58 -> 73.  Kisangani is the head of navigation on the Congo and
#     the river corridor to Kinshasa and thence Brazzaville.
#   * KENYA'S OVERSEAS CONTACTS ARE NINE, NOT EIGHT, AND FIVE ARE IN THIS
#     NEIGHBOUR SET: 4 in Uganda, 1 in Tanzania (the others Dubai, 2 Thailand,
#     Italy).  All IHR-notified.  One Ugandan national crossed at Namanga on a
#     South Sudanese phone number.  Kenya's 42-day countdown HAS NOT STARTED.
#   * THE REGION DECIDED NOT TO CLOSE BORDERS.  The Africa CDC emergency
#     ministerial of 28 October agreed to keep borders open; its
#     Director-General said "we are not winning"; its US$518 m six-month plan is
#     less than half secured, with about US$54 m earmarked for neighbour
#     preparedness.
#   * TWO IMPORTATIONS HAVE NOW PRODUCED NO COMMUNITY TRANSMISSION ANYWHERE.
#     Nigeria's index was symptomatic in Abuja for 13 days before confirmation,
#     has 62 listed contacts, and HAS PRODUCED NO SECONDARY CASE; monitoring
#     ends 13 November.  All eight of Kenya's secondary cases were ALREADY IN
#     QUARANTINE AT ONSET and Kenya reports no community spread.  That is the
#     single strongest piece of evidence in this deliverable and it cuts the
#     conditional local-transmission probabilities below.
#
# THE OUTSIDE CHECKS ON THE ORDERING.  WHO's regional prioritisation as of
# 18 October (SitRep 23, still the newest) is Priority 1A = DRC and Kenya;
# Priority 1B = Uganda, Central African Republic, South Sudan, Republic of the
# Congo, Burundi, Rwanda; Priority 2 = Angola, Ethiopia, Tanzania, Zambia.  THIS
# RUN'S TOP SIX AND BOTTOM THREE MATCH THAT SPLIT EXACTLY.  The Lancet Infect
# Dis recalibrated SEIRD ensemble (Chamla et al., 25 June, R0 ~1.71) put the
# 12-week spillover probabilities at Uganda 94 %, South Sudan 69.3 %, Rwanda
# 8.6 %, Burundi 2.0 % - an ordering this run shares and a LEVEL it does not,
# for the reason in the Uganda note below.  Fanelli et al. (medRxiv v2,
# 4 September) place every DRC land neighbour in the continental high-risk
# quartile EXCEPT the Republic of the Congo, find readiness uncorrelated with
# risk (r = 0.12, p = 0.42) and the largest readiness gaps in South Sudan,
# Burundi and CAR - but EXCLUDE UGANDA FROM THE ANALYSIS ENTIRELY.
# WHO's formal risk assessment is unchanged since 14 August (DRC very high,
# land neighbours HIGH, elsewhere low) and its promised revision is still
# unpublished.

EXPOSURE_ELASTICITY = 0.75
#   LOWERED from 0.80.  Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  The elasticity says how much of a change in
#   the NATIONAL count should be passed through to BORDER exposure.  CORE AND
#   PERIPHERY DIVERGED AGAIN, AND MORE SHARPLY: the national total FELL 1.2 %
#   while the Beni-Butembo-Kasindi axis took 206 of 503 cases (41.0 %) with Beni
#   alone up 46 %, Kisangani up 26 % and a NEW border focus opening at Yakoma.
#   A lower elasticity passes less of any national decline through to the
#   border, which is what the geography now supports.  It is not lowered
#   further because the mechanism is real in the other direction too: a genuine
#   national reacceleration would raise border exposure, and that coupling is
#   what makes ANY_NEIGHBOUR dependent rather than independent.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case confirmed 14 October).

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0460 -> 0.0495, raised 7.6 %.
    #    (a) THE GENOMIC LINK.  Nigeria's virus differs from Kenya's index by
    #        ONE MUTATION (Pate, 23 Oct); Africa CDC says the Nigerian patient
    #        never visited DRC and is investigating a shared 3 October Entebbe
    #        transit.  Two exportations, a possible common Ugandan node, and no
    #        Ugandan case detected.  Carried as a RAISE, not a certainty,
    #        because Uganda disputes it and no conclusion is published.
    #    (b) THE HOTTEST DRC TRANSMISSION IS ON THE UGANDA AXIS AND GREW AGAIN.
    #        Beni 117 new (+46 % w/w) with 70 deaths, Oicha 23, Mabalako 18,
    #        Butembo 15, MUTWANGA 13 - and Mutwanga sits ON the border in the
    #        Rwenzori, on the Kasindi-Mpondwe road.  206 of the week's 503 cases
    #        are on that axis.  INSP's own Rt panel puts Mutwanga at 1.49
    #        (P(Rt>1) = 97 %) and Oicha at 1.34 (96 %); the published model's
    #        zone-level P(Rt>1) is highest at OICHA 78 % and BENI 72 %.
    #    (c) FOUR OF KENYA'S NINE OVERSEAS CONTACTS ARE IN UGANDA.
    #    (d) THE INFORMAL CHANNEL IS DOCUMENTED AND LARGE.  Kikuube district has
    #        MORE THAN 24 ILLEGAL LANDING SITES on Lake Albert with night
    #        crossings between 23:00 and 06:00.
    #    AGAINST, and these are the strongest mitigants of any neighbour:
    #    Ituri's own Uganda-facing zones WENT QUIET (Aru +2 after +12, Ariwara 0,
    #    Mahagi 0, Tchomia +1), so the Lake Albert / West Nile channel cooled
    #    even as the Kasindi one heated; the 25 October regime (21-day quarantine
    #    at the traveller's own expense, essential travel only, transit ban,
    #    passenger locator forms); NEW IN THIS WINDOW, the 28 October Kagadi /
    #    Lake Albert measures - cargo only, boats capped at two crew, both
    #    screened with 7-day monitoring, six marine officers per landing site,
    #    33 licensed boats at Ndaiga and round-the-clock UPDF Marine patrols;
    #    three Ugandan treatment units with 240 beds operating INSIDE DRC; and
    #    all 60 Ugandan contacts of the Kenyan index discharged on 25 October
    #    with none positive.
    #    LEVEL CHECK: 0.0495/week gives P(import by +4) = 0.18 and, at nineteen
    #    weeks of observed zero, exp(-19 * 0.0495) = 0.39 - the observed record
    #    is comfortably consistent with this hazard, where the ~0.08/week
    #    implied by the Lancet ensemble's 94 % over 12 weeks would give 0.22.
    "Uganda": 0.0495,

    # 2. CENTRAL AFRICAN REPUBLIC - 0.0205 -> 0.0245, the largest proportional
    #    raise this run (+19.5 %), on a dated DRC-side event.  NORD-UBANGI
    #    DOUBLED 3 -> 6 BY OPENING A SECOND HEALTH ZONE, YAKOMA, ON THE UBANGI
    #    FACING CAR - and it entered the table retrospectively, on 28 October,
    #    in a report whose narrative said no new health zone had been touched.
    #    The province has NO EBOLA TREATMENT CENTRE, is ABSENT FROM THE DRC'S OWN
    #    POINT-OF-ENTRY SCREENING TABLE ENTIRELY, and prints "ND" in the national
    #    alerts table: an affected province with no measured surveillance.  The
    #    absconded Wapinda patient of 26 October has no published follow-up.
    #    Wapinda was found through a cluster of suspect deaths rather than
    #    contact tracing and sits ~700 km from the Ituri epicentre, so the virus
    #    travelled that distance undetected once already.
    #    THE MITIGANT IS NEW AND IT IS REAL, which is why the raise is 0.0040 and
    #    not 0.0080: AFP filmed ACTIVE SCREENING ON 29-30 OCTOBER at the M'Poko
    #    Bac landing stage at Bimbo, Bangui - passengers disembarking one by one,
    #    handwashing, a briefing, a temperature and registration tent and a
    #    questionnaire, on BOTH ARRIVALS AND DEPARTURES, staffed by Eaux et
    #    Forets, Customs, Civil Protection and the internal security forces.
    #    That is the first CAR-side operational activity documented in this
    #    series.  AGAINST IT: Bangui is ~700 km downriver from Yakoma, the
    #    frontier is over 1,500 km and described as largely unmonitored, CAR's
    #    own epidemiologist is quoted "on n'est jamais prets", and the
    #    January-April preventive campaign used ERVEBO, a Zaire-ebolavirus
    #    vaccine of unproven value against BDBV.
    "Central African Republic": 0.0245,

    # 3. SOUTH SUDAN - 0.0190 -> 0.0185, trimmed again.  The DRC-side driver
    #    weakened for a third week: Haut-Uele contributed 24 cases against 28,
    #    and all of them are INTERIOR zones (Wamba 13, Isiro 5, Pawa 4) - DUNGU,
    #    the border zone, took ZERO and still stands at one cumulative case, now
    #    silent for more than five weeks.  Bas-Uele took zero.  NO SOUTH
    #    SUDAN-SPECIFIC ITEM OF ANY KIND DATED 24 OCTOBER - 3 NOVEMBER WAS FOUND
    #    in English; the most recent substantive record is the 19-24 October
    #    full-scale simulation exercise and a published readiness level across
    #    eleven pillars, up from 65 % on 8 October.  Still third, because the
    #    corridor volume is the largest of any DRC land border, Western Equatoria
    #    is kilometres from it, and Fanelli et al. place South Sudan in the
    #    largest readiness gap of the nine.  Juba airport and key points of entry
    #    run temperature screening and health declaration forms (ECDC, 27 Oct).
    "South Sudan": 0.0185,

    # 4. RWANDA - 0.0105 -> 0.0103, a token trim.  Nord-Kivu is the Rwanda-facing
    #    province and it is now half the epidemic - but the growth is in the
    #    NORTH of Nord-Kivu (Beni, Oicha, Mabalako, Mutwanga, ~350 km from Goma),
    #    GOMA TOOK ZERO NEW CASES AGAIN and still stands at one cumulative, and
    #    Sud-Kivu has been dormant at three cases since 29 May.  The decisive
    #    in-window datum is that MSF SUSPENDED ADMISSIONS AT ITS 40-BED MUNIGI
    #    UNIT IN GOMA "due to the small number of active cases".  The exposure is
    #    corridor volume - Goma-Gisenyi is one of Africa's busiest land crossings
    #    - not adjacent incidence.  NO RWANDA-SPECIFIC ITEM DATED IN THE WINDOW
    #    EXISTS in English or French, and the Rubavu-Goma crossing's status is
    #    contradicted across sources and unresolved.  It is not cut further
    #    because Rwanda runs reinforced land-PoE screening with over 665,000
    #    travellers screened via UHAI by 12 October - i.e. the flow is enormous -
    #    and a July 2026 mobility preprint found the Lancet ensemble
    #    MISCLASSIFIED Rwanda as low-risk.
    "Rwanda": 0.0103,

    # 5. REPUBLIC OF THE CONGO - 0.0068 -> 0.0092, raised 35 %, THE OTHER BIG
    #    MOVER.  Its risk runs through the river system and the leading indicator
    #    reversed hard: TSHOPO WENT 4 -> 15 NEW CASES, and the growth is URBAN
    #    KISANGANI (the five city health zones 58 -> 73, +25.9 %), the head of
    #    navigation on the Congo and the direct river corridor to Kinshasa and
    #    thence Brazzaville.  INSP's Rt panel has Kabondo at 1.67 (P(Rt>1) =
    #    92 %) and Makiso-Kisangani at 1.13, and BAFWASENDE at 1.96 (99 %) - a
    #    zone where part of the treatment centre was burned on 31 October and two
    #    confirmed cases absconded.  Nord-Ubangi's Yakoma is upriver on the same
    #    system.  Last run cut this hazard precisely because Tshopo stalled at
    #    +4; that reason has gone.  AGAINST: WHO judges the Brazzaville-Kinshasa
    #    flow a HIGH importation risk but that flow is conditional on KINSHASA
    #    being seeded, which has not happened in eight months; Fanelli et al.
    #    place the Republic of the Congo OUTSIDE the continental high-risk
    #    quartile, alone among the DRC's land neighbours; and a CEMAC
    #    preparedness workshop ran in Brazzaville 13-16 October with 119
    #    participants from six CEMAC states plus DRC, Burundi and Sao Tome.
    #    NO REPUBLIC-OF-THE-CONGO ITEM DATED IN THE WINDOW EXISTS beyond that.
    "Republic of the Congo": 0.0092,

    # 6. BURUNDI - 0.0074 -> 0.0072, essentially held.  The nearest transmission
    #    is Sud-Kivu's three cumulative cases in Miti-Murhesa, ~100 km from
    #    Gatumba, with nothing new since 29 May.  The pathway is transit via Goma
    #    or Bukavu rather than adjacency, and Goma is quiet.  NO BURUNDI-SPECIFIC
    #    ITEM DATED IN THE WINDOW EXISTS in French or English; THE MOST RECENT
    #    NATIONAL ITEM OF ANY KIND IS 1 JUNE 2026, and no item on the Bukavu or
    #    Uvira crossings exists at all.  Fanelli et al. place Burundi among the
    #    three largest readiness gaps in Africa, which is reflected in
    #    LOCAL_GIVEN_IMPORT rather than here.
    "Burundi": 0.0072,

    # 7. TANZANIA - 0.0044 -> 0.0045, held.  Its nearest affected DRC province
    #    (Sud-Kivu, 3 cases) is ~700 km from its nearest crossing and the
    #    frontier is a lake.  THE ONE NEW DATUM IS A LONG-RANGE ONE: one of
    #    Kenya's nine overseas contacts is in Tanzania, IHR-notified.  Tanzania's
    #    Travel Advisory No. 18 (17 October) requires an online health
    #    declaration from all arrivals by air, land and sea and 21-day follow-up
    #    for high-risk travellers.  No Tanzania-specific item dated in the window
    #    exists.
    "Tanzania": 0.0045,

    # 8. ZAMBIA - 0.0029 -> 0.0028, trimmed.  Five formal DRC crossings are
    #    screened (Kasumbalesa, Kashiba, Mokambo, Jimbe, Chembe) but the nearest
    #    affected province is ~1,000 km away, and Zambia's only 2026 event is two
    #    suspected cases on 30 May, BOTH NEGATIVE.  Fanelli et al. place it in
    #    the high-risk quartile on mobility but pair that with HIGH healthcare
    #    capacity and HIGH emergency preparedness.  No Zambia-specific item dated
    #    in the window exists.
    "Zambia": 0.0028,

    # 9. ANGOLA - 0.0022, held.  ANGOLA IS THE LARGEST INFORMATION VOID OF THE
    #    NINE AND THE VOID IS NOT A WEEK LONG BUT A YEAR: no Ebola item for
    #    Angola dated anywhere in 2026 was found in Portuguese, English or
    #    French.  The most recent record of any kind is a September 2025 point-
    #    of-entry assessment in Lunda Norte with 140 staff trained at Tchissanda,
    #    Fortuna and Nachire.  The hazard is held rather than cut BECAUSE the
    #    absence is of information, not of risk.
    "Angola": 0.0022,
}

LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones least able to hold it.  The ranking follows
    # Fanelli et al. (medRxiv v2, 4 Sep 2026), the one quantitative readiness
    # assessment covering eight of the nine, which finds the readiness gaps
    # largest in South Sudan, Burundi and CAR and identifies Zambia and Tanzania
    # as combining importation risk with high healthcare capacity AND high
    # emergency preparedness.  (It excludes Uganda entirely, which is why
    # Uganda's value is set from the Ugandan evidence instead.)
    #
    # EVERY VALUE EXCEPT UGANDA'S IS TRIMMED BY A FURTHER 0.02, ON THE STRONGEST
    # EVIDENCE THIS DELIVERABLE HAS EVER HAD.  Two importations into well-
    # resourced systems have now produced ZERO community transmission between
    # them.  Nigeria: index symptomatic in Abuja for THIRTEEN DAYS before
    # confirmation, 62 listed contacts, NO SECONDARY CASE, monitoring ends
    # 13 November - that is now most of two incubation periods.  Kenya: ALL EIGHT
    # secondary cases were already in quarantine at onset, no community spread,
    # 135 contacts traced and released on schedule.  The trim is still only 0.02
    # because neither country is a low-capacity neighbour, and because Kenya's
    # 42-day countdown has not started.
    #
    # UGANDA IS RAISED AGAIN, 0.42 -> 0.44, against that trend, for the reason in
    # SPREAD_HAZARD: in the scenario the genomics point to, a first confirmed
    # Ugandan case would be found as part of an EXISTING undetected chain rather
    # than at a border post - i.e. local transmission would already have happened
    # when the importation is recorded.
    "Central African Republic": 0.67,
    "South Sudan": 0.62,
    "Burundi": 0.60,
    "Republic of the Congo": 0.57,
    "Angola": 0.49,
    "Uganda": 0.44,
    "Rwanda": 0.39,
    "Zambia": 0.37,
    "Tanzania": 0.37,
}
#   ONE STRUCTURAL FACT APPLIES TO ALL NINE: there is no Bundibugyo vaccine.
#   Ervebo is rVSV-ZEBOV, a Zaire-ebolavirus vaccine, and SAGE concluded on
#   19 August 2026 that evidence was insufficient to support programmatic use
#   for BVD and that efficacy against BVD in humans remains unknown.  NO
#   NEIGHBOUR REPORTED ANY BDBV-RELEVANT HEALTH-WORKER VACCINATION IN THE WINDOW.
#
#   DRIVERS THAT COULD NOT BE ASSESSED, stated so the absences are not read as
#   zeros:
#     * IOM'S ENTIRE PUBLICATION SERIES WAS UNREACHABLE THIS WEEK (HTTP 403 to
#       every method tried), so THERE ARE NO POINT-OF-ENTRY SCREENING VOLUMES,
#       BORDER-ALERT COUNTS OR MOBILITY-CORRIDOR FINDINGS FOR ANY NEIGHBOUR in
#       this run.  That is the series' usual quantitative input on cross-border
#       movement and it is simply missing.
#     * NO WHO WEEKLY SITUATION REPORT WAS PUBLISHED, so there is no updated
#       neighbour-readiness table and no updated regional prioritisation.
#     * FIVE OF THE NINE - RWANDA, BURUNDI, REPUBLIC OF THE CONGO, TANZANIA AND
#       ZAMBIA - PRODUCED NO PUBLIC INFORMATION AT ALL dated in the window, and
#       ANGOLA HAS PRODUCED NONE IN 2026.  Their absence of cases is an absence
#       of any statement either way, not a positive denial.
#     * CAR has made no statement about the Nord-Ubangi cluster, and the
#       absconded Wapinda patient's fate is unpublished.
#     * No Africa CDC conclusion on the Nigeria exposure country is published.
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
    "cases":  (0.395, 0.250, 0.620),
    "deaths": (0.650, 0.430, 0.885),
}
#   CASES: MEDIAN HELD AT 0.395, UPPER TAIL WIDENED 0.580 -> 0.620.  The two
#   sides of the evidence moved in opposite directions this week and the honest
#   summary is "the centre did not move, the uncertainty grew".
#     AGAINST a higher rate, all dated in the anchor week: laboratory throughput
#     fell 12.6 % on printed REAGENT STOCK-OUTS at the Beni and Kisangani
#     laboratories while positivity rose 14.3 % -> 16.2 %; the contact list
#     CONTRACTED 37,552 -> 36,517; contact follow-up in Nord-Kivu was 79.3 %
#     with BENI AT 66.2 % and Kalunguta at 61.9 % - the worst follow-up in the
#     country is in the zone carrying 23 % of its cases; a CTE was partly BURNED
#     at Bafwasende with two confirmed cases absconded; a health-worker strike
#     ran in Tshopo and Bas-Uele; Ituri recorded 13 swab failures (16.7 %); and
#     a BRAND-NEW HEALTH ZONE (Yakoma) appeared retrospectively 700 km from the
#     epicentre, which is what an undetected chain looks like when it surfaces.
#     FOR a higher rate, and it is why the median is not cut: THE INDEPENDENT
#     REAL-TIME MODEL MOVED UP ACROSS THE BOARD at its 25 October cut.  Its
#     national DRC reporting fraction is now 0.531-0.639 at 30 % CrI and
#     0.394-0.825 at 90 %; its onset-curve "median modelled ascertainment" is
#     0.367-0.441 at 30 % and 0.270-0.560 at 90 %; and its cumulative-infection
#     estimate of 14,455-29,685 (90 %) against 10,060 laboratory-confirmed at
#     the cut implies 1.4-3.0x as many infections, i.e. a ratio of 0.33-0.70.
#     THE MODEL THEREFORE CARRIES THREE DIFFERENT ASCERTAINMENT NUMBERS, ~0.40,
#     ~0.49 AND ~0.59, DEPENDING ON WHICH QUANTITY IS READ, and its own note
#     says the posterior was pulled DOWN from a prior centred on 0.75.  The
#     published median here, 0.395, sits on the lowest of the three; the hi90 is
#     widened to 0.620 so that the band now covers all three.
#     WHAT KEEPS THE MEDIAN FAR BELOW 1, structural and unchanged: DRC counts
#     ZERO probable cases nationally and excludes suspected cases; Africa CDC
#     reports more than 70 % of new cases detected in the community among people
#     not previously listed as contacts; CDC's MMWR 75(35) of August 2026 records
#     an average of 10.6 CONTACTS PER CONFIRMED CASE AGAINST A TARGET OF 20 OR
#     MORE, which its authors say "suggest[s] underreporting and
#     underascertainment of case contacts" - a contact-tracing completeness
#     statement rather than a case multiplier, but one that bounds how much of
#     the transmission chain is being seen; a medRxiv analysis found
#     175 PEOPLE LEFT ITURI ISOLATION WITHOUT FORMAL DISCHARGE between 14 May and
#     17 June; WHO said on 14 July that the true toll is "at least double"
#     (a rate of at most 0.50); and the IHR Emergency Committee concluded on
#     28 August 2026 that true infections could be three to four times reported
#     - a rate of 0.25-0.33, which is where the lo90 sits.
#     NO SEROSURVEY, NO CAPTURE-RECAPTURE AND NO BURIAL-BASED BURDEN ESTIMATE
#     EXISTS FOR THIS OUTBREAK; every number above is model- or process-based.
#
#   DEATHS: 0.660 -> 0.650, trimmed, with both tails widened (0.450 -> 0.430,
#   0.890 -> 0.885).
#     AGAINST a higher rate: THE COMMUNITY SHARE OF CONFIRMED DEATHS ROSE
#     61.9 % -> 66.8 % (175 community against 87 intra-CTE over the week).  A
#     death outside care has to be found by corpse swab; a rising community
#     share is an ascertainment risk even in a week when the total fell.  And
#     the burial pipeline degraded where the deaths are: Nord-Kivu DEFERRED 48
#     BURIALS to the next day, 38 OF THEM IN BENI; Ituri performed 66 EDS of 91
#     alerts (72.5 %), swabbed 59 of 78 bodies and recorded 13 SWAB FAILURES
#     (16.7 %); BAS-UELE PERFORMED NO SAFE BURIAL AT ALL and has no functioning
#     CTE, with 50 suspects isolated in ordinary facilities.
#     FOR a higher rate: national safe-burial completion was still ~95 % on the
#     latest WHO reading (19 October) on requests up from ~140/day to ~180/day;
#     and the published model's own `death_ascertainment` parameter is
#     0.882-0.917 at 30 % CrI (0.789-0.955 at 90 %) - far above this figure.
#     THE MODEL'S COMPOSITION CANNOT BE VERIFIED HERE.  The same model also
#     carries `death_confirmation` at 0.398-0.497 (30 %); if the two compose
#     multiplicatively the implied share of true deaths reported as CONFIRMED is
#     about 0.40, well BELOW 0.650.  Without the model's methods page the
#     composition is not established, so both readings are recorded and the
#     band is widened rather than the median moved to either.
#   The deaths/cases reporting-rate ratio is 1.646, down from 1.671 - the second
#   consecutive narrowing.  Section 7.2 of the methods file quantifies the
#   tension between that ratio and the model's structural CFR, which is the
#   largest disclosed weakness of this deliverable.

# ===========================================================================
# 7. DELIVERABLE 5 - LATE REPORTING (recent-week backfill)
# ===========================================================================
# THE TWO-BASIS TRAP, restated because it determines the answer.
#   (a) REPORT-DATE BASIS.  Right-truncation of a COMPLETED week is ~zero: a
#       late case enters as a NEW case on its entry date and never revises the
#       week it belongs to.  That is a counting convention, not an absence of
#       delay.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for.  It IS right-truncated, and THIS WEEK, FOR THE FIRST TIME IN THE
#       SERIES, INSP PUBLISHED THE MAGNITUDE ITSELF.
# The cohort is the cases (by onset) and deaths (by date of death) in the seven
# days ending 31 October THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED - never-
# reported cases are not in the denominator, so this deliverable is pure delay.
#
# *** THE NEW EXTERNAL ANCHOR FOR DEATHS.  INSP's SE42 bulletin states, of its
#     own death line list: "Liste lineaire (saisie recente incomplete) - deces
#     confirmes : 403 vs 597 (-32 %) ... Sitrep (04/10-24/10 vs 13/09-03/10) :
#     727 vs 639 deces confirmes (+14 %)."  The occurrence-dated line list for
#     the most recent 21 days runs 32 % below the same window three weeks
#     earlier WHILE THE REPORT-DATE SERIES ROSE 14 %.  The implied completeness
#     of the recent window relative to the older one is
#         (403 / 597) / 1.14 = 0.592
#     and the model's own mean completeness over a uniform 21-day window
#     observed at its end, against the same quantity for a window observed 21-42
#     days later, is printed by main() below as a direct check.  NO SUCH
#     MEASUREMENT HAS EXISTED BEFORE IN THIS OUTBREAK.
#
# *** THE OTHER NEW DEATH-SIDE DATUM IS THE 29 OCTOBER HARMONISATION ITSELF.
#     It moved Ituri's cumulative confirmed deaths by +333 on the Tableau 1
#     basis (+314 on the same report's prose, which is internally inconsistent
#     with its own table by 19) IN ONE DAY, and was then withdrawn.  Whatever
#     else it was, it is a demonstration that a pool of confirmed deaths of that
#     order exists in the system unattributed.  333 is 1.27 weeks of deaths at
#     the anchor week's rate.
DELAY = {
    "cases":  {"mean": 7.4, "mean_log_sd": 0.13, "cv": 0.62, "cv_log_sd": 0.10,
               "tail_w": 0.075, "tail_w_sd": 0.03, "tail_mean": 25.0},
    "deaths": {"mean": 9.7, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
               "tail_w": 0.115, "tail_w_sd": 0.04, "tail_mean": 30.0},
}
#   CASES SLOWED, 7.2 -> 7.4 days, giving F(7) ~ 0.535, and the tail weight is
#   put back up 0.065 -> 0.075.  THIS GOES AGAINST THE PUBLISHED MODEL AND THE
#   REASON IS A DATE.  The model's "share of eventual reports arriving within 7
#   days of a median onset date" is now 0.542-0.558 at 30 % CrI and 0.517-0.584
#   at 90 % - UP from 0.527-0.542 a week ago, i.e. the model says case reporting
#   got FASTER.  BUT ITS DATA CUT IS 25 OCTOBER: it cannot see the reagent
#   stock-outs at the Beni and Kisangani laboratories printed on 28 and
#   31 October, the 12.6 % fall in samples analysed, the Bafwasende CTE fire of
#   31 October, or the Tshopo/Bas-Uele health-worker strike of 29-31 October.
#   F(7) is therefore placed just BELOW the model's 30 % band rather than inside
#   it (0.525 against a 30 % lower bound of 0.542), and the mean_log_sd is
#   widened 0.12 -> 0.13.
#   A SECOND, INDEPENDENT CHECK SAYS 7.4 DAYS IS IF ANYTHING OPTIMISTIC.  The
#   only line-list-grounded delay estimate published for this outbreak is
#   ONSET-TO-SAMPLE: mean 7.4 days (95 % CrI 5.3-13.5), median 4.8 days
#   (3.46-7.84), N = 129, a Gamma fitted with double-interval censoring and
#   right-truncation correction (Akilimali et al., NEJM 2026;395(6):610-612,
#   online 24 June 2026).  ONSET-TO-SAMPLE IS A LOWER BOUND ON ONSET-TO-REPORT,
#   and the same model puts report-to-laboratory-receipt at a further 4.83-5.38
#   days (30 % CrI).  Taken literally that would put onset-to-report well above
#   10 days and F(7) near 0.35.  It is NOT taken literally, because the model's
#   own fitted 7-day share - which is calibrated against the published onset
#   curve rather than against a 129-case sample from June - is 0.55, and because
#   a sample drawn early in an outbreak over-represents slow detections.  The
#   gap between 0.35 and 0.55 is why mean_log_sd is 0.13 rather than 0.08: at
#   90 % it spans a mean case delay of 6.0-9.2 days, i.e. F(7) roughly 0.43-0.63.
#   DEATHS SLOWED SLIGHTLY TOO, 9.6 -> 9.7 days, tail weight 0.110 -> 0.115.
#   The burial queue that makes deaths slower than cases got worse where the
#   deaths are: Nord-Kivu deferred 48 burials in one day (38 in Beni) against 50
#   a week earlier but on a smaller base, Ituri could not perform 25 of 91 and
#   recorded 13 swab failures, and BAS-UELE PERFORMED NONE AT ALL.  The move is
#   held to 0.1 days because the national safe-burial completion figure (95 % at
#   19 October) has not been updated and because the SE42 line-list check above
#   validates the EXISTING profile rather than demanding a slower one.
#   RESULTING PROFILES, as main() prints them: cases F(7) 0.525, F(14) 0.875,
#   F(21) 0.955, F(28) 0.974; deaths F(7) 0.396, F(14) 0.737, F(21) 0.882,
#   F(28) 0.937.  The case F(7) of 0.525 sits BELOW the published model's 30 %
#   band (0.542-0.558) and just inside its 90 % band (0.517-0.584), which is
#   exactly the intended placement: slower than a model that cannot see the last
#   six days, but not outside its range.
#   AND THE DEATH PROFILE IS NOW EXTERNALLY CHECKED.  Run against INSP's SE42
#   statement, the profile gives a completeness of 0.525 for a 21-day window
#   observed at its end against 0.943 for the same window observed 21-42 days
#   later, a ratio of 0.557, where INSP's own figures imply (403/597)/1.14 =
#   0.592.  THE TWO AGREE TO WITHIN 6 % RELATIVE, with this run's profile the
#   slightly slower of the two.  main() recomputes and prints both.
#   SIGNALS THAT COULD NOT BE ASSESSED: no line-list with onset dates is
#   published, so the delay distribution is never observed directly; NO FITTED
#   DEATH-TO-REPORT DELAY EXISTS ANYWHERE for this outbreak, so the 2.3-day
#   case-death offset and the tail weight are this run's judgment on the
#   observed burial queue; no current laboratory backlog figure exists in any
#   source (capacity, throughput and now stock-outs are published, queue length
#   is not); and the split between REFUSAL (permanent loss, deliverable 4) and
#   DEFERRAL (recoverable delay, here) is made from the daily burial tables'
#   own wording, which is not always explicit.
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
    M.emit_underreporting(f, os.path.join(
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

    # ---- the SE42 line-list cross-check, computed rather than asserted -----
    # INSP's own statement implies a completeness RATIO of (403/597)/1.14 =
    # 0.592 between a 21-day window observed at its end and the same window
    # observed 21-42 days later.  The delay profile used here implies:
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
    Fc = lambda t: ((1.0 - cfgc["tail_w"]) * M.gamma_cdf(t, shc, scc)
                    + cfgc["tail_w"] * (1.0 - math.exp(-t / cfgc["tail_mean"])))
    print("  profiles cases  F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          % (Fc(7), Fc(14), Fc(21), Fc(28)))
    print("  profiles deaths F(7) %.3f F(14) %.3f F(21) %.3f F(28) %.3f"
          % (F(7), F(14), F(21), F(28)))


if __name__ == "__main__":
    main()
