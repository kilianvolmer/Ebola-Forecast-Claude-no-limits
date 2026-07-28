#!/usr/bin/env python3
"""
Build the five BDBV (Bundibugyo virus disease) forecast deliverables for the
2026 DRC/Uganda outbreak.

One shared frame, five CSVs:
  forecasts/all/numbers/<forecast_date>_full.csv
  forecasts/all/turning_points/<forecast_date>_full.csv
  forecasts/all/spread/<forecast_date>_full.csv
  forecasts/all/underreporting/<forecast_date>_full.csv
  forecasts/all/future_underreporting/<forecast_date>_full.csv

Every quantitative input lives in the DATA blocks below with its provenance so
the numbers can be audited against source. See METHODS.md for full reasoning.
Validate with scripts/validate_forecasts.py.
"""

import csv
import os
from datetime import date

# --------------------------------------------------------------------------
# SHARED FRAME  (derived once; identical across every CSV that carries them)
# --------------------------------------------------------------------------
FORECAST_DATE = date(2026, 7, 28)      # run context: today

# Reporting calendar: ISO epi weeks, Monday-Sunday, i.e. week-ending Sunday.
# Verified three ways in primary sources: (a) WHO AFRO SitRep 10 says "the most
# recent reporting week (13 - 19 July 2026)" - Monday to Sunday; (b) every WHO
# AFRO sitrep from #02 on has a Sunday data cut-off; (c) SitRep 10 plots
# "epidemiological weeks 18 - 29" and 19 Jul 2026 is exactly ISO week 29.
# Epi week 30 = Mon 20 Jul - Sun 26 Jul 2026.
# NB ECDC's weekly CDTR uses a DIFFERENT Saturday-Friday "week 30"
# (18-24 Jul); the two overlap by only five days. WHO/DRC weeks are used here.
ANCHOR_DATE = date(2026, 7, 26)        # end of the most recent reporting week
CURRENT_WEEK_ENDING = date(2026, 7, 26)

# Next four weekly reporting week-endings on/after FORECAST_DATE
HORIZON_DATES = [date(2026, 8, 2), date(2026, 8, 9),
                 date(2026, 8, 16), date(2026, 8, 23)]
HORIZONS = [1, 2, 3, 4]
DAYS_FROM_ANCHOR = {h: (d - ANCHOR_DATE).days for h, d in zip(HORIZONS, HORIZON_DATES)}

# Affected set = active/ongoing transmission. Medevac-only recovered cases are
# excluded per spec: France (1, confirmed 24 Jun, recovered, 0 secondary among
# 5 quarantined flight contacts), Germany (2 humanitarian workers evacuated
# 18 May and 13 Jul), and the US citizen who tested positive in DRC on 10 Jul.
# Uganda's chain is contained but NOT closed - the 42-day countdown began
# 16 Jul and runs to ~27 Aug, two days after the +4 horizon - so Uganda stays
# in the affected set for the whole window.
COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]
SOURCE_COUNTRIES = ";".join(COUNTRIES)

# Neighbour set = DRC + Uganda land-border countries minus the affected set
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]

OUT_ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "forecasts", "all")
STAMP = FORECAST_DATE.isoformat()

# --------------------------------------------------------------------------
# DATA BLOCK 1 - ANCHOR (latest reliable cumulative, per country)
# --------------------------------------------------------------------------
# DRC 3,200 / 1,405: DRC INSP/COUSP daily SitRep N-072/MVB (rapportage
#   25/07/2026, publication 26/07/2026), quoted verbatim by ECDC (page updated
#   27 Jul 15:00): "On 26 July 2026, the Democratic Republic of the Congo
#   reported a total of 3 200 confirmed cases, including 1 405 related deaths
#   (from data up until 25 July)." Province sums check exactly:
#   Ituri 2,848/1,184 + N.Kivu 306/196 + Haut-Uele 38/20 + Tshopo 5/4 +
#   S.Kivu 3/1 = 3,200/1,405. Crude CFR 43.9%. 48 of 140 health zones affected
#   (47 with active transmission), 5 provinces. 571 recovered, 773 in
#   isolation, contact follow-up 77.8% (12,010/15,440), 340 suspected pending.
#   DRC has reported NO probable cases at any point, so confirmed =
#   confirmed+probable for DRC.
# Uganda 20 / 2: WHO AFRO Weekly External SitRep 10 (data as of 19 Jul),
#   unchanged in ECDC's 27 Jul update. Confirmed-only, for consistency with
#   DRC's confirmed series; Uganda additionally has 1 probable case and
#   1 probable death (21/3 on a confirmed+probable basis). Carried forward to
#   the anchor week-ending: no case since 21 Jun, and week 30 is unpublished.
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 3200, "deaths": 1405},
    "Uganda": {"cases": 20, "deaths": 2},
}

