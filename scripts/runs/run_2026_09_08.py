"""BDBV forecast run parameters - forecast_date 2026-09-08.

Full reasoning and provenance: forecasts/all/methods/2026-09-08.md.

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Re-verified
this run against INSP SitReps N-0109..N-0115 (each carrying an explicit
`Date de rapportage` / `Date de publication` pair) and against WHO AFRO Weekly
External Situation Report 16, "Data as of 30 August 2026", whose cumulative
6,100 / 2,950 and weekly-new 516 / 270 reproduce last run's anchor and week-35
figure exactly. Epi week 36 = Mon 31 Aug - Sun 6 Sep 2026.

*** SITREP NUMBERING TRAP, NEW THIS RUN AND IT WOULD HAVE COST A DAY.
    The previous rule N = (day of August) + 78 held only through 31 Aug. From
    5 September the POST TITLE drifts one day ahead of the REPORTING DATE:
      title "N 113/MVEBDB/04/09" -> file ..._113_04_09_2026.pdf -> reports 04 Sep
      title "N 114/MVEBDB/06/09" -> file ..._114_05_09_2026.pdf -> reports 05 Sep
      title "N 115/MVEBDB/07/09" -> file ..._115_06_09_2026.pdf -> reports 06 Sep
    The 6 Sep anchor is therefore in N-0115, NOT N-0114. Key on the PDF's own
    `Date de rapportage`, never on the post title. There is no gap: 31 Aug ->
    6 Sep is N-0109 -> N-0115, seven consecutive days.
CALENDAR TRAP, unchanged and still live: ECDC's CDTR uses Saturday-Friday weeks.
Its week-36 issue is titled "29 August to 4 September 2026" but carries a
2 SEPTEMBER data cut-off; its live page carried 5 Sep data when updated 7 Sep;
and the week-36 PDF is served under a week-26 filename. Never align by label.

*** THE SUBSTANTIVE READ, AND IT REVERSES LAST WEEK'S:
    WEEK 36 CAME IN AT 586 CASES / 276 DEATHS, UP FROM 516 / 270.
    The two-week decline that the 2026-09-01 run treated as a genuine turn did
    NOT continue. Seven weekly-new values now read 567, 540, 579, 640, 563, 516,
    586 - a NOISY PLATEAU with a mean of 570, a coefficient of variation of
    0.068, and a compound drift of 1.0055/week over six steps. This run stops
    calling a direction and forecasts the plateau, because that is what the data
    are. Secondary and more worrying: the GROWTH HAS RELOCATED FROM ITURI TO
    NORD-KIVU (weekly factors 0.967 vs 1.88), and DETECTION EFFORT COLLAPSED
    ~50% across the same week in which cases rose 13.6%. ***
"""

from datetime import date

FORECAST_DATE = date(2026, 9, 8)
ANCHOR_DATE = date(2026, 9, 6)          # end of epi week 36
CURRENT_WEEK_ENDING = date(2026, 9, 6)
HORIZON_DATES = [date(2026, 9, 13), date(2026, 9, 20),
                 date(2026, 9, 27), date(2026, 10, 4)]

# ---------------------------------------------------------------- affected set
# DRC ALONE, unchanged from last run. Four independent publishers converge and
# none of them records a case anywhere else:
#   * WHO AFRO Weekly External Situation Report 16 (data 30 Aug), verbatim:
#     "Both Uganda and France have not reported new cases for more than 42 days.
#     The outbreak in these countries is considered over by WHO's norm of 42 days
#     without any cases."
#   * Africa CDC Bundibugyo Situational Report / Executive Brief 109 (published
#     7 Sep, data cut 4 Sep), verbatim: "The outbreak remains active exclusively
#     in DRC." Brief 105 (1 Sep): "DRC remains the only active outbreak setting."
#   * ECDC has RENAMED its live page from "...DRC and Uganda" to "Ebola disease
#     outbreak in the Democratic Republic of the Congo" - an institutional
#     signal that the affected set is now DRC-only - and its importation ledger
#     (Germany x2 US medevacs, France x1) is UNCHANGED.
#   * Africa CDC Epidemic Intelligence weekly (data 31 Aug): "the DRC remains the
#     only active outbreak setting".
# Uganda's closure holds with no recurrence and no alert; totals frozen at 20
# confirmed / 2 deaths. France (1) and Germany (2) stay excluded - the spec
# excludes recovered medevac-only cases explicitly.
#   DATE DISCREPANCY, recorded and immaterial: ECDC's live page and CDTR week 36
#   say WHO declared Uganda over on 25 Aug, the CDTR body text says 27 Aug,
#   Wikipedia says 26 Aug, Uganda's own MoH dashboard is frozen at 28 Jul, and
#   WHO AFRO / Africa CDC / DON616 give 27 Aug. 27 August is used.
#   EVIDENCE-QUALITY CAVEAT, new this run and carried into the spread section:
#   Uganda's official EVD dashboard (evd-daily.health.go.ug) has published NO
#   alert data since 28 July 2026. Uganda's clean sheet is ATTESTED by WHO, not
#   independently evidenced by its own surveillance output.
COUNTRIES = ["Democratic Republic of the Congo"]

# The DRC's nine land neighbours, i.e. the spec's set minus the affected set.
# Unchanged from last run. Ordered by this run's assessed importation risk,
# highest first. Kenya remains OUT - it has no DRC land border, and the IHR
# Emergency Committee's 24 Aug temporary recommendations name exactly these nine
# States Parties in the HIGH tier while Kenya's name does not appear at all.
#   DISAGREEMENT RECORDED, unchanged: Africa CDC's elevated-risk list still
#   includes Kenya and Ethiopia while excluding Uganda and the Republic of the
#   Congo, and WHO's own list of nine countries that completed repeat readiness
#   assessments INCLUDES Kenya and EXCLUDES Burundi - i.e. WHO's readiness list
#   and WHO's own IHR tier list do not agree with each other. Not reconciled.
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

