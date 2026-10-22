"""Hydropower in European high-residual-load events, ENTSO-E 2015-2025.

Question (panel b of the energy drought perspective): does water matter for the
European power system at continental scale, specifically during energy droughts?

Method
- Panel of countries with consistent ENTSO-E reporting (PANEL). Residual load
  RL = load - wind - solar, summed over the panel, hourly -> daily means [GW].
- Events: days on which the centred 7-day mean of RL exceeds that calendar
  year's 90th percentile (per-year threshold, so the VRE build-out does not push
  all events into the early years). Runs separated by <= POOL_GAP days are pooled
  and runs shorter than MIN_DURATION days dropped (run theory).
- Dispatchable hydro = reservoir + pumped-storage generation (gross). Compared on
  event days vs. non-event days of the same months (Oct-Mar), since events are
  almost all winter events.
- Reservoir storage: ENTSO-E weekly stored energy summed over RES_AREAS [TWh];
  anomaly vs. the 2015-2025 mean of the same ISO week.

Limits: ENTSO-E actuals show dispatch decisions, not physical availability;
imports from outside the panel (e.g. GB) are not counted; reported types missing
for a country-hour are treated as zero generation.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).parent
DATA = ROOT / "data"
FIG = ROOT / "figures"

# EU-27 without CY, MT (gappy/absent) and HR (no country-level data before 2019),
# plus CH and NO. GB data are gappy from 2021 on (Brexit) and GB is not in
# the panel.
PANEL = ["AT", "BE", "BG", "CH", "CZ", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HU",
         "IE", "IT", "LT", "LU", "LV", "NL", "NO", "PL", "PT", "RO", "SE", "SI", "SK"]
GEN_COLS = ["wind_onshore", "wind_offshore", "solar", "hydro_reservoir", "hydro_ror",
            "hydro_ps_gen", "hydro_ps_cons", "nuclear", "fossil"]
MAX_INTERP_H = 6       # linear interpolation of short gaps per country [h]
MIN_HOURS = 20         # valid hours for a valid day
QUANTILE = 0.90
POOL_GAP = 2           # [d]
MIN_DURATION = 3       # [d]
WINTER = [10, 11, 12, 1, 2, 3]

plt.rcParams.update({"font.size": 8, "font.family": "sans-serif", "axes.linewidth": 0.6,
                     "svg.fonttype": "none", "axes.spines.top": False, "axes.spines.right": False})


def load_hourly():
    df = pd.read_csv(DATA / "entsoe_hourly.csv.gz", parse_dates=["hour"])
    df = df[df.country.isin(PANEL)]
    out = []
    for c, d in df.groupby("country"):
        d = d.set_index("hour").drop(columns="country").sort_index()
        d = d.reindex(pd.date_range("2015-01-01", "2025-12-31 23:00", freq="h", tz="UTC"))
        d = d.interpolate(limit=MAX_INTERP_H, limit_area="inside")
        # a production type that is absent while the country reports generation means no generation
        has_gen = d.total_gen.notna()
        d.loc[has_gen, GEN_COLS] = d.loc[has_gen, GEN_COLS].fillna(0)
        d["country"] = c
        out.append(d)
    df = pd.concat(out).rename_axis("hour").reset_index()

    cov = (df.assign(ok=df.load.notna() & df.total_gen.notna())
             .groupby([df.hour.dt.year, "country"]).ok.mean().unstack())
    valid = (df.load.notna() & df.total_gen.notna()).groupby(df.hour).sum() == len(PANEL)
    eu = df.groupby("hour")[["load", "total_gen"] + GEN_COLS].sum()[valid] / 1e3   # GW
    return eu, cov


def daily(eu):
    eu = eu.assign(wind=eu.wind_onshore + eu.wind_offshore,
                   rl=eu.load - eu.wind_onshore - eu.wind_offshore - eu.solar,
                   hydro_disp=eu.hydro_reservoir + eu.hydro_ps_gen,
                   hydro_ps_net=eu.hydro_ps_gen - eu.hydro_ps_cons)
    day = eu.tz_convert("Europe/Brussels").resample("D")
    d = day.mean()[day.size() >= MIN_HOURS]
    d.index = d.index.tz_localize(None)
    return d.asfreq("D")


def find_events(d):
    rl7 = d.rl.rolling(7, center=True, min_periods=5).mean()
    thr = rl7.groupby(rl7.index.year).transform(lambda s: s.quantile(QUANTILE))
    hot = rl7 > thr
    runs = [(g.index[0], g.index[-1]) for _, g in hot.groupby(hot.ne(hot.shift()).cumsum()) if g.iloc[0]]
    # pool runs separated by short gaps, then drop short runs
    pooled = []
    for s, e in runs:
        if pooled and (s - pooled[-1][1]).days - 1 <= POOL_GAP:
            pooled[-1] = (pooled[-1][0], e)
        else:
            pooled.append((s, e))
    ev = pd.DataFrame(pooled, columns=["start", "end"])
    ev["days"] = (ev.end - ev.start).dt.days + 1
    ev = ev[ev.days >= MIN_DURATION].reset_index(drop=True)
    d["event"] = False
    for e in ev.itertuples():
        d.loc[e.start:e.end, "event"] = True
    for col in ["rl", "load", "wind", "solar", "hydro_disp", "hydro_ror", "nuclear", "fossil"]:
        ev[col] = [d.loc[e.start:e.end, col].mean() for e in ev.itertuples()]
    ev["hydro_share"] = ev.hydro_disp / ev.rl
    return ev, rl7, thr


def load_reservoir():
    r = pd.read_csv(DATA / "entsoe_reservoir.csv")
    r["date"] = pd.to_datetime(r.year.astype(str) + "-" + r.week.astype(str) + "-1", format="%G-%V-%u")
    w = r.pivot_table(index="date", columns="area", values="stored_mwh").loc["2015":"2025"]
    # country-level areas only (no NO1..5, SE1..4, IT zones) with near-complete weekly coverage
    full = [a for a in w.columns if len(a) == 2 and w[a].notna().mean() > 0.95]
    tot = w[full].interpolate(limit_area="inside").sum(axis=1, min_count=len(full)) / 1e6  # TWh
    tot = tot.dropna()
    clim = tot.groupby(tot.index.isocalendar().week.values).agg(["mean", "min", "max"])
    anom = tot - clim["mean"].reindex(tot.index.isocalendar().week.values).values
    return tot, anom, clim, full


def main():
    FIG.mkdir(exist_ok=True)
    (ROOT / "results").mkdir(exist_ok=True)
    eu, cov = load_hourly()
    d = daily(eu)
    ev, rl7, thr = find_events(d)
    tot, anom, clim, res_areas = load_reservoir()
    ev["res_anom_twh"] = [anom.asof(s) for s in ev.start]
    ev["res_twh"] = [tot.asof(s) for s in ev.start]
    ev.round({c: 3 for c in ev.columns[3:]}).to_csv(ROOT / "results" / "events.csv", index=False)
    d.round(3).to_csv(ROOT / "results" / "europe_daily.csv", index_label="date")
    pd.DataFrame({"stored_twh": tot, "anomaly_twh": anom}).round(3).to_csv(
        ROOT / "results" / "reservoir_weekly.csv", index_label="week_start")

    winter = d.index.month.isin(WINTER)
    ref = d[winter & ~d.event & d.rl.notna()]
    evd = d[d.event]
    print(f"Valid days: {d.rl.notna().sum()} of {len(d)}; worst country-year coverage:\n"
          f"{cov.min().sort_values().head(5).round(3).to_string()}")
    print(f"Reservoir areas ({len(res_areas)}): {', '.join(res_areas)}")
    print(f"\n{len(ev)} events, {evd.shape[0]} event days, {ev.start.dt.month.isin(WINTER).mean():.0%} start Oct-Mar")
    cols = ["rl", "load", "wind", "solar", "hydro_disp", "hydro_ror", "hydro_ps_net", "nuclear", "fossil"]
    comp = pd.DataFrame({"event days": evd[cols].mean(), "other Oct-Mar days": ref[cols].mean()})
    comp["diff"] = comp.iloc[:, 0] - comp.iloc[:, 1]
    print("\nMean daily power [GW]:\n" + comp.round(1).to_string())
    share = lambda x: x.hydro_disp / x.rl
    print(f"\nDispatchable hydro share of RL: events {share(evd).mean():.1%}, "
          f"other Oct-Mar {share(ref).mean():.1%}")
    print(f"Share of the RL increase (event - other) covered by dispatchable hydro: "
          f"{comp.loc['hydro_disp', 'diff'] / comp.loc['rl', 'diff']:.1%}, "
          f"by fossil: {comp.loc['fossil', 'diff'] / comp.loc['rl', 'diff']:.1%}, "
          f"by nuclear: {comp.loc['nuclear', 'diff'] / comp.loc['rl', 'diff']:.1%}")
    print(f"Event days: hydro_disp max day {evd.hydro_disp.max():.1f} GW")
    c = ev[["res_anom_twh", "hydro_disp", "hydro_share"]].corr(method="spearman")
    print(f"Spearman(reservoir anomaly at start, event hydro_disp) = {c.loc['res_anom_twh', 'hydro_disp']:.2f}, "
          f"(.., hydro share) = {c.loc['res_anom_twh', 'hydro_share']:.2f}, n = {len(ev)}")

    # 2022 in numbers (annual energy, panel)
    yr = (d[["hydro_disp", "hydro_ror", "nuclear", "rl"]] * 24 / 1e3).groupby(d.index.year).sum()  # TWh
    yr["n_days"] = d.rl.notna().groupby(d.index.year).sum()
    print("\nAnnual energy [TWh] (valid days only):\n" + yr.round(0).to_string())
    print(f"Reservoir storage, 2022 mean anomaly: {anom.loc['2022'].mean():.1f} TWh "
          f"(mean level {clim['mean'].mean():.0f} TWh)")

    # ---- figure: panel b (greyscale, two sub-panels) ----
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.6), gridspec_kw={"width_ratios": [1.15, 1]})
    wk = clim.index
    a1.fill_between(wk, clim["min"], clim["max"], color="0.85", lw=0, label="2015–2025 range")
    a1.plot(wk, clim["mean"], color="0.45", lw=1, label="2015–2025 mean")
    t22 = tot.loc["2022"]
    a1.plot(t22.index.isocalendar().week, t22.values, color="black", lw=1.4, label="2022")
    a1.set(xlabel="Week of year", ylabel="Stored energy in reservoirs (TWh)", xlim=(1, 52))
    a1.legend(frameon=False, loc="lower right")
    a1.set_title("(b1) Hydro reservoir storage, Europe", loc="left", fontsize=8)

    a2.axhline(share(ref).mean() * 100, color="0.6", lw=0.8, ls="--")
    a2.text(ev.res_anom_twh.max(), share(ref).mean() * 100, "other Oct–Mar days", ha="right",
            va="bottom", color="0.4", fontsize=7)
    a2.scatter(ev.res_anom_twh, ev.hydro_share * 100, s=ev.days * 4, facecolor="white",
               edgecolor="black", lw=0.7)
    a2.axvline(0, color="0.8", lw=0.6)
    a2.set(xlabel="Reservoir anomaly at event start (TWh)",
           ylabel="Residual load covered by\nreservoir + pumped hydro (%)")
    a2.set_title("(b2) High residual-load events 2015–2025", loc="left", fontsize=8)
    fig.tight_layout()
    for ext in ["svg", "pdf", "png"]:
        fig.savefig(FIG / f"panel_b.{ext}", dpi=300)

    # ---- check figure: daily RL, threshold and events ----
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.plot(d.index, d.rl, color="0.7", lw=0.4, label="RL daily")
    ax.plot(rl7.index, rl7, color="black", lw=0.8, label="RL 7-day mean")
    ax.plot(thr.index, thr, color="0.4", lw=0.8, ls="--", label="yearly 90th pct.")
    for e in ev.itertuples():
        ax.axvspan(e.start, e.end, color="0.85", lw=0)
    ax.set(ylabel="GW")
    ax.legend(frameon=False, ncol=3)
    fig.tight_layout()
    fig.savefig(FIG / "check_events.png", dpi=150)


if __name__ == "__main__":
    main()
