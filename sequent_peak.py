"""F2: storage need under joint wind, solar and water scarcity (sequent peak algorithm).

Question: how much energy storage does Europe need to bridge positive residual load once
firm capacity is exhausted, and how much does hydro inflow (normal, dry, none) change it?

Method (Kittel & Schill 2024, Environ. Res.: Energy 1, 035007, eqs. 7-8)
- Residual load RL(t) = load - wind - PV [MW], hourly, 33 countries, weather years
  1945-2026 (Dunkelflaute Detector, TYNDP 2026 NT+ systems 2030/2040/2050).
- Hydro from TYNDP 2026 inflows (MWh per day or week, electrical equivalent):
    ROR(t) = min(run-of-river + pondage inflow, turbine capacity)  used at once [MW]
    I(t)   = reservoir + open-loop pumped-storage inflow            enters storage [MW]
- Firm capacity F [MW] serves load before storage; it never charges storage.
- Per hour:
    n(t) = RL(t) - ROR(t)                     net load after run-of-river
    D(t) = max(0, n(t) - F)                   deficit that storage must serve
    C(t) = I(t) + eff_LDS * max(0, -n(t))     charging: natural inflow lossless,
                                              VRE/ROR surplus with round-trip eff (eq. 8)
    K(t) = max(0, K(t-1) + D(t) - C(t))       sequent peak series [MWh]  (eq. 7)
  Storage need = max K; event duration = time from the last K = 0 to the maximum.
  With F = 0, no hydro and eff_LDS = 1 this is exactly SPA on residual load (eq. 7);
  with eff_LDS < 1 it is SPAadj (eq. 8). Eq. 8 is printed as rl/eff, but Fig. 5 and
  footnote 11 of the paper reduce the surplus (rl * eff); we use rl * eff.
- K restarts at 0 on 1 June of every hydrological year (as the dispatch case and
  Kittel, Roth & Schill 2026, who model summer to summer). A second run carries K
  over between years (multi-year events).
- Hydro variants: none; normal = mean of the 30 TYNDP samples per day; dry = the sample
  with the lowest annual inflow of the region (for Europe and for the sum of national
  islands: the sample with the lowest European total). The same day-of-year profile is
  used in every weather year. A weather-year-consistent inflow (E9) would replace
  `expand_doy` by a date-indexed daily series; nothing else changes.
- Space: Europe as copper plate (sum over 33 countries before the SPA) and every
  country as an island without trade; the sum of the national needs is the island case.
- Firm capacity: grid for Europe; named levels for all regions:
    none     F = 0
    biomass  F = 0.8 * other RES (biomass and mixed RES)       ~ fully renewable system
    tyndp    F = 0.9 * (nuclear + fossil + other non-RES + adequacy units) + 0.8 * other RES
  Availabilities 0.9 / 0.8 as in the dispatch case. H2 turbines, batteries, closed-loop
  pumped storage and DSR are excluded: they shift or reconvert energy, they do not add it.
- Cross-check with ENTSO-E 2015-2025 (26 countries, daily means, results/europe_daily.csv).

Limits: no power limits (turbines, H2 turbines, storage charging), no grid inside a
region, no storage volume limit, perfect foresight implicit in the SPA, daily inflow
spread evenly over the hours of a day.

Inputs: Detector runs on LSDF (read only), TYNDP 2026 inflow CSVs in open-tyndp-research
(read only), results/tyndp2026_capacities.csv (from tyndp_capacities.py).
Outputs: results/f2_*.csv, results/f2_summary.txt, figures/f2_*.{png,pdf}.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
RES = ROOT / "results"
FIG = ROOT / "figures"
DETECTOR = Path(r"\\os.lsdf.kit.edu\iip-projects\energy\climateData\capacity_factors"
                r"\dunkelflaute-detector\reference\era5\1945-2026")
RUN = "era5__tyndp2026-ntplus{sy}__europe33__1945-2026__20261118"
INFLOWS = Path(r"C:\Users\js2644\Documents\open-tyndp-research\data\tyndp_2026\archive"
               r"\2026-08-21\Hydro-Inflow\Hydro Inflows")
CAPACITIES = RES / "tyndp2026_capacities.csv"

SYSTEM_YEARS = [2030, 2040, 2050]
COUNTRIES = ["AL", "AT", "BA", "BE", "BG", "CH", "CZ", "DE", "DK", "EE", "ES", "FI", "FR",
             "GB", "GR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "ME", "MK", "NL", "NO",
             "PL", "PT", "RO", "RS", "SE", "SI", "SK"]
HYDRO_YEARS = range(1945, 2026)   # hydrological year y = 1 June y .. 31 May y+1
KRS_YEARS = (1982, 2015)          # weather years of Kittel, Roth & Schill 2026 (1982-2016)
THERMAL_AVAILABILITY = 0.9        # as in the dispatch case (config.research-current.yaml)
OTHER_RES_AVAILABILITY = 0.8
EFF_LDS = [1.0, 0.4]              # 1.0 = SPA; 0.4 = SPAadj, assumed H2 round trip
FIRM_GRID_GW = np.arange(0, 601, 20)
ROR_TYPES, STORAGE_TYPES = ["HRR", "HPI"], ["HRI", "HOL"]
TURBINE_GROUP = {"HRR": "hydro_ror", "HPI": "hydro_pondage", "HRI": "hydro_reservoir",
                 "HOL": "hydro_phs_open"}
STORAGE_GROUPS = ["hydro_reservoir", "hydro_phs_open", "hydro_pondage", "hydro_phs_closed"]
HYDRO_VARIANTS = ["none", "dry", "normal"]
SHOW = ["DE", "FR", "GB", "IT", "ES", "PL", "NO", "SE"]  # countries in the report table
ENTSOE_PANEL = ["AT", "BE", "BG", "CH", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR",
                "HU", "IE", "IT", "LT", "LU", "LV", "NL", "NO", "PL", "PT", "RO", "SE",
                "SI", "SK"]
ENTSOE_FIRM_GW = np.arange(0, 401, 10)
COLORS = {"none": "#52514e", "dry": "#eb6834", "normal": "#2a78d6"}
LABELS = {"none": "ohne Wasserkraft", "dry": "trocken (trockenste Stichprobe)",
          "normal": "normal (Mittel der Stichproben)"}

plt.rcParams.update({"font.size": 8, "font.family": "sans-serif", "axes.linewidth": 0.6,
                     "svg.fonttype": "none", "axes.spines.top": False,
                     "axes.spines.right": False})


# ---------------------------------------------------------------- inputs
def load_residual_load(sy):
    """Hourly residual load [MW] per country, 1 June 1945 .. 31 May 2026."""
    base = DETECTOR / RUN.format(sy=sy) / "system_and_events" / "per_year"
    rl = pd.concat([pd.read_parquet(base / str(y) / "residual_load_by_country_mw.parquet")
                    for y in range(1945, 2027)])
    rl = rl.loc["1945-06-01":"2026-05-31 23:00", COUNTRIES]
    assert rl.notna().all().all() and rl.index.is_unique
    return rl


def load_capacities(sy):
    cap = pd.read_csv(CAPACITIES, keep_default_na=False)
    return cap[cap.planning_year == sy]


def firm_levels(cap):
    """Named firm capacity levels per country [MW]."""
    p = cap.pivot_table(index="country", columns="group", values="p_nom_mw", aggfunc="sum")
    p = p.reindex(index=COUNTRIES).fillna(0.0)
    thermal = p.reindex(columns=["nuclear", "fossil", "other_nonres", "adequacy_units"],
                        fill_value=0.0).sum(axis=1)
    biomass = OTHER_RES_AVAILABILITY * p.get("other_res", 0.0)
    return pd.DataFrame({"none": 0.0, "biomass": biomass,
                         "tyndp": THERMAL_AVAILABILITY * thermal + biomass})


def read_inflow_days(path):
    """TYNDP inflow CSV -> daily energy [MWh/day], 365 days x samples.

    DAY files hold MWh per day; WEEK files MWh per seven-day block from 1 January, week 53
    being 31 December at the same daily rate (as in the dispatch case)."""
    d = pd.read_csv(path)
    ws = d[[c for c in d.columns if c.startswith("WS")]].dropna(axis=1, how="all")
    if d.columns[0] == "DAY":
        return ws.to_numpy()[:365]
    return np.repeat(ws.to_numpy() / 7.0, 7, axis=0)[:365]


def load_inflows(sy, cap):
    """Daily hydro supply per country and sample [MW]: ROR (capped) and storage inflow.

    Returns two arrays (samples, 365 days, countries). Node/type pairs without turbine
    capacity (e.g. NON1/NOS1 open loop, SI00 reservoir) have no usable inflow."""
    turbine = cap.set_index(["node", "group"]).p_nom_mw
    ror = sto = None
    for path in sorted((INFLOWS / str(sy)).glob("*.csv")):
        node, _, _, code, _ = path.stem.split("_")
        node = "GB" + node[2:] if node.startswith("UK") else node
        country = node[:2]
        if country not in COUNTRIES or code not in TURBINE_GROUP:
            continue
        p_turb = turbine.get((node, TURBINE_GROUP[code]), 0.0)
        if p_turb <= 0:
            continue
        mw = read_inflow_days(path) / 24.0           # (365, samples) MW
        if ror is None:
            n_ws = mw.shape[1]
            ror = np.zeros((n_ws, 365, len(COUNTRIES)))
            sto = np.zeros_like(ror)
        j = COUNTRIES.index(country)
        if code in ROR_TYPES:
            ror[:, :, j] += np.minimum(mw, p_turb).T   # inflow above turbine is spilled
        else:
            sto[:, :, j] += mw.T
    return ror, sto


def expand_doy(index, daily):
    """Day-of-year profile (365, ...) -> hourly values on a real calendar; 29 Feb = 28 Feb."""
    doy = index.dayofyear.to_numpy() - 1
    leap = index.is_leap_year & (index.dayofyear >= 60)
    return daily[doy - leap.astype(int)]


def hydro_variants(ror, sto, region_cols):
    """Daily (ror, sto) [MW] per variant for one region (sum of the given country columns),
    and the index of the dry sample."""
    r, s = ror[:, :, region_cols].sum(axis=2), sto[:, :, region_cols].sum(axis=2)
    dry = int(np.argmin((r + s).sum(axis=1)))
    return {"none": (np.zeros(365), np.zeros(365)), "dry": (r[dry], s[dry]),
            "normal": (r.mean(axis=0), s.mean(axis=0))}, dry


# ---------------------------------------------------------------- sequent peak
def sequent_peak(net, inflow, col, firm, eff, year_start, carry_over=False):
    """Sequent peak per series and hydrological year (equations in the module docstring).

    net, inflow: (T, M) hourly net load n(t) and storage inflow I(t) [MW]
    col, firm, eff: (N,) column of net/inflow, firm capacity [MW], eff_LDS of each series
    year_start: hour indices where hydrological years begin (plus T at the end)
    Returns (Y, N) arrays: k_max [MWh], hour of event start and of peak, K at year end
    [MWh], peak storage discharge power D [MW]."""
    n_years, n = len(year_start) - 1, len(col)
    out = {k: np.zeros((n_years, n)) for k in ["k_max", "t_start", "t_peak", "k_end", "d_max"]}
    k = np.zeros(n)
    for y in range(n_years):
        if not carry_over:
            k[:] = 0.0
        k_max, d_max = np.zeros(n), np.zeros(n)
        t_peak = np.full(n, year_start[y])
        start = np.full(n, year_start[y])          # hour after the last K = 0
        t_start = start.copy()
        nets, infl = net[year_start[y]:year_start[y + 1]][:, col], inflow[year_start[y]:year_start[y + 1]][:, col]
        for i in range(len(nets)):
            t = year_start[y] + i
            nt = nets[i]
            d = np.maximum(nt - firm, 0.0)                     # D(t)
            c = infl[i] + eff * np.maximum(-nt, 0.0)           # C(t)
            k = np.maximum(k + d - c, 0.0)                     # K(t), eq. 7
            start = np.where(k == 0.0, t + 1, start)
            new = k > k_max
            k_max = np.where(new, k, k_max)
            t_peak = np.where(new, t, t_peak)
            t_start = np.where(new, start, t_start)
            d_max = np.maximum(d_max, d)
        out["k_max"][y], out["t_peak"][y], out["t_start"][y] = k_max, t_peak, t_start
        out["k_end"][y], out["d_max"][y] = k, d_max
    return out


def to_frame(res, series, index, years, storage_twh):
    """Long table: one row per series and hydrological year.

    k_net = max(0, K_max - existing hydro storage energy of the region): storage need
    beyond today's reservoirs and pumped storage (zero storage for the no-hydro case)."""
    rows = []
    for y, hy in enumerate(years):
        f = series.copy()
        f["hydro_year"] = hy
        f["k_max_twh"] = res["k_max"][y] / 1e6
        f["k_net_twh"] = np.maximum(f.k_max_twh - storage_twh, 0.0)
        f["k_end_twh"] = res["k_end"][y] / 1e6
        f["d_max_gw"] = res["d_max"][y] / 1e3
        has = res["k_max"][y] > 0
        f["start"] = index[res["t_start"][y].astype(int).clip(max=len(index) - 1)]
        f["peak"] = index[res["t_peak"][y].astype(int)]
        f.loc[~has, ["start", "peak"]] = pd.NaT
        f["duration_days"] = np.where(has, (res["t_peak"][y] - res["t_start"][y] + 1) / 24, 0.0)
        rows.append(f)
    return pd.concat(rows, ignore_index=True)