# --------------------------------------------------------------------------
# DATA BLOCK 2 - CENTRAL PATHS (weekly-new medians)
# --------------------------------------------------------------------------
# Authoritative Sunday series, WHO AFRO Weekly External Situation Reports
# #02-#10 (each equals the DRC INSP daily SitRep for that Sunday - one series,
# not two). Weekly-new is the cumulative increment, i.e. all cases newly
# REPORTED that week, which is the right target for a reported-cumulative
# forecast (it already embeds routine backfill of earlier weeks).
#   epi wk  week end     cum cases  cum deaths   CFR    new cases  new deaths
#     22    2026-05-31        321          48   15.0%       216          38
#     23    2026-06-07        550         101   18.4%       229          53
#     24    2026-06-14        808         192   23.8%       258          91
#     25    2026-06-21      1,048         267   25.5%       240          75
#     26    2026-06-28      1,307         377   28.8%       259         110
#     27    2026-07-05      1,624         521   32.1%       317         144
#     28    2026-07-12      1,963         719   36.6%       339         198
#     29    2026-07-19      2,423         967   39.9%       460         248
#     30    2026-07-26      3,200*      1,405*  43.9%       777*        438*
# Do NOT chain across the 31 May case-definition break (SitReps 01-02
# headlined SUSPECTED cases, peaking at 1,077/246 on 26 May, after which
# negatives were discarded and only confirmed cases counted).
#
# *THE WEEK-30 INCREMENT IS CONTAMINATED. DRC INSP SitRep N-069 prints its
# headline figures as "2 905*" and "1 269*", footnoted: "Harmonisation de
# donnees avec les provinces de l'Ituri et du Nord-Kivu ... Les augmentations
# importantes observees dans les cumuls resultent principalement de
# l'integration des bases provinciales harmonisees et ne refletent pas
# uniquement les nouvelles notifications des dernieres 24 heures."
# Quantified from the daily series (20-25 Jul: +50, +63, +97, +68, +102, +125):
# reported daily new = 505 cases / 264 deaths over six days, while the
# cumulative moved +777 / +438. The residual +272 cases / +174 deaths - 35% of
# the apparent case rise and 40% of the deaths - is that retrospective
# database reconciliation, not incidence. Every other day reconciles exactly.
# Adding an estimated Sunday 26 Jul (~115 cases / ~50 deaths, from the rising
# within-week trend) gives a genuine week-30 increment of ~620 cases / ~314
# deaths. That is the forecast base, NOT 777.
#
# Growth on the de-contaminated series (259, 317, 339, 460, 620):
#   step ratios 1.22, 1.07, 1.36, 1.35; four-step geometric mean 1.244/wk
#   (doubling ~3.2 weeks).
# Independent estimates of current growth, which do NOT agree and whose spread
# is carried in the interval widths rather than the median:
#   * WHO AFRO SitRep 09 log-linear fit: 2.3%/day (95% CI 2.0-2.5%),
#     doubling ~30.5 d  -> ~1.17/wk
#   * epiforecasts.io renewal model (data to 17 Jul): latest Rt 1.11-1.28
#     (30% CrI), 1.03-1.39 (60%), 0.83-1.69 (90%); doubling ~24 d -> ~1.21/wk.
#     Note the 90% CrI includes Rt<1, so a genuine turn is not excluded.
#   * genomic (139 genomes): doubling 11.7 d early, revised 15-24 d
#   * incidence log-linear over wk24-29: ~1.125/wk (doubling ~41 d)
#   Honest range for current doubling time: ~20-40 d; Rt most likely 1.05-1.40.
# Central path takes current growth ~1.24 decaying to ~1.06: response capacity
# is scaling (labs 1 -> 18, contact follow-up 21% -> ~80%, cases-found-via-
# contacts 0 -> 32.4%, epiforecasts' fitted intervention effect Rt x0.66-0.78),
# but five headwinds argue against a turn inside the window:
#   * NO licensed BDBV vaccine or therapeutic. Ervebo/rVSV-ZEBOV is
#     Zaire-specific; WHO advised against its use here on 28 May citing
#     inconclusive cross-protection, and SAGE will not revisit until October.
#     rVSVdG-BDBV-GP - the one candidate with 100% NHP protection - has "no
#     clinical grade vaccine or current manufacturer" (WHO/CEPI landscape).
#     PARTNERS (MBP134, remdesivir) and EBO-PEP (obeldesivir) are enrolling but
#     can only cut CFR among treated patients, not incidence. Per spec, no
#     pharmaceutical-driven decline is assumed in-window.
#   * ~80% of new cases now arise OUTSIDE known contact lists (WHO, 21 Jul);
#     only 32.4% of cases cumulatively were found via contact follow-up.
#   * Geographic expansion: 13 -> 48 health zones and 1 -> 5 provinces since
#     24 May, with newly affected areas starting at low ascertainment
#     (Haut-Uele follow-up 52.3%, Tshopo 50.0%).
#   * ETC saturation: 841 beds, 773 occupied (87.3%); "ETC saturation
#     continued to delay the timely isolation of suspect cases".
#   * Conflict and funding: CODECO/FRPI/ADF activity, SDB and burial teams
#     attacked (Katana 4 Jun, Mongbwalu 17 Jun), WHO at ~40% of its $115m
#     appeal, pledges cut $500m -> $290m in a week.
# Cross-check: CDC MMWR scenario modelling put >=20,000 cases by 22 Aug at 65%
# likelihood if only 20% of infections are isolated, but <10,000 at 94%
# likelihood if 70% are isolated. Current isolation performance sits between,
# so the median lands near the optimistic scenario while the upper tail is
# stretched to cover the pessimistic one.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        "cases":  {1: 770, 2: 900, 3: 1000, 4: 1060},
        # deaths = 0.52/0.51/0.50/0.49 x same-week cases. Observed same-week
        # ratio runs 0.425, 0.454, 0.584, 0.539, 0.506 - retrospectively
        # confirmed community deaths enter as case AND death in the same week,
        # which is why the weekly ratio exceeds the cumulative CFR. Implied
        # cumulative CFR drifts 43.9% -> 47.4%, inside epiforecasts'
        # delay-corrected confirmed CFR of 46.3% (90% CrI 36.7-58.9%) and
        # below its structural infection CFR of 49.5%.
        "deaths": {1: 400, 2: 460, 3: 500, 4: 520},
    },
    "Uganda": {
        # Median zero. Uganda's chain is contained and effectively extinguished:
        # last case 21 Jun, last patient discharged 16 Jul, 836 contacts ALL
        # completed 21-day follow-up, ZERO contacts currently under follow-up,
        # no community transmission ever documented. But the 42-day countdown
        # runs to ~27 Aug - past the +4 horizon - so it is not closed.
        # The forecast-relevant hazard is therefore re-importation, not
        # continuation. All three introductions were mobility events: road via
        # Nebbi/Arua plus a chartered flight to Entebbe; boat across Lake
        # Albert to Ntoroko then bus to Kampala; and a freight-route truck
        # driver on 21 Jun - a month AFTER the border closure. DRC is now ~3x
        # larger than at Uganda's first importation. Point-of-entry screening
        # caught zero of the 14 realized importations, so upper bounds stay
        # strictly positive and widen with horizon; any hit resets the clock.
        "cases":  {1: 0, 2: 0, 3: 0, 4: 0},
        "deaths": {1: 0, 2: 0, 3: 0, 4: 0},
    },
}

