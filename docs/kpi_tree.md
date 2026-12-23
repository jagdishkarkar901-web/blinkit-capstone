KPI Tree — On-Time Delivery Rate

1\. North Star



On-time delivery rate (on\_time\_pct) = 77.90%



Formula: mean(on\_time) × 100

Definition: Percentage of clean orders delivered in 10 minutes or less.

Calculation: 6,800 / 8,734 × 100 = 77.90%

Owner: Delivery Operations Manager.

2\. Influencing Metrics



These operational metrics influence the North Star and can be monitored or improved by the responsible teams.



A. Evening peak order share

Metric: Evening peak order share

Formula: evening\_peak\_orders / rows\_clean × 100

Calculation: 2,757 / 8,734 × 100 = 31.58%

Owner: Workforce and Capacity Planning Manager.

Impact: A higher evening peak share can increase rider demand and delivery congestion, potentially reducing the on-time delivery rate if sufficient capacity is not available.

B. Fruits and vegetables order share

Metric: Fruits and vegetables order share

Formula: fruits\_veg\_orders / rows\_clean × 100

Calculation: 1,891 / 8,734 × 100 = 21.66%

Owner: Category Operations Manager.

Impact: Changes in the share of fruits and vegetables orders can affect picking, packing and handling times, influencing the overall on-time delivery rate.

C. Mean delivery time

Metric: Mean delivery time

Column: mean\_delivery\_min

Formula: mean(delivery\_min)

Value: 8.74 minutes.

Owner: Last-Mile Delivery Operations Manager.

Impact: Reducing average delivery time generally improves the probability that orders are delivered within the 10-minute SLA.

D. Average daily order volume

Metric: Average daily order volume

Formula: rows\_clean / distinct\_order\_dates

Calculation: 8,734 / 28 = 311.93 orders per day

Owner: Demand and Capacity Planning Manager.

Impact: Higher daily order volume can increase workload for stores and delivery partners, potentially reducing on-time performance when capacity does not increase accordingly.

3\. Guardrail Metrics



Guardrails ensure that improving the North Star does not damage other important aspects of delivery performance or data quality.



A. Strict on-time delivery rate

Metric: on\_time\_pct\_strict

Formula: mean(on\_time\_strict) × 100

Value: 65.09%.

Owner: Service Quality Manager.

Risk: Pushing the standard on-time rate by concentrating on orders that barely meet the 10-minute threshold could reduce performance against the stricter under-10-minute interpretation of the promise.

B. Median delivery time

Metric: median\_delivery\_min

Formula: median(delivery\_min)

Value: 9.00 minutes.

Owner: Last-Mile Performance Manager.

Risk: Improving the percentage of orders within 10 minutes while allowing slower deliveries elsewhere could increase the median delivery time and weaken typical customer experience.

C. Blank delivery time share

Metric: Blank delivery time share

Formula: blank\_delivery\_min / rows\_after\_dedupe × 100

Calculation: 266 / 9,000 × 100 = 2.96%

Owner: Data Quality Manager.

Risk: Pressure to improve the on-time rate could encourage incomplete delivery records to be excluded or inadequately captured, hiding poor performance and reducing measurement reliability.

4\. KPI Tree Summary



North Star: On-time delivery rate = 77.90%



Influencing metrics:

Evening peak order share = 31.58%

Fruits and vegetables order share = 21.66%

Mean delivery time = 8.74 minutes

Average daily order volume = 311.93 orders/day

Guardrails:

Strict on-time delivery rate = 65.09%

Median delivery time = 9.00 minutes

Blank delivery time share = 2.96%

5\. Nature of the KPI Tree



This KPI tree is descriptive because it explains what happened in the historical cleaned order data and identifies the operational metrics associated with on-time delivery performance. Part C adds the subsequent analysis and recommendations for improving operational performance using the KPI definitions and cleaned dataset established in Part A.

