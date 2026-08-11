"""BDBV forecast run parameters — forecast_date 2026-08-11.

Full reasoning and provenance: forecasts/all/methods/2026-08-11.md.

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Re-verified
again this run against INSP SitReps N-080..N-085, each of which carries a
`Date de rapportage` with a `Date de publication` one day later, and against WHO
AFRO Weekly External Situation Report 12 (data cut-off Sunday 2 Aug).
Epi week 32 = Mon 3 Aug - Sun 9 Aug.
CALENDAR TRAP, worse this week than last: ECDC's CDTR uses Saturday-Friday
weeks, so its "Week 32" is 1-7 Aug and it labels a 5 Aug data cut as "as of
6 August" - a two-label offset ON TOP OF the different week boundary. ECDC's
week 32 and WHO/DRC's week 32 overlap by five days. All week arithmetic here
uses the WHO/DRC convention.
"""

from datetime import date

FORECAST_DATE = date(2026, 8, 11)
ANCHOR_DATE = date(2026, 8, 9)          # end of epi week 32
CURRENT_WEEK_ENDING = date(2026, 8, 9)
HORIZON_DATES = [date(2026, 8, 16), date(2026, 8, 23),
                 date(2026, 8, 30), date(2026, 9, 6)]

# ---------------------------------------------------------------- affected set
# DRC + Uganda, unchanged. Uganda's MoH declared its outbreak over on 28 Jul
# 2026 and has recorded no case since 21 Jun, but it stays in the affected set
# for a THIRD run on the spec's tie-breaker - "a contained-but-not-closed chain
# still counts" - which is directly on point and is now better evidenced than
# last week:
#   * WHO is explicitly still running its own 42-day clock from the 16 Jul
#     discharge of the last confirmed case of ANY origin. That clock ends
#     ~27 Aug, i.e. BETWEEN the +2 (23 Aug) and +3 (30 Aug) horizons.
#   * WHO Rapid Risk Assessment v3 (assessment date 6 Jun) is still the
#     operative assessment - no v4 exists - and still grades Uganda HIGH.
#     Its framing is "DRC, Uganda, and countries with land borders adjoining
#     countries with documented BDBV detection"; no WHO product has removed
#     Uganda from that framing.
#   * WHO AFRO SitRep 12 (data 2 Aug) does not use the words "declared over";
#     it says 17 days without a case and all contacts through follow-up, and
#     states Uganda "remains at high risk of reintroduction".
# CONSEQUENCE TO CARRY FORWARD, restated and now dated: the WHO clock expires
# ~27 Aug. If no Ugandan case occurs, the run on/after 2026-09-01 must move
# Uganda into the neighbour set - at which point KENYA LEAVES the neighbour set,
# having no DRC land border. Last week's note said "this should be the last run
# in which Uganda appears"; that was too early by construction, because WHO's
# own clock had not expired. The 2026-09-01 date is the operative one.
COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]

# DRC + Uganda land-border countries minus the affected set. Unchanged at 9.
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]