# Multiplicative quantile factors on the WEEKLY-NEW median. Deliberately
# right-skewed: epidemic-size distributions in an expanding phase have a long
# upper tail, and the published scenario spread here is enormous (CDC >=20,000
# by 22 Aug under low isolation; Lancet high scenario >66,000 by September).
WEEKLY_FACTORS = {
    1: {"lo90": 0.58, "lo50": 0.83, "hi50": 1.22, "hi90": 1.80},
    2: {"lo90": 0.40, "lo50": 0.74, "hi50": 1.38, "hi90": 2.55},
    3: {"lo90": 0.28, "lo50": 0.65, "hi50": 1.55, "hi90": 3.40},
    4: {"lo90": 0.20, "lo50": 0.58, "hi50": 1.72, "hi90": 4.20},
}

# Factors on the CUMULATIVE INCREMENT (sum of weekly-new to date). Growth-rate
# errors are correlated across weeks, so the increment's relative spread sits
# between the first and last weekly spread rather than averaging down.
# h=1 must equal WEEKLY_FACTORS[1] exactly (increment == week 1).
INCREMENT_FACTORS = {
    1: {"lo90": 0.58, "lo50": 0.83, "hi50": 1.22, "hi90": 1.80},
    2: {"lo90": 0.48, "lo50": 0.78, "hi50": 1.30, "hi90": 2.15},
    3: {"lo90": 0.39, "lo50": 0.72, "hi50": 1.42, "hi90": 2.90},
    4: {"lo90": 0.33, "lo50": 0.67, "hi50": 1.55, "hi90": 3.80},
}

# Uganda is a discrete near-zero process, so multiplicative factors are
# meaningless; explicit count quantiles instead. P(>=1 new confirmed case in
# Uganda in a given week) ~ 0.10-0.15, so median/lo50/hi50 of weekly-new are 0
# and hi90 >= 1. Cumulative-increment quantiles allow for the fact that a
# single importation historically arrived with secondary nosocomial cases.
UGANDA_COUNTS = {
    "cases": {
        "new":        {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 2),
                       3: (0, 0, 0, 0, 2), 4: (0, 0, 0, 0, 2)},
        # (lo90, lo50, median, hi50, hi90) of the CUMULATIVE INCREMENT.
        # +1 must equal the week-1 weekly-new quantiles exactly.
        "increment":  {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 3),
                       3: (0, 0, 0, 1, 4), 4: (0, 0, 0, 1, 5)},
    },
    "deaths": {
        "new":        {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                       3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1)},
        "increment":  {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                       3: (0, 0, 0, 0, 2), 4: (0, 0, 0, 0, 2)},
    },
}

