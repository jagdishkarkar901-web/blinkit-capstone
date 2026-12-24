Guided Run — With Agent Specification and Grounding Pack

Assistant Used



ChatGPT Free



First Message Sent :- Please read the agent specification and grounding pack below and follow them for the rest of this chat.Reply only with "Ready".



The complete contents of:



agent/agent\_spec.md

agent/grounding\_pack.md

Exact Question Sent



Reply to first message :- Ready



Second Message :- "Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?"



Verbatim Assistant Reply to second message:-



Blinkit Delivery Operations: Mumbai and Bengaluru



1\. Executive summary



Blinkit's 10-minute delivery promise is breaking most severely in Andheri during the evening peak, followed by Koramangala during the evening and Whitefield during lunch.



The analysis covers 8,734 cleaned orders across 28 distinct order dates.



Three operational improvements should be prioritised:



1\. Shorten delivery radii in underperforming areas.

2\. Improve evening delivery capacity.

3\. Improve Fruits \& Vegetables picking operations.



The regression model estimates these interventions have the largest potential delivery-time improvements. These are model-based estimates, not guaranteed savings or experimentally proven effects.



2\. Delivery performance and North Star KPI



The official North Star KPI is:



Standard on-time delivery rate = percentage of orders delivered within 10 minutes (delivery\_min ≤ 10).



Standard on-time rate



77.90%



Delivery ≤ 10 minutes



Strict on-time rate



65.09%



Delivery under 10 minutes



Mean delivery time



8.74 min



Median delivery time



9 min



Analysis population



8,734 clean orders | 28 dates



Data quality reconciliation:



\- Raw orders: 9,060.

\- Duplicate rows removed: 60.

\- Clean orders available: 8,734.



The standard SLA is 77.90%, meaning approximately 22.10% of clean orders missed the 10-minute threshold.



The strict SLA is reported separately and should not replace the official KPI.



3\. Three worst-performing operational bottlenecks



The bottleneck ranking applies the minimum 150-order sample filter.



Why it takes 1 hr to travel 7 kms in Andheri East | Mumbai news



1\. Andheri | Evening



8.26%



On-time delivery rate



Most severe bottleneck. Only a small proportion of orders meet the standard SLA.



Koramangala Bangalore (2026) – Best of TikTok, Instagram \& Reddit Travel Guide



2\. Koramangala | Evening



30.58%



On-time delivery rate



Significant evening performance weakness in Bengaluru.



Why Whitefield is One of the Best Places to Live in Bangalore - Pros, Cons, Amenities, \& Rates



3\. Whitefield | Lunch



51.50%



On-time delivery rate



Lunch-period bottleneck requiring investigation.



These three cells contain 1,323 orders collectively.



Additional performance signals:



Operational segment | On-time rate

Evening delivery band | 54.23%

Fruits \& Vegetables | 62.82%

Andheri cluster overall | 64.94%

Powai evening | 70.17%



Interpretation: Evening operations are the clearest cross-cutting weakness. Fruits \& Vegetables also underperform the overall standard SLA.



4\. Statistical evidence and limitations



Hypothesis tests



The project uses a significance threshold of α = 0.05.



Test | One-tailed p-value | Decision

Test 1 | 0.000 (reported) | Reject H0

Test 2 | 0.269667 | Fail to reject H0



Interpretation:



\- Test 1 provides statistical evidence against its null hypothesis. However, the three worst-performing cells were selected using the same performance data. This selection bias may overstate the strength of the evidence.

\- Test 2 does not provide sufficient evidence to reject its null hypothesis. This does not establish that the groups are equal.



The detailed hypothesis definitions and sample limitations should accompany any formal statistical presentation.



Regression evidence



Final regression model



0.679



R-squared



The model explains approximately 67.9% of observed variation in delivery time.



Predictor | Coefficient

Evening peak | +2.545

Distance | +2.067

Fruits \& Vegetables | +1.566



These coefficients indicate positive associations with delivery time, conditional on the model specification. They do not prove causation.



Another important finding:



\- Correlation between riders per open order and evening peak: -0.960749.



This indicates a strong negative association, but does not independently establish that rider availability causes the evening delays.



Andheri residual analysis



Andheri has a mean residual of +0.934512 minutes.



This indicates that actual delivery times are higher than the model's predictions on average in this cluster.



