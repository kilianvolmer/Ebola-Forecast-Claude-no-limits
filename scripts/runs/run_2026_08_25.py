"""BDBV forecast run parameters — forecast_date 2026-08-25.

Full reasoning and provenance: forecasts/all/methods/2026-08-25.md.

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Re-verified
this run against INSP SitReps N-094..N-0100 (each carrying a `Date de rapportage`
with a `Date de publication` one day later) and against WHO AFRO Weekly External
Situation Report 14, whose summary line - "Since External Situation Report #13,
an additional 640 confirmed cases and 367 confirmed deaths have been reported" -
reconciles exactly to the Mon-Sun difference 5,021-4,381 / 2,378-2,011. AFRO 14's
Figure 3 is titled "epidemiological week 26 - 33", confirming the convention
directly. Epi week 34 = Mon 17 Aug - Sun 23 Aug 2026.
CALENDAR TRAP, unchanged and still live: ECDC's CDTR uses Saturday-Friday weeks.
Its week-34 issue is titled "15 - 21 August 2026" and reports "On 20 August ...
(from data up until 19 August)". WHO/DRC week 34 is 17-23 Aug. Never align the
two by label. ECDC's live page uses a third convention again (updated 24 Aug
15:41 carrying 22 Aug data).

*** THIS RUN RETRACTS THE PREVIOUS RUN'S RETRACTION. The 2026-08-11 run called a
    plateau. The 2026-08-18 run retracted that in full and called sustained
    re-acceleration, on a week-33 figure of 663 that was partly IMPUTED. The true
    week-33 figure is 640, and week 34 came in at ~565 - the first week-on-week
    decline of the outbreak. Scored against the realised week 34, the retracted
    plateau run was the most accurate of the four (1.09x) and the run that
    retracted it was the least (0.78x). See the corrections register in the
    methods document. ***
"""

from datetime import date

FORECAST_DATE = date(2026, 8, 25)
ANCHOR_DATE = date(2026, 8, 23)         # end of epi week 34
CURRENT_WEEK_ENDING = date(2026, 8, 23)
HORIZON_DATES = [date(2026, 8, 30), date(2026, 9, 6),
                 date(2026, 9, 13), date(2026, 9, 20)]

# ---------------------------------------------------------------- affected set
# DRC + Uganda, unchanged, for a FIFTH run - and this is the LAST run in which
# Uganda can qualify on the spec's tie-breaker, which matters enough to date
# precisely.
#   * WHO Rapid Risk Assessment v4 (published 20 Aug 2026) states verbatim that
#     Uganda's most recent imported case was discharged on 16 July and "the
#     42-day enhanced monitoring period ... will therefore finish on 27 August."
#   * 27 August 2026 falls INSIDE the +1 horizon window (24-30 Aug) but AFTER
#     `forecast_date` (25 Aug) and after `anchor_date` (23 Aug). At the anchor the
#     clock still has four days to run, so on the spec's rule - "a contained-but-
#     not-closed chain still counts" - Uganda is in the affected set for this run.
#   * Uganda has recorded no case since 21 Jun 2026 (63 days at the anchor), no
#     new case in the 15-25 Aug window, and its MoH declared the outbreak over on
#     28 Jul. Barring a new case, the NEXT run should drop Uganda from
#     COUNTRIES and move it into NEIGHBOURS, which changes the neighbour set and
#     the `source_countries` string. Flagged here so the change is deliberate.
# France (1 medevac, closed 15 Aug) and Germany (2 medevacs, both discharged, no
# secondary transmission) remain excluded - the spec excludes recovered
# medevac-only cases explicitly.
COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]

# Land-border countries of DRC + Uganda, minus the affected set. Unchanged.
NEIGHBOURS = [
    "South Sudan",
    "Central African Republic",
    "Rwanda",
    "Burundi",
    "Republic of the Congo",
    "Kenya",
    "Tanzania",
    "Zambia",
    "Angola",
]

# --------------------------------------------------------------------- anchor
# *** THE PREVIOUS ANCHOR WAS WRONG AND IS CORRECTED HERE. ***
# The 2026-08-18 run had to impute Sunday 16 Aug because no publisher had
# released it; it adopted +99 cases / +62 deaths for an anchor of 5,044 / 2,387.
# INSP SitRep N-094 (`Date de rapportage` 16 Aug) has since been published and
# gives the true figures. Verbatim: "Ainsi, la Republique Democratique du Congo
# atteint un cumul de 5 021 cas confirmes dont 2 378 deces, soit une letalite de
# 47,4 %." The true Sunday was +76 / +53.
#   adopted 5,044 / 2,387   ->   TRUE 5,021 / 2,378
#   error +23 cases (+0.46%) / +9 deaths (+0.38%), i.e. the imputation OVERSHOT.
#   week 33 = 640 / 367 raw, not 663 / 373.
# Triple-sourced: (a) INSP N-094; (b) WHO AFRO Weekly External Situation Report
# 14, "Data as of 16 August 2026", summary table 5,021 / 2,378, CFR 47.4%, and
# the sentence "Since External Situation Report #13, an additional 640 confirmed
# cases and 367 confirmed deaths have been reported"; (c) N-094's own province
# table, which sums exactly (4,257+607+139+14+3+1 = 5,021).
# WHY THE IMPUTATION FAILED, recorded because the same method is used again
# below: both variants scaled week 33's Sunday off week 32's Sunday (+87), which
# was itself high. Week 33's actual Sunday (+76) was the second consecutive
# FALLING Sunday. The method's error was +30% on the day - and last week's was
# -44 in the other direction - so it has no consistent bias, just ~±30%
# dispersion on a single imputed day. Treat the day as soft, the cumulative firm.
#
# WEEK 34: SIX OF SEVEN DAYS ARE SOURCED, and it is the cleanest week of the
# series. Day-by-day audit of N-095..N-0100 against each SitRep's own stated 24h
# counts gives +491 cases / +264 deaths de-contaminated over Mon 17 - Sat 22 Aug.
# Cumulative-difference basis is +493 / +264; the 2-case gap is accounted for
# EXACTLY by two disclosed retrospective additions and nothing else:
#   * 19 Aug, N-097, verbatim: "*Harmonisation des donnees avec la province de la
#     Tshopo, ramenant le cumul des cas confirmes de 14 a 15 (+1 cas
#     retrospectif)."
#   * 22 Aug, N-0100, verbatim: "Un cas confirme supplementaire a ete integre au
#     cumul du Haut-Uele a la suite d'une correction/reconciliation des donnees,
#     portant le cumul national a 5 514 cas. Ce cas n'est pas comptabilise parmi
#     les 55 nouvelles confirmations du 22 aout."
#   ZERO silent case additions and ZERO death discrepancies anywhere in week 34.
# LATEST ACTUAL: 5,514 cases / 2,642 deaths at 22 Aug (INSP N-0100), CFR 47.9%.
#
# SUNDAY 23 AUG IS AGAIN MISSING, verified exhaustively at run time: INSP
# WordPress REST API polled twice (newest post is N-0100, uploaded 23 Aug 19:53;
# no N-101 post and no N-101 media object; four direct URL patterns all 404);
# WHO AFRO Weekly SitRep 14 is still the newest (the #15 slug 404s; verified
# against the IRIS API); no DON since DON615; WHO RRA v4 carries 11 Aug data;
# ECDC's live page carries 22 Aug data as of 24 Aug 15:41; ECDC CDTR week 34
# carries 19 Aug data; sante.gouv.cd returns "Aucun bulletin publie".
# Three imputations of the missing Sunday, from the de-contaminated Mon-Sat base
# of 491 cases / 264 deaths:
#   (a) Sunday-share scaling. Sunday/(Mon-Sat): wk32 87/492 = 0.1768, wk33
#       76/564 = 0.1348, mean 0.1558 -> +76.5 cases. Deaths 51/253 = 0.2016,
#       53/314 = 0.1688, mean 0.1852 -> +48.9.
#   (b) Sunday-level linear trend. Cases 87 -> 76 -> +65. Deaths 51 -> 53 -> +55.
#   (c) Mon-Fri mean x Sunday-vs-daily-mean factor, deliberately EXCLUDING the
#       incomplete Saturday (see the completeness note below): cases 87.4 x 0.935
#       = +81.7; deaths 45.6 x 1.111 = +50.7.
# ADOPTED: mean of the three, +74 cases / +52 deaths.
#   anchor = 5,514 + 74 = 5,588 ; 2,642 + 52 = 2,694 (CFR 48.2%)
#   week 34 = 565 cases / 316 deaths de-contaminated
# Sensitivity: plausible Sunday range +55 to +95 cases / +40 to +62 deaths, moving
# the anchor by -19/+21 cases (0.4%) - an order of magnitude below the forecast
# intervals. Not separately propagated; disclosed instead. The CFR path
# 46.3 -> 46.6 -> 46.8 -> 46.9 -> 47.0 -> 47.4 -> 47.9 -> 48.2% is smooth through
# the imputed point.
#
# *** MATERIAL CAVEAT: 22 AUG IS AN INCOMPLETE REPORTING DAY, NOT A REAL TROUGH.
# The 22 Aug value (+56 cases) is the lowest daily count since early July and
# breaks a stable 82-103/day run. Three completeness indicators collapsed on the
# same day, all from N-0100: alerts registered 1,656 -> 1,164 (-29.7%); Ituri
# samples analysed 389 -> 173 (-55.5%); Ituri contacts to follow 13,629 -> 6,940
# (-49.1%). N-0100 names the cause verbatim: "completude insuffisante en Ituri
# (8 ZS n'ont pas transmis les donnees sur le suivi des contacts)". With Ituri
# testing throughput halved, the 22 Aug case count is mechanically depressed.
# CONSEQUENCE, and it propagates into WEEKLY_NEW below: week 34's ~565 is more
# likely an UNDER-count of true week-34 incidence than an over-count, and week 35
# will carry some of it as backfill. The central path is therefore built off a
# de-noised base of ~585, not off 565. ***
#
# Uganda 20 / 2: terminal series, static since 21 Jun (63 days at the anchor).
#   Re-confirmed by WHO AFRO SitRep 14 and WHO RRA v4. All in Kampala district.
#   1 probable case / 1 probable death exist alongside; confirmed-only is used
#   here for consistency with DRC, which has reported ZERO probable cases at
#   national level at any point (AFRO 14's country table gives DRC probable = 0,
#   so for DRC confirmed = total).
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 5588, "deaths": 2694},
    "Uganda": {"cases": 20, "deaths": 2},
}

