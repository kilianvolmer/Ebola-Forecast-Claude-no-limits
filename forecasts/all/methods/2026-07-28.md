# BDBV 2026 outbreak forecasts — methods and evidence

**Forecast date:** 2026-07-28 · **Anchor:** 2026-07-26 · **Pathogen:** Bundibugyo virus (BDBV), *Orthoebolavirus bundibugyoense*

Five deliverables under `forecasts/all/<category>/2026-07-28_full.csv`. Regenerate with
`python3 scripts/build_forecasts.py`; check every structural and coherence constraint with
`python3 scripts/validate_forecasts.py` (exits non-zero on any violation).

---

## 1. Shared frame (derived once, identical across all CSVs)

| Field | Value | Basis |
|---|---|---|
| `forecast_date` | 2026-07-28 | run context |
| `anchor_date` | 2026-07-26 | end of the most recent reporting week (ISO epi week 30, Mon 20 – Sun 26 Jul) |
| `current_week_ending` | 2026-07-26 | most recent reporting week |
| `horizon_date` +1..+4 | 2026-08-02, -08-09, -08-16, -08-23 | next four Sunday week-endings on/after `forecast_date` |
| `days_from_anchor` | 7, 14, 21, 28 | |

**Reporting calendar — verified, not assumed.** ISO weeks, Monday–Sunday, week ending Sunday.
Three independent confirmations in primary sources: (a) WHO AFRO SitRep 10 refers to *"the most
recent reporting week (13 – 19 July 2026)"* — Monday to Sunday; (b) every WHO AFRO weekly
sitrep from #02 onward carries a Sunday data cut-off; (c) SitRep 10 plots *"epidemiological
weeks 18 – 29, 2026"* and 19 Jul 2026 is exactly ISO week 29.

> **Calendar trap avoided.** ECDC's weekly Communicable Disease Threats Report uses a
> *Saturday–Friday* "week 30" (18–24 Jul), which overlaps WHO/DRC's week 30 (20–26 Jul) by only
> five days. All week arithmetic here uses the WHO/DRC convention.

**Affected set = DRC + Uganda.** Medevac-only recovered cases are excluded per spec: France (1,
confirmed 24 Jun, recovered, and notably **zero** secondary cases among five quarantined flight
contacts), Germany (2 humanitarian workers evacuated 18 May and 13 Jul), and the US citizen who
tested positive in DRC on 10 Jul.

Uganda is *contained but not closed*, so it stays in: last case 21 Jun, last patient discharged
16 Jul, 836 contacts all completed 21-day follow-up, **zero** contacts currently under
follow-up, and no community transmission ever documented. The 42-day countdown began 16 Jul and
runs to roughly **27 Aug — two days after the +4 horizon**, so Uganda cannot exit the affected
set inside this window.

**Neighbour set (9).** Republic of the Congo, Central African Republic, South Sudan, Rwanda,
Burundi, Tanzania, Zambia, Angola, Kenya.

**Anchors.**

| Country | Cum. cases | Cum. deaths | Crude CFR | Source |
|---|---|---|---|---|
| DRC | 3,200 | 1,405 | 43.9% | DRC INSP/COUSP daily SitRep N°072/MVB (data 25 Jul, published 26 Jul), quoted verbatim by ECDC (page updated 27 Jul 15:00) |
| Uganda | 20 | 2 | 10.0% | WHO AFRO Weekly External SitRep 10 (data as of 19 Jul); unchanged in ECDC's 27 Jul update |

DRC province sums check exactly: Ituri 2,848/1,184 + North Kivu 306/196 + Haut-Uélé 38/20 +
Tshopo 5/4 + South Kivu 3/1 = 3,200/1,405. 48 of 140 health zones affected across 5 provinces
(47 with active transmission); 571 recovered; 773 in isolation; contact follow-up 77.8%
(12,010/15,440); 340 suspected cases pending.

