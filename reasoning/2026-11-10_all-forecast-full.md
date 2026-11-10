# BDBV 2026 — DR Congo outbreak forecast, run of 2026-11-10

**Anchor: Saturday 7 November 2026 — 10,920 confirmed cases / 5,323 confirmed deaths**
(INSP SitRep N°177, reporting date 7 November, publication date 8 November, uploaded 9 November
05:17 UTC). The anchor week, Sunday 1 – Saturday 7 November, is **453 new confirmed cases and
220 new confirmed deaths** — the lowest week since 26 September and a fall of 9.9 % on cases and
16.0 % on deaths. **Nothing is imputed:** one day inside the week has no report at all (Monday
2 November, SitRep N°172, which does not exist), but the week total is the difference of two
observed Saturday cumulatives and the missing day's increment is recovered exactly by subtraction.

| deliverable | file |
|---|---|
| Numbers | `forecasts/all/numbers/2026-11-10_full.csv` |
| Turning points | `forecasts/all/turning_points/2026-11-10_full.csv` |
| Spillover | `forecasts/all/spread/2026-11-10_full.csv` |
| Underreporting | `forecasts/all/underreporting/2026-11-10_full.csv` |
| Late reporting | `forecasts/all/future_underreporting/2026-11-10_full.csv` |

Build and check:

```sh
python3 reasoning/code/run_2026_11_10.py        # writes the five CSVs
python3 reasoning/code/validate_2026_11_10.py   # re-checks every constraint
```

Every published value in the five CSVs is produced by `reasoning/code/run_2026_11_10.py` driving
the shared Monte-Carlo engine `reasoning/code/bdbv_model.py`. **No forecast value is typed into a
script.** Every judgment call is a named parameter in the run file with its dated evidence in the
comment above it, and this document walks each one.

---

## 1. Data, sources and the anchor

### 1.1 Primary source

Counts are taken from the **DRC national daily situation reports** published by the
**Institut National de Santé Publique (INSP)**, `insp.cd`, as the task requires. Each report was
downloaded as a PDF and read with `pdftotext -layout`; none of the figures in this section is
taken from an aggregator.

| reporting date | SitRep N° | publication | uploaded (media API) | file |
|---|---|---|---|---|
| Sat 31 Oct | N°170 | 1 Nov | 2026-11-02T05:19:42 | [`final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf) |
| Sun 1 Nov | N°171 | 2 Nov | 2026-11-03T09:41:23 | [`SitRep_MVE_RDC_N_171_01-11-2026_1.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_171_01-11-2026_1.pdf) |
| **Mon 2 Nov** | **— none —** | — | — | **no report exists** |
| Tue 3 Nov | N°173 | 4 Nov | 2026-11-05T07:16:32 | [`final_draft_SitRep_MVE_RDC_N_173_03-11-2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_173_03-11-2026.pdf) |
| Wed 4 Nov | N°174 | 5 Nov | 2026-11-06T10:27:17 | [`final_draft_SitRep_MVE_RDC_N_174_04-11-2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_174_04-11-2026.pdf) |
| Thu 5 Nov | N°175 | 6 Nov | 2026-11-07T07:24:20 | [`final_draft_SitRep_MVE_RDC_N_175_05-11-2026.pdf`](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_175_05-11-2026.pdf) |
| Fri 6 Nov | N°176 | 7 Nov | 2026-11-08T15:49:38 | [`SitRep_MVE_RDC_N176_06-11-2026_vf.pdf`](https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N176_06-11-2026_vf.pdf) |
| **Sat 7 Nov** | **N°177** | **8 Nov** | **2026-11-09T05:17:44** | [**`SitRep_MVE_RDC_N177_07-11-2026_final_corrige.pdf`**](https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N177_07-11-2026_final_corrige.pdf) |

**The missing Monday.** SitRep N°172 for 2 November exists nowhere. The WordPress media REST API
(`https://insp.cd/wp-json/wp/v2/media?per_page=100&orderby=date&order=desc`) jumps straight from
the N°171 file to the N°173 file; the posts API
(`https://insp.cd/wp-json/wp/v2/posts?per_page=20&orderby=date&order=desc`) likewise lists
"SitRep N°171/MVE-BDBV/01/11/2026" then "SitRep N°173/MVE-BDBV/03/11/2026"; `?search=172` returns
nothing; and no asset or post anywhere on the site contains "172". No report explains the gap, and
there is no publication-lag explanation — N°173 was uploaded on schedule.

**No report exists for 8 or 9 November either.** N°177, uploaded 2026-11-09T05:17:44, is the newest
INSP asset of any kind. The printed publication date runs one day behind the upload for the two most
recent issues, so N°178 would be expected around 10–11 November and had not appeared at the cutoff.

**The anchor is triple-sourced.** Two independent agencies published the same pair on 9 November:

- **ECDC**, 9 November 2026: *"As of 8 November 2026, the Democratic Republic of the Congo (DRC)
  reported a total of 10 920 confirmed cases, including 5 323 related deaths (from data up until
  7 November) … In total, 69.8% of identified case contacts were under follow-up"*
  ([link](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09)), citing
  SitReps 175/176/177 explicitly, with the identical eight-province breakdown.
- **NICD (South Africa)**, updated 9 November 2026: DRC as of 7 November — 10,920 confirmed,
  5,323 deaths, 2,940 recovered, CFR 48.7 %
  ([link](https://www.nicd.ac.za/bundibugyo-virus-disease-updates/)).

### 1.2 The daily chain, and the audit of it

| date | SitRep | cum cases | cum deaths | stated 24 h cases | stated deaths (comm + CTE) | samples | positivity |
|---|---|---|---|---|---|---|---|
| Sat 31/10 | N°170 | 10,467 | 5,103 | +53 | +45 (26 + 19) | 421 | 12.6 % |
| Sun 01/11 | N°171 | 10,532 | 5,126 | +65 | +23 (20 + 3) | 464 | 14.0 % |
| **Mon 02/11** | **none** | — | — | **(+74 recovered)** | **(+38 recovered)** | — | — |
| Tue 03/11 | N°173 | 10,668 | 5,198 | +62 | +34 (18 + 16) | 441 | 14.1 % |
| Wed 04/11 | N°174 | 10,741 | 5,230 | +73 | +32 (23 + 9) | 526 | 13.8 % |
| Thu 05/11 | N°175 | 10,803 | 5,267 | +62 | +37 (22 + 15) | 454 | 13.7 % |
| Fri 06/11 | N°176 | 10,879 | 5,302 | +76 | +35 (22 + 13) | 456 | 16.7 % |
| **Sat 07/11** | **N°177** | **10,920** | **5,323** | **+41** | **+21 (12 + 9)** | **423** | **9.7 %** |

Five checks, all of which pass:

1. **All six observed case transitions equal that report's own stated 24 h count exactly** — 65, 62,
   73, 62, 76, 41 — and so do all six death transitions — 23, 34, 32, 37, 35, 21. There is no repeat
   of last week's Wednesday discrepancy, and every daily report states *"Aucune nouvelle zone de
   santé n'a été touchée"*, so no zone entered the table retrospectively.
2. **The stated and recovered increments sum to the observed week on both metrics**:
   `65 + 74 + 62 + 73 + 62 + 76 + 41 = 453 = 10,920 − 10,467` and
   `23 + 38 + 34 + 32 + 37 + 35 + 21 = 220 = 5,323 − 5,103`. The 2 November increment is recovered
   from the bracketing cumulatives (10,532 → 10,668 over two days against N°173's stated 62, and
   5,126 → 5,198 against its stated 34), so the day is *missing*, not zero, and it costs the anchor
   nothing.
3. **N°177's eight-province Tableau 1 reproduces the national cumulative exactly**:
   `7,614 + 2,697 + 486 + 96 + 3 + 13 + 2 + 9 = 10,920` and
   `3,594 + 1,478 + 213 + 31 + 1 + 4 + 1 + 1 = 5,323`. Printed CFR 48.7 % = 5,323 / 10,920.
4. **The 493 unallocated Ituri deaths are a standing line and are frozen.** Tableau 2 of *both*
   N°170 and N°177 carries an Ituri row `A ventiler … 493`, footnoted *"des décès confirmés survenus
   dans les différents CTE de la province qui sont en cours de ventilation pour être classifiés par
   zone de santé"*. **It is identical on the two dates**, so it contributed exactly zero to the
   anchor week and Ituri's +111 deaths are all in named zones. Last run *inferred* a pool of this
   order from the 29 October harmonisation episode; it is now printed as a line item on both ends of
   the week, which confirms the inference and removes it as a source of anchor error. 493 is
   **2.24 weeks of deaths at the anchor week's rate and 9.3 % of the national cumulative confirmed
   deaths**, sitting unattributed for at least ten days. It is used in §5 and §6, not in the anchor.
5. **Laboratory arithmetic reproduces the printed positivity to the printed decimal on all six
   reporting days.**

**One caveat on N°177 itself.** The file is named `..._final_corrige.pdf` but was published with
editorial queries still in the text — *"Un total de 423 (À l'équipe : Q2) nouveaux échantillons"*,
*"(À l'équipe : 363 la veille + 79 admissions − 71 sorties = 371 et non 363 …)"*, *"(À l'équipe :
6 + 73 = 79 et non 81 …)"*. **The national headline cumulative and Tableaux 1–2 are internally
consistent and reconcile with the previous day; the narrative sub-sections are not reliable**, and
this document quotes the narrative only where WHO or Africa CDC corroborates it.

**The Africa CDC death series is not interchangeable with this one.** Africa CDC Executive Brief 159
(reporting date 30 October) carries DRC at 10,414 cases and **5,372 deaths, CFR 51.6 %**, because it
took forward the Ituri harmonisation of 29 October: *"the previously reported cumulative deaths were
revised from 3,436 to 3,750 … Consequently, the DRC's cumulative deaths total 5,372."* ECDC's
3 November update states that the +314 deaths *"were not reflected in the subsequent reports of
1 November and 2 November 2026"*. **This run targets the WHO/INSP series throughout** and never mixes
the two. By 5 November Africa CDC had itself reverted to the WHO/INSP series (10,668 / 5,198 at
3 November).

### 1.3 The weekly series

Sunday–Saturday weeks, report-date basis, from Saturday cumulatives each read from its own SitRep.

| week ending | new confirmed cases | new confirmed deaths | ratio | source |
|---|---|---|---|---|
| 2026-09-05 | 563 | 264 | 0.469 | 6,041 → 6,604 / 2,911 → 3,175 |
| 2026-09-12 | 596 | 300 | 0.503 | 6,604 → 7,200 / 3,175 → 3,475 |
| 2026-09-19 | 472 | 224 | 0.475 | 7,200 → 7,672 / 3,475 → 3,699 |
| 2026-09-26 | 395 | 202 | 0.511 | 7,672 → 8,067 / 3,699 → 3,901 |
| 2026-10-03 | 477 | 213 | 0.447 | two-week total minus INSP's published SE40 |
| 2026-10-10 | 434 | 222 | 0.512 | INSP SE40 bulletin |
| 2026-10-17 | 477 | 225 | 0.472 | 8,978 → 9,455 (INSP SE41/SE42: 478 / 225) |
| 2026-10-24 | 509 | 280 | 0.550 | 9,455 → 9,964 (INSP SE42: 509 / 280) |
| 2026-10-31 | 503 | 262 | 0.521 | 9,964 → 10,467 |
| **2026-11-07** | **453** | **220** | **0.486** | **10,467 → 10,920 ← ANCHOR WEEK** |

One historical Saturday is still missing — 3 October, N°142 was never published — and is **not
imputed**. The pair is split using INSP's own published weekly figure (SE40 prints 434 / 222 for the
week ending 10 October), so the two-week total is observed exactly and no window used below starts
inside the pair.

**This week there is no independent weekly cross-check.** No SE43 (25–31 Oct) or SE44 (1–7 Nov)
bulletin has been published: the newest `Repartition_hebdomadaire_des_cas_deces_letalite_SE*` asset
is **SE42, uploaded 2026-10-30T07:23:51**, and the newest "Semaine Épidémiologique" post is SE42 /
meeting of 28 October. `?search=SE43` and `?search=SE44` both return empty, and direct URL guesses
404. The bulletin is presented at the Comité National de Coordination on the Wednesday after the
epi-week, so **SE43 is about a week overdue**. Three inputs that validated the last two runs are
therefore absent: the weekly confirmation of the Sunday–Saturday totals, the EpiEstim zone panel
(the newest remains the 21-day window to 18 October, **three weeks stale**), and the published
line-list right-truncation statement that gave deliverable 5 its first external validation.

### 1.4 What the series says: the four-week plateau has broken downward

```
cases   563 596 472 395 477 434 477 509 503 453
deaths  264 300 224 202 213 222 225 280 262 220
log steps, cases:  +0.057 -0.233 -0.178 +0.189 -0.094 +0.094 +0.065 -0.012 -0.105
log steps, deaths: +0.128 -0.292 -0.103 +0.053 +0.041 +0.013 +0.219 -0.066 -0.175
```

Nested log-linear windows, computed in the run file rather than typed:

| metric | 4-week | 6-week | 8-week | mean (`G_NOW`) | 10-week |
|---|---|---|---|---|---|
| cases | **−0.01667** | +0.00713 | +0.01441 | **+0.0016** | −0.0139 |
| deaths | **−0.01339** | +0.02507 | +0.02391 | **+0.0119** | −0.0067 |