# ------------------------------------------------------------- central paths
# Corrected Sunday series (cumulative / de-contaminated weekly-new):
#   wk28 2026-07-12  1963 /  719    339 / 198
#   wk29 2026-07-19  2423 /  967    460 / 248
#   wk30 2026-07-26  3262 / 1437    567 / 296   (raw +839/+470; 22 Jul WHO
#                                                reconciliation stripped)
#   wk31 2026-08-02  3802 / 1707    540 / 257
#   wk32 2026-08-09  4381 / 2011    579 / 289   (raw deaths +304 incl. +15 silent)
#   wk33 2026-08-16  5021 / 2378    640 / 364   *** REVISED DOWN from 663/373 ***
#                                                (raw deaths +367; -3 for the
#                                                12 Aug Haut-Uele retrospective
#                                                batch, N-090, verbatim: "*Les
#                                                donnees cumulees ont ete
#                                                harmonisees avec l'equipe cadre
#                                                de la province du Haut Uele.")
#   wk34 2026-08-23  5588 / 2694    565 / 316   (6/7 days sourced, Sunday imputed)
# Do NOT chain across the 31 May case-definition break.
#
# *** THE CENTRAL READ: A FIVE-WEEK HIGH PLATEAU THAT IS BEGINNING TO REDISTRIBUTE
#     GEOGRAPHICALLY, NOT A GROWTH REGIME AND NOT YET A DECLINE. ***
# Step ratios: 339->460 = 1.357 ; 460->567 = 1.233 ; 567->540 = 0.952 ;
#   540->579 = 1.072 ; 579->640 = 1.105 ; 640->565 = 0.883.
#   Last-2 geometric mean 0.988/wk. Last-4 (wk30 base) 0.999/wk - i.e. weekly
#   incidence is NET UNCHANGED over four weeks, oscillating 540-640 about a mean
#   of 578. That is a plateau, and it is now five weeks long.
# The 2026-08-18 run read 579->663 = 1.145 as confirmation of re-acceleration and
# retracted the 2026-08-11 plateau call on it. Two things were wrong with that:
# the 663 was 23 cases too high (it was partly imputed), so the true step was
# 1.105; and one step is not a regime. Scored against week 34, the plateau run it
# retracted was the most accurate forecast in the series to date.
#
# WHY THE CENTRAL PATH NEVERTHELESS TURNS GENTLY UP RATHER THAN STAYING FLAT.
# The national series is a MIXTURE of a subcritical epicentre and a supercritical
# periphery, and the mixture weight is moving. This is the single most important
# structural fact this week and it is newly evidenced from two directions:
#   * WHO AFRO SitRep 14's 21-day province comparison (27 Jul-16 Aug vs 6-26 Jul):
#       Ituri      1,356 cases (77.1% of the national total)   -4.8% cases,
#                                                              -12.6% deaths
#       Nord-Kivu    293 cases (16.7%)                        +72.4% cases,
#                                                              +82.1% deaths
#       Haut-Uele    101 cases  (5.7%)                       +156.4% cases,
#                                                             +100.0% deaths
#     National total +7.4% cases / +2.7% deaths - a small national number hiding
#     a large compositional shift.
#   * Sub-national hierarchical Bayesian Rt (medRxiv 10.64898/2026.08.19.26360792,
#     posted 22 Aug, data to week of 6 Aug), 95% CrI:
#       Ituri 0.91 (0.68-1.24) - the epicentre is AT OR BELOW threshold
#       Nord-Kivu 1.23 (0.87-1.72)
#       Haut-Uele 1.79 (1.24-2.67) - the expanding front
#       Mongbwalu (origin) 0.36 (0.17-0.74); Butembo 0.64; Katwa 1.39
#     Pooled 95% PPI coverage 95.0%; province ranking stable across generation-
#     interval sensitivity (Spearman rho = 1.0). Data cut is two weeks stale
#     relative to the anchor, so it is used for STRUCTURE, not level.
# COMPOSITIONAL PROJECTION, done explicitly: converting the 21-day province
# factors to weekly (Ituri 0.9837, Nord-Kivu 1.1991, Haut-Uele 1.3687) and
# re-weighting shares each week gives national weekly factors 1.042, 1.054,
# 1.069, 1.085 and a four-week increment of 2,685 off a base of 585. That path
# ACCELERATES, because the fast provinces gain share. The adopted path below is
# deliberately SLOWER than that, because a +156%/21-day rate off a 101-case base
# will not hold for four weeks - small-denominator growth decays - and because
# Haut-Uele would otherwise reach 15.9% of national incidence by +4.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        # Base 585 (week 34's 565, nudged up for the 22 Aug completeness
        # collapse), then weekly factors 1.043, 1.041, 1.036, 1.030 - a gentle
        # re-acceleration off a plateau, decaying as the peripheral growth rates
        # decay.
        # THREE INDEPENDENT CROSS-CHECKS on the four-week increment of 2,581:
        #   * compositional province-mix projection above: 2,685 (+4.0%)
        #   * epiforecasts build 1566 (data cut 22 Aug, published 24 Aug):
        #     four-week increment median 2,891 (+12.0%)
        #   * flat-at-585 null: 2,340 (-9.3%)
        #   The adopted path sits between the null and both structural models,
        #   nearer the models.
        # The +1 median of 610 sits at the very bottom of epiforecasts' 30% PI of
        # 607-849 for the same week, against their median of 681. It is
        # deliberately below their median because their 15 Aug build predicted
        # 765 for the week to 22 Aug against a realised 569 - a 1.35x
        # over-prediction that fell BELOW its own 30% interval, and that miss is
        # the mechanical driver of the Rt pull-back in build 1566.
        "cases":  {1: 610, 2: 635, 3: 658, 4: 678},
        # deaths = 0.545/0.535/0.525/0.520 x same-week cases. Observed genuine
        # same-week ratios: wk30 0.522, wk31 0.476, wk32 0.499, wk33 0.569,
        # wk34 0.559 - mean 0.525, with the last two above it. Held near the
        # recent level and allowed to ease slightly, on genuine capacity gains
        # (epiforecasts build 1566 puts bed shortfall at 0.0 at EVERY quantile,
        # occupancy ~62% against 1,315 implied beds; national capacity 1,184 beds
        # across 33 facilities at 12 Aug per AFRO 14, plus Haut-Uele's 130-bed
        # conversion since), offset by Nord-Kivu's 70.5% provincial CFR and by
        # Haut-Uele having NO standard-compliant ETC across its six affected
        # health zones (AFRO 14, verbatim).
        # Implied cumulative CFR drifts 48.2% -> 48.8 -> 49.3 -> 49.5 -> 49.8%,
        # bracketing epiforecasts' delay-corrected confirmed CFR of 49.2%
        # (90% CrI 43.0-57.4%) and sitting inside its structural CFR of 47.4%
        # (90% CrI 37.0-59.0%). Their delay-corrected CFR has now risen
        # monotonically across SIX consecutive builds: 45.9 -> 46.1 -> 47.7 ->
        # 48.2 -> 48.5 -> 49.2%.
        "deaths": {1: 332, 2: 340, 3: 345, 4: 353},
    },
    "Uganda": {
        # Median zero. The chain is closed: last case 21 Jun (63 days at the
        # anchor), last patient discharged 16 Jul, 42-day enhanced monitoring
        # ending 27 Aug, ALL identified contacts completed 21-day follow-up with
        # zero under monitoring, zero patients in isolation, no community
        # transmission ever documented. WHO AFRO SitRep 14 records 31 consecutive
        # case-free days at 16 Aug. The only live hazard is RE-IMPORTATION, so the
        # upper tails below are driven entirely by that and never collapse to
        # zero.
        # CONTACT-COUNT DISCREPANCY, unresolved by any agency and recorded rather
        # than picked: Uganda MoH says 821 completed follow-up, Africa CDC
        # Executive Brief 81 (6 Aug) says 831, WHO RRA v4 (14 Aug) says 836. RRA
        # v4 adds a detail none of the others carry: of those contacts, SIX
        # developed BVD, four of them healthcare workers. The denominator does
        # not matter here - the forecast turns on the zero, not on the contact
        # count - but the three-way disagreement is noted.
        "cases":  {1: 0, 2: 0, 3: 0, 4: 0},
        "deaths": {1: 0, 2: 0, 3: 0, 4: 0},
    },
}

