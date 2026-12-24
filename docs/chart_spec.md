Chart Specification — Blinkit Delivery Operations

Chart 1: Worst-Performing Cluster and Time-Band Combinations



Question answered: Where is the 10-minute delivery promise breaking most severely?



Chart type: Horizontal bar chart.



Justification rule: Comparison. A horizontal bar chart makes it easy to compare on-time delivery rates across different cluster-band combinations and identify the worst performers.



Data source: outputs/part\_b\_results.txt and outputs/part\_b\_cell\_table.csv.



Axes:



X-axis: On-time delivery rate (%).

Y-axis: Cluster and delivery band.



Zero baseline: Yes. The horizontal axis must start at zero because truncating a percentage scale can exaggerate differences between operational cells. A zero baseline avoids a lie factor greater than 1 caused by axis truncation.



Colour:



Use a colour-blind-friendly sequential palette.

Use darker saturation for lower on-time performance.

Keep the same colour scale across all cells.

Do not use a rainbow palette.



Values to display:



Cluster and band	On-time delivery rate

Andheri | Evening	8.26%

Koramangala | Evening	30.58%

Whitefield | Lunch	51.50%

Powai | Evening	70.17%



Interpretation: Andheri | Evening is the most severe bottleneck, with an on-time rate of only 8.26%. The fourth-lowest cell is substantially better at 70.17%.



Chart 2: Estimated Minutes Saved by Operational Fix



Question answered: Which three operational improvements offer the largest estimated delivery-time benefit?



Chart type: Horizontal bar chart.



Justification rule: Comparison. The chart compares the estimated total minutes saved by three proposed interventions.



Data source: outputs/part\_c\_results.txt.



Axes:



X-axis: Estimated minutes saved across four weeks (minutes).

Y-axis: Operational improvement.



Zero baseline: Yes. The horizontal axis must start at zero because the magnitude of the estimated benefit is important for comparing the interventions. A truncated baseline could exaggerate the differences and create a lie factor greater than 1.



Colour:



Use a colour-blind-friendly palette.

Use one distinct but consistent hue per intervention.

Use darker saturation to highlight the largest estimated benefit.

Avoid rainbow colours.



Values to display:



Operational improvement	Estimated minutes saved

Shorter delivery radius by 0.5 km	9,028.50

Evening peak capacity	7,017.75

Fruits and vegetables picking	2,960.51



Interpretation: Shorter delivery radius has the largest model-based estimated benefit, followed by evening peak capacity and improved fruits-and-vegetables picking. These are estimates based on regression coefficients and are not guaranteed causal savings.



Chart 3: Weakest Operational Performance Dimensions



Question answered: Which delivery band, product category and cluster require additional operational investigation?



Chart type: Horizontal bar chart with three clearly labelled groups.



Justification rule: Comparison. The chart compares the weakest-performing dimension within each operational category: delivery band, product category and cluster.



Data source: outputs/part\_b\_results.txt.



Axes:



X-axis: On-time delivery rate (%).

Y-axis: Operational dimension and corresponding lowest-performing value.



Zero baseline: Yes. The percentage axis starts at zero so the displayed differences are not exaggerated by truncating the scale. This keeps the lie factor at 1 for the linear comparison.



Colour:



Use a colour-blind-friendly categorical palette.

Use one hue for delivery band, another for product category and another for cluster.

Use consistent saturation and avoid rainbow palettes.

Include direct labels so the different dimensions cannot be confused.



Values to display:



Dimension	Lowest-performing value	On-time delivery rate

Delivery band	Evening	54.23%

Product category	Fruits \& Vegetables	62.82%

Cluster	Andheri	64.94%



Interpretation: Evening is the weakest delivery band, Fruits \& Vegetables is the weakest product category, and Andheri is the weakest cluster overall. These aggregated results provide context for the more specific cluster-band bottlenecks in Chart 1.



Dashboard Layout and Interaction



The three charts should use a tiled dashboard layout rather than floating elements. Chart 1 should occupy the largest area because identifying the worst-performing delivery locations and time bands is the primary operational decision. Chart 2 should sit beside or below it to show the estimated improvement opportunities, while Chart 3 should provide supporting context about the weakest operational dimensions.



The reader should receive a delivery-band and cluster filter, allowing the regional operations director to explore relevant locations and time periods. Selecting a cluster or band in Chart 1 should filter the other charts wherever the underlying data supports that comparison. The estimated-fix chart should retain its original model-based totals and must not imply that those estimates have been recalculated for a filtered subset.

