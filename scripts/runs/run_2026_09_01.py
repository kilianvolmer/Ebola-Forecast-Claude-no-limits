"""BDBV forecast run parameters — forecast_date 2026-09-01.

Full reasoning and provenance: forecasts/all/methods/2026-09-01.md.

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Re-verified
this run against INSP SitReps N-0101..N-0108 (each carrying a `Date de rapportage`
with a `Date de publication` one day later) and against WHO AFRO Weekly External
Situation Report 15, whose summary line - "Since External Situation Report #14, a
total of 563 new confirmed cases and 302 confirmed deaths have been reported,
bringing the cumulative total to 5 584 confirmed cases, including 2 680 deaths" -
reconciles exactly to the Mon-Sun difference 5,584-5,021 / 2,680-2,378. Epi week
35 = Mon 24 Aug - Sun 30 Aug 2026.
CALENDAR TRAP, unchanged and still live: ECDC's CDTR uses Saturday-Friday weeks.
Its week-35 issue is titled "22 - 28 August 2026" but carries a 26 AUGUST data
cut-off - four days behind ISO week 35's close. ECDC's live page uses a third
convention again (updated 31 Aug 14:41 carrying 28 Aug data). Never align the
two by label.

*** TWO STRUCTURAL CHANGES THIS RUN, BOTH FLAGGED IN ADVANCE BY THE 2026-08-25 RUN.
    (1) UGANDA LEAVES THE AFFECTED SET. Its 42-day enhanced monitoring period
        completed on 27 August with no new case (WHO DON616, 28 Aug). The chain is
        CLOSED, not "contained but not closed", so the spec's tie-breaker no longer
        applies. Uganda moves into NEIGHBOURS; Kenya, which has no DRC land border,
        leaves the neighbour set. `source_countries` changes accordingly.
    (2) THE WEEK IS FULLY SOURCED. For the first time in three runs the anchor
        carries NO imputed day: all eight days 23-30 Aug are read from primary INSP
        PDFs and every daily delta reconciles exactly against that SitRep's own
        stated 24h count. Zero silent retrospective additions.
    AND ONE SUBSTANTIVE READ: the series has now DECLINED FOR TWO CONSECUTIVE
    WEEKS - 640 -> 563 -> 516 - with deaths falling faster than cases. ***
"""

from datetime import date

FORECAST_DATE = date(2026, 9, 1)
ANCHOR_DATE = date(2026, 8, 30)         # end of epi week 35
CURRENT_WEEK_ENDING = date(2026, 8, 30)
HORIZON_DATES = [date(2026, 9, 6), date(2026, 9, 13),
                 date(2026, 9, 20), date(2026, 9, 27)]

# ---------------------------------------------------------------- affected set
# DRC ALONE. Uganda's inclusion expired exactly as the previous run predicted.
#   * WHO Disease Outbreak News DON616, published 28 Aug, verbatim: "As of
#     27 August, the 42-day enhanced monitoring period, as per international
#     guidance, has been completed in both France and Uganda." DON616's title
#     names the DRC alone; DON602/606 named both countries.
#   * Joint WHO / Africa CDC statement, 27 Aug, "Uganda ends Ebola outbreak
#     following completion of 42-day countdown", with a WHO AFRO certificate
#     signed by Dr Mohamed Yakub Janabi. Africa CDC has REMOVED Uganda from its
#     affected-countries list.
#   * Uganda's last confirmed case was 21 June (70 days before the anchor); zero
#     contacts remain under follow-up; totals unchanged at 20 confirmed / 2 deaths.
#   * The second IHR Emergency Committee's meeting report (published 28 Aug) is
#     titled for the DRC alone and places Uganda in the land-border HIGH tier
#     rather than the community-transmission tier.
#   DATE DISCREPANCY RECORDED, immaterial to the classification: ECDC's CDTR
#   week-35 executive summary says WHO declared the end on 25 Aug, its own body
#   text says 26 Aug, Al Jazeera reports a 26 Aug press conference, and WHO AFRO /
#   Africa CDC / Euronews give 27 Aug. The 42-day arithmetic from the 16 July
#   discharge and DON616 both give 27 August; that is the date used here.
# France (1 medevac; its own 42-day clock also closed 27 Aug per DON616) and
# Germany (2 medevacs, both discharged, no secondary transmission) remain
# excluded - the spec excludes recovered medevac-only cases explicitly.
COUNTRIES = ["Democratic Republic of the Congo"]

