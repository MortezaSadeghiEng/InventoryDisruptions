# Paper 1: Detailed Outline

**Working title:** Designing a Robust Inventory Strategy Against Supply Disruptions: A Simulation Study of Ordering Policies and Safety Stock for Critical Mining Consumables

**Target:** about 8,000 to 10,000 words, APA 7. Reference numbers [n] refer to `claude/paper1/references.md`. Simulation settings are in `claude/paper1/parameters.md`.

---

## Abstract (about 200 to 250 words, written last)
Content, in order: the problem (consumables with long overseas lead times and a very high shortage cost); the gap (textbook safety stock rules assume stationary lead times, while disruption models assume stylised policies); what was done (simulation comparing three policies under four scenario families, across N configurations and R replications); two or three key numbers (for example, how much the classical safety stock falls short of the 95% fill-rate target at a disruption rate of λ = 2 per year, and which policy is cheapest at equal service); one sentence of managerial implication.
`[TODO: numbers after experiments]`

## 1. Introduction (about 1,000 words)
- Paragraph 1: the specific problem. Mines run continuously, and many consumables (grinding media, reagents, wear parts) arrive by sea with lead times measured in weeks. A stockout halts or slows processing [27, 29, 32].
- Paragraph 2: the cost of disruptions. Evidence from Hendricks and Singhal [14] (885 announced glitches, no recovery in operating income over two years), plus recent events [18, 22].
- Paragraph 3: why the standard tools fall short. The textbook reorder point treats lead time variation as a stationary random variable [1, 3]. Disruptions are rare and long, so they are not captured by that variance [10]. Early arithmetic for the base case: a single 30-day stoppage removes about 3,000 units of supply, against a classical safety stock of about 1,200 units at a 95% cycle service level (see parameters.md).
- Paragraph 4: the research questions RQ1 to RQ3 (from PROJECT_INSTRUCTIONS.md).
- Paragraph 5: contributions, as a short inline enumeration:
  (1) a side-by-side comparison of three ordering policies used in practice, under supply delays, demand surges, and both together;
  (2) a measured gap between the analytical safety stock and the safety stock that simulation shows is needed, as a function of disruption frequency and duration;
  (3) a comparison of three mitigation levers, with the conditions under which each is preferred, tested against Tomlin's [9] prediction.
- One-line roadmap of the remaining sections.

## 2. Literature Review (about 2,500 to 3,000 words)
Each subsection groups prior work by approach and ends with one sentence stating how this paper differs.

### 2.1 Reorder point policies and safety stock under uncertain lead times
- Standard policies and service measures [1, 2].
- Random lead time: errors in the standard approximation [3], and the counter-intuitive effect of variability below a service threshold [4].
- Simulation comparisons of safety stock methods [5].
- Positioning: these works assume stationary lead time distributions, which leaves out ON/OFF supply.

### 2.2 Analytical models of supply disruption
- Supply that alternates between available and unavailable periods in EOQ models [8], and the broader taxonomy in [7].
- Separating recurrent risk from disruption risk [10].
- Inventory versus backup sourcing: inventory works for frequent short disruptions, sourcing for rare long ones [9]; inventory versus reserve capacity [25]; pooling reverses under disruption [26].
- Positioning: analytical results need stylised assumptions (deterministic demand, one disruption type). Simulation lets the paper relax these and test whether the predictions still hold for policies used in practice.

### 2.3 Resilience and simulation of disruption scenarios
- Definitions and metrics of resilience [16]; the ripple effect versus the bullwhip effect [17, 6].
- Simulation studies: Monte Carlo combined with discrete-event simulation for disruption risk [20]; adaptive ordering, expediting, and the bullwhip they cause [21]; the COVID-19 scenarios [18, 19].
- Demand surge combined with a supply shortfall [23]; the review finding that low-demand industrial items get little attention [22].
- Positioning: most simulation work studies multi-echelon networks or consumer goods. Few studies compare standard single-stage policies, with explicit safety stock targets, in a setting with long lead times and high shortage costs.

