# Designing a Robust Inventory Strategy Against Supply Disruptions: A Simulation Study of Ordering Policies and Safety Stock for Critical Mining Consumables

Morteza Sadeghi

*Manuscript draft 1, 2026-10-25.*

## Abstract

Mines consume processing materials every day but often source them from overseas suppliers with lead times of several weeks, so a single supplier outage can halt production. The safety stock formulas used in practice account for random lead times, but they do not account for supply that stops altogether, whereas analytical models of supply disruption rely on stylised demand and ordering assumptions. This study uses a daily simulation of a single mining consumable to compare the (s, Q), (s, S), and (R, S) policies under supplier outages, demand surges, and both together, with fully synthetic and controlled scenarios, 300 replications per configuration, and validation against analytical results. With two 30-day outages per year, the textbook safety stock for a 95% fill rate achieves only 89% and nearly doubles annual cost relative to the best setting. Meeting the target requires 2.7 times the textbook buffer, and at a fixed downtime of 60 days per year the required buffer grows tenfold when outages become rarer and longer. The choice between the three policies changes cost by at most 1.2%, except under demand surges, where periodic review is 7% more expensive. Raising the reorder point on seven days' warning of an outage is 28% cheaper than a permanently larger buffer, whereas raising it only once the outage begins gives no benefit; a backup supplier pays off only against long, infrequent outages. For mines, outage length matters more than outage frequency when setting buffers, and in most settings an early warning of an outage is worth more than a costly backup supplier.

**Keywords:** inventory management; supply disruption; safety stock; simulation; mining; resilience

## 1. Introduction

A mine's processing plant runs around the clock, and many of the materials it consumes, such as grinding media, reagents, and wear parts, are shipped from overseas suppliers with lead times measured in weeks. When one of these items runs out, throughput falls or stops until the next delivery arrives. Inventory practice in mining reflects this exposure: long-running mines can hold more than 100,000 stock-keeping units and contend with long and uncertain lead times and with supplier constraints (Umetaliev, 2025), and inventory control and risk control form two separate streams of research on mine supply chains (Zeng et al., 2021).

Supply failures of this kind are costly for any firm. In a study of 885 supply chain glitches announced by publicly traded firms, Hendricks and Singhal (2005) found operating performance lower than that of matched control firms across the board, with no recovery in operating income, sales, or inventories during the two years after the announcement. The COVID-19 pandemic added prolonged outages and demand shocks to this picture (Chowdhury et al., 2021; Ivanov, 2020). For a mine, the practical question is how much of each critical consumable to hold, and how to order it, when the supplier may stop shipping for weeks at a time.

The tools available for this decision answer only part of the question. The reorder point policies taught in inventory textbooks set a safety stock from the variance of demand over the lead time, with lead time variability included as a stationary random variable (Axsäter, 2015; Silver et al., 2017). A supplier outage does not fit this assumption. In the base case studied below, the textbook safety stock for a 95% cycle service level is about 1,200 units, whereas a single 30-day outage withholds about 3,000 units of supply. Operations research models of supply disruption do capture outages explicitly, and they predict when inventory, a backup supplier, or acceptance of the risk is preferable (Snyder et al., 2016; Tomlin, 2006), but they obtain these results under stylised assumptions about demand and about the ordering rule. Whether their predictions hold for the policies that planners actually use, with ordinary demand and lead time variability present at the same time, remains open.

This paper addresses three research questions for a continuously consumed mining material:
RQ1: how do the (s, Q), (s, S), and (R, S) policies compare on cost and service under normal operation, supplier outages, demand surges, and their combination?
RQ2: how much safety stock is required to reach a 95% or 99% fill rate as outage frequency and length increase, and how far does the textbook formula fall short of it?
RQ3: which mitigation lever gives the best trade-off between cost and service: a permanently larger buffer, a temporary increase of the reorder point on advance warning of an outage, or a backup supplier used during outages?

We answer these questions with a daily simulation model whose data are entirely synthetic. The absence of company data is a constraint, but controlled scenarios also allow every effect to be attributed to a single change in the outage or demand process. The model is verified against the analytical (s, Q) results in the case where those results apply.

The study makes three contributions. First, it shows that the choice among the three standard policies changes the minimum cost by at most 1.2% in every scenario except demand surges, where periodic review costs 7% more, so that the disruption process matters far more than the policy. Second, it measures how far the textbook safety stock falls short: by a factor of 2.7 at two 30-day outages per year, and by a factor that grows with outage length much faster than with outage frequency, so that at equal expected downtime a tenfold larger buffer is needed for rare, long outages than for frequent, short ones. Third, it compares three mitigation levers and finds that an advance-warning adjustment of the reorder point is the cheapest option in 16 of 17 outage settings, that the same adjustment made only after an outage begins gives no benefit, and that a backup supplier is preferable to a larger buffer only for long and infrequent outages, in line with the prediction of Tomlin (2006). The main weakness of the study is that its parameters are assumptions rather than estimates from a particular mine; Section 5 examines how far the conclusions depend on them, and Section 6 discusses what they do not show.

Section 2 reviews the related literature. Section 3 describes the model, the scenarios, and the experiments. Section 4 reports the results and Section 5 the sensitivity analysis. Section 6 discusses implications and limitations, and Section 7 concludes.

## 2. Literature Review

The question of how much inventory a firm should hold against unreliable supply sits at the intersection of three bodies of work that have developed largely in parallel. Inventory theory provides reorder point policies and safety stock formulas that are used in practice, but it treats lead time variation as a stationary random variable. The operations research literature on supply disruptions models rare and prolonged supply interruptions explicitly, but usually under stylised policies and demand assumptions. A third stream, concerned with supply chain resilience, relies increasingly on simulation to study how disruptions propagate and how firms recover. This section reviews each stream, then turns to mitigation strategies and to inventory management in mining, and closes by stating the gap that the present study addresses.

### 2.1 Reorder point policies and safety stock under uncertain lead times

The continuous review (s, Q) and (s, S) policies and the periodic review (R, S) policy remain the standard tools for independent demand items, and their parameter settings under normally distributed lead time demand are treated in detail by Silver, Pyke and Thomas (2017) and Axsäter (2015). In these models the reorder point equals expected demand over the lead time plus a safety stock, which is the product of a safety factor and the standard deviation of lead time demand. When both daily demand and lead time are random, the textbook expression combines the two variances into a single standard deviation, and the safety factor is then chosen to meet either a cycle service level (the probability of no stockout per replenishment cycle) or a fill rate (the fraction of demand met directly from stock).