# Land-border countries of the DRC, minus the affected set. The spec's rule is
# "DRC+Uganda land-border countries minus the affected set (adjust if the affected
# set changes)"; with Uganda no longer affected the set is the DRC's own nine land
# neighbours. TWO CHANGES from last run, both mechanical consequences of (1) above:
#   * UGANDA ENTERS. It is now a neighbour, and on structural connectivity it is
#     the highest-risk one: it absorbed all 15 detected exportations of this
#     outbreak, it borders Ituri, and IOM DTM Ituri flow monitoring for week 34
#     puts Kampala at 10% of long-distance destinations - the largest single
#     external node.
#   * KENYA LEAVES. Kenya has no land border with the DRC; it was in the set only
#     via Uganda. The IHR Emergency Committee's 24 Aug temporary recommendations
#     use three tiers - DRC (community transmission); the nine States Parties with
#     land borders adjoining it, named verbatim as Angola, Burundi, Central
#     African Republic, Republic of Congo, Rwanda, South Sudan, Tanzania, Uganda,
#     Zambia; and "all other States Parties". Kenya's name does not appear in the
#     document at all, i.e. it sits in the residual LOW tier.
#   DISAGREEMENT RECORDED, unchanged from last week: Africa CDC's own elevated-risk
#   list still includes Kenya and Ethiopia while excluding Uganda and the Republic
#   of the Congo. It does not match WHO's IHR tiering. Not reconciled here.
# Ordered by this run's assessed importation risk, highest first.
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
# *** NO IMPUTATION THIS RUN. ALL EIGHT DAYS 23-30 AUG ARE PRIMARY-SOURCED. ***
# INSP SitReps N-0101..N-0108, one per day, fetched as PDFs from insp.cd (NOTE:
# the working host is insp.cd; www.insp.gouv.cd serves an expired certificate).
# Numbering runs N = (day of August) + 78.
#
#   date        SitRep   cum cases  cum deaths   CFR    stated 24h new   delta
#   Sun 23 Aug  N-0101       5,584      2,680   48.0%        70 / 38     70 / 38
#   Mon 24 Aug  N-0102       5,656      2,715   48.0%        72 / 35     72 / 35
#   Tue 25 Aug  N-0103       5,713      2,744   48.0%        57 / 29     57 / 29
#   Wed 26 Aug  N-0104       5,794      2,786   48.1%        81 / 42     81 / 42
#   Thu 27 Aug  N-0105       5,863      2,824   48.2%        69 / 38     69 / 38
#   Fri 28 Aug  N-0106       5,945      2,862   48.1%        82 / 38     82 / 38
#   Sat 29 Aug  N-0107       6,041      2,911   48.2%        96 / 49     96 / 49
#   Sun 30 Aug  N-0108       6,100      2,950   48.4%        59 / 39     59 / 39
#
# ZERO silent retrospective additions: on every one of the eight days the change
# in the cumulative equals the SitRep's own stated 24h count, for BOTH cases and
# deaths, and the six provincial series each close the same way and sum to the
# national total on every day. This is the cleanest week of the series by a wide
# margin - contrast week 34, which needed two disclosed footnote corrections, and
# weeks 30 and 32, which carried undisclosed ones.
#
# *** THE PREVIOUS ANCHOR WAS IMPUTED AND IS CORRECTED HERE. ***
# The 2026-08-25 run could not source Sunday 23 Aug and adopted +74 cases /
# +52 deaths for an anchor of 5,588 / 2,694. INSP N-0101 has since been published:
# verbatim, "Depuis le debut de l'epidemie jusqu'au 23 aout 2026, 5 584 cas
# confirmes dont 2 680 deces ont ete rapportes en RDC, soit une letalite de
# 48,0 %." The true Sunday was +70 / +38.
#   adopted 5,588 / 2,694   ->   TRUE 5,584 / 2,680
#   error +4 cases (+0.07%) / +14 deaths (+0.52%).
# The case imputation was the most accurate of the three attempted in this series
# (+4 on 5,584); the death imputation was again high, as it was in week 33. Both
# stayed far inside the forecast intervals. Week 34 = 563 / 302, not 565 / 316.
# Triple-sourced: (a) INSP N-0101; (b) WHO AFRO Weekly External Situation Report
# 15, "Data as of 23 August 2026", summary row 5,584 / 2,680, CFR 48.0%, together
# with its sentence "Since External Situation Report #14, a total of 563 new
# confirmed cases and 302 confirmed deaths have been reported"; (c) 5,584 - 563 =
# 5,021 and 2,680 - 302 = 2,378, reproducing the known week-33 anchor exactly.
#
# NO REVISION to any earlier week was found. WHO AFRO SitRep 15 restates 22 Aug as
# 5,514 / 2,642, matching INSP N-0100.
#
# Cross-source verification of the run of days, each an independent publisher:
#   WHO AFRO Ext. SitRep 15 (posted 26 Aug), cut 23 Aug: 5,584 / 2,680  = N-0101
#   WHO DON616 (published 28 Aug), cut 26 Aug: 5,794 / 2,786, CFR 48.1%,
#     60 health zones, Ituri 4,802, Nord-Kivu 775                       = N-0104
#   ECDC CDTR week 35 (published 28 Aug), cut 26 Aug: 5,794 / 2,786     = N-0104
#   ECDC live page (updated 31 Aug 14:40), cut 28 Aug: 5,945 / 2,862    = N-0106
#
# LATEST ACTUAL AND ANCHOR: 6,100 confirmed cases / 2,950 confirmed deaths at
# Sunday 30 Aug (INSP N-0108), CFR 48.4%. The cumulative crossed 6,000 on 29 Aug.
# DRC has reported ZERO probable cases and ZERO probable deaths at national level
# at any point - WHO AFRO SitRep 15's country table shows "-" in both DRC probable
# columns - so for DRC confirmed = total.
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 6100, "deaths": 2950},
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
#   wk34 2026-08-23  5584 / 2680    563 / 302   *** REVISED from 565/316 ***
#   wk35 2026-08-30  6100 / 2950    516 / 270   (all 7 days sourced, nothing to
#                                                de-contaminate)
# Do NOT chain across the 31 May case-definition break.
#
# *** THE CENTRAL READ: A REAL BUT DECELERATING DECLINE, DRIVEN ENTIRELY BY THE
#     EPICENTRE, AND PARTLY OFFSET BY A GROWING PERIPHERY. ***
# Step ratios: 339->460 = 1.357 ; 460->567 = 1.233 ; 567->540 = 0.952 ;
#   540->579 = 1.072 ; 579->640 = 1.105 ; 640->563 = 0.880 ; 563->516 = 0.917.
#   TWO CONSECUTIVE DECLINES, and the second is shallower than the first - the
#   decline is already decelerating within the observed data.
#
# WHY THIS IS READ AS A GENUINE TURN AND NOT A REPORTING ARTEFACT. WHO SitRep 15
# raises exactly this objection and it has to be met head-on. Verbatim: "Where
# fatal infections are more consistently ascertained than non-fatal cases, a
# reduction in reported cases without a corresponding reduction in deaths may
# reflect differences in case ascertainment, reporting delays, or the lag between
# case detection and death rather than a true decline in transmission."
#   THE CONDITION IT NAMES IS NOT MET NATIONALLY. Deaths fell too, and faster:
#   367 -> 302 -> 270, i.e. -17.7% then -10.6%, against cases -12.0% then -8.3%.
#   A pure ascertainment artefact would depress cases while leaving deaths intact.
#   WHO's own caution is built on Bunia, where cases fell 6.6% while deaths rose
#   29.8% - that discordance is real at health-zone level and is NOT visible in
#   the national aggregate.
# Corroborating structural evidence, all independent of the case count:
#   * Ituri test positivity fell across the week on a RISING denominator -
#     15.0, 17.6, 14.7, (34.2 on a 152-sample day), 14.7, 18.4, 17.8, 14.1% over
#     23-30 Aug, against 25.4% on 16 Aug. Throughput recovered from the 22 Aug
#     trough of 173 samples to a stable 290-360/day. A positivity fall on rising
#     volume is one of the few indicators that cannot be manufactured by reduced
#     detection.
#   * Nord-Kivu positivity fell 15.8% -> 4.0% on rising sample volume.
#   * Contact follow-up ended the week at 86.3% (21,002/24,330), above the 85%
#     national threshold for the first time, on a RISING denominator.
#   * The Ituri contact-tracing completeness failure that contaminated week 34
#     ("complétude insuffisante en Ituri", 8 health zones on 22 Aug, 11 on
#     24 Aug) DISAPPEARS from the Défis section from N-0103 (25 Aug) onward and
#     does not return. Ituri's own follow-up rate rose to 89.4%.
#   * epiforecasts' national Rt has fallen monotonically across five builds:
#     1.189 (15 Aug) -> 1.146 (17 Aug) -> 1.112 (22 Aug) -> ~1.06 (24 Aug) ->
#     1.010 (build 1609, cut 25 Aug), and its 30% CrI (0.98-1.11) now straddles 1
#     FROM BELOW for the first time.
#   * Sub-national Rt (medRxiv 10.64898/2026.08.19.26360792): Ituri 0.91
#     (95% CrI 0.68-1.24), Mongbwalu 0.36, Butembo 0.64 - the epicentre and the
#     origin zone are subcritical.
#
# WHY THE DECLINE NEVERTHELESS DECELERATES RATHER THAN COMPOUNDING. The national
# series is a MIXTURE, and the declining component is losing weight:
#   * WHO SitRep 15's 21-day comparison (3-23 Aug vs 13 Jul-2 Aug): national
#     -3.1% cases / -1.6% deaths, but Ituri -13.4% cases / -8.8% deaths against
#     Nord-Kivu +32.5% / +15.1% and Haut-Uele +122.2% / +85.2% (Wamba +422%,
#     Isiro +158%). Ituri's share of new cases fell 84.0% -> 75.1%.
#   * Week 35's provincial splits continue exactly that: Ituri +361, Nord-Kivu
#     +108, Haut-Uele +41, Tshopo +4, Bas-Uele +2, Sud-Kivu 0. Ituri's share of
#     the cumulative eroded 83.4% -> 82.3% in one week.
#   * Ituri's OWN weekly factor is ~0.845 (implied wk34 ~427 -> wk35 361), much
#     steeper than the 0.953/week its 21-day figure implies. The epicentre is
#     falling fast; the national number is not, because the periphery is rising.
# COMPOSITIONAL PROJECTION, done explicitly and re-weighted each week, with Ituri
# regressed from its observed 0.845 toward 0.88-0.91 and the peripheral growth
# rates damped (Nord-Kivu 1.09 decaying to 1.06, Haut-Uele 1.25 decaying to 1.12,
# since +122%/21 days off a 41-case base cannot hold): weekly totals 493, 478,
# 468, 462 and a four-week increment of 1,901.
#
# TWO UPWARD PRESSURES INSIDE THE WINDOW THAT NO PUBLISHED MODEL PRICES, and they
# are why the adopted path sits slightly ABOVE the compositional projection:
#   * SCHOOLS REOPENED ON 1 SEPTEMBER - the forecast date itself. DRC adopted a
#     three-tier zoning (green: normal; orange: classes continue with enhanced
#     surveillance; red: distance learning in 18 high-risk health zones). IRC
#     reports (31 Aug) that in higher-risk areas INCLUDING BUNIA "schools await
#     guidance from health authorities, while in lower-risk areas, schools open on
#     1 September". A dedicated preprint (medRxiv 10.64898/2026.08.20.26360976,
#     23 Aug) puts the six-province combined expected introduction pressure at
#     11.17 (95% 5.56-20.97), highest at Bunia, Rwampara and Nizi. With a BDBV
#     generation interval of ~12-14 days, a 1 September mixing event lands in the
#     +2 to +4 horizons, not +1.
#   * NORD-KIVU BED CAPACITY HAS FAILED. Occupancy went 87.9% (23 Aug) -> 128.2%
#     (30 Aug), i.e. 282 patients against 220 beds, 62 over capacity, with suspect
#     beds also overflowing (175/142 on 26 Aug). INSP repeatedly records suspects
#     from Butembo, Masereka, Vuhovi and Kalunguta being isolated in ordinary
#     health facilities that are NOT transit centres - an active nosocomial
#     amplification pathway in the province that is already growing fastest in
#     absolute terms. MSF opened a new ETC at Beni on 28 Aug, the only in-window
#     capacity addition there.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        # Base 516 (week 35 as observed; NOT nudged up - see the completeness note
        # below), then weekly factors 0.965, 0.976, 0.986, 0.992: a decline that
        # decelerates to a near-plateau at ~475/week by +4.
        # THREE INDEPENDENT CROSS-CHECKS on the four-week increment of 1,938:
        #   * compositional province-mix projection above: 1,901 (-1.9%)
        #   * pure continuation of the observed 0.898/wk two-step decline: 1,589
        #     (-18.0%)
        #   * flat-at-516 null: 2,064 (+6.5%)
        #   The adopted path sits between the null and the trend, nearest the
        #   compositional model, and slightly above it for the two window-specific
        #   upward pressures documented above.
        # *** MATERIAL DISAGREEMENT WITH THE PUBLISHED MODEL, DISCLOSED NOT BURIED.
        #     epiforecasts build 1609 projects roughly FLAT weekly incidence at
        #     651-713/week (cumulative 8,463 by 22 Sep, 90% CrI 7,246-10,766).
        #     This run's path is ~9% below their median on the common date of
        #     22 Sep (~7,715 vs 8,463), though comfortably inside their 90% band.
        #     THREE REASONS FOR SITTING BELOW THEM, each empirical:
        #       - THEIR DATA CUT IS 25 AUGUST, NOT 30 AUGUST. Build 1609 is the
        #         newest fit (verified: builds 1610-1700 all 404; the 28 Aug data
        #         are committed to main but unfitted). It never saw the second
        #         declining week.
        #       - THEIR OWN VALIDATION RECORDS AN OVER-PREDICTION THAT FELL
        #         OUTSIDE THE INTERVAL: observed new-this-week 505 against a 90%
        #         PI of 516-1,117. A miss outside the 90% band is not noise.
        #       - THEY RUN 1.20x HOT AGAINST THE DAYS THEY DID NOT SEE: their
        #         7-day path to 1 Sep implies 93.0 cases/day; the realised
        #         26-30 Aug rate was 77.4/day.
        # This series' own five-run track record at +1 is 0.70x, 1.08x, 1.21x,
        # 0.77x, 0.85x realised/forecast - a geometric-mean bias of 0.902, i.e. a
        # ~10% systematic OVER-prediction. That bias is corrected downward here.
        "cases":  {1: 498, 2: 486, 3: 479, 4: 475},
        # deaths = 0.520/0.516/0.513/0.511 x same-week cases. Observed genuine
        # same-week ratios: wk31 0.476, wk32 0.499, wk33 0.569, wk34 0.536,
        # wk35 0.523 - falling for two consecutive weeks alongside the case
        # decline. Held near the current level and allowed to ease very slightly.
        # FOR the easing: national beds rose 1,184 -> 1,308 and facilities 33 ->
        # 49 (SitRep 15); 22 active laboratories against 2 at declaration, with
        # >3,036 samples/day capacity against ~330-570 actually run, so testing is
        # NOT the binding constraint; cumulative recoveries +168 in week 35; MSF's
        # new Beni ETC opened 28 Aug.
        # AGAINST the easing, and why it is held to ~1%/week rather than more:
        # Nord-Kivu's provincial CFR is 67.7% and its beds are at 128.2%;
        # Haut-Uele and Bas-Uele still have NO standard-compliant ETC (SitRep 15,
        # verbatim: "in Haut-Uele, no standardized Ebola treatment centre was
        # operational across the six affected health zones"; confirmed still true
        # in N-0107 and N-0108); 27 ambulances in Ituri have no fuel and 3 are
        # broken down; the community share of deaths ROSE from 56.6% (wk34) to
        # 63.3% (wk35).
        # Implied cumulative CFR drifts 48.4% -> 48.6 -> 48.8 -> 49.0 -> 49.1%,
        # bracketing epiforecasts build 1609's delay-corrected confirmed CFR of
        # 49.1% (43.1-56.3%) almost exactly and sitting inside its structural CFR
        # of 47.9% (37.7-59.2%).
        "deaths": {1: 259, 2: 251, 3: 246, 4: 243},
    },
}

