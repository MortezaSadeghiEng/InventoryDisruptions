# Paper 1: Verified Reference List (APA 7)

Status key:
- **[V]** verified on 2026-10-25 against a bibliographic record (publisher page, IDEAS/RePEc, university repository, or library catalogue).
- **[V, check pages]** the work exists and the main details are confirmed, but the volume, issue, or page range still needs checking against the publisher before the final draft.

Each entry has a one-line note on how the paper will use it. Abstract-level summaries come from the verification step. Before citing a specific number or result in the paper text, check it against the full text.

---

## A. Classical inventory policies and safety stock

1. **[V]** Silver, E. A., Pyke, D. F., & Thomas, D. J. (2017). *Inventory and production management in supply chains* (4th ed.). CRC Press.
   Use: standard definitions of (s, Q), (s, S), (R, S); safety factor, fill rate (P2) and cycle service level (P1) formulas; typical holding cost rates.
2. **[V]** Axsäter, S. (2015). *Inventory control* (3rd ed.). Springer.
   Use: second textbook source for the reorder point models and the analytical baseline used in validation.
3. **[V]** Eppen, G. D., & Martin, R. K. (1988). Determining safety stock in the presence of stochastic lead time and demand. *Management Science, 34*(11), 1380–1390. https://doi.org/10.1287/mnsc.34.11.1380
   Use: shows that the standard approximation for safety stock under random lead time can be badly inaccurate. This motivates RQ2.
4. **[V, check volume]** Chopra, S., Reinhardt, G., & Dada, M. (2004). The effect of lead time uncertainty on safety stocks. *Decision Sciences, 35*(1), 1–24.
   Use: below a service threshold above 50%, reducing lead time variability can raise reorder points. This supports the argument that the normal approximation misleads in some regions.
5. **[V]** Schmidt, M., Hartmann, W., & Nyhuis, P. (2012). Simulation based comparison of safety-stock calculation methods. *CIRP Annals, 61*(1), 403–406. https://doi.org/10.1016/j.cirp.2012.03.054
   Use: precedent for comparing safety stock methods by simulation against achieved service levels. This is the closest methodological precedent for RQ2.
6. **[V]** Lee, H. L., Padmanabhan, V., & Whang, S. (1997). Information distortion in a supply chain: The bullwhip effect. *Management Science, 43*(4), 546–558.
   Use: order variability amplification. Relevant when interpreting the order patterns of the reactive policies.

## B. Supply disruption models and supply chain risk

7. **[V]** Snyder, L. V., Atan, Z., Peng, P., Rong, Y., Schmitt, A. J., & Sinsoysal, B. (2016). OR/MS models for supply chain disruptions: A review. *IIE Transactions, 48*(2), 89–109. https://doi.org/10.1080/0740817X.2015.1067735
   Use: main anchor review. It covers 180 works in six areas, including inventory under disruption. (The journal was renamed IISE Transactions in 2017; cite it under the name used at publication.)
8. **[V]** Parlar, M., & Berkin, D. (1991). Future supply uncertainty in EOQ models. *Naval Research Logistics, 38*(1), 107–121.
   Use: early model in which the supplier alternates between available and unavailable periods (ON/OFF supply). It motivates the disruption process used in the scenario generator.
9. **[V]** Tomlin, B. (2006). On the value of mitigation and contingency strategies for managing supply chain disruption risks. *Management Science, 52*(5), 639–657. https://doi.org/10.1287/mnsc.1060.0515
   Use: inventory works better against frequent, short disruptions, while a reliable backup supplier is preferred for rare, long ones. This is a key hypothesis to test in RQ3.
10. **[V]** Chopra, S., Reinhardt, G., & Mohan, U. (2007). The importance of decoupling recurrent and disruption risks in a supply chain. *Naval Research Logistics, 54*(5), 544–555. https://doi.org/10.1002/nav.20228
    Use: treating ordinary lead time variability and disruptions as one combined uncertainty leads to wrong sourcing decisions. This justifies modelling the two separately in the scenario generator.
11. **[V]** Chopra, S., & Sodhi, M. S. (2004). Managing risk to avoid supply-chain breakdown. *MIT Sloan Management Review, 46*(1), 53–61.
    Use: risk categories (disruptions, delays, inventory risk). Mitigation such as extra inventory has a cost that must be weighed against the risk.
12. **[V]** Tang, C. S. (2006). Perspectives in supply chain risk management. *International Journal of Production Economics, 103*(2), 451–488.
    Use: broad review of supply chain risk management, cited for positioning.
