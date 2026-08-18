"""BDBV forecast run parameters — forecast_date 2026-08-18.

Full reasoning and provenance: forecasts/all/methods/2026-08-18.md.

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Verified
again this run against INSP SitReps N-086..N-093 (each carrying a `Date de
rapportage` with a `Date de publication` one day later) and against WHO AFRO
Weekly External Situation Report 13 (data cut-off Sunday 9 Aug) and WHO DON615,
which names "epidemiological week 32, 3 to 9 August 2026" — confirming the
Mon-Sun convention exactly. Epi week 33 = Mon 10 Aug - Sun 16 Aug.
CALENDAR TRAP, unchanged and still live: ECDC's CDTR uses Saturday-Friday weeks
and labels a 12 Aug data cut as "as of 13 August". All week arithmetic here uses
the WHO/DRC convention.

*** THIS RUN REVERSES THE PREVIOUS RUN'S CENTRAL READ. The 2026-08-11 run called
    a three-week plateau at ~535-567 confirmed cases/week and forecast 530 for
    the week ending 16 Aug. The outbreak instead ran at ~663. The plateau read is
    retracted in full; see the corrections register in the methods document. ***
"""

from datetime import date

FORECAST_DATE = date(2026, 8, 18)
ANCHOR_DATE = date(2026, 8, 16)         # end of epi week 33
CURRENT_WEEK_ENDING = date(2026, 8, 16)
HORIZON_DATES = [date(2026, 8, 23), date(2026, 8, 30),
                 date(2026, 9, 6), date(2026, 9, 13)]

# ---------------------------------------------------------------- affected set
# DRC + Uganda, unchanged, for a FOURTH run. Uganda has recorded no case since
# 21 Jun 2026 and its MoH declared the outbreak over on 28 Jul, but it stays in
# the affected set on the spec's tie-breaker - "a contained-but-not-closed chain
# still counts" - which this week is more sharply evidenced than ever:
#   * WHO's own 42-day clock is EXPLICITLY still running. DON615 (14 Aug),
#     verbatim: "In Uganda the most recent imported case was discharged from a
#     treatment centre on 16 July, and the 42-day enhanced monitoring period will
#     cease on 27 August." That date falls BETWEEN the +1 (23 Aug) and +2
#     (30 Aug) horizons of this run.
#   * The two clocks differ because they start from different events. MoH ran 42
#     days from the last LOCALLY TRANSMITTED case's discharge (16 Jun); WHO runs
#     42 days from the last patient of ANY origin (an imported Congolese
#     national, discharged 16 Jul). WHO AFRO SitRep 11 had Uganda on "Day 10 of
#     the 42-day countdown" when MoH declared on Day 12.
#   * WHO has published NO end-of-outbreak declaration for Uganda. AFRO SitRep 13
#     still carries a Uganda row (20/2 confirmed, 1/1 probable) and is still
#     titled "Democratic Republic of the Congo | Uganda | France".
#   * The operative risk assessment is still RRA v3 (6 Jun) - the v4 URL 404s -
#     and still grades Uganda HIGH.
# ONE CONTRARY SIGNAL, recorded because it is the first: DON615 DROPPED Uganda
# from its title, which now reads "...Democratic Republic of the Congo" alone
# (DON614 and earlier read "...Democratic Republic of the Congo & Uganda"). That
# is a WHO product beginning to de-scope Uganda. It is not a declaration, and it
# is outweighed by DON615's own body text keeping the 27 Aug clock alive.
# CONSEQUENCE TO CARRY FORWARD, now firmly dated: the WHO clock expires 27 Aug.
# If no Ugandan case occurs, the run on/after 2026-09-01 must move Uganda into the
# neighbour set - at which point KENYA LEAVES the neighbour set, having no DRC
# land border. This should be the last run in which Uganda is an affected country.
COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]

# DRC + Uganda land-border countries minus the affected set. Unchanged at 9.
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]

# --------------------------------------------------------------------- anchor
# A ONE-DAY carry-forward (last week's was two days), and the imputation method
# is the same one that UNDERSHOT last week, so it is disclosed and stress-tested.
#
# FIRM BASE, exactly sourced and double-corroborated:
#   DRC 4,945 confirmed / 2,325 confirmed deaths, CFR 47.0%, at 15 Aug 2026.
#   INSP/COUSP SitRep N-093/MVEBDB/15/08/2026, `Date de rapportage` 15 aout 2026,
#   `Date de publication` 16 aout 2026. Verbatim: "Depuis le debut de l'epidemie
#   jusqu'au 15 aout 2026, la Republique Democratique du Congo cumule 4 945 cas
#   confirmes dont 2 325 deces, soit une letalite de 47,0 %."
#   Corroborated by ECDC's live page (updated 17 Aug 15:35): "a total of 4 945
#   confirmed cases, including 2 325 related deaths (from data up until
#   15 August)". Corroborated a third time by the epiforecasts.io build of
#   17 Aug, whose observed inputs are 4,945 / 2,325 / 1,040 recovered / 730 in
#   isolation at 15 Aug.
#   Province sums check (6 provinces now): Ituri 4,194/1,838 + North Kivu 596/417
#   + Haut-Uele 138/62 + Tshopo 13/6 + South Kivu 3/1 + Bas-Uele 1/1
#   = 4,945/2,325. 55 of 151 health zones (36.4%); 730 in isolation; 1,040 cured.
#   DENOMINATOR TRAP, new this week: the health-zone denominator moved from 140
#   (5 provinces) to 151 (6 provinces) at N-090 when Bas-Uele was added, so the
#   53/140 -> 54/151 -> 55/151 sequence is NOT a like-for-like coverage series.
#
# *** LAST WEEK'S ANCHOR IS NOW SOURCED, AND IT WAS WRONG. *** The 2026-08-11 run
# carried forward to an estimated 4,337/2,002 at the week-32 week-ending. The
# true figure is 4,381/2,011 (INSP N-087, `Date de rapportage` 9 Aug), confirmed
# twice over: WHO AFRO SitRep 13 ("Data as of 09 August 2026") gives 4,381/2,011/
# CFR 45.9%, and DON615 states week 32 recorded 579 cases and 304 deaths, which
# added to the week-31 base of 3,802/1,707 reproduces 4,381/2,011 exactly. The
# estimate was 44 cases (1.0%) and 9 deaths (0.4%) LOW. The method was sound; it
# was applied in a week that turned out to be accelerating.
#
# CARRY-FORWARD to the 16 Aug week-ending. Week 33 is observed Mon-Sat only:
#   10 Aug +68/+50, 11 Aug +117/+67, 12 Aug +99/+56, 13 Aug +62/+30,
#   14 Aug +116/+58, 15 Aug +102/+53  =>  +564 cases / +314 deaths (6 of 7 days)
# NO PUBLISHER HAS RELEASED 16 AUG DATA. Verified exhaustively:
#   INSP SitRep      N-093, `Date de rapportage` 15 Aug (newest; N-094/095 404,
#                    and the WordPress REST API confirms no newer SitRep post)
#   WHO AFRO Weekly  SitRep 13, data 9 Aug (#14 unpublished; due today, Tuesday)
#   WHO DON          DON615, data to 12 Aug (no DON616)
#   ECDC page        data to 15 Aug (updated 17 Aug 15:35)
#   ECDC CDTR wk33   data to 12 Aug
#   Africa CDC       SitRep 88, 13 Aug
#   epiforecasts.io  build 1505, data cut 15 Aug, built 17 Aug
# Two independent imputations of the missing Sunday agree to within 1 case:
#   (a) like-for-like scaling: wk33 Mon-Sat / wk32 Mon-Sat = 564/492 = 1.146 on
#       cases and 314/253 = 1.241 on deaths; applied to wk32's own Sunday
#       (+87/+51) gives +99.7 cases / +63.3 deaths.
#   (b) weekday-shape scaling: wk33's Mon-Sat mean (94.0/52.3) times wk32's
#       Sunday-to-daily-mean ratio (1.052 cases, 1.175 deaths) gives
#       +98.9 cases / +61.5 deaths.
# ADOPTED: +99 cases / +62 deaths.
#   week 33 = 564 + 99 = 663 cases ; 314 + 62 = 376 deaths
#   anchor  = 4,945 + 99 = 5,044   ; 2,325 + 62 = 2,387   (CFR 47.3%)
# Sensitivity: the plausible Sunday range is +85 to +115 cases, moving the anchor
# by -14/+16 (0.3%) - an order of magnitude smaller than the forecast intervals
# below, and smaller than last week's realised imputation error. Not separately
# propagated; disclosed instead. The CFR path 45.9 -> 46.3 -> 46.6 -> 46.8 ->
# 46.8 -> 46.9 -> 47.0 -> 47.3% is smooth through the imputed point, which is a
# weak but real consistency check.
#
# WHY NOT ANCHOR AT 15 AUG ON THE EXACT FIGURE? Same reason as last week. The
# spec fixes `cumulative = anchor + running sum of weekly-new` with `+0` at
# `anchor_date`. A 15 Aug anchor against a 23 Aug +1 horizon would force the +1
# "weekly-new" cell to span EIGHT days, overstating the most scoreable metric by
# ~14%. Anchoring at the week-33 week-ending keeps `new` genuinely weekly, keeps
# days_from_anchor at 7/14/21/28, and keeps anchor_date == current_week_ending as
# in every prior run.
#
# Uganda 20 / 2: terminal series, static since 21 Jun (58 days at the anchor).
#   Re-confirmed verbatim by WHO AFRO SitRep 13's country table, which separates
#   confirmed from probable: 20 confirmed cases / 2 confirmed deaths, plus
#   1 probable case / 1 probable death (21/3 combined, CFR 14.3%). All in Kampala
#   district - NOT "Kampala and Wakiso", which appears in search summaries but in
#   no primary document. 18 recovered; 15 imported from DRC, 5 locally acquired
#   (four health workers and one driver, all infected before diagnosis).
#   Confirmed-only is used here for consistency with DRC, which has reported no
#   probable cases at national level at any point.
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 5044, "deaths": 2387},
    "Uganda": {"cases": 20, "deaths": 2},
}