# Multiplicative quantile factors on the weekly-new median. +1 is pinned against
# epiforecasts build 1609's one-week-ahead PI for new confirmed cases (cut
# 25 Aug): 445-943 at 90%, 538-786 at 60%, 592-708 at 30%, median ~651.
# Against a 498 median, 498 x (0.50, 2.20) = 249-1,096, which CONTAINS their 90%
# band. The 50% band 398-687 contains most but NOT all of their 30% CrI 592-708,
# and that is a deliberate, disclosed disagreement rather than an engineered fit -
# this run's median is below theirs for the three reasons given above.
# MODESTLY TIGHTER than last week at +1 (0.45-2.35 -> 0.50-2.20). One reason, and
# it is a data-quality reason rather than a confidence one: for the first time in
# three runs the anchor contains NO imputed day and NO silent retrospective
# addition, so the level the intervals are hung from is itself firm. The bands
# remain wide in absolute terms because the last four weekly steps were 1.072,
# 1.105, 0.880, 0.917 - the series still oscillates by ~10% week to week.
WEEKLY_FACTORS = {
    1: {"lo90": 0.50, "lo50": 0.80, "hi50": 1.38, "hi90": 2.20},
    2: {"lo90": 0.41, "lo50": 0.75, "hi50": 1.48, "hi90": 2.55},
    3: {"lo90": 0.34, "lo50": 0.70, "hi50": 1.58, "hi90": 2.95},
    4: {"lo90": 0.29, "lo50": 0.65, "hi50": 1.70, "hi90": 3.40},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last weekly
# spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 1,938 -> cumulative 90% band 6,856-11,623.
# epiforecasts' 90% CrI for cumulative confirmed cases by 22 Sep is 6,596-10,766
# on a five-day-shorter horizon; scaled to 27 Sep their band would run roughly
# 7,300-11,600, so this run is wider at the bottom and comparable at the top. The
# extra downside is deliberate: they have not seen the second declining week.
# The CDC MMWR benchmark remains NOT used - no updated MMWR exists (Vol 75 checked
# again; the only BVD items remain mm7522e1/e2/e3 of 5 June) and its 22 Aug
# horizon has passed.
INCREMENT_FACTORS = {
    1: {"lo90": 0.50, "lo50": 0.80, "hi50": 1.38, "hi90": 2.20},
    2: {"lo90": 0.46, "lo50": 0.78, "hi50": 1.42, "hi90": 2.35},
    3: {"lo90": 0.42, "lo50": 0.75, "hi50": 1.48, "hi90": 2.60},
    4: {"lo90": 0.39, "lo50": 0.72, "hi50": 1.55, "hi90": 2.85},
}

# No DISCRETE_COUNTS this run: Uganda has left the affected set, and the DRC is
# nowhere near a near-zero count process.

# ------------------------------------------------------------- turning points
# Regimes classified by the NET change at the end of +k versus now (endpoint, not
# the extreme touched; up-then-down => plateau).
# CURRENT DRC REGIME: a two-week decline that is itself decelerating (0.880 then
# 0.917), driven by a subcritical epicentre and partly offset by a growing
# periphery. So `continued_trend` means THAT regime persisting - the central path
# above, easing ~1-3%/week to a near-plateau around 475/week; `reacceleration`
# means a net upward endpoint, i.e. weekly incidence back above 516 and rising;
# `plateau` means the decline stops outright and the level goes net-flat near 516;
# `peak_decline` means a DECISIVE and SUSTAINED decline materially steeper than
# the central path.
#
# peak_decline is raised again at every horizon (last week 0.05/0.09/0.14/0.19;
# now 0.05/0.10/0.15/0.19) but LESS than the two-week decline alone would suggest,
# and reacceleration is raised alongside it. The reason is that the strongest new
# evidence this week points in BOTH directions at once.
# FOR a decisive turn: two consecutive declining weeks in cases AND deaths, with
# deaths falling faster; Ituri Rt 0.91 and Mongbwalu 0.36; national Rt median
# 1.010 with the 30% CrI straddling 1 from below for the first time; Ituri
# positivity down on rising volume; Nord-Kivu positivity 15.8% -> 4.0%; contact
# follow-up above the 85% threshold for the first time; the Ituri completeness
# failure cleared and not recurring.
# AGAINST it, and this is why peak_decline stays capped below plateau at +1..+3:
#   * *** THE IHR EMERGENCY COMMITTEE'S LANGUAGE HARDENED SHARPLY, in the same
#     window in which the data softened. Its meeting report (published 28 Aug)
#     calls "the continuing rapid growth and geographic expansion of the epidemic
#     in the DRC to be of grave concern", states that "without a rapid change in
#     the trajectory of transmission, the epidemic risks reaching a scale with
#     profound national and regional consequences, with the potential for case
#     numbers and deaths to exceed those seen in the 2013-2016 Ebola disease
#     epidemic in West Africa", and demands "an immediate and drastic operational
#     intensification and scale-up of response operations ... potentially with an
#     operational reset", planned "over the coming months, or even years". WHO's
#     24 Aug release says "Transmission is outpacing control efforts"; the 25 Aug
#     Tedros/Janabi/Kaseya commentary asks to "scale our response by two to three
#     times current capacities". There is NO softening anywhere in the window -
#     the opposite of the hedge recorded last week. ***
#   * WHO's own preferred estimator disagrees with the case series. The EC report
#     gives case-based Rt 1.24 (doubling 52 days) but MORTALITY-based Rt 1.55
#     (doubling 21 days), and states verbatim that "Deaths are considered a more
#     reliable indicator of epidemic growth, given higher relative ascertainment
#     of fatal outcomes." Those are 12 August estimates, i.e. they predate both
#     declining weeks - but they are WHO's published position.
#   * SitRep 15's own summary: "modest reductions in some established hotspots are
#     being offset by intensification and emergence of transmission elsewhere ...
#     expansion of response capacity alone is not yet translating consistently
#     into transmission control."
#   * The 21-day national decline of -3.1% is explicitly disowned by its own
#     publisher as not "clear evidence of declining transmission".
# reacceleration is RAISED (last week 0.13/0.13/0.12/0.12; now 0.14/0.15/0.15/0.15)
# and is now the driver of the +2..+4 change mass alongside plateau. Drivers:
#   * SCHOOLS REOPENED 1 SEPTEMBER, inside the window, with Bunia - the largest
#     single health zone - still awaiting guidance at 31 Aug. Introduction
#     pressure 11.17 (95% 5.56-20.97) across six provinces.
#   * NORD-KIVU AT 128.2% BED OCCUPANCY with suspects held in non-transit health
#     facilities: a mechanical amplification pathway in the fastest-growing large
#     province.
#   * Haut-Uele +122.2% cases / +85.2% deaths on the 21-day comparison, Rt 1.79,
#     with NO standard-compliant ETC across any of its six affected zones and
#     contact follow-up of 57-69%.
#   * The health-zone recurrence prior is directly relevant and strong: of 17
#     zones that completed 21 days with no newly attributed case by 2 Aug, TEN
#     recurred - 58.8% (95% exact CI 32.9-81.6%), Kaplan-Meier cumulative
#     recurrence 20.0% by day 7 and 48.7% by day 21 (Preprints.org
#     10.20944/preprints202608.0905.v1). Quiet zones here do not stay quiet.
#   * A NEW structural finding argues the response is further from control than
#     the case count suggests: medRxiv 10.64898/2026.08.25.26361360 (posted
#     31 Aug) fits isolation LEAKAGE - 175 people left isolation without formal
#     discharge, 14 May-17 June - and finds it raises effective R from ~3.2 to
#     >5 and lifts the minimum detection probability required for control from
#     0.73 to 0.87.
# plateau remains the largest single alternative at +1 and +2, as it should: the
# null of "no net change" has outperformed both directional calls across this
# series, and a mixture of a fast-declining Ituri against a fast-growing periphery
# is arithmetically most likely to net out flat.
# Death-side change is held <= case-side at the same horizon, per the spec. The
# lag is directly visible: deaths peaked in week 33 alongside cases and have
# fallen for two weeks since, so the death series is tracking the case series with
# roughly a one-week delay rather than diverging from it.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.14, 0.19, 0.05), 2: (0.15, 0.20, 0.10),
                   3: (0.15, 0.21, 0.15), 4: (0.15, 0.21, 0.19)},
        "deaths": {1: (0.12, 0.16, 0.03), 2: (0.13, 0.18, 0.07),
                   3: (0.13, 0.20, 0.11), 4: (0.13, 0.20, 0.16)},
    },
}

