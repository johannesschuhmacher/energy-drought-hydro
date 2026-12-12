# Hydropower in European energy droughts (ENTSO-E 2015–2025)

Supporting analysis for a commentary on energy droughts and the role of hydrology
(in preparation). It asks one question:

> Does water matter for the European power system at continental scale, and in
> particular during energy droughts, i.e. periods of high residual load?

The answer is based only on public data from the
[ENTSO-E Transparency Platform](https://transparency.entsoe.eu/) for 2015–2025.

![Figure](figures/figure_hydro_energy_drought.png)

**(a)** Weekly energy stored in hydropower reservoirs in Europe varies strongly between
years. **(b)** On winter days, reservoir and pumped-storage hydropower output rises with
residual load, and is lower at the same residual load when reservoir storage is below normal.

## Main results

- **33 high-residual-load events** (392 days) were identified in 2015–2025. All of them
  start between October and March.
- On event days, residual load is on average **50 GW higher** than on other October–March
  days (316 vs. 266 GW). Reservoir and pumped-storage hydropower supply **8.1 GW more**
  (44.4 vs. 36.3 GW, +22 %), i.e. **16 %** of the additional residual load. This is about
  as much as nuclear (7.7 GW, 15 %); fossil plants supply most of the rest (29.2 GW, 58 %).
  On single event days, reservoir and pumped-storage output reaches 61 GW.
- How much hydropower contributes during an event depends on reservoir storage at the
  start of the event (Spearman ρ = 0.71 between storage anomaly and hydro share of residual
  load, n = 32; the first event, January 2015, starts before the storage series). Events
  after the driest third of storage conditions: 12.7 % of residual load covered by hydro;
  after the wettest third: 15.4 %.
- On all winter days, at the same residual load, reservoir and pumped-storage output is
  about **3–4 GW lower** when European reservoir storage is below its normal level for
  the week (panel b).
- **2022:** reservoir storage was on average **10 TWh** below the 2015–2025 mean of the
  same week (mean storage level 103 TWh). Annual reservoir and pumped-storage generation
  was 264 TWh, compared with 301 TWh on average in 2015–2021 (−37 TWh); run-of-river
  generation was 160 vs. 177 TWh (−17 TWh).

All numbers are printed by `analysis.py`; the output of the last run is in
`results/summary.txt`.

**Robustness and extensions** (details in `docs/empirie_erweiterung.md`, in German):
the hydro share of the additional residual load stays at 15–19 % and the Spearman ρ at
0.56–0.80 for smoothing windows of 1, 3 and 7 days, the 80th/90th/95th percentile and a
fixed threshold on detrended residual load (`results/robustness_events.csv`). The
same-residual-load effect holds per country and region (`results/country_hydro.csv`).
On event days, reservoir and pumped-storage output stays well below installed capacity
outside Norway, and day-ahead prices relative to Germany are higher when storage is below
normal (`availability.py`, `results/availability_check.csv`).

## Data

Three datasets from the ENTSO-E Transparency Platform, as monthly CSV files from the
platform's File Library (free registration required):

| Dataset | Transparency regulation article | Resolution | Used for |
|---|---|---|---|
| Actual Generation per Production Type (`AggregatedGenerationPerType`) | 16.1.B&C | 15–60 min | wind, solar, hydro, nuclear, fossil generation; pumped-storage consumption |
| Actual Total Load (`ActualTotalLoad`) | 6.1.A | 15–60 min | load |
| Aggregated Filling Rate of Water Reservoirs and Hydro Storage Plants (`AggregatedFillingRateOfWaterReservoirsAndHydroStoragePlants`) | 16.1.D | weekly | stored energy in reservoirs |

Only **country-level areas** are used (`AreaTypeCode` contains `CTY`), so that bidding
zones and control areas are not counted twice.

**Country panel (26 countries).** EU-27 without Cyprus and Malta (incomplete or no data)
and without Croatia (no country-level data before 2019), plus Switzerland and Norway:
AT, BE, BG, CH, CZ, DE, DK, EE, ES, FI, FR, GR, HU, IE, IT, LT, LU, LV, NL, NO, PL, PT, RO,
SE, SI, SK. Great Britain is not included because its data on the platform are incomplete
from 2021 on. All 26 countries report load and generation for 3,917 of 4,013 days
(2015–2025).

**Reservoir storage (16 countries).** The sum over all countries with a complete weekly
series in 2015–2025: AT, BG, CH, ES, FI, FR, HR, IT, LT, LV, ME, NO, PT, RO, SE, SI.
Croatia and Montenegro are included here because their storage series are complete;
some countries, for example Germany, do not report this dataset.

The files used are the File Library download of 4 June 2026 (load and generation up to
May 2026; reservoir storage up to week 15 of 2026; prices 12.1.D and installed capacity
14.1.A for `availability.py`). The raw data are not redistributed in this repository; see
the ENTSO-E Transparency Platform terms of use.

## Method

### 1. Preparing the data (`prepare_entsoe.py`)

- Reads all monthly files of the three datasets from `data/raw/<dataset>/`.
- Keeps country-level areas only and the period 1 January 2015 to 31 May 2026 (UTC). The
  main analysis uses 2015–2025; winter 2025/26 is an extension check.
- If a value was revised, keeps the latest version (`UpdateTime(UTC)`).
- Averages sub-hourly values to hourly means (MW) per country.
- Groups production types: wind onshore, wind offshore, solar, hydro water reservoir,
  hydro run-of-river and poundage, hydro pumped storage (generation and consumption
  separately), nuclear, all fossil types, and total generation.
- Writes `data/entsoe_hourly.csv.gz` (hourly, per country) and
  `data/entsoe_reservoir.csv` (weekly stored energy per country, MWh).

### 2. European daily series (`analysis.py`)

- Per country, gaps of up to 6 hours are filled by linear interpolation.
- If a country reports generation in an hour but not a particular production type, that
  type is counted as zero (it usually means the country has no such plants).
- An hour is used only if **all 26 countries** report both load and generation, so that
  the European sum is always over the same set of countries.
- Hourly values are summed over the panel and averaged to daily means (calendar days in
  Central European time, at least 20 valid hours per day). Unit: GW.
- **Residual load** = load − wind onshore − wind offshore − solar.
- **Dispatchable hydro** = reservoir hydro + pumped-storage generation (gross, without
  subtracting pumping).

### 3. Events (high residual load, run theory)

- Smooth daily residual load with a centred 7-day moving mean.
- **Threshold:** the 90th percentile of the smoothed residual load, computed separately
  for each calendar year. A fixed threshold would put almost all events in the early years,
  because the build-out of wind and solar lowers residual load over time.
- **Event:** consecutive days above the threshold. Events separated by at most 2 days are
  merged (pooling); events shorter than 3 days are discarded.
- Events are compared with the **other days of the same season** (October–March, not in an
  event), because all events occur in winter and a comparison with summer days would
  mostly show the seasonal cycle.

### 4. Reservoir storage

- Weekly stored energy is summed over the 16 countries (TWh). Isolated missing weeks are
  linearly interpolated.
- **Normal level:** the 2015–2025 mean for the same ISO week. The anomaly is the
  difference to it.
- Each event gets the anomaly of the week in which it starts. Each winter day gets the
  anomaly of the current week ("storage above / below normal" in panel b).

### 5. Figures (`figures_simple.py`)

- `figures/figure_hydro_energy_drought.*` is the main figure (above). Panel (b) shows daily
  October–March values averaged in 20 GW residual-load bins (bins with at least 15 days),
  separately for days with storage above and below normal. The shaded range in (b) starts
  at the 25th percentile of residual load on event days ("typical event days").
- Formatted to AGU/Wiley figure guidelines: 180 mm wide, vector PDF/EPS and 600 dpi PNG,
  lowercase panel labels, and dry/wet distinguished by line style and marker as well as
  colour.
- Other versions that were considered: `simple_A_supply` (who covers the additional
  residual load), `simple_B_dry_wet` (hydro share in events after dry vs. wet storage
  conditions), `simple_C_curve` (panel b alone) and `panel_b` (first version with an
  event scatter plot). `check_events.png` shows daily residual load, the yearly thresholds
  and the events, for checking.

### Results files

- `results/events.csv`: one row per event (start, end, duration, mean GW of each
  component, hydro share of residual load, reservoir storage and anomaly at the start).
- `results/europe_daily.csv`: the European daily series (GW) with an event flag.
- `results/reservoir_weekly.csv`: European reservoir storage and anomaly (TWh).
- `results/summary.txt`: printed output of `analysis.py`.
- `results/robustness_events.csv`: key numbers for each event definition (window,
  percentile, yearly or fixed detrended threshold).
- `results/country_hydro.csv`, `results/country_events.csv`: hydro output, storage anomaly
  and same-residual-load effect per country and region.
- `results/extension_2026.csv`: key numbers with winter 2025/26 added.
- `results/availability_check.csv`, `results/availability.txt`: capacity utilisation and
  price spreads (`availability.py`).
- `figures/check_robustness_country.png`: robustness and country check figure.

## Limitations

- ENTSO-E reports **actual dispatch**, not physical availability. Lower hydro output at
  low storage is consistent with hydrological constraints, but also reflects operators'
  decisions and prices. The analysis therefore shows the relevance of hydrology, not a
  full attribution.
- Imports from outside the panel (for example Great Britain) are not counted.
- Production types missing for a country-hour are counted as zero.
- Reservoir storage covers only the 16 countries that report it.
- Ireland has gaps in November 2025 and February 2026, so winter 2025/26 is incomplete
  and only used as an extension check.
- About 11 years of data and 33 events are a short record compared with the 30+ years
  common in climate and hydrological studies.

## How to run

Requires Python ≥ 3.12 and [uv](https://docs.astral.sh/uv/).

1. Download the monthly CSV files of the three datasets for 2015 to May 2026 from the
   ENTSO-E Transparency Platform File Library and place them (or a link to the folder) in
   `data/raw/AggregatedGenerationPerType/`, `data/raw/ActualTotalLoad/` and
   `data/raw/AggregatedFillingRateOfWaterReservoirsAndHydroStoragePlants/`. For
   `availability.py` also `data/raw/InstalledGenerationCapacityAggregated/` (14.1.A) and
   `data/raw/EnergyPrices/` (12.1.D).
2. Run:

```bash
uv sync
uv run python prepare_entsoe.py
uv run python analysis.py
uv run python figures_simple.py
uv run python availability.py
```

All parameters (country panel, thresholds, pooling, minimum duration, season) are
constants at the top of `analysis.py`.

## License

Code: MIT (see `LICENSE`). Data: ENTSO-E Transparency Platform, subject to its terms of use.