def summarise(yearly, keys):
    """Median and maximum over hydrological years, with the worst year and its event, and
    the same for the weather years of Kittel, Roth & Schill 2026 (1982/83-2015/16)."""
    def one(g):
        w = g.loc[g.k_max_twh.idxmax()]
        k = g[g.hydro_year.str[:4].astype(int).between(*KRS_YEARS)]
        wk = k.loc[k.k_max_twh.idxmax()]
        return pd.Series({"k_median_twh": g.k_max_twh.median(), "k_max_twh": w.k_max_twh,
                          "k_net_median_twh": g.k_net_twh.median(),
                          "k_net_max_twh": g.k_net_twh.max(),
                          "worst_year": w.hydro_year, "event_start": w.start,
                          "event_peak": w.peak, "duration_days": w.duration_days,
                          "d_max_gw": g.d_max_gw.max(),
                          "krs_k_median_twh": k.k_max_twh.median(),
                          "krs_k_max_twh": wk.k_max_twh, "krs_worst_year": wk.hydro_year})
    return yearly.groupby(keys, sort=False).apply(one, include_groups=False).reset_index()


def add_balance(table, yearly_carry, keys):
    """Flag cases whose energy balance closes: with K carried over between years the
    maximum stays (within 1 %) at the one-year value. Otherwise K grows from year to year
    and the result is an energy shortfall, not a storage need."""
    carry = yearly_carry.groupby(keys).k_max_twh.max().rename("k_max_carryover_twh")
    table = table.merge(carry.reset_index(), on=keys, how="left")
    table["balanced"] = table.k_max_carryover_twh <= 1.01 * table.k_max_twh + 0.1
    return table