# Multiplicative quantile factors on the weekly-new median. +1 is pinned against
# epiforecasts build 1566's one-week-ahead PI for new confirmed cases (cut 22 Aug):
# 296-1,416 at 90%, 486-1,023 at 60%, 607-849 at 30%, median 681.
# Against a 610 median, 610 x (0.45, 2.35) = 275-1,434, which CONTAINS their 90%
# band; and the 50% band 476-854 contains their 30% CrI 607-849 as it must.
# WIDER than last week at +1 (0.42-2.05 -> 0.45-2.35, and the 50% band 0.77-1.31
# -> 0.78-1.40). Two reasons, both empirical rather than stylistic:
#   * The last four weekly steps were 0.952, 1.072, 1.105, 0.883 - the series
#     genuinely oscillates by ±12% week to week with no persistence.
#   * Three consecutive runs of this series have now called three different
#     regimes (growth, plateau, growth) and two of the three were wrong in
#     direction. The honest response to a demonstrated inability to pin the
#     one-week direction is a wider one-week band, not a narrower one.
WEEKLY_FACTORS = {
    1: {"lo90": 0.45, "lo50": 0.78, "hi50": 1.40, "hi90": 2.35},
    2: {"lo90": 0.36, "lo50": 0.72, "hi50": 1.50, "hi90": 2.75},
    3: {"lo90": 0.30, "lo50": 0.67, "hi50": 1.60, "hi90": 3.20},
    4: {"lo90": 0.25, "lo50": 0.62, "hi50": 1.72, "hi90": 3.70},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last
# weekly spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 2,581 -> cumulative 90% band 6,466-13,331,
# against epiforecasts' own 90% CrI for cumulative confirmed cases by 19 Sep of
# 6,596-14,378. This run is slightly wider at the bottom and modestly tighter at
# the top; the top is deliberately clipped because their upper tail comes from
# 200 thinned draws and the extreme quantile is Monte-Carlo noisy. Note their
# upper tail has itself collapsed week on week - on the common date of 12 Sep,
# build 1505 gave 90% 6,307-17,606 and build 1566 gives 6,423-12,030.
# The CDC MMWR benchmark is again NOT used: no updated MMWR exists (checked -
# Vol 75 issues 25-32 carry no BVD item; the only BVD items remain mm7522e1/e2/e3
# of 11 June), and the original's 22 Aug horizon has now passed, at 5,514
# confirmed against its "<10,000 cases by 22 Aug at 94% likelihood if 70% of
# infections are isolated" - met comfortably.
INCREMENT_FACTORS = {
    1: {"lo90": 0.45, "lo50": 0.78, "hi50": 1.40, "hi90": 2.35},
    2: {"lo90": 0.41, "lo50": 0.75, "hi50": 1.44, "hi90": 2.50},
    3: {"lo90": 0.37, "lo50": 0.72, "hi50": 1.50, "hi90": 2.75},
    4: {"lo90": 0.34, "lo50": 0.69, "hi50": 1.58, "hi90": 3.00},
}

# Uganda is a discrete near-zero process; explicit count quantiles.
# The importation process delivered 15 introductions over ~5 weeks (mid-May to
# 21 Jun) and then ZERO for nine weeks. Weekly P(>=1 importation) is set at
# ~0.05-0.07, giving ~0.22 cumulative over four weeks - nudged DOWN from last
# week's ~0.25-0.30 despite a larger source outbreak, on four counts:
#   * NINE CONSECUTIVE WEEKS with zero detected international exportation
#     ANYWHERE, over a period in which DRC's cumulative confirmed count rose
#     roughly five-fold. That is the single strongest empirical signal available
#     on the exportation hazard and it has now accumulated real weight.
#   * ARU HAS GONE QUIET AGAIN. The Ituri health zone at the DRC-Uganda-South
#     Sudan tripoint reactivated in the 11 Aug build (5 -> 7 cumulative) but has
#     recorded ZERO new confirmed cases on every single day from 15 to 22 Aug.
#     A cross-border meeting at Vurra on 7 Aug reported Aru and Ariwara "recorded
#     a reduction in new cases"; AFRO 14 lists Ariwara among eight health zones
#     with no confirmed case in the last 21 days.
#   * ITURI, which is the province that borders Uganda and still holds ~85% of
#     the epidemic, is now DECLINING (-4.8% cases, -12.6% deaths on the 21-day
#     comparison; provincial Rt 0.91). The growth is in Nord-Kivu and Haut-Uele.
#   * PoE screening volume nearly doubled to 208,687 travellers/week at 96.4%
#     coverage (AFRO 14).
# OFFSETTING, and the reason this is a nudge rather than a cut:
#   * Aru's silence may be detection failure rather than absence. N-0100 (22 Aug)
#     names Aru in its IPC failure list, verbatim: "12 echecs de swab et des
#     resistances aux EDS ont ete enregistres a Bambu, Nyakunde, Rwampara, Aru et
#     Fataki." Unswabbed community deaths in a tripoint zone with an 85.7% CFR
#     are exactly the pathway that would not appear in the case counts.
#   * The AU/Africa CDC line has turned AGAINST border measures. Ramaphosa,
#     17 Aug, called on governments to "lift blanket travel and trade
#     restrictions that are not grounded in science", arguing such measures "push
#     people and goods through unmonitored crossings"; and the IHR Emergency
#     Committee's 24 Aug temporary recommendations state verbatim that "Neither
#     the suspension of flights or waterways routes ... nor denial of entry to
#     travellers and conveyances arriving from those States Parties, are
#     recommended." Uganda's passenger border with DRC has been closed since
#     27 May with cargo exempt, and Bloomberg reported on 28 Jul that Uganda kept
#     it closed even while declaring its own outbreak over. NO reopening has been
#     confirmed - that is "no evidence found", not evidence of continued closure -
#     but if it reopens inside the window the hazard rises within days.
#   * PoE interception efficacy remains ~zero: WHO AFRO has recorded no confirmed
#     case ever detected by PoE/PoC screening, all 15 Uganda importations evaded
#     it, and AFRO 14 reports 7 alerts from 208,687 screened travellers with zero
#     positives. Only 36.0% (9/25) of strategic PoE/PoC are functional nationally
#     and just 9.09% (1/11) in Ituri (N-0100).
#   * Africa CDC (22 Aug) puts detection at only 30-40% of cases, so the true
#     exportation hazard per REPORTED case is ~2.5-3x the naive figure.
# Since the four-week cumulative importation probability is < 0.75, the 75th
# percentile of every cell is 0; since each weekly hazard > 0.05, the 95th
# percentile is >= 1.
DISCRETE_COUNTS = {
    "Uganda": {
        "cases": {
            "new":       {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 2)},
            "increment": {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 2), 4: (0, 0, 0, 0, 3)},
        },
        "deaths": {
            "new":       {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1)},
            "increment": {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1)},
        },
    },
}