The accuracy of this approximation has been questioned for some time. Eppen and Martin (1988) showed that a widely used procedure for setting safety stock under stochastic lead time and demand can give badly inaccurate results, and proposed corrected procedures for the cases of known and estimated distribution parameters. Chopra, Reinhardt and Dada (2004) examined the managerial conclusions drawn from the normal approximation, which suggests that reducing lead time variability always lowers the reorder point when the cycle service level exceeds 50%. They identified a threshold service level above 50% below which the reorder point in fact rises as lead time variability falls, and concluded that firms operating in this range should reduce the mean lead time rather than its variability. Schmidt, Hartmann and Nyhuis (2012) compared established safety stock calculation methods in an extensive simulation study and reported the service levels each method actually achieved under different logistical conditions, which showed where each method is suitable and where it fails.

These studies share one assumption that matters for the present work: the lead time is a draw from a fixed distribution, so its variance can be estimated from historical data and inserted into the safety stock formula. A supplier that is occasionally unavailable for weeks does not fit this assumption. A disruption that occurs once or twice per year contributes little to the sample variance of observed lead times, yet the stock it withholds can exceed the entire safety stock. The reorder point literature therefore offers well understood policies but no guidance on how far its formulas understate the buffer needed when supply can stop altogether.

### 2.2 Analytical models of supply disruption

Operations research models of supply disruption treat the supplier as alternating between an available and an unavailable state. Parlar and Berkin (1991) introduced this structure into the economic order quantity model, with supply available for a random interval and then unavailable for a random duration, and derived the average cost per unit time by renewal theory. The literature that followed is reviewed by Snyder et al. (2016), who analysed 180 works and grouped them into six areas: the evaluation of supply disruptions, strategic decisions, sourcing decisions, contracts and incentives, inventory, and facility location. Their review places disruptions within the broader category of supply uncertainty, alongside random yield and random lead time.

Several results in this stream bear directly on the choice of a mitigation strategy. Chopra, Reinhardt and Mohan (2007) argued that recurrent supply variability and disruption risk should be modelled separately, because treating them as one combined uncertainty leads a firm to order too little from a reliable supplier and too much from a cheaper, less reliable one. Tomlin (2006) analysed a firm that can source from an unreliable supplier and a more expensive reliable one, and that can carry inventory, source from the reliable supplier, or passively accept disruptions. For a given percentage of uptime, carrying inventory was comparatively more attractive when disruptions were frequent and short, whereas sourcing from the reliable supplier became more attractive as disruptions grew rarer and longer. When the reliable supplier could increase its output, rerouting demand to it during a disruption (a contingency strategy) was often part of the optimal policy. Lücker, Seifert and Biçer (2019) studied the joint use of inventory, held in advance, and reserve capacity, activated only after a disruption, and identified four strategies (inventory, reserve capacity, a mix of both, and acceptance of the risk) whose ranking depends on the product type and the supply chain design. Schmitt, Sun, Snyder and Shen (2015) showed that a classical result of inventory theory can reverse under supply disruptions: centralisation, which reduces cost through risk pooling when demand is uncertain, gives way to decentralisation when supply is disrupted, because spreading inventory across locations diversifies the disruption risk.

The last result illustrates why policies tuned for demand uncertainty cannot be assumed to perform well under supply uncertainty. The analytical models, however, obtain their results under assumptions such as deterministic demand, a single disruption process, and optimal or stylised ordering rules. Whether their qualitative predictions, and Tomlin's (2006) frequency and duration result in particular, carry over to the reorder point policies used in practice, with stochastic demand and recurrent lead time variability present at the same time, is a question better suited to simulation.

### 2.3 Resilience and simulation of disruption scenarios

The resilience literature broadens the question from the cost of a disruption to the capacity of a supply chain to withstand it, adapt to it, and recover from it. Hosseini, Ivanov and Dolgui (2019) reviewed quantitative methods for supply chain resilience analysis and related them to these components of resilience capacity. Dolgui, Ivanov and Sokolov (2018) analysed the ripple effect, the propagation of a disruption through a supply network and its effect on performance, and distinguished it from the bullwhip effect, which describes the amplification of ordinary demand variability upstream (Lee, Padmanabhan, & Whang, 1997). They grouped the quantitative work on the ripple effect into four streams: mathematical optimisation, simulation, control theory, and complexity and reliability analysis.

Simulation has become the main tool for studying disruptions whose timing, duration, and interaction with other uncertainties defeat closed-form analysis. Schmitt and Singh (2009) combined Monte Carlo simulation, which generated risk profiles for the locations and links of a consumer products supply network, with discrete-event simulation of material flows, and used the combined model to test strategies for protecting customer service; they extended this work to a quantitative analysis of disruption risk in a multi-echelon supply chain (Schmitt & Singh, 2012). Schmitt, Kumar, Stecke, Glover and Ehlen (2017) simulated a four-echelon chain with an assembly stage and found that the impact of a disruption depended on where it occurred, that expediting reduced shortages only slightly while raising system inventory through bullwhip-type order variability, and that dynamic order-up-to policies were a more promising response. They also reported that total cost was not unimodal in the order-up-to levels, so that line searches could return poor solutions. Ivanov (2020) used a simulation model of a global supply chain to study the COVID-19 outbreak and found that the timing of facility closures and reopenings across echelons could matter more to the outcome than the duration of the upstream disruption or the speed of epidemic spread. In a position paper motivated by the same event, Ivanov and Dolgui (2020) extended resilience towards viability, the ability of a supply network to survive long-lasting disruptions.

The pandemic also drew attention to disruptions on the demand side. Paul and Chowdhury (2021) modelled a manufacturer of a high-demand essential item facing a sudden rise in demand and a simultaneous loss of raw material supply, and developed a production recovery plan for that combined shock. In their systematic review of 74 pandemic-related supply chain studies, Chowdhury, Paul, Kaisar and Moktadir (2021) noted that most work concentrated on high-demand essentials and healthcare products, and that low-demand items and small firms had received little attention. Industrial consumables, which are neither consumer essentials nor fast-moving goods, fall largely outside this body of evidence.

Taken together, the simulation studies favour network-level questions: where a disruption occurs, how it propagates between echelons, and how a multi-stage chain recovers. Fewer studies hold the network fixed and compare the standard single-stage policies directly, with explicit safety stock targets, under supply stoppages, demand surges, and their combination. That narrower comparison is the one an inventory planner at a single site faces when setting reorder points.

### 2.4 Mitigation strategies