# ---------------------------------------------------------------- runs
def run_system_year(sy):
    rl = load_residual_load(sy)
    idx = rl.index
    cap = load_capacities(sy)
    firm = firm_levels(cap)
    ror, sto = load_inflows(sy, cap)
    years = list(HYDRO_YEARS)
    year_start = np.r_[[idx.get_loc(pd.Timestamp(f"{y}-06-01")) for y in years], len(idx)]
    labels = [f"{y}/{(y + 1) % 100:02d}" for y in years]
    storage_twh = (cap[cap.group.isin(STORAGE_GROUPS)].groupby("country").e_nom_mwh.sum()
                   .reindex(COUNTRIES, fill_value=0.0) / 1e6)

    # Europe as copper plate: aggregate before the SPA
    eu_cols = list(range(len(COUNTRIES)))
    var, dry_eu = hydro_variants(ror, sto, eu_cols)
    net, infl = [], []
    for h in HYDRO_VARIANTS:
        r, s = var[h]
        net.append(rl.sum(axis=1).to_numpy() - expand_doy(idx, r))
        infl.append(expand_doy(idx, s))
    net, infl = np.column_stack(net), np.column_stack(infl)
    levels = {"grid": FIRM_GRID_GW * 1e3}
    levels.update({k: [firm[k].sum()] for k in ["none", "biomass", "tyndp"]})
    series = pd.DataFrame([(h, e, lv, f) for h in HYDRO_VARIANTS for e in EFF_LDS
                           for lv, fs in levels.items() for f in fs],
                          columns=["hydro", "eff_lds", "firm_level", "firm_mw"])
    series = series[~((series.firm_level == "none"))]  # identical to grid point 0
    col = series.hydro.map(HYDRO_VARIANTS.index).to_numpy()
    store = np.where(series.hydro.eq("none"), 0.0, storage_twh.sum())
    eu = []
    for carry in (False, True):
        res = sequent_peak(net, infl, col, series.firm_mw.to_numpy(), series.eff_lds.to_numpy(),
                           year_start, carry_over=carry)
        eu.append(to_frame(res, series.assign(carry_over=carry), idx, labels, store))
    eu = pd.concat(eu).assign(system_year=sy, region="EU")
    eu["firm_gw"] = eu.pop("firm_mw") / 1e3
    eu = pd.concat([eu, eu[eu.firm_level.eq("grid") & eu.firm_gw.eq(0)].assign(firm_level="none")])

    # countries as islands
    net, infl, meta = [], [], []
    for j, c in enumerate(COUNTRIES):
        own, dry_c = hydro_variants(ror, sto, [j])
        cvar = {"none": own["none"], "dry": own["dry"], "normal": own["normal"],
                "dry_eu": (ror[dry_eu, :, j], sto[dry_eu, :, j])}
        for h, (r, s) in cvar.items():
            net.append(rl[c].to_numpy() - expand_doy(idx, r))
            infl.append(expand_doy(idx, s))
            meta.append((c, h))
    net, infl = np.column_stack(net), np.column_stack(infl)
    series = pd.DataFrame([(i, c, h, e, lv, firm.at[c, lv]) for i, (c, h) in enumerate(meta)
                           for e in EFF_LDS for lv in ["none", "biomass", "tyndp"]],
                          columns=["col", "country", "hydro", "eff_lds", "firm_level", "firm_mw"])
    store = np.where(series.hydro.eq("none"), 0.0, series.country.map(storage_twh))
    co = []
    for carry in (False, True):
        res = sequent_peak(net, infl, series.col.to_numpy(), series.firm_mw.to_numpy(),
                           series.eff_lds.to_numpy(), year_start, carry_over=carry)
        co.append(to_frame(res, series.drop(columns="col").assign(carry_over=carry), idx,
                           labels, store))
    co = pd.concat(co).assign(system_year=sy)
    co["firm_gw"] = co.pop("firm_mw") / 1e3

    # islands: sum of national needs per year (dry = European driest sample for all)
    isl = co[co.hydro.isin(["none", "dry_eu", "normal"])].copy()
    isl["hydro"] = isl.hydro.replace({"dry_eu": "dry"})
    isl = (isl.groupby(["system_year", "hydro", "eff_lds", "firm_level", "carry_over",
                        "hydro_year"])
           .agg(k_max_twh=("k_max_twh", "sum"), k_net_twh=("k_net_twh", "sum"),
                k_end_twh=("k_end_twh", "sum"), d_max_gw=("d_max_gw", "sum"),
                firm_gw=("firm_gw", "sum"))
           .reset_index().assign(region="islands", start=pd.NaT, peak=pd.NaT,
                                 duration_days=np.nan))
    info = {"dry_sample_eu": dry_eu, "storage_twh": storage_twh, "firm": firm,
            "inflow_twh": {h: (var[h][0] + var[h][1]).sum() * 24 / 1e6 for h in HYDRO_VARIANTS}}
    return eu, co, isl, info