# -------------------------------------------------------------------- spread
# Cumulative probability of a BDBV outbreak in each neighbour over the next four
# weeks. Formal risk classifications in force, both re-verified this run:
#   * IHR EMERGENCY COMMITTEE, second meeting 18 Aug, temporary recommendations
#     24 Aug, MEETING REPORT PUBLISHED 28 AUG (new in window). PHEIC MAINTAINED,
#     and explicitly NOT a pandemic emergency; 11 of 12 Members concurred, with
#     one dissent recorded in an Annex on scope-of-mandate grounds only. Tiers as
#     of 14 Aug: VERY HIGH - DRC; HIGH - the nine land-border States Parties
#     (Angola, Burundi, CAR, Republic of Congo, Rwanda, South Sudan, Tanzania,
#     Uganda, Zambia); LOW - all others, Kenya included. Verbatim: "Neither the
#     suspension of flights or waterways routes ... nor denial of entry to
#     travellers and conveyances arriving from those States Parties, are
#     recommended."
#   * WHO RAPID RISK ASSESSMENT v4 (20 Aug) remains the latest - NO v5 exists
#     (checked). Names "Uganda, the Central African Republic and South Sudan ...
#     of particular concern for importation".
#   * NEW AND DIRECTLY USABLE: the EC meeting report publishes WHO's Q3 2026
#     BVD-specific READINESS SCORES for the first time - Rwanda 94%, Zambia 70%,
#     South Sudan 65%, Angola 64%, Tanzania 53%, Republic of the Congo 50%,
#     CAR 38%; "There are no data available for Burundi and Kenya." These are used
#     directly below to separate imported_case from local_transmission.
# NO per-country numeric probability exists in any published document, so the
# numbers below are this run's.
#
# THE DOMINANT DOWNWARD SIGNAL, now stronger than last week: TEN CONSECUTIVE WEEKS
# with zero detected international exportation. DON616, verbatim: "Since the
# previous Disease Outbreak News was published on 14 August 2026, additional
# confirmed cases and deaths of BVD have been reported only in the Democratic
# Republic of the Congo." ECDC's live page lists the complete importation history
# as two US medevacs to Germany and one case in France, with no new entries. WHO's
# enhanced public health intelligence identified 76 Ebola-related signals across
# 23 countries between 18 May and 28 Aug and ruled out 92% (70/76) by
# investigation and laboratory testing.
# CUTTING THE OTHER WAY: WHO's own EC report now puts true epidemic size at 3-4x
# surveillance, which raises the true exportation hazard per REPORTED case while
# equally lowering the probability that an importation is DETECTED and CONFIRMED
# inside the resolution window. These largely offset.
#
# THE STRUCTURAL FACT OF THE WEEK, and it reorders the whole set: THE EPIDEMIC'S
# BORDER PRESSURE HAS ROTATED AWAY FROM THE UGANDA/RWANDA FRONTIER TOWARD THE
# NORTH-WEST. Per SitRep 15's 21-day zero-case list, MAHAGI and ADJA (the Ituri
# zones facing Uganda and the tripoint) and GOMA (facing Rwanda) all recorded ZERO
# confirmed cases in 3-23 Aug, while Haut-Uele (+122%, South Sudan axis) and
# Bas-Uele (1 -> 3 health zones, CAR axis) grew fastest. Nord-Kivu's growth is on
# the Beni-Butembo axis, 250-350 km NORTH of Rwanda.
# COUNTERWEIGHT: WHO's own forecasting, per the EC report, "identifies 15 health
# zones at highest risk of further expansion in the coming week, four of which
# border Uganda, South Sudan, and Rwanda."
#
# MOVES THIS WEEK, each evidence-driven:
#   * UGANDA ENTERS THE SET AT THE TOP, at .12 imported by +4. It is no longer
#     affected, but on structural connectivity it is the highest-risk neighbour:
#     it absorbed all 15 detected exportations of this outbreak, it borders Ituri,
#     and IOM DTM Ituri week-34 flow monitoring puts KAMPALA AT 10% of
#     long-distance destinations - the single largest external node - even though
#     Uganda is only 1% of all monitored journeys. HELD WELL BELOW the Lancet ID
#     recalibrated model's 79.9% over 24 weeks (~4.7%/week), which is a June
#     estimate that ten exportation-free weeks have already falsified. Restraints:
#     Mahagi and Adja quiet; the passenger border has been closed since 27 May and
#     NTV Uganda reports easing efforts "on-going" but not enacted; three
#     Uganda-DRC cross-border coordination meetings at Arua, Hoima and Kasese on
#     19-21 Aug covering 12 shared PoEs; 41,882 IOM-supported screenings in the
#     week to 23 Aug. local_transmission is held far below imported_case because
#     Uganda demonstrably contained 15 importations with only 5 secondary cases
#     and zero community transmission.
#   * CAR IS THE CLEAREST UPGRADE, .06 -> .07 at +4, and carries the highest
#     local/imported ratio of any neighbour. Bas-Uele TRIPLED its affected zones
#     (Buta, then Ganga on 24 Aug and Viadana) in a fortnight; RRA v4 names
#     Kisangani verbatim as "a major port city linking the Congo River to
#     Kinshasa, and connecting to the Republic of the Congo, and indirectly to the
#     Central African Republic (CAR) and Angola"; CAR hosted the WHO/Africa
#     CDC/CEMAC consultation at Bangui on 14-15 Aug. Its readiness is 38%, THE
#     LOWEST OF ANY NEIGHBOUR, it has a concurrent cholera outbreak, and it was
#     EXCLUDED from the Lancet spillover model entirely, so no published
#     importation probability exists for it. RESTRAINT: Bas-Uele's three affected
#     zones are central/southern, not the CAR-frontier zones Bondo, Ango or Monga,
#     and the province still holds only 4 confirmed cases.
#   * SOUTH SUDAN HELD at .10 at +4, down from .13. Haut-Uele is the
#     fastest-growing province (+122.2% cases, +85.2% deaths, Wamba +422%, Isiro
#     +158%, Gombari newly affected) with NO standard-compliant ETC across any of
#     its six affected zones and contact follow-up of 64%. But the wave is one
#     tier INLAND - Faradje and Aba are still not affected - readiness has climbed
#     29% -> 45% -> 65%, 15 priority PoEs screen ~17,646 travellers/day, and 26
#     alerts with 13 samples tested have all been negative. WHO and UNMISS
#     conducted joint screening-centre assessments at Ezo on 26 Aug. The Lancet ID
#     69.3%/12-week figure is treated as a falsified calibration ceiling.
#   * RWANDA IS THE CLEAREST DOWNGRADE, .07 -> .05 at +4. GOMA HEALTH ZONE
#     RECORDED ZERO CONFIRMED CASES in the 21 days to 23 Aug, and Nord-Kivu's
#     growth has displaced to the Beni-Butembo axis 250-350 km north. Readiness is
#     94%, the highest of any neighbour: 21,606 community health workers and 292
#     health-post staff trained on BVD surveillance, 10 wastewater surveillance
#     sites being equipped in border districts, a national simulation exercise,
#     and IOM PoE assessments at Rusizi I, Rusizi II and Bugarama. Modelled
#     importation 3.0%. The Rubavu-Goma crossing stays open, and AFC/M23's newly
#     announced restrictions on movement to and from Ebola-affected
#     government-held areas cut flow toward Goma further. local_transmission is
#     held near the floor on the 94% readiness and the 2024 Marburg experience.
#   * REPUBLIC OF THE CONGO UP AGAIN, .03 -> .04 at +4, on the river corridor
#     alone. Tshopo now has 7 affected health zones including Bafwasende, and the
#     24 Aug temporary recommendations add an entirely new obligation to
#     "establish BVD surveillance on vessels navigating inland waterways,
#     connecting areas with community BVD transmission with major urban centers,
#     including the Capital Kinshasa". Brazzaville Beach and Maya-Maya airport
#     have dedicated screening; awareness work at Betou, Liranga, Boukoulou and
#     Mossaka. Readiness 50%, second lowest, with a concurrent cholera outbreak
#     (CFR 8.3%) diverting capacity. RESTRAINT: Kinshasa still has ZERO cases and
#     Tshopo only 19.
#   * BURUNDI HELD at .03 at +4 - lowest measured hazard, largest unmeasured one.
#     Sud-Kivu's single affected zone (Miti-Murhesa) reported zero cases in the
#     21 days to 23 Aug, Uvira is unaffected, and the modelled importation
#     probability is 0.4%, the lowest of any country modelled. But Burundi has NO
#     READINESS SCORE and did not complete a repeat assessment, so its absorptive
#     capacity is genuinely unknown; that uncertainty is carried in
#     local_transmission rather than in imported_case.
#   * TANZANIA, ZAMBIA, ANGOLA held at or near the floor (.02, .02, .02). No
#     affected DRC province borders any of them - Haut-Katanga, Lualaba,
#     Tanganyika, Kongo-Central, Kwango and Kwilu are all unaffected. Zambia's
#     five alerts (to 29 July) were all negative. Angola's exposure is indirect
#     and fluvial via Kinshasa, which has zero cases.
# NOTE ON THE TIER DISAGREEMENT, recorded not resolved: UNICEF's regional appeal
# names Rwanda, Burundi and South Sudan as the three highest-importation-risk
# countries; WHO's RRA v4 names Uganda, CAR and South Sudan. This run follows
# neither list mechanically - it follows the border-zone activity above, which is
# why Rwanda falls and CAR rises.
SPREAD = {
    #                            imported_case                  local_transmission
    "Uganda":                   ({1: .04, 2: .07, 3: .09, 4: .12},
                                 {1: .01, 2: .02, 3: .03, 4: .04}),
    "South Sudan":              ({1: .03, 2: .05, 3: .08, 4: .10},
                                 {1: .01, 2: .02, 3: .04, 4: .05}),
    "Central African Republic": ({1: .02, 2: .04, 3: .05, 4: .07},
                                 {1: .01, 2: .02, 3: .03, 4: .04}),
    "Rwanda":                   ({1: .02, 2: .03, 3: .04, 4: .05},
                                 {1: .01, 2: .01, 3: .01, 4: .02}),
    "Republic of the Congo":    ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Burundi":                  ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .01, 4: .02}),
    "Tanzania":                 ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Zambia":                   ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Angola":                   ({1: .01, 2: .01, 3: .01, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
}

# -------------------------------------------------------------- underreporting
# ONE reporting-rate distribution per country x metric; underreporting_rate and
# underreporting_factor are exact transforms carried through the SAME quantiles.
# Both transforms are monotone DECREASING, so the quantiles flip.
#
# *** DRC CASES REVISED DOWN 0.350 -> 0.310, THE LARGEST SINGLE MOVE THIS RUN.
#     A NEW AND AUTHORITATIVE ANCHOR APPEARED IN THE WINDOW. ***
#   * WHO'S OWN PUBLISHED MULTIPLIER. The IHR Emergency Committee meeting report
#     (published 28 Aug, WHO Secretariat assessment as of 12 Aug) states verbatim:
#     "Available modelling suggests that substantial under-ascertainment may be
#     occurring, with the true number of infections potentially three- to
#     four-fold higher", and separately "Triangulation across multiple methods and
#     data sources further estimates that the true size of the epidemic is 3 to 4
#     times larger than what is reflected by surveillance data." A 3-4x multiplier
#     is a reporting rate of 0.250-0.333. This is the first time WHO has published
#     a numeric under-ascertainment range for this outbreak, and it sits BELOW the
#     0.350 median the previous run adopted.
#   * epiforecasts' ONSET-TRIANGLE ASCERTAINMENT POSTERIOR FELL AGAIN. Build 1609
#     (cut 25 Aug): 30% CrI 0.263-0.314, 90% CrI 0.192-0.408. Build 1566 (22 Aug)
#     gave 30% 0.280-0.335, 90% 0.201-0.428. Down ~0.02 at both ends of the 30%
#     interval in three days, and down ~0.06 on the median in ten days. This has
#     now fallen in three consecutive builds.
#   * Africa CDC (22 Aug), unchanged and not updated in the window: only 30-40% of
#     cases are being detected.
#   * THE ONE ANCHOR POINTING THE OTHER WAY, recorded rather than discarded:
#     epiforecasts' INFECTION-RATIO ascertainment. Cumulative infections 12,045
#     median (90% 8,863-18,197) against 5,713 confirmed at the cut implies ~0.47
#     (90% ~0.31-0.65). It is deliberately NOT weighted equally, because
#     "infections" includes subclinical and mild infections that would never meet
#     a confirmed-case definition, so it is an upper bound on a different quantity.
#     It is what keeps hi90 as high as 0.520.
#   OPERATIONAL EVIDENCE, which this week is unusually direct and all points the
#   same way. The EC report (data to 12 Aug) states that only ~13 contacts are
#   listed per case, "far below" prior VHF outbreaks; that only ~20% OF CASES ARE
#   IDENTIFIED THROUGH FOLLOW-UP OF LISTED CONTACTS; and that ONLY ~40% OF CASES
#   ARE EVER LINKED TO A TRANSMISSION CHAIN. Contact tracing is rated a "very
#   high" challenge, unchanged since 17 May.
#   COMMUNITY DEATHS - the single most diagnostic signal - DETERIORATED:
#     - community share of confirmed deaths rose from 56.6% in week 34 (171/302,
#       SitRep 15) to 63.3% in week 35 (171 community / 99 in-facility, computed
#       from INSP N-0102..N-0108).
#     - Ituri swabbed only 48 of 83 death alerts on 30 Aug (57.8%), against 71/86
#       (82.6%) on 25 Aug, with N-0108 recording "9 corps non swabés pour
#       résistance communautaire" and "20 refus d'isolement", resistance at Bambu,
#       Fataki and Mandima, and in Haut-Uele "résistances lors des dépouilles"
#       with 10 of 24 health areas mapped as resistant.
#     - 329 cumulative Ituri deaths remain unassigned to a health zone at 30 Aug,
#       up from 250 at 23 Aug - a backlog that is GROWING.
#   OFFSETTING, and why the move is 0.04 rather than more: Ituri's contact-tracing
#   completeness failure cleared after 24 Aug and its follow-up rate rose to
#   89.4%; alert volume recovered from the 22 Aug trough of 1,164 to 1,600-2,371;
#   100% of validated suspects were investigated every day from 25 Aug; testing
#   capacity (>3,036/day) far exceeds throughput (~330-570/day), so the binding
#   constraint is sample collection, not the laboratory.
#   ADOPTED 0.310. It sits inside WHO's 0.250-0.333, inside Africa CDC's
#   0.30-0.40, above epiforecasts' onset-triangle median (~0.288), and well below
#   the infection-ratio. lo90 0.190 is set at epiforecasts' 90% lower bound of
#   0.192; hi90 0.520 reaches toward the infection-ratio anchor.
#
# DEATHS revised down 0.440 -> 0.420, a smaller move, and deaths stay better
# ascertained than cases. FOR the better ascertainment: WHO's own position, EC
# report verbatim, "Deaths are considered a more reliable indicator of epidemic
# growth, given higher relative ascertainment of fatal outcomes"; epiforecasts'
# death_ascertainment posterior is 0.782-0.952 at 90%. AGAINST it, and why it
# falls at all: the community share of deaths rose to 63.3% and Ituri's swabbing
# of death alerts fell to 57.8% with explicit community resistance. An unswabbed
# community death in a zone with a high provincial CFR is exactly the event that
# never enters either series.
# The spec's "Uganda <= DRC" constraint is moot this run - Uganda is no longer in
# COUNTRIES - but the underlying logic is unchanged.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.190, 0.260, 0.310, 0.385, 0.520),
        "deaths": (0.255, 0.345, 0.420, 0.500, 0.630),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual notified total already reported after k
# further weeks. Cohort = epi week 35 (24-30 Aug).
#
# THE BASIS IS UNCHANGED FROM LAST RUN AND IS RESTATED BECAUSE IT IS THE EASIEST
# THING TO GET WRONG. Two different completeness quantities exist for this
# outbreak and they differ by a factor of four at k=0:
#   (a) REPORT-DATE BASIS. The national confirmed count for a week, as published.
#       Week 35 is essentially complete on this basis: all seven days were
#       published on schedule and every delta reconciles to its stated 24h count.
#   (b) OCCURRENCE (SYMPTOM-ONSET) BASIS. The digitised onset triangle
#       (epiforecasts/BVDOutbreakSize, data/onset_curve_scanned.csv, now 41
#       snapshots and 3,805 rows, SitReps 059-106, running to 28 Aug) shows only
#       ~9-25% of an onset week's eventual reports present at the week's end,
#       ~70-90% at +1 week and ~93-105% at +2 weeks.
#   THE DELIVERABLE ASKS FOR THE FRACTION OF THE WEEK'S *TRUE* CASES, so the
#   profile below is on the occurrence basis, composed with the permanent
#   reporting rate. Reading (a) as if it were (b) would understate the
#   right-truncation by roughly four-fold at k=0.
# CAVEAT ON THE TRIANGLE, and it is why trunc[0] is not set as low as the raw
# triangle suggests: the digitisation error is large and now demonstrably
# asymmetric. Commit #625 of that repo records SitRep 104 digitised at 4,426
# against a printed 4,502 (-1.7%) and SitRep 106 digitised at 4,212 against a
# printed 4,628 (-9.0%), and the 28 Aug snapshot is a DOWNWARD revision of 214
# from the 26-27 Aug snapshots with the plotted onset range truncated back from
# 26 Aug to 22 Aug. Several triangle rows exceed 1.0 at +2 and +3 weeks, which is
# arithmetically impossible for a true completeness fraction and confirms scan
# noise of several percent. The triangle is used for the SHAPE of the delay, not
# for its level.
# THE MODEL'S OWN DELAY QUANTITY, used as the cross-check on the shape:
# epiforecasts build 1609 puts the share of eventual reports arriving within
# 7 days at 0.368-0.418 (30% CrI) and 0.283-0.496 (90%), itself down from
# 0.405-0.454 at build 1566. The report also notes an earlier line-list-
# independent reanalysis putting the median onset-to-report delay at ~6 days and
# the 7-day fraction at 54-62% - materially higher than the current fit, and
# recorded as an unresolved disagreement inside a single document.
# WEEK 35 SPECIFICS that shape the profile:
#   * Cases: nudged slightly MORE complete at k=0 than week 34 (0.450 -> 0.470).
#     The Ituri completeness failure cleared after 24 Aug and did not return, Ituri
#     lab throughput recovered from 173 to 290-360 samples/day, and alert volume
#     rose ~40% off the 22 Aug trough. Against that, the 26 Aug Ituri day ran on
#     only 152 samples at 34.2% positivity - the signature of testing rationed to
#     high-prior suspects - so some of that day's true cases will confirm later.
#   * Deaths: the profile is SLOWER than for cases at every horizon, and the gap
#     is widened this week. The driver is the swabbing collapse - 48 of 83 Ituri
#     death alerts swabbed on 30 Aug, with 9 explicit community-resistance
#     failures - plus 329 Ituri deaths awaiting health-zone attribution, up from
#     250 in one week. A community death that is never swabbed is not late-
#     reported, it is permanently lost, which is why the deaths profile converges
#     to a HIGHER residual.
# CONSTRAINT DISCLOSED, unchanged: the build composes still[k] = 1 - trunc[k]*rr,
# which ties still_unreported_+4 to the permanent undercount 1-rr. Holding that
# convergence to within 0.02 puts a floor of ~0.965 under trunc[4]. The measured
# evidence argues for a longer tail than that floor allows, so trunc[4] is set at
# the floor and the residual - a few percent of each week's true count still
# recoverable beyond +4 - is disclosed here instead of encoded.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.470, 1: 0.810, 2: 0.895, 3: 0.935, 4: 0.966},
        "deaths": {0: 0.420, 1: 0.765, 2: 0.860, 3: 0.915, 4: 0.965},
    },
}