# --------------------------------------------------------------------------
# DATA BLOCK 3 - TURNING POINTS
# --------------------------------------------------------------------------
# Regimes classified by the NET change at the end of +k vs now (endpoint, not
# the extreme touched; up-then-down => plateau).
# Current DRC regime: sustained growth, ~24%/wk on the de-contaminated
# increment series (doubling ~3.2 wk), with the last two steps running hotter
# (1.36x, 1.35x). Rt proxy ~1.05-1.40.
# Current Uganda regime: zero reported incidence, chain closed, day ~12 of 42.
# continued_trend + any_substantial_change = 1;
# any_substantial_change = plateau + peak_decline + reacceleration.
# Death-side regime change <= case-side at the same horizon (deaths lag cases
# by ~1 week, so a case-side turn is not yet visible in deaths).
# peak_decline is held low at +1 - a net peak-and-sustained-decline one week
# out would need the response to bite immediately, with no vaccine to do it -
# but rises steeply, because epiforecasts' 90% CrI on latest Rt (0.83-1.69)
# already admits Rt<1 and the fitted intervention effect is real (x0.66-0.78).
TURNING = {
    "Democratic Republic of the Congo": {
        # horizon: (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.15, 0.15, 0.05), 2: (0.13, 0.21, 0.11),
                   3: (0.11, 0.25, 0.17), 4: (0.10, 0.26, 0.23)},
        "deaths": {1: (0.12, 0.12, 0.04), 2: (0.11, 0.18, 0.08),
                   3: (0.10, 0.22, 0.13), 4: (0.09, 0.25, 0.19)},
    },
    "Uganda": {
        # From a zero-incidence base, "net peak then sustained decline" is
        # near-vacuous; the live risk is reacceleration via re-importation.
        # Probability of a net ELEVATED endpoint at +k sits below the
        # probability of any importation by +k, since a single imported case
        # detected and isolated leaves incidence back at zero by the endpoint.
        # Also carries the ~5-15% residual-undetected-chain risk.
        "cases":  {1: (0.09, 0.03, 0.01), 2: (0.12, 0.04, 0.01),
                   3: (0.15, 0.04, 0.01), 4: (0.17, 0.05, 0.01)},
        "deaths": {1: (0.04, 0.02, 0.01), 2: (0.06, 0.02, 0.01),
                   3: (0.07, 0.03, 0.01), 4: (0.08, 0.03, 0.01)},
    },
}

# --------------------------------------------------------------------------
# DATA BLOCK 4 - SPILLOVER
# --------------------------------------------------------------------------
# Cumulative P(>=1 confirmed imported case) and P(>=1 onward generation) by
# +1..+4. Calibration rests on two opposing anchors:
#  * Realized DRC->Uganda precedent (raises risk). BDBV reached Uganda BEFORE
#    the DRC outbreak was confirmed - index case admitted in Kampala 11 May,
#    died 14 May, sequenced 15 May - and produced 15 travel-associated
#    importations plus 5 locally acquired cases. So export propensity is high,
#    and importation did seed onward generations. Critically, every event was a
#    destination-specific medical-referral journey to Kampala's PRIVATE
#    hospitals (Kibuli, Nakasero), not diffusive border spread; two bypassed
#    the main Mpondwe/Kasindi trade crossing entirely. Point-of-entry screening
#    caught zero of 14 importations despite >157,000 travellers screened.
#  * Structural base rate (lowers risk). Across 17 DRC Ebola outbreaks in 50
#    years, DRC has exported a confirmed case to a land neighbour in exactly
#    two outbreaks - 2019 and 2026 - and both times the recipient was Uganda,
#    and only Uganda. Kivu 2018-20 ran 3,470 cases over 22 months bordering
#    Uganda, Rwanda, South Sudan and Burundi, with a confirmed case in Goma
#    itself, and still recorded ZERO importations into Rwanda, South Sudan,
#    Burundi or Tanzania. In this outbreak, ~10.5 weeks have passed with zero
#    importation into any of the nine.
# Geography sets the ranking. Ituri (epicentre) borders South Sudan and
# Uganda; newly affected Haut-Uele's entire northern edge is the South Sudan
# border (Aba/Faradje/Dungu axis), which is the single most material change in
# spillover geography and is why South Sudan leads by a wide margin. North
# Kivu borders Rwanda and Uganda, but its cases sit on the Beni-Butembo axis
# 250-350 km north of Goma; South Kivu borders Rwanda and Burundi with 3 cases
# in 1 of 34 health zones. Tshopo cases signal westward spread toward the
# Kisangani river/air hub. RoC, CAR, Angola and Zambia border DRC thousands of
# km from the affected provinces. Kenya has no DRC border but adjoins Uganda
# and is the regional air and private-referral hub - the one route that
# matches the realized mechanism.
# Control capacity modulates the conditional onward risk: Rwanda (2024
# Marburg, 66 cases, contained in ~12 weeks, zero exportation), Tanzania
# (2023 and 2025 Marburg, both contained, zero exportation) and Kenya (119
# alerts and 122 samples worked up, all negative) detect fast; South Sudan
# has "deficits across all five WHO preparedness domains" and CAR the weakest
# laboratory capacity of the nine.
# WHO's operative Rapid Risk Assessment (v3, 6 Jun, not since updated) rates
# neighbouring-country risk HIGH and global risk LOW; WHO priority 1b =
# South Sudan, Burundi, Rwanda; priority 2 = the rest.
# Rare events, kept interior; non-decreasing; local <= imported, with a
# generation-time lag so local sits well below imported at +1.
SPREAD = {
    #                            imported_case            local_transmission
    "South Sudan":            ({1: .04, 2: .07, 3: .10, 4: .12},
                               {1: .02, 2: .04, 3: .07, 4: .09}),
    "Rwanda":                 ({1: .01, 2: .02, 3: .03, 4: .04},
                               {1: .01, 2: .01, 3: .02, 4: .02}),
    "Kenya":                  ({1: .01, 2: .02, 3: .03, 4: .04},
                               {1: .01, 2: .01, 3: .02, 4: .03}),
    "Burundi":                ({1: .01, 2: .02, 3: .02, 4: .03},
                               {1: .01, 2: .01, 3: .02, 4: .02}),
    "Tanzania":               ({1: .01, 2: .01, 3: .01, 4: .02},
                               {1: .01, 2: .01, 3: .01, 4: .01}),
    "Central African Republic": ({1: .01, 2: .01, 3: .01, 4: .01},
                               {1: .01, 2: .01, 3: .01, 4: .01}),
    "Republic of the Congo":  ({1: .01, 2: .01, 3: .01, 4: .01},
                               {1: .01, 2: .01, 3: .01, 4: .01}),
    "Zambia":                 ({1: .01, 2: .01, 3: .01, 4: .01},
                               {1: .01, 2: .01, 3: .01, 4: .01}),
    "Angola":                 ({1: .01, 2: .01, 3: .01, 4: .01},
                               {1: .01, 2: .01, 3: .01, 4: .01}),
}