Two definitional points: **DRC has reported no probable cases at any point**, so confirmed =
confirmed+probable for DRC. Uganda additionally has 1 probable case and 1 probable death (21/3
on a confirmed+probable basis); the confirmed-only series is used for consistency with DRC.

The anchor is **not** nowcast upward for right-truncation — truncation is expressed separately
in deliverable 5, keeping the two concerns cleanly separated. The DRC figure is dated 25 Jul but
used as the 26 Jul week-ending value; that ~1-day gap sits well inside the truncation carried in
deliverable 5.

**Source hierarchy.** DRC figures originate in a *daily* national SitRep from INSP/COUSP-RDC,
each carrying both a *date de rapportage* (data cut-off) and a *date de publication* one day
later. WHO AFRO's weekly sitreps take the INSP figure for the Sunday cut-off. There is **one
series, not two** — verified field-by-field (INSP N°066 for 19 Jul is identical to WHO AFRO
SitRep 10). Almost every apparently conflicting figure in circulation is this one-day
publication lag, or a global total quoted as a DRC total.

---

## 2. Epicurve reconstruction

Authoritative Sunday series from WHO AFRO Weekly External Situation Reports #02–#10. Weekly-new
is the **cumulative increment** — all cases newly *reported* that week — which is the correct
target for a reported-cumulative forecast, since it already embeds routine backfill of earlier
weeks.

| Epi wk | Week ending | Cum. cases | Cum. deaths | CFR | New cases | New deaths |
|---|---|---|---|---|---|---|
| 22 | 2026-05-31 | 321 | 48 | 15.0% | 216 | 38 |
| 23 | 2026-06-07 | 550 | 101 | 18.4% | 229 | 53 |
| 24 | 2026-06-14 | 808 | 192 | 23.8% | 258 | 91 |
| 25 | 2026-06-21 | 1,048 | 267 | 25.5% | 240 | 75 |
| 26 | 2026-06-28 | 1,307 | 377 | 28.8% | 259 | 110 |
| 27 | 2026-07-05 | 1,624 | 521 | 32.1% | 317 | 144 |
| 28 | 2026-07-12 | 1,963 | 719 | 36.6% | 339 | 198 |
| 29 | 2026-07-19 | 2,423 | 967 | 39.9% | 460 | 248 |
| 30 | 2026-07-26 | 3,200 | 1,405 | 43.9% | **777 ⚠** | **438 ⚠** |

Two breaks in the series are respected rather than smoothed over:

**(a) The 31 May case-definition break.** SitReps 01–02 headlined *suspected* cases, peaking at
1,077 suspected / 246 suspected deaths on 26 May. From SitRep 03, negatives were discarded and
only confirmed cases counted. Pre-31-May counts are not comparable with anything after, so the
series is not chained across that point.

**(b) ⚠ The week-30 increment is contaminated — and this is the single most important artifact.**
INSP SitRep N°069 prints its headline figures as `2 905*` / `1 269*`, footnoted:

> *"Harmonisation de données avec les provinces de l'Ituri et du Nord-Kivu … Les augmentations
> importantes observées dans les cumuls résultent principalement de l'intégration des bases
> provinciales harmonisées et ne reflètent pas uniquement les nouvelles notifications des
> dernières 24 heures."*

Quantified from the daily series (20–25 Jul: +50, +63, +97, +68, +102, +125), reported daily-new
totals **505 cases / 264 deaths** over six days, while the cumulative moved **+777 / +438**. The
residual **+272 cases and +174 deaths — 35% of the apparent case rise and 40% of the deaths — is
retrospective database reconciliation, not incidence.** Every other day in the week reconciles
exactly. The harmonisation was also bidirectional at health-zone level (Bunia deaths fell
211→175 while Rwampara rose 133→231), confirming it was a reallocation exercise.

Adding an estimated Sunday 26 Jul (~115 cases / ~50 deaths, from the rising within-week trend)
gives a genuine week-30 increment of **~620 cases / ~314 deaths**. That, not 777, is the
forecast base.

