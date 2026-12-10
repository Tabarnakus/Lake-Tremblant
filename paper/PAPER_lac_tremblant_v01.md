# Design and Modelling of a Forage-Fish Recovery for a Stocking-Dependent Lake Trout Population: Rainbow Smelt and Lake Trout in Lac Tremblant, Québec

**Richard Bélisle (Tabarnakus)**
Independent researcher, Québec, Canada

Working paper, version 0.1 · 8 December 2026 · DOI [10.5281/zenodo.25073507](https://doi.org/10.5281/zenodo.25073507)


## Abstract

Lac Tremblant (Laurentides, Québec) is a deep, cold, well-oxygenated lake whose lake trout (*Salvelinus namaycush*) population has stayed below the provincial health thresholds for more than twenty years despite stocking since 1925. Its main prey, the introduced rainbow smelt (*Osmerus mordax*), is reported by field observers to have stopped producing young in its spawning streams about ten years ago. The local data needed for a predictive population model do not exist: catches by species and year, smelt abundance, egg survival and stocked-fish survival are all unpublished or unmeasured. We therefore frame the problem as a design question with numeric pass/fail criteria and answer it with a threshold model: what must be true for lake trout to replace itself without stocking, and for smelt to replace itself at all. Using only sourced values and wide ranges for everything else (20,000 draws), we find that (i) without stocking the wild lake trout component replaces only 56–59% of its recruits per generation, which projects to about 14% (10–18%) of today's abundance after 40 years; (ii) replacement requires either a 1.74-fold increase in juvenile survival or a cut in adult annual mortality from 42% to about 37%; (iii) observed adult mortality exceeds natural mortality by an instantaneous rate of about 0.40, which release mortality alone could explain only if every fish were caught 3–4 times a year, so an unidentified adult loss dominates the problem; and (iv) smelt needs only about 0.03% egg-to-recruit survival, so its collapse implies near-total hatching failure, and incubation would multiply hatching 13- to 145-fold. Because smelt rarely live beyond 7 years, the age of smelt still found in stomachs is a low-cost test that separates residual spawning from survivors of a 2021 transfer. We propose a staged recovery design: diagnose the spawning streams, repair them, repeat the transfer from neighbouring Lac Ouimet with incubation and monitoring, and in parallel identify the cause of excess adult mortality.

## 1. Introduction

Lake trout is a slow-growing, late-maturing cold-water predator. In Lac Tremblant, females mature at about 9 years and the mean fish in the monitoring nets weighs 0.86 kg (MFFP 2021). The provincial monitoring sets two health thresholds for the lake: a biomass per unit effort (BPUE) of 5.1 kg per net, and a spawning-female biomass of 1.6 kg per net. The first has never been reached; the second has not been met since 1997 (MFFP 2021). About 41–44% of the lake trout caught in the nets are stocked fish. A full catch-and-release rule has applied since 2014, and the next inventory is planned for 2029.

The obvious diagnosis for a struggling lake trout population, a thermal and oxygen squeeze of its summer habitat, does not apply here. The lake reaches 97 m, the water column is orthograde and oxygen-rich down to 82 m, and the mean end-of-summer hypolimnetic oxygen is about 9 mg/L against an optimal threshold of 6.7 mg/L (étude intégrée 2022; MFFP 2021). The problem is in the food web and in the demography of the fish.

**The prey.** Rainbow smelt was introduced to the lake as eggs in 1953 (Blais and Legendre 1976) and has been supplemented by volunteers since, most recently by a transfer in 2021 from a stream north of Lac Ouimet to the ruisseau Noir, north-east of Lac Tremblant (étude intégrée 2022, section 4.8). It was the main fish prey of lake trout between 1993 and 2019 (MFFP 2021). Field observers who monitored the smelt spawning streams by day and night report that no spawning has been seen for about ten years, and that recent lake trout and landlocked salmon stomachs contain little smelt (unpublished field observations).

**The gap.** The data a conventional stock assessment would need do not exist publicly: catches by species and year, smelt abundance and age structure, egg and larval survival in the streams, survival of stocked lake trout, and the cause of adult mortality. A predictive model fitted to such a sparse record would produce numbers with no defensible meaning.

**Our approach.** We follow the method of our earlier design study of a self-sorting saline lake (Bélisle 2026): state a design problem with testable requirements, build a closed and reproducible model, and report pass/fail criteria. Here the model is a threshold model. It does not forecast abundance; it computes the conditions that each species must meet to replace itself, using only sourced values and wide ranges for everything else, and it ranks which unknowns matter. Every factual statement carries an evidence code (Section 2.1), because part of the evidence base is unpublished field observation.

Our contributions are:

1. **An evidence-graded synthesis** of the Lac Tremblant smelt–lake trout system, separating written sources, unpublished observations, hypotheses and model results (Section 2).
2. **A requirements-based design problem** for restoring a self-sustaining cold-water food web in an assemblage built by introductions (Section 3).
3. **A threshold model** of lake trout and smelt replacement, with two quantified management levers, a diagnosis of unexplained adult mortality and a low-cost test of smelt recruitment (Sections 4 and 5).
4. **A staged recovery design** with pass/fail criteria, administrative path and the cost items that remain to be quoted (Section 6).

Section 7 discusses limits and alternative explanations, and Section 8 concludes.

## 2. Site and Evidence Base

### 2.1 Evidence codes

| Code | Meaning |
|---|---|
| **E** | Written, public source (reference given) |
| **O** | Unpublished field observation (monitoring team, anglers or fishing guides); plausible, to be confirmed by a written report |
| **H** | Working hypothesis, with the test that would decide it |
| **M** | Result of the model in this paper |

Unpublished observations are reported without identifying the people who made them.

### 2.2 The lake

| Quantity | Value | Code |
|---|---|---|
| Area, maximum depth, volume | 9.67 km²; 97.4 m (91 m in MFFP 2021, not reconciled); 221.5 Mm³ | E (étude intégrée 2022) |
| Catchment, residence time | 232.7 km²; about 1.67 years | E |
| Outlet dam | Class D, 4.52 m, outlet to the rivière Cachée | E |
| Oxygen | Orthograde, oxygen-rich to 82 m; end-of-summer hypolimnetic mean 9 mg/L | E (étude intégrée 2022; MFFP 2021) |
| Trophic state | Oligotrophic (median total P 2.1 µg/L; median Secchi depth 6 m) | E (RSVL) |
| Tributary pressures | 41 erosion sites; 12 problem culverts; chloride 22–67 mg/L at one station | E (étude intégrée 2022) |
| Ice duration | No significant decline 1952–2017 after exclusion of seasons judged aberrant | E (étude intégrée 2022) |
| Water withdrawals from the lake | Ski area and municipal supply: 2.2–2.7 Mm³/yr (2012–2024); snowmaking draws November–January | E (MELCCFP declared volumes) |

### 2.3 Lake trout

Stocking is documented from 1925 (Blais and Legendre 1976) and totals more than 63,600 yearlings from 1942 to 2019 (MFFP 2021). Total annual mortality was estimated at 32% (2002), 46% (2009) and about 42% (2019); catch per unit effort fell sharply in 2009 and recovered afterwards with little variation (MFFP 2021) [E]. A 2008 survey of natural spawning found no spawners at the monitored site and was discontinued in 2010 [E]. Because 41–44% of fish in the nets are stocked, the remainder are wild-born: natural reproduction exists but is weak [E]. Anglers and guides report that large spawners have become rare over the last decade [O].

### 2.4 Rainbow smelt

Between 1993 and 2019, smelt made up 76% of the fish identified in lake trout stomachs, but this rests on only 46 identified fish out of 214 stomachs, 44% of which were empty (MFFP 2021) [E]. Net sets are mostly retrieved in the morning, so the share of empty stomachs depends on sampling time and is not by itself evidence of scarcity [O]. The absence of spawning in the monitored streams for about ten years, smelt-poor recent stomachs, and continued spawning in neighbouring Lac Ouimet (same catchment) are field observations [O]. Smelt declines are documented in other Québec lake trout lakes, Brompton (MFFP 2021b) and the Chaîne des lacs (ARCDL 2013), and the loss of smelt is associated with a low-density lake trout population in Lac aux Sables (Houde) [E].

### 2.5 Predators and competitors

Muskellunge (*Esox masquinongy*) was introduced in 1951 (4,000 fry; Blais and Legendre 1976) and reported established in the lake in 1974 (MRN 1974) [E]. Lacerations attributed to muskellunge were recorded on lake trout caught from 1992 to 2008, without counts (MFFP 2021) [E]. The same report describes smallmouth bass (*Micropterus dolomieu*) as invasive and a possible predator of young lake trout in the littoral zone in spring [E]. Northern pike is not reported. Guides report more muskellunge, larger muskellunge and larger bass over the last decade, and capture of spawning lake trout on muskellunge shoals [O]. Landlocked salmon, with a more flexible diet including surface insects, appears unaffected [O]. Regionally, the northward spread of bass with warming and its displacement of vulnerable species is documented in Ontario lakes (University of Toronto 2016; Van Zuiden and Sharma, York University) [E].

## 3. Design Problem and Requirements

### 3.1 Design objective

Restore a lake trout population that replaces itself without stocking, sustained by a self-replacing forage base, using the lightest interventions that work and without harming the donor population or the lake's other uses.

### 3.2 Functional requirements

| # | Requirement | Testable criterion |
|---|---|---|
| R1 | Smelt replaces itself | Population growth rate ≥ 1 over 10 years, with spawning observed and measured hatching |
| R2 | Lake trout replaces itself without stocking | Annual growth rate ≥ 1 on ≥ 80% of parameter draws |
| R3 | Lake trout health thresholds | BPUE ≥ 5.1 kg/net and spawning females ≥ 1.6 kg/net |
| R4 | Cold-water refuge maintained | Hypolimnetic oxygen ≥ 6.7 mg/L (monitor, not build) |
| R5 | Donor population unharmed | Lac Ouimet spawning not detectably reduced by collection |
| R6 | Food-web integrity | No unassessed introduction; documented health screening for any transfer |
| R7 | Water quality and drinking-water intake protected | Phosphorus, chloride and sediment loads not increased by works |
| R8 | Reversibility and verifiability | Each intervention testable on one stream; public, standard indicators |

### 3.3 Levers and constraints

The levers are stream repair (culverts, erosion, riparian strips, road salt), egg incubation, documented translocation from Lac Ouimet, fishing rules on spawning shoals, stocking policy for lake trout, smelt and muskellunge, and, as a last resort, spring water-level management at the dam. The constraints are regulatory (aquaculture zoning, capture and transfer permits, health screening, works in water), institutional (city, national park, lake association, watershed organization) and financial (Section 6.3).

## 4. Model Formulation

### 4.1 Structure and assumptions

The model has two modules, solved independently: a lake trout replacement module and a smelt replacement module. Neither needs the lake's carrying capacity or the nets' catchability, which are unknown. Structural assumptions:

- **T1** The lake trout population was roughly stable from 2009 to 2019, supported by stocking (MFFP 2021).
- **T2** The stocked share of net catches (41–44%) equals the stocked share of recruits; stocked and wild fish have the same survival and fecundity once recruited to the nets.
- **T3** The observed total mortality applies from age 4 (recruitment to the nets); everything earlier is contained in egg-to-recruit survival.
- **T4** No density compensation at low abundance. This is conservative: real declines would slow as density falls.
- **E1** Smelt recruit at age 1, have constant adult survival and a maximum age of 7 years.

### 4.2 Lake trout replacement

Length at age follows a von Bertalanffy curve fitted exactly to the three Tremblant reference points (45 cm at 5.5 years, 55 cm at 8.5 years, 65 cm at 12.5 years; MFFP 2021): $L_\infty = 90.5$ cm, $k = 0.083$ yr⁻¹, $t_0 = -2.81$ yr. Mass follows a cubic law calibrated on the Tremblant mean (44.3 cm, 0.86 kg), giving 1.78 kg at age 9. Fecundity per kilogram (1,169–1,693 eggs/kg; Caroffino and Lenart) and the sex ratio cancel in every ratio below.

Eggs per recruit at total mortality $Z$ and maturity age $a_m$ are

$$\mathrm{EPR}(Z, a_m) \propto \sum_{a = a_m}^{35} e^{-Z (a-4)}\, W(a),$$

where $W(a)$ is mass at age. Under T1 and T2, if a fraction $p$ of recruits is stocked, wild recruits are produced at a rate $1-p$ of total recruits, so the wild component replaces

$$R_0 = 1 - p$$

of itself per generation. Without stocking, the annual growth rate $\lambda$ solves the Euler–Lotka equation with age-specific contributions scaled to sum to $R_0$:

$$\sum_a \frac{R_0\, \ell_a f_a}{\sum_b \ell_b f_b}\, \lambda^{-a} = 1, \qquad \ell_a f_a = e^{-Z(a-4)}\,\mathbb{1}[a \ge a_m]\, W(a).$$

### 4.3 The two levers

Replacement ($R_0 \ge 1$) can be reached in two ways. Raising egg-to-recruit survival by a factor $k$ at unchanged adult mortality requires $k = 1/R_0$. Lowering adult mortality from $Z_0$ to $Z^*$ at unchanged juvenile survival requires

$$\mathrm{EPR}(Z^*, a_m) = \mathrm{EPR}(Z_0, a_m) / R_0 ,$$

which we solve by root finding. Combinations of the two lie on the curve $k(Z) = \mathrm{EPR}(Z_0)/[R_0\,\mathrm{EPR}(Z)]$.

To size the gap between observed and natural mortality, we compute the excess instantaneous mortality $Z_0 - M$, where $M$ is adult natural mortality (0.067–0.119 yr⁻¹; Clark et al. 2023). If release mortality (9.03% per capture; Fisheries Research 2025) explained this excess alone, each fish would have to be caught $c = (1 - e^{-(Z_0-M)})/0.0903$ times a year.

### 4.4 Smelt replacement

Lifetime eggs per age-1 recruit are

$$\mathrm{EPR}_s = \tfrac{1}{2} F \sum_{a=1}^{7} S^{a-1} m_a ,$$

with fecundity $F$, adult survival $S$ and maturity $m_a$ (none at age 1, a fraction $m_2$ at age 2, all from age 3). Replacement requires an egg-to-recruit survival of at least $1/\mathrm{EPR}_s$. Dividing by hatching success gives the larva-to-recruit survival that must follow, for natural hatching and for incubation.

### 4.5 Parameters

| Parameter | Range | Draw | Source (transferability) |
|---|---|---|---|
| Stocked share of lake trout catches $p$ | 0.41–0.44 | uniform | MFFP 2021 (Tremblant) |
| Total annual mortality, lake trout 4+ | 0.32–0.46 | uniform | MFFP 2021 (Tremblant) |
| Female maturity age $a_m$ | 8, 9, 10 yr | discrete | MFFP 2021 (Tremblant, ±1 yr) |
| Natural mortality $M$ | 0.067–0.119 yr⁻¹ | uniform | Clark et al. 2023 (Michigan, analogue) |
| Smelt fecundity $F$ | 4,323–50,418 eggs/female | log-uniform | Chase et al. 2019, Lake Superior data (analogue) |
| Smelt adult survival $S$ | 0.21–0.60 | uniform | 0.21 from 79% mortality, Jones River (Bouchard et al. 2000, analogue); upper bound unconstrained |
| Smelt fraction mature at 2 yr $m_2$ | 0–1 | uniform | Rooney and Paterson 2009 (maturity at 2–3 yr) |
| Natural hatching | 0.5–7.2% | log-uniform | Rooney and Paterson 2009; Trencia et al. 2005 (St. Lawrence estuary) |
| Incubator hatching | 66–98% | uniform | Trencia et al. 2005 (Beaumont, 1992–2003) |
| Smelt 45-day larval survival (reference only) | 21% | — | Parrish et al. 2016 (Lake Champlain) |

Only the lake trout ranges come from Tremblant. All smelt values come from other systems.

### 4.6 Uncertainty and verification

We draw 20,000 parameter sets (seed 20261203) and report the median and the 5th–95th percentiles. These bands cover parameter uncertainty only, not the structural assumptions T1–T4 and E1, which Section 7 discusses. Sensitivity is measured by Spearman rank correlation between each drawn parameter and each output. Five tests check that the growth fit reproduces the Tremblant reference points, that full replacement ($R_0=1$) gives $\lambda = 1$ exactly, that the mortality threshold restores the eggs-per-recruit balance exactly, that the smelt eggs-per-recruit sum matches a hand calculation, and that the published results are reproduced exactly (Appendix A).

## 5. Results

### 5.1 Lake trout without stocking

The wild component replaces 56–59% of its recruits per generation. The annual growth rate without stocking is 0.952 (0.945–0.958), so after stocking stops the population falls to 61% (57–65%) of today's abundance after 10 years, 29% (24–34%) after 25 years and 14% (10–18%) after 40 years (Figure 1) [M]. With stocking maintained, the population is stable by assumption T1, but below both health thresholds.

![Lake trout relative abundance after stocking stops, at current mortality (median and 5th–95th percentile band over parameter draws; structural uncertainty not included).](../modele/figures/en/fig1_touladi_sans_ensemencement.png)

### 5.2 Two equivalent levers

Replacement without stocking requires either a 1.74-fold (1.70–1.78) increase in survival from egg to age 4, or a cut in annual adult mortality [M]. In the central case (42.5% stocked, maturity at 9 years, observed mortality 42%), the mortality target is 37.2%. For observed mortalities of 32% and 46%, the targets are 27.3% and 41.3%. Whatever the starting point, about 5 percentage points of adult mortality are worth as much as a 74% gain in juvenile survival, because females spawn only from age 9 (Figure 2).

![Combinations of target adult mortality and juvenile-survival gain that give exact replacement without stocking, for the three observed mortality estimates (central case).](../modele/figures/en/fig2_compromis_mortalite_survie.png)

### 5.3 Unexplained adult mortality

Natural adult mortality of lake trout is 7–12% per year in the analogue population. At Tremblant, total mortality is 32–46%. The excess instantaneous mortality is 0.40 (0.30–0.51) across draws, and 0.45 in the central case [M]. If release mortality explained it alone, each lake trout would be caught 3.7 (2.9–4.4) times a year, or 4.0 times in the central case. This is implausible under catch-and-release on a lake trout population of this size. Three explanations remain: predation on adults (consistent with the lacerations attributed to muskellunge and with the guides' reports), unreported harvest, or a biased mortality estimate (a catch curve is sensitive to year-to-year variation in stocking). Identifying this loss is the most valuable single question in the problem, because it decides whether the adult lever is available.

### 5.4 Smelt resilience and incubation

Smelt need an egg-to-recruit survival of only 0.031% (0.007–0.155%) to replace themselves (Figure 3) [M]. With natural hatching, the larva-to-recruit survival that must follow is 1.6% (0.23–12.5%), well below the 21% larval survival measured over the first 45 days in Lake Champlain. Replacement fails in only 0.005% of draws even with the lowest natural hatching. A collapse of smelt therefore requires near-total hatching failure or very heavy larval and juvenile mortality, which is consistent with the field report of no spawning. Incubation (66–98% hatching) multiplies hatching by 42 (13–145) relative to natural hatching and lowers the required larva-to-recruit survival to 0.038% (0.008–0.19%).

![Survival required for rainbow smelt to replace itself (median and 5th–95th percentiles). Parameters from other systems, not Tremblant.](../modele/figures/en/fig3_eperlan_survies_requises.png)

### 5.5 A test of smelt recruitment from stomach contents

With a maximum age of 7 years (E1), no smelt born before a total spawning failure would remain after 7 years. Even at the highest survival drawn (0.60), only 2.8% of the adults present at the failure would remain after 7 years, and none after that. If smelt are still found in stomachs after about ten years of observed spawning failure, they come from one of three origins [M]:

1. residual spawning elsewhere, for example on lake shoals or in an unmonitored stream, which predicts **young** smelt (1–2 years);
2. survivors of the 2021 transfer, which predicts **old** smelt only (5 years and more in 2026);
3. a more recent or partial failure.

Measuring the length or otolith age of smelt in stomachs already collected by anglers decides between these cases. Lake-spawned cohorts can coexist with an empty monitored stream (O'Brien et al. 2012), so the first case is plausible.

### 5.6 Sensitivity

For the lake trout growth rate, the strongest rank correlation is with maturity age ($\rho = 0.83$), then observed mortality ($-0.44$) and stocked share ($-0.31$); natural mortality has no effect ($\rho \approx 0$) [M]. Maturity age changes the speed of the decline, not its direction: a later maturity lengthens the generation, so the same per-generation shortfall is spread over more years. The mortality target depends almost only on observed mortality ($\rho = 0.99$). For smelt, required survival depends mainly on fecundity ($-0.75$) and adult survival ($-0.59$). The data that would most change the lake trout conclusions are therefore an age-at-maturity ogive, a better mortality estimate by cause, and a measured survival of stocked fish (assumption T2).

### 5.7 Water withdrawals

Declared withdrawals from the lake by the ski area and the municipal supply (2.2–2.7 Mm³/yr) equal 22–28 cm of water over the lake area before inflows, but only about 1.6–2.1% of the estimated annual outflow (volume divided by residence time, about 133 Mm³/yr; an estimate, not a measurement) [M]. Snowmaking draws from November to January. An effect on spring stream spawning is unlikely unless the lake stays drawn down until ice-out, which the dam's hourly records from March to June would show [H].

## 6. Design Concept: A Staged Recovery

### 6.1 Stages

The design follows the principle of the Qattara study: nature does the work and the intervention gives a light, reversible assist.

1. **No-regret measures.** Repair the culverts and erosion sites already inventoried; keep catch-and-release for lake trout; adopt written rules for any stocking or transfer (species, origin, health screening, monitoring).
2. **Diagnosis at ice-out.** In two or three Tremblant streams and one control stream at Lac Ouimet: live and dead eggs, fine sediment in the gravel, interstitial oxygen, discharge, temperature and conductivity. Check lake shoals for spawning. Sample predator stomachs in spring. Age the smelt found in stomachs (Section 5.5). These measurements decide between the candidate causes of hatching failure listed in the table below.
3. **Stream repair** according to the cause found.
4. **Documented translocation.** A permitted transfer from Lac Ouimet, with collection capped at a fraction of the donor's egg production set by fisheries biologists, temporary incubation, release of larvae at the mouth of a repaired stream, and monitoring at both lakes. This is the documented version of the 2021 transfer.
5. **In parallel, the adult-mortality question.** Tagging or telemetry, systematic wound records and a harvest survey, to identify the excess loss of Section 5.3.

| Hypothesis on hatching failure | Test |
|---|---|
| H1 Gravel clogged by fine sediment (erosion, culverts) | Fines in gravel, interstitial oxygen, live and dead eggs |
| H2 Stream discharge at the wrong time (floods, low flow) | April–May discharge |
| H3 Lake level at the stream mouths | Dam records March–June, position of spawning sites |
| H4 Chemistry (road-salt chloride) | Conductivity during incubation |
| H5 Phenology mismatch (ice-out, temperature) | Ice-out dates, stream temperature |
| H6 Algal or biofilm cover of spawning gravel | Observation and sampling |
| H7 Water withdrawals (weakened, Section 5.7) | Lake levels November–December and May |
| H8 Predation at the spawning run | Predator stomachs in spring |

### 6.2 Pass/fail criteria

| # | Criterion | Value |
|---|---|---|
| P1 | Lake trout replaces itself without stocking | $\lambda \ge 1$ on ≥ 80% of draws |
| P2 | Adult mortality, if juvenile survival is unchanged | ≤ 37% per year (central case) |
| P3 | Juvenile survival, if adult mortality is unchanged | ≥ 1.74 × current |
| P4 | Smelt | Measured hatching gives a required larva-to-recruit survival no higher than the survival measured in the field |
| P5 | Donor | No detectable reduction of spawning at Lac Ouimet |
| P6 | Health thresholds | BPUE ≥ 5.1 and spawning females ≥ 1.6 kg/net; needs net catchability, not yet evaluable |

### 6.3 Administrative path, timeline and costs

Captures for management or science need a regional permit, filed at least 10 working days before the activity; any transfer of live fish or eggs needs a separate transport and stocking authorization, which may be refused on conservation grounds, and both lakes must be checked against the aquaculture zoning. Works in water may need a ministerial authorization: in 2024–2025, 966 authorizations were processed in under 75 days and 279 took longer, all activities combined (A1 compilation, L4). The main habitat programme (Amélioration de la qualité des habitats aquatiques) funds up to 75% of eligible costs over at most 36 months, with a deposit deadline of 1 December each year; monitoring alone is not eligible, and the eligibility of a transfer of an introduced species must be confirmed. The 2026 deadline has passed, so a spring 2027 diagnosis must be funded by other means and a funded project could start in 2028.

Known unit costs (2025 CAD) give orders of magnitude only: a management permit review about 382 $; a two-person field crew about 572 $ per day (labour only); a chloride analysis 44 $ per sample (a commercial rate to be validated for surface water); riparian strips 9–27 $ per metre; bank stabilization 500–1,450 $ per metre (2002 municipal estimates, indexed). The items that dominate a pilot (hydroacoustics, larval monitoring, fish health and transport, post-works monitoring) have no public reference and must be quoted. We therefore do not give a project total.

## 7. Discussion

### 7.1 Main finding

Saving the smelt is necessary but probably not sufficient. Smelt is resilient when its eggs hatch, and incubation removes the bottleneck the field observations point to. But the lake trout replacement problem has two sides, and the adult side carries an unexplained loss far larger than the release mortality of a catch-and-release fishery. A recovery that restores the forage base without identifying this loss may raise juvenile survival without reaching replacement.

### 7.2 Limits

- **Stocked-fish survival (T2).** Mark-recapture studies elsewhere warn against converting the stocked share of catches into survival of released fish (A1 literature map). If stocked fish survive less well than wild fish, the wild share of recruits is larger than assumed and the decline without stocking is slower.
- **Equilibrium (T1).** If the population was already declining in 2009–2019, the declines in Section 5.1 are underestimated.
- **Density dependence (T4).** Compensation at low density would slow the declines.
- **Smelt parameters.** All come from other systems (St. Lawrence estuary, Lake Superior, Lake Champlain, Massachusetts).
- **More smelt is not automatically better.** In Ontario lakes, smelt in the diet is associated with lower lake trout condition and smaller asymptotic length (Therrien 2026). The design should keep a scenario where more smelt does not improve lake trout.
- **No link between the two modules.** There is no local estimate of how smelt abundance changes juvenile lake trout survival. That relation is what would connect the two halves of the model.
- **Unpublished evidence.** The spawning failure, the stomach observations and the predator trends are field observations and must be confirmed by written reports before decisions.
- **Climate.** No local data link temperature to the survival of either species, and the local ice record shows no significant trend. Climate scenarios are not yet in the model.

### 7.3 What would change the conclusions

In order of value: the cause of adult mortality; an ogive of maturity by age; a measured survival of stocked lake trout; the age structure of smelt in stomachs; written records of the stream monitoring and of the 2021 transfer; catches by species and year from the provincial inventories; and hourly dam records for March–June.

## 8. Conclusion

Lac Tremblant does not lack cold, oxygenated water; it lacks a self-sustaining forage base and a lake trout population that can replace itself. A threshold model built only on sourced values shows that the wild lake trout component replaces little more than half of itself per generation, that replacement needs either a 1.74-fold gain in juvenile survival or a five-point cut in adult mortality, and that the adult mortality observed is far above what natural mortality and catch-and-release can explain. Smelt can recover quickly if its eggs hatch. The design that follows is staged and reversible: diagnose the streams, repair them, repeat the 2021 transfer properly with incubation and monitoring, and find the cause of adult mortality. The cheapest next measurement is the age of the smelt already found in stomachs.

## Appendix A — Reproducibility

The model is in `modele/a0_modele_seuils.py` (Python 3, NumPy, SciPy) and the figures in `modele/a0_figures.py` (Matplotlib; `python a0_figures.py en` writes the English figures used here). Running the model writes `a0_resultats.json` (all results, including the sensitivity correlations) and `a0_figures_data.json`. The tests in `tests/test_modele.py` (`python -m pytest -q tests`) check the growth fit, the exact replacement identity, the mortality threshold, the smelt eggs-per-recruit sum and the exact reproduction of the published results with seed 20261203.

## Code and Data Availability

Code, results, figures, the evidence-graded dossier (in French) and the literature and data compilation are available at <https://github.com/Tabarnakus/Lake-Tremblant> and archived at <https://doi.org/10.5281/zenodo.25073507>. Code is under the MIT licence; text, figures and compiled data are under CC BY 4.0. Data from public sources keep their producers' terms.

## Author Contributions and Analysis Branches

The work was run as independent computational analysis branches. Branch A1 carried out the literature and data search under written rules (no invented values, evidence levels, gaps declared). Branch A0 built and tested the model, wrote the manuscript and cross-checked a sample of A1's sources. All branches are generative AI systems, working under the direction and responsibility of the author; their identity is not reported, so the results can be judged on reproducibility alone. Author and coordination, field context and observations: Richard Bélisle (Tabarnakus).

## References

- `ARCDL2013` — Association des riverains de la Chaîne des lacs (2013). La pêche au touladi, Chaîne des lacs. <https://arcdl.org/images/pdf/ARCDL_La_peche_au_Touladi%20_2013.pdf>
- `Bouchard2000` — Bouchard et al. (eds.) (2000). Atelier sur l'éperlan arc-en-ciel: structure des reproducteurs, Jones River. Université du Québec à Trois-Rivières.
- `Houde` — Houde, L. Bilan des études et perspectives du touladi au lac aux Sables. Ministère des Forêts, de la Faune et des Parcs, Direction de la faune de la Mauricie. <https://mffp.gouv.qc.ca/documents/faune/bilan-lac-sables.pdf>
- `MFFP2021b` — Ministère des Forêts, de la Faune et des Parcs. État de situation du touladi au lac Brompton, 2010–2020. <https://mrnf.gouv.qc.ca//documents/forets/recherche/BI_Touladi_LacBrompton_2010_2020_MFFP.pdf>
- `MRN1974` — Ministère des Richesses naturelles du Québec (1974). Rapport annuel: étude sur les introductions de maskinongés (J.-P. Blais).
- `UofT2016` — University of Toronto, Faculty of Arts and Science. News release on the northward expansion of bass and loss of vulnerable species in more than 1,500 Ontario lakes. <https://www.artsci.utoronto.ca/node/2888>
- `VanZuidenSharma` — Van Zuiden, T. and Sharma, S. Smallmouth bass invasion and walleye decline in 722 Ontario lakes. York University news. <https://yfile.news.yorku.ca/?p=234762>
- `Belisle2026Qattara` — Bélisle, R. (2026). Design and modelling of self-sorting compartmentalized saline lakes in endorheic desert depressions: application to the Qattara Depression. Preprint v1.0. Zenodo. <https://doi.org/10.5281/zenodo.24639361>
- `BlaisLegendre1976` — Blais, J.-P. and Legendre, V. (1976). La ouananiche du lac Tremblant. Ministère du Tourisme, de la Chasse et de la Pêche du Québec.
- `CaroffinoLenart` — Caroffino, D. C. and Lenart, S. J. (eds.). Statistical catch-at-age models used to describe the status of lean lake trout populations. Technical Fisheries Committee, Great Lakes 2000 Consent Decree.
- `Chase2019` — Chase, B. C. et al. (2019). Fecundity and reproductive life history of anadromous rainbow smelt. Fishery Bulletin.
- `Clark2023` — Clark, R. D. et al. (2023). Estimates of adult lake trout mortality. North American Journal of Fisheries Management. <https://doi.org/10.1002/nafm.10916>
- `EtudeIntegree2022` — OBV RPNS and LACtion (2022). Étude intégrée du lac Tremblant.
- `FishRes2025` — Factors affecting short-term post-release survival probability of lake trout (2025). Fisheries Research 288.
- `MELCCFP2025` — Ministère de l'Environnement du Québec. Volumes d'eau prélevés et déclarés depuis 2012; Réseau de surveillance volontaire des lacs (RSVL), lac Tremblant.
- `MFFP2021` — Nadon, L. (2021). État de situation du touladi au lac Tremblant, bilan des inventaires de 1993 à 2019. Ministère des Forêts, de la Faune et des Parcs.
- `OBrien2012` — O'Brien, T. P., Taylor, W. W., Briggs, A. S. and Roseman, E. F. (2012). Influence of water temperature on rainbow smelt spawning and early life history dynamics in St. Martin Bay, Lake Huron. Journal of Great Lakes Research.
- `Parrish2016` — Parrish, D. L. et al. (2016). Interactions between hatch dates, growth rates, and mortality of age-0 rainbow smelt and alewife in Lake Champlain. Transactions of the American Fisheries Society. <https://doi.org/10.1080/00028487.2016.1143401>
- `RooneyPaterson2009` — Rooney, R. C. and Paterson, M. J. (2009). Ecosystem effects of rainbow smelt invasions in inland lakes: a literature review. Canadian Technical Report of Fisheries and Aquatic Sciences 2845.
- `Therrien2026` — Therrien (2026). The effect of exotic species on native species reintroductions. Thesis, University of Waterloo.
- `Trencia2005` — Trencia, G., Verreault, G., Legault, M. and Tremblay, V. (2005). L'éperlan arc-en-ciel anadrome du sud de l'estuaire du Saint-Laurent. Le Naturaliste canadien 129(1).
