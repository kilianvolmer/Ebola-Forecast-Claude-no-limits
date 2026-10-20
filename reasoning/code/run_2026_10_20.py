#!/usr/bin/env python3
"""BDBV 2026 DRC outbreak - forecast run, forecast_date 2026-10-20.

Thirteenth weekly run. EVERY judgment call is a NAMED PARAMETER in this file
with the evidence it rests on in the comment above it; nothing is typed into a
CSV.

    python3 reasoning/code/run_2026_10_20.py        # build the five CSVs
    python3 reasoning/code/validate_2026_10_20.py   # re-check every constraint

Narrative, sources, reconciliations: reasoning/2026-10-20_all-forecast-full.md

FORMAT. Like the four previous runs this emits the task specification's
NINETEEN quantile columns (lo90..lo10, median, hi10..hi90). Runs 2026-07-28 ..
2026-09-22 emit five and are left untouched, so `scripts/validate_forecasts.py`
still passes on them; this run is generated and validated by the two scripts
here instead.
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
# Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday.
# Epi week 42 = Mon 12 Oct - Sun 18 Oct 2026.
FORECAST_DATE = "2026-10-20"
ANCHOR_DATE = "2026-10-18"          # end of epi week 42
CURRENT_WEEK_ENDING = "2026-10-18"  # the late-reporting cohort week
HORIZON_DATES = ["2026-10-25", "2026-11-01", "2026-11-08", "2026-11-15"]
DAYS_FROM_ANCHOR = [7, 14, 21, 28]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"

# The DRC's nine land neighbours - the spec's neighbour set. Uganda is IN (its
# own outbreak closed 27 Aug 2026, WHO AFRO) and Kenya is OUT (no DRC land
# border) even though Kenya is now the largest exporting-destination cluster of
# the outbreak. Tanzania's frontier with DRC runs across Lake Tanganyika with no
# land crossing, but it is a neighbour on the spec's definition and is kept.
# Ordered by this run's assessed importation risk, highest first.
NEIGHBOURS = [
    "Uganda",
    "South Sudan",
    "Central African Republic",
    "Rwanda",
    "Burundi",
    "Republic of the Congo",
    "Tanzania",
    "Zambia",
    "Angola",
]

# ===========================================================================
# 1. OBSERVED DATA  (all primary, from INSP daily SitReps - see methods file)
# ===========================================================================
# *** THE ANCHOR THIS WEEK IS FULLY OBSERVED. NOTHING IS IMPUTED.
#     SitRep N-0157 carries reporting date Sunday 18 October and was published
#     on 19 October, so epi week 42 is complete in the primary source. This is
#     the first run since 2026-09-22 with no imputed day at all.
#
# Cumulative confirmed at each reporting date, INSP SitReps N-0149..N-0157,
# insp.cd, each read from its own PDF with `pdftotext -layout`.
#
#   Sat 10 Oct  N-0149  8,978 / 4,336   24h +64 / +21 (13 comm +  8 CTE)  48.3%
#   Sun 11 Oct  N-0150  9,066 / 4,381   24h +88 / +45 (37 +  8)           48.3%
#   Mon 12 Oct  N-0151  9,144 / 4,410   24h +79 / +29 (18 + 11)           48.2%
#   Tue 13 Oct  N-0152  9,212 / 4,441   24h +68 / +31 (20 + 11)           48.2%
#   Wed 14 Oct  N-0153  9,277 / 4,478   24h +65 / +37 (22 + 15)           48.3%
#   Thu 15 Oct  N-0154  9,348 / 4,510   24h +71 / +32 (18 + 14)           48.2%
#   Fri 16 Oct  N-0155  9,415 / 4,536   24h +67 / +26 (18 +  8)           48.2%
#   Sat 17 Oct  N-0156  9,455 / 4,561   24h +40 / +25 ( 9 + 16)           48.2%
#   Sun 18 Oct  N-0157  9,552 / 4,602   24h +97 / +41 (30 + 11)           48.2%
#
# AUDIT.
#   DEATHS: perfect on all nine transitions - the cumulative increment equals
#   that SitRep's own stated (community + CTE) count every single day.
#   CASES: one break, and it is worth a line. N-0150 is internally
#   inconsistent: its Tableau 1 and headline box print 9,065 (Haut-Uele 382)
#   while its Tableau 2 and narrative text print 9,066 (Haut-Uele 383) - "la
#   RDC cumule 9066 cas confirmes et 4 381 deces". 8,978 + 88 = 9,066, so the
#   NARRATIVE figure is the arithmetically correct one and Tableau 1 understates
#   by one. WHO's Weekly External Situation Report 22 also carries 9,066.
#   THIS RUN USES 9,066 AS THE WEEK-41 BOUNDARY. There remains a genuine -1
#   retrospective revision in the Ituri cumulative between N-0150 and N-0151
#   (6,695 -> 6,734 = +39 against a stated 40), which is why the week-42 sum of
#   stated 24h counts is 487 while the cumulative difference is 486. The
#   cumulative basis is used throughout.
#   The seven/eight-province table sums exactly to the national cumulative on
#   all nine days, for both metrics.
CUM_AT_SUN_11_OCT = {"cases": 9066, "deaths": 4381}
CUM_AT_SUN_18_OCT = {"cases": 9552, "deaths": 4602}

WK42_CASES = CUM_AT_SUN_18_OCT["cases"] - CUM_AT_SUN_11_OCT["cases"]    # 486
WK42_DEATHS = CUM_AT_SUN_18_OCT["deaths"] - CUM_AT_SUN_11_OCT["deaths"]  # 221
ANCHOR = dict(CUM_AT_SUN_18_OCT)
#  -> ANCHOR 9,552 confirmed cases / 4,602 confirmed deaths at Sun 18 Oct 2026,
#     implied CFR 48.18 %, exactly the 48.2 % INSP printed on 18 October. DRC
#     reports ZERO probable cases and ZERO probable deaths nationally, and US
#     CDC (19 Oct) records suspected cases and deaths as "temporarily excluded
#     from the count" pending investigation, so confirmed = total on the
#     published basis.

# *** WEEK 41 IS CORRECTED UPWARD, AND THE CORRECTION REVERSES LAST RUN'S
#     HEADLINE. The 2026-10-13 run had no SitRep for Sunday 11 October and
#     imputed the day, giving week 41 = 428 cases / 220 deaths and a "-12 %"
#     decline. N-0150 was published on 14 October and the observed week 41 is
#     463 / 233:
#         week 41 cases   imputed 428  ->  observed 463   (-7.6 % error)
#         week 41 deaths  imputed 220  ->  observed 233   (-5.6 % error)
#         anchor @ 11 Oct imputed 9,031 -> observed 9,066 (-35 cases)
#     The imputed Sunday was 53 cases / 32 deaths; the observed Sunday was
#     88 / 45 - the largest Sunday of the series on both metrics, and 66 %
#     above the five-week day-of-week ratio's central estimate. INDEPENDENT
#     CONFIRMATION: WHO's Weekly External Situation Report 22 (data to 11 Oct,
#     published 14 Oct) states "Weekly confirmed deaths increased for the second
#     consecutive week, from 192 during 21-27 September to 224 during
#     28 September-4 October and 233 during 5-11 October" - the same
#     Monday-Sunday convention and the same three numbers as the series below.

# De-contaminated weekly-new confirmed, Monday-Sunday, report-date basis.
# wk33-wk35 are carried forward from earlier runs (SitReps N-0094..N-0100 are no
# longer served by insp.cd and could not be re-verified); wk36-wk40 were
# recomputed from the primary daily series last run; wk41 and wk42 are computed
# from the cumulative chain above with NO imputation.
WEEKLY_HISTORY = [
    (33, "2026-08-16", 640, 364),   # carried forward, not re-verified
    (34, "2026-08-23", 563, 302),   # carried forward, not re-verified
    (35, "2026-08-30", 516, 270),   # carried forward (partial daily coverage)
    (36, "2026-09-06", 586, 276),   # re-verified from N-0108..N-0115
    (37, "2026-09-13", 572, 284),   # re-verified
    (38, "2026-09-20", 475, 222),   # re-verified
    (39, "2026-09-27", 383, 192),   # re-verified; WHO SitRep 22 agrees on 192
    (40, "2026-10-04", 487, 224),   # re-verified; WHO SitRep 22 agrees on 224
    (41, "2026-10-11", 463, 233),   # *** OBSERVED, was imputed 428 / 220
    (42, "2026-10-18", WK42_CASES, WK42_DEATHS),   # *** OBSERVED, no imputation
]

# ===========================================================================
# 2. WHAT THE WEEK SAYS - the evidence the parameters below rest on
# ===========================================================================
# WEEK 42 = 486 / 221 against week 41's OBSERVED 463 / 233: cases +5.0 %,
# deaths -5.2 %. The decline this series has been looking for since week 38 did
# not happen. The last three weeks are 487, 463, 486 - FLAT, at a mean of 479.
#
# (a) THE EPIDEMIC HAS NOT DECLINED IN FIVE WEEKS, AND THIS IS NOW THE
#     DOMINANT FACT. Pairing the weeks to cancel the oscillation:
#         wk39 + wk40 = 870 cases / 416 deaths
#         wk41 + wk42 = 949 cases / 454 deaths      +9.1 % / +9.1 %
#     The four-week log-linear slope is +0.0664/wk on cases and +0.0461/wk on
#     deaths - POSITIVE on both. The six-week slope is -0.0186 / -0.0273 and
#     the eight-week slope -0.0273 / -0.0370. The three windows no longer
#     disagree about magnitude; they disagree about SIGN.
#     WHO says the same thing in words. Weekly External Situation Report 22
#     (data to 11 Oct, published 14 Oct): "National incidence remains high and
#     fluctuating, with no sustained downward trajectory evident... the epidemic
#     has entered a more heterogeneous phase characterized by repeated declines
#     and rebounds... The overall trend suggest a shifting and geographically
#     fragmented epidemic than sustained contraction." MSF's headline (15 Oct)
#     is "The outbreak is not shrinking - it is moving."
#
# (b) THE DECLINE SIGNAL LAST RUN RELIED ON HAS NOT SURVIVED. The 2026-10-13
#     run led with test positivity falling 18.2 % -> 15.0 % on rising volume.
#     On the completed weeks, Monday-Sunday:
#         wk41  463 / 2,916 = 15.88 %   on 416.6 samples/day
#         wk42  487 / 3,147 = 15.48 %   on 449.6 samples/day  (+7.9 % volume)
#     Positivity is essentially FLAT (-0.4 points) on 8 % more testing, and the
#     reported counts rose. The within-week swing is violent: 9.7 % on 17 Oct
#     (40 cases on 411 samples) and 19.4 % on 18 Oct (97 cases on 500 samples).
#     Testing is not the binding constraint: WHO SitRep 22 records capacity
#     expanded "from two laboratories at the onset of the outbreak to 26 active
#     laboratories... with a combined reported testing capacity of more than
#     4700 samples per day" against the ~450/day actually run.
#
# (c) NORD-KIVU IS NOW THE ENGINE AND ITURI HAS STOPPED FALLING. Provincial
#     Monday-Sunday increments, week 41 -> week 42:
#         Ituri        245 -> 265   x1.082   cum 6,960 / 3,217  CFR 46.2 %
#         Nord-Kivu    182 -> 173   x0.951   cum 2,084 / 1,176  CFR 56.4 %
#         Haut-Uele     24 ->  32   x1.333   cum   415 /   177  CFR 42.7 %
#         Tshopo         9 ->  14   x1.556   cum    73 /    25
#         Bas-Uele       3 ->   0            cum    13 /     4
#         Nord-Ubangi    0 ->   2   NEW      cum     2 /     1
#     Ituri, which fell x0.771 last week, rose again. On the single largest day
#     of the week - 18 October, 97 confirmed - NORD-KIVU SUPPLIED 48 AND ITURI
#     42. MSF (via Al Jazeera, 11 Oct) puts Nord-Kivu at "around 40 % of new
#     national confirmed cases, up from 24 % at end-August". WHO SitRep 22's
#     21-day health-zone comparison records "The most pronounced increase
#     occurred in Mandima, Ituri (23 to 199 cases; +765.2 %), while substantial
#     increases were also observed in Mambasa and several health zones in
#     Nord-Kivu, particularly Beni, Mabalako and Oicha." 50 of 65 health zones
#     reported >=1 case in the last 21 days; incidence rose in 23 and fell in 26.
#
# (d) AN EIGHTH PROVINCE, AND IT IS ON THE CENTRAL AFRICAN REPUBLIC BORDER.
#     INSP N-0155 (16 Oct): "une nouvelle province a ete touchee, notamment
#     celle Nord Ubangi a travers la zone de sante de (ZS de Wapinda)... deux
#     sujets ages d'une vingtaine d'annees, de sexe masculins resident dans la
#     zone de sante de Wapinda limitrophe de la province de Bas Uele." Two
#     cases, one death. Africanews (16 Oct) records that "a series of suspect
#     deaths had recently occurred in the Wapinda health area, near the border
#     with Bas-Uele" - i.e. the cluster was found through DEATHS, not contact
#     tracing, so it is an unlinked introduction; ECDC adds that it arose in a
#     MINING AREA. The health-zone denominator moves 167 -> 178 and the count to
#     66/178 (37.1 %).
#
# (e) SURVEILLANCE QUALITY DETERIORATED, AND THAT CUTS BOTH WAYS. Daily
#     national contact follow-up:
#         wk41  80.4, 82.0, 80.0, 83.5, 83.1, 81.0, 79.5   mean 81.4
#         wk42  77.6, 81.8, 78.0, 79.2, 79.1, 80.0, 76.9   mean 78.9
#     N-0157, 18 Oct: "25 164 ont ete vus au cours des dernieres 24 heures, soit
#     un taux de suivi de 76,9 %, en baisse par rapport a la veille (80,0 %) et
#     inferieur au seuil requis de 95,0 %... Le suivi reste particulierement
#     faible en Ituri (69,9 %), notamment a Bunia (26,0 % ; 936/3 599), et au
#     Nord-Kivu (78,6 %)." BUNIA, THE ITURI CAPITAL, IS FOLLOWING ONE CONTACT
#     IN FOUR, on three consecutive days (24.9 %, 27.7 %, 26.0 %).
#     Referral is worse: WHO SitRep 22 records only "1,410 (48.9 %) isolated and
#     transferred within 24h, down from 52.4 %" and concludes "isolation and
#     referral remain the principal weakness in the alert-management cascade".
#     Africa CDC (6 Oct): "more than 70 % of new cases are being detected in the
#     community among people not previously listed as contacts."
#     Offsetting, and genuinely: alerts rose 8.6 % to 18,472 in the week and
#     verification improved 92.5 % -> 99.2 %.
#
# (f) THE DEATH CHANNEL IMPROVED WHILE THE CASE CHANNEL DID NOT. Community
#     share of confirmed deaths, from the daily (community + CTE) splits:
#         wk41  157 / 233 = 67.4 %      (WHO SitRep 22 states 67.4 % - exact)
#         wk42  135 / 221 = 61.1 %
#     That is the largest one-week fall in this share in the series, and it is
#     the single clearest ascertainment improvement in the week. Against it,
#     the burial pipeline itself got worse: N-0157 records Ituri completing 44
#     safe burials from 76 alerts (57.9 %) with "21 EDS ont echoue et 16 corps
#     sur 67 (23,9 %) n'ont pas pu etre swabes", and Nord-Kivu DEFERRING 40
#     burials to the next day.
#
# (g) CONTROL MEASURES ARRIVED IN THE +1 WINDOW, AFTER THE ANCHOR. Nord-Kivu's
#     provincial government banned entry of travellers from Ituri for seven days
#     from Monday 19 October, capped transport loads, suspended mass gatherings
#     and capped burials at 20 relatives (Reporter.cd, 19 Oct). A "Stop Ebola
#     Day" on 19 October closed schools, markets, shops and petrol stations in
#     Beni, Butembo, Oicha, Lubero-centre and KASINDI-LUBIRIHA, the Uganda
#     border town (Rio Times, 19 Oct). Both fall inside the week ending
#     25 October, in the province supplying ~40 % of new cases.
#
# (h) INSECURITY AND RESISTANCE ARE ACTIVELY BLOCKING WORK. N-0157: "les equipes
#     de decontamination ont ete agressees dans les AS de Butsili et de Butanuka
#     (ZS de Beni)"; in Tshopo "les menaces contre les equipes empechent les
#     investigations autour des cas 65 a 70 a Bafwasende", where on 14 October
#     "le corps d'une patiente a ete arrache de force a l'equipe EDS de la
#     Croix-Rouge" (N-0154). Seven patients are lost to follow-up in Tshopo,
#     including "un motard confirme qui erre dans la communaute". The Butuhe
#     point of control (Nord-Kivu) has been closed since 26 September, Avakubi
#     (Ituri) is non-functional for insecurity, and the PK12 Isiro providers are
#     on strike for non-payment.
#
# (i) WHAT IMPROVED. Vaccination restarted in Ituri on 12 October after the
#     supply suspension (5,900 Ervebo doses received; cumulative 1,260 by
#     16 Oct) and LAUNCHED IN NORD-KIVU on 16 October at HGR Beni (322 of a
#     7,105 target by 18 Oct). WHO's Tumaini Phase 3 trial was said on 14 Oct to
#     be starting "before the end of this month". None of this can plausibly
#     change reported incidence inside a four-week horizon - Ervebo is a ZAIRE
#     vaccine used off-label, SAGE found "available evidence was insufficient to
#     support programmatic use for BVD", and 1,582 people vaccinated against
#     486 confirmed cases a week is not an epidemiological intervention yet.

# ===========================================================================
# 3. DELIVERABLE 1 - NUMBERS
# ===========================================================================
# THE CENTRAL PATH. Six candidates for week 43, blended in logs. The blend
# replaces any single extrapolation because this series oscillates: the lag-1
# autocorrelation of residuals around the 8-week log-linear fit is negative on
# cases, and the two runs that extrapolated the latest step (2026-09-22 and
# 2026-09-29) produced the two worst misses in the series.
#
#   candidate                                      value   weight
#   ---------------------------------------------  -----   ------
#   no change                                        486     0.30
#   continuation of the last step (x1.0497)          510     0.10
#   reversion to the 4-week mean level (454.75)      455     0.18
#   reversion to the 3-week mean level (478.67)      479     0.10
#   8-week log-linear trend, fitted at wk43          435     0.25
#   the published real-time model's own next week    611     0.07
#
#   exp(0.30 ln 486 + 0.10 ln 510.1 + 0.18 ln 454.75
#       + 0.10 ln 478.67 + 0.25 ln 435.3 + 0.07 ln 611) = 476.3
#
# THE 3-WEEK MEAN IS NEW AS A CANDIDATE and it is the one the data now most
# directly supports: weeks 40-42 are 487, 463, 486, a mean of 478.7 with a
# spread of 5 %. When three consecutive weeks sit that close together, the
# level itself is the best-measured object in the series.
#
# *** THE PUBLISHED-MODEL CANDIDATE IS CUT 0.10 -> 0.07, AND IT IS NOW CUT ON
#     EVIDENCE RATHER THAN ON ITS TRACK RECORD. The epiforecasts BVDOutbreakSize
#     build `results-3086` (published 2026-10-16 17:59, commit 924c0aa) is the
#     latest, and ITS DATA CUT IS STILL 10 OCTOBER - the same cut as the
#     `results-3020` build last run used. It carries no information this run's
#     anchor does not already contain. Worse, its forecast FOR THE WEEK NOW
#     OBSERVED can be scored: it put 612 new confirmed cases (90 % CrI 421-864)
#     in the week to 17 October against an OBSERVED 477 (9,455 - 8,978), a ratio
#     of 0.78, and 257 new confirmed deaths against an observed 225 (0.88). Both
#     overshot, in the direction its own published skill metrics predict:
#     relative CRPS against a persistence baseline of 5.47 cross-release and
#     2.41 frozen, with BIAS +0.38 and +0.30 on the confirmed-case stream. Its
#     fitted cumulative confirmed at the cut is 9,130-10,238 at 90 % against an
#     OBSERVED 8,978 - the observation lies BELOW its 90 % lower bound.
#     It keeps a seat because it is the only independent real-time model on this
#     outbreak, its R_T of 1.12 (90 % 0.83-1.52, P(R_T>1) = 0.78 from its own
#     released draws) agrees in SIGN with this run's central finding (2a), and
#     being wrong about the level is not being wrong about the direction.
CAND_FLAT = 486.0
CAND_CONTINUATION = 510.1      # 486 * exp(ln(486/463))
CAND_LEVEL_REVERSION_4 = 454.75  # mean(383, 487, 463, 486)
CAND_LEVEL_REVERSION_3 = 478.67  # mean(487, 463, 486)
CAND_TREND_8WK = 435.3         # 8-week log-linear fit evaluated at wk43
CAND_PUBLISHED_MODEL = 611.0   # epiforecasts results-3086, cut 10 Oct 2026
CAND_WEIGHTS = {"flat": 0.30, "continuation": 0.10,
                "level_reversion_4": 0.18, "level_reversion_3": 0.10,
                "trend_8wk": 0.25, "published_model": 0.07}

# TWO SHADES, both small, both named, and they nearly cancel.
SHADE_CONTROL_MEASURES = 0.985
#   DOWN. Nord-Kivu's seven-day ban on entry from Ituri and the 19 October
#   "Stop Ebola Day" shutdown of Beni, Butembo, Oicha, Lubero-centre and
#   Kasindi-Lubiriha both fall inside the week ending 25 October (2g), in the
#   province supplying ~40 % of new confirmed cases. The near-term effect on
#   TRANSMISSION is beyond this horizon; the effect on REPORTED COUNTS is a
#   one-day suppression of sample collection, alert notification and referral in
#   that province. 40 % of cases x 1/7 of the week x a ~60 % one-day reduction
#   is ~3.4 % of the national week; 1.5 % is taken, because testing queues
#   partly catch up the following day and this series has repeatedly shown
#   Monday dips recovered by Tuesday.
SHADE_NORDKIVU = 1.010
#   UP. Nord-Kivu supplied 48 of the 97 cases on 18 October, is at ~40 % of
#   national new cases against 24 % at end-August, and WHO names Beni, Mabalako
#   and Oicha among the health zones with substantial 21-day increases (2c).
#   Its bed occupancy is 87.6 % with suspect beds at 93.8 % and 20.2 % of
#   patients managed outside a treatment centre, which is the configuration that
#   precedes onward transmission rather than follows it.

_blend = math.exp(
    CAND_WEIGHTS["flat"] * math.log(CAND_FLAT)
    + CAND_WEIGHTS["continuation"] * math.log(CAND_CONTINUATION)
    + CAND_WEIGHTS["level_reversion_4"] * math.log(CAND_LEVEL_REVERSION_4)
    + CAND_WEIGHTS["level_reversion_3"] * math.log(CAND_LEVEL_REVERSION_3)
    + CAND_WEIGHTS["trend_8wk"] * math.log(CAND_TREND_8WK)
    + CAND_WEIGHTS["published_model"] * math.log(CAND_PUBLISHED_MODEL))
PLUS1_CENTRAL = _blend * SHADE_CONTROL_MEASURES * SHADE_NORDKIVU   # 473.9
MU_DRIFT = math.log(PLUS1_CENTRAL / WK42_CASES)                    # -0.0253
#   -> a +1 weekly factor of x0.9750, i.e. 474 new confirmed cases in the week
#      ending 25 October - just below the three-week level of 479 that this
#      series has held since week 40.

G_LONG = -0.030
#   The long-run attractor the drift reverts to. RAISED from last run's -0.040.
#   The measured 8-week (-0.02732) and 9-week (-0.02808) log-linear slopes
#   average -0.0277, and the four-week slope is now POSITIVE (+0.0664). Last
#   run's -0.040 was already a softening of the then-measured -0.0456; on this
#   week's data even -0.030 asserts more decline than any window shorter than
#   six weeks supports. It is not set to zero because the eight- and nine-week
#   fits are the two tightest in the series (se 0.0191 and 0.0148), because
#   WHO's own 21-day comparison is -18.4 % nationally, and because control
#   measures, vaccination restart and the Tumaini trial all act in the same
#   direction beyond the near horizon. -0.030/week is a halving time of
#   23.1 weeks.
PHI = 0.75
#   Geometric reversion of the path-level drift toward G_LONG. Unchanged.
#   Resulting central weekly factors: 0.9750, 0.9738, 0.9730, 0.9724
#   -> central weekly-new cases 474, 461, 449, 437.

TAU_DRIFT = 0.150
#   Persistent, path-level regime uncertainty per week - the dominant term at
#   long horizons because a wrong drift compounds. HELD at last run's value
#   although the anchor no longer needs an imputed day, because the regime
#   uncertainty it measures went UP, not down: the 4-, 6- and 8-week slopes now
#   disagree about the SIGN of the trend (2a). Against a drift of -0.0253 this
#   leaves 43 % of paths carrying a non-declining drift.
SIGMA_LEVEL = 0.100
#   Transitory week-to-week latent shocks (clusters igniting and burning out,
#   a health zone opening, a security event).
NB_SIZE_CASES = 110
#   Reporting/counting overdispersion. At a mean of ~474 this is a coefficient
#   of variation of sqrt(1/474 + 1/110) = 0.1055 - one week's reporting noise,
#   present at every horizon and never accumulating.
#
#   IMPLIED +1 LOG-SD = sqrt(0.1055^2 + 0.100^2 + 0.150^2) = 0.2085.
#   CALIBRATION. Twelve resolved +1 pairs now exist (realised / forecast, cases,
#   realised taken on the CURRENT vintage of the report-date series):
#     0.701, 1.082, 1.208, 0.772, 0.846, 1.177, 0.963, 0.796, 0.842,
#     1.463, 1.052, 1.128     geometric mean 0.981, log-sd 0.2195
#   THE ELEVENTH ENTRY IS REVISED, from the 0.973 last run published to 1.052:
#   that entry scores the 2026-10-06 run (forecast 440 for week 41) and week 41
#   is now observed at 463 rather than the 428 that run was scored against.
#   The twelfth entry is this run scoring the 2026-10-13 run: forecast 431,
#   realised 486, ratio 1.128 - inside its 50 % band (lo50 373, hi50 496) on
#   cases and comfortably inside on deaths (209 forecast, 221 realised).
#   THE MODEL IS NOW WELL CALIBRATED IN WIDTH AND BIASED LOW IN LEVEL: the
#   empirical log-sd of 0.2195 is within 5 % of the model's own 0.2085, but the
#   last four ratios are 1.463, 1.052, 1.128 and 0.842 - three of four above 1.
#   No narrowing is taken despite the anchor being fully observed for the first
#   time in three runs, because the width is already right and the regime
#   disagreement is larger than it was.

# --- deaths, tied to cases through the REPORTED death-to-case ratio --------
LAG_W = 0.45
#   Weight on the PREVIOUS week's cases in the denominator of the ratio.
#   Onset-to-death runs ~8-10 days, so roughly half of a week's reported deaths
#   belong to the previous week's reported cases.
RATIO_0 = 0.478
#   Calibration on weeks 39-42 with the model's own lag weights:
#       week   base = 0.45 C(t-1) + 0.55 C(t)   deaths   ratio
#       wk39            424.4                     192    0.4524
#       wk40            440.2                     224    0.5089
#       wk41            473.8                     233    0.4918
#       wk42            475.6                     221    0.4646
#       4-week mean 0.4794 (log-sd 0.0534); last two weeks 0.4782
#   0.478 is essentially both. Down from last run's 0.485 because week 42's
#   realised ratio came in at 0.465, the lowest since week 39. The ratio has
#   not left 0.45-0.51 in four weeks.
RATIO_SD = 0.058
RATIO_WEEK_SD = 0.058
#   Path-level and week-to-week components. Combined log-sd
#   sqrt(0.058^2 + 0.058^2) = 0.0820 against a MEASURED log-sd of 0.0534 over
#   the last four weekly ratios - deliberately wider, because four observations
#   estimate a standard deviation badly. Both are CUT slightly from last run's
#   0.062, tracking the measured fall from 0.0758 to 0.0534.
RATIO_MIN, RATIO_MAX = 0.30, 0.70
NB_SIZE_DEATHS = 125
#   At a mean of ~227, cv = sqrt(1/227 + 1/125) = 0.1157.

N_PATHS = 200000
SEED = 20261020

# ===========================================================================
# 4. DELIVERABLE 2 - TURNING POINTS
# ===========================================================================
# The probabilities are NOT a separate judgment: each of the same 200,000 paths
# is classified into exactly one of four regimes by `bdbv_model.classify` and
# the path weights are summed. The median path is never classified on its own.
#
# THE CURRENT DYNAMICS, per metric, read off the REPORTED series.
#
#   NEW CONFIRMED CASES  640, 563, 516, 586, 572, 475, 383, 487, 463, 486
#     log steps  -0.128, -0.087, +0.127, -0.024, -0.186, -0.215, +0.240,
#                -0.051, +0.049
#     Nested log-linear windows:
#         4-week (wk39..wk42)   +0.06640   (se 0.0410)
#         6-week (wk37..wk42)   -0.01861   (se 0.0331)
#         8-week (wk35..wk42)   -0.02732   (se 0.0191)
#     mean +0.00682, spread sd 0.0518.
#     Halving/doubling: at +0.7 %/week the series is flat (doubling time
#     99 weeks). Rt proxy: with a serial interval of ~15 days,
#     R ~ exp(0.0068 * 15/7) = 1.01 - at one, consistent with a stalled
#     epidemic. The published real-time model puts R_T at 1.12 (90 % 0.83-1.52)
#     with P(R_T > 1) = 0.78 at its 10 October cut.
#
#   NEW CONFIRMED DEATHS  364, 302, 270, 276, 284, 222, 192, 224, 233, 221
#     log steps  -0.187, -0.112, +0.022, +0.029, -0.246, -0.145, +0.154,
#                +0.039, -0.053
#         4-week   +0.04614   (se 0.0328)
#         6-week   -0.02728   (se 0.0310)
#         8-week   -0.03697   (se 0.0169)
#     mean -0.00604, spread sd 0.0455.
#     The death series has now been flat for FIVE weeks (222, 192, 224, 233,
#     221) and its four-week slope is positive. WHO SitRep 22 reports the same
#     fact and calls it out: "The sustained increase in deaths over the past two
#     weeks, particularly the persistently high proportion occurring in the
#     community, remains a key concern."
G_NOW = {"cases": 0.007, "deaths": -0.006}
#   *** THE ESTIMATOR RULE IS CHANGED, AND THE CHANGE IS DEFENSIBLE RATHER THAN
#   CONVENIENT. The 2026-10-13 run averaged the 6-week slope, the 4-week slope
#   and a 3-STEP MEAN (a two-point endpoint estimator). This run averages three
#   NESTED LOG-LINEAR WINDOWS - 4, 6 and 8 weeks - dropping the 3-step mean,
#   because a two-point estimator anchored on week 39 (383, the lowest week in
#   three months) is the noisiest object available and it dominates the result:
#   on the old rule G_NOW would be +0.0424 on cases and +0.0219 on deaths, i.e.
#   it would assert a 4 %/week EXPANSION as "the current regime" on the strength
#   of one low week five weeks ago. The nested-window rule uses every
#   observation in each window, weights the tightest fit equally with the
#   loosest, and lands where the eye lands on 487, 463, 486: FLAT.
#   Both metrics are now within +-0.7 %/week of zero, and they straddle it.
TREND_BAND = 0.080
#   Half-width of the `continued_trend` band in weekly log-rate terms. WIDENED
#   from last run's 0.058, and the widening is the honest consequence of the
#   estimators disagreeing about sign. It averages two measures of how well
#   "the current regime" is known:
#       2 sd across the three nested windows   cases 0.1036, deaths 0.0909
#       2 se of the 6-week log-linear fit      cases 0.0662, deaths 0.0620
#   whose four-way mean is 0.0807. The first measure alone would give 0.097 and
#   would make this deliverable almost uninformative; the second alone would
#   assert that the regime is known to +-6 %/week when three windows of the same
#   data disagree by 9 points.
SIGMA_OBS = 0.11
#   Widens the band at short horizons - band(h) = sqrt(TREND_BAND^2 +
#   SIGMA_OBS^2/h) - because ONE noisy reported week is not a regime change.
#   At +1 the band is 0.1360; at +2 0.1116, at +3 0.1021, at +4 0.0971.
PLATEAU_BAND = 0.10
#   The spec's "net near-zero change", applied to the NET log change r over the
#   whole horizon. It covers both the stall case and the up-then-down case,
#   which is classified on its endpoint as the spec requires.
#
#   Concretely, at +1 these thresholds partition next week's reported case count
#   as     below 427 -> peak_decline | 427-560 -> continued_trend |
#          above 560 -> reacceleration
#   and at +4 the continued_trend window is 339-736.
#
#   *** THEREFORE `plateau` PRINTS 0.00 AT EVERY HORIZON FOR BOTH METRICS, AND
#   THAT IS NOT A DEFECT BUT THE DIRECT CONSEQUENCE OF WHAT THE DATA SAY. The
#   plateau band |r| <= 0.10 maps to 440-537 cases at +1 and 440-537 at every
#   horizon; the continued_trend window is 427-560 at +1 and WIDER at every
#   later horizon. The plateau region is therefore a strict subset of the
#   continued_trend region at every horizon, and the spec's precedence resolves
#   the overlap toward continuation. The substantive reason is simpler than the
#   arithmetic and it is the whole story of this run: WHEN THE CURRENT REGIME IS
#   ITSELF A PLATEAU - G_NOW = +0.007 on cases and -0.006 on deaths - "the curve
#   goes flat" IS "the current regime persists", and a plateau cannot be a
#   substantial CHANGE in dynamics. Last run, with G_NOW = -0.0356, plateau
#   printed 0.02 at +1 and 0.00 after; this run the squeeze is complete.
#   The two regimes that remain meaningful are the two that are genuinely
#   substantial changes from a flat epidemic: a sustained decline, or a rebound.

# ===========================================================================
# 5. DELIVERABLE 3 - SPILLOVER
# ===========================================================================
# THE BASE RATE, RESTATED. In the whole outbreak exactly ONE of the nine
# neighbours has confirmed an imported case: Uganda, May-June 2026, 20 confirmed
# (15 imported, 5 locally acquired), 2 deaths, last case 21 June, outbreak
# declared over 27 August (WHO AFRO; Uganda's own interruption announcement was
# 28 July). That is seventeen weeks of neighbour-zero, through the outbreak's
# largest weeks.
#
# *** BUT THE SECOND EXPORT OF THIS OUTBREAK HAS NOW GROWN INTO AN EIGHT-CASE
#     CLUSTER, AND IT CHANGES THE CONDITIONAL, NOT THE RATE. Kenya confirmed an
#     imported BDBV case on 6 October (a Kenyan resident of DRC who crossed into
#     UGANDA AT KASINDI ON 1 OCTOBER, was in Kampala on 2 October, flew
#     Entebbe-Nairobi on 3 October and died on 5 October). By 18 October Kenya
#     had EIGHT confirmed cases and one death: three close relatives, THREE
#     HEALTHCARE WORKERS WHO TREATED THE INDEX CASE, and a patient attendant who
#     cleaned his utensils and linen. All seven secondary cases were detected
#     inside the quarantined contact network and Kenya's MoH states "there is no
#     evidence of community transmission". 128 of 130 contacts (98.5 %) traced
#     and quarantined; 667,675 travellers screened at 26 points of entry.
#     Kenya has no land border with DRC and cannot appear in this CSV. What it
#     changes for the nine that can:
#   (i)   THE EXPORT PATHWAY IS LIVE AND THE UGANDA CORRIDOR CARRIED IT. The
#         index case crossed at KASINDI - the main DRC-Uganda road crossing, and
#         the one adjacent to the hottest transmission in DRC right now.
#   (ii)  A WELL-PREPARED RECEIVING COUNTRY STILL LOST THREE HEALTHCARE WORKERS
#         AT FIRST PRESENTATION. Kenya had 26 screening PoEs, 241 isolation
#         beds, five designated laboratories and ~5,000 trained health workers,
#         isolated the index case ON THE DAY OF ARRIVAL, and still produced
#         seven locally acquired confirmed cases. That is a measurement of
#         P(local transmission | importation), and it is high.
#   (iii) BOTH OF THE OUTBREAK'S TWO IMPORTATION EVENTS SEEDED CONFIRMED LOCAL
#         TRANSMISSION - Uganda's 15 importations produced 5 locally acquired
#         cases, Kenya's single importation produced 7. LOCAL_GIVEN_IMPORT is
#         raised about 0.06 across all nine on that evidence.
#   (iv)  KENYA IS ITSELF NOW AN EXPORT ORIGIN for the spec's purposes: the
#         event is ">=1 new officially confirmed BDBV case OF ANY ORIGIN"
#         reported in the neighbour. A Nairobi-origin case arriving in Uganda,
#         Tanzania, Rwanda or South Sudan would count. Tanzania's Travel
#         Advisory No. 18 of 17 October - mandatory health surveillance forms
#         for ALL arrivals by air, land and sea - is explicitly a response to
#         the Kenyan cluster, not to DRC land spillover. A small uplift for this
#         channel is carried in the four air-connected neighbours.
#
# WHO'S OWN PRIORITISATION, 11 October 2026 (SitRep 22), is used as the outside
# check on the ordering below: "The Democratic Republic of the Congo and Kenya
# are classified as the response countries (Priority 1A); Uganda, Central
# African Republic, South Sudan, Republic of the Congo, Burundi and Rwanda as
# Priority 1B countries; and Angola, Ethiopia, United Republic of Tanzania, and
# Zambia as Priority 2 countries." This run's top six and bottom three match
# that split exactly.
#
# HOW THE DRC TRAJECTORY ENTERS EACH NEIGHBOUR'S NUMBER. The importation hazard
# for neighbour i in week k is  H_i * (C_k / C_0) ** EXPOSURE_ELASTICITY,
# evaluated on the SAME simulated case paths as Numbers and Turning points. So
# the shallow decline of section 3 decays every hazard, and the `reacceleration`
# paths of section 4 are exactly the paths on which every neighbour's hazard is
# highest. That shared driver is also the stated DEPENDENCE ASSUMPTION behind
# ANY_NEIGHBOUR, which is computed as the fraction of paths with >=1 neighbour
# event - NOT as an independence product. The dependence is positive, so ANY
# sits BELOW the independence product and inside max_i p_i <= ANY <= sum_i p_i.
EXPOSURE_ELASTICITY = 0.90
#   RAISED from 0.85. Last run lowered it because the national decline was
#   concentrated in the core while the border-facing periphery grew, so a high
#   elasticity would have propagated a decline that the border districts were
#   not experiencing. THAT DIVERGENCE HAS CLOSED: this week the core rose too
#   (Ituri x1.082) and the periphery rose faster (Haut-Uele x1.333, Tshopo
#   x1.556, a new province on the CAR border). Core and periphery are now
#   co-moving, so the national path is again a fair proxy for border exposure.
LOCAL_LAG_WK = 2.0
#   Mean weeks from an importation to a CONFIRMED locally acquired case: one
#   serial interval (~12-15 days) plus the confirmation delay. The Kenya cluster
#   is consistent with it - importation confirmed 6 October, first locally
#   acquired case confirmed 14 October.

SPREAD_HAZARD = {
    # 1. UGANDA - first, and RAISED again (0.0320 -> 0.0355).
    #    (a) THE HOTTEST DRC TRANSMISSION IS NOW ON THE UGANDA AXIS. Nord-Kivu
    #        supplied 48 of 97 cases on 18 October and is at ~40 % of the
    #        national total; WHO names Beni, Mabalako and Oicha among the health
    #        zones with substantial 21-day increases; Vuhovi added 15 cases on
    #        18 October alone against 55 cumulative. These sit on the
    #        Beni-Butembo-Kasindi corridor, tens of kilometres from Mpondwe.
    #    (b) A CONFIRMED CASE WAS DETECTED AT THE KASINDI POINT OF ENTRY ITSELF
    #        during 5-11 October - IOM SitRep 22: "PoE surveillance at Kasindi
    #        on the DRC-Uganda border identified one confirmed case involving a
    #        truck driver."
    #    (c) THE KENYA INDEX CASE CROSSED AT KASINDI ON 1 OCTOBER and transited
    #        Kampala undetected. Uganda has published no contact count for that
    #        transit; The Independent (7 Oct) reports officials had not confirmed
    #        whether any Ugandan contacts were identified.
    #    MITIGANTS, and they are substantial: 54,972 entry/exit screenings at
    #    priority PoEs in the week with ZERO alerts; the DRC border restricted to
    #    authorised humanitarian, health, cargo and security traffic; mandatory
    #    21-day self-quarantine for travellers from DRC; and - new this week -
    #    the DRC side of Kasindi-Lubiriha was shut on 19 October and Nord-Kivu
    #    banned entry from Ituri for seven days, which suppresses exactly the
    #    long-distance movement that produced both previous exports.
    "Uganda": 0.0355,
    #    LEVEL CHECK. 0.0355/week gives P(imported case by +4) = 0.129 and
    #    P(>=1 by year-end, ~10 weeks) = 0.30. A SEVENTEEN-WEEK OBSERVED ZERO at
    #    national incidence at or above today's is a measurement, and at
    #    0.0355/week the chance of seeing no Ugandan case in those seventeen
    #    weeks is exp(-0.60) = 0.55 - comfortable. The Lancet ensemble (Chamla
    #    et al., 25 June 2026) put Uganda's 12-week importation probability at
    #    94.2 %, but its 990-case 12-week central projection has been overtaken
    #    nine times over, so its probabilities are used as a RANKING, not a
    #    level.
    # 2. SOUTH SUDAN - RAISED (0.0195 -> 0.0205). Haut-Uele, which borders it,
    #    grew x1.333 (24 -> 32) with Isiro and Pawa both reporting new cases on
    #    18 October and WHO recording Haut-Uele deaths UP 9.7 % over the latest
    #    21 days - one of only two provinces where deaths rose. South Sudan's
    #    own health ministry puts camps in the Dungu health zone 10-50 km from
    #    the border, and WHO joined a rapid assessment at Nabanga identifying
    #    3,450 people who had migrated from DRC "driven by rumours and awareness
    #    of Ebola across the border". AGAINST, and this is why the raise is
    #    small: Dungu itself still has ONE cumulative case and was >14 days since
    #    its last; readiness has gone 29 % (May) -> 45 % (June) -> 65 % now with
    #    8 infectious-disease units; the country went to its highest alert level
    #    on 8 October; and IOM recorded 202,926 entry/exit screenings in the week
    #    with 22 secondary screenings and ZERO alerts.
    "South Sudan": 0.0205,
    # 3. CENTRAL AFRICAN REPUBLIC - RAISED HARD (0.0115 -> 0.0165), the largest
    #    move in this run, and it moves CAR above Rwanda to third.
    #    CONFIRMED BDBV IS NOW IN A PROVINCE THAT BORDERS CAR. Nord-Ubangi's
    #    Wapinda health zone notified 2 confirmed cases and 1 death on
    #    16 October (2d). Three features make it worse than its size:
    #      * it was found through a CLUSTER OF SUSPECT DEATHS, not contact
    #        tracing, so the chain behind it is unobserved;
    #      * ECDC records it in a MINING AREA - a mobile, cross-border workforce;
    #      * it is ~700 km from the Ituri epicentre, which means it travelled.
    #    Bas-Uele (Dakwa, Ganga, Viadana, Buta) also abuts CAR and opened a new
    #    health zone a week earlier. IOM reports DRC-CAR cross-border
    #    coordination only just "initiated". MITIGANT: CAR ran a preventive
    #    ERVEBO campaign January-April 2026 reaching >41,400 people at 84 %
    #    national coverage including ~29,000 health and frontline workers - but
    #    Ervebo is a ZAIRE vaccine and WHO SAGE found the evidence insufficient
    #    for programmatic use against BVD, so that coverage is of unproven value
    #    here. Still below South Sudan because Wapinda is two cases in remote
    #    riverine terrain against a 202,926-screenings-a-week movement corridor.
    "Central African Republic": 0.0165,
    # 4. RWANDA - essentially held (0.0102 -> 0.0100), and it drops to fourth
    #    because CAR moved, not because Rwanda did. Nord-Kivu is the
    #    Rwanda-facing province and it is the engine of the epidemic - but its
    #    growth is in the NORTH (Beni, Mabalako, Oicha, Vuhovi, ~350 km from
    #    Goma), while GOMA HEALTH ZONE STILL HAS ONE CUMULATIVE CASE and was
    #    >14 days since its last as of 12 October. MSF has suspended admissions
    #    at its 40-bed Munigi/Goma unit "due to few active cases". The exposure
    #    is corridor volume (Goma-Gisenyi is one of Africa's busiest land
    #    crossings) rather than adjacent incidence. Kept at fourth rather than
    #    cut because IOM trained 3,221 community health workers in Rubavu and
    #    Rusizi this week precisely because the corridor is live, because the
    #    DRC side of that crossing is not under Congolese state control, and
    #    because a July 2026 mobility preprint says in terms that the earlier
    #    Lancet model misclassified Rwanda as low-risk.
    "Rwanda": 0.0100,
    # 5. BURUNDI - trimmed (0.0078 -> 0.0075). The nearest transmission is still
    #    Sud-Kivu's THREE cumulative cases in Miti-Murhesa, ~100 km from
    #    Gatumba, with nothing new since 29 May 2026 (WHO DON618). The pathway
    #    is transit via Goma/Bukavu rather than adjacency. UNHCR assesses Burundi
    #    among countries "at elevated risk... particularly due to ongoing refugee
    #    movements", and UNICEF funds preparedness at Gatumba and Gaharawe for a
    #    population of ~170,000 at risk. NOTE A GAP: no October-dated Burundian
    #    government or WHO statement on readiness was found, and IOM's
    #    multi-country report lists Burundi as active but gives it no
    #    country-specific activities - the thinnest evidence base of the nine.
    "Burundi": 0.0075,
    # 6. REPUBLIC OF THE CONGO - RAISED (0.0068 -> 0.0074). Its risk runs
    #    through the river system, and the leading indicator moved again: Tshopo
    #    went 59 -> 73 cumulative (x1.556 on weekly new), with Makiso-Kisangani
    #    the river port at its centre and a NEW health area (Marie Antoinette,
    #    ZS Mangobo) notified in the SE40 bulletin. Sud-Ubangi's Bulu is still
    #    at 2 and Nord-Ubangi's Wapinda is upriver on the Ubangi. IOM counts
    #    >150 river ports along the Congo River as exposed. WHO AFRO judges "the
    #    risk of Ebola importation into the Republic of the Congo high" on the
    #    Brazzaville-Kinshasa flow alone. Still sixth because that flow is
    #    conditional on KINSHASA being seeded, which has not happened.
    "Republic of the Congo": 0.0074,
    # 7-9. TANZANIA, ZAMBIA, ANGOLA. Borders on DRC provinces with no confirmed
    #    cases at all; the nearest affected province (Sud-Kivu, 3 cases) is
    #    ~700 km from Tanzania's nearest crossing and ~1,000 km from Zambia's and
    #    Angola's. WHO places all three in Priority 2. Only the long-distance
    #    air/road channel applies - and that channel GREW this week, because the
    #    Kenya cluster reached 8 cases and Nairobi is the regional air hub.
    #    Tanzania is raised most of the three (0.0034 -> 0.0040) because its own
    #    Travel Advisory No. 18 of 17 October extends mandatory health
    #    surveillance to ALL arrivals explicitly on the Kenyan cluster, and
    #    because Tanzania has the densest air and road links to Nairobi of the
    #    three. Zambia and Angola move only marginally; no October-dated
    #    preparedness measure was found for Zambia at all, and for Angola only
    #    IOM's one line on a Luanda airport assessment.
    "Tanzania": 0.0040,
    "Zambia": 0.0027,
    "Angola": 0.0020,
}

# P(an importation ever produces a CONFIRMED locally acquired case). The
# ordering is almost the REVERSE of the importation ordering, and that
# inversion is the substantive point of this deliverable: the countries most
# likely to receive a case are not the ones least able to hold it.
#
# *** EVERY VALUE IS RAISED ~0.06 THIS RUN, ON THE KENYA MEASUREMENT. Both
#     importation events in this outbreak produced confirmed locally acquired
#     cases, and the second did so in a country with 26 screening points of
#     entry, 241 isolation beds, five designated laboratories and ~5,000 trained
#     health workers, which isolated the index case on his day of arrival. Three
#     of Kenya's seven secondary cases are HEALTHCARE WORKERS WHO TREATED HIM
#     BEFORE EBOLA WAS SUSPECTED, and a fourth is a patient attendant who
#     handled his linen. The lesson is that the dangerous interval is the first
#     presentation, before the diagnosis - and no amount of border preparedness
#     shortens it. The ordering below is unchanged; the level is not.
# ONE STRUCTURAL FACT APPLIES TO ALL NINE: there is no Bundibugyo vaccine.
# Ervebo is rVSV-ZEBOV, a ZAIRE ebolavirus vaccine; WHO SAGE concluded on
# 19 August 2026 that "available evidence was insufficient to support
# programmatic use for BVD and that efficacy against BVD in humans remains
# unknown". NO NEIGHBOUR REPORTED ANY BDBV-RELEVANT HEALTH-WORKER VACCINATION
# in the window.
LOCAL_GIVEN_IMPORT = {
    # The ordering follows the ONE quantitative readiness assessment that
    # covers all nine - the Fanelli et al. medRxiv preprint (v2, 4 Sep 2026),
    # which integrates land and air mobility with conflict-adjusted travel
    # times and scores preparedness by pillar. It finds the READINESS GAPS
    # LARGEST IN SOUTH SUDAN, BURUNDI AND CAR and identifies ZAMBIA AND
    # TANZANIA as combining high importation risk with high healthcare-system
    # capacity AND high emergency preparedness.
    "Central African Republic": 0.70,   # worst combined profile of the nine
    "South Sudan": 0.65,                # 65 % national readiness; Western
                                        # Equatoria state average 51.9 %, the
                                        # Yambio IDU "AMBER - Partially Ready"
                                        # with laboratory, surveillance and PPE
                                        # gaps named
    "Burundi": 0.63,                    # named with South Sudan and CAR for the
                                        # largest readiness gaps, and the
                                        # neighbour with the thinnest published
                                        # October evidence of any kind
    "Republic of the Congo": 0.60,
    "Angola": 0.52,                     # intermediate readiness
    "Rwanda": 0.42,                     # densest community surveillance of the
                                        # nine; mandatory quarantine for DRC
                                        # returnees since 22 May 2026; 3,221
                                        # CHWs trained in the border districts
                                        # this week
    "Uganda": 0.40,                     # 15 importations produced 5 secondary
                                        # cases and NO community transmission;
                                        # 7-1-7 targets met on its index case
    "Zambia": 0.40,                     # high capacity AND high preparedness on
    "Tanzania": 0.40,                   # the same model; Zambia ran a full
                                        # airport-to-hospital SIMEX in Sep 2026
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
# THE TWO METRICS MOVED IN OPPOSITE DIRECTIONS THIS WEEK, FOR THE FIRST TIME.
#
#   CASES: DOWN, 0.390 -> 0.380. Four dated signals, all adverse:
#     * CONTACT FOLLOW-UP FELL from a 81.4 % weekly mean to 78.9 %, ending at
#       76.9 % on 18 October, with BUNIA - the Ituri capital, 3,599 contacts -
#       at 26.0 % on three consecutive days and Ituri overall at 69.9 % (2e).
#       Contacts that are not followed become cases that are found late or not
#       at all.
#     * REFERRAL FELL. WHO SitRep 22: only 48.9 % of validated suspects were
#       "isolated and transferred within 24h, down from 52.4 %", and "isolation
#       and referral remain the principal weakness in the alert-management
#       cascade". INSP N-0157 records 232 of 474 (49.6 %) transferred.
#     * Africa CDC, 6 October: "more than 70 % of new cases are being detected
#       in the community among people not previously listed as contacts" - a
#       direct statement that the contact channel is finding under a third of
#       cases.
#     * HEALTH-SERVICE USE IS COLLAPSING WHERE THE EPIDEMIC IS SPREADING. INSP
#       N-0157 on Ganga general hospital (Bas-Uele): utilisation fell from
#       29.5 % in June to 20.3 % in September against a 60 % norm, "traduisant
#       une faible frequentation ou un recours tardif aux soins".
#     AGAINST, and this is why the move is 0.010 and not 0.040: alerts rose
#     8.6 % to 18,472 with verification improving 92.5 % -> 99.2 %; sample
#     volume rose 7.9 %; and laboratory capacity (26 laboratories, >4,700
#     samples/day) now exceeds use by a factor of ten, so nothing is lost to lab
#     throughput.
#   DEATHS: UP, 0.640 -> 0.650. One strong dated signal, and it is the cleanest
#     ascertainment measurement available:
#     * THE COMMUNITY SHARE OF CONFIRMED DEATHS FELL 67.4 % -> 61.1 % (2f), the
#       largest one-week fall in the series. A death in a treatment centre is
#       ascertained with near-certainty; a death in the community is ascertained
#       only if the corpse is swabbed.
#     AGAINST: the burial pipeline itself deteriorated - Ituri completed 44 safe
#     burials from 76 alerts (57.9 %) with 16 of 67 bodies (23.9 %) not swabbed
#     on 18 October, Nord-Kivu deferred 40 burials, a body was seized by force
#     from a Red Cross burial team at Bafwasende on 14 October, and Bas-Uele
#     reports "la remontee des alertes de deces communautaires reste faible".
#     A refusal is a permanent loss (this deliverable); a deferral is not
#     (deliverable 5). The net is +0.010.
REPORTING_RATE = {
    # metric: (median, lo90, hi90)
    "cases":  (0.380, 0.240, 0.565),
    "deaths": (0.650, 0.440, 0.880),
}
#   WHAT KEEPS THE CASE RATE FAR BELOW 1, structural and unchanged: DRC counts
#   ZERO probable cases nationally and US CDC records suspected cases and deaths
#   as "temporarily excluded from the count" (19 Oct); ~10.6 contacts are listed
#   per confirmed case against a >=20 target; and the IHR Emergency Committee's
#   second meeting (28 August 2026) concluded that "the true number of
#   infections could be three to four times higher than reported" - a reporting
#   rate of 0.25-0.33, BELOW this run's median, which is why the lo90 is taken
#   down to 0.240.
#   THE OUTSIDE CHECKS, and they straddle the published median. The epiforecasts
#   build results-3086 (cut 10 Oct) publishes a "median modelled ascertainment"
#   of the symptom-onset stream of 0.340-0.402 at 30 % CrI and 0.251-0.527 at
#   90 % - a median of ~0.37, essentially this run's 0.380, and a 90 % interval
#   that very nearly coincides with the published 0.240-0.565. Its separate
#   `p_drc` reporting fraction is 0.559 (90 % 0.372-0.824) and its cumulative
#   onsets of 18,881 against 8,978 confirmed imply 0.476 - both well above.
#   Those three quantities disagree inside one model; all three are reported
#   rather than reconciled.
#   NO SEROSURVEY OR OTHER NON-SURVEILLANCE MEASUREMENT OF TRUE BURDEN EXISTS -
#   every burden estimate in circulation is model-based, which is why the
#   intervals are wide.
#
# IMPLIED TRUE BURDEN at the anchor: cases 9,552 / 0.380 = ~25,137;
# deaths 4,602 / 0.650 = ~7,080; IMPLIED TRUE CFR ~28.2 %.
# *** THE LARGEST DISCLOSED TENSION IN THIS RUN, CARRIED FORWARD UNRESOLVED.
#     The published real-time model puts the structural (infection-denominator)
#     CFR at 48.9 % (90 % 38.6-60.0 %) and the delay-corrected CFR among
#     confirmed cases at 46.5 % (90 % 42.7-50.6 %) against a naive 48.3 %. Taken
#     together those require case and death ascertainment to be NEARLY EQUAL,
#     which is flatly inconsistent with a channel in which roughly a third of
#     all confirmations are corpse swabs. This run keeps ~28 % on MEASURED
#     subgroup data instead:
#       * health workers, the best-ascertained cohort: 269 cases / 47 deaths =
#         CFR 17.5 % on WHO SitRep 22's dashboard at 11 October;
#       * the 2026 re-estimate of the 2007 Uganda BDBV outbreak adjusting for
#         under-ascertainment: CFR 31 %, "declining to 25 %";
#       * historical BDBV benchmarks 30 % (2007 Uganda) and 50 % (2012 DRC).
#     WHERE ASCERTAINMENT IS GOOD, THE BDBV CFR IS 17-33 %. The disagreement is
#     real, it is not resolved here, and it remains the single number in this
#     run most likely to be wrong.
# The deaths/cases reporting-rate ratio is 1.711, up from 1.641 - the corpse-
# swab channel still finds fatal cases the passive case channel misses, and by
# MORE this week, because the case channel deteriorated while the death channel
# improved. That divergence is the whole content of this week's move.

# ===========================================================================
# 7. DELIVERABLE 5 - LATE REPORTING (recent-week backfill)
# ===========================================================================
# THE TWO-BASIS TRAP, restated because it governs everything here.
#   (a) REPORT-DATE BASIS. Right-truncation of a COMPLETED week is ~zero: on all
#       nine daily transitions audited this run the cumulative delta equals that
#       SitRep's own stated 24-hour count on deaths, and on cases it does so on
#       eight of nine (the exception is a -1 Ituri revision, i.e. a SUBTRACTION).
#       That is a COUNTING CONVENTION, not an absence of delay - a late case
#       enters as a NEW case on its entry date and never revises the week it
#       belongs to.
#   (b) OCCURRENCE BASIS (symptom onset / date of death) - what the spec asks
#       for. It is right-truncated, and the magnitude is DOCUMENTED rather than
#       inferred: OCHA's week-41 infographic "a la date du 12 octobre 2026"
#       gives 8,914 cases / 4,315 deaths against INSP's 9,144 / 4,410 for the
#       same date, with OCHA footnoting "Les variations observees integrent des
#       harmonisations retrospectives"; ECDC's CDTR week 42 adds that "Data
#       reported by DRC on confirmed cases and deaths are under continuous
#       review and harmonisation". Reading (a) as (b) would understate
#       right-truncation roughly fourfold.
#
# Per scenario a delay distribution is drawn (a gamma body plus a "dragged
# backlog" tail), the cohort's seven onset days are averaged over, and the three
# published quantities are computed ON THAT SCENARIO, so
#     u0 = sum_k late_k + still_4   and   still_k = u0 - sum_{j<=k} late_j
# hold EXACTLY on every scenario and only approximately for the published
# medians - which is what the spec asks for.
#
# THE CENTRAL CASE PROFILE IS SLOWED from last run's mean 7.3 days to 7.5,
# giving F(7) = 0.519. The anchor is unchanged - build results-3086 publishes
# the same share-reported-within-7-days as 3020 (0.526-0.542 at 30 % CrI,
# 0.501-0.565 at 90 %) because its data cut did not move - so the slowing is
# driven entirely by dated field evidence, and it deliberately places F(7) just
# BELOW the model's 30 % band while staying inside its 90 % band:
#   1. REFERRAL SLOWED MEASURABLY: 48.9 % of validated suspects isolated and
#      transferred within 24 hours, down from 52.4 %, with WHO calling it "the
#      principal weakness in the alert-management cascade".
#   2. THE FAST CHANNEL SHRANK. Contact follow-up fell to a 78.9 % weekly mean
#      with Bunia at 26.0 %, and Africa CDC puts >70 % of new cases outside the
#      contact lists. A case found through a listed contact is reported fast; a
#      case found in the community is not.
#   3. Five transfer refusals to the Butembo CTE remain unresolved and seven
#      patients are lost to follow-up in Tshopo.
# AGAINST, and the reason the slowing is 0.2 days and not 1.0:
#   * LABORATORY CAPACITY IS NO LONGER A CONSTRAINT ANYWHERE. WHO SitRep 22:
#     26 active laboratories with "more than 4700 samples per day" capacity
#     against ~450/day used. A new laboratory opened at Buta (Bas-Uele).
#   * Alert verification improved 92.5 % -> 99.2 % and alert volume rose 8.6 %.
#   * National sample throughput rose 7.9 % week on week.
DELAY = {
    "cases":  {"mean": 7.5, "mean_log_sd": 0.12, "cv": 0.62, "cv_log_sd": 0.10,
               "tail_w": 0.07, "tail_w_sd": 0.03, "tail_mean": 25.0},
    "deaths": {"mean": 9.8, "mean_log_sd": 0.15, "cv": 0.70, "cv_log_sd": 0.12,
               "tail_w": 0.11, "tail_w_sd": 0.04, "tail_mean": 30.0},
}
#   RESULTING PROFILES: cases F(7) = 0.519, F(14) = 0.873, F(21) = 0.957;
#   deaths F(7) = 0.393, F(14) = 0.735, F(21) = 0.882, F(28) = 0.914.
#   The model's own ONSET_REPORT_MAX_DELAY is 28 days, and the case profile has
#   97.4 % in by then, which is consistent with a right-truncation at 28.
#   DEATHS are set 2.3 days slower than cases with a heavier tail (tail weight
#   raised 0.10 -> 0.11), on a DIRECTLY OBSERVED mechanism rather than a fit:
#   the burial tables carry explicit deferral queues and NORD-KIVU DEFERRED 40
#   BURIALS TO THE NEXT DAY on 18 October while Ituri had 21 safe burials fail
#   outright and 16 of 67 bodies unswabbed. There is no corresponding queue
#   anywhere in the case channel. NO PUBLISHED DEATH-SPECIFIC DELAY DISTRIBUTION
#   EXISTS ANYWHERE; the 2.3-day offset and the tail weight are this run's
#   judgment on the observed queue, not a fitted quantity.
#   mean_log_sd for cases is held at 0.12 - it spans a mean case delay of
#   6.2-9.1 days at 90 %, i.e. an F(7) of roughly 0.42-0.62, still about four
#   times wider than the model's own 90 % CrI on that quantity (0.501-0.565),
#   which is deliberate: a posterior credible interval conditional on one
#   model's structure understates the uncertainty a forecaster faces.
N_SCENARIOS = 60000


def main():
    p = dict(
        anchor_week_cases=WK42_CASES, anchor_week_deaths=WK42_DEATHS,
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
             anchor_week={"cases": WK42_CASES, "deaths": WK42_DEATHS},
             dfa={h: d for h, d in zip((1, 2, 3, 4), DAYS_FROM_ANCHOR)},
             hdate={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)},
             hweek={h: d for h, d in zip((1, 2, 3, 4), HORIZON_DATES)})

    print("anchor %s: %d cases / %d deaths | week 42 new: %d / %d"
          % (ANCHOR_DATE, ANCHOR["cases"], ANCHOR["deaths"],
             WK42_CASES, WK42_DEATHS))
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