13. **[V]** Craighead, C. W., Blackhurst, J., Rungtusanatham, M. J., & Handfield, R. B. (2007). The severity of supply chain disruptions: Design characteristics and mitigation capabilities. *Decision Sciences, 38*(1), 131–156. https://doi.org/10.1111/j.1540-5915.2007.00151.x
    Use: warning capability and recovery capability reduce how severe a disruption becomes. This motivates the "reactive reorder point after detection" lever in RQ3.
14. **[V]** Hendricks, K. B., & Singhal, V. R. (2005). Association between supply chain glitches and operating performance. *Management Science, 51*(5), 695–711. https://doi.org/10.1287/mnsc.1040.0353
    Use: empirical evidence of the cost of disruptions, based on 885 announced glitches, with no recovery in operating income in the two years after the announcement. Used in the introduction.
15. **[V, check pages]** Sheffi, Y., & Rice, J. B., Jr. (2005). A supply chain view of the resilient enterprise. *MIT Sloan Management Review, 47*(1), 41–48.
    Use: resilience through redundancy (safety stock, backup suppliers) versus flexibility. Used in the introduction to frame the trade-off.

## C. Resilience, ripple effect, and simulation of disruptions

16. **[V]** Hosseini, S., Ivanov, D., & Dolgui, A. (2019). Review of quantitative methods for supply chain resilience analysis. *Transportation Research Part E: Logistics and Transportation Review, 125*, 285–307. https://doi.org/10.1016/j.tre.2019.03.001
    Use: definition of resilience (withstand, adapt, recover). Supports the choice of recovery time as a metric.
17. **[V]** Dolgui, A., Ivanov, D., & Sokolov, B. (2018). Ripple effect in the supply chain: An analysis and recent literature. *International Journal of Production Research, 56*(1–2), 414–430. https://doi.org/10.1080/00207543.2017.1387680
    Use: distinction between the ripple effect (disruption propagation) and the bullwhip effect. Simulation is one of four main method streams.
18. **[V]** Ivanov, D. (2020). Predicting the impacts of epidemic outbreaks on global supply chains: A simulation-based analysis on the coronavirus outbreak (COVID-19/SARS-CoV-2) case. *Transportation Research Part E: Logistics and Transportation Review, 136*, Article 101922. https://doi.org/10.1016/j.tre.2020.101922
    Use: simulation-based disruption scenarios. Finds that timing and duration matter more than the speed of the disruption's spread. This supports varying duration as a separate factor.
19. **[V]** Ivanov, D., & Dolgui, A. (2020). Viability of intertwined supply networks: Extending the supply chain resilience angles towards survivability. A position paper motivated by COVID-19 outbreak. *International Journal of Production Research, 58*(10), 2904–2915.
    Use: long-lasting disruptions (survivability). Cited when the long-duration scenarios are discussed.
20. **[V]** Schmitt, A. J., & Singh, M. (2012). A quantitative analysis of disruption risk in a multi-echelon supply chain. *International Journal of Production Economics, 139*(1), 22–32.
    Use: combines Monte Carlo and discrete-event simulation for disruption risk, as this paper does. It is the closest methodological precedent; the difference is that it uses a multi-echelon network while this paper uses a single stage with a policy comparison.
21. **[V]** Schmitt, T. G., Kumar, S., Stecke, K. E., Glover, F. W., & Ehlen, M. A. (2017). Mitigating disruptions in a multi-echelon supply chain using adaptive ordering. *Omega, 68*, 185–198. https://doi.org/10.1016/j.omega.2016.07.004
    Use: expediting can create bullwhip and raise inventory, dynamic order-up-to levels work well, and cost surfaces are not unimodal. Supports the reactive policy lever and the choice of a grid search over parameters.
22. **[V]** Chowdhury, P., Paul, S. K., Kaisar, S., & Moktadir, M. A. (2021). COVID-19 pandemic related supply chain studies: A systematic review. *Transportation Research Part E: Logistics and Transportation Review, 148*, Article 102271. https://doi.org/10.1016/j.tre.2021.102271
    Use: recent review. Notes that most studies focus on high-demand essentials, and low-demand industrial items get little attention. Supports the gap.
23. **[V]** Paul, S. K., & Chowdhury, P. (2021). A production recovery plan in manufacturing supply chains for a high-demand item during COVID-19. *International Journal of Physical Distribution & Logistics Management, 51*(2), 104–125. https://doi.org/10.1108/IJPDLM-04-2020-0127
    Use: a demand surge and a supply drop occurring at the same time. Motivates the combined scenario.

## D. Mitigation: multiple suppliers, reserve capacity, inventory

