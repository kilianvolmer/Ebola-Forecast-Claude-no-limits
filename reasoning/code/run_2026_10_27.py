#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run of 2026-10-27, anchor Sat 2026-10-24.

Fourteenth weekly run.  Every judgment call in this run is a NAMED PARAMETER
below with the dated evidence it rests on in the comment above it.  The engine
is `bdbv_model.py` (unchanged); this file is nothing but inputs.

    python3 reasoning/code/run_2026_10_27.py        # build the five CSVs
    python3 reasoning/code/validate_2026_10_27.py   # re-check every constraint

*** THE ONE STRUCTURAL CHANGE THIS RUN: THE WEEK CONVENTION MOVES FROM
    MONDAY-SUNDAY TO SUNDAY-SATURDAY, AND THE ANCHOR MOVES FROM SUNDAY TO
    SATURDAY 24 OCTOBER, SO THAT THE ANCHOR IS FULLY OBSERVED.

    INSP had published SitReps up to reporting date Saturday 24 October at the
    cutoff; the Sunday 25 October report (N-0164) did not exist (probed 404 on
    three filename variants and absent from three pages of the media REST API,
    whose newest asset of any kind is N-0163 at 2026-10-26T06:34:38).  The two
    previous runs that met this situation IMPUTED the missing Sunday and BOTH
    UNDERSTATED THE WEEK - the 2026-10-13 run by 7.6 % and the 2026-10-20 run by
    about 8 %.  Rather than impute a third time, this run anchors on the last
    fully observed reporting date and uses Sunday-Saturday weeks throughout.
    This is not a contrivance: SUNDAY-SATURDAY IS INSP'S OWN EPI-WEEK
    CONVENTION.  Its SE41 bulletin covers "11 au 17 octobre" and prints 478
    confirmed cases / 225 deaths; the Sunday-Saturday cumulative chain used here
    gives 477 / 225 for the same span - a one-case difference, which is the
    known -1 Ituri revision.  `days_from_anchor` stays 7/14/21/28 and the
    horizon dates are Saturdays.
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
# epi-week convention (its SE bulletins run "04 au 10 octobre", "11 au 17
# octobre").  Week ending Sat 24 Oct 2026 = Sun 18 Oct - Sat 24 Oct.
FORECAST_DATE = "2026-10-27"
ANCHOR_DATE = "2026-10-24"          # end of the week ending Sat 24 Oct
CURRENT_WEEK_ENDING = "2026-10-24"  # the late-reporting cohort week
HORIZON_DATES = ["2026-10-31", "2026-11-07", "2026-11-14", "2026-11-21"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set.  Uganda is IN (its
# own outbreak closed in 2026 and the spec's imported_case event explicitly
# covers "countries that have had cases before").  Kenya is OUT (no DRC land
# border) although it now has 9 confirmed cases and 2 deaths, and NIGERIA is OUT
# (no land border, and not a neighbour on any definition) although it confirmed
# its first case on 20 October.  Tanzania's frontier with DRC runs across Lake
# Tanganyika with no land crossing, but it is a neighbour on the spec's
# definition and is kept.  Ordered by this run's assessed importation risk.
NEIGHBOURS = [
    "Uganda",
    "Central African Republic",
    "South Sudan",
    "Rwanda",
    "Burundi",
    "Republic of the Congo",
    "Tanzania",
    "Zambia",
    "Angola",
]

# ===========================================================================
# 1. OBSERVED DATA  (all primary, from INSP daily SitReps; see the methods file)
# ===========================================================================
# *** THE ANCHOR IS FULLY OBSERVED AND NOTHING IS IMPUTED IN IT.
#
# Cumulative confirmed at each reporting date, INSP SitReps N-0157..N-0163,
# insp.cd, each read from its own PDF with `pdftotext -layout`.  "stated 24h" is
# that report's own FAITS SAILLANTS headline count; deaths are split
# (community + intra-CTE) in the source.
#
#  date      SitRep  published     cum cases  cum deaths  stated 24h    samples  pos.
#  Sun 18/10  N-0157  19/10 20:11     9,552      4,602    +97 / +41(30+11)  500  19.4%
#  Mon 19/10  N-0158  21/10 05:05     9,637      4,646    +85 / +44(29+15)  514  16.5%
#  Tue 20/10  N-0159  21/10 21:06     9,704      4,687    +67 / +41(23+18)  462  14.5%
#  Wed 21/10  N-0160  24/10 08:30     9,765      4,727    +71 / +41(23+18)  580  12.3%
#  Thu 22/10  N-0161  24/10 10:55     9,816      4,757    +51 / +30(12+18)  545   9.4%
#  Fri 23/10  N-0162  25/10 10:11     9,876      4,803    +60 / +46(31+15)  450  13.3%
#  Sat 24/10  N-0163  26/10 06:34     9,964      4,841    +88 / +38(26+12)  512  17.2%
#
# FILENAME NOTE: the 23 October report is served as
# `SITREP_MVEBDB_163_23_10_2026.pdf` but is internally headed "SitRep
# N-0162/MVE-BDBV/23/10/2026", so the FILENAME is wrong and the document is
# N-0162.  The 24 October report is `SitRep_MVEBDB_163_24_10_2026.pdf` and is
# internally N-0163.  Both were downloaded and read; the reporting dates on the
# documents themselves are used.
#
# AUDIT OF THE SIX DAILY TRANSITIONS 18->24 OCTOBER.
#   * The eight-province Tableau 1 sums EXACTLY to the stated national
#     cumulative on all seven days, for both metrics (e.g. N-0163:
#     7,179+2,251+436+77+3+13+2+3 = 9,964 and 3,355+1,262+190+27+1+4+1+1=4,841).
#   * Five of the six case transitions equal that report's own stated 24h count
#     exactly.  THE EXCEPTION IS WEDNESDAY 21 OCTOBER (N-0160): it states 71 new
#     confirmed and 41 deaths, but the cumulative advances only +61 and +40, and
#     the whole gap is in NORD-KIVU (2,146 -> 2,163 = +17 against a stated 27;
#     deaths 1,199 -> 1,210 = +11 against a stated 12).  N-0160 also prints the
#     identical death split (23 community + 18 CTE) as N-0159 the day before,
#     and its Nord-Kivu health-zone count drops 17/34 -> 16/34 for two days
#     before returning to 17/34.  That is a RETROSPECTIVE DE-DUPLICATION in
#     Nord-Kivu, not a missing day.  THE CUMULATIVE BASIS IS USED THROUGHOUT, so
#     the anchor week is 509 rather than the 519 the stated 24h counts sum to -
#     a 1.9 % difference, in the conservative direction.
#   * Laboratory arithmetic checks on all seven days: positives / samples
#     reproduces the stated positivity to the printed decimal every day.
#
# INDEPENDENT CONFIRMATION OF THE ANCHOR CHAIN:
#   WHO AFRO Weekly External Situation Report 23 (data as of 19 Oct, published
#   ~22 Oct) states DRC 9,637 / 4,646 - exactly N-0158.
#   WHO Disease Outbreak News DON622 (data to 20 Oct, published 23 Oct) states
#   9,704 / 4,687 - exactly N-0159.
#   ECDC's multi-country page (updated 26 Oct, data to 24 Oct) states
#   9,964 / 4,851.  THE CASE FIGURE MATCHES; ITS DEATH FIGURE IS TEN HIGHER THAN
#   INSP'S 4,841.  INSP's own province table sums to 4,841, so 4,841 is used and
#   the ECDC figure is recorded as an unexplained +10.
CUM_AT_SAT_17_OCT = {"cases": 9455, "deaths": 4561}   # N-0156
CUM_AT_SAT_24_OCT = {"cases": 9964, "deaths": 4841}   # N-0163

WK_CASES = CUM_AT_SAT_24_OCT["cases"] - CUM_AT_SAT_17_OCT["cases"]    # 509
WK_DEATHS = CUM_AT_SAT_24_OCT["deaths"] - CUM_AT_SAT_17_OCT["deaths"]  # 280
ANCHOR = dict(CUM_AT_SAT_24_OCT)
#  -> ANCHOR 9,964 confirmed cases / 4,841 confirmed deaths at Sat 24 Oct 2026,
#     implied CFR 48.58 %, exactly the 48.6 % INSP printed that day.  DRC reports
#     ZERO probable cases and ZERO probable deaths nationally and US CDC records
#     suspected cases and deaths as "temporarily excluded from the count", so
#     confirmed = total on the published basis.

# ---------------------------------------------------------------------------
# THE WEEKLY SERIES, SUNDAY-SATURDAY, REPORT-DATE BASIS.
# Saturday cumulative anchors read from their own SitReps: 29/08 N-0107 6,041 /
# 2,911; 05/09 N-0114 6,604 / 3,175; 12/09 N-0121 7,200 / 3,475; 19/09 N-0128
# 7,672 / 3,699; 26/09 N-0135 8,067 / 3,901; 10/10 N-0149 8,978 / 4,336; 17/10
# N-0156 9,455 / 4,561; 24/10 N-0163 9,964 / 4,841.
#
# ONE HISTORICAL SATURDAY IS MISSING: 3 October (N-0142 was never published -
# 404 on three filename variants and absent from the media API).  It is NOT
# imputed.  Instead the pair is SPLIT USING INSP'S OWN PUBLISHED WEEKLY FIGURE:
# the SE40 bulletin ("Situation epidemiologique MVE du 04 au 10 octobre 2026")
# prints 434 new confirmed cases and 222 deaths for the week ending 10 October,
# so the week ending 3 October is the observed two-week total minus that:
#     w/e 03/10 cases  = (8,978 - 8,067) - 434 = 477
#     w/e 03/10 deaths = (4,336 - 3,901) - 222 = 213
# The two-week total is observed exactly, so this split cannot move any window
# that contains both weeks.  The SE41 bulletin independently validates the whole
# construction: it prints 478 / 225 for 11-17 October against 477 / 225 here.
WEEKLY_HISTORY = [          # (week_ending, cases, deaths)
    ("2026-09-05", 563, 264),   # cumulative chain 6,041 -> 6,604 / 2,911 -> 3,175
    ("2026-09-12", 596, 300),   # 6,604 -> 7,200 / 3,175 -> 3,475
    ("2026-09-19", 472, 224),   # 7,200 -> 7,672 / 3,475 -> 3,699
    ("2026-09-26", 395, 202),   # 7,672 -> 8,067 / 3,699 -> 3,901
    ("2026-10-03", 477, 213),   # two-week total minus INSP's published SE40
    ("2026-10-10", 434, 222),   # INSP SE40 bulletin, published 19 Oct
    ("2026-10-17", 477, 225),   # 8,978 -> 9,455 / 4,336 -> 4,561 (INSP SE41: 478/225)
    ("2026-10-24", 509, 280),   # 9,455 -> 9,964 / 4,561 -> 4,841  <-- ANCHOR WEEK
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


CASES_SERIES = [w[1] for w in WEEKLY_HISTORY]
DEATHS_SERIES = [w[2] for w in WEEKLY_HISTORY]

# Nested log-linear windows, computed rather than typed:
#   cases   4wk +0.02893 (se 0.0296)   6wk +0.02425 (se 0.0206)   8wk -0.02241 (se 0.0201)
#   deaths  4wk +0.08339 (se 0.0325)   6wk +0.04230 (se 0.0211)   8wk -0.01191 (se 0.0232)
SLOPES = {m: {w: _loglin(s[-w:])[0] for w in (4, 6, 8)}
          for m, s in (("cases", CASES_SERIES), ("deaths", DEATHS_SERIES))}

# ===========================================================================
# 2. WHAT THE WEEK SAYS - the evidence the parameters below rest on
# ===========================================================================
# THE ANCHOR WEEK IS 509 CONFIRMED CASES AND 280 CONFIRMED DEATHS, the largest
# case week since 12 September and the largest death week since 12 September.
#
# (a) FOUR WEEKS WITHOUT A DECLINE ON CASES, AND A SHARP RISE IN DEATHS.
#     Sun-Sat cases: 477, 434, 477, 509.  Sun-Sat deaths: 213, 222, 225, 280.
#     Pairing to cancel the fortnightly oscillation:
#         w/e 03+10 Oct =  911 cases / 435 deaths
#         w/e 17+24 Oct =  986 cases / 505 deaths     +8.2 % / +16.1 %
#     The four- and six-week log-linear slopes are POSITIVE on both metrics; the
#     eight-week slopes are negative (-0.022 cases, -0.012 deaths) and shrinking
#     toward zero.  DEATHS ARE THE SIGNAL THIS WEEK: +24.4 % week on week, with
#     a four-week slope of +8.3 %/week.
#
# (b) THE DEATH RISE IS NOT A SWAB-BACKLOG ARTEFACT.  Both death channels rose:
#     community deaths 142 -> 174 (+22.5 %) and intra-CTE deaths 83 -> 107
#     (+28.9 %), so the community SHARE actually fell 63.1 % -> 61.9 %.  A pure
#     corpse-swab backlog would raise the community channel alone.  The national
#     cumulative CFR rose 48.2 % -> 48.6 % in one week, the largest weekly move
#     in the series.  The reported weekly death/case ratio is 0.550, against a
#     series mean of 0.492 (sd 0.033) - about two standard deviations high.
#
# (c) THE GEOGRAPHY INVERTED.  Province-level, from Tableau 1 of N-0156 and
#     N-0163 (w/e 24 Oct vs INSP's SE41 for w/e 17 Oct):
#         Ituri       6,918 -> 7,179   261 new  (x0.932; was 280)   51.3 % share
#         Nord-Kivu   2,036 -> 2,251   215 new  (x1.405; was 153)   42.2 % share
#         Haut-Uele     408 ->   436    28 new  (x0.966; was  29)
#         Tshopo         73 ->    77     4 new  (x0.286; was  14)
#         Nord-Ubangi     2 ->     3     1 new
#         Bas-Uele, Sud-Kivu, Sud-Ubangi: 0
#     NORD-KIVU IS NOW THE ENGINE at 42 % of national new cases, up from 32 %,
#     while Ituri fell for the first time in three weeks.  Nord-Kivu's
#     cumulative CFR is 56.1 % against Ituri's 46.7 %, which is most of the
#     national CFR rise.
#
# (d) HEALTH-ZONE DETAIL, computed from Tableau 2 of N-0156 and N-0163.  The
#     five largest zones of the anchor week:
#         Mandima (Ituri)      92 new,  62 deaths   330 -> 422
#         Beni (Nord-Kivu)     80 new,  56 deaths   506 -> 586
#         Bunia (Ituri)        60 new,  33 deaths 1,881 -> 1,941
#         Mabalako (N-Kivu)    24 new,   6 deaths    74 ->  98
#         Rwampara (Ituri)     23 new,  15 deaths 1,160 -> 1,183
#     Then Katwa 20, Mutwanga 18, Butembo 17, Wamba 17, Oicha 16, Vuhovi 16,
#     Kalunguta 14, Mambasa 13, Nizi 12, ARU 12.
#     INSP'S OWN EpiEstim ESTIMATES (SE41 deck, 21-day window to 11/10, data
#     extracted 18/10) put Mandima at Rt 2.10 [1.74-2.50], P(Rt>1) = 100 %,
#     r = +0.094/day, DOUBLING IN 7 DAYS, with 161 [132-198] cases expected in
#     the following 7 days - it delivered 92.  Bafwasende Rt 2.84 (3 cases);
#     Bunia 0.89, Katwa 0.86, Rwampara 0.72, Beni 0.99 are at or below one.
#     The epidemic is a small number of very hot zones inside a flat national
#     total, which is why the national series oscillates.
#
# (e) SURVEILLANCE PROCESS INDICATORS TURNED ROUND IN THE ANCHOR WEEK - but the
#     turn is ONE WEEK OLD AND MEASURED ONLY ON INSP'S OWN DAILY TABLES, because
#     WHO's weekly cascade figures still cover 12-18 October and show the
#     OPPOSITE.  Both are recorded here rather than the convenient one.
#       WHO SitRep 23 (12-18 Oct, i.e. the week BEFORE the anchor week): average
#       daily contacts requiring follow-up 33,611 against 28,466 (+18.1 %) with
#       AVERAGE FOLLOW-UP PERFORMANCE 79.0 %, DOWN from 81.4 %; alerts 23,290
#       (3,327/day, +26.1 %) at 99.1 % verification; 3,654 validated as suspected
#       cases, 3,574 investigated, and 1,715 (48.0 %) ISOLATED AND TRANSFERRED
#       WITHIN 24 HOURS, DOWN from 48.9 %.
#       INSP daily, the anchor week itself (18-24 Oct): contact follow-up rate
#       76.9, 77.8, 79.7, 84.8, 89.1, 88.4, 87.1 - a weekly mean of 83.4 % against
#       81.4 % for the week before, with ITURI GOING 69.9 % -> 92.2 % (Bunia is no
#       longer the 26.0 % outlier it was on three consecutive days) and the
#       contact list GROWING 32,744 -> 37,552 (+14.7 %).  On INSP's own
#       suspect-transfer line - investigated suspects transferred to a treatment
#       centre on the day - the series runs 232/468 = 49.6 % (18 Oct), 236/449 =
#       52.6 % (23 Oct), 237/375 = 63.2 % (24 Oct).  Ituri opened 35 of 38 IPC
#       rings (92.1 %) against 8 of 22 (36.4 %) a week earlier.
#       SAFE BURIALS, the one weekly series where WHO and INSP agree on
#       direction: WHO records national SDB requests at ~180/day in October
#       against ~140 in September and COMPLETION RISING FROM ~81 % IN EARLY
#       OCTOBER TO 95 % BY 19 OCTOBER on a three-day moving average.
#     The honest summary is that the cascade was deteriorating through 18 October
#     and improved over the following six days.  SHADE_SURVEILLANCE below is
#     sized for one week of improvement, not for a trend.
#
# (f) AGAINST THAT, NORD-KIVU'S CONTAINMENT IS DEGRADING WHERE ITS CASES ARE
#     GROWING.  N-0163: rings open 14/22 (63.6 %) "avec des gaps a Katwa, Beni
#     et Oicha"; households decontaminated 8/17 (47.1 %) and "aucun menage
#     decontamine n'a ete dote"; mean IPC/WASH score of eight assessed
#     facilities 28.4 %; "50 EDS sont reportes au jour suivant faute d'accord
#     des familles"; suspect beds 97.9 % saturated (188/192) and 147 patients
#     managed outside a CTE/CT.  In Ituri 22 of 78 safe burials (28.2 %) could
#     not be performed, with resistance at Bambu, Mangala, Fataki and Mandima.
#
# (g) LABORATORY VOLUME ROSE AND POSITIVITY FELL SLIGHTLY.  Samples analysed,
#     Sunday-Saturday: w/e 17 Oct 3,070 (438.6/day), w/e 24 Oct 3,563
#     (509.0/day), +16.1 %.  Positivity 15.5 % -> 14.3 %.  Testing is not the
#     binding constraint (26 laboratories, capacity >4,700/day); the constraint
#     is sample collection and referral, which is exactly what improved in (e).
#     A wider net at slightly lower yield finding MORE cases is a true-incidence
#     signal diluted by an ascertainment signal, and both are in the mean below.
#
# (g2) WHO NOW SAYS THE EPIDEMIC IS INTENSIFYING, AND ITS OWN 21-DAY COMPARISON
#     HAS FLIPPED SIGN.  Weekly External Situation Report 23 (data to 19 Oct):
#     "National daily incidence increased steadily from May, reaching its highest
#     levels in late July and mid-August, before fluctuating at persistently high
#     levels through September.  Following a decline in late September, incidence
#     rebounded in early October.  THE MOST RECENT SEVEN-DAY MOVING AVERAGE
#     INDICATES A MODEST UPWARD TREND, SUGGESTING RENEWED INTENSIFICATION OF
#     TRANSMISSION."  Its 21-day comparison (29 Sep-19 Oct against 8-28 Sep) is
#         cases  1,328 -> 1,466   +10.4 %
#         deaths   644 ->   692   + 7.5 %
#     against the -18.4 % the same comparison gave a week earlier.  By province:
#     Ituri cases +3.7 % but DEATHS +23.8 %; Nord-Kivu cases +22.6 %, deaths
#     +26.3 %; Haut-Uele cases -1.2 %, deaths +8.6 %; Tshopo deaths +42.9 %.
#     Largest absolute zone increases: MANDIMA 87 -> 216 (+148.3 %), Mambasa
#     12 -> 45 (+275.0 %), Mabalako 22 -> 47 (+113.6 %), Oicha 17 -> 28 (+64.7 %),
#     Beni 158 -> 194 (+22.8 %).  50 of 66 health zones reported a case in the
#     last 21 days; 31 increased and 21 decreased.  WHO adds: "The increase in
#     confirmed deaths, particularly in Ituri and Nord-Kivu, reflects a worsening
#     mortality burden alongside rising national case incidence."
#     THE INDEPENDENT REAL-TIME MODEL AGREES AND HAS CROSSED ONE.  The
#     epiforecasts build of 23 October (data cut 20 Oct) puts R_T at 1.08
#     (30 % CrI 1.01-1.15, 90 % 0.78-1.49) with P(R_t > 1) = 0.684 and a latest
#     growth rate of +0.005/day; the build on the 27 September cut had R_T at
#     0.74-0.86 (30 % CrI).  R CROSSING ONE BETWEEN THOSE TWO CUTS IS THE SINGLE
#     LARGEST MODEL-SIDE CHANGE OF THIS WINDOW.
#     This evidence is why the eight-week trend candidate's weight is cut from
#     0.25 to 0.18 below and why a WHO 21-day candidate is added.
#
# (h) CONTROL MEASURES.  Nord-Kivu's provincial government banned entry of
#     travellers from Ituri for seven days from Monday 19 October, capped
#     transport loads and burial attendance, suspended mass gatherings, and held
#     a "Stop Ebola Day" on 19 October that closed schools, markets and shops in
#     Beni, Butembo, Oicha, Lubero-centre and Kasindi-Lubiriha (ACP; Reporter.cd;
#     Rio Times).  ALL OF THAT FELL INSIDE THE ANCHOR WEEK, not the forecast
#     window: the 509 was measured through a day of closure.  NO SOURCE FOUND AT
#     THE CUTOFF STATES WHETHER THE SEVEN-DAY BAN (expiring ~26 October) WAS
#     EXTENDED - that is an explicit open item.  Vaccination reached a
#     cumulative 1,660 people against a 13,202 target (12.6 %), with Haut-Uele's
#     programme halted by a generator failure at the Isiro EPI depot; at ~500
#     confirmed cases a week this is not yet an epidemiological intervention,
#     and Ervebo is in any case a Zaire-ebolavirus vaccine of unproven efficacy
#     against BDBV.
#
# (i) OUTSIDE DRC, TWO NEW COUNTRIES, NEITHER A NEIGHBOUR.  NIGERIA confirmed
#     its first case on 20 October - a traveller who arrived FROM UGANDA on
#     3 October, with onset on 7 October and confirmation on 20 October, a
#     THIRTEEN-DAY detection delay; WHO's DON622 (23 Oct) states available
#     information does not indicate she travelled to DRC, which if correct means
#     the exposure was in Uganda.  Uganda's health minister disputed this on
#     25 October.  SWITZERLAND received the patient by medical evacuation on
#     26 October.  Kenya is at 9 confirmed / 2 deaths with its last case on
#     20 October and all eight secondary cases detected inside quarantine.
#     None of this enters the DRC Numbers forecast; all of it enters section 4.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# ------------------------------- the +1 central path, as a weighted log-blend
# Six candidates for the week ending 31 October, blended in logs.  The weights
# are the judgment; the candidate values are arithmetic on the observed series.
CAND_FLAT = 509.0               # the anchor week, fully observed
CAND_CONTINUATION = 543.1       # 509 * exp(ln(509/477)) - one more step up
CAND_LEVEL_REVERSION_4 = 474.25  # mean(477, 434, 477, 509)
CAND_LEVEL_REVERSION_3 = 473.33  # mean(434, 477, 509)
CAND_TREND_8WK = 439.9          # 8-week log-linear fit evaluated at the next week
CAND_PUBLISHED_MODEL = 687.0    # epiforecasts results-3151, see below
CAND_WHO_21DAY = 525.8          # 509 * 1.104 ** (7/21), see below

CAND_WEIGHTS = {"flat": 0.30, "continuation": 0.14,
                "level4": 0.14, "level3": 0.09,
                "trend8": 0.18, "published": 0.05, "who21": 0.10}
#   FLAT 0.30, unchanged.  The anchor week is fully observed and this is the
#     first run with no imputed day anywhere in its anchor.
#   CONTINUATION 0.14 (was 0.10).  Raised because WHO independently reports a
#     "modest upward trend" in the seven-day moving average, and because THE LAST
#     FOUR +1 forecasts in this series have ALL UNDERSHOT.
#   LEVEL REVERSION, 4-week and 3-week, 0.23 combined (was 0.28).  509 is the
#     highest of the last four weeks and one week is not a trend - but the case
#     for mean reversion is weaker when the mean itself is being revised up.
#   8-WEEK TREND 0.18 (was 0.25).  It is the only candidate that still points
#     down, at -0.0224/week, and it has the tightest standard error in the
#     series (0.0201).  ITS WEIGHT IS CUT BECAUSE WHO'S OWN 21-DAY COMPARISON
#     NOW CONTRADICTS IT: 1,328 -> 1,466 cases, +10.4 %, where the same
#     comparison a week earlier was -18.4 %.  An eight-week window that still
#     slopes down is mostly measuring the distance from the mid-September peak.
#   WHO 21-DAY 0.10, NEW THIS RUN.  WHO's 21-day growth of +10.4 % is
#     +3.3 %/week, giving 509 * 1.033 = 525.8.  It is included as a separate
#     candidate rather than folded into the trend windows because it is computed
#     by a different organisation on a different window from a different
#     extraction of the same line list, and because it is the quantitative form
#     of the "renewed intensification" judgment quoted in section 2(g2).
#   PUBLISHED MODEL 0.05 (was 0.07).  epiforecasts/BVDOutbreakSize build
#     `results-3151` (commit 7704956, published 23 Oct 2026, DATA CUT ADVANCED TO
#     20 OCTOBER) forecasts 658 new confirmed cases (90 % CrI 475-901) for the
#     week to 27 October and 1,366 cumulative over 14 days; interpolating its
#     cumulative to the week 25-31 October gives 687.  ITS CUT-TO-24-OCTOBER
#     IMPLIED COUNT IS 376 AGAINST AN OBSERVED 260, i.e. IT IS ALREADY RUNNING
#     45 % HIGH FOUR DAYS INTO ITS OWN FORECAST WEEK, which is why the weight is
#     cut again.  Its published skill is consistent with that: relative CRPS
#     against a persistence baseline of 5.24 across releases (bias +0.39,
#     n = 143) and 2.39 frozen (bias +0.31, n = 308) on the confirmed-case
#     stream, i.e. several times WORSE than persistence.  It keeps a seat
#     because it is the only independent real-time model on this outbreak and
#     because it AGREES IN SIGN with this run: R_T 1.08 (90 % CrI 0.78-1.49),
#     P(R_t > 1) = 0.684, latest growth rate +0.005/day.

assert abs(sum(CAND_WEIGHTS.values()) - 1.0) < 1e-12
_blend = math.exp(
    CAND_WEIGHTS["flat"] * math.log(CAND_FLAT)
    + CAND_WEIGHTS["continuation"] * math.log(CAND_CONTINUATION)
    + CAND_WEIGHTS["level4"] * math.log(CAND_LEVEL_REVERSION_4)
    + CAND_WEIGHTS["level3"] * math.log(CAND_LEVEL_REVERSION_3)
    + CAND_WEIGHTS["trend8"] * math.log(CAND_TREND_8WK)
    + CAND_WEIGHTS["published"] * math.log(CAND_PUBLISHED_MODEL)
    + CAND_WEIGHTS["who21"] * math.log(CAND_WHO_21DAY))   # 501.2

# ------------------------------------------------------------------- shades
SHADE_SURVEILLANCE = 1.015
#   UP 1.5 %.  A REPORTING effect, not a transmission effect, and the only
#   ascertainment term this run puts in the mean.  Over the anchor week the
#   contact follow-up rate rose from a 81.4 % weekly mean to 83.4 % with Ituri
#   going 69.9 % -> 92.2 %; the contact list grew 14.7 %; INSP's own daily
#   suspect-transfer ratio went 49.6 % (18 Oct) -> 52.6 % (23 Oct) -> 63.2 %
#   (24 Oct); Ituri's IPC rings went 36.4 % -> 92.1 %; national safe-burial
#   completion reached 95 % by 19 October against ~81 % in early October; and
#   sample throughput rose 16.1 %.  A surveillance system that follows more
#   contacts and refers more suspects CONFIRMS MORE OF THE SAME EPIDEMIC.
#   THE SIZE IS DELIBERATELY SMALL, for two reasons.  First, 1.5 % of a 500-case
#   week is seven cases, well inside one day's noise, and most of an
#   ascertainment gain lands as variance rather than level.  Second, WHO's
#   WEEKLY cascade figures for 12-18 October move the OTHER WAY (follow-up
#   79.0 % against 81.4 %, 24-hour referral 48.0 % against 48.9 %), so the
#   improvement rests on six days of INSP dailies and has not yet been
#   corroborated by the weekly series.

SHADE_CONTROL_MEASURES = 0.995
#   DOWN 0.5 %, and deliberately tiny.  The Nord-Kivu restrictions ran 19-26
#   October; their effect on TRANSMISSION appears in reported counts only after
#   an incubation period plus a reporting delay, i.e. mostly in horizons +2 and
#   +3, which is where G_LONG carries it rather than here.  Their effect on
#   REPORTING was a single closed day, and it fell inside the anchor week.
#   Whether the ban was extended past 26 October is not published at the cutoff.

PLUS1_CENTRAL = _blend * SHADE_SURVEILLANCE * SHADE_CONTROL_MEASURES   # 506.2
MU_DRIFT = math.log(PLUS1_CENTRAL / WK_CASES)                          # -0.00550
#   The +1 central path is therefore ESSENTIALLY FLAT at 506 against an observed
#   509, where the previous run's central path was a 2.5 % weekly decline.  That
#   change is driven by evidence rather than by re-weighting taste: WHO's 21-day
#   comparison flipped from -18.4 % to +10.4 %, WHO's text went from "no
#   sustained downward trajectory evident" to "renewed intensification of
#   transmission", and the independent real-time model's R_T crossed one.

G_LONG = -0.015
#   RAISED from -0.030, in two steps.  (i) The eight-week slope is -0.0224 and
#   the nine-week window no longer exists on the Sunday-Saturday basis; the
#   four- and six-week slopes are +0.029 and +0.024, so -0.030 asserted more
#   decline than any window shorter than eight weeks supports.  (ii) WHO's
#   21-day comparison and the real-time model's R_T both now point UP, so the
#   long-run pull cannot be as steep as the eight-week fit alone would make it.
#   IT IS NOT SET TO ZERO OR ABOVE, because four distinct forces act downward
#   inside a four-week horizon and all four are dated: the Nord-Kivu movement
#   restrictions of 19 October, whose transmission effect lands in horizons +2
#   and +3; safe-burial completion reaching 95 %; the contact-tracing recovery
#   in Ituri; and INSP's own EpiEstim putting Bunia 0.89, Katwa 0.86, Rwampara
#   0.72 and Beni 0.99 - four of the five largest zones - at or below one.
#   -0.015/week is a halving time of 46 weeks: a decline so shallow that over
#   the whole four-week horizon it moves the weekly count by about 30 cases.

PHI = 0.75
#   Persistence of the path-level drift toward G_LONG.  Unchanged for six runs.

TAU_DRIFT = 0.150
#   Path-level (persistent) uncertainty in the weekly rate.  Unchanged.  This is
#   the term that compounds fastest with horizon.

SIGMA_LEVEL = 0.100
#   Transitory weekly shock to the latent level; accumulates as a random walk.

NB_SIZE_CASES = 110
#   Negative-binomial dispersion of the reported count around its latent level:
#   one week's counting noise, present at every horizon and never accumulating.
#   cv = 1/sqrt(110) = 0.0953 at a mean of 500.
#   CALIBRATION.  Thirteen +1 pairs now exist (realised / forecast, cases):
#     0.701 1.082 1.208 0.772 0.846 1.177 0.963 0.796 0.842 1.463 1.052 1.128
#     and a PROVISIONAL 1.084 for the 2026-10-20 run (see the methods file:
#     that run's target week ends on the unpublished Sunday 25 October, so it is
#     scored on its observed Monday-Saturday 412 scaled by the two most recent
#     observed Sunday completion factors).
#   Geometric mean 0.988, log-sd 0.2120 on the thirteen.  The model's own
#   implied +1 log-sd is sqrt(0.0953^2 + 0.100^2 + 0.150^2) = 0.2029, within 5 %
#   of the empirical value, SO NO WIDTH CHANGE IS TAKEN.  But THE LAST FOUR
#   RATIOS ARE ALL ABOVE 1 (1.463, 1.052, 1.128, 1.084), which is the
#   quantitative form of the finding that
#   this series keeps declining less than it is forecast to - and it is why the
#   flat and continuation weights rose this run rather than the band widening.

# -------------------------------------------------- deaths, tied to cases
LAG_W = 0.45
#   Deaths in week k are generated from 0.45 * (week k-1 latent cases) +
#   0.55 * (week k latent cases).  Deaths lag cases by roughly half a week in
#   this series.

RATIO_0 = 0.527
#   RAISED from 0.478.  The reported weekly death/case ratio, Sunday-Saturday:
#     0.469 0.503 0.475 0.511 0.447 0.512 0.472 0.550
#   mean 0.492, sd 0.033; the anchor week's 0.550 is about two sd high and the
#   four-week mean is 0.495.  0.527 sits BETWEEN the four-week mean and the
#   latest observation, and it is NOT a free parameter: it is the value that
#   reproduces an INDEPENDENTLY CONSTRUCTED death blend.  Running THE SAME SEVEN
#   CANDIDATES AT THE SAME WEIGHTS on the death series -
#       flat 280 (0.30), continuation 348.5 (0.14), 4-week mean 235.0 (0.14),
#       3-week mean 242.3 (0.09), 8-week trend 226.6 (0.18), published 263
#       (0.05), WHO 21-day 286.8 (0.10, from WHO's +7.5 % over 21 days)
#   - gives 267.5 for the week ending 31 October, and 267.5 / (0.45 * 509 +
#   0.55 * 506.2) = 0.527.  The two routes to the +1 death forecast agree to
#   three decimal places, which is the check that the ratio model is not quietly
#   importing a different view of the death series than the case series.
#   WHO'S OWN WORDS ON THE DEATH SERIES, which this parameter has to carry:
#   "The increase in confirmed deaths, particularly in Ituri and Nord-Kivu,
#   reflects a worsening mortality burden alongside rising national case
#   incidence" (SitRep 23), with 21-day deaths +23.8 % in Ituri and +26.3 % in
#   Nord-Kivu.
#   WHY NOT THE FULL 0.550:  the ratio has never stayed two sd high for two
#   consecutive weeks in this series, the eight-week death slope is still
#   negative, and the structural CFR published by the real-time model is 49.1 %
#   (90 % CrI 38.0-60.0 %) with a delay-corrected confirmed CFR of 46.9 %
#   (43.3-50.8 %) - both below 0.550.
#   WHY NOT THE FOUR-WEEK MEAN 0.495:  the cumulative reported CFR rose 48.2 %
#   -> 48.6 % in one week, both death channels rose, and Nord-Kivu - whose
#   cumulative CFR is 56.1 % - went from 32 % to 42 % of national new cases, so
#   the national mix is shifting toward the higher-CFR province.

RATIO_SD = 0.065
RATIO_WEEK_SD = 0.065
#   BOTH WIDENED from 0.058.  The empirical log-sd of the eight observed weekly
#   ratios is 0.067, and the ratio has just made its largest single-week move of
#   the series.  RATIO_SD is the path-level (persistent) ratio error;
#   RATIO_WEEK_SD is the independent weekly wobble.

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
SEED = 20261027

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# Regimes are defined on NEW reported confirmed cases and, for deaths, NEW
# reported confirmed deaths - never the cumulative series - and each metric's
# regime is read from its own series.
#
# NEW CONFIRMED CASES (Sun-Sat): 563 596 472 395 477 434 477 509
#   log steps: +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065
#   nested windows: 4wk +0.0289, 6wk +0.0242, 8wk -0.0224; mean +0.0103
#   At +1.0 %/week the series is near-flat; nominal doubling time 67 weeks.
#   Rt proxy with a ~15-day serial interval: exp(0.0103 * 15/7) = 1.02.
#   The published model puts R_T at 1.08 (30 % CrI 1.01-1.15, 90 % 0.78-1.49),
#   P(R_t>1) = 0.684, at its 20 October cut - the same side of one, and close in
#   magnitude.  WHO's own 21-day case comparison is +10.4 %, i.e. +3.3 %/week,
#   ABOVE this estimator; the estimator is kept as computed rather than nudged
#   toward WHO, and the gap is carried in TREND_BAND.
#
# NEW CONFIRMED DEATHS (Sun-Sat): 264 300 224 202 213 222 225 280
#   log steps: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219
#   nested windows: 4wk +0.0834, 6wk +0.0423, 8wk -0.0119; mean +0.0379
#   THE TWO METRICS NO LONGER SHARE A REGIME.  Cases are flat at +1 %/week;
#   deaths are expanding at +3.8 %/week on the same estimator.  That gap is the
#   single most consequential fact in this deliverable, and it is why the two
#   metrics' regime probabilities diverge sharply below.
G_NOW = {"cases": round(sum(SLOPES["cases"].values()) / 3.0, 4),     # +0.0103
         "deaths": round(sum(SLOPES["deaths"].values()) / 3.0, 4)}   # +0.0379
#   The estimator is unchanged from last run: the equal-weighted mean of three
#   NESTED log-linear windows (4, 6 and 8 weeks).  It uses every observation in
#   each window, weights the tightest fit equally with the loosest, and does not
#   let any single week dominate.

TREND_BAND = 0.059
#   NARROWED from 0.080, and the narrowing is computed, not chosen.  It is the
#   four-way mean of two measures of how well each metric's current regime is
#   known:
#       2 sd across the three nested windows:  cases 0.0568, deaths 0.0956
#       2 se of the 6-week log-linear fit:     cases 0.0413, deaths 0.0422
#   whose mean is 0.0590.  It narrowed because the case windows now agree far
#   better than they did a week ago (2 sd 0.0568 against 0.1036), while the
#   death windows disagree slightly more.  One shared band is used because the
#   spec asks for one classification rule.

SIGMA_OBS = 0.11
#   Single-week reporting noise, which widens the band at short horizons,
#   because ONE NOISY REPORTED WEEK IS NOT A REGIME CHANGE:
#       band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2 / h)
#       band(1) 0.1248   band(2) 0.1026   band(3) 0.0937   band(4) 0.0885
#   At +1 this partitions next week's reported case count as
#       below 454      peak_decline
#       454 - 583      continued_trend
#       above 583      reacceleration
#   and next week's reported death count as
#       below 257      peak_decline
#       257 - 330      continued_trend
#       above 330      reacceleration
#   The +1 death central path is 260, only three deaths above the lower bound -
#   which is the honest statement that a pullback from a two-sd-high death week
#   IS a change in dynamics relative to a +3.8 %/week regime, and that this run
#   puts close to even odds on it.

PLATEAU_BAND = 0.10
#   |net log change| <= 0.10 is "net near-zero change".  Under the spec's own
#   precedence (continued_trend is tested first), plateau can only be non-empty
#   where the plateau region escapes the continued-trend region, which requires
#   band(h) < 0.10/h + |G_NOW|.  With |G_NOW| = 0.010 on cases that needs
#   band(1) < 0.110 and band(4) < 0.035, below the SIGMA_OBS floor alone, so
#   PLATEAU PRINTS 0.00 FOR CASES AT EVERY HORIZON.  This is derived, not
#   excused: WHEN THE CURRENT REGIME IS ITSELF A PLATEAU, A FLAT OUTCOME IS
#   CONTINUATION, NOT CHANGE.  For deaths, where G_NOW is +0.038, a thin
#   plateau sliver survives at +1 (the interval between -0.100 and the
#   continued-trend lower bound of -0.0869 in r).

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE.  In the whole outbreak exactly ONE of the nine neighbours has
# confirmed a case: Uganda, May-July 2026, 20 confirmed / 2 deaths, outbreak
# declared over.  That is EIGHTEEN CONSECUTIVE WEEKS OF NEIGHBOUR-ZERO, through
# the outbreak's largest weeks.  Verified for this window four ways, all
# published 19-27 October: WHO DON622 (23 Oct), WHO AFRO Weekly External
# Situation Report 23 (data to 19 Oct), the ECDC multi-country page (updated
# 26 Oct) and independent trackers - all four list the same five countries with
# confirmed cases (DRC, Uganda [ended], France [ended], Kenya, Nigeria) and no
# suspected or alert case in any of the nine neighbours.
#
# WHAT CHANGED OUTSIDE DRC THIS WEEK, AND WHY IT MOVES THE NUMBERS ANYWAY:
#   * NIGERIA, 20 October, first confirmed case: a traveller who arrived FROM
#     UGANDA on 3 October, onset 7 October, confirmed 20 October - thirteen days
#     symptomatic before confirmation.  WHO's DON622 states that available
#     information does NOT indicate she travelled to DRC.  IF THAT IS RIGHT, THE
#     EXPOSURE WAS IN UGANDA, which would mean Uganda has had an undetected
#     chain since late September despite declaring its outbreak over.  Uganda's
#     health minister publicly disputed this on 25 October, citing relatives who
#     had visited DRC and met her near Kampala.  The question is unresolved at
#     the cutoff and it is the single largest source of uncertainty in this
#     deliverable.
#   * SWITZERLAND, 26 October: the Nigerian patient was medically evacuated to
#     Geneva; her husband is isolated in Zurich.  Not a neighbour; recorded
#     because it shows the long-range air channel is live in both directions.
#   * UGANDA, 25 October, imposed the strictest regime of the outbreak:
#     mandatory 21-day quarantine AT THE TRAVELLER'S OWN EXPENSE for returnees
#     with DRC travel history; the DRC border restricted to essential travellers;
#     a TRANSIT BAN for anyone with DRC travel history including chartered
#     flights; passenger locator forms for all arrivals with NO DIPLOMATIC OR UN
#     EXEMPTION; a 21-day no-fly list for contacts.  A government does not do
#     that about a risk it believes it has excluded.
#   * KENYA: 9 confirmed / 2 deaths, last case 20 October, all eight secondary
#     cases detected inside the quarantined contact network, no community
#     transmission, first 20 contacts released on 26 October with 98 still
#     quarantined.  TWO RESIDUAL TAILS: one listed contact was never quarantined,
#     and EIGHT OF THE 135 LISTED CONTACTS TRAVELLED OUT OF KENYA and their
#     destination countries were notified (WHO AFRO SitRep 23).  Destinations
#     are unpublished; some could be neighbours in this set.
#   * NORD-UBANGI: the CAR-facing province went to 3 confirmed / 1 death, a third
#     case on 19 October with 61 listed contacts, and ON 26 OCTOBER A CONFIRMED
#     PATIENT ABSCONDED FROM WAPINDA GENERAL REFERRAL HOSPITAL and was being
#     searched for (actualite.cd, 26 Oct).  THE PROVINCE HAS NO EBOLA TREATMENT
#     CENTRE.  No CAR government, WHO-CAR or CAR-press statement of any kind was
#     published in the 19-27 October window.
#
# THE OUTSIDE CHECK ON THE ORDERING.  WHO re-issued its regional prioritisation
# AS OF 18 OCTOBER (SitRep 23), based on its own cross-border risk modelling:
# Priority 1A = DRC and Kenya; Priority 1B = Uganda, Central African Republic,
# South Sudan, Republic of the Congo, Burundi, Rwanda; Priority 2 = Angola,
# Ethiopia, Tanzania, Zambia.  THIS RUN'S TOP SIX AND BOTTOM THREE MATCH THAT
# SPLIT EXACTLY.  WHO's formal risk assessment (very high DRC, HIGH for land
# neighbours, low elsewhere) is unchanged from 14 August and DON622 records that
# it is "currently being revised".

EXPOSURE_ELASTICITY = 0.80
#   LOWERED from 0.90.  Each neighbour's weekly importation hazard is
#       h_ik = SPREAD_HAZARD[i] * (C_k / C_0) ** EXPOSURE_ELASTICITY
#   evaluated on the SAME simulated case paths as Numbers and Turning points, so
#   the reacceleration paths of section 4 are exactly the paths on which every
#   neighbour's hazard is highest.  The elasticity says how much of a change in
#   the NATIONAL count should be passed through to BORDER exposure.  Last run
#   raised it to 0.90 because core and periphery were co-moving.  THEY DIVERGED
#   AGAIN THIS WEEK, AND IN THE DIRECTION THAT MATTERS: the national total rose
#   6.7 % while Ituri - 51 % of the week - FELL 6.8 %, and the growth was in the
#   border-facing Nord-Kivu zones (Beni 80, Mabalako 24, Mutwanga 18, Oicha 16,
#   Vuhovi 16, Butembo 17, Kalunguta 14, all on the Beni-Butembo-Kasindi axis)
#   plus Ituri's own Uganda-facing zones waking up (ARU 12 new after being
#   >14 days quiet on 12 October, Tchomia 9, Mahagi 1).  A lower elasticity
#   passes less of any national decline through to the border, which is what the
#   geography now supports.

LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay.  Unchanged, and
#   still consistent with Kenya (importation confirmed 6 October, first locally
#   acquired case confirmed 14 October).

SPREAD_HAZARD = {
    # 1. UGANDA - 0.0355 -> 0.0460, the largest raise this run (+30 %).
    #    (a) WHO'S POSITION ON THE NIGERIAN CASE.  DON622 (23 Oct) states that
    #        available information does not indicate the Nigerian index case
    #        travelled to DRC; she flew out of Entebbe on 3 October.  If the
    #        exposure was Ugandan, there is a chain in Uganda that nobody has
    #        found, and a confirmed Ugandan case becomes much more likely than
    #        eighteen weeks of zero would suggest.  Uganda disputes it, so this
    #        is carried as a RAISE, not as a certainty.
    #    (b) THE HOTTEST DRC TRANSMISSION IS ON THE UGANDA AXIS AND GREW 40 %.
    #        Nord-Kivu went from 32 % to 42 % of national new cases (153 -> 215),
    #        with Beni 80, Mabalako 24, Mutwanga 18, Oicha 16, Vuhovi 16,
    #        Butembo 17, Kalunguta 14 - the Beni-Butembo-Kasindi corridor, tens
    #        of kilometres from Mpondwe.  Mutwanga in particular sits on the
    #        Kasindi road and nearly doubled (24 -> 42).
    #    (c) ITURI'S UGANDA-FACING ZONES WOKE UP.  Aru took 12 new cases
    #        (11 -> 23) after being more than 14 days without a case on
    #        12 October; Tchomia (Lake Albert) 9; Mahagi 1.
    #    (d) AN UNRESOLVED ALERT AT THE BORDER ITSELF.  IOM SitRep 23 records one
    #        fever alert at Mpondwe PoE in a traveller with DRC travel history,
    #        isolated and referred, RESULT PENDING; no resolution was published
    #        by the cutoff.
    #    (e) THE INFORMAL CHANNEL IS AN ORDER OF MAGNITUDE LARGER THAN THE FORMAL
    #        ONE.  IOM's Arua assessment found a point of control near Vurra
    #        where 18 of 168 identified informal routes converge, screening
    #        ~800 travellers a day against 150-170 at the formal Vurra PoE.
    #    MITIGANTS, and they are the strongest of any neighbour: 57,830 entry and
    #    exit screenings at priority points of entry in the week; the 25 October
    #    regime above; all 60 Ugandan contacts of the Kenyan index case completed
    #    21 days and were cleared; Mpondwe-Lhubiriha remains restricted to cargo
    #    with markets and public transport suspended; and Uganda is standing up a
    #    240-bed treatment capacity INSIDE DRC, with a fourth centre opening at
    #    Bulongo near Kasindi explicitly to stop patients crossing for care.
    #    LEVEL CHECK: 0.0460/week gives P(import by +4) = 0.16 and, at eighteen
    #    weeks of observed zero, exp(-18 * 0.046) = 0.44 - the observed record is
    #    comfortably consistent with this hazard, where the 0.08/week implied by
    #    the Lancet ensemble's 94.2 % would give 0.24.
    "Uganda": 0.0460,

    # 2. CENTRAL AFRICAN REPUBLIC - 0.0165 -> 0.0205, and it stays ahead of
    #    South Sudan for the first time on a specific dated event rather than on
    #    a trend.  Nord-Ubangi went to 3 confirmed / 1 death with a third case on
    #    19 October carrying 61 listed contacts; THE PROVINCE HAS NO EBOLA
    #    TREATMENT CENTRE; and ON 26 OCTOBER A CONFIRMED PATIENT ABSCONDED FROM
    #    WAPINDA GENERAL REFERRAL HOSPITAL (actualite.cd, 26 Oct).  Wapinda is on
    #    the Ubangi opposite CAR, was found through a cluster of suspect deaths
    #    rather than contact tracing, sits in a mining area with a mobile
    #    cross-border workforce (ECDC CDTR wk42), and is ~700 km from the Ituri
    #    epicentre, which means the virus travelled that distance undetected.
    #    AND CAR IS THE LARGEST INFORMATION VOID OF THE NINE: no CAR government,
    #    WHO-CAR or CAR-press item of any kind dated 19-27 October was found in
    #    English or French, and the most recent CAR-specific report (17 Oct) was
    #    itself a report of the ABSENCE of a CAR statement on the Nord-Ubangi
    #    cluster.  Fanelli et al. independently place CAR among the three largest
    #    readiness gaps in Africa.  MITIGANT, and it is weaker than it looks: the
    #    January-April preventive campaign reached >41,400 people at 84 %
    #    coverage - but with ERVEBO, a Zaire-ebolavirus vaccine of unproven value
    #    against BDBV.  A sanitary checkpoint operates at the Bema landing stage.
    "Central African Republic": 0.0205,

    # 3. SOUTH SUDAN - 0.0205 -> 0.0190, trimmed.  The DRC-side driver weakened:
    #    Haut-Uele contributed 28 cases against 29, and all of them are INTERIOR
    #    zones (Wamba 17, Pawa 7, Isiro 3, Rungu 1) - DUNGU, the border zone,
    #    took zero and still stands at one cumulative case.  The South Sudan-side
    #    preparedness improved on the record: a full-scale national simulation
    #    exercise ran 19-24 October across Juba, Yei and Yambio at ten sites with
    #    more than 100 field participants, and the National Public Health
    #    Institute published a READINESS LEVEL OF 72.5 % across eleven pillars -
    #    up from the 65 % reported on 8 October, and the only numeric readiness
    #    score published for any neighbour in the window.  Its surveillance has
    #    detected 71 alerts, verified 23 against the case definition, and ALL 23
    #    TESTED NEGATIVE.  208,910 entry and exit screenings across 14 points of
    #    entry and 3 points of control in the week, with flow monitoring at 12
    #    border locations.  Still third because the corridor volume is the
    #    largest of any DRC land border and Western Equatoria is kilometres from
    #    it.
    "South Sudan": 0.0190,

    # 4. RWANDA - 0.0100 -> 0.0105, a token raise.  Nord-Kivu is the Rwanda-
    #    facing province and it is now the engine of the epidemic, which is the
    #    whole of the raise.  AGAINST: the growth is in the NORTH of Nord-Kivu
    #    (Beni, Mabalako, Oicha, Mutwanga, ~350 km from Goma), GOMA TOOK ZERO NEW
    #    CASES in the anchor week and still stands at one cumulative, and
    #    Sud-Kivu has been dormant at three cases since May.  The exposure is
    #    corridor volume - Goma-Gisenyi is one of Africa's busiest land crossings
    #    - not adjacent incidence.  NO RWANDA-SPECIFIC ITEM DATED 19-27 OCTOBER
    #    EXISTS; the most recent is IOM's 12-18 October line on a Lake Kivu
    #    preparedness and funding framework with twelve budget lines and twelve
    #    rumour-tracking entries across five districts.  IOM separately flags the
    #    risk that restrictions at formal crossings redirect movement to informal
    #    routes, and a July 2026 mobility preprint found the Lancet ensemble
    #    MISCLASSIFIED Rwanda as low-risk, which is why it is not cut.
    "Rwanda": 0.0105,

    # 5. BURUNDI - 0.0075 -> 0.0074, essentially held.  The nearest transmission
    #    is Sud-Kivu's three cumulative cases in Miti-Murhesa, ~100 km from
    #    Gatumba, with nothing new since 29 May.  The pathway is transit via
    #    Goma or Bukavu rather than adjacency.  NO BURUNDI-SPECIFIC ITEM DATED
    #    19-27 OCTOBER EXISTS; the most recent is IOM's 12-18 October line on a
    #    5,000-litre water tank at Gatumba PoE, PPE for immigration staff at
    #    Gatumba and Bujumbura airport, and a solar assessment at Mugina PoE to
    #    power thermoscanners.  Fanelli et al. place Burundi among the three
    #    largest readiness gaps, which is reflected in LOCAL_GIVEN_IMPORT rather
    #    than here.
    "Republic of the Congo": 0.0068,
    # 6. REPUBLIC OF THE CONGO - 0.0074 -> 0.0068, trimmed.  Its risk runs
    #    through the river system and the leading indicator stalled: TSHOPO took
    #    4 new cases against 14 the week before (73 -> 77), with Makiso-Kisangani
    #    - the river port - taking none.  Nord-Ubangi's Wapinda is upriver on the
    #    Ubangi.  IN-WINDOW ACTIVITY: the WHO Regional Director inspected
    #    passenger screening at Beach Ngobila, the Kinshasa-Brazzaville river
    #    crossing, and WHO's Preparedness Data Exchange platform was to be
    #    commissioned in Brazzaville in the week of 19-25 October (CAJ News,
    #    21 Oct).  WHO judges the importation risk into Congo-Brazzaville HIGH on
    #    the Brazzaville-Kinshasa flow alone - but that flow is conditional on
    #    KINSHASA being seeded, which has not happened in eight months.
    "Burundi": 0.0074,

    # 7. TANZANIA - 0.0040 -> 0.0044, raised on the long-range channel only.
    #    Its nearest affected DRC province (Sud-Kivu, 3 cases) is ~700 km from
    #    its nearest crossing and the frontier is a lake.  WHAT CHANGED IS THE
    #    CHANNEL, NOT THE BORDER: the Nigerian case travelled Entebbe-Abuja and
    #    was confirmed thirteen days after onset, and eight of Kenya's 135 listed
    #    contacts left the country for unpublished destinations.  Tanzania's own
    #    Travel Advisory No. 18 (17 Oct) extends mandatory health-surveillance
    #    forms to ALL arrivals by air, land and sea.  No Tanzania-specific item
    #    dated 19-27 October exists.
    "Tanzania": 0.0044,

    # 8. ZAMBIA - 0.0027 -> 0.0029, same long-range reasoning, smaller base.
    #    Five formal DRC crossings are screened (Kasumbalesa, Kashiba, Mokambo,
    #    Jimbe, Chembe) but the nearest affected province is ~1,000 km away.  No
    #    Zambia-specific item dated 19-27 October exists; the most recent signal
    #    of any kind is WHO's Priority 2 classification of 18 October.
    "Zambia": 0.0029,

    # 9. ANGOLA - 0.0020 -> 0.0022, as above.  The only in-window-adjacent
    #    activity is IOM's 12-18 October validation of priority mobility routes
    #    and points of entry from the Cabinda Province mobility mapping.
    "Angola": 0.0022,
}

LOCAL_GIVEN_IMPORT = {
    # Probability that an importation into this country produces at least one
    # CONFIRMED locally acquired case within the horizon.  THE ORDERING IS
    # ALMOST THE REVERSE OF THE IMPORTATION ORDERING, and that inversion is the
    # substantive point of this deliverable: the countries most likely to
    # receive a case are not the ones least able to hold it.  The ranking follows
    # Fanelli et al. (medRxiv v2, 4 Sep 2026; accepted Nature Health), the one
    # quantitative readiness assessment covering all nine, which finds the
    # readiness gaps largest in South Sudan, Burundi and CAR and identifies
    # Zambia and Tanzania as combining importation risk with high healthcare
    # capacity AND high emergency preparedness.
    #
    # EVERY VALUE EXCEPT UGANDA'S IS TRIMMED BY 0.01 THIS RUN, on Nigeria: its
    # index case was symptomatic in the community in Abuja for THIRTEEN DAYS
    # before confirmation, has 53 listed contacts, and HAD PRODUCED NO SECONDARY
    # CASE as of 26 October.  That is evidence against a very high conditional
    # local-transmission probability - but the window is shorter than one
    # incubation period, so the trim is deliberately small.
    #
    # UGANDA IS RAISED 0.40 -> 0.42 against that trend, because the specific
    # scenario that raised its importation hazard (WHO's reading that the
    # Nigerian case was infected in Uganda) is a scenario in which a first
    # confirmed Ugandan case would be found as part of an EXISTING chain rather
    # than at a border post - i.e. local transmission would already have
    # happened when the importation is recorded.
    "Central African Republic": 0.69,
    "South Sudan": 0.64,
    "Burundi": 0.62,
    "Republic of the Congo": 0.59,
    "Angola": 0.51,
    "Uganda": 0.42,
    "Rwanda": 0.41,
    "Zambia": 0.39,
    "Tanzania": 0.39,
}
#   ONE STRUCTURAL FACT APPLIES TO ALL NINE: there is no Bundibugyo vaccine.
#   Ervebo is rVSV-ZEBOV, a Zaire-ebolavirus vaccine, and SAGE concluded on
#   19 August 2026 that evidence was insufficient to support programmatic use
#   for BVD and that efficacy against BVD in humans remains unknown.  NO
#   NEIGHBOUR REPORTED ANY BDBV-RELEVANT HEALTH-WORKER VACCINATION IN THE WINDOW.
#
#   DRIVERS THAT COULD NOT BE ASSESSED, stated so the absences are not read as
#   zeros:
#     * Readiness scores exist for exactly ONE of the nine in the window: South
#       Sudan, 72.5 % across eleven pillars.  WHO SitRep 23 says high-priority
#       countries completed repeat readiness assessments but publishes no scores.
#       Nothing for Uganda, Rwanda, Burundi, CAR, Congo-Brazzaville, Angola,
#       Tanzania or Zambia.
#     * RWANDA, BURUNDI, TANZANIA, ZAMBIA AND ANGOLA PRODUCED NO PUBLIC
#       INFORMATION AT ALL dated 19-27 October.  Their absence of cases is an
#       absence of any statement either way, not a positive denial.
#     * CAR produced none either, which is why its hazard is raised on the
#       DRC-side event rather than on any CAR-side assessment.
#     * The destinations of the eight Kenyan contacts who left Kenya are not
#       published; some may be in this set.
#     * The Mpondwe fever alert's laboratory result was not published.
#     * Whether Nord-Kivu's seven-day ban on entry from Ituri was extended past
#       26 October was not published.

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
    "cases":  (0.395, 0.250, 0.580),
    "deaths": (0.660, 0.450, 0.890),
}
#   CASES: 0.380 -> 0.395, REVERSING LAST RUN'S CUT AND THEN SOME.  Last run cut
#   the rate on four adverse indicators; three of the four turned round this
#   week and the fourth is unchanged:
#     * Contact follow-up: weekly mean 81.4 % -> 83.4 %, ITURI 69.9 % -> 92.2 %,
#       and Bunia is no longer the outlier it was at 26.0 %.  The denominator
#       grew too: 32,744 -> 37,552 contacts listed (+14.7 %), so more contacts
#       are being followed AND more are being found.
#     * Referral: 237 of 375 investigated suspects transferred to a treatment
#       centre (63.2 %) on 24 October, against WHO's 48.9 % within 24 hours for
#       the week to 11 October.
#     * Alert investigation: 375 of 424 validated suspects (88.4 %); 3,023 alerts
#       reported on 24 October.
#     * Sample throughput +16.1 % week on week, with laboratory capacity (26
#       laboratories, >4,700 samples/day) exceeding use by a factor of nine.
#   AGAINST, and this is why the move is +0.015 and not +0.040: Nord-Kivu's
#   containment is worst where its cases are growing (rings 63.6 %, households
#   decontaminated 47.1 %, mean IPC score 28.4 %, suspect beds 97.9 % full, 147
#   patients outside a treatment centre); 39 % of travellers refused screening at
#   an Ituri point of control; the Avakubi and Butuhe points of control remain
#   closed for insecurity; only four of eight provinces transmitted alert data on
#   24 October; and the independent real-time model's own ascertainment estimate
#   moved slightly DOWN, to 0.330-0.399 at 30 % CrI (0.242-0.530 at 90 %) from
#   0.340-0.402 a week earlier.  THAT MODEL'S 90 % INTERVAL AND THIS RUN'S ARE
#   NEARLY THE SAME INTERVAL, which is the main external check available.
#   WHAT KEEPS THE CASE RATE FAR BELOW 1, structural and unchanged: DRC counts
#   ZERO probable cases nationally and US CDC records suspected cases and deaths
#   as temporarily excluded from the count; Africa CDC reports that more than
#   70 % of new cases are detected in the community among people not previously
#   listed as contacts; and the IHR Emergency Committee concluded on 28 August
#   2026 that the true number of infections could be three to four times higher
#   than reported - a rate of 0.25-0.33, which is where the lo90 sits.
#
#   DEATHS: 0.650 -> 0.660.  Two signals, both positive and both dated.
#     * THE COMMUNITY SHARE OF CONFIRMED DEATHS FELL 63.1 % -> 61.9 % and BOTH
#       channels rose in absolute terms (community 142 -> 174, treatment centre
#       83 -> 107), so the channel where ascertainment is near-certain is taking
#       a larger absolute AND relative load.
#     * NATIONAL SAFE-BURIAL COMPLETION ROSE FROM ~81 % IN EARLY OCTOBER TO 95 %
#       BY 19 OCTOBER on a three-day moving average, against requests rising
#       from ~140/day in September to ~180/day in October (WHO SitRep 23).  A
#       corpse that is swabbed is a death that is counted.
#   AGAINST: the burial pipeline deteriorated in Nord-Kivu specifically, where
#   the deaths are growing fastest.  Nord-Kivu DEFERRED 50 SAFE BURIALS to the
#   next day for lack of family agreement (40 a week earlier) and Ituri could
#   not perform 22 of 78 (28.2 %), with recorded resistance at Bambu, Mangala,
#   Fataki and Mandima.  A REFUSAL IS A PERMANENT LOSS (this deliverable); A
#   DEFERRAL IS NOT (deliverable 5).  Bodies swabbed were 56 in Ituri and 61 in
#   Nord-Kivu on 24 October.
#   The deaths/cases reporting-rate ratio is 1.671, DOWN from 1.711, because the
#   case channel improved faster than the death channel this week - the first
#   narrowing of that gap in the series.

# ===========================================================================
# 7. DELIVERABLE 5 - LATE REPORTING (recent-week backfill)
# ===========================================================================
# THE TWO-BASIS TRAP, restated because it determines the answer.
#   (a) REPORT-DATE BASIS.  Right-truncation of a COMPLETED week is ~zero: a
#       late case enters as a NEW case on its entry date and never revises the
#       week it belongs to.  That is a counting convention, not an absence of
#       delay.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for.  It IS right-truncated, and the magnitude is documented rather than
#       inferred: OCHA's weekly infographics run materially below INSP's
#       report-date cumulative for the same date and footnote that the
#       variations incorporate retrospective harmonisations, and ECDC records
#       that DRC's confirmed case and death data are "under continuous review and
#       harmonisation".
# The cohort is the cases (by onset) and deaths (by date of death) in the seven
# days ending 24 October THAT WILL EVENTUALLY BE REPORTED AS CONFIRMED - never-
# reported cases are not in the denominator, so this deliverable is pure delay.
DELAY = {
    "cases":  {"mean": 7.2, "mean_log_sd": 0.12, "cv": 0.62, "cv_log_sd": 0.10,
               "tail_w": 0.065, "tail_w_sd": 0.03, "tail_mean": 25.0},
    "deaths": {"mean": 9.6, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
               "tail_w": 0.110, "tail_w_sd": 0.04, "tail_mean": 30.0},
}
#   CASES SPED UP, 7.5 -> 7.2 days, giving F(7) = 0.535.  The anchor is the
#   real-time model's published share of eventual reports arriving within seven
#   days of onset, 0.527-0.542 at 30 % CrI and 0.501-0.567 at 90 % - and ITS DATA
#   CUT ADVANCED TO 20 OCTOBER this week, so unlike last run that band is fresh
#   information rather than a repeat.  Last run deliberately placed F(7) just
#   BELOW the 30 % band on deteriorating field indicators; those indicators
#   reversed (referral 48.9 % -> 63.2 %, contact follow-up 81.4 % -> 83.4 %,
#   alert investigation 88.4 %, Ituri's rings 36.4 % -> 92.1 %), so F(7) is moved
#   back INSIDE the 30 % band.  The tail weight is trimmed 0.07 -> 0.065 on the
#   same evidence.
#   DEATHS SPED UP TOO, 9.8 -> 9.6 days, with the tail weight held at 0.110.
#   The driver is the one national weekly series on this channel: WHO records
#   SAFE-BURIAL COMPLETION RISING FROM ~81 % IN EARLY OCTOBER TO 95 % BY
#   19 OCTOBER on a three-day moving average, on requests up from ~140/day to
#   ~180/day.  The speed-up is held to 0.2 days, and the tail is NOT trimmed,
#   because the specific mechanism that makes deaths slower than cases got worse
#   where the deaths are: Nord-Kivu deferred 50 burials in one day against 40 a
#   week earlier, and Ituri failed 22 of 78 outright.  THERE IS NO CORRESPONDING
#   QUEUE ANYWHERE IN THE CASE CHANNEL, which is why deaths stay 2.4 days
#   slower.  NO PUBLISHED DEATH-SPECIFIC DELAY DISTRIBUTION EXISTS ANYWHERE; the
#   offset and the tail weight are this run's judgment on the observed queue,
#   not a fitted quantity.
#   RESULTING PROFILES: cases F(7) = 0.535, F(14) = 0.884, F(21) = 0.961,
#   F(28) = 0.976; deaths F(7) = 0.404, F(14) = 0.745, F(21) = 0.886,
#   F(28) = 0.916.  The model's own ONSET_REPORT_MAX_DELAY is 28 days.
#   mean_log_sd for cases is held at 0.12, spanning a mean case delay of
#   5.9-8.8 days at 90 %, i.e. F(7) roughly 0.44-0.64 - about four times wider
#   than the model's own 90 % CrI on that quantity, deliberately, because a
#   posterior interval conditional on one model's structure understates the
#   uncertainty a forecaster faces.
#   SIGNALS THAT COULD NOT BE ASSESSED: no line-list with onset dates is
#   published, so the delay distribution is never observed directly; no current
#   laboratory backlog figure exists in any source (capacity and daily throughput
#   are published, queue length is not); no national safe-burial coverage
#   percentage exists; and the split between REFUSAL (permanent loss,
#   deliverable 4) and DEFERRAL (recoverable delay, here) is made from the daily
#   burial tables' own wording, which is not always explicit.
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
    print("  +1 central path %.1f  (blend %.1f, MU_DRIFT %.5f = x%.4f)"
          % (PLUS1_CENTRAL, _blend, MU_DRIFT, math.exp(MU_DRIFT)))
    base1 = LAG_W * WK_CASES + (1.0 - LAG_W) * PLUS1_CENTRAL
    print("  +1 central deaths %.1f  (RATIO_0 %.3f on base %.1f)"
          % (RATIO_0 * base1, RATIO_0, base1))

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


if __name__ == "__main__":
    main()
