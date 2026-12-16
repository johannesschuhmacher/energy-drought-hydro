"""Figures 1-4 of the manuscript (manuscript/manuscript.md) in one style.

Cell Press format: Arial, 6-8 pt, full width 17.4 cm, capital panel labels, RGB, vector PDF
plus 600-dpi PNG. Output: figures/paper/figure<n>.{pdf,png}.

Inputs are result tables only:
  Figure 1  results/europe_daily.csv, results/reservoir_weekly.csv   (analysis.py)
  Figure 2  results/f2_europe_islands.csv                             (sequent_peak.py)
  Figure 3, 4  results/dispatch_runs_2040.csv, results/dispatch_levels_2040.csv: runs.csv and
            levels.csv (pf, myopic runs of the plotted winters) of the 2040 campaign of
            14.12.2026, from eval_dispatch.py in D:/js2644/projekte/dunkelflauten-paper/
            hydro_neurechnung_2026-12-14/skripte (open-tyndp-research research/tyndp-20261111-hydro).
"""
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

from analysis import FIG, WINTER
from figures_simple import DRY, GREY, HYDRO, INK2, MM, plot_curve, plot_storage

RES = FIG.parent / "results"
OUT = FIG / "paper"
WIDTH = 174 * MM
RC = {"font.family": "Arial", "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 7,
      "ytick.labelsize": 7, "legend.fontsize": 6.5, "axes.linewidth": 0.5,
      "xtick.major.width": 0.5, "ytick.major.width": 0.5, "xtick.major.size": 2.5,
      "ytick.major.size": 2.5, "axes.spines.top": False, "axes.spines.right": False,
      "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none"}
GRID = dict(axis="y", lw=0.3, color="#d9d8d4")
NONE = "#8a8985"                     # "without hydropower": neutral grey
YEARS = {2030: "#84b9f3", 2040: "#338ced", 2050: "#0f4a96"}   # ordinal blue ramp
WINTERS = [1955, 1958, 1962, 1963, 1965, 1976, 1983, 1984, 1986, 1996, 2005, 2021]
LONG_COLD = [1962, 1965, 1984]       # winters with long or late cold (text, F1 section)
WATER_WINTER = 1976                  # winter of Figure 3B (Nordic reservoirs)
# rolling-horizon cases: (run name, label, colour); blue = only hydropower myopic,
# orange = all stores myopic, darker = shorter horizon
CASES = [("day_iso", "24 + 24 h, hydropower myopic", "#0f4a96"),
         ("h72_iso", "72 + 72 h, hydropower myopic", "#338ced"),
         ("week_iso", "168 + 168 h, hydropower myopic", "#84b9f3"),
         ("day", "24 + 24 h, all stores myopic", "#b8500f"),
         ("h72", "72 + 72 h, all stores myopic", "#f07a2e"),
         ("week", "168 + 168 h, all stores myopic", "#f8b98f")]
PF = "#191919"


def winter_label(y):
    return f"{y}/{str(y + 1)[2:]}"


def panel(ax, label, dx=-26):
    ax.annotate(label, xy=(0, 1), xycoords="axes fraction", xytext=(dx, 4),
                textcoords="offset points", fontsize=8, fontweight="bold", va="bottom")


def save(fig, n):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"figure{n}.pdf")
    fig.savefig(OUT / f"figure{n}.png", dpi=600)
    plt.close(fig)


