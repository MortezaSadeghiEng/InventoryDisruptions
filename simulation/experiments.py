"""Experiments E0-E4 for Paper 1. Usage: python experiments.py E0 [E1 ...]

Results are written to results/*.csv. All figures are drawn from these files
by make_figures.py.
"""
import copy
import sys
import time
import numpy as np
import pandas as pd
from scipy.optimize import brentq

from sim.config import BASE
from sim.scenarios import make_scenario, warning_mask
from sim.engine import simulate, summarize
from sim.policies import policy_params
from sim.analytic import sQ_metrics, sigma_ltd, G1, eoq

OUT = "results"
POLS = ["sQ", "sS", "RS"]
KGRID = np.round(np.arange(0, 12.01, 0.25), 2)
KGRID_C = np.round(np.arange(0, 8.01, 0.5), 2)   # coarser grid for levers
LAM_GRID = [0.5, 1, 2, 4]
D_GRID = [15, 30, 60, 90]
EQUAL_UPTIME = [(4, 15), (2, 30), (1, 60), (0.5, 120)]   # lambda*D = 60 days/yr
TARGETS = [0.95, 0.99]


def cfg_with(**kw):
    c = copy.deepcopy(BASE)
    c.update(kw)
    return c


def run_variants(cfg, kind, variants, masks_w=None, tags=None, seed=12345):
    scn = make_scenario(cfg, kind, seed=seed)
    masks = {f"w{w}": warning_mask(scn, w) for w in (masks_w or [])}
    res = simulate(cfg, scn, variants, masks)
    rows = []
    for v, r, tg in zip(variants, res, tags or [{}] * len(variants)):
        row = summarize(r)
        row.update({k: v[k] for k in ("pol", "k") if k in v})
        row["ss"] = (v["s"] - cfg["mu_d"] * cfg["L"]) if v["pol"] != "RS" else \
            (v["S"] - cfg["mu_d"] * (cfg["L"] + cfg["review_R"]))
        row["scenario"] = kind
        row.update(tg)
        rows.append(row)
    return pd.DataFrame(rows)


def analytic_k(cfg, pol, target):
    """Safety factor that meets a target fill rate by the textbook formula."""
    mu, sd = cfg["mu_d"], cfg["mu_d"] * cfg["cv_d"]
    if pol in ("sQ", "sS"):
        sig = sigma_ltd(mu, sd, cfg["L"], cfg["sd_L"]); lot = eoq(cfg)
    else:
        sig = sigma_ltd(mu, sd, cfg["L"] + cfg["review_R"], cfg["sd_L"]); lot = mu * cfg["review_R"]
    k = brentq(lambda k: 1 - sig * G1(k) / lot - target, -4, 10)
    return k, k * sig


def required_k(df, target):
    """Smallest k (linear interpolation on the k grid) whose mean fill >= target."""
    d = df.sort_values("k")
    ks, fs = d["k"].values, d["fill"].values
    ok = np.where(fs >= target)[0]
    if len(ok) == 0:
        return np.nan
    i = ok[0]
    if i == 0:
        return ks[0]
    k0, k1, f0, f1 = ks[i - 1], ks[i], fs[i - 1], fs[i]
    return k0 + (target - f0) * (k1 - k0) / (f1 - f0) if f1 > f0 else k1


# ---------------------------------------------------------------- E0
def E0():
    cfg = cfg_with()
    ks = [0, 0.5, 1, 1.645, 2, 3]
    vs = [policy_params(cfg, p, k) for p in POLS for k in ks]
    df = run_variants(cfg, "S0", vs)
    an = pd.DataFrame([sQ_metrics(cfg, k) for k in ks]).add_prefix("an_")
    an["k"] = ks
    df = df.merge(an, on="k", how="left")
    df.loc[df.pol != "sQ", [c for c in df.columns if c.startswith("an_")]] = np.nan
    df.to_csv(f"{OUT}/E0_validation.csv", index=False)
    return df


