# 4. Results

*Draft 1, 2026-10-25, from the runs in `simulation/results/` (300 replications per configuration). Costs are annual and in millions of MU; ± values are 95% confidence interval half-widths. Figures are in `simulation/figures/`.*

## 4.1 The textbook policy under disruption

We first set the safety factor as a planner would from the textbook fill rate formula, k = 0.61 for a 95% target, and observe what happens when the supply and demand processes depart from the no-disruption assumptions. In scenario S0 the policy delivers a fill rate of 95.3%, close to its target. Two supplier outages per year with a mean length of 30 days (S1) lower the fill rate to 89.1%, raise the number of stockout days from 19 to 42 per year, and almost triple the annual cost, from 1.11 to 2.99 million MU, most of the increase being backorder penalty. A demand surge alone (S2) has a similar effect on service (88.5%), and the compound scenario S3c, in which a surge accompanies every outage, reduces the fill rate to 76.1%. In none of the 19 parameter settings of the sensitivity analysis (Section 5) does the textbook setting reach its 95% target under S1; the achieved fill rate ranges from 78.6% (D = 60 days) to 93.7% (D = 15 days).

## 4.2 Ordering policies (RQ1)

Table 2 compares the three policies on the minimum annual cost that achieves a fill rate of at least 95%, with the safety factor chosen separately for each policy and scenario. The choice of policy matters much less than the scenario. Within each of S0, S1, S3, and S3c, the costs of (s, Q), (s, S), and (R, S) differ by at most 1.2%, and their confidence intervals overlap. The single exception is the demand surge scenario S2, in which (R, S) costs 1.34 ± 0.03 million MU against 1.25 ± 0.02 for (s, Q), a difference of 7%. A periodic policy reacts to a surge only at the next review, up to 24 days later, whereas a continuous review policy places an order as soon as the inventory position reaches the reorder point; under supplier outages this advantage disappears because orders placed during an outage cannot ship regardless of when they are placed. The (s, S) policy performs almost identically to (s, Q), as expected for daily review with continuous demand, where the two differ only by the undershoot below the reorder point.

**Table 2.** Minimum annual cost subject to a fill rate of at least 95% (million MU), with the cost-minimal safety factor k in parentheses.

| Scenario | (s, Q) | (s, S) | (R, S) | Increase over S0, (s, Q) |
|---|---|---|---|---|
| S0 baseline | 0.940 ± 0.004 (1.50) | 0.939 ± 0.005 (1.25) | 0.945 ± 0.005 (1.25) | none |
| S1 outages | 1.581 ± 0.035 (4.00) | 1.579 ± 0.036 (4.00) | 1.571 ± 0.033 (4.00) | +68% |
| S2 surges | 1.248 ± 0.023 (2.75) | 1.256 ± 0.024 (2.75) | 1.339 ± 0.026 (3.25) | +33% |
| S3 independent | 1.749 ± 0.042 (5.00) | 1.749 ± 0.041 (5.00) | 1.768 ± 0.041 (5.25) | +86% |
| S3c compound | 2.048 ± 0.040 (7.00) | 2.038 ± 0.038 (7.00) | 2.030 ± 0.038 (7.00) | +118% |

In every scenario the cost-minimal setting yields a fill rate between 98.5% and 99.1%, well above the 95% constraint, because the backorder penalty of 50 MU per unit per day is large relative to the daily holding cost of 0.68 MU. The cost-minimal safety factor, however, rises from about 1.5 in S0 to 4.0 under outages and to 7.0 in the compound scenario, which corresponds to 11, 29, and 51 days of demand held as safety stock. Fig. 2 shows the same comparison together with the fill rate each policy achieves at k = 1.645, the value that gives a 95% cycle service level in the textbook model: 99.3% in S0, about 95% in S1 and S2, about 90% in S3, and 85% in S3c.

## 4.3 Safety stock required under outages (RQ2)