24. **[V]** Minner, S. (2003). Multiple-supplier inventory models in supply chain management: A review. *International Journal of Production Economics, 81–82*, 265–279.
    Use: review of dual sourcing and emergency supply models. Background for the backup supplier lever.
25. **[V]** Lücker, F., Seifert, R. W., & Biçer, I. (2019). Roles of inventory and reserve capacity in mitigating supply chain disruption risk. *International Journal of Production Research, 57*(4), 1238–1249. https://doi.org/10.1080/00207543.2018.1504173
    Use: four strategies (inventory, reserve capacity, mixed, accept the risk). Close in spirit to RQ3.
26. **[V]** Schmitt, A. J., Sun, S. A., Snyder, L. V., & Shen, Z.-J. M. (2015). Centralization versus decentralization: Risk pooling, risk diversification, and supply chain disruptions. *Omega, 52*, 201–212. https://doi.org/10.1016/j.omega.2014.06.002
    Use: the classical risk pooling conclusion reverses under supply disruption. Shows that policies tuned for demand uncertainty can fail under supply uncertainty.

## E. Inventory and supply chains in mining and capital-intensive operations

27. **[V]** Zeng, L., Liu, S. Q., Kozan, E., Corry, P., & Masoud, M. (2021). A comprehensive interdisciplinary review of mine supply chain management. *Resources Policy, 74*, Article 102274. https://doi.org/10.1016/j.resourpol.2021.102274
    Use: main mining review. It covers more than 200 papers and treats inventory control and risk control as separate categories. Use it to show where this paper sits within mining supply chain research.
28. **[V]** Radebe, N., & Chipangamate, N. (2024). Mining industry risks, and future critical minerals and metals supply chain resilience in emerging markets. *Resources Policy, 91*, Article 104887. https://doi.org/10.1016/j.resourpol.2024.104887
    Use: a resilience framework for mining, including machine and systems risks. Supports the industry motivation.
29. **[V]** Huiskonen, J. (2001). Maintenance spare parts logistics: Special characteristics and strategic choices. *International Journal of Production Economics, 71*(1–3), 125–133.
    Use: high criticality, intermittent demand, and the high cost of a stockout for maintenance items. Supports the high shortage cost assumption.
30. **[V]** Bacchetti, A., & Saccani, N. (2012). Spare parts classification and demand forecasting for stock control: Investigating the gap between research and practice. *Omega, 40*(6), 722–737. https://doi.org/10.1016/j.omega.2011.06.008
    Use: gap between research models and practice in spare parts control. Supports the choice to compare simple policies that are actually used in practice.
31. **[V]** Gölbaşı, O. (2019). Effect of spare parts policy on equipment production loss in mining. In E. Widzyk-Capehart, A. Hekmat, & R. Singhal (Eds.), *Proceedings of the 27th International Symposium on Mine Planning and Equipment Selection: MPES 2018* (pp. 489–496). Springer. https://doi.org/10.1007/978-3-319-99220-4_41
    Use: simulation of how a spare parts policy causes production loss in a mine, with random lead times. A direct mining precedent for the simulation approach.
32. **[V] (use with care)** Umetaliev, C. (2025). Inventory management in gold mining industry: Opportunities and challenges. *Advanced Logistic Systems: Theory and Practice, 19*(4), 33–40. https://doi.org/10.32971/als.2025.020
    Use: describes long and uncertain lead times, supplier constraints, and very large numbers of stock items at gold mines. Lower-tier journal, so cite it for descriptive context only.

## F. Simulation methodology and design of experiments

33. **[V]** Law, A. M. (2015). *Simulation modeling and analysis* (5th ed.). McGraw-Hill.
    Use: warm-up period, number of replications, confidence intervals, verification and validation.
34. **[V]** Kleijnen, J. P. C. (2015). *Design and analysis of simulation experiments* (2nd ed.). Springer.
    Use: factorial designs, common random numbers, sensitivity analysis.
35. **[V, check pages]** Kleijnen, J. P. C., Sanchez, S. M., Lucas, T. W., & Cioppa, T. M. (2005). A user's guide to the brave new world of designing simulation experiments. *INFORMS Journal on Computing, 17*(3), 263–289. https://doi.org/10.1287/ijoc.1050.0136
    Use: the choice between finding robust and optimal policies, and design selection for policy comparison.

---

## Notes for the writing stage

- Mining literature on *inventory under disruption* is thin. This supports the research gap, but the paper should say so carefully ("to our knowledge, few studies ...") rather than claim a first.
- Search later if a second precedent is needed: recent simulation-optimisation studies of (s, S) under lead time disruption in IJPE or IJPR from 2021 to 2025.
- Before submission, re-check every DOI by resolving it, and confirm the pages marked above.