# ------------------------------------------------------------- turning points
# Regimes classified by the NET change at the end of +k versus now (endpoint, not
# the extreme touched; up-then-down => plateau).
# CURRENT DRC REGIME: a five-week high plateau at 540-640 confirmed cases/week
# (mean 578, net weekly factor 0.999 over four weeks) with a gentle upward tilt
# coming from geographic redistribution rather than from epicentre growth.
# So `continued_trend` means THAT regime persisting - the central path above,
# drifting up ~3-4%/week; `reacceleration` means a net upward endpoint BEYOND
# that, i.e. a return to the 10-15%/week regime of weeks 29-30; `plateau` means
# the weekly increment goes net-flat; `peak_decline` means a decisive peak
# followed by sustained decline.
#
# peak_decline is RAISED SHARPLY at every horizon (last week 0.03/0.06/0.10/0.15;
# now 0.05/0.09/0.14/0.19). Last week's justification for cutting it was that "a
# decisive, sustained downturn within one or two weeks of a record week ... is
# close to unattainable". Week 34 was not a record week - it was a 12% decline -
# and the case for a genuine turn is now materially stronger:
#   * The epicentre is subcritical. Ituri holds ~85% of cumulative cases and 77%
#     of recent incidence, and its provincial Rt is 0.91 (95% CrI 0.68-1.24) with
#     -4.8% cases and -12.6% deaths on the 21-day comparison. Mongbwalu, the
#     origin zone, is at 0.36.
#   * epiforecasts' national Rt median has fallen monotonically across three
#     builds: 1.189 (15 Aug) -> 1.146 (17 Aug) -> 1.112 (22 Aug), with P(Rt>1)
#     easing 0.84 -> 0.78, and the 60% interval has slipped back BELOW 1
#     (1.01 -> 1.00 -> 0.99). Last week's note that the 60% interval was entirely
#     above 1 is no longer true.
#   * Ituri test positivity is falling while sample volume rises - 25.4% ->
#     26.7 -> 21.1 -> 18.3 -> 15.9% across 16-21 Aug on 248 -> 389 samples. A
#     positivity fall on a RISING denominator is one of the few indicators that
#     cannot be explained by detection artefact.
#   * Zero bed shortfall at every quantile; ~19-22 laboratories against 1-2 at
#     declaration, processing >3,000 samples/day; treatment capacity from <10 beds
#     to >1,300; >900 health facilities with IPC support; contact follow-up
#     reported by WHO as having risen from 9% in the outbreak's first week to 84%
#     at 18 Aug.
#   * WHO'S OWN LANGUAGE SOFTENED, which is a weak but real signal. SitRep 13's
#     "remains uncontrolled, with transmission continuing to outpace response
#     capacity" became SitRep 14's "current interventions are not yet achieving
#     sufficient speed, coverage or intensity to interrupt transmission" and "the
#     outbreak has not yet entered a clear declining phase". The word
#     "uncontrolled" does not appear in SitRep 14. Both Directors-General also
#     DROPPED their forward projections: Tedros's 16 Aug "on track to eclipse the
#     West African Ebola outbreak" is absent from his 18 Aug remarks to the
#     Emergency Committee, and Kaseya's "could last more than a year" is not
#     repeated in Africa CDC's 17 Aug statement. Both agencies have retreated to
#     comparative superlatives ("second-largest", "fastest-growing") without
#     forward point estimates. Read as a hedge, not as a claim of improvement -
#     WHO's own 24 Aug press release reverts to the blunt "Transmission is
#     outpacing control efforts", so WHO is not internally consistent here.
# COUNTERWEIGHT ON THE FORMAL SIDE, and it is why peak_decline stays capped: the
# PHEIC WAS MAINTAINED at the second IHR Emergency Committee (met 18 Aug,
# temporary recommendations published 24 Aug), with WHO's Secretariat grading DRC
# "Very high" as of 14 Aug and issuing an EXPANDED set of recommendations
# including an entirely new section on social measures, mass gatherings and
# domestic mobility. Agencies do not expand emergency measures into a turn they
# believe has happened.
# It is still capped well below the alternatives because the decline has to be
# both decisive and SUSTAINED to the horizon endpoint, and because of the
# recurrence evidence in the next paragraph.
# plateau is the LARGEST single alternative at every horizon, and rightly so: the
# series has already spent five weeks in one, the null of "no net change" has
# outperformed both directional calls, and the mixture of a declining Ituri
# against a growing periphery is arithmetically most likely to net out flat.
# reacceleration stays material and roughly flat. Drivers: Haut-Uele at Rt 1.79
# and Nord-Kivu at 1.23 off small bases that can compound fast; two new health
# zones inside week 34 (Viadana, Bas-Uele, 18 Aug; Mutwanga, Nord-Kivu, 21 Aug);
# the standing risk of another retrospective harmonisation batch inflating
# reported counts as the 22 July reconciliation did in week 30; and a directly
# relevant empirical prior - of 17 health zones that completed 21 days with no
# newly attributed case by 2 Aug, TEN recurred, 58.8% (95% exact CI 32.9-81.6%),
# with K-M cumulative recurrence 20.0% by day 7 and 48.7% by day 21
# (Preprints.org 10.20944/preprints202608.0905.v1, 13 Aug). Quiet zones here do
# not stay quiet.
# ALSO PUSHING reacceleration AND working against a clean read of week 34: the
# 22 Aug completeness collapse documented in the ANCHOR block. Some of week 34's
# apparent decline is reporting, and it will backfill into week 35.
# Death-side change is held <= case-side at the same horizon: deaths lag cases by
# about a week, so a case-side turn is not yet visible in deaths. The lag is
# visible in the data - week 34 deaths fell 13% against week 33, the same
# proportion as cases, one week after the case series peaked.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.13, 0.16, 0.05), 2: (0.13, 0.20, 0.09),
                   3: (0.12, 0.22, 0.14), 4: (0.12, 0.23, 0.19)},
        "deaths": {1: (0.11, 0.13, 0.03), 2: (0.11, 0.17, 0.06),
                   3: (0.11, 0.20, 0.11), 4: (0.11, 0.21, 0.16)},
    },
    "Uganda": {
        # From a CLOSED chain at zero incidence, the live risk is reacceleration
        # via re-importation, and it sits below the cumulative probability of any
        # importation because a single imported case that is detected and
        # isolated leaves incidence back at zero by the horizon endpoint.
        # Nudged DOWN from last week in step with the DISCRETE_COUNTS hazard, for
        # the same four reasons (nine weeks of zero detected exportation
        # anywhere, Aru quiescent, Ituri declining, PoE volume doubled). The
        # residual undetected-chain component is fully expired: 63 days clear at
        # the anchor against a 42-day monitoring period that closes 27 Aug.
        # `plateau` here carries the case of a single importation that is
        # detected and isolated without changing the level materially, which is
        # why it is small but non-zero rather than folded into continued_trend.
        "cases":  {1: (0.05, 0.02, 0.01), 2: (0.06, 0.02, 0.01),
                   3: (0.07, 0.03, 0.01), 4: (0.08, 0.03, 0.01)},
        "deaths": {1: (0.03, 0.02, 0.01), 2: (0.04, 0.02, 0.01),
                   3: (0.05, 0.02, 0.01), 4: (0.06, 0.02, 0.01)},
    },
}

