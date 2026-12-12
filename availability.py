"""Dispatch vs. availability: what public ENTSO-E data add to the event analysis.

Two checks per country/region on winter days (Oct-Mar), with the events of analysis.py:
1. Utilisation of installed reservoir + pumped-storage capacity (14.1.A): daily mean and
   daily peak hour. If output stays well below capacity on event days, turbine capacity is
   not what limits hydro output; the limit is energy (water) and how operators value it.
2. Day-ahead prices (12.1.D) as the spread to Germany (removes the common fuel and CO2
   price level, e.g. the 2022 gas crisis). A higher spread at the same European residual
   load when storage is below normal means water is valued higher: hydro output is reduced
   by an economic response to hydrological scarcity, not necessarily by a physical limit.

Inputs (File Library, tab-separated; linked or copied into data/raw/):
  data/raw/InstalledGenerationCapacityAggregated/*.csv   [14.1.A]  (one file, per year)
  data/raw/EnergyPrices/*.csv                             [12.1.D]  (monthly, to Nov 2025)
"""
import pandas as pd

from analysis import (DATA, FOCUS, REGIONS, ROOT, WINTER, country_daily, daily, find_events,
                      load_hourly, load_reservoir, same_rl_difference, to_daily)

RAW = DATA / "raw"
# price zones per country; AT and DE share the DE-AT-LU zone until 30 Sep 2018
PRICE_ZONES = {"NO": ["NO1", "NO2", "NO3", "NO4", "NO5"], "SE": ["SE1", "SE2", "SE3", "SE4"],
               "FR": ["FR"], "CH": ["CH"], "AT": ["AT", "DE_AT_LU"], "IT": ["IT-NORTH"],
               "ES": ["ES"], "PT": ["PT"], "DE": ["DE_AT_LU", "DE_LU"]}
HYDRO_TYPES = ["Hydro Water Reservoir", "Hydro Pumped Storage"]


def capacity():
    """Installed reservoir + pumped-storage capacity per country and year [GW]."""
    f = next((RAW / "InstalledGenerationCapacityAggregated").glob("*.csv"))
    c = pd.read_csv(f, sep="\t", encoding="utf-8-sig")
    c = c[c.AreaTypeCode.str.contains("CTY", na=False) & c.ProductionType.isin(HYDRO_TYPES)]
    c = c.sort_values("UpdateTime(UTC)").drop_duplicates(["Year", "AreaMapCode", "ProductionType"],
                                                         keep="last")
    return c.groupby(["Year", "AreaMapCode"])["AggregatedInstalledCapacity[MW]"].sum().unstack() / 1e3


def prices():
    """Daily mean day-ahead price per country [EUR/MWh] (mean over the country's zones)."""
    zones = sorted({z for zs in PRICE_ZONES.values() for z in zs})
    frames = []
    for f in sorted((RAW / "EnergyPrices").glob("*.csv")):
        p = pd.read_csv(f, sep="\t", encoding="utf-8-sig",
                        usecols=["DateTime(UTC)", "ResolutionCode", "MapCode", "ContractType",
                                 "Sequence", "Price[Currency/MWh]", "Currency", "UpdateTime(UTC)"])
        # sequence 2 = second (early) auction where it exists; the main auction is 1 or blank
        frames.append(p[p.MapCode.isin(zones) & (p.ContractType == "Day-ahead")
                        & (p.Sequence != 2) & (p.Currency == "EUR")])
    p = pd.concat(frames, ignore_index=True)
    p = (p.sort_values("UpdateTime(UTC)")
          .drop_duplicates(["DateTime(UTC)", "MapCode", "ResolutionCode"], keep="last"))
    p["hour"] = pd.to_datetime(p["DateTime(UTC)"], utc=True).dt.floor("h")
    # hourly mean per zone; where hourly and 15-min series both exist, keep the hourly one
    h = (p.groupby(["hour", "MapCode", "ResolutionCode"])["Price[Currency/MWh]"].mean()
          .reset_index().sort_values("ResolutionCode", key=lambda s: s != "PT60M")
          .drop_duplicates(["hour", "MapCode"]).pivot(index="hour", columns="MapCode",
                                                      values="Price[Currency/MWh]"))
    out = pd.DataFrame({c: h[[z for z in zs if z in h]].mean(axis=1) for c, zs in PRICE_ZONES.items()})
    return to_daily(out.sort_index())