def entsoe_check():
    """Today's system (ENTSO-E 2015-2025, 26 countries, daily means [GW]).

    observed: storage hydro dispatched as observed, n = RL - ROR - reservoir - (PS gen - PS cons)
    inflow:   TYNDP 2030 normal inflow of the same countries, as in the model runs
    none:     no hydro"""
    d = pd.read_csv(RES / "europe_daily.csv", parse_dates=["date"]).set_index("date")
    d = d.asfreq("D").interpolate(limit_area="inside")  # 41 gaps of 1-11 days
    d = d.loc["2015-06-01":"2025-05-31"]
    cap = load_capacities(2030)
    ror, sto = load_inflows(2030, cap)
    cols = [COUNTRIES.index(c) for c in ENTSOE_PANEL]
    var, _ = hydro_variants(ror, sto, cols)
    doy = expand_doy(d.index, np.arange(365))
    net = {"observed": d.rl - d.hydro_ror - d.hydro_reservoir - d.hydro_ps_net,
           "inflow": d.rl - var["normal"][0][doy] / 1e3, "none": d.rl}
    infl = {"observed": 0.0 * d.rl, "inflow": pd.Series(var["normal"][1][doy] / 1e3, d.index),
            "none": 0.0 * d.rl}
    names = list(net)
    netm = np.column_stack([net[h].to_numpy() for h in names]) * 24   # GWh per day
    inflm = np.column_stack([infl[h].to_numpy() for h in names]) * 24
    years = list(range(2015, 2025))
    year_start = np.r_[[d.index.get_loc(pd.Timestamp(f"{y}-06-01")) for y in years], len(d)]
    series = pd.DataFrame([(h, e, f) for h in names for e in EFF_LDS for f in ENTSOE_FIRM_GW],
                          columns=["hydro", "eff_lds", "firm_gw"])
    res = sequent_peak(netm, inflm, series.hydro.map(names.index).to_numpy(),
                       series.firm_gw.to_numpy() * 24, series.eff_lds.to_numpy(), year_start)
    out = series.copy()
    out["k_median_twh"] = np.median(res["k_max"], axis=0) / 1e3
    out["k_max_twh"] = res["k_max"].max(axis=0) / 1e3
    observed_twh = ((d.hydro_ror + d.hydro_reservoir + d.hydro_ps_net) * 24 / 1e3).groupby(
        lambda t: t.year if t.month >= 6 else t.year - 1).sum()
    energy = {"observed_twh_per_hydro_year": observed_twh.round(1).to_dict(),
              "tyndp2030_inflow_twh": {h: round((var[h][0] + var[h][1]).sum() * 24 / 1e6, 1)
                                       for h in ["dry", "normal"]},
              "firm_observed_gw_p99": float((d.nuclear + d.fossil).quantile(0.99))}
    return out, energy