**Growth on the de-contaminated series** (259, 317, 339, 460, 620): step ratios 1.22, 1.07,
1.36, 1.35; four-step geometric mean **1.244/week**, doubling ≈ 3.2 weeks.

Independent estimates of current growth **do not agree**, and that disagreement is carried in
interval width rather than hidden in the median:

| Estimate | Source | Implied weekly growth |
|---|---|---|
| 2.3%/day (95% CI 2.0–2.5%), doubling ~30.5 d | WHO AFRO SitRep 09 log-linear fit | ~1.17 |
| Rt 1.11–1.28 (30% CrI), 1.03–1.39 (60%), **0.83–1.69 (90%)**; doubling ~24 d | epiforecasts.io Bayesian renewal model, data to 17 Jul | ~1.21 |
| Doubling 11.7 d early; 15–24 d on reanalysis | Genomic, 139 genomes (virological.org) | — |
| ~1.125/week (doubling ~41 d) | Incidence log-linear, wk24–29 | ~1.13 |
| Cumulative differencing | This reconstruction | ~1.24 |

Honest range for current doubling time: **~20–40 days; Rt most likely 1.05–1.40.** Note that
epiforecasts' 90% CrI already admits Rt < 1, so a genuine turn is not excluded — which is why
`peak_decline` rises steeply across horizons in §4.

**Right-truncation is explicit in the source.** Every WHO AFRO epi curve carries: *"the shaded
grey area for the most recent epidemiological week represents incomplete data due to reporting
delays."* Separately, 27% of confirmed cases lacked a usable report date (SitRep 05) and 44%
lacked an onset date (SitRep 03), so onset- and report-based curves rest on biased subsets;
WHO abandoned onset-based curves from SitRep 07 onward.

---

## 3. Numbers — central path

Growth decays 1.24 → 1.17 → 1.11 → 1.06 on the ~620/week base. Response capacity is genuinely
scaling — labs 1 → 18, contact follow-up 21% → ~80%, cases-found-via-contacts 0 → 32.4%, and
epiforecasts fits an intervention effect of Rt × 0.66–0.78 — but five headwinds argue against a
turn inside the window:

1. **No pharmaceutical control exists.** No licensed vaccine or therapeutic protects against
   BDBV. Ervebo/rVSV-ZEBOV is Zaire-specific; WHO advised against its use here on 28 May citing
   inconclusive cross-protection, and SAGE will not revisit until **October 2026**.
   rVSVΔG-BDBV-GP — the one candidate with 100% NHP protection — has, in WHO/CEPI's words, *"no
   clinical grade vaccine or current manufacturer."* The PARTNERS (MBP134, remdesivir) and
   EBO-PEP (obeldesivir) trials are enrolling, but they can only reduce CFR among treated
   patients, not incidence. Ring vaccination — the decisive tool in Kivu 2018-20 — is
   unavailable. Per spec, no pharmaceutical-driven decline is assumed.
2. **Surveillance is losing the chains.** ~80% of new cases now arise *outside* known contact
   lists (WHO, 21 Jul); only 32.4% of cases cumulatively were found via contact follow-up.
3. **Geographic expansion continues.** 13 → 48 health zones and 1 → 5 provinces since 24 May,
   with newly affected areas starting at low ascertainment (Haut-Uélé follow-up 52.3%, Tshopo
   50.0%). WHO notes *"continued westward and northward expansion"* within Ituri, and the
   fastest-growing zone (Nizi, +173 cases in 21 days) hosts several IDP camps.
4. **Treatment capacity is saturated.** 841 beds with 773 occupied (87.3%); *"ETC saturation
   continued to delay the timely isolation of suspect cases."*
5. **Conflict and funding.** CODECO/FRPI/ADF activity, safe-burial teams attacked (Katana 4 Jun,
   Mongbwalu 17 Jun), WHO at ~40% of its $115m appeal, pledges cut $500m → $290m in one week.

No turning point is imposed on the central path, because §4 puts `peak_decline` at only
0.05–0.23 for DRC cases across +1..+4 — the evidence does not support a median that peaks and
declines inside the window.

