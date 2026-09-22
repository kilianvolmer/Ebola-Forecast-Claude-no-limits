"""BDBV forecast run parameters - forecast_date 2026-09-22.

Full reasoning and provenance: forecasts/all/methods/2026-09-22.md.

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Epi week 38
= Mon 14 Sep - Sun 20 Sep 2026. Re-verified this run against INSP SitReps
N-0122..N-0128, fetched as PDFs from insp.cd and parsed individually.

*** HEADLINE 1: LAST RUN'S IMPUTED SUNDAY IS NOW RESOLVED, AND IT OVERSHOT.
    SitRep N-0122 (13 September) DID NOT EXIST at the 2026-09-15 forecast date -
    that run verified its absence four ways and imputed Sunday 13 Sep from a
    measured day-of-week profile as 74 cases / 45 deaths, giving an anchor of
    7,274 / 3,520 and a week-37 total of 588 / 294.
    N-0122 was uploaded 2026-09-15T07:35:06Z, hours after that run, and states
    58 new cases / 35 new deaths, cumulative 7,258 / 3,510.
      imputed  74 / 45  ->  anchor 7,274 / 3,520  ->  week 37 = 588 / 294
      TRUE     58 / 35  ->  anchor 7,258 / 3,510  ->  week 37 = 572 / 284
    The imputation was +16 cases (+2.8%) and +10 deaths (+3.5%) too high. That is
    the SECOND CONSECUTIVE OVERSHOOT of the day-of-week method (the 2026-08-25
    run's was 23 cases too high). The method is retained - it is the only one
    available - but it is shaded down this run and the reason is recorded.
    The corrected week 37 of 572/284 is what this run chains from. Note the
    2026-09-15 run's +1 forecast of 597 cases against a TRUE 572 is a ratio of
    0.958, still its second-best +1, and 304 deaths against 284 = 0.934.

*** HEADLINE 2: WEEK 38 BREAKS BELOW THE PLATEAU BAND FOR THE FIRST TIME.
    Nine weekly values now read 567, 540, 579, 640, 563, 516, 586, 572, 469.
    Week 38's 469 is 9.1% below the previous eight-week MINIMUM of 516 and 16%
    below the eight-week mean of 558. The Mon-Sat like-for-like comparison, which
    is immune to the Sunday imputation, is 514 -> 414 = x0.806 on cases and
    249 -> 189 = x0.759 on deaths. After eight weeks in which the no-net-change
    null beat every directional call, the plateau has ended.

*** HEADLINE 3: THE DECLINE IS REAL, NOT A DETECTION ARTEFACT, AND THE
    DECISIVE EVIDENCE IS NORD-KIVU'S TEST POSITIVITY.
    Nord-Kivu positivity ran ABOVE 30% in week 37 on 136-157 samples/day - the
    rationed-testing signature. In week 38 it ran at 13.0% on a HELD sample
    volume of ~155/day (931 samples, 121 positives over six days):
      14 Sep 21/151 = 13.9%   15 Sep 21/160 = 13.1%   16 Sep 27/217 = 12.4%
      17 Sep 20/171 = 11.7%   18 Sep 18/116 = 15.5%   19 Sep 14/116 = 12.1%
    Positivity more than halving while sample volume holds is the cleanest
    available signal of a genuine fall in incidence, and it cannot be produced by
    a reporting artefact. Four independent corroborations, all in the same
    direction:
      * ALERTS AND SUSPECTS ROSE ~22% WHILE CONFIRMED CASES FELL ~19%.
        13 Sep: 1,965 alerts, 89.9% verified, 351 validated suspects, 189 referred.
        19 Sep: 2,399 alerts, 88.9% verified, 427 validated suspects, 417
        investigated (97.7%), 179 transferred. Detection effort went UP.
      * COMMUNITY SHARE OF CONFIRMED DEATHS FELL AGAIN: 75.0% (wk36) -> 68.3%
        (wk37) -> 60.3% (wk38, 114/189). More cases are being found alive.
      * POST-MORTEM-ONLY DETECTION FELL: 33.1% of week 37's confirmed cases were
        found only as corpse swabs, against 27.5% (114/414) in week 38.
      * ITURI'S DEATH-ALERT SWAB COVERAGE RECOVERED from 66.9% (176 of 532
        unswabbed last week, "faute d'intrants et d'equipes") to 82.0-92.4%.

*** HEADLINE 4: BUT THE DECLINE IS ENTIRELY NORD-KIVU. ITURI IS FLAT, AND
    ITURI IS 61.5% OF THE EPIDEMIC. This is the single biggest reason the
    central path declines only gently rather than extrapolating x0.82.
    Six-day like-for-like, week 37 -> week 38:
      Ituri      250 -> 254   x1.016   FLAT
      Nord-Kivu  230 -> 121   x0.526   COLLAPSE
    AND ITURI'S OWN LAB SIGNAL POINTS THE OTHER WAY: its positivity ROSE from
    20.9% (13 Sep, 211 samples) to 23.1% over week 38 while its sample volume
    FELL ~13% to a mean of 183/day. A flat count on contracting testing with
    rising positivity is consistent with a flat-to-rising true incidence whose
    measurement is capacity-pinned. Ituri is the upside risk in this forecast.

*** HEADLINE 5: THE ANCHOR IS INDEPENDENTLY CONFIRMED TWICE OVER, TO THE DIGIT.
    This is the most heavily externally cross-validated anchor in the series.
      * WHO AFRO Weekly External Situation Report 18, "Data as of 13 September
        2026", gives DRC 7,258 confirmed / 3,510 deaths, CFR 48.4%, AND a
        weekly-new of 572 / 284 in its country table - EXACTLY reproducing this
        run's corrected week 37, including the correction. It also reproduces
        27,905 contacts under follow-up and 905 active cases in isolation, both
        matching the INSP figure for the same day. Its country table settles the
        affected set: DRC "Active", Uganda "Ended" (20 confirmed + 1 probable,
        0 new in 7 days), France "Ended". GERMANY HAS NO ROW.
        NOTE FOR FUTURE RUNS: SitRep 18 is NOT on ReliefWeb and does NOT appear
        in the afro.who.int global publications search. It is reachable only via
        the DRC country publications listing:
          https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-3
        SitRep 19 (data to 20 Sep) is not published as of this forecast date.
      * ECDC's live page (updated 21 Sep 14:35, data to 19 Sep) gives 7,672 /
        3,699 and a seven-province table that matches the INSP provincial
        breakdown DIGIT FOR DIGIT on both metrics: Ituri 5,913/2,703,
        Nord-Kivu 1,402/850, Haut-Uele 307/126, Tshopo 39/14, Sud-Kivu 3/1,
        Bas-Uele 7/4, Sud-Ubangi 1/1. It also carries 886 hospitalised, 1,879
        recovered and 79.9% contact follow-up - all matching N-0128.
    Only the imputed Sunday is uncorroborated, and no publisher has 20 Sep data.

CALENDAR TRAP, unchanged and still live: ECDC's CDTR uses Saturday-Friday weeks
and its title week label does not match its data cut-off. Never align by label.
SITREP NUMBERING: key on the PDF's own `Date de rapportage`, never the filename
or the post title, both of which have drifted and duplicated before. This week
filename, title and reporting date agreed for N-0122..N-0128.
  ENUMERATION RECIPE, far more reliable than the site's news listing:
    https://insp.cd/wp-json/wp/v2/media?per_page=60&orderby=date&order=desc&media_type=application
    https://insp.cd/wp-json/wp/v2/posts?per_page=30&orderby=date&order=desc
"""

from datetime import date

