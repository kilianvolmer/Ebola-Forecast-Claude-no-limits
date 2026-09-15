"""BDBV forecast run parameters - forecast_date 2026-09-15.

Full reasoning and provenance: forecasts/all/methods/2026-09-15.md.

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Epi week 37
= Mon 7 Sep - Sun 13 Sep 2026. Re-verified this run against INSP SitReps
N-0116..N-0121 and against WHO AFRO Weekly External Situation Report 17, "Data
as of 06 September 2026", whose cumulative 6,686 / 3,226 and weekly-new 586 / 276
reproduce last run's anchor and the week-36 figure exactly.

*** THE ANCHOR CARRIES ONE IMPUTED DAY, THE FIRST SINCE 2026-08-25.
    INSP SitRep N-0122 (Sunday 13 September) DOES NOT EXIST. Verified four ways:
    the WordPress media API (newest asset SitRep_MVEBDB_121_12_09_2026.pdf,
    uploaded 2026-09-14T10:54:49Z), the posts API, direct 404-probes of the
    filename pattern, and independently by a second researcher re-running the
    media API at 2026-09-15T00:1x. No international publisher has 13 Sep data
    either: ECDC's live page (14 Sep 13:30) carries 12 Sep, AFRO SitRep 18 is
    unpublished, and there is no DON after DON617.
    Mon 7 - Sat 12 Sep are PRIMARY-SOURCED and total 514 cases / 249 deaths.
    Sunday 13 Sep is imputed from a measured day-of-week profile (below).

*** SITREP NUMBERING: the post TITLE drifts and duplicates (two posts are both
    titled 08/09/2026), but this week the FILENAME matched the reporting date
    exactly for N-0115..N-0121. Key on the PDF's own `Date de rapportage`
    regardless. The prior run's predicted mapping was off by one at the tail:
    week 37 is N-0116 (7 Sep) .. N-0121 (12 Sep), and N-0122 is simply absent.
    ENUMERATION RECIPE, far more reliable than the site's news listing:
      https://insp.cd/wp-json/wp/v2/media?per_page=60&orderby=date&order=desc&media_type=application
      https://insp.cd/wp-json/wp/v2/posts?per_page=30&orderby=date&order=desc
CALENDAR TRAP, unchanged and still live: ECDC's CDTR uses Saturday-Friday weeks.
Its week-37 issue is titled "5 to 11 September 2026" but carries a 9 SEPTEMBER
data cut-off. This week the PDF filename was correct - the wrong-week filename
defect did not recur, but do not rely on that. Never align by label.

*** THE SUBSTANTIVE READ: THE PLATEAU HOLDS, AND FOR THE FIRST TIME THE RUN
    THAT CALLED IT WAS RIGHT.
    Week 37 comes in at 588 / 294 against last run's forecast of 594 / 294 -
    0.99x on cases and 1.00x on deaths, the best +1 in the series. Eight weekly
    values now read 567, 540, 579, 640, 563, 516, 586, 588: mean 572.4,
    coefficient of variation 0.060, compound drift 1.0052/week. The no-net-change
    null has now won twice running, having previously beaten four directional
    calls. This run holds the plateau and keeps its uncertainty in the intervals.

*** TWO CORRECTIONS TO THE PREVIOUS RUN, BOTH MATERIAL, BOTH RETRACTIONS.
    (1) "DETECTION EFFORT COLLAPSED ~50%" IS WITHDRAWN. It was a day-of-week
        artefact: the 2026-09-08 run compared 2,445 alerts on MONDAY 31 Aug with
        1,406 on SUNDAY 6 Sep. WHO AFRO SitRep 17 gives week 36 as 13,730 alerts
        = 1,961/day; week 37's six observed days average 1,957/day. FLAT.
        Validated suspects ROSE (2,480 in wk36 vs 2,369 in six days of wk37,
        ~2,764 at seven days, +11%). That premise was load-bearing for last run's
        "the reported 586 is a floor" argument, which is withdrawn with it.
    (2) THE INFLATED-CFR UNDERREPORTING ARGUMENT IS DOWNGRADED. WHO DON617
        states the historical benchmark as "30% and 50%" for the 2007 Uganda and
        2012 DRC outbreaks respectively - so 48.3% is INSIDE the historical
        range, not above it, and no agency flags it as anomalous. The prior runs'
        "48% against 25-40%" framing is retired. The community-death share and
        the post-mortem detection share replace it as the primary signals.

*** A SEVENTH PROVINCE, 1,200 km WEST OF THE EPICENTRE. Sud-Ubangi (ZS Bulu) was
    added on 10 Sep - one case, a death, confirmed post-mortem. It changes the
    spillover geography: Sud-Ubangi fronts the Ubangi river border with the
    Republic of the Congo and lies close to CAR.
"""

from datetime import date

FORECAST_DATE = date(2026, 9, 15)
ANCHOR_DATE = date(2026, 9, 13)         # end of epi week 37
CURRENT_WEEK_ENDING = date(2026, 9, 13)
HORIZON_DATES = [date(2026, 9, 20), date(2026, 9, 27),
                 date(2026, 10, 4), date(2026, 10, 11)]

# ---------------------------------------------------------------- affected set
# DRC ALONE, unchanged for the third run running. Four independent publishers
# converge and none of them records active transmission anywhere else:
#   * WHO AFRO Weekly External Situation Report 17 (data 6 Sep) gives an explicit
#     country table with an "Outbreak Status" column: DRC Active; Uganda Ended
#     (20 confirmed / 2 deaths, 0 new in 7 days); France Ended (1 / 0).
#   * WHO DON617 (10 Sep, data 7 Sep), verbatim: "additional confirmed cases and
#     deaths of Bundibugyo virus disease (BVD) have been reported ONLY in the
#     Democratic Republic of the Congo."
#   * Africa CDC Executive Situation Brief 112 (9 Sep, cut 8 Sep), verbatim:
#     "DRC remains the only active outbreak setting ... Uganda's outbreak was
#     declared over on 28 July 2026 and remains included only in historical
#     continental totals."
#   * ECDC live page (14 Sep 13:30, cut 12 Sep): importation ledger UNCHANGED
#     since 13 July - Germany x2 (US medevacs), France x1.
# GERMANY IS A COUNTING ARTEFACT, NOT AN AFFECTED COUNTRY: WHO gives Germany no
# row and folds both German-treated patients into the DRC total because they were
# diagnosed in DRC. DON617, verbatim: "6757 in the Democratic Republic of the
# Congo (including two cases diagnosed in the Democratic Republic of the Congo
# and subsequently treated in Germany)". The spec excludes recovered
# medevac-only cases explicitly, so France and Germany stay out.
# TWO NON-CASE INTERNATIONAL MOVEMENTS, newly surfaced from ECDC CDTR37 and
# recorded so a future run does not mistake them for new events: a US-national
# high-risk CONTACT transferred to CZECHIA (19 May), and a UK resident evacuated
# to London on 21 July who "showed no symptoms and this was deemed a
# precautionary measure". Neither is a case; neither adds a country.
#   UGANDA END-DATE DISCREPANCY, unchanged and still unreconciled across four
#   sources: Africa CDC says 28 Jul (that is UGANDA'S OWN self-declaration date),
#   ECDC's live page and CDTR37 executive summary say 25 Aug, ECDC's CDTR37 BODY
#   TEXT says 27 Aug, WHO AFRO and DON616 say 27 Aug. 27 August is used.
#   *** EVIDENCE-QUALITY CAVEAT, NOW STRONGER AND WORSE THAN LAST RUN, and it is
#   carried into the spread section. Uganda's official EVD dashboard
#   (evd-daily.health.go.ug) renders "As of Tuesday, 28 July 2026 - Updated 49
#   days ago"; its data API returns a 66-row series ending 2026-07-28 and stops;
#   its updates feed has nothing in August or September. Uganda SELF-DECLARED
#   "officially Ebola free" on 28 July on an EXPLICITLY NON-STANDARD rationale
#   (counting 42 days from the last LOCALLY TRANSMITTED case's discharge on
#   16 June, where WHO counted from the last IMPORTED case's discharge on
#   16 July), ~30 days before WHO's clock ran out, AND STOPPED PUBLISHING ON THE
#   SAME DAY. Uganda's clean sheet is ATTESTED BY WHO, not evidenced by Uganda.
COUNTRIES = ["Democratic Republic of the Congo"]