Managerial work on supply chain risk frames the same choice in terms of redundancy and flexibility. Sheffi and Rice (2005) distinguished redundancy, such as spare stock, backup suppliers, or low capacity utilisation, from flexibility, which allows a firm to detect a threat and respond quickly, and argued that redundancy adds cost without return unless a disruption occurs. Chopra and Sodhi (2004) identified seven categories of supply chain risk, among them disruptions, delays, and inventory risk, and argued that mitigation must be tailored to the risk at hand, because a measure that reduces one risk, such as holding more inventory against disruptions, can increase another. Tang (2006) reviewed the broader literature on supply chain risk management, which frames these choices across the supply chain as a whole.

Two of these ideas translate directly into operational levers. The first is the warning capability described by Craighead, Blackhurst, Rungtusanatham and Handfield (2007), who proposed that the severity of a disruption depends on supply chain density, complexity, and node criticality, and that recovery capability and the ability to detect and disseminate information about an event both reduce severity. In inventory terms, a firm that receives advance warning of a supplier stoppage can raise its reorder point before supply stops. The second is the backup source, whose operational form, the emergency or dual sourcing model, is reviewed by Minner (2003). The evidence on reactive measures is mixed, however: Schmitt et al. (2017) found that expediting during a disruption raised total inventory with little gain in service, which suggests that the value of a reactive lever depends on how early it acts and on how large an adjustment it makes.

### 2.5 Inventory management in mining

Mine supply chains link extraction sites to customers through equipment, infrastructure, rail, ports, and shipping, and their management has been studied mostly from the outbound side. Zeng, Liu, Kozan, Corry and Masoud (2021) reviewed more than 200 papers on mine supply chain management, most published between 2010 and 2021, and organised them into nine categories that include capacity planning, logistics, inventory control, network design, and risk control. Inventory control and risk control appear in this classification as separate categories. Radebe and Chipangamate (2024) developed a resilience framework for mining supply chains that groups risks into machine and system factors, human factors, general factors, and environmental factors, and argued that risk assessment capabilities moderate the effect of each risk on resilience.

On the inbound side, the literature concentrates on maintenance spare parts. Huiskonen (2001) argued that spare parts have several distinct characteristics beyond price and demand volume, which call for control methods and strategic choices different from those used for production materials. Bacchetti and Saccani (2012) examined spare parts classification and demand forecasting for stock control and, through ten case studies, documented a gap between the models proposed in research and the methods used in companies. Within mining, Gölbaşı (2019) proposed a simulation algorithm that measures the production loss caused by a mine's spare parts policy when maintenance times and supplier lead times are random. Umetaliev (2025) described inventory practice in gold mining, where long-running mines can accumulate more than 100,000 stock-keeping units, and identified intermittent demand, long and uncertain lead times, and supplier constraints as the main difficulties.

These studies establish that mines hold large inventories of critical items, face long and uncertain replenishment, and incur high costs when a needed item is missing. They focus, however, on estimating spare parts requirements and classifying items, not on the choice of ordering policy and safety stock when a supplier becomes unavailable. Continuously consumed materials, which are used every day rather than on failure, receive even less attention.

### 2.6 Research gap

The three streams reviewed above leave a specific question open. Analytical disruption models predict when inventory, a backup supplier, or acceptance of the risk is preferable, but they derive these predictions under stylised demand and ordering assumptions (Snyder et al., 2016; Tomlin, 2006). The safety stock literature evaluates the accuracy of reorder point formulas under random lead times, but it assumes lead times drawn from a stationary distribution and does not consider supply that stops for weeks (Eppen & Martin, 1988; Schmidt et al., 2012). Simulation studies of disruptions concentrate on multi-echelon networks and on consumer or healthcare products (Chowdhury et al., 2021; Schmitt et al., 2017), and mining studies concentrate on spare parts estimation rather than on ordering policy under supplier disruption (Gölbaşı, 2019; Zeng et al., 2021). To our knowledge, no study has compared the (s, Q), (s, S), and (R, S) policies side by side for a continuously consumed industrial item under supplier stoppages, demand surges, and their combination, measured how far the textbook safety stock falls short of the buffer these scenarios require, and tested Tomlin's frequency and duration prediction for the choice between a larger buffer, an advance-warning adjustment of the reorder point, and a backup supplier. The present study addresses this question with a simulation model whose data are fully synthetic and whose scenarios are controlled, so that each effect can be attributed to a single change in the disruption or demand process.

## 3. Model and Methodology

### 3.1 System description

We model a single consumable item held in the central warehouse of a mine. The item is used every day of the year, it is replenished from one main overseas supplier, and in one of the mitigation settings it can also be ordered from a regional backup supplier. Time advances in days. Daily demand follows a gamma distribution with mean μ_D = 100 units and coefficient of variation 0.3, and the main supplier's lead time follows a gamma distribution with mean L = 45 days and standard deviation σ_L = 7 days, rounded to whole days. The gamma family is used for both quantities because it is non-negative and right-skewed, whereas the normal distribution assumed by the textbook formulas is not. Demand that cannot be met from stock is backordered and incurs a penalty p per unit per day, which stands in for the production loss that a shortage of a processing consumable causes. A backorder model was chosen over lost sales because a mine does not lose its demand during a shortage; it defers or loses throughput, and the deferred requirement remains. All costs are expressed in generic monetary units (MU), and all parameter values are assumptions, listed in Appendix A together with their sensitivity ranges.

Within each day, events occur in a fixed order. Shipments due that day are received first. If the main supplier returns from an outage on that day, the orders it could not ship during the outage are released. Demand then occurs and is met from on-hand stock where possible. Finally, the planner reviews the inventory position, defined as net inventory plus stock in transit plus orders placed but not yet shipped, and places an order if the policy requires one. Orders may cross, since lead times are drawn independently for each order.

### 3.2 Ordering policies

Three policies are compared. Under (s, Q), whenever the inventory position falls to or below the reorder point s, the planner orders the smallest multiple of Q that raises it above s. Under (s, S), the planner orders up to S whenever the inventory position falls to or below s. Under (R, S), the planner reviews every R days and orders up to S. All three are parameterised by the textbook rules (Axsäter, 2015; Silver et al., 2017), so that they represent what a planner would set without considering disruptions. The order quantity is the economic order quantity, Q* = (2·365·μ_D·K / H)^½ ≈ 2,417 units, where K = 20,000 MU is the fixed cost per order and H = 250 MU per unit per year is the holding cost; Q* corresponds to about 24 days of demand. For the continuous review policies the reorder point is

s = μ_D·L + k·σ_LTD, with σ_LTD = (L·σ_D² + μ_D²·σ_L²)^½ ≈ 728 units,