# ------------------------------------------------------------- central paths
# Corrected Sunday series (cumulative / de-contaminated weekly-new):
#   wk24 2026-06-14   808 /  192      -   /   -
#   wk25 2026-06-21  1048 /  267    240 /  75
#   wk26 2026-06-28  1307 /  377    259 / 110
#   wk27 2026-07-05  1624 /  521    317 / 144
#   wk28 2026-07-12  1963 /  719    339 / 198
#   wk29 2026-07-19  2423 /  967    460 / 248
#   wk30 2026-07-26  3262 / 1437    567 / 296   (raw +839/+470)
#   wk31 2026-08-02  3802 / 1707    540 / 257   (raw +540/+270)
#   wk32 2026-08-09  4381 / 2011    579 / 289   (raw +579/+304)  [SOURCED]
#   wk33 2026-08-16  5044 / 2387    663 / 373   (raw +663/+376)  [1 day imputed]
# Do NOT chain across the 31 May case-definition break (SitReps 01-02 headlined
# SUSPECTED cases, peaking 1,077/246 on 26 May; from #03 negatives were discarded).
#
# WEEK 32 AND 33 DE-CONTAMINATION, from a day-by-day audit of SitReps N-086..093
# against each SitRep's own stated 24h counts:
#   * wk32 CASES are clean at 579. Stated daily new sums to the cumulative
#     difference. WHO DON614 had already named week 30 (567/296) as the previous
#     record; DON615 now names week 32 as "the highest weekly number of reported
#     cases (579) and deaths (304)".
#   * wk32 DEATHS carry a +15 SILENT addition. N-086 (8 Aug) raised cumulative
#     deaths by 44 while stating only 29 new deaths. No footnote. Clean ~289.
#   * wk33 CASES are effectively clean. Stated daily new sums to 565 against a
#     cumulative difference of 564; the 1-case gap is the near-cancellation of
#     three separate errors (N-089 -1, N-090 -1, N-093 +1).
#   * wk33 DEATHS carry +3 retrospective deaths, traceable entirely to N-090's
#     DISCLOSED Haut-Uele harmonisation. Verbatim: "*Les donnees cumulees ont ete
#     harmonisees avec l'equipe cadre de la province du Haut Uele." Clean ~373.
#   * N-093 (15 Aug) discloses an omission correction, verbatim: "Un cas de
#     Makiso (Tshopo), enregistre le 14 aout, avait ete oublie dans le cumul du
#     SitRep 092." Within-week, so no effect on the week-33 total.
#   * N-089 (11 Aug) has an undisclosed 1-case internal inconsistency: its
#     province rows sum to 4,567 but its total row reads 4,566. It is the only
#     SitRep in 086-093 that fails to reconcile to itself.
# NET: unlike week 30 (whose +839 was largely WHO's disclosed 22 July
# reconciliation - DON615, verbatim: "the large number of reported cases on
# 22 July represents the completion of a data reconciliation exercise, including
# cases that occurred earlier in the outbreak, rather than newly recorded
# cases"), weeks 32 and 33 are GENUINE INCIDENCE. The acceleration is real.
#
# *** THE CENTRAL READ, REVERSED: SUSTAINED RE-ACCELERATION, NOT A PLATEAU. ***
# Step ratios on the genuine series: 339->460 = 1.357 ; 460->567 = 1.233 ;
#   567->540 = 0.952 ; 540->579 = 1.072 ; 579->663 = 1.145.
#   Last-2 geometric mean 1.108/wk; last-3 1.053/wk.
# The 0.952 step at week 31 now reads as a single-week pause inside a growth
# regime, not as the onset of a plateau. Last week's run built a three-week
# plateau narrative on it and forecast 530 for week 33 against a realised ~663.
# Corroborated in every direction this week:
#   * epiforecasts.io (data cut 15 Aug, build 1505 of 17 Aug): Rt 30% CrI
#     1.08-1.23 (median 1.19), 60% 1.01-1.34, 90% 0.86-1.62. The 30% AND 60%
#     intervals now both lie ENTIRELY ABOVE 1; P(Rt>1) ~= 0.84 from the thinned
#     draws. Growth 0.007-0.017/day (30%), 60% now excludes 0. Doubling time
#     27.5-58.0 d (30%), and the 60% interval is FINITE for the first time
#     (14.5-94.1 d) where it previously spanned infinity.
#     IMPORTANT NON-MONOTONICITY, recorded so it is not over-read: Rt DIPPED
#     through the intervening builds (7 Aug cut: 30% 0.99-1.12; 11 Aug cut: 30%
#     0.94-1.09, straddling 1) and then jumped on the 12-15 Aug data. This is a
#     four-day-old turn, not a four-week trend.
#   * WHO DON615 (14 Aug), verbatim: the outbreak "is in a phase of intense
#     transmission. It is the largest Ebola outbreak ever reported in the country
#     and expanding faster than any previous Ebola outbreak." And: "The ongoing
#     rise in cases, broader geographic spread, and continued high mortality
#     demonstrate the rapidly changing scope of this public health emergency."
#   * WHO AFRO SitRep 13 (9 Aug), verbatim: the outbreak "remains uncontrolled,
#     with transmission continuing to outpace response capacity... transmission
#     is occurring faster than cases are being detected and isolated, while
#     contact-tracing capacity is increasingly stretched."
#   * A SIXTH province, Bas-Uele, was added on 12 Aug (Buta health zone; male in
#     his twenties, onset 4 Aug, travel history from Isiro in Haut-Uele, died).
#     55 of 151 health zones across 6 provinces at 15 Aug.
#   * Tedros (16 Aug): "It's moving faster than any previous Ebola outbreak. At
#     its current pace, it's on track to eclipse the West African Ebola outbreak
#     of 2014 to 2016." Africa CDC's Kaseya: "If we don't stop this outbreak, it
#     could last more than a year."
#
# THE CENTRAL PATH NEVERTHELESS DECELERATES GENTLY, because:
#   * Part of the rise is ASCERTAINMENT, not transmission, and WHO says so.
#     DON615, verbatim: "The increase is in part due to strengthened surveillance
#     activities, enhanced laboratory testing, and diagnostic capacity. However,
#     most of the increase reflects the expansion of the outbreak." Testing
#     capacity went from 2 laboratories at declaration to 19 operational units,
#     with RadiOne platforms returning results in under an hour and WHO's first
#     Emergency Use Listing for a BDBV-specific molecular diagnostic. An
#     ascertainment step-up raises the observed level once; it does not compound.
#   * epiforecasts' fitted response effect (Rt multiplier) is 0.65-0.79 at 30%
#     CrI, 0.45-0.97 at 90% - i.e. the response is measurably suppressing Rt,
#     though the 90% upper bound of 0.97 does not exclude a near-null effect.
#   * Contact follow-up crossed 85% for the first time (86.7% national at 9 Aug
#     per SitRep 13; 85.3% at 15 Aug per INSP N-093, Ituri 89.8%).
#   * A new 100-bed ETC opened at Rwankole near Bunia on 4 Aug, the largest of
#     the outbreak; national bed capacity posterior 1,059-1,322 with modelled
#     bed shortfall 0.0 at every quantile.
#   * NO PHARMACEUTICAL CONTROL EXISTS OR WILL INSIDE THE WINDOW - verified, not
#     assumed; see the block at the foot of this file.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        # Week-on-week factors 1.10, 1.07, 1.05, 1.03 - continued growth with a
        # decaying rate, from a week-33 base of 663.
        # CROSS-CHECK, and it is a strong one: this path sums to a four-week
        # increment of 3,172 against epiforecasts' independently derived median
        # cumulative increment of 3,175 over the same window (its +28d forecast
        # from the 15 Aug cut). Two methods - a de-contaminated weekly ratio
        # extrapolation and a fitted mechanistic model - agree to 0.1%.
        # The +1 median of 729 sits inside epiforecasts' 30% CrI of 601-862 for
        # the same week, on the low side of its median of 764, which is the
        # intended effect of the deceleration.
        "cases":  {1: 729, 2: 780, 3: 819, 4: 844},
        # deaths = 0.52/0.52/0.51/0.51 x same-week cases. Observed genuine
        # same-week ratios: wk29 0.539, wk30 0.522, wk31 0.476, wk32 0.499,
        # wk33 0.563 - noisy around ~0.52 with no clear trend. Allowed to ease
        # only marginally, on rising bed capacity and the Rwankole ETC, offset by
        # expansion into Haut-Uele (which still has NO standard-compliant ETC
        # across its six affected health zones), Tshopo and now Bas-Uele.
        # Implied cumulative CFR drifts 47.3% -> 47.9 -> 48.4 -> 48.7 -> 48.9%,
        # bracketing epiforecasts' delay-corrected confirmed CFR of 48.2% (90%
        # CrI 41.5-55.9%) and sitting inside its structural CFR of 47.7% (90% CrI
        # 36.9-58.4%). epiforecasts' delay-corrected CFR has itself risen
        # monotonically across builds: 46.1% -> 47.7% -> 48.2%.
        # Independent support for a high CFR prior: Fenton et al. (bioRxiv,
        # 12 Aug, Geisbert lab), 21 cynomolgus macaques, BDBV lethality 67% with
        # a more protracted course than EBOV/SUDV.
        "deaths": {1: 379, 2: 406, 3: 418, 4: 430},
    },
    "Uganda": {
        # Median zero. The chain is closed, not merely contained: last case
        # 21 Jun (58 days at the anchor); last patient discharged 16 Jul; 831
        # contacts listed with 821 completing 21-day follow-up and ZERO under
        # monitoring; zero patients in isolation; 604 alerts with 594 verified;
        # 2,482 people tested; no community transmission ever documented. The
        # only live hazard is RE-IMPORTATION, so the upper tails below are driven
        # entirely by that and never collapse to zero.
        "cases":  {1: 0, 2: 0, 3: 0, 4: 0},
        "deaths": {1: 0, 2: 0, 3: 0, 4: 0},
    },
}