def main():
    eu, _, cty = load_hourly()
    d = daily(eu)
    ev, _, _ = find_events(d)
    hydro_c, _ = country_daily(cty)
    cap = capacity()
    price = prices().reindex(d.index)
    winter = d.index.month.isin(WINTER) & d.rl.notna()
    ref, evd = winter & ~d.event, d.event
    season = pd.Series(d.index.year - (d.index.month < 7), index=d.index)
    # hourly dispatchable hydro per country [GW] and its daily peak hour
    h_hour = cty["hydro_reservoir"] + cty["hydro_ps_gen"]
    peak = h_hour.tz_convert("Europe/Brussels").resample("D").max()
    peak.index = peak.index.tz_localize(None)
    peak = peak.reindex(d.index)
    cap_day = cap.reindex(d.index.year).set_axis(d.index)

    rows = []
    units = {c: ([c], [c]) for c in FOCUS} | REGIONS
    for name, (gen, stor) in units.items():
        k = cap_day.reindex(columns=gen).sum(axis=1, min_count=len(gen))
        util = hydro_c[gen].sum(axis=1, min_count=1) / k
        util_peak = peak[gen].sum(axis=1, min_count=1) / k
        _, anom, _, _ = load_reservoir(stor)
        a_day = anom.reindex(d.index, method="ffill")
        below = a_day.lt(0).where(a_day.notna())
        pr = price.reindex(columns=gen).mean(axis=1)
        spread = pr - price["DE"]
        eff = same_rl_difference(spread[winter], d.rl[winter], below[winter], season[winter])
        rows.append({
            "unit": name, "capacity_gw_2025": cap.reindex(columns=gen).loc[2025].sum(),
            "util_mean_other_oct_mar": util[ref].mean(), "util_mean_event": util[evd].mean(),
            "util_mean_event_below_normal": util[evd & (below == 1)].mean(),
            "util_mean_event_above_normal": util[evd & (below == 0)].mean(),
            "util_peak_hour_event": util_peak[evd].mean(),
            "util_peak_hour_event_p95": util_peak[evd].quantile(0.95),
            "price_other_oct_mar": pr[ref].mean(), "price_event": pr[evd].mean(),
            "spread_de_other_oct_mar": spread[ref].mean(), "spread_de_event": spread[evd].mean(),
            "spread_de_event_below_normal": spread[evd & (below == 1)].mean(),
            "spread_de_event_above_normal": spread[evd & (below == 0)].mean(),
            "spread_same_eu_rl_below_minus_above": eff[0], "spread_p05": eff[1], "spread_p95": eff[2]})
    tab = pd.DataFrame(rows)
    tab.round(3).to_csv(ROOT / "results" / "availability_check.csv", index=False)
    print(f"Price days (in the analysis period): {price.DE.notna().sum()} ({price.DE.first_valid_index():%Y-%m-%d} to "
          f"{price.DE.last_valid_index():%Y-%m-%d}); capacity years {cap.index.min()}-{cap.index.max()}")
    print("\nUtilisation of installed reservoir + pumped-storage capacity (daily mean and daily "
          "peak hour):\n" + tab.iloc[:, :8].round(2).to_string(index=False))
    print("\nDay-ahead price and spread to Germany [EUR/MWh]; spread difference at the same "
          "European RL, storage below minus above normal (90 % bootstrap over winters):\n"
          + tab[["unit"] + list(tab.columns[8:])].round(1).to_string(index=False))


if __name__ == "__main__":
    main()