and S = s + Q* for the (s, S) policy. For (R, S) the review period is R = 24 days, so that the three policies place orders at similar frequencies, and S = μ_D·(L + R) + k·σ_(L+R), where σ_(L+R) is computed in the same way over the protection interval L + R. The safety factor k is the single decision variable for safety stock; it is varied over a grid from 0 to 12 in steps of 0.25. In the base case, demand variability alone would give a lead time demand standard deviation of only about 201 units, so recurrent lead time variability already accounts for most of the safety stock before disruptions are considered.

### 3.3 Scenario generator

Following Chopra et al. (2007), recurrent lead time variability and supply disruptions are modelled as separate processes. Recurrent variability is the gamma lead time described above. Disruptions follow the ON/OFF structure of Parlar and Berkin (1991): outages begin according to a Poisson process with rate λ per year, and each outage lasts a gamma-distributed number of days with mean D and coefficient of variation 0.5. While the supplier is OFF, it ships nothing; orders placed during an outage are held and released together on the day it ends, after which they travel with a normal lead time. Shipments already in transit when an outage begins are not affected, which corresponds to a supplier-side stoppage such as a plant shutdown rather than a transport disruption.

Demand surges arrive by a separate Poisson process with rate λ_s per year and multiply demand by (1 + m) for T_s days. Five scenarios are defined from these processes. S0 contains only recurrent demand and lead time variability. S1 adds supplier outages with base values λ = 2 per year and D = 30 days. S2 adds demand surges with λ_s = 1 per year, m = 0.6, and T_s = 30 days. S3 runs S1 and S2 together and independently, and S3c couples them by starting a surge at the onset of every outage, which represents the joint demand and supply shock described by Paul and Chowdhury (2021). For the safety stock analysis (RQ2) the outage rate and duration are varied over λ ∈ {0.5, 1, 2, 4} per year and D ∈ {15, 30, 60, 90} days. An additional series holds expected downtime fixed at λ·D = 60 days per year, with (λ, D) ∈ {(4, 15), (2, 30), (1, 60), (0.5, 120)}, to test the frequency and duration prediction of Tomlin (2006) at constant uptime.

### 3.4 Mitigation levers

Three levers are compared against the policy tuned for normal operation (M0), all applied to the (s, Q) policy. Lever M1, a static buffer, raises the safety factor permanently. Lever M2, an advance-warning adjustment, follows the warning capability of Craighead et al. (2007): from w days before an outage begins until the supplier recovers, the reorder point is raised by Δ = f·μ_D·D, which is a fraction f of the expected demand during an outage of average length. The warning horizon takes the values w ∈ {0, 7, 14} days and the fraction f ∈ {0.5, 1.0}. With w = 0 the adjustment begins only when the outage begins, so the extra order is held by the supplier and ships at recovery; with w > 0 part of the extra stock is shipped before supply stops. Lever M3, contingent rerouting, sends every order placed during an outage to a backup supplier with a lead time of 10 days (standard deviation 2 days) and a unit cost premium of 30% (Minner, 2003; Tomlin, 2006). The backup supplier is assumed to have unlimited capacity. Levers M2 and M3 are each combined with a grid of safety factors from 0 to 8 in steps of 0.5, so that every lever is compared at its own best safety stock.

### 3.5 Cost model and performance measures

Annual cost is the sum of four components: holding cost at 25% of the unit cost of 1,000 MU per year on positive on-hand stock, the fixed ordering cost K per order, the backorder penalty of p = 50 MU per unit per day on outstanding backorders, and, for M3, the cost premium on units bought from the backup supplier. Purchase cost at the normal price is excluded because every policy buys the same expected quantity. Service is measured by the fill rate (the fraction of demand met directly from stock) and the cycle service level (the fraction of order receipts at which no backorder is outstanding just before the receipt). The model also records the number of stockout days per year, the largest backlog, the average on-hand stock, and the recovery time, defined as the number of days from the end of an outage until the backlog is cleared (Hosseini et al., 2019).

Policies and levers are compared on the minimum annual cost subject to a fill rate of at least 95%, with the safety factor and lever parameters chosen from the grids above. This comparison avoids rewarding a policy for a low service level. The cost-minimal setting often lies above the 95% target, because the backorder penalty is high relative to the holding cost.

### 3.6 Experimental design

Each configuration is simulated for a warm-up year followed by ten years, and statistics are collected only after the warm-up. Every configuration is replicated 300 times. In pilot runs with 100 replications, the 95% confidence interval half-width of the fill rate reached 0.9 percentage points in the combined scenarios. With 300 replications, and for configurations with fill rates above 90%, it is at most 0.33 percentage points in the five scenarios of RQ1 and below 0.5 points in all outage settings of RQ2 except the 120-day pattern (0.59 points). Common random numbers are used throughout (Kleijnen, 2015): demand, main supplier lead times, backup lead times, outages, and surges each draw from a separate seeded random stream, so that all policies, safety factors, and levers within one scenario face the same realisations, and differences between them can be attributed to the decision being compared rather than to sampling noise. The experiments are E0 (validation), E1 (RQ1, three policies across the five scenarios), E2 (RQ2, the safety stock grid over outage rate and duration), E3 (RQ3, the four levers over the same grid and the equal-downtime series), and E4 (one-factor-at-a-time sensitivity around the base case). A full grid search is used for every parameter choice, which is the simplest of the designs for policy comparison discussed by Kleijnen et al. (2005) and is appropriate here because Schmitt et al. (2017) found that cost surfaces under disruption need not be unimodal. The model is implemented in Python with a daily loop vectorised over configurations and replications; the complete set of experiments runs in about ten minutes on a two-core computer.

### 3.7 Verification and validation

Because the data are synthetic, the main evidence of the model's credibility is its agreement with known analytical results in the case where those results apply (Law, 2015). In scenario S0 the (s, Q) model was compared with the textbook expressions for the fill rate, the cycle service level, and the average on-hand stock under normal lead time demand (Silver et al., 2017). Table 1 and Fig. 1 report the comparison.

**Table 1.** Simulated (300 replications, mean ± 95% CI half-width) versus analytical results for (s, Q) in scenario S0.

| k | Fill rate, simulated | Fill rate, analytical | Cycle service level, simulated | Cycle service level, analytical | Avg. on-hand, simulated | Avg. on-hand, analytical |
|---|---|---|---|---|---|---|
| 0 | 89.01% ± 0.18 | 87.98% | 54.5% ± 0.5 | 50.0% | 1,266 ± 6 | 1,263 |
| 0.5 | 94.47% ± 0.13 | 94.04% | 72.4% ± 0.5 | 69.1% | 1,598 ± 7 | 1,595 |
| 1.0 | 97.57% ± 0.08 | 97.49% | 85.7% ± 0.4 | 84.1% | 1,947 ± 7 | 1,945 |
| 1.645 | 99.31% ± 0.04 | 99.37% | 95.1% ± 0.2 | 95.0% | 2,409 ± 7 | 2,408 |
| 2.0 | 99.69% ± 0.02 | 99.74% | 97.5% ± 0.2 | 97.7% | 2,666 ± 7 | 2,666 |
| 3.0 | 99.98% ± 0.01 | 99.99% | 99.8% ± 0.04 | 99.9% | 3,394 ± 8 | 3,393 |