# Multiplicative quantile factors on the weekly-new median. +1 is pinned against
# epiforecasts' one-week-ahead PI for new confirmed cases (cut-off 15 Aug):
# 304-1,474 at 90%, 482-1,053 at 60%, 601-862 at 30%. Against a 729 median,
# 729 x (0.42, 2.05) = 306-1,494, which contains their 90% band; and the 50% band
# 561-955 contains their 30% CrI 601-862 as it must, while sitting inside their
# 60% CrI 482-1,053 as it should.
# WIDER at +1 than last week (0.48-1.95 -> 0.42-2.05). Last week's narrowing was
# justified by "three consecutive flat weeks"; that premise is gone. Rt has moved
# non-monotonically across the last three builds (1.03-1.17, then 0.94-1.09, then
# 1.08-1.23 at 30%), so the near-term level is genuinely less pinned than the
# previous run assumed, not more.
WEEKLY_FACTORS = {
    1: {"lo90": 0.42, "lo50": 0.77, "hi50": 1.31, "hi90": 2.05},
    2: {"lo90": 0.34, "lo50": 0.71, "hi50": 1.42, "hi90": 2.50},
    3: {"lo90": 0.28, "lo50": 0.66, "hi50": 1.53, "hi90": 3.00},
    4: {"lo90": 0.23, "lo50": 0.61, "hi50": 1.66, "hi90": 3.55},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last
# weekly spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 3,172 -> cumulative 90% band 6,027-14,243,
# against epiforecasts' own 90% CrI for cumulative confirmed cases by 12 Sep of
# ~6,307-17,606. This run is very slightly tighter at the bottom and materially
# tighter at the top; the top is deliberately clipped because their upper tail
# comes from 200 thinned draws and the extreme quantile is Monte-Carlo noisy.
# The old CDC MMWR benchmark ("<10,000 cases by 22 Aug at 94% likelihood if 70%
# of infections are isolated") is NOT used this week: no updated MMWR exists
# (checked - Vol 75 Nos. 30 and 31 carry no BVD item), and the original's 22 Aug
# horizon is now inside the +1 window, where the median is 5,773 and even hi90 is
# 6,538 - so this run implies that benchmark will be comfortably met on its own
# date while being far exceeded a month later.
INCREMENT_FACTORS = {
    1: {"lo90": 0.42, "lo50": 0.77, "hi50": 1.31, "hi90": 2.05},
    2: {"lo90": 0.38, "lo50": 0.74, "hi50": 1.35, "hi90": 2.25},
    3: {"lo90": 0.34, "lo50": 0.71, "hi50": 1.42, "hi90": 2.55},
    4: {"lo90": 0.31, "lo50": 0.68, "hi50": 1.50, "hi90": 2.90},
}

# Uganda is a discrete near-zero process; explicit count quantiles.
# The importation process delivered 15 introductions over ~5 weeks (mid-May to
# 21 Jun) and then ZERO for eight weeks. Weekly P(>=1 importation) is set at
# ~0.06-0.09, giving ~0.25-0.30 cumulative over four weeks - nudged UP from last
# week despite a MORE thoroughly closed Ugandan chain, because the source-side
# hazard has risen on three counts:
#   * The source outbreak is 16% larger than a week ago (5,044 vs 4,337) and
#     growing at ~10%/week.
#   * ARU has REACTIVATED. The Ituri health zone at the DRC-Uganda-South Sudan
#     tripoint went from 5 to 7 cumulative confirmed cases in the 11 Aug data
#     build, having been quiet since 22 Jul. It is simultaneously saturated for
#     suspect-bed capacity and recording burial refusals, and it hosted a
#     DRC-Uganda cross-border coordination meeting in the 3-9 Aug week.
#   * Uganda's own health minister told Parliament on 12 Aug, verbatim: "We are
#     seeing that the infection rates are quickly approaching the borders of
#     Uganda", and kept border markets and mass gatherings closed for that reason.
# Offsetting: the passenger border remains CLOSED with cargo permitted under
# screening; Uganda has 36 high-risk districts and 38 points of entry under
# enhanced surveillance; and it is now exporting capacity INTO DRC (a mobile lab
# at Kasenyi in Tchomia since 23 Jul, staffed jointly, cutting turnaround from
# ~5 hours to ~1 hour). But all three characterised importations evaded
# point-of-entry screening, and WHO AFRO has recorded ZERO confirmed cases ever
# detected by PoE/PoC screening - DRC screened 298,850 travellers at a 97.5%
# screening rate on 15 Aug and referred 4 validated live alerts, of which ZERO
# tested positive. PoE interception efficacy is therefore set near zero.
# Since the four-week cumulative importation probability is < 0.75, the 75th
# percentile of every cell is 0; since each weekly hazard > 0.05, the 95th
# percentile is >= 1.
DISCRETE_COUNTS = {
    "Uganda": {
        "cases": {
            "new":       {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 2), 4: (0, 0, 0, 0, 2)},
            "increment": {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 2),
                          3: (0, 0, 0, 0, 3), 4: (0, 0, 0, 0, 4)},
        },
        "deaths": {
            "new":       {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 1)},
            "increment": {1: (0, 0, 0, 0, 1), 2: (0, 0, 0, 0, 1),
                          3: (0, 0, 0, 0, 1), 4: (0, 0, 0, 0, 2)},
        },
    },
}

