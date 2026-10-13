#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run, forecast_date 2026-10-13.

Twelfth weekly run. EVERY judgment call is a NAMED PARAMETER in this file with
the evidence it rests on in the comment above it; nothing is typed into a CSV.

    python3 reasoning/code/run_2026_10_13.py        # build the five CSVs
    python3 reasoning/code/validate_2026_10_13.py   # re-check every constraint

Narrative, sources, reconciliations: reasoning/2026-10-13_all-forecast-full.md

FORMAT. Like the three previous runs this emits the task specification's
NINETEEN quantile columns (lo90..lo10, median, hi10..hi90). Runs 2026-07-28 ..
2026-09-22 emit five and are left untouched, so `scripts/validate_forecasts.py`
still passes on them; this run is generated and validated by the two scripts
here instead.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bdbv_model as M  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "forecasts", "all")

# ===========================================================================
# 0. FRAME
# ===========================================================================
# Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday.
# Epi week 41 = Mon 5 Oct - Sun 11 Oct 2026.
FORECAST_DATE = "2026-10-13"
ANCHOR_DATE = "2026-10-11"          # end of epi week 41
CURRENT_WEEK_ENDING = "2026-10-11"  # the late-reporting cohort week
HORIZON_DATES = ["2026-10-18", "2026-10-25", "2026-11-01", "2026-11-08"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set. Uganda is IN (its
# own outbreak closed 27 Aug 2026, WHO AFRO) and Kenya is OUT (no DRC land
# border). Tanzania's frontier with DRC runs across Lake Tanganyika with no
# land crossing, but it is a neighbour on the spec's definition and is kept.
# Ordered by this run's assessed importation risk, highest first.
NEIGHBOURS = [
    "Uganda",
    "South Sudan",
    "Rwanda",
    "Central African Republic",
    "Burundi",
    "Republic of the Congo",
    "Tanzania",
    "Zambia",
    "Angola",
]

# ===========================================================================
# 1. OBSERVED DATA  (all primary, from INSP daily SitReps - see methods file)
# ===========================================================================
# Cumulative confirmed at each reporting date, INSP SitReps N-0136..N-0149,
# insp.cd, each read from its own PDF with `pdftotext -layout`. The research
# pass and the main session downloaded and extracted these independently and
# agree digit for digit.
#
#   Sun 27 Sep  N-0136  8,116 / 3,924   24h +49 / +23 (18 comm +  5 CTE)  48.3%
#   Mon 28 Sep  N-0137  8,171 / 3,954   24h +55 / +30 (17 + 13)           48.4%
#   Tue 29 Sep  N-0138  8,224 / 3,982   24h +53 / +28 (22 +  6)           48.4%
#   Wed 30 Sep  N-0139  8,300 / 4,018   24h +76 / +36 (28 +  8)           48.4%
#   Thu 01 Oct  N-0140  8,376 / 4,042   24h +76 / +24 (19 +  5)           48.3%
#   Fri 02 Oct  N-0141  8,442 / 4,080   24h +66 / +38 (22 + 16)           48.3%
#   Sat 03 Oct  N-0142  8,544 / 4,114   24h +102 / +34 (19 + 15)          48.2%
#   Sun 04 Oct  N-0143  8,603 / 4,148   24h +59 / +34 (23 + 11)           48.2%
#   Mon 05 Oct  N-0144  8,665 / 4,178   24h +62 / +30 (20 + 10)           48.2%
#   Tue 06 Oct  N-0145  8,728 / 4,205   24h +63 / +27 (17 + 10)           48.2%
#   Wed 07 Oct  N-0146  8,787 / 4,242   24h +59 / +37 (26 + 11)           48.3%
#   Thu 08 Oct  N-0147  8,845 / 4,275   24h +58 / +33 (14 + 19)           48.3%
#   Fri 09 Oct  N-0148  8,914 / 4,315   24h +69 / +40 (30 + 10)           48.4%
#   Sat 10 Oct  N-0149  8,978 / 4,336   24h +64 / +21 (13 +  8)           48.3%
#   Sun 11 Oct  N-0150  ---- NOT PUBLISHED as of 2026-10-13 ---- IMPUTED
#
# AUDIT, 14 consecutive daily transitions, ZERO silent retrospective additions:
# on every one of them the change in the national cumulative equals that
# SitRep's own stated 24-hour count for BOTH metrics, and the seven-province
# table sums to the national cumulative exactly on every day.
#
# *** SITREP N-0142 (Sat 3 Oct) EXISTS AFTER ALL, AND IT MATTERS. The
#     2026-10-06 run recorded N-0142 and N-0143 as unpublished and imputed both
#     weekend days. Both were published (N-0142 on 4 Oct, N-0143 on 5 Oct) and
#     N-0142 carries +102 confirmed cases - the largest single day in the
#     series - on 394 samples (25.9 % positivity). WEEK 40 IS THEREFORE
#     CORRECTED FROM THE IMPUTED 456 / 227 TO THE OBSERVED 487 / 224.
OBSERVED_WK41_MON_SAT_CASES = 375    # 8,978 - 8,603
OBSERVED_WK41_MON_SAT_DEATHS = 188   # 4,336 - 4,148
CUM_AT_SAT_10_OCT = {"cases": 8978, "deaths": 4336}

# --- the Sunday imputation (ONE day this week, against two last week) ------
# SUNDAY_COMPLETION_* = week total / (Mon-Sat total), the measured day-of-week
# profile, computed on the five fully observed weeks in the reconstructed daily
# series (weeks 36-40; week 35 is only partly covered by SitReps still served):
#     week  Mon-Sat cases  week  ratio    Mon-Sat deaths  week  ratio
#     wk36      504         586  1.16270       225         276  1.22667
#     wk37      514         572  1.11284       249         284  1.14056
#     wk38      414         475  1.14734       189         222  1.17460
#     wk39      334         383  1.14671       169         192  1.13609
#     wk40      428         487  1.13785       190         224  1.17895
#     5-week mean        1.14149 (sd 0.0183)          1.17137 (sd 0.0365)
# The plain five-week mean is used with no shade in either direction. The
# imputation is SMALLER and better conditioned than last week's: one of seven
# days against two, and a +-1 sd move in SUNDAY_COMPLETION_CASES moves the week
# only to 421-435 (deaths 213-227), against last week's 434-478.
SUNDAY_COMPLETION_CASES = 1.14149
SUNDAY_COMPLETION_DEATHS = 1.17137

WK41_CASES = int(round(OBSERVED_WK41_MON_SAT_CASES * SUNDAY_COMPLETION_CASES))
WK41_DEATHS = int(round(OBSERVED_WK41_MON_SAT_DEATHS * SUNDAY_COMPLETION_DEATHS))
# -> 428 cases / 220 deaths; the imputed Sunday is 53 cases / 32 deaths, which
#    sits squarely inside the five observed Sundays (82, 58, 61, 49, 59 cases;
#    51, 35, 33, 23, 34 deaths).
ANCHOR = {
    "cases": CUM_AT_SAT_10_OCT["cases"] + (WK41_CASES
                                           - OBSERVED_WK41_MON_SAT_CASES),
    "deaths": CUM_AT_SAT_10_OCT["deaths"] + (WK41_DEATHS
                                             - OBSERVED_WK41_MON_SAT_DEATHS),
}
#  -> ANCHOR 9,031 confirmed cases / 4,368 confirmed deaths at Sun 11 Oct 2026,
#     implied CFR 48.37 %, in line with the 48.2-48.4 % INSP printed every day
#     of the week. DRC reports ZERO probable cases and ZERO probable deaths
#     nationally (the word "probable" does not occur in SitReps N-0136..N-0149),
#     so confirmed = total on the published basis.

# De-contaminated weekly-new confirmed, Monday-Sunday, report-date basis.
# wk33/wk34 are carried forward from earlier runs (SitReps N-0094..N-0100 are no
# longer served by insp.cd and could not be re-verified); wk36-wk40 are
# recomputed from the primary daily series this run; wk41 has its Sunday
# imputed as above.
WEEKLY_HISTORY = [
    (33, "2026-08-16", 640, 364),   # carried forward, not re-verified
    (34, "2026-08-23", 563, 302),   # carried forward, not re-verified
    (35, "2026-08-30", 516, 270),   # carried forward (partial daily coverage)
    (36, "2026-09-06", 586, 276),   # re-verified from N-0108..N-0115
    (37, "2026-09-13", 572, 284),   # re-verified
    (38, "2026-09-20", 475, 222),   # re-verified
    (39, "2026-09-27", 383, 192),   # re-verified
    (40, "2026-10-04", 487, 224),   # *** CORRECTED from the imputed 456 / 227
    (41, "2026-10-11", WK41_CASES, WK41_DEATHS),   # Sunday imputed
]

# ===========================================================================
# 2. WHAT THE WEEK SAYS - the evidence the parameters below rest on
# ===========================================================================
# WEEK 41 = 428 / 220 against week 40's CORRECTED 487 / 224: cases -12.1 %,
# deaths -1.8 %. The imputation-free Monday-SATURDAY like-for-like comparison is
# 428 -> 375 = x0.876 on cases and 190 -> 188 = x0.989 on deaths.
#
# (a) THE DECISIVE TEST - test positivity - HAS FLIPPED BACK DOWN, AND THIS
#     TIME ON RISING VOLUME. National, Monday-Saturday, from the SitReps' own
#     "echantillons analyses" and confirmed counts:
#         wk40  428 / 2,351 = 18.2 %   on 391.8 samples/day
#         wk41  375 / 2,493 = 15.0 %   on 415.5 samples/day  (+6.0 % volume)
#     A fall in counts produced by LESS testing shows rising positivity; this is
#     the opposite - positivity fell 3.2 points while volume rose. The reported
#     decline is therefore NOT a testing artefact, and if anything understates
#     the fall in incidence. It is the exact mirror of the test that carried the
#     2026-10-06 run's rebound call, and it has flipped sign.
#     By province, Monday-Saturday:
#         Nord-Kivu  16.7 % (154.7/day) -> 13.8 % (186.2/day)  down on MORE
#                                                              testing: clean
#         Ituri      19.8 % (206.0/day) -> 17.2 % (182.8/day)  down on LESS
#                                                              testing: weaker
#     INSP N-0148 itself leads with it: "Une amelioration du taux de positivite
#     est observee, passant de 20,4 % le 02 octobre a 16,0 %, soit une baisse de
#     4,4 points, malgre une augmentation de 33,4 % des echantillons analyses".
#
# (b) CONTACT FOLLOW-UP RECOVERED SHARPLY AND HELD. Daily national rate:
#         wk40  82.0, 78.7, 80.6, 81.3, 73.1, 73.8, 79.7   (last day 79.7)
#         wk41  80.4, 82.0, 80.0, 83.5, 83.1, 81.0         (mean 81.7)
#     Week 41 is the first week of this series with every day above 80 %. The
#     2026-10-06 run's single strongest aggravating signal - the 73.1 % series
#     low with Nord-Kivu at 60.2 % - did not persist.
#     *** CAVEAT, AND IT IS NOT SMALL: ON 10 OCTOBER ITURI AND SUD-UBANGI
#     TRANSMITTED NO ALERT OR CONTACT DATA AT ALL. The 81.0 % printed that day
#     rests on a denominator of 19,346 contacts against 26,170 seen the day
#     before, and its provincial split is Haut-Uele 95.1 %, Bas-Uele 92.9 %,
#     Tshopo 88.9 %, Nord-Kivu 78.9 % - with the epicentre simply absent. The
#     5-9 October days are the comparable ones, and they run 80.4-83.5 %. A
#     province that stops transmitting surveillance data for a day is also how
#     this series produced 3 October's +102, so THE CATCH-UP RISK AT +1 IS
#     REAL AND IS CARRIED IN THE UPPER TAIL, not in the median.
#
# (c) ITURI, 74 % OF THE EPIDEMIC, FELL HARD; NORD-KIVU DID NOT MOVE.
#     Monday-Saturday provincial increments (imputation-free):
#         Ituri      245 -> 189  x0.771     cum 6,639 / 3,074  CFR 46.3 %
#         Nord-Kivu  155 -> 154  x0.994     cum 1,883 / 1,075  CFR 57.1 %
#         Haut-Uele   22 ->  20            cum   379 /   159  CFR 42.0 %
#         Tshopo       6 ->   9            cum    59 /    22
#         Bas-Uele     0 ->   3            cum    13 /     4
#     Nord-Kivu is now 41.1 % of new cases against 36.2 % the week before - it
#     has not accelerated, but it is no longer being diluted by Ituri.
#
# (d) GEOGRAPHIC SPREAD CONTINUED AT THE PERIPHERY WHILE THE CORE FELL. A new
#     health zone, the second in a week: INSP N-0147 (8 Oct) reports "la
#     notification d'un premier cas de la zone de sante de Dakwa (anciennement
#     Angu), au Bas-Uele, necessitant une riposte rapide et ciblee". 64/167 ->
#     65/167 (38.9 %) in seven provinces. Bas-Uele had added nothing for three
#     weeks and added 3 cases in week 41; Haut-Uele's Wamba added 7 on 10 Oct,
#     its largest single day; Tshopo added 9 against 6.
#     AND BREADTH ROSE WHILE DEPTH FELL. Counting health zones with >=1 new
#     confirmed case from the SitReps' own zone tables, with ONE parser applied
#     identically to both weeks: 37 in week 40 -> 39 in week 41. (The absolute
#     level is about 2 low because the parser drops wrapped zone names such as
#     Boma-Mangbetu and Makiso-Kisangani; INSP's own weekly bulletin counts 38
#     for its Sunday-Saturday SE39. THE LIKE-FOR-LIKE CHANGE, +2, is what is
#     used.) INSP's SE39 bulletin asserts "le nombre de ZS ayant rapporte des
#     cas confirmes est en baisse"; on the following week's data that is no
#     longer true. Offsetting: 12 health zones have now passed 42 days with no
#     new confirmed case and only 57 of 167 are currently affected.
#
# (e) WHAT DID NOT IMPROVE. Post-mortem-only detection (corpse swabs / total
#     confirmations, from the daily "vivants et deces" laboratory split) rose
#     30.0 % -> 32.2 %. Ituri's burial pipeline is still failing: N-0147 records
#     "Sur 99 alertes EDS (dont 8 reports de la veille), 57 EDS ont ete
#     realises (57,6 %) et 62 corps swabes, avec 32 echecs (32,3 %) lies aux
#     refus a Bambu, Mambasa, Mangala, Fataki et Mandima; 10 reports restaient
#     en fin de journee". Ring opening ran 52.2 % (Ituri) and 48.0 %
#     (Nord-Kivu, "avec un gap important a Katwa"). The Ervebo stock in
#     By 10 Oct Ituri's EDS failure rate was 23 of 108 (21.3 %) and NORD-KIVU
#     DEFERRED 48 BURIALS TO THE NEXT DAY. Nord-Kivu decontaminated 17 of 43
#     households (39.5 %) and its IPC scorecards averaged 37.8 % across seven
#     facilities with none above 80 %. WHO DON619 (8 Oct) puts 264 of the 372
#     deaths in its inter-report period - 71 % - in the community.
#     TREATMENT CAPACITY IS BINDING WHERE THE TRANSMISSION IS: Nord-Kivu bed
#     occupancy 94.9 % with suspect beds saturated at 95.8 % and 148 patients
#     (31.2 %) managed OUTSIDE an ETC, against Ituri at 35.5 %. Bas-Uele, the
#     province with the new health zone, has NO standard ETC - it is still
#     under construction - and no ambulance for transfers.
#     AND THE VACCINE PROGRAMME WENT BACKWARDS. INSP N-0149, 10 Oct: "En
#     Ituri, la vaccination des PPL et l'etude de l'immunite croisee avec la
#     souche BDBV restent SUSPENDUES dans l'attente de l'approvisionnement en
#     vaccin Ervebo par le PEV national" - frontline vaccination suspended in
#     the EPICENTRE for want of supply, with the BRAVO research protocol also
#     suspended. This cannot change incidence (7,775 frontline workers
#     vaccinated at 7 Oct against 8,978 confirmed cases, no ring vaccination,
#     and Ervebo is a ZAIRE vaccine used off-label against a BUNDIBUGYO
#     outbreak), but it is the clearest single measure of a response whose
#     logistics are failing.
#     Bas-Uele is at ZERO doses with 1,500 of 13,202 vaccinated (11.4 %).
#     Community share of confirmed deaths fell only 66.8 % -> 63.8 %.
#
# (f) AND THE DECLINE IS NOT YET VISIBLE IN THE MONTHLY AGGREGATE. Pairing the
#     weeks to cancel the oscillation:
#         wk38 + wk39 = 858 cases / 414 deaths
#         wk40 + wk41 = 915 cases / 444 deaths     +6.6 % / +7.2 %
#     The epidemic has NOT declined over the last four weeks; it has oscillated
#     around ~443 cases/week with no trend (4-week log-linear slope -0.0072/wk,
#     se 0.0599). The -6.5 %/week in the 6-week window is carried entirely by
#     the wk36-37 level, now five weeks old. THIS IS THE SINGLE MOST IMPORTANT
#     FACT IN THIS RUN AND IT PULLS AGAINST (a)-(c).

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# THE CENTRAL PATH. Four candidates for week 42, blended in logs. The blend
# replaces any single extrapolation because this series oscillates: the lag-1
# autocorrelation of residuals around the 8-week log-linear fit is -0.112
# (cases) and +0.037 (deaths), and the two runs that extrapolated the latest
# step (2026-09-22 and 2026-09-29) produced the two worst misses in the series.
#
#   candidate                                      value   weight
#   ---------------------------------------------  -----   ------
#   no change                                        428     0.32
#   continuation of the last step (x0.8789)          376     0.12
#   reversion to the 4-week mean level (443.25)      443     0.20
#   8-week log-linear trend, fitted at wk42          408     0.26
#   the published real-time model's own +1 median    614     0.10
#
#   exp(0.32 ln 428 + 0.12 ln 376 + 0.20 ln 443
#       + 0.26 ln 408 + 0.10 ln 614) = 434.5
#
# *** THE FIFTH CANDIDATE IS NEW, AND ITS WEIGHT OF 0.10 IS THE SINGLE MOST
#     ARGUED NUMBER IN THIS RUN. The epiforecasts BVDOutbreakSize build
#     `results-3020` (published 2026-10-12 13:26, commit f8b5c5e, DATA CUT
#     10 OCTOBER - the same week as this anchor) forecasts 614 new confirmed
#     cases (90% CrI 434-844) for the week to 17 October, against this run's
#     434.5 blend. That is a ratio of 1.41, and THEIR 90% LOWER BOUND SITS
#     ABOVE THIS RUN'S BLEND. Their posterior has R_T = 1.12 (90% 0.84-1.54)
#     with P(R_T > 1) = 0.75, against 0.809 and P = 0.095 at their 27 September
#     cut - a complete reversal in their own read, in the same direction as
#     this run's four-week-aggregate finding (2f).
#     SO WHY ONLY 0.10? Because the same build publishes its own forecast
#     skill, and on THIS EXACT STREAM it is bad: relative CRPS against a
#     persistence baseline of 5.51 cross-release (90% coverage 0.87, BIAS
#     +0.38, n=127) and 2.43 frozen (coverage 0.76, BIAS +0.30, n=286). Values
#     above 1 are worse than persistence; it beats persistence on 1 of its 5
#     streams and confirmed cases is not that stream. The bias is POSITIVE,
#     i.e. it has historically forecast too many confirmed cases. A corroborant:
#     its own fitted `expected_confirmed_T` at the 10 October cut is
#     9,551-9,808 (30% CrI) against an OBSERVED 8,978, so roughly 600 of its
#     forecast "new confirmed cases" is its own level catching up to the data.
#     A model that is 2.4-5.5x worse than persistence with a documented upward
#     bias earns a seat at the table, not the table. 0.10 moves the blend from
#     416 to 434 - a +4.5 % shift - and the band below reaches its median.
#
# The 8-week fit is preferred to the 6-week fit as the trend candidate because
# the 6-week window (-0.0648/wk) is dominated by a level change that finished
# five weeks ago, while the 8-week fit (-0.0437/wk, se 0.0174) spans the whole
# decline and the whole plateau. The 4-week fit (-0.0072/wk, se 0.0599) is
# represented by the no-change and level-reversion candidates instead.
CAND_FLAT = 428.0
CAND_CONTINUATION = 376.1      # 428 * exp(ln(428/487))
CAND_LEVEL_REVERSION = 443.25  # mean(475, 383, 487, 428)
CAND_TREND_8WK = 407.9         # 8-week log-linear fit evaluated at wk42
CAND_PUBLISHED_MODEL = 614.0   # epiforecasts results-3020, cut 10 Oct 2026
CAND_WEIGHTS = {"flat": 0.32, "continuation": 0.12,
                "level_reversion": 0.20, "trend_8wk": 0.26,
                "published_model": 0.10}

# TWO SHADES, both small, both named, and they very nearly cancel.
SHADE_LEADING_INDICATORS = 0.990
#   DOWN. Positivity fell 3.2 points on +6 % sample volume (2a) and contact
#   follow-up held above 80 % every day for the first time (2b). These are
#   leading indicators of the NEXT week's confirmations, not of the last one,
#   and they both point down. The shade is deliberately small - 1 % - because
#   the same diagnostic pointed up last week and the week that followed fell.
SHADE_PERIPHERY = 1.005
#   UP. Dakwa is a new health zone in a province that had been static for three
#   weeks; Haut-Uele, Tshopo and Bas-Uele all added more than the week before
#   (2d). Peripheral ignition in under-resourced provinces (the Health Cluster
#   counted 6 responding organisations in Haut-Uele and 2 in Bas-Uele against
#   ~58 in Ituri) is how this outbreak has repeatedly re-based itself.

import math  # noqa: E402

_blend = math.exp(
    CAND_WEIGHTS["flat"] * math.log(CAND_FLAT)
    + CAND_WEIGHTS["continuation"] * math.log(CAND_CONTINUATION)
    + CAND_WEIGHTS["level_reversion"] * math.log(CAND_LEVEL_REVERSION)
    + CAND_WEIGHTS["trend_8wk"] * math.log(CAND_TREND_8WK)
    + CAND_WEIGHTS["published_model"] * math.log(CAND_PUBLISHED_MODEL))
PLUS1_CENTRAL = _blend * SHADE_LEADING_INDICATORS * SHADE_PERIPHERY   # 432.3
MU_DRIFT = math.log(PLUS1_CENTRAL / WK41_CASES)                       # +0.0100
#   -> a +1 weekly factor of x1.0100, i.e. 432 new confirmed cases in the week
#      ending 18 October - essentially FLAT, and just below the four-week mean
#      level of 443 that this series has oscillated around since week 38.

G_LONG = -0.040
#   The long-run attractor the drift reverts to. The mean of the measured
#   8-week (-0.04369) and 9-week (-0.04751) log-linear slopes is -0.0456; it is
#   SOFTENED to -0.040 for two reasons, both stated. (i) The four-week aggregate
#   shows no decline at all (2f). (ii) The published model at the same data cut
#   puts R_T at 1.12 with P(R_T > 1) = 0.75 and a latest growth rate of
#   +0.0088/day; even discounted for its skill record, a long-run attractor
#   implying a 15-week halving would be asserting more decline than any
#   independent read of the last month supports. -0.040/week is a halving time
#   of 17.3 weeks. RAISED from last run's -0.055 either way.
PHI = 0.75
#   Geometric reversion of the path-level drift toward G_LONG. Unchanged.
#   Resulting central weekly factors: 0.9673, 0.9645, 0.9624, 0.9608
#   -> central weekly-new cases 414, 399, 384, 369.

TAU_DRIFT = 0.150
#   Persistent, path-level regime uncertainty per week - the dominant term at
#   long horizons because a wrong drift compounds. Against a drift of -0.0332
#   this leaves 41 % of paths carrying a NON-DECLINING drift, which is the
#   honest posterior on a series whose last four steps are -0.186, -0.215,
#   +0.240, -0.129.
SIGMA_LEVEL = 0.100
#   Transitory week-to-week latent shocks (clusters igniting and burning out,
#   a health zone opening, a security event).
NB_SIZE_CASES = 110
#   Reporting/counting overdispersion. At a mean of ~432 this is a coefficient
#   of variation of sqrt(1/432 + 1/110) = 0.1064 - one week's reporting noise,
#   present at every horizon and never accumulating.
#
#   IMPLIED +1 LOG-SD = sqrt(0.1064^2 + 0.100^2 + 0.150^2) = 0.2089.
#   *** THE NARROWING THIS RUN FIRST DRAFTED (0.204) IS WITHDRAWN. The anchor
#   does need only one imputed day and the Sunday ratio is four times tighter
#   than last week's weekend ratio, which argued for narrowing - but a 41 %
#   disagreement with the only published real-time model at the same data cut
#   is forecast uncertainty and belongs in the band. At 0.2089 the +1 hi90
#   reaches 610, which covers that model's own median of 614 to within 1 %.
#   The parameters are therefore held at exactly the 2026-10-06 values.
#   CALIBRATION. Eleven resolved +1 pairs now exist (realised / forecast,
#   cases, realised taken on the CURRENT vintage of the report-date series):
#     0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842,
#     1.463, 0.973      geometric mean 0.961, log-sd 0.224
#   The last entry is this run scoring the 2026-10-06 run: forecast 440,
#   realised 428, ratio 0.973 - inside its 50 % band on both metrics after two
#   consecutive out-of-band misses. The tenth entry WORSENS from the 1.369 that
#   run published to 1.463, because week 40 is corrected upward from 456 to 487.
#   This run targets 0.204 against the empirical 0.224 and the last run's 0.209.
#   The small narrowing is argued, not assumed: the anchor needs ONE imputed day
#   rather than two, the five-week Sunday ratio has an sd of 0.018 against the
#   weekend ratio's 0.067, and two of the eleven errors (0.701 and 1.463) are
#   directional-extrapolation errors that the blend above is built to avoid. It
#   deliberately stays well ABOVE the series' own one-step variation around
#   trend (0.113), which measures a realised path rather than forecast error.

# --- deaths, tied to cases through the REPORTED death-to-case ratio --------
LAG_W = 0.45
#   Weight on the PREVIOUS week's cases in the denominator of the ratio.
#   Onset-to-death runs ~8-10 days, so roughly half of a week's reported deaths
#   belong to the previous week's reported cases.
RATIO_0 = 0.485
#   Calibration on weeks 38-41 with the model's own lag weights:
#       week   base = 0.45 C(t-1) + 0.55 C(t)   deaths   ratio
#       wk38            518.7                     222    0.4280
#       wk39            424.4                     192    0.4524
#       wk40            440.2                     224    0.5089
#       wk41            454.6                     220    0.4840
#       4-week mean 0.4683 (log-sd 0.0758); last two weeks 0.4965
#   0.485 sits between the four-week mean (0.4683) and the two-week mean
#   (0.4965), leaning recent. The reason it leans recent rather than sitting at
#   the four-week mean: THE CASE PATH FORECAST HERE IS FLAT, so the LAG_W
#   correction does almost no work, and with a flat path the realised ratio
#   should land near its recent realised value. wk38's 0.428 - the observation
#   dragging the four-week mean down - belongs to the steepest part of the
#   decline, which is the regime least like the one being forecast.
#   Effectively unchanged from last run's 0.477; the ratio has not left
#   0.43-0.51 in four weeks.
RATIO_SD = 0.062
RATIO_WEEK_SD = 0.062
#   Path-level and week-to-week components. Combined log-sd
#   sqrt(0.062^2 + 0.062^2) = 0.0877 against a MEASURED log-sd of 0.0758 over
#   the last four weekly ratios - deliberately a little wider, because four
#   observations estimate a standard deviation badly. BOTH ARE CUT from last
#   run's 0.070 / 0.080, whose combined 0.1064 is now clearly wider than the
#   data: the ratio has not left 0.43-0.51 in four weeks.
RATIO_MIN, RATIO_MAX = 0.30, 0.70
NB_SIZE_DEATHS = 125
#   At a mean of ~200, cv = sqrt(1/200 + 1/125) = 0.1183.

N_PATHS = 200000
SEED = 20261013

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# The probabilities are NOT a separate judgment: each of the same 200,000 paths
# is classified into exactly one of four regimes by `bdbv_model.classify` and
# the path weights are summed. The median path is never classified on its own.
#
# THE CURRENT DYNAMICS, per metric, read off the REPORTED series.
#
#   NEW CONFIRMED CASES    640, 563, 516, 586, 572, 475, 383, 487, 428
#     log steps  -0.128, -0.087, +0.127, -0.024, -0.186, -0.215, +0.240, -0.129
#     Three estimators of "the current weekly rate", and they disagree, which is
#     itself the finding:
#         6-week log-linear slope (wk36..wk41)   -0.06483   (se 0.0296)
#         4-week log-linear slope (wk38..wk41)   -0.00723   (se 0.0599)
#         3-step mean, wk38 -> wk41              -0.03473
#     Doubling/halving: at -0.0356/week the halving time is 19.5 weeks.
#     Rt proxy: with a serial interval of ~15 days, R ~ exp(-0.0356 * 15/7)
#     = 0.93 - just below 1, consistent with a shallow decline.
#
#   NEW CONFIRMED DEATHS   364, 302, 270, 276, 284, 222, 192, 224, 220
#     log steps  -0.187, -0.112, +0.022, +0.029, -0.246, -0.145, +0.154, -0.018
#         6-week log-linear slope   -0.05689   (se 0.0282)
#         4-week log-linear slope   +0.01270   (se 0.0389)
#         3-step mean               -0.00302
#     THE DEATH SERIES HAS NOT DECLINED FOR FOUR WEEKS (222, 192, 224, 220) and
#     its four-week slope is POSITIVE. Deaths lag cases by roughly half a week,
#     so a flat death series is a statement about incidence one to two weeks
#     ago - and it agrees with (2f) rather than with (2a)-(2c).
G_NOW = {"cases": -0.0356, "deaths": -0.0157}
#   *** THE ESTIMATOR IS CHANGED, AND THE CHANGE IS THE POINT. The 2026-10-06
#   run averaged TWO estimators (the 6-week slope and the 3-step mean). This run
#   averages THREE, adding the 4-week log-linear slope, because the three
#   windows now disagree by a factor of nine on cases and by a sign on deaths.
#   Dropping the 4-week window would assert a 6.5 %/week decline that the last
#   month of data simply does not show (2f); keeping only the 4-week window
#   would assert a flat epidemic and ignore that the series is 33 % below its
#   wk36 level. The three-way mean - cases -3.6 %/week, deaths -1.6 %/week - is
#   the honest description: A SHALLOW DECLINE, SHALLOWER ON DEATHS THAN ON
#   CASES. (Last run both metrics landed on -6.8 %/week; this week they split,
#   and the split is real.)
TREND_BAND = 0.058
#   Half-width of the `continued_trend` band in weekly log-rate terms. Set to
#   about two standard deviations of the SPREAD ACROSS the three estimators
#   above (cases: sd 0.0288 -> 2 sd = 0.0576), which this week is a better
#   measure of how well "the current regime" is known than the standard error
#   of any one fit. It coincides almost exactly with 2 se of the 6-week slope
#   (0.0591). Essentially unchanged from last run's 0.055.
SIGMA_OBS = 0.11
#   Widens the band at short horizons - band(h) = sqrt(TREND_BAND^2 +
#   SIGMA_OBS^2/h) - because ONE noisy reported week is not a regime change.
#   At +1 the band is 0.1244; at +2 0.0970, at +3 0.0860, at +4 0.0799.
PLATEAU_BAND = 0.10
#   The spec's "net near-zero change", applied to the NET log change r over the
#   whole horizon. It covers both the stall case and the up-then-down case,
#   which is classified on its endpoint as the spec requires.
#
#   Concretely, at +1 these thresholds partition next week's reported case count
#   as     below 365 -> peak_decline | 365-468 -> continued_trend |
#          468-473 -> plateau | above 473 -> reacceleration
#   and at +4 the continued_trend window is 270-511 against a plateau band of
#   387-473.
#
#   *** THEREFORE `plateau` PRINTS 0.02 AT +1 AND 0.00 AT +2..+4, AND THAT IS
#   THE HONEST ANSWER RATHER THAN A DEFECT. The continued_trend window grows
#   like h*band(h) while the plateau band |r| <= 0.10 is fixed, so plateau can
#   only be non-empty while band(h) < 0.10/h + |G_NOW|. With G_NOW = -0.0356
#   that requires band(2) < 0.0856 and band(4) < 0.0606 - below the
#   SIGMA_OBS = 0.11 floor alone at +2 (0.0778) and barely above it at +4. NO
#   DEFENSIBLE TREND_BAND AVOIDS THIS. The substantive reason is simpler than
#   the arithmetic: WHEN THE CURRENT REGIME IS ITSELF A 3.6 %/WEEK DECLINE, A
#   NET-NEAR-ZERO OUTCOME IS NOT A SUBSTANTIAL CHANGE IN DYNAMICS - IT IS THE
#   CURRENT REGIME. The spec defines any_substantial_change as the complement
#   of continued_trend, so the precedence has to resolve the overlap toward
#   continuation, and a near-flat regime leaves `plateau` with nothing of its
#   own to describe. Last run, with G_NOW = -0.0675, printed 0.04-0.07 for the
#   same reason in milder form.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# *** THE BASE RATE ARGUMENT THAT HELD THIS DELIVERABLE DOWN FOR SIXTEEN WEEKS
#     WAS BROKEN THIS WEEK, AND NOT BY A NEIGHBOUR.
# Until now: exactly ONE neighbour importation in the whole outbreak - Uganda,
# May-June 2026, 20 confirmed (15 imported, 5 locally acquired), 2 deaths,
# Kampala and Wakiso, last case 21 June, outbreak declared over 28 July (MoH) /
# 27 August (WHO). Sixteen weeks of zero since, through the outbreak's largest
# weeks.
# ON 6 OCTOBER 2026 KENYA CONFIRMED AN IMPORTED BDBV CASE. A Kenyan national
# resident in DRC for ~7 years fell ill in DRC, travelled BY ROAD TO KAMPALA,
# flew Kampala-Nairobi on 3 October, was isolated on arrival at Nairobi
# Hospital, and DIED ON 5 OCTOBER; 28 contacts were quarantined and 23
# passengers plus 4 crew traced. No local transmission in Kenya as of the
# information cutoff. (WHO DON619, 8 Oct 2026; ECDC CDTR week 41, 9 Oct 2026.)
# KENYA IS NOT IN THE NEIGHBOUR SET - it has no land border with DRC - so it
# cannot appear in this CSV. But it changes three things that do:
#   (i)   THE EXPORT PATHWAY IS DEMONSTRABLY LIVE AGAIN after sixteen weeks of
#         silence. The "zero importations" evidence is no longer evidence that
#         nobody infectious is leaving DRC; it is evidence that the nine
#         neighbours have not CONFIRMED one.
#   (ii)  THE CASE PHYSICALLY TRANSITED UGANDA BY ROAD AND THROUGH KAMPALA
#         WHILE INFECTIOUS, and was not flagged by exit or entry screening in
#         either Uganda or Kenya. Uganda therefore had an infectious BDBV case
#         on its territory in early October. It is not an "imported case
#         reported in Uganda" on the spec's definition, because Uganda never
#         confirmed it - which is exactly why it is evidence that Uganda's
#         sixteen-week zero overstates how well that corridor is watched.
#   (iii) THE MECHANISM IS THE ONE ALREADY DOCUMENTED FOR UGANDA'S OWN
#         OUTBREAK: not border-village spread but long-distance travel by a
#         sick person toward specialist care, which point-of-entry screening
#         does not catch (15 of Uganda's 20 confirmed cases were directly
#         imported from DRC, principally among persons seeking specialised
#         medical care). CNN's write-up of the Kenya case, 10 Oct 2026:
#         "Kenya prepared for Ebola. It still slipped through."
# The levels below are therefore RAISED, most of all for Uganda.
#
# HOW THE DRC TRAJECTORY ENTERS EACH NEIGHBOUR'S NUMBER. The importation hazard
# for neighbour i in week k is  H_i * (C_k / C_0) ** EXPOSURE_ELASTICITY,
# evaluated on the SAME simulated case paths as Numbers and Turning points. So
# the declining central path of section 3 decays every hazard, and the
# `reacceleration` paths of section 4 are exactly the paths on which every
# neighbour's hazard is highest. That shared driver is also the stated
# DEPENDENCE ASSUMPTION behind ANY_NEIGHBOUR, which is computed as the fraction
# of paths with >=1 neighbour event - NOT as an independence product. The
# dependence is positive, so ANY sits BELOW the independence product and well
# inside max_i p_i <= ANY <= min(1, sum_i p_i).
EXPOSURE_ELASTICITY = 0.85
#   LOWERED from 0.90, and the reason is specific to this week's geography.
#   The national decline is concentrated in the CORE (Ituri -23 % Monday-
#   Saturday, which is 74 % of the epidemic) while the BORDER-FACING PERIPHERY
#   grew: Bas-Uele 0 -> 3 with a new health zone (Dakwa) facing the Central
#   African Republic, Haut-Uele's Wamba +7 on its largest single day, Tshopo
#   6 -> 9 on the Congo River. An elasticity near 1 would propagate the national
#   decline to CAR, South Sudan and the Republic of the Congo, which is exactly
#   backwards this week. The per-country evidence is put in the LEVELS below
#   instead, where it belongs.
LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay.

SPREAD_HAZARD = {
    # 1. UGANDA - first, and RAISED sharply (0.0245 -> 0.0290), reversing the
    #    trim this run first drafted on the DRC-side geography alone. Two of
    #    its three drivers are new this week:
    #    (a) THE KENYA EXPORT TRANSITED IT. A case infectious enough to die two
    #        days after landing in Nairobi travelled DRC -> road -> Kampala ->
    #        Entebbe without being detected. Whatever that traveller's exposure
    #        did or did not seed in Uganda, the corridor is open and the
    #        screening on it did not work.
    #    (b) TWO CORPSES WERE INTERCEPTED AT UGANDA-FACING BORDER POINTS ON ONE
    #        DAY. INSP N-0149 (10 Oct): a dead body intercepted at the PoE de
    #        KASINDI - the main DRC-Uganda road crossing to Mpondwe/Bwera - and
    #        sent to CSR Lubiriha for swabbing; and the body of a newborn
    #        intercepted at the Barriere DGDA in MAHAGI health zone (Goli/Vurra
    #        corridor), swabbed, result pending.
    #    (c) Against these, the DRC-side geography cooled: Ituri, which faces
    #        Uganda across Lake Albert and at Aru/Ariwara/Mahagi, fell x0.771
    #        Monday-Saturday, and Nord-Kivu, which faces it on the
    #        Kasindi-Mpondwe axis, was flat (x0.994). Border-adjacent zones
    #        remain small: Mutwanga 23 cumulative, Tchomia 76, Aru 9 (+1 on
    #        10 Oct), Ariwara 8, Mahagi 4; Beni (442) and Mabalako (+6 in week
    #        41) keep the axis warm.
    #    MITIGANT: INSP's PoE table for 10 Oct records 252,382 people passing
    #    strategic points of entry in 24 hours with 98.0 % screened, 7 alerts,
    #    5 validated and 2 bodies intercepted and 100 % swabbed - the cascade
    #    does fire. But PoC Butuhe (Nord-Kivu) has been non-functional since
    #    26 September and PoC Avakubi and Zunguluka (Ituri) are non-functional
    #    for insecurity.
    "Uganda": 0.0320,
    #    LEVEL CHECK. 0.0320/week gives P(imported case by +4) = 0.117 and
    #    P(>=1 by year-end, ~11 weeks) = 0.30. The research pass's own
    #    qualitative read is "high" for year-end and "expect further
    #    importations into Uganda as the base case, not the tail case"; this
    #    run deliberately sits BELOW that, for two measured reasons. (i) A
    #    SIXTEEN-WEEK OBSERVED ZERO at national incidence HIGHER than today's
    #    is a measurement; "high" is a judgment. At 0.0320/week the chance of
    #    seeing no Ugandan case in those sixteen weeks is exp(-0.51) = 0.60 -
    #    comfortable; at the 0.08/week that "high" would imply it is 0.28,
    #    which the record does not support. (ii) THE KENYA EPISODE CUTS BOTH
    #    WAYS. On the spec's definition `imported_case` is a case CONFIRMED IN
    #    THAT COUNTRY. A patient who crossed Uganda by road, cleared Entebbe
    #    and was confirmed in Nairobi is evidence that the corridor carries
    #    infectious people AND evidence that carrying them does not
    #    automatically make them Ugandan confirmed cases.
    # 2. SOUTH SUDAN - RAISED (0.0175 -> 0.0190). Haut-Uele, which borders it,
    #    sustained
    #    ~20 confirmed cases/week (22 -> 20 Monday-Saturday) and Wamba posted 7
    #    on 10 October, its largest single day; DUNGU, the health zone
    #    contiguous with South Sudan, is still affected but still at ONE
    #    cumulative case, so the adjacency is real but has not grown. WHO
    #    DON618 flags Dungu explicitly as increasing cross-border risk with
    #    South Sudan. The Aru/Ariwara corridor runs on to Koboko and South
    #    Sudan, and the United States now funnels travellers who have been in
    #    UGANDA OR SOUTH SUDAN - not DRC - through designated airports for
    #    enhanced screening, which is an external read of where the leakage is
    #    expected. It has the worst published readiness of the nine (65 %,
    #    July 2026, not updated since) and ranks #1 on the continental mobility
    #    model.
    "South Sudan": 0.0195,
    # 3. RWANDA - TRIMMED (0.0105 -> 0.0098). Last run raised Rwanda from fifth
    #    to third because "Nord-Kivu, the Rwanda-facing province, is the one
    #    accelerating". It is not accelerating now: x0.994 Monday-Saturday, and
    #    Goma health zone is still at ONE cumulative case having added none for
    #    months. Kept third rather than cut further because the continental
    #    mobility model ranks Rwanda #2 and says in terms that the earlier
    #    Lancet model misclassified it, and because the DRC side of the
    #    highest-volume DRC-Rwanda crossing (Goma-Gisenyi/Rubavu) is not under
    #    Congolese state control - and because the DRC index case of SUD-UBANGI
    #    (11 Sep) is recorded as having travelled from Sud-Kivu VIA RWANDA AND
    #    UGANDA, i.e. the Rwanda transit corridor is demonstrably used by
    #    infected people even when Rwanda itself confirms nothing. Mitigants:
    #    mandatory quarantine for travellers returning from DRC since 22 May
    #    2026, and the densest community surveillance of any neighbour.
    "Rwanda": 0.0102,
    # 4. CENTRAL AFRICAN REPUBLIC - RAISED, and this is the largest re-ranking
    #    in this run (0.0095 -> 0.0115). The 2026-10-06 run cut CAR explicitly
    #    because "the adjacent case load did not move at all this week -
    #    Bas-Uele stood at 10 and Sud-Ubangi at 2 on every day from 26 Sep to
    #    2 Oct". THAT REASON IS GONE. Bas-Uele, which borders CAR, went
    #    10 -> 13 in week 41 and INSP N-0147 (8 Oct) reports a NEW HEALTH ZONE
    #    there - "la notification d'un premier cas de la zone de sante de Dakwa
    #    (anciennement Angu), au Bas-Uele, necessitant une riposte rapide et
    #    ciblee". Bas-Uele is also the province with the thinnest response
    #    (2 responding organisations) and an Ervebo stock of ZERO doses with
    #    11.4 % of its priority target vaccinated. WHO's rapid risk assessment
    #    names CAR with Uganda and South Sudan as "of particular concern".
    "Central African Republic": 0.0115,
    # 5. BURUNDI - trimmed (0.0080 -> 0.0078). The nearest transmission is
    #    Sud-Kivu's THREE cumulative cases (Miti-Murhesa), with nothing new
    #    since May, so the pathway is transit via Goma/Bukavu rather than
    #    adjacency. High-traffic crossings (Gatumba, Rumonge port) and a
    #    visibly working alert cascade. Aggravator: M23 pressure on Uvira,
    #    directly opposite Bujumbura.
    "Burundi": 0.0078,
    # 6. REPUBLIC OF THE CONGO - RAISED (0.0062 -> 0.0068). Its risk runs
    #    through the Congo River, and the leading indicator the last run named
    #    moved: Tshopo went 50 -> 59 cumulative in week 41 (9 new against 6),
    #    with Makiso-Kisangani - the river port - at 32. Sud-Ubangi's Bulu is
    #    still at 2. Still sixth because the continental model puts RoC alone
    #    among the nine outside the high-risk quartile, and because its risk is
    #    conditional on KINSHASA being seeded, which has not happened.
    "Republic of the Congo": 0.0068,
    # 7-9. TANZANIA, ZAMBIA, ANGOLA. Borders on provinces with no confirmed
    #    cases at all; no measured traveller flow from any affected health
    #    zone. Only the long-distance air/road channel. Zambia sits above
    #    Angola because the continental model ranks it #3 on aggregate DRC
    #    mobility. All three essentially unchanged.
    "Tanzania": 0.0034,
    "Zambia": 0.0026,
    "Angola": 0.0019,
}

# P(an importation ever produces a CONFIRMED locally acquired case). The
# ordering is almost the REVERSE of the importation ordering, and that
# inversion is the substantive point of this deliverable: the countries most
# likely to receive a case are not the ones least able to hold it. No neighbour
# is put below ~1/3, because the single observed precedent - Uganda's own
# May-June importation - DID seed local transmission (5 of its 20 cases).
# ONE STRUCTURAL FACT APPLIES TO ALL NINE: there is no Bundibugyo vaccine.
# Ervebo is rVSV-ZEBOV, a ZAIRE ebolavirus vaccine; WHO SAGE concluded on
# 19 August 2026 that it be used against BDBV only within a research protocol.
# No neighbour has ring or readiness vaccination available against this virus.
LOCAL_GIVEN_IMPORT = {
    # The ordering follows the ONE quantitative readiness assessment that
    # covers all nine - the Fanelli et al. medRxiv preprint (v2, 4 Sep 2026),
    # which integrates land and air mobility with conflict-adjusted travel
    # times and scores preparedness by pillar. It finds the READINESS GAPS
    # LARGEST IN SOUTH SUDAN, BURUNDI AND CAR (South Sudan: human resources,
    # IPC, points of entry; Burundi: laboratory, human resources, RCCE, points
    # of entry; CAR: IPC, laboratory, human resources, RCCE, points of entry)
    # and identifies ZAMBIA AND TANZANIA as combining high importation risk
    # with HIGH healthcare-system capacity AND high emergency preparedness.
    "Central African Republic": 0.65,   # worst combined profile of the nine
    "South Sudan": 0.60,                # 65 % readiness, low IPC and HR
    "Burundi": 0.58,                    # RAISED 0.52 -> 0.58: named with South
                                        # Sudan and CAR for the largest
                                        # readiness gaps, and the neighbour
                                        # where an importation would most
                                        # likely go undetected longest
    "Republic of the Congo": 0.55,
    "Angola": 0.45,                     # intermediate readiness
    "Rwanda": 0.35,                     # densest community surveillance of the
                                        # nine; mandatory quarantine for DRC
                                        # returnees since 22 May 2026
    "Uganda": 0.33,                     # 15 importations produced 5 secondary
                                        # cases and NO community transmission;
                                        # 7-1-7 targets met on its index case
    "Zambia": 0.33,                     # CUT 0.40 -> 0.33: high capacity AND
    "Tanzania": 0.33,                   # high preparedness on the same model
}

# ===========================================================================
# 6. DELIVERABLE 4 - UNDERREPORTING (present-state nowcast)
# ===========================================================================
# ONE reporting-rate distribution per metric, given as (median, lo90, hi90) and
# turned into the 19 quantiles by a SPLIT LOGIT-NORMAL (see bdbv_model). The
# other two published quantities are exact monotone DECREASING transforms of
# it, so their quantile columns flip:
#     underreporting_rate[q]   = 1 - reporting_rate[1-q]
#     underreporting_factor[q] = 1 / reporting_rate[1-q]
#
# THE WEEK MOVED THE CASE SIDE UP AND LEFT THE DEATH SIDE ALONE.
#   UP (case ascertainment improved):
#     * Contact follow-up above 80 % on every day of week 41 (80.4, 82.0, 80.0,
#       83.5, 83.1, 81.0) against a week-40 series low of 73.1 %. More of the
#       epidemic is being found through the contact channel rather than at
#       death.
#     * Test positivity fell 18.2 % -> 15.0 % while sample volume ROSE 6 %
#       (392 -> 416/day). Testing is chasing the epidemic less far behind.
#     * Community share of confirmed deaths 66.8 % -> 63.8 %.
#   DOWN (and these are why the move is 0.010 and not 0.040):
#     * Post-mortem-only detection ROSE 30.0 % -> 32.2 %: a third of all
#       confirmations are still corpse swabs, i.e. cases never ascertained
#       alive.
#     * Ituri's burial pipeline is failing: N-0147, 8 Oct - "Sur 99 alertes EDS
#       (dont 8 reports de la veille), 57 EDS ont ete realises (57,6 %) et 62
#       corps swabes, avec 32 echecs (32,3 %) lies aux refus a Bambu, Mambasa,
#       Mangala, Fataki et Mandima; 10 reports restaient en fin de journee".
#     * Ring opening 52.2 % (Ituri) and 48.0 % (Nord-Kivu, "avec un gap
#       important a Katwa"); no household, school or ESS received kits.
#     * N-0148's own laboratory "defi majeur": "les contraintes liees a
#       l'acheminement rapide des echantillons depuis les zones difficiles
#       d'acces et a la disponibilite continue des intrants de laboratoire".
#     * Bas-Uele, where the new health zone opened, has an Ervebo stock of ZERO
#       and two responding organisations.
#   WHAT KEEPS THE RATE FAR BELOW 1, structural and unchanged: DRC counts ZERO
#   probable cases nationally (the word does not appear in SitReps N-0136..
#   N-0149; probables were ~4.5 % of the 2018-20 DRC outbreak), laboratory
#   testing reaches only ~72 % of validated alerts, ~10.6 contacts are listed
#   per confirmed case against a >=20 target, and the IHR Emergency Committee
#   finds only ~20 % of cases identified through contact follow-up and ~40 %
#   ever linked to a transmission chain. NO SEROSURVEY OR OTHER
#   NON-SURVEILLANCE MEASUREMENT OF TRUE BURDEN EXISTS - every burden estimate
#   in circulation is model-based, which is why the intervals are wide.
REPORTING_RATE = {
    # metric: (median, lo90, hi90)
    "cases":  (0.390, 0.248, 0.575),
    "deaths": (0.640, 0.430, 0.875),
}
# *** BOTH RATES ARE HELD EXACTLY AT THE 2026-10-06 VALUES, AND THAT IS A
#     DECISION. The week's field evidence on the case side is mildly POSITIVE
#     (follow-up above 80 %, positivity down on more testing, community
#     death share down), which on its own would have moved cases 0.390 ->
#     0.395. It is cancelled by a new and better measurement pulling the other
#     way: the epiforecasts build `results-3020` (data cut 10 Oct, published
#     12 Oct) now publishes a `median modelled ascertainment` of
#     **0.342-0.410 at 30 % CrI and 0.251-0.532 at 90 %** - a median of about
#     0.376, BELOW this series' 0.390, where a week ago the same model's
#     implied rate (0.463) was well ABOVE it. The two moves are of opposite
#     sign and similar size, so the net is none.
#     THE CONVERGENCE IS WORTH STATING PLAINLY: this deliverable's published
#     interval (0.248-0.575 at 90 %) and the model's (0.251-0.532) now very
#     nearly coincide, after eleven weeks in which they did not. The remaining
#     gap is at the top, where this run allows more room for the response to
#     be doing better than the model thinks.
#
# IMPLIED TRUE BURDEN at the anchor: cases 9,031 / 0.390 = ~23,156;
# deaths 4,368 / 0.640 = ~6,825; IMPLIED TRUE CFR ~29.5 %.
# For comparison, the same model puts cumulative INFECTIONS at 19,540
# (90 % 14,026-29,234) and cumulative symptom onsets at 18,580, implying a
# cumulative reporting rate of 0.459 on infections and 0.483 on onsets. Those
# are different quantities from its own ascertainment parameter and they do not
# agree with it; both are reported rather than reconciled.
# *** THE LARGEST DISCLOSED TENSION IN THIS RUN, CARRIED FORWARD UNRESOLVED.
#     The published real-time model puts the infection-denominator CFR near
#     0.49, which would require cases and deaths to be ascertained ALMOST
#     EQUALLY. This run keeps ~30 % on MEASURED subgroup data instead:
#       * health workers, the best-ascertained cohort: CFR 23.3 % (47/202);
#       * in-facility outcomes: ~33 %;
#       * the 2026 re-estimate of the 2007 Uganda BDBV outbreak adjusting for
#         under-ascertainment: CFR 31 %, "declining to 25 %";
#       * historical BDBV benchmarks 30 % (2007 Uganda) and 50 % (2012 DRC).
#     WHERE ASCERTAINMENT IS GOOD, THE BDBV CFR IS 23-33 %. The disagreement is
#     real, it is not resolved here, and it remains the single number in this
#     run most likely to be wrong.
#     THE GAP IS NOW FULLY QUANTIFIED FROM THE MODEL'S SIDE TOO. Build
#     results-3020 gives a structural (infection-denominator) CFR of 0.484
#     (90 % 0.388-0.605) and a DELAY-CORRECTED CFR AMONG CONFIRMED CASES of
#     0.463 (90 % 0.423-0.509) against a naive 48.3 %. Taken together those
#     require case and death ascertainment to be nearly EQUAL (~0.46 each),
#     which is flatly inconsistent with a corpse-swab channel that supplies a
#     third of all confirmations. Its `incare_cfr` of 0.466-0.493 is the
#     in-facility CFR - the cohort where ascertainment is best - and it is
#     DOUBLE the 23.3 % measured among health workers. This run cannot
#     reconcile those two measurements and does not pretend to; it follows the
#     directly measured cohorts and flags the consequence.
# The deaths/cases reporting-rate ratio is 1.641, exactly last run's - the
# corpse-swab channel still finds fatal cases the passive case channel misses,
# but by slightly less, because the case channel improved and the burial
# channel did not.
#
# *** THE DEATH RATE IS LEFT EXACTLY UNCHANGED AT 0.640, AND THAT IS A DECISION
#     RATHER THAN AN OMISSION. The week's death-side evidence genuinely cancels:
#     the community share of confirmed deaths fell 66.8 % -> 63.8 % on the daily
#     splits (good), while WHO DON619 puts 264 of 372 deaths (71 %) in the
#     community over its longer inter-report window (bad); Ituri's corpse-swab
#     failure rate was 32.3 % on 8 Oct and 21.3 % on 10 Oct (improving within
#     the week, still high); and Nord-Kivu deferred 48 burials in one day -
#     which is LATE reporting, deliverable 5, not a permanent loss. A refusal
#     is a permanent loss; a deferral is not. The two move the two deliverables
#     in opposite directions and both are reflected.

# ===========================================================================
# 7. DELIVERABLE 5 - LATE REPORTING (recent-week backfill)
# ===========================================================================
# THE TWO-BASIS TRAP, restated because it governs everything here.
#   (a) REPORT-DATE BASIS. Right-truncation of a COMPLETED week is ~zero: all
#       14 consecutive daily transitions audited this run have a cumulative
#       delta exactly equal to that SitRep's own stated 24-hour count, nationally
#       and by province. That is a COUNTING CONVENTION, not an absence of delay -
#       a late case enters as a NEW case on its entry date and never revises the
#       week it belongs to.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for. It is right-truncated, and the magnitude is DOCUMENTED rather than
#       inferred: three published vintages of epi week 38 read 475 (report-date
#       / WHO AFRO), 414 (OCHA, from SitRep N-0141) and 388 (Africa CDC), with
#       the cumulative untouched, and OCHA's own footnote names the mechanism -
#       "Les variations observees integrent des harmonisations retrospectives".
#   Reading (a) as (b) would understate right-truncation roughly fourfold.
#
# Per scenario a delay distribution is drawn (a gamma body plus a "dragged
# backlog" tail), the cohort's seven onset days are averaged over, and the three
# published quantities are computed ON THAT SCENARIO, so
#     u0 = sum_k late_k + still_4   and   still_k = u0 - sum_{j<=k} late_j
# hold EXACTLY on every scenario and only approximately for the published
# medians - which is what the spec asks for.
#
# THE CENTRAL PROFILE IS SPED UP from last run's mean 8.2 days to 7.3. The
# refit to the published anchor (below) does most of that work; four dated
# observations from week 41 say the pipeline genuinely got faster and so the
# refit is accepted rather than damped:
#   1. National sample throughput ROSE 6 % (391.8 -> 415.5/day) while positivity
#      FELL 3.2 points - the laboratory stopped being the binding constraint.
#   2. N-0148 leads with a 33.4 % increase in samples analysed day-on-day.
#   3. Contact follow-up above 80 % every day means more cases enter through a
#      channel that is already being watched, which is the fast channel.
#   4. Isolation occupancy stabilised (945-978 in CTE through the week) rather
#      than the 100 % utilisation reported in Nord-Kivu a week earlier.
# AGAINST, and the reason the speed-up is 0.2 days and not 1.0, with three
# dated sources pulling the other way:
#   * INSP'S OWN WEEKLY BULLETIN SAYS SO. The SE39 epidemiological profile
#     (Comite National de Coordination meeting 7 Oct, PDF uploaded 12 Oct)
#     concludes: "Toutefois, les retards lies a la detection de cas ne
#     permettent pas une meilleure evaluation de la situation." That is the
#     primary source stating, in the week being forecast, that detection delay
#     is material enough to impair its own situational assessment.
#   * ROCHE DIAGNOSTICS ANNOUNCED ON 7 OCTOBER that testing demand is outrunning
#     DRC laboratory capacity, and delivered two molecular instruments to INSP -
#     which must still be installed, staffed and validated for the Bundibugyo
#     assay before they reach Bunia. Relief is announced, not delivered.
#   * THE ITURI EDS QUEUE PERSISTS (8 deferrals carried into 8 Oct, 10 still
#     open at the end of it) and N-0148's laboratory "defi majeur" is still
#     "les contraintes liees a l'acheminement rapide des echantillons depuis
#     les zones difficiles d'acces".
DELAY = {
    "cases":  {"mean": 7.3, "mean_log_sd": 0.12, "cv": 0.62, "cv_log_sd": 0.10,
               "tail_w": 0.07, "tail_w_sd": 0.03, "tail_mean": 25.0},
    "deaths": {"mean": 9.5, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
               "tail_w": 0.10, "tail_w_sd": 0.04, "tail_mean": 30.0},
}
# *** THE ANCHOR THIS DELIVERABLE LOST LAST WEEK IS PUBLISHED AGAIN, AND THE
#     CASE PROFILE IS REFITTED TO IT RATHER THAN NUDGED. Build results-3020
#     (data cut 10 Oct) publishes, in its surveillance table, the SHARE OF
#     EVENTUAL REPORTS ARRIVING WITHIN 7 DAYS of the median onset date:
#     **0.526-0.541 at 30 % CrI, 0.500-0.567 at 90 %**. Its repository also
#     documents the shape beyond that: "Roughly 90 % of a bar's eventual total
#     is in by delay 14-17 days and 95-97 % by 20-25 days", with
#     ONSET_REPORT_MAX_DELAY fixed at 28 days.
#     The four parameters above were chosen by grid search to minimise squared
#     error against those three anchors, weighting F(7) fourfold:
#         F(7) = 0.534   target 0.533
#         F(15) = 0.901  target 0.90   (F(14) 0.881, F(17) 0.929)
#         F(22) = 0.963  target 0.96   (F(21) 0.958, F(25) 0.971)
#     against last run's F(7) 0.505, F(14) 0.830, F(21) 0.941 - i.e. THE WHOLE
#     PROFILE WAS TOO SLOW IN THE BODY, not just at F(7), and the error grew
#     with delay. The mean falls 8.2 -> 7.3 days and the coefficient of
#     variation 0.74 -> 0.62.
#   DEATHS are set 2.2 days slower than cases with a heavier tail, on a DIRECTLY
#   OBSERVED mechanism rather than a fit: the EDS burial tables carry explicit
#   "reports de la veille" queues and NORD-KIVU DEFERRED 48 BURIALS TO THE NEXT
#   DAY on 10 October - the largest single-day burial queue in this series - on
#   top of 8 Ituri deferrals carried into 8 Oct with 10 still open at the end of
#   it. There is no corresponding queue anywhere in the case channel. The death
#   profile is therefore NOT sped up at all this week even though the case
#   profile is. NO PUBLISHED DEATH-SPECIFIC DELAY DISTRIBUTION EXISTS ANYWHERE.
#   mean_log_sd IS narrowed, 0.15 -> 0.12, because the anchor is published
#   again. It spans a mean case delay of 6.0-8.9 days at 90 %, i.e. an F(7) of
#   about 0.43-0.64 - still roughly FOUR TIMES WIDER than the model's own 90 %
#   CrI on that quantity (0.500-0.567), which is deliberate: a posterior
#   credible interval conditional on one model's structure understates the
#   uncertainty a forecaster faces.
N_SCENARIOS = 60000


def main():
    p = dict(
        anchor_week_cases=WK41_CASES, anchor_week_deaths=WK41_DEATHS,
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
             anchor_week={"cases": WK41_CASES, "deaths": WK41_DEATHS},
             dfa={h: d for h, d in zip((1, 2, 3, 4), DAYS_FROM_ANCHOR)},
             hdate={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)},
             hweek={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)})

    print("anchor %s: %d cases / %d deaths | week 41 new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"],
             WK41_CASES, WK41_DEATHS))
    print("  +1 central path %.1f  (MU_DRIFT %.5f = x%.4f)"
          % (PLUS1_CENTRAL, MU_DRIFT, math.exp(MU_DRIFT)))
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
    print("  SPREAD ANY_NEIGHBOUR imported %s"
          % ["%.3f" % v for v in sp["ANY_NEIGHBOUR"][0]])
    print("  SPREAD ANY_NEIGHBOUR local    %s"
          % ["%.3f" % v for v in sp["ANY_NEIGHBOUR"][1]])
    for metric in ("cases", "deaths"):
        tm = lr[metric]["trunc_median"]
        print("  LATE %-6s trunc medians %s"
              % (metric, ["%.3f" % tm[k] for k in range(5)]))


if __name__ == "__main__":
    main()