Average on-hand stock agrees with the analytical value within the confidence interval at every safety factor. Fill rates agree within 0.1 percentage points for k ≥ 1 and within about 1 percentage point at k = 0. The cycle service level at low safety factors lies above the analytical value, by 4.5 points at k = 0. We attribute this to the right skew of the gamma lead time demand, whose median lies below its mean, so that the reorder point at k = 0 is exceeded less than half the time. The analytical fill rate expression, which is itself an approximation, is least accurate in the same low-k region. Annual cost is 1.4% above the analytical approximation at k = 1.645 and 2.4% above it at k = 0, a difference that comes mainly from the approximate backorder term in the analytical cost. These deviations are small and are explained by known approximations, so we take the model as verified for the no-disruption case and attribute departures from the analytical values in scenarios S1 to S3c to the outage and surge processes.

## 4. Results

Costs below are annual and in millions of MU, and ± values are 95% confidence interval half-widths.

### 4.1 The textbook policy under disruption

We first set the safety factor as a planner would from the textbook fill rate formula, k = 0.61 for a 95% target, and observe what happens when the supply and demand processes depart from the no-disruption assumptions. In scenario S0 the policy delivers a fill rate of 95.3%, close to its target. Two supplier outages per year with a mean length of 30 days (S1) lower the fill rate to 89.1%, raise the number of stockout days from 19 to 42 per year, and almost triple the annual cost, from 1.11 to 2.99 million MU, most of the increase being backorder penalty. A demand surge alone (S2) has a similar effect on service (88.5%), and the compound scenario S3c, in which a surge accompanies every outage, reduces the fill rate to 76.1%. In none of the 19 parameter settings of the sensitivity analysis (Section 5) does the textbook setting reach its 95% target under S1; the achieved fill rate ranges from 78.6% (D = 60 days) to 93.7% (D = 15 days).

### 4.2 Ordering policies (RQ1)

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

### 4.3 Safety stock required under outages (RQ2)

Fig. 3 reports, for the (s, Q) policy, the safety stock that achieves a 95% and a 99% fill rate as a function of the outage rate λ and mean outage length D. The textbook formula, which ignores outages, prescribes 444 units (4.4 days of demand) for 95% and 1,053 units (10.5 days) for 99%. At the base case of two 30-day outages per year, the simulation requires 1,221 units (12 days) for 95% and 3,312 units (33 days) for 99%, which is 2.7 and 3.1 times the textbook values. The shortfall of the formula depends far more on outage length than on outage frequency. For 15-day outages the required safety stock is 1.05 to 1.6 times the textbook value at 95%, across all four outage rates. For 60-day outages it is 3.2 to 13.9 times the textbook value, and for 90-day outages at two or more outages per year the 95% target cannot be met within the grid, which extends to a safety stock of about 87 days of demand. The (s, S) and (R, S) policies give almost the same ratios (median 2.9 and 2.7 at 95%, against 3.0 for (s, Q)), so the result is a property of the disruption process and not of the policy.

The equal-downtime series isolates the effect of outage length at a fixed expected downtime of 60 days per year. The safety stock required for a 95% fill rate grows from 715 units for four 15-day outages to 1,221 units for two 30-day outages, 3,194 units for one 60-day outage, and 7,443 units for one 120-day outage every two years. A tenfold increase in buffer is therefore needed to protect against the same expected downtime when it arrives in rare, long outages rather than in frequent, short ones. The explanation lies in how a buffer is consumed. Each outage withholds roughly μ_D·D units of supply, and a buffer of size SS covers the first SS units of each shortfall. With a fixed λ·D, total uncovered demand per year is approximately λ·(μ_D·D − SS), so each unit of safety stock reduces the annual shortage by λ units, and its value falls as outages become rarer.

### 4.4 Mitigation levers (RQ3)

Fig. 4 and Table 3 compare the levers on the (s, Q) policy. At the base case (λ = 2 per year, D = 30 days), the cheapest static buffer (M1) costs 1.58 ± 0.04 million MU and requires k = 4.0, an average on-hand stock of 3,874 units, and an average recovery time of 4.8 days after each outage. The reactive adjustment without warning (M2, w = 0) is slightly more expensive at 1.61 ± 0.04, because the extra quantity ordered at the onset of an outage is held by the supplier, ships with the other held orders at recovery, and arrives after the shortage has already occurred. This result agrees with the observation of Schmitt et al. (2017) that reactive ordering during a disruption adds inventory without improving service. With seven days of warning, the same adjustment (with f = 1.0, so the reorder point rises by the expected outage demand) costs 1.14 ± 0.02 million MU, 28% less than the static buffer, and it achieves this with a base safety factor of 1.5, an average stock of 2,745 units (29% less), and a recovery time of 2.7 days. The extra order is placed while the supplier is still shipping and therefore travels with a normal lead time; because the main supplier's pipeline continues to deliver for about L days after an outage starts, an order shipped shortly before the outage arrives at roughly the moment the gap in deliveries begins. Extending the warning to 14 days does not reduce cost further (1.16 ± 0.02), since the extra stock then arrives earlier and is held longer.

**Table 3.** Minimum annual cost at a fill rate of at least 95% for the equal-downtime series (60 days of outage per year), million MU. The cheapest lever in each row is in bold.

| Outage pattern | M1 static buffer | M2, no warning | M2, 7-day warning | M3 backup supplier |
|---|---|---|---|---|
| 4 × 15 days | 1.093 ± 0.014 | 1.118 ± 0.016 | **1.015 ± 0.007** | 2.607 ± 0.038 |
| 2 × 30 days | 1.581 ± 0.035 | 1.611 ± 0.035 | **1.144 ± 0.021** | 2.561 ± 0.044 |
| 1 × 60 days | 2.797 ± 0.107 | 2.885 ± 0.134 | **1.664 ± 0.106** | 2.625 ± 0.066 |
| 0.5 × 120 days | 6.380 ± 0.499 ¹ | not feasible | 2.751 ± 0.245 | **2.616 ± 0.090** |

¹ Reached only at the largest safety factor in the grid (k = 12), with a fill rate of 96%.