| Horizon | DRC new cases | DRC new deaths | DRC cum. cases | DRC cum. deaths | Implied cum. CFR |
|---|---|---|---|---|---|
| +1 | 770 | 400 | 3,970 | 1,805 | 45.5% |
| +2 | 900 | 460 | 4,870 | 2,265 | 46.5% |
| +3 | 1,000 | 500 | 5,870 | 2,765 | 47.1% |
| +4 | 1,060 | 520 | 6,930 | 3,285 | 47.4% |

Deaths are set at 0.52 / 0.51 / 0.50 / 0.49 × same-week cases. The observed same-week ratio runs
0.425, 0.454, 0.584, 0.539, 0.506 — it exceeds the cumulative CFR because retrospectively
confirmed community deaths enter as case *and* death in the same week. The implied cumulative
CFR drifts 43.9% → 47.4%, inside epiforecasts' delay-corrected confirmed CFR of **46.3%
(90% CrI 36.7–58.9%)** and below its structural infection CFR of 49.5%. The validator confirms
the implied CFR stays within 0.449–0.492 at *every matched quantile*, not just the median.

**Cross-check against published scenarios.** CDC MMWR scenario modelling put ≥20,000 cases by
22 Aug at 65% likelihood if only 20% of infections are isolated, but <10,000 at 94% likelihood
if 70% are isolated. Current isolation performance sits between, so the median (6,930) lands
near the optimistic scenario while the upper tail is deliberately stretched to cover the
pessimistic one (cumulative hi90 at +4 = 17,374). The Lancet ensemble's high scenario
(>66,000 by September) justifies the heavy right skew.

**Uganda** medians are zero at all horizons. The forecast-relevant hazard is *re-importation*,
not continuation. All three introductions were mobility events: road via Nebbi/Arua plus a
chartered flight to Entebbe; boat across Lake Albert to Ntoroko then bus to Kampala; and a
freight-route truck driver on 21 Jun — **a month after the border closure**. DRC is now ~3×
larger than at Uganda's first importation, and point-of-entry screening caught **zero of the 14
realized importations** despite >157,000 travellers screened. So upper bounds stay strictly
positive and widen with horizon; a ~0 median is never given a zero upper bound. Uganda's 10% CFR
reflects early detection and good supportive care in Kampala, not a different pathogen.

**Intervals.** 50% = 25th/75th, 90% = 5th/95th, ascending, widening with horizon, deliberately
right-skewed (epidemic-size distributions in an expanding phase have long upper tails).
Cumulative bands are built on the cumulative *increment* and added to the anchor, so
cumulative ≥ anchor holds at every quantile by construction; at +1 the increment factors equal
the week-1 factors exactly. Uganda uses explicit count quantiles, since a near-zero discrete
process cannot be scaled multiplicatively.

---

## 4. Turning points

Regimes are classified by the **net** change at the end of +k versus now (endpoint, not the
extreme touched; up-then-down counts as plateau). Current DRC regime: sustained growth ~24%/week
on the de-contaminated increment series, with the last two steps running hotter (1.36×, 1.35×),
Rt proxy ~1.05–1.40. Current Uganda regime: zero reported incidence, chain closed, day ~12 of 42.

`continued_trend + any_substantial_change = 1` and
`any_substantial_change = plateau + peak_decline + reacceleration`, both enforced in the
validator. Probabilities are point-in-time, so they need not be monotone across horizons.
Death-side change is held ≤ case-side at the same horizon, because deaths lag cases by about a
week and a case-side turn is not yet visible in deaths.

`peak_decline` is held low at +1 (0.05) — a net peak-and-sustained-decline one week out would
require the response to bite essentially immediately, with no vaccine to do it — but rises to
0.23 by +4, because epiforecasts' 90% CrI on latest Rt already admits Rt < 1 and its fitted
intervention effect is real. DRC cases move from 0.35 to 0.59 `any_substantial_change` across
+1..+4, with mass shifting from plateau toward peak_decline.

