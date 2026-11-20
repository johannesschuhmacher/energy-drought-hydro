"""Installed capacities per country from TYNDP 2026 National Trends+ (input for sequent_peak.py).

Reads the PEMMDB 2.X fleet workbooks and the NT+ KPI dashboard through the readers of the
research dispatch repository (open-tyndp-research), so that capacities are the same as in
the dispatch case. Run with that repository's environment, from anywhere:

  <open-tyndp-research>/.pixi/envs/open-tyndp/python.exe tyndp_capacities.py

Nothing is written in open-tyndp-research. Output:
  results/tyndp2026_capacities.csv
    planning_year, country, node, group, p_nom_mw, e_nom_mwh
node is the TYNDP source node (UK renamed GB, as in the dispatch case); adequacy units
are given per country only (node = country code).
Groups: nuclear, fossil, h2_turbine, other_nonres, other_res, adequacy_units, battery,
hydro_ror, hydro_pondage, hydro_reservoir, hydro_phs_open, hydro_phs_closed.
For hydro, p_nom_mw is turbine capacity and e_nom_mwh the reservoir; pump capacity is in
group *_pump. Batteries: discharge capacity only.
"""
import os
import sys
from pathlib import Path

import pandas as pd

TYNDP_REPO = Path(r"C:\Users\js2644\Documents\open-tyndp-research")
SOURCE = TYNDP_REPO / "data/tyndp_2026/archive/2026-08-21"
KPI = TYNDP_REPO / "data/tyndp_2026/published/NT+_KPI_Dashboard.xlsx"
OUT = Path(__file__).parent / "results" / "tyndp2026_capacities.csv"
YEARS = [2030, 2040, 2050]
WEATHER_SAMPLE = 65  # capacities do not depend on the sample; the reader needs one
COUNTRIES = ["AL", "AT", "BA", "BE", "BG", "CH", "CZ", "DE", "DK", "EE", "ES", "FI", "FR",
             "GB", "GR", "HR", "HU", "IE", "IT", "LT", "LU", "LV", "ME", "MK", "NL", "NO",
             "PL", "PT", "RO", "RS", "SE", "SI", "SK"]

# PEMMDB index_carrier -> group
GROUPS = {
    "nuclear": "nuclear",
    "h2-fuel-cell": "h2_turbine", "h2-ccgt": "h2_turbine", "h2-ocgt": "h2_turbine",
    "other-res-mix": "other_res", "other-res-biomass": "other_res",
    "battery-utility discharger": "battery", "battery-prosumer discharger": "battery",
    "hydro-ror": "hydro_ror",
    "hydro-pondage": "hydro_pondage", "hydro-pondage-reservoir": "hydro_pondage",
    "hydro-reservoir": "hydro_reservoir", "hydro-reservoir-reservoir": "hydro_reservoir",
    "hydro-phs-turbine": "hydro_phs_open", "hydro-phs-reservoir": "hydro_phs_open",
    "hydro-phs-pump": "hydro_phs_open_pump",
    "hydro-phs-pure-turbine": "hydro_phs_closed", "hydro-phs-pure-reservoir": "hydro_phs_closed",
    "hydro-phs-pure-pump": "hydro_phs_closed_pump",
}
FOSSIL_PREFIXES = ("coal", "lignite", "gas", "oil")


def group_of(row):
    c = row.index_carrier.strip()
    if c in GROUPS:
        return GROUPS[c]
    if c.startswith(FOSSIL_PREFIXES):
        return "fossil"
    if row.pemmdb_carrier.startswith("Other Non-RES"):
        return "other_nonres"
    return None  # wind, solar, electrolysers, DSR, battery energy/chargers: not used


def main():
    os.chdir(TYNDP_REPO)  # the reader resolves data/tyndp_technology_map.csv relatively
    sys.path.insert(0, str(TYNDP_REPO))
    sys.dont_write_bytecode = True
    from scripts.build_research_reference import pemmdb_nodes, read_adequacy_units
    from scripts.sb.build_tyndp_pemmdb_data import build_capacity_inventory

    frames = []
    for year in YEARS:
        issues = []
        inv = build_capacity_inventory(
            str(SOURCE / "PEMMDB_2.X"), pemmdb_nodes(SOURCE, year, COUNTRIES), year,
            WEATHER_SAMPLE, "data/tyndp_technology_map.csv",
            ["Thermal", "Hydro", "Battery", "Other RES", "Other Non-RES"],
            capacity_issues=issues)
        for i in issues:
            print(year, i)
        inv["group"] = inv.apply(group_of, axis=1)
        inv = inv.dropna(subset=["group"])
        inv[["p_nom", "e_nom"]] = inv[["p_nom", "e_nom"]].apply(pd.to_numeric)
        mw = inv.unit.eq("MW")
        inv["p_nom_mw"] = inv.p_nom.where(mw, 0.0)
        inv["e_nom_mwh"] = inv.e_nom.where(~mw, 0.0)
        g = (inv.rename(columns={"bus": "node"})
             .groupby(["country", "node", "group"])[["p_nom_mw", "e_nom_mwh"]].sum()
             .reset_index())
        g = g[(g.p_nom_mw > 0) | (g.e_nom_mwh > 0)]
        ade = read_adequacy_units(KPI, year, COUNTRIES)
        g = pd.concat([g, pd.DataFrame({"country": ade.index, "node": ade.index,
                                        "group": "adequacy_units",
                                        "p_nom_mw": ade.values, "e_nom_mwh": 0.0})])
        g.insert(0, "planning_year", year)
        frames.append(g)
    out = pd.concat(frames).sort_values(["planning_year", "country", "node", "group"])
    out.to_csv(OUT, index=False, float_format="%.1f")
    print(out.groupby(["planning_year", "group"])[["p_nom_mw", "e_nom_mwh"]].sum().div(1e3)
          .round(1).rename(columns={"p_nom_mw": "GW", "e_nom_mwh": "GWh"}))


if __name__ == "__main__":
    main()
