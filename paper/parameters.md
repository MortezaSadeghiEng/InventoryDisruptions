# Paper 1: Simulation Parameters, Scenarios, and Experimental Design

Every number below is a modelling **assumption**. Costs are in generic monetary units (MU), so no company data is implied. The "Basis" column says where each value comes from: a reference in references.md [n], a standard textbook convention, or a plain modelling choice that is then covered by the sensitivity analysis.

*Updated 2026-10-25 to match the implemented code (`paper1_sim`): the M2 lever is now advance warning, the backup supplier has unlimited capacity only, there are 300 replications, the k grid runs from 0 to 12, and an equal-downtime series has been added.*

## 1. Item and base case

The item is a generic mining consumable, such as grinding media, measured in units. It is used continuously and supplied by sea from one overseas supplier.

| Symbol | Meaning | Base value | Sensitivity range | Basis |
|---|---|---|---|---|
| μ_D | mean daily demand | 100 units/day | fixed (scale) | normalisation |
| CV_D | coefficient of variation of daily demand | 0.3 (gamma distributed) | 0.1 to 0.5 | modelling choice; continuous use with moderate variation |
| L | mean lead time, main supplier | 45 days (gamma, rounded to days) | 30 to 75 | long sea-freight lead times reported for mining [32]; `[TODO: one more source on transit times]` |
| σ_L | lead time standard deviation (recurrent risk only) | 7 days | 3 to 14 | modelling choice; kept separate from disruptions [10] |
| c | unit purchase cost | 1,000 MU | fixed | normalisation |
| h | holding cost | 25% of c per year (0.685 MU/unit/day) | 15% to 35% | textbook range [1] |
| K | fixed cost per order (admin, freight booking) | 20,000 MU | 5,000 to 50,000 | modelling choice |
| p | backorder penalty (stands in for lost production) | 50 MU/unit/day | 10 to 200 | high shortage cost for critical items [29]; covered by sensitivity |
| Horizon | simulated length per replication | 1 year warm-up + 10 years | fixed | [33] |
| R | replications | 300 | fixed | pilot with 100 gave fill-rate CI half-widths up to 0.9 pp |

### Analytical baseline (no disruptions)

- Standard deviation of lead time demand: σ_LTD = sqrt(L·σ_D² + μ_D²·σ_L²) = sqrt(45·900 + 10,000·49) ≈ **728 units**. Demand variance alone would give only ≈ 201 units, so recurrent lead time variability already dominates.
- EOQ: Q* = sqrt(2·36,500·20,000 / 250) ≈ **2,417 units** (about 24 days of demand).

| Safety factor k | Safety stock (units) | Days of cover | Cycle service level | Fill rate (s, Q) |
|---|---|---|---|---|
| 0 | 0 | 0.0 | 50.0% | 88.0% |
| 0.5 | 364 | 3.6 | 69.1% | 94.0% |
| 1.0 | 728 | 7.3 | 84.1% | 97.5% |
| 1.645 | 1,198 | 12.0 | 95.0% | 99.4% |
| 2.0 | 1,457 | 14.6 | 97.7% | 99.7% |
| 3.0 | 2,185 | 21.9 | 99.9% | 99.99% |

Target fill rate 95%: k ≈ 0.61 (safety stock ≈ 444). Target fill rate 99%: k ≈ 1.45 (safety stock ≈ 1,053).
A single 30-day supply stoppage withholds about 3,000 units, which is roughly 2.5 times the safety stock at a 95% cycle service level.

## 2. Ordering policies

| Policy | Rule | Parameter setting |
|---|---|---|
| (s, Q) | When the inventory position falls to s or below, order the smallest multiple of Q that lifts it above s | s = μ_D·L + k·σ_LTD; Q = Q* |
| (s, S) | When the inventory position falls to s or below, order up to S | same s; S = s + Q* |
| (R, S) | Every R days, order up to S | R = 24 days (≈ Q*/μ_D); S = μ_D·(L+R) + k·σ_(L+R) |

Inventory position = net inventory + in transit + held orders (placed during an outage, not yet shipped).

