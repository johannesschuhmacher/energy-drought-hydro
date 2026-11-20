"""Three simpler single-message alternatives to panel_b (same data and events as analysis.py).

A  who covers the additional residual load in events
B  hydro share of residual load in events after dry vs. wet reservoir conditions
C  daily dispatchable hydro vs. residual load (Oct-Mar), below- vs. above-normal storage
figure_hydro_energy_drought  reservoir storage (dry 2022 vs. wettest year) next to C
"""
import matplotlib.pyplot as plt
import pandas as pd

from analysis import FIG, WINTER, daily, find_events, load_hourly, load_reservoir

HYDRO = "#2a78d6"   # blue = water, also "wet"
DRY = "#eb6834"     # orange = dry
GREY = "0.72"
INK2 = "#52514e"


def save(fig, name):
    fig.tight_layout()
    for ext in ["svg", "pdf", "png"]:
        fig.savefig(FIG / f"{name}.{ext}", dpi=300)


def version_a(d):
    winter = d.index.month.isin(WINTER)
    diff = d[d.event].mean() - d[winter & ~d.event & d.rl.notna()].mean()
    parts = {"Fossil": diff.fossil, "Hydro (reservoir + pumped)": diff.hydro_disp,
             "Nuclear": diff.nuclear}
    parts["Other, imports, balance"] = diff.rl - sum(parts.values())
    fig, ax = plt.subplots(figsize=(3.8, 2.0))
    y = range(len(parts))[::-1]
    ax.barh(list(y), list(parts.values()), height=0.6,
            color=[GREY, HYDRO, GREY, "0.85"])
    for yi, (k, v) in zip(y, parts.items()):
        ax.text(v + 0.6, yi, f"{v:.0f} GW ({v / diff.rl:.0%})", va="center", fontsize=7, color=INK2)
    ax.set_yticks(list(y), list(parts.keys()))
    ax.set_xlim(0, max(parts.values()) * 1.45)
    ax.set_xlabel("Additional supply on event days (GW)")
    fig.suptitle(f"Who covers the +{diff.rl:.0f} GW residual load in energy droughts?",
                 x=0.02, ha="left", fontsize=8)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    save(fig, "simple_A_supply")


def version_b(ev):
    ev = ev.assign(cond=pd.qcut(ev.res_anom_twh, 3, labels=["dry", "mid", "wet"]))
    g = ev.groupby("cond", observed=True).hydro_share.agg(["mean", "size"]).loc[["dry", "wet"]]
    fig, ax = plt.subplots(figsize=(2.8, 2.5))
    ax.bar([0, 1], g["mean"] * 100, width=0.55, color=[DRY, HYDRO])
    for i, (m, n) in enumerate(zip(g["mean"], g["size"])):
        ax.text(i, m * 100 + 0.2, f"{m:.1%}", ha="center", va="bottom", fontsize=8)
        ax.text(i, 0.4, f"n = {n}", ha="center", va="bottom", fontsize=7, color="white")
    ax.set_xticks([0, 1], ["Driest third\n(low storage)", "Wettest third\n(high storage)"])
    ax.set_ylabel("Residual load covered by\nreservoir + pumped hydro (%)")
    ax.set_ylim(0, g["mean"].max() * 100 * 1.2)
    ax.tick_params(axis="x", length=0)
    fig.suptitle("Energy-drought events 2015–2025", x=0.02, ha="left", fontsize=8)
    save(fig, "simple_B_dry_wet")


# AGU/Wiley figure rules: 80-180 mm wide, line art as EPS/PDF (raster 600 dpi), lowercase panel
# labels, no titles that belong in the caption, color not the only cue (line style + marker).
MM = 1 / 25.4
LW = 1.0          # data lines [pt]
STYLE = {"wet": dict(color=HYDRO, ls="-", marker="o"),
         "dry": dict(color=DRY, ls=(0, (4, 1.5)), marker="s")}


