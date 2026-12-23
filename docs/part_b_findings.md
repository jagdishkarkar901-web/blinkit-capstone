Part B Findings — Where the Delivery Promise Breaks

(a) Three Bottleneck Patterns



The analysis identified 24 cluster-and-band cells with at least 150 orders. The three worst-performing cells were identified by combining the delivery cluster and time band.



The three bottleneck patterns are:



Andheri | Evening: On-time delivery rate of 8.26%.

Koramangala | Evening: On-time delivery rate of 30.58%.

Whitefield | Lunch: On-time delivery rate of 51.50%.



Together, these three bottleneck cells contained 1,323 orders.



The fourth-lowest cell was Powai | Evening, with an on-time delivery rate of 70.17%.



The difference between the third bottleneck and the fourth-lowest cell is 18.67 percentage points (70.17% − 51.50%). This indicates a noticeable performance gap between the three worst-performing cells and the next-lowest cell.



Andheri | Evening is the most serious bottleneck, with only 8.26% of orders delivered within the 10-minute SLA. This suggests that evening delivery operations in Andheri require particular attention.



(b) Lowest Band, Category and Cluster



The lowest-performing delivery band was Evening, with an on-time delivery rate of 54.23%.



The lowest-performing product category was Fruits \& Vegetables, with an on-time delivery rate of 62.82%.



The lowest-performing cluster was Andheri, with an on-time delivery rate of 64.94%.



Looking only at cluster-level averages could hide important operational problems because a cluster may have an acceptable overall performance while experiencing serious delays during a particular time band. For example, Andheri has an overall on-time delivery rate of 64.94%, but its evening cell performs much worse at only 8.26%. The cluster-and-band analysis therefore reveals a bottleneck that the overall cluster average alone would conceal.



(c) On-Time Definition and the SLA Boundary



Part A calculated the standard on-time delivery rate (on\_time\_pct) as 77.90%, using the definition delivery\_min <= 10.



The stricter on-time delivery rate (on\_time\_pct\_strict) was 65.09%, using the definition delivery\_min < 10.



The difference is 12.81 percentage points (77.90% − 65.09%).



This difference demonstrates why the delivery promise must be explicitly defined. An order delivered in exactly 10 minutes counts as on time under the <= 10 definition but does not count under the < 10 definition. Therefore, the business should clearly communicate that the SLA means delivery within 10 minutes or less to avoid inconsistent performance reporting.



(d) Test 1 — Bottleneck Orders Versus Other Orders



The first Welch test compares the delivery times of orders outside the three bottleneck cells against orders inside those cells.



Hypotheses:



Null hypothesis (H0): Mean delivery time of other orders is greater than or equal to mean delivery time of bottleneck orders.

Alternative hypothesis (H1): Mean delivery time of other orders is lower than mean delivery time of bottleneck orders.



Test results:



Mean delivery time of other orders: 8.14 minutes.

Mean delivery time of bottleneck orders: 12.09 minutes.

Test statistic (t): -52.85.

Degrees of freedom: 1,676.24.

One-tailed p-value: 0.0 (as printed by the output).

Significance level: Alpha = 0.05.

Decision: Reject H0.



Since the p-value is below 0.05, there is statistically significant evidence that orders outside the three bottleneck cells have lower average delivery times than orders inside those cells.



A Type I error would mean concluding that bottleneck orders are genuinely slower than other orders when, in reality, there is no true difference in the tested direction. In business terms, management might unnecessarily allocate additional riders or operational resources to these locations.



However, the p-value may overstate the evidence because the three bottleneck cells were selected specifically because they had the worst on-time delivery rates. Testing the same selected groups against the remaining orders introduces selection bias, making the comparison less like a fair, pre-planned statistical test.



(e) Test 2 — Thane Versus Powai



The second Welch test compares average delivery times between Thane and Powai.



Hypotheses:



Null hypothesis (H0): Mean delivery time in Thane is greater than or equal to mean delivery time in Powai.

Alternative hypothesis (H1): Mean delivery time in Thane is lower than mean delivery time in Powai.



Test results:



Mean delivery time in Thane: 8.26 minutes.

Mean delivery time in Powai: 8.31 minutes.

Test statistic (t): -0.61.

Degrees of freedom: 2,882.78.

One-tailed p-value: 0.2697.

Significance level: Alpha = 0.05.

Decision: Fail to reject H0.



Since the p-value of 0.2697 is greater than 0.05, there is insufficient statistical evidence to conclude that Thane has a lower average delivery time than Powai.



Failing to reject H0 does not prove that Thane and Powai have equal delivery times. It only means that the available evidence is insufficient to establish that Thane is faster than Powai at the chosen significance level.



A Type II error would mean failing to identify a genuine situation in which Thane has a lower average delivery time than Powai. This could cause management to overlook a real operational performance difference between the two clusters.



(f) Correlation Does Not Prove Causation



The cell-level analysis identifies where the delivery promise breaks, but it does not establish why those delays happen. These patterns represent associations rather than proof of cause and effect. A possible lurking variable is traffic congestion, which may independently affect delivery times across different clusters and delivery bands.



Overall Conclusion



The Part B analysis identifies Andheri | Evening as the most serious bottleneck, with an on-time delivery rate of only 8.26%, followed by Koramangala | Evening at 30.58% and Whitefield | Lunch at 51.50%.



Evening is the weakest overall delivery band, while Fruits \& Vegetables is the weakest product category. The first Welch test confirms a statistically significant difference between the selected bottleneck orders and other orders, although selection bias limits the strength of that evidence. The second test does not establish that Thane is faster than Powai.



These findings provide the operational foundation for Part C, which investigates potential drivers of delivery time using regression analysis and estimates possible operational improvements.