# --------------------------------------------------------------------- anchor
# *** THIS WEEK'S ANCHOR IS A TWO-DAY CARRY-FORWARD, NOT AN EXACT SOURCE MATCH.
#     It is the first time in this series that the anchor is not lifted verbatim
#     from a publication, and the reason is disclosed in full here. ***
#
# NO PUBLISHER HAS RELEASED DATA PAST 7 AUG 2026. Verified exhaustively:
#   INSP/COUSP SitRep      N-085, Date de rapportage 07 Aug  (latest)
#   WHO AFRO Weekly SitRep #12,  data cut-off 02 Aug        (#13 unpublished)
#   WHO DON                DON614, data to 30 Jul           (no DON615)
#   Africa CDC SitRep      Issue 80, ~4-5 Aug
#   ECDC outbreak page     data to 07 Aug (page updated 10 Aug 14:50)
#   INRB-UMIE data repo    build 10 Aug 03:44 UTC
# INSP's WordPress REST API confirms SitRep N-085 (posted 9 Aug 18:37) is the
# newest post; N-086/N-087 do not exist. INSP published 083/084/085 as a single
# batch on 9 Aug, so the publication lag is now ~2 days and lumpy.
#
# FIRM BASE, exactly sourced and double-corroborated:
#   DRC 4,209 confirmed / 1,916 confirmed deaths, CFR 45.5%, at 07 Aug 2026.
#   INSP/COUSP "Rapport de Situation de la 17eme Epidemie de la Maladie a Virus
#   EBOLA/RDC", SitRep N-085/MVEBDB/07/08/2026, `Date de rapportage` 07 aout
#   2026, `Date de publication` 08 aout 2026. Verbatim: "A ce jour, la
#   Republique Democratique du Congo cumule 4 209 cas confirmes dont 1 916
#   deces, soit une letalite de 45,5 %." Corroborated by ECDC's live page
#   (4,209/1,916, +89 cases/+21 deaths in a day).
#   Province sums check: Ituri 3,636/1,551 + North Kivu 470/315 +
#   Haut-Uele 91/44 + Tshopo 9/5 + South Kivu 3/1 = 4,209/1,916.
#   53 of 140 health zones (37.8%) across 5 provinces; 246/3,104 health areas;
#   828 recovered; 595 in isolation.
#   BANNER TRAP re-confirmed and shown to be INTERMITTENT: N-080's banner reads
#   "CUMUL AU 31 JUILLET 2026" against a `Date de rapportage` of 2 Aug (2 days
#   stale), while N-083's banner is correct and N-084/085 use a new layout with
#   no banner. Trust `Date de rapportage`, never the banner.
#   DATE-ATTRIBUTION TRAP in the INRB-UMIE CSV: it carries the 4,209/1,916 row
#   dated 2026-08-08, which is N-085's PUBLICATION date; its `Date de
#   rapportage` is 07 Aug. Ingesting that CSV shifts the last point +1 day.
#   DO NOT use 4,230 (Wikipedia/BNO headline = DRC 4,209 + Uganda 20 + France 1).
#
# CARRY-FORWARD to the 9 Aug week-ending. Week 32 is observed for Mon-Fri only:
#   3 Aug +72/+44, 4 Aug +99/+50, 5 Aug +80/+49, 6 Aug +67/+37, 7 Aug +89/+29
#   => week 32 Mon-Fri = +407 cases / +209 deaths (5 of 7 days, ~74% of the week)
# Method, chosen for transparency over cleverness: carry forward WEEK 31's OWN
# observed Saturday+Sunday absolute increments (+128 cases, +86 deaths). This is
# justified because week 32's Mon-Fri is within 1.2% of week 31's Mon-Fri on
# cases (407 vs 412), so the two weeks are running at the same weekday rate.
#   week 32 = 407 + 128 = 535 cases ; 209 + 86 = 295 deaths
#   anchor  = 3,802 + 535 = 4,337   ; 1,707 + 295 = 2,002
# Sensitivity - the alternatives bracket this tightly and none would move a
# single published figure by more than ~1%:
#   cases : wk31 Sat+Sun/Mon-Fri ratio 0.311 -> 4,336 ; blend 0.35 -> 4,351 ;
#           older-week mean 0.405 -> 4,374
#   deaths: wk31 ratio 0.467 -> 2,014 ; blend 0.40 -> 2,000 ; mean 0.364 -> 1,992
# The residual imputation uncertainty is small relative to the forecast
# intervals below and is not separately propagated; it is disclosed instead.
#
# WHY NOT ANCHOR AT 7 AUG ON THE EXACT FIGURE? Because the spec fixes the
# identity `cumulative = anchor + running sum of weekly-new` with `+0` at
# `anchor_date`. With a 7 Aug anchor and a 16 Aug +1 horizon, the +1 "weekly-new"
# cell would have to span NINE days for that identity to hold, making the `new`
# metric non-comparable with any reported weekly-new figure - a guaranteed ~29%
# overstatement on the metric most likely to be scored. Anchoring at the week 32
# week-ending keeps `new` genuinely weekly, keeps days_from_anchor at 7/14/21/28,
# and keeps anchor_date == current_week_ending as in every prior run. The cost is
# two imputed days out of seven, fully disclosed above.
#
# Uganda 20 / 2: terminal series, static since 21 Jun. Now EXACTLY confirmed by
#   WHO AFRO Weekly External Situation Report 12 (data 2 Aug), whose country
#   table separates confirmed from probable: 20 confirmed cases / 2 confirmed
#   deaths, plus 1 probable case / 1 probable death (21/3 on a confirmed+probable
#   basis, CFR 14.3%). All in Kampala district; 18 recovered; 15 imported from
#   DRC and 5 locally acquired. Confirmed-only is used here for consistency with
#   DRC, which has reported no probable cases at national level at any point.
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 4337, "deaths": 2002},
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
#   wk32 2026-08-09  4337 / 2002    535 / 295   (carry-forward, see above)
# Do NOT chain across the 31 May case-definition break (SitReps 01-02 headlined
# SUSPECTED cases, peaking 1,077/246 on 26 May; from #03 negatives were discarded).
#
# WEEK 31's DE-CONTAMINATION IS NOW SOURCED IN BOTH DIRECTIONS.
# WHO AFRO SitRep 12 gives an explicit NEGATIVE disclosure, verbatim: the lower
# proportional increases reflect "the absence of the large retrospective data
# reconciliation that contributed to last week's increase". So the case side of
# week 31 is clean at +540. The DEATH side is not quite: INSP N-080 footnote 1
# discloses North Kivu reclassifications at Katwa (+6 cases, +14 deaths) and
# Butembo (-1 case, +2 deaths) and states that of the province's +23 deaths,
# "les 9 unites restantes sont des deces anterieurs rattaches retrospectivement";
# the same SitRep adds a Haut-Uele "harmonisation retrospective qui porte le
# cumul des deces de 30 a 34" (+4). So ~13 of week 31's +270 deaths are
# retrospective => clean ~257, NOT the ~248 estimated last week. Corrected.
# Week 30's de-contamination is confirmed against WHO's own epi curve: DON614
# names "the highest weekly number of reported cases (567) and deaths (296) to
# date recorded during epidemiological week 30", exactly matching 839-272 and
# 470-174 from SitRep 11's batch disclosure.
# Week 32: NO batch disclosure exists in any source (SitRep 13 unpublished), and
# SitReps 081-085 carry no batch flags in their daily narratives - only the
# standing caution and a North Kivu alert/contact DATABASE harmonisation, which
# is not a case reclassification. Week 32 is therefore treated as clean.
#
# THE CENTRAL READ: A THREE-WEEK PLATEAU AT ~535-567 CONFIRMED CASES/WEEK.
# Step ratios on the genuine series: 339->460 = 1.357 ; 460->567 = 1.233 ;
#   567->540 = 0.952 ; 540->535 = 0.991. Last-2 geometric mean 0.971/wk.
# Like-for-like, the only truncation-safe comparison: week 31 days 1-5 =
#   +412 cases/+184 deaths; week 32 days 1-5 = +407/+209. Cases ratio 0.988
#   (flat); deaths ratio 1.136 (up 13.6%).
# Corroborated by:
#   * epiforecasts.io (data to 4 Aug, built 8 Aug): latest Rt 1.03-1.17 (30%
#     CrI), 0.95-1.29 (60%), 0.78-1.55 (90%) - essentially unmoved week on week
#     and still straddling 1 at 60%. Latest growth 0.002-0.014/day (30%);
#     doubling time 19.1-50.8 d (30%) and SPANNING INFINITY at 60% and 90%
#     (negative bounds = shrinking). Fitted response effect: Rt multiplier
#     0.65-0.80 (30% CrI).
#   * Patients in isolation fell 707 (2 Aug) -> 595 (7 Aug) while confirmations
#     stayed flat. epiforecasts' bed-occupancy stream has now missed LOW two
#     weeks running (observed 674 vs a 703-1,061 90% PI). Falling occupancy
#     against flat confirmations is a genuine easing signal.
#   * Contact follow-up 79.2% (2 Aug) -> 83.4% (7 Aug), Ituri 88.8%.
#
# BUT THE CENTRAL PATH IS ONLY GENTLY DECLINING, NOT TURNING, BECAUSE:
#   * WHO's own reading is the opposite. AFRO SitRep 12 (2 Aug), verbatim: the
#     outbreak "continues to expand rapidly, with sustained transmission,
#     persistently high mortality, and ongoing geographic spread"; "the outbreak
#     remains in an expansion phase"; risk in DRC "remains very high".
#     INSP N-085 (7 Aug): "confirmant la poursuite de l'extension geographique".
#   * Rt's 30% CrI is still entirely ABOVE 1 (1.03-1.17).
#   * Geographic expansion continues: 51 -> 53 health zones in five days
#     (Gombari/Haut-Uele, Bafwasende/Tshopo), 246 health areas.
#   * The expansion is into the WORST-RESOURCED provinces. Haut-Uele has NO
#     standard-compliant CTE in any of its 6 affected zones, only 1 of 13
#     planned labs operational, contact follow-up at 50.1%, and PoE/PoC
#     operational at 10/38 (26.3%). Tshopo transmitted no lab and no IPC data
#     at all on 7 Aug.
#   * North Kivu CFR 67.0%, intra-CTE mortality 39% (up from 35%).
#   * Only 68.8% of validated suspects were investigated on 7 Aug.
#   * IPC: 947 facilities assessed, mean score 38.0% against an 80% threshold;
#     705 (74%) "Insufficient", 21 (2%) satisfactory; PPE component 11%.
#   * Deaths are RISING against flat cases (like-for-like +13.6%), and crude CFR
#     is climbing 44.1% -> 44.9% -> 45.5% -> ~46.2%.
#   * NO PHARMACEUTICAL CONTROL EXISTS OR WILL INSIDE THE WINDOW, and this is
#     verified rather than assumed - see the block below.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        # A near-flat path with a slight downward drift: 0.991, 0.977, 0.975,
        # 0.974 week on week. Deliberately flatter than last week's run
        # (which implied ~0.94/wk) because the flattening has now persisted a
        # third week WITHOUT progressing into decline, and because two of last
        # week's three "turn" signals have been retracted (see the corrections
        # register in the methods doc).
        "cases":  {1: 530, 2: 518, 3: 505, 4: 492},
        # deaths = 0.52/0.51/0.50/0.49 x same-week cases. Observed genuine
        # same-week ratios: wk29 0.539, wk30 0.522, wk31 0.476, wk32 0.551 -
        # noisy around ~0.52 with no trend, so last week's assumed downward
        # drift (0.49 -> 0.46) is relaxed to a much gentler one. The ratio is
        # allowed to ease only slightly, on rising bed capacity (1,050 beds
        # across 33 facilities; isolation occupancy falling) offset by the
        # spread into Haut-Uele and Tshopo, which have no normed CTE at all.
        # Implied cumulative CFR drifts 46.2% -> 47.6%, bracketing
        # epiforecasts' delay-corrected confirmed CFR of 45.9% (90% CrI
        # 38.7-54.8%) and its structural CFR of 47.5% (90% CrI 37.3-59.6%).
        "deaths": {1: 276, 2: 264, 3: 253, 4: 241},
    },
    "Uganda": {
        # Median zero. The chain is closed, not merely contained: declared over
        # 28 Jul; last case 21 Jun; last patient discharged 16 Jul; 836 contacts
        # all completed 21-day follow-up; zero contacts under monitoring; zero
        # patients in isolation; no community transmission ever documented; and
        # the whole outbreak has now been retrospectively reviewed for the
        # end-of-outbreak declaration. The only live hazard is RE-IMPORTATION,
        # so the upper tails below are driven entirely by that and never
        # collapse to zero.
        "cases":  {1: 0, 2: 0, 3: 0, 4: 0},
        "deaths": {1: 0, 2: 0, 3: 0, 4: 0},
    },
}