# --------------------------------------------------------------------- anchor
# *** NO IMPUTATION. ALL SEVEN DAYS 31 AUG - 6 SEP ARE PRIMARY-SOURCED. ***
# INSP SitReps N-0109..N-0115, one per day, fetched as PDFs from insp.cd (the
# working host; www.insp.gouv.cd serves an expired certificate). See the
# numbering trap in the module docstring - the anchor is in N-0115, not N-0114.
#
#   date        SitRep   cum cases  cum deaths   CFR    stated 24h new   delta
#   Sun 30 Aug  N-0108       6,100      2,950   48.4%      (last anchor)
#   Mon 31 Aug  N-0109       6,186      3,007   48.6%        86 / 57     86 / 57
#   Tue 01 Sep  N-0110       6,250      3,039   48.6%        64 / 32     64 / 32
#   Wed 02 Sep  N-0111       6,342      3,072   48.4%        92 / 33     92 / 33
#   Thu 03 Sep  N-0112       6,436      3,095   48.1%        94 / 23     94 / 23
#   Fri 04 Sep  N-0113       6,522      3,134   48.1%        86 / 39     86 / 39
#   Sat 05 Sep  N-0114       6,604      3,175   48.1%        82 / 41     82 / 41
#   Sun 06 Sep  N-0115       6,686      3,226   48.3%        82 / 51     82 / 51
#
# ZERO silent retrospective additions, for the second week running: on every one
# of the seven days the change in the cumulative equals the SitRep's own stated
# 24h count, for BOTH cases and deaths, and the six provincial series close the
# same way and sum to the national total daily. The seven stated daily new counts
# sum to exactly 586 / 276. Stated CFRs reproduce from the cumulative pair to the
# printed decimal on all seven days.
#
# NO REVISION to week 35 or earlier. N-0109 opens from 6,100 / 2,950 and adds
# exactly 86 / 57; no backward restatement appears anywhere in N-0109..N-0115.
# Last week's anchor is independently re-confirmed by WHO AFRO Weekly External
# Situation Report 16, "Data as of 30 August 2026": "6100 confirmed cases,
# including 2950 deaths (CFR 48.4%)" and "516 confirmed cases and 270 confirmed
# deaths have been reported" since Report 15. UNLIKE LAST WEEK, NO CORRECTION TO
# THE PRIOR ANCHOR IS NEEDED - the 2026-09-01 run's 6,100 / 2,950 was exactly
# right, because it too was fully sourced rather than imputed.
#
# ONE TRANSCRIPTION DEFECT IN THE SOURCE, recorded, immaterial to the anchor:
# N-0115's narrative paragraph reads "Depuis le début de l'épidémie jusqu'au 05
# septembre 2026, 6 686 cas confirmés dont 3 226 décès" - a copy-paste leftover
# from N-0114. The header (`Date de rapportage : 06 septembre 2026`), the FAITS
# SAILLANTS, Tableau 1 ("...au 06 septembre 2026"), Tableau 2, Tableau 3 and
# MESSAGES CLES all say 6 September, and N-0114 independently gives 6,604 / 3,175
# for 5 Sep. 6,686 / 3,226 is the 6 September figure.
#
# Cross-source verification, each an independent publisher, each matching the
# INSP day at its own stated cut-off exactly:
#   ECDC CDTR week 36 (published 4 Sep), cut 2 Sep: 6,342 / 3,072      = N-0111
#   Africa CDC Executive Brief 108 (3 Sep), cut 3 Sep: 6,436 / 3,095   = N-0112
#   Africa CDC Executive Brief 109 (7 Sep), cut 4 Sep: 6,522 / 3,134   = N-0113
#   ECDC live page (updated 7 Sep 14:25), cut 5 Sep: 6,604 / 3,175     = N-0114
#     - and ECDC's provincial table for that day replicates INSP digit for digit:
#       Ituri 5,326/2,398, Nord-Kivu 1,000/659, Haut-Uele 249/105, Tshopo 22/9,
#       Bas-Uele 4/3, Sud-Kivu 3/1.
# This is the most heavily cross-validated anchor week of the series.
#
# LATEST ACTUAL AND ANCHOR: 6,686 confirmed cases / 3,226 confirmed deaths at
# Sunday 6 Sep (INSP N-0115), CFR 48.3%. DRC has reported ZERO probable cases and
# ZERO probable deaths at national level at any point, so confirmed = total.
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 6686, "deaths": 3226},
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
#                                                12 Aug Haut-Uele retrospective
#                                                batch, N-090)
#   wk34 2026-08-23  5584 / 2680    563 / 302
#   wk35 2026-08-30  6100 / 2950    516 / 270
#   wk36 2026-09-06  6686 / 3226    586 / 276   (all 7 days sourced, nothing to
#                                                de-contaminate)
# Do NOT chain across the 31 May case-definition break.
#
# *** THE CENTRAL READ: THIS IS A PLATEAU, NOT A TREND. ***
# Step ratios: 1.357, 1.233, 0.952, 1.072, 1.105, 0.880, 0.917, 1.136.
# Over the last SEVEN weekly values (567, 540, 579, 640, 563, 516, 586) the mean
# is 570.1, the median 567, the range 516-640, the coefficient of variation
# 0.068, and the compound drift 1.0055/week. Six of the eight steps are within
# +/-14% of unity and they alternate in sign. The sd of the log step over those
# six steps is 0.107; over all eight it is 0.150.
#
# *** LAST RUN'S DIRECTIONAL CALL IS RETRACTED, AND THE RETRACTION IS THE POINT.
#     The 2026-09-01 run argued at length that 640 -> 563 -> 516 was a genuine
#     turn rather than a reporting artefact, and it marshalled real evidence for
#     it (falling positivity on rising volume, Rt straddling 1, Ituri Rt 0.91,
#     the completeness failure clearing). That evidence was not wrong; the
#     inference from two points was. Week 36 came in at 586. This is the THIRD
#     time in this series that a two-point run has been extrapolated and then
#     reversed - the 2026-07-28 run over-read growth (realised/forecast 0.70),
#     the 2026-08-18 run over-read growth again (0.77), and the 2026-09-01 run
#     over-read decline (1.18). THE NULL OF "NO NET CHANGE" HAS BEATEN EVERY
#     DIRECTIONAL CALL THIS SERIES HAS MADE. This run therefore forecasts the
#     plateau and puts its uncertainty in the intervals, not in the median. ***
#
# TRACK RECORD AT +1, weekly-new cases, now six runs:
#   wk31 540 vs 770 = 0.70 | wk32 579 vs 535 = 1.08 | wk33 640 vs 530 = 1.21
#   wk34 563 vs 729 = 0.77 | wk35 516 vs 610 = 0.85 | wk36 586 vs 498 = 1.18
#   geometric-mean realised/forecast = 0.943 (deaths 0.930). The ~10% over-
#   prediction bias recorded last week has largely unwound; the residual bias is
#   ~6% and no longer worth a large correction. What HAS been consistently wrong
#   is the DIRECTION, four times out of six.
#
# THE STRUCTURAL FACT OF THE WEEK: GROWTH HAS RELOCATED FROM ITURI TO NORD-KIVU.
#   province      cum 6 Sep   wk36 new   wk35 new   weekly factor   CFR
#   Ituri         5,365/2,426   +349       +361        0.967        45.2%
#   Nord-Kivu     1,039/  681   +203       +108        1.880        65.5%
#   Haut-Uele       253/  106    +31        +41        0.756        41.9%
#   Tshopo           22/    9     +3         +4        0.750        40.9%
#   Bas-Uele          4/    3      0         +2        0            75.0%
#   Sud-Kivu          3/    1      0          0        -            33.3%
#   Ituri's share of the cumulative fell 82.3% -> 80.2%, below 81% for the first
#   time. On 6 Sep Nord-Kivu matched Ituri case-for-case (39 vs 39) for the first
#   time - N-0115, verbatim: "L'Ituri demeure l'épicentre ... concentrant 80,2 %
#   des cas confirmés cumulés et 47,6% des nouveaux cas ... ex aequo avec la
#   province du Nord-Kivu". Nord-Kivu's surge is BROAD, not one zone: Katwa +67,
#   Butembo +43, Beni +38, Musienene +15 - the Beni-Butembo-Katwa corridor - plus
#   ONE NEW HEALTH ZONE, KAYNA (N-0113, 4 Sep), the only new zone nationally all
#   week, taking the national count 60 -> 61 of 151.
#   CORROBORATION from WHO AFRO SitRep 16's 21-day comparison (10-30 Aug vs
#   20 Jul-9 Aug): national -12.2% cases / -10.1% deaths, but Ituri -21.6% /
#   -19.2% against Nord-Kivu +33.2% / +15.7% and Haut-Uele +12.4% / +35.1%.
#   Ituri's share of NEW cases fell 81.8% -> 73.0%; Nord-Kivu's rose 13.1% ->
#   19.8%. Biggest zone declines Mongbwalu 183->44 (-76.0%) and Nizi 277->182;
#   biggest rises Wamba 8->48 (+500%), Isiro 18->51, Mangala 53->126, Beni 30->66.
#
# THE COUNTERVAILING FACT, AND IT CUTS THE OTHER WAY ON THE *REPORTED* SERIES:
# DETECTION EFFORT COLLAPSED ~50% IN THE SAME WEEK THAT CASES ROSE 13.6%.
#   alerts        2,445 (31 Aug) -> 1,406 (6 Sep), and N-0112 flags explicitly
#                 "une baisse de 31,3 % de la notification globale des alertes"
#   validated suspects   454 -> 215  (-53%)
#   transfers to CT/CTE  246 ->  99  (-60%)
#   national contact follow-up   89.0% (1 Sep) -> 85.3% (6 Sep), monotonic from
#                 3 Sep and now only "presque similaire au seuil de 85 %"
#   global report completeness   83.7% -> 76.2% (Bas-Uele 34.6%, Sud-Kivu 55.5%,
#                 Haut-Uele 64.0%)
#   Ituri IPC rings opened around cases   53.3% -> 21.7% (15 of 69)
#   Ituri strategic PoE/PoC functional    9.1% (1 of 11) ALL WEEK - Avakubi shut
#                 for insecurity, four (Nzebi, Galay, Pluto, Bey) ON STRIKE FOR
#                 NON-PAYMENT, two unreachable
#   samples analysed nationally   506, 484, 408, 514, 575, 404, 456 per day
#                 against a stated capacity of >3,036/day, i.e. 13-19% of it
# A rising case count on collapsing detection effort is the signature of a
# DETECTION-LIMITED series. It means the reported 586 is more likely a floor than
# a ceiling, and it is why this run does not read the rebound as a pure signal
# either - the reported metric is being pulled in both directions at once.
#
# COMPOSITIONAL PROJECTION, re-weighted from this week's provincial structure,
# with Ituri at its own 0.94-0.97/week (its 21-day figure implies 0.921) and
# Nord-Kivu's 1.88 damped hard toward 1.30/1.18/1.10/1.05 (a doubling cannot
# repeat: sustaining 1.88 would give 203 -> 2,538 in four weeks, which is
# unprecedented and would exceed the province's entire cumulative):
#   +1 ~625, +2 ~651, +3 ~663, +4 ~660, four-week increment ~2,599.
# With harder Nord-Kivu damping (1.15/1.08/1.04/1.02) the same arithmetic gives
# ~603/609/608/601 and an increment of ~2,423. The projection is therefore
# dominated by an assumption this run cannot yet test, which is a reason to sit
# below it rather than on it.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        # Base 586, factors 1.014, 1.012, 1.005, 0.995: a near-flat plateau
        # settling at ~600/week. Four-week increment 2,400.
        # FOUR INDEPENDENT CROSS-CHECKS on that increment:
        #   * epiforecasts build 1658 implied path over this window: ~2,221 (-7%)
        #   * flat-at-586 null:                                       2,344 (-2%)
        #   * seven-week mean of 570/week:                            2,280 (-5%)
        #   * compositional province-mix projection:           2,423 to 2,599
        #   The adopted path sits just above the flat null and below the
        #   compositional projection, which is where a plateau read with a
        #   genuine but undampable Nord-Kivu acceleration belongs.
        # *** AGREEMENT WITH THE PUBLISHED MODEL, much closer than last week.
        #     epiforecasts build 1658 / v1.17.0 (data cut 1 SEPTEMBER = SitRep
        #     110, so it has NOT seen week 36) projects weekly new confirmed of
        #     595, 552, 519, 527 for the weeks to 8/15/22/29 Sep, with cumulative
        #     6,844 / 7,408 / 7,936 / 8,519. Their 8 Sep median of 594.5 against
        #     a realised week-36 of 586 is a 1.5% miss - they have the LEVEL
        #     right. Interpolating their path to this run's anchor date gives
        #     ~6,675 at 6 Sep against the actual 6,686: 0.16% out. Extending
        #     their 29 Sep cumulative to 4 Oct gives ~8,896 against this run's
        #     9,086, i.e. this run sits ~2.1% ABOVE them - against ~9% BELOW them
        #     last week. The remaining gap is the Nord-Kivu term, which their
        #     national-level fit does not carry.
        #     THEIR OWN SCORING SUPPORTS SITTING SLIGHTLY ABOVE THEM: pooled
        #     across releases their confirmed-case stream has bias +0.20 (i.e.
        #     over-prediction) but their confirmed-DEATH stream has bias -0.48
        #     (under-prediction), and their 90% coverage is ~1.00 on every stream.
        #     Their national Rt is now 0.969 (30% CrI 0.886-1.020, 90% 0.698-
        #     1.327) - the first build with a median below 1 - but that too is
        #     fitted to data ending 1 September.
        "cases":  {1: 594, 2: 601, 3: 604, 4: 601},
        # deaths = 0.495/0.500/0.505/0.507 x same-week cases. Observed genuine
        # same-week ratios: wk31 0.476, wk32 0.499, wk33 0.569, wk34 0.536,
        # wk35 0.523, wk36 0.471 - the four-week mean is 0.525 and week 36 is the
        # lowest since wk31. The path sits between the two, and RISES gently
        # across the horizons for one specific compositional reason: Nord-Kivu's
        # provincial CFR is 65.5% against Ituri's 45.2%, so as Nord-Kivu's share
        # of incidence grows the national death/case ratio must drift up.
        # FOR a lower ratio: national beds 1,308 -> ~1,376 with Haut-Uele 120 ->
        # 128; cumulative recoveries 1,383 -> 1,563; 22-24 active laboratories
        # with throughput at only 13-19% of capacity, so testing is NOT the
        # binding constraint; Ituri aggregate occupancy only 49.5%.
        # AGAINST it, and why the ratio is held near 0.50 rather than allowed to
        # fall toward week 36's 0.471: NORD-KIVU RAN AT 100-129% BED OCCUPANCY ON
        # EVERY SINGLE DAY OF THE WEEK ON A FIXED 220 BEDS, WITH ZERO BEDS ADDED,
        # and on 3 Sep "plus de la moitié des patients (51,7 %) sont pris en
        # charge dans des ESS non normés"; the Katwa CTE under construction drew
        # "une menace de la population de brûler le centre de traitement"
        # (N-0113); Bas-Uele still has NO standard-compliant ETC and NO ambulance
        # ("l'absence de CTE/CT normé et d'ambulance demeure", N-0111..N-0115);
        # Ituri's CTE/CT at Nizi, Mambasa and Mandima are saturated on the
        # suspect side with 39 patients in a critical state (N-0115); 5 Ituri
        # ambulances are immobilised for lack of hygienists and nurses and only
        # 16 of 32 organised transfers succeeded (50%) on 6 Sep; and the
        # COMMUNITY SHARE OF CONFIRMED DEATHS ROSE AGAIN, from 63.3% in week 35
        # to 75.0% in week 36 (207 community / 69 intra-CTE).
        # Implied cumulative CFR drifts 48.3% -> 48.4 -> 48.5 -> 48.6 -> 48.8%,
        # sitting almost exactly on epiforecasts build 1658's delay-corrected
        # confirmed CFR of 48.6% (90% CrI 43.2-55.1%) and inside its structural
        # CFR of 46.7% (37.5-58.6%).
        "deaths": {1: 294, 2: 301, 3: 305, 4: 305},
    },
}