# --------------------------------------------------------------------------
# DATA BLOCK 5 - UNDERREPORTING (present-state nowcast)
# --------------------------------------------------------------------------
# ONE reporting-rate distribution per country x metric; the other two
# quantities are exact transforms carried through the SAME quantiles. Both
# transforms are monotone DECREASING in the reporting rate, so the quantile
# order flips - handled in emit_underreporting() and checked by the validator.
#
# DRC cases, median 0.42 (90% CI 0.27-0.63). Triangulated from:
#  * epiforecasts.io joint Bayesian renewal model (data to 17 Jul):
#    4,065-7,935 cumulative infections (90% CrI), median ~5,300, against 2,267
#    confirmed -> "roughly 1.8-3.5x as many infections"; ascertainment 29-56%,
#    central ~43%.
#  * WHO Health Emergencies Executive Director Ihekweazu, 14 Jul: "the scale
#    of the outbreak is at least 2-4 times the number of cases we are finding"
#    -> reporting rate 25-50%. Tedros, 25 Jul: true count may be double.
#  * McCabe et al., Lancet Infect Dis: two independent methods (CFR
#    back-calculation, population-movement) both implying substantial
#    underdetection as of 27 May.
#  * ~80% of new cases arise outside known contact lists (WHO, 21 Jul); only
#    32.4% of cases cumulatively were found via contact follow-up.
#  * Ituri test positivity 37.9-63.3% against North Kivu's 3.0-4.2% - far
#    above the ~5% ceiling for adequate testing coverage, and the strongest
#    lab-side indicator of missed cases in the epicentre.
#  * 8-11 weeks of cryptic transmission before declaration: tMRCA 8-18 Mar,
#    index onset 25 Apr, confirmation 14-15 May (WHO's "four-week detection
#    gap"). The outbreak has never been fully ascertained.
#  * Historical BDBV precedent: the 2007-08 Uganda outbreak's 56 lab-confirmed
#    cases were only ~38% of its 149 eventual total cases.
#  NB the CFR-ratio route disagrees, giving 0.45-0.75: it needs an assumed
#  true CFR, and with no vaccine/therapeutic, 87% ETC occupancy and a modelled
#  in-care CFR of ~52-57%, the expected clinical CFR here is plausibly 40-55%
#  rather than the 25-40% historical range - which shrinks the implied gap.
#  The model and WHO-statement routes are weighted more heavily because the
#  CFR route is highly sensitive to a poorly identified true CFR; the 0.63
#  upper bound accommodates the CFR route's lower end.
# DRC deaths, median 0.55 (90% CI 0.34-0.80). Two-stage: epiforecasts
#  death_ascertainment 0.797-0.951 (deaths are actively hunted via the
#  alert/post-mortem-swab channel), but death_confirmation only ~0.28-0.57,
#  and 92.3% of investigated deaths occurred in the community or before
#  admission. Deaths are better captured than cases but far from complete.
#  Coherence check: 3,200/0.42 = 7,619 true cases and 1,405/0.55 = 2,555 true
#  deaths imply a true CFR of ~34% - squarely in the historical BDBV band of
#  25-40%, which is exactly what the observed 43.9% should collapse to once
#  the missing mild tail is restored.
# Uganda cases 0.85, deaths 0.90: single urban district (Kampala/Wakiso), 836
#  contacts with 100% completing 21-day follow-up, ~3-day test-and-clear
#  turnaround, nationwide non-trauma-death surveillance, no reported backlog,
#  UVRI/CPHL capacity, and Uganda exporting mobile labs INTO eastern DRC.
#  Discounted from 1.0 for possible unrecognised mild importations across
#  informal crossings and because n=20 gives no power to detect a missed
#  chain. The DRC-vs-Uganda CFR gap (43.9% vs 10.0%, same virus, same weeks)
#  is the cleanest single demonstration that DRC's series is skewed toward
#  severe/fatal presentations - Uganda found cases before death, DRC
#  increasingly at death.
# The spec's "Uganda <= DRC" is read as a constraint on UNDERREPORTING:
# Uganda's underreporting_rate <= DRC's, hence reporting_rate >=. The reverse
# reading would assert Kampala detects BDBV less completely than
# conflict-affected Ituri, which every indicator contradicts.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.270, 0.355, 0.420, 0.495, 0.630),
        "deaths": (0.340, 0.470, 0.550, 0.635, 0.800),
    },
    "Uganda": {
        "cases":  (0.650, 0.790, 0.850, 0.905, 0.960),
        "deaths": (0.700, 0.850, 0.900, 0.945, 0.985),
    },
}

