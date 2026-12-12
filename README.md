# Inventory Strategy Against Supply Disruptions

Master thesis work by Morteza Sadeghi on inventory management for critical mining consumables under supply disruptions.

It starts from the paper *Designing a Robust Inventory Strategy Against Supply Disruptions: A Simulation Study of Ordering Policies and Safety Stock for Critical Mining Consumables* (manuscript draft 1, 2026-10-25). The paper simulates a single item, supplied by sea, under supplier outages and demand surges. It compares the (s, Q), (s, S) and (R, S) ordering policies, measures how far the textbook safety stock falls short, and compares three ways to reduce the risk: a larger static buffer, an advance-warning reorder point, and a backup supplier. All data are synthetic.

## Repository layout

| Folder | What is in it |
|---|---|
| [`paper/`](paper/) | The paper: manuscript (English and Persian), outline, parameter table, reference list, and the PDF build scripts. |
| [`paper/drafts/`](paper/drafts/) | Earlier section drafts (literature review, methodology, results) written before the full manuscript. |
| [`simulation/`](simulation/) | Python Monte Carlo simulation behind the paper's results: the `sim` package, experiments E0 to E4, and figure script. See [`simulation/README.md`](simulation/README.md). |
| [`simulation/results/`](simulation/results/) | Summary CSV files from experiments E0 to E4. Every number in the paper traces back to these. |
| [`system_dynamics/`](system_dynamics/) | Vensim system dynamics model of the same problem, used to explain the mechanism behind the paper's results, plus its diagrams. See [`system_dynamics/README.md`](system_dynamics/README.md). |

Thesis chapters will go in a separate `thesis/` folder once drafting starts.

## Where to start

1. `paper/manuscript_v1.md` for the full argument and results.
2. `paper/parameters.md` for every model parameter, scenario and performance measure.
3. `simulation/README.md` to reproduce the results.
4. `system_dynamics/README.md` for the Vensim model.

## Reproducing the results

```
cd simulation
python experiments.py E0 E1 E2 E3 E4   # writes results/*.csv (about 10 min on 2 cores)
python make_figures.py                 # writes figures/
```

Requires Python 3.10 or later with numpy, scipy, pandas and matplotlib.
