**Executive Memo — Blinkit 10-Minute Delivery Performance**



To: Regional Operations Director



Subject: Operational Improvements to Improve 10-Minute Delivery Performance



Reporting Period: Four weeks



1\. Executive Summary



The analysis evaluated 8,734 clean orders across 28 distinct order dates to understand delivery performance and identify operational improvement opportunities.



The overall on-time delivery rate was 77.90%, meaning approximately 22.10% of clean orders did not meet the 10-minute delivery promise.



Under the stricter definition of strictly less than 10 minutes, the on-time rate was only 65.09%. This highlights the importance of defining the delivery SLA consistently.



The analysis identified evening delivery operations, particularly in Andheri and Koramangala, as major performance bottlenecks.



2\. Key Business Findings

Overall Delivery Performance

Clean orders analysed: 8,734.

Reporting period: 28 distinct order dates.

Standard on-time delivery rate: 77.90%.

Strict on-time delivery rate: 65.09%.

Mean delivery time: 8.74 minutes.

Median delivery time: 9.00 minutes.

Major Operational Bottlenecks



The three worst-performing delivery cells were:



Bottleneck	On-time delivery rate

Andheri	Evening

Koramangala	Evening

Whitefield	Lunch



The weakest overall delivery band was Evening, with an on-time delivery rate of 54.23%.



Fruits \& Vegetables was the weakest-performing category, with an on-time delivery rate of 62.82%.



Andheri had the lowest overall cluster on-time rate at 64.94%.



Statistical Findings



The first Welch test found a statistically significant difference between bottleneck orders and other orders. Mean delivery time was 12.09 minutes for bottleneck orders compared with 8.14 minutes for other orders.



The second Welch test comparing Thane and Powai produced a p-value of 0.2697. Therefore, there was insufficient evidence at the 0.05 significance level to conclude that Thane was faster than Powai.



The first test should be interpreted cautiously because the bottleneck cells were selected based on their poor performance.



3\. Regression Findings



The final regression model explained approximately 67.90% of the variation in delivery time.



The model identified the following positive associations with delivery time:



Predictor	Coefficient

Items	0.3472

Distance (km)	2.0674

Evening peak	2.5454

Fruits \& Vegetables	1.5656



The correlation between riders per open order and evening peak was -0.9607. Because these predictors carried highly overlapping information, riders per open order was removed from the final model.



The residual analysis identified Andheri as the only flagged cluster, with a mean residual of +0.9345 minutes. This suggests that additional local factors are contributing to delays beyond those captured by the regression model.



4\. Recommended Operational Improvements



Three operational improvements were estimated using the final regression coefficients.



Operational improvement	Estimated minutes saved

Reduce delivery radius by 0.5 km	9,028.50

Add evening peak rider capacity	7,017.75

Improve Fruits \& Vegetables picking	2,960.51



These are model-based estimates, not guaranteed savings.



Recommended implementation priorities



Priority 1: Evening peak capacity improvement



Conduct a controlled pilot in evening peak operations, particularly in Andheri and Koramangala. These locations have the weakest evening delivery performance.



Priority 2: Shorter delivery radius



Evaluate tighter delivery allocation and service coverage to reduce travel distances. The model estimates the largest potential minutes saved from this intervention.



Priority 3: Fruits \& Vegetables picking improvement



Review store-level picking, packing and preparation processes to reduce delays for fruits-and-vegetables orders.



5\. Recommended Experiment



Before implementing additional evening peak capacity across all locations, conduct a randomised A/B experiment.



Control group: Existing evening peak rider capacity.

Test group: Additional evening peak rider capacity.

Randomisation: Randomly assign comparable store-day or operational shifts, stratified by store and day of week.

Primary metric: Mean delivery time in minutes.

H0: Mean delivery time in the test group is greater than or equal to the control group.

H1: Mean delivery time in the test group is lower than the control group.

Significance level: Alpha = 0.05.



Monitor on-time delivery rate, strict on-time delivery rate and median delivery time as guardrails.



6\. Management Recommendation



The regional operations team should prioritise investigating evening delivery operations in Andheri and Koramangala, while testing additional rider capacity through a controlled experiment.



In parallel, the team should evaluate delivery-radius optimisation and improvements to Fruits \& Vegetables picking processes.



Andheri requires further investigation because its positive residual indicates that the current regression model does not fully explain its delivery delays.



The objective should be to improve the 10-minute on-time delivery rate without compromising median delivery time, the stricter interpretation of the SLA or the quality of the customer experience.



Final recommendation: Begin with an evening peak capacity pilot, validate its impact through randomised testing, and use the results to guide wider operational investment.

