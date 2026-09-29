#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run, forecast_date 2026-09-29.

Tenth weekly run. EVERY judgment call is a NAMED PARAMETER in this file with the
evidence it rests on in the comment above it; nothing is typed into a CSV.

    python3 reasoning/code/run_2026_09_29.py        # build the five CSVs
    python3 reasoning/code/validate_2026_09_29.py   # re-check every constraint

Narrative, sources, reconciliations: reasoning/2026-09-29_all-forecast-full.md

NOTE ON FORMAT. This run emits the task specification's NINETEEN quantile
columns (lo90..lo10, median, hi10..hi90). Runs 2026-07-28 .. 2026-09-22 in this
repository emit five (median, lo50, hi50, lo90, hi90) and are left untouched, so
`scripts/validate_forecasts.py` still passes on them; this run is generated and
validated by the two scripts in this directory instead.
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
# Epi week 39 = Mon 21 Sep - Sun 27 Sep 2026.
FORECAST_DATE = "2026-09-29"
ANCHOR_DATE = "2026-09-27"          # end of epi week 39
CURRENT_WEEK_ENDING = "2026-09-27"  # the late-reporting cohort week
HORIZON_DATES = ["2026-10-04", "2026-10-11", "2026-10-18", "2026-10-25"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set. Uganda is IN the
# neighbour set (its own outbreak closed 27 Aug 2026, WHO DON616) and Kenya is
# OUT (no DRC land border). Tanzania has no land crossing to DRC - the frontier
# runs across Lake Tanganyika - but it is a neighbour on the spec's definition
# and is kept. Ordered by this run's assessed importation risk, highest first.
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
# 1. OBSERVED DATA  (all primary, from INSP daily SitReps - see methods file)
# ===========================================================================
# Cumulative confirmed at each day, INSP SitReps N-0129..N-0135, insp.cd:
#   Sun 20 Sep  N-0129  7,733 / 3,732   24h +61 / +33   CFR 48.3%
#   Mon 21 Sep  N-0130  7,773 / 3,759   24h +40 / +27   CFR 48.4%
#   Tue 22 Sep  N-0131  7,820 / 3,779   24h +47 / +20   CFR 48.3%
#   Wed 23 Sep  N-0132  7,890 / 3,799   24h +70 / +20   CFR 48.1%
#   Thu 24 Sep  N-0133  7,946 / 3,833   24h +56 / +34   CFR 48.2%
#   Fri 25 Sep  N-0134  7,989 / 3,852   24h +43 / +19   CFR 48.2%
#   Sat 26 Sep  N-0135  8,067 / 3,901   24h +78 / +49   CFR 48.4%
#   Sun 27 Sep  N-0136  ---- NOT PUBLISHED as of 2026-09-29 ---- IMPUTED
# ZERO silent retrospective additions on any of the seven days, nationally and
# in all seven provinces: every daily delta equals that SitRep's own stated
# 24-hour count for both metrics.
OBSERVED_WK39_MON_SAT_CASES = 334      # 8,067 - 7,733
OBSERVED_WK39_MON_SAT_DEATHS = 169     # 3,901 - 3,732
CUM_AT_SAT_26_SEP = {"cases": 8067, "deaths": 3901}

# --- the Sunday imputation ------------------------------------------------
# SUNDAY_RATIO_* = week total / (Mon-Sat total), the measured day-of-week
# profile. FIVE fully-observed weeks now, one more than last run (week 38's
# Sunday, N-0129, published 2026-09-22T22:18 and is now primary data):
#     week   Sun cases  Mon-Sat  ratio      Sun deaths  Mon-Sat  ratio
#     wk34       70       493    1.1420         38        264    1.1439
#     wk35       59       457    1.1291         39        231    1.1688
#     wk36       82       504    1.1627         51        225    1.2267
#     wk37       58       514    1.1128         35        249    1.1406
#     wk38       61       414    1.1473         33        189    1.1746
#     5-week mean        1.13878 (sd 0.0189)             1.17092 (sd 0.0346)
# THE 0.3% DOWNWARD SHADE APPLIED BY THE LAST RUN IS RETIRED. It was applied
# because the method had overshot twice; on week 38 it UNDERSHOT (imputed
# Sunday 55 against a true 61, week 469 against a true 475), so the evidence for
# a systematic high bias is gone. The plain five-week mean is used.
SUNDAY_RATIO_CASES = 1.13878
SUNDAY_RATIO_DEATHS = 1.17092

WK39_CASES = int(round(OBSERVED_WK39_MON_SAT_CASES * SUNDAY_RATIO_CASES))    # 380
WK39_DEATHS = int(round(OBSERVED_WK39_MON_SAT_DEATHS * SUNDAY_RATIO_DEATHS))  # 198
ANCHOR = {"cases": CUM_AT_SAT_26_SEP["cases"] + (WK39_CASES
                                                 - OBSERVED_WK39_MON_SAT_CASES),
          "deaths": CUM_AT_SAT_26_SEP["deaths"] + (WK39_DEATHS
                                                   - OBSERVED_WK39_MON_SAT_DEATHS)}
#  -> anchor 8,113 confirmed cases / 3,930 confirmed deaths at Sun 27 Sep,
#     implied CFR 48.44%, in line with the 48.1-48.4% INSP prints all week.
#  The imputation moves only ~12% of one week: the Mon-Sat like-for-like
#  comparison below carries every substantive conclusion and contains no
#  imputed day at either end.

# De-contaminated weekly-new confirmed, Monday-Sunday. wk38 is CORRECTED from
# the 469/220 the last run published (imputed Sunday) to the observed 475/222.
WEEKLY_HISTORY = [
    (33, "2026-08-16", 640, 364),
    (34, "2026-08-23", 563, 302),
    (35, "2026-08-30", 516, 270),
    (36, "2026-09-06", 586, 276),
    (37, "2026-09-13", 572, 284),
    (38, "2026-09-20", 475, 222),   # corrected: was 469/220 with imputed Sunday
    (39, "2026-09-27", WK39_CASES, WK39_DEATHS),
]

# ===========================================================================
# 2. NUMBERS - the joint simulation
# ===========================================================================
# THE CURRENT REGIME IS A TWO-WEEK, BROAD-BASED DECLINE.
#   weekly-new cases  640, 563, 516, 586, 572, 475, 380
#   log steps                     +0.127 -0.024 -0.186 -0.223
# Two consecutive ~20% weekly falls, and the Mon-Sat like-for-like comparison -
# immune to the Sunday imputation at either end - is 414 -> 334 = x0.807, almost
# exactly the x0.806 measured a week earlier.
#
# THE DECLINE HAS BROADENED FROM ONE PROVINCE TO TWO, WHICH IS THE KEY CHANGE.
# Last week Nord-Kivu fell x0.53 while Ituri, 62% of the epidemic, was FLAT
# (x1.016). This week both fall together (7-day, Sunday scaled):
#     province      wk37    wk38    wk39    wk39/wk38
#     Ituri          294     288     237      0.823
#     Nord-Kivu      242     144     112      0.778
#     Haut-Uele       28      30      23      0.767
#     Tshopo           6      11       5      0.45
#     Bas-Uele         1       2       3      1.5
# A decline carried by the largest province as well as the second is a different
# object from a decline carried by the second alone.
#
# AND IT IS NOT A TESTING ARTEFACT - the same test that carried last week's call,
# run again and passed again, now in BOTH major provinces:
#     province    wk38 positivity (vol/day)   wk39 positivity (vol/day)
#     Ituri         23.1%  (~183)               15.4%  (~225, +23%)
#     Nord-Kivu     13.0%  (~155)                9.8%  (~167,  +8%)
# Positivity falling while sample volume RISES cannot be produced by rationed
# testing; an artefact that suppresses counts raises positivity.
#
# WHAT ARGUES AGAINST EXTRAPOLATING x0.80, and it is concrete and recent:
#   * THE LAST OBSERVED DAY IS THE WEEK'S HIGHEST. 26 Sep printed 78 cases
#     nationally and 57 in Ituri - Ituri's largest day of the week - on a
#     Mandima ZS cluster that went 9 -> 25 cases (+178%) and supplied 74% of
#     Ituri's community deaths that day. Mandima is the same health zone whose
#     burial teams had been failing to swab bodies "faute d'intrants et
#     d'equipes" on 22-24 Sep.
#   * SURVEILLANCE QUALITY IS DEGRADING AT THE END OF THE WEEK. Contact
#     follow-up fell monotonically 83.4% (23 Sep) -> 74.7% (26 Sep), a series
#     low and far below the 85% threshold; alert verification fell to 89.1%,
#     also a series low; Ituri stopped publishing EDS data from 25 Sep.
#   * THE VACCINE PROGRAMME IS IN STOCKOUT. Tshopo reported a total ERVEBO
#     rupture on 25-26 Sep; Bas-Uele 0 doses on 24 Sep; Nord-Kivu has not
#     started. (This does not affect the case forecast much - see the
#     pharmaceutical note in the methods file - but it removes an upside.)
#   * THE SERIES HAS REVERTED BEFORE, and the direction of a +1 call has been
#     wrong in five of nine runs.
#
# CENTRAL PATH. Pure continuation of the observed x0.80 gives 304 at +1; the
# no-net-change null gives 380. The adopted +1 factor is a 70/30 log-weighted
# blend of the two, shaded marginally toward the null for the Mandima cluster:
#     exp(0.7*ln(0.80) + 0.3*ln(1.00)) = 0.855  ->  0.87 adopted
# THE WEIGHT IS 70/30 TOWARD CONTINUATION, WHERE THE LAST RUN'S WAS 70/30 THE
# OTHER WAY, and that reversal is the single largest change in this run. The
# reason is the last run's own miss: it forecast 455 for week 39 against a
# realised 380 (ratio 0.835, OUTSIDE its 50% band), because it damped a fresh
# x0.81 decline to x0.97. Damping a one-week-old turn was defensible; damping a
# two-week-old, two-province turn confirmed twice by positivity is not.
# *** SHADED FROM ln(0.87) TO ln(0.88) AFTER THE NEWEST PUBLISHED MODEL BUILD.
#     epiforecasts build results-2536 (data cut 25 Sep, released 28 Sep 16:22)
#     puts the latest growth rate at a median of -0.0074/day - a weekly factor
#     of 0.950 - with a 90% CrI of -0.028 to +0.017/day, and R_T at a median of
#     0.907 with P(R_T > 1) = 0.27. This run's x0.88 (r = -0.0183/day) is INSIDE
#     their 90% interval but outside their 60% one, i.e. this run calls a
#     materially faster decline than the published model. THAT DIVERGENCE IS
#     DELIBERATE AND IS THE MAIN RESIDUAL RISK IN THIS FORECAST. The reasons to
#     be faster: the model's cut is 25 Sep and misses the two largest days of
#     week 39; it is a smoothed infection curve, not the reported series being
#     scored; and the positivity evidence (falling on rising volume in BOTH
#     provinces) argues the reported fall is real rather than a reporting
#     slowdown, which is the alternative the model's right-truncation term would
#     otherwise absorb. The reason to shade toward it at all: in this series'
#     own history the two runs that declined to over-call a direction are the
#     two most accurate.
MU_DRIFT = -0.12783       # ln(0.88): the +1 weekly log growth of the central path
G_LONG = -0.055           # long-run attractor: a late-stage tail that declines
                          # slowly rather than collapsing. NOT zero - every
                          # surviving Ebola tail in this outbreak's own history
                          # has kept a downward slope - and not -0.20 - a 20%
                          # weekly fall sustained for a month has no precedent
                          # in this outbreak.
PHI = 0.80                # geometric reversion of the drift toward G_LONG;
                          # 0.80/week means the excess decline rate has half
                          # decayed by week 3.
#   resulting central weekly log steps: -0.1278, -0.1133, -0.1016, -0.0923
#   resulting central weekly factors:     0.880,  0.893,  0.903,  0.912
#   resulting central weekly-new cases:   334,    299,    270,    246
#   four-week increment ~1,149  ->  cumulative ~9,262 at 25 Oct

# --- uncertainty ----------------------------------------------------------
# Calibration evidence, now nine resolved +1 pairs (realised / forecast):
#   wk31 0.70 | wk32 1.08 | wk33 1.21 | wk34 0.77 | wk35 0.85 | wk36 1.18
#   wk37 0.96 | wk38 0.80 | wk39 0.835      geometric mean 0.915, log-sd 0.195
# The repository's own interval audit found the 90% bands contained 32/32 and
# the 50% bands 23/32 - both too wide. This run therefore targets a +1 total
# log-sd of ~0.18, below the 0.195 empirical forecast error, but it does NOT go
# to the one-step historical variation of the series itself (0.129 over the last
# six steps), because that measures a realised path, not forecast error.
TAU_DRIFT = 0.105         # persistent, path-level regime uncertainty per week.
                          # This is the parameter that carries "the turn may not
                          # be what it looks like", and it accumulates: it
                          # dominates the +3/+4 spread.
                          # *** RAISED FROM 0.090 TO 0.105 SPECIFICALLY TO
                          # RESPECT epiforecasts' P(R_T > 1) = 0.27. At 0.090
                          # only 7.8% of paths carried a non-declining drift;
                          # at 0.105 it is 11.2%. It is NOT raised further -
                          # matching 0.27 outright would need TAU ~0.16 and a
                          # +4 90% band of x0.41-2.42, which is not a credible
                          # four-week forecast. The gap is disclosed rather than
                          # closed: their R_T is an instantaneous infection
                          # quantity with a wide posterior at a 25 Sep cut; this
                          # is the average forward drift of the REPORTED series
                          # with all of week 39 in hand.
SIGMA_LEVEL = 0.110       # transitory week-to-week latent shocks (clusters like
                          # Mandima, burial-team outages, security incidents)
NB_SIZE_CASES = 120       # reporting/counting overdispersion. At a mean of ~334
                          # this gives cv = sqrt(1/334 + 1/120) = 0.105.
#   implied +1 log-sd = sqrt(0.105^2 + 0.110^2 + 0.105^2) = 0.185
#   implied +4 log-sd = 0.394   (drift weight 1+0.8+0.64+0.512 = 2.952)
#   INTERVAL WIDTH GROWS WITH HORIZON for two reasons that compound at different
#   rates: the transitory shocks add in VARIANCE (sqrt(k)), while the persistent
#   drift error adds in LEVEL (~k), so the fan opens roughly linearly after +2.

# --- deaths ---------------------------------------------------------------
# Deaths are NOT modelled independently: they are tied to the case path through
# the REPORTED death-to-case ratio, which keeps the reported CFR inside its
# historical band by construction and keeps the different ascertainment of the
# two streams (deliverable 4) consistent with the counts (deliverable 1).
# RATIO_0 is calibrated on the same lagged base the model uses:
#     week  base = 0.45*C_{t-1} + 0.55*C_t   deaths   ratio
#     wk36            554.5                    276    0.498
#     wk37            578.3                    284    0.491
#     wk38            518.7                    222    0.428
#     wk39            422.8                    198    0.468
#   four-week mean 0.471; adopted 0.475, a shade above it because during a
#   decline the death stream lags and its ratio to concurrent cases drifts up.
RATIO_0 = 0.475
LAG_W = 0.45              # weight on the PREVIOUS week's cases. Onset-to-death
                          # runs ~8-12 days for BDBV against ~7 days
                          # onset-to-confirmation, so roughly half of a week's
                          # reported deaths belong to the previous week's cases.
RATIO_SD = 0.085          # path-level uncertainty in the reported ratio
RATIO_MIN, RATIO_MAX = 0.33, 0.68   # hard band. The reported weekly ratio has
                          # ranged 0.43-0.58 since week 28; the band is wider
                          # than that on both sides and binds on <1% of paths.
RATIO_WEEK_SD = 0.070     # week-to-week wobble (burial backlogs clear in bursts)
NB_SIZE_DEATHS = 150      # at a mean of ~168, cv = sqrt(1/168 + 1/150) = 0.112

N_PATHS = 200000
SEED = 20260929

# ===========================================================================
# 3. TURNING POINTS - read off the same paths
# ===========================================================================
# G_NOW is the CURRENT regime's weekly log growth rate, measured from the
# reported series as the mean of the last TWO weekly log steps - the two weeks
# that constitute the current regime. One step would be a single noisy
# observation; three would still be averaging in the plateau the regime replaced.
#   cases  : mean(-0.1859, -0.2231) = -0.2045   (x0.815 per week)
#   deaths : mean(-0.2463, -0.1144) = -0.1804   (x0.835 per week)
# Deaths' two steps disagree far more than cases' because the death stream is
# noisier and lags; that is why its regime is less sharply defined and its
# `continued_trend` probability is lower at every horizon.
G_NOW = {"cases": -0.2045, "deaths": -0.1804}

# TREND_BAND: how far the realised average weekly log rate may sit from G_NOW
# and still be the SAME regime. 0.10/week means "declining at roughly 10-30% a
# week" all counts as the current regime. This is the single most consequential
# judgment call in this deliverable, and it is deliberately generous: the
# alternative - a narrow band - would classify the perfectly ordinary damping of
# a decline as a "substantial change", which is not what the word means.
TREND_BAND = 0.10
# SIGMA_OBS widens that band at SHORT horizons, because one noisy reported week
# is not a regime change: band(h) = sqrt(TREND_BAND^2 + SIGMA_OBS^2/h). It is set
# to the model's own reporting-noise scale.
SIGMA_OBS = 0.12
# PLATEAU_BAND: net log change within +-0.10 (i.e. +-10%) of today counts as
# "net near-zero change" - the stall case AND the spec's up-then-down case.
PLATEAU_BAND = 0.10

# ===========================================================================
# 4. SPREAD - per-neighbour importation and local-transmission probability
# ===========================================================================
# THE BASE RATE IS THE DOMINANT INPUT AND IT IS STARK. In 19 weeks of this
# outbreak exactly ONE neighbour importation has occurred (Uganda, May-June
# 2026: 20 confirmed + 1 probable, 5 locally acquired, closed 27 Aug per WHO
# DON616). In the 14 weeks since - through the outbreak's largest weeks - there
# have been ZERO confirmed, probable or suspected BDBV cases in ANY of the nine
# neighbours. That is a documented negative, not an absence of looking: Burundi
# raised 17 alerts across three September weeks and every one returned
# laboratory-negative; South Sudan secondary-screened 18 elevated-temperature
# travellers in 14-20 Sep alone (19 and 35 in the two preceding weeks) with no
# alert raised; Rwanda raised one unresolved community alert in Rusizi.
#
# *** A CORRECTION TO EVERY PREVIOUS RUN'S GEOGRAPHY, AND IT MATTERS HERE.
#     Prior runs listed Watsa, Niangara, Poko, Makoro, Kamango, Rwanguba,
#     Rutshuru, Nyiragongo and Kirotshe as newly affected health zones in the
#     Haut-Uele/Bas-Uele salient and the Nord-Kivu border belt. THEY HAVE NEVER
#     REPORTED A CASE. They are entries on WHO's twenty-zone TWO-WEEK INVASION
#     RISK FORECAST, which prior runs read as a list of affected zones. Only
#     DUNGU converted. The actual September additions are exactly two:
#       * DUNGU (Haut-Uele), contiguous with SOUTH SUDAN, affected in the week
#         of 14-20 Sep. WHO AFRO SitRep 19 calls it out by name: "The emergence
#         of transmission in Dungu, a health zone bordering South Sudan that was
#         previously identified as being at high risk, further heightens the
#         potential for cross-border spread."
#       * BULU (Sud-Ubangi), on the Ubangi river facing the REPUBLIC OF THE
#         CONGO and close to the CAR frontier, now at TWO cases (the second on
#         22 Sep, INSP N-0131), one death. This risk did not exist a month ago.
#     No new zone was affected anywhere in the country between 20 and 26 Sep:
#     63/167 zones, 246/3,104 health areas, static for seven consecutive days.
#
# HOW THE DRC TRAJECTORY ENTERS EACH NEIGHBOUR'S NUMBER. The importation hazard
# for neighbour i in week k is  H_i * (C_k / C_0) ** EXPOSURE_ELASTICITY,
# evaluated on the SAME simulated case path as deliverables 1 and 2. So the
# national decline forecast in Numbers mechanically lowers every neighbour's
# probability, and the paths on which the epidemic reaccelerates (the
# `reacceleration` regime in Turning points) are exactly the paths on which
# every neighbour's hazard is highest. That shared driver is also the stated
# DEPENDENCE ASSUMPTION behind ANY_NEIGHBOUR, which is computed as the fraction
# of paths with >=1 neighbour event - NOT as an independence product. The
# dependence is positive, so ANY sits slightly BELOW the independence product
# and well inside max_i p_i <= ANY <= min(1, sum_i p_i).
EXPOSURE_ELASTICITY = 0.70
#   DAMPED, not one-for-one, and deliberately: the border-adjacent geography is
#   moving the OPPOSITE way to the national total. Ituri's Uganda-facing strip
#   (Aru, Ariwara, Mahagi, Logo, Aungba, Boga) added EXACTLY ZERO cases between
#   7 and 26 September, while the Beni-Mpondwe/Kasindi corridor in Nord-Kivu
#   grew hard over the same 19 days (Beni 181 -> 329, Mabalako 10 -> 31, Oicha
#   9 -> 24, Mutwanga 2 -> 12). A national decline of 20%/week should therefore
#   NOT cut importation risk by 20%/week.
LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay, which is why
#   local_transmission lags imported_case sharply at +1 and closes at +4.

# Weekly importation hazards at the anchor's incidence. The ordering and the
# spacing are evidence-led; the level is set so that ANY_NEIGHBOUR reaches ~0.22
# at +4, DOWN from the ~0.33 the last run implied. THE CUT IS DELIBERATE and
# rests on three things: two weeks of national decline, fourteen weeks of zero
# importations at HIGHER incidence, and WHO AFRO SitRep 19's regional readiness
# score rising from 55% to 61% across the ten high-priority countries.
SPREAD_HAZARD = {
    # 1. UGANDA - clearly highest. Kampala is 13.3% of all out-of-Ituri
    #    journeys from affected health zones (IOM DTM Ituri flow monitoring,
    #    week 37, published 25 Sep), UP from 10% in week 34; 27 points of entry,
    #    141 surge staff, 151,587 movements monitored since June. The growing
    #    Beni/Mabalako/Oicha/Mutwanga cluster sits on the Kasindi-Mpondwe axis
    #    and Tchomia faces Uganda across Lake Albert. MITIGANT: the classic
    #    Goli-Mahagi route is currently cold (zero cases in the Ituri border
    #    strip all September). AGGRAVATOR: Uganda's own EVD dashboard and MoH
    #    news have published NOTHING since 28 July - 63 days - so Uganda's
    #    detection-to-publication lag is unobservable.
    "Uganda":                   0.0207,
    # 2. SOUTH SUDAN - rising fastest in relative terms, entirely because of
    #    Dungu. Haut-Uele is sustaining transmission behind it; >3,000 South
    #    Sudanese moved from DRC into Ibba County; INSP's own 26 Sep priority
    #    action list names "renforcer la surveillance transfrontaliere avec le
    #    Soudan du Sud". Offsetting: 203,275 screenings/week, a presidential
    #    task force since 7 Sep, and a Uganda MoU giving lab referral pathways.
    "South Sudan":              0.0152,
    # 3. CENTRAL AFRICAN REPUBLIC - Bas-Uele transmission is live but tiny
    #    (Viadana 1 -> 6, Ganga 2 -> 3, Buta 1) and Bulu is near the frontier.
    #    IOM SR17: "porous borders, informal crossings and frequent cross-border
    #    population movements". Ranked third rather than higher ONLY because the
    #    absolute case load adjacent to the CAR border is ~10 cases.
    "Central African Republic":  0.0115,
    # 4. BURUNDI - the highest alert volume of any neighbour (17 in three weeks,
    #    all negative) on the highest-traffic crossing (Gatumba, 4,500-5,000
    #    people/day) and 43,308 screenings/week. But the nearest transmission is
    #    Sud-Kivu's Miti-Murhesa, which has had NOTHING since 29 May, so the
    #    pathway is transit through Goma/Bukavu rather than local spread.
    "Burundi":                  0.0083,
    # 5. RWANDA - Goma health zone has 1 case and has added none; Sud-Kivu is
    #    dormant. Goma is 0.8% of out-of-Ituri destinations. BUT the Sud-Ubangi
    #    index case demonstrably TRANSITED RWANDA in late Aug/early Sep, so the
    #    pathway is proven; no source describes what contact tracing followed.
    "Rwanda":                   0.0075,
    # 6. REPUBLIC OF THE CONGO - the fastest-RISING of the low-ranked, and the
    #    only one whose risk is new. Bulu is on the Ubangi with >1,000 km of
    #    river frontier and hundreds of daily boat passengers. Mitigants: two
    #    cases, and Sud-Ubangi runs the BEST contact follow-up of any province
    #    (100% on 20 Sep, 88.8% on 26 Sep).
    "Republic of the Congo":    0.0074,
    # 7. TANZANIA - no land crossing to DRC at all (the frontier is across Lake
    #    Tanganyika). Dar es Salaam is 0.7% of out-of-Ituri journeys - a real
    #    long-distance link, not an adjacency risk.
    "Tanzania":                 0.0032,
    # 8. ZAMBIA - no measured traveller flow from any affected zone; the border
    #    is Haut-Katanga/Lualaba, both unaffected.
    "Zambia":                   0.0020,
    # 9. ANGOLA - no measured traveller flow; borders Bas-Congo/Kwango/Lunda,
    #    all unaffected. Genuinely remote from this epidemic.
    "Angola":                   0.0017,
}

# P(at least one CONFIRMED locally acquired case eventually follows | an
# importation). THIS ORDERING IS ALMOST THE REVERSE OF THE ONE ABOVE, and that
# inversion is the substantive point of this deliverable: the countries most
# likely to RECEIVE a case are not the ones least able to hold it.
# The level is anchored on the single observed precedent - Uganda's May-June
# importation DID seed local transmission (5 locally acquired) - so no
# neighbour is put below ~1/3.
LOCAL_GIVEN_IMPORT = {
    # weakest health systems in exactly the exposed prefectures (Mbomou,
    # Haut-Mbomou); WHO RRA v4 names CAR and South Sudan together; no published
    # isolation capacity and no published screening throughput
    "Central African Republic":  0.65,
    # same structural weaknesses; an importation would land in remote Western
    # Equatoria (Ibba/Nabanga), not near a referral centre. Offset by 2.1m
    # people reached with RCCE in border communities and the Uganda MoU.
    "South Sudan":              0.60,
    # not the weakest state, but its readiness for THIS outbreak is entirely
    # undocumented - IOM reported no RoC activity in SR17, SR18 or SR19 - and
    # the exposed frontier is the remote Likouala/Ubangi river corridor.
    # High uncertainty, weighted upward.
    "Republic of the Congo":    0.58,
    # Burundi's own national review (14-20 Sep) named early detection, alert
    # investigation, sample transport and district laboratory diagnosis as gaps,
    # with decentralisation the agreed fix - i.e. currently centralised. Offset
    # strongly by a visibly working border cascade (17 alerts -> 17 lab results).
    "Burundi":                  0.50,
    "Angola":                   0.48,
    "Zambia":                   0.47,
    # strongest recent regional filovirus experience of the three Priority-2
    # neighbours, plus active Kagera cross-border harmonisation
    "Tanzania":                 0.45,
    # strong central system, RBC-led coordination, 10 border districts
    # pre-engaged, PoE assessments done, mandatory quarantine for returnees
    # from DRC since 22 May
    "Rwanda":                   0.38,
    # LOWEST, and it demonstrated it this year: 20 confirmed + 1 probable, 5
    # locally acquired, closed out in under two months with WHO sign-off. The
    # one caveat is the reporting blackout since 28 July - containment
    # capability is proven, current-state visibility is not.
    "Uganda":                   0.35,
}
# DRIVERS THAT COULD NOT BE ASSESSED, and they are not minor:
#   * NO PER-COUNTRY READINESS SCORE exists in the public record for any of the
#     nine. Only a regional average across ten countries (55% -> 61%) is
#     published. This is the single largest gap in this deliverable.
#   * NO ISOLATION OR TREATMENT BED CAPACITY is published for any neighbour.
#   * NO RING OR READINESS VACCINATION EXISTS ANYWHERE OUTSIDE DRC, and there is
#     no stockpile figure for any neighbour because there is nothing to
#     stockpile: SAGE concluded on 19 Aug 2026 that the evidence is insufficient
#     for programmatic use of Ervebo against BVD and that it be used only within
#     a research protocol.
#   * UGANDA'S CURRENT SURVEILLANCE OUTPUT is unobservable (dashboard and MoH
#     news both frozen at 28 July).
#   * SCREENING THROUGHPUT is published only for DRC, South Sudan, Uganda and
#     Burundi - not for CAR, RoC, Rwanda, Tanzania, Zambia or Angola.
#   * NO KILOMETRE DISTANCES from affected health zones to international borders
#     are published anywhere; adjacency only.
#   * ProMED-mail could not be searched, so rumour-stage reporting in the
#     neighbours is weaker than it should be.
#   * The ACTIVE-ZONE COUNT is inconsistent across sources for the same week -
#     49 (WHO SitRep 19), 55 (IOM SR19), 48 (DON618) - a definitional artefact
#     that any "active zones near border X" reasoning inherits.

# ===========================================================================
# 5. UNDERREPORTING - present-state nowcast at the anchor
# ===========================================================================
# ONE reporting-rate distribution per metric (median, lo90, hi90). The other two
# published quantities are EXACT monotone transforms of it, so their quantile
# columns flip. The distribution is a split logit-normal, which reproduces all
# three stated numbers to machine precision (see bdbv_model.py).
#
# --- CASES: LOWERED 0.415 -> 0.400. The move is NOT epidemiological - the
#     field week was mixed - it is EVIDENTIAL: a WHO source that no previous run
#     in this series had found says something materially lower than 0.415.
#   *** THE WHO IHR EMERGENCY COMMITTEE'S SECOND MEETING REPORT (meeting 18 Aug
#       2026, published 28 Aug 2026), verbatim: "Available modelling suggests
#       that substantial under-ascertainment may be occurring, with the true
#       number of infections potentially THREE- TO FOUR-FOLD HIGHER", and
#       "Triangulation across multiple methods and data sources further
#       estimates that the true size of the epidemic is 3 to 4 times larger than
#       what is reflected by surveillance data." THAT IMPLIES A CASE REPORTING
#       RATE OF 0.25-0.33. It is the most authoritative single statement on this
#       quantity in the public record and it sits BELOW every rate this series
#       has published.
#       IT IS NOT ADOPTED WHOLESALE, for one dated reason: the assessment is as
#       of mid-August, and ascertainment has demonstrably improved since -
#       26 laboratories, sample volume up 23% in Ituri and 8% in Nord-Kivu in
#       the last week alone, and positivity falling in both. So the median moves
#       part of the way, from 0.415 to 0.400, and the lower bound moves with it.
#   THE REST OF THE ESTIMATE SET, and it straddles the adopted value:
#     * epiforecasts build results-2536 (data cut 25 Sep 2026, released 28 Sep,
#       posterior read from the release's own posterior_summary.csv and
#       posterior_draws.csv): onset-triangle case ascertainment 90% CrI
#       0.281-0.589, 30% CrI 0.387-0.459, MEDIAN ~0.423. THE MODEL HAS MOVED
#       DOWN toward this series, not away: at the 16 Sep build the same quantity
#       was 0.357-0.699. The adopted 0.400 sits just inside their 30% CrI.
#     * The same build's cumulative infections are a median of 15,740 (90% CrI
#       11,474-23,467) against 7,989 confirmed at its cut-off, a ratio of 1.97
#       and so an implied rate of ~0.51. THE MODEL'S OWN TWO NUMBERS DISAGREE
#       (0.42 against 0.51); the tension is theirs, and 0.400 sits below both.
#     * Africa CDC, "we are detecting just 30 to 40%" - Kyeng Mercy at an online
#       press briefing on 20 August 2026, reported by CGTN on 22 August.
#       *** PROVENANCE CORRECTED: every previous run attributed this to an
#           Africa CDC numbered situation report. IT IS NOT IN ONE. It is an
#           August press-briefing quote carried by a single outlet, and the
#           numbered Africa CDC Bundibugyo series remains publicly unverifiable
#           beyond Issue No. 88 (13 Aug 2026) - the WordPress REST API returns
#           HTTP 403, the outbreak-brief hub carries nothing on Bundibugyo, and
#           the IMST outbreak-brief path 404s. Kept as weak corroboration of the
#           order of magnitude only. The associated Africa CDC / INRB modelling
#           implied 10,000-15,000 true cases against 5,208 confirmed, i.e.
#           0.35-0.52.
#   THE WEEK'S FIELD SIGNALS, which cancel and so do not move the median:
#     IMPROVED - test positivity fell in BOTH major provinces on RISING volume
#       (Ituri 23.1% -> 15.4% on +23% samples/day; Nord-Kivu 13.0% -> 9.8% on
#       +8%); WHO AFRO SitRep 19 counts 26 laboratories and epiforecasts puts
#       the bed shortfall at 0.0.
#     DETERIORATED - post-mortem-only detection rose 27.5% -> 30.5% (102 of 334
#       week-39 confirmations were corpse swabs); contact follow-up fell
#       monotonically 83.4% (23 Sep) -> 74.7% (26 Sep), a series low; alert
#       verification fell to 89.1%, also a series low; and WHO AFRO SitRep 19
#       puts ITURI'S OWN REPORTING COMPLETENESS AT 35.7% (10 of 28 health zones
#       reporting on 20 September) - the most direct completeness measurement
#       yet published for this outbreak.
#   *** A PREVIOUS RUN'S FIGURE IS RETRACTED. Runs up to 2026-09-22 reported the
#       community share of confirmed deaths as 68.3% (wk37) falling to 60.3%
#       (wk38). THOSE NUMBERS ARE NOT IN THE WHO AFRO REPORTS. SitRep 18 gives
#       the wk37 share as 68.0% and SitRep 19 gives wk38 as 61.3%, continuing
#       from a 75.0% peak in 31 Aug - 6 Sep. On the INSP daily tables week 39
#       runs at 62.1% (105 community of 169), i.e. ESSENTIALLY FLAT rather than
#       continuing to fall - which is part of why the case rate does not rise.
#   WHAT KEEPS THE RATE FAR BELOW 1, unchanged and structural:
#     * DRC COUNTS ZERO PROBABLE CASES NATIONALLY. Probables were ~4.5% of the
#       2018-20 DRC outbreak. DRC's unswabbed community deaths are not
#       downgraded to "probable"; they are not counted at all.
#     * MMWR 2026;75(35) (10 Sep): laboratory testing performed for only 72% of
#       validated alerts (target >90%); 10.6 contacts per confirmed case (target
#       >=20). MMWR 75(37) (24 Sep) does not update these.
#     * IHR EC: an average of 13 listed contacts per case, only ~20% of cases
#       identified through contact follow-up and only ~40% ever linked to a
#       transmission chain; and "the geographic mapping of confirmed BVD cases
#       likely understates the real extent of the spread, as some affected areas
#       remain outside government control".
#     * Africa CDC's director, via Al Jazeera 25 Sep: "we have just 30 000
#       people in the contact list" against ~420 000 expected - a ~14x shortfall.
#     * WHO AFRO SitRep 19: IPC mean score 39.5% across 202 health facilities,
#       only 7 of 202 meeting the 80% threshold.
#     * ECDC CDTR week 39 (25 Sep): "it is likely that the outbreak is larger
#       than is currently being reported".
#   NO SEROSURVEY OR OTHER NON-SURVEILLANCE MEASUREMENT OF TRUE BURDEN EXISTS.
#   Confirmed again this run against PubMed (60 most recent Bundibugyo records)
#   and a full medRxiv/bioRxiv API sweep 15 Aug - 29 Sep 2026 (13 preprints,
#   none a serosurvey). Every burden estimate in circulation is model-based.
#
# --- DEATHS: 0.650, HELD, and it is now BRACKETED BY THE MODEL'S OWN TWO
#     RELEVANT PARAMETERS rather than sitting far below a single one. Build
#     results-2536 gives `death_ascertainment` 0.778-0.949 (median ~0.890) but
#     `death_confirmation` at a 30% CrI of 0.391-0.478. The deliverable asks for
#     the share of true deaths REPORTED AS CONFIRMED, which is the second
#     construct at least as much as the first; 0.650 sits between them.
#     THIS WEEK'S EVIDENCE, and it also cancels:
#     UP:   WHO AFRO SitRep 19 measures safe-and-dignified-burial coverage at
#           86.5% nationally (1,176 SDBs against 1,359 death alerts) - the first
#           published national figure, and better than this series assumed.
#           INSP N-0135 has Nord-Kivu swabbing 39 of 40 bodies on 26 Sep.
#     DOWN: the same WHO report gives FATAKI a 53.7% SDB FAILURE RATE, records
#           176 death alerts that produced no SDB at all, and notes insecurity
#           constraining SDB in Mandima. INSP shows Ituri leaving 13, 19, 25 and
#           9 bodies unswabbed on 20-24 Sep explicitly "faute d'intrants et
#           d'equipes", and ITURI STOPPED PUBLISHING EDS DATA ALTOGETHER FROM
#           25 SEPTEMBER. An unswabbed body is a PERMANENT loss to the confirmed
#           series, not a late report. WHO AFRO 19 also lists the pathways -
#           "missed diagnosis at peripheral health facilities, self-medication,
#           care-seeking from traditional healers or religious places, refusal
#           of referral, and no prior healthcare contact" - and says explicitly
#           that "their relative contribution cannot yet be quantified".
#
# IMPLIED TRUE BURDEN at the anchor: cases 8,113 / 0.400 = ~20,280;
# deaths 3,930 / 0.650 = ~6,050; IMPLIED TRUE CFR ~29.8%.
# *** THE LARGEST DISCLOSED TENSION IN THIS RUN. epiforecasts results-2536 puts
#     the overall (infection-denominator) CFR at a median of 0.496, 90% CrI
#     0.37-0.61 - nowhere near 29.8%. A true CFR of ~0.50 against a reported
#     48.4% would require the two streams to be ascertained almost EQUALLY,
#     which contradicts both the corpse-swab mechanism and that model's own
#     death_ascertainment of 0.89. THIS RUN KEEPS ~30% AND THE REASON IS THE
#     SUBGROUP DATA, WHICH IS MEASURED RATHER THAN MODELLED:
#       * HEALTH WORKERS, the best-ascertained cohort in the outbreak: CFR
#         23.3% (47 deaths of 202 cases, WHO AFRO SitRep 19, data to 20 Sep).
#         *** UPDATED FROM 28.1% (47/167, SitRep 18): deaths were unchanged at
#             47 while cases rose 35, so the fall is pure denominator growth.
#       * IN-FACILITY outcomes: 86 deaths in treatment facilities against 176
#         additional recoveries in 14-20 Sep = a crude in-facility CFR of ~32.8%
#         (WHO AFRO SitRep 19).
#       * THE HISTORICAL BENCHMARK, and a NEW re-estimate of it: WHO DON617 and
#         DON618 both give 30% (2007 Uganda) and 50% (2012 DRC); MMWR 75(37)
#         (24 Sep) gives 32% (42/131) and 55% (34/62). AND Emerging Infectious
#         Diseases 2026;32(10), online 16 Sep 2026 (DOI 10.3201/eid3210.261175),
#         re-estimates the 2007 Uganda outbreak ADJUSTING FOR UNDER-ASCERTAINMENT
#         at a CFR of 31% "declining to 25%", with an underascertainment rate of
#         15%. WHERE ASCERTAINMENT IS GOOD, THE BDBV CFR IS 23-33%.
#     A ~30% true CFR is what those three measured quantities say. The model's
#     ~0.50 is what its joint posterior says. The disagreement is real, it is not
#     resolved here, and it is the single number in this run most likely to be
#     wrong.
# The deaths/cases reporting-rate ratio is 1.625, up from 1.566 last run purely
# because the case rate fell.
REPORTING_RATE = {
    # metric: (median, lo90, hi90)
    "cases":  (0.400, 0.255, 0.595),
    "deaths": (0.650, 0.440, 0.880),
}

# ===========================================================================
# 6. LATE REPORTING - backfill of the week-39 onset/death-date cohort
# ===========================================================================
# *** A DEFINITIONAL CORRECTION TO EVERY PREVIOUS RUN IN THIS SERIES, AND IT
#     CHANGES THE NUMBERS. Runs 2026-07-28 .. 2026-09-22 computed
#         still_unreported[k] = 1 - trunc[k] * reporting_rate,
#     which folds the PERMANENT undercount into this deliverable. The task
#     specification is explicit that it does not belong here: the cohort is
#     "cases ... that will eventually be reported as confirmed", and
#     "never-reported cases and deaths belong to underreporting". This run
#     therefore reports PURE DELAY - the denominator is the eventually-reported
#     cohort - and the permanent undercount appears only in deliverable 4 and in
#     the joint reconciliation reporting_rate x (1 - still_unreported_+k)
#     reported in the methods file.
#
# THE TWO-BASIS TRAP, restated because it is the easiest thing here to get
# wrong:
#   (a) REPORT-DATE BASIS. Right-truncation of a COMPLETED week is ~ZERO: 34
#       consecutive days across weeks 35-39 on which every daily delta equals
#       that SitRep's own stated 24h count. But that is a COUNTING CONVENTION,
#       not an absence of delay - WHO DON617 lists "reconciliation of previously
#       unreported data" among the drivers of new confirmed cases, i.e. late
#       cases enter as NEW cases on the entry date and never revise the week
#       they belong to.
#   (b) OCCURRENCE (SYMPTOM-ONSET / DATE-OF-DEATH) BASIS - what the spec asks
#       for, and what is modelled below.
#
# THE PROFILE IS FITTED TO THE PUBLISHED MODEL'S OWN HEADLINE DELAY QUANTITY.
# epiforecasts (dev channel, "Last updated 27 September 2026, data as of
# 22 September 2026") gives the share of a given onset date's eventual reports
# arriving within 7 days as 30% CrI 0.502-0.521, 90% CrI 0.471-0.555, i.e. a
# median of ~0.511. DELAY["cases"] is set so that F(7) = 0.513.
#   *** THIS IS A SUBSTANTIAL SLOWDOWN VERSUS WHAT THE LAST RUN USED (median
#       0.562, 90% 0.488-0.627 at the 16 Sep cut), and it is the model's own
#       revision, not a re-reading. The component delays explain it: onset->
#       report is short (Gamma shape 0.82-1.06, scale 1.98-2.82, i.e. a mean of
#       ~2.3 days) but REPORT -> LABORATORY RECEIPT runs 3.64-6.12 days mean,
#       so the composite onset->confirmation delay is ~8-9 days.
#   *** AND THE LAST RUN READ trunc[0] WRONGLY EVEN ON ITS OWN INPUT. It set
#       trunc[0] = 0.565 directly from the 7-day share. But the cohort is the
#       SEVEN DAYS ending the week, so at the week's end its members have been
#       symptomatic for only 0.5 to 6.5 days (mean 3.5), not 7. Averaging F over
#       those seven midpoints gives trunc[0] = 0.266, not 0.565. The correction
#       roughly doubles `unreported_this_week` on a like-for-like basis.
# WHAT COULD NOT BE ASSESSED, disclosed rather than smoothed over:
#   (i)  INSP's onset-basis epidemic curve shows only a ROLLING 21 DAYS with no
#        cumulative n, so the triangle's LEVEL cannot be measured from the
#        primary source at all; the SHAPE at k = 2, 3, 4 is this run's, since
#        the model publishes only the 7-day share.
#   (ii) There is no published death-specific delay distribution anywhere. The
#        death profile is set ~1.8 days slower than cases with a heavier tail,
#        on the DIRECTLY OBSERVED mechanism: the EDS burial tables carry
#        explicit "reports de la veille" queues (Nord-Kivu carried 19, 23, 23,
#        22 bodies over from the previous day on 20-23 Sep), Ituri deferred 11
#        EDS alerts on 23 Sep, and there is no corresponding queue in the case
#        channel.
#  tail_w / tail_mean are the "dragged backlog" component - the share of the
#  cohort that arrives on a long, lumpy tail rather than through the routine
#  laboratory pipeline. It is what makes an individual +k increment frequently
#  ~zero followed by a large catch-up, and it is why the `late_report_fraction`
#  bands are wide and right-skewed.
DELAY = {
    "cases":  {"mean": 7.8, "mean_log_sd": 0.13, "cv": 0.72, "cv_log_sd": 0.12,
               "tail_w": 0.04, "tail_w_sd": 0.03, "tail_mean": 22.0},
    "deaths": {"mean": 9.6, "mean_log_sd": 0.15, "cv": 0.80, "cv_log_sd": 0.13,
               "tail_w": 0.07, "tail_w_sd": 0.04, "tail_mean": 26.0},
}
#   central profiles (cumulative share of the cohort reported after k weeks):
#     cases   0.237, 0.720, 0.915, 0.971, 0.987
#     deaths  0.209, 0.617, 0.831, 0.923, 0.961
#   cases central F(7) = 0.528 (target 0.525), F(10) = 0.710, F(12) = 0.794,
#   F(17.5) = 0.920, F(21) = 0.955, median delay 6.6 days.
#   `mean_log_sd` = 0.13 spans a mean delay of 6.3-9.7 days at 90%, i.e. an
#   F(7) of 0.42-0.64. THAT IS WIDER THAN THE FITTED POSTERIOR'S 90% CrI of
#   0.484-0.566 AND NARROWER THAN THE EMPIRICAL REANALYSIS' 0.43-0.68, which is
#   where it belongs: the repository's own data documentation says of the
#   empirical figure "quote the interval, not the point".
N_SCENARIOS = 60000


def main():
    p = dict(
        anchor_week_cases=WK39_CASES, anchor_week_deaths=WK39_DEATHS,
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
             anchor_week={"cases": WK39_CASES, "deaths": WK39_DEATHS},
             dfa={h: d for h, d in zip((1, 2, 3, 4), DAYS_FROM_ANCHOR)},
             hdate={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)},
             hweek={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)})

    print("anchor %s: %d cases / %d deaths | week 39 new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"],
             WK39_CASES, WK39_DEATHS))
    sim = M.Simulation(p, N_PATHS, SEED)
    M.emit_numbers(sim, f, os.path.join(OUT, "numbers",
                                        "%s_full.csv" % FORECAST_DATE))
    _, tp = M.emit_turning_points(sim, f, os.path.join(
        OUT, "turning_points", "%s_full.csv" % FORECAST_DATE), p)
    if SPREAD_HAZARD:
        M.emit_spread(sim, f, os.path.join(OUT, "spread",
                                           "%s_full.csv" % FORECAST_DATE),
                      p, SEED + 1)
    if REPORTING_RATE:
        M.emit_underreporting(f, os.path.join(
            OUT, "underreporting", "%s_full.csv" % FORECAST_DATE), p)
    if DELAY:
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
