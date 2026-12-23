Blinkit 10-Minute Delivery Performance Analysis

1\. Project Overview



This project analyses Blinkit's 10-minute delivery performance to identify operational bottlenecks, understand the factors influencing delivery time, and recommend improvements to increase the on-time delivery rate.



The analysis covers order data across Mumbai and Bengaluru over a four-week period.



The primary objective is to understand where the delivery promise breaks, what factors contribute to delays, and which operational improvements should be prioritised.



2\. Business Objective



The North Star metric for this project is On-Time Delivery Rate (on\_time\_pct).



An order is considered on time when its delivery time is less than or equal to 10 minutes.



SLA definition:



on\_time\_pct = mean(on\_time) × 100



Where:



on\_time = 1 when delivery\_min <= 10.

on\_time = 0 when delivery\_min > 10.



The objective is to improve the on-time delivery rate without negatively affecting delivery-time consistency or data quality.



3\. Project Structure

text

blinkit-capstone/

│

├── data/

│   └── orders\_raw.csv

│

├── code/

│   ├── part\_a.py

│   ├── part\_b.py

│   └── part\_c.py

│

├── docs/

│   ├── kpi\_tree.md

│   ├── data\_dictionary.md

│   ├── part\_b\_findings.md

│   ├── part\_c\_findings.md

│   ├── chart\_spec.md

│   └── executive\_memo.md

│

├── outputs/

│   ├── fingerprint.txt

│   ├── part\_a\_results.txt

│   ├── part\_b\_results.txt

│   ├── part\_b\_cell\_table.csv

│   ├── part\_b\_band\_table.csv

│   ├── part\_b\_category\_table.csv

│   ├── part\_b\_cluster\_table.csv

│   ├── part\_c\_results.txt

│   ├── part\_c\_regression.csv

│   └── part\_c\_residual\_by\_cluster.csv

│

├── helpers.py

└── README.md



4\. Dataset Description



The raw dataset is stored in:



data/orders\_raw.csv



It contains order-level information, including:



Order ID

Store ID

Cluster

City

Product category

Order timestamp

Number of items

Delivery distance

Riders per open order

Delivery time



The dataset also contains deliberately planted data-quality issues, which are identified and handled during Part A.



5\. Data Cleaning and Preparation — Part A



Part A loads, fingerprints and cleans the raw order data.



The following cleaning rules are applied in the specified order:



Duplicate removal: Exact duplicate rows are removed, keeping the first occurrence, to avoid counting the same order record more than once.

Defect identification: Blank delivery times, impossible delivery and distance values, and inconsistent cluster and category spellings are counted before corrections.

Text standardisation: Cluster and category names are cleaned using whitespace removal, lowercase conversion and standardised naming rules.

Impossible value replacement: Delivery times greater than 90 minutes and distances greater than 10 km are replaced using the median of valid values calculated before replacement.

Blank delivery-time removal: Rows with missing delivery times are removed because their delivery performance cannot be evaluated reliably.

Derived columns: Order date, order hour, delivery band, on-time indicators, fruits-and-vegetables indicator and evening-peak indicator are created.



The cleaned dataset is used as the foundation for all subsequent analysis.



Data Fingerprint



The original dataset contains:



Raw rows: 9,060

sum of items = 37016

sum of store\_id = 59229

Duplicate rows removed: 60

Rows after deduplication: 9,000

Clean rows available for analysis: 8,734



The fingerprint calculations are recorded in outputs/fingerprint.txt.



Key Cleaning Results

Blank delivery times: 266

Impossible delivery times: 23

Impossible distances: 42

Distinct cluster spellings before standardisation: 17

Distinct category spellings before standardisation: 10

Standardised clusters: 6

Standardised categories: 5



The complete cleaning results are available in outputs/part\_a\_results.txt.



6\. Part B — Where the Delivery Promise Breaks



Part B analyses delivery performance across different operational dimensions.



The analysis includes:



Delivery performance by cluster and delivery band.

Delivery performance by product category.

Delivery performance by cluster.

Identification of the three worst-performing cluster-band combinations.

Welch's one-tailed statistical tests to compare delivery-time differences.

Key Findings



The three worst-performing cells were:



Bottleneck	On-time delivery rate

Andheri	Evening

Koramangala	Evening

Whitefield	Lunch



Other important findings:



Lowest-performing band: Evening (54.23%).

Lowest-performing category: Fruits \& Vegetables (62.82%).

Lowest-performing cluster: Andheri (64.94%).



The complete analysis is documented in docs/part\_b\_findings.md.



7\. Part C — What Drives Delivery Time?



Part C uses ordinary least squares regression to investigate the relationship between delivery time and five candidate operational predictors:



Items

Distance in kilometres

Evening peak indicator

Fruits-and-vegetables indicator

Riders per open order



A correlation check is performed to identify potential multicollinearity.



Because riders per open order and evening peak have a correlation of approximately -0.9607, riders per open order is removed from the final model.



Final Model Results



The final regression model uses four predictors and explains approximately 67.90% of the variation in delivery time.



Predictor	Coefficient

Items	0.3472

Distance (km)	2.0674

Evening peak	2.5454

Fruits \& Vegetables	1.5656

Estimated Operational Improvements

Proposed improvement	Estimated minutes saved

Reduce delivery radius by 0.5 km	9,028.50

Add evening peak capacity	7,017.75

Improve Fruits \& Vegetables picking	2,960.51



These are regression-based estimates and should be validated through controlled operational experiments before implementation.



The residual analysis identifies Andheri as a cluster with an unexplained mean residual of +0.9345 minutes.



The complete findings are documented in docs/part\_c\_findings.md.



8\. How to Run the Project

Prerequisites



Install Python and the required libraries:



bash

pip install pandas numpy scipy



Step 1: Generate the dataset



Run the dataset-generation script if supplied with the project:



bash

python generate\_data.py



Step 2: Run Part A



From the project root directory:



bash

python code/part\_a.py





This generates the cleaned dataset and Part A results.



Step 3: Run Part B

bash

python code/part\_b.py





This generates the Part B results and four performance aggregation tables.



Step 4: Run Part C

bash

python code/part\_c.py





This generates the regression results, regression CSV and cluster residual table.



Important: Run the Parts in order because Part B and Part C depend on the cleaned dataset and calculations from earlier Parts.



9\. Documentation and Deliverables



The detailed written analysis is maintained separately in the docs/ directory.



Document	Purpose

kpi\_tree.md	North Star metric, influencing metrics and guardrails

data\_dictionary.md	Dataset column definitions and data-quality risks

part\_b\_findings.md	Bottleneck analysis and statistical test interpretation

part\_c\_findings.md	Regression findings and operational recommendations

chart\_spec.md	Proposed visualisations and dashboard specifications

executive\_memo.md	Management summary and recommended actions



The outputs/ directory contains the numerical results and CSV files generated by the analysis scripts.



10\. Overall Conclusion



The analysis identifies evening delivery operations, particularly in Andheri and Koramangala, as major areas requiring operational attention.



The regression analysis suggests that delivery distance, evening peak operations and fruits-and-vegetables picking are important areas to investigate.



The recommended approach is to test additional evening peak rider capacity through a randomised experiment, evaluate delivery-radius optimisation and improve store-level picking processes.



The ultimate objective is to improve the 10-minute on-time delivery rate while protecting the customer delivery promise and maintaining operational efficiency.



Project: Blinkit 10-Minute Delivery Performance Analysis

Primary KPI: On-Time Delivery Rate (on\_time\_pct)

SLA: Delivery within 10 minutes or less

Analysis: Data Cleaning, KPI Analysis, Statistical Testing and Regression Modelling