### 2.4 Mitigation strategies
- Redundancy versus flexibility [15]; tailoring mitigation to the type of risk [11, 12].
- Warning and recovery capability [13], which motivates the reactive reorder point lever.
- Multiple-supplier and emergency-order models [24].

### 2.5 Inventory management in mining
- Mine supply chain management, with inventory and risk treated as separate research streams [27]; mining risk and resilience [28].
- Characteristics of spare parts and consumables [29, 30]; simulation of spare parts policy and production loss in mines [31]; descriptive evidence of long and uncertain lead times [32].
- Positioning: mining studies focus on spare parts estimation and classification rather than on ordering policy under supplier disruption.

### 2.6 Research gap (one paragraph)
Analytical disruption models predict when inventory or backup sourcing is preferable, but under stylised policies. Safety stock studies assume stationary lead times. Mining studies have not compared ordering policies under disruption. This paper sits where the three meet. Hedge the claim: "to our knowledge".

## 3. Model and Methodology (about 1,800 words)
### 3.1 System description
Single item, single stage: a mine warehouse, a main overseas supplier, and an optional backup supplier. Daily time step. Unmet demand is backordered and incurs a penalty per unit per day, which stands in for lost production.
### 3.2 Ordering policies
(s, Q), (s, S), and (R, S), with notation defined once. Parameters are set from the classical formulas with a safety factor k (Section 3.5).
### 3.3 Scenario generator
Four scenario families: baseline, supplier disruption (ON/OFF supply following [8]), demand surge, and combined. Each is defined in parameters.md. Explain why recurrent and disruption risk are modelled separately [10].
### 3.4 Mitigation levers (RQ3)
(a) a static increase in safety stock; (b) a temporary rise in the reorder point once a disruption is detected, after a detection delay [13]; (c) contingent rerouting to a backup supplier with a shorter lead time and a higher unit cost [9, 24].
### 3.5 Cost model and performance measures
Holding, ordering, backorder, and backup premium costs; fill rate, cycle service level, stockout days, maximum backlog, and recovery time [16].
### 3.6 Experimental design
Factorial design, common random numbers, number of replications, warm-up period, and 95% confidence intervals [33, 34, 35].
### 3.7 Verification and validation
With no disruption, the simulated fill rate and cost must fall within the confidence interval of the analytical (s, Q) values [1, 2]. Report the comparison in a table. This is the main credibility check, because the data are synthetic.

## 4. Results (about 1,800 words)
- 4.1 Validation table: analytical versus simulated values for the baseline case.
- 4.2 RQ1: cost and fill rate by policy for each scenario family (table and grouped bar chart). State whether the ranking of the policies changes under disruption.
- 4.3 RQ2: the safety stock needed for 95% and 99% fill rates as a function of disruption rate and duration (heat map), and the ratio of simulated to analytical safety stock.
- 4.4 RQ3: cost and service trade-off curves (Pareto fronts) for the three levers. Compare with Tomlin's [9] prediction that inventory is better for frequent short disruptions and sourcing for rare long ones.
- Include at least one case where a lever performs badly, for example when the reactive policy over-orders after a short disruption, as in [21].

## 5. Sensitivity Analysis (about 800 words)
- One factor at a time around the base case, shown as tornado charts for total cost and fill rate.
- Key factors: backorder penalty, lead time mean, demand CV, disruption duration, backup cost premium, detection delay.
- State which conclusions from Section 4 hold across the tested ranges and which do not.

## 6. Discussion (about 900 words)
- Managerial implications for mine supply managers, stated as rules of thumb with their conditions.
- Relation to earlier findings: where the results agree with [9, 20, 21, 25] and where they differ.
- Limitations: synthetic parameters; single item and single stage; independence between disruptions and demand (except in the combined scenario); a backorder model rather than lost production dynamics. Treat these as real limitations, not routine ones.

## 7. Conclusion (about 300 words)
What was shown, with the two key numbers; one concrete next step (for example, testing with real lead time data from a partner mine, or a multi-echelon extension).

## References
APA 7, taken from references.md. Use only entries marked [V].

## Appendix
A. Full parameter table. B. Additional result tables. C. Code availability and how to reproduce the figures.
