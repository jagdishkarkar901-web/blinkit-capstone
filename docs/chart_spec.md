Chart Specification — Blinkit Delivery Performance

Chart 1: Overall On-Time Delivery Rate



Chart type: KPI Card



Purpose: Display the overall percentage of orders delivered within the 10-minute SLA.



Data source: outputs/part\_a\_results.txt



Metric: on\_time\_pct



Value: 77.90%



Supporting metric: on\_time\_pct\_strict = 65.09%.



Business insight: The standard on-time delivery rate is 77.90%, but the stricter interpretation produces 65.09%. The SLA definition must therefore be clearly communicated.



Chart 2: On-Time Delivery Rate by Delivery Band



Chart type: Bar Chart



Data source: outputs/part\_b\_band\_table.csv



X-axis: Delivery band.



Y-axis: On-time delivery percentage.



Metric: on\_time\_pct.



Sorting: Ascending order of on-time delivery percentage.



Business insight: Evening is the weakest delivery band, with an on-time delivery rate of 54.23%. This indicates that evening operations require additional attention and capacity planning.



Chart 3: Three Worst-Performing Delivery Cells



Chart type: Horizontal Bar Chart



Data source: outputs/part\_b\_cell\_table.csv



X-axis: On-time delivery percentage.



Y-axis: Cluster and delivery band (cell).



Data points:



Andheri | Evening: 8.26%.

Koramangala | Evening: 30.58%.

Whitefield | Lunch: 51.50%.



Business insight: Andheri | Evening is the most serious bottleneck. The large performance difference between the first and third bottlenecks suggests that operational improvements should be prioritised by location and time band.



Chart 4: On-Time Delivery Rate by Product Category



Chart type: Bar Chart



Data source: outputs/part\_b\_category\_table.csv



X-axis: Product category.



Y-axis: On-time delivery percentage.



Sorting: Ascending order.



Business insight: Fruits \& Vegetables has the lowest on-time delivery rate at 62.82%. This suggests that picking and preparation processes may need improvement.



Chart 5: Delivery Time Regression Coefficients



Chart type: Horizontal Bar Chart



Data source: outputs/part\_c\_regression.csv



X-axis: Regression coefficient in minutes.



Y-axis: Predictor.



Predictors:



Items: 0.3472.

Distance (km): 2.0674.

Evening peak: 2.5454.

Fruits \& Vegetables: 1.5656.



Business insight: Evening peak has the largest positive coefficient among the four final predictors, followed by distance and fruits-and-vegetables orders. These are associations from the regression model, not proven causal effects.



Chart 6: Estimated Minutes Saved by Operational Fix



Chart type: Horizontal Bar Chart



Data source: outputs/part\_c\_results.txt



X-axis: Estimated minutes saved.



Y-axis: Operational improvement.



Values:



Shorter delivery radius (0.5 km): 9,028.50 minutes.

Evening peak capacity: 7,017.75 minutes.

Fruits and vegetables picking: 2,960.51 minutes.



Business insight: Reducing delivery distance has the largest estimated benefit, followed by evening peak capacity and improved picking processes. These estimates should be validated through controlled operational experiments.



Chart 7: Mean Residual by Cluster



Chart type: Horizontal Bar Chart



Data source: outputs/part\_c\_residual\_by\_cluster.csv



X-axis: Mean residual in minutes.



Y-axis: Cluster.



Reference line: +0.5 minutes.



Business insight: Andheri has a mean residual of +0.9345 minutes, exceeding the +0.5-minute threshold. This indicates that the final model does not fully explain delivery delays in Andheri and further investigation is required.



Dashboard Design Recommendation



The dashboard should be organised into three sections:



Overall Performance: Overall on-time delivery rate and strict on-time delivery rate.

Operational Bottlenecks: Performance by delivery band, category, cluster and cluster-band combination.

Improvement Opportunities: Regression coefficients, estimated minutes saved and cluster residuals.



All charts should clearly display their metric definitions, units, data sources and reporting period. The dashboard should distinguish descriptive results from regression-based estimates and avoid presenting estimated minutes saved as guaranteed operational improvements.