# --------------------------------------------------------------------------
# DATA BLOCK 6 - LATE REPORTING (recent-week backfill, cohort WE 26 Jul 2026)
# --------------------------------------------------------------------------
# The convergence profile below is MEASURED, not assumed. WHO AFRO Figure 1
# plots confirmed cases by epidemiological week of notification and carries the
# note "the shaded grey area for the most recent epidemiological week
# represents incomplete data due to reporting delays". Because the same epi
# week reappears in successive sitreps, its backfill can be read directly:
#   epi week    first snapshot    +1 wk      +2 wk     +3 wk
#   WK26          234  (66%)     349 (98%)  353 (99%)  355 (100%)
#   WK27          245  (69%)     339 (95%)  357 (100%)     -
#   WK28          187  (56%)     334 (100%)     -          -
#   mean          ~64%           ~97%       ~99.5%     100%
# So the most recent week captures only 56-69% (central 64%) of its eventual
# total, an uplift of x1.45-1.80; essentially all backfill lands within one
# week, and the series closes by +2. Weeks >=3 back drift only +/-1-3% and
# sometimes DOWNWARD via discards.
# Independently corroborated: of each week's newly reported cases, only
# 55-77% are notification-dated to that same week (SR#08 245/317, SR#09
# 187/339, SR#10 345/460), i.e. 23-45% are back-dated to earlier weeks.
#
# These are fractions of the week's TRUE cases, so the two effects compose:
#   reported_now / true = trunc_profile[k] x permanent_reporting_rate
#   unreported_this_week  = 1 - trunc[0] x rr
#   still_unreported_+k   = 1 - trunc[k] x rr
#   late_report_+k        = still_+(k-1) - still_+k
# still_unreported_+4 therefore converges by construction on the permanent
# undercount from DATA BLOCK 5, which is exactly the distinction the spec
# draws between the nowcast and the recoverable delay.
# Deaths: WHO publishes no deaths-by-notification-week curve, so the deaths
# profile is a STRUCTURAL PRIOR, flagged as such - confirmed-death reporting
# inherits the case-reporting delay PLUS a post-mortem confirmation step
# (report->lab receipt mean 3.4-4.0 d), and 92.3% of deaths never pass through
# a facility. Supported by the monotone CFR climb (9.5% -> 43.9%) and by
# weekly deaths/cases ratios still rising (42% -> 58%).
# Uganda's cohort week contains ZERO incidence, so its profile is the
# structural truncation that would apply to a case arising now (fast: ~3-day
# test-and-clear), not an observed shortfall.
# The profile is not taken all the way to 1.000 by +4: the measured drift for
# weeks >=3 back is +/-1-3% and occasionally negative (discards), so a small
# live residual is more faithful than asserting the cohort is closed exactly.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.640, 1: 0.970, 2: 0.9950, 3: 0.9975, 4: 0.9995},
        "deaths": {0: 0.580, 1: 0.930, 2: 0.9900, 3: 0.9965, 4: 0.9990},
    },
    "Uganda": {
        "cases":  {0: 0.880, 1: 0.970, 2: 0.9920, 3: 0.9970, 4: 0.9990},
        "deaths": {0: 0.920, 1: 0.980, 2: 0.9930, 3: 0.9970, 4: 0.9990},
    },
}