# -------------------------------------------------------------------- spread
# Cumulative probability of a BDBV outbreak in each neighbour over the next four
# weeks. Two formal risk classifications were published INSIDE this run's window
# and both are used:
#   * IHR EMERGENCY COMMITTEE, second meeting 18 Aug, temporary recommendations
#     published 24 Aug. PHEIC MAINTAINED. Risk tiers as of 14 Aug: VERY HIGH -
#     DRC only; HIGH - the nine States Parties with land borders adjoining
#     community transmission, named verbatim as Angola, Burundi, Central African
#     Republic, Republic of Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia;
#     LOW - all other States Parties, WHICH INCLUDES KENYA. Verbatim: "Neither
#     the suspension of flights or waterways routes ... nor denial of entry to
#     travellers ... are recommended."
#   * WHO RAPID RISK ASSESSMENT v4, published 20 Aug (data to 13 Aug as stated;
#     see the date-mislabel note in the methods document). DRC very high; land-
#     border countries high; rest of the African Region and global low. Names
#     "Uganda, the Central African Republic and South Sudan ... of particular
#     concern for importation", with CAR and South Sudan "further compounded by
#     high humanitarian needs, population displacement, insecurity and underlying
#     limitations in health-system capacity".
# NO per-country numeric rating exists in any published document - WHO stratifies
# by tier only - so the numbers below are this run's, not WHO's.
#
# THE DOMINANT DOWNWARD SIGNAL, and it now outweighs the outbreak's growth: NINE
# CONSECUTIVE WEEKS with zero detected international exportation, the last on
# 21 Jun, over a period in which DRC's confirmed count rose roughly five-fold.
# Against that: Africa CDC (22 Aug) estimates only 30-40% of cases are detected
# ("if you have to look at the real burden, we should be over 10,000 to 15,000
# cases"), which cuts both ways - it raises the true exportation hazard ~2.5-3x
# AND lowers the probability that an importation, if it occurs, is DETECTED and
# CONFIRMED inside the resolution window. These largely offset.
#
# MOVES THIS WEEK, each evidence-driven:
#   * KENYA DOWN, .05 -> .03 at +4, the clearest downgrade. Formally reclassified
#     to the LOW tier by the IHR EC on 24 Aug - it has no land border with DRC.
#     Uganda's 42-day clock closes 27 Aug, removing the proximate hazard.
#     National readiness raised to 81% (18 Aug); 196 suspected alerts all
#     negative; >450,000 travellers screened; mobile labs at Busia and Bungoma.
#     DISAGREEMENT RECORDED: Africa CDC's own at-risk list still includes Kenya
#     (and Ethiopia) while excluding Republic of the Congo and Uganda. Kenya is
#     not taken to the floor because Nairobi is a WHO logistics hub for the
#     response and its realistic pathway is a responder/air importation, as
#     France's was.
#   * CAR UP, .04 -> .06 at +4, the clearest upgrade. Africa CDC, 22 Aug,
#     verbatim: "Growing transmission in the DRC's northern Bas-Uele province
#     near the Central African Republic has made cross-border surveillance
#     increasingly urgent." CAR hosted the WHO/Africa CDC/CEMAC cross-border
#     consultation at Bangui on 14-15 Aug; a mobile laboratory is deployed at Obo
#     near the DRC and South Sudan borders. RESTRAINT APPLIED: Bas-Uele still had
#     only 2 confirmed cases at 22 Aug, so the corridor is newly CREDIBLE, not
#     yet newly LOADED.
#   * RWANDA UP, .06 -> .07 at +4, on a correction to the affected-province read
#     rather than on new spread. NORD-KIVU AND SUD-KIVU ARE BOTH AFFECTED and
#     Nord-Kivu is the second focus and the fastest-growing large one: 714
#     cumulative cases, 490 deaths at 22 Aug, +72.4% cases on the 21-day
#     comparison, provincial CFR 70.5% - the highest of any province - and GOMA
#     HEALTH ZONE IS ON THE AFFECTED LIST. The Rubavu-Goma crossing partially
#     REOPENED on 1 July after a one-month closure, so the corridor is more open
#     than it was in June; Rwandan informal exports to DRC exceed US$130m/year,
#     the highest of any of its neighbours. Rwanda's preparedness is strong
#     (Marburg 2024 experience, 150 professionals trained, repeat WHO readiness
#     assessment, decentralised testing), which is why local_transmission is held
#     well below imported_case.
#   * REPUBLIC OF THE CONGO UP from the floor, .02 -> .03 at +4. Tshopo has added
#     four health zones and Kisangani is the head of Congo River navigation. RRA
#     v4, verbatim: "With BVD cases reported in Kisangani, a major port city
#     linking the Congo River to Kinshasa, and connecting to the Republic of the
#     Congo, and indirectly to the Central African Republic (CAR) and Angola, the
#     potential for further geographic spread is higher", warning that many river
#     sites are "informal landing sites and small private ports operating outside
#     formal public health oversight". The "Fleuve Congo sans Ebola" project
#     launched 20 Aug names the Kinshasa-Brazzaville-Bangui corridor explicitly -
#     a $9m OCHA-funded, ten-ministry initiative with isolation hubs at Kisangani,
#     Mbandaka, Kwamouth and Kinshasa, floating mobile laboratories and quarantine
#     logistics for river vessels, launched on the back of 10 cases at Kisangani
#     and aimed at protecting Kinshasa (~20m people, still zero cases) and at
#     reducing transmission risk "vers les pays voisins, en particulier la
#     Republique du Congo et la Republique centrafricaine". The IHR EC's new
#     24 Aug recommendations independently call for "BVD surveillance on vessels
#     navigating inland waterways, connecting areas with community BVD
#     transmission with major urban centers, including the Capital Kinshasa."
#     Restraint: Tshopo has only 15 cumulative cases, Kinshasa is unaffected, and
#     only 35% of designated PoEs in Tshopo are functional.
#   * SOUTH SUDAN HELD at .13 at +4, still the highest. Haut-Uele, which abuts it,
#     is the fastest-growing province in relative terms (+156.4%, Rt 1.79) and
#     added Gombari; RRA v4 names it "particular concern"; readiness has climbed
#     29% -> 45% -> 65%. But the affected health-zone list does NOT include
#     Faradje or Aba, the actual border zones - the wave is one tier inland at
#     Isiro/Wamba/Gombari - and Aru/Ariwara on the Ituri side are declining. The
#     Lancet ID stochastic model's 69.3% twelve-week importation probability for
#     South Sudan is treated as a CALIBRATION CEILING that has already been
#     falsified: nine of those twelve weeks have elapsed with zero importation.
#   * BURUNDI held at .03 imported but with local_transmission held relatively
#     HIGH (.02 at +4, a 0.67 conditional ratio). Sud-Kivu is affected but
#     dormant (3 cumulative cases, none in the last 21 days). The vulnerability
#     is documented and in-window: SOS Medias Burundi, 14 Aug, from Burunga on
#     Lake Tanganyika, reports ONE identified treatment centre judged
#     "insufficient and relatively distant", inadequate traveller screening with
#     night-time control lapses, and fishing communities in regular contact with
#     Congolese fishermen. Burundi is the ONLY land-border neighbour absent from
#     AFRO 14's list of eight high-priority countries that completed REPEAT
#     readiness assessments.
#   * TANZANIA, ZAMBIA, ANGOLA flat at the floor. None borders an affected
#     province; the nearest focus to Tanzania (Sud-Kivu) is dormant and ~700 km
#     away, Zambia's DRC border is with unaffected Haut-Katanga and Lualaba, and
#     Angola's is with unaffected Kongo Central/Kwango/Lunda. ANGOLA AND ZAMBIA
#     ARE FLAGGED AS STRUCTURAL PRIORS: no outbreak-specific evidence for either
#     was found in the 15-25 Aug window beyond generic inclusion in the ECSA-HC
#     33-point-of-entry intervention launched 21 Aug and a repeat WHO readiness
#     assessment. Their numbers are geography-driven floors, not measurements.
# CONDITIONAL ONWARD-TRANSMISSION CALIBRATION: the only realised precedent is
# Uganda - 15 importations producing 5 locally acquired cases, all in a country
# with above-average capacity - while France (1 importation) and Germany (2
# medevacs) produced zero secondary cases. local/imported ratios at +4 are
# therefore set above the Uganda precedent for South Sudan (0.54), CAR (0.67) and
# Burundi (0.67), and below it for Rwanda (0.43), Kenya (0.33) and Tanzania
# (0.33).
# ANY_NEIGHBOUR/imported runs 0.13 -> 0.35 over four weeks, essentially unchanged
# from last week's 0.13 -> 0.34: the upgrades and downgrades very nearly cancel,
# which is the honest result and is not smoothed away.
# MECHANICAL FLOOR, disclosed again because it still binds: probabilities are
# reported to 2 dp and must stay interior, so 0.01 is the smallest expressible
# value. With six of nine neighbours at that floor for local_transmission at +1,
# ANY_NEIGHBOUR/local cannot fall below 1-(0.99)^9 = 0.086 however low the
# underlying risk is. Read ANY_NEIGHBOUR/local at +1 as "at most ~0.09", not as a
# point estimate.
SPREAD = {
    #                            imported_case                  local_transmission
    "South Sudan":              ({1: .04, 2: .07, 3: .10, 4: .13},
                                 {1: .01, 2: .03, 3: .05, 4: .07}),
    "Central African Republic": ({1: .02, 2: .03, 3: .05, 4: .06},
                                 {1: .01, 2: .02, 3: .03, 4: .04}),
    "Rwanda":                   ({1: .02, 2: .04, 3: .05, 4: .07},
                                 {1: .01, 2: .01, 3: .02, 4: .03}),
    "Burundi":                  ({1: .01, 2: .02, 3: .03, 4: .03},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Republic of the Congo":    ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .01, 4: .02}),
    "Kenya":                    ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Tanzania":                 ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Zambia":                   ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Angola":                   ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
}

# -------------------------------------------------------------- underreporting
# ONE reporting-rate distribution per country x metric; underreporting_rate and
# underreporting_factor are exact transforms carried through the SAME quantiles.
# Both transforms are monotone DECREASING, so the quantiles flip.
#
# DRC CASES REVISED DOWN 0.360 -> 0.350, and the band widened at the bottom.
# The evidence moved down on two of four anchors, one materially, and the fourth
# is new:
#   * *** epiforecasts' ONSET-TRIANGLE ASCERTAINMENT POSTERIOR FELL MATERIALLY.
#     Build 1566 (22 Aug): 30% CrI 0.280-0.335, 90% 0.201-0.428, median ~0.307.
#     Build 1505 (15 Aug): 30% 0.337-0.403, 90% 0.251-0.510. That is a fall of
#     ~0.06 on the median in one week, and it is the single most directly
#     comparable published quantity to the number adopted here. ***
#   * NEW ANCHOR, Africa CDC, 22 Aug: modelling indicates only 30-40% OF CASES
#     ARE BEING DETECTED - "if you have to look at the real burden, we should be
#     over 10,000 to 15,000 cases." The two halves of that statement are not
#     mutually consistent (10,000-15,000 against 5,514 confirmed implies 0.37-
#     0.55), and the cleaner quantity is the stated 0.30-0.40 detection rate.
#     Recorded rather than reconciled.
#   * epiforecasts' INFECTION-RATIO ascertainment is FLAT: cumulative infections
#     12,398 (90% 9,149-18,941) against 5,514 confirmed gives 0.445 (90% 0.291-
#     0.603), against 0.443 last week. Their own phrasing: "roughly 1.7-3.4x as
#     many infections". This is the one anchor that did not move and it is the
#     highest of the four.
#   * p_drc, one component of their multi-stage chain rather than overall
#     ascertainment, eased 0.658 -> 0.638.
# UNCHANGED ANCHORS: WHO's working estimate of "3-4 times larger than we are
# currently observing" (0.25-0.33), reported by Forbes on 4 Aug, with no WHO
# restatement in the 5-25 Aug window; Drake's linked-case bracket (0.20-0.46);
# Ihekweazu's "80% of new cases are outside our contact lists"; and Africa CDC's
# finding that DRC lists ~8 contacts per case against a 40-60 target with an
# effective contact-tracing rate "in the range of 12-18% of the expected".
# CAUTION CARRIED: the 80% figure and WHO's "55-60% with no identifiable source"
# are DIFFERENT quantities and must not be conflated.
# COUNTERVAILING, and the reason this is a 0.010 move and not a 0.030 one:
#   * Ituri test positivity FELL on a RISING denominator - 25.4% -> 26.7 -> 21.1
#     -> 18.3 -> 15.9% across 16-21 Aug while samples rose 248 -> 389. That is
#     one of the few ascertainment indicators that cannot be explained away as a
#     detection artefact, and it is the first genuinely good news on this
#     deliverable in three runs. It is real but narrow: it covers one province,
#     six days, and it reversed on 22 Aug (20.2% on 173 samples) when Ituri's
#     throughput collapsed.
#   * Laboratory capacity is genuinely up, though WHO cannot agree with itself on
#     the count: AFRO 14's dashboard says 22 testing laboratories (16 Aug), RRA
#     v4 says 19 molecular-testing labs (13 Aug), and the AFRO 24 Aug press
#     release says "19 laboratories capable of processing more than 3000 samples
#     a day". Against 1-2 at declaration on any of the three counts. >400 genomes
#     shared; 20,016 RadiOne plus 4,320 manual PCR tests delivered cumulatively;
#     validated-suspect investigation ran 73.9-100% across week 34, median 93.4%.
#   * Community-death share is FLAT, not rising: 58.7% across week 34 on the
#     INSP single-day-summed basis, against AFRO 14's ~60% on a six-week-average
#     basis. Two different bases that happen to agree - recorded as such. AFRO 14
#     finally DEFINES the term, verbatim: "community death refers to death
#     occurring outside a designated Ebola treatment facility, including at home,
#     in the community, or in another (non-Ebola) health facility", and gives the
#     underlying counts - "an average of approximately 162 community deaths and
#     98 treatment facility deaths were reported each week" over six weeks. Its
#     Figure 3 supplies the first clean weekly series on a single basis: weeks
#     26-33 run 50.6, 50.0, 65.4, 63.2, 62.8, 55.4, 65.5, 61.5% - high, noisy,
#     and with no trend.
# PULLING THE RATE DOWN, and these are the two starkest capacity findings yet:
#   * WHO RRA v4, verbatim: "only eight of the 54 affected health zones have
#     received training to conduct surveillance activities, including detailed
#     case investigations" - 8/54 = 14.8%.
#   * CONTACTS UNDER FOLLOW-UP FELL 12.8% WHILE CASES ROSE, from 19,630 on
#     16 Aug (AFRO 14) to 17,127 on 22 Aug (INSP N-0100). Neither publisher
#     explains it. Set against RRA v4's warning that only 18,811 contacts were
#     line-listed with detailed information "while the number of contacts
#     reported as being under follow-up is significantly higher", the headline
#     follow-up percentages are measured against a denominator that is itself
#     unreliable and now shrinking.
# MEDIAN ADOPTED: 0.350 for DRC cases. The 90% band 0.210-0.555 spans WHO's
# 0.25-0.33, Africa CDC's 0.30-0.40, the linked-case 0.20-0.46, epiforecasts'
# onset-triangle 0.201-0.428 and most of its infection-ratio 0.291-0.603 -
# deliberately, because these remain genuinely irreconcilable and that belongs in
# the interval, not the median.
#   rr_cases  0.350 -> true cases  5,588/0.350 = 15,966 (2.86x reported)
#   rr_deaths 0.440 -> true deaths 2,694/0.440 =  6,123
#   implied true CFR 38.4% - inside the historical BDBV band of 25-40% AND inside
#   epiforecasts' structural 90% CrI of 37.0-59.0% simultaneously. That remains a
#   genuinely independent check on two separately derived rates.
# DEATHS HELD AT 0.440. epiforecasts' death posteriors are the two that did NOT
#   move this week - death_ascertainment 0.780-0.949 (was 0.788-0.949) and
#   death_confirmation 0.310-0.628 (was 0.315-0.624), both flat at 90%. Deaths
#   remain reported MORE completely than cases because the community-death/
#   post-mortem-swab channel is DRC's dominant detection mechanism and is visibly
#   working (155 of 264 week-34 confirmed deaths were community deaths confirmed
#   by swab), but most deaths never pass through a designated facility, so the
#   level stays well below Uganda's.
#   BASIS TRAP RESOLVED, because it would otherwise justify a large wrong move:
#   epiforecasts publishes TWO death parameters and only one is the right
#   analogue. `death_ascertainment` (0.780-0.949 at 90%, median ~0.89) is the
#   probability a BVD death is ASCERTAINED; `death_confirmation` (0.310-0.628,
#   median ~0.45) is the probability it is LABORATORY-CONFIRMED. This series
#   tracks CONFIRMED deaths, so `death_confirmation` is the comparable quantity,
#   and the adopted 0.440 sits almost exactly on its median. Substituting the
#   ~0.89 ascertainment figure would roughly double the implied reporting rate
#   and drive the implied true CFR to ~19%, far below any BDBV precedent.
#   Recorded because the higher number is the more prominently displayed of the
#   two.
#   WHO'S OWN CFR CAVEATS, both new this week and both pointing UP: as of 10 Aug
#   "more than 700 confirmed cases had no final outcome", and "more than 100
#   probable deaths that occurred before the outbreak was declared have been
#   investigated and are awaiting Ministry of Health validation" - WHO says each
#   "could increase the reported CFR" (RRA v4, verbatim). A further 233 Ituri
#   deaths sit in an "A ventiler" row with no health zone assigned, and that
#   backlog is GROWING (206 on 20 Aug -> 223 on 21 Aug -> 233 on 22 Aug).
# STRUCTURAL CONTEXT, unchanged: the cryptic phase was never ascertained. tMRCA
#   15 Mar (Skygrid) / 8 Mar (ExpGrowth) on 139 genomes (Mbala-Kingebeni et al.,
#   virological.org thread 1045), with Volz's ML replication at 18 Mar (bootstrap
#   95% CI 2 Feb-17 Apr). RE-VERIFIED THIS RUN: the thread still has exactly two
#   posts and NO updated run exists despite >400 genomes now shared with WHO.
#   Two independent back-calculations of transmission onset now disagree:
#   Verheyden & Mudogo (medRxiv, 12 Aug, still v1) give 19 April (95% HDI 9-27
#   Apr) with early doubling 5.50 d (4.24-7.83); the SEIDR optimal-control paper
#   (medRxiv 10.64898/2026.08.17.26360567, 21 Aug) gives 28 March (window 31 Mar-
#   3 Apr) with R0 = 1.83 (95% CI 1.81-1.84), decomposed into R0_I = 1.14 from
#   living cases and R0_D = 0.69 from deceased bodies - the latter implying that
#   a 20.09% safe-burial rate alone would take R0_D below 1.
#   *** HISTORICAL ANCHOR RETRACTED. Every previous run in this series cited
#   "the 2007-08 Uganda BDBV outbreak's 56 lab-confirmed cases were only ~38% of
#   its 149 eventual total" as a precedent for low ascertainment. WHO's OWN
#   current document contradicts it: RRA v4's historical comparison table (p.11)
#   gives Uganda 2007-2008 as "149 total (131 confirmed and 18 suspected)" - an
#   88% confirmed fraction - and attributes the figure "56 confirmed" to the
#   SEPARATE DRC 2012 outbreak. The classic source (MacNeil et al., EID 2010;
#   16(12):1969-72) does report 56 laboratory-confirmed of 93 putative for Uganda
#   2007-08, so the literature is genuinely inconsistent, most likely because
#   retrospective serology reclassified suspects as confirmed years later. Either
#   way the anchor cannot be used in the direction it was used: on WHO's current
#   framing it pushes ascertainment UP, not down. It is therefore DROPPED from
#   the evidence set rather than re-signed, and the median is not moved on it. ***
# NO SEROSURVEY EXISTS and none is coming - re-verified NEGATIVE for a second
#   consecutive week across a full medRxiv + bioRxiv sweep of 5-25 Aug (4,905
#   abstracts), Europe PMC (0 hits for 2026), Research Square, Preprints.org and
#   WHO AFRO SitRep 14. Ascertainment will remain model-identified only through
#   20 Sep. A Zaire-ebolavirus seroprevalence prior was again deliberately NOT
#   substituted.
# UGANDA 0.890 / 0.926, nudged up marginally from 0.885/0.923 on nine clear weeks,
#  a completed retrospective review and a 42-day monitoring period closing 27 Aug
#  with no new case. Still discounted from 1.0 for possible unrecognised mild
#  importations across informal crossings and because n=20 gives no power to
#  detect a missed chain.
#  TENSION RECORDED, AND IT WIDENED THIS WEEK: epiforecasts' p_uganda posterior
#  fell from median 0.729 (90% 0.442-0.935) to 0.692 (90% 0.414-0.915) while this
#  run nudged Uganda UP. The two are not the same quantity - p_uganda is one
#  component of a multi-stage ascertainment chain, not overall ascertainment -
#  but the direction of disagreement is now opposite and is recorded, not buried.
#  The DRC-vs-Uganda CFR gap - 48.2% vs 10.0%, same virus, same weeks - remains
#  the cleanest single demonstration that DRC's series is skewed toward severe and
#  fatal presentations. That gap has widened again.
# The spec's "Uganda <= DRC" is read as a constraint on UNDERREPORTING: Uganda's
#  underreporting_rate <= DRC's, hence its reporting_rate >=.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.210, 0.290, 0.350, 0.425, 0.555),
        "deaths": (0.275, 0.370, 0.440, 0.520, 0.650),
    },
    "Uganda": {
        "cases":  (0.710, 0.832, 0.890, 0.935, 0.972),
        "deaths": (0.750, 0.885, 0.926, 0.961, 0.988),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual notified total already reported after k
# further weeks.
#
# *** THE WHO CHART IS CONFIRMED DEAD, AND A BETTER SUBSTITUTE HAS BEEN FOUND.
#     THIS DELIVERABLE IS RE-BASED THIS RUN. ***
# (1) THE CHART IS NOT COMING BACK. SitRep 13 deleted Figure 1 - "confirmed cases
#     by epidemiological week of notification" - which was this deliverable's only
#     direct observational basis. SitRep 14 does NOT restore it, and the evidence
#     that it was pulled deliberately is now forensic rather than inferential:
#     SitRep 14's figure numbering jumps FIGURE 1 -> FIGURE 3 with no Figure 2
#     caption anywhere in the document, and an image-to-caption audit finds no
#     unlabelled graphic occupying the Figure 2 slot. The figure was removed from
#     the template and the sequence was not resequenced. What SitRep 14 publishes
#     instead is a DAILY curve by DATE OF REPORT, plus a Figure 3 that is a
#     PROPORTION of deaths by place of death over epi weeks 26-33 - weekly
#     resolution, but proportions, not counts. Note that SitRep 14 DID restore the
#     risk assessment and the full pillar annex, so the notification-week chart is
#     the single conspicuous exception - the one chart whose absence conceals
#     right-truncation.
# (2) THE SUBSTITUTE IS BETTER THAN WHAT WAS LOST. A digitised SYMPTOM-ONSET
#     reporting triangle built from the INSP daily SitReps exists as an open CSV
#     (epiforecasts/BVDOutbreakSize, data/onset_curve_scanned.csv): 3,190 rows,
#     35 snapshots, SitReps 059-100, running to 22 Aug 2026. That is a genuine
#     multi-vintage reporting triangle on an OCCURRENCE basis, which is what this
#     deliverable actually asks for ("the fraction of that week's TRUE cases
#     unreported now"), and it is measured to the anchor date rather than
#     stopping at week 31 as the WHO-chart measurement did.
#     MEASURED COMPLETION, as % of the 22-Aug value, by days d after the onset
#     week's Sunday (median over onset weeks 27-31):
#         d=0  ~13%   d=4  ~30%   d=8  ~71%   d=14  ~88%   d=21  ~93%   d=28 ~95%
# (3) FOUR CAVEATS ON THAT MEASUREMENT, and the first one is why the d=0 point is
#     NOT taken at face value:
#     * THE d=0 POINT IS AXIS-CONTAMINATED. The INSP onset figure's x-axis stops
#       0-8 days short of its own report date (measured lags over 10-22 Aug: 6,7,
#       8,9,6,7,1,2,3,0,2,6 days). An onset date past that axis is a date the
#       figure says nothing about, not a bar of height zero. SitReps 097-100 all
#       print a rightmost tick of 17 August while the report date runs to 22 Aug.
#       So ~13% understates true d=0 completeness by an unknown amount.
#     * BACKFILL IS NOT MONOTONE. Onset week 27 reads 353 (9 Aug) -> 315 (10 Aug)
#       -> 343 (14 Aug) -> 337 (16 Aug) -> 364 (22 Aug). Same steep-correction-
#       then-oscillation pattern found on the WHO chart, but noisier; digitisation
#       noise (-5.0% to +1.6%) is comparable to the between-vintage increments.
#     * THE REFERENCE IS ITSELF INCOMPLETE. Onset week 26 has risen 245 -> 298
#       (+21.6%) between 14 Jul and 22 Aug, five weeks after the fact. Every
#       percentage above is relative to a denominator still growing, so TRUE
#       completion at every horizon is LOWER than tabulated.
#     * THE NEVER-ATTRIBUTED FRACTION IS LARGE AND GROWING. SitRep 100's onset
#       figure prints n = 4,238 against 5,514 cumulative confirmed: 23.1% of
#       confirmed cases carry no plotted onset date, against 8.3% unattributed on
#       the old WHO notification-week chart.
# (4) *** THE TWO-BASIS TRAP, STATED EXPLICITLY BECAUSE IT IS THE SINGLE EASIEST
#     WAY TO GET THIS DELIVERABLE BADLY WRONG. *** On a DATE-OF-REPORT basis -
#     which is what the ANCHOR and WEEKLY_NEW above use - right-truncation is
#     approximately ZERO. The INSP weekly increments lock once the week closes and
#     reconcile exactly against WHO's own prose (DON615 names week 32 as 579/304;
#     AFRO 14 names week 33 as 640/367). A late-confirmed case lands in the week
#     it is CONFIRMED and the weekly increment never backfills. On an ONSET/
#     OCCURRENCE basis, truncation is enormous, as (2) shows. These are different
#     quantities and must not be blended. This deliverable is on the OCCURRENCE
#     basis, per the spec's "that week's true cases", so the onset triangle is the
#     right instrument and the anchor's 565 is NOT its denominator. The build
#     emits pure fractions, so no figure mixes bases.
# (5) A THIRD SOURCE CONTRADICTS THE TRIANGLE AND IS RECORDED, NOT HIDDEN.
#     epiforecasts' own fitted delay CDF (median onset-to-report ~5-6 d, ~55-60%
#     by 7 d, 85% by ~10 d, 95% by ~2.5 wk) is materially FASTER than the
#     triangle it was fitted to. At the anchor a week-34 onset is aged 2-9 days
#     (mean 5.5), which on that CDF implies ~50% reported now against the
#     triangle's ~13-30%. The adopted trunc[0] of 0.450 sits between the two,
#     nearer the model, because the triangle's d=0 point is the one contaminated
#     by the axis gap.
# (6) *** AND THE ONE POSTERIOR THAT MOVED, MOVING THIS DELIVERABLE DOWN.
#     epiforecasts' posterior for the share of an onset date's eventual reports
#     arriving within 7 days FELL MATERIALLY: build 1566 gives 30% CrI 0.405-0.454
#     and 90% 0.334-0.528, against build 1505's 0.485-0.521 and 0.427-0.583 - a
#     drop of ~0.08 on the central value in one week. Reporting is SLOWER than
#     last week's profile assumed, not faster. ***
# NET EFFECT ON THE PROFILE: trunc[0] for DRC cases is cut hard, 0.600 -> 0.450,
# and the whole curve is re-shaped to the measured triangle - steeper in the
# middle (trunc[1] 0.865 -> 0.800) and reaching the convergence floor later. This
# is the largest single revision in this run and it is a RE-BASING, not a
# re-estimate: last week's numbers were measured on a different (notification)
# basis from a chart that no longer exists.
# CORROBORATING, and newly quantified this week: the 22 Aug completeness collapse
# (alerts -29.7%, Ituri samples -55.5%, Ituri contacts -49.1%, 8 Ituri health
# zones not transmitting) is a live, dated instance of exactly the mechanism this
# deliverable measures. AFRO 14 lists the standing obstacles verbatim as
# "specimen transport, timely return of results, laboratory reporting and data
# integration". No quantified turnaround time or backlog size has been published
# anywhere since 2 Aug.
# Deaths remain a STRUCTURAL PRIOR, flagged as such: WHO has still never published
# a deaths-by-notification-week curve (AFRO 14's new Figure 3 is a PROPORTION by
# place of death, not a notification-week count, so it does not supply one).
# Confirmed-death reporting inherits the case delay PLUS a post-mortem
# confirmation step (death_confirmation 0.310-0.628), so deaths are truncated
# more than cases at every horizon except the last.
# Uganda's cohort week contains ZERO incidence, so its profile is the structural
# truncation that would apply to a case arising now (fast, given six regional labs
# returning results in hours), not an observed shortfall.
# CONSTRAINT DISCLOSED, unchanged: the build composes still[k] = 1 - trunc[k]*rr,
# which ties still_unreported_+4 to the permanent undercount 1-rr. Holding that
# convergence to within 0.02 puts a floor of ~0.96 under trunc[4]. The measured
# evidence argues for a longer tail than that floor allows, so trunc[4] is set at
# the floor rather than below it, and the residual - a few percent of each week's
# true count still recoverable beyond +4 - is disclosed here instead of encoded.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.450, 1: 0.800, 2: 0.890, 3: 0.930, 4: 0.966},
        "deaths": {0: 0.400, 1: 0.755, 2: 0.855, 3: 0.910, 4: 0.965},
    },
    "Uganda": {
        "cases":  {0: 0.900, 1: 0.975, 2: 0.992, 3: 0.997, 4: 0.999},
        "deaths": {0: 0.930, 1: 0.982, 2: 0.994, 3: 0.997, 4: 0.999},
    },
}