FORECAST_DATE = date(2026, 9, 22)
ANCHOR_DATE = date(2026, 9, 20)         # end of epi week 38
CURRENT_WEEK_ENDING = date(2026, 9, 20)
HORIZON_DATES = [date(2026, 9, 27), date(2026, 10, 4),
                 date(2026, 10, 11), date(2026, 10, 18)]

# ---------------------------------------------------------------- affected set
# DRC ALONE, unchanged for the fourth run running. See the methods document for
# the full source table. Germany (2) and France (1) are medevac/counting
# artefacts - WHO folds the German-treated patients into the DRC total because
# they were diagnosed in DRC - and the spec excludes recovered medevac-only
# cases explicitly. Uganda's outbreak is closed (20 confirmed + 1 probable,
# 2 deaths + 1 probable death).
#   *** CORRECTION TO THE PRIOR RUNS' DISAGREEMENT REGISTER, AND IT LARGELY
#       DISSOLVES THE DISAGREEMENT. Prior runs recorded a four-way unreconciled
#       split on Uganda's end date and attributed "28 July" to Africa CDC. That
#       attribution is WRONG: Africa CDC's article is dated 27 August and merely
#       DESCRIBES Uganda's own 28 July announcement. The true picture is:
#         28 Jul  UGANDA'S OWN self-declaration, on the explicitly non-standard
#                 rationale of counting 42 days from the last LOCALLY TRANSMITTED
#                 case's discharge (16 June) rather than the last IMPORTED case's
#                 (16 July).
#         27 Aug  THE WHO DATE, carried identically by WHO DON616 ("As of
#                 27 August, the 42-day enhanced monitoring period ... has been
#                 completed in both France and Uganda"), the WHO AFRO news item,
#                 the Africa CDC news item, and ECDC CDTR38's BODY TEXT.
#         25 Aug  ECDC's live page and CDTR38 EXECUTIVE SUMMARY - contradicted by
#                 ECDC's own body text in the same document. An ECDC data-entry
#                 error, not a substantive disagreement.
#       27 AUGUST IS USED, and it is now WHO-attested rather than contested.
#   *** CORRECTION: THE IHR EMERGENCY COMMITTEE'S SECOND MEETING WAS 18 AUGUST,
#       NOT 24 AUGUST. Prior runs conflated the meeting with the publication of
#       its temporary recommendations. WHO's EC group page lists exactly two
#       meetings - 19 May 2026 (recommendations issued 22 May) and 18 August 2026
#       (recommendations issued 24 August, meeting report published 28 August).
#       Both WHO AFRO SitRep 17 and 18 say "convened on 18 August 2026". There is
#       no contradiction; there were two different events. NO THIRD MEETING has
#       occurred as of this forecast date, the PHEIC remains in force, and the
#       risk tiers are unchanged (DRC very high / land-border neighbours high /
#       rest of Africa and globally low) across DON617, SitRep 17 and SitRep 18.
#   EVIDENCE-QUALITY CAVEAT ON UGANDA, carried into the spread section and now
#   in its ninth week: Uganda's official EVD dashboard (evd-daily.health.go.ug)
#   has published nothing since 28 July 2026. Uganda self-declared "Ebola free"
#   on an explicitly NON-STANDARD rationale (42 days from the last LOCALLY
#   TRANSMITTED case's discharge on 16 June, where WHO counted from the last
#   IMPORTED case's discharge on 16 July), ~30 days before WHO's clock ran out,
#   AND STOPPED PUBLISHING ON THE SAME DAY. Uganda's clean sheet is ATTESTED BY
#   WHO, not evidenced by Uganda. Its detection and its reporting are both
#   unobservable.
COUNTRIES = ["Democratic Republic of the Congo"]