# Multiplicative quantile factors on the weekly-new median. +1 is pinned against
# epiforecasts' one-week-ahead PI for new confirmed cases (cut-off 4 Aug):
# 233-1,241 at 90%, 490-705 at 30%. Against a 530 median, 530 x (0.48, 1.95) =
# 254-1,034, and the 50% band 424-710 contains their 30% CrI 490-705 as it must.
# TIGHTER at +1 than last week (0.45-2.05 -> 0.48-1.95) because three
# consecutive flat weeks and a 5-of-7-days-observed anchor week genuinely reduce
# near-term ambiguity - the disagreement is now about the LEVEL's persistence,
# not about which direction the last observation pointed. Still deliberately
# wide relative to a naive plateau extrapolation, because WHO reads the same
# data as an expansion phase while epiforecasts reads it as Rt~1.
# WIDER than last week at +4 (0.20-3.80 -> 0.24-3.40 is narrower at the bottom
# and top alike): a plateauing base compounds less far in either direction.
WEEKLY_FACTORS = {
    1: {"lo90": 0.48, "lo50": 0.80, "hi50": 1.34, "hi90": 1.95},
    2: {"lo90": 0.38, "lo50": 0.73, "hi50": 1.44, "hi90": 2.40},
    3: {"lo90": 0.30, "lo50": 0.67, "hi50": 1.55, "hi90": 2.90},
    4: {"lo90": 0.24, "lo50": 0.61, "hi50": 1.68, "hi90": 3.40},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last
# weekly spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 2,045 -> cumulative 90% band 5,053-9,756,
# against CDC MMWR's "<10,000 cases by 22 Aug at 94% likelihood if 70% of
# infections are isolated" and ">=20,000 at 65% if only 20%". Current isolation
# performance sits between the two, so the median lands well inside the
# favourable scenario while hi90 stops just under the 10,000 line at a horizon
# two weeks LATER than MMWR's - i.e. this run is somewhat more optimistic than
# MMWR's central scenario, which is the intended consequence of three flat weeks.
INCREMENT_FACTORS = {
    1: {"lo90": 0.48, "lo50": 0.80, "hi50": 1.34, "hi90": 1.95},
    2: {"lo90": 0.43, "lo50": 0.77, "hi50": 1.36, "hi90": 2.10},
    3: {"lo90": 0.39, "lo50": 0.73, "hi50": 1.42, "hi90": 2.35},
    4: {"lo90": 0.35, "lo50": 0.69, "hi50": 1.50, "hi90": 2.65},
}

# Uganda is a discrete near-zero process; explicit count quantiles.
# The importation process delivered 15 introductions over ~5 weeks (mid-May to
# 21 Jun) and then ZERO for seven weeks. Weekly P(>=1 importation) is now
# ~0.05-0.07, giving ~0.20-0.24 cumulative over four weeks. Since that is < 0.75,
# the 75th percentile of every cell is 0; since each weekly hazard > 0.05, the
# 95th percentile is >= 1.
# The corridor hazard is if anything HIGHER than last week even though the
# Ugandan chain is more thoroughly closed, because the Uganda-facing DRC zones
# are the live ones: Tchomia (43 cases/24 deaths, case on 2 Aug, Lake Albert
# opposite Ntoroko), Aungba (case on 2 Aug, Mahagi territory), and Beni (case on
# 2 Aug, on the Kasindi-Mpondwe axis) were all active at the last zone-level cut,
# whereas Aru and Ariwara - the South Sudan-facing pair - had gone >=7 days quiet.
# The passenger border remains CLOSED with cargo permitted under screening, and
# all three characterised importations evaded point-of-entry screening (chartered
# flight via Nebbi/Arua, boat to Ntoroko, freight crossing during a closure), so
# PoE interception efficacy is set near zero. DRC's own PoE data supports that:
# 148,287 travellers screened at a 98.2% screening rate on 7 Aug, but only 1 of
# 18 strategic PoE/PoC in Ituri ran uninterrupted (5.6%), and WHO AFRO SitRep 12
# records ZERO confirmed cases ever detected by PoE/PoC screening.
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
# CURRENT DRC REGIME: a high-level plateau with slight downward drift - genuine
# weekly increments 567 -> 540 -> 535, Rt 1.03-1.17 at 30% CrI, doubling time
# unbounded at 60%. `continued_trend` therefore means that near-flat/gently
# declining regime persisting; `plateau` means it stops drifting down and holds
# level; `peak_decline` means a decisive, sustained downturn well below the
# central path; `reacceleration` means a net upward endpoint.
#
# peak_decline is CUT relative to last week (0.10->0.31 becomes 0.07->0.24),
# reversing last week's increase. Two of the three signals that drove last week's
# rise have been retracted on inspection:
#   (1) "Ituri test positivity halved, 37.9-63.3% -> 23-25%" is NOT a real
#       movement. The 37.9-63.3% sentence is BOILERPLATE printed verbatim and
#       unchanged in WHO AFRO SitReps 09, 10, 11 AND 12; it was never a 26 Jul
#       measurement. Contemporaneous positivity is Ituri 25.2% (1 Aug), Ituri
#       26.1% and national 27.3% (7 Aug), and a volume-weighted whole-outbreak
#       Ituri figure of 32.1% (95% CI 30.9-33.3). Positivity is FLAT at roughly
#       2.5-3x the 10% adequacy threshold, not falling.
#   (2) epiforecasts' Rt has NOT moved: 1.04-1.17 last week vs 1.03-1.17 this
#       week at 30%. Last week's reading that its 60% interval "now straddles 1"
#       was true then and is equally true now; it is a level, not a trend.
# What remains genuinely pro-decline is the third week of flat incidence, the
# falling isolation occupancy, and improving contact follow-up - real, but not
# enough to carry a >0.24 four-week probability of a decisive turn against WHO's
# explicit "expansion phase" reading.
# plateau is correspondingly RAISED (0.20->0.21 becomes 0.24->0.23): after three
# flat weeks, "it stays flat" is now the single most likely alternative to the
# gentle drift.
# reacceleration stays material and is nudged UP at longer horizons on the
# expansion into Haut-Uele and Tshopo, the 15%-functional triage network, the
# 74%-insufficient IPC estate, and the standing risk that another harmonisation
# batch inflates reported counts as it did in week 30.
# Death-side change is held <= case-side at the same horizon: deaths lag cases by
# about a week (median onset-to-death 8 days, with almost half of deaths inside
# the first week of illness), so a case-side turn is not yet visible in deaths.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.14, 0.24, 0.07), 2: (0.14, 0.25, 0.12),
                   3: (0.13, 0.25, 0.18), 4: (0.13, 0.24, 0.24)},
        "deaths": {1: (0.11, 0.20, 0.05), 2: (0.12, 0.22, 0.09),
                   3: (0.11, 0.23, 0.15), 4: (0.11, 0.23, 0.20)},
    },
    "Uganda": {
        # From a CLOSED chain at zero incidence, the live risk is reacceleration
        # via re-importation, and it sits below the cumulative probability of any
        # importation because a single imported case that is detected and
        # isolated leaves incidence back at zero by the horizon endpoint.
        # Essentially unchanged from last week: the residual undetected-chain
        # component has fully expired (49+ days clear at the anchor, all 836
        # contacts through follow-up, zero under monitoring, formal declaration),
        # so what is left is corridor re-importation alone, which is flat.
        # peak_decline from a zero base is near-vacuous and is held at a small
        # interior value.
        "cases":  {1: (0.05, 0.03, 0.01), 2: (0.06, 0.03, 0.01),
                   3: (0.08, 0.03, 0.01), 4: (0.09, 0.04, 0.01)},
        "deaths": {1: (0.03, 0.02, 0.01), 2: (0.04, 0.02, 0.01),
                   3: (0.05, 0.02, 0.01), 4: (0.05, 0.03, 0.01)},
    },
}

