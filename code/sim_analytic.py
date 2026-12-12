"""Analytical (s, Q) results under normal lead-time demand (textbook baseline)."""
import math
from scipy.stats import norm


def sigma_ltd(mu_d, sd_d, L, sd_L):
    return math.sqrt(L * sd_d ** 2 + mu_d ** 2 * sd_L ** 2)


def eoq(cfg):
    D = 365 * cfg["mu_d"]
    H = cfg["h_rate"] * cfg["c"]
    return math.sqrt(2 * D * cfg["K"] / H)


def G1(x):  # first-order standard normal loss function
    return norm.pdf(x) - x * (1 - norm.cdf(x))


def G2(x):  # second-order standard normal loss function
    return 0.5 * ((x * x + 1) * (1 - norm.cdf(x)) - x * norm.pdf(x))


def sQ_metrics(cfg, k, Q=None):
    mu, sd = cfg["mu_d"], cfg["mu_d"] * cfg["cv_d"]
    sig = sigma_ltd(mu, sd, cfg["L"], cfg["sd_L"])
    Q = Q or eoq(cfg)
    mu_L = mu * cfg["L"]
    s = mu_L + k * sig
    fill = 1 - sig * G1(k) / Q
    csl = norm.cdf(k)
    # average backorder level (Hadley-Whitin style, normal approximation)
    B = sig ** 2 / Q * (G2(k) - G2(k + Q / sig))
    on_hand = Q / 2 + (s - mu_L) + B
    h = cfg["h_rate"] * cfg["c"]
    cost = h * on_hand + cfg["K"] * 365 * mu / Q + cfg["p"] * 365 * B
    return dict(k=k, s=s, Q=Q, sigma_ltd=sig, fill=fill, csl=csl,
                backorders=B, on_hand=on_hand, cost=cost)
