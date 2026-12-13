# Manuscript outline: Hydropower as a buffer in European energy droughts

Target journal: Joule (research article; fallback Applied Energy). Section names, word limits and
the summary/highlights format still have to be checked against the current Joule author guide.

Working title: *Hydropower buffers European energy droughts, and the grid, not the water, sets the
limit*

Storyline (agreed 30.11.2026): observation → storage need (F2) → adequacy under hydrological drought
(F1) → reservoir operation (F3). Hook: assessments of long-duration storage needs exclude
hydrological droughts and consider them secondary (Kittel, Roth & Schill 2026, p. 13), and adequacy
studies assume perfect within-year reservoir allocation (ERAA 2025, Annex 2, §1.3).

Sources of all numbers: `docs/empirie_erweiterung.md`, `results/summary.txt` (observation),
`docs/f2_sequent_peak.md`, `results/f2_summary.txt` (F2), and in `open-tyndp-research`
(branch `johannes/hydro-drought-800058`) `docs/hydro_drought_vorbereitung.md` §11 (F1, F3).

## Summary (draft of the key sentence chain)

1. Observed: during 33 high-residual-load events in 26 European countries (2015–2025), reservoir
   and pumped-storage hydropower covered 16.2 % of the additional residual load (+8.1 GW), about
   as much as nuclear power.
2. The buffer shrinks when reservoirs are low (Spearman ρ = 0.71, n = 32; at equal residual load
   3–4 GW less, 90 % interval −7.2 to −1.1 GW).
3. In TYNDP 2026 systems, hydropower removes most of the seasonal storage need on a copper plate
   (38/69/152 → 5/14/51 TWh for 2030/2040/2050); with 30 % less inflow the need rises to
   6.5/18/81 TWh, still far below the 202–204 TWh of reservoirs (hydropower then removes 83/74/47 %).
4. In a dispatch model of 2040 with six historical winters, inflow deficits within the observed
   range (down to −15 %) raise energy not served by at most 10 %; without transmission limits
   there is none even at −30 %. The grid, not the water, sets the limit.
5. The risk lies in operation: myopic reservoir operation with a one-day horizon raises energy not
   served by 5–167 %; a three-day horizon removes most of it except in the long cold winter
   1962/63 (+20 %). Myopic H2 storage roughly doubles the effect.

## 1 Introduction

- Energy droughts (Dunkelflauten) and their role in storage and adequacy planning.
- Hydropower is the largest existing flexible storage in Europe (202–204 TWh reservoir and
  pumped-storage energy in TYNDP 2026), but its own drought risk is either excluded
  (Kittel, Roth & Schill 2026) or studied in models only (van der Most et al. 2024: low filling
  raises winter event risk 3.6–4.4-fold; Ek Fälth et al. 2025: lower sustained output
  November–March).
- Observed studies are annual only (Brás et al. 2023).
- Gap and contribution: first event-level observation of the hydropower buffer at European scale,
  plus model tests of the two common assumptions (drought is secondary; perfect foresight).
- Research questions F1–F3 in one sentence each.

## 2 Results

### 2.1 Observed: hydropower covers one sixth of the additional residual load

- 16.2 % share, +8.1 GW, comparable to nuclear; robust over 18 event definitions (15–19 %,
  ρ 0.56–0.80, all p ≤ 0.001).
- Country level: at equal European residual load all eight countries supply less hydropower with
  low own reservoirs; 90 % interval excludes zero in six of eight countries and all three regions
  (exceptions SE, CH). Relatively strongest in Iberia (−56 %), absolutely in the Nordics (−1.8 GW).
- Mechanism: turbine capacity is not binding outside Norway; with low reservoirs the price spread
  to Germany is higher at equal residual load → hydrology acts through the water value.
- Figure 1: `figures/figure_hydro_energy_drought.*` (to be revised for the journal).

### 2.2 F2: hydropower removes most of the seasonal storage need

- Sequent peak on detector residual load (ERA5 1945–2026), TYNDP 2026 firm fleet, copper plate:
  worst year 5/14/51 TWh with hydro vs 38/69/152 TWh without (factor 8/5/3).