# ---------------------------------------------------------------- E1 / E2 core
def k_sweep(cfg, kind, pols=POLS, kgrid=KGRID, tag=None):
    vs = [policy_params(cfg, p, k) for p in pols for k in kgrid]
    return run_variants(cfg, kind, vs, tags=[tag or {}] * len(vs))


def E1():
    cfg = cfg_with()
    frames = []
    for kind in ["S0", "S1", "S2", "S3", "S3c"]:
        frames.append(k_sweep(cfg, kind))
    df = pd.concat(frames)
    df.to_csv(f"{OUT}/E1_sweep.csv", index=False)
    rows = []
    for (kind, pol), g in df.groupby(["scenario", "pol"]):
        # fixed k = 1.645 is not on the grid; interpolate metrics linearly
        def interp(col, k):
            return np.interp(k, g["k"], g[col])
        r = dict(scenario=kind, pol=pol)
        for col in ["fill", "cost", "on_hand", "so_days", "csl", "back", "hold", "order"]:
            r[f"fixed_{col}"] = interp(col, 1.645)
        kreq = required_k(g, 0.95)
        r["k95"] = kreq
        for col in ["cost", "on_hand", "so_days", "ss"]:
            r[f"t95_{col}"] = interp(col, kreq) if not np.isnan(kreq) else np.nan
        # cost-minimal k subject to fill >= 95% (the comparison used for RQ1)
        ok = g[g["fill"] >= 0.95]
        if len(ok):
            b = ok.loc[ok["cost"].idxmin()]
            for col in ["k", "fill", "cost", "cost_hw", "on_hand", "so_days", "ss",
                        "hold", "back", "order"]:
                r[f"best_{col}"] = b[col]
        rows.append(r)
    summ = pd.DataFrame(rows)
    summ.to_csv(f"{OUT}/E1_summary.csv", index=False)
    return summ


def E2():
    frames = []
    cells = [(0, 0)] + [(l, d) for l in LAM_GRID for d in D_GRID] + \
            [c for c in EQUAL_UPTIME if c not in [(l, d) for l in LAM_GRID for d in D_GRID]]
    for lam, D in cells:
        t0 = time.time()
        cfg = cfg_with(lam=lam, D=D if D else 30)
        kind = "S0" if lam == 0 else "S1"
        frames.append(k_sweep(cfg, kind, tag=dict(lam=lam, D=D)))
        print(f"E2 cell lam={lam} D={D} {time.time()-t0:.1f}s", flush=True)
    df = pd.concat(frames)
    df.to_csv(f"{OUT}/E2_sweep.csv", index=False)
    rows = []
    cfg = cfg_with()
    for (lam, D, pol), g in df.groupby(["lam", "D", "pol"]):
        for tgt in TARGETS:
            kreq = required_k(g, tgt)
            ka, ssa = analytic_k(cfg, pol, tgt)
            ss_req = np.interp(kreq, g["k"], g["ss"]) if not np.isnan(kreq) else np.nan
            rows.append(dict(lam=lam, D=D, pol=pol, target=tgt, k_req=kreq,
                             ss_req=ss_req, ss_analytic=ssa,
                             ratio=ss_req / ssa if ssa > 0 else np.nan,
                             cost_at_req=np.interp(kreq, g["k"], g["cost"]) if not np.isnan(kreq) else np.nan,
                             uptime=1 - lam * D / 365 / (1 + lam * D / 365)))
    summ = pd.DataFrame(rows)
    summ.to_csv(f"{OUT}/E2_summary.csv", index=False)
    return summ


# ---------------------------------------------------------------- E3
def lever_variants(cfg):
    """Variants for levers M1 (static buffer), M2 (reactive), M3 (backup), all on (s, Q)."""
    vs, tags = [], []
    for k in KGRID:
        vs.append(policy_params(cfg, "sQ", k)); tags.append(dict(lever="M1", w=np.nan, f=np.nan))
    for w in (0, 7, 14):
        for f in (0.5, 1.0):
            for k in KGRID_C:
                v = policy_params(cfg, "sQ", k)
                v.update(delta=f * cfg["mu_d"] * cfg["D"], mask=f"w{w}")
                vs.append(v); tags.append(dict(lever="M2", w=w, f=f))
    for k in KGRID_C:
        v = policy_params(cfg, "sQ", k); v["backup"] = True
        vs.append(v); tags.append(dict(lever="M3", w=np.nan, f=np.nan))
    return vs, tags