# The DRC's nine land neighbours, i.e. the spec's set minus the affected set.
# Unchanged. Ordered by this run's assessed importation risk, highest first.
# Kenya remains OUT - no DRC land border. The IHR Emergency Committee's 24 Aug
# temporary recommendations were retrieved verbatim this run and settle it:
#   "For States Parties with land borders adjoining States Parties with community
#    BVD transmission [Modified] ... these States Parties include Angola,
#    Burundi, Central African Republic, Republic of Congo, Rwanda, South Sudan,
#    Tanzania, Uganda and Zambia"
# The HIGH tier is EXACTLY these nine. Kenya and Ethiopia are not in it.
#   CAVEAT ON THE TIER'S MEANING: membership is defined by the LAND-BORDER
#   CRITERION, not by epidemiological connectivity, which is why Zambia and
#   Angola - whose DRC borders are 1,500-1,800 km from any active health zone -
#   sit in the same tier as Uganda. Treat their tier as an administrative
#   artefact. Tanzania has no land crossing to DRC at all (the frontier is
#   across Lake Tanganyika); it is kept because the spec names it.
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

# --------------------------------------------------------------------- anchor
# SIX OF SEVEN DAYS PRIMARY-SOURCED; SUNDAY 13 SEP IMPUTED.
# INSP SitReps N-0116..N-0121, one per day, fetched as PDFs from insp.cd.
#
#   date        SitRep   cum cases  cum deaths   CFR    stated 24h new   delta
#   Sun 06 Sep  N-0115       6,686      3,226   48.3%      (last anchor)
#   Mon 07 Sep  N-0116       6,757      3,267   48.3%        71 / 41     71 / 41
#   Tue 08 Sep  N-0117       6,843      3,310   48.4%        86 / 43     86 / 43
#   Wed 09 Sep  N-0118       6,942      3,349   48.2%        99 / 39     99 / 39
#   Thu 10 Sep  N-0119       7,022      3,398   48.4%        80 / 49     80 / 49
#   Fri 11 Sep  N-0120       7,113      3,437   48.3%        91 / 39     91 / 39
#   Sat 12 Sep  N-0121       7,200      3,475   48.3%        87 / 38     87 / 38
#   Sun 13 Sep  ---- NOT PUBLISHED ----                    IMPUTED 74 / 45
#
# ZERO silent retrospective additions, FOR THE THIRD WEEK RUNNING: on every one
# of the six published days the change in the cumulative equals that SitRep's own
# stated 24h count, for BOTH metrics; the provincial series close the same way
# and sum to the national total daily (+514 / +249 over 6-12 Sep). Stated CFRs
# reproduce from the cumulative pair to the printed decimal on all six days.
# NO REVISION to week 36 or earlier: N-0116 opens from 6,686 / 3,226 and adds
# exactly 71 / 41. Last week's anchor is independently re-confirmed by WHO AFRO
# Weekly External Situation Report 17, "Data as of 06 September 2026".
#
# *** THE SUNDAY IMPUTATION, AND IT IS MEASURED RATHER THAN ASSUMED. ***
# Three fully-observed weeks give a day-of-week profile. Sunday runs BELOW 1/7
# for cases and ABOVE it for deaths - fewer cases are detected and reported on a
# Sunday, while community deaths keep accruing:
#     week   Sunday cases / week    ratio week/(Mon-Sat)   Sunday deaths / week
#     wk34       70 / 563 = 12.43%        1.1420               38 / 302 = 12.58%
#     wk35       59 / 516 = 11.43%        1.1291               39 / 270 = 14.44%
#     wk36       82 / 586 = 13.99%        1.1627               51 / 276 = 18.48%
#     mean ratio                          1.1446                        1.1798
# Applying the mean ratio to the observed Mon-Sat totals:
#     cases  514 x 1.1446 = 588.3  ->  Sunday 74,  WEEK 37 = 588
#     deaths 249 x 1.1798 = 293.8  ->  Sunday 45,  WEEK 37 = 294
# The implied Sunday of 74 cases sits inside the three observed Sundays (59-82)
# and the implied 45 deaths inside theirs (38-51).
#
# *** THE IMPUTATION IS INDEPENDENTLY CORROBORATED, WHICH IS WHY IT IS TRUSTED
#     MORE THAN THE 2026-08-25 RUN'S (which proved 23 cases too high).
#     epiforecasts build 1739 (data cut 10 SEPTEMBER, i.e. it has seen four days
#     of week 37) interpolates to a Sunday 13 Sep cumulative of ~7,293 / ~3,531.
#     This run's imputed anchor of 7,274 / 3,520 is 0.26% and 0.31% below it.
#     Two independent constructions of the same unobserved day agree to a third
#     of a percent.
#
# ANCHOR: 7,274 confirmed cases / 3,520 confirmed deaths at Sunday 13 Sep,
# CFR 48.39%. DRC reports ZERO probable cases and ZERO probable deaths at
# national level, so confirmed = total. (That zero is itself a structural
# undercount - see the underreporting section - but it is how the series is
# published and the anchor must match the published basis.)
#
# Cross-source verification, each an independent publisher, each matching the
# INSP day at its own stated cut-off exactly:
#   WHO AFRO SitRep 17, cut 6 Sep:            6,686 / 3,226  = N-0115
#   WHO DON617 (pub 10 Sep), cut 7 Sep:       6,757 / 3,267  = N-0116
#   Africa CDC Exec Brief 112 (9 Sep), cut 8 Sep: 6,843 / 3,310 = N-0117
#   ECDC CDTR week 37 (11 Sep), cut 9 Sep:    6,942 / 3,349  = N-0118
#   ECDC live page (14 Sep 13:30), cut 12 Sep: 7,200 / 3,475  = N-0121
#   DEFECT IN ECDC CDTR37, recorded: its EXECUTIVE SUMMARY prints 6,842 while
#   its BODY prints 6,942. The body is right (it matches N-0118). Anyone reading
#   only the executive summary carries a -100 case error.
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 7274, "deaths": 3520},
}

