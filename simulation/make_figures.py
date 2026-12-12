"""Draw all paper figures from results/*.csv into figures/."""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

R = "results"; F = "figures"
os.makedirs(F, exist_ok=True)
C = ["#2a78d6", "#eb6834", "#1baf7a"]           # categorical slots 1-3
GRAY = "#8a8984"; INK = "#2b2b29"; GRID = "#e1e0d9"; AXIS = "#c3c2b7"
SEQ = LinearSegmentedColormap.from_list("blue", ["#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#0d366b"])
POLNAME = {"sQ": "(s, Q)", "sS": "(s, S)", "RS": "(R, S)"}
LEVNAME = {"M1": "M1 static buffer", "M2": "M2 reactive (warning)", "M3": "M3 backup supplier"}
SCNAME = {"S0": "S0 baseline", "S1": "S1 disruption", "S2": "S2 surge",
          "S3": "S3 combined", "S3c": "S3c compound"}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": AXIS,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "legend.frameon": False, "savefig.dpi": 300,
    "savefig.bbox": "tight",
})


def save(fig, name):
    fig.savefig(f"{F}/{name}.png"); fig.savefig(f"{F}/{name}.pdf"); plt.close(fig)


def fig_validation():
    d = pd.read_csv(f"{R}/E0_validation.csv"); d = d[d.pol == "sQ"]
    fig, ax = plt.subplots(1, 2, figsize=(7, 2.8))
    for a, sim, an, lab in [(ax[0], "fill", "an_fill", "Fill rate"),
                            (ax[1], "on_hand", "an_on_hand", "Average on-hand (units)")]:
        a.plot(d.k, d[an], color=GRAY, lw=2, label="Analytical")
        a.errorbar(d.k, d[sim], yerr=d[sim + "_hw"], fmt="o", ms=5, color=C[0],
                   capsize=2, label="Simulated (95% CI)")
        a.set_xlabel("Safety factor k"); a.set_ylabel(lab)
    ax[0].legend(loc="lower right")
    save(fig, "fig1_validation")


def fig_policies():
    s = pd.read_csv(f"{R}/E1_summary.csv")
    order = ["S0", "S1", "S2", "S3", "S3c"]
    fig, ax = plt.subplots(1, 2, figsize=(7.5, 3))
    w = 0.26; x = np.arange(len(order))
    for i, pol in enumerate(["sQ", "sS", "RS"]):
        g = s[s.pol == pol].set_index("scenario").reindex(order)
        ax[0].bar(x + (i - 1) * w, g["fixed_fill"] * 100, w - 0.03, color=C[i], label=POLNAME[pol])
        ax[1].bar(x + (i - 1) * w, g["best_cost"] / 1e6, w - 0.03, color=C[i], label=POLNAME[pol])
    ax[0].set_ylim(50, 100); ax[0].set_ylabel("Fill rate at k = 1.645 (%)")
    ax[1].set_ylabel("Min. annual cost, fill ≥ 95% (million MU)")
    for a in ax:
        a.set_xticks(x); a.set_xticklabels(order); a.grid(axis="x", visible=False)
    ax[0].legend(loc="lower left", fontsize=8)
    save(fig, "fig2_policies")


def fig_heatmap():
    s = pd.read_csv(f"{R}/E2_summary.csv")
    s = s[(s.pol == "sQ") & (s.lam > 0) & s.D.isin([15, 30, 60, 90])]
    vmax = np.nanmax(s.ss_req.values / 100)
    fig, ax = plt.subplots(1, 2, figsize=(8, 3.1), constrained_layout=True)
    for a, tgt in zip(ax, [0.95, 0.99]):
        g = s[s.target == tgt].pivot(index="lam", columns="D", values="ss_req")
        an = s[s.target == tgt]["ss_analytic"].iloc[0]
        a.set_facecolor("#f0efec")
        im = a.imshow(g.values / 100, cmap=SEQ, origin="lower", aspect="auto", vmin=0, vmax=vmax)
        a.set_xticks(range(g.shape[1])); a.set_xticklabels(g.columns)
        a.set_yticks(range(g.shape[0])); a.set_yticklabels([f"{v:g}" for v in g.index])
        a.set_xlabel("Mean outage length D (days)"); a.set_ylabel("Outages per year λ")
        a.set_title(f"Target fill {int(tgt*100)}% (textbook: {an/100:.1f} days)", fontsize=9)
        a.grid(False)
        for i in range(g.shape[0]):
            for j in range(g.shape[1]):
                v = g.values[i, j] / 100
                txt = "n/f" if np.isnan(v) else f"{v:.0f}"
                a.text(j, i, txt, ha="center", va="center", fontsize=8,
                       color="white" if (not np.isnan(v) and v > 0.55 * vmax) else INK)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label("Required safety stock (days of demand)"); cb.outline.set_visible(False)
    save(fig, "fig3_safety_stock")


