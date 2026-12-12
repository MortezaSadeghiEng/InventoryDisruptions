"""Classical parameter settings for the three policies, given a safety factor k."""
import math
from .analytic import sigma_ltd, eoq


def policy_params(cfg, pol, k, extra_ss=0.0):
    mu, sd = cfg["mu_d"], cfg["mu_d"] * cfg["cv_d"]
    Q = eoq(cfg)
    if pol in ("sQ", "sS"):
        sig = sigma_ltd(mu, sd, cfg["L"], cfg["sd_L"])
        s = mu * cfg["L"] + k * sig + extra_ss
        return dict(pol=pol, s=s, Q=Q, S=s + Q, k=k)
    R = cfg["review_R"]
    sig = sigma_ltd(mu, sd, cfg["L"] + R, cfg["sd_L"])
    S = mu * (cfg["L"] + R) + k * sig + extra_ss
    return dict(pol=pol, s=0.0, Q=Q, S=S, k=k)