def E3(cells=None, name="E3"):
    frames = []
    cells = cells or ([(l, d) for l in LAM_GRID for d in D_GRID] +
                      [c for c in EQUAL_UPTIME if c[1] not in D_GRID])
    for lam, D in cells:
        t0 = time.time()
        cfg = cfg_with(lam=lam, D=D)
        vs, tags = lever_variants(cfg)
        for t in tags:
            t.update(lam=lam, D=D)
        frames.append(run_variants(cfg, "S1", vs, masks_w=(0, 7, 14), tags=tags))
        print(f"{name} cell lam={lam} D={D} {time.time()-t0:.1f}s", flush=True)
    df = pd.concat(frames)
    df.to_csv(f"{OUT}/{name}_sweep.csv", index=False)
    return lever_summary(df, name)


def lever_summary(df, name):
    rows = []
    for (lam, D, lever), g in df.groupby(["lam", "D", "lever"]):
        for tgt in TARGETS:
            ok = g[g["fill"] >= tgt]
            if len(ok) == 0:
                rows.append(dict(lam=lam, D=D, lever=lever, target=tgt, feasible=False))
                continue
            b = ok.loc[ok["cost"].idxmin()]
            rows.append(dict(lam=lam, D=D, lever=lever, target=tgt, feasible=True,
                             cost=b["cost"], cost_hw=b["cost_hw"], fill=b["fill"],
                             k=b["k"], w=b["w"], f=b["f"], on_hand=b["on_hand"],
                             premium=b["premium"], so_days=b["so_days"]))
    summ = pd.DataFrame(rows)
    summ.to_csv(f"{OUT}/{name}_summary.csv", index=False)
    return summ


# ---------------------------------------------------------------- E4
SENS = dict(L=(30, 75), sd_L=(3, 14), cv_d=(0.1, 0.5), p=(10, 200), h_rate=(0.15, 0.35),
            K=(5000, 50000), D=(15, 60), lam=(1, 4), premium=(0.10, 0.60))


def E4():
    rows = []
    settings = [("base", None, None)] + [(f, lvl, v) for f, vals in SENS.items()
                                         for lvl, v in zip(("low", "high"), vals)]
    for factor, lvl, val in settings:
        t0 = time.time()
        cfg = cfg_with() if factor == "base" else cfg_with(**{factor: val})
        vs, tags = lever_variants(cfg)
        df = run_variants(cfg, "S1", vs, masks_w=(0, 7, 14), tags=tags)
        df["lam"], df["D"] = cfg["lam"], cfg["D"]
        # classical policy (k for 95% fill in the no-disruption formula)
        ka, ssa = analytic_k(cfg, "sQ", 0.95)
        m1 = df[df.lever == "M1"].sort_values("k")
        r = dict(factor=factor, level=lvl, value=val,
                 classical_fill=np.interp(ka, m1["k"], m1["fill"]),
                 classical_cost=np.interp(ka, m1["k"], m1["cost"]),
                 ss_analytic=ssa)
        kreq = required_k(m1, 0.95)
        r["ss_req"] = np.interp(kreq, m1["k"], m1["ss"]) if not np.isnan(kreq) else np.nan
        for lever, g in df.groupby("lever"):
            ok = g[g["fill"] >= 0.95]
            r[f"best_{lever}"] = ok["cost"].min() if len(ok) else np.nan
        rows.append(r)
        print(f"E4 {factor} {lvl} {time.time()-t0:.1f}s", flush=True)
    out = pd.DataFrame(rows)
    out.to_csv(f"{OUT}/E4_sensitivity.csv", index=False)
    return out


if __name__ == "__main__":
    import os
    os.makedirs(OUT, exist_ok=True)
    for name in sys.argv[1:]:
        t0 = time.time()
        globals()[name]()
        print(f"{name} done in {time.time()-t0:.0f}s", flush=True)