For Uganda the live risk is `reacceleration` via re-importation (0.09 → 0.17). This sits *below*
the cumulative probability of any importation, because a single imported case that is detected
and isolated leaves incidence back at zero by the horizon endpoint. From a zero base
`peak_decline` is near-vacuous and is held at a small interior value.

---

## 5. Spillover

Cumulative probabilities over +1..+4, non-decreasing, with `local_transmission ≤ imported_case`
and `ANY_NEIGHBOUR = 1 − ∏(1 − pᵢ)` bounded by `maxᵢ pᵢ ≤ ANY ≤ Σᵢ pᵢ`.

Calibration rests on two opposing anchors, and the tension between them is the whole problem:

- **The realized DRC→Uganda precedent (raises risk).** BDBV reached Uganda *before* the DRC
  outbreak was confirmed — index case admitted in Kampala 11 May, died 14 May, sequenced 15 May
  — and produced 15 travel-associated importations plus 5 locally acquired cases. Export
  propensity is high, and importation did seed onward generations. But **every event was a
  destination-specific medical-referral journey to Kampala's private hospitals** (Kibuli,
  Nakasero); two involved a chartered flight and a long-distance bus and bypassed the main
  Mpondwe/Kasindi trade crossing entirely. That mechanism is not diffusive border spread, and
  Juba, Kigali, Bujumbura, Bangui, Lusaka and Luanda offer no analogous pull. Nairobi partly does.
- **The structural base rate (lowers risk).** Across 17 DRC Ebola outbreaks in 50 years, DRC has
  exported a confirmed case to a land neighbour in exactly **two** outbreaks — 2019 and 2026 —
  and both times the recipient was Uganda, and only Uganda. Kivu 2018-20 ran 3,470 cases over 22
  months bordering Uganda, Rwanda, South Sudan and Burundi, *including a confirmed case in Goma
  itself*, and still recorded **zero** importations into Rwanda, South Sudan, Burundi or
  Tanzania. In the current outbreak, ~10.5 weeks have passed with zero importation into any of
  the nine.

Geography sets the ranking. Ituri (epicentre) borders South Sudan and Uganda, and **newly
affected Haut-Uélé's entire northern edge is the South Sudan border** (Aba/Faradje/Dungu axis)
— the single most material change in spillover geography, and why South Sudan leads by a wide
margin. North Kivu borders Rwanda and Uganda, but its cases sit on the Beni–Butembo axis
250–350 km north of Goma; South Kivu borders Rwanda and Burundi with 3 cases in 1 of 34 health
zones. Tshopo cases signal westward spread toward the Kisangani river/air hub. RoC, CAR, Angola
and Zambia border DRC thousands of km from the affected provinces. Kenya has no DRC border but
adjoins Uganda and is the regional air and private-referral hub.

Control capacity modulates the *conditional* onward risk: Rwanda (2024 Marburg — 66 cases,
predominantly nosocomial in Kigali, contained in ~12 weeks, zero exportation), Tanzania (2023
and 2025 Marburg, both contained, zero exportation) and Kenya (119 alerts and 122 samples worked
up, all negative) detect and contain fast. South Sudan has *"deficits across all five WHO
preparedness domains"* and CAR the weakest laboratory capacity of the nine — so South Sudan
carries both the highest importation risk and the highest conditional onward risk.

| Neighbour | imported +1→+4 | local +1→+4 |
|---|---|---|
| South Sudan | 0.04 → 0.12 | 0.02 → 0.09 |
| Rwanda | 0.01 → 0.04 | 0.01 → 0.02 |
| Kenya | 0.01 → 0.04 | 0.01 → 0.03 |
| Burundi | 0.01 → 0.03 | 0.01 → 0.02 |
| Tanzania | 0.01 → 0.02 | 0.01 → 0.01 |
| Central African Republic | 0.01 → 0.01 | 0.01 → 0.01 |
| Republic of the Congo | 0.01 → 0.01 | 0.01 → 0.01 |
| Zambia | 0.01 → 0.01 | 0.01 → 0.01 |
| Angola | 0.01 → 0.01 | 0.01 → 0.01 |
| **ANY_NEIGHBOUR** | **0.11 → 0.26** | **0.10 → 0.19** |