# Relative interval half-widths for the late-reporting fractions. Wide: the
# measured truncation spread alone is 0.55-0.72 on a central 0.64, and it
# compounds with the reporting-rate uncertainty.
LATE_FACTORS = {
    "u0":    {"lo90": 0.72, "lo50": 0.89, "hi50": 1.09, "hi90": 1.22},
    "late":  {1: {"lo90": 0.42, "lo50": 0.73, "hi50": 1.31, "hi90": 1.82},
              2: {"lo90": 0.34, "lo50": 0.67, "hi50": 1.40, "hi90": 2.10},
              3: {"lo90": 0.28, "lo50": 0.62, "hi50": 1.48, "hi90": 2.35},
              4: {"lo90": 0.24, "lo50": 0.58, "hi50": 1.55, "hi90": 2.60}},
    "still": {1: {"lo90": 0.70, "lo50": 0.88, "hi50": 1.11, "hi90": 1.26},
              2: {"lo90": 0.69, "lo50": 0.87, "hi50": 1.12, "hi90": 1.28},
              3: {"lo90": 0.68, "lo50": 0.87, "hi50": 1.13, "hi90": 1.30},
              4: {"lo90": 0.68, "lo50": 0.86, "hi50": 1.13, "hi90": 1.31}},
}


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def ascending(*vals):
    """Enforce lo90 <= lo50 <= median <= hi50 <= hi90 without reordering."""
    out = list(vals)
    for i in range(1, len(out)):
        if out[i] < out[i - 1]:
            out[i] = out[i - 1]
    return out


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {os.path.relpath(path)}  ({len(rows)} rows)")


# --------------------------------------------------------------------------
# 1. NUMBERS
# --------------------------------------------------------------------------
def emit_numbers():
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country",
              "metric", "type", "horizon", "horizon_date",
              "median", "lo50", "hi50", "lo90", "hi90"]
    rows = []
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            anchor = ANCHOR[country][metric]
            for typ in ("new", "cumulative"):
                for h, hdate in zip(HORIZONS, HORIZON_DATES):
                    if country == "Uganda":
                        key = "new" if typ == "new" else "increment"
                        lo90, lo50, med, hi50, hi90 = UGANDA_COUNTS[metric][key][h]
                        if typ == "cumulative":
                            lo90, lo50, med, hi50, hi90 = (
                                anchor + lo90, anchor + lo50, anchor + med,
                                anchor + hi50, anchor + hi90)
                    elif typ == "new":
                        med = WEEKLY_NEW[country][metric][h]
                        f = WEEKLY_FACTORS[h]
                        lo90, lo50 = round(med * f["lo90"]), round(med * f["lo50"])
                        hi50, hi90 = round(med * f["hi50"]), round(med * f["hi90"])
                    else:
                        # band on the cumulative INCREMENT, then add the anchor
                        inc = sum(WEEKLY_NEW[country][metric][k] for k in range(1, h + 1))
                        f = INCREMENT_FACTORS[h]
                        med = anchor + inc
                        lo90 = anchor + round(inc * f["lo90"])
                        lo50 = anchor + round(inc * f["lo50"])
                        hi50 = anchor + round(inc * f["hi50"])
                        hi90 = anchor + round(inc * f["hi90"])

                    lo90, lo50, med, hi50, hi90 = ascending(lo90, lo50, med, hi50, hi90)
                    vals = [max(0, int(round(v))) for v in (med, lo50, hi50, lo90, hi90)]
                    rows.append([STAMP, ANCHOR_DATE.isoformat(), DAYS_FROM_ANCHOR[h],
                                 country, metric, typ, f"+{h}", hdate.isoformat(), *vals])
    write_csv(os.path.join(OUT_ROOT, "numbers", f"{STAMP}_full.csv"), header, rows)


# --------------------------------------------------------------------------
# 2. TURNING POINTS
# --------------------------------------------------------------------------
def emit_turning_points():
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country",
              "metric", "event", "horizon", "horizon_date", "probability"]
    rows = []
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            for h, hdate in zip(HORIZONS, HORIZON_DATES):
                reacc, plat, peak = TURNING[country][metric][h]
                any_change = round(reacc + plat + peak, 2)
                cont = round(1.0 - any_change, 2)
                for event, p in (("continued_trend", cont),
                                 ("any_substantial_change", any_change),
                                 ("plateau", plat),
                                 ("peak_decline", peak),
                                 ("reacceleration", reacc)):
                    rows.append([STAMP, ANCHOR_DATE.isoformat(), DAYS_FROM_ANCHOR[h],
                                 country, metric, event, f"+{h}",
                                 hdate.isoformat(), f"{p:.2f}"])
    write_csv(os.path.join(OUT_ROOT, "turning_points", f"{STAMP}_full.csv"), header, rows)