# ------------------------------------------------------------- turning points
# Regimes classified by the NET change at the end of +k versus now (endpoint, not
# the extreme touched; up-then-down => plateau).
# *** THE REFERENCE REGIME HAS CHANGED, SO THE LABELS MEAN SOMETHING DIFFERENT
#     FROM LAST WEEK AND THE NUMBERS ARE NOT COMPARABLE CELL-BY-CELL. ***
# CURRENT DRC REGIME: sustained growth at roughly +10-15%/week - genuine weekly
# increments 540 -> 579 -> 663, Rt 1.08-1.23 at 30% CrI with the 60% interval
# also entirely above 1, doubling time finite at 60% for the first time.
# So `continued_trend` now means THAT GROWTH REGIME persisting (the central path
# above, decelerating gently but still rising); `reacceleration` means a net
# upward endpoint BEYOND that - growth accelerating rather than decaying;
# `plateau` means the weekly increment goes net-flat; `peak_decline` means a
# decisive peak followed by sustained decline.
#
# peak_decline is CUT HARD at short horizons (last week 0.07->0.24 across +1..+4;
# now 0.03->0.15). A decisive, sustained downturn within one or two weeks of a
# record week, in an outbreak WHO calls "uncontrolled" and that has just added a
# sixth province, is close to unattainable. It still rises with horizon because
# the response is genuinely scaling: contact follow-up above 85% for the first
# time, 19 laboratories against 2 at declaration, a new 100-bed ETC, and a fitted
# response effect that already multiplies Rt by 0.65-0.79 at 30% CrI.
# plateau is the LARGEST alternative at every horizon beyond +1, and rises
# steadily. This is where the response scale-up shows up: the most likely way the
# current regime ends inside four weeks is that growth stops, not that it
# reverses. It is also where the ascertainment component of the recent rise lands
# - a one-off detection step-up raises the level and then stops contributing.
# reacceleration stays material and roughly flat. Drivers: Rt jumped only in the
# last four days of data and could keep climbing; expansion into Haut-Uele (no
# standard ETC in any of six affected zones), Tshopo and Bas-Uele; contact
# tracing listing only ~8 contacts per case against a 40-60 target; and the
# standing risk that another retrospective harmonisation batch inflates reported
# counts as the 22 July reconciliation did in week 30.
# Death-side change is held <= case-side at the same horizon: deaths lag cases by
# about a week (median onset-to-death 8 days, with almost half of deaths inside
# the first week of illness), so a case-side turn is not yet visible in deaths.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.16, 0.14, 0.03), 2: (0.15, 0.18, 0.06),
                   3: (0.14, 0.21, 0.10), 4: (0.13, 0.23, 0.15)},
        "deaths": {1: (0.13, 0.11, 0.02), 2: (0.13, 0.15, 0.04),
                   3: (0.12, 0.18, 0.08), 4: (0.12, 0.20, 0.12)},
    },
    "Uganda": {
        # From a CLOSED chain at zero incidence, the live risk is reacceleration
        # via re-importation, and it sits below the cumulative probability of any
        # importation because a single imported case that is detected and
        # isolated leaves incidence back at zero by the horizon endpoint.
        # Nudged up from last week in step with the DISCRETE_COUNTS hazard, for
        # the same three reasons (bigger source, Aru reactivating, the minister's
        # own "approaching the borders" assessment). The residual undetected-chain
        # component remains fully expired: 58 days clear at the anchor, all
        # contacts through follow-up, zero under monitoring, formal MoH
        # declaration, and WHO's own clock down to its last 11 days.
        # peak_decline from a zero base is near-vacuous and is held at a small
        # interior value.
        "cases":  {1: (0.06, 0.03, 0.01), 2: (0.07, 0.03, 0.01),
                   3: (0.09, 0.03, 0.01), 4: (0.10, 0.04, 0.01)},
        "deaths": {1: (0.03, 0.02, 0.01), 2: (0.04, 0.02, 0.01),
                   3: (0.05, 0.02, 0.01), 4: (0.06, 0.03, 0.01)},
    },
}