# ------------------------------------------------------------- central paths
# Corrected Sunday series (cumulative / de-contaminated weekly-new):
#   wk28 2026-07-12  1963 /  719    339 / 198
#   wk29 2026-07-19  2423 /  967    460 / 248
#   wk30 2026-07-26  3262 / 1437    567 / 296   (raw +839/+470; 22 Jul WHO
#                                                reconciliation stripped)
#   wk31 2026-08-02  3802 / 1707    540 / 257
#   wk32 2026-08-09  4381 / 2011    579 / 289   (raw deaths +304 incl. +15 silent)
#   wk33 2026-08-16  5021 / 2378    640 / 364   (raw deaths +367; -3 for the
#                                                12 Aug Haut-Uele retrospective)
#   wk34 2026-08-23  5584 / 2680    563 / 302
#   wk35 2026-08-30  6100 / 2950    516 / 270
#   wk36 2026-09-06  6686 / 3226    586 / 276
#   wk37 2026-09-13  7274 / 3520    588 / 294   (6 days sourced, Sunday imputed)
# Do NOT chain across the 31 May case-definition break.
#   RECONCILIATION NOTE, new this run: epiforecasts' input series matches this
#   one exactly for wk31-wk36 but carries 839 for wk30 where this run carries
#   567 - they retain the 22 July retrospective harmonisation that this run
#   strips. Their scoring targets strip it too, so the difference is one of
#   presentation in the input table, not of method.
#
# *** THE CENTRAL READ: THE PLATEAU HELD, AND THE PLATEAU CALL WAS VINDICATED.
# Step ratios: 1.357, 1.233, 0.952, 1.072, 1.105, 0.880, 0.917, 1.136, 1.003.
# Over the last EIGHT weekly values (567, 540, 579, 640, 563, 516, 586, 588) the
# mean is 572.4, the range 516-640, the coefficient of variation 0.060, and the
# compound drift 1.0052/week. The sd of the log step over those seven steps is
# 0.098. Week 37's step of 1.003 is the flattest in the series.
#
# TRACK RECORD AT +1, weekly-new cases, now SEVEN runs:
#   wk31 540 vs 770 = 0.70 | wk32 579 vs 535 = 1.08 | wk33 640 vs 530 = 1.21
#   wk34 563 vs 729 = 0.77 | wk35 516 vs 610 = 0.85 | wk36 586 vs 498 = 1.18
#   wk37 588 vs 594 = 0.99
#   geometric-mean realised/forecast = 0.950; log-sd 0.212. THE 2026-09-08 RUN
#   IS THE BEST +1 THE SERIES HAS PRODUCED, ON BOTH METRICS (deaths 294 vs 294).
#   Direction has now been called wrong four times out of seven - but the two
#   most recent runs, both of which declined to call a direction, are the two
#   best. That is the single most useful fact in the track record.
#
# THE STRUCTURAL FACT OF THE WEEK: THE ITURI -> NORD-KIVU RELOCATION CONTINUES,
# BUT NORD-KIVU'S GROWTH IS DECELERATING. Weekly-new by province, week 37 scaled
# from its six observed days by the measured 1.1446 Sunday factor:
#   province      cum 12 Sep    wk37 new   wk36 new   weekly factor   CFR
#   Ituri         5,615/2,559     ~286       349         0.820        45.6%
#   Nord-Kivu     1,269/  786     ~263       203         1.297        61.9%
#   Haut-Uele       279/  115      ~30        31         0.960        41.2%
#   Tshopo           28/   10       ~7         3         -            35.7%
#   Bas-Uele          5/    3       ~1         0         -            60.0%
#   Sud-Kivu          3/    1        0         0         -            33.3%
#   Sud-Ubangi        1/    1       ~1        --         NEW         100.0%
#   Nord-Kivu's factor has fallen 1.880 -> 1.297. It is still >1 and Nord-Kivu
#   now takes 44.7% of new cases against Ituri's 48.6%, but the doubling has
#   stopped. Ituri's decline has STEEPENED (0.967 -> 0.820) and its share of the
#   cumulative fell 80.2% -> 78.0%, monotonically across all six days.
#   CORROBORATION from WHO AFRO SitRep 17's 21-day comparison (17 Aug-6 Sep vs
#   27 Jul-16 Aug): national -5.3% cases / -9.9% deaths, but Ituri -18.3% against
#   Nord-Kivu +47.4% and Haut-Uele +14.0%. Ituri's share of NEW cases fell
#   77.1% -> 66.5%; Nord-Kivu's rose 16.7% -> 25.9%.
#
# THE COUNTERVAILING FACTS, AND THEY NO LONGER POINT THE SAME WAY AS LAST WEEK:
#   * DETECTION EFFORT IS FLAT, NOT COLLAPSING (see the docstring correction).
#     Alerts 1,961/day in wk36 vs 1,957/day over wk37's six days. Validated
#     suspects UP ~11%. Transfers to CT/CTE up from 99 on the low Sunday to
#     ~197/day. Alert verification improved to 91.1% by 12 Sep.
#     Because effort roughly held while cases moved +0.3%, the extra effort did
#     NOT uncover a hidden surge. That is evidence AGAINST an imminent break
#     upward in the REPORTED series, and it is why this run does not tilt the
#     median up despite Nord-Kivu.
#   * PoE/PoC report completeness "improved" 76.2% -> 90.6%, BUT PARTLY BY
#     DENOMINATOR SURGERY: the site count fell 142 -> 117 on 8 Sep when Bas-Uele,
#     the worst performer at 34.6%, was dropped from the table entirely. Under
#     the surface Sud-Kivu is stuck at 55.5% on all seven days and Haut-Uele
#     DETERIORATED 64.0% -> 54.5%. Do not read this as a real gain.
#   * NORD-KIVU IS IN A CAPACITY CRISIS. N-0121, verbatim: "342 patients sont
#     hospitalises, soit un taux d'occupation global en sursaturation (150,0%),
#     sans aucun lit disponible dans les CTE/CT de Butembo et Katwa" and "49 %
#     des patients pris en charge hors CTE". Three ambulance calls went unhonoured
#     for lack of beds at Katwa. Ituri, by contrast, sat at 46.9% occupancy - a
#     mismatch between where the beds are and where transmission is accelerating.
#   * THE HEALTH-ZONE DENOMINATOR CHANGED 151 -> 167 on 10 Sep (Sud Ubangi's 16
#     zones added). Affected zones went 61/151 (40.4%) -> 62/167 (37.1%): the
#     PERCENTAGE FELL WHILE THE NUMERATOR ROSE. Do not read that as improvement.
#     WHO/Africa CDC still print 61/151 and will catch up next issue.
#
# COMPOSITIONAL PROJECTION, re-weighted from this week's provincial structure,
# with Ituri held near its own 0.82-0.93 and Nord-Kivu's 1.297 damped toward
# 1.20/1.13/1.08/1.05 (the 1.88 of two weeks ago has already decayed once, and
# sustaining even 1.30 would put Nord-Kivu above 750/week by +4):
#   +1 ~602, +2 ~616, +3 ~625, +4 ~630, four-week increment ~2,473.
# With harder Nord-Kivu damping (1.15/1.08/1.04/1.02): ~588/586/579/572,
# increment ~2,325.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        # Base 588, factors 1.015, 1.015, 1.008, 1.002: a near-flat plateau
        # drifting gently up on the Nord-Kivu composition and settling ~610.
        # Four-week increment 2,426.
        # FIVE INDEPENDENT CROSS-CHECKS on that increment:
        #   * epiforecasts build 1739 Sunday-interpolated path:        ~2,610
        #   * the same, corrected for their +0.22 case over-prediction: ~2,400
        #   * flat-at-588 null:                                         2,352
        #   * eight-week mean of 572/week:                              2,290
        #   * compositional province-mix projection:            2,325 to 2,473
        #   The adopted path sits just above the flat null, below the raw model,
        #   and essentially ON the bias-corrected model - which is where a
        #   plateau read with a real but decelerating Nord-Kivu term belongs.
        # *** AGREEMENT WITH THE PUBLISHED MODEL, and this week it is the
        #     freshest anchor available. epiforecasts build results-1739
        #     (data cut 10 SEPTEMBER - it has seen all of week 36 and four days
        #     of week 37) gives Sunday-interpolated weekly-new medians of ~640,
        #     ~674, ~670 and ~626 for the weeks to 20/27 Sep and 4/11 Oct, with
        #     cumulatives ~7,933 / ~8,607 / ~9,277 / ~9,903. (Their published
        #     horizons are Thursdays at T+7/14/21/28 from a 10 Sep cut-off; the
        #     Sunday alignment is interpolation, and 11 Oct is beyond their
        #     longest horizon and is extrapolated.)
        #     THIS RUN SITS ~2% BELOW THEM AT +4 (9,700 vs ~9,903), AND THEIR
        #     OWN SCORING SAYS THAT IS THE RIGHT SIDE TO SIT ON: pooled across
        #     releases their confirmed-CASE stream has bias +0.22 (over-
        #     prediction) and their frozen-fit evaluation of the CURRENT code
        #     puts it at +0.37, stable across all four horizons. Their 90%
        #     coverage is 0.99-1.00 on every stream, i.e. their intervals are
        #     too wide, and they say so.
        #     Their national Rt has CROSSED 1: median 1.012 (30% CrI 0.99-1.10,
        #     90% 0.80-1.43), P(Rt>1) ~= 0.55, up from 0.969 on the 1 Sep build
        #     and from a 30% CrI of 0.94-1.07 on the 6 Sep build. Their growth
        #     rate is +0.0008/day (90% -0.017 to +0.030) and their doubling time
        #     is SIGN-INDETERMINATE - the interval straddles infinity. That is
        #     the arithmetic signature of a plateau, and it is why the median
        #     drifts up only ~1.5%/week rather than turning.
        "cases":  {1: 597, 2: 606, 3: 611, 4: 612},
        # deaths = 0.510/0.520/0.527/0.533 x same-week cases. Observed genuine
        # same-week ratios: wk31 0.476, wk32 0.499, wk33 0.569, wk34 0.536,
        # wk35 0.523, wk36 0.471, wk37 0.500. The four-week mean is 0.508 and the
        # path starts there and RISES gently, for one specific compositional
        # reason: Nord-Kivu's provincial CFR is 61.9% against Ituri's 45.6%, so
        # as Nord-Kivu's share of incidence grows the national death/case ratio
        # must drift up even with no change in either province's lethality.
        # FOR a lower ratio: national beds 1,366 at 6 Sep with 1,898 planned by
        # mid-September and 3,000 by end-October; cumulative recoveries 1,563 ->
        # 1,712 over the week; 25 active laboratories running at only ~14% of a
        # >3,180/day capacity, so testing is NOT the binding constraint; Ituri
        # aggregate occupancy only 46.9%.
        # AGAINST it, and why the ratio rises rather than reverting to week 36's
        # 0.471: NORD-KIVU RAN AT 130-150% BED OCCUPANCY WITH ZERO BEDS FREE IN
        # BUTEMBO AND KATWA AND 49% OF PATIENTS MANAGED OUTSIDE A CTE; the
        # COMMUNITY SHARE OF CONFIRMED DEATHS is 68.3% this week after 75.0% in
        # week 36 (WHO: the week-36 rise was "driven entirely by community
        # deaths", 171 -> 207 = +21.1%, while facility deaths fell 99 -> 69 =
        # -30.3%, and WHO calls the divergence "concerning"); Ituri left 176 of
        # 532 death alerts UNSWABBED in six days; and only 53.2% of investigated
        # suspects were isolated or transferred (WHO: "a substantial gap persists
        # between investigation and isolation or referral").
        # Implied cumulative CFR drifts 48.4% -> 48.6 -> 48.8 -> 49.1 -> 49.3%,
        # sitting inside epiforecasts build 1739's delay-corrected confirmed CFR
        # of 48.6% (90% CrI 43.5-54.5%) and its structural CFR of 47.8%
        # (37.3-59.0%). Their confirmed-DEATH stream has bias -0.40 (UNDER-
        # prediction) on both their pooled and frozen-fit scoring, so sitting
        # ABOVE their death path - as this run does at +2..+4 - is the indicated
        # correction.
        "deaths": {1: 304, 2: 315, 3: 322, 4: 326},
    },
}