# ---------------------------------------------------------------- figures
def figure_curve(curve, marks):
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 4.6), sharex=True, sharey="row")
    for i, eff in enumerate(EFF_LDS):
        for j, sy in enumerate(SYSTEM_YEARS):
            ax = axes[i, j]
            g = curve[(curve.system_year == sy) & (curve.eff_lds == eff)]
            for h in HYDRO_VARIANTS:
                s = g[g.hydro == h].sort_values("firm_gw")
                ok = s.balanced.to_numpy()
                ax.plot(s.firm_gw, s.k_max_twh, color=COLORS[h], lw=0.8, alpha=0.3)
                ax.plot(s.firm_gw, s.k_max_twh.where(ok), color=COLORS[h], lw=1.6,
                        label=LABELS[h])
                ax.plot(s.firm_gw, s.k_median_twh.where(ok), color=COLORS[h], lw=1.0, ls="--")
            for lv, ls in (("biomass", ":"), ("tyndp", "-")):
                ax.axvline(marks[sy][lv], color="#8a8985", lw=0.7, ls=ls)
            ax.set_yscale("log")
            ax.set_ylim(1, 5000)
            ax.grid(axis="y", lw=0.3, color="#d9d8d4")
            if i == 0:
                ax.set_title(f"System {sy}")
            if i == 1:
                ax.set_xlabel("Gesicherte Leistung [GW]")
        axes[i, 0].set_ylabel(f"Speicherbedarf [TWh]\n" +
                              ("SPA, ohne Verluste" if eff == 1 else f"SPAadj, η = {eff}"))
    axes[0, 0].legend(frameon=False, fontsize=6.5, loc="lower left")
    fig.text(0.01, 0.005, "Europa als Kupferplatte, Wetterjahre 1945/46–2025/26. "
             "Durchgezogen: schlechtestes Jahr; gestrichelt: Median.\n"
             "Blass: Jahresbilanz nicht geschlossen (Energiedefizit, kein Speicherbedarf). "
             "Senkrechte Linien: nur Biomasse (gepunktet), TYNDP-Park (durchgezogen).",
             fontsize=6)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    for ext in ("png", "pdf"):
        fig.savefig(FIG / f"f2_storage_vs_firm.{ext}", dpi=200)
    plt.close(fig)


