"""Daily-step inventory simulation, vectorised over (variant x replication).

Event order within a day t:
  1. receive shipments due on day t
  2. if the main supplier recovers on day t, release orders held during OFF
  3. demand occurs; unmet demand is backordered
  4. review: the policy places an order based on the inventory position
     IP = net inventory + on order (in transit) + held (placed, not yet shipped)
  5. route the order: main supplier if ON; otherwise held, or sent to the
     backup supplier when lever M3 is active

Policies: 0 = (s, Q) with multiples of Q, 1 = (s, S), 2 = (R, S).
"""
import numpy as np

POL = {"sQ": 0, "sS": 1, "RS": 2}


def simulate(cfg, scn, variants, masks=None):
    """Run all variants on the same scenario (common random numbers).

    variants: list of dicts with keys
        pol ("sQ"/"sS"/"RS"), s, Q, S, delta (M2 boost, units, default 0),
        mask (key in `masks` for M2 activity, default None), backup (bool)
    Returns list of per-variant dicts of metrics, each with per-replication arrays.
    """
    R, T = scn["R"], scn["T"]
    V = len(variants)
    B = V * R
    W = cfg["warmup"]
    h = cfg["h_rate"] * cfg["c"] / 365.0
    p, K = cfg["p"], cfg["K"]
    prem = cfg["premium"] * cfg["c"]
    revR = cfg["review_R"]
    masks = masks or {}

    pol = np.repeat([POL[v["pol"]] for v in variants], R)
    s = np.repeat([float(v.get("s", 0)) for v in variants], R)
    Q = np.repeat([float(v.get("Q", 1)) for v in variants], R)
    S = np.repeat([float(v.get("S", 0)) for v in variants], R)
    delta = np.repeat([float(v.get("delta", 0)) for v in variants], R)
    backup = np.repeat([bool(v.get("backup", False)) for v in variants], R)
    mkeys = [v.get("mask") for v in variants]

    # boost[b, t] is evaluated lazily from masks per variant
    mask_rows = {}
    for key in set(k for k in mkeys if k is not None):
        mask_rows[key] = masks[key]

    is_sQ, is_sS, is_RS = pol == 0, pol == 1, pol == 2
    rep = np.tile(np.arange(R), V)

    # ring buffer of scheduled arrivals: slot (t + lt) % M
    M = int(max(scn["lt"].max(), scn["ltb"].max())) + 2
    arr = np.zeros((B, M))
    IL = np.where(is_RS, S, s + Q)        # start at a high stock level
    onorder = np.zeros(B)
    held = np.zeros(B)
    bidx = np.arange(B)

    # accumulators (post warm-up)
    dem_tot = np.zeros(B); short_tot = np.zeros(B)
    hold_c = np.zeros(B); back_c = np.zeros(B); ord_c = np.zeros(B); prem_c = np.zeros(B)
    onhand_sum = np.zeros(B); so_days = np.zeros(B); max_back = np.zeros(B)
    n_arr = np.zeros(B); n_arr_ok = np.zeros(B)
    n_orders = np.zeros(B)
    rec_days = np.zeros(B); rec_events = np.zeros(B)
    rec_active = np.zeros(B, dtype=bool); rec_count = np.zeros(B)

    off_prev = np.zeros(B, dtype=bool)
    for t in range(T):
        post = t >= W
        # 1. receive
        a = arr[:, t % M].copy()
        arr[:, t % M] = 0.0
        got = a > 0
        if post:
            n_arr += got
            n_arr_ok += got & (IL >= 0)
        IL = IL + a
        onorder -= a

        off = np.tile(scn["off"][:, t], V)
        # 2. recovery: release held orders
        recov = off_prev & ~off
        if recov.any():
            rel = recov & (held > 0)
            if rel.any():
                lt = np.tile(scn["lt"][:, t], V)
                idx = bidx[rel]
                np.add.at(arr, (idx, (t + lt[rel]) % M), held[rel])
                onorder[rel] += held[rel]
                held[rel] = 0.0
            if post:
                start = recov & (IL < 0)
                rec_active |= start
        off_prev = off

        # 3. demand
        d = np.tile(scn["demand"][:, t], V)
        short = np.maximum(0.0, d - np.maximum(IL, 0.0))
        IL = IL - d

        # 4. review
        IP = IL + onorder + held
        if mask_rows:
            boost = np.zeros(B)
            for vi, key in enumerate(mkeys):
                if key is not None:
                    sl = slice(vi * R, (vi + 1) * R)
                    boost[sl] = mask_rows[key][:, t] * delta[sl]
        else:
            boost = 0.0
        s_eff = s + boost
        S_eff = S + boost
        q = np.zeros(B)
        trig = is_sQ & (IP <= s_eff)
        if trig.any():
            n = np.floor((s_eff[trig] - IP[trig]) / Q[trig]) + 1
            q[trig] = n * Q[trig]
        trig = is_sS & (IP <= s_eff)
        q[trig] = (S_eff - IP)[trig]
        if t % revR == 0:
            trig = is_RS
            q[trig] = np.maximum(0.0, (S_eff - IP)[trig])
        placed = q > 0

        # 5. route
        if placed.any():
            to_main = placed & ~off
            to_backup = placed & off & backup
            to_hold = placed & off & ~backup
            if to_main.any():
                lt = np.tile(scn["lt"][:, t], V)
                np.add.at(arr, (bidx[to_main], (t + lt[to_main]) % M), q[to_main])
                onorder[to_main] += q[to_main]
            if to_backup.any():
                ltb = np.tile(scn["ltb"][:, t], V)
                np.add.at(arr, (bidx[to_backup], (t + ltb[to_backup]) % M), q[to_backup])
                onorder[to_backup] += q[to_backup]
                if post:
                    prem_c[to_backup] += prem * q[to_backup]
            held[to_hold] += q[to_hold]
            if post:
                ord_c[placed] += K
                n_orders += placed

        # metrics
        if post:
            dem_tot += d
            short_tot += short
            pos = np.maximum(IL, 0.0)
            neg = np.maximum(-IL, 0.0)
            hold_c += h * pos
            back_c += p * neg
            onhand_sum += pos
            so_days += IL < 0
            np.maximum(max_back, neg, out=max_back)
            # recovery time: days after supplier recovery until backlog cleared
            if rec_active.any():
                done = rec_active & (IL >= 0)
                rec_count[rec_active] += 1
                rec_days[done] += rec_count[done]
                rec_events[done] += 1
                rec_count[done] = 0
                rec_active &= ~done

    yrs = cfg["years"]
    out = []
    for vi, v in enumerate(variants):
        sl = slice(vi * R, (vi + 1) * R)
        res = dict(
            fill=1 - short_tot[sl] / dem_tot[sl],
            csl=np.divide(n_arr_ok[sl], n_arr[sl], out=np.ones(R), where=n_arr[sl] > 0),
            cost=(hold_c[sl] + back_c[sl] + ord_c[sl] + prem_c[sl]) / yrs,
            hold=hold_c[sl] / yrs, back=back_c[sl] / yrs, order=ord_c[sl] / yrs,
            premium=prem_c[sl] / yrs,
            on_hand=onhand_sum[sl] / (365 * yrs),
            so_days=so_days[sl] / yrs,
            max_back=max_back[sl],
            orders=n_orders[sl] / yrs,
            rec_time=np.divide(rec_days[sl], rec_events[sl], out=np.zeros(R),
                               where=rec_events[sl] > 0),
        )
        out.append(res)
    return out


def summarize(res, name="metric"):
    """Mean and 95% CI half-width for each metric across replications."""
    row = {}
    for k, x in res.items():
        n = len(x)
        m = float(np.mean(x))
        hw = 1.96 * float(np.std(x, ddof=1)) / np.sqrt(n)
        row[k] = m
        row[k + "_hw"] = hw
    return row