# Unchanged from last week, and for the same reason: the measured own-cut-off
# spread is 0.488-0.834 on a central 0.627, and the freeze-then-jump revision
# pattern means an individual +k increment is not just uncertain in size but
# frequently ZERO followed by a large catch-up. A wide, right-skewed band on each
# incremental leg is the honest representation of a lumpy revision process.
# ONE CHANGE: the `u0` band is TIGHTENED at both ends, and for a coherence reason
# rather than a confidence one. Re-basing trunc[0] from 0.600 to 0.450 raises
# DRC/cases u0 from 0.784 to 0.843, and last week's x1.20 upper factor would push
# hi90 to 1.012, clipped by the build to 1.000. A stated 1.000 asserts that NONE
# of week 34's true cases is yet reported, which is flatly contradicted by the 493
# cases actually reported over 17-22 Aug. The band is therefore set from the
# extremes of its own components instead: u0 = 1 - trunc[0]*rr, so the pessimistic
# corner (trunc[0] ~0.25, rr ~0.21) gives ~0.947 and the optimistic corner
# (trunc[0] ~0.65, rr ~0.555) gives ~0.639. Factors of 0.76 and 1.13 on a median
# of 0.843 reproduce that range without clipping.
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
    "Uganda": (0.05, 0.35),
}