# ------------------------------------------------------------------ spillover
# Cumulative P(>=1 confirmed imported case) and P(>=1 onward generation) by +k.
# STATUS: still ZERO importations into any of the nine, now at ~12.5 weeks.
# Re-verified this week across seven independent streams: WHO AFRO SitRep 12
# (country table lists only DRC, Uganda, France; "no new international spread has
# been detected"), WHO DON614, ECDC's outbreak page (updated 10 Aug 14:50),
# US CDC (updated 7 Aug), Africa CDC Issue 80 (5 Aug), INSP N-085 (7 Aug), and
# the INRB-UMIE data build (10 Aug). The 8-10 Aug window rests on ECDC alone.
# Extra-African exports remain THREE plus one transit: France 1 (confirmed
# 24 Jun, discharged 4 Jul, zero secondary cases, all 5 flight contacts through
# 21-day follow-up), Germany 2 medevacs, and a UAE TRANSIT event with no
# secondary cases. No new export since 3 Aug.
#
# GEOGRAPHY, re-read against zone-level data:
#  * The LIVE border-adjacent zones are UGANDA-facing, not South Sudan-facing.
#    Tchomia (43 cases/24 deaths, case 2 Aug, Lake Albert opposite Ntoroko),
#    Aungba (case 2 Aug, Mahagi territory) and Beni (case 2 Aug, Kasindi-Mpondwe
#    axis) were all active at the last zone-level cut, while Aru (last case
#    22 Jul) and Ariwara (20 Jul) - the pair that abuts South Sudan - had gone
#    >=7 days quiet. Uganda is in the affected set, so this raises nothing in the
#    neighbour table; it lowers South Sudan.
#  * Haut-Uele's expansion is SOUTHWARD, confirming and strengthening last week's
#    retraction. The new zone is Gombari, in Watsa territory (~2 deg 43' N),
#    interior, on the Bomokandi/RN26 - and it was an IMPORTATION from PK-51
#    Nia-Nia in Ituri. The province's six affected zones (Isiro, Wamba, Pawa,
#    Boma Mangbetu, Rungu, Gombari) are all southern/central. There is still no
#    confirmed case anywhere on the Aba/Faradje/Dungu border strip.
#  * Tshopo's second new zone, Bafwasende, is interior, on the Kisangani-Bunia
#    RN4 - i.e. the Tshopo vector is the road back toward Ituri, not onward to
#    the CAR frontier. No confirmed case in Bas-Uele or Mongala, so the CAR
#    direction remains model-inferred only.
#  * The RWANDA-facing zones are extinguished, not merely quiet. Goma health zone
#    has one case, last 25 May (~76 days at the anchor), and South Kivu remains
#    1 of 34 zones (Miti-Murhesa) with its last confirmed case on 10 June
#    (~60 days). CORRECTION: last week's methods dated South Kivu's last case to
#    20 May; INSP N-083 gives 10 June. CORRECTION: the Goma-Rubavu crossing
#    reopened 2-4 Jul, not "late June".
#
# TWO OPPOSING ANCHORS, and the tension between them is still the whole problem:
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
# MODELS. Chamla et al. (Lancet Infect Dis, 25 Jun, WHO AFRO) give 12-week
# importation probabilities of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6%,
# Burundi 2.0%; six of the nine were not modelled at all.
# IMPORTANT CORRECTION TO LAST WEEK: last week's methods asserted the 12-week
# window ran 18 May - 10 Aug, and therefore that it was about to close and be
# scoreable. THAT WINDOW IS UNVERIFIED. Lancet, ScienceDirect and SSRN all return
# 403; the only reachable primary statement, the EurekAlert release, describes
# "a 12-week modeling period from the study date (approximately late June to late
# September 2026)", and the paper's own day-68 = 8 Jun calibration anchor implies
# a ~31 Aug endpoint. Three candidate end-dates (10 Aug, 31 Aug, late Sep) are
# all consistent with what is reachable, so the window is NOT treated as closed
# and no score is claimed. What IS scoreable regardless: at the anchor, Uganda
# has realised and South Sudan, Rwanda and Burundi have not. A roughly uniform
# hazard would have realised South Sudan by now under any of the three windows,
# which is why its four-week figure sits far below the model's implied level
# while still ranking first.
# Fanelli et al. (medRxiv, DOI datestamp 21 Jul - NOT 27 Jul as stated last week;
# Africa CDC/INRB/Sorbonne-INSERM) ranks South Sudan first in Africa, then Rwanda
# and Kenya; classifies every DRC/Uganda land neighbour high-risk EXCEPT the
# Republic of the Congo ("the currently affected areas are geographically distant
# from its borders"); finds neighbours carry 85% of continental importation risk;
# and reports readiness statistically UNCORRELATED with importation risk. It
# publishes quartiles and rankings only, so it informs the ORDERING here, not the
# levels. Only v1 exists.
# CONTROL CAPACITY, updated. South Sudan's WHO readiness has now risen 29% (May)
# -> 45% (Jun) -> 65% (Jul), it completed a repeat WHO readiness assessment, and
# it was added to WHO's ongoing regional deployment support in the 27 Jul-2 Aug
# period; 13 suspected cases have all tested negative; surveillance runs in 15
# border counties; the border is deliberately kept OPEN. Kenya scores 66% with
# 119 alerts and 122 samples all negative and >199,000 travellers screened at
# 15 PoEs. Rwanda (2024 Marburg, contained, zero exportation), Tanzania (2023 and
# 2025 Marburg, both contained) and Kenya detect fast. Repeat readiness
# assessments expanded from 3 to 6 high-priority countries (Angola, South Sudan,
# Tanzania, plus newly Kenya, Rwanda, Zambia). Regional average readiness across
# Priority 1 and 2 countries is 58%.
# WEAKEST CONDITIONAL CONTAINMENT: CAR (no country-specific preparedness
# reporting of any kind could be found, and Fanelli flags it as a gap) and
# Burundi (no published alert or sample counts; also flagged by Fanelli). The
# Republic of the Congo is SILENT rather than verified-zero - no BVD-specific
# national reporting of any kind was reachable - but it is also the only
# neighbour Fanelli classifies low-risk, and it is >1,500 km from the epicentre.
# WHO's operative Rapid Risk Assessment is still v3 (6 Jun) - no v4 exists - and
# rates DRC very high, Uganda high, neighbouring countries HIGH, global low. It
# grades the neighbours as a single bloc, not individually. An updated RRA is in
# preparation ahead of the IHR Emergency Committee on 18 Aug 2026, which falls
# between the +1 (16 Aug) and +2 (23 Aug) horizons. The PHEIC declared 17 May
# remains in force.
# NET MOVEMENT THIS WEEK: everything shades DOWN slightly. A thirteenth week of
# zero, readiness rising across the board, the South Sudan-facing zones quiet,
# the Rwanda-facing zones extinguished, and the expansion vector pointing inward
# (southward in Haut-Uele, westward-then-back-east in Tshopo) rather than at any
# frontier. Rare events, kept interior; non-decreasing; local <= imported with a
# generation-time lag so local sits well below imported at +1.
#
# SHAPE OF THE REVISION: the HEAD comes down and the TAIL comes up, leaving
# ANY_NEIGHBOUR roughly unchanged at ~0.28 over four weeks. That is deliberate
# and is not fence-sitting:
#   * The head (South Sudan .13 -> .10 at +4, Rwanda .06 -> .05) falls because
#     thirteen weeks of realised zero is direct evidence against the modelled
#     hazard, because South Sudan's readiness has risen 29% -> 45% -> 65%, and
#     because the two zones facing it went quiet while the Rwanda-facing pair
#     went extinct.
#   * The tail (Burundi, Tanzania, CAR) rises slightly on Fanelli et al.'s
#     finding that readiness is statistically UNCORRELATED with importation risk
#     (Spearman r=0.15, p=0.31) and that it classifies every land neighbour
#     high-risk except the Republic of the Congo. A flatter distribution across
#     the nine is what that evidence implies.
#   * ANY stays flat because two real effects offset: thirteen weeks of zero
#     pushes the per-week hazard estimate down, while the source outbreak is now
#     ~8x the size it was when the count started (4,337 vs ~550 confirmed),
#     which pushes it up.
# MECHANICAL FLOOR, disclosed: probabilities are reported to 2 dp and must stay
# interior, so 0.01 is the smallest expressible value. With eight of nine
# neighbours at that floor for local_transmission, ANY_NEIGHBOUR/local cannot
# fall below 1-(0.99)^9 = 0.086 however low the underlying risk is. The
# imported-vs-local gap is therefore expressed where it can be - South Sudan
# runs 0.03 vs 0.01 at +1 and 0.10 vs 0.06 at +4 - and is compressed to equality
# at the floor for the low-risk tail. Read ANY_NEIGHBOUR/local at +1 as "at most
# ~0.09", not as a point estimate.
SPREAD = {
    #                            imported_case                  local_transmission
    "South Sudan":              ({1: .03, 2: .05, 3: .08, 4: .10},
                                 {1: .01, 2: .02, 3: .04, 4: .06}),
    "Rwanda":                   ({1: .02, 2: .03, 3: .04, 4: .05},
                                 {1: .01, 2: .01, 3: .02, 4: .03}),
    "Kenya":                    ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .01, 4: .02}),
    "Burundi":                  ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Tanzania":                 ({1: .01, 2: .01, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Central African Republic": ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Zambia":                   ({1: .01, 2: .01, 3: .01, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Angola":                   ({1: .01, 2: .01, 3: .01, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Republic of the Congo":    ({1: .01, 2: .01, 3: .01, 4: .01},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
}

# -------------------------------------------------------------- underreporting
# ONE reporting-rate distribution per country x metric; underreporting_rate and
# underreporting_factor are exact transforms carried through the SAME quantiles.
# Both transforms are monotone DECREASING, so the quantiles flip - the 5th
# percentile of the reporting rate becomes the 95th of the factor.
#
# *** THIS IS THE HEADLINE CHANGE OF THE RUN. DRC case reporting is revised DOWN
#     from 0.46 to 0.36, a 28% cut in the assumed reporting rate. ***
#
# The reason is a new and materially harder source. Forbes, 4 Aug 2026 (John
# Drake, Univ. of Georgia), "Congo Is Counting Fewer Than Half Its Ebola Cases",
# reports content obtained directly from WHO correspondence and UNPUBLISHED by
# WHO. WHO told the author the outbreak is "likely 3-4 times larger than we are
# currently observing" - i.e. a reporting rate of 0.25-0.33. That is a step UP in
# severity from Ihekweazu's public "at least two to four times" (14 Jul, which
# gives 0.25-0.50) and from Tedros's "more than double".
# The same source gives WHO's epidemiological-link breakdown, which supports an
# INDEPENDENT estimator: 40-45% of cases have a known epidemiological link once
# investigation completes; the 20-25% arriving directly from contact lists are a
# SUBSET of those; 55-60% have no identifiable source at all. In July, 309 of 671
# adequately documented confirmed cases had a known link = 46%, a proportion WHO
# says has held steady since early June. Read as a linked-case ("who infected
# whom") estimator, 46% detection is a soft LOWER bound on underascertainment
# (~8,300 infections) and the 20-25% contact-list ceiling a firm UPPER bound
# (~19,000). Ascertainment 0.20-0.46.
# CAUTION CARRIED: Ihekweazu's "80% of new cases are outside our contact lists"
# and WHO's "55-60% with no identifiable source" are DIFFERENT quantities
# (unlisted at onset vs no source after investigation). They must not be
# conflated, and last week's methods came close to doing so.
#
# Against that, epiforecasts (data to 4 Aug) puts cumulative infections at
# 6,358-12,855 (90% CrI) against 3,973 confirmed - "roughly 1.6-3.2x as many
# infections", implying ascertainment 30.9-62.5% at 90% and 42.8-50.8% at 30%.
# That is HIGHER ascertainment than WHO's working estimate, and the two have
# genuinely drifted apart. Three things decide the resolution against
# epiforecasts and toward WHO:
#   * epiforecasts' own prior-shift diagnostic says the size estimate is still
#     essentially PRIOR-DRIVEN: the data move cumulative infections by only
#     -0.06 prior IQRs. Only the doubling time is genuinely data-informed
#     (+1.04 IQRs). Its infection total is close to what its seeding prior
#     assumed, not what the data imply.
#   * That seeding prior is now contested. Verheyden et al. (medRxiv, 3 Aug)
#     run ABC-SMC over four origin hypotheses and put a continuous chain from
#     the January Mongbwalu signal at only 9.6% (36.2% mixed/non-ancestral
#     mortality, 32.6% repeated introduction), favouring a DISCONTINUOUS origin
#     with a later successful introduction. A later seeding date means fewer
#     cumulative infections for the same observed curve, which cuts the other
#     way - so this is noted as pulling AGAINST the revision, not for it.
#   * The Forbes piece's own framing is that the LSHTM nowcast "now sits below
#     WHO's working estimate" and that the divergence has "less to do with July
#     data than with what the model assumes about January".
# MEDIAN ADOPTED: 0.36 for DRC cases, roughly the midpoint of WHO's central
# ~3.5x (0.286) and epiforecasts' central ~2.4x (0.417). The 90% band 0.22-0.55
# spans the linked-case bracket (0.20-0.46), WHO's 0.25-0.33, and most of
# epiforecasts' 0.31-0.62 - deliberately, because these are genuinely
# irreconcilable at present and that belongs in the interval, not the median.
#   rr_cases  0.36 -> true cases  4,337/0.36 = 12,047 (2.78x reported)
#   rr_deaths 0.43 -> true deaths 2,002/0.43 =  4,656
#   implied true CFR 38.6% - inside the historical BDBV band of 25-40% AND
#   inside epiforecasts' structural 90% CrI of 37.3-59.6% simultaneously. That
#   remains a genuinely independent check on two separately derived rates.
# DEATHS (0.43, down from 0.55). Deaths are still reported MORE completely than
#   cases - epiforecasts' death_ascertainment posterior is 0.773-0.952 (90%) and
#   the community-death/post-mortem-swab channel is DRC's dominant detection
#   mechanism - so rr_deaths > rr_cases is preserved. But death_confirmation is
#   only 0.290-0.619, most deaths never pass through a designated facility, and
#   the whole level has to come down with the case rate to keep the implied true
#   CFR inside both bands. Holding deaths at 0.55 against cases at 0.36 would
#   imply a true CFR of 30.2%, below epiforecasts' entire structural CrI.
# SUPPORTING SIGNALS, all still adverse:
#   * Test positivity is FLAT and high, not falling: Ituri 25.2% (1 Aug),
#     national 27.3% and Ituri 26.1% (7 Aug), volume-weighted whole-outbreak
#     Ituri 32.1% (95% CI 30.9-33.3, Tambe 3 Aug), epiforecasts per-test
#     posterior 26.6-32.0%. All 2.5-3x the 10% adequacy threshold.
#     *** RETRACTION: last week's methods treated "37.9-63.3% -> 23-25%" as a
#     halving. The 37.9-63.3% sentence is printed VERBATIM AND UNCHANGED in WHO
#     AFRO SitReps 09, 10, 11 and 12 - it is boilerplate, not a measurement, and
#     Tambe (3 Aug) independently documents the same carry-forward for the
#     12/19/26 July reports while daily Ituri positivity ranged 13.3-51.3%. The
#     inference is withdrawn. ***
#   * Only 68.8% of validated suspects were investigated on 7 Aug.
#   * Contact follow-up 79.2% (2 Aug) -> 83.4% (7 Aug) against a 95% target, but
#     contacts under follow-up grew 74% in two weeks (10,519 -> 18,276) while
#     coverage stayed flat: capacity is not keeping pace. Haut-Uele 50.1%,
#     North Kivu 77.1%, Tshopo reporting no data at all.
#   * Community deaths, on the "outside designated treatment facilities"
#     definition, 65.4% -> 62.8% -> 55.4% over three weeks. This is the one
#     clearly IMPROVING underreporting indicator, and it is why the revision
#     stops at 0.36 rather than going to WHO's 0.25-0.33.
#     DEFINITIONAL CARE: SitRep 11 states that ~30% of these "community deaths"
#     occur in non-designated HEALTH FACILITIES rather than in the community, so
#     the true died-at-home share is ~0.7x the printed number (~39%). SitRep 12
#     drops that qualifier while keeping the definition. The older SitRep 09
#     metric ("in the community or before admission", 397/430 = 92.3% to 5 Jul)
#     is a DIFFERENT quantity, was discontinued after SitRep 09, and must not be
#     chained to the series above.
#   * IPC: 947 facilities assessed, mean score 38.0% vs an 80% threshold; 74%
#     "Insufficient"; PPE component 11%.
#   * Cryptic phase: tMRCA 15 Mar (Skygrid) / 8 Mar (ExpGrowth) on 139 genomes
#     (Mbala-Kingebeni et al., virological.org, Jul 2026 - this supersedes the
#     Volz/Cuomo-Dannenburg 18 Mar figure cited last week); index onset 25 Apr;
#     confirmation 14-15 May. Never fully ascertained.
#   * Historical BDBV precedent: the 2007-08 Uganda outbreak's 56 lab-confirmed
#     cases were only ~38% of its 149 eventual total - which sits squarely inside
#     the 0.20-0.46 linked-case bracket.
#   * NO SEROSURVEY EXISTS and none is coming. Re-verified negative across
#     EuropePMC (248 hits, none on this outbreak), medRxiv, bioRxiv, Research
#     Square, Preprints.org, WHO AFRO SitReps 10-12, the WHO DONs and Africa CDC.
#     Drake (4 Aug), on a serosurvey and systematic community-death testing:
#     "Neither is going to happen." A Zaire-ebolavirus seroprevalence prior was
#     again deliberately NOT substituted.
# UGANDA 0.88 / 0.92, nudged up again from 0.87/0.915. The entire outbreak has
#  now been retrospectively reviewed for the end-of-outbreak declaration: 604
#  alerts with 98.3% investigated, 2,482 people tested at ~99.2% cumulative
#  negativity, 836 contacts all completing 21-day follow-up, testing
#  decentralised to six regional labs with results "in hours instead of days",
#  nationwide non-trauma-death surveillance, 38 border entry points and 36
#  high-risk districts trained, and Uganda exporting four labs and 50 staff INTO
#  eastern DRC. Still discounted from 1.0 for possible unrecognised mild
#  importations across informal crossings and because n=20 gives no power to
#  detect a missed chain. epiforecasts' Uganda reporting posterior (p_uganda
#  0.439-0.945 at 90%, 0.666-0.816 at 30%) is consistent.
#  The DRC-vs-Uganda CFR gap - 46.2% vs 10.0%, same virus, same weeks - remains
#  the cleanest single demonstration that DRC's series is skewed toward severe
#  and fatal presentations: Uganda found cases before death, DRC increasingly at
#  it. That gap has WIDENED again this week, which is itself part of the case for
#  the downward revision.
# The spec's "Uganda <= DRC" is read as a constraint on UNDERREPORTING: Uganda's
#  underreporting_rate <= DRC's, hence its reporting_rate >=. The reverse reading
#  would assert that Kampala detects BDBV less completely than conflict-affected
#  Ituri, which every indicator contradicts.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.220, 0.300, 0.360, 0.430, 0.550),
        "deaths": (0.270, 0.365, 0.430, 0.510, 0.640),
    },
    "Uganda": {
        "cases":  (0.690, 0.820, 0.880, 0.930, 0.970),
        "deaths": (0.730, 0.875, 0.920, 0.958, 0.986),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual notified total already reported after k
# further weeks. MEASURED from WHO AFRO Figure 1 (confirmed cases by
# epidemiological week of notification), which carries the note "the shaded grey
# area for the most recent epidemiological week represents incomplete data due to
# reporting delays". Because the same epi week reappears in successive sitreps,
# its backfill can be read directly. Re-digitised this run across SitReps 10, 11
# and 12, expressed as a percentage of each week's SitRep-12 value:
#   week   own cut-off   +1      +2      +3      +4      +5      +6
#    30       66.2%     100%      -       -       -       -       -
#    29       83.2%     93.5%   100%      -       -       -       -
#    28       53.4%     86.9%    91.7%  100%      -       -       -
#    27         -         -      91.4%   94.6%  100%      -       -
#    26         -         -        -     93.4%   96.5%  100%      -
#    25         -         -        -       -     95.3%   96.3%  100%
#
# THREE STRUCTURAL FINDINGS THAT CHANGE LAST WEEK'S PROFILE:
#  (1) "100%" IS NEVER FINAL. Every week that read 100% in an earlier sitrep
#      gained a further 3.5-8.3% by SitRep 12 - week 28 read 100% at +2 and is
#      only 91.7% of its +3 value. The profile below therefore does NOT saturate
#      by +2 and keeps accruing out to +4, and even +4 is held below 0.98.
#      Consequently every "100%" cell above understates its eventual denominator
#      by roughly 3-8%, and the profile below is scaled for that.
#  (2) FIRST-SNAPSHOT COMPLETENESS IS WILDLY VOLATILE AND LOWER THAN ASSUMED.
#      The measured own-cut-off set is now {53.4%, 83.2%, 66.2%} for weeks 28,
#      29, 30 - mean 0.676, and once rescaled for (1), ~0.64. Last week used
#      0.700 on a set of {0.66, 0.69, 0.54, 0.89}. trunc[0] drops to 0.65 for
#      cases, with a deliberately wide band.
#  (3) ~8% OF CONFIRMED CASES ARE NOT ON THE EPI CURVE AT ALL. SitRep 12's bars
#      sum to ~3,486 against 3,802 cumulative confirmed at 2 Aug (SitRep 11:
#      ~2,925 vs 3,262). Roughly 300 cases carry no assigned notification week in
#      either vintage. This is a permanent attribution gap, not a delay, and it
#      is one reason trunc[4] is capped below 1.
# DEFINITIONAL CONTAMINATION, flagged: SitRep 10's Figure 1 axis reads "by
# epidemiological week of REPORT", SitRep 11's reads "by epidemiological week of
# NOTIFICATIONREPORT" (an uncleaned tracked-change artefact), and SitRep 12's
# reads "by epidemiological week of NOTIFICATION". The week-30 own->+1 comparison
# is at least both post-relabel; the week 25-29 columns straddle the change.
# CAVEAT: these remain pixel measurements of label-free bar charts (+-3-5% on
# absolute levels, +-1pp on cross-sitrep ratios, which is what matters here).
# The independent re-digitisation agrees with last week's to <1pp on every
# overlapping ratio (wk28 SR10/SR11 94.7% vs 95.4%; wk29 89.0% vs 89.4%;
# wk27 96.6% vs 97.0%; wk25 98.9% vs 98.5%), so the two measurements corroborate.
#
# FRAMING NOTE, important. This deliverable is on a NOTIFICATION/OCCURRENCE basis
# - of the cases that will eventually be attributed to week 32, what fraction is
# attributed now - which is what WHO's Figure 1 measures. It is NOT on the
# INSP daily confirmation-date basis used for the anchor, where a late-confirmed
# case lands in the week it is confirmed and the weekly increment never backfills
# at all. The two are genuinely different quantities: INSP's week-31 increment is
# 540 while WHO's week-31 bar is 257 at its own cut-off. The anchor's 535 is
# therefore NOT the denominator here, and the build emits pure fractions, so no
# figure mixes the two bases.
# Week 32 additionally has NO WHO snapshot at all (SitRep 13 unpublished), which
# is a further reason trunc[0] sits at the low end of the measured range.
# Deaths remain a STRUCTURAL PRIOR, flagged as such: WHO publishes no
# deaths-by-notification-week curve, so it cannot be measured the same way.
# Confirmed-death reporting inherits the case delay PLUS a post-mortem
# confirmation step (epiforecasts' death_confirmation posterior is only
# 0.290-0.619), so deaths are truncated somewhat more than cases throughout.
# CORRECTION TO LAST WEEK: the "~65% of cases are reported within 7 days of
# onset, median onset-to-report ~5-6 days" figure is NOT published by WHO AFRO,
# INSP or any modelling group and is withdrawn. The only quantified estimate is
# epiforecasts' posterior for the share of an onset date's eventual reports
# arriving within 7 days: 0.469-0.610 at 90%, 0.521-0.555 at 30% - i.e. ~52-56%,
# materially SLOWER than last week assumed, which is a further reason the tail
# below is long. (WHO does publish median onset-to-DEATH = 8 days, with almost
# half of deaths inside the first week of illness; that is a different quantity.)
# Uganda's cohort week contains ZERO incidence, so its profile is the structural
# truncation that would apply to a case arising now (fast, given results "in
# hours" from six regional labs), not an observed shortfall.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.650, 1: 0.880, 2: 0.930, 3: 0.960, 4: 0.978},
        "deaths": {0: 0.590, 1: 0.845, 2: 0.905, 3: 0.940, 4: 0.965},
    },
    "Uganda": {
        "cases":  {0: 0.900, 1: 0.975, 2: 0.992, 3: 0.997, 4: 0.999},
        "deaths": {0: 0.930, 1: 0.982, 2: 0.994, 3: 0.997, 4: 0.999},
    },
}