# Multiplicative quantile factors on the weekly-new median.
# *** TIGHTENED AGAIN THIS RUN, ON MEASURED CALIBRATION, BUT LESS THAN THE RAW
#     ARITHMETIC WOULD LICENSE, BECAUSE THE ANCHOR ITSELF IS PART-IMPUTED.
#     Across all 32 resolved forecast/outcome pairs this series has produced, the
#     90% bands contained the outcome 32/32 (nominal 90%) and the 50% bands 23/32
#     = 71.9% (nominal 50%). Both remain too wide.
#     Three further pieces of evidence point the same way:
#       * The empirical +1 forecast-error log-sd over seven resolved runs is
#         0.212, implying a +1 90% band of x0.71-1.42 and a 50% band of
#         x0.87-1.15.
#       * A pure random walk fitted to the eight-week log steps gives sd 0.098,
#         implying a +1 90% band of only x0.85-1.17.
#       * epiforecasts' own one-week-ahead 90% PI is 440-919 around ~646, i.e.
#         x0.68-1.42, and their scoring records ~1.00 coverage at the 90% level
#         on every stream.
#     The bands below sit at the empirical forecast-error width at +1 rather than
#     at the (much tighter) random-walk width, and they are held ASYMMETRIC: the
#     identified tail risk is an uncontained Nord-Kivu, not a faster-than-expected
#     decline. +1 moves from x0.65-1.62 to x0.70-1.52.
#     THE IMPUTED SUNDAY IS WHY THIS IS NOT TIGHTENED FURTHER. The 2026-08-25 run
#     imputed a Sunday and its anchor proved 23 cases too high, which contaminated
#     that run's whole path. This run's imputation is corroborated to 0.26% by an
#     independent model, but one corroboration is not a measurement, and ~15 cases
#     of anchor uncertainty is ~2.5% of a weekly total.
WEEKLY_FACTORS = {
    1: {"lo90": 0.70, "lo50": 0.88, "hi50": 1.16, "hi90": 1.52},
    2: {"lo90": 0.60, "lo50": 0.84, "hi50": 1.23, "hi90": 1.80},
    3: {"lo90": 0.52, "lo50": 0.80, "hi50": 1.30, "hi90": 2.05},
    4: {"lo90": 0.46, "lo50": 0.77, "hi50": 1.37, "hi90": 2.28},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last
# weekly spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 2,426 -> cumulative 90% band 8,584-12,029.
# epiforecasts' 90% CrI for cumulative confirmed by 8 Oct is 8,634-11,825;
# extended to 11 Oct theirs would run roughly 8,750-12,300. This run is
# comparable at both ends, which is the right relationship to a model whose own
# scoring says its 90% intervals are too wide but whose central path is ~2%
# above this one.
INCREMENT_FACTORS = {
    1: {"lo90": 0.70, "lo50": 0.88, "hi50": 1.16, "hi90": 1.52},
    2: {"lo90": 0.64, "lo50": 0.86, "hi50": 1.20, "hi90": 1.68},
    3: {"lo90": 0.58, "lo50": 0.83, "hi50": 1.25, "hi90": 1.85},
    4: {"lo90": 0.54, "lo50": 0.81, "hi50": 1.29, "hi90": 1.96},
}

# No DISCRETE_COUNTS this run: the DRC is nowhere near a near-zero count process.

# ------------------------------------------------------------- turning points
# Regimes classified by the NET change at the end of +k versus now (endpoint, not
# the extreme touched; up-then-down => plateau).
# CURRENT DRC REGIME, unchanged from last run and now better evidenced: an
# OSCILLATING PLATEAU around 570-610 weekly-new, internally composed of a
# declining Ituri and a still-growing but decelerating Nord-Kivu. So
# `continued_trend` means THAT regime persisting - the central path above,
# holding within the observed oscillation band near 595-615; `reacceleration`
# means a net upward break, weekly incidence ending materially above the plateau
# band and rising; `peak_decline` means a decisive and sustained decline
# materially below the band; `plateau` means a substantial excursion that nets
# back to roughly flat, or the oscillation damping out into a settled level -
# the spec's up-then-down case.
#
# THE NET MOVEMENT THIS RUN IS SMALL AND IT IS FROM peak_decline TOWARD
# reacceleration. The evidence that moved:
# FOR reacceleration (strengthened):
#   * epiforecasts' national Rt has CROSSED 1 for the first time in three builds:
#     0.969 (1 Sep cut) -> 30% CrI 0.94-1.07 (6 Sep cut) -> median 1.012, 30% CrI
#     0.99-1.10 (10 Sep cut), P(Rt>1) ~= 0.55. Last week this run cited Rt<1 as
#     the leading peak_decline argument; it has reversed.
#   * NORD-KIVU IS STILL GROWING (factor 1.297) from a much larger base, in a
#     province at 130-150% bed occupancy with ZERO free beds in Butembo and Katwa
#     and 49% of patients managed outside a CTE. That is a mechanical
#     amplification pathway in the fastest-growing province.
#   * A SEVENTH PROVINCE, 1,200 km WEST. Sud-Ubangi (ZS Bulu, 10 Sep) proves
#     long-range internal dispersal along the Congo river corridor. INSP N-0121's
#     key messages now call to "Renforcer la preparation et reponse a la MVE-B
#     dans les provinces du Corridor fluvial et celles a risque."
#   * ONLY ~20% OF CASES ARE FOUND THROUGH LISTED CONTACTS AND ONLY 40% ARE EVER
#     LINKED TO A CHAIN (WHO IHR EC 2nd meeting report, assessment as of 12 Aug)
#     - i.e. 60% of confirmed cases have no known source. Contacts listed per
#     case 10.6-13 against a >=20 target; Africa CDC put the effective tracing
#     rate at 19%.
#   * IPC RINGS ARE BADLY UNDER-DELIVERED: 18 of 60 expected rings (30%)
#     activated in Ituri and 10 of 30 (33%) in Nord-Kivu; household
#     decontamination only 29% (6/21) in Nord-Kivu.
#   * ONLY 53.2% OF INVESTIGATED SUSPECTS WERE ISOLATED OR TRANSFERRED.
#   * A confirmed case escaped the CTE and remained at home (N-0121, 12 Sep);
#     community resistance blocked swabbing of 30 bodies in Ituri in week 36.
# FOR peak_decline (weakened but real):
#   * ITURI, still 78.0% of the epidemic, is declining FASTER than last week:
#     weekly factor 0.820 against 0.967, and -18.3% on WHO's 21-day comparison.
#   * WHO AFRO SitRep 17 records national 21-day declines of -5.3% cases and
#     -9.9% deaths, and 9 health zones with zero cases in the last 21 days.
#   * Bed capacity is on a genuine scale-up path: 1,366 -> 1,898 planned by
#     mid-September -> 3,000 by end-October; contact follow-up improved to 88-91%
#     and alert verification to 91.1%.
# AGAINST BOTH, and why `plateau` and `continued_trend` together still hold ~0.81
# at +1: WHO AFRO SitRep 17 disowns any directional reading in terms this run
# adopts wholesale - "The outbreak remains uncontrolled and increasingly
# heterogeneous, with improving trends in some areas occurring alongside
# continued transmission, geographic redistribution and the emergence of new
# hotspots" and "the seven-day moving average declining from its mid-August peak
# before rising again in early September". Heterogeneity between a shrinking
# epicentre and a growing periphery is arithmetically the most likely thing to
# net out flat, and the no-net-change null has now beaten every directional call
# this series has made while the two runs that declined to call a direction are
# the two most accurate.
# peak_decline is cut at +1 and +2 (0.05/0.08 -> 0.04/0.07) because the Rt<1
# evidence that justified it has reversed. reacceleration is raised at every
# horizon (0.13/0.16/0.18/0.19 -> 0.15/0.18/0.20/0.21).
# Death-side change is held <= case-side at the same horizon, per the spec. The
# lag is directly visible this week in the other direction from last: deaths rose
# 6.5% (276 -> 294) against cases' 0.3%, i.e. the death series is still working
# through week 36's case rise.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.15, 0.16, 0.04), 2: (0.18, 0.18, 0.07),
                   3: (0.20, 0.19, 0.10), 4: (0.21, 0.20, 0.13)},
        "deaths": {1: (0.12, 0.14, 0.03), 2: (0.15, 0.16, 0.05),
                   3: (0.17, 0.18, 0.08), 4: (0.19, 0.19, 0.11)},
    },
}