# Unchanged from last week. The measured own-cut-off spread across triangle
# vintages remains wide, and the freeze-then-jump revision pattern means an
# individual +k increment is not just uncertain in size but frequently ZERO
# followed by a large catch-up - the 28 Aug snapshot's downward revision of 214 is
# this run's example. A wide, right-skewed band on each incremental leg is the
# honest representation of a lumpy revision process.
# The `u0` band is retained from last run's re-derivation: u0 = 1 - trunc[0]*rr,
# so for cases the pessimistic corner (trunc[0] ~0.25, rr ~0.19) gives ~0.953 and
# the optimistic corner (trunc[0] ~0.65, rr ~0.520) gives ~0.662. Factors of 0.76
# and 1.13 on a median of 0.854 reproduce that range without clipping at 1.000 -
# a stated 1.000 would assert that NONE of week 35's true cases is yet reported,
# which the 516 already notified flatly contradict.
LATE_FACTORS = {
    "u0":    {"lo90": 0.76, "lo50": 0.90, "hi50": 1.08, "hi90": 1.13},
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
# rather than assumes it, and the verification is MORE load-bearing than last week
# because vaccination has actually begun.
#   * *** ERVEBO VACCINATION STARTED INSIDE THIS WINDOW. *** The ICG allocated
#     70,000 doses (20,000 for a Phase 3 trial, 50,000 for frontline and health
#     workers "in line with the current recommendations of SAGE"); the first lot
#     of 16,520 of an expected 50,120 doses reached N'djili on 21 Aug (INSP
#     N-099). FIRST DOSES ADMINISTERED 26 AUGUST - INSP N-0104, verbatim:
#     "Bas-Uélé : Début de la vaccination contre la MVE-B, avec le vaccin ERVEBO,
#     20 PPL ont été vaccinés dans la ZS de Buta." OFFICIAL LAUNCH 27 AUGUST at
#     HGR Makiso-Kisangani by the Minister of Health, 122 people vaccinated
#     (INSP N-0105; confirmed by WHO DON616).
#     WHY THIS STILL CANNOT MOVE THE FORECAST, and each reason is load-bearing:
#       - SCALE AND GEOGRAPHY. Total documented doses administered: 142. The
#         campaign targets Tshopo, Bas-Uele and Haut-Uele - provinces holding 19,
#         4 and 222 cumulative cases respectively out of 6,100. Tshopo and
#         Bas-Uele together are 0.4% of the epidemic. Deployment is deliberately
#         PERIPHERAL to Ituri, which holds 82.3% of cases. The Health Minister's
#         "moving in the ring towards the centre of the outbreak" describes a ring
#         of PROVINCES around Ituri, not epidemiological ring vaccination.
#       - IT IS COMPASSIONATE/OFF-LABEL USE, NOT THE TRIAL. The Phase 3 ring
#         vaccination trial has NOT started, has enrolled nobody, has NO
#         registration (ClinicalTrials.gov queried directly 1 Sep: the only 2026
#         BDBV record is NCT07737717, Moderna's mRNA-1469; WHO ICTRP's API returns
#         404; ISRCTN and PACTR nil) and NO published protocol. WHO's own estimate
#         was that it "could start 6 weeks from" the 31 July TAG-CVP
#         recommendation, i.e. ~11 September at the earliest.
#       - NO EFFICACY IS KNOWN. WHO DON616, verbatim: "Although Ervebo is a safe
#         vaccine, and effective against Ebola virus disease, it is not known
#         whether it provides protection against the Bundibugyo virus in humans."
#         The IHR EC's 24 Aug recommendations: "there are no currently approved
#         therapeutics or vaccines against BDBV". The EC's PHEIC indicator 3.3:
#         "no BVD-specific countermeasure is licensed. This indicator therefore
#         remains not applicable." Africa CDC's Emergency Consultative Group
#         (14 Aug) noted "no reliable evidence of clinical efficacy to date". The
#         BDBV GP is ~35% divergent from the EBOV GP.
#       - TIMING. rVSV-ZEBOV needs ~10 days to protective immunity and the BDBV
#         generation interval is ~12-14 days, so doses given 27 Aug could affect
#         at most a single generation before 27 September even at full efficacy.
#     IF ANYTHING MOVES INSIDE THE WINDOW IT IS CFR AMONG HEALTH WORKERS, NOT
#     INCIDENCE. The death path above is NOT reduced on this: 142 doses cannot
#     bend a curve running at ~250 deaths/week, and the cumulative health-worker
#     count (155 infections / 45 deaths) was not updated after 23 Aug.
#     DISCREPANCY RECORDED: WHO AFRO SitRep 15 gives 155 infections / 45 deaths as
#     of 23 Aug while the 25 Aug Tedros/Janabi/Kaseya commentary gives "158 health
#     workers have been infected and 45 have died" as of 20 Aug. The two are not
#     reconcilable; both are carried.
#   * THERAPEUTICS. The WHO-sponsored PARTNERS platform trial (MBP134 +
#     remdesivir) enrolled its 200th participant by 25 Aug and "over 250" by
#     28 Aug (DON616), up from >100 on 2 July - the fastest-recruiting randomised
#     Ebola treatment trial on record. NO interim analysis, DSMB readout, efficacy
#     or futility signal has been published. Site count is itself disputed:
#     SitRep 15 says five sites, DON616 says three. EBO-PEP BUNDI (oral
#     obeldesivir as post-exposure prophylaxis, target ~1,000 high-risk contacts,
#     first participant Bunia 16 July) continues with "efforts underway to expand
#     enrolment through more flexible delivery approaches" - WHO's own language
#     indicating enrolment is lagging; no count published, and no registry entry
#     located. CAUTION: ClinicalTrials.gov NCT06841614 "EBOla Post-Exposure
#     Prophylaxis" is a DIFFERENT study - Ervebo +/- Inmazeb against ZAIRE
#     ebolavirus, n=160, NOT_YET_RECRUITING, last updated 22 January 2026 - and
#     must not be read as the DRC obeldesivir trial.
#   * VACCINE PIPELINE, all Phase 1 with no readout: Oxford's ChAdOx1 BDBV has
#     progressed from initiation to vaccinating participants (50 healthy adults,
#     first dosed 24 July; ~620,000 doses stockpiled at Serum Institute of India);
#     Moderna's mRNA-1469 (NCT07737717) is RECRUITING, first dosed 4 August in
#     Canada. Nothing BDBV-specific is past Phase 1.
# CONCLUSION: no pharmaceutical-driven decline is possible inside this window. Any
# decline the forecast assigns probability to is non-pharmaceutical - case
# isolation, safe burial, contact tracing and susceptible depletion in the
# earliest-affected health zones.