# Wider than last week throughout on the `late` legs, because the measured
# first-snapshot spread is now 0.53-0.83 on a central 0.65 (against 0.56-0.69 on
# 0.64 last week) and that compounds with a reporting-rate uncertainty that has
# itself widened. The `u0` band is slightly TIGHTER in relative terms only
# because u0 is now ~0.77 and cannot be scaled far before hitting 1.0.
LATE_FACTORS = {
    "u0":    {"lo90": 0.72, "lo50": 0.89, "hi50": 1.09, "hi90": 1.22},
    "late":  {1: {"lo90": 0.32, "lo50": 0.66, "hi50": 1.40, "hi90": 2.05},
              2: {"lo90": 0.25, "lo50": 0.59, "hi50": 1.50, "hi90": 2.45},
              3: {"lo90": 0.21, "lo50": 0.55, "hi50": 1.60, "hi90": 2.75},
              4: {"lo90": 0.18, "lo50": 0.51, "hi50": 1.68, "hi90": 3.00}},
    "still": {1: {"lo90": 0.73, "lo50": 0.89, "hi50": 1.10, "hi90": 1.24},
              2: {"lo90": 0.72, "lo50": 0.88, "hi50": 1.11, "hi90": 1.26},
              3: {"lo90": 0.71, "lo50": 0.88, "hi50": 1.12, "hi90": 1.27},
              4: {"lo90": 0.70, "lo50": 0.87, "hi50": 1.12, "hi90": 1.28}},
}