# -------------------------------------------------------------------- spread
# Cumulative probability of a BDBV outbreak in each neighbour over the next four
# weeks. Formal classifications in force, all re-verified:
#   * IHR EMERGENCY COMMITTEE: no third meeting. PHEIC maintained. The 24 Aug
#     temporary recommendations were retrieved VERBATIM this run (see NEIGHBOURS)
#     and the three tiers are unchanged: VERY HIGH - DRC; HIGH - the nine
#     land-border States Parties; LOW - all others, Kenya included. The EC also
#     states the outbreak "remains far from controlled".
#   * WHO risk assessment (SitRep 17 / DON617): DRC very high; land-border
#     neighbours high; rest of the African Region and globally low.
#   * WHO's Q3 2026 BVD-specific READINESS SCORES: Rwanda 94%, Zambia 70%,
#     South Sudan 65%, Angola 64%, Tanzania 53%, Republic of the Congo 50%,
#     CAR 38%; NO DATA for Burundi or Kenya. These are SELF-assessments and the
#     composite gap indicator carries only 'moderate' confidence.
#   * ECDC risk to the EU/EEA unchanged: low for people in affected areas, very
#     low for people living in the EU/EEA.
# NO per-country numeric probability exists in any published document for the
# four-week horizon, so the numbers below are this run's.
#
# *** THE BASE RATE IS THE DOMINANT INPUT, AND IT IS BRUTAL. Across every
#     previous eastern-DRC Ebola outbreak, THE ONLY NEIGHBOUR EVER TO HAVE
#     RECEIVED A CONFIRMED EXPORT IS UGANDA:
#       Kivu 2018-2020 (3,470 cases, 22 months): Uganda 4 confirmed cases in two
#         events (Jun and Aug 2019), both in Kasese, no sustained onward
#         transmission. ZERO in South Sudan, Rwanda, Burundi, Tanzania - South
#         Sudan ran 107 alerts over 16 months and tested 51, all negative.
#       DRC flare-ups 2021-2022: zero exports.
#       Uganda SVD 2022 (164 cases): zero exports, despite a "high" WHO rating.
#       DRC BDBV 2026: Uganda 20 confirmed + 1 probable, declared within 24 hours
#         of the DRC declaration - i.e. at DAY 0, not month 10.
#     South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, CAR and the
#     Republic of the Congo have a COMBINED RECORD OF ZERO confirmed importations
#     across all of these. And in THIS outbreak, nothing has been exported to any
#     neighbour in the ~4 months since Uganda, while the outbreak grew ~10x.
#     THAT IS WHY THE NON-UGANDA NUMBERS ARE SMALL AND WHY ANY_NEIGHBOUR AT +4
#     COMES DOWN FROM 0.38 TO 0.36 DESPITE A SEVENTH PROVINCE.
#     The Chamla et al. model (Lancet ID, 25 Jun) gave 12-week importation
#     probabilities of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6%, Burundi
#     2.0% from a June anchor; its window expired ~2 Sep with Uganda realised and
#     SOUTH SUDAN NOT. Its DRC case projection was also ~990 by 24 June against
#     an actual of ~3,000. Treated as directional, not numeric.
#
# WHAT MOVED THIS RUN:
#   * UGANDA UP (0.03/0.05/0.08/0.10 -> 0.04/0.07/0.09/0.12). Nord-Kivu, the
#     fastest-growing province, fronts the Mpondwe/Kasindi corridor - the busiest
#     DRC-Uganda crossing - and Katwa, Butembo and Beni are exactly the resurgent
#     zones. Uganda's own surveillance has published NOTHING for 49 days, so both
#     its detection AND its reporting are unobservable. A realized precedent plus
#     a surging adjacent province plus a dark dashboard is the highest-risk
#     combination in the set.
#   * REPUBLIC OF THE CONGO UP (0.01/0.02/0.03/0.04 -> 0.01/0.02/0.03/0.04 at the
#     short end but the reasoning changed, and +4 stays 0.04 only because the
#     base rate is zero): Sud-Ubangi fronts the Ubangi river border with RoC, and
#     INSP itself now flags the "Corridor fluvial". Readiness 50% and NO evidence
#     of in-country BDBV PCR was found.
#   * CAR roughly held: lowest readiness in the set (38%), and Sud-Ubangi adds a
#     second exposure face to its existing Bas-Uele/Haut-Uele frontier - but
#     those border provinces carry ~1 case/week between them.
#   * RWANDA held: Goma-Gisenyi is very high volume and Nord-Kivu is surging, but
#     Rwanda has the region's highest readiness score (94%), prior Marburg
#     experience, and is denying entry to travellers who transited DRC in the
#     prior 30 days (which is explicitly CONTRARY to the IHR EC's temporary
#     recommendations, but does cut importation risk).
#
# *** A DISAGREEMENT BETWEEN THIS RUN'S OWN SOURCES, RESOLVED AND RECORDED.
#     The Sud-Ubangi index case had a travel history through RWANDA AND UGANDA.
#     One reading (press-derived) dates that transit to late August / early
#     September and treats it as a live exposure event in two neighbours. The
#     PRIMARY source does not support that: INSP N-0119, verbatim, "Il s'agit
#     d'un sujet age de 23 ans, de sexe masculin, qui est parti de la province du
#     Sud-Kivu depuis le 10 juillet 2026." A journey begun 10 July and ending in
#     death ~8 September puts the foreign legs ~2 months before death, far
#     outside the 6-13 day incubation window, and symptom onset was in Kisangani
#     (Tshopo) on the LAST DRC leg - so the infection was almost certainly
#     acquired in Ituri or Tshopo, after any Rwanda/Uganda transit. No Rwandan or
#     Ugandan alert has been published. TREATED AS A DEMONSTRATION THAT
#     UNDETECTED MULTI-COUNTRY TRANSIT IS POSSIBLE - a modest general uplift -
#     RATHER THAN AS A LIVE EXPOSURE IN EITHER COUNTRY.
#
# *** CORRECTION TO THE PRIOR RUNS' DISAGREEMENT REGISTER. Earlier runs recorded
#     that "WHO's readiness list of nine countries INCLUDES Kenya and EXCLUDES
#     Burundi". That is half wrong. The WHO/IHR-EC readiness list INCLUDES
#     Burundi and EXCLUDES UGANDA; its construction rule is stated explicitly -
#     "States Parties considered in this assessment are those sharing land
#     borders with the DRC, as well as with Uganda" - which is why Kenya is in
#     and Uganda is out. Burundi is LISTED BUT UNMEASURED: WHO states "There are
#     no data available for Burundi and Kenya." Four non-identical official lists
#     are now in circulation (IHR EC high tier; IHR EC readiness-gap indicator;
#     WHO AFRO high-priority countries; Africa CDC elevated-risk). They are
#     reported side by side in the methods document and NOT reconciled. Africa
#     CDC's current list still excludes Uganda (which it treats as an AFFECTED
#     country funded separately) and has DROPPED the Republic of the Congo since
#     its 23 May version.
SPREAD = {
    #                            imported_case                  local_transmission
    "Uganda":                   ({1: .04, 2: .07, 3: .09, 4: .12},
                                 {1: .01, 2: .02, 3: .03, 4: .04}),
    "South Sudan":              ({1: .02, 2: .03, 3: .05, 4: .06},
                                 {1: .01, 2: .01, 3: .02, 4: .03}),
    "Central African Republic": ({1: .02, 2: .03, 3: .04, 4: .06},
                                 {1: .01, 2: .02, 3: .02, 4: .03}),
    "Rwanda":                   ({1: .02, 2: .03, 3: .04, 4: .06},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Republic of the Congo":    ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Burundi":                  ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .01, 4: .02}),
    "Tanzania":                 ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Zambia":                   ({1: .01, 2: .01, 3: .01, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Angola":                   ({1: .01, 2: .01, 3: .01, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
}

# -------------------------------------------------------------- underreporting
# ONE reporting-rate distribution per country x metric; underreporting_rate and
# underreporting_factor are exact transforms carried through the SAME quantiles.
# Both transforms are monotone DECREASING, so the quantiles flip.
#
# *** THE CASE REPORTING RATE IS REVISED UP THIS RUN, 0.320 -> 0.390, AND THE
#     MOVE IS MODEL-LED RATHER THAN FIELD-LED. THAT IS STATED PLAINLY BECAUSE IT
#     IS THE WEAKEST-EVIDENCED CHANGE IN THIS RUN.
# The estimate set, with vintages, because the vintages are doing the work:
#   WHO IHR EC, "true size ... 3 to 4 times larger"       rr 0.25-0.33  (12 Aug)
#   Africa CDC, "detecting just 30 to 40%"                rr 0.30-0.40  (20 Aug)
#   Africa CDC, "over 10,000 to 15,000" vs 5,458 reported rr 0.36-0.55  (20 Aug)
#     - internally inconsistent with its own line above; recorded, not reconciled
#   epiforecasts build 1739, infections 1.5-3.0x reported rr 0.33-0.66, med 0.49
#                                                                       (10 Sep)
#   epiforecasts onset-triangle ascertainment             rr 0.29-0.58, med ~0.43
# The two agency figures are both ~4 weeks old and NEITHER HAS BEEN RESTATED in
# September. The only estimate with a current data cut is the model's, and it is
# materially higher. Since 12 August the response has gone from ~19 to 25 labs,
# alert verification has reached 91.1%, contact follow-up 88-91%, and PoE
# completeness 90.6%.
# THE ADOPTED MEDIAN OF 0.390 SITS BELOW THE MODEL'S 0.49 because the field
# indicators do not endorse the model:
#   * 170 OF 514 NEW CONFIRMED CASES IN WEEK 37 - 33.1% - WERE DETECTED ONLY AS
#     POST-MORTEM CORPSE SWABS. A system finding a third of its cases dead is by
#     construction missing survivors in the same chains.
#   * 60% OF CONFIRMED CASES ARE NEVER LINKED TO A TRANSMISSION CHAIN and only
#     ~20% arise from listed contacts (WHO IHR EC).
#   * ~50% of investigated suspects are never isolated or transferred.
#   * ITURI LEFT 176 OF 532 DEATH ALERTS UNSWABBED IN SIX DAYS (66.9% coverage),
#     explicitly "faute d'intrants et d'equipes"; three corpses crossed control
#     points unswabbed on 12 Sep alone. An unswabbed community death is
#     PERMANENTLY lost, not late.
#   * NORD-KIVU RAN >30% TEST POSITIVITY ON 136-157 SAMPLES/DAY - the rationed-
#     testing signature - in the province that is growing, against Ituri's ~14.7%
#     on ~280/day.
#   * DRC COUNTS ZERO PROBABLE CASES NATIONALLY. This is a first-order structural
#     undercount: probables were ~4.5% of the 2018-20 DRC outbreak and confirmed
#     cases were only ~53% of the West African total. DRC's unswabbed community
#     deaths are not downgraded to "probable" - they are not counted at all.
#   * Health-service use has fallen >40% in some transmission areas; ~1m IDPs in
#     Ituri; "some affected areas remain outside government control" (WHO IHR EC,
#     which also states the geographic mapping "likely understates the real
#     extent of the spread").
#   * The Sud-Ubangi case is proof-of-existence of a chain invisible for two
#     months across 1,200 km.
#
# *** THE INFLATED-CFR ARGUMENT IS DOWNGRADED, NOT DROPPED. WHO DON617 gives the
#     historical benchmark as 30% (2007 Uganda) and 50% (2012 DRC), so 48.3% is
#     INSIDE the historical range and no agency flags it as anomalous. Worse for
#     the naive reading, the CFR ROSE from ~18.5% (10 Jun) to ~46% (12 Aug) as
#     DEATH ascertainment improved - the IHR EC says the early low CFR was
#     because "the numerator did not include several deaths among persons under
#     investigation". What survives is the SUBGROUP evidence, which is cleaner:
#     health workers, the best-ascertained cohort in the outbreak, show a CFR of
#     28.1% (47/167), and in-facility outcomes run ~28-35%. WHERE ASCERTAINMENT
#     IS GOOD, THE CFR IS HISTORICAL. The 48.3% is close to the true CFR of the
#     population surveillance actually touches - a population enriched for the
#     dead and depleted of those who recovered without presenting.
# DEATHS: adopted median 0.620, up from 0.415. WHO IHR EC states deaths are "a
# more reliable indicator ... given higher relative ascertainment of fatal
# outcomes", and its case-based Rt of 1.24 against a mortality-based Rt of 1.55
# quantifies the case stream losing ground to the death stream. epiforecasts'
# `death_ascertainment` posterior is 0.767-0.946 (median ~0.886) on the suspected-
# death stream; the measured Ituri swab-gap channel alone implies ~0.82, and
# deaths that never generate an alert push it below that.
#   *** THE MODEL DISAGREES WITH WHO ON THE RATIO AND THE DISAGREEMENT IS CARRIED
#       OPENLY. epiforecasts' structural (infection) CFR of 47.8% is essentially
#       equal to its delay-corrected confirmed CFR of 48.6%, which IMPLIES CASE
#       AND DEATH ASCERTAINMENT ARE APPROXIMATELY EQUAL (~0.50 each). This run
#       adopts a ratio of 1.59x (0.620/0.390) rather than the model's ~1.0 or the
#       2-3x that WHO's language might suggest, weighting the field evidence on
#       cases and the subgroup CFRs above the model's CFR posterior.
# IMPLIED TRUE BURDEN at the anchor: cases 7,274/0.390 = ~18,650; deaths
# 3,520/0.620 = ~5,680; IMPLIED TRUE CFR ~30.4% - squarely inside the historical
# BDBV band and consistent with the health-worker CFR of 28.1% and the in-facility
# 28-35%. That coherence is the main reason to prefer this pair over one that
# reproduces the model's ~48% structural CFR.
#   TENSION DISCLOSED: 30.4% sits BELOW epiforecasts' structural CFR of 47.8%
#   (90% 37.3-59.0%), i.e. outside its 90% interval. The prior runs carried the
#   same tension in the same direction. It is the direct consequence of weighting
#   the subgroup CFRs and the post-mortem-detection share above the model.
# NO SEROSURVEY EXISTS for BDBV 2026 in any searched source. There is no
# independent, non-surveillance measurement of true burden anywhere, so every
# number here is a triangulation of surveillance-derived signals.
# The spec's "Uganda <= DRC" constraint is moot - Uganda is not in COUNTRIES -
# but the underlying logic is unchanged: Uganda's closed outbreak (20 cases,
# CFR 10-14%, intensively traced) found mild cases that DRC's does not.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.245, 0.320, 0.390, 0.470, 0.615),
        "deaths": (0.410, 0.535, 0.620, 0.715, 0.855),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual notified total already reported after k
# further weeks. Cohort = epi week 37 (7-13 Sep).
#
# THE TWO-BASIS TRAP, restated once more because it is the easiest thing in this
# deliverable to get wrong, and the two quantities still differ ~4x at k=0:
#   (a) REPORT-DATE BASIS. The national confirmed count for a week, as published.
#       On this basis right-truncation of a COMPLETED week is ~ZERO: 20
#       consecutive days across weeks 35-37 in which every daily delta equals
#       that SitRep's own stated 24h count, and cases are counted on the day the
#       PCR result lands (on 12 Sep, Ituri 44 cases <-> 44 lab positives,
#       Nord-Kivu 37 <-> 37, Haut-Uele 3 <-> 3, Tshopo 3 <-> 3).
#       *** AND THIS IS WHY IT LOOKS THAT WAY: WHO DON617 CONFIRMS BACKFILL IS
#           LIVE BUT ENTERS AS *NEW* CASES ON THE ENTRY DATE - "reconciliation of
#           previously unreported data" is listed among the drivers of an
#           additional 963 confirmed cases. Late cases inflate LATER weeks and
#           never revise the truncated one. Zero revision is a COUNTING
#           CONVENTION, not an absence of delay.
#   (b) OCCURRENCE (SYMPTOM-ONSET) BASIS.
#   THE DELIVERABLE ASKS FOR THE FRACTION OF THE WEEK'S *TRUE* CASES, so the
#   profile below is on the occurrence basis, composed with the permanent
#   reporting rate. Reading (a) as (b) would understate right-truncation ~4x.
#
# THE OPERATIVE TRUNCATION TODAY IS PUBLICATION LAG, AND IT IS LENGTHENING.
# Post timestamp minus reporting date: N-0113 +1d, N-0114 +2d, N-0115 +1d,
# N-0116 +2d, N-0117 +1d, N-0118 +2d, N-0119 +1d, N-0120 +3d, N-0121 +2d, and
# N-0122 (13 Sep) still absent at +2d and counting. N-0120 and N-0121 were
# uploaded in the same four minutes on 14 Sep - batched, not daily. ~14% of week
# 37's REPORTED count is missing right now and essentially all of it resolves
# within days; that is the imputation handled in the anchor, not epidemiology.
#
# THE PROFILE, from the only published delay quantities for this outbreak
# (epiforecasts build 1739): share of eventual reports arriving within 7 days of
# onset = 0.487-0.620 (90% CrI), median ~0.554, built on onset->report mean
# ~2.9d (Gamma, near-exponential tail) plus report->lab-receipt mean ~3.6d, i.e.
# onset->confirmation ~6.5d mean with a heavy tail. Composed forward:
#     k=0  ~0.55   k=1  ~0.83   k=2  ~0.93   k=3  ~0.965   k=4  ~0.98
#   TWO CAUTIONS, both disclosed rather than smoothed away. (i) INSP's onset-basis
#   chart returned at N-0115 (it had switched to notification date at N-0110) but
#   now shows only a ROLLING 21 DAYS with NO cumulative n, where it once printed
#   "n = 4,763" - so the triangle's LEVEL is no longer measurable and the profile
#   above is the model's fitted SHAPE, not a measurement of week 37's cohort.
#   (ii) The model's 7-day share has moved 0.37 -> 0.53 -> 0.55 across three
#   builds, and the FIRST of those moves was driven by a methodology change (a
#   shared per-scan level error added to the reporting triangle), not by data.
#   Followed partway, not fully, and the `late` bands stay wide because of it.
# CONSTRAINT DISCLOSED, unchanged: the build composes still[k] = 1 - trunc[k]*rr,
# which ties still_unreported_+4 to the permanent undercount 1-rr.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.550, 1: 0.830, 2: 0.930, 3: 0.965, 4: 0.982},
        "deaths": {0: 0.480, 1: 0.790, 2: 0.905, 3: 0.950, 4: 0.978},
    },
}

