"""Hydropower in European high-residual-load events, ENTSO-E 2015-2025 (+ winter 2025/26 check).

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
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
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
WINDOW = 7             # smoothing window of RL for the event definition [d]
END = "2025-12-31"     # last day of the main analysis period
END_EXT = "2026-05-31" # extension by winter 2025/26 (results/extension_2026.csv)
MIN_YEAR_DAYS = 300    # years with fewer valid days (2026) use the previous year's threshold

# Robustness of the event definition (results/robustness_events.csv)
ROB_WINDOWS = [1, 3, 7]            # [d]
ROB_QUANTILES = [0.80, 0.90, 0.95]

# Country level (results/country_*.csv). Storage areas per region follow the ENTSO-E
# reservoir dataset; FI reports storage but no reservoir/pumped generation.
FOCUS = ["NO", "SE", "FR", "CH", "AT", "IT", "ES", "PT"]
REGIONS = {"Nordic": (["NO", "SE"], ["NO", "SE", "FI"]),          # (generation, storage)
           "Alpine": (["AT", "CH", "FR", "IT", "SI"], ["AT", "CH", "FR", "IT", "SI"]),
           "Iberia": (["ES", "PT"], ["ES", "PT"])}
BIN_GW = 20            # residual-load bins for the same-RL comparison (as in panel b) [GW]
MIN_BIN_DAYS = 15      # days per storage group and bin
N_BOOT = 1000          # bootstrap over winters
SEED = 1

plt.rcParams.update({"font.size": 8, "font.family": "sans-serif", "axes.linewidth": 0.6,
                     "svg.fonttype": "none", "axes.spines.top": False, "axes.spines.right": False})


def load_hourly(end=END):
    df = pd.read_csv(DATA / "entsoe_hourly.csv.gz", parse_dates=["hour"])
    df = df[df.country.isin(PANEL)]
    out = []
    for c, d in df.groupby("country"):
        d = d.set_index("hour").drop(columns="country").sort_index()
        d = d.reindex(pd.date_range("2015-01-01", f"{end} 23:00", freq="h", tz="UTC"))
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
    # per-country series on the same valid hours [GW]
    cty = df.set_index(["hour", "country"])[["load", "wind_onshore", "wind_offshore", "solar",
                                             "hydro_reservoir", "hydro_ps_gen"]].unstack("country")
    cty = cty[valid.reindex(cty.index, fill_value=False)] / 1e3
    return eu, cov, cty


def to_daily(h):
    """Hourly UTC frame -> daily means of calendar days in CET (>= MIN_HOURS valid hours)."""
    day = h.tz_convert("Europe/Brussels").resample("D")
    d = day.mean()[day.size() >= MIN_HOURS]
    d.index = d.index.tz_localize(None)
    return d.asfreq("D")


def daily(eu):
    eu = eu.assign(wind=eu.wind_onshore + eu.wind_offshore,
                   rl=eu.load - eu.wind_onshore - eu.wind_offshore - eu.solar,
                   hydro_disp=eu.hydro_reservoir + eu.hydro_ps_gen,
                   hydro_ps_net=eu.hydro_ps_gen - eu.hydro_ps_cons)
    return to_daily(eu)


def country_daily(cty):
    """Daily per-country dispatchable hydro (reservoir + pumped gen.) and residual load [GW]."""
    c = to_daily(cty)
    hydro = c["hydro_reservoir"] + c["hydro_ps_gen"]
    rl = c["load"] - c["wind_onshore"] - c["wind_offshore"] - c["solar"]
    return hydro, rl


def find_events(d, window=WINDOW, quantile=QUANTILE, fixed=False):
    """Run-theory events on smoothed RL. fixed=False: threshold = quantile of each calendar
    year. fixed=True: one threshold for the whole period on linearly detrended RL (the
    returned thr is that threshold expressed in RL units, i.e. a straight line)."""
    rl7 = d.rl.rolling(window, center=True, min_periods=max(1, window * 5 // 7)).mean()
    if fixed:
        t = (rl7.index - rl7.index[0]).days.values.astype(float)
        ok = rl7.notna().values
        slope = np.polyfit(t[ok], rl7.values[ok], 1)[0]
        trend = slope * (t - t[ok].mean())
        thr = pd.Series((rl7 - trend).quantile(quantile) + trend, index=rl7.index)
    else:
        q = rl7.groupby(rl7.index.year).agg(lambda s: s.quantile(quantile))
        n = rl7.notna().groupby(rl7.index.year).sum()
        for y in n.index[(n < MIN_YEAR_DAYS) & (n.index > n.index.min())]:
            q[y] = q[y - 1]   # incomplete year: a part-year percentile is not comparable
        thr = pd.Series(q.reindex(rl7.index.year).values, index=rl7.index)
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


def load_reservoir(areas=None, end=END):
    """Weekly stored energy summed over `areas` (default: all country-level areas with a
    near-complete series) [TWh], its anomaly vs. the 2015-2025 mean of the ISO week, the
    climatology and the areas used."""
    r = pd.read_csv(DATA / "entsoe_reservoir.csv")
    r["date"] = pd.to_datetime(r.year.astype(str) + "-" + r.week.astype(str) + "-1", format="%G-%V-%u")
    w = r.pivot_table(index="date", columns="area", values="stored_mwh").loc["2015":end]
    # country-level areas only (no NO1..5, SE1..4, IT zones) with near-complete weekly coverage
    full = areas or [a for a in w.columns
                     if len(a) == 2 and w.loc[:"2025", a].notna().mean() > 0.95]
    tot = w[full].interpolate(limit_area="inside").sum(axis=1, min_count=len(full)) / 1e6  # TWh
    tot = tot.dropna()
    c = tot.loc[:"2025"]
    clim = c.groupby(c.index.isocalendar().week.values).agg(["mean", "min", "max"])
    anom = tot - clim["mean"].reindex(tot.index.isocalendar().week.values).values
    return tot, anom, clim, full


def spearman(a, b):
    """Spearman's rho of two series (pairwise complete), n, and the two-sided p-value from
    the Fisher z approximation with variance 1.06/(n-3)."""
    x = pd.concat([a, b], axis=1).dropna()
    rho = x.rank().corr().iloc[0, 1]
    z = math.atanh(rho) * math.sqrt((len(x) - 3) / 1.06)
    return rho, len(x), math.erfc(abs(z) / math.sqrt(2))


def event_stats(d, ev):
    """Key numbers of one event set: d must carry the event flag, ev the events."""
    winter = d.index.month.isin(WINTER)
    ref, evd = d[winter & ~d.event & d.rl.notna()], d[d.event]
    drl = evd.rl.mean() - ref.rl.mean()
    rho, n, p = spearman(ev.res_anom_twh, ev.hydro_share)
    return {"n_events": len(ev), "event_days": len(evd),
            "start_oct_mar": ev.start.dt.month.isin(WINTER).mean(),
            "winters_with_events": (ev.start.dt.year - (ev.start.dt.month < 7)).nunique(),
            "rl_diff_gw": drl,
            "hydro_diff_gw": evd.hydro_disp.mean() - ref.hydro_disp.mean(),
            "hydro_share_of_rl_increase": (evd.hydro_disp.mean() - ref.hydro_disp.mean()) / drl,
            "spearman_storage_vs_hydro_share": rho, "spearman_p": p, "n_rho": n}


def robustness(d, anom):
    """Event definition grid: window x quantile with yearly thresholds, plus a fixed threshold
    on detrended RL."""
    rows = []
    for fixed in [False, True]:
        for w in ROB_WINDOWS:
            for q in ROB_QUANTILES:
                dd = d.copy()
                ev, _, _ = find_events(dd, w, q, fixed)
                ev["res_anom_twh"] = [anom.asof(s) for s in ev.start]
                rows.append({"threshold": "fixed, detrended" if fixed else "yearly",
                             "window_d": w, "quantile": q, **event_stats(dd, ev)})
    return pd.DataFrame(rows)


def extension(end=END_EXT):
    """Key numbers for the period extended to `end` (yearly and fixed detrended threshold) and
    the events of the added winter."""
    eu, _, _ = load_hourly(end)
    d = daily(eu)
    _, anom, _, _ = load_reservoir(end=end)
    rows, added = [], None
    for fixed in [False, True]:
        dd = d.copy()
        ev, _, _ = find_events(dd, fixed=fixed)
        ev["res_anom_twh"] = [anom.asof(s) for s in ev.start]
        rows.append({"period_end": end, "threshold": "fixed, detrended" if fixed else "yearly",
                     "last_valid_day": f"{d.rl.last_valid_index():%Y-%m-%d}",
                     **event_stats(dd, ev)})
        if not fixed:
            added = ev[ev.start >= f"{int(END[:4])}-07-01"]
    return pd.DataFrame(rows), added


def same_rl_difference(hydro, rl, below, season):
    """Mean difference in hydro output between days with storage below and above normal at
    the same residual load: per BIN_GW bin of rl (both groups >= MIN_BIN_DAYS days), weighted
    by days in the bin. Returns the estimate and a 90 % bootstrap range over winters."""
    df = pd.DataFrame({"h": hydro, "bin": rl // BIN_GW, "below": below, "season": season}).dropna()
    df["below"] = df.below.astype(bool)

    def est(x):
        g = x.groupby(["bin", "below"]).h.agg(["mean", "size"]).unstack("below")
        g = g[(g["size"] >= MIN_BIN_DAYS).all(axis=1)]
        if g.empty:
            return np.nan
        diff = g["mean"][True] - g["mean"][False]
        return float((diff * g["size"].sum(axis=1)).sum() / g["size"].sum().sum())

    rng = np.random.default_rng(SEED)
    seasons = df.season.unique()
    groups = {s: x for s, x in df.groupby("season")}
    boot = [est(pd.concat([groups[s] for s in rng.choice(seasons, len(seasons))]))
            for _ in range(N_BOOT)]
    lo, hi = np.nanpercentile(boot, [5, 95])
    return est(df), lo, hi


def country_level(d, ev, hydro_c, rl_c):
    """Per country and region: hydro on European event days vs. other winter days, storage
    anomaly at event starts, and the same-residual-load storage effect on winter days."""
    winter = d.index.month.isin(WINTER) & d.rl.notna()
    ref, evd = winter & ~d.event, d.event
    season = pd.Series(d.index.year - (d.index.month < 7), index=d.index)
    units = {c: ([c], [c]) for c in FOCUS} | REGIONS | {"Europe (panel)": (PANEL, None)}
    rows, events = [], []
    for name, (gen, stor) in units.items():
        h = hydro_c[gen].sum(axis=1, min_count=1)
        r = rl_c[gen].sum(axis=1, min_count=1)
        tot, anom, clim, _ = load_reservoir(stor)
        a_day = anom.reindex(d.index, method="ffill")
        a_ev = pd.Series([anom.asof(s) for s in ev.start])
        share = pd.Series([h.loc[e.start:e.end].mean() for e in ev.itertuples()]) / ev.rl
        rho, n, p = spearman(a_ev, share)
        # effect at the same European RL (as panel b) and at the same national/regional RL
        below = a_day[winter].lt(0).where(a_day[winter].notna())
        eff_eu = same_rl_difference(h[winter], d.rl[winter], below, season[winter])
        eff_nat = same_rl_difference(h[winter], r[winter], below, season[winter]) \
            if name != "Europe (panel)" else (np.nan,) * 3
        rows.append({"unit": name, "countries": "+".join(gen) if len(gen) < 10 else "26 panel",
                     "hydro_other_oct_mar_gw": h[ref].mean(), "hydro_event_gw": h[evd].mean(),
                     "hydro_diff_gw": h[evd].mean() - h[ref].mean(),
                     "share_of_eu_rl_increase": (h[evd].mean() - h[ref].mean())
                     / (d.rl[evd].mean() - d.rl[ref].mean()),
                     "national_rl_diff_gw": r[evd].mean() - r[ref].mean(),
                     "storage_mean_twh": clim["mean"].mean(),
                     "storage_anom_at_starts_mean_twh": a_ev.mean(),
                     "events_below_normal": int((a_ev < 0).sum()),
                     "spearman_storage_vs_share": rho, "spearman_p": p,
                     "same_eu_rl_below_minus_above_gw": eff_eu[0],
                     "same_eu_rl_p05": eff_eu[1], "same_eu_rl_p95": eff_eu[2],
                     "same_eu_rl_rel_to_winter_mean": eff_eu[0] / h[winter].mean(),
                     "same_own_rl_below_minus_above_gw": eff_nat[0],
                     "same_own_rl_p05": eff_nat[1], "same_own_rl_p95": eff_nat[2],
                     "days_below_normal_oct_mar": int((a_day[winter] < 0).sum())})
        events.append(pd.DataFrame({"start": ev.start, "unit": name, "hydro_gw": share * ev.rl,
                                    "share_of_eu_rl": share, "storage_anom_twh": a_ev}))
    return pd.DataFrame(rows), pd.concat(events)


def plot_checks(rob, ctab):
    """figures/check_robustness_country.png: (a) hydro share of the RL increase and Spearman
    rho per event definition, (b) same-RL storage effect per country/region."""
    fig, (a1, a2, a3) = plt.subplots(1, 3, figsize=(10, 3.2), gridspec_kw={"width_ratios": [1, 1, 1.3]})
    lab = [f"{w} d, P{q * 100:.0f}" for w, q in zip(rob.window_d, rob["quantile"])]
    for thr, st in [("yearly", dict(color="#2a78d6", marker="o")),
                    ("fixed, detrended", dict(color="0.35", marker="s", mfc="white"))]:
        m = rob.threshold == thr
        y = np.arange(m.sum())
        a1.plot(rob.hydro_share_of_rl_increase[m] * 100, y, ls="none", ms=5, label=thr, **st)
        a2.plot(rob.spearman_storage_vs_hydro_share[m], y, ls="none", ms=5, **st)
    for ax in (a1, a2):
        ax.set_yticks(np.arange(len(ROB_WINDOWS) * len(ROB_QUANTILES)), lab[:9])
        ax.invert_yaxis()
    a1.set(xlabel="Share of RL increase covered by\nreservoir + pumped hydro (%)", xlim=(0, 25))
    a1.set_ylabel("Window, percentile")
    a1.legend(frameon=False, fontsize=7, loc="lower left")
    a2.set(xlabel="Spearman ρ, storage anomaly\nvs. hydro share of RL", xlim=(0, 1))
    a2.set_yticklabels([])
    c = ctab.iloc[::-1]
    y = np.arange(len(c))
    a3.errorbar(c.same_eu_rl_below_minus_above_gw, y,
                xerr=[c.same_eu_rl_below_minus_above_gw - c.same_eu_rl_p05,
                      c.same_eu_rl_p95 - c.same_eu_rl_below_minus_above_gw],
                fmt="o", color="#eb6834", ms=4, lw=1, capsize=0)
    a3.axvline(0, color="0.6", lw=0.6)
    a3.set_yticks(y, c.unit)
    a3.set(xlabel="Hydro output, storage below minus above\nnormal at the same European RL (GW)")
    for ax, t in [(a1, "(a)"), (a2, "(b)"), (a3, "(c)")]:
        ax.set_title(t, loc="left", fontsize=8, fontweight="bold")
    fig.tight_layout()
    fig.savefig(FIG / "check_robustness_country.png", dpi=200)


def main():
    FIG.mkdir(exist_ok=True)
    (ROOT / "results").mkdir(exist_ok=True)
    eu, cov, cty = load_hourly()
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
          f"(.., hydro share) = {c.loc['res_anom_twh', 'hydro_share']:.2f}, "
          f"n = {ev.res_anom_twh.notna().sum()} of {len(ev)} events (storage series starts Feb 2015)")

    # robustness of the event definition
    rob = robustness(d, anom)
    rob.round(3).to_csv(ROOT / "results" / "robustness_events.csv", index=False)
    print("\nRobustness of the event definition (window x quantile; yearly vs. fixed detrended "
          "threshold):\n" + rob.drop(columns=["rl_diff_gw", "hydro_diff_gw", "n_rho"])
          .round(3).to_string(index=False))

    # country and regional level
    hydro_c, rl_c = country_daily(cty)
    ctab, cev = country_level(d, ev, hydro_c, rl_c)
    ctab.round(3).to_csv(ROOT / "results" / "country_hydro.csv", index=False)
    cev.round({c: 3 for c in cev.columns[2:]}).to_csv(ROOT / "results" / "country_events.csv", index=False)
    cols = ["unit", "hydro_other_oct_mar_gw", "hydro_event_gw", "hydro_diff_gw",
            "share_of_eu_rl_increase", "storage_anom_at_starts_mean_twh",
            "spearman_storage_vs_share", "spearman_p", "same_eu_rl_below_minus_above_gw",
            "same_eu_rl_p05", "same_eu_rl_p95", "same_own_rl_below_minus_above_gw"]
    print("\nCountries and regions (European events; same-RL effect on Oct-Mar days, "
          "90 % bootstrap over winters):\n" + ctab[cols].round(3).to_string(index=False))

    plot_checks(rob, ctab)

    # extension by winter 2025/26
    ext, added = extension()
    base = rob[(rob.window_d == WINDOW) & (rob["quantile"] == QUANTILE)].assign(period_end=END)
    ext = pd.concat([base, ext])[["period_end", "threshold"] + list(ext.columns[2:])]
    ext.round(3).to_csv(ROOT / "results" / "extension_2026.csv", index=False)
    print(f"\nExtension to {END_EXT} (2026 uses the 2025 threshold):\n"
          + ext.drop(columns=["rl_diff_gw", "hydro_diff_gw", "n_rho"]).round(3).to_string(index=False))
    print(f"Events starting after July {END[:4]}:\n"
          + added[["start", "end", "days", "rl", "hydro_disp", "hydro_share", "res_anom_twh"]]
          .round({"rl": 1, "hydro_disp": 1, "hydro_share": 3, "res_anom_twh": 1}).to_string(index=False))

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