WHO's operative Rapid Risk Assessment (v3, 6 Jun — **not updated since**, so it predates both
Haut-Uélé's involvement and Uganda's containment) rates DRC *very high*, Uganda *high*,
neighbouring countries *high*, and global *low*. WHO priority 1b = South Sudan, Burundi, Rwanda;
priority 2 = the rest.

**Departure from the published model, stated plainly.** The June 2026 *Lancet Infect Dis*
spillover model gave 12-week importation probabilities of South Sudan 69.3%, Rwanda 8.6%,
Burundi 2.0%. We are seven weeks into that window with zero importations, where a roughly
uniform hazard would have realized ~40% already. Its daily-hazard/gravity structure treats
spillover as diffusive across border adjacency weighted by mobility, but the 14 realized
importations were not diffusive. South Sudan is therefore placed well below the model's implied
~32% over four weeks, while still ranking first. Six of the nine (Kenya, Tanzania, Zambia,
Angola, RoC, CAR) were not modelled at all and are structural priors from geography and base
rates, not evidence of specific current risk.

**Known granularity artifact.** The 2-decimal requirement combined with "keep interior" imposes
a 0.01 floor per country. With nine neighbours that alone forces `ANY_NEIGHBOUR ≥ 0.086`, so the
`local_transmission` +1 value of 0.10 sits essentially at that floor and should be read as "as
close to negligible as this format allows" rather than a genuine 10% belief.

---

## 6. Underreporting (present-state nowcast)

One reporting-rate distribution per country × metric; `underreporting_rate = 1 − reporting_rate`
and `underreporting_factor = 1 / reporting_rate` are exact transforms of the *same* quantiles.
Both transforms are monotone decreasing, so the quantiles flip — the 5th percentile of the
reporting rate becomes the 95th of the factor. The validator checks this explicitly.

| Country | Metric | reporting_rate (median, 90% CI) | underreporting_factor median |
|---|---|---|---|
| DRC | cases | 0.420 (0.270–0.630) | 2.38× |
| DRC | deaths | 0.550 (0.340–0.800) | 1.82× |
| Uganda | cases | 0.850 (0.650–0.960) | 1.18× |
| Uganda | deaths | 0.900 (0.700–0.985) | 1.11× |

**DRC cases — signals triangulated:**

- **Formal model.** epiforecasts.io joint Bayesian renewal model (data to 17 Jul): 4,065–7,935
  cumulative infections (90% CrI), median ~5,300, against 2,267 confirmed — *"roughly 1.8–3.5×
  as many infections"*; ascertainment 29–56%, central ~43%.
- **WHO's own statements.** Health Emergencies Executive Director Ihekweazu, 14 Jul: *"the scale
  of the outbreak is at least 2–4 times the number of cases we are finding"* → 25–50%. Tedros,
  25 Jul: the true count may be double.
- **Independent methods.** McCabe et al. (*Lancet Infect Dis*) reached the same conclusion via
  CFR back-calculation and a population-movement/exported-case method.
- **Surveillance blindness.** ~80% of new cases arise outside known contact lists (WHO, 21 Jul);
  only 32.4% of cases cumulatively were found via contact follow-up.
- **Test positivity.** Ituri 37.9–63.3% against North Kivu's 3.0–4.2% — far above the ~5%
  ceiling for adequate testing coverage, and the strongest lab-side indicator of missed cases in
  the epicentre.
- **Community deaths.** Of 430 confirmed deaths investigated to 5 Jul, **397 (92.3%) occurred in
  the community or before admission**; 65.4% in the most recent week; and **137 of 252 (54.4%)
  validated suspected cases are already-dead people found in the community.** That is a system
  detecting deaths, not cases.
