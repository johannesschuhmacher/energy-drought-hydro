"""Build the analysis inputs from ENTSO-E Transparency Platform File Library CSV files.

Expected layout (monthly files as downloaded from the File Library, tab-separated):
  data/raw/AggregatedGenerationPerType/*.csv                                 [16.1.B&C]
  data/raw/ActualTotalLoad/*.csv                                             [6.1.A]
  data/raw/AggregatedFillingRateOfWaterReservoirsAndHydroStoragePlants/*.csv [16.1.D]

Outputs
  data/entsoe_hourly.csv.gz  hourly means [MW] per country, 2015-2025
  data/entsoe_reservoir.csv  weekly stored energy in hydro reservoirs [MWh] per area

Only country-level areas are used (AreaTypeCode contains "CTY"), so bidding zones and
control areas are not double counted. Sub-hourly values are averaged to hourly means.
"""
from pathlib import Path

import pandas as pd

RAW = Path(__file__).parent / "data" / "raw"
OUT = Path(__file__).parent / "data"
START, END = pd.Timestamp("2015-01-01", tz="UTC"), pd.Timestamp("2026-01-01", tz="UTC")

GEN_TYPES = {  # output column -> ENTSO-E ProductionType
    "wind_onshore": ["Wind Onshore"],
    "wind_offshore": ["Wind Offshore"],
    "solar": ["Solar"],
    "hydro_reservoir": ["Hydro Water Reservoir"],
    "hydro_ror": ["Hydro Run-of-river and poundage", "Hydro Run-of-river and pondage"],
    "hydro_ps_gen": ["Hydro Pumped Storage"],
    "nuclear": ["Nuclear"],
}


def read_monthly(product, cols):
    """Read all monthly files of one product, country level only, latest revision per key."""
    frames = []
    for f in sorted((RAW / product).glob("*.csv")):
        df = pd.read_csv(f, sep="\t", usecols=cols + ["AreaTypeCode", "UpdateTime(UTC)"],
                         encoding="utf-8-sig")
        frames.append(df[df.AreaTypeCode.str.contains("CTY", na=False)])
    if not frames:
        raise FileNotFoundError(f"no CSV files in {RAW / product}")
    return pd.concat(frames, ignore_index=True).drop(columns="AreaTypeCode")


def hourly_generation():
    df = read_monthly("AggregatedGenerationPerType",
                      ["DateTime(UTC)", "AreaMapCode", "ProductionType",
                       "ActualGenerationOutput[MW]", "ActualConsumption[MW]"])
    df["time"] = pd.to_datetime(df["DateTime(UTC)"], utc=True)
    df = df[(df.time >= START) & (df.time < END)]
    df = (df.sort_values("UpdateTime(UTC)")
            .drop_duplicates(["time", "AreaMapCode", "ProductionType"], keep="last"))
    df["hour"] = df.time.dt.floor("h")
    g = (df.groupby(["hour", "AreaMapCode", "ProductionType"])
           [["ActualGenerationOutput[MW]", "ActualConsumption[MW]"]].mean())
    gen = g["ActualGenerationOutput[MW]"].unstack("ProductionType")
    cons = g["ActualConsumption[MW]"].unstack("ProductionType")

    out = pd.DataFrame(index=gen.index)
    for col, types in GEN_TYPES.items():
        present = [t for t in types if t in gen.columns]
        out[col] = gen[present].sum(axis=1, min_count=1) if present else float("nan")
    out["hydro_ps_cons"] = cons.get("Hydro Pumped Storage")
    fossil = [t for t in gen.columns if t.startswith("Fossil")]
    out["fossil"] = gen[fossil].sum(axis=1, min_count=1)
    out["total_gen"] = gen.sum(axis=1, min_count=1)
    return out


def hourly_load():
    df = read_monthly("ActualTotalLoad", ["DateTime(UTC)", "AreaMapCode", "TotalLoad[MW]"])
    df["time"] = pd.to_datetime(df["DateTime(UTC)"], utc=True)
    df = df[(df.time >= START) & (df.time < END)]
    df = df.sort_values("UpdateTime(UTC)").drop_duplicates(["time", "AreaMapCode"], keep="last")
    df["hour"] = df.time.dt.floor("h")
    return df.groupby(["hour", "AreaMapCode"])["TotalLoad[MW]"].mean().rename("load")


def reservoir():
    df = read_monthly("AggregatedFillingRateOfWaterReservoirsAndHydroStoragePlants",
                      ["Year", "Week", "AreaMapCode", "StoredEnergy[MWh]"])
    df = df.sort_values("UpdateTime(UTC)").drop_duplicates(["AreaMapCode", "Year", "Week"], keep="last")
    return (df.rename(columns={"AreaMapCode": "area", "Year": "year", "Week": "week",
                               "StoredEnergy[MWh]": "stored_mwh"})
              [["area", "year", "week", "stored_mwh"]].sort_values(["area", "year", "week"]))


def main():
    hourly = hourly_generation().join(hourly_load(), how="outer")
    hourly.index.names = ["hour", "country"]
    hourly.sort_index().reset_index().to_csv(OUT / "entsoe_hourly.csv.gz", index=False)
    reservoir().to_csv(OUT / "entsoe_reservoir.csv", index=False)


if __name__ == "__main__":
    main()
