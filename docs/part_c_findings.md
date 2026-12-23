Part C Findings — What Drives Delivery Time?

(a) Three Operational Fixes in Priority Order



The regression analysis identifies three potential operational improvements, ranked by their estimated total delivery minutes saved across the four-week dataset.



1\. Shorter delivery radius (0.5 km reduction)

Estimated minutes saved: 9,028.50 minutes.

Formula: coef\_distance\_km × 0.5 × model\_n

Calculation: 2.067438 × 0.5 × 8,734 = 9,028.50 minutes.

This is the largest estimated opportunity in the model.

It addresses distance-related delivery delays identified in Part B by reducing the distance travelled for orders.

2\. Evening peak capacity improvement

Estimated minutes saved: 7,017.75 minutes.

Formula: coef\_evening\_peak × evening\_peak\_orders

Calculation: 2.545428 × 2,757 = 7,017.75 minutes.

This addresses evening peak bottlenecks identified in Part B, where high order demand can create delivery capacity pressure.

Additional rider capacity during evening peak periods could help reduce delivery delays.

3\. Fruits and vegetables picking improvement

Estimated minutes saved: 2,960.51 minutes.

Formula: coef\_fruits\_veg × fruits\_veg\_orders

Calculation: 1.565580 × 1,891 = 2,960.51 minutes.

This improvement targets additional picking and handling time associated with fruits and vegetables orders.

Better picking processes and store-level preparation can help reduce delays before dispatch.

Recommended operational priority



Although shorter delivery radius ranks first by estimated minutes saved, I recommend prioritising evening peak capacity as the first operational pilot, followed by shorter delivery radius and fruits-and-vegetables picking improvements.



Evening capacity is a more directly testable operational intervention, whereas reducing delivery radius may require changes to service coverage and customer allocation. The estimated minutes saved are regression-based estimates, not guaranteed savings, and should not be interpreted as proven causal effects.



The recommended implementation order is therefore:



Evening peak capacity.

Shorter delivery radius.

Fruits and vegetables picking.

(b) Full Model Versus Final Model



The full regression model included five predictors:



items

distance\_km

evening\_peak

fruits\_veg

riders\_per\_open\_order



The full model achieved an R-squared of 0.6792, meaning it explained approximately 67.92% of the variation in delivery time.



The correlation between riders\_per\_open\_order and evening\_peak was -0.9607, indicating a very strong negative relationship between these predictors.



The full model produced the following coefficients:



Evening peak coefficient: 2.7852

Riders per open order coefficient: 0.2662



The strong correlation indicates multicollinearity because these predictors carry overlapping information. Including both can make individual coefficients unstable and their interpretation misleading.



The final model removed riders\_per\_open\_order because it is a ratio influenced by demand rather than a directly controlled operational lever, and it substantially overlaps with evening peak.



The final model included four predictors and achieved an R-squared of 0.6790, explaining approximately 67.90% of delivery-time variation.



The final model coefficients were:



Predictor	Coefficient	P-value

Intercept	2.4396	0.0000

Items	0.3472	0.0000

Distance (km)	2.0674	0.0000

Evening peak	2.5454	0.0000

Fruits and vegetables	1.5656	0.0000



The small change in R-squared from 0.6792 to 0.6790 indicates that removing rider availability retained almost all the explanatory power of the full model.



The coefficient on riders per open order should not be interpreted as evidence that increasing rider availability increases delivery time. Its strong correlation with evening peak makes its individual effect difficult to separate. Removing it produces a simpler and more operationally interpretable model.



(c) Cluster Residual Analysis



The residual analysis identified Andheri as the cluster with a mean residual above the +0.5-minute threshold.



Top residual cluster: Andheri.

Mean residual: +0.9345 minutes.

Flagged clusters: Andheri.



A positive residual means actual delivery time is higher than the model predicts.



The result indicates that orders in Andheri take approximately 0.93 minutes longer on average than predicted by the final regression model.



This suggests that the four selected predictors do not fully explain delivery delays in Andheri. Possible missing factors include local traffic conditions, store preparation efficiency, rider availability, parking difficulties or delivery-area congestion.



The residual does not establish the cause of the additional delay. Further investigation is needed to identify the specific operational issue in Andheri.



(d) Randomised A/B Experiment for the First Operational Pilot



The recommended first pilot is to improve evening peak delivery capacity.



Experiment design



Objective: Determine whether adding rider capacity during evening peak periods reduces average delivery time.



Randomisation unit: Randomly assign eligible evening peak store-day or comparable operational shifts to control and test groups, with randomisation stratified by store and day of week where practical.



Control group: Existing evening peak rider capacity and normal delivery operations.



Test group: Additional rider capacity during evening peak periods, while keeping other operational processes unchanged.



Primary metric: Mean delivery time in minutes for eligible evening peak orders.



Significance level: Alpha = 0.05.



Hypotheses

Null hypothesis (H0): Mean delivery time in the test group is greater than or equal to mean delivery time in the control group.

Alternative hypothesis (H1): Mean delivery time in the test group is lower than mean delivery time in the control group.



If the experiment produces a p-value below 0.05, reject H0 and conclude that the test provides statistically significant evidence that additional evening peak capacity reduces average delivery time.



If the p-value is 0.05 or higher, fail to reject H0; this does not prove that additional capacity has no effect.



Experiment caveat



The regression results show associations rather than causation. Randomisation helps establish whether additional rider capacity causes an improvement, but spillovers between shifts, changes in order demand and differences in store conditions must be controlled or monitored.



The experiment should also monitor the on-time delivery rate, strict on-time delivery rate and median delivery time as guardrails to ensure that improvements in average delivery time do not damage the customer delivery promise.



Conclusion



The final regression model explains approximately 67.90% of delivery-time variation. Distance, evening peak demand and fruits-and-vegetables picking represent three potential operational improvement areas.



The analysis identifies Andheri as a cluster with unexplained delivery delays, suggesting the need for further local investigation.



The recommended next step is to conduct a randomised evening peak capacity experiment before implementing the improvement across all locations. This will help establish whether the estimated operational benefit translates into a genuine improvement in delivery performance.