# --------------------------------------------------------------------------
# 3. SPREAD
# --------------------------------------------------------------------------
def emit_spread():
    header = ["forecast_date", "anchor_date", "days_from_anchor",
              "source_countries", "neighbour_country", "event",
              "horizon", "horizon_date", "probability"]
    rows = []
    for nb in NEIGHBOURS:
        imported, local = SPREAD[nb]
        for event, series in (("imported_case", imported),
                              ("local_transmission", local)):
            for h, hdate in zip(HORIZONS, HORIZON_DATES):
                rows.append([STAMP, ANCHOR_DATE.isoformat(), DAYS_FROM_ANCHOR[h],
                             SOURCE_COUNTRIES, nb, event, f"+{h}",
                             hdate.isoformat(), f"{series[h]:.2f}"])
    # ANY_NEIGHBOUR = 1 - prod(1 - p_i), per event per horizon
    for event, idx in (("imported_case", 0), ("local_transmission", 1)):
        for h, hdate in zip(HORIZONS, HORIZON_DATES):
            prod = 1.0
            for nb in NEIGHBOURS:
                prod *= (1.0 - SPREAD[nb][idx][h])
            rows.append([STAMP, ANCHOR_DATE.isoformat(), DAYS_FROM_ANCHOR[h],
                         SOURCE_COUNTRIES, "ANY_NEIGHBOUR", event, f"+{h}",
                         hdate.isoformat(), f"{1.0 - prod:.2f}"])
    write_csv(os.path.join(OUT_ROOT, "spread", f"{STAMP}_full.csv"), header, rows)


# --------------------------------------------------------------------------
# 4. UNDERREPORTING (nowcast)
# --------------------------------------------------------------------------
def emit_underreporting():
    header = ["forecast_date", "anchor_date", "country", "metric", "quantity",
              "median", "lo50", "hi50", "lo90", "hi90"]
    rows = []
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            lo90, lo50, med, hi50, hi90 = REPORTING_RATE[country][metric]
            # reporting_rate: as given
            rr = (med, lo50, hi50, lo90, hi90)
            # underreporting_rate = 1 - rr  -> quantiles flip
            ur = (1 - med, 1 - hi50, 1 - lo50, 1 - hi90, 1 - lo90)
            # underreporting_factor = 1/rr  -> quantiles flip
            uf = (1 / med, 1 / hi50, 1 / lo50, 1 / hi90, 1 / lo90)
            for quantity, vals, dp in (("reporting_rate", rr, 3),
                                       ("underreporting_rate", ur, 3),
                                       ("underreporting_factor", uf, 2)):
                m, l50, h50, l90, h90 = vals
                l90, l50, m, h50, h90 = ascending(l90, l50, m, h50, h90)
                rows.append([STAMP, ANCHOR_DATE.isoformat(), country, metric, quantity,
                             f"{m:.{dp}f}", f"{l50:.{dp}f}", f"{h50:.{dp}f}",
                             f"{l90:.{dp}f}", f"{h90:.{dp}f}"])
    write_csv(os.path.join(OUT_ROOT, "underreporting", f"{STAMP}_full.csv"), header, rows)


# --------------------------------------------------------------------------
# 5. FUTURE UNDERREPORTING (late reporting / backfill)
# --------------------------------------------------------------------------
def emit_future_underreporting():
    header = ["forecast_date", "anchor_date", "current_week_ending", "country",
              "metric", "quantity", "horizon", "horizon_week_ending",
              "median", "lo50", "hi50", "lo90", "hi90"]
    rows = []
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            rr = REPORTING_RATE[country][metric][2]          # median reporting rate
            trunc = TRUNC_PROFILE[country][metric]
            # fraction of the week's TRUE count still unreported after k weeks
            still = {k: 1.0 - trunc[k] * rr for k in range(0, 5)}
            u0 = still[0]
            late = {k: still[k - 1] - still[k] for k in range(1, 5)}

            def emit(quantity, horizon, week_ending, med, f):
                lo90, lo50 = med * f["lo90"], med * f["lo50"]
                hi50, hi90 = med * f["hi50"], med * f["hi90"]
                lo90, lo50, m, hi50, hi90 = ascending(lo90, lo50, med, hi50, hi90)
                clip = lambda v: min(1.0, max(0.0, v))
                rows.append([STAMP, ANCHOR_DATE.isoformat(),
                             CURRENT_WEEK_ENDING.isoformat(), country, metric,
                             quantity, horizon, week_ending,
                             f"{clip(m):.3f}", f"{clip(lo50):.3f}", f"{clip(hi50):.3f}",
                             f"{clip(lo90):.3f}", f"{clip(hi90):.3f}"])

            emit("unreported_this_week", "0", CURRENT_WEEK_ENDING.isoformat(),
                 u0, LATE_FACTORS["u0"])
            for h, hdate in zip(HORIZONS, HORIZON_DATES):
                emit("late_report_fraction", f"+{h}", hdate.isoformat(),
                     late[h], LATE_FACTORS["late"][h])
            for h, hdate in zip(HORIZONS, HORIZON_DATES):
                emit("still_unreported_fraction", f"+{h}", hdate.isoformat(),
                     still[h], LATE_FACTORS["still"][h])
    write_csv(os.path.join(OUT_ROOT, "future_underreporting", f"{STAMP}_full.csv"),
              header, rows)


if __name__ == "__main__":
    emit_numbers()
    emit_turning_points()
    emit_spread()
    emit_underreporting()
    emit_future_underreporting()
