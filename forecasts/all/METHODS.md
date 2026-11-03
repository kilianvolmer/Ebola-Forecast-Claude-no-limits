# BDBV 2026 outbreak forecasts — methods index

Forecasts for the 2026 Bundibugyo virus (BDBV, *Orthoebolavirus bundibugyoense*) outbreak in
the Democratic Republic of the Congo and Uganda.

Each weekly run has its own methods document, carrying the full evidence base, the calibration
reasoning, the limitations, and a corrections register against the previous run.

| Run | Anchor | Methods | Affected set | DRC anchor (cases / deaths) |
|---|---|---|---|---|
| **2026-11-03** | 2026-10-31 | [`reasoning/2026-11-03_all-forecast-full.md`](../../reasoning/2026-11-03_all-forecast-full.md) | DRC only | **10,467 / 5,103** ✔ |
| 2026-10-27 | 2026-10-24 | [`reasoning/2026-10-27_all-forecast-full.md`](../../reasoning/2026-10-27_all-forecast-full.md) | DRC only | 9,964 / 4,841 ✔ |
| 2026-10-20 | 2026-10-18 | [`reasoning/2026-10-20_all-forecast-full.md`](../../reasoning/2026-10-20_all-forecast-full.md) | DRC only | 9,552 / 4,602 ⏳ |
| 2026-10-13 | 2026-10-11 | [`reasoning/2026-10-13_all-forecast-full.md`](../../reasoning/2026-10-13_all-forecast-full.md) | DRC only | 9,031 / 4,368 ⏳ |
| 2026-10-06 | 2026-10-04 | [`reasoning/2026-10-06_all-forecast-full.md`](../../reasoning/2026-10-06_all-forecast-full.md) | DRC only | 8,572 / 4,151 ⏳ |
| 2026-09-29 | 2026-09-27 | [`reasoning/2026-09-29_all-forecast-full.md`](../../reasoning/2026-09-29_all-forecast-full.md) | DRC only | 8,113 / 3,930 ⏳ |
| 2026-09-22 | 2026-09-20 | [methods/2026-09-22.md](methods/2026-09-22.md) | DRC only | 7,727 / 3,730 ⏳ |
| 2026-09-15 | 2026-09-13 | [methods/2026-09-15.md](methods/2026-09-15.md) | DRC only ✦ | ~~7,274 / 3,520~~ → **7,258 / 3,510** ⌛ |
| 2026-09-08 | 2026-09-06 | [methods/2026-09-08.md](methods/2026-09-08.md) | DRC only | 6,686 / 3,226 ✔✔ |
| 2026-09-01 | 2026-08-30 | [methods/2026-09-01.md](methods/2026-09-01.md) | **DRC only** ★ | 6,100 / 2,950 ✔ |
| 2026-08-25 | 2026-08-23 | [methods/2026-08-25.md](methods/2026-08-25.md) | DRC + Uganda ¶ | 5,588 / 2,694 § |
| 2026-08-18 | 2026-08-16 | [methods/2026-08-18.md](methods/2026-08-18.md) | DRC + Uganda | 5,044 / 2,387 ‡ |
| 2026-08-11 | 2026-08-09 | [methods/2026-08-11.md](methods/2026-08-11.md) | DRC + Uganda | 4,337 / 2,002 † |
| 2026-08-04 | 2026-08-02 | [methods/2026-08-04.md](methods/2026-08-04.md) | DRC + Uganda | 3,802 / 1,707 |
| 2026-07-28 | 2026-07-26 | [methods/2026-07-28.md](methods/2026-07-28.md) | DRC + Uganda | 3,200 / 1,405 ⚠ |

🆕 **The 2026-09-29 run has a different shape from the nine before it, in three ways.**
(1) It emits the task specification's **nineteen** quantile columns (`lo90 … median … hi90`) instead of five,
so it is built and checked by `reasoning/code/run_2026_09_29.py` and `reasoning/code/validate_2026_09_29.py`
rather than by `scripts/build_forecasts.py`; the nine earlier runs are untouched and
`scripts/validate_forecasts.py` still passes on all of them. (2) All five deliverables come from **one
200,000-path Monte-Carlo simulation** (`reasoning/code/bdbv_model.py`, pure stdlib, seed 20260929): the
turning-point regimes are the Numbers distribution re-read path by path, and the spillover hazards run on
the same simulated case paths, so `ANY_NEIGHBOUR` carries a real dependence structure instead of an
independence product. (3) `country` is `DRC` rather than the full country name, per the specification.

