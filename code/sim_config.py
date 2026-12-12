"""Base-case parameters for Paper 1 (see parameters.md in the project).

All values are modelling assumptions in generic monetary units (MU).
"""

BASE = dict(
    mu_d=100.0,        # mean daily demand (units/day)
    cv_d=0.3,          # coefficient of variation of daily demand (gamma)
    L=45.0,            # mean main-supplier lead time (days)
    sd_L=7.0,          # lead time std dev, recurrent risk only (days)
    c=1000.0,          # unit purchase cost (MU)
    h_rate=0.25,       # annual holding cost rate (fraction of c)
    K=20000.0,         # fixed cost per order (MU)
    p=50.0,            # backorder penalty (MU per unit per day)
    # supplier disruption (scenario S1)
    lam=2.0,           # disruptions per year
    D=30.0,            # mean OFF duration (days), gamma with CV 0.5
    cv_off=0.5,
    # demand surge (scenario S2)
    lam_s=1.0,         # surges per year
    m=0.6,             # surge size: demand x (1+m)
    Ts=30,             # surge length (days)
    # backup supplier (lever M3)
    L_b=10.0,
    sd_Lb=2.0,
    premium=0.30,      # unit cost premium as fraction of c
    backup_cap=None,   # None = unlimited, else max units per order as fraction of mu_d*... (see engine)
    # simulation control
    warmup=365,
    years=10,
    R=300,             # replications
    review_R=24,       # review period for (R,S)
)


def h_daily(cfg):
    return cfg["h_rate"] * cfg["c"] / 365.0