- Inflow stress −10/−20/−30 %: smooth increase without threshold (2050: 51 → 81 TWh), far below
  202–204 TWh.
- Islands (no trade): 128/185/346 TWh with hydro; much of it is an import need.
- Limits: energy only, power is the tighter constraint (up to 490 GW vs about 305 GW).
- Figure 2: `figures/f2_water_contribution.*` and `figures/f2_inflow_stress.*`.
- Open: the E9 weather-year inflows (preliminary) only after decision E9-A is final.

### 2.3 F1: within the observed range the grid, not the water, limits adequacy

- Dispatch model (PyPSA, open-tyndp research fork), T10 zonal grid 2040, six winters (1958/59,
  1962/63, 1963/64, 1965/66, 1984/85, 1996/97).
- Down to −15 % inflow: energy not served rises by at most 10 %.
- Copper plate: no energy not served in any winter even at −30 %. In 83–97 % of shortage hours all
  NTC into the shortage zones are full. Without rule curves nothing changes.
- Threshold only beyond the observed range (−15 to −30 %) and only in long cold winters
  (1962/63 +65 %, 1965/66 +51 %, 1984/85 +49 %; LOLE ×2.2–4.5): Nordic reservoirs empty locally
  behind grid constraints in late winter.
- Timing and location of inflow matter more than the annual sum (1962/63: more inflow than the
  climatology, still +13 %).
- Figure 3: from `results/hydro_drought_hpc/eval/fig1_f1_inflow.png` (open-tyndp-research).

### 2.4 F3: the risk lies in reservoir operation

- One-day horizon, only hydro myopic: +5 to +167 % energy not served; mainly NO and SE.
- 72 + 72 h: ≤ 3.3 % in five of six winters; exception 1962/63 +20 %.
- Myopic H2 storage roughly doubles the effect and deepens the peak.
- Week horizon, only hydro myopic (local runs 30.11.2026): 1962/63 +36 % (about a quarter of the
  week effect with all stores myopic; the rest is H2), 1965/66 +19 % (the whole week effect).
  The effect is not monotonic in the horizon: a week can be worse than 72 + 72 h or a day.
- Not for the paper: the 1996/97 split "≈ 72 % from water values". The same test for 1962/63 fails
  (34 TWh energy not served): PF duals are zero for Norwegian reservoirs in June (spring flood), so
  a myopic operator empties Norway in June. Duals of a PF run are no water values off the PF path;
  better water values would need state-dependent water value curves. Mention as a limit.
- Details: report §12 in open-tyndp-research.
- Figure 4: from `fig2_f3_horizon.png` and `fig3_levels_1962.png`.

## 3 Discussion

- What the observation shows and does not show (dispatch, not physical availability).
- Implications for storage-need studies (hydro drought is secondary for energy, not for power or
  grid) and for adequacy assessments (perfect foresight hides an operational risk).
- Limits: one 2040 system, six winters, NTC grid, E9 inflows (Alpine drought 2022 only −10 % vs
  observed −18 %), rule curves as soft bounds, water values taken from a climatological reference
  run (not state-dependent).

## 4 Methods

- 4.1 ENTSO-E data, event definition, robustness (answer to Kittel & Schill 2024 on fixed windows
  and percentile thresholds).
- 4.2 Sequent peak with hydro and firm capacity.
- 4.3 Dispatch model, inflow scenarios, starting levels, rule curves.
- 4.4 Myopic operation: rolling horizon, water values from the reference run, isolation of hydro.

## Supplement

- Robustness table (18 definitions), country results, availability check.
- F2 islands and E9, ENTSO-E cross-check.
- F1/F3 full tables, zone results, storage paths.

## Open before the first full draft

First full draft: `manuscript/manuscript.md` (14.12.2026); its closing notes list what is still open.

- Joule format check.
- Figures in one style.
- Citations only from the original papers in Zotero (literature comparison in
  `docs/literatur_abgleich.md`); check the further related works listed there before claiming
  "first".
- Draft to Eric and Stephanie; invite Sarah Ho once her perspective is submitted.
