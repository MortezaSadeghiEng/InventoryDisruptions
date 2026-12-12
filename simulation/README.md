# paper1_sim: inventory policies under supply disruption

The simulation code for Paper 1, *Designing a Robust Inventory Strategy Against Supply Disruptions: A Simulation Study of Ordering Policies and Safety Stock for Critical Mining Consumables*.

All data is synthetic. Every parameter is in `sim/config.py` and is documented in `../paper/parameters.md`.

## Requirements
Python 3.10 or later, with numpy, scipy, pandas, and matplotlib.

## Reproduce everything
Run from this folder (`simulation/`):
```
python experiments.py E0 E1 E2 E3 E4   # writes results/*.csv (about 10 min on 2 cores)
python make_figures.py                 # writes figures/*.png and *.pdf
```

## Files
- `sim/config.py`: base-case parameters (300 replications, a 1-year warm-up, then 10 years).
- `sim/scenarios.py`: the scenario generator (S0, S1, S2, S3, S3c), with separate seeded streams for common random numbers.
- `sim/engine.py`: the daily-step simulation, vectorised over variants and replications. It covers the (s, Q), (s, S), and (R, S) policies and the M2 and M3 levers.
- `sim/policies.py`: textbook parameter settings for each policy, given a safety factor k.
- `sim/analytic.py`: textbook (s, Q) formulas used for validation.
- `experiments.py`: experiments E0 (validation), E1 (RQ1), E2 (RQ2), E3 (RQ3), and E4 (sensitivity).
- `make_figures.py`: Figures 1 to 5.

## Experiments
| ID | Question | Output |
|---|---|---|
| E0 | Does the model reproduce the textbook (s, Q) results with no disruptions? | `E0_validation.csv`, Fig. 1, Table 1 |
| E1 | How do the policies compare across the scenarios? | `E1_sweep.csv`, `E1_summary.csv`, Fig. 2, Table 2 |
| E2 | How much safety stock is needed as a function of outage rate and length? | `E2_sweep.csv`, `E2_summary.csv`, Fig. 3 |
| E3 | Which mitigation lever is cheapest at a fill rate of at least 95%? | `E3_sweep.csv`, `E3_summary.csv`, Fig. 4, Table 3 |
| E4 | How sensitive are the results to each parameter, varied one at a time? | `E4_sensitivity.csv`, Fig. 5 |