def figure_bars(table):
    """Storage need at named firm levels: Europe vs islands, by hydro variant (eff = 1)."""
    t = table[(table.eff_lds == 1.0) & table.firm_level.isin(["biomass", "tyndp"])]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), sharey=True)
    for ax, lv in zip(axes, ["biomass", "tyndp"]):
        x = 0
        ticks, names = [], []
        for sy in SYSTEM_YEARS:
            for region in ["EU", "islands"]:
                for k, h in enumerate(HYDRO_VARIANTS):
                    r = t[(t.system_year == sy) & (t.region == region) & (t.firm_level == lv)
                          & (t.hydro == h)]
                    ax.bar(x + k * 0.27, r.k_max_twh, width=0.25, color=COLORS[h],
                           alpha=1.0 if r.balanced.all() else 0.3,
                           label=LABELS[h] if (sy, region) == (2030, "EU") else None)
                    ax.plot(x + k * 0.27, r.k_median_twh, "_", color="#0b0b0b", ms=6)
                ticks.append(x + 0.27)
                names.append(f"{sy}\n{'Kupferpl.' if region == 'EU' else 'Inseln'}")
                x += 1
            x += 0.4
        ax.set_xticks(ticks, names, fontsize=6.5)
        ax.set_yscale("log")
        ax.grid(axis="y", lw=0.3, color="#d9d8d4")
        ax.set_title({"biomass": "Gesichert: nur Biomasse", "tyndp": "Gesichert: TYNDP-Park"}[lv])
    axes[0].set_ylabel("Speicherbedarf [TWh], SPA ohne Verluste")
    fig.legend(*axes[1].get_legend_handles_labels(), frameon=False, fontsize=6.5, ncol=3,
               loc="upper center")
    fig.text(0.01, 0.01, "Balken: schlechtestes Wetterjahr; Strich: Median über 81 Jahre; "
             "blass: Jahresbilanz nicht geschlossen.",
             fontsize=6)
    fig.tight_layout(rect=(0, 0.04, 1, 0.92))
    for ext in ("png", "pdf"):
        fig.savefig(FIG / f"f2_water_contribution.{ext}", dpi=200)
    plt.close(fig)


