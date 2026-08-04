"""BDBV forecast run parameters — forecast_date 2026-08-04.

Full reasoning and provenance: forecasts/all/METHODS.md (2026-08-04 section).

Reporting calendar: ISO epi weeks, Monday-Sunday, week-ending Sunday. Re-verified
this run: every WHO AFRO Weekly External Situation Report #03-#11 carries a Sunday
data cut-off (#11 = 26 Jul), and every INSP/COUSP daily SitRep carries a
`Date de rapportage` with a `Date de publication` one day later (N-080 = data
2 Aug, published 3 Aug). Epi week 31 = Mon 27 Jul - Sun 2 Aug.
CALENDAR TRAP: ECDC's CDTR uses Saturday-Friday weeks - its "Week 31" is
25-31 Jul, which overlaps WHO/DRC week 31 by only five days. All week arithmetic
here uses the WHO/DRC convention.
"""

from datetime import date

FORECAST_DATE = date(2026, 8, 4)
ANCHOR_DATE = date(2026, 8, 2)          # end of epi week 31, exact source match
CURRENT_WEEK_ENDING = date(2026, 8, 2)
HORIZON_DATES = [date(2026, 8, 9), date(2026, 8, 16),
                 date(2026, 8, 23), date(2026, 8, 30)]

# ---------------------------------------------------------------- affected set
# DRC + Uganda. Uganda's MoH declared its outbreak OVER on 28 Jul 2026, on a
# 42-day clock counted from the 16 Jun discharge of the last LOCALLY TRANSMITTED
# case, and WHO reported that without objection in DON614 (1 Aug) while dropping
# Uganda from the DON title. Uganda nevertheless stays in the affected set for
# this run, because the spec's tie-breaker - "a contained-but-not-closed chain
# still counts" - is directly on point: the internationally standard criterion
# counts the last CONFIRMED case of any origin, whose discharge was 16 Jul, and
# WHO is explicitly still running that clock: DON614 says "WHO will be monitoring
# the situation for 42 days from this date", i.e. to ~27 Aug, which falls between
# the +3 (23 Aug) and +4 (30 Aug) horizons. WHO also still grades Uganda HIGH and
# DON614 still lists it as a country with documented BDBV detection - which is
# what keeps Kenya and Tanzania inside WHO's neighbour tier.
# CONSEQUENCE TO CARRY FORWARD: if no Ugandan case occurs, this is the LAST run
# in which Uganda should appear as affected. The run on/after ~2026-09-01 should
# move Uganda into the neighbour set - at which point Kenya leaves it, having no
# DRC land border.
COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]

# DRC + Uganda land-border countries minus the affected set. Unchanged at 9.
NEIGHBOURS = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]

# --------------------------------------------------------------------- anchor
# DRC 3,802 / 1,707 (crude CFR 44.9%): DRC INSP/COUSP "Rapport de Situation de la
#   17eme Epidemie de la Maladie a Virus EBOLA/RDC - SitRep N-080/MVE B_02/08/2026",
#   `Date de rapportage` 2 Aug 2026, published 3 Aug. EXACT match to the week-ending
#   date - no interpolation. Province sums check: Ituri 3,317/1,382 + North Kivu
#   414/285 + Haut-Uele 61/34 + Tshopo 7/5 + South Kivu 3/1 = 3,802/1,707.
#   51 of 140 health zones across 5 provinces; 727 recovered; 707 in isolation.
#   DRC has reported NO probable cases at any point, so confirmed = confirmed+probable.
#   Beware N-080's page-1 banner, mislabelled "CUMUL AU 31 JUILLET 2026" - a stale
#   header also present in N-078/N-079. Trust `Date de rapportage`, never the banner.
#   NOT yet WHO-corroborated: no WHO product has a 2 Aug cut (SitRep 12 unpublished,
#   DON614 stops at 30 Jul). Residual risk low - WHO has reproduced the INSP national
#   headline exactly at every prior cut and has never retrospectively revised a
#   vintage cumulative in this series.
#   DO NOT use 3,748/1,657 (that is 1 Aug, mislabelled "2 August" by Wikipedia),
#   nor 3,768/3,769 (Africa CDC/Wikipedia continental totals including Uganda+France).
# Uganda 20 / 2: terminal series, static since late June. Triple-confirmed straddling
#   the anchor date - WHO DON614 (pub 1 Aug, data 30 Jul), ECDC CDTR Week 31
#   (25-31 Jul), ECDC outbreak page updated 3 Aug (data to 1 Aug). Confirmed-only,
#   for consistency with DRC; Uganda additionally carries 1 probable case and
#   1 probable death (21/3 on a confirmed+probable basis), which WHO's own global
#   roll-up excludes.
ANCHOR = {
    "Democratic Republic of the Congo": {"cases": 3802, "deaths": 1707},
    "Uganda": {"cases": 20, "deaths": 2},
}