CFR_BANDS = {
    "Democratic Republic of the Congo": (0.30, 0.60),
    "Uganda": (0.05, 0.35),
}

# ---------------------------------------------------- pharmaceutical status
# Per the spec, no pharmaceutical-driven decline is assumed. This run VERIFIES
# rather than assumes it, and there is one material change to record.
#   * ERVEBO (rVSV-ZEBOV). WHO's 28 May position (not recommended outside
#     research) has been overtaken: on 6-7 Aug 2026 WHO's Technical Advisory
#     Group on candidate vaccine prioritization (TAG-CVP) RECOMMENDED that Ervebo
#     be prioritised for inclusion in a Phase 3 randomised RING trial in DRC.
#     Evidence cited: 3 of 4 Ervebo-vaccinated NHPs survived BDBV challenge vs
#     1 of 4 controls, plus an unpublished ferret study with 100% protection.
#     A recommendation is NOT a start: no protocol, no registration number, no
#     first-dose date could be found, and WHO's own caveat is that "efficacy
#     against symptomatic disease and transmission may not be high, whereas
#     protection against a fatal outcome may be achieved". A 500,000-dose
#     Gavi-funded stockpile exists with doses already in DRC, and Gavi has
#     committed $40m from its First Response Fund to BDBV candidates.
#     (Wikipedia's claim that WHO "authorized Phase 3 trials on 31 July" could
#     not be corroborated from any primary source and is not relied on.)
#   * Oxford ChAdOx1 BDBV Phase 1: launched 13 Jul, FIRST VOLUNTEER VACCINATED
#     24 Jul - the first administration of a BDBV-specific vaccine to a human.
#     50 adults, safety and immunogenicity only. Serum Institute of India has
#     stockpiled 620,000 doses. WHO AFRO SitRep 12 additionally reports Phase I
#     evaluation underway in the UK AND CANADA; the Canadian trial could not be
#     identified. A Phase 1 cannot produce an efficacy readout in this window.
#   * PARTNERS (MBP134 + remdesivir, from 2 Jul) and EBO-PEP (obeldesivir PEP,
#     from 14 Jul) are enrolling; no interim analysis, DSMB report or efficacy
#     signal exists. Both can only cut CFR among those treated, not incidence.
#   * Gavi (7 Aug) confirms explicitly that no licensed vaccine or therapeutic
#     exists for Bundibugyo.
# CONCLUSION: zero pharmaceutical effect on transmission or CFR inside the
# four-week window. Even on the most aggressive timeline the ring trial has not
# begun enrolling, and its own advisory group warns its transmission effect may
# be low.