# Multiplicative quantile factors on the weekly-new median.
# *** MATERIALLY TIGHTENED THIS RUN, AND THE REASON IS MEASURED CALIBRATION
#     RATHER THAN CONFIDENCE. Across all 28 resolved forecast/outcome pairs this
#     series has produced, the 90% bands contained the outcome 28 times out of 28
#     (nominal 90%) and the 50% bands 19 times out of 28, i.e. 67.9% (nominal
#     50%). Both are too wide, and the 90% band is too wide by a wide margin.
#     Three further pieces of evidence point the same way:
#       * A pure random walk fitted to the log weekly steps gives sd 0.107 over
#         the last six steps and 0.150 over all eight, implying a +1 90% band of
#         x0.78-1.28 and a 50% band of x0.90-1.11 - far tighter than anything
#         used so far.
#       * epiforecasts' own one-week-ahead 90% PI is 406-858 around a median of
#         594.5, i.e. x0.68-1.44; their 30% CrI is x0.91-1.09.
#       * That model's own scoring table records ~1.00 coverage at the 90% level
#         on every stream, i.e. it is over-wide too, and it says so.
#     The bands below are still WIDER than the fitted random walk, deliberately:
#     the sd is estimated from eight points, and a compositional regime change of
#     exactly the Nord-Kivu kind is what breaks a fitted volatility. +1 moves
#     from x0.50-2.20 to x0.65-1.62. At +1, 594 x (0.65, 1.62) = 386-962, which
#     CONTAINS epiforecasts' 406-858 in full. ***
WEEKLY_FACTORS = {
    1: {"lo90": 0.65, "lo50": 0.87, "hi50": 1.18, "hi90": 1.62},
    2: {"lo90": 0.55, "lo50": 0.82, "hi50": 1.26, "hi90": 1.92},
    3: {"lo90": 0.47, "lo50": 0.78, "hi50": 1.34, "hi90": 2.20},
    4: {"lo90": 0.42, "lo50": 0.75, "hi50": 1.42, "hi90": 2.48},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last
# weekly spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 2,400 -> cumulative 90% band 7,910-11,606.
# epiforecasts' 90% CrI for cumulative confirmed by 29 Sep is 7,598-10,143; scaled
# to 4 Oct theirs would run roughly 7,800-10,700. This run is comparable at the
# bottom and wider at the top, which is the correct asymmetry when the identified
# risk is an uncontained Nord-Kivu rather than a faster-than-expected decline.
# The CDC MMWR benchmark is now AVAILABLE but is still NOT usable as a numeric
# anchor: mm7535e1 (published 1 Sep, data to 21 Aug) is a Notes-from-the-Field
# operational-indicator piece carrying no Rt, no projection and no ascertainment
# estimate. It is used below for surveillance quality instead.
INCREMENT_FACTORS = {
    1: {"lo90": 0.65, "lo50": 0.87, "hi50": 1.18, "hi90": 1.62},
    2: {"lo90": 0.60, "lo50": 0.85, "hi50": 1.22, "hi90": 1.78},
    3: {"lo90": 0.55, "lo50": 0.82, "hi50": 1.27, "hi90": 1.95},
    4: {"lo90": 0.51, "lo50": 0.80, "hi50": 1.32, "hi90": 2.05},
}

# No DISCRETE_COUNTS this run: the DRC is nowhere near a near-zero count process.

# ------------------------------------------------------------- turning points
# Regimes classified by the NET change at the end of +k versus now (endpoint, not
# the extreme touched; up-then-down => plateau).
# CURRENT DRC REGIME, restated because it CHANGED this week: an OSCILLATING
# PLATEAU around 570-600 weekly-new, internally composed of a declining Ituri and
# an accelerating Nord-Kivu. So `continued_trend` means THAT regime persisting -
# the central path above, holding within the observed oscillation band near
# 590-605; `reacceleration` means a net upward break, weekly incidence ending
# materially above the plateau band and rising; `peak_decline` means a decisive
# and sustained decline materially below the band; `plateau` means a substantial
# excursion that nets back to roughly flat, or the oscillation damping out into a
# settled level - the spec's up-then-down case.
#
# Africa CDC reached the same characterisation independently at its 2 Sep
# briefing, calling this a "plateau phase" on its own Saturday-week series (537
# for the week of 10 Aug, then 464 and 479) - while cautioning, in the single
# most useful sentence anyone published this week, that A SIMILAR PLATEAU IN JUNE
# WAS FOLLOWED BY A SURGE. That is exactly why `reacceleration` is the largest
# directional component at every horizon here.
#
# FOR reacceleration, and this is the strongest evidence set this run has:
#   * NORD-KIVU NEARLY DOUBLED (108 -> 203, factor 1.88) on a BROAD front (Katwa
#     +67, Butembo +43, Beni +38, Musienene +15), added the week's only new
#     health zone (Kayna, 4 Sep), and ran 100-129% bed occupancy EVERY DAY on a
#     FIXED 220 beds with ZERO beds added. Its provincial CFR is 65.5%. Suspects
#     are being held in "structures non normées". This is a mechanical
#     amplification pathway in the fastest-growing province.
#   * ONLY 15-20% OF NEW CASES ARE PREVIOUSLY IDENTIFIED CONTACTS against a >90%
#     target, with 10.6 contacts listed per case against a >=20 target (CDC MMWR
#     mm7535e1, 1 Sep, data to 21 Aug). Africa CDC put the EFFECTIVE contact-
#     tracing rate at just 19% once adjusted for short contact lists (2 Sep).
#     Tedros, 2 Sep, verbatim: "many deaths are among people who were not on a
#     list of known contacts. That means there are chains of transmission we
#     don't know about."
#   * ALL FIVE of MMWR's critical response indicators are below target: alerts
#     investigated <24h 83% (>90%), tracing completeness 82% (>95%), lab testing
#     of validated alerts 72% (>90%), positivity 24% (0%), deaths outside an ETU
#     59% (0%); safe-burial teams present in only 49% of affected health zones.
#   * WHO's IPC assessment of 947 facilities scores average IPC at 38.0%, with
#     74% rated "Insufficient" and only 2% at >=80%; PPE scores 11%.
#   * SCHOOLS REOPENED 1 SEPTEMBER including Bunia, over the objection of the
#     Ituri teachers' union. With an incubation mean of ~6.1-6.6 days plus the
#     onset-to-report delay, a 1 September mixing event lands in +1 to +3.
#   * The health-zone recurrence prior is unchanged and strong: of 17 zones that
#     completed 21 days with no newly attributed case by 2 Aug, TEN recurred -
#     58.8% (95% exact CI 32.9-81.6%) - K-M cumulative recurrence 20.0% by day 7
#     and 48.7% by day 21 (Preprints.org 10.20944/preprints202608.0905.v1).
#   * The isolation-leakage analysis is now formally on medRxiv (10.64898/
#     2026.08.25.26361360, posted 31 Aug): R0 3.67 (95% HDI 2.0-5.7), leakage
#     rho ~0.034/day, leakage raising R from ~3.2 to >5 and lifting the minimum
#     detection probability required for control from 0.73 to 0.87. Confirmed
#     escapes continued this week - one in Haut-Uele (an "évadée confirmée" at
#     Nduka who refused to return to the CTE, with 22 contacts listed on her
#     route), one in Katwa (Nord-Kivu), one in Tshopo.
# FOR peak_decline:
#   * ITURI, still 80.2% of the epidemic, is genuinely declining: -21.6% cases
#     and -19.2% deaths on WHO's 21-day comparison, weekly factor 0.967, with
#     Mongbwalu -76.0% and Nizi -34.3%.
#   * epiforecasts' national Rt median is 0.969, BELOW 1 FOR THE FIRST TIME, and
#     its projected weekly incidence declines to ~520-550.
#   * WHO AFRO SitRep 16 records the first sustained national decline of the
#     outbreak (-12.2% cases / -10.1% deaths over 21 days) and 10 health zones
#     with zero cases in the last 21 days.
#   * A $1.3bn revised 180-day plan launched in Kinshasa on 4 September, and
#     the Lancet ID network study (2 Sep, 10.1016/S1473-3099(26)00464-0) finds
#     enhanced operations ALONE (70% detection, 80% tracing) would cut mortality
#     by 81.6% (95% UI 73.1-87.7) - i.e. a non-pharmaceutical decline is
#     mechanically available if the response actually scales.
# AGAINST BOTH, and why `plateau` stays large: WHO AFRO SitRep 16 disowns its own
# decline, verbatim - "This decline should be interpreted cautiously given
# potential reporting delays and retrospective data reconciliation and does not,
# on its own, establish that transmission is declining" and "The overall decline
# in reported cases and deaths is encouraging but does not yet indicate that the
# outbreak is under control. Transmission is becoming increasingly
# heterogeneous". Heterogeneity between a shrinking epicentre and a growing
# periphery is arithmetically the most likely thing to net out flat, and the
# no-net-change null has outperformed every directional call this series has
# made.
# peak_decline is held BELOW last week's values at +1 and +2 (0.05/0.10 ->
# 0.05/0.08) because the two-week decline that justified raising it has been
# falsified. reacceleration is raised at every horizon (0.14/0.15/0.15/0.15 ->
# 0.13/0.16/0.18/0.19) on the Nord-Kivu evidence.
# Death-side change is held <= case-side at the same horizon, per the spec, and
# the lag is directly visible: deaths rose only 2.2% (270 -> 276) against cases'
# 13.6%, so the death series is tracking the case series with roughly a one-week
# delay rather than moving with it.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.13, 0.17, 0.05), 2: (0.16, 0.19, 0.08),
                   3: (0.18, 0.20, 0.11), 4: (0.19, 0.20, 0.14)},
        "deaths": {1: (0.11, 0.14, 0.03), 2: (0.14, 0.17, 0.06),
                   3: (0.16, 0.19, 0.09), 4: (0.17, 0.19, 0.12)},
    },
}