# ------------------------------------------------------------- central paths
# Corrected Sunday series (cumulative / de-contaminated weekly-new):
#   wk22 2026-05-31   321 /   48      -   /   -
#   wk23 2026-06-07   550 /  101    229 /  53
#   wk24 2026-06-14   808 /  192    258 /  91
#   wk25 2026-06-21  1048 /  267    240 /  75
#   wk26 2026-06-28  1307 /  377    259 / 110
#   wk27 2026-07-05  1624 /  521    317 / 144
#   wk28 2026-07-12  1963 /  719    339 / 198
#   wk29 2026-07-19  2423 /  967    460 / 248
#   wk30 2026-07-26  3262 / 1437    567 / 296   (raw +839/+470)
#   wk31 2026-08-02  3802 / 1707    540 / ~248  (raw +540/+270)
# Do NOT chain across the 31 May case-definition break (SitReps 01-02 headlined
# SUSPECTED cases, peaking 1,077/246 on 26 May; from #03 negatives were discarded).
#
# Week 30's contamination is now SOURCED, not estimated. WHO AFRO SitRep 11
# verbatim: of the 839 additional cases and 470 additional deaths, "272 confirmed
# cases and 174 confirmed deaths were identified through retrospective data
# reconciliation (batch reporting) and therefore do not necessarily represent new
# infections or deaths that occurred during the current reporting period."
# 839-272 = 567 and 470-174 = 296 are WHO's own "last 7 days" figures, quoted in
# DON614 as the record week. Last week's run had to estimate this (~620/~314) and
# was ~9% high. Africa CDC excludes the same batch explicitly.
# Week 31's case-side batch is essentially nil (net -4 in North Kivu from
# reclassification); its death side carries >=17 explicitly retrospective units
# (+7 Haut-Uele 30 Jul, +10 North Kivu 2 Aug) plus ~11 embedded in 27 Jul's printed
# +50, giving genuine deaths ~242-253, midpoint ~248.
#
# GROWTH HAS DECELERATED TO ROUGHLY FLAT. Step ratios on the genuine series:
#   339->460 = 1.357 ; 460->567 = 1.233 ; 567->540 = 0.952
#   last-3 geometric mean 1.168/wk ; last-2 geometric mean 1.083/wk
# Last week's run read 1.244/wk; that is no longer supportable.
# Corroborated by three independent lines:
#   * epiforecasts.io (data to 1 Aug, built 3 Aug): latest Rt 1.04-1.17 (30% CrI),
#     0.97-1.28 (60%), 0.81-1.50 (90%) - the 60% interval now includes 1. Latest
#     growth 0.004-0.013/day (30%); doubling 25.4-60.4 d (30%), up from ~24 d.
#     Fitted response effect: Rt multiplier 0.65-0.79 (30% CrI).
#   * Africa CDC SitRep 76 (1 Aug) verbatim: "Rt around 1... transmission is not
#     yet contained." (Its "weekly cases go up by over 34%" restates WHO's
#     CUMULATIVE 34.6% rise - NOT a weekly incidence growth rate.)
#   * WHO AFRO Figure 1 by notification week: weeks 25-29 = 339, 365, 367, 351, 386
#     - flat within +-5% for five consecutive weeks. The INRB/INSP onset curve is
#     likewise flat ~40-65/day since mid-June, peaking ~92 on 23-24 Jul.
# Ituri test positivity fell 37.9-63.3% (to 26 Jul) -> 23-25% (1-2 Aug). Last
# week's METHODS named exactly this as the best single leading indicator; it moved
# the predicted direction. Caveat: the new figure is single-day, the old one a
# weekly range - a granularity mismatch, so suggestive rather than conclusive.
# Beds 941 -> 1,050; national occupancy 76.8% -> 67.3%; 19 labs operational.
#
# BUT the central path is only gently declining, not turning, because:
#   * It is ONE week. wk28->29 alone was +36%. INSP N-080 verbatim: "Les
#     fluctuations recentes doivent etre interpretees avec prudence en raison des
#     retards de notification et de la consolidation progressive des donnees."
#   * WHO DON614 (1 Aug, data to 30 Jul, i.e. BEFORE week 31 closed): the outbreak
#     "is intensifying", "remains uncontrolled", and is now the largest Ebola
#     outbreak ever recorded in the DRC (past 2018-20's 3,317 confirmed).
#     Africa CDC calls the recent dip "likely an artefact of under-reporting
#     rather than genuine de-escalation".
#   * North Kivu is accelerating: +3.5% in a day, CFR 68.8% (27 pts above Ituri),
#     bed occupancy 131.9%, 209/285 deaths community-acquired, intra-ETC mortality
#     35%. Lubero's FIRST case (2 Aug) was a death - a signature of unseen spread.
#   * Health zones 48 -> 51 in one week (Kabondo, Wanie-Rukula, Lubero).
#   * Structural: contact follow-up 79-80% vs >=95% target with zones reporting
#     ZERO contacts despite cases (Kambala, Logo, Damas) and Mangala at 43.7%;
#     functional triage units 181/1,170 = 15%; only 42.3% of cases trace to a known
#     contact; responder strike in Bunia/Rwampara over unpaid wages; burial team
#     attacked at the Muchanga bridge; CODECO/ADF access limits; >US$400m shortfall.
#   * NO pharmaceutical control exists or will inside the window. WHO DON614
#     (1 Aug): "No approved vaccines or specific treatments currently exist for
#     BVD." Ervebo still not recommended outside research (WHO 28 May guidance
#     stands). Oxford ChAdOx1 BDBV Phase 1 began ~13 Jul in the UK (50 adults) with
#     no readout; no EUA/EUL; no ring-vaccination trial. PARTNERS (MBP134 +
#     remdesivir, from 2 Jul) and EBO-PEP (obeldesivir, from 14 Jul) are enrolling
#     and can only cut CFR among those treated, not incidence. Per spec, no
#     pharmaceutical-driven decline is assumed - here that is verified, not assumed.
#
# CALIBRATION AGAINST THE BEST AVAILABLE ONE-WEEK BENCHMARK. epiforecasts' +1
# forecast is new confirmed cases in the week to 8 Aug: 487-691 (30% CrI),
# 233-1,172 (90% CrI). Their previous week's case forecast validated (observed
# 3,748 and +548 both inside the 90% PI). The +1 median below (535) sits inside
# their 30% CrI, in its lower half, because week 31's flattening is weighted more
# heavily than their smooth-Rt prior allows. Their DEATH forecast is degenerate
# (median 0 at every quantile up to 60%) and is deliberately not used.
WEEKLY_NEW = {
    "Democratic Republic of the Congo": {
        "cases":  {1: 535, 2: 505, 3: 475, 4: 445},
        # deaths = 0.49/0.48/0.47/0.46 x same-week cases. Observed genuine
        # same-week ratios: wk29 0.539, wk30 0.522, wk31 ~0.459. The ratio drifts
        # down as bed capacity rises (941 -> 1,050, occupancy 76.8% -> 67.3%) and
        # the in-care share of deaths grows against the community share.
        # Implied cumulative CFR drifts 44.9% -> 45.8%, converging on
        # epiforecasts' delay-corrected confirmed CFR of 45.0% (90% CrI
        # 37.4-54.7%) and staying below its structural CFR of 48.1%.
        "deaths": {1: 262, 2: 242, 3: 223, 4: 205},
    },
    "Uganda": {
        # Median zero, and now for a stronger reason than last week: the chain is
        # CLOSED, not merely contained. Declared over 28 Jul; last case 21 Jun;
        # last patient discharged 16 Jul; 836 contacts all completed 21-day
        # follow-up; ZERO contacts under monitoring; ZERO patients in isolation;
        # 604 alerts with 98.3% investigated and 2,482 people tested (~99.2%
        # cumulative negativity); no community transmission ever documented.
        # The only live hazard is RE-IMPORTATION, so the upper tails below are
        # driven entirely by that and never collapse to zero.
        "cases":  {1: 0, 2: 0, 3: 0, 4: 0},
        "deaths": {1: 0, 2: 0, 3: 0, 4: 0},
    },
}

