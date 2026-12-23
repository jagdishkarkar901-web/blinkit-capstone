Data Dictionary — Blinkit Orders



This dictionary documents the 11 original columns in data/orders\_raw.csv, including their meanings, units, owning teams and data-quality risks.



Table	Column	Meaning	Unit or allowed values	Owning team	Data-quality risk

orders\_raw	order\_id	Unique identifier assigned to each customer order.	Unique order ID (string/integer)	Order Management Team	60 exact duplicate rows were identified and removed; duplicate IDs may also affect order-level counting.

orders\_raw	store\_id	Identifier of the store fulfilling the order.	Store ID (integer/category)	Store Operations Team	Store IDs are identifiers, not quantities; summing them or treating them as continuous numeric values can produce misleading analysis.

orders\_raw	cluster	Delivery-area or store-location cluster associated with an order.	Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout	Regional Operations Team	17 distinct raw spellings were found before standardisation, including inconsistent spelling, case and whitespace. These were standardised to 6 clusters.

orders\_raw	city	City in which the order was placed and delivered.	Mumbai, Bengaluru	City Operations Manager	Incorrect or inconsistent city labels can cause orders to be assigned to the wrong city and distort city-level comparisons.

orders\_raw	category	Product category associated with the order.	Product category (text)	Category Operations Team	10 distinct raw spellings were found before standardisation due to formatting and spelling variations; standardisation reduced them to 5 categories.

orders\_raw	order\_ts	Timestamp representing when the customer placed the order.	Date and time	Order Management Team	Invalid timestamp formats or incorrect timestamps can distort order-hour, order-date and peak-period analysis.

orders\_raw	items	Number of items included in an order.	Non-negative item count	Inventory Operations Team	Unusually large or incorrectly recorded item counts can distort workload and picking-effort analysis.

orders\_raw	distance\_km	Distance associated with delivering an order.	Kilometres (km)	Last-Mile Delivery Operations Team	42 impossible values greater than 10 km were identified and replaced with the median valid distance of 1.8 km.

orders\_raw	riders\_per\_open\_order	Rider availability relative to open orders, representing delivery capacity pressure.	Numeric ratio	Workforce and Capacity Planning Team	Incorrect or extreme ratios can misrepresent rider capacity and lead to misleading conclusions about delivery congestion.

orders\_raw	delivery\_min	Time taken to deliver an order.	Minutes	Last-Mile Delivery Operations Team	266 blank values and 23 impossible values greater than 90 minutes were identified; impossible values were replaced with the valid median of 9 minutes, and blank rows were dropped.

orders\_raw	order\_date	Calendar date derived from order\_ts during cleaning.	Date (YYYY-MM-DD)	Data Analytics Team	Incorrect timestamp parsing or timezone handling can assign orders to the wrong calendar date and distort daily order counts.

Data Dictionary Notes

The raw dataset contains 11 columns.

Seven additional derived columns are created during Part A: order\_date, order\_hour, band, on\_time, on\_time\_strict, fruits\_veg, and evening\_peak. Note that order\_date appears in the supplied header, so confirm whether it was already present in the raw CSV or added by an earlier generation step.

Exact duplicate rows are removed before defect counts are calculated.

The valid median delivery time is 9.0 minutes.

The valid median delivery distance is 1.8 km.

Blank delivery times are excluded from the cleaned analysis dataset.

The SLA considers an order on time when delivery\_min <= 10.

