# BDBV 2026 — DR Congo outbreak forecast, run of 2026-11-03

**Anchor: Saturday 31 October 2026 — 10,467 confirmed cases / 5,103 confirmed deaths**
(INSP SitRep N°170, reporting date 31 October, publication date 1 November, uploaded 2 November
05:19 UTC). The anchor week, Sunday 25 – Saturday 31 October, is **503 new confirmed cases and
262 new confirmed deaths**, and **every one of its seven days is observed — nothing is imputed.**

| deliverable | file |
|---|---|
| Numbers | `forecasts/all/numbers/2026-11-03_full.csv` |
| Turning points | `forecasts/all/turning_points/2026-11-03_full.csv` |
| Spillover | `forecasts/all/spread/2026-11-03_full.csv` |
| Underreporting | `forecasts/all/underreporting/2026-11-03_full.csv` |
| Late reporting | `forecasts/all/future_underreporting/2026-11-03_full.csv` |

Build and check:

```sh
python3 reasoning/code/run_2026_11_03.py        # writes the five CSVs
python3 reasoning/code/validate_2026_11_03.py   # re-checks every constraint
```

Every published value in the five CSVs is produced by `reasoning/code/run_2026_11_03.py` driving
the shared Monte-Carlo engine `reasoning/code/bdbv_model.py`. **No forecast value is typed into a
script.** Every judgment call is a named parameter in the run file with its dated evidence in the
comment above it, and this document walks each one.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

Counts are taken from the **DRC national daily situation reports** published by the
**Institut National de Santé Publique (INSP)**, `insp.cd`, as the task requires. Each report was
downloaded as a PDF and read with `pdftotext -layout`; none of the figures below is taken from an
aggregator.

**The filename convention changed in the middle of the anchor week**, which is worth recording
because it is how a naive scraper loses the last three days of the week:

| reporting date | SitRep N° (printed inside) | publication | uploaded (media API) | file |
|---|---|---|---|---|
| Sat 24 Oct | N°163 | 25 Oct | 2026-10-26T06:34:38 | [`SitRep_MVEBDB_163_24_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_163_24_10_2026.pdf) |
| Sun 25 Oct | N°164 | 26 Oct | 2026-10-27T08:09:30 | [`SitRep_MVEBDB_164_25_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_164_25_10_2026.pdf) |
| Mon 26 Oct | N°165 | 27 Oct | 2026-10-28T07:09:37 | [`SitRep_MVEBDB_165_26_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_165_26_10_2026.pdf) |
| Tue 27 Oct | N°166 | 28 Oct | 2026-10-28T21:06:10 | [`SitRep_MVEBDB_166_27_10_2026_VF.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_166_27_10_2026_VF.pdf) |
| Wed 28 Oct | N°167 | 29 Oct | 2026-10-30T07:01:42 | [`SitRep_MVEBDB_167_28_10_2026_VF.pdf`](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_167_28_10_2026_VF.pdf) |
| Thu 29 Oct | N°168 | 30 Oct | 2026-10-30T19:19:51 | [`final_draft_SitRep_MVEBDB_168_29_10_2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVEBDB_168_29_10_2026.pdf) |
| Fri 30 Oct | N°169 | 31 Oct | 2026-10-31T23:27:47 | [`final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf`](https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf) |
| **Sat 31 Oct** | **N°170** | **1 Nov** | **2026-11-02T05:19:42** | [**`final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf`**](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf) |

**No SitRep exists for 1 or 2 November.** The WordPress media REST API
(`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc`) shows that the newest
asset of *any* kind on `insp.cd` is the N°170 PDF at 2026-11-02T05:19:42, and the newest post of
any kind is "SitRep N°170/MVE-BDBV/31/10/2026" at 2026-11-02T05:21:16. Nine URL variants for
N°171/N°172 returned HTTP 404. **Nothing is imputed anywhere in this run.**

### 1.2 The daily chain, and the audit of it

| date | cum. cases | cum. deaths | stated 24 h | death split (comm/CTE) | samples | positivity |
|---|---|---|---|---|---|---|
| Sat 24 Oct | 9,964 | 4,841 | +88 / +38 | 26 / 12 | 512 | 17.2 % |
| Sun 25 Oct | 10,060 | 4,887 | +96 / +46 | 40 / 6 | 479 | 20.1 % |
| Mon 26 Oct | 10,141 | 4,928 | +81 / +41 | 28 / 13 | 383 | 21.1 % |
| Tue 27 Oct | 10,193 | 4,960 | +52 / +32 | 20 / 12 | 474 | 11.0 % |
| Wed 28 Oct | 10,274 | 4,992 | **+78** / +32 | 18 / 14 | 488 | 16.0 % |
| Thu 29 Oct | 10,351 | 5,026 | +77 / +34 | 20 / 14 | 430 | 17.9 % |
| Fri 30 Oct | 10,414 | **[5,058]** | +63 / +32 | 23 / 9 | 439 | 14.4 % |
| **Sat 31 Oct** | **10,467** | **5,103** | +53 / +45 | 26 / 19 | 421 | 12.6 % |

Four checks were run on this chain, and two of them found something.

**1. The province table closes exactly, on both metrics, on every day.** For the anchor itself
(N°170, Tableau 1): 7,412 + 2,479 + 460 + 92 + 3 + 13 + 2 + 6 = **10,467** and
3,483 + 1,382 + 204 + 27 + 1 + 4 + 1 + 1 = **5,103**. The printed CFR, 48.8 %, is 5,103 / 10,467.

**2. All seven death transitions equal the report's own stated 24 h death count**:
46 + 41 + 32 + 32 + 34 + 32 + 45 = **262** = 5,103 − 4,841.

**3. Six of the seven case transitions match; Wednesday 28 October does not.** N°167 states 78 new
confirmed (Ituri 40, Nord-Kivu 30, Haut-Uélé 6, Tshopo 2) while the cumulative advances **+81**.
The entire gap is **Nord-Ubangi, 3 → 6** — a province not named in that day's headline — and the
three cases arrive as a **brand-new health zone, YAKOMA**, which is absent from N°163's Tableau 2
and carries 3 cases / 0 deaths in N°170's. The national health-zone counter moved 66/178 → 67/178
on the same day while the narrative said "aucune nouvelle zone de santé n'a été touchée". This is a
retrospective addition of a *new focus*, not a counting error, so **the cumulative basis is used and
the anchor week is 503, not the 500 the stated daily counts sum to.**

**4. The one dashboard anomaly — a death "harmonisation" that was published and then withdrawn.**
N°169 (30 October) prints a national cumulative of **5,372 deaths** and a CFR of **51.6 %**, with
Ituri at **3,769\***. Its footnote reads:

> \* Un exercice d'harmonisation des données non ventilées a été réalisé le 29 octobre 2026 entre le
> pilier Gestion des données et le SGI provincial de l'Ituri. Cet exercice a entraîné des
> ajustements des données rapportées dans la province.

Ituri's cumulative confirmed deaths across the week run

```
3,370  3,388  3,407  3,418  3,436   [3,769]   3,483
 25/10  26/10  27/10  28/10  29/10    30/10    31/10
```

— the harmonisation briefly surfaced about **333 previously unallocated deaths** and they were
**silently withdrawn the next day**. N°169's Ituri *Tableau 2* is a different lineage as well: its
`À ventiler` row (493 records) is removed and redistributed across zones, so its zone figures
cannot be differenced against N°163's or N°170's.

**5,103 is used for the anchor**, for two independent reasons: it is the sum of the seven stated
daily increments on the observed 24 October base, and N°170's own province table reproduces it
exactly. **But the episode is not discarded.** It is the only direct, dated evidence anywhere in
this outbreak of a *pool of confirmed deaths that exists in the system but is not attributed*, and
it is used in deliverables 4 and 5 (§5.2, §6.2) rather than in the anchor.

### 1.3 The weekly series

Sunday–Saturday, report-date basis, each Saturday cumulative read from its own SitRep:

| week ending | new confirmed cases | new confirmed deaths | death/case |
|---|---|---|---|
| 05 Sep | 563 | 264 | 0.469 |
| 12 Sep | 596 | 300 | 0.503 |
| 19 Sep | 472 | 224 | 0.475 |
| 26 Sep | 395 | 202 | 0.511 |
| 03 Oct | 477 | 213 | 0.447 |
| 10 Oct | 434 | 222 | 0.512 |
| 17 Oct | 477 | 225 | 0.472 |
| 24 Oct | 509 | 280 | 0.550 |
| **31 Oct (anchor)** | **503** | **262** | **0.521** |

One historical Saturday, 3 October, has no SitRep (N°142 was never published). It is **not
imputed**: the pair 27 Sep – 10 Oct is observed exactly in the cumulative chain and split using
INSP's *own* published weekly figure for 4–10 October (SE40: 434 / 222), so the 3 October row is a
subtraction, not a guess, and no window used in this run begins inside the pair.

**The construction is validated against INSP's own weekly arithmetic for the second consecutive
week.** The **SE42 bulletin** ("Situation épidémiologique du 18 au 24 Octobre 2026", presented to
the National Coordination Committee on 28 October, uploaded 2026-10-30T07:23:51,
[PDF](https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE42_2026.pdf))
prints **509 new confirmed cases and 280 deaths for 18–24 October**, and 478 / 225 for 11–17
October — exactly the previous run's anchor week, and one case above the cumulative chain's 477 for
the week before it (the known −1 Ituri revision). SE42's province split (Ituri 261/158, Nord-Kivu
215/106, Haut-Uélé 28/14, Tshopo 4/2, Nord-Ubangi 1/0) also matches the differenced Tableau 1
exactly. The **SE43 bulletin covering the anchor week is not yet published** (404 on two variants;
expected 4–6 November), so the anchor week's 503 / 262 is the cumulative difference — a definition
that has now coincided exactly with the bulletin's own figure for SE41 and SE42.

### 1.4 What the series says: a high plateau with a rising short-window trend

Log steps, week on week:

```
cases   +0.057  -0.233  -0.178  +0.189  -0.094  +0.094  +0.065  -0.012
deaths  +0.128  -0.292  -0.103  +0.053  +0.041  +0.013  +0.219  -0.066
```

Nested log-linear fits, **computed in the run file, not typed** (`_loglin`):

| window | cases slope (se) | implied next week | deaths slope (se) | implied next week |
|---|---|---|---|---|
| 4 weeks | **+0.05076** (0.0171) | 544.7 | **+0.07157** (0.0369) | 294.2 |
| 6 weeks | **+0.04279** (0.0146) | 539.0 | **+0.06098** (0.0143) | 287.7 |
| 8 weeks | **−0.00403** (0.0199) | 471.2 | **+0.00634** (0.0234) | 245.8 |

**The windows now disagree by sign, and by a lot.** The four- and six-week windows are measuring
the climb out of the 26 September trough of 395; the eight-week window still contains the
mid-September peak of 596 and reads flat. Pairing adjacent fortnights to cancel the series'
persistent one-week oscillation:

```
w/e 17 + 24 Oct   =   986 cases / 505 deaths
w/e 24 + 31 Oct   = 1,012 cases / 542 deaths      +2.6 % cases, +7.3 % deaths
```

The honest summary is: **an epidemic that stopped declining in late September, drifted up through
October, and has now spent two consecutive weeks flat at about 505 confirmed cases a week, with
deaths one week past a two-standard-deviation spike.**

### 1.5 Nord-Kivu has caught Ituri, and Beni is the engine

Province level, Tableau 1 of N°163 differenced against N°170, with SE42 for the week before:

| province | new cases | new deaths | previous week | share of national |
|---|---|---|---|---|
| Ituri | **+233** | +128 | 261 (−10.7 %) | 46.3 % |
| Nord-Kivu | **+228** | +120 | 215 (+6.0 %) | 45.3 % |
| Haut-Uélé | +24 | +14 | 28 | 4.8 % |
| Tshopo | **+15** | 0 | 4 (**×3.75**) | 3.0 % |
| Nord-Ubangi | **+3** | 0 | 1 | 0.6 % |
| Bas-Uélé, Sud-Kivu, Sud-Ubangi | 0 | 0 | 0 | — |

Health zones, Tableau 2 of N°163 against N°170 (the zone deltas reconcile to exactly +503 / +262):

| zone | province | new cases | new deaths | cumulative |
|---|---|---|---|---|
| **Beni** | Nord-Kivu | **117** | **70** | 586 → 703 |
| Bunia | Ituri | 66 | 38 | 1,941 → 2,007 |
| Mandima | Ituri | 66 | 35 | 422 → 488 |
| Oicha | Nord-Kivu | 23 | 8 | 66 → 89 |
| Rwampara | Ituri | 20 | 16 | 1,183 → 1,203 |
| Mambasa | Ituri | 20 | 16 | 81 → 101 |
| Katwa | Nord-Kivu | 18 | 13 | 659 → 677 |
| Mabalako | Nord-Kivu | 18 | 3 | 98 → 116 |
| Butembo | Nord-Kivu | 15 | 9 | 328 → 343 |
| Nizi | Ituri | 14 | 6 | 839 → 853 |
| Wamba | Haut-Uélé | 13 | 8 | 163 → 176 |
| **Mutwanga** | Nord-Kivu | 13 | 2 | 42 → 55 |

then Mangala 12, Lita 10, Kabondo 9, Kalunguta 7, Lubero 6, Musienene 5, Mongbwalu 5, Isiro 5.

Three reads drive parameters below.

- **Beni alone is 23.3 % of the national week and 26.7 % of its deaths**, and it grew **+46 %** week
  on week (80 → 117). INSP's own EpiEstim had Beni at Rt 1.02 with r = −0.030, "halving in 23
  days", and projected 47 cases for the following seven days. It delivered 117.
- **The Kasindi–Mpondwe corridor is lit end to end.** Beni 117, Oicha 23, Mabalako 18, Butembo 15,
  Mutwanga 13, Kalunguta 7, Lubero 6, Musienene 5, Biena 2 = **206 of 503 (41.0 %)** on the
  Beni–Butembo–Kasindi axis. **Mutwanga sits directly on the Ugandan border** in the Rwenzori.
- **Ituri's own Uganda-facing zones went quiet**: Aru +2 (it took 12 the week before and INSP's Rt
  panel put it at 2.16, P(Rt>1) = 98 %, projecting 33), Ariwara 0, Mahagi 0, Tchomia +1.
  **The Uganda exposure moved from the Lake Albert / Aru crossings to the Kasindi road.**

### 1.6 Two new geographies: Kisangani, and a second Nord-Ubangi focus

**Kisangani.** Tshopo's 15 cases are an urban cluster, not a scatter. The five Kisangani city
health zones went

```
Kabondo 11 → 20   Makiso-Kisangani 33 → 37   Mangobo 10 → 10   Lubunga 1 → 1   Tshopo ZS 3 → 5
                          58 → 73,  +15 (+25.9 %),  after +4 the week before
```

Kisangani is a river port of about 1.6 million people at the head of navigation on the Congo.
INSP's own EpiEstim already had **Kabondo at Rt 1.67 [0.81–2.85], P(Rt>1) = 92 %** and
Makiso-Kisangani at 1.13. **This is the first week of the outbreak in which an urban cluster
outside the Ituri/Nord-Kivu core grew faster in percentage terms than the national total**, and it
is the reason the Republic of the Congo's hazard is raised in §4.

**Nord-Ubangi spread to a second focus.** The CAR-facing province went 3 → 6 confirmed, and the
three new cases are the new health zone **Yakoma** (3 cases, 0 deaths). Wapinda, the first focus,
is unchanged at 3 / 1. Yakoma sits on the Ubangi at the Uele/Mbomou confluence, **directly opposite
the Central African Republic** and about 100 km downriver from Wapinda. The province **has no Ebola
treatment centre** and reported "ND" for alerts on 31 October.

### 1.7 Surveillance: contact tracing up, laboratory volume sharply down

From the INSP dailies, 25–31 October:

| indicator | Sun | Mon | Tue | Wed | Thu | Fri | Sat | week | previous week |
|---|---|---|---|---|---|---|---|---|---|
| contact follow-up rate | 81.6 | 84.5 | 85.4 | 87.2 | 84.5 | 85.8 | 86.6 | **85.1 %** | 83.4 % |
| suspects investigated / validated | 57.0 | 95.9 | 97.2 | 98.4 | 99.0 | 78.7 | 97.6 | 89.1 % | — |
| transferred / investigated | 78.2 | 52.6 | 52.1 | 47.4 | 65.0 | 57.9 | **44.5** | **56.8 %** | ~50–63 % |
| samples analysed | 479 | 383 | 474 | 488 | 430 | 439 | 421 | **3,114** | 3,563 |

- Contacts under follow-up fell **37,552 → 36,517 (−2.8 %)** — the first contraction of the contact
  list in a month. The follow-up rate **never met the 95 % threshold on any day.**
- **Where the epidemic is growing, follow-up is worst.** On 31 October, by province: Ituri 94.3 %,
  Sud-Ubangi 89.3 %, Haut-Uélé 79.4 %, **Nord-Kivu 79.3 %**, Tshopo 73.0 % — and inside Nord-Kivu,
  **Beni 66.2 %** and **Kalunguta 61.9 %**. Beni is 23 % of the national caseload and has the
  second-worst contact follow-up in the country.
- **Laboratory throughput fell 12.6 % while positivity rose 14.3 % → 16.2 %.** A narrower net at a
  higher yield finding the same number of cases is the mirror image of last week's reading, and it
  is the single largest measured change in the ascertainment pipeline this week.
- **And the cause is printed.** N°170 records the **Kisangani laboratory in "pré-rupture de tampon
  MVE"** (also on 28 October), two Radione platform modules broken and a failing solar regulator
  cutting evening power; and the **Beni laboratory short of RNA-extraction kits and Altona 1.0/2.0
  PCR kits**. The sample fall is a *supply* failure at the two laboratories serving the hottest
  zone and the fastest-growing city — not a deliberate narrowing of the case definition.

### 1.8 What else deteriorated, and it is operational rather than epidemiological

All from the INSP dailies of 25–31 October:

- **Bafwasende (Tshopo).** A nurse was **murdered by the population** during response activities
  (reported in N°164, 25 October), blocking the zone's data transmission; and on **31 October "une
  partie du CTE de Bafwasende a été incendiée par des jeunes de groupes de pression", with two
  escaped confirmed cases still to be found.** INSP's Rt panel puts Bafwasende at **1.96,
  P(Rt>1) = 99 %.**
- **A health-worker strike in Tshopo and Bas-Uélé (29–31 October)** is explicitly cited as
  disrupting contact follow-up; Ituri's **Kasenyi CTE did not report on 30 and 31 October** because
  of a provider strike.
- **Nord-Kivu treatment capacity is nearly full**: 87.3 % occupancy (358/410) with **143 patients
  managed outside a CTE/CT** (145 the day before), 21 critical, and care-pathway data only 71 %
  complete.
- **Safe and dignified burials.** Nord-Kivu **deferred 48 burials to the next day, 38 of them in
  Beni**; four IPC rings were left unopened at Oicha and Mabalako; 0 of 12 decontaminated households
  received a kit. Ituri opened 27 of 33 rings, performed 66 EDS of 91 alerts (72.5 %), swabbed 59
  of 78 bodies and recorded **13 swab failures (16.7 %)**. **Bas-Uélé performed no EDS at all** and
  **has no functioning CTE** — 50 suspects are isolated in ordinary facilities.
- **Ituri has a persisting blood-product stock-out with 39 critical patients.**
- **Vaccination** remains far short of an epidemiological intervention: Ituri's Ervebo campaign
  reached a cumulative 2,448 people (233 on 31 October); Nord-Kivu/Beni 1,000 of 7,105 targeted
  (14.1 %) with 1,600 of 2,600 doses remaining; Bas-Uélé 1,735 of 13,202 (13.1 %) at 25 October.
  Ervebo is rVSV-ZEBOV, a *Zaire*-ebolavirus vaccine, and SAGE concluded on 19 August 2026 that
  evidence was insufficient to support programmatic use against Bundibugyo.

**This is the substantive change of the week and it points in both directions at once.** The
reported count was flat; the *capacity to produce* that count degraded — fewer samples for want of
reagent, a contact list that shrank, a treatment centre burned, a strike, 143 patients outside any
treatment centre. A flat reported series measured through a degrading pipeline is weaker evidence
of a flat epidemic than a flat series measured through an improving one, and §2 and §5 both carry
that asymmetry.

### 1.9 What the agencies say — and the fact that **WHO published nothing this week**

**The single most important agency fact of this window is a negative one: WHO's weekly external
situation report No. 24 does not exist.** The newest is still **No. 23, data as of 19 October**, the
same report the previous run used. The AFRO publications index sorted newest-first shows No. 23 as
the most recent DRC publication of any kind; a search of `afro.who.int` for "Bundibugyo" returns
only reports 08–23; slug probes of the sequence return 404; and nothing anywhere cites a No. 24.
**There is also no new Disease Outbreak News** — DON622 (23 October) remains the last BDBV DON
(DON623, 1 November, is *Shamonda virus in France*, a different disease). **And the revised WHO
rapid risk assessment that DON622 said was "currently being revised" has not been published**, so
the operative assessment is still that of 14 August: DRC **very high**, land-border countries
**high**, rest of region and global **low**.

The practical consequence for this run is in §2.2: **the WHO 21-day candidate is dropped from the
Numbers blend**, because keeping it would mean weighting the identical two-week-old number a second
time, and the week that immediately followed that read came in at 503 against the 525.8 it implied.

What *was* published:

| source | data as of | DRC confirmed cases / deaths | published |
|---|---|---|---|
| **US CDC situation summary** | **31 Oct** | **10,467 / 5,103** | **2 Nov 2026** |
| ECDC multi-country page | 28 Oct | 10,274 / 4,992 | 30 Oct 16:00 |
| Africa CDC situation report | 30 Oct | 10,414 / **5,372** | 1 Nov |
| UKHSA week 43 | week 43 | +508 cases / +285 deaths on wk 42 | 29 Oct |

**US CDC's page, updated 2 November, reproduces the INSP anchor exactly**, and its multi-country
total reconciles to the digit: 10,467 (DRC) + 9 (Kenya) + 20 (Uganda) + 1 (Nigeria) + 1 (France)
= **10,498**, and 5,103 + 2 + 2 = **5,107**, which are the totals it prints. That is an independent
confirmation of the anchor on both metrics.

**The agencies do not agree on the death series, and the disagreement is exactly the 30 October
harmonisation of §1.2.** Africa CDC **adopted** the Ituri revision (3,436 → 3,750, national 5,372);
**ECDC and US CDC did not.** This run uses 5,103 and records the fork.

Narrative, all in window:

- **US CDC (2 Nov):** the outbreak *"is spreading substantially faster than previous Ebola
  outbreaks"* and is *"now the second-largest Ebola outbreak on record"*; DRC passed 1,000 confirmed
  cases within **40 days** of response activation, against roughly 235 days in the 2018 outbreak.
- **MSF (26 Oct):** *"North Kivu now accounts for nearly half of all newly reported cases"*, with a
  CFR there of **59 %**; the *"largest and fastest-spreading Ebola outbreak ever recorded"* in DRC.
  MSF has nonetheless **suspended admissions at Munigi (Goma, 40 beds) "due to the small number of
  active cases"** — the Goma corridor really is quiet.
- **Africa CDC (1 Nov):** *"remains a critically urgent public health situation"*, with active
  transmission in Ituri and Nord-Kivu only; 63 cases and 32 deaths in 24 h.
- **ECDC:** *"it is likely that the outbreak in DRC is larger than is currently being reported"*,
  and DRC's confirmed data are *"under continuous review and harmonisation"*. EU/EEA risk low for
  travellers, very low for residents.
- **WHO SitRep 23, the stale one, still carries both signals.** Its headline is *"The most recent
  seven-day moving average indicates a modest upward trend, suggesting renewed intensification of
  transmission"* and *"The BVD outbreak remains at a critical juncture"*; but the same report
  records weekly confirmed deaths **falling 5.2 %** (233 → 221, 5–11 vs 12–18 October),
  *"reversing the upward trend observed over the preceding two weeks"*, with the community-death
  share going 67.4 % → 61.1 %. Its 21-day comparison (29 Sep–19 Oct vs 8–28 Sep) is cases
  1,328 → 1,466 (+10.4 %) and deaths 644 → 692 (+7.5 %); 50 of 66 health zones reported a case in
  the last 21 days, **31 increasing and 21 decreasing**; largest absolute increases Mandima
  87 → 216, Beni 158 → 194, Mambasa 12 → 45, Mabalako 22 → 47, Oicha 17 → 28.
- WHO's cascade figures (12–18 October, i.e. two weeks before the anchor week) show alerts up
  26.1 % to 23,290, verification 99.1 %, **24-hour isolation and transfer 48.0 % (down from
  48.9 %)**, average daily contacts to follow up 33,611 (up 18.1 %) at **79.0 % follow-up
  performance (down from 81.4 %)**, with *"approximately one in five contacts not reached each
  day"* and *"timely isolation and referral remain a critical weakness in the alert-management
  cascade"*. Safe-burial requests ~180/day in October against ~140 in September, with completion
  rising from ~81 % in early October to **95 % by 19 October**.

**Control measures.** The question the previous run left open stays open: **no extension, lapse or
lifting of Nord-Kivu's seven-day ban on entry from Ituri (19–26 October) was announced anywhere
reachable up to 3 November**, in ACP, RTNC or French- or English-language search. What is new:
**Uganda introduced "new measures at points of entry and measures to restrict movements across the
Uganda–DRC borders"** (ECDC, 27 October); the **TUMAINI Phase 2/3 vaccine trial launched at Bunia
on 23 October** (CEPI); and BARDA awarded an IAVI consortium US$36 m on 28 October. Against that,
Africa CDC records Ervebo coverage at only **11.3 % of expected in Beni** and 14.7 % in Bas-Uélé,
and the DRC's 180-day response plan is costed at **US$1.3 bn**, largely unfunded.

**Coverage gaps, stated.** IOM's domains returned HTTP 403 to every retrieval method available, so
**no points-of-entry screening volumes or border-corridor data were obtained this week** — the
series' usual quantitative input on cross-border movement is missing, and §4 says where that bites.
ReliefWeb returned 403 and its v1 API is decommissioned; ECDC's CDTR weeks 43 and 44 and UKHSA week
44 are not published; no Africa CDC Epidemic Intelligence Weekly Report for the window was located.

### 1.10 The published real-time model — R has crossed back below one

The one independent real-time model of this outbreak, `epiforecasts/BVDOutbreakSize`, published
build **`results-3306` on 31 October 2026** with a **data cut of 25 October**; the rendered site at
[epiforecasts.io/BVDOutbreakSize/dev](https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary)
says "Last updated: 31 October 2026. Data as of: 25 October 2026" (its national estimates page says
30 October). A later tag, `v3.1.0` (2 November), is a **code** release with no forecast attached;
its notes say the model cut-off advances to SitRep 163 (24 October) and the patch structure moves
from a pooled `other` patch to eight province patches.

| quantity | this build (cut 25 Oct) | previous build (cut 20 Oct) |
|---|---|---|
| latest R_t | **0.94–1.06** (30 %), 0.74–1.31 (90 %) | 1.01–1.15 (30 %), 0.78–1.49 (90 %) |
| R_t at the forecast date | **1.02** (90 % CrI 0.74–1.43) on 1 Nov | — |
| latest growth rate | **−0.004 to +0.005 /day** (30 %) | +0.005 /day |
| new confirmed cases, week to 1 Nov | **556** (90 % CrI 379–785) | 658 for the week to 27 Oct |
| new confirmed deaths, week to 1 Nov | 256 (90 % CrI 197–326) | — |
| cumulative infections to the cut | 14,455–29,685 (90 %) vs 10,060 confirmed | — |
| structural (infection-based) CFR | **52.3 %** (90 % CrI 41.0–64.1 %) | 49.1 % (38.0–60.0 %) |
| delay-corrected confirmed CFR | 47.2 % (43.5–51.3 %) | 46.9 % (43.3–50.8 %) |

**R_T has crossed back below one at the 30 % level**, which is the largest model-side change of the
window and reverses last week's crossing. Its posterior cumulative path (from `results-3306`'s
`forecast.csv`, `made_date` 2026-10-25) gives **564 new confirmed cases to 1 Nov, 1,124 to 8 Nov,
1,694 to 15 Nov, 2,273 to 22 Nov — weekly increments of 564, 560, 570, 579, i.e. a flat ~565 a
week.** Its zone-level P(R_t>1) is highest at **Oicha 78 % and Beni 72 %**, then Mabalako 58 %,
Mambasa 45 %, Butembo 42 %, Katwa 41 %, Wamba 38 %, Mandima 34 %, Rwampara 29 %, Bunia 24 %. (It
publishes **no national P(R_t>1)**, so none is quoted here.)

**Its bias has halved but is still signed and large.** Its forecast week, 26 October – 1 November,
implies **477 cases over the six days that are now observed, against an actual 407 — 17 % high**,
where the equivalent figure a week ago was 45 %. Its published skill on the confirmed-case stream
is a relative CRPS against a persistence baseline of **5.22 across releases** (bias +0.38, 90 %
coverage 0.88) and **2.38 frozen** (bias +0.31, 90 % coverage 0.77) — several times *worse* than
persistence, over-predicting at every horizon beyond 14 days, with intervals that are too narrow.
Its own fitted `expected_confirmed_T` at the cut is 10,588–10,876 (30 % CrI) against an observed
10,060, so it over-explains the case stream by about 6 % internally, while its
`expected_confirmed_deaths_T` of 4,575–4,688 sits about 5 % *below* the observed 4,887.

That is why the published-model candidate carries a weight of 0.07 in §2.2, up only slightly from
0.05, despite now agreeing with this run on *shape*.

Two further quantities from this build are used in deliverables 4 and 5 and are set out there: the
national **DRC reporting fraction** (30 % CrI 0.531–0.639) and the **share of eventual reports
arriving within 7 days** (30 % CrI 0.542–0.558).

---

## 2. Deliverable 1 — Numbers

### 2.1 The model

One Monte-Carlo simulation of **200,000 paths** (seed 20261103) generates weekly-new reported
confirmed cases and deaths for `+1..+4`, and the same paths drive Turning points and Spillover:

```
d        ~ Normal(MU_DRIFT, TAU_DRIFT)                   path-level regime
g_k      = G_LONG + (d − G_LONG) · PHI^(k−1)             persistent drift, reverting to G_LONG
log L_k  = log L_{k−1} + g_k + η_k ,  η ~ N(0, SIGMA_LEVEL)
C_k      ~ NegBin(mean = L_k, size = NB_SIZE_CASES)      reported count

R        ~ LogNormal(log RATIO_0, RATIO_SD), clipped to [0.30, 0.70]
base_k   = LAG_W · L_{k−1} + (1 − LAG_W) · L_k           deaths lag cases ~half a week
D_k      ~ NegBin(mean = R · r_k · base_k, size = NB_SIZE_DEATHS),  r_k ~ LogN(0, RATIO_WEEK_SD)
```

`C_0`/`D_0` are the **observed** anchor-week counts, 503 and 262. Cumulative = anchor + Σ new **on
every path**, so `+1` cumulative equals anchor + `+1` new at every quantile, and cumulative
quantiles are non-decreasing by construction. Deaths are tied to cases through the *reported*
death-to-case ratio rather than modelled independently, which keeps the reported CFR inside its
historical band on every path.

### 2.2 The central path

Eight candidates for the week ending 7 November, blended **in logs**. The candidate values are
arithmetic on the observed series or quotations from a named source; **the weights are the
judgment**.

| candidate | value | weight | what it is |
|---|---|---|---|
| flat | **503.0** | 0.28 | the anchor week, fully observed |
| continuation | 497.1 | 0.10 | one more step of the last log step (−0.012) |
| level reversion, 4 wk | 480.8 | 0.12 | mean(434, 477, 509, 503) |
| level reversion, 3 wk | 496.3 | 0.09 | mean(477, 509, 503) |
| **trend, 4 wk** | **544.7** | 0.08 | the 4-week log-linear fit, next step |
| **trend, 6 wk** | **539.0** | 0.09 | the 6-week fit |
| trend, 8 wk | 471.2 | 0.17 | the 8-week fit |
| published model | 560.0 | 0.07 | epiforecasts `results-3306`, week-2 increment |

```
log-blend = 503.6
× SHADE_SURVEILLANCE 0.990  × SHADE_CONTROL_MEASURES 1.000
→ PLUS1_CENTRAL = 498.6     MU_DRIFT = log(498.6/503) = −0.00886  (×0.9912/week)
```

**Two structural changes, both documented in the run file.**

**(a) The single eight-week trend candidate becomes the three nested windows (4, 6, 8) that already
define `G_NOW` in Turning points.** The windows now disagree *by sign* — +5.1 %, +4.3 %, −0.4 % per
week — so representing "the trend" by the eight-week window alone silently asserted the most
negative of the three. Carrying all three, at weights that still give the longest window half of the
trend mass (0.17 of 0.34), keeps Numbers and Turning points reading **one** trend estimate instead
of two. The eight-week window keeps the largest share because it is the only one that spans a full
turn of this series' oscillation, and because the short windows are measuring a recovery from a
single low week (395, w/e 26 September) that no longer describes the level.

**(b) The WHO 21-day candidate is dropped**, because WHO published nothing (§1.9). Keeping it would
weight the identical two-week-old +10.4 % a second time, and the week that followed that read came
in at 503 against the 525.8 it implied. Its 0.10 goes to the trend windows.

**The two shades.**

- `SHADE_SURVEILLANCE = 0.990` (−1.0 %), **reversing last run's +1.5 %**. The driver is the
  laboratory, and the cause is printed: samples analysed fell 12.6 % while positivity rose
  14.3 % → 16.2 %, with the **Kisangani laboratory in "pré-rupture de tampon MVE"** and the **Beni
  laboratory short of RNA-extraction and Altona PCR kits** — the two laboratories serving 23 % of
  the national caseload and the fastest-growing city. Add the Bafwasende CTE fire, the
  Tshopo/Bas-Uélé strike, Kasenyi CTE not reporting, 13 Ituri swab failures and a contact list that
  contracted 2.8 %. Against that, contact follow-up *rose* (83.4 % → 85.1 %). **The sign is
  genuinely two-sided** — a reagent stock-out resolved inside the horizon produces a *backlog
  rebound*, not a continuing shortfall — so the shade is only 1.0 %, five cases, because most
  ascertainment loss from a laboratory queue is **delay** (deliverable 5) rather than permanent
  non-reporting (deliverable 4).
- `SHADE_CONTROL_MEASURES = 1.000`, **exactly neutral, as a judgment and not a default**. Nord-Kivu's
  seven-day ban on entry from Ituri ran 19–26 October and **Beni grew 46 % through it**; no
  extension, lapse or lifting was announced anywhere reachable; and the Africa CDC emergency
  ministerial of 28 October agreed to **keep borders open**, with its Director-General saying "we
  are not winning" and its US$518 m plan less than half funded. Whatever downward pressure control
  exerts inside four weeks is carried by `G_LONG`, not asserted twice.

**`G_LONG = −0.008`, raised again from −0.015 and now within a hair of zero.** The arithmetic case
is that the eight-week slope is now −0.0040 (it was −0.0224 a week ago) and the nine-week slope
−0.0135, while the four- and six-week slopes are +0.0508 and +0.0428: a long-run pull of −0.015 was
steeper than the *longest* window supports. It is not set to zero or above because INSP's own
EpiEstim puts the five largest zones at or below one (Mandima 0.95, Beni 1.02, Bunia 0.94, Rwampara
0.82, Katwa 0.93), national safe-burial completion reached 95 % by 19 October, and the published
model's R_T has crossed **back below one** at the 30 % level. At −0.008/week — a halving time of 87
weeks — it moves the weekly count by about sixteen cases over the whole four-week horizon.
**This run does not forecast a decline. It forecasts a high plateau with a very slight downward tilt
and wide bands on both sides.**

### 2.3 Deaths, and the cross-check that fixes `RATIO_0`

`RATIO_0` is **not a free parameter**: it is computed as the value that reproduces an independently
constructed death blend — the *same eight candidates at the same weights* run on the death series,
times the same surveillance shade.

| candidate | value | | candidate | value |
|---|---|---|---|---|
| flat | 262.0 | | trend, 4 wk | 294.2 |
| continuation | 245.2 | | trend, 6 wk | 287.7 |
| level reversion, 4 wk | 247.3 | | trend, 8 wk | 245.8 |
| level reversion, 3 wk | 255.7 | | published model | 256.0 |

```
death log-blend = 259.2  × 0.990 = 256.7
base₁ = 0.45 × 503 + 0.55 × 498.6 = 500.6
RATIO_0 = 256.7 / 500.6 = 0.5127      →  +1 central deaths = 256.6
```

The two routes to the `+1` death forecast agree **by construction**, which is the check that the
ratio model is not quietly importing a different view of the death series than the case series.

The observed Sunday–Saturday reported death/case ratios are 0.469, 0.503, 0.475, 0.511, 0.447,
0.512, 0.472, 0.550, 0.521 — mean 0.495, log-sd 0.0650, four-week mean **0.514**. The derived
0.5127 lands on the four-week mean almost exactly. **The previous run's 0.527 was scored at 0.521**
— right direction, right size — so this is a small continuation of the same move, not a reversal.
What keeps it above the nine-week mean of 0.495: Nord-Kivu (cumulative CFR 55.7 %, MSF puts it at
59 %) is now 45.3 % of national new cases; the national cumulative CFR rose again, 48.6 % → 48.8 %;
and the published model's structural CFR is 52.3 % with a delay-corrected confirmed CFR of 47.2 %.
What keeps it below the anchor week's 0.521: the ratio has already begun reverting (0.550 → 0.521)
and the eight-week death slope is +0.006, i.e. flat.

`RATIO_SD` and `RATIO_WEEK_SD` are both **trimmed 0.065 → 0.060**: the empirical log-sd over nine
weekly ratios is 0.0650, which the two components together already exceed, and the event that
widened them — the largest single-week ratio move of the series — reverted exactly as forecast.

### 2.4 Why the intervals widen the way they do

| horizon | cases: 50 % band | width ÷ median | 90 % band | width ÷ median |
|---|---|---|---|---|
| +1 | 431 – 571 | 0.28 | 351 – 697 | 0.70 |
| +2 | 398 – 608 | 0.43 | 292 – 825 | 1.08 |
| +3 | 372 – 639 | 0.55 | 252 – 943 | 1.42 |
| +4 | 353 – 663 | 0.64 | 223 – 1,042 | 1.70 |

Three variance sources behave differently with horizon, which is the whole shape of the table:

- `NB_SIZE_CASES` (counting noise, cv ≈ 0.095 at a mean of 500) is **present at every horizon and
  never accumulates** — it is most of the `+1` width and almost none of the `+4` width.
- `SIGMA_LEVEL` (0.100) is a **random walk**: its contribution grows as √h.
- `TAU_DRIFT` (0.150) is a **path-level regime uncertainty** that compounds *linearly* in the
  exponent, damped by `PHI = 0.75` as the drift reverts to `G_LONG`. It is the term that dominates
  by `+4`, and it is why the upper tail stretches faster than the lower one: a path that is
  genuinely growing at +10 %/week compounds, while a path declining at −10 %/week only decays.

Cumulative bands are much tighter in relative terms (`+4` 90 % band 11,638–13,884, ±9 %) because the
anchor, 10,467, is known exactly and only the increment is uncertain.

**Right-truncation is not applied to Numbers**, and §7.4 explains why: on the report-date basis a
late case enters as a *new* case on its entry date and never revises the week it belongs to, so a
completed reported week is final.

### 2.5 Ascertainment inside the Numbers forecast

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through
*changes* in reporting over the window. **This run assumes a one-off −1.0 % case-ascertainment step
(`SHADE_SURVEILLANCE`) and stable ascertainment thereafter**, with no separate death-side term — the
death-side reporting change is carried in `RATIO_0`. §7.2 works through the consequence for the
reported death-to-case relationship.

---

## 3. Deliverable 2 — Turning points

### 3.1 The current dynamics, per metric

Regimes are read off **new reported confirmed cases** and, for deaths, **new reported confirmed
deaths** — never the cumulative series — and each metric's regime is determined from its own series.

**New confirmed cases (Sun–Sat): 563 596 472 395 477 434 477 509 503.**
Nested log-linear windows: 4 wk **+0.0508**, 6 wk **+0.0428**, 8 wk **−0.0040**; the estimator is
their equal-weighted mean, `G_NOW = +0.0298` per week. At +3.0 %/week the nominal doubling time is
**23 weeks**; the R_t proxy with a ~15-day serial interval is `exp(0.0298 × 15/7)` = **1.066**.

**New confirmed deaths (Sun–Sat): 264 300 224 202 213 222 225 280 262.**
Windows: 4 wk **+0.0716**, 6 wk **+0.0610**, 8 wk **+0.0063**; `G_NOW = +0.0463`, an R_t proxy of
**1.104**. **The two metrics still do not share a regime, but the gap narrowed**: +3.0 % against
+4.6 % per week, where a week ago it was +1.0 % against +3.8 %. Both metrics *fell* in the anchor
week; both short-window estimators still point up.

**`G_NOW` for cases rose from +0.0103 to +0.0298 in a week in which the observed count fell 1.2 %,
and the rise is mostly mechanical.** The eight-week window dropped the 596 of 12 September, and the
four- and six-week windows now sit entirely on the recovery from the 395 trough of 26 September.
This is **stated rather than corrected**: changing the estimator in the week it moves against the
latest observation is exactly how a trend rule gets fitted to its own output. The estimator has been
unchanged for seven runs and is now also, through §2.2, the trend read that Numbers uses.

**The outside check.** The published model puts R_T at 0.94–1.06 (30 % CrI) at its 25 October cut
and 1.02 (90 % CrI 0.74–1.43) on 1 November, with a latest growth rate of −0.004 to +0.005 per day
at 30 % — i.e. indistinguishable from zero, against this estimator's +0.0043/day. **The estimator is
kept as computed rather than nudged toward the model, and the gap is carried in `TREND_BAND`.**

### 3.2 How the probabilities follow from the Numbers distribution

Each of the **same 200,000 paths** that produced the Numbers quantiles is classified into exactly
one regime, and the path weights are summed. **The median path is never classified on its own.**
Precedence, applied in this order to the net log change `r_h = log(W_h / W_0)` and the realised
average weekly rate `g_h = r_h / h`:

1. `continued_trend` if `|g_h − G_NOW| ≤ band(h)`, with `band(h) = sqrt(TREND_BAND² + SIGMA_OBS²/h)`
2. `plateau` if `|r_h| ≤ PLATEAU_BAND` (0.10)
3. `reacceleration` if `r_h > 0`, else `peak_decline`

`TREND_BAND = 0.0468`, **narrowed from 0.059, and computed rather than chosen**: the four-way mean
of two measures per metric of how well the current regime is known —

| | 2 sd across the three nested windows | 2 se of the 6-week fit |
|---|---|---|
| cases | 0.0592 | 0.0292 |
| deaths | 0.0700 | 0.0287 |

mean **0.04678**. The six-week fits tightened sharply on both metrics (cases 0.0413 → 0.0292, deaths
0.0422 → 0.0287) because the series has spent four weeks in a narrow band, while the cross-window
disagreement grew slightly. One shared band is used because the spec asks for one rule.
`SIGMA_OBS = 0.11` widens the band at short horizons because **one noisy reported week is not a
regime change**.

The resulting `continued_trend` corridors, printed by `run_2026_11_03.py`:

| horizon | band | cases corridor | deaths corridor |
|---|---|---|---|
| +1 | 0.1195 | 460 – 584 | 243 – 309 |
| +2 | 0.0908 | 445 – 640 | 240 – 345 |
| +3 | 0.0789 | 434 – 697 | 238 – 381 |
| +4 | 0.0722 | 425 – 756 | 236 – 421 |

**The `+1` central paths — 499 cases and 257 deaths — sit comfortably inside `continued_trend` on
both metrics.** That is the honest statement that **a high plateau *is* the current regime**, and
that a second flat week would be its continuation rather than a change.

### 3.3 Why `plateau` is 0.02 / 0.06 at `+1` and 0.00 afterwards

Under the spec's precedence, `plateau` can only be non-empty where the region `|r| ≤ 0.10` escapes
the continued-trend region, which needs `band(h) < 0.10/h + |G_NOW|`. At `+1`, with band 0.1195 and
`G_NOW` +0.0298 on cases, a thin sliver survives for net log changes between −0.100 and −0.0898; for
deaths, with `G_NOW` +0.0463, the sliver runs −0.100 to −0.0733, which is why deaths get 0.06 and
cases 0.02. At `+2` and beyond `0.10/h` falls faster than the band, the plateau region is entirely
contained in `continued_trend`, and **plateau prints 0.00 at +2, +3 and +4 on both metrics.** This
is derived, not excused: **when the current regime is itself close to flat, a flat outcome is
continuation, not change.**

### 3.4 The published probabilities, and the arithmetic tying them to Numbers

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.43 | 0.57 | 0.02 | 0.34 | 0.21 |
| cases | +2 | 0.42 | 0.58 | 0.00 | 0.38 | 0.20 |
| cases | +3 | 0.42 | 0.58 | 0.00 | 0.39 | 0.19 |
| cases | +4 | 0.44 | 0.56 | 0.00 | 0.39 | 0.17 |
| deaths | +1 | 0.48 | 0.52 | 0.06 | 0.33 | 0.13 |
| deaths | +2 | 0.45 | 0.55 | 0.01 | 0.41 | 0.13 |
| deaths | +3 | 0.43 | 0.57 | 0.00 | 0.44 | 0.13 |
| deaths | +4 | 0.43 | 0.57 | 0.00 | 0.45 | 0.12 |

**These can be recovered from the published Numbers CSV alone**, which is the strongest possible
statement that the two deliverables are one object. Reading the mass below and above the `+1`
corridor boundaries off the published `cases,new,+1` and `deaths,new,+1` quantile rows by linear
interpolation:

```
cases  +1:  P(W₁ < 460) = 0.357   against published plateau 0.02 + peak_decline 0.34 = 0.36
            P(W₁ > 584) = 0.217   against published reacceleration 0.21
deaths +1:  P(W₁ < 243) = 0.385   against published plateau 0.06 + peak_decline 0.33 = 0.39
            P(W₁ > 309) = 0.134   against published reacceleration 0.13
```

All four agree to within 0.005 — the residual is the 2-decimal rounding and the linear
interpolation between published quantiles.

**Reading the table.** `peak_decline` runs 0.34–0.39 on cases and rises to 0.45 on deaths by `+4`;
`reacceleration` *falls* with horizon on both metrics (0.21 → 0.17 and 0.13 → 0.12). That shape is
the direct consequence of `G_NOW` being positive while `G_LONG` is −0.008: at long horizons the
drift reverts toward a slightly negative long-run rate, so the paths that *continue* the current
+3 %/week regime become relatively rarer than the paths that fall away from it, and the asymmetry
grows. **The probabilities need not be monotone across horizons — they are point-in-time — and
`continued_trend` on cases is indeed 0.43, 0.42, 0.42, 0.44.**

**The honest summary of this deliverable is that it is close to a coin-flip on both metrics at every
horizon, and that is the right answer for a series that has printed 477, 509, 503 in three weeks
while its own four-week and eight-week trend estimates disagree by five percentage points a week.**

---

## 4. Deliverable 3 — Spillover

### 4.1 The neighbour set

The DRC's **nine land neighbours**: Uganda, Central African Republic, South Sudan, Rwanda, Republic
of the Congo, Burundi, Tanzania, Zambia, Angola — listed in this run's assessed order of importation
risk. Uganda is **in** (its own outbreak closed in July 2026, and the spec's `imported_case` event
explicitly covers countries that have had cases before). **Kenya is out** (no DRC land border)
although it has 9 confirmed cases and 2 deaths, and **Nigeria is out** (no land border) although it
confirmed a case on 20 October. Tanzania's frontier with DRC runs across Lake Tanganyika with no
land crossing, but it is a neighbour on the spec's definition and is kept.

### 4.2 The base rate, and what changed outside DRC

In the whole outbreak exactly **one** of the nine has confirmed a case: Uganda, May–July 2026, 20
confirmed / 2 deaths, last case confirmed 21 June. **That is nineteen consecutive weeks of
neighbour-zero, through the outbreak's largest weeks.** Verified for this window three ways, all
published 27 October – 2 November: the US CDC situation summary (updated 2 November, counts as of
31 October), the ECDC multi-country page (updated 30 October), and a country-by-country search in
English, French and Portuguese. **No confirmed, probable, suspected or alert BDBV case was reported
in any of the nine in the window.**

Five things nonetheless moved the numbers.

**(a) The Nigeria genomics point at Uganda.** Nigeria's health minister stated on **23 October**
(Reuters) that genomic analysis shows the Nigerian virus **differs from Kenya's index case by one
mutation** — the first genetic link between two exportations. Africa CDC's Director-General said the
same day that the Nigerian patient stayed in Kampala and **"never visited the DRC"**, and that
Africa CDC is investigating whether she and the Kenyan index **both transited Entebbe on
3 October**; she had been travelling in Uganda with her husband (France24, 26 October). Uganda's
health ministry disputes the reading (25 October) and **no Africa CDC conclusion has been
published.** If the published evidence is right, an undetected infectious person was in Uganda in
early October — ten weeks after Uganda declared its outbreak over — and produced **two international
exportations and zero detected Ugandan cases.**

**(b) Nord-Ubangi doubled by opening a second focus on the CAR river frontier.** 3 → 6 confirmed,
the new cases forming the new health zone **Yakoma** on the Ubangi at the Uele/Mbomou confluence,
~100 km downriver from Wapinda — and it entered the table *retrospectively*, on 28 October, in a
report whose narrative said no new health zone had been touched. **The province has no Ebola
treatment centre, never appears in the DRC's own point-of-entry screening table, and prints "ND" in
the national alerts table**: an affected province with no measured surveillance. The absconded
Wapinda patient of 26 October has **no published follow-up**, and **CAR has still made no public
statement about the cluster**.

**(c) Kisangani grew 26 %** (§1.6), putting a river-port city of 1.6 million on the corridor to
Kinshasa and thence Brazzaville.

**(d) Kenya's overseas contacts are nine, not eight, and five are in this neighbour set**: 4 in
Uganda, 1 in Tanzania (the rest Dubai, 2 × Thailand, Italy), all IHR-notified. One Ugandan national
crossed at Namanga on a South Sudanese phone number. **Kenya's 42-day countdown has not started.**

**(e) The region decided not to close borders.** The Africa CDC emergency ministerial of 28 October
agreed to keep borders open; its Director-General said "we are not winning"; its US$518 m six-month
plan is less than half secured, with about US$54 m earmarked for neighbour preparedness. Separately,
from **3 November 23:59 EST** all US-bound passengers must attest to no DRC presence in the prior 21
days.

**And one thing cuts the other way, hard.** **Two importations have now produced no community
transmission anywhere.** Nigeria's index was symptomatic in Abuja for **thirteen days** before
confirmation, has 62 listed contacts, and **has produced no secondary case**; monitoring ends
13 November. All eight of Kenya's secondary cases were **already in quarantine at onset** and Kenya
reports no community spread. That is the strongest evidence this deliverable has ever had, and it
cuts the conditional local-transmission probabilities.

### 4.3 How the DRC trajectory enters each neighbour's probability

The link is **mechanical, not narrative**. For neighbour *i* and week *k*,

```
h_ik = SPREAD_HAZARD[i] × (C_k / C_0) ^ EXPOSURE_ELASTICITY
```

evaluated on the **same simulated case paths** as Numbers and Turning points. Three consequences:

- The near-flat central path of §2 barely decays any neighbour's hazard, so the cumulative
  probabilities rise close to linearly (Uganda 0.048 → 0.094 → 0.139 → 0.180).
- The `reacceleration` paths of §3 — 0.17–0.21 on cases — **are** the paths on which every
  neighbour's hazard is highest, so the spillover numbers already contain the turning-point
  uncertainty.
- `ANY_NEIGHBOUR` is the **path fraction** with ≥ 1 event, so the positive dependence induced by
  that shared driver is built in rather than assumed away.

`EXPOSURE_ELASTICITY` is **lowered 0.80 → 0.75**. Core and periphery diverged again, and more
sharply: the national total *fell* 1.2 % while the Beni–Butembo–Kasindi axis took **206 of 503 cases
(41.0 %)** with Beni alone up 46 %, Kisangani up 26 %, and a new border focus opening at Yakoma. A
lower elasticity passes less of any national decline through to the border, which is what the
geography supports. It is not lowered further because the mechanism is real in the other direction
too — a genuine national reacceleration *would* raise border exposure, and that coupling is what
makes `ANY_NEIGHBOUR` dependent rather than independent.

### 4.4 Per neighbour

| # | neighbour | hazard /wk | change | the dated reason |
|---|---|---|---|---|
| 1 | Uganda | **0.0495** | +7.6 % | genomics; the Kasindi corridor; 4 Kenyan contacts |
| 2 | Central African Republic | **0.0245** | +19.5 % | Yakoma opens on the Ubangi; no ETC; no surveillance |
| 3 | South Sudan | **0.0185** | −2.6 % | Haut-Uélé interior only; Dungu silent 5+ weeks |
| 4 | Rwanda | **0.0103** | −1.9 % | Goma zero again; MSF suspends Munigi admissions |
| 5 | Republic of the Congo | **0.0092** | **+35 %** | Tshopo 4 → 15; Kisangani +26 %; Bafwasende R_t 1.96 |
| 6 | Burundi | **0.0072** | −2.7 % | Sud-Kivu dormant since 29 May; no item since 1 June |
| 7 | Tanzania | **0.0045** | +2.3 % | one Kenyan contact; Travel Advisory No. 18 |
| 8 | Zambia | **0.0028** | −3.4 % | nearest province ~1,000 km; only 2026 event was negative |
| 9 | Angola | **0.0022** | 0 | **no Ebola item for Angola anywhere in 2026** |

**Uganda, raised to 0.0495.** The genomic link above; the hottest DRC transmission is on the Uganda
axis and grew again (Beni +117 with 70 deaths, Oicha +23, Mabalako +18, Butembo +15, **Mutwanga
+13 — and Mutwanga sits *on* the border in the Rwenzori, on the Kasindi–Mpondwe road**); INSP's Rt
panel puts Mutwanga at 1.49 (P = 97 %) and Oicha at 1.34 (96 %), and the published model's
zone-level P(R_t>1) is highest at **Oicha 78 % and Beni 72 %**; four of Kenya's nine overseas
contacts are in Uganda; and **Kikuube district has more than 24 illegal landing sites on Lake Albert
with night crossings between 23:00 and 06:00**. Against that — and these are the strongest mitigants
of any neighbour — **Ituri's own Uganda-facing zones went quiet** (Aru +2 after +12, Ariwara 0,
Mahagi 0, Tchomia +1), so the Lake Albert / West Nile channel cooled even as the Kasindi one heated;
the 25 October regime (21-day quarantine at the traveller's own expense, essential travel only, a
transit ban, passenger locator forms); **new in this window, the 28 October Kagadi / Lake Albert
measures** — cargo only, boats capped at two crew, both screened with 7-day monitoring, six marine
officers per landing site, 33 licensed boats at Ndaiga and round-the-clock UPDF Marine patrols;
three Ugandan treatment units with 240 beds operating *inside* DRC; and all 60 Ugandan contacts of
the Kenyan index discharged on 25 October with none positive.
**Level check:** 0.0495/week gives P(import by +4) = 0.18, and at nineteen weeks of observed zero
`exp(−19 × 0.0495)` = 0.39 — the record is comfortably consistent. The ~0.08/week implied by the
Lancet ensemble's 94 % over 12 weeks would give 0.22, which nineteen weeks of zero makes hard.

**Central African Republic, raised to 0.0245** — the largest proportional raise, on a dated DRC-side
event (Yakoma, above). **The mitigant is new and real, which is why the raise is 0.0040 and not
0.0080:** AFP filmed **active screening on 29–30 October at the M'Poko Bac landing stage at Bimbo,
Bangui** — passengers disembarking one by one, handwashing, a briefing, a temperature and
registration tent and a questionnaire, **on both arrivals and departures**, staffed by Eaux et
Forêts, Customs, Civil Protection and the internal security forces. That is the **first CAR-side
operational activity documented in this series.** Against it: Bangui is ~700 km downriver from
Yakoma, the frontier is over 1,500 km and described as largely unmonitored, CAR's own epidemiologist
is quoted "on n'est jamais prêts", and the January–April preventive campaign used **Ervebo**, a
Zaire-ebolavirus vaccine of unproven value against BDBV.

**Republic of the Congo, raised 35 % to 0.0092** — the other big mover. Its risk runs through the
river system and the leading indicator reversed hard: **Tshopo went 4 → 15 new cases, and the growth
is urban Kisangani** (58 → 73, +25.9 %), the head of navigation on the Congo. INSP's Rt panel has
Kabondo at 1.67 (P = 92 %), Makiso-Kisangani at 1.13, and **Bafwasende at 1.96 (99 %)** — a zone
where part of the treatment centre was burned on 31 October and two confirmed cases absconded.
Nord-Ubangi's Yakoma is upriver on the same system. **Last run cut this hazard precisely because
Tshopo stalled at +4; that reason has gone.** Against: the Brazzaville–Kinshasa flow is conditional
on **Kinshasa** being seeded, which has not happened in eight months; Fanelli et al. place the
Republic of the Congo **outside** the continental high-risk quartile, alone among the land
neighbours; and a CEMAC preparedness workshop ran in Brazzaville 13–16 October with 119 participants
from six CEMAC states plus DRC, Burundi and São Tomé. No other item dated in the window exists.

**South Sudan, trimmed to 0.0185.** The DRC-side driver weakened for a third week: Haut-Uélé
contributed 24 cases against 28, **all in interior zones** (Wamba 13, Isiro 5, Pawa 4) — **Dungu,
the border zone, took zero and still stands at one cumulative case, now silent for more than five
weeks.** Bas-Uélé took zero. **No South Sudan-specific item of any kind dated in the window was
found.** Still third, because the corridor volume is the largest of any DRC land border, Western
Equatoria is kilometres from it, and Fanelli et al. place South Sudan in the largest readiness gap
of the nine. Juba airport and key points of entry run temperature screening and health declaration
forms (ECDC, 27 October).

**Rwanda, 0.0103.** Nord-Kivu is the Rwanda-facing province and it is now half the epidemic — but
the growth is in the **north** of Nord-Kivu, ~350 km from Goma; **Goma took zero new cases again**
and still stands at one cumulative; Sud-Kivu has been dormant at three cases since 29 May. The
decisive in-window datum is that **MSF suspended admissions at its 40-bed Munigi unit in Goma "due
to the small number of active cases"**. The exposure is corridor volume — Goma–Gisenyi is one of
Africa's busiest land crossings, with over 665,000 travellers screened via UHAI by 12 October — not
adjacent incidence. **No Rwanda-specific item dated in the window exists**, and the Rubavu–Goma
crossing's status is contradicted across sources and unresolved.

**Burundi, 0.0072.** Nearest transmission is Sud-Kivu's three cases in Miti-Murhesa, ~100 km from
Gatumba, nothing new since 29 May; the pathway is transit via Goma or Bukavu, and Goma is quiet.
**No Burundi-specific item dated in the window exists; the most recent national item of any kind is
1 June 2026**, and no item on the Bukavu or Uvira crossings exists at all. Fanelli et al. put
Burundi among the three largest readiness gaps in Africa — reflected in `LOCAL_GIVEN_IMPORT`.

**Tanzania, 0.0045.** Nearest affected DRC province ~700 km away across a lake. The one new datum is
long-range: one of Kenya's nine overseas contacts is in Tanzania, IHR-notified. Travel Advisory
No. 18 (17 October) requires an online health declaration from all arrivals by air, land and sea and
21-day follow-up for high-risk travellers.

**Zambia, 0.0028.** Five formal DRC crossings screened; nearest affected province ~1,000 km; its
only 2026 event is two suspected cases on 30 May, **both negative**. High healthcare capacity and
high emergency preparedness in Fanelli et al.

**Angola, 0.0022, held.** **Angola is the largest information void of the nine and the void is not a
week long but a year**: no Ebola item for Angola dated anywhere in 2026 was found in Portuguese,
English or French; the most recent record of any kind is a September 2025 point-of-entry assessment
in Lunda Norte. The hazard is **held rather than cut, because the absence is of information, not of
risk.**

### 4.5 Local transmission given importation

| neighbour | P(local \| import) | | neighbour | P(local \| import) |
|---|---|---|---|---|
| Central African Republic | 0.67 | | Uganda | **0.44** |
| South Sudan | 0.62 | | Rwanda | 0.39 |
| Burundi | 0.60 | | Zambia | 0.37 |
| Republic of the Congo | 0.57 | | Tanzania | 0.37 |
| Angola | 0.49 | | | |

**The ordering is almost the reverse of the importation ordering, and that inversion is the
substantive point of this deliverable: the countries most likely to receive a case are not the ones
least able to hold it.** The ranking follows Fanelli et al. (medRxiv v2, 4 September 2026), the one
quantitative readiness assessment covering eight of the nine, which finds readiness **uncorrelated**
with risk (r = 0.12, p = 0.42), the largest gaps in South Sudan, Burundi and CAR, and Zambia and
Tanzania combining importation risk with high healthcare capacity and preparedness. It **excludes
Uganda entirely**, which is why Uganda's value is set from the Ugandan evidence instead.

**Every value except Uganda's is trimmed by a further 0.02**, on the evidence in §4.2(f): two
importations into well-resourced systems have produced zero community transmission between them, and
Nigeria's 62-contact, thirteen-day-symptomatic index has now gone most of two incubation periods
without a secondary case. The trim is only 0.02 because neither country is a low-capacity neighbour
and Kenya's 42-day countdown has not started. **Uganda is raised again, 0.42 → 0.44**, against that
trend: in the scenario the genomics point to, a first confirmed Ugandan case would be found as part
of an *existing undetected chain* rather than at a border post, so local transmission would already
have happened when the importation is recorded.

`LOCAL_LAG_WK` is held at **2.0** weeks — one serial interval plus the confirmation delay — still
consistent with Kenya (importation confirmed 6 October, first locally acquired case confirmed
14 October).

### 4.6 The published numbers, and the `ANY_NEIGHBOUR` bounds

| event | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda, imported | 0.048 | 0.094 | 0.139 | **0.180** |
| CAR, imported | 0.024 | 0.048 | 0.071 | 0.095 |
| South Sudan, imported | 0.019 | 0.037 | 0.055 | 0.072 |
| **ANY_NEIGHBOUR, imported** | **0.121** | **0.227** | **0.320** | **0.402** |
| **ANY_NEIGHBOUR, local** | 0.026 | 0.065 | 0.111 | **0.160** |

The dependence assumption is stated and checkable: **`ANY_NEIGHBOUR` is the fraction of simulated
paths on which at least one neighbour has the event**, with the shared DRC incidence path as the
common driver. The spec's bound holds at every horizon on the *published, rounded* values:

```
imported      +1  max 0.048 ≤ ANY 0.121 ≤ Σ 0.127      +4  max 0.180 ≤ ANY 0.402 ≤ Σ 0.490
local         +1  max 0.008 ≤ ANY 0.026 ≤ Σ 0.027      +4  max 0.052 ≤ ANY 0.160 ≤ Σ 0.172
```

At `+4` the gap between `ANY` (0.402) and `Σ` (0.490) is the positive dependence, which is visible
and modest; at `+1` the two nearly coincide because at small hazards the events barely overlap.

### 4.7 Drivers that could not be assessed

Stated so the absences are not read as zeros:

- **IOM's entire publication series was unreachable this week** (HTTP 403 to every method tried), so
  there are **no point-of-entry screening volumes, border-alert counts or mobility-corridor findings
  for any neighbour** in this run. That is the series' usual quantitative input on cross-border
  movement, and it is simply missing.
- **No WHO weekly situation report was published**, so there is no updated neighbour-readiness table
  and no updated regional prioritisation; WHO's formal risk assessment still dates from 14 August.
- **Five of the nine — Rwanda, Burundi, Republic of the Congo, Tanzania and Zambia — produced no
  public information at all dated in the window, and Angola has produced none in 2026.**
- CAR has made no statement about the Nord-Ubangi cluster; the absconded Wapinda patient's fate is
  unpublished; no Africa CDC conclusion on the Nigeria exposure country is published.
- The Lancet ensemble's per-country probabilities are paywalled and were read from secondary
  reporting; **Uganda's 94 % is secondary-sourced only.**
- There is **no Bundibugyo vaccine**. Ervebo is rVSV-ZEBOV, a *Zaire*-ebolavirus vaccine, and SAGE
  concluded on 19 August 2026 that evidence was insufficient to support programmatic use for BVD.
  **No neighbour reported any BDBV-relevant health-worker vaccination in the window.**

---

## 5. Deliverable 4 — Underreporting (present-state nowcast)

### 5.1 Construction

**One reporting-rate distribution per metric**, given as (median, lo90, hi90) and expanded to the 19
quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median. It honours all three inputs to machine precision, lives in
(0, 1) by construction and is monotone in *q*, so every published quantile is a direct, checkable
transform of three stated numbers. The other two quantities are **exact monotone decreasing
transforms**, so their quantile columns flip sides:

```
underreporting_rate[q]   = 1 − reporting_rate[1−q]
underreporting_factor[q] = 1 / reporting_rate[1−q]
```

**Reports still pending are not underreporting** — they belong to deliverable 5.

| metric | median | lo90 | hi90 | previous run |
|---|---|---|---|---|
| cases | **0.395** | 0.250 | **0.620** | 0.395 / 0.250 / 0.580 |
| deaths | **0.650** | **0.430** | 0.885 | 0.660 / 0.450 / 0.890 |

### 5.2 Cases: the median held, the band widened

**The two sides of the evidence moved in opposite directions this week, and the honest summary is
"the centre did not move, the uncertainty grew."**

**Against a higher rate**, all dated in the anchor week: laboratory throughput fell **12.6 %** on
printed **reagent stock-outs at the Beni and Kisangani laboratories** while positivity rose
14.3 % → 16.2 %; the contact list **contracted** 37,552 → 36,517; contact follow-up in Nord-Kivu was
79.3 % with **Beni at 66.2 %** and Kalunguta at 61.9 % — *the worst follow-up in the country is in
the zone carrying 23 % of its cases*; a treatment centre was partly **burned at Bafwasende** with
two confirmed cases absconded; a health-worker strike ran in Tshopo and Bas-Uélé; Ituri recorded
**13 swab failures (16.7 %)**; and a **brand-new health zone (Yakoma) appeared retrospectively
700 km from the epicentre**, which is what an undetected chain looks like when it surfaces.

**For a higher rate**, and it is why the median is not cut: **the independent real-time model moved
up across the board** at its 25 October cut, and it now carries **three different ascertainment
numbers depending on which quantity is read**:

| model quantity | 30 % CrI | 90 % CrI |
|---|---|---|
| national DRC reporting fraction (`p_drc_national`) | **0.531 – 0.639** | 0.394 – 0.825 |
| onset-curve "median modelled ascertainment" | **0.367 – 0.441** | 0.270 – 0.560 |
| confirmed ÷ cumulative infections (10,060 ÷ 14,455–29,685) | — | ≈ 0.34 – 0.70 |

The model's own note records that the posterior was pulled **down** from a prior centred on 0.75.
**The published median here, 0.395, sits on the lowest of the three; the hi90 is widened from 0.580
to 0.620 so that the band now covers all three.**

What keeps the median far below 1, structural and unchanged:

- DRC counts **zero probable cases** nationally and excludes suspected cases from the count;
- Africa CDC reports **more than 70 % of new cases detected in the community** among people not
  previously listed as contacts;
- **CDC's MMWR 75(35) of August 2026 records an average of 10.6 contacts per confirmed case against
  a target of ≥ 20**, which its authors say "suggest[s] underreporting and underascertainment of
  case contacts" — a contact-tracing completeness statement rather than a case multiplier, but one
  that bounds how much of the chain is being seen;
- a medRxiv analysis found **175 people left Ituri isolation without formal discharge** between
  14 May and 17 June;
- **WHO said on 14 July that the true toll is "at least double"** (a rate of at most 0.50);
- the **IHR Emergency Committee concluded on 28 August 2026** that true infections could be three to
  four times reported — a rate of 0.25–0.33, which is where the `lo90` sits.

**There is no serosurvey, no capture-recapture and no burial-based burden estimate for this
outbreak.** Every number above is model- or process-based, and that is the deepest limitation of
this deliverable.

### 5.3 Deaths: trimmed, with both tails widened

**Against a higher rate:** the **community share of confirmed deaths rose 61.9 % → 66.8 %** (175
community against 87 intra-CTE over the week). A death outside care has to be found by corpse swab,
so a rising community share is an ascertainment risk even in a week when the total falls. And the
burial pipeline degraded *where the deaths are*: Nord-Kivu **deferred 48 burials**, 38 of them in
Beni; Ituri performed 66 EDS of 91 alerts (72.5 %), swabbed 59 of 78 bodies and recorded 13 swab
failures; **Bas-Uélé performed no safe burial at all** and has no functioning CTE, with 50 suspects
isolated in ordinary facilities.

**For a higher rate:** national safe-burial completion was still ~95 % on the latest WHO reading
(19 October) on requests up from ~140/day to ~180/day; and the published model's own
`death_ascertainment` parameter is **0.882–0.917** at 30 % CrI (0.789–0.955 at 90 %) — far above
0.650.

**The model's composition cannot be verified here, and that is stated rather than resolved.** The
same model also carries `death_confirmation` at **0.398–0.497** (30 % CrI). If the two compose
multiplicatively, the implied share of true deaths reported as *confirmed* is about **0.40** — well
*below* 0.650. Without the model's methods page the composition is not established, so **both
readings are recorded and the band is widened rather than the median moved to either**: lo90 goes
0.450 → 0.430 and the median 0.660 → 0.650, on the community-share and burial-queue evidence above.

### 5.4 The implied burden, and the largest disclosed tension

At the published medians, against the anchor of 10,467 confirmed cases and 5,103 confirmed deaths:

```
true cases   ≈ 10,467 / 0.395 = 26,500     (90 % band 16,900 – 41,900)
true deaths  ≈  5,103 / 0.650 =  7,850     (90 % band  5,800 – 11,900)
implied true cumulative CFR   = 7,850 / 26,500 = 29.6 %
```

The deaths/cases reporting-rate ratio is **1.646**, down from 1.671 — the second consecutive
narrowing.

**And here is the tension, stated plainly because it is the largest weakness of this deliverable.**
The reported cumulative CFR is 48.75 %. Any assumed ratio `p_deaths/p_cases` implies a true CFR of
`0.4875 ÷ ratio`. This run's 1.646 implies **29.6 %**. But the published model's **structural
(infection-based) CFR is 52.3 % (90 % CrI 41.0–64.1 %)**, and its **delay-corrected confirmed CFR is
47.2 % (43.5–51.3 %)**. Running the arithmetic backwards:

```
to match the model's structural CFR of 52.3 %   →  p_deaths/p_cases = 0.932   (deaths reported WORSE than cases)
to match its delay-corrected CFR of 47.2 %      →  p_deaths/p_cases = 1.033   (deaths ≈ cases)
this run                                        →  p_deaths/p_cases = 1.646   (deaths reported much better)
```

**The model and this run disagree about the *sign* of the difference between case and death
ascertainment.** Three things are worth saying about that, and none of them resolves it:

1. The model's structural CFR is **infection-based**, and infections include subclinical ones that
   would never die, so a per-*case* CFR must be at least that high — which makes the gap larger, not
   smaller, if the model is right.
2. The model's 90 % band on the structural CFR is **23 percentage points wide** (41.0–64.1 %); at
   its lower edge the implied ratio is 1.19, which is at least the same side of 1 as this run.
3. The model's own fitted `expected_confirmed_deaths_T` at the cut is 4,575–4,688 (30 % CrI) against
   an **observed 4,887**, so its death stream is fitted about 5 % low while its case stream is
   fitted about 6 % high — exactly the direction that would inflate a structural CFR.

**This run keeps the qualitative structure — deaths better ascertained than cases, because corpse
swabbing and community-death surveillance are intensive while mild cases are missed — and narrows
the gap for the second week running.** If the model is right and the gap should instead be ≈ 1, then
the true case burden here is overstated by about 40 % and the true death burden understated by about
40 %. **That is the single coupled failure mode of this deliverable and it is not hedged away.**

Both the 29.6 % central figure and the 28.3–34.2 % range implied by the published quantile bands sit
inside the 25–31 % band from the adjusted 2007 Uganda BDBV re-estimate, which is the only
*historical* anchor available for this virus.

---

## 6. Deliverable 5 — Late reporting (recent-week backfill)

### 6.1 The two-basis trap, and the measurement that finally resolved it

**(a) Report-date basis.** Right-truncation of a *completed* week is ≈ zero: a late case enters as a
**new** case on its entry date and never revises the week it belongs to. That is a counting
convention, not an absence of delay.

**(b) Occurrence basis** (symptom onset / date of death) — what the spec asks for. It **is**
right-truncated, and **this week, for the first time in this series, INSP published the magnitude
itself.** From the SE42 bulletin, on its own death line list:

> Liste linéaire (saisie récente incomplète) — décès confirmés : **403 vs 597 (−32 %)** ; décès
> communautaires : 367 vs 498 (−26 %). Sitrep (04/10–24/10 vs 13/09–03/10) : **727 vs 639 décès
> confirmés (+14 %)**.

The occurrence-dated line list for the most recent 21 days runs **32 % below** the same window three
weeks earlier **while the report-date series rose 14 %** over comparable windows. The implied
completeness of the recent window relative to the older one is

```
(403 / 597) / 1.14 = 0.592
```

**No such measurement has existed before in this outbreak.** §6.3 checks the model against it.

**A second, independent death-side datum arrived in the same week.** The 29 October Ituri
harmonisation (§1.2) moved cumulative confirmed deaths by **+333 on the Tableau 1 basis** (+314 on
the same report's prose, which is internally inconsistent with its own table by 19) **in one day**,
and was then withdrawn. Whatever else it was, it demonstrates that a pool of confirmed deaths of
that order exists in the system unattributed — **333 is 1.27 weeks of deaths at the anchor week's
rate.**

### 6.2 Construction and the delay profile

The cohort is the cases (by onset) and deaths (by date of death) in the seven days ending
**31 October** *that will eventually be reported as confirmed*. Never-reported cases are **not** in
the denominator, so this deliverable is pure delay.

Per scenario a delay distribution is drawn — a gamma body plus a heavy "dragged backlog" tail — and
the cohort's seven onset days are averaged over at their midpoints, giving the cumulative reported
share `trunc[k]`. Then, **exactly, on every scenario**:

```
unreported_this_week  u₀      = 1 − trunc[0]
late_report_fraction_+k       = trunc[k] − trunc[k−1]
still_unreported_+k           = 1 − trunc[k]
```

so `u₀ = Σ late_k + still₄` and `still_k = u₀ − Σ_{j≤k} late_j` hold scenario by scenario, and only
approximately after quantiles are taken. 60,000 scenarios.

| | mean | mean_log_sd | cv | tail weight | tail mean |
|---|---|---|---|---|---|
| cases | **7.4 d** (was 7.2) | **0.13** (was 0.12) | 0.62 | **0.075** (was 0.065) | 25 d |
| deaths | **9.7 d** (was 9.6) | 0.15 | 0.70 | **0.115** (was 0.110) | 30 d |

```
cases   F(7) 0.525   F(14) 0.875   F(21) 0.955   F(28) 0.974
deaths  F(7) 0.396   F(14) 0.737   F(21) 0.882   F(28) 0.937
```

**Cases slowed, and this goes against the published model deliberately.** The model's "share of
eventual reports arriving within 7 days of a median onset date" is now **0.542–0.558 at 30 % CrI**
and 0.517–0.584 at 90 % — *up* from 0.527–0.542 a week ago, i.e. the model says case reporting got
**faster**. **But its data cut is 25 October**: it cannot see the reagent stock-outs at the Beni and
Kisangani laboratories printed on 28 and 31 October, the 12.6 % fall in samples analysed, the
Bafwasende CTE fire of 31 October, or the Tshopo/Bas-Uélé strike of 29–31 October. `F(7) = 0.525` is
therefore placed just **below** the model's 30 % band and just inside its 90 % band, and
`mean_log_sd` is widened 0.12 → 0.13.

**A second, independent check says 7.4 days is if anything optimistic.** The only line-list-grounded
delay estimate published for this outbreak is **onset-to-sample: mean 7.4 days (95 % CrI 5.3–13.5),
median 4.8 days (3.46–7.84), N = 129**, a Gamma fitted with double-interval censoring and
right-truncation correction (Akilimali et al., *NEJM* 2026;395(6):610–612, online 24 June 2026).
**Onset-to-sample is a lower bound on onset-to-report**, and the same model puts
report-to-laboratory-receipt at a further 4.83–5.38 days (30 % CrI). Taken literally that would put
onset-to-report well above 10 days and `F(7)` near 0.35. It is **not** taken literally, because the
model's own fitted 7-day share — calibrated against the published onset curve rather than a
129-case sample from June — is 0.55, and because a sample drawn early in an outbreak
over-represents slow detections. **The gap between 0.35 and 0.55 is why `mean_log_sd` is 0.13 rather
than 0.08**: at 90 % it spans a mean case delay of 6.0–9.2 days, i.e. `F(7)` roughly 0.43–0.63.

**Deaths slowed slightly too**, 9.6 → 9.7 days with the tail weight 0.110 → 0.115, on the burial
queue of §5.3. The move is held to 0.1 days because the national safe-burial completion figure
(95 % at 19 October) has not been updated, and because the SE42 check below **validates the existing
profile** rather than demanding a slower one.

### 6.3 The SE42 cross-check — the first external validation this deliverable has had

`run_2026_11_03.py` recomputes it and prints it:

```
modelled completeness, 21-day window observed at its end          0.525
modelled completeness, same window observed 21–42 days later      0.943
                                                 ratio            0.557
INSP's implied ratio  (403/597)/1.14                              0.592
```

**The two agree to within 6 % relative, with this run's profile the slightly slower of the two.**
That is the first time any quantity in this deliverable has been checkable against a published
measurement, and it lands close enough that **no parameter was changed to make it fit** — the death
profile was set from the burial queue and the model's structure before the check was run.

### 6.4 Signals that could not be assessed

- **No line list with onset dates is published**, so the delay distribution is never observed
  directly.
- **No fitted death-to-report delay exists anywhere for this outbreak.** The 2.3-day case–death
  offset and the tail weight are this run's judgment on the observed burial queue, now checked
  against SE42 but not fitted.
- **No current laboratory backlog figure exists in any source.** Capacity, daily throughput and —
  new this week — stock-outs are published; **queue length is not**.
- The split between **refusal** (permanent loss, deliverable 4) and **deferral** (recoverable delay,
  here) is made from the daily burial tables' own wording, which is not always explicit.

### 6.5 The published values (medians)

| metric | `unreported_this_week` | `late +1` | `late +2` | `late +3` | `late +4` | `still +1` | `still +2` | `still +3` | `still +4` |
|---|---|---|---|---|---|---|---|---|---|
| cases | **0.785** | 0.518 | 0.187 | 0.041 | 0.012 | 0.264 | 0.077 | 0.035 | **0.023** |
| deaths | **0.831** | 0.415 | 0.228 | 0.092 | 0.036 | 0.412 | 0.180 | 0.088 | **0.053** |

So of the cases with onset in the week ending 31 October that will *ever* be reported, **78.5 % had
not been reported by that Saturday**; about **52 % arrive during the following week**; and **2.3 %
arrive more than four weeks later**. For deaths the corresponding figures are 83.1 %, 41.5 % and
5.3 % — the death channel is slower throughout, because the burial queue is real and documented.

---

## 7. Cross-deliverable reconciliation

### 7.1 Numbers ↔ Turning points

**Same distribution, read twice.** The regime probabilities are produced by classifying each of the
**same 200,000 simulated paths** that produced the Numbers quantiles and summing path weights
(§3.2). The median path is never classified on its own. §3.4 recovers all four `+1` boundary masses
**from the published Numbers quantiles alone**, to within 0.005:

```
cases  +1:  P(<460) = 0.357 vs 0.02 + 0.34 = 0.36      P(>584) = 0.217 vs 0.21
deaths +1:  P(<243) = 0.385 vs 0.06 + 0.33 = 0.39      P(>309) = 0.134 vs 0.13
```

**The two deliverables are not merely consistent; one is a measurable function of the other.**

### 7.2 Numbers ↔ Underreporting

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through
*changes* in reporting over the window. **This run assumes a one-off −1.0 % case-ascertainment step
(`SHADE_SURVEILLANCE = 0.990`, §2.2) and stable ascertainment thereafter**, with no separate
death-side term — the death-side reporting change is carried inside `RATIO_0`.

**The reported death-to-case relationship is consistent with the two metrics' different
ascertainment.** The forecast paths produce a weekly reported death/case ratio of **0.5129, 0.5100,
0.5096, 0.5101** at `+1..+4` — i.e. essentially flat at the anchor's four-week mean — and a
cumulative reported CFR rising **48.75 % → 48.87 % → 48.97 % → 49.05 % → 49.14 %**, a continuation of
the observed 48.6 % → 48.8 % move at about half its weekly speed.

Combining with §5, at `p_deaths / p_cases = 0.650 / 0.395 = 1.646`:

```
cumulative:  true CFR = 29.6 %  →  reported ratio 29.6 % × 1.646 = 48.7 %   (observed 48.75 %)
marginal:    reported weekly ratio 0.5127  →  true CFR = 0.5127 / 1.646 = 31.2 %
```

**The two are deliberately different, and the difference is a substantive claim**: the epidemic's
death stream is still running ahead of its historical average, because the national mix keeps
shifting toward Nord-Kivu (cumulative CFR 55.7 %, now 45.3 % of new cases). A marginal true CFR of
**31.2 %** against a cumulative **29.6 %** is exactly what that mix shift produces, and both sit
inside the 25–31 % band from the adjusted 2007 Uganda re-estimate, with the marginal just above its
top edge. §5.4 states the opposing view — that the published model's structural CFR implies
`p_d/p_c ≈ 0.93` rather than 1.65 — and names it as the coupled failure mode.

### 7.3 Late reporting ↔ Underreporting

**The two partition missing reports**: underreporting covers reports that never arrive, late
reporting the delay among reports that do. The spec's check is the implied share of the cohort's
**true** cases reported by `+k`, `reporting_rate × (1 − still_unreported_+k)`, assuming the cohort's
ascertainment matches the nowcast:

| metric | +1 | +2 | +3 | +4 | ceiling (reporting_rate) |
|---|---|---|---|---|---|
| cases | 0.291 | 0.365 | 0.381 | **0.386** | 0.395 |
| deaths | 0.382 | 0.533 | 0.593 | **0.616** | 0.650 |

Both rise monotonically and both approach the ceiling from below without reaching it, which is the
required behaviour: after four weeks **97.7 % of the cases that will ever be reported have been
reported** (`1 − 0.023`), so the share of *true* cases reported converges on 0.395. The levels are
plausible: **of 100 true cases with onset in the week ending 31 October, about 29 are in the counts
a week later, 39 after four weeks, and 61 are never reported at all.** Deaths converge more slowly
(0.616 of a 0.650 ceiling at `+4`, i.e. 94.8 % of eventual reports in) because the burial queue is
real and documented.

The identities hold on the medians to within **0.004** (cases: Σ late 0.758 + still₊₄ 0.023 = 0.781
against u₀ = 0.785) and **0.007** (deaths: 0.771 + 0.053 = 0.824 against 0.831) — the expected small
gap from taking quantiles of quantities that are exactly additive only scenario by scenario.

### 7.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are part of the reported counts in Numbers**,
and the two are consistent because of the counting convention in §6.1: in the report-date series a
late case enters as a *new* case on its entry date and never revises the week it belongs to. **A
completed reported week is final on that basis, so no truncation correction is applied to Numbers.**

The backlog arrival is consistent between the two in the stationary sense that matters: in a flat
epidemic the number of reports *arriving* in a week equals the eventual cohort size of that week,
even though the individuals differ — inflow equals outflow. The anchor week's 503 reported cases
therefore stand for an onset cohort of about the same size, of which only ~21.5 % has been reported
by the week's end and ~52 % more arrives during the following week.

**Reading the recent dip in light of the late-reporting estimate.** The anchor week's daily
confirmations run **96, 81, 52, 78, 77, 63, 53** — the last two days are the lowest Friday and
Saturday since early October, and a week earlier the Saturday was the *highest* day of its week (88).
On a pure transmission reading, a 40 % fall across four days would be startling. On the delay
reading it is routine, and this week it has a named cause: **samples analysed fell to 439 and 421 on
those two days against a weekly mean of 445 and an earlier-week peak of 488, with the Beni
laboratory short of RNA-extraction and Altona PCR kits and the Kisangani laboratory in
"pré-rupture"**. **The slowing of the case profile adopted here (7.2 → 7.4 days) mechanically
*flattens* the reported series relative to the true one**, because less of each week's onsets now
arrive within their own week — which is a second, independent reason not to read the anchor week's
503 as evidence that transmission has stopped growing, and part of why `G_LONG` is only −0.008.

**The symmetric risk is explicit**: if the reagent stock-out is resolved inside the horizon, the
queued samples arrive as a **backlog spike** in the reported series, which would show up as
`reacceleration` in the turning-point deliverable without any change in transmission. That is
carried in `SIGMA_LEVEL` and `NB_SIZE_CASES`, not in the mean.

### 7.5 Spillover ↔ the rest

Same anchor, same hotspot read, and a **mechanical** link rather than a narrative one: each
neighbour's weekly importation hazard is `H_i · (C_k/C_0)^0.75` evaluated on the **same simulated
case paths** as Numbers and Turning points (§4.3). Three consequences:

- The **near-flat** central path of §2 barely decays any neighbour's hazard, which is why the
  cumulative probabilities rise close to linearly (Uganda 0.048 → 0.094 → 0.139 → 0.180).
- The `reacceleration` paths of §3 — 0.17–0.21 on cases — are the paths on which every neighbour's
  hazard is highest, so the spillover numbers already contain the turning-point uncertainty.
- `ANY_NEIGHBOUR` is the **path fraction** with ≥ 1 event, so the positive dependence induced by that
  shared driver is built in rather than assumed away. At `+4`: max = 0.180, ANY = 0.402, Σ = 0.490.

The elasticity is **lowered to 0.75** precisely because the DRC trajectory *near each border*
diverged from the national one again (§4.3). Per border: **Uganda** gets the whole Kasindi corridor
lit (206 of 503 cases, Beni +46 %, Mutwanga on the border) while its own Ituri-facing crossings went
quiet; **CAR** gets a second focus opening at Yakoma on the Ubangi in a province with no treatment
centre and no measured surveillance; **Republic of the Congo** gets a Kisangani up 26 % and a
Bafwasende at R_t 1.96 with a burned CTE and two absconded patients; **South Sudan** gets a
Haut-Uélé whose 24 cases are all interior and a Dungu silent for five weeks; **Rwanda** gets a Goma
at zero and an MSF unit suspending admissions for lack of patients; **Burundi** gets Sud-Kivu's
dormancy since 29 May; **Tanzania, Zambia and Angola** get only the long-range channel, now
including one IHR-notified Kenyan contact in Tanzania.

---

## 8. Register: what changed, and what was scored

### 8.1 Scoring the 2026-10-27 run — the most accurate +1 call of the series

That run's `+1` horizon was exactly this run's anchor week, Sunday 25 – Saturday 31 October, and
unlike the three runs before it, **it can be scored exactly**: every day of the target week is
published and nothing has to be imputed on either side.

| quantity | forecast (median) | 50 % band | 90 % band | **observed** | ratio |
|---|---|---|---|---|---|
| new confirmed cases, w/e 31 Oct | **504** | 438 – 579 | 356 – 709 | **503** | **0.998** |
| new confirmed deaths, w/e 31 Oct | **267** | 238 – 300 | 200 – 354 | **262** | **0.981** |
| cumulative cases @ 31 Oct | **10,468** | 10,402 – 10,543 | 10,320 – 10,673 | **10,467** | 1.000 |
| cumulative deaths @ 31 Oct | **5,108** | 5,079 – 5,141 | 5,041 – 5,195 | **5,103** | 0.999 |

**All four medians land within 1.1 % of the observation, and all four observations fall inside the
50 % interval.** The case call missed by one case and the cumulative case call by one case.

This matters for calibration rather than for self-congratulation. The series of `+1` case ratios
(realised ÷ forecast) is now fourteen long:

```
0.701 1.082 1.208 0.772 0.846 1.177 0.963 0.796 0.842 1.463 1.052 1.128 1.084 0.998
```

geometric mean **0.9888**, log-sd **0.2037**. The model's own implied `+1` log-sd is
`sqrt(1/110 + 0.100² + 0.150²)` = **0.2039**. **The empirical and model-implied widths now agree to
within 0.1 %, and the central bias is 1.1 % high over fourteen runs.** No width change is taken,
and none is justified.

The previous run's two substantive calls are scored separately:

- **`RATIO_0` 0.527 was right.** The realised weekly reported death/case ratio was **0.521**. The
  previous run moved the parameter from 0.478 to 0.527 against the four-week mean of 0.495, on the
  Nord-Kivu mix shift, and the move was in the right direction and almost exactly the right size.
- **The flat central path was right, and the published model was wrong in the direction its own
  back-run suggested.** The previous run put the `+1` central path at ×0.9945 (506 against an
  observed 509) when the epiforecasts build implied 687 for the same week. The observation, 503,
  is 1.4 standard deviations below that model's own median.

**Turning points, scored.** That run put `continued_trend` at 0.45 on cases and 0.48 on deaths at
`+1`, with `peak_decline` 0.31 / 0.38 and `reacceleration` 0.24 / 0.11. Its published `+1`
classification boundaries were: cases, `continued_trend` for a reported week of 454–583; deaths,
257–330. **The realised 503 cases and 262 deaths both fall inside `continued_trend`** — the modal
call on both metrics, on a run where the two metrics' regimes had been allowed to diverge.

**Spillover, scored.** Zero neighbour importations occurred in the week, against `ANY_NEIGHBOUR` =
0.112 at `+1`. Consistent. No new non-neighbour importation occurred either, which is the first
such week since the Kenya cluster began.

**Underreporting and late reporting are not scorable at a one-week horizon** and are not claimed to
be. The one piece of external evidence that bears on them arrived this week and is used in §6.2:
INSP's own statement of the line-list right-truncation in SE42.

### 8.2 What changed in this run, and why

| change | from | to | driver |
|---|---|---|---|
| anchor | 24 Oct, 9,964 / 4,841 | **31 Oct, 10,467 / 5,103** | SitRep N°170, all seven days observed |
| anchor week | 509 / 280 | **503 / 262** | the week itself |
| week convention | Sun–Sat | **Sun–Sat (unchanged)** | no imputation needed this run |
| trend candidates | one (8 wk) | **three nested (4, 6, 8 wk)** | the windows now disagree by sign |
| WHO 21-day candidate | 0.10 | **dropped** | WHO published no new report |
| published-model weight | 0.05 | **0.07** | its bias halved (45 % → 17 % high) |
| `+1` central cases | ×0.9945 | **×0.9912** | the blend, plus a −1 % reporting shade |
| `SHADE_SURVEILLANCE` | 1.015 | **0.990** | reagent stock-outs at Beni and Kisangani |
| `SHADE_CONTROL_MEASURES` | 0.995 | **1.000** | Beni grew 46 % through the Nord-Kivu ban |
| `G_LONG` | −0.015 | **−0.008** | 8-week slope −0.0224 → −0.0040 |
| `G_NOW` cases | +0.0103 | **+0.0298** | computed; mostly window roll-off |
| `G_NOW` deaths | +0.0379 | **+0.0463** | computed |
| `TREND_BAND` | 0.059 | **0.0468** | the 6-week fits tightened on both metrics |
| `RATIO_0` | 0.527 | **0.5127** | derived from the death blend; realised 0.521 |
| `RATIO_SD` / `RATIO_WEEK_SD` | 0.065 | **0.060** | the ratio reverted as forecast |
| `EXPOSURE_ELASTICITY` | 0.80 | **0.75** | border zones grew while the national total fell |
| Uganda hazard | 0.0460 | **0.0495** | Nigeria/Kenya genomes differ by one mutation |
| CAR hazard | 0.0205 | **0.0245** | Yakoma opens on the Ubangi; no ETC, no surveillance |
| Rep. of Congo hazard | 0.0068 | **0.0092** | Tshopo 4 → 15; Kisangani +26 % |
| South Sudan hazard | 0.0190 | **0.0185** | Dungu silent; Haut-Uélé interior only |
| `LOCAL_GIVEN_IMPORT` | — | **−0.02 except Uganda +0.02** | two importations, zero community spread |
| case reporting rate | 0.395 / 0.250 / 0.580 | **0.395 / 0.250 / 0.620** | model up, field indicators down |
| death reporting rate | 0.660 / 0.450 / 0.890 | **0.650 / 0.430 / 0.885** | community death share 61.9 % → 66.8 % |
| case delay mean | 7.2 d | **7.4 d** | reagent stock-outs the model cannot see |
| death delay mean | 9.6 d | **9.7 d** | 48 deferred burials, 38 in Beni |

### 8.3 Known limitations of this run, stated without hedging

1. **`G_NOW` for cases rose from +1.0 % to +3.0 % per week in a week when the observed count fell.**
   The rise is window roll-off (§3.1). The estimator was not changed, because changing it in the
   week it moves against the data is how a trend rule gets fitted to its own output — but it means
   the `continued_trend` corridor is centred above the central path, and `peak_decline` is
   correspondingly generous at 0.34–0.39.
2. **The case/death ascertainment ratio disagrees with the published model about its sign** (§5.4).
3. **No IOM data at all**, so there are no cross-border screening volumes behind any spillover
   number this week (§4.7).
4. **Five of the nine neighbours, and Angola for the whole of 2026, produced no public information**
   — the hazards for those five rest on DRC-side geography and stale preparedness assessments.
5. **The anchor week's 503 is a cumulative difference, not an INSP weekly bulletin figure**, because
   SE43 is not yet published. That definition has coincided exactly with the bulletin for SE41 and
   SE42, but it is an inference.
6. **The 30 October death harmonisation is unresolved.** Africa CDC adopted it; ECDC and US CDC did
   not; INSP itself withdrew it the next day without an erratum. If it is reinstated, the death
   anchor is 5,436 rather than 5,103 and every death number here moves with it.

---

## 9. Self-check

`python3 reasoning/code/validate_2026_11_03.py` re-reads the five emitted CSVs and exits non-zero on
any violation. It passes: **"All structural and coherence checks passed (16 + 40 + 80 + 6 + 18 = 160
rows)."**

| check | result |
|---|---|
| **Headers match the spec exactly**, all five files | ✅ |
| **Shared frame identical across CSVs** (`forecast_date` 2026-11-03, `anchor_date` 2026-10-31) | ✅ |
| `days_from_anchor` = 7/14/21/28 and horizon dates 7/14/21/28 Nov on every row that carries them | ✅ |
| **Interval ordering** `lo90 ≤ … ≤ median ≤ … ≤ hi90` on every quantile row in all four banded files | ✅ |
| **Numbers: 16 rows** (2 metrics × 2 types × 4 horizons) | ✅ |
| Numbers: non-negative integers throughout | ✅ |
| Numbers: cumulative ≥ anchor (10,467 / 5,103) and non-decreasing across horizons, at every quantile | ✅ |
| Numbers: `+1` cumulative = anchor + `+1` new **at every one of the 19 quantiles** | ✅ |
| **Turning points: 40 rows** (2 metrics × 5 events × 4 horizons) | ✅ |
| `continued_trend + any_substantial_change = 1` at all 8 metric×horizon cells | ✅ |
| `any_substantial_change = plateau + peak_decline + reacceleration` at all 8 | ✅ |
| probabilities in [0,1] to exactly 2 dp; non-monotonicity across horizons permitted and present | ✅ |
| **Spillover: 80 rows** (9 neighbours + `ANY_NEIGHBOUR`) × 2 events × 4 horizons | ✅ |
| non-decreasing in horizon for every country × event | ✅ |
| `local_transmission ≤ imported_case` for every country × horizon | ✅ |
| `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at all 8 event × horizon cells, on the **published rounded** values | ✅ |
| probabilities to exactly 3 dp | ✅ |
| **Underreporting: 6 rows** (3 quantities × 2 metrics), no horizon column | ✅ |
| `underreporting_rate = 1 − reporting_rate` with bounds swapped, at every quantile | ✅ |
| `underreporting_factor = 1 / reporting_rate` with bounds swapped, at every quantile | ✅ |
| rates to 3 dp, factor to 2 dp; `reporting_rate ∈ (0,1]` | ✅ |
| **Late reporting: 18 rows** (9 per metric), horizon 0 for `unreported_this_week` | ✅ |
| `still_unreported` non-increasing in k and ≤ `unreported_this_week`, **at every quantile level** | ✅ |
| identities hold exactly per scenario; on the medians to 0.004 (cases) / 0.007 (deaths) | ✅ |
| fractions in [0,1] to exactly 3 dp | ✅ |

**Every CSV value is traceable to the method.** The five files are written by
`reasoning/code/run_2026_11_03.py`, which contains no forecast numbers — only named parameters and
observed data — driving `reasoning/code/bdbv_model.py`. §2.2, §2.3, §3.2, §4.3, §5.1 and §6.2 give
the arithmetic; §3.4 recovers published turning-point probabilities from the published Numbers
quantiles; §6.3 recomputes the SE42 check; §7.3 recomputes the late-reporting identities.

**Every current-outbreak figure and web input is cited with a URL and a publication date** in §11.

---

## 10. Summary

**The anchor is Saturday 31 October 2026: 10,467 confirmed cases and 5,103 confirmed deaths (INSP
SitRep N°170, published 1 November), with an anchor week of 503 confirmed cases and 262 confirmed
deaths — every one of the seven days observed and nothing imputed.** Cases are flat for a second
week (509 → 503) and deaths have pulled back from a two-standard-deviation spike (280 → 262), but
the epidemic's *geography* moved sharply: **Nord-Kivu has caught Ituri** (228 against 233 new cases),
**Beni alone took 117 cases and 70 deaths, up 46 % week on week**, the Beni–Butembo–Kasindi corridor
toward Uganda carried 41 % of the national week, **Kisangani grew 26 %**, and the CAR-facing province
of Nord-Ubangi doubled by opening a **new health zone, Yakoma, on the Ubangi river**. The central
path is therefore **flat with a very slight downward tilt — 496 cases and 256 deaths at `+1`** — and
not a decline: the four- and six-week trends are +5.1 % and +4.3 % per week against an eight-week
trend of −0.4 %, so the four-week `peak_decline` probability of 0.39 on cases sits against a
`reacceleration` probability of 0.17 and a `continued_trend` probability of 0.44. **The week's real
news is that the reported count held flat while the machinery producing it degraded**: laboratory
throughput fell 12.6 % on printed reagent stock-outs at the Beni and Kisangani laboratories,
positivity rose to 16.2 %, a treatment centre was burned at Bafwasende with two confirmed cases
absconded, a health-worker strike ran in two provinces, and 143 patients were being managed outside
any treatment centre in Nord-Kivu — which is why ascertainment is shaded **down** 1 % in the mean,
the case reporting delay is **slowed** to 7.4 days against a model that says it sped up, and the
case reporting-rate band is widened upward rather than its median moved. **Spillover stays low but
rises**: nineteen consecutive weeks of neighbour-zero against `ANY_NEIGHBOUR` importation
probabilities of 0.121 → 0.402 over four weeks, with **Uganda raised to 0.180 at `+4`** on the
genomic finding that the Nigerian and Kenyan viruses differ by a single mutation with no DRC travel
history, and **the Central African Republic and the Republic of the Congo the two largest movers**
on Yakoma and Kisangani respectively.

**The five are mutually coherent.** Numbers and Turning points are one object: the regime
probabilities are the same 200,000 paths re-read, and §3.4 recovers all four `+1` boundary masses
from the published Numbers quantiles to within 0.005. Spillover runs its hazards on those same
paths, so `ANY_NEIGHBOUR` carries the turning-point uncertainty and respects
`max ≤ ANY ≤ Σ` on the published values. Numbers and Underreporting agree on ascertainment — a
one-off −1 % step and stable thereafter — and the forecast reported death/case ratio (0.513 flat
across horizons, cumulative CFR 48.75 % → 49.14 %) reproduces the observed 48.75 % at the stated
`p_deaths/p_cases` of 1.646. Late reporting and Underreporting partition the missing reports and the
implied share of true cases reported by `+k` rises 0.291 → 0.386 toward a 0.395 ceiling without
touching it. **And for the first time the late-reporting profile has an external check**: INSP's own
SE42 line-list statement implies a 21-day completeness ratio of 0.592 where this run's death profile
gives 0.557 — agreement to within 6 % relative, with no parameter tuned to achieve it.

---

## 11. Source index

Every current-outbreak figure used above comes from one of the following, with its publication date.

### Primary — DRC national (INSP, `insp.cd`)

| document | reporting date | published | URL |
|---|---|---|---|
| **SitRep N°170 — the anchor** | **31 Oct 2026** | **1 Nov (uploaded 2 Nov)** | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf |
| SitRep N°169 | 30 Oct 2026 | 31 Oct | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf |
| SitRep N°168 | 29 Oct 2026 | 30 Oct | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVEBDB_168_29_10_2026.pdf |
| SitRep N°167 | 28 Oct 2026 | 29 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_167_28_10_2026_VF.pdf |
| SitRep N°166 | 27 Oct 2026 | 28 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_166_27_10_2026_VF.pdf |
| SitRep N°165 | 26 Oct 2026 | 27 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_165_26_10_2026.pdf |
| SitRep N°164 | 25 Oct 2026 | 26 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_164_25_10_2026.pdf |
| SitRep N°163 (week boundary) | 24 Oct 2026 | 25 Oct | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_163_24_10_2026.pdf |
| **Weekly profile SE42** (18–24 Oct; 509/280; EpiEstim by zone; the line-list truncation statement) | wk 18–24 Oct | 30 Oct | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE42_2026.pdf |
| Weekly profile SE41 (11–17 Oct; 478/225) | wk 11–17 Oct | 24 Oct | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE41_2026.pdf |
| Weekly profile SE40 (4–10 Oct; 434/222) | wk 4–10 Oct | 19 Oct | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE40_2026.pdf |
| SitRep index / landing page | — | — | https://insp.cd/ebola-17eme-epidemie/ · https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/ |
| **Media REST API** (used to prove N°171/N°172 do not exist) | — | queried 3 Nov | https://insp.cd/wp-json/wp/v2/media?per_page=100&orderby=date&order=desc |

*Negative result, stated:* nine URL variants for a 1 or 2 November SitRep returned HTTP 404, and the
media API's newest asset of any kind is the N°170 PDF at 2026-11-02T05:19:42. The SE43 bulletin
(25–31 Oct) is not published.

### International agencies

| source | date | URL |
|---|---|---|
| **US CDC situation summary** (DRC 10,467/5,103 as of 31 Oct; "second-largest on record") | updated **2 Nov 2026** | https://www.cdc.gov/ebola/situation-summary/index.html |
| ECDC — multi-country outbreak page (data to 28 Oct) | updated 30 Oct 2026 | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| ECDC — dated event snapshot, 27 Oct | 27 Oct 2026 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-27 |
| ECDC — Threat Assessment Brief, importation to Kenya and Nigeria | 23 Oct 2026 | https://www.ecdc.europa.eu/en/publications-data/threat-assessment-brief-importation-ebola-disease-cases-caused-bundibugyo-virus |
| **WHO Weekly External Situation Report 23** (data to 19 Oct — still the newest) | ~21 Oct 2026 | https://iris.who.int/bitstreams/b1d5141b-f884-4fef-ac8a-151afe71259d/download |
| WHO AFRO publications index (searched for a No. 24; none exists) | queried 3 Nov | https://www.afro.who.int/publications?search=Bundibugyo |
| WHO Disease Outbreak News DON622 (last BDBV DON) | 23 Oct 2026 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622 |
| WHO DON623 — *Shamonda virus, France* (confirms no new BDBV DON) | 1 Nov 2026 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON623 |
| Africa CDC — BVD situational report (adopts the 5,372 death figure) | 1 Nov 2026 | https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-november-1-2026 |
| Africa CDC — BVD situational report | 27 Oct 2026 | https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-october-27-2026 |
| Africa CDC — "we are not winning", emergency ministerial, borders stay open | 28–30 Oct 2026 | https://thenational.co.za/lifestyle/2026-10-30-we-are-not-winning-africa-cdc-warns-as-ebola-deaths-near-5-000/ · https://www.premiumtimesng.com/health/health-news/921422-ebola-africa-cdc-warns-continent-not-winning-as-cases-surpass-10000.html |
| UKHSA — outbreaks under monitoring, week 43 | 29 Oct 2026 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-43-week-ending-25-october-2026 |
| US CDC — Level 4 travel notice, Ituri/Nord-Kivu | last reviewed 4 Aug 2026 | https://wwwnc.cdc.gov/travel/notices/level4/ebola-drc-provinces |
| MSF — "North Kivu now accounts for nearly half of all newly reported cases"; Munigi admissions suspended | 26 Oct 2026 | https://www.doctorswithoutborders.org/latest/ebola-disease-outbreak-2026-how-msf-responding |
| WHO — emergency event page | — | https://www.who.int/emergencies/emergency-events/item/2026-e000253 |

*Coverage gaps, stated:* **IOM's publication series returned HTTP 403 to every method tried**, so no
points-of-entry or mobility data entered this run (https://crisisresponse.iom.int/iom-publications).
ReliefWeb/OCHA returned 403 and its v1 API is decommissioned. ECDC's CDTR weeks 43 and 44 and UKHSA
week 44 are not published.

### The published real-time model and other modelling

| source | date | URL |
|---|---|---|
| **epiforecasts BVDOutbreakSize — summary dashboard** (cut 25 Oct; R_t, infections, CFR) | updated 31 Oct 2026 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary |
| — national estimates (`p_drc_national`, ascertainment, 7-day share, delays) | 30 Oct 2026 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national |
| — national forecasts (556 cases / 256 deaths to 1 Nov) | 31 Oct 2026 | https://epiforecasts.io/BVDOutbreakSize/dev/forecasts/national |
| — forecast evaluation (relative CRPS, bias, coverage) | 31 Oct 2026 | https://epiforecasts.io/BVDOutbreakSize/dev/evaluation/forecast/national |
| — build `results-3306` forecast draws | released 31 Oct 2026 | https://github.com/epiforecasts/BVDOutbreakSize/releases/download/results-3306/forecast.csv |
| — code release `v3.1.0` (no forecast attached) | 2 Nov 2026 | https://github.com/epiforecasts/BVDOutbreakSize/releases/tag/v3.1.0 |
| **Akilimali et al., *NEJM* 2026;395(6):610–612** — onset-to-sample delay, N = 129 | online 24 Jun 2026 | https://www.nejm.org/doi/full/10.1056/NEJMc2608070 |
| Chamla et al., *Lancet Infect Dis* — cross-border importation ensemble (paywalled; read via secondary reporting) | 25 Jun 2026 | https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00320-8/fulltext · https://medicalxpress.com/news/2026-06-drc-ebola-outbreak-uganda-high.html |
| Fanelli et al., medRxiv v2 — multi-layer mobility and preparedness (excludes Uganda) | 4 Sep 2026 | https://www.medrxiv.org/content/10.64898/2026.08.19.26360792v2.full |
| CDC MMWR 75(35) — 10.6 contacts per confirmed case against a target of ≥ 20 | Aug 2026 | https://www.cdc.gov/mmwr/volumes/75/wr/mm7535e1.htm |
| CDC MMWR 75(22):285–289, Mooring et al. — scenario projections, R₀ median 2.51 (IQI 2.27–2.82) | 11 Jun 2026 | https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm |
| medRxiv — phylodynamics, 686 genomes, emergence late Feb 2026 | 9 Oct 2026 | https://www.medrxiv.org/content/10.64898/2026.10.07.26365001v1 |
| medRxiv — isolation leakage, 175 people left Ituri isolation without formal discharge (14 May – 17 Jun) | Oct 2026 (DOI 10.64898/2026.08.25.26361360) | https://www.medrxiv.org/content/10.64898/2026.08.25.26361360v1.full |

### Neighbours, Nigeria and Kenya

| source | date | URL |
|---|---|---|
| **Nigeria links its case to Kenya's index by genomic analysis (one mutation)** | 23–24 Oct 2026 | https://nairametrics.com/2026/10/24/nigerias-ebola-case-linked-to-virus-found-in-kenyas-index-case-pate-says/ · https://gazettengr.com/nigeria-links-imported-ebola-case-to-kenya-infection-after-genomic-analysis/ |
| NCDC — monitoring of 62 Nigerian contacts ends 13 November | 2 Nov 2026 | https://www.channelstv.com/2026/11/02/monitoring-of-62-ebola-contacts-to-end-by-november-13-ncdc/ |
| France24 — Swiss patient repatriated from Nigeria; travelled in Uganda with her husband | 26 Oct 2026 | https://www.france24.com/en/live-news/20261026-swiss-ebola-patient-repatriated-from-nigeria |
| Switzerland — federal statement on the medevac | 26 Oct 2026 | https://www.admin.ch/en/newnsb/hKpTLMT8HgXi |
| **Uganda — all 60 contacts of the Kenyan index cleared** | 25 Oct 2026 | https://observer.ug/news/uganda-clears-all-60-contacts-of-kenyan-ebola-case/ |
| **Uganda — Kagadi tightens Lake Albert border controls (cargo only, 2 crew, UPDF Marine patrols)** | 28 Oct 2026 | https://www.monitor.co.ug/uganda/news/national/ebola-threat-kagadi-tightens-lake-albert-border-controls-amid-congo-surge-5649690 |
| Uganda — mandatory 21-day quarantine at the traveller's own expense | 25 Oct 2026 | https://www.monitor.co.ug/uganda/news/national/uganda-imposes-mandatory-21-day-drc-quarantine-as-regional-ebola-threat-expands-5645034 · https://www.aljazeera.com/news/2026/10/25/uganda-orders-21-day-ebola-quarantine-for-citizens-returning-from-dr-congo |
| Uganda — PS Atwine rebukes Mpondwe screening lapses | 23 Oct 2026 | https://nilepost.co.ug/health-2/380986/atwine-warns-border-officers-over-ebola-screening-lapses-at-mpondwe |
| **CAR — AFP at the M'Poko Bac landing, Bimbo/Bangui; screening on arrivals and departures** | 29–30 Oct 2026 | https://www.africanews.com/2026/10/30/car-tightens-border-checks-tightened-as-dr-congos-ebola-cases-rise/ · https://www.boursorama.com/actualite-economique/actualites/ebola-la-centrafrique-renforce-les-controles-a-sa-frontiere-avec-la-rdc-36a9723ed8a38f234d1346af236585ed |
| CAR — 19 bn FCFA response plan | Jun 2026 | https://ecomatin.net/centrafrique-le-gouvernement-met-en-place-un-plan-de-riposte-de-19-milliards-fcfa-contre-ebola |
| CAR — WHO AFRO preparedness and Ervebo campaign | 10 Aug 2026 | https://www.afro.who.int/countries/central-african-republic/news/facing-risk-ebola-central-african-republic-strengthens-preparedness |
| **Kenya — nine overseas contacts (4 Uganda, 1 Tanzania, 1 Dubai, 2 Thailand, 1 Italy)** | Oct 2026 | https://citizen.digital/article/govt-tracks-nine-contacts-abroad-who-shared-flight-with-kenyas-first-ebola-patient-n392603 |
| Kenya — 42-day countdown has not started | 31 Oct 2026 | https://nation.africa/kenya/health/ebola-no-status-update-as-kenya-awaits-42-day-countdown-5651478 |
| Kenya — all contacts to leave quarantine by 11 November | 31 Oct 2026 | https://www.the-star.co.ke/news/2026-10-31-ministry-all-ebola-contacts-set-to-leave-quarantine-by-november-11 |
| Tanzania — Travel Advisory No. 18, 21-day follow-up for high-risk travellers | 17–19 Oct 2026 | https://www.standardmedia.co.ke/africa/article/2001560405/tanzania-orders-21-day-ebola-monitoring-for-high-risk-travellers · https://thechanzo.com/2026/10/19/tanzania-widens-ebola-screening-to-all-arrivals-as-kenyas-cases-hit-seven |
| Republic of the Congo — CEMAC preparedness workshop, Brazzaville | 13–16 Oct 2026 | https://gabonmediatime.com/ebola-9-pays-a-brazzaville-pour-le-renforcement-de-la-riposte-sanitaire/ |
| Republic of the Congo — WHO AFRO, points of entry | 2026 | https://www.afro.who.int/countries/congo/news/republic-congo-strengthens-ebola-preparedness-points-entry |
| South Sudan — US$7.3 m preparedness allocation | Oct 2026 | https://www.primeafrica.co.ke/south-sudan-partners-allocate-7-3-million-for-ebola-preparedness-amid-regional-threat/global-news/sport/afcon/8919/ |
| Zambia — two suspected cases, both negative | 30 May 2026 | https://www.timeslive.co.za/news/africa/2026-05-30-zambia-says-two-suspected-ebola-cases-test-negative-and-steps-up-screening/ |
| Zambia — WHO hands over preparedness supplies | 2026 | https://www.afro.who.int/countries/zambia/news/who-hands-over-ebola-preparedness-supplies-strengthen-zambias-readiness |
| Burundi — latest national item of any kind (Gatumba) | 1 Jun 2026 | https://www.sosmediasburundi.org/2026/06/01/ebola-aux-portes-du-burundi-vigilance-maximale-aux-frontieres-relachement-dans-la-population/ |
| **Angola — the most recent Ebola item of any kind, from September 2025** | 23 Sep 2025 | https://healthnews.pt/2025/09/23/angola-reforca-vigilancia-epidemiologica-na-fronteira-com-a-rdcongo-apos-surto-de-ebola/ |

### DRC control measures and field reporting

| source | date | URL |
|---|---|---|
| Nord-Kivu — 13 strict measures, entry from Ituri banned for 7 days from 19 Oct | 18 Oct 2026 | https://rtnc.cd/nord-kivu-13-mesures-strictes-contre-ebola-entrent-en-vigueur-le-19-octobre/ · https://acp.cd/anglais/ebola-in-north-kivu-borders-closed-to-travellers-from-ituri-for-one-week/ |
| actualite.cd — confirmed patient absconds from HGR Wapinda, Nord-Ubangi | 26 Oct 2026 | https://actualite.cd/2026/10/26/nord-ubangi-un-patient-confirme-debola-sevade-wapinda |
| actualite.cd — two young doctors die within 48 hours | 31 Oct 2026 | https://actualite.cd/2026/10/31/ebola-en-rdc-deux-jeunes-medecins-emportes-en-moins-de-48-heures |
| watchers.news — outbreak passes 10,000 confirmed cases | 27 Oct 2026 | https://watchers.news/2026/10/27/bundibugyo-ebola-outbreak-passes-10-000-confirmed-cases-in-drc/ |

*Note on the Bafwasende CTE fire, the nurse's murder, the Tshopo/Bas-Uélé health-worker strike, the
laboratory reagent stock-outs, the 143 patients outside a treatment centre, the deferred burials and
the swab-failure counts: all of these are printed in the INSP daily SitReps listed above (N°164 and
N°170 in particular) and are not taken from any secondary source.*