# Multiplicative quantile factors on the weekly-new median. +1 is pinned to
# epiforecasts' 90% PI: 535 x (0.45, 2.05) = 241-1,097 against their 233-1,172,
# and the 50% band 423-696 contains their 30% CrI 487-691 as it must.
# Wider than last week at +1 (0.58-1.80 -> 0.45-2.05) because the direction of
# travel is now genuinely ambiguous rather than merely uncertain in magnitude:
# Africa CDC reads the dip as an artefact, epiforecasts and the onset curve read
# it as a real plateau, and that disagreement belongs in the interval, not the
# median. Narrower than last week at +4 (0.20-4.20 -> 0.20-3.80) because a
# plateauing base cannot compound as far.
WEEKLY_FACTORS = {
    1: {"lo90": 0.45, "lo50": 0.79, "hi50": 1.30, "hi90": 2.05},
    2: {"lo90": 0.34, "lo50": 0.71, "hi50": 1.42, "hi90": 2.60},
    3: {"lo90": 0.26, "lo50": 0.64, "hi50": 1.58, "hi90": 3.20},
    4: {"lo90": 0.20, "lo50": 0.58, "hi50": 1.74, "hi90": 3.80},
}

# Factors on the cumulative INCREMENT. Growth-rate errors are correlated across
# weeks, so the increment's relative spread sits between the first and last
# weekly spread rather than averaging down. h=1 must equal WEEKLY_FACTORS[1].
# Cross-check at +4: increment median 1,960 -> cumulative 90% band 4,390-9,682,
# against CDC MMWR's "<10,000 cases by 22 Aug at 94% likelihood if 70% of
# infections are isolated" and ">=20,000 at 65% if only 20%". Current isolation
# performance sits between, so the median lands well inside the favourable
# scenario while hi90 stretches to just under the 10,000 line.
INCREMENT_FACTORS = {
    1: {"lo90": 0.45, "lo50": 0.79, "hi50": 1.30, "hi90": 2.05},
    2: {"lo90": 0.40, "lo50": 0.75, "hi50": 1.34, "hi90": 2.25},
    3: {"lo90": 0.35, "lo50": 0.70, "hi50": 1.44, "hi90": 2.60},
    4: {"lo90": 0.30, "lo50": 0.66, "hi50": 1.54, "hi90": 3.00},
}