**The windows' ranking by conservatism inverted in exactly one week.** A week ago the four- and
six-week slopes on cases were +5.08 % and +4.28 % and the eight-week slope was −0.40 %; now the
four-week slope is −1.67 % and the eight-week slope is +1.44 %. That inversion is the central
structural fact of this run and it drives two changes in §2.2 and §3.

Pairing to cancel the fortnightly oscillation: w/e 24 + 31 Oct = 1,012 cases / 542 deaths, against
w/e 31 Oct + 7 Nov = 956 / 482, i.e. **−5.5 % on cases and −11.1 % on deaths**.

### 1.5 The decline is mostly real, and the evidence is the shape of the net

This is the central judgment of the run, so the arithmetic is given in full. Last week the
laboratory net **narrowed** and the yield **rose**: samples 3,563 → 3,114 (−12.6 %) with positivity
14.3 % → 16.2 %. **This week it is the mirror image.**

| indicator | w/e 31 Oct | w/e 7 Nov | change |
|---|---|---|---|
| samples analysed | 3,114 (7 days) | **3,225** (6 observed days × 7/6) | **+3.5 %** |
| positivity | 16.2 % (503/3,114) | **13.7 %** (379/2,764) | **−15 % relative** |
| alerts notified (daily table) | 3,246 | **3,686** | **+13.6 %** |
| alerts verified | 98.9 % | **100 %** | — |
| validated as suspect | 506 (15.6 %) | **457 (12.4 %)** | more alerts, fewer suspects |
| contact follow-up (weekly mean) | 85.1 % | **79.7 %** | −5.4 pts |
| contacts under follow-up | 36,517 | **33,346** | −8.7 % |
| community share of confirmed deaths | 66.8 % | **64.3 %** | −2.5 pts |

**A wider net at a lower yield finding ten per cent fewer cases is a real decline.** If the fall
were an artefact of testing capacity, positivity would have risen, as it did last week.

WHO's independent count over an offset week agrees on direction: *"During 26 October – 1 November,
2885 new samples were tested nationally, of which 469 (16.3%) were positive; on 1 November, 464
samples were analysed and 65 (14.0%) were positive"* (External Situation Report 24).

### 1.6 But a nurses' strike ran through the whole week

A *"grève sèche des prestataires infirmiers"* is recorded in **every** daily report of the anchor
week, and it is the largest new confounder this series has seen:

- N°171 (1 Nov): *"dans un contexte de grève sèche des prestataires infirmiers dans l'ensemble de la
  province"*; the Magambe point of control *"est à l'arrêt en raison de la grève des prestataires"* —
  still halted in N°175 and N°176.
- N°174 (4 Nov): *"la fonctionnalité des ESS face à la grève des professionnels de santé non
  médecins montre que seuls 188 [ESS fonctionnels]"*; in Bas-Uélé the strike *"prive les 13 HGR de
  63,5 % de [leur personnel]"*.
- N°173: *"une menace de grève des prestataires pèse sur les CTE, seuls 2 CTE sur 8 sont normés"*;
  N°175: CTE staff threatening to strike *"faute de paiement"*.
- The Kasenyi CTE in Ituri did not report at all on several days (completeness 27/28).
- Point-of-entry coverage fell to 22 of 61 sites with 72–76 % of travellers sensitised, *"en raison
  de la grève"*.

WHO corroborates and generalises: *"insecurity, health-worker strikes in Bas-Uélé and Tshopo and the
suspension of response activities in Bafwasende Health Zone continue to constrain surveillance and
response operations"*.

**The facility channel is degraded while the laboratory and alert channels are intact and widening.**
That is the signature of a count that is slightly low rather than badly wrong, and it is why the
central path in §2 sits *above* the observed week rather than on it.

### 1.7 Contact tracing collapsed — but mostly by composition

Daily follow-up rate: 86.6 (31 Oct), 84.0, —, 83.9, 82.7, 82.6, 75.4, **69.8** (7 Nov), a six-day
mean of 79.7 % against 85.1 %, ending at the **lowest value of the outbreak**. The province detail
explains most of it:

| province | contacts 31 Oct | contacts 7 Nov | follow-up 31 Oct | follow-up 7 Nov |
|---|---|---|---|---|
| Ituri | 17,106 | **10,416 (−39 %)** | 94.3 % | 82.9 % |
| Nord-Kivu | 15,533 | **19,138 (+23 %)** | 79.3 % | **62.3 %** |
| Tshopo | 942 | 1,275 | 73.0 % | **49.3 %** |
| Haut-Uélé | — | 2,250 | — | 80.9 % |
| Bas-Uélé | 695 | 267 | 100 % | 99.6 % |

The national rate is a contact-weighted average, and the weight moved from the province that traces
well to the province that traces badly, which on its own moves the national figure several points.
**But Nord-Kivu's own rate also fell 17 points, in the province that is now half the epidemic**, and
Tshopo's 49.3 % is recorded as being driven by *"les données de Bafwasende [qui] ne sont pas
disponibles en raison de l'arrêt des activités pour cause d'insécurité"*.

WHO's own reading of a slightly earlier week is more favourable — *"Average follow-up performance
improved slightly, from 84.3% to 85.4% … Approximately one in six contacts is still not reached each
day"* — which is consistent: WHO's window ends 1 November, before the collapse.

### 1.8 Bafwasende has been a structural zero since 24 October