It suggests that additional local operational factors may not be fully captured by the regression model.



5\. Three recommended operational improvements in priority order



The model estimates the following potential delivery-time improvements:



Estimated improvement ranking



Model-estimated aggregate minutes saved



Shorter delivery radius



9,028.50 min



Evening capacity



7,017.75 min



Fruits \& Vegetables picking



2,960.51 min



Priority 1 — Shorten delivery radius



Operational problem: Longer delivery distances are associated with longer delivery times.



Supporting evidence:



\- Distance coefficient: +2.067438.

\- Model-estimated improvement: 9,028.50 minutes.

\- Andheri evening on-time performance: 8.26%.



Recommended intervention:



\- Pilot a shorter delivery radius in Andheri.

\- Evaluate the same intervention in Koramangala.

\- Compare delivery performance before and after implementation.



Expected benefit: The largest model-estimated aggregate time improvement.



Validation method:



\- Compare pilot and control areas.

\- Measure standard on-time delivery rate.

\- Monitor strict on-time delivery and median delivery time.

\- Track missing delivery-time records.



Priority 2 — Improve evening delivery capacity



Operational problem: Evening delivery performance is substantially weaker than overall performance.



Supporting evidence:



\- Evening on-time rate: 54.23%.

\- Evening peak orders: 2,757.

\- Evening peak regression coefficient: +2.545428.

\- Correlation between riders per open order and evening peak: -0.960749.

\- Model-estimated improvement: 7,017.75 minutes.



Recommended intervention:



\- Conduct an evening capacity pilot.

\- Evaluate rider availability relative to open orders.

\- Prioritise measurement in Andheri and Koramangala.

\- Assess whether capacity changes correspond with better delivery performance.



Expected benefit: Potential reduction in evening delivery delays.



Validation method:



\- Compare treatment and control periods.

\- Monitor rider availability per open order.

\- Track evening on-time delivery rates.

\- Check whether improvement persists across multiple operating dates.



Priority 3 — Improve Fruits \& Vegetables picking



Operational problem: Fruits \& Vegetables orders have weaker delivery performance.



Supporting evidence:



\- Category on-time rate: 62.82%.

\- Total Fruits \& Vegetables orders: 1,891.

\- Regression coefficient: +1.565580.

\- Model-estimated improvement: 2,960.51 minutes.



Recommended intervention:



\- Investigate picking-related delays.

\- Review picking workflow and order preparation time.

\- Pilot process improvements for Fruits \& Vegetables orders.



Expected benefit: Potential reduction in order preparation delays and overall delivery time.



Validation method:



\- Compare picking and preparation times before and after the intervention.

\- Measure category-level on-time performance.

\- Check whether improvements translate into better overall delivery performance.



6\. Risks, guardrails and next steps



Key risks



1\. Causality risk: Regression estimates are associations, not guaranteed intervention outcomes.

2\. Selection bias: The worst-performing cells were selected based on the same data used for statistical testing.

3\. Local variation: Andheri's positive residual suggests additional unexplained factors.

4\. Implementation uncertainty: Costs, operational feasibility and achievable capacity improvements are not quantified in the supplied results.

5\. Service quality risk: Improvements in average delivery time must not conceal deterioration in other service metrics.



Recommended management guardrails



Every pilot should monitor:



KPI | Monitoring purpose

Standard on-time rate | Protect official 10-minute SLA

Strict on-time rate | Monitor stricter delivery performance

Median delivery time | Detect changes in typical experience

Missing delivery-time data | Protect data quality



Next steps



1\. Regional operations teams should validate the three bottleneck cells using approved aggregated operational data.

2\. Design controlled pilots for shorter delivery radii, evening capacity and picking improvements.

3\. Establish comparable treatment and control groups.

4\. Define success thresholds before launching each pilot.

5\. Review results before authorising wider implementation.



Final management recommendation



Start with Andheri evening because its 8.26% on-time rate represents the most severe identified service failure. Prioritise shorter delivery radii, followed by evening capacity improvements and Fruits \& Vegetables picking interventions.



The regional operations director should approve pilot design, resource allocation and any subsequent operational rollout. No intervention should be treated as proven until validated through controlled experimentation.





Observation



This run used the agent specification and grounding pack to constrain the assistant to verified project data, defined business rules and explicit privacy and decision-making guardrails.