# DEATHS ARE SLOWER THAN CASES AT EVERY HORIZON, and this run has the first
# directly observed mechanism for it rather than an assumption: the EDS (safe
# burial) alert tables explicitly carry "reports de la veille" - Nord-Kivu
# carried 22 previous-day bodies on 7 Sep, 24 on 11 Sep and 21 on 12 Sep, i.e.
# 35-45% of some days' workload is yesterday's. Ituri carried 3, 7 and 13. There
# is NO corresponding queue in the case channel. Against that, in-facility deaths
# confirm same-day and deaths tracked cases closely in week 37, so the gap is
# held no wider than last run.
#   NOTE, correcting a prior run's reading: Ituri's growing "A ventiler" block
#   (378 -> 436 deaths, 17.0% of Ituri's confirmed deaths) is NOT missing deaths.
#   The source footnote is explicit - these are CTE deaths awaiting classification
#   BY HEALTH ZONE, already inside the national total. It is a data-processing
#   backlog, and it belongs in the geographic-resolution caveat, not here.
#
# The measured own-cut-off spread across triangle vintages remains wide, and the
# freeze-then-jump revision pattern means an individual +k increment is not just
# uncertain in size but frequently ZERO followed by a large catch-up. A wide,
# right-skewed band on each incremental leg is the honest representation, and the
# `late` factors are left unchanged rather than tightened.
# The `u0` band is re-derived for this run's inputs: u0 = 1 - trunc[0]*rr, so for
# cases the pessimistic corner (trunc[0] ~0.49, rr ~0.245) gives ~0.880 and the
# optimistic corner (trunc[0] ~0.62, rr ~0.615) gives ~0.619. Factors of 0.79 and
# 1.12 on a median of 0.786 reproduce that range without clipping at 1.000 - a
# stated 1.000 would assert that NONE of week 37's true cases is yet reported,
# which the 588 already notified flatly contradict.
LATE_FACTORS = {
    "u0":    {"lo90": 0.78, "lo50": 0.90, "hi50": 1.07, "hi90": 1.14},
    "late":  {1: {"lo90": 0.24, "lo50": 0.60, "hi50": 1.45, "hi90": 2.20},
              2: {"lo90": 0.15, "lo50": 0.50, "hi50": 1.60, "hi90": 2.80},
              3: {"lo90": 0.12, "lo50": 0.45, "hi50": 1.70, "hi90": 3.20},
              4: {"lo90": 0.10, "lo50": 0.42, "hi50": 1.80, "hi90": 3.50}},
    "still": {1: {"lo90": 0.74, "lo50": 0.90, "hi50": 1.09, "hi90": 1.22},
              2: {"lo90": 0.73, "lo50": 0.89, "hi50": 1.10, "hi90": 1.24},
              3: {"lo90": 0.72, "lo50": 0.89, "hi50": 1.11, "hi90": 1.25},
              4: {"lo90": 0.71, "lo50": 0.88, "hi50": 1.12, "hi90": 1.27}},
}

