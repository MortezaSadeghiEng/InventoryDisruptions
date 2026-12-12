"""Scenario generator with separate random streams (common random numbers).

Each stream is seeded from (seed, stream_id), so the same replication sees the
same demand, lead times, disruptions and surges under every policy and lever.
"""
import numpy as np

STREAM = dict(demand=1, lead=2, backup=3, disrupt=4, surge=5)


def _rng(seed, name):
    return np.random.default_rng([seed, STREAM[name]])


def gamma_draw(rng, mean, cv, size):
    if cv <= 0:
        return np.full(size, mean)
    shape = 1.0 / cv ** 2
    return rng.gamma(shape, mean / shape, size)


def make_scenario(cfg, kind, seed=12345):
    """Return dict of [R, T] arrays for scenario `kind`.

    kind in {"S0", "S1", "S2", "S3", "S3c"}.
    """
    R = cfg["R"]
    T = cfg["warmup"] + 365 * cfg["years"]
    mu, cv = cfg["mu_d"], cfg["cv_d"]

    base_d = gamma_draw(_rng(seed, "demand"), mu, cv, (R, T))
    lt = np.maximum(1, np.rint(gamma_draw(_rng(seed, "lead"), cfg["L"],
                                          cfg["sd_L"] / cfg["L"], (R, T)))).astype(np.int64)
    ltb = np.maximum(1, np.rint(gamma_draw(_rng(seed, "backup"), cfg["L_b"],
                                           cfg["sd_Lb"] / cfg["L_b"], (R, T)))).astype(np.int64)

    off = np.zeros((R, T), dtype=bool)
    onsets = [[] for _ in range(R)]   # list of (onset, end) per replication
    if kind in ("S1", "S3", "S3c") and cfg["lam"] > 0:
        rng = _rng(seed, "disrupt")
        for r in range(R):
            t = 0.0
            while True:
                t += rng.exponential(365.0 / cfg["lam"])
                if t >= T:
                    break
                dur = max(1, int(round(gamma_draw(rng, cfg["D"], cfg["cv_off"], 1)[0])))
                a = int(t)
                b = min(T, a + dur)
                off[r, a:b] = True
                onsets[r].append((a, b))
                t = b

    mult = np.ones((R, T))
    if kind in ("S2", "S3") and cfg["lam_s"] > 0:
        rng = _rng(seed, "surge")
        for r in range(R):
            t = 0.0
            while True:
                t += rng.exponential(365.0 / cfg["lam_s"])
                if t >= T:
                    break
                a = int(t)
                mult[r, a:a + cfg["Ts"]] *= (1 + cfg["m"])
    if kind == "S3c":
        for r in range(R):
            for a, b in onsets[r]:
                mult[r, a:a + cfg["Ts"]] *= (1 + cfg["m"])

    return dict(demand=base_d * mult, lt=lt, ltb=ltb, off=off,
                onsets=onsets, T=T, R=R, kind=kind)


def warning_mask(scn, w):
    """Days on which lever M2 is active: from onset - w until recovery."""
    R, T = scn["R"], scn["T"]
    mask = np.zeros((R, T), dtype=bool)
    for r in range(R):
        for a, b in scn["onsets"][r]:
            mask[r, max(0, a - w):b] = True
    return mask