The backup supplier (M3) behaves in the way Tomlin (2006) predicts, relative to the static buffer. Its cost is almost constant across the equal-downtime series, between 2.56 and 2.63 million MU, because the premium it pays, about 1.5 million MU per year, is proportional to the expected downtime, which is the same in all four patterns. The static buffer, in contrast, becomes rapidly more expensive as outages grow longer. M1 is therefore cheaper than M3 for frequent short outages (1.09 against 2.61 for four 15-day outages) and more expensive for rare long ones (6.38 against 2.62 for a 120-day outage every two years), with the crossover between mean lengths of 30 and 60 days. Over the full grid of 17 outage settings, M1 is cheaper than M3 in every cell with D ≤ 30 days. For D ≥ 60 days the comparison also depends on frequency: M3 is cheaper at one outage per year or fewer, whereas at two or four 60-day outages per year the premium paid on the larger downtime (120 or 240 days per year) makes M3 the more expensive option, and for 90-day outages at λ ≥ 2 the static buffer cannot reach 95% at all.

The advance-warning lever is the cheapest option in 16 of the 17 settings. The exception is the 120-day pattern, where M3 is cheaper by 0.14 million MU, a difference smaller than the confidence interval of the M2 estimate (± 0.25). These results depend on two assumptions that favour the levers in different ways, which Section 6.3 discusses.

## 5. Sensitivity Analysis

Fig. 5 shows the minimum annual cost of the static buffer policy (M1) at a fill rate of at least 95% when each parameter is moved, one at a time, to the low and high ends of its range around the base case (λ = 2 per year, D = 30 days). Mean outage length dominates: moving D from 15 to 60 days raises the cost from 1.02 to 2.99 million MU. The backorder penalty (1.10 to 1.98 for p from 10 to 200) and the holding cost rate (1.12 to 1.98 for 15% to 35%) follow, then the fixed ordering cost and the outage rate. Recurrent lead time variability has a small effect (1.57 to 1.63), and the mean lead time and the coefficient of variation of demand change the cost by less than 1%.

The insensitivity to the mean lead time has a direct explanation in the model. Because shipments already in transit are not affected by an outage, the pipeline continues to deliver for L days after an outage begins, and the shortage that follows depends on how long new shipments are blocked, not on how long they take to arrive. The required safety stock is accordingly 1,232 units at L = 30 days and 1,226 units at L = 75 days. The textbook formula, in contrast, scales the buffer with the lead time and ignores the outage. This conclusion would change for transport disruptions that delay goods already in transit, which the base model does not include.

The ranking of the levers is stable across all 19 settings. The advance-warning lever (w = 7 days) is the cheapest in every setting. The backup supplier is more expensive than the static buffer in every setting except a cost premium of 10%, where it costs 1.55 against 1.58 million MU, a difference within the confidence intervals. At a premium of 60% it costs 4.08 million MU. The conclusion that a backup supplier pays off only against long outages therefore holds unless the backup is almost as cheap as the main supplier.

## 6. Discussion

### 6.1 Implications for inventory planning at mines

The results suggest four rules for a planner who sets buffers for continuously consumed items supplied from distant sources. The first concerns the data used to size the buffer. A safety stock computed from the observed variance of lead times understates the requirement whenever the supplier can stop shipping, by a factor of about three in our base case and by an order of magnitude for long outages. The quantity that matters is the length of the longest plausible outage, which a planner can estimate from the supplier's history of shutdowns, strikes, and force majeure events rather than from routine delivery records. Because outage length dominates frequency, a supplier with a single prolonged outage in its recent history deserves a larger buffer than one with several short interruptions adding up to the same downtime.

The second rule is that the choice among standard ordering policies is a secondary decision. Once each policy's safety factor is tuned to the scenario, the three policies cost the same within 1.2% under supplier outages. Continuous review has an advantage of 7% only when demand surges are likely, for example around planned throughput increases, because it responds to a surge without waiting for the next review.

The third rule concerns early warning, which in our model was more valuable than additional stock: seven days of notice reduced annual cost by 28% relative to the best static buffer and reduced average stock by 29%. The value arises only if the warning arrives before the supplier stops shipping. An adjustment of the reorder point made after an outage has begun produced no benefit, because the additional order waits at the supplier with all the others. Information that helps the planner, such as notice of a planned maintenance shutdown, of a labour dispute at a port, or of a supplier's financial distress, therefore has a measurable inventory value, and the model offers a way to estimate it.

The fourth rule concerns backup suppliers. Qualifying a backup source pays off for items whose main supplier is exposed to rare, long outages, such as a single overseas plant, and does not pay off for items whose supplier suffers frequent short interruptions, which a modest buffer handles more cheaply. Shortening the main supplier's lead time, a common improvement target, does little to reduce the buffer needed against outages, since the shortage depends on the length of the outage rather than on the transit time.

### 6.2 Relation to earlier findings

The comparison between the static buffer and the backup supplier reproduces, for reorder point policies with stochastic demand and lead times, the qualitative prediction that Tomlin (2006) derived analytically: inventory is preferable when disruptions are frequent and short, and an alternative source when they are rare and long. The crossover in our setting lies between mean outage lengths of 30 and 60 days at a downtime of 60 days per year. Our results add that this crossover also depends on outage frequency when downtime is not held fixed, because the premium on a backup source grows with total downtime.

The failure of the reactive adjustment without warning is consistent with the simulation findings of Schmitt et al. (2017), who reported that expediting during a disruption raised inventory with little effect on service. The success of the same adjustment with warning gives a quantitative form to the warning capability that Craighead et al. (2007) identified as a determinant of disruption severity. The large shortfall of the textbook safety stock supports the argument of Chopra et al. (2007) that recurrent and disruption risks should not be combined into one measure of uncertainty. The inaccuracies of the textbook formula under ordinary random lead times, documented by Eppen and Martin (1988) and Chopra et al. (2004), are visible in our validation as deviations of about one percentage point at low safety factors, which are small compared with the errors that outages introduce.

### 6.3 Limitations

Several limitations qualify these conclusions. The parameters are assumptions chosen to represent a generic mining consumable, so the absolute costs should not be read as estimates for any particular mine; the relative comparisons, and the sensitivity analysis around them, carry the main message. The model contains a single item at a single stage, and it does not represent shared transport capacity, budget limits on inventory, or interactions between items that fail together.