# The DRC's nine land neighbours, i.e. the spec's set minus the affected set.
# Unchanged. Ordered by this run's assessed importation risk, highest first.
# Kenya remains OUT - no DRC land border. The IHR Emergency Committee's 24 Aug
# temporary recommendations settle it: the HIGH tier is EXACTLY these nine.
#   CAVEAT ON THE TIER'S MEANING, unchanged: membership is defined by the
#   LAND-BORDER CRITERION, not by epidemiological connectivity, which is why
#   Zambia and Angola - whose DRC borders are 1,500-1,800 km from any active
#   health zone - sit in the same tier as Uganda. Tanzania has no land crossing
#   to DRC at all (the frontier is across Lake Tanganyika); it is kept because
#   the spec names it.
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
# SIX OF SEVEN DAYS PRIMARY-SOURCED; SUNDAY 20 SEP IMPUTED.
# INSP SitReps N-0122..N-0128, one per day, fetched as PDFs from insp.cd.
#
#   date        SitRep   cum cases  cum deaths   CFR    stated 24h (comm+CTE)
#   Sun 13 Sep  N-0122       7,258      3,510   48.4%    58 / 35  (23 + 12)
#   Mon 14 Sep  N-0123       7,345      3,545   48.3%    87 / 35  (26 +  9)
#   Tue 15 Sep  N-0124       7,404      3,577   48.3%    59 / 32  (16 + 16)
#   Wed 16 Sep  N-0125       7,475      3,605   48.2%    71 / 28  (18 + 10)
#   Thu 17 Sep  N-0126       7,541      3,639   48.3%    66 / 34  (16 + 18)
#   Fri 18 Sep  N-0127       7,614      3,676   48.3%    73 / 37  (25 + 12)
#   Sat 19 Sep  N-0128       7,672      3,699   48.2%    58 / 23  (13 + 10)
#   Sun 20 Sep  ---- NOT PUBLISHED ----                  IMPUTED 55 / 31
#
# ZERO silent retrospective additions, FOR THE FOURTH WEEK RUNNING: on every one
# of the seven published days the change in the cumulative equals that SitRep's
# own stated 24h count, for BOTH metrics. The provincial table closes to the
# national total exactly on 19 Sep (5,913+1,402+307+39+3+7+1 = 7,672 cases;
# 2,703+850+126+14+1+4+1 = 3,699 deaths). Stated CFRs reproduce from the
# cumulative pair to the printed decimal on all seven days.
#
# *** N-0129 (Sunday 20 September) DOES NOT EXIST. Verified two ways at
#     2026-09-22: the WordPress media API (newest SitRep asset is
#     SitRep_MVEBDB_128_19_09_2026.pdf, uploaded 2026-09-21T05:19:07Z, and the
#     six newest assets above it are the SE28-SE34 weekly CNC bulletins uploaded
#     2026-09-21T10:0x) and direct 404-probes of SitRep_MVEBDB_129_20_09_2026.pdf
#     and its -1 variant. This is the SAME late-Sunday pattern as last week:
#     N-0122 (13 Sep) also did not exist at the forecast date and appeared two
#     days later. It is a publication-calendar artefact, not missing data.
#
# *** THE SUNDAY IMPUTATION, MEASURED AND THEN SHADED DOWN. ***
# FOUR fully-observed weeks now give the day-of-week profile (week 37 joined the
# set when N-0122 published). Sunday runs BELOW 1/7 for cases and ABOVE it for
# deaths - fewer cases are detected and reported on a Sunday, while community
# deaths keep accruing:
#     week   Sun cases  Mon-Sat  ratio wk/(Mon-Sat)   Sun deaths  ratio
#     wk34       70       493        1.1420               38      1.1439
#     wk35       59       457        1.1291               39      1.1688
#     wk36       82       504        1.1627               51      1.2267
#     wk37       58       514        1.1128               35      1.1406
#     4-week mean                    1.1367 (sd 0.0211)          1.1700 (0.0398)
# THE ADOPTED FACTORS ARE 1.133 (cases) AND 1.165 (deaths), i.e. a ~0.3% shade
# BELOW the four-week mean. The shade is small and deliberate: the method has
# now overshot twice running (2026-08-25 by 23 cases, 2026-09-15 by 16), and
# week 37's realised ratio of 1.1128 is the lowest in the set. It is kept small
# because two misses out of two is weak evidence of bias and the four-week mean
# is the right estimator absent a demonstrated trend.
#     cases  414 x 1.133 = 469.1  ->  Sunday 55,  WEEK 38 = 469
#     deaths 189 x 1.165 = 220.2  ->  Sunday 31,  WEEK 38 = 220
# THE IMPUTATION IS NOT LOAD-BEARING THIS RUN, and that is worth stating: the
# three candidate factors (4-week mean, shaded, and the prior run's method) span
# only 469-474 cases and 220-223 deaths, because Mon-Sat is six-sevenths of the
# week. Every substantive conclusion below rests on the Mon-Sat like-for-like
# comparison, which contains no imputed day at either end.
#
# ANCHOR: 7,727 confirmed cases / 3,730 confirmed deaths at Sunday 20 Sep,
# CFR 48.27%. DRC reports ZERO probable cases and ZERO probable deaths at
# national level, so confirmed = total. (That zero is itself a structural
# undercount - see the underreporting section - but it is how the series is
# published and the anchor must match the published basis.)
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 7727, "deaths": 3730},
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
#   wk37 2026-09-13  7258 / 3510    572 / 284   *** CORRECTED from 588/294 ***
#   wk38 2026-09-20  7727 / 3730    469 / 220   (6 days sourced, Sunday imputed)
# Do NOT chain across the 31 May case-definition break.
#
# Step ratios: 1.357, 1.233, 0.952, 1.072, 1.105, 0.880, 0.917, 1.136, 0.976,
# 0.820. Over the last EIGHT values (540, 579, 640, 563, 516, 586, 572, 469) the
# mean is 558.1, the CV 0.091 and the log-step sd 0.124 - all three inflated by
# week 38 itself. Week 38's log step of -0.199 is the largest DOWNWARD move in
# the series since the case-definition break.
#
# TRACK RECORD AT +1, weekly-new cases, now EIGHT runs:
#   wk31 540 vs 770 = 0.70 | wk32 579 vs 535 = 1.08 | wk33 640 vs 530 = 1.21
#   wk34 563 vs 729 = 0.77 | wk35 516 vs 610 = 0.85 | wk36 586 vs 498 = 1.18
#   wk37 572 vs 594 = 0.96 | wk38 469 vs 597 = 0.79
#   geometric-mean realised/forecast = 0.925; log-sd 0.213. THE 2026-09-15 RUN'S
#   +1 MISSED LOW-SIDE BY 21% because it held the plateau into the week the
#   plateau ended - the classic cost of a no-change null. Its deaths call missed
#   the same way (304 forecast vs 284 realised = 0.93). Direction has now been
#   called wrong five times in eight.
#
# *** WHY THIS RUN CALLS A DIRECTION WHERE THE LAST TWO DECLINED TO.
# The previous runs' refusal to call a turn was right because the evidence was
# always a count movement inside a noisy band. This week the evidence is a
# MEASUREMENT-INDEPENDENT signal: Nord-Kivu's positivity halved on held sample
# volume, and alerts and validated suspects rose 22% while confirmed cases fell
# 19%. An artefact that suppresses counts also suppresses alerts and RAISES
# positivity; this week's data does the opposite on both. That is a different
# kind of evidence from a low print, and it is why the median declines.
#
# *** WHY THE DECLINE IS GENTLE RATHER THAN x0.82 EXTRAPOLATED.
# The national x0.806 is ENTIRELY Nord-Kivu (x0.526 on six days). Ituri, at
# 61.5% of week-38 cases, is FLAT (x1.016) with RISING positivity (20.9% ->
# 23.1%) on FALLING sample volume (211 -> ~183/day). Nord-Kivu cannot halve
# again from 137 without going to ~70, and a province that is now only 29% of
# incidence cannot drive the national series much further down on its own. The
# national path therefore flattens as Nord-Kivu's weight falls.
#
# COMPOSITIONAL PROJECTION, re-weighted from this week's provincial structure.
# Week-38 provincial (6-day observed, x1.133 to 7 days) against week 37:
#   province      cum 19 Sep    wk37   wk38(7d)  factor   CFR
#   Ituri         5,913/2,703    294      288    0.979   45.7%
#   Nord-Kivu     1,402/  850    242      137    0.567   60.6%
#   Haut-Uele       307/  126     28       29    1.052   41.0%
#   Tshopo           39/   14      6       12    2.077   35.9%
#   Bas-Uele          7/    4      1        2    2.266   57.1%
#   Sud-Kivu          3/    1      0        0      -     33.3%
#   Sud-Ubangi        1/    1      1        0      -    100.0%
#   Forward: Ituri 285/280/275/270 (gentle decline continuing from 349 -> 294 ->
#   288); Nord-Kivu 116/102/92/85 (decline damping from 0.567 toward 0.92);
#   Haut-Uele 30/31/31/32 (flat-to-rising - a NEW health zone, Dungu, was
#   affected on 18 Sep and Haut-Uele went 6/13 -> 7/13 zones); Tshopo 13/14/15/15
#   (rising off a small base); Bas-Uele 2/2/3/3; Sud-Kivu + Sud-Ubangi ~1 between
#   them.
#     -> +1 ~447, +2 ~430, +3 ~417, +4 ~406, four-week increment ~1,700.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        # ADOPTED 455, 443, 434, 427: week-on-week factors 0.970, 0.974, 0.980,
        # 0.984 - a decelerating decline that flattens near 430 as Nord-Kivu's
        # weight falls and Ituri's flat path dominates. Four-week increment 1,759.
        # THE ADOPTED PATH SITS DELIBERATELY ABOVE THE COMPOSITIONAL PROJECTION
        # (1,700) AND BELOW THE FLAT-AT-469 NULL (1,876), at roughly 70/30
        # between them. The 30% weight on the null is not decoration: the
        # no-net-change null has beaten five of eight directional calls in this
        # series, week 38 is a SINGLE observation, and the Ituri capacity-pinning
        # risk is unquantified and one-sided upward.
        #
        # *** THE LARGEST DIVERGENCE FROM THE PUBLISHED MODEL IN THIS SERIES,
        #     AND IT IS DELIBERATE. epiforecasts build results-2005 (the latest;
        #     DATA CUT 16 SEPTEMBER - there is NO build with a 17-21 Sep cut,
        #     the three builds published on 21 Sep are code rebuilds whose
        #     posterior files are byte-identical) Sunday-interpolates to
        #     cumulative confirmed of ~8,651 / ~9,551 / ~10,463 / ~11,264 at the
        #     four horizons. This run sits 5.4% / 9.7% / 13.4% / 15.8% BELOW
        #     them. Four reasons, in descending order of force:
        #     (1) THEIR DATA CUT IS 16 SEPTEMBER. They have seen only THREE days
        #         of week 38 (14-16 Sep, +217 cases) and none of the 17-19 Sep
        #         data that establishes the decline. They cannot have priced it.
        #     (2) THEIR T+7 IS ALREADY REFUTED BY OBSERVATION. Their T+7 window
        #         is 17-23 Sep with a median of 714 new cases. This run OBSERVES
        #         17, 18 and 19 September as 66 + 73 + 58 = 197. Their median
        #         would require 517 more cases over 20-23 Sep = ~129/day, against
        #         an observed week-38 run rate of ~69/day. THEIR MEDIAN IS
        #         ALREADY ~1.9x THE OBSERVED RUN RATE.
        #     (3) THEIR CONFIRMED-CASE STREAM OVER-PREDICTS. Their own scoring
        #         gives bias +0.23 pooled and +0.25 frozen-fit, stable across all
        #         four horizons, and 90% coverage of 0.99-1.00 (intervals too
        #         wide). Sitting below them is the indicated correction and every
        #         prior run in this series has done so.
        #     (4) THEIR JOINT MODEL IS LOSING TO A PERSISTENCE BASELINE on raw
        #         CRPS for both cases (rel_to_baseline 6.99) and deaths (10.29),
        #         and on the log scale too (1.9 and 3.19). Their fit diagnostics
        #         are also weak this build: joint max R-hat 1.057, min bulk ESS
        #         48, 6 divergences, which the team describe as open work.
        #     THE DISAGREEMENT IS RECORDED RATHER THAN SPLIT. If week 39 prints
        #     near 700 this run is badly wrong and the model was right to ignore
        #     a three-day window; if it prints near 455 the model simply had not
        #     seen the data yet. That is the cleanest testable disagreement this
        #     series has produced.
        #     THEIR Rt IS ALSO RISING, and it is priced the same way: median
        #     1.067 (30% 1.03-1.11, 90% 0.92-1.34), P(Rt>1) ~0.79, up from 1.012
        #     and P~0.55 at the 10 Sep cut; growth +0.0180/day; doubling time
        #     25.6 days with a SIGN-INDETERMINATE 90% interval (21.3% of draws
        #     have a negative doubling time, i.e. the interval straddles
        #     infinity). Province Rt: Ituri 1.02 (0.86-1.29), Nord-Kivu 1.10
        #     (0.92-1.40). ALL OF THAT IS AS OF 16 SEPTEMBER and therefore
        #     describes the epidemic BEFORE the week-38 signal, which is exactly
        #     why it is not allowed to override the primary data.
        "cases":  {1: 455, 2: 443, 3: 434, 4: 427},
        # deaths = 0.480/0.472/0.466/0.462 x same-week cases. Observed genuine
        # same-week ratios: wk31 0.476, wk32 0.499, wk33 0.569, wk34 0.536,
        # wk35 0.523, wk36 0.471, wk37 0.497, wk38 0.469. The four-week mean is
        # 0.490 and the path starts BELOW it and FALLS, REVERSING last run's
        # rising path, for one specific compositional reason that has flipped
        # sign: Nord-Kivu's provincial CFR is 60.6% against Ituri's 45.7%, and
        # Nord-Kivu's share of incidence is now COLLAPSING (42.3% of week-37 new
        # cases -> 29.3% of week-38), so the national death/case ratio must drift
        # DOWN even with no change in either province's lethality. Last run
        # argued the exact mirror image of this when Nord-Kivu was gaining share;
        # the argument is the same and its sign has reversed with the data.
        # FURTHER FOR a falling ratio, all measured this week: the community
        # share of confirmed deaths fell 68.3% -> 60.3%; post-mortem-only
        # detection fell 33.1% -> 27.5%; Nord-Kivu bed occupancy fell from 145.6%
        # SATURATION on 13 Sep to 95.6% on 19 Sep as capacity was added; Ituri
        # occupancy is only 43.3% (439 of 1,015 beds) and Haut-Uele 43.5%;
        # cumulative recoveries rose 1,726 -> 1,879 over the week; contacts under
        # follow-up rose 27,905 -> 32,958 (+18%).
        # AGAINST it, and why the ratio falls only ~4% over four weeks rather
        # than reverting to week 36's 0.471 or below: deaths LAG cases, so the
        # +1 and +2 death weeks still carry week 38's higher case load; NORD-KIVU
        # STILL HAS ZERO FREE BEDS AT BUTEMBO AND KATWA with patients managed
        # outside normed structures; Ituri still left 12 of 79 bodies unswabbed
        # on 19 Sep alone; and contact follow-up fell back to 79.9% on 19 Sep,
        # below the 85% threshold, on data-completeness problems.
        # Implied cumulative CFR drifts 48.27% -> 48.25 -> 48.20 -> 48.12 ->
        # 48.03%, i.e. essentially flat, and sits inside WHO DON617's historical
        # BDBV benchmark range of 30% (2007 Uganda) to 50% (2012 DRC).
        "deaths": {1: 218, 2: 209, 3: 202, 4: 197},
    },
}