# -------------------------------------------------------------------- spread
# Cumulative probability of a BDBV outbreak in each neighbour over the next four
# weeks. Formal classifications in force, all re-verified and ALL UNCHANGED:
#   * IHR EMERGENCY COMMITTEE: no third meeting. PHEIC maintained, explicitly not
#     a pandemic emergency. Tiers unchanged: VERY HIGH - DRC; HIGH - the nine
#     land-border States Parties; LOW - all others, Kenya included.
#   * WHO RAPID RISK ASSESSMENT v4 (20 Aug) remains the latest - v5 and v6 probed
#     directly, both 404. SitRep 16 re-cites v4 explicitly. Names "Uganda, the
#     Central African Republic and South Sudan ... of particular concern for
#     importation".
#   * WHO's Q3 2026 BVD-specific READINESS SCORES stand unrevised: Rwanda 94%,
#     Zambia 70%, South Sudan 65%, Angola 64%, Tanzania 53%, Republic of the
#     Congo 50%, CAR 38%; no data for Burundi or Kenya.
#   * No new DON (DON617-622 all 404), no AFRO SitRep 17, no CDTR week 37.
# NO per-country numeric probability exists in any published document, so the
# numbers below are this run's.
#
# THE DOMINANT DOWNWARD SIGNAL, now at ELEVEN CONSECUTIVE WEEKS with zero
# detected international exportation. ECDC's live page (updated 7 Sep) carries an
# importation ledger unchanged since 13 July: two US medevacs to Germany and one
# case in France, all recovered. Africa CDC (data 31 Aug and 4 Sep): "the DRC
# remains the only active outbreak setting" / "The outbreak remains active
# exclusively in DRC". No neighbour published a single suspected case, alert or
# negative-test announcement in the window.
#
# AND THE WEEK'S OWN EPIDEMIOLOGY IS UNIFORMLY QUIET AT EVERY FRONTIER. Every
# border-facing health zone recorded ZERO new confirmed cases 31 Aug - 6 Sep:
#   Uganda axis    Mahagi 0, Adja 0, Aru 0, Ariwara 0, Aungba 0, Mambasa 0,
#                  Boga 0, Kambala 0, and Mutwanga 0 (the Kasindi crossing)
#   Rwanda axis    Goma 0 (still 1 cumulative case, 0 deaths); Rutshuru and
#                  Nyiragongo never affected
#   Burundi axis   Miti-Murhesa 0 (~28 days quiet); Uvira and Fizi never affected
#   S. Sudan axis  Faradje, Aba, Dungu, Niangara, Watsa ALL never affected, and
#                  Haut-Uele decelerated hard, from +122% last week to +11.5%
#   CAR axis       Bondo, Ango, Monga never affected; Bas-Uele COMPLETELY FLAT
#                  all week at 4 cases in 3 zones
#   RoC / river    Bafwasende 0; the Kisangani cluster +3
#
# THE ONE STRUCTURAL CHANGE, AND IT REVERSES LAST WEEK'S ROTATION ARGUMENT:
# THE NORD-KIVU CHAIN IS NOW PROPAGATING SOUTH, TOWARD RWANDA. Last week's run
# rested Rwanda's downgrade on Nord-Kivu's growth being "250-350 km north of
# Rwanda". KAYNA, the week's only new health zone, sits in Lubero territory on
# the RN2 ADJACENT TO RUTSHURU - roughly 180 km from Goma and moving toward it,
# not away. Lubero also gained cases, and Radio Okapi documents >6,256 displaced
# households in Lubero-Centre without soap or handwashing kits. Bunagana
# (Rutshuru, M23-held) has been an officially open Uganda crossing since 10 July
# 2025, i.e. a standing channel at the south end of that same axis. That premise
# is therefore withdrawn and Rwanda is moved back up.
#
# MOVES THIS WEEK, each evidence-driven:
#   * UGANDA DOWN, .12 -> .10 at +4, and it stays first only on structural
#     connectivity (15 prior importations, the Ituri border, Kampala at 10% of
#     long-distance destinations in IOM DTM flow monitoring). Every Ugandan-
#     facing Ituri zone and Mutwanga recorded zero cases; the passenger border
#     has been closed since 27 May with no reopening announced and border markets
#     still shut. RESTRAINTS ON GOING LOWER: a validated live suspect at the
#     PoC Foner Kasindi (ZS Mutwanga) on 5 Sep, i.e. at the main Beni-Kasindi-
#     Mpondwe crossing; an 87-year-old validated at PoE Kasenyi (ZS Tchomia) on
#     the Lake Albert port facing Uganda on 31 Aug; only 9.1% of Ituri's
#     STRATEGIC PoE/PoC functional, four of them on strike for non-payment; and
#     UGANDA HAS PUBLISHED NO ALERT DATA SINCE 28 JULY, so its clean sheet is
#     attested rather than evidenced. local_transmission stays far below
#     imported_case because Uganda demonstrably contained 15 importations with
#     only 5 secondary cases and zero community transmission.
#   * CAR UP, .07 -> .08 at +4, and it now carries the highest local/imported
#     ratio of any neighbour. THE CAR FRONTIER ITSELF LIT UP FOR THE FIRST TIME:
#     Bas-Uele logged 15 PoE alerts across the week (0,0,4,3,6,5,2), including two
#     on 6 Sep at "PoC PK3 Mboti (AS Mboti, ZS d'Ango)" - ANGO IS A CAR-FRONTIER
#     ZONE - all verified and all invalidated; and WHO stood up TWO NEW PoC on
#     4 Sep, "PK3 Ango et PK5 Dakwa", equipped with handwashing stations,
#     thermoflashes and leggings. Against that, Bas-Uele's own case count did not
#     move at all. CAR's readiness is 38%, the lowest of any neighbour; it has a
#     concurrent cholera outbreak; it was excluded from the Lancet spillover model
#     entirely so no published importation probability exists for it; its PoE
#     reporting completeness fell to 34.6% (9 of 26); and the Ervebo campaign
#     there is SUSPENDED for stock-out with no micro-plans in any of the six
#     priority zones (Aketi, Ango, Bili, Buta, Ganga, Viadana).
#   * SOUTH SUDAN DOWN, .10 -> .08 at +4, and it drops below CAR. Haut-Uele
#     decelerated from +122% to +11.5% week on week and its weekly factor is
#     0.756; Faradje, Aba, Dungu, Niangara and Watsa remain unaffected; readiness
#     is 65%, third-highest; 15 priority PoEs screen ~17,646 travellers/day; and
#     26 alerts with 13 samples tested have all been negative. The Lancet ID
#     69.3%/12-week figure remains a falsified calibration ceiling.
#   * RWANDA UP, .05 -> .07 at +4 - the clearest upgrade, and the reversal of
#     last week's clearest downgrade. Reason: the Kayna/Lubero southward
#     extension down the RN2 described above, plus Bunagana standing open.
#     HELD DOWN by the strongest counterweight in the set: readiness 94%, the
#     highest of any neighbour; Goma health zone still on a single stale case
#     with zero deaths; modelled importation 3.0%; and AFC/M23 restrictions on
#     movement to and from Ebola-affected government-held areas. Because the
#     absorptive capacity is the best measured anywhere in the set,
#     local_transmission is held near the floor even as imported_case rises.
#   * REPUBLIC OF THE CONGO HELD at .04 on the river corridor. Bafwasende
#     recorded zero cases and the Kisangani cluster added only 3, but the 24 Aug
#     obligation to "establish BVD surveillance on vessels navigating inland
#     waterways ... including the Capital Kinshasa" stands, readiness is 50%
#     (second lowest) and a concurrent cholera outbreak (CFR 8.3%) diverts
#     capacity. RESTRAINT: Kinshasa still has ZERO cases and Tshopo only 22.
#   * BURUNDI HELD at .03 - lowest measured hazard, largest unmeasured one.
#     Miti-Murhesa, Sud-Kivu's only affected zone, has been quiet ~28 days and
#     did not even report on 3, 5 and 6 Sep; Uvira is unaffected; modelled
#     importation 0.4%, the lowest of any country modelled. But Burundi still has
#     NO READINESS SCORE and completed no repeat assessment, so its absorptive
#     capacity is genuinely unknown and that uncertainty is carried in
#     local_transmission rather than in imported_case.
#   * TANZANIA, ZAMBIA, ANGOLA at or near the floor. No affected DRC province
#     borders any of them. Tanzania ran new preparedness training at Zuzu Health
#     Centre on 2 Sep with facility assessments in Dodoma, Coast and Geita - but
#     those are INLAND regions, not the Kigoma/Kagera DRC-facing border, so the
#     signal is modest. Zambia trimmed to .01 at +3 on continued quiet.
# NEW IN WINDOW AND USED ONLY QUALITATIVELY: medRxiv 10.64898/2026.07.21.26358330
# v2 (4 Sep) finds neighbouring countries account for 93% of estimated continental
# importation risk and names South Sudan, Burundi and CAR as the largest
# readiness gaps. It publishes no per-country probability, and its country
# ranking disagrees with both WHO's RRA v4 list and UNICEF's; as before, this run
# follows the observed border-zone activity rather than any of the lists.
SPREAD = {
    #                            imported_case                  local_transmission
    "Uganda":                   ({1: .03, 2: .05, 3: .08, 4: .10},
                                 {1: .01, 2: .02, 3: .02, 4: .03}),
    "Central African Republic": ({1: .02, 2: .04, 3: .06, 4: .08},
                                 {1: .01, 2: .02, 3: .03, 4: .05}),
    "South Sudan":              ({1: .02, 2: .04, 3: .06, 4: .08},
                                 {1: .01, 2: .02, 3: .03, 4: .04}),
    "Rwanda":                   ({1: .02, 2: .04, 3: .05, 4: .07},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Republic of the Congo":    ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Burundi":                  ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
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
# *** THIS WEEK THE MODEL MOVED UP AND THE FIELD MOVED DOWN. The net is a small
#     upward revision on cases, 0.310 -> 0.320, with a WIDER band to carry a
#     disagreement that is now genuinely unresolved. ***
#
# THE ANCHOR THAT MOVED, AND WHY IT IS DISCOUNTED:
#   * epiforecasts' ONSET-TRIANGLE ascertainment JUMPED from 30% CrI 0.263-0.314
#     (build 1609) to 30% CrI 0.377-0.456, 90% CrI 0.265-0.560 (build 1658).
#     THIS IS A METHODOLOGY CHANGE, NOT NEW DATA. PR #642/#507 added a shared
#     per-scan level error to the reporting triangle (sigma_scan posterior 30%
#     0.012-0.015), which the previous parameterisation could only accommodate by
#     driving the reporting hazard toward zero. The repo's own News page still
#     carries a placeholder saying the effect of the new term on the reproduction
#     number and outbreak size "is being checked ... and this entry will be
#     updated with the result" - i.e. THE AUTHORS HAVE NOT YET VALIDATED WHAT THE
#     TERM DOES TO THEIR OWN HEADLINE QUANTITIES. It is weighted accordingly.
#   * epiforecasts' INFECTION-RATIO ascertainment also rose, to median 0.517
#     (30% 0.459-0.568, 90% 0.340-0.683) from ~0.47. As before it is deliberately
#     NOT weighted equally, because "infections" includes subclinical and mild
#     infections that would never meet a confirmed-case definition; it is an
#     upper bound on a different quantity, and it is what keeps hi90 at 0.545.
# THE ANCHORS THAT DID NOT MOVE, AND ARE NOW STALE:
#   * WHO's own published multiplier - IHR EC meeting report, "the true size of
#     the epidemic is 3 to 4 times larger than what is reflected by surveillance
#     data", i.e. a reporting rate of 0.250-0.333 - is a 12 AUGUST assessment and
#     has not been restated in any document since. Surveillance has degraded
#     materially since that date, which argues its own number is now optimistic.
#   * Africa CDC's "30-40% of cases are being detected" (22 Aug) is unchanged and
#     was not updated in the window.
# THE FIELD EVIDENCE, WHICH ALL POINTS THE OTHER WAY AND IS UNUSUALLY HARD:
#   * CDC MMWR mm7535e1 (1 Sep, data to 21 Aug): only 15-20% OF NEW CASES WERE
#     PREVIOUSLY IDENTIFIED CONTACTS against a >90% target; 10.6 contacts per
#     case against >=20; tracing completeness 82% against >95%; only 72% of
#     validated alerts tested against >90%; positivity 24%; 59% of confirmed
#     deaths outside an ETU; safe-burial teams in only 49% of affected zones.
#     Verbatim: "most operational indicator measures remained below established
#     response targets".
#   * Africa CDC, 2 Sep: adjusted for the shortfall in listed contacts, "the
#     effective contact tracing rate drops to just 19%".
#   * DETECTION EFFORT FELL ~50% ACROSS WEEK 36 WHILE CASES ROSE 13.6% - alerts
#     2,445 -> 1,406, validated suspects 454 -> 215, transfers 246 -> 99, with
#     N-0112 flagging "une baisse de 31,3 % de la notification globale des
#     alertes". National report completeness fell 83.7% -> 76.2%.
#   * COMMUNITY DEATHS, the single most diagnostic signal, DETERIORATED AGAIN:
#     the community share of confirmed deaths rose 56.6% (wk34) -> 63.3% (wk35)
#     -> 75.0% (wk36), i.e. 207 community against 69 intra-CTE.
#   * Ituri swabbed only 51.6-65.6% of its death alerts every day of the week
#     (against 82.6% on 25 Aug), with 42 bodies unswabbed on 1 Sep and 30 on
#     5 Sep for explicit community resistance, and 17-21 isolation refusals a day
#     across Bunia, Rwampara, Tchomia, Lolwa, Bambu, Fataki and Mandima.
#   * 378 cumulative Ituri deaths remain unassigned to a health zone at 6 Sep, up
#     from 329 - 15.6% of all Ituri deaths are geographically unlocatable.
#   OFFSETTING, and why the move is +0.010 rather than a cut: sample collection
#   rather than the laboratory is still the binding constraint (456-575 samples a
#   day against >3,036 capacity); Ituri positivity fell to 11.2-22.5% from the
#   37.9-63.3% cited earlier in the outbreak; 100% of validated suspects were
#   investigated every day; and Nord-Kivu swabbed 97.8-100% of its death alerts
#   every day, so the failure is Ituri-specific rather than national.
#   ADOPTED 0.320, with lo90 widened to 0.195 and hi90 to 0.545. The median sits
#   just above WHO's stale 0.250-0.333, inside Africa CDC's 0.30-0.40, well below
#   the model's newly-raised onset-triangle median (~0.415) and far below the
#   infection ratio. The BAND is wider than last week's specifically because the
#   two best-instrumented estimators now disagree by more than a factor of two
#   and one of them moved for methodological rather than empirical reasons.
#   Implied underreporting_factor 3.12x (90% 1.83-5.13), still bracketing WHO's
#   published 3-4x at the median.
#
# DEATHS held essentially flat, 0.420 -> 0.415. Deaths stay better ascertained
# than cases. FOR that: WHO's position that "Deaths are considered a more
# reliable indicator of epidemic growth, given higher relative ascertainment of
# fatal outcomes"; epiforecasts' death_ascertainment posterior is 0.774-0.951 at
# 90% and did NOT move with the methodology change. AGAINST it, and why it eases
# slightly rather than rising with cases: the community share of deaths reached
# 75.0% and Ituri's swabbing of death alerts sat in the 50-65% range all week
# with two days of mass refusal. An unswabbed community death is not late-
# reported, it is permanently lost.
# NOTE ON THE IMPLIED TRUE CFR: 6,686/0.320 = 20,894 true cases against
# 3,226/0.415 = 7,774 true deaths gives 37.2%, against an observed 48.3%. That
# sits just below epiforecasts' structural CFR of 46.7% (90% 37.5-58.6%) - a
# tension carried openly rather than engineered away, and it is the direct
# consequence of weighting the field evidence on cases above the model's revised
# onset-triangle posterior. The gap is the mild and unconfirmed cases that never
# enter the numerator.
# The spec's "Uganda <= DRC" constraint is moot this run - Uganda is not in
# COUNTRIES - but the underlying logic is unchanged.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.195, 0.265, 0.320, 0.400, 0.545),
        "deaths": (0.255, 0.345, 0.415, 0.495, 0.625),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual notified total already reported after k
# further weeks. Cohort = epi week 36 (31 Aug - 6 Sep).
#
# THE TWO-BASIS TRAP, restated once more because it is the easiest thing in this
# deliverable to get wrong, and the two quantities still differ ~4x at k=0:
#   (a) REPORT-DATE BASIS. The national confirmed count for a week, as published.
#       Week 36 is essentially complete on this basis: all seven days published on
#       schedule and every delta reconciling to its own stated 24h count.
#   (b) OCCURRENCE (SYMPTOM-ONSET) BASIS. The digitised onset triangle
#       (epiforecasts/BVDOutbreakSize, data/onset_curve_scanned.csv, now 44
#       snapshots and 4,107 rows, SitReps 059-109).
#   THE DELIVERABLE ASKS FOR THE FRACTION OF THE WEEK'S *TRUE* CASES, so the
#   profile below is on the occurrence basis, composed with the permanent
#   reporting rate. Reading (a) as (b) would understate right-truncation ~4x.
# THE EMPIRICAL PROFILE, recomputed from the current triangle (onset week
# Mon-Sun, snapshot taken at week-end + 7k days, "eventual" = last snapshot
# covering the whole week):
#     k=0  median 0.123 (IQR 0.078-0.171, n=7)
#     k=1  median 0.757 (IQR 0.727-0.836, n=8)
#     k=2  median 0.932 (IQR 0.925-0.965, n=8)
#     k=3  median 0.985 (IQR 0.966-0.993, n=8)
#     k=4  median 0.977 (IQR 0.971-1.001, n=8)
#   Ratios above 1.0 persist (max 1.084 at +3), which is arithmetically
#   impossible for a true completeness fraction, so the triangle is used for the
#   SHAPE of the delay and never for its level.
#
# *** TWO NEW AND MATERIAL DATA-QUALITY EVENTS ON THIS STREAM. ***
#   1. THE ONSET STREAM IS FROZEN. INSP SitRep 110 (1 Sep) CHANGED THE BASIS OF
#      ITS FIGURE 1 from date of symptom onset to DATE OF NOTIFICATION - the
#      embedded chart now reads "Nombre des cas confirmés par date de
#      NOTIFICATION (n = 5 710)" against SitRep 109's "date de début des
#      symptômes (n = 4 763)". epiforecasts has deliberately NOT digitised it
#      (issue #644 open, maintainer decision pending) under the SitRep 084-086
#      precedent. The onset triangle therefore ENDS AT 31 AUGUST and may stay
#      frozen. Week 36's own cohort has no onset-basis observation at all, so
#      this run's k=0 is an extrapolation of the delay shape rather than a
#      measurement of it, and that is disclosed rather than hidden.
#   2. THE DIGITISATION ERROR DEEPENED to its worst recorded level: SitReps 108
#      and 109 digitise to 4,124 against a printed 4,763, a -13.4% shortfall
#      (against -1.7% at SitRep 104 and -9.0% at 106), caused by a larger chart
#      render breaking both digitisers' pixel thresholds. Three of the last five
#      vintages (105, 107, 109) are EXACT REPRINTS of their predecessors and
#      carried no new onset information at all.
# THE MODEL'S OWN DELAY QUANTITY, and it moved a long way: epiforecasts build
# 1658 puts the share of eventual reports arriving within 7 days at 0.528-0.562
# (30% CrI) and 0.479-0.615 (90%), UP SHARPLY from 0.368-0.418 / 0.283-0.496 at
# build 1609. Like the ascertainment jump this is driven by the new per-scan
# level error rather than by new data, so it is followed only partway.
# WEEK 36 SPECIFICS that shape the profile:
#   * Cases: nudged MORE complete at k=0 than week 35 (0.470 -> 0.500), following
#     the model's revised delay shape roughly halfway and no further. Supporting
#     it: all seven days published on schedule with exact reconciliation, Ituri
#     throughput steady at 250-350 samples/day, Nord-Kivu swabbing at 97.8-100%.
#     Against it, and why the move is only +0.030: national report completeness
#     fell 83.7% -> 76.2% with Bas-Uele at 34.6%, Haut-Uele 64.0% and Sud-Kivu
#     55.5%; Sud-Kivu did not report at all on 3, 5 and 6 Sep; and Nord-Kivu ran
#     32.3% positivity on a collapsed denominator of 96 samples on 5 Sep - the
#     signature of testing rationed to high-prior suspects, whose true cases
#     confirm later.
#   * Deaths: SLOWER than cases at every horizon and the GAP IS WIDENED AGAIN
#     this week (k=0 gap 0.050 -> 0.065). The driver is the swabbing failure -
#     51.6-65.6% of Ituri death alerts swabbed every day, 42 bodies unswabbed on
#     1 Sep and 30 on 5 Sep - plus 378 Ituri deaths awaiting health-zone
#     attribution, up 49 in the week. A community death that is never swabbed is
#     not late-reported, it is permanently lost, which is why the deaths profile
#     converges to a HIGHER residual.
# CONSTRAINT DISCLOSED, unchanged: the build composes still[k] = 1 - trunc[k]*rr,
# which ties still_unreported_+4 to the permanent undercount 1-rr. Holding that
# convergence to within 0.02 puts a floor of ~0.965 under trunc[4]. The measured
# evidence argues for a longer tail than that floor allows, so trunc[4] sits at
# the floor and the residual - a few percent of each week's true count still
# recoverable beyond +4 - is disclosed here instead of encoded.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.500, 1: 0.825, 2: 0.905, 3: 0.945, 4: 0.968},
        "deaths": {0: 0.435, 1: 0.775, 2: 0.870, 3: 0.920, 4: 0.966},
    },
}