N°171 states that response activities *"restent suspendues dans la ZS de Bafwasende depuis le
24 octobre 2026"*. WHO adds: *"two confirmed patients who escaped from the Bafwasende CTE remain
untraced and a building of the CTE was burnt down"*. N°177 records that a community health worker's
house was burned there and that youths tried to recover a corpse. The precipitating event was the
killing of a nurse and the wounding of a colleague responding to a suspected case
([UN News, 26 October](https://news.un.org/en/story/2026/10/1168667)).

**The zone reported 18 cumulative cases on 31 October and 18 on 7 November — an exact zero** in a
zone INSP's own EpiEstim panel put at Rt 1.96 (P(Rt>1) = 99 %) three weeks ago and the published
model still puts at P(Rt>1) = 0.700. This is the clearest single piece of evidence that part of the
week's shortfall is missing surveillance rather than missing transmission.

### 1.9 Geography: Ituri fell, Nord-Kivu did not, and the border corridor grew

Province-level, Tableau 1 of N°170 against N°177, differenced in the run file (`PROV_NEW`):

| province | 31 Oct | 7 Nov | new cases | previous week | change |
|---|---|---|---|---|---|
| **Nord-Kivu** | 2,479 | 2,697 | **+218** | 228 | −4.4 % |
| **Ituri** | 7,412 | 7,614 | **+202** | 233 | −13.3 % |
| Haut-Uélé | 460 | 486 | +26 | 24 | +8.3 % |
| Tshopo | 92 | 96 | +4 | 15 | **−73 %** |
| Nord-Ubangi | 6 | 9 | +3 | 3 | — |
| Bas-Uélé, Sud-Kivu, Sud-Ubangi | — | — | 0 | 0 | — |

**Nord-Kivu has overtaken Ituri for the first time in the outbreak**, and the national decline is
almost entirely Ituri (−31) and Tshopo (−11). Nord-Kivu's cumulative CFR is 54.8 % against Ituri's
47.2 %, so the mix shift continues to push the national CFR up even as deaths fall. WHO's
independent 21-day comparison says the same thing from a different window: **Ituri 748 → 736
(−1.6 %), Nord-Kivu 486 → 607 (+24.9 %)**, Haut-Uélé 72 → 84, Tshopo 20 → 33 (+65.0 %).

Health-zone detail, differenced in the run file (`ZONE_NEW`):

| zone | province | new cases | new deaths | cumulative | previous week |
|---|---|---|---|---|---|
| **Beni** | Nord-Kivu | **112** | 58 | 703 → 815 | 117 |
| Mandima | Ituri | 62 | 30 | 488 → 550 | 66 |
| **Mutwanga** | Nord-Kivu | **40** | 8 | 55 → 95 | **13 → ×3** |
| Bunia | Ituri | 34 | 18 | 2,007 → 2,041 | **66 → halved** |
| Mambasa | Ituri | 31 | 15 | 101 → 132 | 20 (+55 %) |
| Mangala | Ituri | 17 | 5 | 398 → 415 | 12 |
| Rwampara | Ituri | 16 | 11 | 1,203 → 1,219 | 20 |
| Oicha | Nord-Kivu | 15 | 2 | 89 → 104 | 23 |

then Nizi 13, Kalunguta 13, Pawa 13, Mabalako 11, Lita 9, Mongbwalu 9, Isiro 7, Masereka 7, Katwa 7,
Butembo 6, Wamba 4, Rimba 4, Kabondo 4, Nia-Nia 3, Musienene 3.

Four reads matter for the parameters:

- **Beni is still the engine and did not decline**: 112 of 453 (24.7 %) and 58 of 220 deaths
  (26.4 %). In a week when the nation fell 9.9 %, Beni fell 4.3 %. The published model forecasts
  Beni at about **128** cases next week (90 % CrI 65–224).
- **Mutwanga tripled, and Mutwanga is the border.** 55 → 95 confirmed (+72.7 %). WHO's own 21-day
  comparison puts it at 14 → 43 (+207 %) and lists it among the six largest absolute rises in the
  country. The Kasindi/Mpondwe crossing into Uganda sits inside ZS Mutwanga, and N°177 records a
  PSEA briefing for *"13 membres de l'équipe du centre d'isolement de Kasindi-Lubiriha"* — an active
  isolation centre at the border post.
- **The Kasindi corridor took a larger share of a smaller week**: the twelve Beni–Butembo–Kasindi
  zones took **211 of 453 (46.6 %)** against 206 of 503 (41.0 %). The corridor's absolute count rose
  while the national count fell 10 %.
- **Ituri's decline is Bunia's.** Bunia halved (+66 → +34) and Rwampara slowed, while Mandima and
  Mambasa — the Biakato/Nia-Nia forest axis — stayed high and grew. The province average conceals a
  split, which Africa CDC states directly: *"Beni, Mambalako, and Oicha are Increasing, Mandima,
  Bunia, Nizi and Katwa are seeing improvements."*

### 1.10 Two geographies that reversed, and one that did not

**Kisangani stalled, reversing last week's headline.** Tshopo went 92 → 96, and the five Kisangani
city health zones went 73 → 77: **Kabondo +4 and every other city zone exactly zero**
(Makiso-Kisangani 37 → 37, Mangobo 10 → 10, Lubunga 1 → 1, Tshopo ZS 5 → 5). Two caveats keep this
from being a clean zero: Tshopo's contact follow-up is 49.3 %, the worst in the country, and WHO
records *"two modules of the Kisangani (Tshopo) platform are out of service, and the Kisangani
laboratory is close to a stock-out of extraction buffer"*.

**The Uganda-facing Ituri zones woke up.** ZS Mahagi *"a notifié un nouveau cas après 91 jours sans
cas confirmé"* (N°174, 4 November). Africa CDC's 5 November briefing classifies zones with a ≥21-day
gap and a rise in the last 21 days as **resurgent** and names eleven: *"Damas, Kilo, **Mahagi**,
Alimbongo, **Ariwara**, Boga, Drodro, Fataki, Kambala, **Logo**, **Tchomia**"* — four of them the
Lake Albert / West Nile zones facing Uganda. **Last run recorded precisely these zones as having
gone quiet; they have come back.**

**Nord-Ubangi kept growing on the CAR frontier.** 6 → 9 confirmed (Wapinda 3 → 5, Yakoma 3 → 4, the
new Yakoma case notified 6 November) and its first death. WHO calls Yakoma *"the most recently
affected health zone"*, added 28 October. The province still prints "ND" for alerts, reports **zero
contacts under follow-up**, and has no Ebola treatment centre — but **its provincial public health
laboratory began reporting at the end of October**, its first testing capacity.

### 1.11 What else deteriorated, all operational rather than epidemiological

- **Nord-Kivu's treatment centres are at or over capacity**: *"les CTE/CT frôlent la saturation
  (94,6 %)"* (N°173), *"l'occupation globale dépasse la [capacité]"* (N°174). WHO: Nord-Kivu had
  *"541 patients under care (178 confirmed and 363 suspected …), of whom 179 (33.1%) were managed
  outside designated treatment centres; occupancy of CTE/CT beds reached 85.4% (362/424)"*, with
  *"only five of 16 ambulances … operational"*.
- **Infection control is failing where the cases are**: eleven PCI-WASH score cards in Nord-Kivu
  average **32.2 %**; 4 of 17 identified households and 6 of 10 facilities decontaminated; five rings
  open of six with *"un gap significatif dans la zone de santé de Beni"*; **one front-line health
  worker infected** among the confirmed cases in ZS Katwa. Nationally, WHO: *"During 26 October –
  1 November, 125 healthcare facilities were assessed nationally, of which only six scored above
  80%."*
- **Security**: a **grenade** was found at the entrance to the Beni health-zone office; the Avakubi
  PoC is non-functional for insecurity; an ambulance was stoned at Oicha on 2 November; *"gunfire by
  unidentified persons prevented health checks at the Iga Barrière PoC in Nizi (Ituri) on
  1 November"*; the Butuhe PoC has been closed since 26 September; threats against PoC staff persist
  on the Butembo and Bolebole axes.
- **Laboratory consumables**: one of five RadiOne machines in Isiro and two Kisangani modules out of
  service; Bas-Uélé has 45 kg of chlorine left, no diesel, no UPS; PCI kits missing in Haut-Uélé;
  16 sampling failures in Ituri.
- **Safe burial slipped where it matters**: WHO reports national completion falling from 1,150 of
  1,274 requests (90.3 %) to **1,060 of 1,216 (87.2 %)** with **63 refusals**, and *"On 1 November,
  however, only 117 of 203 requests (57.6%) were completed and 80 were carried forward"*; weekly
  completion lowest in **Nord-Kivu at 79.8 %** and **Bas-Uélé at 2 of 5**.
- **Vaccination is compassionate, partial and supply-limited.** Nord-Kivu has reached 2,266 of 7,105
  target front-line workers (31.9 %) with 334 doses left of 2,600; Ituri's cumulative is 3,023;
  Tshopo reports 13,036 (87.1 %) but with a 544-record gap between Excel and DHIS2; Haut-Uélé
  received 3,000 Ervebo doses but *"le carburant manque pour le groupe électrogène de la chaîne de
  froid à ultra-basse température"*. Tshopo states it plainly: *"Vaccination actuellement mise en
  œuvre dans un cadre compassionnel et non préventif."* Africa CDC's 3 November totals are 17,381
  compassionate-use, 2,748 BRAVO and **55 TUMAINI** (ring trial), 20,129 front-line workers in all,
  against 70,000 doses received from the ICG.

### 1.12 What the agencies say

**WHO Disease Outbreak News 2026-DON625, published 6 November 2026**, cut-off 3 November
([link](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625)):
*"As of 3 November, cumulative confirmed cases have reached 10 668, including 5198 deaths and 2881
recoveries"*, CFR 48.7 %; *"In the last 21-day period, as of 3 November, 1463 new confirmed cases
were reported"* (= 487.7 a week); 67 health zones across eight provinces with **active transmission
in 51**; Nord-Kivu the highest 7-day count (232 as of 3 November); *"sustained, high-level
transmission"*. **No Rt, growth rate or doubling time.** *"Of the 512 deaths reported since
21 October, 335 occurred in communities and 177 in treatment centres"* (65.4 %). Contacts seen daily
over the previous 14 days averaged **86 %**, with Tshopo 71 % and Nord-Kivu 82 %. Risk rating
restated unchanged — DRC **very high**, land neighbours **high**, rest of the African region and
global **low** — with the Rapid Risk Assessment *"currently being revised"* and **still unpublished**
(v4 of 20 August remains current). Its cumulative pair matches INSP's N°173 exactly.

**WHO AFRO Weekly External Situation Report 24, data as of 1 November 2026**
([PDF](https://iris.who.int/bitstreams/c09f292b-cd7e-42a5-bdd4-7a031c606fc9/download)) is the
richest document in the window. *"The seven-day moving average ranged between 67 and 76 confirmed
cases per day during the reporting period, peaking at 76 cases per day on 29–30 October before
easing to 67 on 1 November, still below the mid-August peak of 94."* Its 21-day comparison is
**1,466 against 1,333 cases, +10.0 %**, and **745 against 649 deaths, +14.8 %**, with the death rise
*"concentrated in Nord-Kivu"* (230 → 303, +31.7 %). Of 45 health zones reporting in the last
21 days, incidence **rose in 26, fell in 27, unchanged in 1**. Its verdict: *"transmission is not
declining … the epicentre is shifting towards Nord-Kivu."*

**Africa CDC's continental press briefing of 5 November 2026** supplies the hardest ascertainment
numbers this series has had, quoted in §6. **No Africa CDC Epidemic Intelligence Weekly Report, no
BVD brief numbered 160+, no WHO AFRO Weekly Bulletin (latest Week 41, 11 October) and no WHO
External Situation Report 25 was published in the window.** US CDC's Center for Forecasting and
Outbreak Analytics (2 November) says only that *"the current growth rate of the outbreak may have
stabilized based on reported cases"* and declines to give a number; its scenario assessment puts the
most likely scenario at **C**, confidence **moderate**, horizon through January 2027.

### 1.13 The published real-time model — and it now disagrees

Build **`results-3486`** of `epiforecasts/BVDOutbreakSize`, released **2026-11-07**, **data cut
4 November 2026** (SitRep N°174). Weekly increments of new confirmed cases from its archived draws:

| week | cases, median (90 % CrI) | deaths, median (90 % CrI) |
|---|---|---|
| to 11 Nov | 598.5 (434–809) | 263.5 (204–340) |
| to 18 Nov | 606 (398–905) | 275.5 (204–364) |
| to 25 Nov | 623 (368–1,052) | 291.5 (202–437) |
| to 2 Dec | 648 (337–1,234) | 311 (193–539) |

Its latest **R_T is 1.12 (90 % CrI 0.83–1.58) with P(R_t>1) = 0.738**, up from 1.005 and 0.517 at the
25 October cut, and its latest growth rate turned **positive** (+0.003 to +0.014 per day at 30 %)
where the 1 November cut had it negative. **It is the only independent input that disagrees with the
decline**, and it is not dismissed: it is why the central path sits above the observed week and why
`reacceleration` carries real mass in §3.

Its weight nevertheless falls 0.07 → 0.05, on three dated grounds set out in the run file: it has
over-predicted three weeks running (564.5 against 472 observed for the week to 1 November, +20 %;
the build before it implied 687 against 503); its published scoring gives **relative CRPS 5.19 on
confirmed cases and 6.69 on confirmed deaths against a persistence baseline**, bias +0.39, worst at
28 days (8.25 and 11.69); and its `expected_confirmed_T` at its own 4 November cut is
10,809–12,022 at 90 % while the published cumulative that day was **10,741** — below even the 90 %
lower bound. The last point is recorded as a caveat rather than asserted as an error, because the
parameter may be defined to include modelled-but-unreported confirmations and the methods page does
not settle it. Its own convergence note matters for §6 and §7: the joint fit's worst R-hat is 1.05
with bulk ESS 55, but **across all twelve fits the worst R-hat is 2.14 with ESS 5, in the DRC onsets
fit** — precisely the fit underlying the ascertainment and reporting-delay quantities.

What the model *is* trusted for is a lot: its 90 % coverage is 0.86–0.88 against a nominal 0.90, and
every stream of last week's frozen validation fell inside its 90 % interval, so **its intervals are
honest even where its median is high**. Its zone and province panel is used in §4 because it agrees
with the INSP tables computed here independently:

| unit | P(R_t>1) | unit | P(R_t>1) |
|---|---|---|---|
| Nord-Ubangi (province) | **0.914** | Wapinda (zone) | **0.939** |
| Nord-Kivu (province) | 0.814 | **Mutwanga** | **0.831** |
| Tshopo (province) | 0.628 | Beni | 0.762 |
| Haut-Uélé (province) | 0.623 | Kabondo | 0.755 |
| **Ituri (province)** | **0.436** | Bafwasende | 0.700 |

---

## 2. Deliverable 1 — Numbers

### 2.1 The model

`bdbv_model.Simulation` draws **200,000 joint paths** of weekly new reported confirmed cases and
deaths from the anchor week. Per path:

- a persistent drift `d ~ N(MU_DRIFT, TAU_DRIFT²)` is drawn once;
- the weekly log-growth at horizon `k` is `g_k = G_LONG + (d − G_LONG)·PHI^(k−1)`, so the path's own
  rate decays geometrically toward the long-run pull;
- the latent level evolves `lvl ← lvl·exp(g_k + N(0, SIGMA_LEVEL²))`;
- the reported count is `NegBin(lvl, NB_SIZE_CASES)`;
- deaths come from the **reported** death-to-case ratio: `ratio = RATIO_0·exp(N(0, RATIO_SD²))`
  clipped to [0.30, 0.70], applied to `LAG_W·lvl_{k−1} + (1−LAG_W)·lvl_k` with an independent weekly
  wobble `exp(N(0, RATIO_WEEK_SD²))`, then `NegBin(·, NB_SIZE_DEATHS)`.

`new` at `+k` is that path's week-`k` count; `cumulative` at `+k` is `anchor + Σ_{j≤k}` on the same
path. **Quantiles are taken of the resulting joint distribution, never added**, which is why
`+1` cumulative equals `anchor + +1 new` at every quantile (an exact identity on each path, checked
by the validator) while `+2..+4` cumulative quantiles are strictly narrower than the sum of the
`new` quantiles.

### 2.2 The central path

Eight candidates for the week ending 14 November, blended in logs. **The weights are the judgment;
the candidate values are arithmetic on the observed series or quotations from a named source.**

| candidate | value | weight | what it asserts |
|---|---|---|---|
| flat | **453.0** | 0.29 | the 9.9 % step down is the new level |
| continuation | 408.0 | 0.10 | one more −9.9 % step |
| level reversion, 4 wk | 485.5 | 0.11 | the anchor week was a low draw from ~490 |
| level reversion, 3 wk | 488.3 | 0.09 | ditto |
| trend, 4-week fit | 465.2 | 0.12 | computed, `FITS["cases"][4]` |
| trend, 6-week fit | 486.8 | 0.12 | computed |
| trend, 8-week fit | 494.7 | 0.12 | computed |
| published model | 601.7 | 0.05 | `results-3486`, day-weighted |

**The structural change: the three nested trend windows are now weighted equally.** Last run split
the trend weight 0.17 / 0.09 / 0.08 in favour of the eight-week window, on the argument that it was
the only one spanning a full turn of this series' oscillation — and, at that time, also the most
*conservative* of the three. This week the roles inverted exactly (§1.4), so keeping that split
would assert the most *bullish* of the three while quoting a conservatism argument for it. **An
allocation whose sign flips with the data it is applied to is an accident, not a prior.** Equal
weights make the trend block carry no directional view, which is the honest representation of three
windows that disagree by sign.

The published-model candidate covers 8–14 November by day-weighting its two reported weeks:
`(4 × 598.5 + 3 × 606) / 7 = 601.7`.

**A candidate that was deliberately not added.** WHO's DON625 gives 1,463 confirmed cases in the
21 days to 3 November, i.e. **487.7 a week**, and WHO SitRep 24 gives 1,466 in the 21 days to
1 November (**488.7 a week**). Earlier runs carried a "WHO 21-day" candidate; it is *not*
reinstated, because at 487.7 it is within 0.5 % of the three-week level-reversion candidate (488.3)
that is already in the set at weight 0.09. Adding it would double-weight the same number under two
names. It is used instead as a cross-check: the blend's three-week-mean component already reproduces
WHO's 21-day average to better than one case.

```
log-blend = exp(Σ w_i · log v_i) = 471.72
```

Two shades are then applied:

- **`SHADE_SURVEILLANCE = 0.985`** (−1.5 %), the largest reporting shade this series has taken. The
  driver is the strike and the contact-tracing collapse, **both unresolved at the cutoff and both
  worse at the end of the anchor week than on average across it**: follow-up ran 84.0 → 69.8 within
  the week, so the +1 week starts from 69.8, not from the 79.7 mean. Against it, and why the shade
  is −1.5 % and not −5 %: the laboratory and alert channels are intact and widening, and Africa CDC
  puts cases found outside the contact list above 85 %, so the pass-through from contact tracing to
  case ascertainment is a fraction of the headline fall. The sign is two-sided — a strike that
  settles inside the horizon produces a *backlog rebound* — which is why most of it is carried in
  §5 (delay) rather than §6 (permanent loss). 1.5 % of a 470-case week is seven cases.
- **`SHADE_CONTROL_MEASURES = 1.000`**, held at exactly neutral for a second run. The one control
  lever that changed is vaccination, and §1.11 shows why it cannot be counted as transmission
  control: compassionate Ervebo, a Zaire-ebolavirus vaccine whose efficacy against Bundibugyo SAGE
  declared unknown on 19 August 2026, supply-limited, with the TUMAINI ring trial at 55 people
  vaccinated and results expected in **early 2027** — far outside this horizon.

```
PLUS1_CENTRAL = 471.72 × 0.985 × 1.000 = 464.64
MU_DRIFT      = log(464.64 / 453)       = +0.02537   (×1.0257)
```

**The +1 central path is 465 cases, +2.6 % on the observed week and −7.6 % on the week before it.
The step down is accepted — the central path is nowhere near the ~490 plateau the level-reversion
candidates assert — but it is not extrapolated.**

`G_LONG` is cut from −0.008 to **−0.025**, the largest move this parameter has taken. The arithmetic
is in §1.4: the ten-week slope is −0.0139 and the four-week slope has crossed zero. What has changed
beyond the slope is the **yield** (§1.5) — the first week of this series in which the surveillance
evidence points the same way as the count. What stops it going further is in §1.13 and §1.9: the
independent model says the opposite, Nord-Kivu is not declining, and Nord-Ubangi's P(R_t>1) is 0.914
on a third week of growth. −0.025/week is a halving time of 28 weeks and moves the four-week count
by about 2 %.

`PHI = 0.75` is unchanged for an eighth run, and deliberately so: **lowering it to manufacture a
declining median would be fitting the reversion speed to its own output.** The consequence is
explicit — the median path is **463, 469, 470, 469** — so *this run forecasts a new, lower plateau,
not a decline*. The possibility of a sustained decline is carried in the lower quantiles and in
`peak_decline`, not in the median.

### 2.3 Deaths, and the cross-check that fixes `RATIO_0`

`RATIO_0` is **not** a free parameter. The same eight candidates at the same weights are run on the
death series and the ratio is solved to reproduce that blend:

| candidate | value | | candidate | value |
|---|---|---|---|---|
| flat | 220.0 | | trend 4 wk | 237.4 |
| continuation | 184.73 | | trend 6 wk | 257.4 |
| level 4 wk | 246.75 | | trend 8 wk | 255.9 |
| level 3 wk | 254.00 | | published | 268.6 |

```
death blend × 0.985            = 231.07
base₁ = 0.45×453 + 0.55×464.64 = 459.41
RATIO_0 = 231.07 / 459.41      = 0.5030
→ +1 central deaths            = 231.1
```

The two routes to the +1 death forecast therefore agree by construction. 0.5030 lands between the
ten-week mean of the observed reported ratios (0.4945, log-sd 0.0615) and the four-week ratio of
totals (0.5082), having been **derived rather than chosen**, and above the anchor week's 0.4857.
The previous run's 0.5127 was scored at 0.4857 — too high by 5.6 %, its first ratio miss in three
runs — so this is a continuation of the same downward move. What keeps it above the anchor week:
Nord-Kivu, cumulative CFR 54.8 % against Ituri's 47.2 %, has just become the larger half; deaths lag
cases by about half a week, so a week in which cases fell 9.9 % and deaths fell 16.0 % has
over-shot on the death side; and the published model's own case-fatality ratio is 0.49–0.54 at
30 % CrI.

`RATIO_SD` and `RATIO_WEEK_SD` are **held** at 0.060. The empirical log-sd of the ten observed
weekly ratios is 0.0615, which the two components together already exceed by a wide margin
(√2 × 0.060 = 0.0849). A second consecutive trim on a ten-observation standard deviation would be
fitting noise, and this week's ratio move (−6.7 %) is one empirical standard deviation.

### 2.4 Why the intervals widen the way they do

Three variance components act at different speeds:

| component | parameter | behaviour with horizon |
|---|---|---|
| one-week counting noise | `NB_SIZE_CASES = 110` | **constant** — present at `+1`, never accumulates |
| transitory level shocks | `SIGMA_LEVEL = 0.100` | **random walk** — variance grows ∝ h |
| persistent drift error | `TAU_DRIFT = 0.150` | **compounds** — variance grows ∝ (Σφ^j)², fastest |

At `+1` the implied log-sd is `√(1/110 + 0.100² + 0.150²) = 0.2039`; by `+4` the drift term alone
contributes `0.150 × (1 + 0.75 + 0.5625 + 0.4219) = 0.41`. That is why the 90 % interval on new
cases runs 326–651 at `+1` (a factor of 2.0) and 216–1,011 at `+4` (a factor of 4.7).

**Cumulative intervals widen much more slowly than the `new` intervals sum**, because quantiles do
not add: at `+4` the sum of the four `new` medians is 1,871 while the cumulative median increment is
1,880, and the 90 % cumulative band (12,032–14,194, a span of 2,162) is narrower than the band adding the
four `new` 90 % quantiles would give (10,920 + 1,061 to 10,920 + 3,358 = 11,981–14,278, a span of
2,297) — the high-`new` weeks and the low-`new` weeks do not all line up on the same path.

**Calibration, over fifteen `+1` pairs** (realised ÷ forecast, cases):

```
0.701 1.082 1.208 0.772 0.846 1.177 0.963 0.796 0.842 1.463 1.052 1.128 1.084 0.998 0.913
```

geometric mean **0.9835**, log-sd **0.1973**, against the model's implied 0.2039. **The empirical
width is 3.2 % narrower than the model's and the central bias is 1.7 % high over fifteen runs.** A
3 % width disagreement on fifteen observations is not evidence; no width change is taken.

### 2.5 Ascertainment inside the Numbers forecast

The Numbers deliverable forecasts **reported** counts, so ascertainment enters only through *changes*
in reporting over the window, not through its level. **This run does not assume stable
ascertainment**: `SHADE_SURVEILLANCE = 0.985` is an explicit −1.5 % assertion that reported
ascertainment is lower in the forecast window than in the anchor week, for the dated reasons in §1.6
to §1.8. Everything else about ascertainment — its *level* — lives in §6 and does not touch these
numbers. The reported death-to-case relationship is kept consistent with the *different* reporting
of the two metrics by fixing `RATIO_0` from the observed **reported** ratio series, never from a
true CFR; §7.2 shows what that costs.

---

## 3. Deliverable 2 — Turning points

### 3.1 The current dynamics, per metric

**New confirmed cases** (Sun–Sat): 563 596 472 395 477 434 477 509 503 **453**. Nested windows
−1.67 % / +0.71 % / +1.44 % per week, mean **`G_NOW` = +0.0016**. **The current regime is, on this
estimator, exactly flat: +0.16 % per week.** Nominal doubling time 434 weeks, i.e. none. Rt proxy
with a ~15-day serial interval: `exp(0.0016 × 15/7) = 1.003`.

**New confirmed deaths**: 264 300 224 202 213 222 225 280 262 **220**. Nested windows −1.34 % /
+2.51 % / +2.39 %, mean **`G_NOW` = +0.0119**. The two metrics still do not share a regime, but both
have fallen toward zero and the gap has narrowed to one point (a week ago it was +3.0 % against
+4.6 %).

**All four outside reads sit above this estimator, and all four have cut-offs before 5 November**, so
none of them sees the last three days of the anchor week: the published model at R_T 1.12 with
P(R_t>1) = 0.738 and growth +0.003 to +0.014 per day; WHO SitRep 24 at +10.0 % per 21 days on cases
and +14.8 % on deaths with a 7-day average easing from 76 to 67 a day; WHO DON625 at 1,463 cases in
21 days and *"sustained, high-level transmission"*; and US CDC CFA declining to quantify. **That gap
is carried in `TREND_BAND`, not resolved.**

### 3.2 How the probabilities follow from the Numbers distribution

Each of the 200,000 paths is classified **individually**, on the **net** change at the end of `+k`
versus now — the endpoint, never the extreme touched — using the same paths that produce the Numbers
quantiles. Writing `r = log(W_h / W_0)` and `g = r / h`:

1. `continued_trend` if `|g − G_NOW| ≤ band(h)`, with
   `band(h) = √(TREND_BAND² + SIGMA_OBS²/h)` — the band is widened at short horizons because **one
   noisy reported week is not a regime change**;
2. else `plateau` if `|r| ≤ PLATEAU_BAND`;
3. else `reacceleration` if `r > 0`, `peak_decline` if `r < 0`.

`any_substantial_change` is the sum of the three rounded non-continuation probabilities and
`continued_trend` is `1 −` that, so both identities close exactly at two decimal places.

**`TREND_BAND = 0.0404`**, narrowed from 0.0468, is computed as the four-way mean of two measures per
metric:

| measure | cases | deaths |
|---|---|---|
| 2 sd across the three nested windows | 0.0325 | 0.0437 |
| 2 se of the 6-week log-linear fit | 0.0317 | 0.0538 |

mean **0.04043**. Note what moved: the cross-window disagreement on **cases halved** (0.0592 →
0.0325) because all three windows are now within three points of zero, while the **death six-week
standard error doubled** (0.0287 → 0.0538) because the −17.5 % death step is the largest residual
that fit has seen. The two nearly cancel.

Resulting bands and `continued_trend` intervals, printed by `main()`:

| horizon | band | cases continued | deaths continued |
|---|---|---|---|
| +1 | 0.1172 | **404 – 510** | **198 – 250** |
| +2 | 0.0876 | 381 – 542 | 189 – 268 |
| +3 | 0.0753 | 363 – 570 | 182 – 286 |
| +4 | 0.0682 | 347 – 599 | 176 – 303 |

The `+1` central paths, 465 cases and 231 deaths, sit inside `continued_trend` on both metrics —
the honest statement that **a lower plateau is now the current regime**, and that another week near
460 would be its continuation rather than a change. Note how much wider and more symmetric the case
band is than last week's (404–510 against 460–584): it is centred on a flat `G_NOW` instead of a
+3 %/week one.

### 3.3 Why `plateau` is 0.00 in all sixteen cells

`plateau` can only be non-empty where the plateau region escapes the continued-trend region, which
requires `band(h) < 0.10/h + |G_NOW|`. With `G_NOW` essentially zero on cases (+0.0016) and
`band(1) = 0.1172 > 0.10`, **the plateau region is entirely contained in `continued_trend` at every
horizon on both metrics**, so `plateau` prints 0.00 in all sixteen cells. Last run it printed 0.02
and 0.06 at `+1` only.

**This is derived, not excused, and it is the direct consequence of the regime itself becoming
flat:** when the current trend *is* a plateau, a plateau outcome is continuation, not change. The
spec's "up-then-down → plateau" paths are still captured — they are classified on the net endpoint
change, which for such a path is near zero, and near zero is now the middle of `continued_trend`.

### 3.4 The published probabilities, and the arithmetic tying them to Numbers

| metric | horizon | continued | any change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.42 | 0.58 | 0.00 | 0.26 | **0.32** |
| cases | +2 | 0.42 | 0.58 | 0.00 | 0.26 | 0.32 |
| cases | +3 | 0.43 | 0.57 | 0.00 | 0.26 | 0.31 |
| cases | +4 | 0.44 | 0.56 | 0.00 | 0.26 | 0.30 |
| deaths | +1 | 0.49 | 0.51 | 0.00 | 0.19 | **0.32** |
| deaths | +2 | 0.47 | 0.53 | 0.00 | 0.22 | 0.31 |
| deaths | +3 | 0.46 | 0.54 | 0.00 | 0.24 | 0.30 |
| deaths | +4 | 0.46 | 0.54 | 0.00 | 0.25 | 0.29 |

The tie to Numbers is checkable directly from the `+1` row of the Numbers CSV against the `+1` band
above. `main()` prints it:

```
COHERENCE cases  +1 continued band 404-510 against predictive median 463 (P below 0.257, P above 0.320)
COHERENCE deaths +1 continued band 198-250 against predictive median 231 (P below 0.192, P above 0.317)
```

Those tail masses are the published `peak_decline` (0.26 cases, 0.19 deaths) and `reacceleration`
(0.32 both) to two decimal places, and `1 −` their sum is the published `continued_trend`. In the
Numbers CSV the `+1` case quantiles put 404 between `lo50` (402) and `lo40` (415), and 510 between
`hi30` (502) and `hi40` (516) — so the lower boundary sits essentially on the 25th percentile and the
upper one between the 68th and 70th. The upper boundary is closer to the median (510 − 463 = 47)
than the lower one (463 − 404 = 59), which is exactly why `reacceleration` exceeds `peak_decline`.

**`reacceleration` exceeding `peak_decline` after a −9.9 % week is not a slip, and it is worth
stating plainly.** It follows mechanically from two facts that are themselves documented: the
predictive median (463) is slightly *above* the anchor week, because 44 % of the candidate weight
sits at 465–602; and the `continued_trend` band is nearly symmetric about the anchor, because
`G_NOW` is flat. Substantively it says the model thinks a rebound above 510 is a little more likely
than a fall below 404 — which is also what the published model (P(R_t>1) = 0.738), WHO
(*"transmission is not declining"*) and Nord-Kivu's own trajectory say. **Probabilities are
non-monotone across horizons** on both metrics, as the spec allows, because these are point-in-time
regime statements, not cumulative ones.

---

## 4. Deliverable 3 — Spillover

### 4.1 The neighbour set

The DRC's nine land neighbours: **Uganda, Central African Republic, South Sudan, Rwanda, Republic of
the Congo, Burundi, Tanzania, Zambia, Angola**, plus `ANY_NEIGHBOUR`. Kenya is excluded (no DRC land
border) although it has nine confirmed cases and two deaths, and Nigeria is excluded (no land border)
although it confirmed a case on 20 October. Tanzania's frontier runs across Lake Tanganyika with no
land crossing but it is a neighbour on the spec's definition and is kept.

### 4.2 The base rate, and what changed

In the whole outbreak exactly **one** of the nine has confirmed a case: Uganda, whose own outbreak
ran May–July 2026 (20 confirmed / 2 deaths; the Ministry of Health declared the end of local
transmission on [28 July](https://health.go.ug/uganda-is-officially-ebola-free) and WHO AFRO
completed the 42-day countdown on
[27 August](https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown)).
**That is twenty consecutive weeks of neighbour-zero**, through the outbreak's largest weeks.

Verified for this window by six independent sources, all published 30 October – 9 November: WHO
DON625, WHO AFRO SitRep 24, Africa CDC Brief 159 and its 5 November briefing, ECDC's 9 November
update, and the US CDC situation summary (updated 9 November). Every one lists the same four
non-DRC countries — Uganda (ended), France (ended), Kenya (active, no case since 19 October) and
Nigeria (one imported, no secondary transmission) — and **no neighbour appears in any of them**.

What changed is all on the DRC side and is set out in §1.9–§1.10: **Mutwanga tripled** (the Ugandan
border zone), **four Uganda-facing Ituri zones are on Africa CDC's resurgent list** with Mahagi
reporting after 91 days, **Nord-Ubangi is the hottest province in the country by P(R_t>1)** on its
third week of growth, **Kisangani stalled**, and the DRC-side border machinery degraded (Butuhe
closed since 26 September, Iga Barrière stopped by gunfire on 1 November, Magambe strike-halted,
Avakubi non-functional, and **the three Burundi-facing Sud-Kivu points of entry — Kavimvira, Kalundu
Port and Baraka — have no isolation facilities at all**). National PoE reporting completeness is
79.5 % (105 of 132), down to 45 % in Bas-Uélé; 255,806 travellers were recorded on 1 November and
276,403 on 6 November, 97–98 % screened.

**Two importations have now produced no community transmission anywhere, for a second week.** Kenya
has had no new case since 19 October, with the last 52 contacts' follow-up ending 11 November, and
all eight of its secondary cases were already in quarantine at onset. Nigeria's index was evacuated
to Switzerland on 26 October with 62 contacts and no secondary case. **One new exportation occurred
but not to a neighbour**: the United Kingdom reported a medically evacuated health worker on
5 November.

### 4.3 How the DRC trajectory enters each neighbour's probability

The hazards are **not** applied to a fixed national level. For neighbour *i* in week *k*,

```
h_ik = SPREAD_HAZARD[i] × (C_k / C_0) ** EXPOSURE_ELASTICITY
```

evaluated on the **same 200,000 simulated case paths** that produce Numbers and Turning points. So
the `reacceleration` paths of §3 are exactly the paths on which every neighbour's hazard is highest,
and `ANY_NEIGHBOUR` is the fraction of paths on which at least one neighbour has the event — **a
dependence assumption, not independence**: the shared driver is DRC incidence itself. That
construction automatically respects `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)`.

**`EXPOSURE_ELASTICITY = 0.70`**, lowered from 0.75. Core and periphery diverged for a third week and
more sharply than ever: the national total fell 9.9 % while the corridor's absolute count rose
(206 → 211) and its share went 41.0 % → 46.6 %, Mutwanga tripled, four Uganda-facing zones came out
of a ≥21-day silence, and Nord-Ubangi grew again. **A lower elasticity passes less of any national
decline through to the border**, which is what the geography supports. It is not lowered further
because the mechanism is real in the other direction too, and that coupling is what makes
`ANY_NEIGHBOUR` dependent.

Local transmission is modelled **conditionally on importation**: at the importation week two things
are drawn once — whether that importation ever produces a confirmed locally acquired case
(`LOCAL_GIVEN_IMPORT_i`) and how long it takes (Exponential, mean `LOCAL_LAG_WK = 2.0` weeks, still
consistent with Kenya: importation confirmed 6 October, first locally acquired case 14 October). So
`local ≤ imported` by construction and both are non-decreasing in `k`.

### 4.4 Per neighbour

| neighbour | hazard/week | change | local\|import | the decisive evidence this week |
|---|---|---|---|---|
| Uganda | **0.0545** | +10.1 % | 0.44 (held) | Mutwanga 55→95 (WHO 21-day 14→43, +207 %); Mahagi/Ariwara/Tchomia/Logo resurgent; corridor 46.6 %; model P(R_t>1) Mutwanga 0.831 |
| Central African Republic | **0.0265** | +8.2 % | 0.66 (−0.01) | Nord-Ubangi P(R_t>1) 0.914 and Wapinda 0.939 — highest province and zone of 66; 6→9 and first death; "ND" alerts, zero contacts, no ETC |
| South Sudan | **0.0192** | +3.8 % | 0.61 (−0.01) | Haut-Uélé +16.7 % on WHO's 21-day, **Wamba 26→49** among the six largest rises; Dungu still silent; Bas-Uélé's zero is weak (63.5 % staff out, no functional CTE) |
| Rwanda | **0.0103** | held | 0.38 (−0.01) | Goma still 1 case, Sud-Kivu still 3; but **none of Kayna's 141 contacts seen** on 1 Nov |
| Republic of the Congo | **0.0080** | −13 % | 0.56 (−0.01) | Kisangani stalled (+4, city zones zero but Kabondo) — last run's raise driver gone; but Tshopo +65 % on WHO's 21-day and Bafwasende blind |
| Burundi | **0.0075** | +4.2 % | 0.59 (−0.01) | **Kavimvira, Kalundu Port and Baraka have no isolation facilities**; Sud-Kivu PoE completeness 56 % |
| Tanzania | **0.0045** | held | 0.36 (−0.01) | nothing dated in the window; Travel Advisory No. 18 stands |
| Zambia | **0.0028** | held | 0.36 (−0.01) | nothing dated in the window |
| Angola | **0.0022** | held | 0.48 (−0.01) | **no Ebola item for Angola dated anywhere in 2026** |

**Uganda's level check:** 0.0545/week gives `P(import by +4) = 0.197`, and over twenty weeks of
observed zero `exp(−20 × 0.0545) = 0.336` — the observed record is comfortably consistent with this
hazard, where the ~0.08/week implied by the Lancet ensemble's 94 % over 12 weeks would give 0.20.
The strongest mitigants of any neighbour remain Uganda's: twenty weeks of zero, a closed outbreak, a
mandatory passenger locator form with *"no exemptions, including for diplomats and United Nations
personnel"*, essential travel only, a transit ban for travellers with DRC history, all 60 Ugandan
contacts of the Kenyan index cleared, a planned treatment centre at Bulongo ~45 km from the border,
and three Ugandan treatment units operating inside DRC. Against them stands Uganda's own Permanent
Secretary, Diana Atwine, on 23 October: *"security at this border is allowing people from Congo to
get into Uganda"*, about 100 arrivals a day despite the restrictions, and plans to search cargo after
reports of people concealed in it. **That is pre-window, but it is the most recent Ugandan border
statement in existence and nothing has superseded it.**

### 4.5 Local transmission given importation

The ordering is almost the **reverse** of the importation ordering, and that inversion is the
substantive point: the countries most likely to receive a case are not the ones least able to hold
it. The ranking follows Fanelli et al. (medRxiv v2, 4 September 2026) — the one quantitative
readiness assessment covering eight of the nine — which finds the readiness gaps largest in South
Sudan, Burundi and CAR and identifies Zambia and Tanzania as combining importation risk with high
healthcare capacity *and* high emergency preparedness. It excludes Uganda entirely, which is why
Uganda's value is set from Ugandan evidence instead.

**Every value except Uganda's is trimmed by a further 0.01** — half last week's 0.02, because the
information is half as new: it is the same two clusters observed for longer, not two new ones.
**Uganda is held at 0.44** rather than trimmed, because with four Uganda-facing Ituri zones resurgent
and Mutwanga tripling, a first confirmed Ugandan case is at least as likely to be found inside an
already-running chain as at a border post — i.e. local transmission would already have happened when
the importation is recorded.

One structural fact applies to all nine: **there is still no licensed Bundibugyo vaccine.** Two
things moved in the window and neither changes a number. WHO announced on 4 November that **ChAdOx1**
and **mRNA-1469** will join the TUMAINI platform ring trial, launched 23 October in Bunia with four
rings in place and 55 people vaccinated by 3 November, with results expected **early 2027**. A
medRxiv preprint of 4 November reports BDBV-reactive CD4⁺ responses of 9.8 % after single-dose
rVSV-ZEBOV and BDBV-binding antibodies after both licensed Zaire regimens, concluding only that this
*"support[s] further evaluation"* — **it contains no efficacy or effectiveness estimate.**

### 4.6 The published numbers, and the `ANY_NEIGHBOUR` bounds

Importation probabilities (cumulative, by horizon):

| neighbour | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Uganda | 0.054 | 0.105 | 0.156 | 0.202 |
| Central African Republic | 0.027 | 0.054 | 0.080 | 0.106 |
| South Sudan | 0.020 | 0.039 | 0.059 | 0.078 |
| Rwanda | 0.010 | 0.021 | 0.032 | 0.042 |
| Republic of the Congo | 0.008 | 0.016 | 0.024 | 0.033 |
| Burundi | 0.008 | 0.015 | 0.023 | 0.031 |
| Tanzania | 0.004 | 0.009 | 0.013 | 0.018 |
| Zambia | 0.003 | 0.006 | 0.009 | 0.011 |
| Angola | 0.002 | 0.005 | 0.007 | 0.009 |
| **ANY_NEIGHBOUR** | **0.129** | **0.242** | **0.343** | **0.429** |

Bound check at `+4`: `max_i p_i = 0.202 ≤ 0.429 ≤ min(1, Σ_i p_i = 0.530)`. The gap between 0.429
and 0.530 is the positive dependence induced by the shared DRC-incidence driver. Local transmission
runs 0.028 / 0.070 / 0.119 / 0.171 for `ANY_NEIGHBOUR`, bounded above by importation at every
horizon and non-decreasing, with the per-neighbour values in the CSV.

### 4.7 Drivers that could not be assessed

Stated so the absences are not read as zeros:

- **No WHO AFRO Weekly Bulletin** in the window (latest Week 41, 11 October) and **no External
  Situation Report 25**, so there is no updated neighbour-readiness table.
- **No Africa CDC Epidemic Intelligence Weekly Report** (latest 21 October) and no BVD brief
  numbered 160 or above.
- **No updated WHO Rapid Risk Assessment.** v4 of 20 August remains current.
- **IOM and UNHCR published nothing**, so there are **no point-of-entry screening volumes,
  border-alert counts or mobility-corridor findings for any neighbour**, and no Mpondwe, Bwera or
  Kasindi throughput figures of any kind — the series' usual quantitative input on cross-border
  movement, missing for a second consecutive week.
- **No OCHA, MSF or IFRC situation report** in the window, and ReliefWeb's API returned HTTP 410, so
  the access and funding narrative rests entirely on WHO SitRep 24 and Africa CDC.
- **Eight of the nine neighbours produced no national statement at all.** Only South Sudan has a
  window-dated document, and it is UNICEF's rather than the government's (3 November: a national
  simulation exercise and over 50 metric tonnes of PPE and IPC supplies delivered). Their absence of
  cases is an absence of any statement either way, not a positive denial.
- **Africa CDC assessed filovirus preparedness in 31 countries** (11 "Limited" below 50 %,
  17 "Moderate", 3 "Adequate") **but published no country-level scores**, so the one readiness
  instrument updated in the window cannot be mapped onto these nine.
- **CAR has made no statement about the Nord-Ubangi cluster**, and no document in the window assesses
  Ubangi-river cross-border risk.
- The Lancet ensemble's per-country probabilities are paywalled and were read from secondary
  reporting; Uganda's 94 % is secondary-sourced only.

---

## 5. Deliverable 4 — Underreporting (present-state nowcast)

### 5.1 Construction

**One** reporting-rate distribution per metric, given as (median, lo90, hi90) and expanded to the
19 quantiles by a **split logit-normal** — a normal on the logit scale with a different standard
deviation below and above the median:

```
mu = logit(median);  sd_lo = (mu − logit(lo90))/z95;  sd_hi = (logit(hi90) − mu)/z95
Q(q) = expit(mu + sd_lo·z_q)  for q < 0.5,   expit(mu + sd_hi·z_q)  for q ≥ 0.5
```

It honours all three inputs to machine precision, lives in (0, 1) by construction, and is monotone in
`q`. A two-parameter family cannot honour a median and both 90 % bounds at once, and the evidence
here is genuinely asymmetric (the upside is bounded by 1, the downside is not bounded away from 0).

The other two published quantities are **exact monotone decreasing transforms**, so their quantile
columns flip sides: `underreporting_rate[q] = 1 − reporting_rate[1−q]` and
`underreporting_factor[q] = 1 / reporting_rate[1−q]`. The validator re-derives both from the printed
`reporting_rate` within the double-rounding budget.

**Reports still pending are not underreporting** — they belong to §6.

| metric | median | lo90 | hi90 | change |
|---|---|---|---|---|
| cases | **0.395** | 0.245 | 0.625 | median held; both tails widened |
| deaths | **0.620** | 0.400 | 0.870 | median trimmed from 0.650 |

### 5.2 Cases: the median held for a third run, the band widened

**The hardest numbers this deliverable has ever had arrived this week.** Africa CDC's continental
press briefing of 5 November quantifies contact-listing completeness directly:

> *"DRC 2018–2020: 57 contacts listed per confirmed case … 2026 outbreak: Actual contact list: 21.4 %
> of the historical benchmark"* — 137,565 contacts actually listed against 641,940 the 2018–2020
> ratio would imply for 10,699 confirmed cases.

and its consequences, in its own words: *"> 85 % of new cases are coming from outside the contact
list"* and *"on average, 11 % of confirmed cases are linked to known, monitored contacts"*. **That is
a direct, dated, quantified statement that the transmission chain is mostly unobserved**, and it
replaces the softer CDC MMWR "10.6 contacts per case against a target of 20" this deliverable has
leaned on since August.

Also against a higher rate, all dated in the window: Bafwasende's structural zero (§1.8); only 188
health facilities functional nationally with Bas-Uélé's thirteen reference hospitals down 63.5 % of
staff; Bas-Uélé with **no functional CTE** and 51 suspects isolated in ordinary facilities; **179 of
Nord-Kivu's 541 patients (33.1 %) managed outside designated treatment centres**; of 125 facilities
IPC-assessed nationally, **six** scored above 80 %; contact follow-up at 69.8 %; and the genomic
reconstruction published 5 November putting the tMRCA at **19 February 2026** (95 % HPD 4 January –
21 March), i.e. *"the virus may have been circulating in humans for roughly two to three months
before the first laboratory confirmation"* — a demonstration that this outbreak's surveillance has
missed long chains before.

For a higher rate, and why the median is not cut: **the testing platform keeps expanding and the net
widened this week.** WHO reports **26 laboratories** reporting against two at onset, *"a combined
reported testing capacity of over 5000 samples per day"*, over US$1.5 million of WHO-procured
supplies, and the **Nord-Ubangi provincial laboratory beginning to report**. Alerts rose 13.6 % week
on week on INSP's count (+10.1 % on WHO's) at 98.7–100 % verification, samples rose 3.5 %, and
positivity fell 16.2 % → 13.7 %. The independent model's national reporting fraction is
**0.523–0.643 at 30 % CrI and 0.384–0.839 at 90 %**, its onset-curve ascertainment 0.368–0.442 (30 %)
and 0.27–0.569 (90 %), and its cumulative-infection estimate 15,508–32,571 (90 %) against 10,741
confirmed — 1.4–3.0× as many infections, a ratio of 0.33–0.70.

**So the model still carries three different ascertainment numbers, ~0.40, ~0.50 and ~0.58, depending
on which quantity is read**, and the onset-curve one comes from the fit whose own convergence
diagnostics are worst (R-hat 2.14, bulk ESS 5). The published median, 0.395, sits on the lowest of
the three; the hi90 of 0.625 covers all three.

What keeps the median far below 1, structural and unchanged: DRC counts **zero probable cases**
nationally and US CDC records its suspected cases and deaths as *"temporarily excluded from the
count"*; Africa CDC's *"30–40 % of cases are detected"* (20 August, carried forward in the US CDC CFA
assessment of 2 November); WHO's 14 July statement that the true toll is *"at least double"* (a rate
of at most 0.50); the IHR Emergency Committee's 28 August conclusion that true infections could be
three to four times reported (0.25–0.33, where the lo90 sits); and **Fujiwara & Nishiura** (New
Microbes New Infect 2026;72:101811, 7 July), who estimate R₀ at 3.26 (95 % CI 3.01–3.52) from
suspected-plus-confirmed growth against **8.90 (7.17–10.87) from confirmed-only growth**, attribute
the whole discrepancy to ascertainment, and conclude that *"the actual incidence is substantially
greater than reported count"*.

**No serosurvey, no capture-recapture and no burial-based burden estimate exists for this outbreak**;
every number above is model- or process-based. NICD records WHO as noting *"significant uncertainty
regarding the true extent of transmission"*, and **no agency published an under-ascertainment
multiplier in the window**.

### 5.3 Deaths: trimmed for a second consecutive run

Against a higher rate, all dated in the window:

- **The burial pipeline slipped where it matters.** National safe-burial completion fell from
  1,150 of 1,274 requests (90.3 %) to **1,060 of 1,216 (87.2 %)** with **63 refusals**; *"On
  1 November, however, only 117 of 203 requests (57.6%) were completed and 80 were carried
  forward"*; weekly completion lowest in **Nord-Kivu at 79.8 %** — now the larger half of the
  epidemic — and **Bas-Uélé at 2 of 5, and none at all on 1 November**.
- **The community share is stuck high.** WHO: community deaths 184 → 155, *"so that the proportion of
  deaths occurring in the community was essentially unchanged at 64.9 % (64.3 % the previous
  week)"*, and *"on 1 November alone, 20 of the 23 confirmed deaths (87.0 %) occurred in the
  community"*. DON625: 335 of 512 deaths since 21 October (65.4 %). Africa CDC, 5 November: *"on
  average 63 % of … BVD deaths still occur in the community demonstrating gaps in early detection and
  care seeking behavior"*. INSP's SE42 line list puts the community share of **occurrence-dated**
  confirmed deaths at **364 of 400 (91 %)** over 5–25 October — far above the report-date split.
- **The independent model's composed death reporting is far below 0.620.** It carries
  `death_ascertainment` at 0.874–0.914 (30 % CrI) and `death_confirmation` at 0.377–0.475; if they
  compose multiplicatively the implied share of true deaths reported as **confirmed** is
  **0.33–0.43**. The composition cannot be verified — the methods page does not state it — so this is
  the reason the median is trimmed and the lower tail widened to 0.400, not a reason to move the
  median to 0.40.

For a higher rate: safe-burial **requests** rose from 151 a day in September to 187 in October while
completion rose 85.6 % → 90.5 % over the same months — the system is finding and burying more bodies
than before — and deaths remain intrinsically more visible than infections.

### 5.4 The implied burden, and the largest disclosed tension

`main()` computes it rather than asserting it:

```
COHERENCE burden: true cases ~27646, true deaths ~8585, implied true CFR 0.311
                  (reported CFR 0.487; published model structural 0.49-0.54)
```

**The deaths/cases reporting-rate ratio is now 1.570, down from 1.646 and 1.671 — a third
consecutive narrowing, and a deliberate one.** The tension it is narrowing is this: if cases are
reported at 0.395 and deaths at 0.620, the implied *true* case-fatality ratio is 0.311, against the
published model's structural 0.49–0.54 and an observed reported CFR of 0.487. Equivalently, a
reported CFR of 0.487 sitting on top of a true CFR of ~0.52 would require deaths and cases to be
reported at *nearly the same* rate (a ratio near 0.94), not at a ratio of 1.57.

**The gap cannot be closed without abandoning either the ~0.40 case reporting rate — which four
independent sources support — or the model's structural CFR.** It is narrowed, not hidden, and it
remains the largest disclosed weakness of this deliverable. Note also that the model's own
`death_confirmation` × `death_ascertainment` (≈ 0.33–0.43) points the *other* way, i.e. toward deaths
being reported **worse** than cases; both readings are recorded and the band is widened rather than
the median moved to either.

---

## 6. Deliverable 5 — Late reporting (recent-week backfill)

### 6.1 The two-basis trap

- **Report-date basis.** Right-truncation of a completed week is ~zero: a late case enters as a *new*
  case on its entry date and never revises the week it belongs to. That is a counting convention, not
  an absence of delay.
- **Occurrence basis** (symptom onset / date of death) — what the spec asks for. **It is**
  right-truncated.

The cohort is the cases (by onset) and deaths (by date of death) in the seven days ending
**7 November** *that will eventually be reported as confirmed*. Never-reported cases are not in the
denominator, so this deliverable is **pure delay** and partitions the missing reports with §5.

### 6.2 Construction and the delay profile

Per scenario (60,000 of them) a delay distribution is drawn — a gamma body plus a heavy
"dragged backlog" tail — and the cohort's seven onset days are averaged at their midpoints:

```
F(t) = (1 − w_tail)·Gamma_CDF(t; 1/cv², mean·cv²) + w_tail·(1 − e^(−t/tail_mean))
trunc[k] = mean over onset day t ∈ {0..6} of F(t + 0.5 + 7k)
u0 = 1 − trunc[0];   late_+k = trunc[k] − trunc[k−1];   still_+k = 1 − trunc[k]
```

so `u0 = Σ_k late_k + still_4` and `still_k = u0 − Σ_{j≤k} late_j` hold **exactly on every
scenario**, and only approximately for the published medians — which is what the spec requires. At
every quantile level `still_unreported` is non-increasing in `k` and ≤ `u0`, which the validator
checks column by column.

| metric | mean | mean_log_sd | cv | tail_w | tail_mean | change |
|---|---|---|---|---|---|---|
| cases | **7.5 d** | 0.14 | 0.62 | 0.085 | 25 d | slowed from 7.4 |
| deaths | **9.9 d** | 0.15 | 0.70 | 0.125 | 30 d | slowed from 9.7 |

Resulting profiles, printed by `main()`:

```
profiles cases  F(7) 0.514 F(14) 0.866 F(21) 0.950 F(28) 0.971
profiles deaths F(7) 0.385 F(14) 0.724 F(21) 0.873 F(28) 0.931
```

**What moved the profile, in both metrics' direction of slower:**

- **The strike is a delay mechanism before it is a loss mechanism.** A facility that is not staffed
  does not stop producing cases; it produces them later. Only 188 facilities are functional
  nationally, the Kasenyi CTE does not report, five Haut-Uélé points of control do not report, and
  Bas-Uélé's PoE completeness is 45 %.
- **The front end of the cascade slowed.** WHO: of 3,378 investigated suspects in 26 October –
  1 November, *"1793 (53.1%) were isolated and transferred to a treatment centre within 24 hours,
  compared with 54.9% in the preceding week"*. INSP's own transfer ratio on 7 November was 232 of
  461 (50.3 %).
- **The burial queue is visible and measured**: 80 safe-burial requests carried forward from
  1 November out of 203, Nord-Kivu completion 79.8 %, Bas-Uélé none at all, 63 refusals in the week.
  **That is the mechanism that makes deaths slower than cases, and it is worse than last week.**
- Laboratory equipment is still degraded: one of five RadiOne machines in Isiro and two Kisangani
  modules out of service, with the Kisangani laboratory *"close to a stock-out of extraction
  buffer"*.

**The case move is deliberately smaller than last week's, because the model's cut-off has caught
up.** Last run placed F(7) below the model's 30 % band on the argument that its 25 October cut could
not see the late-October disruption; the current build is cut **4 November** and therefore sees the
first four days of the anchor week, so that argument now covers only 5–7 November — the three days on
which contact follow-up fell from 82.6 % to 69.8 %. The model's share of eventual reports arriving
within 7 days is **0.542–0.559 (30 %) and 0.516–0.585 (90 %)**, unchanged from last week.
**F(7) = 0.514 sits essentially on its 90 % lower bound** — below its central estimate but inside its
range to rounding — and one further fact supports that placement: **this quantity comes from the
model's own worst-converged fit** (DRC onsets, R-hat 2.14, bulk ESS 5), so it is treated as a band to
be touched rather than a point to be matched. `mean_log_sd` is widened 0.13 → 0.14, spanning a mean
case delay of 6.0–9.4 days at 90 %, i.e. F(7) roughly 0.42–0.62.

A second, independent check still says 7.5 days is if anything optimistic. The only line-list-grounded
delay estimate published for this outbreak is **onset-to-sample**: mean 7.4 days (95 % CrI 5.3–13.5),
median 4.8 (3.46–7.84), N = 129, a Gamma fitted with double-interval censoring and right-truncation
correction (Akilimali et al., NEJM 2026;395(6):610–612, online 24 June 2026). Onset-to-sample is a
**lower bound** on onset-to-report, and the same model puts report-to-laboratory-receipt at a further
**4.83–5.31 days** (30 % CrI). Taken literally that would put onset-to-report above 10 days and F(7)
near 0.35. It is not taken literally, because the model's fitted 7-day share is calibrated against
the published onset curve rather than against a 129-case sample from June.

### 6.3 The SE42 cross-check — and the cost of not refreshing it

No SE43 bulletin exists, so INSP's SE42 statement remains the **only** published, dated measurement
of the death backfill anywhere in this outbreak:

> *"Liste linéaire (saisie récente incomplète) — décès confirmés : 403 vs 597 (-32 %) ; décès
> communautaires : 367 vs 498 (-26 %). Sitrep (04/10-24/10 vs 13/09-03/10) : 727 vs 639 décès
> confirmés (+14 %)."*

The occurrence-dated line list for the most recent 21 days ran 32 % below the same window three weeks
earlier **while the report-date series rose 14 %**, implying a completeness ratio of
`(403/597)/1.14 = 0.592`. `main()` recomputes the same quantity from this run's profile:

```
SE42 CHECK deaths: modelled completeness recent 0.515 / older 0.938 = 0.550
                   against INSP's implied 0.592
```

**This run is now about 7 % slower than the only external measurement, against 6 % slower last
week.** The death move is held to 0.2 days precisely because that anchor has **not** been refreshed
and cannot confirm the deterioration the daily burial tables show. SE42 itself warns against
over-reading its line-list fall: *"les décès des derniers jours peuvent encore être complétés."*

### 6.4 Signals that could not be assessed

- No line list with onset dates is published, so the delay distribution is **never observed
  directly**.
- **No SE43 bulletin exists**, so the one external validation this deliverable has is sixteen days
  old.
- **No fitted death-to-report delay exists anywhere** for this outbreak, so the 2.4-day case–death
  offset and the tail weight are this run's judgment on the observed burial queue.
- **No current laboratory backlog figure exists in any source** — capacity, throughput and stock-outs
  are published, queue length is not.
- The split between **refusal** (permanent loss, §5) and **deferral** (recoverable delay, here) is
  made from the burial tables' own wording; **63 refusals against 80 deferrals** in the week is the
  closest this series has come to measuring it.

### 6.5 The published values (medians)

| metric | `unreported_this_week` | `late_+1` | `late_+2` | `late_+3` | `late_+4` | `still_+4` |
|---|---|---|---|---|---|---|
| cases | 0.789 | 0.512 | 0.190 | 0.044 | 0.013 | 0.026 |
| deaths | 0.836 | 0.407 | 0.230 | 0.096 | 0.038 | 0.058 |

Reading the case row: of the cases with onset in 1–7 November that will *ever* be confirmed, about
79 % had not been reported by 7 November; roughly half of the cohort arrives during the week ending
14 November, a fifth during the week after, and about 2.6 % only after four weeks.

---

## 7. Cross-deliverable reconciliation

### 7.1 Numbers ↔ Turning points

Both are read off the **same 200,000 paths**. The regime probabilities are produced by classifying
**each path individually** — never the median — and summing the path weights in each regime; §3.2
and §3.4 give the rule, the bands and the resulting tail masses, and `main()` prints the `+1` check
that ties the published `peak_decline` and `reacceleration` to the `+1` Numbers quantiles to two
decimal places. The one-line statement of the reconciliation: **the `+1` continued-trend band
(404–510 cases) lies between the `lo50` and `hi40` columns of the `+1` Numbers row, and the masses
outside it are the published change probabilities.**

### 7.2 Numbers ↔ Underreporting

The Numbers deliverable forecasts **reported** counts. Ascertainment enters it only through *change*
in reporting over the window — `SHADE_SURVEILLANCE = 0.985`, an explicit statement that ascertainment
is **not** stable and is 1.5 % worse in the forecast window than in the anchor week (§2.2) — and
never through the *level*, which lives in §5. The reported death-to-case relationship is kept
consistent with the different reporting of the two metrics by deriving `RATIO_0` from the observed
**reported** ratio series (ten weeks, mean 0.4945, log-sd 0.0615), not from any true CFR. §5.4 states
what that costs: the two deliverables together imply a true CFR of 0.311 against the published
model's structural 0.49–0.54, and the gap is disclosed rather than closed by fiat.

### 7.3 Late reporting ↔ Underreporting

The two **partition** the missing reports: §5 covers reports that never arrive, §6 the delay among
reports that do. The bridge is `reporting_rate × (1 − still_unreported_+k)`, the implied share of the
cohort's *true* cases reported as confirmed by `+k`, assuming the cohort's ascertainment matches the
nowcast. `main()` prints it:

```
COHERENCE cases  reporting_rate 0.395 -> true share reported by week end 0.083, +1 0.287, +2 0.362, +3 0.379, +4 0.385
COHERENCE deaths reporting_rate 0.620 -> true share reported by week end 0.102, +1 0.357, +2 0.501, +3 0.561, +4 0.584
```

**Is that plausible?** Only 8 % of the anchor week's true cases are reported as confirmed by the
week's own end, rising to 38.5 % after four weeks — against an eventual ceiling of 39.5 %, i.e.
97.5 % of all reports that will ever arrive are in by `+4`. For deaths the figures are 10 % and
58.4 % against a ceiling of 62 % (94.2 % of eventual reports in by `+4`). Both are coherent with the
profiles in §6.2 and with the direction of travel: deaths are slower but better ascertained, cases
faster but worse ascertained. The 8 % figure looks startling until one remembers it combines a
reporting rate of 0.395 with an onset-to-report F(7) of 0.514 — the product of two independently
estimated quantities, neither of which is extreme on its own.

### 7.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon intervals **are** part of the reported counts in Numbers,
and the two are kept consistent in one direction and one direction only: the Numbers forecast is of
the **report-date** series, in which a backfilled case appears as a new case on its arrival date.
The `+1` central path of 465 therefore already contains the backfill from earlier onset weeks, at
whatever rate the profile in §6.2 implies — and, critically, **the anchor week of 453 contains the
same kind of backfill from the weeks before it**, so the forecast is a like-for-like step from one
report-date week to the next and no additional backlog term is added.

**The one place this bites is the reading of the recent dip.** The anchor week's 453 is a
report-date number, so it is *not* right-truncated in the way the occurrence-dated series is. §6
says that only about half of a cohort's eventual reports arrive within seven days of onset, which
means the report-date week ending 7 November is dominated by onsets from late October and early
November, not by the last three days. **So the collapse in contact tracing on 5–7 November cannot
have caused most of the week's 9.9 % fall** — it is too late in the week to have worked through the
onset-to-report delay. That is an independent reason to read the fall as mostly real (§1.5) and it
is consistent with the shade being only −1.5 %: the strike's effect on the *reported* count mostly
lands in the **+1 and +2** weeks, not in the anchor. Conversely, if the strike settles, the backlog
it has created arrives inside the horizon and pushes the `+1`/`+2` reported counts **up** — which is
the two-sidedness §2.2 records and part of why `reacceleration` carries 0.32.

### 7.5 Spillover ↔ the rest

Same anchor, same hotspot reads, same paths. The DRC trajectory enters each neighbour's probability
through `h_ik = H_i × (C_k/C_0)^0.70` evaluated on the Numbers paths (§4.3), so a neighbour's hazard
is highest on exactly the paths §3 classifies as `reacceleration`. The hotspot reads are shared
line-for-line with §1.9–§1.10:

- **Uganda** is raised because **Mutwanga** — the health zone containing the Kasindi/Mpondwe
  crossing — tripled while the national total fell, because the corridor's share rose to 46.6 %, and
  because four Uganda-facing Ituri zones are on Africa CDC's resurgent list. The Turning-points
  reading reinforces it: Nord-Kivu's P(R_t>1) is 0.814 against Ituri's 0.436, so the half of the
  epidemic that is *not* declining is the half on the Ugandan border.
- **CAR** is raised because Nord-Ubangi, which faces it across the Ubangi, is the hottest province in
  the country by P(R_t>1) (0.914) on a third consecutive week of growth.
- **Republic of the Congo** is cut because Kisangani — its river-corridor leading indicator —
  stalled; the cut is only partial because the same Numbers evidence that makes a Kisangani zero
  suspect (49.3 % contact follow-up, a buffer stock-out, a blind Bafwasende) also makes it weak
  evidence of a real stop.
- **Burundi** is raised on a DRC-side surveillance gap rather than on incidence: three Sud-Kivu
  points of entry facing it have no isolation facilities.
- The three Priority-2 neighbours are **held**, because the national decline that would otherwise
  lower them is exactly the decline §2 declines to extrapolate, and because nothing about them was
  published at all.

---

## 8. Register: what changed, and what was scored

### 8.1 Scoring the 2026-11-03 run

That run's `+1` horizon was this run's anchor week, Sunday 1 – Saturday 7 November, and it can be
scored exactly.

| quantity | forecast (median) | 50 % band | 90 % band | **observed** | ratio |
|---|---|---|---|---|---|
| new confirmed cases, w/e 7 Nov | **496** | 431 – 571 | 351 – 697 | **453** | **0.913** |
| new confirmed deaths, w/e 7 Nov | **256** | 229 – 287 | 193 – 339 | **220** | **0.859** |
| cumulative cases @ 7 Nov | **10,963** | 10,898 – 11,038 | 10,818 – 11,164 | **10,920** | 0.996 |
| cumulative deaths @ 7 Nov | **5,359** | 5,332 – 5,390 | 5,296 – 5,442 | **5,323** | 0.993 |

**The case call falls inside its 50 % interval; the death call falls outside its 50 % interval and
inside its 70 % one** (215–305 on new deaths, 5,318–5,408 on cumulative deaths). After a run in which
all four medians landed within 1.1 %, this one is 8.7 % and 14.1 % high on the two `new` metrics —
the first miss outside the 10 % band in three runs, and it is signed the same way on both.

The series of `+1` case ratios is now fifteen long, with geometric mean **0.9835** and log-sd
**0.1973** against the model's implied 0.2039 (§2.4). **The run of over-prediction is the thing to
watch**: eleven of fifteen ratios now sit below 1.10 and the last three are 1.084, 0.998, 0.913 — a
monotone decline that, if it continues, would say the model is slow to follow a turn. That is exactly
why `G_LONG` moved from −0.008 to −0.025 this run, and it is the single most important reason to
read next week's outcome against the `+1` band rather than against the median.

The previous run's two substantive calls are scored separately:

- **`RATIO_0` 0.5127 was too high.** The realised weekly reported death/case ratio was **0.4857**, a
  5.6 % over-call and the first ratio miss in three runs. The previous run moved the parameter *up*
  from 0.478 to 0.527 and then down to 0.5127 on the Nord-Kivu mix shift; the mix shift is real and
  continued, but the ratio reverted past the four-week mean rather than to it. This run's derived
  0.5030 is a further step in the same direction.
- **The flat central path was 8.7 % too high, and the published model was far worse.** The previous
  run put the `+1` central at ×0.9912 (496 against an observed 453) when the epiforecasts build
  implied 560 for the same week. The observation is 0.44 standard deviations below this run's
  predecessor's median and 1.0 standard deviations below the model's.

**Turning points, scored — and this is the informative part.** The previous run's `+1` boundaries
were: cases, `continued_trend` for a reported week of **460–584**; deaths, **244–309**. The realised
453 cases and 220 deaths both fall **below** the lower boundary, and on both metrics the net log
change exceeds the plateau band in magnitude (`log(453/503) = −0.105`, `log(220/262) = −0.175`), so
**the realised regime was `peak_decline` on both metrics.** That run gave `peak_decline` 0.34 on
cases and 0.33 on deaths, against `continued_trend` 0.43 and 0.48. **The realised regime was
therefore the second-ranked call on both metrics, not the modal one** — a correct non-trivial
assignment of a third of the probability mass to what happened, but a miss on the mode. Two runs in a
row have now had the modal regime fail on at least one metric, which is why `TREND_BAND` is computed
from the cross-window spread rather than fixed.

**Spillover, scored.** Zero neighbour importations occurred in the week, against `ANY_NEIGHBOUR` =
0.121 at `+1`. Consistent. One non-neighbour exportation occurred (the UK medical evacuation of
5 November), which the deliverable does not cover.

**Underreporting and late reporting are not scorable at a one-week horizon** and are not claimed to
be. The external anchor for late reporting did **not** refresh this week (no SE43), so §6.3's check
is run against the same sixteen-day-old statement.

### 8.2 What changed in this run, and why

| change | from | to | driver |
|---|---|---|---|
| anchor | 31 Oct, 10,467 / 5,103 | **7 Nov, 10,920 / 5,323** | SitRep N°177; ECDC and NICD concur |
| anchor week | 503 / 262 | **453 / 220** | the week itself, −9.9 % / −16.0 % |
| missing day inside the week | none | **2 Nov (N°172 never published)** | recovered by subtraction, not imputed |
| trend-window weights | 0.08 / 0.09 / 0.17 | **0.12 / 0.12 / 0.12** | the windows' ranking by sign inverted |
| published-model weight | 0.07 | **0.05** | three weeks of over-prediction; `expected_confirmed_T` excludes the observed present |
| `+1` central cases | ×0.9912 | **×1.0257** | the blend after a −9.9 % week |
| `SHADE_SURVEILLANCE` | 0.990 | **0.985** | nurses' strike, contact tracing 84.0 → 69.8 within the week |
| `SHADE_CONTROL_MEASURES` | 1.000 | **1.000 (held)** | vaccination is compassionate Ervebo, efficacy unknown |
| `G_LONG` | −0.008 | **−0.025** | 10-week slope −0.0139; positivity 16.2 % → 13.7 % on a wider net |
| `G_NOW` cases | +0.0298 | **+0.0016** | computed; the 4-week window crossed zero |
| `G_NOW` deaths | +0.0463 | **+0.0119** | computed |
| `TREND_BAND` | 0.0468 | **0.0404** | case cross-window spread halved, death 6-week se doubled |
| `plateau` | 0.02 / 0.06 at +1 | **0.00 everywhere** | derived: `G_NOW` is now flat |
| `RATIO_0` | 0.5127 | **0.5030** | derived from the death blend; realised 0.4857 |
| `RATIO_SD` / `RATIO_WEEK_SD` | 0.060 | **0.060 (held)** | a second trim on ten observations would fit noise |
| `EXPOSURE_ELASTICITY` | 0.75 | **0.70** | corridor share 41.0 % → 46.6 % while the nation fell |
| Uganda hazard | 0.0495 | **0.0545** | Mutwanga ×3; four Uganda-facing zones resurgent |
| CAR hazard | 0.0245 | **0.0265** | Nord-Ubangi P(R_t>1) 0.914, Wapinda 0.939 |
| South Sudan hazard | 0.0185 | **0.0192** | Haut-Uélé +16.7 %, Wamba 26 → 49 |
| Rep. of Congo hazard | 0.0092 | **0.0080** | Kisangani stalled; last run's driver gone |
| Burundi hazard | 0.0072 | **0.0075** | Kavimvira / Kalundu / Baraka have no isolation facilities |
| `LOCAL_GIVEN_IMPORT` | — | **−0.01 except Uganda (held)** | two importations, still zero community spread |
| case reporting rate | 0.395 / 0.250 / 0.580 | **0.395 / 0.245 / 0.625** | contact list at 21.4 % of benchmark vs 26 labs reporting |
| death reporting rate | 0.650 / 0.430 / 0.885 | **0.620 / 0.400 / 0.870** | SDB completion 90.3 % → 87.2 %, 80 deferred in a day |
| case delay mean | 7.4 d | **7.5 d** | strike; 24 h transfer 54.9 % → 53.1 % |
| death delay mean | 9.7 d | **9.9 d** | burial queue; Nord-Kivu completion 79.8 % |

### 8.3 Known limitations of this run, stated without hedging

1. **The median path does not decline.** `G_LONG` of −0.025 moves the four-week count by about 2 %,
   so the published medians are 465, 469, 470, 469 after a week that fell 9.9 %. If the decline is
   the start of a sustained one, this run will be high at every horizon. The alternative — lowering
   `PHI` to make the median fall — was rejected because it would fit the reversion speed to its own
   output in the week the series turned.
2. **`reacceleration` exceeds `peak_decline` after a declining week.** This is derived, and §3.4
   explains it, but a reader who disagrees with the +2.6 % central path will disagree with the
   regime split too; the two are the same judgment seen twice.
3. **One day of the anchor week has no report.** The week total is exact, but the *shape* of the week
   is not: 2 November's 74 cases and 38 deaths are a two-day residual, not a published figure.
4. **No INSP weekly bulletin.** The Sunday–Saturday construction is unvalidated this week, the zone
   Rt panel is three weeks stale, and deliverable 5's only external anchor is sixteen days old.
5. **The CFR tension is unresolved** (§5.4). A true CFR of 0.311 implied by §5 against a published
   structural 0.49–0.54 is a factor-of-1.7 disagreement that this run narrows by 5 % and discloses in
   full.
6. **The published model and this run disagree on direction**, not just level: its R_T rose to 1.12
   with P(R_t>1) = 0.738 while this run cut `G_LONG`. Its weight is 0.05, so if it is right this run
   is substantially low — which is the asymmetry `reacceleration` = 0.32 is there to carry.
7. **Eight of nine neighbours produced no information at all**, and IOM/UNHCR published nothing for a
   second week, so the spillover hazards for Rwanda, Burundi, Tanzania, Zambia and Angola rest on
   pre-window material and on DRC-side geography alone.
8. **Bafwasende's exact zero is almost certainly false** and is carried in the reporting rate rather
   than corrected in the count, because the count is what the forecast is scored against.

---

## 9. Self-check

| deliverable | rows | checks |
|---|---|---|
| Numbers | **16** | 2 metrics × 2 types × 4 horizons; header exact; all values non-negative integers; intervals ascending across all 19 columns; cumulative ≥ anchor and non-decreasing across horizons at every quantile; **`+1` cumulative = anchor + `+1` new at every one of the 19 quantiles** |
| Turning points | **40** | 2 metrics × 5 events × 4 horizons; `continued_trend + any_substantial_change = 1` exactly; `any = plateau + peak_decline + reacceleration` exactly; probabilities in [0,1] to 2 dp; regimes read off new cases and new deaths; derived from the Numbers paths; non-monotone across horizons, as allowed |
| Spillover | **80** | 9 neighbours + `ANY_NEIGHBOUR`, 2 events × 4 horizons; non-decreasing in horizon; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every horizon for both events; 3 dp |
| Underreporting | **6** | 3 quantities × 2 metrics, no horizon columns; `reporting_rate ∈ (0,1]`; `underreporting_rate[q] = 1 − reporting_rate[1−q]` and `underreporting_factor[q] = 1/reporting_rate[1−q]` re-derived from the printed values within the double-rounding budget; rates 3 dp, factor 2 dp |
| Late reporting | **18** | 9 per metric; identities exact on every scenario; `still_unreported` non-increasing in `k` and ≤ `unreported_this_week` at every quantile; fractions in [0,1] to 3 dp; horizon 0 for `unreported_this_week` |

`python3 reasoning/code/validate_2026_11_10.py` → **All structural and coherence checks passed
(16 + 40 + 80 + 6 + 18 = 160 rows).** Every header matches the spec exactly, and the shared-frame
columns (`forecast_date` = 2026-11-10, `anchor_date` = 2026-11-07, `days_from_anchor`,
`horizon_date`, `country`/`source_countries` = DRC) are identical across all five files.

---

## 10. Summary

**The anchor is Saturday 7 November 2026 at 10,920 confirmed cases and 5,323 confirmed deaths, and
the anchor week — Sunday 1 to Saturday 7 November — is 453 new confirmed cases and 220 new confirmed
deaths, the lowest week since 26 September and a fall of 9.9 % and 16.0 %.** This run reads that
fall as **mostly real**: the surveillance net *widened* (alerts +13.6 %, samples +3.5 %, verification
100 %) and the yield *fell* (positivity 16.2 % → 13.7 %), which is the exact mirror image of last
week's narrower-net-higher-yield finding, and it is the first week of this series in which the
surveillance evidence points the same way as the count. **But the fall is not extrapolated**: the
`+1` central path is 465 cases and 231 deaths, slightly *above* the observed week, because a nurses'
strike ran through every day of it, Bafwasende has reported nothing since 24 October, national
contact follow-up collapsed from 84.0 % to 69.8 % within the week, and the one independent real-time
model moved the *other* way (R_T 1.12, P(R_t>1) = 0.738, a flat-to-rising ~600 cases a week). **The
geography is the week's real content**: Nord-Kivu has overtaken Ituri for the first time (218 cases
against 202), Beni held at 112 while the nation fell 10 %, **Mutwanga — the health zone containing
the Kasindi/Mpondwe crossing into Uganda — tripled to 40 cases**, four Uganda-facing Ituri zones came
off a ≥21-day silence onto Africa CDC's resurgent list, Nord-Ubangi grew for a third week on the CAR
frontier with the highest P(R_t>1) in the country, and Kisangani stalled. **The five deliverables
tell one story:** a step down to a new, lower plateau of about 465 cases a week with a −2.5 %/week
long-run tilt (Numbers); a current regime that is now *flat* rather than rising, so `plateau` is
empty by construction and the change mass splits 0.32 reacceleration against 0.26 peak_decline on
cases (Turning points); border exposure rising even as the national count falls, which raises Uganda
to 0.0545/week and `ANY_NEIGHBOUR` importation to 0.429 by `+4` (Spillover); a case reporting rate
held at 0.395 and a death rate trimmed to 0.620 on a burial pipeline that slipped and a contact list
at 21.4 % of its historical benchmark (Underreporting); and a delay profile slowed on both metrics by
the strike and the burial queue, with F(7) at 0.514 for cases and 0.385 for deaths (Late reporting).

**Confirmation of mutual coherence.** All five share one frame (`forecast_date` 2026-11-10,
`anchor_date` 2026-11-07, horizons 2026-11-14 / 11-21 / 11-28 / 12-05 at 7 / 14 / 21 / 28 days,
`DRC`). Numbers and Turning points are the *same* 200,000 paths, with the regime probabilities
obtained by classifying each path and summing weights — `main()` prints the `+1` tie-out. Spillover
runs on those same paths through an explicit exposure elasticity, so neighbour hazards peak on
exactly the paths classified `reacceleration`. Underreporting and Late reporting partition the
missing reports — never-arriving against delayed — and their bridge,
`reporting_rate × (1 − still_unreported_+k)`, is computed and printed (cases 8.3 % of the cohort's
true cases reported by the week's end rising to 38.5 % by `+4` against a 39.5 % ceiling; deaths
10.2 % rising to 58.4 % against 62.0 %). Numbers is a *reported*-count forecast and says so, with
ascertainment entering only as the −1.5 % surveillance shade; §7.4 shows why the onset-to-report
delay means the 5–7 November tracing collapse cannot have caused most of the week's fall, which is
the same argument that keeps the shade small. The one tension that is **not** resolved — an implied
true CFR of 0.311 against the published model's structural 0.49–0.54 — is quantified in §5.4 and
narrowed for a third consecutive run.

---

## 11. Source index

### Primary — DRC national (INSP, `insp.cd`)

- SitRep N°170/MVE-BDBV/31/10/2026 — reporting 31 Oct, publication 1 Nov, uploaded 2026-11-02T05:19:42 — [PDF](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf)
- SitRep N°171/MVE-BDBV/01/11/2026 — reporting 1 Nov, publication 2 Nov, uploaded 2026-11-03T09:41:23 — [PDF](https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_171_01-11-2026_1.pdf)
- **SitRep N°172 for 2 November: never published** (verified via the media and posts REST APIs and `?search=172`)
- SitRep N°173/MVE-BDBV/03/11/2026 — publication 4 Nov, uploaded 2026-11-05T07:16:32 — [PDF](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_173_03-11-2026.pdf)
- SitRep N°174/MVE-BDBV/04/11/2026 — publication 5 Nov, uploaded 2026-11-06T10:27:17 — [PDF](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_174_04-11-2026.pdf)
- SitRep N°175/MVE-BDBV/05/11/2026 — publication 6 Nov, uploaded 2026-11-07T07:24:20 — [PDF](https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_175_05-11-2026.pdf)
- SitRep N°176/MVE-BDBV/06/11/2026 — publication 7 Nov, uploaded 2026-11-08T15:49:38 — [PDF](https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N176_06-11-2026_vf.pdf)
- **SitRep N°177/MVE-BDBV/07/11/2026 — publication 8 Nov, uploaded 2026-11-09T05:17:44 — the anchor** — [PDF](https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N177_07-11-2026_final_corrige.pdf)
- SitRep N°169/MVE-BDBV/30/10/2026 (the withdrawn 5,372 death total and the Ituri harmonisation footnote) — [PDF](https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf)
- SE42 weekly bulletin, "Profil épidémiologique de la R.D.C., Réunion du 28 Octobre 2026", published 30 Oct — [PDF](https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE42_2026.pdf), [post](https://insp.cd/semaine-epidemiologique-42-reunion-du-28-octobre-2026/) — **the newest weekly bulletin; SE43 and SE44 do not exist**
- Discovery endpoints: [`/wp-json/wp/v2/media?per_page=100&orderby=date&order=desc`](https://insp.cd/wp-json/wp/v2/media?per_page=100&orderby=date&order=desc), [`/wp-json/wp/v2/posts?per_page=20&orderby=date&order=desc`](https://insp.cd/wp-json/wp/v2/posts?per_page=20&orderby=date&order=desc)

### International agencies

- **WHO Disease Outbreak News 2026-DON625**, "Ebola disease caused by Bundibugyo virus, Democratic Republic of the Congo, Kenya and Nigeria", published **6 November 2026**, cut-off 3 November — [link](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625)
- **WHO AFRO Weekly External Situation Report 24**, data as of **1 November 2026**, listed 1 November — [PDF](https://iris.who.int/bitstreams/c09f292b-cd7e-42a5-bdd4-7a031c606fc9/download), [landing page](https://www.afro.who.int/countries/nigeria/publication/bundibugyo-virus-disease-outbreak-democratic-republic-congo-kenya-nigeria-weekly-external-situation)
- WHO news, "Two new candidate vaccines to join Ebola trial as treatment research advances", **4 November 2026** — [link](https://www.who.int/news/item/04-11-2026-two-new-candidate-vaccines-to-join-ebola-trial-as-treatment-research-advances)
- **Africa CDC / WHO, "Continental Response Against the Ebola Outbreak — Press Briefing", 5 November 2026** (totals as of 3 November; the contact-list completeness figures) — [record](https://khub.africacdc.org/records/resource/continental-response-against-the-ebola-outbreak-press-briefing-nov-052026), [PDF](https://khub.africacdc.org/storage/uploads/publications/s7XtbxHGCajLXgMfSphiUpIrDznFzUIMRMc9PsZ8.pdf)
- Africa CDC Epidemic Intelligence Unit, BVD Situation Report **Issue No. 159**, reporting date 30 October 2026, published 1 November — [record](https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-november-1-2026), [PDF](https://khub.africacdc.org/storage/uploads/publications/4B8gpYORz9LmrPvdMCg7gjjw8Psd5F6GnnjlykTQ.pdf)
- **ECDC event update, 9 November 2026** (the independent confirmation of the anchor) — [link](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09); and 3 November 2026 (the Ituri +314 harmonisation note) — [link](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-03)
- **NICD (South Africa), Bundibugyo virus disease updates, updated 9 November 2026** — [link](https://www.nicd.ac.za/bundibugyo-virus-disease-updates/)
- US CDC situation summary, updated **9 November 2026**, data as of 6 November — [link](https://www.cdc.gov/ebola/situation-summary/index.html)
- US CDC Center for Forecasting and Outbreak Analytics, scenario assessment, **2 November 2026** — [link](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html)
- UN News, nurse killed in Bafwasende, 26 October 2026 — [link](https://news.un.org/en/story/2026/10/1168667)

### The published real-time model and other modelling

- **epiforecasts/BVDOutbreakSize build `results-3486`**, released **2026-11-07**, data cut **4 November 2026** — rendered at [epiforecasts.io/BVDOutbreakSize/dev/](https://epiforecasts.io/BVDOutbreakSize/dev/) (forecasts, estimates, evaluation pages); release assets at `https://github.com/epiforecasts/BVDOutbreakSize/releases/download/results-3486/forecast.csv`, `national_estimates.csv`, `zone_estimates.csv`, `province_estimates.csv`
- Previous build `results-3306`, released 2026-10-31, data cut 2026-10-25 (used for the scoring in §8.1)
- Wawina-Bokalanga et al., "Genomic characterization of the 2026 Bundibugyo virus disease outbreak in the Democratic Republic of the Congo", **virological.org, posted 5 November 2026** (report prepared 28 October) — tMRCA 19 February 2026 (95 % HPD 4 Jan – 21 Mar) — [link](https://virological.org/t/genomic-characterization-of-the-2026-bundibugyo-virus-disease-outbreak-in-the-democratic-republic-of-the-congo/1052)
- "Cross-reactive antibody and functional T-cell responses to Bundibugyo virus induced by Zaire ebolavirus vaccination and infection", **medRxiv, 4 November 2026**, DOI 10.64898/2026.11.03.26367168 — [link](https://www.medrxiv.org/content/10.64898/2026.11.03.26367168v1)
- Fujiwara & Nishiura, "R0 of Bundibugyo virus disease and the critical issue of case ascertainment in the Democratic Republic of the Congo", New Microbes New Infect 2026;72:101811, 7 July 2026 — [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13380055/)
- Akilimali et al., NEJM 2026;395(6):610–612, online 24 June 2026 — the onset-to-sample delay (mean 7.4 d, N = 129)
- Chamla et al., Lancet Infect Dis, recalibrated SEIRD ensemble, DOI 10.1016/S1473-3099(26)00320-8 — 12-week importation probabilities (read from secondary reporting)
- Fanelli et al., medRxiv v2, 4 September 2026 — continental readiness and risk quartiles

### Neighbours

- Uganda Ministry of Health, "UGANDA IS OFFICIALLY EBOLA FREE", **28 July 2026** — [link](https://health.go.ug/uganda-is-officially-ebola-free)
- WHO AFRO, "Uganda ends Ebola outbreak following completion of 42-day countdown", **27 August 2026** — [link](https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown)
- Uganda Media Centre, "Health Minister Updates Public on Progress in National Ebola Preparedness and Response Efforts", **25 October 2026** — [link](https://mediacentre.go.ug/press-room/health-minister-updates-public-on-progress-in-national-ebola-preparedness-and-response-efforts)
- Nile Post, "Atwine Warns Border Officers Over Ebola Screening Lapses at Mpondwe", **23 October 2026** — [link](https://nilepost.co.ug/health-2/380986/atwine-warns-border-officers-over-ebola-screening-lapses-at-mpondwe)
- UNICEF South Sudan, "UNICEF scales up preparedness in response to Ebola outbreaks in neighbouring countries", **3 November 2026** — [link](https://www.unicef.org/southsudan/press-releases/unicef-scales-preparedness-response-ebola-outbreaks-neighbouring-countries) — **the only window-dated document for any of the nine neighbours**