# Multiplicative quantile factors on the weekly-new median.
# *** THE BANDS ARE HELD AT ROUGHLY LAST RUN'S WIDTH AND RE-BALANCED FROM
#     UPSIDE-SKEWED TO NEAR-SYMMETRIC. THEY ARE NOT TIGHTENED, AND THAT IS A
#     DELIBERATE REVERSAL OF THE LAST THREE RUNS' DIRECTION OF TRAVEL.
#     Across all 34 resolved forecast/outcome pairs this series has produced, the
#     90% bands contained the outcome 34/34 and the 50% bands 25/34 = 73.5%
#     (nominal 50%). On that arithmetic alone the bands are still too wide and
#     three consecutive runs have tightened them.
#     THIS RUN STOPS TIGHTENING, for a reason the coverage statistic cannot see:
#     every one of those 34 pairs was drawn from a REGIME THAT DID NOT CHANGE.
#     Week 38 ended an eight-week plateau. Forecast errors are largest exactly at
#     turns, the empirical +1 log-sd over eight resolved runs is 0.213 (implying
#     a +1 90% band of x0.70-1.42 and a 50% band of x0.87-1.15), and the last
#     run's +1 missed by 21% doing precisely this. Calibration measured inside a
#     plateau does not license tightening on the first week out of one.
#     THE SKEW IS FLIPPED. The last three runs held the bands ASYMMETRIC to the
#     upside because the identified tail risk was an uncontained Nord-Kivu. That
#     risk has realised in reverse - Nord-Kivu halved - so the asymmetry is
#     removed and the two tails are now near-balanced in log space:
#       UPSIDE   the turn was a one-week artefact and the series reverts to the
#                516-640 plateau; and/or Ituri's flat count is testing-capacity-
#                pinned (positivity rising on falling volume) and breaks upward
#                when capacity is restored. A revert to week 37's 572 is x1.22
#                on the +1 median, between hi50 and hi90.
#       DOWNSIDE Nord-Kivu's collapse continues at anything near x0.57 and Ituri
#                follows it down. A continuation of week 38's x0.82 gives 385 at
#                +1, between lo90 and lo50.
#     Both scenarios sit inside the 90% band and outside the 50% band at +1,
#     which is where they belong.
WEEKLY_FACTORS = {
    1: {"lo90": 0.68, "lo50": 0.87, "hi50": 1.15, "hi90": 1.50},
    2: {"lo90": 0.58, "lo50": 0.82, "hi50": 1.22, "hi90": 1.75},
    3: {"lo90": 0.50, "lo50": 0.78, "hi50": 1.29, "hi90": 1.98},
    4: {"lo90": 0.44, "lo50": 0.75, "hi50": 1.35, "hi90": 2.18},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last
# weekly spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 1,759 -> cumulative 90% band 8,659-11,104
# against a median of 9,486. The low end implies ~233 cases/week sustained for a
# month (a genuine epidemic collapse); the high end implies ~844/week (a break
# well above anything this outbreak has recorded). Both are the right shape for
# 5th and 95th percentiles one week after a regime change.
INCREMENT_FACTORS = {
    1: {"lo90": 0.68, "lo50": 0.87, "hi50": 1.15, "hi90": 1.50},
    2: {"lo90": 0.62, "lo50": 0.845, "hi50": 1.19, "hi90": 1.64},
    3: {"lo90": 0.57, "lo50": 0.82, "hi50": 1.24, "hi90": 1.80},
    4: {"lo90": 0.53, "lo50": 0.80, "hi50": 1.28, "hi90": 1.92},
}

# No DISCRETE_COUNTS this run: the DRC is nowhere near a near-zero count process.

# ------------------------------------------------------------- turning points
# Regimes classified by the NET change at the end of +k versus now (endpoint, not
# the extreme touched; up-then-down => plateau).
#
# *** THE REFERENCE REGIME CHANGED THIS WEEK, AND THAT IS WHY EVERY NUMBER IN
#     THIS BLOCK MOVES. For eight weeks the current regime was an OSCILLATING
#     PLATEAU around 516-640 and `continued_trend` meant that plateau persisting.
#     As of the week-38 anchor the current regime is A NEWLY-INITIATED DECLINE:
#     national weekly-new down 18% on a like-for-like six-day basis, driven
#     entirely by Nord-Kivu, with Ituri flat. So for this run:
#       `continued_trend`  the gentle decline persists - weekly-new drifting down
#                          along the central path toward ~430 and flattening.
#       `reacceleration`   a NET UPWARD break: weekly-new ending materially above
#                          today's 469 and rising, i.e. the turn was an artefact
#                          or Ituri breaks out. THIS IS NOW THE LARGEST SINGLE
#                          CHANGE COMPONENT, where for eight weeks it was not.
#       `plateau`          the decline STALLS and the series settles roughly flat
#                          near 460-500, net ~zero change from now; or a dip that
#                          nets back. Note this is the spec's up-then-down case
#                          AND the stall case, and after a fresh turn the stall
#                          is a live possibility rather than a formality.
#       `peak_decline`     the turn ACCELERATES into a decisive and sustained
#                          collapse materially below the central path.
#
# *** any_substantial_change RISES AT EVERY HORIZON (cases 0.35/0.43/0.49/0.54
#     last run -> 0.40/0.46/0.50/0.53). Uncertainty about WHICH regime we are in
#     is highest in the week immediately after a regime change, and one week of
#     data cannot distinguish a real turn from a deep oscillation.
# FOR reacceleration (now the largest component):
#   * ITURI IS FLAT AT 61.5% OF THE EPIDEMIC, with positivity RISING 20.9% ->
#     23.1% on sample volume FALLING ~13% to ~183/day. If Ituri's count is
#     capacity-pinned rather than genuinely flat, restored capacity prints
#     higher, and Ituri alone can lift the national series.
#   * THE SERIES HAS REVERTED BEFORE. Steps of 0.880 and 0.917 in weeks 34-35
#     were followed by 1.136 in week 36. A single low print is not a trend, and
#     the no-net-change null has beaten five of eight directional calls here.
#   * GEOGRAPHIC EXPANSION CONTINUES EVEN AS COUNTS FALL: a new health zone
#     (Dungu, Haut-Uele) was affected on 18 Sep, Haut-Uele went 6/13 -> 7/13
#     zones, and Tshopo roughly doubled off a small base (6 -> 12).
#   * NORD-KIVU STILL HAS ZERO FREE BEDS AT BUTEMBO AND KATWA and is managing
#     patients outside normed structures; its 95.6% occupancy is "proche de la
#     saturation" in INSP's own words.
#   * Contact follow-up fell back to 79.9% on 19 Sep, below the 85% threshold.
# FOR peak_decline (raised, but still the smallest component):
#   * NORD-KIVU'S POSITIVITY HALVED ON HELD SAMPLE VOLUME. This is the strongest
#     single piece of evidence in the run and it is unambiguous.
#   * Community share of confirmed deaths 75.0% -> 68.3% -> 60.3%; post-mortem-
#     only detection 33.1% -> 27.5%; Ituri swab coverage 66.9% -> 82-92%; IPC
#     rings Ituri ~30% -> 61-71% and Nord-Kivu ~33% -> 56-82%; contacts under
#     follow-up +18%. Every operational indicator moved the right way at once.
# AGAINST BOTH, and why `continued_trend` still holds 0.60 at +1: the central
# path IS a decline, so a continuing gentle decline is `continued_trend`, and the
# most likely single outcome remains the middle of the distribution.
# Death-side change is held <= case-side at the same horizon, per the spec, and
# the gap is WIDER this run than last: deaths lag cases, so a case regime that
# changed at the very end of week 38 cannot fully propagate into the death series
# within one or two weeks. The lag is directly visible - deaths fell 24% on the
# six-day comparison against cases' 19%, i.e. the death series is already
# tracking week 37's softer case weeks.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.17, 0.17, 0.06), 2: (0.19, 0.18, 0.09),
                   3: (0.20, 0.19, 0.11), 4: (0.21, 0.19, 0.13)},
        "deaths": {1: (0.13, 0.14, 0.04), 2: (0.16, 0.16, 0.07),
                   3: (0.17, 0.17, 0.09), 4: (0.18, 0.18, 0.11)},
    },
}