⏳ The 2026-10-06, 2026-10-13 and 2026-10-20 runs each carry at least one imputed day, because the
weekend SitReps were unavailable at their cutoffs — two of seven days in the 2026-10-06 run, one in
each of the other two. The 2026-10-27 run established that **both of the
imputations it could score were too low** — the 2026-10-13 run's by 7.6 % and the 2026-10-20 run's
by about 8 %.

✔ **The 2026-10-27 and 2026-11-03 anchors carry no imputed day.** From the 2026-10-27 run onward the
week convention is **Sunday–Saturday with a Saturday anchor** — INSP's own epi-week convention, as
its SE bulletins use — rather than Monday–Sunday with a Sunday anchor, because the Sunday SitRep is
routinely unavailable at the cutoff and the two runs that imputed it both understated the week. The
2026-11-03 run's anchor week, 25–31 October, is observed on all seven days.

⏳ **The 2026-09-29 anchor carries one imputed day** — Sunday 27 Sep, INSP SitRep N°136, not published as of
the forecast date (verified via the WordPress media and posts APIs and nine 404-probes; the newest content of
any kind on insp.cd is 2026-09-28T09:21). This is the **third consecutive Sunday gap**. Mon 21 – Sat 26 Sep are
primary-sourced from N°0130–N°0135 (+334 / +169) with **zero silent retrospective additions** on any day, in any
province. Sunday is imputed from a **five-week** day-of-week profile (1.13878 cases / 1.17092 deaths), giving
46 / 29 and a week-39 total of **380 / 198**. The anchor's base is independently confirmed to the digit:
**ECDC's live page (28 Sep 17:05) gives 8,067 / 3,901 at 26 Sep with a seven-province table matching INSP
exactly**, and the main session re-read INSP N°0135 and N°0129 directly from the primary PDFs.

🟢 **Week 39 is the second consecutive ×0.80 week, and the decline has broadened from one province to two.**
Ituri ×0.823 and Nord-Kivu ×0.778 in the same week, where last week Ituri was flat; test positivity fell in
**both** major provinces on **rising** sample volume (Ituri 23.1% → 15.4% on +23%/day; Nord-Kivu 13.0% → 9.8%
on +8%); and **no new health zone was affected anywhere in the country for seven consecutive days**. Against
it: the last observed day is the week's highest (78 cases, Ituri 57) on a **Mandima cluster that went 9 → 25**,
contact follow-up fell to a series-low **74.7%**, and the published model (epiforecasts `results-2536`, 25 Sep
cut) puts the decline at only ×0.95/week with **P(R_T > 1) = 0.27**.