LEV4 = [("M1", None, "M1 static buffer"), ("M2", 0, "M2 reactive, no warning"),
        ("M2", 7, "M2 reactive, 7-day warning"), ("M3", None, "M3 backup supplier")]
C4 = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"]


def lever_rows(sw, lev, w):
    g = sw[sw.lever == lev]
    return g if w is None else g[g.w == w]


def fig_levers():
    sw = pd.read_csv(f"{R}/E3_sweep.csv")
    fig, ax = plt.subplots(1, 2, figsize=(7.8, 3.1))
    base = sw[(sw.lam == 2) & (sw.D == 30)]
    for i, (lev, w, lab) in enumerate(LEV4):
        g = lever_rows(base, lev, w)
        # cost-fill Pareto front
        g = g.sort_values("cost"); front = []; best = -1
        for _, r in g.iterrows():
            if r.fill > best:
                front.append(r); best = r.fill
        fr = pd.DataFrame(front)
        ax[0].plot(fr.fill * 100, fr.cost / 1e6, "-o", ms=3, lw=2, color=C4[i], label=lab)
    ax[0].set_xlim(98, 100); ax[0].set_ylim(0.8, 3.0)
    ax[0].set_xlabel("Fill rate (%)"); ax[0].set_ylabel("Annual cost (million MU)")
    ax[0].set_title("Cost-service fronts, λ = 2/yr, D = 30 days", fontsize=9)
    ax[0].legend(fontsize=7, loc="upper left")
    cells = [(4, 15), (2, 30), (1, 60), (0.5, 120)]
    labels = ["4 × 15 d", "2 × 30 d", "1 × 60 d", "0.5 × 120 d"]
    ax[1].tick_params(axis="x", labelsize=7.5)
    x = np.arange(4); bw = 0.2
    for i, (lev, w, lab) in enumerate(LEV4):
        vals = []
        for lam, D in cells:
            g = lever_rows(sw[(sw.lam == lam) & (sw.D == D)], lev, w)
            ok = g[g.fill >= 0.95]
            vals.append(ok.cost.min() / 1e6 if len(ok) else np.nan)
        ax[1].bar(x + (i - 1.5) * bw, vals, bw - 0.02, color=C4[i])
        for xi, v in zip(x, vals):
            if np.isnan(v):
                ax[1].text(xi + (i - 1.5) * bw, 0.1, "n/f", ha="center", fontsize=6.5, color=INK, rotation=90)
    ax[1].set_xticks(x); ax[1].set_xticklabels(labels); ax[1].grid(axis="x", visible=False)
    ax[1].set_xlabel("Disruption pattern (equal downtime, 60 days/yr)")
    ax[1].set_ylabel("Min. cost at 95% fill (million MU)")
    save(fig, "fig4_levers")


def fig_tornado():
    d = pd.read_csv(f"{R}/E4_sensitivity.csv")
    base = d[d.factor == "base"].iloc[0]
    col = "best_M1"
    rows = []
    for f, g in d[~d.factor.isin(["base", "premium"])].groupby("factor"):
        lo = g[g.level == "low"].iloc[0]; hi = g[g.level == "high"].iloc[0]
        rows.append((f, lo[col], hi[col], lo.value, hi.value))
    rows.sort(key=lambda r: abs(r[2] - r[1]))
    names = {"L": "Lead time L", "sd_L": "Lead time sd", "cv_d": "Demand CV", "p": "Backorder penalty p",
             "h_rate": "Holding rate", "K": "Order cost K", "D": "Disruption length D",
             "lam": "Disruption rate λ", "premium": "Backup premium"}
    fig, ax = plt.subplots(figsize=(6, 3.4))
    b = base[col] / 1e6
    for i, (f, lo, hi, vlo, vhi) in enumerate(rows):
        ax.barh(i, lo / 1e6 - b, left=b, color=C[0], height=0.6)
        ax.barh(i, hi / 1e6 - b, left=b, color=C[1], height=0.6)
        ax.text(min(lo, hi) / 1e6 - 0.02 * b, i, f"{vlo:g}" if lo < hi else f"{vhi:g}", ha="right", va="center", fontsize=7, color=INK)
        ax.text(max(lo, hi) / 1e6 + 0.02 * b, i, f"{vhi:g}" if hi > lo else f"{vlo:g}", ha="left", va="center", fontsize=7, color=INK)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([names[r[0]] for r in rows])
    ax.axvline(b, color=INK, lw=1)
    ax.set_xlabel("Min. annual cost at 95% fill, static buffer (million MU)")
    ax.grid(axis="y", visible=False)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=C[0], label="Low value"), Patch(color=C[1], label="High value")],
              loc="lower right", fontsize=8)
    save(fig, "fig5_tornado")


if __name__ == "__main__":
    for f in [fig_validation, fig_policies, fig_heatmap, fig_levers, fig_tornado]:
        try:
            f(); print("ok", f.__name__)
        except FileNotFoundError as e:
            print("skip", f.__name__, e)