CFR_BANDS = {
    "Democratic Republic of the Congo": (0.30, 0.60),
}

# ---------------------------------------------------- pharmaceutical status
# Per the spec, no pharmaceutical-driven decline is assumed. This run VERIFIES
# rather than assumes it, and the verification is now EXPLICIT IN WHO'S OWN
# GOVERNANCE RECORD rather than inferred.
#   * *** SAGE HAS RULED. WHO AFRO SitRep 17 and DON617, verbatim and identically:
#     "following a review of additional evidence on 19 August 2026, the WHO
#     Strategic Advisory Group of Experts on Immunization (SAGE) concluded that
#     available evidence remains insufficient to support the programmatic use of
#     Ervebo(R) for the prevention of BVD, and that its efficacy against BVD in
#     humans REMAINS UNKNOWN. WHO therefore recommends that Ervebo(R) be used for
#     BVD ONLY WITHIN THE CONTEXT OF A RESEARCH PROTOCOL." Ervebo is rVSV-ZEBOV,
#     i.e. a ZAIRE ebolavirus vaccine.
#   * *** UPTAKE IS TRIVIAL AND IS NOT WHERE THE EPIDEMIC IS. 2,007 people
#     vaccinated in total by 6 Sep, against 7,274 cases: Makiso-Kisangani 1,083,
#     Mangobo 195, Kabondo 156, Bafwasende 55 (Tshopo); Buta 498 (Bas-Uele);
#     AND GOMBE, ITURI: TWENTY PEOPLE. Ituri holds 78% of the epidemic and had
#     vaccinated 20 people. INSP N-0120 puts the Ituri campaign start at
#     15 September - i.e. today, the forecast date, with a 10-14 day immunity
#     ramp and a ~6.5 day onset-to-confirmation delay behind it.
#     The programme is also breaking down where it exists: Bas-Uele has been in
#     ERVEBO STOCK RUPTURE at Buta with vaccination SUSPENDED in every SitRep
#     6-12 Sep; Tshopo has 2,153 of 11,703 targeted (18.4%) with 4,500 doses
#     received against 11,000 requested, the Bafwasende site never activated, and
#     by 11 Sep "Faible adhesion des PPL a la vaccination".
#     No ring vaccination of contacts is described anywhere - PPL/TPL (frontline
#     worker) targeting only.
#   * THERAPEUTICS ARE ALL INVESTIGATIONAL WITH NO EFFICACY READOUT. PARTNERS
#     (MBP134 + remdesivir, WHO-sponsored, target 700-1,000, >300 enrolled in
#     five Ituri facilities) has "no interim efficacy results reported to date".
#     EBO-PEP (obeldesivir PEP, target 998) plans its interim analysis at 50%
#     recruitment, not yet reached. Haut-Uele began "l'adjonction d'une nouvelle
#     molecule" at the Isiro CTE with INRB on 12 Sep - unnamed, unregistered.
#   * THE LICENSED ZAIRE mAbs ARE ABSENT FROM EVERY DOCUMENT. Neither Inmazeb
#     (REGN-EB3) nor Ebanga (ansuvimab) is mentioned by WHO, Africa CDC or ECDC
#     this week, consistent with their being ZEBOV-specific. No agency proposes
#     using them.
#   * PHASE 3 EFFICACY TRIALS REMAIN OUT OF THE WINDOW. Oxford ChAdOx1 and
#     Moderna mRNA candidates are in PHASE 1; initial Oxford results are expected
#     "by the end of September". That is an INFORMATION event inside the window,
#     not an epidemiological one.
#   * ECDC CDTR37, verbatim: "Unlike Orthoebolavirus zairense, there are
#     currently no licenced vaccines or specific treatments for Bundibugyo virus
#     disease." WHO DON617: "no approved vaccines or specific treatments
#     currently exist for BVD."
# CONCLUSION: the pharmaceutical contribution to incidence over the next four
# weeks is effectively ZERO. Any decline inside the window must come from
# isolation, contact tracing, safe burials, IPC rings and community engagement -
# every one of which is currently measured below target.