# ------------------------------------------------------------------ spillover
# Cumulative P(>=1 confirmed imported case) and P(>=1 onward generation) by +k.
# STATUS: still ZERO importations into any of the nine, now at ~14 weeks.
# Re-verified this week across eight independent streams: WHO DON615 (14 Aug),
# WHO AFRO SitRep 13 (data 9 Aug; country table lists only DRC, Uganda, France),
# Africa CDC SitRep 88 (13 Aug, read in full - "DRC Accounts for 99.6% of Cases"),
# ECDC's outbreak page (updated 17 Aug, data to 15 Aug), ECDC CDTR week 33,
# US CDC (12 Aug), IOM Multi-Country SitRep 13 (posted 14 Aug, covering Angola,
# CAR, Congo, Ethiopia, Kenya, Rwanda, South Sudan, Tanzania, Zambia), and WHO
# RRA v3. The 16-18 Aug window rests on ECDC alone. ProMED-mail could not be
# reached at all this week and is recorded as a genuine coverage gap.
# Extra-African exports remain THREE plus one transit and are unchanged: France 1
# (confirmed 24 Jun, discharged 4 Jul, zero secondary cases, all five flight
# contacts through follow-up, 36 days elapsed at the 9 Aug cut, now written up in
# Eurosurveillance 31(31)), Germany 2 medevacs, and a UAE TRANSIT event with no
# secondary cases. No new export since 3 Aug.
#
# *** THE BIGGEST SINGLE CORRECTION OF THIS RUN: CHAMLA ET AL.'S WINDOW HAS
#     EXPIRED, AND THREE OF ITS FOUR PREDICTIONS FAILED. ***
# Last week's methods said the 12-week window was UNVERIFIED, with three
# candidate end-dates (10 Aug, 31 Aug, late Sep), and declined to score it. The
# window is now pinned from the paper's own abstract via Europe PMC (Lancet and
# ScienceDirect both 403): "an estimated index case on April 1, 2026", calibrated
# by "anchoring on 598 cumulative confirmed cases on June 8, 2026 (day 68)", with
# projections "by week 12 (June 24, 2026)". Day 0 = 1 Apr; 1 Apr + 68 d = 8 Jun
# confirms the arithmetic; week 12 = 24 Jun.
# SO THE 12-WEEK WINDOW WAS 1 APRIL - 24 JUNE 2026 AND CLOSED EIGHT WEEKS AGO.
# Scored: Uganda 94.2% REALISED. South Sudan 69.3% DID NOT. Rwanda 8.6% did not.
# Burundi 2.0% did not. A model that put South Sudan at better than two-in-three
# inside a window that has now closed with nothing is direct, dated evidence that
# its cross-border hazard was too high, and it is the main reason the levels
# below stay far under the modelled ones despite a much larger source outbreak.
# (Citation: Chamla D et al., Lancet Infect Dis, 25 Jun 2026,
# doi:10.1016/S1473-3099(26)00320-8, "a recalibrated stochastic modelling study",
# R0 central 1.71. No v2 or corrigendum exists.)
# Fanelli et al. (medRxiv, 21 Jul datestamp, posted 27 Jul; Africa CDC/INRB/
# Sorbonne-INSERM) is confirmed via the medRxiv version API to be still at v1 -
# no v2. It ranks South Sudan first, then Rwanda and Kenya; classifies every
# DRC/Uganda land neighbour high-risk EXCEPT the Republic of the Congo; finds
# neighbours carry 85% of continental importation risk; and reports readiness
# statistically UNCORRELATED with importation risk. It publishes quartiles and
# rankings only, so it informs the ORDERING here, not the levels.
# NO NEW cross-border importation model was published 8-18 Aug. A full Europe PMC
# sweep (78 BDBV items since 1 Jul) returns only within-DRC modelling in the
# window.
#
# GEOGRAPHY, re-read against the latest zone-level data:
#  * ARU HAS REACTIVATED, and it is the one genuinely new spillover-relevant
#    fact. The Ituri zone at the DRC-Uganda-South Sudan tripoint went 5 -> 7
#    cumulative confirmed in the 11 Aug build after being quiet since 22 Jul. It
#    is saturated for suspect beds and recording burial refusals. Uganda is in
#    the affected set, so this raises nothing on the Uganda side of the table; it
#    raises SOUTH SUDAN.
#  * South Sudan itself has acted on this. IOM records two NEW points of entry
#    activated at Nabanga and Rasul in the 3-9 Aug week, verbatim "in response to
#    alerts of cases closer to the South Sudan border". That is an operational
#    signal from the receiving side, independent of DRC's own reporting.
#  * BUT the Haut-Uele border strip is STILL AT ZERO. Aba, Faradje, Dungu, Watsa
#    and Niangara - the five zones that actually abut South Sudan - have no
#    confirmed case at all. Haut-Uele's six affected zones remain southern and
#    central, and Gombari (Watsa territory) was an importation from PK-51
#    Nia-Nia in Ituri, i.e. the vector points inward.
#  * A SIXTH PROVINCE, BAS-UELE, IS NOW AFFECTED, AND IT IS CAR-FACING. Buta
#    health zone, 1 case, added 12 Aug, imported from Isiro in Haut-Uele. Buta
#    town is ~200 km from the CAR border, so this is not proximity - but it is
#    the first time the CAR direction has moved from model-inferred to observed,
#    and IOM now flags it explicitly: "the rising number of cases in Haut-Uele
#    requires enhanced disease surveillance and cross-border coordination to
#    prevent disease transmission into neighbouring South Sudan and the Central
#    African Republic." CAR has responded - it hosted a cross-border consultation
#    in Bangui on 14 Aug and has deployed a mobile laboratory to Obo.
#  * The RWANDA-facing zones remain extinguished. Goma has one case, last 2 Jul;
#    South Kivu remains 1 of 34 zones (Miti-Murhesa) with its last confirmed case
#    on 10 June - INSP N-093 records "66 jours sans nouveau cas confirme".
#  * The Tshopo vector is the Kisangani river/road axis, i.e. westward and back
#    toward Ituri, not onward to a frontier.
#
# TWO OPPOSING ANCHORS, unchanged in kind but shifted in weight:
#  * Realised precedent RAISES risk. BDBV reached Uganda before the DRC outbreak
#    was even confirmed and produced 15 travel-associated importations plus 5
#    locally acquired cases. But every event was a destination-specific
#    medical-referral journey to Kampala's private hospitals, or a freight
#    crossing - not diffusive border spread. Juba, Kigali, Bujumbura, Bangui,
#    Lusaka and Luanda offer no analogous pull; Nairobi partly does.
#  * Structural base rate LOWERS risk, and it is unbroken. Across 17 DRC Ebola
#    outbreaks in 50 years, DRC has exported a confirmed case to a land neighbour
#    in exactly two - 2019 and 2026 - and both times only to Uganda. Kivu 2018-20
#    ran 3,470 cases over 22 months bordering Uganda, Rwanda, South Sudan and
#    Burundi, INCLUDING a confirmed case in Goma itself, with ZERO importations
#    into Rwanda, South Sudan, Burundi or Tanzania. 2026 has now reproduced that
#    pattern exactly, but faster and at greater scale.
#
# CONTROL CAPACITY, updated and improving almost everywhere:
#   Regional: 31 Member States have completed readiness assessments (66%
#   coverage); average readiness among Priority 1 and 2 countries 58%; six
#   high-priority countries have now completed REPEAT assessments (Angola, South
#   Sudan, Tanzania, Kenya, Rwanda, Zambia); regional deployments continue into
#   Burundi, CAR, DRC and South Sudan. IOM records 16,557,079 cumulative health
#   screenings at 225 points of entry across affected and at-risk countries.
#   Kenya: 66% -> "nearly 90%" (12 Aug), 12 high-risk counties, 29 counties with
#     designated isolation facilities; earlier alert rounds all negative.
#   South Sudan: 29% -> 45% -> 65%; 13 suspected cases all negative; surveillance
#     in 15 border counties; two new PoEs; border deliberately kept OPEN; two
#     ECDC/GOARN fellows embedded in WHO Juba since 14 Jul.
#   Tanzania: Songwe region 76% -> 86% (lower confidence - the WHO AFRO page for
#     this 404s and the figure comes from a search snippet).
#   Rwanda, Burundi: IOM Priority 1b; 575 health workers trained in Rwanda;
#     simulation exercise at Gatumba PoE in Burundi; 45,503 screenings in a week.
#   WEAKEST CONDITIONAL CONTAINMENT remains CAR and Burundi - both flagged by
#   Fanelli as readiness-deficit outliers, and neither publishes national alert or
#   sample counts. The Republic of the Congo is no longer quite as silent as last
#   week recorded: it PARTICIPATED in the 14 Aug Bangui consultation and in the
#   WHO Director-General's high-level cross-border meeting of 17 Aug.
# WHO's operative Rapid Risk Assessment is STILL v3 (6 Jun) - the v4 URL 404s -
# rating DRC very high, Uganda high, neighbouring countries HIGH as a single
# bloc, global low. An updated RRA is in preparation for the second IHR Emergency
# Committee meeting, which is scheduled for TODAY, 18 Aug 2026, and had not
# reported at run time. The PHEIC declared 17 May remains in force. The DG's
# 17 Aug remarks, verbatim: "Borders slow a response; they do not stop a virus";
# "the risk remains for all neighbouring countries".
#
# NET MOVEMENT THIS WEEK: UP, modestly, reversing last week's downward shading.
# The dominant term is source pressure - the outbreak is 16% bigger than a week
# ago, growing ~10%/week, in an "expansion phase" WHO calls uncontrolled, with a
# sixth province and a reactivated tripoint zone. Against that, fourteen weeks of
# realised zero and a now-EXPIRED-AND-FAILED model window are strong evidence
# that the per-case cross-border hazard is genuinely small, and readiness has
# risen across every neighbour that publishes a score.
# SHAPE OF THE REVISION: the head rises (South Sudan .10 -> .13 at +4 on Aru plus
# the two new PoEs) and CAR rises proportionally more (.02 -> .04 at +4, the
# largest relative move in the table, on Bas-Uele plus the Bangui consultation
# plus IOM's explicit flag), while the far tail moves barely at all. The Republic
# of the Congo is nudged only at +4, on its new participation in cross-border
# coordination and the westward Tshopo/Bas-Uele drift, against Fanelli's
# "geographically distant" classification.
# ANY_NEIGHBOUR/imported rises from ~0.28 to ~0.34 over four weeks. Rare events,
# kept interior; non-decreasing; local <= imported with a generation-time lag, so
# local sits well below imported at +1.
# MECHANICAL FLOOR, disclosed again because it still binds: probabilities are
# reported to 2 dp and must stay interior, so 0.01 is the smallest expressible
# value. With six of nine neighbours at that floor for local_transmission at +1,
# ANY_NEIGHBOUR/local cannot fall below 1-(0.99)^9 = 0.086 however low the
# underlying risk is. The imported-vs-local gap is therefore expressed where it
# can be - South Sudan runs 0.04 vs 0.01 at +1 and 0.13 vs 0.07 at +4 - and is
# compressed to equality at the floor for the low-risk tail. Read
# ANY_NEIGHBOUR/local at +1 as "at most ~0.09", not as a point estimate.
SPREAD = {
    #                            imported_case                  local_transmission
    "South Sudan":              ({1: .04, 2: .07, 3: .10, 4: .13},
                                 {1: .01, 2: .03, 3: .05, 4: .07}),
    "Rwanda":                   ({1: .02, 2: .03, 3: .05, 4: .06},
                                 {1: .01, 2: .01, 3: .02, 4: .03}),
    "Kenya":                    ({1: .02, 2: .03, 3: .04, 4: .05},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Central African Republic": ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Burundi":                  ({1: .01, 2: .02, 3: .03, 4: .03},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Tanzania":                 ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .01, 4: .02}),
    "Zambia":                   ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Angola":                   ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Republic of the Congo":    ({1: .01, 2: .01, 3: .01, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
}

# -------------------------------------------------------------- underreporting
# ONE reporting-rate distribution per country x metric; underreporting_rate and
# underreporting_factor are exact transforms carried through the SAME quantiles.
# Both transforms are monotone DECREASING, so the quantiles flip - the 5th
# percentile of the reporting rate becomes the 95th of the factor.
#
# DRC CASES HELD AT 0.360, and the stability is the result of two genuinely new
# and OPPOSING pieces of evidence rather than an absence of news.
#
# PUSHING THE RATE DOWN - a new, quantified and severe finding:
#   * Africa CDC (10 Aug) reports that DRC's contact tracing lists only ~8
#     contacts per case against a 40-60 target, and states the effective
#     contact-tracing rate is "in the range of 12-18% of the expected". The
#     headline 85-87% follow-up COVERAGE is therefore measured against a
#     denominator roughly 3-5x too small. This does not directly measure case
#     ascertainment, but it removes most of the reassurance the improving
#     follow-up series appeared to give.
#   * WHO AFRO SitRep 13, verbatim: "transmission is occurring faster than cases
#     are being detected and isolated"; "Persistent community deaths, geographic
#     expansion and gaps in contact follow-up indicate continued undetected
#     community transmission."
#   * *** RETRACTION of last week's one clearly-improving indicator. *** The
#     community-death series 65.4% -> 62.8% -> 55.4% cannot be extended, and its
#     apparent improvement should not be relied on. SitRep 13's 66.7% is
#     "34 of 51 reported deaths ... occurring outside treatment centres on
#     9 August 2026" - a SINGLE-DAY figure - whereas SitRep 12's 55.4% was
#     CUMULATIVE. WHO changed the metric without flagging it. On the daily basis
#     the share is running 62-67% (INSP N-093 gives 33 of 53 = 62.3% on 15 Aug),
#     i.e. flat and high. Last week's revision stopped at 0.36 partly BECAUSE of
#     the apparent improvement; that support is now withdrawn.
#   * Test positivity is still flat and high, and WHO has stopped publishing it
#     entirely. Ituri 30.9% (89/288) on 15 Aug per INSP N-093, against 25.2% on
#     1 Aug and 26.1% on 7 Aug - if anything rising, and ~3x the 10% adequacy
#     threshold. SitRep 13 replaced all positivity numbers with "Laboratory
#     testing remained high, with sustained positivity indicating continued
#     active transmission." Note this also means the boilerplate "37.9% to 63.3%"
#     string retracted last week is now GONE rather than corrected - it was
#     deleted along with the annex that carried it, not fixed.
#   * Only 80.5% of validated suspects were investigated on 15 Aug (306 of 380),
#     down from 100% on 9 Aug; Tshopo remains entirely non-reporting.
#
# PUSHING THE RATE UP - real and measurable:
#   * epiforecasts (data 15 Aug) now puts cumulative infections at 7,983-16,383
#     (90% CrI, median ~11,180) against 4,945 confirmed - a ratio of 1.6-3.3x,
#     implying ascertainment 0.302-0.619 at 90% with a median of 0.442. That is
#     essentially unchanged in ratio terms from last week's 1.6-3.2x, i.e. the
#     model says ascertainment has kept pace with a 25% larger case count.
#   * Its NEW onset-triangle ascertainment posterior is 0.251-0.510 at 90% and
#     0.337-0.403 at 30% - a median close to 0.37, which is now the single most
#     directly comparable published quantity and it lands almost exactly on the
#     median adopted here.
#   * Testing capacity has genuinely stepped up: 2 laboratories at declaration ->
#     19 operational units; RadiOne platforms returning results in under an hour;
#     new labs at Rwampara, Fataki, Bambu-Mine, Boga, Mambasa and a platform at
#     Isiro; WHO's first Emergency Use Listing for a BDBV-specific molecular
#     diagnostic; >23,800 PCR tests delivered cumulatively.
#   * WHO DON615 attributes part of the case rise to exactly this, verbatim:
#     "The increase is in part due to strengthened surveillance activities,
#     enhanced laboratory testing, and diagnostic capacity."
#
# UNCHANGED ANCHORS: WHO's working estimate of "3-4 times larger than we are
# currently observing" (0.25-0.33), reported by Forbes on 4 Aug from WHO
# correspondence, with no WHO restatement or revision in the 5-18 Aug window;
# Drake's linked-case bracket of 8,300-19,100 infections at 3,822 confirmed
# (ascertainment 0.20-0.46); and Ihekweazu's "80% of new cases are outside our
# contact lists". CAUTION CARRIED: that 80% figure and WHO's "55-60% with no
# identifiable source" are DIFFERENT quantities (unlisted at onset vs no source
# after investigation) and must not be conflated.
# MEDIAN ADOPTED: 0.360 for DRC cases, unchanged. The 90% band 0.225-0.560 is
# widened slightly at both ends and now spans WHO's 0.25-0.33, the linked-case
# 0.20-0.46, epiforecasts' onset-triangle 0.251-0.510 and most of its
# infection-ratio 0.302-0.619 - deliberately, because these remain genuinely
# irreconcilable and that belongs in the interval, not the median.
#   rr_cases  0.360 -> true cases  5,044/0.360 = 14,011 (2.78x reported)
#   rr_deaths 0.440 -> true deaths 2,387/0.440 =  5,425
#   implied true CFR 38.7% - inside the historical BDBV band of 25-40% AND inside
#   epiforecasts' structural 90% CrI of 36.9-58.4% simultaneously. That remains a
#   genuinely independent check on two separately derived rates. Deaths are
#   nudged 0.430 -> 0.440 precisely to hold this: the observed CFR rose from
#   46.2% to 47.3% this week, and leaving both rates untouched would have pushed
#   the implied true CFR to 39.6%, at the very top of the historical band.
# DEATHS (0.440). Deaths remain reported MORE completely than cases -
#   epiforecasts' death_ascertainment posterior is 0.788-0.949 (90%) and the
#   community-death/post-mortem-swab channel is DRC's dominant detection
#   mechanism, visibly working (INSP records 33 of 53 deaths on 15 Aug as
#   community deaths confirmed by swab) - so rr_deaths > rr_cases is preserved.
#   But death_confirmation is only 0.315-0.624 and most deaths never pass through
#   a designated facility, so the level stays well below Uganda's.
# STRUCTURAL CONTEXT, unchanged: the cryptic phase was never ascertained. tMRCA
#   15 Mar (Skygrid) / 8 Mar (ExpGrowth) on 139 genomes (Mbala-Kingebeni et al.,
#   virological.org, Jul 2026), with Erik Volz's independent ML replication on
#   the same thread giving 18 Mar (bootstrap 95% CI 2 Feb - 17 Apr). A new
#   preprint (Verheyden & Mudogo, medRxiv, 12 Aug) back-calculates transmission
#   onset to 19 April 2026 (95% HDI 9-27 April), "16 days before the WHO alert
#   and 25 days before laboratory confirmation", with early doubling of 5.50 days
#   (4.24-7.83) - three times faster than previous BDBV outbreaks. WHO now
#   reports >400 genomes shared, ~3x the 139 used in July, so an updated
#   phylodynamic run is feasible but none has been posted.
#   Historical BDBV precedent: the 2007-08 Uganda outbreak's 56 lab-confirmed
#   cases were only ~38% of its 149 eventual total - squarely inside the
#   0.20-0.46 linked-case bracket.
# NO SEROSURVEY EXISTS and none is coming - re-verified negative this week across
#   Europe PMC, medRxiv, bioRxiv, Research Square, Preprints.org, WHO AFRO
#   SitRep 13 (which contains no occurrence of "sero" at all) and the TAG-CVP
#   report. The nearest item in the pipeline is a VACCINE EFFECTIVENESS
#   evaluation (protocol in final review), which is a different thing entirely.
#   Ascertainment will remain model-identified only through 13 Sep. A Zaire-
#   ebolavirus seroprevalence prior was again deliberately NOT substituted.
# UGANDA 0.885 / 0.923, nudged up again from 0.880/0.920 on eight clear weeks and
#  the completed retrospective review: 604 alerts with 594 verified, 2,482 people
#  tested, 831 contacts listed with 821 completing 21-day follow-up and zero under
#  monitoring, testing decentralised to six regional labs, nationwide non-trauma-
#  death surveillance, 38 border entry points and 36 high-risk districts, and
#  Uganda exporting labs and staff INTO eastern DRC. Still discounted from 1.0 for
#  possible unrecognised mild importations across informal crossings and because
#  n=20 gives no power to detect a missed chain.
#  TENSION RECORDED HONESTLY: epiforecasts' p_uganda posterior is 0.442-0.935
#  (90%) with a median of 0.729, and its p_drc is 0.658 - i.e. its model implies
#  Uganda's reporting is only ~11% better than DRC's, against a ~2.5x gap here.
#  The two are not the same quantity (p_drc is one component of a multi-stage
#  ascertainment chain, not overall ascertainment, which the same model puts at
#  ~0.44), but the direction of the disagreement is noted rather than buried.
#  The DRC-vs-Uganda CFR gap - 47.3% vs 10.0%, same virus, same weeks - remains
#  the cleanest single demonstration that DRC's series is skewed toward severe and
#  fatal presentations. That gap has widened again this week.
# The spec's "Uganda <= DRC" is read as a constraint on UNDERREPORTING: Uganda's
#  underreporting_rate <= DRC's, hence its reporting_rate >=. The reverse reading
#  would assert that Kampala detects BDBV less completely than conflict-affected
#  Ituri, which every indicator contradicts.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.225, 0.300, 0.360, 0.435, 0.560),
        "deaths": (0.280, 0.375, 0.440, 0.520, 0.650),
    },
    "Uganda": {
        "cases":  (0.700, 0.825, 0.885, 0.932, 0.971),
        "deaths": (0.740, 0.880, 0.923, 0.960, 0.987),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual notified total already reported after k
# further weeks.
#
# *** STRUCTURAL BREAK: WHO HAS DELETED THE SERIES THIS DELIVERABLE WAS MEASURED
#     FROM. *** WHO AFRO SitRep 13 replaced Figure 1 - previously "confirmed cases
#     by epidemiological week of notification", with the standing note that "the
#     shaded grey area for the most recent epidemiological week represents
#     incomplete data due to reporting delays" - with a DAILY log-linear growth
#     chart "by date of report". The string "epidemiological week" does not occur
#     anywhere in SitRep 13. SitRep 13 also dropped the Risk Assessment section,
#     the deaths-by-place-of-occurrence figure, the CFR-by-age/sex figure, the
#     contact-follow-up trend figure, the geographic table and the entire pillar
#     annex (11 pages against SitRep 12's 16).
# CONSEQUENCE: the backfill matrix cannot be extended past week 31, weeks 32 and
# 33 have NO notification-week snapshot at all, and unless WHO restores the chart
# this deliverable loses its only direct observational basis. It is re-measured
# below rather than merely carried forward, but it is now the least
# observationally grounded of the five deliverables and is flagged as such.
#
# RE-MEASURED THIS RUN by independent pixel analysis of the embedded chart PNGs
# across SitReps 07-12, calibrated per chart off y-axis tick centres, expressed
# as a percentage of each week's SitRep-12 value:
#   week   own cut-off   +1      +2      +3      +4      +5
#    26       61.9%     91.9%   92.9%   93.6%   96.3%   100%
#    27       62.7%     86.9%   91.8%   94.3%   100%      -
#    28       48.8%     87.1%   91.5%   100%      -       -
#    29       83.4%     93.3%   100%      -       -       -
#    30       66.0%     100%      -       -       -       -
#    31       100%        -       -       -       -       -
# Method validation: the SitRep-12 bar total re-measures to 3,486, identical to
# last run's independent measurement; and the pixel read of SitRep 13's daily
# chart aggregates to 580 for epi week 32 against WHO's stated 579. Two external
# anchors within 0.2%. Precision is better than previously assumed - roughly
# +-1-2 cases per bar and +-0.5pp on cross-vintage ratios. SitRep 06 is EXCLUDED:
# its Figure 1 is a different series on an incompatible axis.
# ONE CELL DISAGREES with last run's measurement beyond noise: week 28 at its own
# cut-off reads 48.8% here against 53.4% last week. Two independent bar-top
# algorithms agree to 0.1 on the new reading. Recorded, not reconciled.
#
# THREE FINDINGS THAT RESHAPE THE PROFILE:
#  (1) FIRST-SNAPSHOT COMPLETENESS IS LOWER THAN LAST WEEK ASSUMED. The measured
#      own-cut-off set is {61.9, 62.7, 48.8, 83.4, 66.0}, median 62.7, mean 64.6.
#      Because the SitRep-12 denominator is itself not final (see (2)), the
#      fraction of the EVENTUAL total is lower again, ~0.60. trunc[0] drops from
#      0.650 to 0.600 for cases.
#  (2) BACKFILL IS NOT SMOOTH DECAY - IT IS STEEP CORRECTION, THEN FREEZE, THEN A
#      WHOLE-SERIES JUMP. Mature weeks were literally unchanged across SitReps
#      09, 10 and 11 (week 22: 150.8, 150.7, 151.0; week 23: 225.3, 225.2, 225.5)
#      - a forecaster watching those three vintages would have concluded weeks
#      >=4 old were final. Then SitRep 12 revised EVERY bar upward at once, by a
#      mean of +3.8% for weeks 21-26 and +16.2% for week 20. Of the 540 new
#      confirmed cases reported in that week, only 257 (48%) landed in the new
#      week; 162 (30%) went to week 30 and 149 (28%) were scattered back across
#      weeks 18-29. The profile below therefore keeps accruing out to +4 and
#      never saturates.
#  (3) BACKFILL CAN BE NEGATIVE. SitReps 07->09 revised early weeks DOWN (week 20
#      74.4 -> 72.4 -> 68.9, i.e. -7.4%). Part is a definition change - SitReps 07
#      and 08 label the y-axis "Number of new cases" against "Confirmed cases"
#      from 09 - but the direction is real. Monotone accretion is not safe to
#      assume, which is a further reason the intervals below are wide.
#  (4) The permanent attribution gap is confirmed and is not stable. At SitRep 12,
#      the bars sum to 3,486 against 3,802 cumulative confirmed - 316 cases (8.3%)
#      carry no notification week. But through SitRep 10 the bars EXCEEDED the
#      cumulative by 2-6%; the sign flipped at SitRep 11, exactly when the
#      cumulative jumped +839 on the 22 July reconciliation while the bars rose
#      only +394, leaving ~445 reconciled cases with no notification week ever
#      assigned.
#
# FRAMING NOTE, unchanged and important. This deliverable is on a NOTIFICATION/
# OCCURRENCE basis - of the cases that will eventually be attributed to week 33,
# what fraction is attributed now. It is NOT on the INSP daily confirmation-date
# basis used for the anchor, where a late-confirmed case lands in the week it is
# confirmed and the weekly increment never backfills at all. The two are
# genuinely different quantities: INSP's week-31 increment is 540 while WHO's
# week-31 bar is 257 at its own cut-off. The anchor's 663 is therefore NOT the
# denominator here, and the build emits pure fractions, so no figure mixes bases.
# Deaths remain a STRUCTURAL PRIOR, flagged as such: WHO has never published a
# deaths-by-notification-week curve (re-verified by search across all twelve
# sitreps), so it cannot be measured the same way. Confirmed-death reporting
# inherits the case delay PLUS a post-mortem confirmation step (epiforecasts'
# death_confirmation posterior 0.315-0.624), so deaths are truncated more than
# cases at every horizon except the last - see the note on trunc[4] below.
# DELAY EVIDENCE, updated: epiforecasts' posterior for the share of an onset
# date's eventual reports arriving within 7 days is 0.427-0.583 at 90% and
# 0.485-0.521 at 30% - i.e. ~50%, slightly SLOWER than last week's 0.469-0.610,
# with the report noting an independent reanalysis giving a median onset-to-report
# delay of ~6 days. SitRep 13 lists the live obstacles verbatim: "incomplete
# laboratory reporting, delays in sample transport and return of results, gaps in
# data integration, and limited decentralized testing capacity in some
# transmission areas." No quantified turnaround time or backlog size has been
# published anywhere after 2 Aug.
# Uganda's cohort week contains ZERO incidence, so its profile is the structural
# truncation that would apply to a case arising now (fast, given six regional labs
# returning results in hours), not an observed shortfall.
# CONSTRAINT DISCLOSED: the build composes still[k] = 1 - trunc[k] * rr, which
# ties still_unreported_+4 to the permanent undercount 1-rr. Holding that
# convergence to within 0.02 puts a floor of ~0.96 under trunc[4]. The measured
# evidence argues for a longer tail than that floor allows, so trunc[4] is set at
# the floor rather than below it, and the residual - a few percent of each week's
# true count still recoverable beyond +4 - is disclosed here instead of encoded.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        # own->+1 applies the measured x1.44 median step; +1->+2->+3->+4 apply the
        # measured x1.03/x1.02/x1.03 steps, floored by the convergence constraint.
        "cases":  {0: 0.600, 1: 0.865, 2: 0.900, 3: 0.935, 4: 0.968},
        "deaths": {0: 0.545, 1: 0.820, 2: 0.865, 3: 0.910, 4: 0.960},
    },
    "Uganda": {
        "cases":  {0: 0.900, 1: 0.975, 2: 0.992, 3: 0.997, 4: 0.999},
        "deaths": {0: 0.930, 1: 0.982, 2: 0.994, 3: 0.997, 4: 0.999},
    },
}

# WIDER than last week on the `late` legs, and deliberately so. The measured
# own-cut-off spread is 0.488-0.834 on a central 0.627, and finding (2) above -
# freeze, then a whole-series jump - means an individual +k increment is not just
# uncertain in size but frequently ZERO followed by a large catch-up. A wide,
# right-skewed band on each incremental leg is the honest representation of a
# lumpy revision process. The `u0` band is tighter in relative terms only because
# u0 is now ~0.784 and cannot scale far before hitting 1.0.
LATE_FACTORS = {
    "u0":    {"lo90": 0.74, "lo50": 0.90, "hi50": 1.08, "hi90": 1.20},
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
# rather than assumes it, and the verification is now stronger than last week's.
#   * ERVEBO (rVSV-ZEBOV). DATE CORRECTION to last week: the WHO Technical
#     Advisory Group on candidate vaccine prioritization (TAG-CVP) met on
#     31 JULY 2026; 7 August was the report's PUBLICATION date (DOI
#     10.2471/B09865). Its recommendation, verbatim: "With one exception, the
#     TAG-CVP members were of the view that Ervebo should be prioritized for
#     inclusion in a Phase 3 trial in the context of the ongoing BDBV outbreak";
#     it "could enter a Phase 3 trial without an initial Phase 2 evaluation".
#     Its own caveat, verbatim and decisive for this forecast: "Expectations need
#     to be managed about its likely protective effect if used in a Phase 3 ring
#     vaccination trial as efficacy against symptomatic disease and transmission
#     may not be high whereas protection against a fatal outcome may be achieved."
#     Evidence base: 3 of 4 Ervebo-vaccinated NHPs survived BDBV challenge vs ~25%
#     of controls (Lehrer, unpublished), 6 of 8 NHPs cumulative across two
#     studies, and 100% ferret protection (Banadyga, PHAC, unpublished). Hoffmann
#     et al. (Lancet Infect Dis, 23 Jul) report day-28 BDBV pseudovirus
#     neutralisation ~3.5-fold lower than homologous, persisting to day 180.
#     STATUS AT RUN TIME: NO protocol posted, NO trial registration, NO first-dose
#     date. WHO SitRep 13 (9 Aug) says the protocol is "in the final stages of
#     development"; WHO's Vasee Moorthy told STAT on 12 Aug the agency is "on the
#     verge of submitting a trial protocol" to DRC regulators, with a
#     contact-randomised placebo-controlled design, a 500,000-dose stockpile
#     controlled by the ICG, and BDBV-specific candidates possibly joining "in the
#     early autumn". Searches of ClinicalTrials.gov, ISRCTN and PACTR return no
#     Ervebo-BDBV ring-trial registration.
#   * Oxford ChAdOx1 BDBV Phase 1 (UK): launched 13 Jul, first volunteer
#     vaccinated 24 Jul, 50 adults, safety and immunogenicity only; ~620,000
#     candidate doses manufactured including 4,000 investigational. WHO SitRep 13
#     says regulatory approval is "awaited" for an additional Oxford Phase I in
#     Uganda (PACTR43761); a 13 Aug secondary source says it has begun enrolling.
#     No readout is possible in this window.
#   * Moderna mRNA-1469 (NCT07737717): first doses to healthy volunteers in Canada
#     on 5 Aug 2026. Phase 1. Irrelevant to 13 Sep.
#   * PARTNERS (MBP134 + remdesivir, enrolling from 2 Jul): 100 participants at
#     three operational sites at 9 Aug, "over 100 confirmed cases" at 14 Aug, two
#     further sites activating. No interim analysis, DSMB report or efficacy
#     signal. With ~100 enrolled across three or four arms after six weeks, an
#     efficacy readout before 13 Sep is implausible.
#   * EBO-PEP (obeldesivir post-exposure prophylaxis, from 14 Jul): 69
#     participants enrolled at 9 Aug. No interim analysis.
#   * A NEW and pessimistic intervention model is on record: Tambe (Preprints.org,
#     30 Jul, data lock 24 Jul) finds the minimum ring reach for a >=25% case
#     reduction over 42 days is 55-83% depending on health zone, that Nyankunde
#     does not reach 25% even at 100% reach, and that NO modelled state achieves
#     50%. Even a ring trial starting immediately at high coverage would not
#     produce a population-level decline in this window.
# CONCLUSION: zero pharmaceutical effect on transmission or CFR inside the
# four-week window. The only countermeasure that has already changed anything is
# DIAGNOSTIC - 19 laboratories, sub-hour RadiOne platforms, the first BDBV
# Emergency Use Listing - and that acts on ASCERTAINMENT, not transmission. It is
# a confounder for reading the Rt jump as pure transmission, and it is treated as
# such in the central path and in the underreporting block above.