def figure_entsoe(check):
    fig, ax = plt.subplots(figsize=(3.6, 2.8))
    style = {"observed": ("#2a78d6", "beobachteter Einsatz"),
             "inflow": ("#1baf7a", "TYNDP-2030-Zufluss (normal)"),
             "none": ("#52514e", "ohne Wasserkraft")}
    g = check[check.eff_lds == 1.0]
    for h, (c, lab) in style.items():
        s = g[g.hydro == h]
        ax.plot(s.firm_gw, s.k_max_twh, color=c, lw=1.6, label=lab)
    ax.set_yscale("log")
    ax.set_ylim(0.1, 3000)
    ax.set_xlabel("Gesicherte Leistung [GW]")
    ax.set_ylabel("Speicherbedarf [TWh], SPA")
    ax.grid(axis="y", lw=0.3, color="#d9d8d4")
    ax.legend(frameon=False, fontsize=6.5)
    ax.set_title("ENTSO-E 2015/16–2024/25, 26 Länder, Tageswerte", fontsize=7)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(FIG / f"f2_entsoe_check.{ext}", dpi=200)
    plt.close(fig)


# ---------------------------------------------------------------- main
def main():
    eu_all, co_all, isl_all, infos = [], [], [], {}
    for sy in SYSTEM_YEARS:
        print(f"system year {sy} ...", flush=True)
        eu, co, isl, info = run_system_year(sy)
        eu_all.append(eu), co_all.append(co), isl_all.append(isl)
        infos[sy] = info
    eu, co, isl = pd.concat(eu_all), pd.concat(co_all), pd.concat(isl_all)

    keys = ["system_year", "region", "hydro", "eff_lds", "firm_level", "firm_gw"]
    named = pd.concat([eu[eu.firm_level.ne("grid")], isl])
    yearly = named[~named.carry_over]
    yearly[keys + ["hydro_year", "k_max_twh", "k_net_twh", "d_max_gw", "start", "peak",
                   "duration_days"]].to_csv(RES / "f2_yearly.csv", index=False,
                                            float_format="%.3f")

    grid = eu[eu.firm_level.eq("grid")]
    curve = add_balance(summarise(grid[~grid.carry_over], keys), grid[grid.carry_over], keys)
    curve.drop(columns=["region", "firm_level"]).to_csv(RES / "f2_europe_curve.csv", index=False,
                                                        float_format="%.3f")

    storage = {sy: infos[sy]["storage_twh"] for sy in SYSTEM_YEARS}
    ckeys = ["system_year", "country", "hydro", "eff_lds", "firm_level", "firm_gw"]
    ctab = add_balance(summarise(co[~co.carry_over], ckeys), co[co.carry_over], ckeys)
    ctab["hydro_storage_twh"] = [storage[r.system_year][r.country] if r.hydro != "none" else 0.0
                                 for r in ctab.itertuples()]
    ctab.to_csv(RES / "f2_countries.csv", index=False, float_format="%.3f")

    table = add_balance(summarise(yearly, keys), named[named.carry_over], keys)
    table["hydro_storage_twh"] = [storage[r.system_year].sum() if r.hydro != "none" else 0.0
                                  for r in table.itertuples()]
    # countries whose own balance does not close (islands use the European dry sample)
    unbal = (ctab[~ctab.balanced & ctab.hydro.ne("dry")]
             .assign(hydro=lambda t: t.hydro.replace({"dry_eu": "dry"}))
             .groupby(["system_year", "hydro", "eff_lds", "firm_level"]).country
             .agg(lambda c: " ".join(sorted(set(c)))))
    table["unbalanced_countries"] = [
        unbal.get((r.system_year, r.hydro, r.eff_lds, r.firm_level), "")
        if r.region == "islands" else "" for r in table.itertuples()]
    table.to_csv(RES / "f2_europe_islands.csv", index=False, float_format="%.3f")

    check, energy = entsoe_check()
    check.to_csv(RES / "f2_entsoe_check.csv", index=False, float_format="%.3f")

    marks = {sy: {lv: infos[sy]["firm"][lv].sum() / 1e3 for lv in ["biomass", "tyndp"]}
             for sy in SYSTEM_YEARS}
    figure_curve(curve, marks)
    figure_bars(table)
    figure_entsoe(check)

    lines = ["F2 sequent peak: storage need [TWh] (written by sequent_peak.py)", ""]
    for sy in SYSTEM_YEARS:
        i = infos[sy]
        lines.append(f"System {sy}: firm none/biomass/tyndp = "
                     + " / ".join(f"{i['firm'][lv].sum() / 1e3:.0f}" for lv in ["none", "biomass", "tyndp"])
                     + " GW; hydro storage " f"{i['storage_twh'].sum():.0f} TWh; inflow normal "
                     f"{i['inflow_twh']['normal']:.0f}, dry {i['inflow_twh']['dry']:.0f} TWh/a "
                     f"(dry sample index {i['dry_sample_eu']})")
    cols = ["system_year", "region", "hydro", "eff_lds", "firm_level", "firm_gw", "k_median_twh",
            "k_max_twh", "k_net_max_twh", "worst_year", "duration_days", "krs_k_median_twh",
            "krs_k_max_twh", "krs_worst_year", "d_max_gw", "balanced"]
    show = ctab[ctab.country.isin(SHOW) & ctab.eff_lds.eq(1.0) & ctab.firm_level.eq("tyndp")
                & ctab.hydro.isin(HYDRO_VARIANTS)]
    lines += ["", table[cols].round(1).to_string(index=False), "",
              "ENTSO-E check (energy):", str(energy), "",
              show[["system_year", "country", "hydro", "firm_gw", "k_median_twh", "k_max_twh",
                    "k_net_max_twh", "hydro_storage_twh", "worst_year", "balanced"]]
              .round(1).to_string(index=False)]
    (RES / "f2_summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines[:8]))


if __name__ == "__main__":
    main()