# -------------------------------------------------------------------- spread
# Cumulative probability of a BDBV outbreak in each neighbour over the next four
# weeks. See the methods document for the full formal-classification table.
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
#
# WHAT MOVED THIS RUN, AND EVERYTHING MOVED THE SAME WAY - DOWN:
#   * UGANDA DOWN (0.04/0.07/0.09/0.12 -> 0.03/0.05/0.07/0.09). The entire case
#     for raising Uganda last run was that NORD-KIVU - which fronts the
#     Mpondwe/Kasindi corridor, the busiest DRC-Uganda crossing, and contains
#     Katwa, Butembo and Beni - was the fastest-growing province. Nord-Kivu's
#     six-day incidence has just HALVED (230 -> 121). The mechanism that
#     justified the increase has reversed, so the increase is given back. It is
#     NOT given back in full: Uganda keeps the highest number in the set because
#     it holds the only realized precedent, the corridor is still the busiest in
#     the region, and Uganda's own surveillance has now published NOTHING FOR 56
#     DAYS, so its detection and its reporting remain unobservable.
#   * EVERY OTHER NEIGHBOUR HELD OR SHADED DOWN. National incidence fell 18%, so
#     the pressure on every border fell with it. The three provinces that DID
#     grow this week are Haut-Uele (a new zone, Dungu), Tshopo and Bas-Uele -
#     which is why South Sudan and CAR are held rather than cut: Haut-Uele and
#     Bas-Uele front the South Sudan and CAR frontiers, and Dungu specifically
#     sits in the Haut-Uele salient toward both. Their border provinces still
#     carry only ~2-3 cases/week between them.
#   * SUD-UBANGI IS QUIET. The seventh province added ~1,200 km west on 10 Sep
#     recorded ZERO new confirmed cases in week 38 and remains a single case.
#     The Republic of the Congo and CAR exposure it created is therefore held,
#     not raised; INSP still flags the "Corridor fluvial" in its key messages.
#   * RWANDA held at the bottom of the mid-tier: Goma-Gisenyi is very high volume
#     and Nord-Kivu adjacent, but Nord-Kivu is now falling, Rwanda has the
#     region's highest BVD readiness score (94%), prior Marburg experience, and
#     is denying entry to travellers who transited DRC in the prior 30 days
#     (explicitly CONTRARY to the IHR EC's temporary recommendations, but it does
#     cut importation risk).
# NO per-country numeric probability exists in any published document for the
# four-week horizon, so the numbers below are this run's. They are kept INTERIOR
# and small; the modal outcome by a wide margin is that nothing happens anywhere.
#
# *** THE BASE-RATE CLAIM IS CORRECTED THIS RUN, AND THE CORRECTION MATTERS FOR
#     UGANDA'S local_transmission SPECIFICALLY. Prior runs recorded Uganda's 2026
#     episode as "20 confirmed + 1 probable" without decomposing it. Two
#     independent researchers converge on the decomposition: Uganda's own EVD
#     dashboard records the 20 cumulative confirmed as 15 IMPORTED and 5 LOCALLY
#     ACQUIRED (contacts and health workers). So in THIS outbreak Uganda did not
#     merely receive importations - IT SUSTAINED AT LEAST ONE ONWARD GENERATION,
#     unlike Kasese 2019, where the four imported cases produced none.
#     CONSEQUENCE: conditional on a fresh importation, Uganda's onward-
#     transmission probability is EVIDENCED rather than hypothetical, so Uganda's
#     local_transmission series is RAISED even as its imported_case series is
#     CUT. That is the correct shape - less likely to be seeded, more likely to
#     spread if it is - and it is the one place in this deliverable where the two
#     events move in opposite directions.
#
# *** THE TIERING IS UPGRADED TO WHO AFRO's EXPLICIT PRIORITY LIST (SitRep 18,
#     data as of 13 Sep), which supersedes the readiness-score ordering prior
#     runs used: Priority 1A = DRC (response country); PRIORITY 1B = UGANDA,
#     CENTRAL AFRICAN REPUBLIC, SOUTH SUDAN, REPUBLIC OF THE CONGO, BURUNDI,
#     RWANDA; Priority 2 = Angola, Ethiopia, Tanzania, Kenya, Zambia. Average
#     readiness across ten high-priority countries rose 55% -> 61%.
#     BURUNDI IS RAISED to sit with the rest of 1B - prior runs placed it below
#     the Republic of the Congo on a readiness score that WHO states does not
#     exist for it ("There are no data available for Burundi and Kenya").
#     IOM uses a narrower 1B set (Burundi, Rwanda, South Sudan only); the
#     disagreement is recorded, not reconciled.
#
# *** ACTIVE SURVEILLANCE IN THE NEIGHBOURS IS RUNNING AND FINDING NOTHING, and
#     that is the most useful positive evidence in this deliverable:
#       South Sudan  41 BVD alerts cumulative - 19 negative, 22 discarded, ALL
#                    verified; 3 new alerts in the last 5 days; 1,129,927
#                    travellers screened cumulatively; EIOS scanned 413 articles
#                    with no signal detected. Subnational readiness 56.0%.
#       Burundi      SEVEN alerts raised, verified and laboratory-tested during
#                    7-13 Sep; ALL SAMPLES NEGATIVE. 45,515 screenings.
#       Rwanda       ONE community-level alert identified and referred; no
#                    confirmation reported.
#       Uganda       39,935 screenings across 27 points of entry; NO ALERTS.
#       CAR, RoC, Tanzania, Zambia, Angola, Kenya: no case, alert or quarantine
#                    found in the last 2-3 weeks by either researcher.
#     Alerts are being raised and tested, and every one is coming back negative.
#     That is what a genuinely uninfected neighbour set looks like under active
#     surveillance, and it is why these numbers stay low despite 7,727 cases
#     next door.
#
# *** A DISAGREEMENT BETWEEN THIS RUN'S OWN SOURCES, RE-RAISED AND RE-RESOLVED
#     THE SAME WAY. One researcher reports the Sud-Ubangi index case as having
#     transited BOTH RWANDA AND UGANDA in September 2026 and treats it as a live
#     in-window exposure event in two neighbours. THE PRIMARY SOURCE DOES NOT
#     SUPPORT THAT: INSP N-0119, verbatim, "Il s'agit d'un sujet age de 23 ans,
#     de sexe masculin, qui est parti de la province du Sud-Kivu depuis le
#     10 juillet 2026." A journey begun 10 July and ending in death ~8 September
#     puts the foreign legs ~2 months before death, far outside the 6-13 day
#     incubation window, and symptom onset was in Kisangani (Tshopo) on the LAST
#     DRC leg. No Rwandan or Ugandan alert has been published in the three weeks
#     since. TREATED, AS LAST RUN, as a demonstration that undetected
#     multi-country transit is possible - a modest general uplift - RATHER THAN
#     as a live exposure in either country.
#
# *** GEOGRAPHIC EXPANSION IS STILL LIVE AND WHO'S OWN FORECAST VERIFIED WITHIN
#     DAYS. WHO AFRO SitRep 18's two-week invasion-risk forecast named 20
#     currently-unaffected health zones at elevated risk, in descending order:
#     Rethy, Watsa, Nyarambe, Biringi, DUNGU, Makoro, Karisimbi, Angumu,
#     Rutshuru, Nyiragongo, Niangara, Linga, Kirotshe, Bafwagbogbo, Alimbongo,
#     Jiba, Poko, Rwanguba, Kamango, Kibirizi. DUNGU WAS AFFECTED ON 18 SEPTEMBER,
#     within days of that forecast. Several of the named zones (Watsa, Niangara,
#     Poko, Makoro) sit in the Haut-Uele/Bas-Uele salient toward South Sudan and
#     CAR, which is why those two are HELD rather than cut despite the national
#     decline.
SPREAD = {
    #                            imported_case                  local_transmission
    "Uganda":                   ({1: .03, 2: .05, 3: .07, 4: .09},
                                 {1: .01, 2: .02, 3: .03, 4: .04}),
    "South Sudan":              ({1: .02, 2: .03, 3: .04, 4: .06},
                                 {1: .01, 2: .01, 3: .02, 4: .03}),
    "Central African Republic": ({1: .02, 2: .03, 3: .04, 4: .05},
                                 {1: .01, 2: .02, 3: .02, 4: .03}),
    "Rwanda":                   ({1: .01, 2: .02, 3: .03, 4: .05},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Republic of the Congo":    ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Burundi":                  ({1: .01, 2: .02, 3: .02, 4: .04},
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
# *** BOTH RATES ARE REVISED UP THIS RUN (cases 0.390 -> 0.415, deaths 0.620 ->
#     0.650) AND FOR THE FIRST TIME IN THIS SERIES THE MOVE IS FIELD-LED RATHER
#     THAN MODEL-LED. Last run raised the case rate on a model posterior while
#     conceding the field indicators did not endorse it. This week the field
#     indicators moved, and they moved together:
#       * POST-MORTEM-ONLY DETECTION FELL 33.1% -> 27.5% (114 of 414 new
#         confirmed cases in week 38 were found only as corpse swabs, against 170
#         of 514 in week 37). A system finding a smaller fraction of its cases
#         already dead is finding more of the survivors in the same chains.
#       * COMMUNITY SHARE OF CONFIRMED DEATHS FELL 68.3% -> 60.3%, the third
#         consecutive fall from 75.0% in week 36.
#       * ITURI'S DEATH-ALERT SWAB COVERAGE RECOVERED from 66.9% - 176 of 532
#         bodies unswabbed "faute d'intrants et d'equipes" - to 82.0-92.4%.
#         An unswabbed community death is PERMANENTLY lost, not late, so this
#         channel feeds the permanent undercount directly.
#       * NORD-KIVU'S TEST POSITIVITY FELL FROM >30% TO 13.0% ON HELD VOLUME.
#         The rationed-testing signature in the province that had it is gone.
#       * ALERTS +22% (1,965 -> 2,399), VALIDATED SUSPECTS +22% (351 -> 427),
#         CONTACTS UNDER FOLLOW-UP +18% (27,905 -> 32,958), suspect investigation
#         97.7%.
#     THE MOVE IS KEPT MODEST (+0.025 and +0.030) BECAUSE ONE WEEK OF IMPROVING
#     PROCESS INDICATORS IS NOT A MEASUREMENT OF ASCERTAINMENT, and several
#     first-order structural undercounts are untouched by any of it.
#
# *** THE 60.3% COMMUNITY-DEATH SHARE IS INDEPENDENTLY CORROBORATED. Africa CDC's
#     Emergency Consultative Group review of 17 September states "community
#     deaths remain around 60% of reported deaths" - an external observer, on a
#     near-identical data window, landing on the same number this run computed
#     from the daily SitReps (114/189 = 60.3%). WHO AFRO SitRep 18 independently
#     gives 68.0% for week 37 against this run's 68.3%.
#
# *** THE ESTIMATE SET IS SMALLER AND WEAKER THAN PRIOR RUNS RECORDED, and that
#     is disclosed rather than smoothed over.
#   *** THE AFRICA CDC "DETECTING JUST 30 TO 40%" FIGURE COULD NOT BE VERIFIED
#       THIS RUN, and it has been load-bearing in every previous run's estimate
#       set. A dedicated search of the Africa CDC WordPress REST API, the
#       outbreak hub page and direct URL probes found the HIGHEST PUBLISHED
#       Bundibugyo situation report to be ISSUE No. 88, 13 AUGUST 2026; probes of
#       issues 112-121 all return 404, and no Africa CDC document stating "30 to
#       40%" was found. The prior runs' "Brief 112 (9 Sep)" and "Brief 109/108"
#       citations therefore CANNOT BE CONFIRMED against the current public site.
#       This run does NOT retract the figure - a negative search result is not
#       disproof, and the documents may have moved or been withdrawn - but it no
#       longer treats it as an anchor, and the case reporting rate above rests on
#       the field indicators and the model posterior instead.
#   *** WHAT REPLACES IT IS BETTER: MMWR 2026;75(35) (10 September 2026, data
#       31 Jul - 21 Aug) publishes hard operational denominators, none of which
#       any prior run had:
#         "An average of 10.6 contacts were identified per confirmed case
#          (target = >=20), suggesting underreporting and underascertainment of
#          case contacts."
#         "The percentage of confirmed new cases previously identified as known
#          contacts ... was 15%-20% (target = >90%); this suggests that most
#          cases are occurring outside known transmission chains."
#         "Laboratory testing was performed for 72% of validated alerts
#          (target = >90%), indicating that a substantial number of suspected
#          cases remain untested."
#         "More than one half (59%) of confirmed Ebola deaths are occurring
#          outside an Ebola treatment unit (target = 0%)"
#       The 72%-of-validated-alerts-tested figure is the single most direct
#       ascertainment measurement available for this outbreak and it is NEW.
#   *** THE MODEL HAS MOVED UP AGAIN AND THIS RUN AGAIN DECLINES TO FOLLOW IT
#       FULLY. epiforecasts build results-2005 (cut 16 Sep) puts cumulative
#       infections at 13,537 (90% 10,106-20,113) against 7,475 confirmed, i.e.
#       1.81x, IMPLYING A CASE REPORTING RATE OF ~0.55 (90% 0.37-0.74), up from
#       ~0.49 at build 1739. This run adopts 0.415, BELOW their 90% lower-middle,
#       for the field reasons above. Their `death_ascertainment` is 0.775-0.948
#       (median ~0.884) against this run's 0.650; their onset-triangle
#       ascertainment is 0.357-0.699 (median ~0.525) against this run's 0.415.
#       TENSION DISCLOSED AND UNCHANGED IN DIRECTION: this run's implied true
#       burden (~18,620 infections) is ABOVE their median (13,537) while its
#       reporting rate is BELOW theirs - the two statements are the same
#       statement, and every prior run in this series has carried it the same
#       way. Their own joint posterior sits far below every single-stream fit
#       (confirmed-stream alone implies 56,219-197,849 infections), which they
#       flag; this run sits between the joint and the streams.
# WHAT HAS NOT IMPROVED, and why the rates stay far below 1:
#   * ITURI'S POSITIVITY ROSE 20.9% -> 23.1% WHILE ITS SAMPLE VOLUME FELL ~13%
#     to ~183/day. In the province holding 61.5% of incidence, the testing signal
#     moved the WRONG way. This is the single largest reason the case rate is not
#     raised further.
#   * DRC COUNTS ZERO PROBABLE CASES NATIONALLY. This is a first-order structural
#     undercount: probables were ~4.5% of the 2018-20 DRC outbreak and confirmed
#     cases were only ~53% of the West African total. DRC's unswabbed community
#     deaths are not downgraded to "probable" - they are not counted at all.
#     Ituri still left 12 of 79 bodies unswabbed on 19 Sep alone.
#   * ~60% OF CONFIRMED CASES ARE NEVER LINKED TO A TRANSMISSION CHAIN and only
#     ~20% arise from listed contacts (WHO IHR EC, assessment as of 12 Aug).
#   * Contact follow-up fell back to 79.9% on 19 Sep, below the 85% threshold.
#   * Health-service use has fallen >40% in some transmission areas; ~1m IDPs in
#     Ituri; "some affected areas remain outside government control" (WHO IHR EC,
#     which also states the geographic mapping "likely understates the real
#     extent of the spread").
#
# *** THE INFLATED-CFR ARGUMENT REMAINS DOWNGRADED, as retired by the 2026-09-15
#     run. WHO DON617 gives the historical benchmark as 30% (2007 Uganda) and 50%
#     (2012 DRC), so 48.3% is INSIDE the historical range and no agency flags it
#     as anomalous. What survives is the SUBGROUP evidence, which is cleaner:
#     health workers, the best-ascertained cohort in the outbreak, show a CFR of
#     28.1% (47/167), and in-facility outcomes run ~28-35%. WHERE ASCERTAINMENT
#     IS GOOD, THE CFR IS HISTORICAL.
# IMPLIED TRUE BURDEN at the anchor: cases 7,727/0.415 = ~18,620; deaths
# 3,730/0.650 = ~5,740; IMPLIED TRUE CFR ~30.8% - squarely inside the historical
# BDBV band and consistent with the health-worker CFR of 28.1% and the in-facility
# 28-35%. That coherence is the main reason to prefer this pair.
# The deaths/cases reporting-rate ratio is 1.57, essentially unchanged from last
# run's 1.59: both rates improved together, so the relative position of the two
# streams did not move.
# NO SEROSURVEY EXISTS for BDBV 2026 in any searched source. There is no
# independent, non-surveillance measurement of true burden anywhere, so every
# number here is a triangulation of surveillance-derived signals, and the
# intervals are correspondingly wide.
# The spec's "Uganda <= DRC" constraint is moot - Uganda is not in COUNTRIES -
# but the underlying logic is unchanged: Uganda's closed outbreak (20 cases,
# CFR 10-14%, intensively traced) found mild cases that DRC's does not.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.265, 0.345, 0.415, 0.495, 0.640),
        "deaths": (0.440, 0.565, 0.650, 0.745, 0.880),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual total already reported after k further
# weeks. Cohort = epi week 38 (14-20 Sep).
#
# THE TWO-BASIS TRAP, restated once more because it is the easiest thing in this
# deliverable to get wrong:
#   (a) REPORT-DATE BASIS. On this basis right-truncation of a COMPLETED week is
#       ~ZERO: 27 consecutive days across weeks 35-38 in which every daily delta
#       equals that SitRep's own stated 24h count, for both metrics.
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
# THE OPERATIVE PUBLICATION LAG IS UNCHANGED AND STILL ~2 DAYS, and the Sunday
# gap has now recurred twice. Post timestamp minus reporting date: N-0122 +2d,
# N-0123 +1d, N-0124 +2d, N-0125 +1d, N-0126 +2d, N-0127 +1d, N-0128 +2d, and
# N-0129 (20 Sep) still absent at +2d and counting - exactly as N-0122 was at the
# same point last week before appearing on day +2. ~12% of week 38's REPORTED
# count is missing right now and essentially all of it resolves within days; that
# is the imputation handled in the anchor, not epidemiology.
#
# THE PROFILE IS SHIFTED SLIGHTLY FASTER THAN LAST RUN, on this week's measured
# laboratory throughput rather than on a model revision: samples are being
# received and resulted same-day in every province table (on 19 Sep Ituri
# 38 positives on 151 samples, Nord-Kivu 14 on 116, Haut-Uele 5 on 19, Tshopo
# 1 on 4, Bas-Uele 0 on 2 - each province's positives reconcile to that day's
# confirmed count exactly), and the lab network is running far below capacity.
# Composed forward, cases k=0 ~0.575 (from 0.550), k=1 ~0.845, k=2 ~0.938,
# k=3 ~0.968, k=4 ~0.984.
#   TWO CAUTIONS, both disclosed rather than smoothed away, both unchanged.
#   (i) INSP's onset-basis chart shows only a ROLLING 21 DAYS with NO cumulative
#   n, where it once printed "n = 4,763" - so the triangle's LEVEL is not
#   measurable from the primary source and the profile's SHAPE is inherited.
#   (ii) The published model's 7-day share has moved 0.37 -> 0.53 -> 0.55 across
#   three builds and the FIRST of those moves was a methodology change, not data.
#   Followed partway, not fully, and the `late` bands stay wide because of it.
# CONSTRAINT DISCLOSED, unchanged: the build composes still[k] = 1 - trunc[k]*rr,
# which ties still_unreported_+4 to the permanent undercount 1-rr.
#   *** RECONCILED AGAINST THE PUBLISHED MODEL, AND THE PICTURE IS MIXED, SO THE
#       PROFILE IS SET ESSENTIALLY ON THEIR MEDIAN RATHER THAN ON THIS RUN'S
#       FASTER READ. epiforecasts build results-2005 (cut 16 Sep) gives a 7-day
#       onset-to-report share of median ~0.562, 30% CrI 0.548-0.577, 90% CrI
#       0.488-0.627. Their component delays moved in OPPOSITE directions since
#       build 1739: onset->report fell (~2.9d -> ~2.3d) but REPORT->LAB RECEIPT
#       ROSE (~3.9d -> ~4.85d mean), so total onset->confirmation LENGTHENED to
#       ~7.2d even as the 7-day share rose to 0.562.
#       An earlier draft of this run set cases trunc[0] = 0.575 on the same-day
#       laboratory reconciliation above. That is retained as supporting evidence
#       but NOT as the basis: the lengthening report->lab leg is direct evidence
#       against a faster composite, and 0.565 sits on the model's median and
#       inside its 30% CrI. The 14/21/28-day shares are NOT PUBLISHED by the
#       model at all - only the 7-day share - so k=2..4 remain this run's shape.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.565, 1: 0.840, 2: 0.935, 3: 0.966, 4: 0.983},
        "deaths": {0: 0.495, 1: 0.800, 2: 0.912, 3: 0.953, 4: 0.979},
    },
}

# DEATHS ARE SLOWER THAN CASES AT EVERY HORIZON, and the directly observed
# mechanism is unchanged: the EDS (safe burial) alert tables explicitly carry
# "reports de la veille" - Ituri carried 9 previous-day bodies on both 13 Sep and
# 19 Sep. There is NO corresponding queue in the case channel. The gap is held
# slightly NARROWER than last run because Ituri's swab coverage recovered from
# 66.9% to 82-92% and Nord-Kivu's ran 98.4-100% on 16-17 Sep, so fewer deaths are
# now sitting in the queue at all.
#
# The measured own-cut-off spread across triangle vintages remains wide, and the
# freeze-then-jump revision pattern means an individual +k increment is not just
# uncertain in size but frequently ZERO followed by a large catch-up. A wide,
# right-skewed band on each incremental leg is the honest representation, and the
# `late` factors are left unchanged rather than tightened.
# The `u0` band is re-derived for this run's inputs: u0 = 1 - trunc[0]*rr, so for
# cases the pessimistic corner (trunc[0] ~0.51, rr ~0.265) gives ~0.865 and the
# optimistic corner (trunc[0] ~0.64, rr ~0.640) gives ~0.590. Factors of 0.78 and
# 1.14 on a median of 0.761 reproduce that range without clipping at 1.000 - a
# stated 1.000 would assert that NONE of week 38's true cases is yet reported,
# which the 469 already notified flatly contradict.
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
# rather than assumes it, and the verification matters MORE this week than in any
# previous run, because this is the first week with a real decline to explain and
# it would be easy to attribute it to the vaccine. IT CANNOT BE.
#   * *** SAGE HAS RULED. WHO AFRO SitRep 17 and DON617, verbatim and identically:
#     "following a review of additional evidence on 19 August 2026, the WHO
#     Strategic Advisory Group of Experts on Immunization (SAGE) concluded that
#     available evidence remains insufficient to support the programmatic use of
#     Ervebo(R) for the prevention of BVD, and that its efficacy against BVD in
#     humans REMAINS UNKNOWN. WHO therefore recommends that Ervebo(R) be used for
#     BVD ONLY WITHIN THE CONTEXT OF A RESEARCH PROTOCOL." Ervebo is rVSV-ZEBOV,
#     i.e. a ZAIRE ebolavirus vaccine, and this is a BUNDIBUGYO outbreak.
#   * *** THE ITURI CAMPAIGN LAUNCHED ON 19 SEPTEMBER - the LAST DAY of the
#     week-38 cohort, four days later than the 15 Sep plan (INSP N-0128:
#     "Lancement de la vaccination des prestataires de premiere ligne a Bunia").
#     With a 10-14 day immunity ramp and a ~6.5 day onset-to-confirmation delay
#     behind it, IT CANNOT HAVE CAUSED ANY PART OF WEEK 38's DECLINE, and it
#     cannot materially affect incidence before the +2/+3 horizons even if
#     Ervebo worked against BDBV, which SAGE says is unknown.
#   * *** UPTAKE IS TRIVIAL AND IS FRONTLINE-WORKER ONLY. Tshopo 3,576 of 11,703
#     targeted (30.6%) by 19 Sep; Bas-Uele 987. Against 7,727 cases. NO RING
#     VACCINATION OF CONTACTS is described anywhere - PPL/TPL (frontline worker)
#     targeting only, which does not interrupt community transmission chains.
#     The programme is also fragile: Tshopo holds 424 THAWED doses expiring
#     24 September and the Bafwasende site was only just activated.
#   * THERAPEUTICS ARE ALL INVESTIGATIONAL WITH NO EFFICACY READOUT. PARTNERS
#     (MBP134 + remdesivir, WHO-sponsored) has "no interim efficacy results
#     reported to date". EBO-PEP (obeldesivir PEP, target 998) plans its interim
#     analysis at 50% recruitment, not yet reached.
#   * THE LICENSED ZAIRE mAbs ARE ABSENT FROM EVERY DOCUMENT. Neither Inmazeb
#     (REGN-EB3) nor Ebanga (ansuvimab) is proposed by WHO, Africa CDC or ECDC,
#     consistent with their being ZEBOV-specific.
#   * ECDC CDTR37, verbatim: "Unlike Orthoebolavirus zairense, there are
#     currently no licenced vaccines or specific treatments for Bundibugyo virus
#     disease." WHO DON617: "no approved vaccines or specific treatments
#     currently exist for BVD."
# CONCLUSION: the pharmaceutical contribution to incidence over the next four
# weeks is effectively ZERO. WEEK 38's DECLINE IS THEREFORE NON-PHARMACEUTICAL -
# it must come from isolation, contact tracing, safe burials, IPC rings and
# community engagement, and the measured improvements in exactly those indicators
# (IPC rings Ituri ~30% -> 61-71% and Nord-Kivu ~33% -> 56-82%, swab coverage
# 66.9% -> 82-92%, contacts under follow-up +18%, Nord-Kivu beds 145.6% -> 95.6%)
# are the mechanism on offer. That matters for the forecast: NON-PHARMACEUTICAL
# GAINS ARE REVERSIBLE. They depend on supplies, staffing and community consent,
# every one of which has failed somewhere in this outbreak in the last month.
# It is a substantial part of why `reacceleration` is the largest change
# component at every horizon in the turning-point block.