# ---------------------------------------------------- pharmaceutical status
# Per the spec, no pharmaceutical-driven decline is assumed. This run VERIFIES
# rather than assumes it.
#   * ERVEBO (rVSV-ZEBOV). The WHO Technical Advisory Group on candidate vaccine
#     prioritization (TAG-CVP) met 31 July 2026 (report published 7 August, DOI
#     10.2471/B09865) and recommended, verbatim: "With one exception, the TAG-CVP
#     members were of the view that Ervebo should be prioritized for inclusion in
#     a Phase 3 trial in the context of the ongoing BDBV outbreak". Its own
#     caveat remains decisive for this forecast, verbatim: "Expectations need to
#     be managed about its likely protective effect if used in a Phase 3 ring
#     vaccination trial as efficacy against symptomatic disease and transmission
#     may not be high whereas protection against a fatal outcome may be
#     achieved."
#     *** MATERIAL CHANGE THIS WEEK, AND IT REVERSES A WHO POSITION IN 48 HOURS.
#     ERVEBO DOSES HAVE SHIPPED. *** On 20 Aug the International Coordinating
#     Group released 70,000 doses from the global stockpile to DRC: 20,000 for a
#     Phase 3 ring-vaccination trial and 50,000 for FRONTLINE AND HEALTH WORKERS
#     "in line with the current recommendations of SAGE". Gavi funded the
#     shipment ($7m) plus $6m for high-risk-area vaccination. The first lot of
#     16,520 doses reached Kinshasa on 22 August.
#     THE REVERSAL, recorded because it bears on how fast policy is now moving:
#     WHO AFRO SitRep 14, published 18 Aug, states verbatim that "WHO guidance
#     continues to state that the licensed ERVEBO vaccine should not be used
#     programmatically for BVD, as available evidence is insufficient to
#     establish meaningful cross-protection", and that evaluation "remains a
#     research question rather than an established response intervention". Two
#     days later 50,000 non-trial doses were released. WHO frames this as
#     SAGE-aligned rather than programmatic.
#     WHY THIS STILL DOES NOT CHANGE THE FORECAST, and each reason is load-
#     bearing:
#       - NO trial registration exists (ClinicalTrials.gov searched directly for
#         Ervebo, rVSV-ZEBOV, MBP134, obeldesivir, ChAdOx1 Ebola and Bundibugyo,
#         all studies and 2026-start-filtered; ISRCTN and ICTRP also checked),
#         NO protocol is posted, and NO first-dose date has been announced.
#       - WHO's own efficacy statement, verbatim: "It is not known whether Ervebo
#         may be protective against the Bundibugyo virus in humans." Ervebo's GP
#         is ~35% divergent from the BDBV GP.
#       - Ring vaccination acts on the NEXT generation. BDBV's generation interval
#         is ~12-14 days, so 20,000 trial doses first administered at some
#         unannounced date could not produce a measurable transmission effect by
#         20 September even if efficacy were high.
#       - Scale: 20,000 ring doses against ~570 confirmed cases/week and ~17,000
#         contacts under follow-up.
#       - The TAG-CVP's own caveat says the transmission effect may be small while
#         the mortality effect may be real. IF ANYTHING MOVES INSIDE THE WINDOW IT
#         IS CFR, NOT INCIDENCE - and the 50,000 frontline doses are most likely
#         to bend the health-worker curve (155 infections / 45 deaths cumulative)
#         before they bend anything else. The death path above is NOT reduced on
#         this, because no dose had been administered at the anchor.
#       - The strongest human signal to date remains observational and small: DRC
#         MoH DHIS2 tracker data on NINE BDBV-infected individuals who had
#         previously received Ervebo, all of whom survived (Kuppalli et al.,
#         Lancet Infect Dis, Jul 2026).
#   * OTHER PIPELINE, all verified and none deployable in-window: the WHO-sponsored
#     PARTNERS platform trial is evaluating MBP134 (NOT MBP091 - different
#     molecule) plus remdesivir across five sites and has enrolled >100 confirmed
#     cases since 2 July; EBO-PEP is evaluating oral obeldesivir as post-exposure
#     prophylaxis; Oxford's ChAdOx1 BDBV Phase 1 vaccinated its first participant
#     on 24 July (50 healthy adults, ~620,000 doses stockpiled at Serum Institute
#     of India); Moderna's mRNA-1469 Phase 1 (NCT07737717, the ONLY registered
#     trial of the set) dosed first humans in Canada on 4 August. Nothing
#     BDBV-specific is past Phase 1.
#   * DRC has adopted remdesivir at cabinet level (Conseil des ministres, 14 Aug).
#     No licensed monoclonal (mAb114, REGN-EB3) is deployed against BDBV; the
#     licensed monoclonals are Zaire-ebolavirus-specific and are not expected to
#     cross-protect.
# CONCLUSION: no pharmaceutical-driven decline is possible inside this window.
# Any decline the forecast assigns probability to is non-pharmaceutical - case
# isolation, safe burial, contact tracing and susceptible depletion in the
# earliest-affected health zones. The SEIDR paper's control thresholds quantify
# what that would take: 58.12% protective-behaviour uptake for R0 < 1, 43.31%
# treatment/recovery rate for R0_I < 1, or 20.09% safe-burial rate for R0_D < 1.