def spread(values, gap):
    """Label positions: the values, pushed apart to at least `gap` (same order)."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    pos = list(values)
    for a, b in zip(order, order[1:]):
        pos[b] = max(pos[b], pos[a] + gap)
    return pos


def figure1():
    d = pd.read_csv(RES / "europe_daily.csv", index_col=0, parse_dates=True)
    w = pd.read_csv(RES / "reservoir_weekly.csv", index_col=0, parse_dates=True)
    tot, anom = w.stored_twh, w.anomaly_twh
    c = tot.loc[:"2025"]
    clim = c.groupby(c.index.isocalendar().week.values).agg(["mean", "min", "max"])

    winter = d.index.month.isin(WINTER)
    diff = d[d.event].mean() - d[winter & ~d.event & d.rl.notna()].mean()
    parts = {"Fossil": diff.fossil, "Reservoir +\npumped hydro": diff.hydro_disp,
             "Nuclear": diff.nuclear}
    parts["Other, imports,\nbalance"] = diff.rl - sum(parts.values())

    fig = plt.figure(figsize=(WIDTH, 62 * MM))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.8, 1, 1], wspace=0.45)
    a, b, cc = (fig.add_subplot(gs[i]) for i in range(3))

    y = list(range(len(parts)))[::-1]
    a.barh(y, list(parts.values()), height=0.62, color=[GREY, HYDRO, GREY, "0.85"],
           edgecolor="white", lw=0.6)
    for yi, v in zip(y, parts.values()):
        a.text(v + 0.8, yi, f"{v:.1f} GW ({v / diff.rl:.0%})", va="center", color=INK2)
    a.set_yticks(y, list(parts.keys()))
    a.set_xlim(0, max(parts.values()) * 1.6)
    a.set_xlabel(f"Additional supply on event days\n(GW; residual load +{diff.rl:.0f} GW)")
    a.spines["left"].set_visible(False)
    a.tick_params(axis="y", length=0)

    plot_storage(b, tot, anom, clim)
    plot_curve(cc, d, anom)
    # the label positions in figures_simple suit a wider panel; move them clear of the lines
    for txt in b.texts + cc.texts:
        s = txt.get_text()
        if s.startswith("2015"):
            txt.set_position((38, 90))
        elif s.startswith("storage above"):
            txt.set_position((172, 44))
        elif s.startswith("storage below"):
            txt.set_position((212, 25))
            txt.set_va("center")
        elif s.startswith("typical"):
            txt.remove()            # the caption explains the shading
    for ax, lab, dx in [(a, "A", -44), (b, "B", -26), (cc, "C", -26)]:
        panel(ax, lab, dx)
    fig.subplots_adjust(left=0.1, right=0.985, bottom=0.2, top=0.92)
    save(fig, 1)


def figure2():
    t = pd.read_csv(RES / "f2_europe_islands.csv")
    t = t[(t.eff_lds == 1.0) & (t.firm_level == "tyndp")].set_index(
        ["system_year", "region", "hydro"]).sort_index()
    fig = plt.figure(figsize=(WIDTH, 66 * MM))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.55, 1], wspace=0.28)
    a, b = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])

    variants = [("none", "Without hydropower", NONE), ("dry", "Driest TYNDP inflow", DRY),
                ("normal", "Normal inflow", HYDRO)]
    bw, x, ticks, names = 0.26, 0.0, [], []
    for sy in YEARS:
        start = x
        for region, name in [("EU", "Copper\nplate"), ("islands", "Islands\n(sum)")]:
            for k, (h, lab, col) in enumerate(variants):
                r = t.loc[(sy, region, h)]
                xb = x + (k - 1) * bw
                a.bar(xb, r.k_max_twh, bw * 0.9, color=col,
                      label=lab if (sy, region) == (2030, "EU") else None)
                a.plot([xb - bw * 0.4, xb + bw * 0.4], [r.k_median_twh] * 2, color=PF, lw=0.8,
                       label="Median of 81 years" if (sy, region, k) == (2030, "EU", 0) else None)
                if region == "EU" and h != "dry":
                    a.text(xb, r.k_max_twh * 1.12, f"{r.k_max_twh:.0f}", ha="center",
                           va="bottom", fontsize=6, color=INK2)
            ticks.append(x)
            names.append(name)
            x += 1
        a.text((start + x - 1) / 2, 1.02, str(sy), transform=a.get_xaxis_transform(),
               ha="center", va="bottom", fontweight="bold")
        x += 0.45
    a.set_yscale("log")
    a.set_ylim(0.2, 6000)
    a.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1,000"])
    a.set_xticks(ticks, names)
    a.tick_params(axis="x", length=0)
    a.grid(**GRID)
    a.set_ylabel("Storage need, worst weather year (TWh)")
    a.legend(frameon=False, loc="upper left", ncol=2, bbox_to_anchor=(0, 0.99))

    factor = {"normal": 1.0, "normal_90": 0.9, "normal_80": 0.8, "normal_70": 0.7}
    x_none = 0.56
    store = t.xs("EU", level="region").hydro_storage_twh.max()
    b.axhline(store, color=NONE, lw=0.7, ls=(0, (4, 2)))
    b.text(1.0, store + 4, "Energy stored in reservoirs and pumped storage", color=INK2,
           va="bottom", ha="left")
    for sy, col in YEARS.items():
        s = t.loc[(sy, "EU")]
        f = list(factor.values())
        k = [s.loc[h].k_max_twh for h in factor]
        b.plot(f, k, "-o", color=col, lw=1.0, ms=3.5, mew=0)
        b.plot([0.7, x_none], [k[-1], s.loc["none"].k_max_twh], ":", color=col, lw=0.8)
        b.plot(x_none, s.loc["none"].k_max_twh, "o", mfc="white", mec=col, ms=4, mew=0.9)
        b.text(x_none - 0.03, s.loc["none"].k_max_twh, str(sy), va="center", color=INK2)
    b.set_xlim(1.03, x_none - 0.12)
    b.set_ylim(0, 225)
    b.set_xticks([1.0, 0.9, 0.8, 0.7, x_none], ["1.0", "0.9", "0.8", "0.7", "No\nhydro"])
    b.set_xlabel("Inflow (factor on normal)")
    b.set_ylabel("Storage need, worst weather year (TWh)")
    b.grid(**GRID)
    panel(a, "A", -32)
    panel(b, "B", -30)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.9)
    save(fig, 2)


def figure3():
    r = pd.read_csv(RES / "dispatch_runs_2040.csv", index_col=0)
    lv = pd.read_csv(RES / "dispatch_levels_2040.csv", header=[0, 1], index_col=0,
                     parse_dates=True)
    fig = plt.figure(figsize=(WIDTH, 118 * MM))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 0.95], hspace=0.42, wspace=0.25)
    a = fig.add_subplot(gs[0, :])
    b, c = fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])

    top, bw = 4000, 0.135
    for i, y in enumerate(WINTERS):
        pf = r.ens_gwh[f"pf_{y}"]
        for k, (case, lab, col) in enumerate(CASES):
            v = r.ens_gwh[f"{case}_{y}"] - pf
            xb = i + (k - 2.5) * bw
            a.bar(xb, min(v, top), bw * 0.88, color=col, label=lab if i == 0 else None)
            if v > top:
                a.text(xb, top + 40, f"+{v:,.0f}", ha="center", va="bottom", color=INK2,
                       fontsize=6)
    a.axhline(0, color=INK2, lw=0.5)
    a.set_xticks(range(len(WINTERS)), [winter_label(y) for y in WINTERS])
    a.tick_params(axis="x", length=0)
    a.set_ylim(-150, top + 350)
    a.set_ylabel("Additional unserved energy\nvs. perfect foresight (GWh)")
    a.grid(**GRID)
    a.legend(frameon=False, ncol=2, loc="upper right")

    for ax, winter, cases, var, ylab in [
            (b, WATER_WINTER, [CASES[k] for k in (0, 1, 2)], "nordic",
             "Nordic hydropower reservoirs (TWh)"),
            (c, 1962, [CASES[k] for k in (3, 4, 5)], "h2", "Hydrogen storage (TWh)")]:
        for case, lab, col in [("pf", "Perfect foresight", PF)] + cases:
            s = lv[(f"{case}_{winter}", var)]
            ax.plot(s.index, s.values, color=col, lw=1.2 if case == "pf" else 0.9,
                    label=lab, zorder=3 if case == "pf" else 2)
        ax.set_ylabel(ylab)
        ax.set_ylim(0, None)
        ax.grid(**GRID)
        ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[6, 8, 10, 12, 2, 4]))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
        ax.set_xlabel(f"Weather year {winter_label(winter)}")
        for day in ("2025-12-01", "2026-02-01"):
            ax.axvline(pd.Timestamp(day), color="0.8", lw=0.5, zorder=0)
    b.legend(handles=b.get_lines()[:1], frameon=False, loc="upper right")
    panel(a, "A", -40)
    panel(b, "B", -40)
    panel(c, "C", -30)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.085, top=0.96)
    save(fig, 3)


def figure4():
    r = pd.read_csv(RES / "dispatch_runs_2040.csv", index_col=0)
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 62 * MM))
    fs = [1.0, 0.85, 0.7]
    for y in sorted(WINTERS, key=lambda y: y in LONG_COLD):
        ens = [r.ens_gwh[f"clim{f}_{y}"] for f in fs]
        add = [e - ens[0] for e in ens]
        lole = [r.lole_h[f"clim{f}_{y}"] for f in fs]
        bold = y in LONG_COLD
        for ax, v in [(a, add), (b, lole)]:
            ax.plot(fs, v, "-o", color=PF if bold else "#b4b3ae", lw=1.1 if bold else 0.8,
                    ms=3 if bold else 2, mew=0, zorder=3 if bold else 2,
                    label=None if bold else ("Other winters" if y == WINTERS[0] else None))
            if bold:
                nudge = {1965: 25, 1984: -25}.get(y, 0) if ax is b else 0
                ax.text(0.69, v[-1] + nudge, winter_label(y), va="center", ha="left", color=PF)
    for ax in (a, b):
        ax.axvspan(1.0, 0.85, color="0.93", lw=0, zorder=0)
        ax.set_xlim(1.01, 0.62)
        ax.set_xticks(fs, ["1.0", "0.85", "0.7"])
        ax.set_xlabel("Inflow (factor on the climatological mean)")
        ax.grid(**GRID)
    a.text(0.925, 1.0, "Observed range\nof inflow deficits", transform=a.get_xaxis_transform(),
           ha="center", va="top", color=INK2)
    a.set_ylabel("Additional unserved energy\nvs. normal inflow (GWh)")
    b.set_ylabel("Loss-of-load hours (h)")
    a.set_ylim(-30, None)
    b.set_ylim(0, None)
    a.legend(frameon=False, loc="center left")
    panel(a, "A", -40)
    panel(b, "B", -30)
    fig.subplots_adjust(left=0.09, right=0.96, bottom=0.17, top=0.93, wspace=0.32)
    save(fig, 4)


def main():
    with plt.rc_context(RC):
        figure1()
        figure2()
        figure3()
        figure4()


if __name__ == "__main__":
    main()