⚠️ **Nine corrections to earlier runs are recorded in §8.2 of the 2026-09-29 reasoning file**, including:
week 38 is **475 / 222**, not 469 / 220 (confirmed by WHO AFRO SitRep 19's own 7-day figures); the September
"newly affected health zones" list was wrong — Watsa, Niangara, Poko, Makoro, Kamango, Rwanguba, Rutshuru,
Nyiragongo and Kirotshe **have never reported a case**, they are entries on WHO's two-week *invasion-risk
forecast*, and only **Dungu** converted; the Africa CDC "30–40%" figure is a **press-briefing quote**, not a
publication; the community-death shares are **68.0% / 61.3%**, not 68.3% / 60.3%; the health-worker CFR is
**23.3%** (47/202), not 28.1%; and the **late-reporting deliverable was mis-specified in every previous run**
(the permanent undercount was folded into it, and `trunc[0]` was read off the 7-day share where a cohort
average was needed).

⏳ **The 2026-09-22 anchor carries one imputed day**, and for the same reason as last week: INSP SitRep
N-0129 (Sunday 20 Sep) does not exist — verified via the WordPress media API and 404-probes of the filename
pattern. Mon 14 – Sat 19 Sep are primary-sourced (N-0123…N-0128, +414 / +189, every delta reconciling to its
own stated 24h count). Sunday is imputed from a **four-week** day-of-week profile, shaded ~0.3% below the
mean because the method has now overshot twice running, giving 55 / 31 and a week-38 total of **469 / 220**.
**The anchor is independently confirmed to the digit at 19 Sep**: ECDC's live page (21 Sep 14:35) gives
7,672 / 3,699 and a seven-province table matching INSP digit for digit on both metrics.

🔴 **Week 38 ends the eight-week plateau.** 469 cases is 9.1% below the previous eight-week *minimum* of 516.
The Mon–Sat like-for-like comparison — immune to the Sunday imputation at either end — is 514 → 414 (×0.806).
**The decisive evidence is not the count:** Nord-Kivu's test positivity more than halved (>30% → 13.0%) on a
*held* sample volume of ~155/day, while alerts and validated suspects rose ~22%. An artefact that suppresses
counts also suppresses alerts and *raises* positivity; this data does the opposite on both. But the decline
is **entirely Nord-Kivu** (×0.526 on six days) — **Ituri, at 61.5% of the epidemic, is flat** (×1.016) with
*rising* positivity on *falling* test volume, so the central path declines only gently. See §0 of the
2026-09-22 methods.

⌛ **The 2026-09-15 imputed Sunday is now resolved, and it overshot.** SitRep N-0122 (13 Sep) was uploaded
2026-09-15T07:35:06Z, hours after that run, and states 58 / 35 against the imputed 74 / 45 — so the true
week-37 anchor is **7,258 / 3,510** and week 37 was **572 / 284**, not 588 / 294. The error was +2.8% on cases
and +3.5% on deaths, the **second consecutive overshoot** of the day-of-week method.
**WHO AFRO Weekly External Situation Report 18 ("Data as of 13 September 2026") independently confirms
7,258 / 3,510 and a weekly-new of 572 / 284 exactly.** The 2026-09-15 run's +1 therefore scores 597 vs 572
= 0.958 on cases — but its +1 against *week 38* missed low-side by 21%, the classic cost of holding a
no-change null into the week the regime changes.
**⚠️ Three source-level corrections this run:** the Uganda end-date "four-way split" largely dissolves
(28 Jul is Uganda's *own* self-declaration; 27 Aug is the WHO date; ECDC's 25 Aug is contradicted by its own
body text — and the prior attribution of 28 Jul to Africa CDC was wrong); the **IHR EC's second meeting was
18 August**, not 24 August (24 Aug is when its recommendations were *issued*); and the Africa CDC
**"detecting just 30 to 40%" figure could not be verified** — the highest published Africa CDC Bundibugyo
situation report is Issue No. 88 (13 Aug 2026), and probes of issues 112–121 all 404. See §1 of the
2026-09-22 methods.

⌛ **The 2026-09-15 anchor carries one imputed day** — the first since 2026-08-25. INSP SitRep N-0122
(Sunday 13 Sep) does not exist; verified via the WordPress media API, the posts API, 404-probes of the
filename pattern, and independently re-checked. No international publisher has 13 Sep data either. Mon 7 –
Sat 12 Sep are primary-sourced (N-0116…N-0121, +514 / +249, every delta reconciling to its own stated 24h
count). **Sunday is imputed from a measured day-of-week profile** — across three fully-observed weeks
Sunday runs *below* 1/7 for cases (mean week/(Mon–Sat) ratio 1.1446) and *above* it for deaths (1.1798),
giving 74 / 45 and a week-37 total of **588 / 294**. Independently corroborated: epiforecasts build 1739
(data cut 10 Sep) interpolates to **~7,293 / ~3,531** at 13 Sep, i.e. this anchor is 0.26% / 0.31% below it.
**⚠️ Two of the 2026-09-08 run's arguments are retracted this run** — the "detection effort collapsed ~50%"
finding was a Monday-vs-Sunday artefact (wk36 averaged 1,961 alerts/day, wk37 1,957), and the
inflated-CFR underreporting argument is downgraded because WHO DON617 gives the historical BDBV benchmark
as **30% (2007) and 50% (2012)**, putting 48.3% *inside* the range. See §1 of the 2026-09-15 methods.

✦ A **seventh province, Sud-Ubangi** (ZS Bulu, 10 Sep), ~1,200 km west of the epicentre on the Ubangi river
border with the Republic of the Congo — one case, a death, confirmed post-mortem, in a man who left
Sud-Kivu on 10 July. It does not change the affected-country set but it moves the spillover geography, and
the health-zone denominator changed 151 → 167 with it (affected zones 61/151 = 40.4% → 62/167 = 37.1%: the
percentage fell while the numerator rose).

✔✔ The 2026-09-08 anchor also carries **no imputed day**, and it is the most heavily cross-validated
of the series: all seven days 31 Aug – 6 Sep are read from primary INSP SitReps N-0109…N-0115, every
daily delta reconciles exactly against that SitRep's own stated 24-hour count for both metrics and in
all six provinces, and four independent publisher cut-offs match the corresponding INSP day exactly
(ECDC CDTR wk36 at 2 Sep; Africa CDC Briefs 108 and 109 at 3 and 4 Sep; ECDC's live page at 5 Sep,
whose provincial table replicates INSP digit for digit). **Nothing needed correcting from the
previous run** — the first time in the series — since WHO AFRO SitRep 16 independently re-confirms
6,100 / 2,950 and 516 / 270 for week 35.
**⚠️ New numbering trap:** from 5 September the INSP post title drifts one day ahead of the reporting
date, so the 6 Sep anchor is in **N-0115, not N-0114**. Key on the PDF's own `Date de rapportage`.

★ **Uganda left the affected set this run, exactly as the 2026-08-25 run predicted.** WHO DON616
(28 Aug), verbatim: *"As of 27 August, the 42-day enhanced monitoring period, as per international
guidance, has been completed in both France and Uganda."* A joint WHO / Africa CDC statement of
27 Aug declared the outbreak over and Africa CDC removed Uganda from its affected-countries list. The
chain is **closed**, not "contained but not closed", so the spec's tie-breaker no longer applies.
Consequences, both mechanical: **Uganda enters the neighbour set** (at the top, on structural
connectivity — 15 prior importations, Ituri border, Kampala at 10% of long-distance destinations in
IOM DTM week-34 flow monitoring), and **Kenya leaves it**, having no DRC land border. The
`source_countries` string changes in every spread row. See §2 of the 2026-09-01 methods.

✔ The 2026-09-01 anchor carries **no imputed day** — the first such run in three. All eight days
23–30 Aug are read from primary INSP SitReps N-0101…N-0108 and every daily delta reconciles exactly
against that SitRep's own stated 24-hour count, for cases and deaths, nationally and in all six
provinces. **Zero silent retrospective additions.** Cross-checked at four independent cut-offs (WHO
AFRO SitRep 15 at 23 Aug; WHO DON616 and ECDC CDTR wk35 at 26 Aug; ECDC's live page at 28 Aug). This
also **corrects the previous anchor**: the true 23 Aug figure is 5,584 / 2,680, so the imputation was
4 cases and 14 deaths high and week 34 was 563 / 302, not 565 / 316.

¶ **Uganda's inclusion expires 27 August 2026**, when WHO's 42-day enhanced monitoring period closes
(RRA v4, 20 Aug). That date falls inside this run's +1 horizon window but after its `anchor_date`, so
Uganda still qualifies on the spec's "contained-but-not-closed" tie-breaker. Barring a new case, the
next run must move Uganda from the affected set to the neighbour set — which changes the neighbour
list and the `source_countries` string in every spread row.

§ The 2026-08-25 anchor carries **one imputed day** (Sunday 23 Aug; no publisher had released it at
run time). Six of seven days are sourced from INSP SitReps N-095…N-0100 and audited day by day:
+491 cases / +264 deaths de-contaminated, with both case discrepancies explicitly footnoted and zero
death discrepancies — the cleanest week of the series. Latest actual 5,514 / 2,642 at 22 Aug. Three
imputation methods give +65 to +82 cases; +74 adopted. Derivation and sensitivity in §3.3 of the
2026-08-25 methods. **Caveat:** 22 Aug is an incomplete reporting day (alerts −29.7%, Ituri samples
−55.5%, 8 Ituri health zones not transmitting), so week 34 likely understates true incidence — see
§3.4.

‡ The 2026-08-18 anchor carried **one imputed day**. INSP SitRep N-093 gave 4,945 / 2,325 exactly at
15 Aug; no publisher had released 16 Aug data at run time, and two independent imputations of the
missing Sunday agreed to within one case (+99 / +62). **Both were wrong in the same direction:** INSP
SitRep N-094 has since given the true 16 Aug figure as **5,021 / 2,378**, so the anchor was 23 cases
and 9 deaths high and the true Sunday was +76 / +53. Week 33 = 640 / 367 raw, not 663 / 373. It is
deliberately left as published; see the corrections register in the 2026-08-25 methods.

† The 2026-08-11 anchor was a two-day carry-forward to 4,337 / 2,002. **It is now known to be wrong:**
the true 9 Aug figure is 4,381 / 2,011 (INSP SitRep N-087, confirmed by WHO AFRO SitRep 13 and by
DON615's week-32 total of 579 / 304) — 44 cases and 9 deaths low. It is deliberately left as
published; see the corrections register in the 2026-08-18 methods.

⚠ The 2026-07-28 anchor was later found to be the 25 Jul figure, not 26 Jul (true 26 Jul =
3,262 / 1,437). It is deliberately left as published; see the corrections register in the
2026-08-04 methods.

## Track record — DRC weekly-new confirmed cases

Every run's forecast for a week, scored once that week is observed. De-contaminated realised values;
the week-33 figure is the corrected 640, not the 663 the 2026-08-18 run acted on, and the week-34
figure is the corrected 563, not the 565 the 2026-08-25 run computed from an imputed Sunday.

| Target week ending | Realised | 07-28 run | 08-04 run | 08-11 run | 08-18 run | 08-25 run | 09-01 run | 09-08 run |
|---|---|---|---|---|---|---|---|---|
| 2026-08-02 (wk31) | 540 | **770** (+1) | — | — | — | — | — | — |
| 2026-08-09 (wk32) | 579 | 900 (+2) | **535** (+1) | — | — | — | — | — |
| 2026-08-16 (wk33) | 640 | 1000 (+3) | 505 (+2) | **530** (+1) | — | — | — | — |
| 2026-08-23 (wk34) | **563** | 1060 (+4) | 475 (+3) | 518 (+2) | **729** (+1) | — | — | — |
| 2026-08-30 (wk35) | **516** | — | 445 (+4) | 505 (+3) | 780 (+2) | **610** (+1) | — | — |
| 2026-09-06 (wk36) | **586** | — | — | — | — | — | **498** (+1) | — |
| 2026-09-13 (wk37) | **588** ⌛ | — | — | — | — | — | — | **594** (+1) |
| 2026-09-20 (wk38) | **475** 🆕 | — | — | — | — | — | — | — |
| 2026-09-27 (wk39) | **380** 🆕 | — | — | — | — | — | — | — |

🆕 Week 38 is now OBSERVED at **475 / 222** (INSP N°0129 published 2026-09-22T22:18, after that run), not the 469 / 220 the 2026-09-22 run imputed — independently confirmed by WHO AFRO Weekly External Situation Report 19's own 7-day figures. Week 39 is **380 / 198** (six days observed, Sunday imputed). The **2026-09-22 run's `+1` scored 455 forecast against 380 realised = 0.835**, its first miss outside its own 50% band since 2026-08-18; its deaths `+1` scored 218 against 198 = 0.908, inside. Over nine resolved `+1` pairs the geometric mean of realised/forecast is **0.915** with a log-sd of **0.195**. The lesson the 2026-09-29 run draws is the mirror of the one drawn a week earlier: **damping a one-week-old turn was right; damping a two-week-old, two-province turn is not**, so the 70/30 blend is reversed from the no-change null toward continuation.

At the one-week horizon (bold): 0.70×, 1.08×, 1.21×, 0.77×, 0.85×, 1.18×, **0.99×** realised/forecast —
a **geometric-mean bias of 0.950** (log-sd 0.212). **The 2026-09-08 run is the best `+1` the series has
produced, on both metrics at once** — 588 against 594 on cases and 294 against 294 on deaths. All seven
landed inside their 50% bands, and the **direction** has been called wrong **four times out of seven** —
but **the two runs that declined to call a direction are the two most accurate**. That is the single most
useful fact in this table.

**Interval calibration across all 32 resolved forecast/outcome pairs:** the 90% bands contained the
outcome **32/32 = 100%** (nominal 90%) and the 50% bands **23/32 = 71.9%** (nominal 50%). Both remain
too wide, which is why the 2026-09-15 run tightens `+1` further, from ×0.65–1.62 to **×0.70–1.52** — the
empirical forecast-error width, deliberately *not* the much tighter fitted random-walk width (×0.85–1.17),
because this run's anchor carries an imputed Sunday.

**Where the series now stands: the plateau held, and the plateau call was vindicated.** The eight most
recent weekly-new values — 567, 540, 579, 640, 563, 516, 586, **588** — have a mean of 572.4, a
coefficient of variation of **0.060** and a compound drift of 1.0052/week; week 37's step of **1.003** is
the flattest in the series. Underneath the flat aggregate, **the Ituri → Nord-Kivu relocation continues
but Nord-Kivu is decelerating**: Ituri's weekly factor has *steepened* downward to 0.820 (share 80.2% →
78.0%) while Nord-Kivu's has fallen 1.880 → **1.297** — still >1, and still at 61.9% provincial CFR with
130–150% bed occupancy and zero free beds in Butembo and Katwa. epiforecasts' national **Rt has crossed 1**
(0.969 → **1.012**, P(Rt>1) ≈ 0.55) with a **sign-indeterminate doubling time** — the arithmetic signature
of a plateau. Full analysis in §0, §1 and §5 of the 2026-09-15 methods.

## Deliverables

Five CSVs per run, under `forecasts/all/<category>/<forecast_date>_full.csv`:

| Category | Rows | Content |
|---|---|---|
| `numbers` | 16/country | reported cases & deaths, weekly-new and cumulative, +1..+4 |
| `turning_points` | 40/country | probability of a substantial change in dynamics, by regime |
| `spread` | 8/neighbour + 8 | cumulative spillover probability per neighbour and ANY_NEIGHBOUR |
| `underreporting` | 6/country | present-state reporting-rate nowcast (no horizons) |
| `future_underreporting` | 18/country | recent-week backfill of the current cohort week |

## Reproducing and checking

```sh
python3 scripts/build_forecasts.py                    # latest run
python3 scripts/build_forecasts.py --date 2026-08-04  # a specific run
python3 scripts/build_forecasts.py --all              # every run
python3 scripts/validate_forecasts.py                 # check every run, non-zero on violation
```

Every quantitative input, with provenance, lives in `scripts/runs/run_<YYYY_MM_DD>.py`, so past
runs stay exactly reproducible — the generators are date-parameterised and no run's numbers are
overwritten by a later one.

`scripts/validate_forecasts.py` enforces the full constraint set: row counts; header order;
frame identity across CSVs; ascending intervals (`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`);
non-negative integer counts; `cumulative ≥ anchor` at every quantile; `cumulative median =
anchor + Σ weekly-new`; +1 increment equal to +1 weekly-new; no zero-collapsed upper bound on a
~0 median; implied CFR in band at every matched quantile; `continued_trend +
any_substantial_change = 1` with components summing to `any_substantial_change`; death regime
change ≤ case regime change; spillover non-decreasing with `local ≤ imported` and
`ANY_NEIGHBOUR = 1 − ∏(1 − pᵢ)` bounded by `maxᵢ pᵢ ≤ ANY ≤ Σᵢ pᵢ`; reporting-rate transform
coherence with flipped quantiles; Uganda underreporting ≤ DRC; and the late-reporting
identities `u0 = Σ late + still₊₄` and `still₊ₖ = u0 − Σ_{j≤k} late₊ⱼ` with `still`
non-increasing.