Fig. 3 reports, for the (s, Q) policy, the safety stock that achieves a 95% and a 99% fill rate as a function of the outage rate λ and mean outage length D. The textbook formula, which ignores outages, prescribes 444 units (4.4 days of demand) for 95% and 1,053 units (10.5 days) for 99%. At the base case of two 30-day outages per year, the simulation requires 1,221 units (12 days) for 95% and 3,312 units (33 days) for 99%, which is 2.7 and 3.1 times the textbook values. The shortfall of the formula depends far more on outage length than on outage frequency. For 15-day outages the required safety stock is 1.05 to 1.6 times the textbook value at 95%, across all four outage rates. For 60-day outages it is 3.2 to 13.9 times the textbook value, and for 90-day outages at two or more outages per year the 95% target cannot be met within the grid, which extends to a safety stock of about 87 days of demand. The (s, S) and (R, S) policies give almost the same ratios (median 2.9 and 2.7 at 95%, against 3.0 for (s, Q)), so the result is a property of the disruption process and not of the policy.

The equal-downtime series isolates the effect of outage length at a fixed expected downtime of 60 days per year. The safety stock required for a 95% fill rate grows from 715 units for four 15-day outages to 1,221 units for two 30-day outages, 3,194 units for one 60-day outage, and 7,443 units for one 120-day outage every two years. A tenfold increase in buffer is therefore needed to protect against the same expected downtime when it arrives in rare, long outages rather than in frequent, short ones. The explanation lies in how a buffer is consumed. Each outage withholds roughly μ_D·D units of supply, and a buffer of size SS covers the first SS units of each shortfall. With a fixed λ·D, total uncovered demand per year is approximately λ·(μ_D·D − SS), so each unit of safety stock reduces the annual shortage by λ units, and its value falls as outages become rarer.

## 4.4 Mitigation levers (RQ3)

Fig. 4 and Table 3 compare the four levers on the (s, Q) policy. At the base case (λ = 2 per year, D = 30 days), the cheapest static buffer (M1) costs 1.58 ± 0.04 million MU and requires k = 4.0, an average on-hand stock of 3,874 units, and an average recovery time of 4.8 days after each outage. The reactive adjustment without warning (M2, w = 0) is slightly more expensive at 1.61 ± 0.04, because the extra quantity ordered at the onset of an outage is held by the supplier, ships with the other held orders at recovery, and arrives after the shortage has already occurred. This result agrees with the observation of Schmitt et al. (2017) that reactive ordering during a disruption adds inventory without improving service. With seven days of warning, the same adjustment (with f = 1.0, so the reorder point rises by the expected outage demand) costs 1.14 ± 0.02 million MU, 28% less than the static buffer, and it achieves this with a base safety factor of 1.5, an average stock of 2,745 units (29% less), and a recovery time of 2.7 days. The extra order is placed while the supplier is still shipping and therefore travels with a normal lead time; because the main supplier's pipeline continues to deliver for about L days after an outage starts, an order shipped shortly before the outage arrives at roughly the moment the gap in deliveries begins. Extending the warning to 14 days does not reduce cost further (1.16 ± 0.02), since the extra stock then arrives earlier and is held longer.

**Table 3.** Minimum annual cost at a fill rate of at least 95% for the equal-downtime series (60 days of outage per year), million MU.

| Outage pattern | M1 static buffer | M2, no warning | M2, 7-day warning | M3 backup supplier |
|---|---|---|---|---|
| 4 × 15 days | 1.093 ± 0.014 | 1.118 ± 0.016 | **1.015 ± 0.007** | 2.607 ± 0.038 |
| 2 × 30 days | 1.581 ± 0.035 | 1.611 ± 0.035 | **1.144 ± 0.021** | 2.561 ± 0.044 |
| 1 × 60 days | 2.797 ± 0.107 | 2.885 ± 0.134 | **1.664 ± 0.106** | 2.625 ± 0.066 |
| 0.5 × 120 days | 6.380 ± 0.499 ¹ | not feasible | 2.751 ± 0.245 | **2.616 ± 0.090** |