The two mitigation levers that performed best and worst rest on assumptions that bias them in opposite directions. Lever M2 assumes that every outage is announced exactly w days in advance and that no warning is false. Real warnings are incomplete and sometimes wrong, so the 28% saving should be read as an upper bound on the value of advance warning; a variant in which only a share of outages is announced, or in which false alarms trigger unnecessary stock, would show how much of this saving survives. Lever M3 assumes unlimited backup capacity, which favours it, but it also sends every order placed during an outage to the backup supplier at the full lot size, which inflates the premium it pays relative to a rule that buys from the backup only the quantity needed until recovery. The net effect of these two simplifications on the ranking of M3 is not known.

The outage model assumes that shipments already in transit are unaffected, which represents a supplier-side stoppage. A transport disruption, such as a port closure, would delay goods in transit as well, and under such disruptions the required buffer would probably become sensitive to the mean lead time. Outages and demand surges are independent except in the compound scenario, the surge parameters were not varied, and the backorder penalty is linear in the backlog, so the model does not capture the nonlinear production losses of a plant that must shut down entirely. The safety factor grids, with steps of 0.25 and 0.5, limit the precision of the reported optimal settings.

## 7. Conclusion

This study used a validated daily simulation of a mining consumable to examine how much inventory protects against supplier outages and how it should be managed. The textbook safety stock, sized from lead time variance, fell well short of its service target as soon as the supplier could stop shipping: with two 30-day outages per year it achieved an 89% fill rate instead of 95%, and meeting the target required 2.7 times the textbook buffer. Outage length, rather than frequency, determined the requirement, and at equal downtime rare long outages needed ten times the buffer of frequent short ones. The choice among the three standard policies mattered little. An increase of the reorder point on seven days' warning of an outage was the cheapest response in almost every setting, and a backup supplier paid off only for long, infrequent outages. The most useful next step is to test the advance-warning result with imperfect warnings and to replace the synthetic outage parameters with a supplier's actual outage history.

## Data and code availability

All data are synthetic and are generated by the simulation code, which also reproduces every table and figure in this paper.

## Figure captions

**Fig. 1.** Validation in scenario S0: simulated (points, 95% CI) and analytical (line) fill rate and average on-hand stock of the (s, Q) policy as functions of the safety factor k.

**Fig. 2.** Ordering policies across scenarios. Left: fill rate at k = 1.645 (the textbook 95% cycle service level). Right: minimum annual cost subject to a fill rate of at least 95%.

**Fig. 3.** Safety stock (days of demand) required by the (s, Q) policy for a 95% (left) and 99% (right) fill rate as a function of outage rate and mean outage length; n/f marks settings in which the target is not reached within the grid.

**Fig. 4.** Mitigation levers. Left: cost-service fronts at λ = 2 per year and D = 30 days. Right: minimum annual cost at a fill rate of at least 95% for four outage patterns with the same expected downtime of 60 days per year.

**Fig. 5.** One-factor-at-a-time sensitivity of the minimum annual cost of the static buffer policy at a fill rate of at least 95%; bar ends are labelled with the low and high parameter values.

## Appendix A. Parameter values

| Symbol | Meaning | Base value | Sensitivity range |
|---|---|---|---|
| μ_D | mean daily demand | 100 units (gamma, CV 0.3) | CV 0.1 to 0.5 |
| L, σ_L | main supplier lead time, mean and standard deviation | 45 and 7 days (gamma) | L 30 to 75; σ_L 3 to 14 |
| c | unit purchase cost | 1,000 MU | fixed |
| h | holding cost rate | 25% of c per year | 15% to 35% |
| K | fixed cost per order | 20,000 MU | 5,000 to 50,000 |
| p | backorder penalty | 50 MU per unit per day | 10 to 200 |
| λ, D | outage rate and mean length (gamma, CV 0.5) | 2 per year, 30 days | λ 0.5 to 4; D 15 to 120 |
| λ_s, m, T_s | surge rate, size, and length | 1 per year, +60%, 30 days | fixed |
| L_b | backup supplier lead time | 10 days (σ = 2) | fixed |
| premium | backup cost premium | 30% of c | 10% to 60% |
| R | review period for (R, S) | 24 days | fixed |
| Horizon | warm-up and measured period | 1 + 10 years | fixed |
| Replications | per configuration | 300 | fixed |

## References

Axsäter, S. (2015). *Inventory control* (3rd ed.). Springer. <https://doi.org/10.1007/978-3-319-15729-0>

Bacchetti, A., & Saccani, N. (2012). Spare parts classification and demand forecasting for stock control: Investigating the gap between research and practice. *Omega, 40*(6), 722–737. <https://doi.org/10.1016/j.omega.2011.06.008>

Chopra, S., Reinhardt, G., & Dada, M. (2004). The effect of lead time uncertainty on safety stocks. *Decision Sciences, 35*(1), 1–24. <https://doi.org/10.1111/j.1540-5414.2004.02332.x>

Chopra, S., Reinhardt, G., & Mohan, U. (2007). The importance of decoupling recurrent and disruption risks in a supply chain. *Naval Research Logistics, 54*(5), 544–555. <https://doi.org/10.1002/nav.20228>

Chopra, S., & Sodhi, M. S. (2004). Managing risk to avoid supply-chain breakdown. *MIT Sloan Management Review, 46*(1), 53–61. <https://shop.sloanreview.mit.edu/store/managing-risk-to-avoid-supply-chain-breakdown>

Chowdhury, P., Paul, S. K., Kaisar, S., & Moktadir, M. A. (2021). COVID-19 pandemic related supply chain studies: A systematic review. *Transportation Research Part E: Logistics and Transportation Review, 148*, Article 102271. <https://doi.org/10.1016/j.tre.2021.102271>

Craighead, C. W., Blackhurst, J., Rungtusanatham, M. J., & Handfield, R. B. (2007). The severity of supply chain disruptions: Design characteristics and mitigation capabilities. *Decision Sciences, 38*(1), 131–156. <https://doi.org/10.1111/j.1540-5915.2007.00151.x>

Dolgui, A., Ivanov, D., & Sokolov, B. (2018). Ripple effect in the supply chain: An analysis and recent literature. *International Journal of Production Research, 56*(1–2), 414–430. <https://doi.org/10.1080/00207543.2017.1387680>

Eppen, G. D., & Martin, R. K. (1988). Determining safety stock in the presence of stochastic lead time and demand. *Management Science, 34*(11), 1380–1390. <https://doi.org/10.1287/mnsc.34.11.1380>

Gölbaşı, O. (2019). Effect of spare parts policy on equipment production loss in mining. In E. Widzyk-Capehart, A. Hekmat, & R. Singhal (Eds.), *Proceedings of the 27th International Symposium on Mine Planning and Equipment Selection: MPES 2018* (pp. 489–496). Springer. <https://doi.org/10.1007/978-3-319-99220-4_41>