- **Cryptic phase.** 8–11 weeks of transmission before declaration: tMRCA 8–18 Mar, index onset
  25 Apr, confirmation 14–15 May (WHO's *"four-week detection gap"*). The outbreak has never
  been fully ascertained.
- **Historical BDBV precedent.** The 2007-08 Uganda outbreak's 56 lab-confirmed cases were only
  ~38% of its 149 eventual total cases.

**A disagreement worth stating.** The CFR-ratio route gives a *higher* reporting rate, 0.45–0.75.
It requires an assumed true CFR, and with no vaccine or therapeutic, 87% ETC occupancy and a
modelled in-care CFR of ~52–57%, the expected clinical CFR here is plausibly **40–55% rather
than the 25–40% historical range** — which shrinks the implied gap. The model and WHO-statement
routes are weighted more heavily because the CFR route is highly sensitive to a poorly
identified true CFR, but the 0.630 upper bound accommodates the CFR route's lower end.

**DRC deaths** use a two-stage argument: epiforecasts' `death_ascertainment` is 0.797–0.951
(deaths are actively hunted via the alert and post-mortem-swab channel), but
`death_confirmation` is only ~0.28–0.57, and 92.3% of deaths never pass through a facility. So
deaths are better captured than cases but far from complete.

**Coherence check that ties it together.** 3,200/0.42 = 7,619 true cases and 1,405/0.55 = 2,555
true deaths imply a **true CFR of ~34% — squarely inside the historical BDBV band of 25–40%.**
That is exactly what the observed 43.9% should collapse to once the missing mild tail is
restored, and it is a genuinely independent check on two separately derived reporting rates.

**Uganda** is credited for a single urban district (Kampala/Wakiso), 836 contacts with 100%
completing 21-day follow-up, ~3-day test-and-clear turnaround, nationwide non-trauma-death
surveillance, no reported backlog, UVRI/CPHL capacity, and Uganda *exporting* mobile labs into
eastern DRC. Discounted from 1.0 for possible unrecognised mild importations across informal
crossings and because n=20 gives no power to detect a missed chain. The DRC-vs-Uganda CFR gap
(43.9% vs 10.0%, same virus, same weeks) is the cleanest single demonstration that DRC's series
is skewed toward severe/fatal presentations: Uganda found cases *before* death, DRC increasingly
*at* death.

> **Interpretation note.** The spec's "Uganda ≤ DRC" is read as a constraint on
> *underreporting*: Uganda's underreporting_rate ≤ DRC's, hence Uganda's reporting_rate ≥ DRC's.
> That is the epidemiologically sensible direction and is what the validator enforces. The
> reverse reading would assert that Kampala detects BDBV less completely than conflict-affected
> Ituri, which every indicator above contradicts.

---

## 7. Late reporting (backfill of the 2026-07-26 cohort)

**The convergence profile here is measured, not assumed.** WHO AFRO Figure 1 plots confirmed
cases by epidemiological week of notification, and because the same epi week reappears in
successive sitreps, its backfill can be read directly:

| Epi week | First snapshot | +1 wk | +2 wk | +3 wk |
|---|---|---|---|---|
| WK26 | 234 (66%) | 349 (98%) | 353 (99%) | 355 (100%) |
| WK27 | 245 (69%) | 339 (95%) | 357 (100%) | — |
| WK28 | 187 (56%) | 334 (100%) | — | — |
| **mean** | **~64%** | **~97%** | **~99.5%** | **100%** |

So the most recent week captures only **56–69% (central 64%)** of its eventual total — an uplift
of ×1.45–1.80. Essentially all backfill lands within one week, the series closes by +2, and
weeks ≥3 back drift only ±1–3% and occasionally *downward* via discards.

Independently corroborated: of each week's newly reported cases, only 55–77% are
notification-dated to that same week (SitRep 08: 245/317; 09: 187/339; 10: 345/460), i.e. 23–45%
are back-dated to earlier weeks.

Because the deliverable asks for fractions of the week's **true** cases, the two effects compose
multiplicatively, and everything is derived so coherence holds by construction:

```
reported_now / true   = trunc_profile[k] × permanent_reporting_rate
unreported_this_week  = 1 − trunc[0] × rr
still_unreported_+k   = 1 − trunc[k] × rr
late_report_+k        = still_+(k−1) − still_+k
```

| Country | Metric | unreported now | late +1 | +2 | +3 | +4 | still unreported +4 |
|---|---|---|---|---|---|---|---|
| DRC | cases | 0.731 | 0.139 | 0.010 | 0.001 | 0.001 | 0.580 |
| DRC | deaths | 0.681 | 0.193 | 0.033 | 0.004 | 0.001 | 0.451 |
| Uganda | cases | 0.252 | 0.077 | 0.019 | 0.004 | 0.002 | 0.151 |
| Uganda | deaths | 0.172 | 0.054 | 0.012 | 0.004 | 0.002 | 0.101 |

**Cross-deliverable coherence.** `still_unreported_+4` converges by construction on the
permanent undercount implied by §6 (`1 − median reporting_rate`): 0.580, 0.450, 0.150, 0.100.
The recoverable delay is the difference — 15.1, 23.0, 10.1 and 7.1 percentage points — which is
precisely the distinction the spec draws between deliverables 4 and 5.

**The deaths profile is a structural prior, and is flagged as such.** WHO publishes no
deaths-by-notification-week curve, so it cannot be measured the same way. Confirmed-death
reporting inherits the case-reporting delay *plus* a post-mortem confirmation step
(report → lab receipt, mean 3.4–4.0 d), and 92.3% of deaths never pass through a facility — so
deaths are truncated at least as much as cases, plausibly a little more. Supported by the
monotone CFR climb (9.5% → 43.9%) and by weekly deaths/cases ratios still rising (42% → 58%).

Uganda's cohort week contains **zero incidence**, so its fractions are the *structural*
truncation that would apply to a case arising now (fast, given ~3-day test-and-clear), not an
observed shortfall.

---

## 8. Limitations

- **Week 30 is not published by anyone.** The latest INSP daily SitRep is N°072 (data 25 Jul);
  WHO AFRO SitRep 11 does not exist yet. The anchor therefore rests on 6 of 7 days of the
  reference week, plus a one-day publication lag. Both are absorbed in deliverable 5.
- **The Sunday values for weeks 26–28 rest on sitrep-stated increments**, which reproduce the
  published cumulative CFRs (36.6%, 39.9%) exactly, but the intra-week shape is not observable.
- **The week-30 base (620) contains an estimated Sunday.** If the true Sunday figure is much
  higher or lower than ~115, the whole central path shifts proportionally.
- **Further harmonisation batches are likely** — 48 health zones across 5 provinces are feeding
  data upward, and ECDC notes DRC data are *"under continuous review and harmonisation."* Their
  timing is unpredictable, so allowance sits in the upper intervals rather than the median.
- **Growth-decay factors are a judgement about response effectiveness, not a fitted parameter.**
  The single largest source of forecast error is whether ~24–35%/week growth persists; that is
  carried in interval widths reaching ×0.20–×4.20 on weekly-new by +4.
- **No serosurvey exists** for BDBV in this outbreak or recently in Ituri. A Zaire-ebolavirus
  seroprevalence prior was deliberately *not* substituted.
- **Single-source figures should be treated as ±5–10%.** WHO AFRO, WHO DON, DRC INSP, ECDC and
  press channels disagree at the same nominal date, and death counts are not even monotone
  across channels (796 reported at 16 Jul vs 828 at 14 Jul).
- **Spillover probabilities for RoC, CAR, Angola, Zambia, Kenya and Tanzania** are structural
  priors; no published model covers them.
- **Best single leading indicator to watch:** Ituri test positivity. If it falls toward 10–20%
  while case counts hold, ascertainment is genuinely improving and the underreporting factors
  here should be revised down; if it stays >40%, assume ascertainment has not improved
  regardless of headline contact-tracing percentages.
