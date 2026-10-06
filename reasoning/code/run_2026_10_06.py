#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run, forecast_date 2026-10-06.

Eleventh weekly run. EVERY judgment call is a NAMED PARAMETER in this file with
the evidence it rests on in the comment above it; nothing is typed into a CSV.

    python3 reasoning/code/run_2026_10_06.py        # build the five CSVs
    python3 reasoning/code/validate_2026_10_06.py   # re-check every constraint

Narrative, sources, reconciliations: reasoning/2026-10-06_all-forecast-full.md

FORMAT. Like the 2026-09-29 run, this emits the task specification's NINETEEN
quantile columns (lo90..lo10, median, hi10..hi90). Runs 2026-07-28 .. 2026-09-22
emit five and are left untouched, so `scripts/validate_forecasts.py` still passes
on them; this run is generated and validated by the two scripts here instead.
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
# Epi week 40 = Mon 28 Sep - Sun 4 Oct 2026.
FORECAST_DATE = "2026-10-06"
ANCHOR_DATE = "2026-10-04"          # end of epi week 40
CURRENT_WEEK_ENDING = "2026-10-04"  # the late-reporting cohort week
HORIZON_DATES = ["2026-10-11", "2026-10-18", "2026-10-25", "2026-11-01"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set. Uganda is IN (its
# own outbreak closed 27 Aug 2026, WHO DON616) and Kenya is OUT (no DRC land
# border). Tanzania's frontier with DRC runs across Lake Tanganyika with no land
# crossing, but it is a neighbour on the spec's definition and is kept.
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
# Cumulative confirmed at each day, INSP SitReps N-0136..N-0141, insp.cd. Both
# the research pass and the main session extracted these independently from the
# PDFs with `pdftotext -layout` and agree digit for digit:
#   Sun 27 Sep  N-0136  8,116 / 3,924   24h +49 / +23 (18 comm + 5 CTE)  48.3%
#   Mon 28 Sep  N-0137  8,171 / 3,954   24h +55 / +30 (17 + 13)          48.4%
#   Tue 29 Sep  N-0138  8,224 / 3,982   24h +53 / +28 (22 + 6)           48.4%
#   Wed 30 Sep  N-0139  8,300 / 4,018   24h +76 / +36 (28 + 8)           48.4%
#   Thu 01 Oct  N-0140  8,376 / 4,042   24h +76 / +24 (19 + 5)           48.3%
#   Fri 02 Oct  N-0141  8,442 / 4,080   24h +66 / +38 (22 + 16)          48.3%
#   Sat 03 Oct  N-0142  ---- NOT PUBLISHED as of 2026-10-06 ---- IMPUTED
#   Sun 04 Oct  N-0143  ---- NOT PUBLISHED as of 2026-10-06 ---- IMPUTED
# ZERO silent retrospective additions on any of these days, nationally and in
# all seven provinces: every daily delta equals that SitRep's own stated 24-hour
# count for both metrics. Over the continuous 23 Aug - 2 Oct daily series
# reconstructed from SitReps N-0101..N-0141 the match holds on ALL 40
# consecutive transitions.
#
# *** WEEK 39 IS NOW FULLY OBSERVED AND IS CORRECTED. The last run imputed
#     Sunday 27 Sep at 46 cases / 29 deaths (week 380 / 198). N-0136 published
#     2026-09-29T11:58 - hours after that forecast - with 49 / 23, so the
#     observed week 39 is 383 / 192 and the observed anchor at 27 Sep is
#     8,116 / 3,924 (the run used 8,113 / 3,930).
OBSERVED_WK40_MON_FRI_CASES = 326      # 8,442 - 8,116
OBSERVED_WK40_MON_FRI_DEATHS = 156     # 4,080 - 3,924
CUM_AT_FRI_02_OCT = {"cases": 8442, "deaths": 4080}

# --- the weekend imputation (TWO days this week, not one) ------------------
# WEEKEND_RATIO_* = week total / (Mon-Fri total), the measured day-of-week
# profile, computed on the five fully-observed weeks in the reconstructed daily
# series (weeks 35-39; week 34 predates the oldest SitRep still on insp.cd):
#     week  Mon-Fri cases  week  ratio   Mon-Fri deaths  week  ratio
#     wk35      361         516  1.4294       182         270  1.4835
#     wk36      422         586  1.3886       184         276  1.5000
#     wk37      427         572  1.3396       211         284  1.3460
#     wk38      356         475  1.3343       166         222  1.3373
#     wk39      256         383  1.4961       120         192  1.6000
#     5-week mean        1.39759 (sd 0.0674)            1.45337 (sd 0.1113)
# The plain five-week mean is used, with no shade in either direction: the last
# run's Sunday imputation came in at 46 against an observed 49 for cases (-6%)
# and 29 against an observed 23 for deaths (+26%), i.e. errors of opposite sign,
# which is no evidence of a systematic bias in either metric.
WEEKEND_RATIO_CASES = 1.39759
WEEKEND_RATIO_DEATHS = 1.45337

WK40_CASES = int(round(OBSERVED_WK40_MON_FRI_CASES * WEEKEND_RATIO_CASES))    # 456
WK40_DEATHS = int(round(OBSERVED_WK40_MON_FRI_DEATHS * WEEKEND_RATIO_DEATHS))  # 227
ANCHOR = {"cases": CUM_AT_FRI_02_OCT["cases"] + (WK40_CASES
                                                 - OBSERVED_WK40_MON_FRI_CASES),
          "deaths": CUM_AT_FRI_02_OCT["deaths"] + (WK40_DEATHS
                                                   - OBSERVED_WK40_MON_FRI_DEATHS)}
#  -> anchor 8,572 confirmed cases / 4,151 confirmed deaths at Sun 4 Oct,
#     implied CFR 48.43%, in line with the 48.3-48.4% INSP printed every day of
#     the week. DRC reports ZERO probable cases and ZERO probable deaths
#     nationally (the word "probable" does not occur in SitReps 135-141), so
#     confirmed = total on the published basis.
#
#  *** THE IMPUTATION IS LARGER THIS WEEK AND IS FLAGGED AS SUCH. Two of seven
#      days are imputed (29% of the week) against one of seven last week, and
#      the two imputed days are the two highest-variance days of the week. A
#      +-1 sd move in WEEKEND_RATIO_CASES moves the week by +-22 cases
#      (434-478); a +-1 sd move in WEEKEND_RATIO_DEATHS moves it by +-17
#      (210-244). EVERY SUBSTANTIVE CONCLUSION BELOW IS THEREFORE STATED ON THE
#      IMPUTATION-FREE MONDAY-FRIDAY LIKE-FOR-LIKE COMPARISON, which is
#      256 -> 326 = x1.273 on cases and 120 -> 156 = x1.300 on deaths.

# De-contaminated weekly-new confirmed, Monday-Sunday. wk33/wk34 are carried
# forward from earlier runs (SitReps N-0094..N-0100 are no longer served by
# insp.cd and could not be re-verified); wk35-wk39 are recomputed from the
# primary daily series this run and reproduce the published values exactly,
# EXCEPT wk39 which is corrected from the imputed 380/198 to the observed
# 383/192.
WEEKLY_HISTORY = [
    (33, "2026-08-16", 640, 364),   # carried forward, not re-verified
    (34, "2026-08-23", 563, 302),   # carried forward, not re-verified
    (35, "2026-08-30", 516, 270),   # re-verified from N-0101..N-0108
    (36, "2026-09-06", 586, 276),   # re-verified
    (37, "2026-09-13", 572, 284),   # re-verified
    (38, "2026-09-20", 475, 222),   # re-verified
    (39, "2026-09-27", 383, 192),   # CORRECTED: was 380/198 with imputed Sunday
    (40, "2026-10-04", WK40_CASES, WK40_DEATHS),
]

# ===========================================================================
# 2. NUMBERS - the joint simulation
# ===========================================================================
# *** THE DECLINE CALL OF THE LAST TWO RUNS IS OVER. WEEK 40 REBOUNDED.
#   weekly-new cases  640, 563, 516, 586, 572, 475, 383, 456
#   log steps              -0.128 -0.087 +0.127 -0.024 -0.186 -0.215 +0.175
#   weekly-new deaths 364, 302, 270, 276, 284, 222, 192, 227
#   log steps              -0.187 -0.112 +0.022 +0.029 -0.246 -0.145 +0.168
# Week 40 is +17.5% on cases and +16.8% on deaths against week 39. The
# IMPUTATION-FREE Monday-Friday like-for-like comparison is 256 -> 326 = x1.273
# (cases) and 120 -> 156 = x1.300 (deaths), so the rebound is not an artefact of
# the two imputed weekend days; it is larger in the observed part of the week
# than in the week as a whole.
#
# AND THE REBOUND IS REAL RATHER THAN A TESTING ARTEFACT - the same test that
# carried the last two runs' decline call, run again and now pointing the other
# way. Test positivity ROSE in both major provinces while sample volume FELL:
#     province    wk39 positivity (vol/day)   wk40 Mon-Fri positivity (vol/day)
#     Ituri         15.4%  (~225)              18.0%  (1,046/5 = 209, -7%)
#     Nord-Kivu      9.8%  (~167)              15.4%  (  752/5 = 150, -10%)
#     National      13.3%  (~418 Mon-Sat)      16.7%  (1,957/5 = 391, -6%)
# A rise in reported counts driven by MORE testing would show FALLING
# positivity. Positivity rising on falling volume means the reported rise
# UNDERSTATES the rise in true incidence, if anything.
#
# THE FOUR CORROBORATING SIGNALS, all from the primary SitReps:
#   * A NEW HEALTH ZONE, the first in sixteen days: Alimbongo (Nord-Kivu),
#     2 Oct, N-0141, "4 cas confirmes dont 2 deces". 63/167 -> 64/167 zones;
#     Nord-Kivu goes 16/34 -> 17/34 (50.0 %) of its own zones.
#   * NORD-KIVU IS THE ENGINE. Mon-Fri provincial increments 81 -> 116
#     (x1.432) against Ituri's 151 -> 188 (x1.245). On 2 Oct Nord-Kivu reported
#     MORE new cases than Ituri for the first time in this series (33 vs 28);
#     Ituri's share of new cases fell to 42.4 %. Beni cumulative went
#     343 (28 Sep) -> 376 (2 Oct), i.e. ~8/day on the Kasindi-Mpondwe corridor.
#   * THE POST-MORTEM-ONLY DETECTION SHARE ROSE 30.5 % -> 33.1 % (108 of 326
#     week-40 Mon-Fri confirmations were corpse swabs), and the community share
#     of confirmed deaths rose 62.1 % -> 69.2 % (108 of 156).
#   * SURVEILLANCE IS DEGRADING IN THE PROVINCE THAT IS GROWING. National
#     contact follow-up fell to 73.1 % on 2 Oct, a series low, driven by
#     NORD-KIVU AT 60.2 % (8,793/14,595), down from 78.5 % the day before.
#     Alert verification collapsed to 57.9 % on 30 Sep (1,556 of 2,688).
#     In Ituri on 2 Oct ring opening was 53.8 % "en raison du manque d'equipes
#     a Komanda, Mangala et Mandima et de la GREVE DES EQUIPES A BUNIA";
#     10 bodies went unswabbed at Mandima "faute d'intrants et d'equipes";
#     resistance persists at Bambu, Rwampara, Mangala and Fataki.
#
# WHAT ARGUES AGAINST EXTRAPOLATING THE REBOUND, and it is the stronger
# statistical argument:
#   * THIS SERIES OSCILLATES; IT DOES NOT TREND MONOTONICALLY. Residuals around
#     the six-week log-linear fit are -0.103, +0.084, +0.119, -0.007, -0.163,
#     +0.071 with a LAG-1 AUTOCORRELATION OF -0.155 (cases) and -0.183
#     (deaths). A big step is more often followed by a step back than by
#     another step the same way. Week 39 (383) was a downward outlier 0.163
#     below trend; week 40 (456) is 0.071 above it.
#   * THE THREE-WEEK AGGREGATE IS STILL FALLING: wk38+39+40 = 1,314 against
#     wk35+36+37 = 1,674, i.e. -21.5 %.
#   * ITURI, 75.5 % OF THE CUMULATIVE EPIDEMIC, IS ON A PLATEAU, NOT A REBOUND:
#     weekly 294, 288, 235, ~263. Only Nord-Kivu has a genuine V (242, 144,
#     116, ~162).
#   * The log-linear trend slopes are -0.0894/wk over four weeks, -0.0594 over
#     six and -0.0544 over eight: a slow decline of roughly 5 %/week with
#     +-20 % weekly noise is the best one-line description of this series.
#
# CENTRAL PATH. The three candidate +1 values are continuation of the last step
# (456 x 1.175 = 543), no change (456) and reversion to the six-/eight-week
# log-linear trend (400 / 405). The adopted +1 starts from a log-weighted blend
#     0.40 x ln(456) + 0.40 x ln(402) + 0.20 x ln(543) = ln(449),  i.e. x0.985,
# and is then shaded down twice:
#   -> x0.975 for the three-week aggregate still falling (-21.5 %) and for
#      Ituri's plateau being flat rather than rising;
#   -> x0.970 for the PUBLISHED MODEL, which this run now agrees with rather
#      than diverging from. epiforecasts build results-2817 made a forecast on
#      27 September of 449 new confirmed cases (90 % PI 311-616) for the week
#      ending 4 October; the realised value is ~456, i.e. ESSENTIALLY EXACTLY
#      ON ITS MEDIAN, while the last run of this series forecast 333. Rescaling
#      the rest of that model's published path by 456/449 gives 431, 425 and
#      415 for the weeks ending 11, 18 and 25 October (quantiles recomputed in
#      this session from the release's own forecast.csv, 400 draws per
#      stream). The adopted central path
#      (442, 426, 409, 391) sits within 3 % of it at every horizon. THAT
#      AGREEMENT IS NEW: the 2026-09-29 run deliberately called a decline
#      materially faster than the published model and was wrong; this run does
#      not repeat that.
# *** THE WEIGHTS ARE DELIBERATELY NOT 70/30 IN EITHER DIRECTION. The last two
#     runs each put 70 % on one side and each was wrong: 2026-09-22 blended
#     70/30 toward the no-change null and forecast 455 against a realised 383;
#     2026-09-29 reversed to 70/30 toward continuation and forecast 333 against
#     a realised ~456 - a ratio of 1.37 that fell OUTSIDE ITS OWN 90 % BAND on
#     both metrics. Two consecutive out-of-band misses in OPPOSITE directions
#     are the signature of a forecaster extrapolating the latest step in a
#     mean-reverting series. This run stops doing that.
MU_DRIFT = -0.030459      # ln(0.970): the +1 weekly log growth of the central path
G_LONG = -0.055           # long-run attractor. It is ALSO, and not by accident,
                          # the measured eight-week log-linear slope
                          # (-0.0544/wk): the best estimate of where this
                          # epidemic's reported series is heading once the
                          # week-to-week oscillation averages out.
PHI = 0.75                # geometric reversion of the drift toward G_LONG
#   resulting central weekly log steps: -0.0305, -0.0366, -0.0412, -0.0446
#   resulting central weekly factors:     0.970,  0.964,  0.960,  0.956
#   resulting central weekly-new cases:   442,    426,    409,    391
#   four-week increment ~1,669  ->  cumulative ~10,241 at 1 Nov
#   (the emitted medians are 440, 425, 407, 390 and 10,243: Monte-Carlo
#    integer rounding of the negative-binomial reporting layer, not a
#    different central path)

# --- uncertainty ----------------------------------------------------------
# *** THE BANDS ARE WIDENED, AND THIS IS THE SECOND LARGEST CHANGE IN THIS RUN.
# Calibration evidence, now TEN resolved +1 pairs (realised / forecast, cases):
#   wk31 0.701 | wk32 1.082 | wk33 1.208 | wk34 0.772 | wk35 0.846 | wk36 1.177
#   wk37 0.963 | wk38 0.796 | wk39 0.835 | wk40 1.369
#   geometric mean 0.953, LOG-SD 0.224.
# The last run targeted a +1 log-sd of 0.185 and its 90 % band (244-450) did not
# contain the realised 456; the deaths band (125-224) did not contain 227
# either. A +1 log-sd of 0.185 is simply too narrow for this series.
# This run targets ~0.21 - close to, and deliberately just below, the 0.224
# empirical forecast error, because two of the ten errors (0.701 and 1.369) are
# directional-extrapolation errors that this run's blend is explicitly built to
# avoid repeating. It does NOT go down to the series' own one-step variation
# around trend (0.126), which measures a realised path rather than forecast
# error.
TAU_DRIFT = 0.150         # persistent, path-level regime uncertainty per week.
                          # RAISED FROM 0.105. It carries "we do not know the
                          # direction", and after two out-of-band misses in
                          # opposite directions that statement is literal: at
                          # 0.150 against a drift of -0.0253, 43 % of paths
                          # carry a non-declining drift. That is not a bug -
                          # it is the honest posterior on a series whose last
                          # three steps are -0.186, -0.215, +0.175.
SIGMA_LEVEL = 0.100       # transitory week-to-week latent shocks (clusters,
                          # burial-team outages, strikes, security incidents)
NB_SIZE_CASES = 110       # reporting/counting overdispersion. At a mean of ~445
                          # this gives cv = sqrt(1/445 + 1/110) = 0.1065.
#   implied +1 log-sd = sqrt(0.1065^2 + 0.100^2 + 0.150^2) = 0.209
#   implied +4 log-sd = 0.442   (drift weight 1+0.75+0.5625+0.4219 = 2.734)
#   The emitted +1 90 % band is 310-619 around 440 and the +4 band is 179-839
#   around 390: the log width roughly DOUBLES over four weeks, and the +4 upper
#   bound RISES (619 -> 713 -> 787 -> 839) while the median falls, because the
#   upper tail is the world in which the regime read is simply wrong.
#   INTERVAL WIDTH GROWS WITH HORIZON because the three sources compound at
#   different rates: the one-week reporting noise is CONSTANT at every horizon,
#   the transitory shocks add in VARIANCE (sqrt(k)), and the persistent drift
#   error adds in LEVEL (~k) and so dominates from +2 onward.

# --- deaths ---------------------------------------------------------------
# Deaths are NOT modelled independently: they are tied to the case path through
# the REPORTED death-to-case ratio, which keeps the reported CFR inside its
# historical band by construction and keeps the different ascertainment of the
# two streams (deliverable 4) consistent with the counts (deliverable 1).
# RATIO_0 is calibrated on the same lagged base the model uses:
#     week  base = 0.45*C_{t-1} + 0.55*C_t   deaths   ratio
#     wk37            578.3                    284    0.4911
#     wk38            518.7                    222    0.4280
#     wk39            424.4                    192    0.4524
#     wk40            423.1                    227    0.5365   (imputed weekend)
#   four-week mean 0.4770, adopted as-is. Last run adopted 0.475 with a shade
#   UP for a declining epidemic; with the epidemic now near-flat the lag effect
#   roughly cancels, so no shade is applied.
RATIO_0 = 0.477
LAG_W = 0.45              # weight on the PREVIOUS week's cases. Onset-to-death
                          # runs ~8-12 days for BDBV against ~7 days
                          # onset-to-confirmation, so roughly half of a week's
                          # reported deaths belong to the previous week's cases.
RATIO_SD = 0.070          # path-level uncertainty in the reported ratio
RATIO_MIN, RATIO_MAX = 0.33, 0.68   # hard band; the observed weekly ratio has
                          # ranged 0.428-0.537 over the last four weeks and
                          # 0.43-0.58 since week 28. Binds on <1% of paths.
RATIO_WEEK_SD = 0.080     # week-to-week wobble. RAISED FROM 0.070: the measured
                          # log-sd of the last four weekly ratios is 0.0985, and
                          # 0.070 (path) + 0.080 (week) reproduces it.
NB_SIZE_DEATHS = 120      # at a mean of ~215, cv = sqrt(1/215 + 1/120) = 0.114

N_PATHS = 200000
SEED = 20261006

# ===========================================================================
# 3. TURNING POINTS - read off the same paths
# ===========================================================================
# G_NOW is the CURRENT regime's weekly log growth rate, measured from the
# reported series. *** THE ESTIMATOR IS CHANGED THIS RUN, AND IT HAD TO BE.
# The last run used the mean of the last TWO log steps. On this week's data
# that is mean(-0.2153, +0.1745) = -0.020, which describes nothing: the two
# steps are of opposite sign and nearly equal size. In an oscillating series the
# current regime is the TREND THROUGH the oscillation, so two estimators that
# average over it are used and averaged:
#     estimator                        cases      deaths
#     six-week log-linear slope       -0.05942   -0.06292
#     three-step mean wk37->wk40      -0.07555   -0.07467
#     adopted (mean of the two)       -0.0675    -0.0688
# Both metrics land in the same place, which is itself reassuring: the two
# streams are telling the same story at about -6.8 %/week.
G_NOW = {"cases": -0.0675, "deaths": -0.0688}

# TREND_BAND: how far the realised average weekly log rate may sit from G_NOW
# and still be the SAME regime. *** CUT FROM 0.10 TO 0.055, and the reason is
# principled rather than cosmetic. It is set to about two standard errors of the
# measured slope itself: the six-week fit has a residual sd of 0.126 and
# sum (t - tbar)^2 = 17.5, so se(slope) = 0.126/sqrt(17.5) = 0.0301 and
# 2 se = 0.060. Keeping 0.10 would have been actively misleading this week: with
# a shallow G_NOW of -0.0675, a +-0.10 band swallows the entire plateau region
# and most of the reacceleration-adjacent region, so `plateau` would print 0.00
# at every horizon and `continued_trend` would absorb outcomes from a 22 %
# weekly fall to a 3 % weekly rise. The last run could afford 0.10 because its
# G_NOW was -0.2045, i.e. far from zero.
TREND_BAND = 0.055
# SIGMA_OBS widens that band at SHORT horizons, because one noisy reported week
# is not a regime change: band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2/h). Set to
# the model's own reporting-noise scale.
SIGMA_OBS = 0.11
# PLATEAU_BAND: net log change within +-0.10 (i.e. +-10%) of today counts as
# "net near-zero change" - the stall case AND the spec's up-then-down case.
PLATEAU_BAND = 0.10
#   Concretely at +1 these thresholds partition next week's reported cases as:
#     below 377 -> peak_decline | 377-482 -> continued_trend
#     482-504   -> plateau      | above 504 -> reacceleration
#   (the 413-482 overlap with the plateau band goes to continued_trend on
#    precedence, which is correct: a slow decline IS the current regime).

# ===========================================================================
# 4. SPREAD - per-neighbour importation and local-transmission probability
# ===========================================================================
# THE BASE RATE STILL DOMINATES, AND IT IS UNCHANGED IN KIND. In 20 weeks of
# this outbreak exactly ONE neighbour importation has occurred (Uganda,
# May-June 2026: 20 confirmed - 15 imported, 5 locally acquired - 2 deaths,
# Kampala and Wakiso, last case 21 Jun, outbreak closed 27 Aug per WHO AFRO).
# In the 15 weeks since that last case, through the outbreak's largest weeks,
# there have been ZERO confirmed or probable BDBV cases in ANY of the nine
# neighbours. That is a documented negative rather than an absence of looking:
#   * South Sudan: 13 alerts raised, verified and discarded in 21-27 Sep alone,
#     on 198,761 screenings incl. 26 secondary screenings (IOM Sitrep 20).
#   * Uganda: 52,970 traveller screenings in the same week with NO ALERT at all.
#   * Burundi: 1 alert raised and laboratory-negative in 21-27 Sep; 2 in
#     14-20 Sep, both negative.
#   * Rwanda: 58 alerts and 58 referrals over July-August, mean time to action
#     improved 1.6 -> 1.3 days; 2 alerts in week 38 whose outcome is unpublished.
#   * CAR, RoC, Tanzania, Zambia, Angola: no published alert stream at all.
# The only new BDBV case outside DRC anywhere in the window is a MEDEVAC, not a
# neighbour importation: a DRC-based healthcare worker who tested positive on
# 29 Sep and was evacuated to Leiden University Medical Center on 1 Oct 2026
# (ECDC live page, updated 5 Oct 2026 16:30). It joins Germany (x2), France and
# the UK on the medevac list. Medevacs do not enter this deliverable - the
# Netherlands is not a DRC neighbour - but they are evidence that the
# detection-and-export pathway is working, not that border spread is.
#
# WHAT CHANGED THIS WEEK, AND WHY THE LEVEL IS RAISED RATHER THAN CUT AGAIN:
#   1. THE NATIONAL DECLINE THAT JUSTIFIED LAST RUN'S ~33% CUT DID NOT HAPPEN.
#      The driver series the hazards are scaled by is now near-flat, not falling
#      12 %/week, so the mechanical week-by-week decay is much weaker.
#   2. THE GROWTH IS NOW IN THE BORDER PROVINCE. Nord-Kivu - which fronts
#      UGANDA (Kasindi-Mpondwe) and RWANDA (Goma-Gisenyi) - is the engine:
#      Mon-Fri 81 -> 116, Beni cumulative 343 -> 376 in five days, and the
#      outbreak's FIRST NEW HEALTH ZONE IN SIXTEEN DAYS is Alimbongo
#      (Nord-Kivu, 2 Oct, 4 cases / 2 deaths), taking Nord-Kivu to 17 of its 34
#      zones. Last run's elasticity was damped to 0.70 precisely because the
#      border-adjacent geography was moving OPPOSITE to the national total;
#      this week it is moving WITH it and faster.
#   3. SECURITY HAS COLLAPSED IN NORTHERN ITURI, WHICH FRONTS UGANDA ACROSS
#      LAKE ALBERT. UN News, 1 Oct 2026: organisations have suspended movements
#      "limitant notamment les activites liees a la reponse a la maladie a
#      virus Ebola dans les zones de sante de Fataki, Drodro et Lita"; the
#      Ebola transit centre at the Kigonze displacement camp "a ete ravage dans
#      la soiree du 30 septembre"; laboratory samples cannot be moved from
#      Fataki to Bunia; >5,000 people displaced from Djugu, >3,000 of them from
#      the Rhoe site since 27 Sep. Displacement moves people toward the lake and
#      the Uganda-facing strip, and it degrades the surveillance that would
#      detect an exported case before it crosses.
#   4. DUNGU (Haut-Uele), contiguous with SOUTH SUDAN, remains affected
#      (WHO DON618, 25 Sep) with Haut-Uele sustaining ~24 confirmed cases/week.
# OFFSETTING, and it is why the rise is modest rather than large: fifteen weeks
# of zero importations at HIGHER national incidence than today's, a visibly
# working alert cascade in South Sudan, Rwanda and Burundi, and 235 supported
# points of entry with 38.5 million cumulative screenings region-wide.
#
# HOW THE DRC TRAJECTORY ENTERS EACH NEIGHBOUR'S NUMBER. The importation hazard
# for neighbour i in week k is  H_i * (C_k / C_0) ** EXPOSURE_ELASTICITY,
# evaluated on the SAME simulated case paths as Numbers and Turning points. So
# the near-flat central path in section 2 barely decays the hazards, and the
# `reacceleration` paths of section 3 are exactly the paths on which every
# neighbour's hazard is highest. That shared driver is also the stated
# DEPENDENCE ASSUMPTION behind ANY_NEIGHBOUR, which is computed as the fraction
# of paths with >=1 neighbour event - NOT as an independence product. The
# dependence is positive, so ANY sits slightly BELOW the independence product
# and well inside max_i p_i <= ANY <= min(1, sum_i p_i).
EXPOSURE_ELASTICITY = 0.90
#   RAISED FROM 0.70. The damping existed because the hot geography was moving
#   away from the borders; it is now moving toward them (Beni, Alimbongo,
#   Djugu). It is still under 1.0 rather than over it, because a >1 elasticity
#   would double-count: the extra border-adjacent risk is put in the LEVELS
#   below, where the evidence for it is per-neighbour, not in the elasticity,
#   where it would apply to all nine equally.
LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay, which is why
#   local_transmission lags imported_case sharply at +1 and closes at +4.

# Weekly importation hazards at the anchor's incidence. Ordering and spacing are
# evidence-led; the level is set so ANY_NEIGHBOUR reaches ~0.27 for an imported
# case at +4, UP from the 0.223 the 2026-09-29 run published, for the four
# reasons above.
#
# TWO PUBLISHED QUANTITATIVE MODELS ARE AVAILABLE AND THEY DISAGREE, and both
# are used rather than either being adopted:
#   (a) Lancet Infect Dis recalibrated stochastic SEIRD (published ~25 Jun 2026,
#       calibrated to 8 June data, 12-week horizon): Uganda 94.2 %, South Sudan
#       69.3 %, Rwanda 8.6 %, Burundi 2.0 %. Only four countries modelled, and
#       the figures reached this run only via the EurekAlert press release
#       (25 Jun 2026) because the paper itself is paywalled - FLAGGED AS
#       SECOND-HAND. Its calibration date is four months stale and its Uganda
#       number has already been superseded by events (Uganda's importations
#       happened, then stopped).
#   (b) medRxiv preprint, Fanelli/Parino/.../Colizza (Sorbonne, Africa CDC,
#       INRB), v2 posted 4 Sep 2026: high-resolution land + air mobility with
#       conflict-adjusted travel times. Its high-risk quartile ranks
#       South Sudan #1, Rwanda #2, Zambia #3, ..., CAR #10, and it EXCLUDES
#       Uganda ("being declared Ebola-free, is excluded from the flow
#       analysis") and places the Republic of the Congo alone at LOW risk
#       ("the currently affected areas are geographically distant from its
#       borders"). It explicitly contradicts (a): "discrepancies with recent
#       modeling estimates of cross-border spillover, which classified Rwanda
#       and Burundi as low- and very-low-risk countries."
# This run follows (b) on the RELATIVE ordering of Rwanda vs Burundi/CAR, (a) on
# Uganda being first (because (b) simply does not model it), and NEITHER on the
# absolute level, which is set by the fifteen-week observed zero.
SPREAD_HAZARD = {
    # 1. UGANDA - clearly first, and its case for first place changed shape
    #    this week. It is no longer carried mainly by Ituri: the Nord-Kivu
    #    cluster on the Kasindi-Mpondwe axis is the fastest-growing in the
    #    country (Beni 343 -> 376 in five days; Alimbongo new on 2 Oct), and
    #    northern Ituri's displacement crisis pushes people toward Lake Albert
    #    and the Uganda-facing strip. 151,587 movements monitored since June
    #    through 12 flow-monitoring points, seven of them on the DRC border
    #    (Bunagana, Busunga, Busanza, Cyanika, Goli, Mpondwe, Ntoroko, Vurra);
    #    657,223 DRC refugees in Uganda at 31 Mar 2026. THE DEMONSTRATED
    #    MECHANISM IS NOT BORDER-VILLAGE SPREAD: CDC EID 32(10) finds "15 of
    #    Uganda's 20 confirmed cases were directly imported from the DRC,
    #    principally among persons in search of specialized medical care" -
    #    i.e. medical referral to Kampala, which point-of-entry screening does
    #    not catch. MITIGANT, and it is strong: ZERO alerts on 52,970
    #    screenings in 21-27 Sep, and a 6-day detection / same-day notification
    #    record on its own index case.
    "Uganda":                   0.0245,
    # 2. SOUTH SUDAN - #1 on the continental model, 69.3 % at 12 weeks on the
    #    Lancet model, the WORST published readiness of the nine (65 % in July,
    #    with no update since; "particularly low human resources and IPC
    #    capacity, together with limited capacity at points of entry"), and the
    #    outbreak physically reached its border at Dungu in September. 13 alerts
    #    verified and discarded in one week shows genuine exposure AND a firing
    #    system. Offsetting: 198,761 screenings/week at 14 PoEs and 3 PoCs,
    #    mobility mapping completed in Yei, Morobo and Nimule.
    "South Sudan":              0.0175,
    # 3. RWANDA - RAISED FROM FIFTH TO THIRD (hazard 0.0075 -> 0.0105), and this
    #    is the largest re-ranking in this deliverable. Three reasons:
    #    (i) Nord-Kivu, the Rwanda-facing province, is the one accelerating;
    #    (ii) the continental model ranks Rwanda #2 and says in terms that the
    #         earlier model misclassified it;
    #    (iii) the Goma-Gisenyi/Rubavu crossing, closed 17/18 May, REOPENED on
    #         2 July - and the reopening was announced by the M23 rebels who
    #         hold Goma, so the DRC side of the highest-volume DRC-Rwanda
    #         crossing is not under Congolese state control, which complicates
    #         both screening and IHR notification.
    #    Mitigants: Goma health zone itself still has 1 case and has added none;
    #    Rwanda runs the densest community surveillance of any neighbour
    #    (19,084 CHWs trained, 58 alerts in two months, 1.3-day mean time to
    #    action). Two week-38 alerts have no published outcome.
    "Rwanda":                   0.0105,
    # 4. CENTRAL AFRICAN REPUBLIC - LOWERED FROM THIRD (0.0115 -> 0.0095).
    #    WHO RRA v4 names it with Uganda and South Sudan as "of particular
    #    concern", but the adjacent case load did not move at all this week:
    #    Bas-Uele stood at 10 cases and Sud-Ubangi at 2 on every day from 26 Sep
    #    to 2 Oct. The continental model ranks it 10th of 11. The hazard is cut
    #    on the static geography; the CONSEQUENCE term below is not.
    "Central African Republic":  0.0095,
    # 5. BURUNDI - the highest-traffic crossings (Gatumba; Rumonge port at
    #    100-250 people per market day) and 49,833 screenings/week at six
    #    priority PoEs, with a visibly working cascade (3 alerts in two weeks,
    #    all laboratory-negative). But the nearest transmission is Sud-Kivu's
    #    THREE cumulative cases, with nothing new since 29 May, so the pathway
    #    is transit via Goma/Bukavu rather than adjacency. Aggravator: M23 is
    #    pressing on Uvira, directly opposite Bujumbura.
    "Burundi":                  0.0080,
    # 6. REPUBLIC OF THE CONGO - LOWERED (0.0074 -> 0.0062). It is the ONLY
    #    neighbour the continental model puts outside the high-risk quartile
    #    ("ranked low because the currently affected areas are geographically
    #    distant from its borders"), while WHO AFRO rates it high on the
    #    Brazzaville-Kinshasa axis alone. Bulu (Sud-Ubangi) was static at 2
    #    cases on every day of the week. Its risk is conditional on Kinshasa
    #    being seeded - the same model moves RoC INTO the high-risk group under
    #    a Kinshasa amplification scenario - and Kinshasa has not been seeded.
    #    Kisangani (Tshopo, 48 cases, Congo River port) is the leading
    #    indicator; Tshopo did add 5 cases this week.
    "Republic of the Congo":    0.0062,
    # 7. TANZANIA - no land crossing to DRC at all (the frontier runs across
    #    Lake Tanganyika); the exposure is Kigoma ferry traffic from Sud-Kivu
    #    and Tanganyika. >75,000 travellers screened, EAC mobile labs on the
    #    western border, Kagera/Kigoma drills, and ZERO alerts all year.
    "Tanzania":                 0.0034,
    "Zambia":                   0.0024,
    # 9. ANGOLA - borders Kongo Central / Kwango / Lunda, none affected;
    #    exposure runs only through the Kinshasa axis. Genuinely remote from
    #    this epidemic.
    "Angola":                   0.0019,
}

# P(at least one CONFIRMED locally acquired case eventually follows | an
# importation). THIS ORDERING IS ALMOST THE REVERSE OF THE ONE ABOVE, and that
# inversion is the substantive point of this deliverable: the countries most
# likely to RECEIVE a case are not the ones least able to hold it. The level is
# anchored on the single observed precedent - Uganda's May-June importation DID
# seed local transmission (5 locally acquired of 20) - so no neighbour is put
# below ~1/3.
# *** AND ONE STRUCTURAL FACT APPLIES TO ALL NINE: THERE IS NO BUNDIBUGYO
#     VACCINE. Ervebo is rVSV-ZEBOV and WHO SAGE "recommends that Ervebo not be
#     used outside research settings in this outbreak because evidence of
#     cross-protection against Bundibugyo virus is very limited and
#     inconclusive." CAR's 41,400 Ervebo-vaccinated health workers
#     (Jan-Apr 2026, 84 % national coverage) are therefore NOT BDBV-protected,
#     and no neighbour has ring or readiness vaccination available. The world's
#     first BDBV-specific human dose was given on 24 Jul 2026 in an Oxford
#     Phase I trial.
LOCAL_GIVEN_IMPORT = {
    # worst readiness of the nine on every published sub-indicator - "low IPC,
    # laboratory and human resource capacity, together with gaps in RCCE and
    # points of entry" - and essentially no PoE alert throughput (860 travellers
    # screened cumulatively, against Burundi's ~50,000 per week). An importation
    # would land in Mbomou/Haut-Mbomou, not near a referral centre. Concurrent
    # cholera outbreak competing for the same responders.
    "Central African Republic":  0.65,
    # same structural weaknesses, 65 % readiness, "low healthcare system
    # capacity and intermediate-low emergency preparedness"; an importation
    # would land in remote Western Equatoria. Offset by a firing alert cascade
    # and completed mobility mapping in the exposed counties.
    "South Sudan":              0.60,
    # readiness for THIS outbreak is thinly documented; the exposed frontier is
    # the remote Likouala/Ubangi river corridor; concurrent cholera outbreak
    # with an 8.3 % CFR. High uncertainty, weighted upward.
    "Republic of the Congo":    0.55,
    # "gaps in laboratory capacity, human resources, RCCE and points of entry";
    # offset strongly by a visibly working border cascade (every alert reaching
    # a laboratory result) and a completed 30-PoE multisectoral assessment.
    "Burundi":                  0.52,
    # intermediate readiness; national contingency plan approved, Luanda airport
    # simulation exercise done, Pandemic Fund resources re-programmed, NICD
    # South Africa laboratory link.
    "Angola":                   0.45,
    # LOWERED FROM 0.47. The continental model rates Zambia among only three
    # high-risk countries combining "high healthcare system capacity with high
    # emergency preparedness and response"; a June simulation exercise at
    # Kenneth Kaunda International Airport and UTH found sound staff knowledge
    # (while exposing zoning, PPE and waste-handling gaps).
    "Zambia":                   0.40,
    # LOWERED FROM 0.45, same rating as Zambia, plus EAC mobile testing labs
    # already positioned on the western border and cross-border simulation with
    # Burundi at Kobero-Kabanga.
    "Tanzania":                 0.40,
    # strong central system, RBC-led coordination, 19,084 community health
    # workers trained on BVD surveillance, mean time to action 1.3 days, recent
    # Marburg experience, 10 border districts pre-engaged.
    "Rwanda":                   0.35,
    # LOWEST, and it demonstrated it this year: 20 confirmed, 5 locally
    # acquired, closed out in under two months with WHO sign-off; 38 points of
    # entry; 36 high-risk districts under enhanced surveillance.
    "Uganda":                   0.33,
}
# DRIVERS THAT COULD NOT BE ASSESSED, stated rather than glossed:
#   * NO PER-COUNTRY NUMERIC READINESS SCORE exists for any neighbour except
#     South Sudan (65 %, July 2026, not updated since). Everything else is the
#     medRxiv preprint's ORDINAL categories and WHO's Priority 1/2 tiering.
#     This remains the single largest gap in this deliverable.
#   * NO ISOLATION OR TREATMENT BED CAPACITY is published for any neighbour.
#   * CORRIDOR VOLUMES ARE MISSING FOR THE CROSSINGS THAT MATTER MOST:
#     no daily figure for Goma-Gisenyi/Rubavu, Bukavu-Cyangugu, Uvira-Gatumba
#     alone, Bunia-Mahagi-Aru, Lake Albert fishing traffic, Aru-Yei/Morobo,
#     Faradje-Kaya, Zongo-Bangui, Ubangi/Congo river traffic, or Lake
#     Tanganyika-Kigoma. Only country aggregates exist.
#   * RWANDA'S TWO WEEK-38 ALERTS have no published outcome, and Rwanda's
#     national full-scale simulation exercise "planned for October" is not
#     confirmed as executed.
#   * NO IOM MULTI-COUNTRY SITUATION REPORT No. 21 (28 Sep - 4 Oct) exists as of
#     this forecast date, so THE MOST RECENT WEEK IS UNOBSERVED IN THE ONLY
#     SOURCE THAT PUBLISHES PER-NEIGHBOUR ALERT COUNTS. Sitrep 20 (21-27 Sep) is
#     the newest. Every alert-stream figure above is therefore at least nine
#     days old at the anchor.
#   * THE LANCET ID SPILLOVER PROBABILITIES ARE SECOND-HAND (press release, not
#     paper) and calibrated to 8 June data.
#   * ProMED-mail could not be searched, so rumour-stage reporting in the
#     neighbours is weaker than it should be.
#   * Uganda's end-of-outbreak date is itself contested across sources
#     (MoH 28 Jul, ECDC 25 Aug, WHO AFRO 27 Aug); 27 Aug is used here.

# ===========================================================================
# 5. UNDERREPORTING - present-state nowcast at the anchor
# ===========================================================================
# ONE reporting-rate distribution per metric (median, lo90, hi90). The other two
# published quantities are EXACT monotone transforms of it, so their quantile
# columns flip. The distribution is a split logit-normal, which reproduces all
# three stated numbers to machine precision (see bdbv_model.py).
#
# --- CASES: 0.400 -> 0.390. A SMALL MOVE DOWN, AND IT IS FIELD-DRIVEN RATHER
#     THAN MODEL-DRIVEN. The published model moved the other way relative to
#     this series, so the move is made against it and the gap is disclosed.
#   THE WEEK'S FIELD EVIDENCE IS ONE-SIDED, AND IT IS HEAVY:
#     * POST-MORTEM-ONLY DETECTION ROSE 30.5 % -> 33.1 %. Of the 326 week-40
#       Mon-Fri confirmations, 108 were corpse swabs (Ituri 50/188, Nord-Kivu
#       55/116, Haut-Uele 3/15). A case first found on a cadaver was never
#       ascertained alive.
#     * THE COMMUNITY SHARE OF CONFIRMED DEATHS ROSE 62.1 % -> 69.2 %
#       (108 of 156). Save the Children (1 Oct 2026) puts it higher still over
#       a three-week window: "81.5% of Ebola deaths over the previous three
#       weeks occurred in communities rather than treatment centres"; MSF
#       (5 Oct) says "more than 60% of Ebola-related deaths continue to occur
#       in the community".
#     * CONTACT FOLLOW-UP FELL TO 73.1 % NATIONALLY, A SERIES LOW, AND TO
#       60.2 % IN NORD-KIVU (8,793/14,595) - the province that simultaneously
#       became the leading source of new cases. Alert verification collapsed to
#       57.9 % on 30 Sep (1,556 of 2,688).
#     * SECURITY DESTROYED CAPACITY AND BROKE THE SAMPLE CHAIN. UN News, 1 Oct
#       2026: the Ebola transit centre at the Kigonze displacement camp (~19,000
#       displaced) burned down on the evening of 30 September; response
#       activities are limited in the Fataki, Drodro and Lita health zones; and
#       laboratory samples cannot be moved from Fataki to Bunia. UN Humanitarian
#       Coordinator Julien Harneis: "when we lose a centre, that means we lose
#       capacity, we lose investment and we have to start again." A sample that
#       never reaches a laboratory is a PERMANENT loss to the confirmed series.
#     * CARE-SEEKING HAS COLLAPSED IN THE EPICENTRE. ACAPS thematic report,
#       28 Sep 2026: primary healthcare utilisation down 42 % across Bunia,
#       Mongbwalu, Nizi and Rwampara (Apr-Jun 2026) and 13 % province-wide in
#       Ituri; 9 of 12 health posts suspended in Heritage/Limani, Djugu. People
#       who do not present are not ascertained.
#     * TREATMENT CAPACITY IS BINDING WHERE THE GROWTH IS. MSF, 5 Oct 2026:
#       "As of 28 September, 34% of confirmed Ebola patients were still being
#       treated in non-specialized health facilities because of limited bed
#       capacity in dedicated treatment centres and delays in diagnosis."
#       epiforecasts independently puts Nord-Kivu isolation beds at 100 %
#       utilisation (273 against a demand of 286).
#     * THE RESPONSE IS UNEVENLY DISTRIBUTED. Health Cluster, 5 Oct 2026: 94
#       responding organisations, ~58 in Ituri and 57 in Nord-Kivu but only 6 in
#       Haut-Uele and 2 in Bas-Uele; in Ituri "seuls 47,8 % des etablissements
#       concernes avaient ete decontamines".
#   THE COUNTERWEIGHT, AND IT IS THE REASON THE MOVE IS 0.010 AND NOT 0.040:
#     * epiforecasts build results-2817 (released 1 Oct 2026, data cut 27 Sep =
#       SitRep 136; posterior read directly from the release's own
#       posterior_draws.csv, 200 draws) puts cumulative INFECTIONS at a median
#       of 17,535 (90 % CrI 12,091-25,165) against 8,116 confirmed at its
#       cut-off, i.e. AN IMPLIED CASE REPORTING RATE OF 0.463
#       (90 % 0.323-0.671). On the symptomatic denominator
#       (cumulative_onsets_T, median 16,962) it is 0.479 (90 % 0.335-0.690).
#       BOTH ARE ABOVE THE ADOPTED 0.390. The adopted value sits at roughly the
#       30th percentile of the model's own distribution, which is where this run
#       is willing to stand given the field evidence above, and the gap is
#       stated rather than smoothed.
#     * The model has, however, been moving TOWARD this series: the same
#       quantity read 0.508 at the 25 Sep build (results-2536) and is 0.463 now.
#   THE REST OF THE ESTIMATE SET, unchanged and straddling the adopted value:
#     * WHO IHR EMERGENCY COMMITTEE, second meeting report (meeting 18 Aug 2026,
#       published 28 Aug 2026): "the true number of infections potentially
#       THREE- TO FOUR-FOLD HIGHER" and "the true size of the epidemic is 3 to 4
#       times larger than what is reflected by surveillance data" -> 0.25-0.33.
#     * Africa CDC (Kyeng Mercy, press briefing 20 Aug, carried by CGTN 22 Aug):
#       "detecting just 30 to 40%" -> 0.30-0.40. PROVENANCE CAVEAT CARRIED
#       FORWARD FROM THE LAST RUN: this is a press-briefing quote in a single
#       outlet, NOT an Africa CDC numbered situation report. Weak corroboration
#       of the order of magnitude only.
#   WHAT KEEPS THE RATE FAR BELOW 1, structural and unchanged: DRC counts ZERO
#   probable cases nationally (the word does not appear in SitReps 135-141, and
#   probables were ~4.5 % of the 2018-20 DRC outbreak); MMWR 2026;75(35)
#   measures laboratory testing for only 72 % of validated alerts and 10.6
#   contacts per confirmed case against a >=20 target; the IHR EC finds only
#   ~20 % of cases identified through contact follow-up and ~40 % ever linked to
#   a transmission chain, and says "the geographic mapping of confirmed BVD
#   cases likely understates the real extent of the spread, as some affected
#   areas remain outside government control".
#   NO SEROSURVEY OR OTHER NON-SURVEILLANCE MEASUREMENT OF TRUE BURDEN EXISTS.
#   Every burden estimate in circulation is model-based, which is why the
#   intervals are wide.
#
# --- DEATHS: 0.650 -> 0.640. A smaller move, because the week's death-side
#     evidence genuinely splits by province.
#     DOWN: Ituri swabbed only 38 corpses against 69 EDS alerts on 2 Oct
#           (55 %), with ring opening at 53.8 % "en raison du manque d'equipes a
#           Komanda, Mangala et Mandima et de la GREVE DES EQUIPES A BUNIA",
#           10 bodies unswabbed at Mandima "faute d'intrants et d'equipes ou a
#           la suite de refus des familles", and persistent resistance at Bambu,
#           Rwampara, Mangala and Fataki; Fataki's samples cannot reach Bunia at
#           all. An unswabbed body is a PERMANENT loss, not a late report.
#     UP:   Nord-Kivu realised 51 of 51 EDS alerts with 51 bodies swabbed
#           (100 %) on 2 Oct - the best single-day burial figure in this series.
#     Ituri is 75.5 % of the cumulative epidemic, so the net is mildly negative.
REPORTING_RATE = {
    # metric: (median, lo90, hi90)
    "cases":  (0.390, 0.250, 0.590),
    "deaths": (0.640, 0.430, 0.875),
}
# IMPLIED TRUE BURDEN at the anchor: cases 8,572 / 0.390 = ~21,980;
# deaths 4,151 / 0.640 = ~6,486; IMPLIED TRUE CFR ~29.5 %.
# *** THE LARGEST DISCLOSED TENSION IN THIS RUN, AND IT IS THE SAME ONE AS LAST
#     WEEK. epiforecasts results-2817 puts the infection-denominator CFR at a
#     median of 0.486 (90 % CrI 0.371-0.608). Taken with its C_T, that model
#     implies cases and deaths are ascertained ALMOST EQUALLY (both ~0.46),
#     which is what a true CFR of ~0.49 against a reported 48.3 % requires. This
#     run keeps ~29.5 % and the reason is the MEASURED subgroup data rather than
#     a joint posterior:
#       * HEALTH WORKERS, the best-ascertained cohort in the outbreak: CFR
#         23.3 % (47 deaths of 202 cases, WHO AFRO SitRep 19, data to 20 Sep).
#       * IN-FACILITY outcomes, 14-20 Sep: ~32.8 % (86 deaths vs 176 additional
#         recoveries, derived from WHO AFRO SitRep 19).
#       * Emerging Infectious Diseases 2026;32(10), online 16 Sep 2026
#         (DOI 10.3201/eid3210.261175), re-estimates the 2007 Uganda BDBV
#         outbreak ADJUSTING FOR UNDER-ASCERTAINMENT at a CFR of 31 %
#         "declining to 25 %".
#       * WHO DON617/DON618 give 30 % (2007 Uganda) and 50 % (2012 DRC);
#         MMWR 75(37) gives 32 % (42/131) and 55 % (34/62).
#     WHERE ASCERTAINMENT IS GOOD, THE BDBV CFR IS 23-33 %. The disagreement is
#     real, it is not resolved here, and it remains the single number in this
#     run most likely to be wrong.
#     A NEW DATUM ON THE SAME AXIS, cutting slightly the other way: the same
#     model's `confirmed_cfr_corrected` - the delay-corrected CFR among
#     CONFIRMED cases - has a median of 0.462 (90 % 0.412-0.505), i.e. BELOW the
#     crude 48.3 %. And Save the Children (1 Oct) reports a CFR of 61 % in ages
#     0-4 against 48 % overall, with 961 child deaths and 623 among under-fives.
# The deaths/cases reporting-rate ratio is 1.641, essentially unchanged from
# last run's 1.625.

# ===========================================================================
# 6. LATE REPORTING - backfill of the week-40 onset/death-date cohort
# ===========================================================================
# This deliverable is PURE DELAY: the denominator is the cohort that WILL
# eventually be reported as confirmed. Never-reported cases belong to
# deliverable 5. (The 2026-09-29 run corrected this from every earlier run in
# the series, which had folded the permanent undercount in here; that correction
# stands.)
#
# THE TWO-BASIS TRAP, AND THIS WEEK IT IS NO LONGER A THEORETICAL POINT - IT IS
# DOCUMENTED IN THE PRIMARY RECORD:
#   (a) REPORT-DATE BASIS. Right-truncation of a COMPLETED week is ~ZERO: all 40
#       consecutive daily transitions from 23 AUGUST to 2 OCTOBER have a
#       cumulative delta exactly equal to that SitRep's own stated 24-hour
#       count, nationally and by province. That is a COUNTING CONVENTION, not an
#       absence of delay: a late case enters as a NEW case on its entry date and
#       never revises the week it belongs to.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for, and what is modelled below. ON THIS BASIS THE WEEKLY SERIES IS
#       DEMONSTRABLY REVISED. OCHA's week-40 situation overview (published
#       5 Oct 2026, built from INSP SitRep N-0141) prints epi week 38 as
#       414 cases / 189 deaths where the 20 September vintage of the same INSP
#       series gave 475 / 222 - a 13 % downward revision of a completed week -
#       while leaving the 20 September cumulative untouched. OCHA's own footnote
#       states the mechanism verbatim: "Les variations observees integrent des
#       harmonisations retrospectives. Les donnees ont egalement ete revisees,
#       entrainant une legere hausse des cumuls. Ces ecarts ne refletent donc pas
#       uniquement une augmentation recente de la transmission."
#       Africa CDC's EIWR of 20 Sep prints the same week as 388. THREE VINTAGES
#       OF ONE WEEK: 475, 414, 388.
#   *** THIS RUN FORECASTS THE REPORT-DATE SERIES (basis (a)) IN DELIVERABLE 1,
#       because that is the series the task specifies and scores - "the reported
#       cumulative count on horizon_date" - and it is the one that reconciles
#       digit-for-digit with ECDC, OCHA, IOM and every other secondary source on
#       every matching date. Basis (b) appears only here and in the
#       reconciliation.
#
# THE PROFILE. The published model's headline delay quantity - the share of a
# given onset date's eventual reports arriving within 7 days - was 0.525 at the
# results-2536 build (25 Sep cut) and ANCHORED THE LAST RUN. *** BUILD
# results-2817 (1 Oct, 27 Sep cut) NO LONGER PUBLISHES IT: its
# posterior_summary.csv carries only r, r0, doubling_time, T, R_T, CFR, C_T,
# p_drc, p_uganda, k, tau_test, lambda_bg and daily_travellers, and the
# summary page states only that the model "accounts for time-varying
# ascertainment and reporting delays" without quantifying them. THE ANCHOR IS
# THEREFORE STALE BY A WEEK AND THE BANDS ARE WIDENED TO SAY SO.
# The central profile is slowed from last run's F(7) = 0.528 to F(7) = 0.505 on
# four pieces of directly observed, dated evidence that delays got longer:
#   * Laboratory samples cannot be moved from FATAKI to Bunia at all (UN News,
#     1 Oct 2026) - a whole health zone's specimens queued behind a security
#     corridor.
#   * MSF, 5 Oct 2026: 34 % of confirmed patients still in non-specialised
#     facilities because of bed limits AND "delays in diagnosis".
#   * National sample throughput FELL ~6 % week on week (418/day Mon-Sat in
#     week 39 to 391/day Mon-Fri in week 40) while positivity ROSE 13.3 % ->
#     16.7 %: the laboratory pipeline is the binding constraint, not demand.
#   * Nord-Kivu isolation beds at 100 % utilisation (epiforecasts, 27 Sep cut),
#     which lengthens the interval from presentation to swab.
# WHAT COULD NOT BE ASSESSED, disclosed rather than smoothed over:
#   (i)   INSP's onset-basis epidemic curve shows only a ROLLING 21 DAYS with no
#         cumulative n, so the triangle's LEVEL cannot be measured from the
#         primary source at all.
#   (ii)  The model no longer publishes the 7-day share, so the shape at
#         k = 1..4 is this run's, informed by the repository's own data
#         documentation (empirically "around 55-60% by 7 days, 85% by ~10 days
#         and 90%+ by ~12 days ... 95% by ~2.5 weeks, 98-99% by ~3 weeks", with
#         the instruction to "quote the interval, not the point").
#   (iii) There is still NO published death-specific delay distribution
#         anywhere. The death profile is a mechanism-based offset from the case
#         profile: the EDS burial tables carry explicit "reports de la veille"
#         queues (Ituri carried 8 deferred EDS alerts on both 28 Sep and 2 Oct),
#         there is a BURIAL-TEAM STRIKE IN BUNIA, and there is no corresponding
#         queue in the case channel.
#   (iv)  The revision magnitudes in (b) are known for ONE week (38) from TWO
#         vintages; a full reporting triangle is not published by anyone.
DELAY = {
    "cases":  {"mean": 8.2, "mean_log_sd": 0.15, "cv": 0.74, "cv_log_sd": 0.12,
               "tail_w": 0.05, "tail_w_sd": 0.03, "tail_mean": 22.0},
    "deaths": {"mean": 10.2, "mean_log_sd": 0.17, "cv": 0.82, "cv_log_sd": 0.13,
               "tail_w": 0.08, "tail_w_sd": 0.04, "tail_mean": 27.0},
}
#   central profiles (cumulative share of the cohort reported after k weeks):
#     cases   0.230, 0.693, 0.896, 0.962, 0.983   (F(7)=0.505, F(10)=0.683,
#                                                  F(14)=0.830, F(21)=0.941)
#     deaths  0.202, 0.590, 0.805, 0.905, 0.950   (F(7)=0.424)
#   mean_log_sd 0.15 spans a mean case delay of 6.4-10.5 days at 90 %, i.e. an
#   F(7) of about 0.42-0.60 - WIDER than last run's 0.13, because the quantity
#   it was anchored to is no longer published.
N_SCENARIOS = 60000


def main():
    p = dict(
        anchor_week_cases=WK40_CASES, anchor_week_deaths=WK40_DEATHS,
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
             anchor_week={"cases": WK40_CASES, "deaths": WK40_DEATHS},
             dfa={h: d for h, d in zip((1, 2, 3, 4), DAYS_FROM_ANCHOR)},
             hdate={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)},
             hweek={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)})

    print("anchor %s: %d cases / %d deaths | week 40 new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"],
             WK40_CASES, WK40_DEATHS))
    sim = M.Simulation(p, N_PATHS, SEED)
    M.emit_numbers(sim, f, os.path.join(OUT, "numbers",
                                        "%s_full.csv" % FORECAST_DATE))
    _, tp = M.emit_turning_points(sim, f, os.path.join(
        OUT, "turning_points", "%s_full.csv" % FORECAST_DATE), p)
    M.emit_spread(sim, f, os.path.join(OUT, "spread",
                                       "%s_full.csv" % FORECAST_DATE),
                  p, SEED + 1)
    M.emit_underreporting(f, os.path.join(
        OUT, "underreporting", "%s_full.csv" % FORECAST_DATE), p)
    M.emit_late_reporting(f, os.path.join(
        OUT, "future_underreporting", "%s_full.csv" % FORECAST_DATE),
        p, SEED + 2, N_SCENARIOS)
    for metric in ("cases", "deaths"):
        for h in (1, 2, 3, 4):
            c = tp[(metric, h)]
            print("  TP %-6s +%d  cont %.2f  any %.2f  (plat %.2f peak %.2f "
                  "reacc %.2f)" % (metric, h, c["continued_trend"],
                                   c["any_substantial_change"], c["plateau"],
                                   c["peak_decline"], c["reacceleration"]))


if __name__ == "__main__":
    main()