¹ Reached only at the largest safety factor in the grid (k = 12), with a fill rate of 96%.

The backup supplier (M3) behaves in the way Tomlin (2006) predicts, relative to the static buffer. Its cost is almost constant across the equal-downtime series, between 2.56 and 2.63 million MU, because the premium it pays, about 1.5 million MU per year, is proportional to the expected downtime, which is the same in all four patterns. The static buffer, in contrast, becomes rapidly more expensive as outages grow longer. M1 is therefore cheaper than M3 for frequent short outages (1.09 against 2.61 for four 15-day outages) and more expensive for rare long ones (6.38 against 2.62 for a 120-day outage every two years), with the crossover between mean lengths of 30 and 60 days. Over the full grid of 17 outage settings, M1 is cheaper than M3 in every cell with D ≤ 30 days. For D ≥ 60 days the comparison also depends on frequency: M3 is cheaper at one outage per year or fewer, whereas at two or four 60-day outages per year the premium paid on the larger downtime (120 or 240 days per year) makes M3 the more expensive option, and for 90-day outages at λ ≥ 2 the static buffer cannot reach 95% at all.

The advance-warning lever is the cheapest option in 16 of the 17 settings. The exception is the 120-day pattern, where M3 is cheaper by 0.14 million MU, a difference smaller than the confidence interval of the M2 estimate (± 0.25). These results depend on two assumptions that favour the levers in different ways. M2 assumes that every outage is announced seven days ahead and that no warning is false, which overstates what a real early-warning capability provides. M3 assumes an unlimited backup capacity but sends every order placed during an outage to the backup supplier at full lot size, which inflates its premium relative to a rule that buys from the backup only what is needed until recovery. Section 6 discusses both.

# 5. Sensitivity Analysis

Fig. 5 shows the minimum annual cost of the static buffer policy (M1) at a fill rate of at least 95% when each parameter is moved, one at a time, to the low and high ends of its range around the base case (λ = 2 per year, D = 30 days). Mean outage length dominates: moving D from 15 to 60 days raises the cost from 1.02 to 2.99 million MU. The backorder penalty (1.10 to 1.98 for p from 10 to 200) and the holding cost rate (1.12 to 1.98 for 15% to 35%) follow, then the fixed ordering cost and the outage rate. Recurrent lead time variability has a small effect (1.57 to 1.63), and the mean lead time and the coefficient of variation of demand change the cost by less than 1%.

The insensitivity to the mean lead time has a direct explanation in the model. Because shipments already in transit are not affected by an outage, the pipeline continues to deliver for L days after an outage begins, and the shortage that follows depends on how long new shipments are blocked, not on how long they take to arrive. The required safety stock is accordingly 1,232 units at L = 30 days and 1,226 units at L = 75 days. The textbook formula, in contrast, scales the buffer with the lead time and ignores the outage. This conclusion would change for transport disruptions that delay goods already in transit, which the base model does not include.

The ranking of the levers is stable across all 19 settings. The advance-warning lever (w = 7 days) is the cheapest in every setting. The backup supplier is more expensive than the static buffer in every setting except a cost premium of 10%, where it costs 1.55 against 1.58 million MU, a difference within the confidence intervals. At a premium of 60% it costs 4.08 million MU. The conclusion that a backup supplier pays off only against long outages therefore holds unless the backup is almost as cheap as the main supplier.

---

**Notes for revision (not part of the text)**
- Check Fig. 2 and Table 2 numbers against `simulation/results/E1_summary.csv` after any rerun.
- Consider adding a variant of M3 that buys only the expected outage demand from the backup, since the current rule inflates the premium. This is a small change in `engine.py`.
- Consider a sensitivity run on M2 with imperfect warning (for example 50% of outages announced), which would make the main managerial result more defensible.