# The measured own-cut-off spread across triangle vintages remains wide, and the
# freeze-then-jump revision pattern means an individual +k increment is not just
# uncertain in size but frequently ZERO followed by a large catch-up. This run
# has the sharpest example yet: THREE OF THE LAST FIVE SNAPSHOTS (105, 107, 109)
# WERE EXACT REPRINTS carrying no new information, and the stream is now frozen
# outright at 31 August by the SitRep 110 basis change. A wide, right-skewed band
# on each incremental leg is the honest representation of that process, and the
# `late` factors are left unchanged rather than tightened.
# The `u0` band is re-derived for this run's inputs: u0 = 1 - trunc[0]*rr, so for
# cases the pessimistic corner (trunc[0] ~0.25, rr ~0.195) gives ~0.951 and the
# optimistic corner (trunc[0] ~0.62, rr ~0.545) gives ~0.662. Factors of 0.79 and
# 1.13 on a median of 0.840 reproduce that range without clipping at 1.000 - a
# stated 1.000 would assert that NONE of week 36's true cases is yet reported,
# which the 586 already notified flatly contradict.
LATE_FACTORS = {
    "u0":    {"lo90": 0.79, "lo50": 0.91, "hi50": 1.07, "hi90": 1.13},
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
# rather than assumes it, and the verification came back STRONGER than last week
# on three independent grounds.
#   * *** THE PHASE 3 EFFICACY TRIAL HAS SLIPPED OUT OF THE WINDOW ENTIRELY. ***
#     Last week's estimate was "~11 September at the earliest". Tedros, WHO media
#     briefing 2 September 2026, verbatim: "WHO is working with partners to
#     progress all three vaccines to efficacy trials in DRC, starting in OCTOBER
#     OR NOVEMBER." Kate O'Brien, same briefing, describes a single trial testing
#     multiple vaccines (Ervebo, Oxford ChAdOx1 BDBV, Moderna mRNA-1469).
#     DISAGREEMENT RECORDED: Africa CDC told its own 2 Sep briefing that "a
#     solidarity trial is expected to begin in DRC within a week". Two authorities
#     gave incompatible start dates on the same day; WHO sponsors the trial and is
#     taken as authoritative for it. STILL NO REGISTRATION ANYWHERE: queried
#     ClinicalTrials.gov API v2 directly (query.cond=Bundibugyo returns only
#     NCT04723602, completed 2022, and NCT07737717, Moderna's Phase 1; no new
#     Ebola trial registered since 30 July 2026), ISRCTN (only ISRCTN72157798,
#     Oxford's Phase Ia), EU CTIS (0, inconclusive - returned 0 for control terms
#     too), WHO ICTRP (API 404) and PACTR (no result rows). No published protocol.
#   * *** WHO PUBLISHED NEW INTERIM GUIDANCE ON 31 AUGUST that STRUCTURALLY
#     PREVENTS the campaign from reaching the epicentre. *** "WHO emergency
#     guidance on the use of licensed Ebola vaccine during Bundibugyo virus
#     disease outbreaks", Recommendation 1, verbatim: "The evidence available to
#     date remains insufficient to support the programmatic use of Ervebo for the
#     prevention of BDBV. Therefore, at this time, Ervebo should only be used for
#     BDBV within the context of a research protocol." Recommendation 3.3 requires
#     "Geographical, temporal and/or operational separation between Ervebo use
#     outside the ring RCT and areas in which the ring RCT is being conducted."
#     On efficacy: "No Ervebo vaccine efficacy data against BDBV in humans have
#     been generated yet" and "There is currently clinical equipoise regarding the
#     efficacy of Ervebo against BDBV ... The lower limit of the range of potential
#     effects MAY EVEN INCLUDE HARM." The glycoproteins "share approximately only
#     60-65% amino acid sequence identity"; human BDBV GP-binding antibodies are
#     ~5-fold lower than against EBOV and cross-neutralisation 3.5-4-fold lower.
#     The guidance's Table 2 tabulates the first outbreak-derived signals - nine
#     confirmed BDBV cases with prior Ervebo reportedly survived; none of 242
#     deaths with known vaccination status was vaccinated; a 3/3 vs 0/5 HCW
#     cluster at Mongbwalu - and rates every one uninterpretable for "survivor and
#     ascertainment bias; major confounding". A Bunia hospital cohort found 3 of
#     11 BDBV-positive staff previously vaccinated, which "confirms Ervebo does
#     not provide complete protection".
#   * *** VACCINATION IS CURRENTLY ANTI-CORRELATED WITH BURDEN, AND WAS SUSPENDED
#     INSIDE THE WINDOW. *** INSP N-0112 (3 Sep), verbatim: "Au total, 1 834
#     personnes ont été vaccinées avec le vaccin ERVEBO dont 1 375 à la Tshopo et
#     459 au Bas Uélé." N-0114 (5 Sep) records Bas-Uele reaching 500 "portant le
#     stock résiduel à zéro". N-0115 (6 Sep): "La vaccination avec le vaccin
#     ERVEBO demeure SUSPENDUE au Bas-Uélé du fait de la RUPTURE DE STOCK à Buta."
#     Best documented national cumulative ~1,875 doses. ALL OF IT has gone to
#     Tshopo and Bas-Uele, provinces holding 22 and 4 cumulative cases of 6,686 -
#     0.4% of the epidemic. ZERO doses have been given in Ituri (5,365 cases) or
#     Nord-Kivu (1,039 cases); Ituri reached only "validation du plan de démarrage"
#     for Bunia and Mongbwalu with MSF support on 6 Sep. Only an internal
#     Kisangani->Buta redistribution is documented; no second international
#     consignment was announced. DISCREPANCY RECORDED: Africa CDC gave ">1,100
#     healthcare workers" vaccinated on 2 Sep, not reconcilable with INSP's 1,834.
#     TIMING, unchanged: rVSV-ZEBOV needs ~10 days to protective immunity and the
#     BDBV generation interval is ~12-14 days.
#   * THERAPEUTICS. PARTNERS (MBP134 + remdesivir) reached "more than 300"
#     enrolled by 2 Sep (Tedros), which Africa CDC put at 334 of a 500 target.
#     NO interim analysis, DSMB readout, efficacy or futility signal published,
#     AND THE FIRST READOUT IS PRE-DECLARED UNDER-POWERED - Prof Placid Mbala,
#     2 Sep, verbatim: "About 35 participants have so far reached the 28-day mark
#     at which initial analysis can begin, with the first readouts expected by
#     mid-September" and "with the first 100 participants, we won't be able to see
#     the efficacy of these different drugs." The 5-vs-3 site-count dispute
#     between SitRep 15 and DON616 remains unresolved. EBO-PEP BUNDI (oral
#     obeldesivir PEP) published its first enrolment count, 216, against a target
#     now stated as 400 - REVISED DOWN from the previously reported ~1,000
#     high-risk contacts; still no registry entry. Field delivery is reported only
#     for Tshopo (N-0115: 111 cases given experimental treatment, of which 13
#     confirmed - 3 on MBP134, 10 on remdesivir - and 98 PEP), with 16 high-risk
#     contacts on prophylaxis in Bas-Uele. NO Ituri or Nord-Kivu therapeutic
#     delivery figures are published anywhere.
#     CAUTION, unchanged: ClinicalTrials.gov NCT06841614 "EBOla Post-Exposure
#     Prophylaxis" is a DIFFERENT study - Ervebo +/- Inmazeb against ZAIRE
#     ebolavirus, n=160, still NOT_YET_RECRUITING, last updated 22 January 2026 -
#     and NCT06682234 (Gilead obeldesivir filovirus PEP) is WITHDRAWN with zero
#     enrolment. Neither is the DRC obeldesivir trial.
#   * PIPELINE, all Phase 1 with no readout: Oxford ChAdOx1 BDBV (ISRCTN72157798,
#     50 adults, ~620,000 doses stockpiled at Serum Institute of India); Moderna
#     mRNA-1469 (NCT07737717) recruiting in Canada; and NEW, Mina Pharma (Egypt)
#     received $16.5m from CEPI for its own BDBV candidate, preclinical, no
#     timeline.
# THE ONE THING THAT DID CHANGE IS FISCAL AND OPERATIONAL, NOT PHARMACEUTICAL:
# a REVISED 180-DAY MULTISECTORAL PLAN was launched in Kinshasa on 4 SEPTEMBER,
# costed at $1.3 BILLION, with a One Health framing and a village-centred model
# led by community health workers. It is the formal answer to the IHR Emergency
# Committee's demand for "an immediate and drastic operational intensification".
# It is an ASK, NOT A DISBURSEMENT: Tom Fletcher (1 Sep) put the revised DRC
# humanitarian plan at $2.1bn including $300m for Ebola, with "more than $1
# billion secured, but half of the funding gap remains", plus >$57m from CERF.
# Tedros (2 Sep) committed to "triple bed capacity to 3000 beds in the next three
# months" against >1,300 today. THE FORECAST DOES NOT PRICE ANY OF IT INTO THE
# CENTRAL PATH, for the plainest possible reason: the two capacity metrics most
# binding on transmission - NORD-KIVU BEDS (fixed at 220, 100-129% occupied every
# day) and ITURI SAMPLE COLLECTION (456-575/day against >3,036 capacity) - DID
# NOT MOVE AT ALL during week 36. It is priced instead as part of the
# peak_decline mass at +3 and +4, where a scaled response could first show.
# CONCLUSION: no pharmaceutical-driven decline is possible inside this window,
# and the evidence for that is stronger than at any previous run. Any decline the
# forecast assigns probability to is non-pharmaceutical - case isolation, safe
# burial, contact tracing and susceptible depletion in the earliest-affected
# health zones. The Lancet ID network study of 2 September
# (10.1016/S1473-3099(26)00464-0) quantifies exactly that: enhanced operations
# ALONE (70% detection, 80% tracing) cut mortality 81.6% (95% UI 73.1-87.7),
# while adding reactive ring vaccination to them contributes only a further
# 10.5% (6.2-15.6). Operations, not vaccine, are the live lever in this window.