# Uganda is a discrete near-zero process; explicit count quantiles.
# Empirically the importation process delivered 15 introductions over ~5 weeks
# (mid-May to 21 Jun) and then ZERO for six weeks once the border closed and the
# Passenger Locator Form regime matured - so weekly P(>=1 importation) is now
# ~0.06-0.07, giving ~0.22 cumulative over four weeks. Since 0.22 < 0.75, the
# 75th percentile of every cumulative-increment cell is 0; since each weekly
# 0.06-0.07 > 0.05, the 95th percentile is >=1. Tighter than last week on the
# residual-undetected-chain component (now 42+ days clear with 0 contacts), but
# the corridor hazard itself is higher because DRC is larger: the
# Ariwara-Aru-Mahagi, Bunia-Tchomia (Lake Albert) and Beni-Kasindi corridors are
# all active, and Ituri's border health zones Aru, Logo, Mahagi and Adja are now
# themselves affected, which was not true in May. All three characterised
# importations evaded point-of-entry screening (chartered flight via Nebbi/Arua,
# boat to Ntoroko, freight crossing during a closure), so PoE interception
# efficacy is set near zero.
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
# CURRENT DRC REGIME: a high-level near-plateau with slight downward drift -
# weekly genuine increments 460 -> 567 -> 540, Rt proxy ~0.95-1.20, notification
# curve flat five weeks. `continued_trend` therefore means that near-flat/gently
# declining regime persisting; `plateau` means it stops drifting down and holds
# level; `peak_decline` means a decisive, sustained downturn well below the
# central path; `reacceleration` means a net upward endpoint.
# peak_decline rises 0.10 -> 0.31, far above last week's 0.05 -> 0.23, because
# epiforecasts' 60% CrI on latest Rt now straddles 1 (0.97-1.28), its fitted
# response multiplier is 0.65-0.79, and Ituri positivity has halved. It is still
# held below a half at +4 because there is no pharmaceutical tool to force a
# turn, North Kivu is accelerating, and the footprint is still expanding.
# reacceleration stays material (0.14 -> 0.11) on North Kivu, the 15% triage
# coverage, the funding gap, and the standing risk that another harmonisation
# batch inflates reported counts.
# Death-side change is held <= case-side at the same horizon: deaths lag cases by
# about a week, so a case-side turn is not yet visible in deaths.
TURNING = {
    "Democratic Republic of the Congo": {
        # (reacceleration, plateau, peak_decline)
        "cases":  {1: (0.14, 0.20, 0.10), 2: (0.13, 0.22, 0.17),
                   3: (0.12, 0.22, 0.24), 4: (0.11, 0.21, 0.31)},
        "deaths": {1: (0.11, 0.16, 0.08), 2: (0.11, 0.19, 0.14),
                   3: (0.10, 0.20, 0.20), 4: (0.10, 0.20, 0.26)},
    },
    "Uganda": {
        # From a CLOSED chain at zero incidence, the live risk is reacceleration
        # via re-importation, and it sits below the cumulative probability of any
        # importation because a single imported case that is detected and isolated
        # leaves incidence back at zero by the horizon endpoint. Lower than last
        # week (0.09 -> 0.17 became 0.05 -> 0.10) because the residual
        # undetected-chain component has largely expired: 42+ days clear, all 836
        # contacts completed follow-up, zero under monitoring, and a formal
        # end-of-outbreak declaration. peak_decline from a zero base is
        # near-vacuous and is held at a small interior value.
        "cases":  {1: (0.05, 0.03, 0.01), 2: (0.07, 0.03, 0.01),
                   3: (0.09, 0.04, 0.01), 4: (0.10, 0.04, 0.01)},
        "deaths": {1: (0.03, 0.02, 0.01), 2: (0.04, 0.02, 0.01),
                   3: (0.05, 0.02, 0.01), 4: (0.05, 0.03, 0.01)},
    },
}