## 3. Scenario generator

Separate seeded random streams are used for demand, main lead time, backup lead time, outages, and surges, so common random numbers apply across policies and levers [34].

| Scenario | Mechanism | Base values | Experimental range |
|---|---|---|---|
| S0 Baseline | demand and lead time noise only | as in Section 1 | none |
| S1 Supplier disruption | Poisson outage onsets at rate λ per year; supplier is OFF for a gamma duration with mean D and CV 0.5 ([8]); orders placed while OFF are held and ship together at recovery; shipments already in transit are unaffected | λ = 2/yr, D = 30 days | λ ∈ {0.5, 1, 2, 4} × D ∈ {15, 30, 60, 90}; equal-downtime series (λ, D) ∈ {(4, 15), (2, 30), (1, 60), (0.5, 120)} |
| S2 Demand surge | Poisson onsets at rate λ_s per year; demand × (1+m) for T_s days | λ_s = 1/yr, m = 0.6, T_s = 30 days | base values only in the current runs |
| S3 Combined, independent | S1 and S2 together, independently | base values | base values |
| S3c Combined, compound | a surge starts at every outage onset ([23]) | base values | base values |

## 4. Mitigation levers (RQ3, on the (s, Q) policy)

| Lever | Description | Parameters |
|---|---|---|
| M0 None | k from the textbook formula for 95% fill (k ≈ 0.61) | none |
| M1 Static buffer | larger k held at all times | k from 0 to 12 in steps of 0.25 |
| M2 Advance-warning reorder point | from w days before an outage starts until recovery, s is raised by Δ = f·μ_D·D [13] | w ∈ {0, 7, 14} days; f ∈ {0.5, 1.0}; k from 0 to 8 in steps of 0.5 |
| M3 Backup supplier (contingent rerouting) | every order placed during an outage goes to a backup supplier [9, 24] | L_b = 10 days (σ = 2); premium 30% (sensitivity 10% to 60%); unlimited capacity (a limitation); k from 0 to 8 in steps of 0.5 |

Comparison rule: minimum annual cost subject to fill ≥ 95% (and 99%), each lever at its own best parameters.
Expected pattern to test, from [9]: M1 should be preferred when disruptions are frequent and short, and M3 when they are rare and long, at equal downtime.

## 5. Performance measures

- Annual cost: holding, ordering, backorder penalty, and backup premium (purchase cost at the normal price is excluded, since it is the same for all policies).
- Fill rate: the share of demand met from stock.
- Cycle service level: the share of order receipts at which no backorder is outstanding just before the receipt.
- Stockout days per year, maximum backlog, and average on-hand stock.
- Recovery time: days from the end of an outage until the backlog is cleared [16].

## 6. Experimental design (as implemented)

| Experiment | Purpose | Factors | Variants × replications |
|---|---|---|---|
| E0 | validation | 3 policies × k ∈ {0, 0.5, 1, 1.645, 2, 3}, S0 | 18 × 300 |
| E1 | RQ1 | 3 policies × 49 k levels × {S0, S1, S2, S3, S3c} | 735 × 300 |
| E2 | RQ2 | 3 policies × 49 k levels × 18 (λ, D) cells plus the λ = 0 cell | 2,793 × 300 |
| E3 | RQ3 | 168 lever variants × 17 (λ, D) cells | 2,856 × 300 |
| E4 | sensitivity | one factor at a time, low and high values of L, σ_L, CV_D, p, h, K, D, λ, premium | 19 settings × 168 variants × 300 |

## 7. Implementation notes

- Python 3 (numpy, pandas, scipy, matplotlib). The daily loop is vectorised over variants × replications, and scheduled arrivals are held in a ring buffer.
- `simulation/sim/config.py` holds the base parameters. `experiments.py E0 E1 E2 E3 E4` writes `results/*.csv`, and `make_figures.py` draws every figure from those CSV files.
- Runtime: E0 takes about 1 s, E1 about 40 s, and each E2 cell about 8 s on a 2-core machine.