Hendricks, K. B., & Singhal, V. R. (2005). Association between supply chain glitches and operating performance. *Management Science, 51*(5), 695–711. <https://doi.org/10.1287/mnsc.1040.0353>

Hosseini, S., Ivanov, D., & Dolgui, A. (2019). Review of quantitative methods for supply chain resilience analysis. *Transportation Research Part E: Logistics and Transportation Review, 125*, 285–307. <https://doi.org/10.1016/j.tre.2019.03.001>

Huiskonen, J. (2001). Maintenance spare parts logistics: Special characteristics and strategic choices. *International Journal of Production Economics, 71*(1–3), 125–133. <https://doi.org/10.1016/S0925-5273(00)00112-2>

Ivanov, D. (2020). Predicting the impacts of epidemic outbreaks on global supply chains: A simulation-based analysis on the coronavirus outbreak (COVID-19/SARS-CoV-2) case. *Transportation Research Part E: Logistics and Transportation Review, 136*, Article 101922. <https://doi.org/10.1016/j.tre.2020.101922>

Ivanov, D., & Dolgui, A. (2020). Viability of intertwined supply networks: Extending the supply chain resilience angles towards survivability. A position paper motivated by COVID-19 outbreak. *International Journal of Production Research, 58*(10), 2904–2915. <https://doi.org/10.1080/00207543.2020.1750727>

Kleijnen, J. P. C. (2015). *Design and analysis of simulation experiments* (2nd ed.). Springer. <https://doi.org/10.1007/978-3-319-18087-8>

Kleijnen, J. P. C., Sanchez, S. M., Lucas, T. W., & Cioppa, T. M. (2005). A user's guide to the brave new world of designing simulation experiments. *INFORMS Journal on Computing, 17*(3), 263–289. <https://doi.org/10.1287/ijoc.1050.0136>

Law, A. M. (2015). *Simulation modeling and analysis* (5th ed.). McGraw-Hill. <https://www.mheducation.com/highered/product/simulation-modeling-and-analysis-law.html>

Lee, H. L., Padmanabhan, V., & Whang, S. (1997). Information distortion in a supply chain: The bullwhip effect. *Management Science, 43*(4), 546–558. <https://doi.org/10.1287/mnsc.43.4.546>

Lücker, F., Seifert, R. W., & Biçer, I. (2019). Roles of inventory and reserve capacity in mitigating supply chain disruption risk. *International Journal of Production Research, 57*(4), 1238–1249. <https://doi.org/10.1080/00207543.2018.1504173>

Minner, S. (2003). Multiple-supplier inventory models in supply chain management: A review. *International Journal of Production Economics, 81–82*, 265–279. <https://doi.org/10.1016/S0925-5273(02)00288-8>

Parlar, M., & Berkin, D. (1991). Future supply uncertainty in EOQ models. *Naval Research Logistics, 38*(1), 107–121. <https://onlinelibrary.wiley.com/doi/10.1002/1520-6750%28199102%2938%3A1%3C107%3A%3AAID-NAV3220380110%3E3.0.CO%3B2-4/abstract>

Paul, S. K., & Chowdhury, P. (2021). A production recovery plan in manufacturing supply chains for a high-demand item during COVID-19. *International Journal of Physical Distribution & Logistics Management, 51*(2), 104–125. <https://doi.org/10.1108/IJPDLM-04-2020-0127>

Radebe, N., & Chipangamate, N. (2024). Mining industry risks, and future critical minerals and metals supply chain resilience in emerging markets. *Resources Policy, 91*, Article 104887. <https://doi.org/10.1016/j.resourpol.2024.104887>

Schmidt, M., Hartmann, W., & Nyhuis, P. (2012). Simulation based comparison of safety-stock calculation methods. *CIRP Annals, 61*(1), 403–406. <https://doi.org/10.1016/j.cirp.2012.03.054>

Schmitt, A. J., & Singh, M. (2009). Quantifying supply chain disruption risk using Monte Carlo and discrete-event simulation. In *Proceedings of the 2009 Winter Simulation Conference* (pp. 1237–1248). IEEE. <https://doi.org/10.1109/WSC.2009.5429561>

Schmitt, A. J., & Singh, M. (2012). A quantitative analysis of disruption risk in a multi-echelon supply chain. *International Journal of Production Economics, 139*(1), 22–32. <https://doi.org/10.1016/j.ijpe.2012.01.004>

Schmitt, A. J., Sun, S. A., Snyder, L. V., & Shen, Z.-J. M. (2015). Centralization versus decentralization: Risk pooling, risk diversification, and supply chain disruptions. *Omega, 52*, 201–212. <https://doi.org/10.1016/j.omega.2014.06.002>

Schmitt, T. G., Kumar, S., Stecke, K. E., Glover, F. W., & Ehlen, M. A. (2017). Mitigating disruptions in a multi-echelon supply chain using adaptive ordering. *Omega, 68*, 185–198. <https://doi.org/10.1016/j.omega.2016.07.004>

Sheffi, Y., & Rice, J. B., Jr. (2005). A supply chain view of the resilient enterprise. *MIT Sloan Management Review, 47*(1), 41–48. <https://shop.sloanreview.mit.edu/store/a-supply-chain-view-of-the-resilient-enterprise>

Silver, E. A., Pyke, D. F., & Thomas, D. J. (2017). *Inventory and production management in supply chains* (4th ed.). CRC Press. <https://doi.org/10.1201/9781315374406>

Snyder, L. V., Atan, Z., Peng, P., Rong, Y., Schmitt, A. J., & Sinsoysal, B. (2016). OR/MS models for supply chain disruptions: A review. *IIE Transactions, 48*(2), 89–109. <https://doi.org/10.1080/0740817X.2015.1067735>

Tang, C. S. (2006). Perspectives in supply chain risk management. *International Journal of Production Economics, 103*(2), 451–488. <https://doi.org/10.1016/j.ijpe.2005.12.006>

Tomlin, B. (2006). On the value of mitigation and contingency strategies for managing supply chain disruption risks. *Management Science, 52*(5), 639–657. <https://doi.org/10.1287/mnsc.1060.0515>

Umetaliev, C. (2025). Inventory management in gold mining industry: Opportunities and challenges. *Advanced Logistic Systems: Theory and Practice, 19*(4), 33–40. <https://doi.org/10.32971/als.2025.020>

Zeng, L., Liu, S. Q., Kozan, E., Corry, P., & Masoud, M. (2021). A comprehensive interdisciplinary review of mine supply chain management. *Resources Policy, 74*, Article 102274. <https://doi.org/10.1016/j.resourpol.2021.102274>