# ------------------------------------------------------------------ spillover
# Cumulative P(>=1 confirmed imported case) and P(>=1 onward generation) by +k.
# STATUS: still ZERO importations into any of the nine, now at ~11.5 weeks,
# confirmed across six independent streams published 31 Jul - 3 Aug (WHO DON614,
# Africa CDC SitRep 76, ECDC page 3 Aug, WHO AFRO SitRep 11, US CDC 31 Jul, NICD).
# Extra-African exports total THREE, not four: France 1 (confirmed 24 Jun,
# discharged 4 Jul, recovered, zero secondary cases) and Germany 2 medevacs - last
# week's run double-counted, because "the US citizen who tested positive in DRC on
# 10 Jul" IS the second Germany medevac. There was additionally a UAE TRANSIT
# event (Congolese national DRC->Uganda->UAE->Uganda, confirmed in Uganda, no
# recognised symptoms in transit, no secondary cases) which last week missed.
#
# GEOGRAPHY, materially re-read this week:
#  * Ituri's border health zones ARE NOW AFFECTED - Aru (since ~31 May), Logo,
#    Mahagi and Adja (12-19 Jul). Aru territory abuts BOTH Uganda and South Sudan;
#    Mahagi sits on the Mahagi-Goli-Paidha corridor. This is the single largest
#    upward revision, and it was not true in May.
#  * CORRECTION: Haut-Uele's affected zones are Isiro, Wamba, Pawa, Boma Mangbetu
#    and Rungu - southern/central, NOT the South Sudan border strip. Last week's
#    "Haut-Uele's entire northern edge is the South Sudan border (Aba/Faradje/
#    Dungu axis)" is unsupported and is retracted. The spread vector is westward
#    out of Ituri, not northward. This pulls South Sudan DOWN.
#  * CORRECTION: Goma health zone IS an affected zone (55 days silent as of
#    19 Jul), and the Goma-Rubavu crossing REOPENED in late June. Last week's
#    "250-350 km north of Goma" understated Rwanda adjacency. Rwanda revised UP.
#  * CORRECTION: Tshopo is not "westward spread toward Kisangani" - it IS
#    Kisangani, four urban health zones (Makiso, Kabondo, Mangobo, Lubunga) plus
#    Wanie-Rukula, in DRC's third city with river and air links to Kinshasa.
#  * South Kivu remains 1 of 34 zones (Miti-Murhesa), ~60 days silent.
#  * No confirmed case in Bas-Uele or Mongala, so the CAR direction stays
#    model-inferred only.
#
# TWO OPPOSING ANCHORS, and the tension between them is the whole problem:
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
#    pattern exactly, but faster.
#
# MODELS. Chamla et al. (Lancet Infect Dis, 25 Jun, WHO AFRO) - NOT McCabe et al.,
# which last week mis-attributed - give 12-week importation probabilities over
# 18 May - 10 Aug: Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6%, Burundi 2.0%;
# six of the nine were not modelled at all. Scored six days before that window
# closes: Uganda realised, South Sudan/Rwanda/Burundi not. A roughly uniform
# hazard would have realised South Sudan by now, so its four-week figure is placed
# far below the model's implied ~32%, while still ranking first.
# NEW this week - Fanelli et al. (medRxiv, 27 Jul; Africa CDC/INRB/Sorbonne-INSERM)
# is the first Africa-wide model covering all nine. It ranks South Sudan FIRST in
# Africa for importation risk, then Rwanda and Kenya; classifies every DRC/Uganda
# land neighbour high-risk EXCEPT the Republic of the Congo (low, "because the
# currently affected areas are geographically distant from its borders"); finds
# neighbours carry 85% of continental importation risk and land mobility 95% of
# cross-border movement; and reports that readiness is statistically UNCORRELATED
# with importation risk (Spearman r=0.15, p=0.31), which is why South Sudan,
# Burundi and CAR matter more than their raw ranks imply. It publishes quartiles
# and rankings only - no per-country probabilities - so it informs the ORDERING
# here, not the levels.
# CORRECTION: last week's "South Sudan has deficits across all five WHO
# preparedness domains" is stale. WHO reports South Sudan readiness 29% (May) ->
# 45% (Jun) -> 65% (Jul) across four named domains. Pulls South Sudan DOWN.
# Control capacity modulates the conditional onward risk: Rwanda (2024 Marburg,
# 66 cases, contained ~12 weeks, zero exportation), Tanzania (2023 and 2025
# Marburg, both contained, zero exportation) and Kenya (119 alerts, 122 samples,
# all negative; >199,000 travellers screened at 15 PoEs) detect fast. South Sudan
# (13 suspected, all negative; border deliberately OPEN; ~390,000 screened;
# surveillance in 15 border counties) and CAR - for which no country-specific
# preparedness reporting of any kind could be found - carry the weakest
# conditional containment.
# WHO's operative Rapid Risk Assessment is still v3 (6 Jun) - no v4 exists - and
# rates DRC very high, Uganda high, neighbouring countries HIGH, global low.
# WHO priority 1 = South Sudan, Burundi, Rwanda. Africa CDC's PHECS high-risk list
# is all nine neighbours plus Ethiopia. An updated RRA is in preparation ahead of
# the IHR Emergency Committee on 18 Aug 2026.
# Rare events, kept interior; non-decreasing; local <= imported with a
# generation-time lag so local sits well below imported at +1.
SPREAD = {
    #                            imported_case                  local_transmission
    "South Sudan":              ({1: .04, 2: .07, 3: .10, 4: .13},
                                 {1: .02, 2: .04, 3: .06, 4: .08}),
    "Rwanda":                   ({1: .02, 2: .03, 3: .05, 4: .06},
                                 {1: .01, 2: .02, 3: .03, 4: .03}),
    "Kenya":                    ({1: .01, 2: .02, 3: .03, 4: .04},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Burundi":                  ({1: .01, 2: .02, 3: .02, 4: .03},
                                 {1: .01, 2: .01, 3: .02, 4: .02}),
    "Tanzania":                 ({1: .01, 2: .01, 3: .02, 4: .02},
                                 {1: .01, 2: .01, 3: .01, 4: .01}),
    "Central African Republic": ({1: .01, 2: .01, 3: .01, 4: .02},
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
# THE CRUX THIS WEEK. observed CFR = true_CFR x (rr_deaths / rr_cases), and the
# observed crude CFR is 44.9%. Two credible true-CFR anchors point opposite ways:
#   * epiforecasts' structural (infection) CFR 48.1% (90% CrI 36.9-59.2%) implies
#     rr_deaths/rr_cases = 0.93, i.e. deaths reported LESS completely than cases.
#   * The historical BDBV band of 25-40% implies the ratio is 1.25, i.e. deaths
#     reported MORE completely - which is what last week's run assumed.
# Resolution adopted: choose the rates so the implied true CFR lands in the
# OVERLAP of the two constraints, ~37-40%.
#   rr_cases  0.46 -> true cases  3,802/0.46 = 8,265
#   rr_deaths 0.55 -> true deaths 1,707/0.55 = 3,104
#   implied true CFR 37.6% - inside the historical band AND inside epiforecasts'
#   structural 90% CrI simultaneously. That is a genuinely independent check on
#   two separately derived rates, and it is the reason for these medians.
#
# DRC cases 0.46 (up from 0.42 last week). Signals:
#  * epiforecasts (data to 1 Aug): cumulative infections 5,702-11,219 (90% CrI),
#    median ~7,400, against 3,748 confirmed - "roughly 1.5-3.0x as many
#    infections"; implied ascertainment 33-66% (90%), ~47-54% (30%). This is LESS
#    multiplicative underascertainment than their 17 Jul fit (1.8-3.5x): the
#    confirmed count grew faster than the inferred infection count.
#  * CAVEAT CARRIED: their joint posterior sits BELOW every single-stream fit
#    (confirmed alone 28,279-101,928; suspected 20,511-70,518; deaths
#    16,944-65,293; beds 6,910-25,317), and the authors concede the streams may
#    not be mutually consistent. So 1.5-3.0x is plausibly a LOWER bound on
#    underascertainment, which is why the median sits below their ~0.51 implied
#    ascertainment and the lo90 reaches 0.29.
#  * WHO Health Emergencies ED Ihekweazu, 14 Jul: the true scale is "at least two
#    to four times the number of cases that we have found" -> 0.25-0.50.
#    Tedros, late Jul: the true count could be more than double.
#  * Ascertainment IS improving: 19 labs operational, decentralised RadiOne
#    testing, Ituri positivity 37.9-63.3% -> 23-25%, cases traced to a known
#    contact ~20% -> 42.3%, contact follow-up 78.2% -> 80.1%.
#  * But under-detection persists: positivity is still >2x the 10% adequacy
#    threshold and Africa CDC states plainly that it "signals continued
#    under-detection"; follow-up is 80% against a >=95% target; 57.7% of cases
#    still arise outside any known contact list; functional triage 15%.
#  * Cryptic phase: tMRCA 15-22 Mar (epiforecasts) / 18 Mar (Volz et al.),
#    index onset 25 Apr, confirmation 14-15 May. Never fully ascertained.
#  * Historical BDBV precedent: the 2007-08 Uganda outbreak's 56 lab-confirmed
#    cases were only ~38% of its 149 eventual total.
#  * No serosurvey exists - verified absent across EuropePMC, medRxiv/bioRxiv,
#    Research Square, and WHO/Africa CDC/ECDC reporting. A Zaire-ebolavirus
#    seroprevalence prior was deliberately NOT substituted.
# DRC deaths 0.55. epiforecasts death_ascertainment 0.776-0.954 (90% CrI) - deaths
#  are actively hunted through the alert and post-mortem-swab channel, and the
#  community-death route is DRC's dominant detection mechanism - but
#  death_confirmation is only 0.280-0.578, and most deaths never pass through a
#  designated facility. Better captured than cases, far from complete.
#  NB last week cited "92.3% of deaths in the community or before admission"
#  (SitRep 09, 397/430 to 5 Jul). That is NOT comparable with SitRep 10/11's
#  59.4%/62.8%/65.4% "outside designated treatment centres" - ~30% of the latter
#  occur in non-designated health facilities. The two definitions must not be
#  chained; both are quoted here with their own wording.
# Uganda 0.87 / 0.915, nudged up from 0.85/0.90: the entire outbreak has now been
#  retrospectively reviewed for the end-of-outbreak declaration - 604 alerts with
#  98.3% investigated, 2,482 people tested at ~99.2% cumulative negativity, 836
#  contacts all completing 21-day follow-up, testing decentralised to six regional
#  labs with results "in hours instead of days", nationwide non-trauma-death
#  surveillance, and Uganda exporting four labs and 50 staff INTO eastern DRC.
#  Still discounted from 1.0 for possible unrecognised mild importations across
#  informal crossings and because n=20 gives no power to detect a missed chain.
#  epiforecasts' Uganda reporting posterior (0.478-0.945 at 90%) is consistent.
#  The DRC-vs-Uganda CFR gap - 44.9% vs 10.0%, same virus, same weeks - remains
#  the cleanest single demonstration that DRC's series is skewed toward severe and
#  fatal presentations: Uganda found cases before death, DRC increasingly at it.
# The spec's "Uganda <= DRC" is read as a constraint on UNDERREPORTING: Uganda's
#  underreporting_rate <= DRC's, hence its reporting_rate >=. The reverse reading
#  would assert that Kampala detects BDBV less completely than conflict-affected
#  Ituri, which every indicator contradicts.
REPORTING_RATE = {
    "Democratic Republic of the Congo": {
        # (lo90, lo50, median, hi50, hi90)
        "cases":  (0.290, 0.395, 0.460, 0.530, 0.660),
        "deaths": (0.340, 0.480, 0.550, 0.630, 0.780),
    },
    "Uganda": {
        "cases":  (0.680, 0.810, 0.870, 0.920, 0.965),
        "deaths": (0.720, 0.870, 0.915, 0.955, 0.985),
    },
}

# ------------------------------------------------------------- late reporting
# Fraction of the cohort week's eventual notified total already reported after k
# further weeks. MEASURED from WHO AFRO Figure 1 (confirmed cases by
# epidemiological week of notification), which carries the note "the shaded grey
# area for the most recent epidemiological week represents incomplete data due to
# reporting delays". Because the same epi week reappears in successive sitreps,
# its backfill can be read directly. Measured across SitReps 09/10/11:
#   week   own cut-off   +1 wk    +2 wk    +3 wk    +4 wk
#    28       53.4%      95.4%    100%       -        -
#    29       89.4%      100%       -        -        -
#    27         -        92.1%    97.0%    100%       -
#    26         -          -      96.4%    97.3%    100%
#    25         -          -        -      98.5%    99.4%
# THIS SUPERSEDES LAST WEEK'S PROFILE. First-snapshot completeness is NOT the
# 56-69% used last week: it was 53% for week 28 but 89% for week 29 - wildly
# variable week to week. Combining with last week's WK26 66% and WK27 69% gives a
# first-snapshot set of {0.66, 0.69, 0.54, 0.89}, mean ~0.695, hence trunc[0]=0.70
# with a deliberately wide band. Completeness at +1 week is 92-95%, not ~97%, and
# weeks keep accruing +2-3% out to +3/+4 rather than closing by +2 - so the tail
# below is longer than last week's.
# CAVEAT: these are pixel measurements of bar charts (+-3 cases); WHO publishes no
# values. Week 29's apparent 89.4% is also confounded by the 22 July batch, which
# inflated its denominator. Week 30's eventual total is unknown until SitRep 12.
# Corroborating delay measure: ~65% of cases are reported within 7 days of onset,
# median onset-to-report ~5-6 days.
# Deaths remain a STRUCTURAL PRIOR, flagged as such: WHO publishes no
# deaths-by-notification-week curve, so it cannot be measured the same way.
# Confirmed-death reporting inherits the case delay PLUS a post-mortem
# confirmation step, and death-side harmonisation notes appeared on four of the
# seven days of week 31 - so deaths are truncated somewhat more than cases.
# Uganda's cohort week contains ZERO incidence, so its profile is the structural
# truncation that would apply to a case arising now (fast, given results "in
# hours" from six regional labs), not an observed shortfall.
# The profile is not taken to 1.000 by +4: measured drift for weeks >=3 back is
# +-1-3% and occasionally NEGATIVE via discards - week 31 already shows a net -4
# case reclassification in North Kivu, and Ituri's frontline-worker cumulative
# actually FELL 142 -> 140, which INSP itself flags as breaching non-regression.
TRUNC_PROFILE = {
    "Democratic Republic of the Congo": {
        # index 0 = as reported now; 1..4 = after k further weeks
        "cases":  {0: 0.700, 1: 0.940, 2: 0.978, 3: 0.990, 4: 0.996},
        "deaths": {0: 0.640, 1: 0.905, 2: 0.962, 3: 0.982, 4: 0.992},
    },
    "Uganda": {
        "cases":  {0: 0.900, 1: 0.975, 2: 0.992, 3: 0.997, 4: 0.999},
        "deaths": {0: 0.930, 1: 0.982, 2: 0.994, 3: 0.997, 4: 0.999},
    },
}

# Wider than last week throughout, because the measured first-snapshot spread is
# now 0.54-0.89 on a central 0.70 (against 0.56-0.69 on 0.64), and that
# compounds with the reporting-rate uncertainty.
LATE_FACTORS = {
    "u0":    {"lo90": 0.68, "lo50": 0.87, "hi50": 1.11, "hi90": 1.25},
    "late":  {1: {"lo90": 0.36, "lo50": 0.69, "hi50": 1.36, "hi90": 1.95},
              2: {"lo90": 0.28, "lo50": 0.62, "hi50": 1.46, "hi90": 2.30},
              3: {"lo90": 0.24, "lo50": 0.58, "hi50": 1.54, "hi90": 2.55},
              4: {"lo90": 0.20, "lo50": 0.54, "hi50": 1.62, "hi90": 2.80}},
    "still": {1: {"lo90": 0.68, "lo50": 0.87, "hi50": 1.12, "hi90": 1.28},
              2: {"lo90": 0.67, "lo50": 0.86, "hi50": 1.13, "hi90": 1.30},
              3: {"lo90": 0.66, "lo50": 0.86, "hi50": 1.14, "hi90": 1.31},
              4: {"lo90": 0.66, "lo50": 0.85, "hi50": 1.14, "hi90": 1.32}},
}

CFR_BANDS = {
    "Democratic Republic of the Congo": (0.30, 0.60),
    "Uganda": (0.05, 0.35),
}