def plot_curve(ax, d, anom):
    w = d[d.index.month.isin(WINTER) & d.rl.notna()].copy()
    w["cond"] = anom.reindex(w.index, method="ffill").lt(0).map({True: "dry", False: "wet"})
    w["bin"] = (w.rl // 20 * 20 + 10)
    g = w.groupby(["cond", "bin"]).hydro_disp.agg(["mean", "size"]).query("size >= 15")
    for cond, lab, x, dy, va in [("wet", "storage above normal", 190, 14, "bottom"),
                                 ("dry", "storage below normal", 230, -2.5, "top")]:
        s = g.loc[cond]
        ax.plot(s.index, s["mean"], lw=LW, ms=3, mew=0, **STYLE[cond])
        ax.text(x, s["mean"].loc[x] + dy, lab, color=STYLE[cond]["color"], va=va, ha="left")
    ax.axvspan(d.loc[d.event, "rl"].quantile(0.25), w.rl.max(), color="0.93", lw=0, zorder=0)
    ax.text(w.rl.max() - 2, ax.get_ylim()[0] + 1, "typical\nevent days", ha="right", va="bottom",
            color=INK2)
    ax.set(xlabel="Residual load, Europe (GW, daily mean)",
           ylabel="Reservoir + pumped hydro (GW)")


def plot_storage(ax, tot, anom, clim):
    clim = clim.loc[:52]  # ISO week 53 exists only in a few years
    wk = clim.index
    ax.axvspan(40, 52, color="0.93", lw=0, zorder=0)
    ax.axvspan(1, 13, color="0.93", lw=0, zorder=0)
    ax.text(51.5, 52, "energy-drought\nseason", ha="right", va="bottom", color=INK2)
    ax.fill_between(wk, clim["min"], clim["max"], color="0.85", lw=0)
    ax.plot(wk, clim["mean"], color="0.35", lw=0.7)
    ax.text(36, clim["min"].loc[36] - 3, "2015–2025 mean\nand range", color=INK2,
            ha="center", va="top")
    yrs = anom.loc["2015":"2024"].groupby(anom.loc["2015":"2024"].index.year).mean()
    for yr, cond in [(2022, "dry"), (int(yrs.idxmax()), "wet")]:
        t = tot.loc[str(yr)]
        t = t[t.index.isocalendar().week.values <= 52]
        st = {k: v for k, v in STYLE[cond].items() if k != "marker"}
        ax.plot(t.index.isocalendar().week, t.values, lw=LW, **st)
        ax.text(t.index.isocalendar().week.iloc[-1] + 0.5, t.values[-1], str(yr), color=st["color"],
                va="center")
    ax.set(xlabel="Week of year", ylabel="Stored energy in reservoirs (TWh)", xlim=(1, 56))
    ax.set_xticks([1, 13, 26, 40, 52])


def version_c(d, anom):
    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    plot_curve(ax, d, anom)
    ax.set_title("Winter days (Oct–Mar) 2015–2025", loc="left", fontsize=8)
    save(fig, "simple_C_curve")


def two_panel(d, tot, anom, clim):
    rc = {"font.family": "Arial", "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 7,
          "ytick.labelsize": 7, "axes.linewidth": 0.5, "xtick.major.width": 0.5,
          "ytick.major.width": 0.5, "xtick.major.size": 2.5, "ytick.major.size": 2.5,
          "pdf.fonttype": 42, "ps.fonttype": 42}
    with plt.rc_context(rc):
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(180 * MM, 68 * MM))
        plot_storage(a1, tot, anom, clim)
        plot_curve(a2, d, anom)
        for ax, lab in [(a1, "(a)"), (a2, "(b)")]:
            ax.set_title(lab, loc="left", x=-0.12, fontsize=8, fontweight="bold")
        fig.tight_layout(pad=0.3, w_pad=2.0)
        for ext in ["pdf", "eps", "svg"]:
            fig.savefig(FIG / f"figure_hydro_energy_drought.{ext}")
        fig.savefig(FIG / "figure_hydro_energy_drought.png", dpi=600)


def main():
    eu, _, _ = load_hourly()
    d = daily(eu)
    ev, _, _ = find_events(d)
    tot, anom, clim, _ = load_reservoir()
    ev["res_anom_twh"] = [anom.asof(s) for s in ev.start]
    ev["hydro_share"] = ev.hydro_disp / ev.rl
    version_a(d)
    version_b(ev)
    version_c(d, anom)
    two_panel(d, tot, anom, clim)


if __name__ == "__main__":
    main()
