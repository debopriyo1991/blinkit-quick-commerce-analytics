# Data Dictionary — Blinkit Delivery SLA Diagnostic

| Table | Column | Meaning | Unit or Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Unique identifier assigned to each order | Integer; 1 to 9000 | Order Management | 60 exact duplicate order records were identified. Duplicate records inflate order volumes and may distort SLA performance and statistical analysis. |
| orders_raw.csv | store_id | Identifier of the dark store responsible for fulfilling the order | Integer; 1 to 12 | Store Operations | Incorrect store assignment could misattribute delivery delays and demand volumes to the wrong dark store. |
| orders_raw.csv | cluster | Geographical cluster to which the fulfilling dark store belongs | Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout | Regional Operations | Inconsistent capitalisation, spelling, abbreviations and whitespace resulted in 17 distinct spellings instead of 6 standard clusters. This fragments cluster-level aggregation and bottleneck identification. |
| orders_raw.csv | city | City in which the fulfilling dark store operates | Mumbai, Bengaluru | Regional Operations | Incorrect city mapping or inconsistency between city and store ID could distort geographical SLA comparisons. |
| orders_raw.csv | category | Product category associated with the order | Dairy & Bread, Fruits & Vegetables, Snacks & Beverages, Personal Care, Household | Category Operations | Inconsistent capitalisation and naming conventions resulted in 10 distinct spellings instead of 5 standard categories. This can distort category-level SLA analysis and the Fruits & Vegetables indicator. |
| orders_raw.csv | order_ts | Timestamp at which the customer placed the order | YYYY-MM-DD HH:MM:SS; 5 October to 1 November 2026; order hours 06 to 22 | Order Management | Incorrect timestamps could assign orders to the wrong date, hour or demand band, resulting in inaccurate peak-demand and SLA analysis. |
| orders_raw.csv | items | Total number of items included in an order | Positive integer; minimum 1 | Order Management | Incorrect item counts could misrepresent picking and packing workload and distort the estimated relationship between basket size and delivery time. |
| orders_raw.csv | distance_km | Distance between the fulfilling dark store and the customer | Kilometres; decimal; generated range 0.3 to 6.0 km before defects | Last-Mile Logistics | 42 impossible distance values above 10 km were identified due to incorrect unit entry. These values could distort distance-based delivery analysis and regression coefficients. |
| orders_raw.csv | riders_per_open_order | Ratio of online delivery riders to open orders at the time of order placement | Riders per open order; decimal; minimum 0.2 in generated data | Rider Workforce Planning | Stale or incorrectly synchronised rider and open-order counts could misrepresent available delivery capacity and distort the relationship between rider coverage and delivery performance. |
| orders_raw.csv | delivery_min | Total elapsed time between order placement and successful delivery | Minutes; integer in raw data; values above 90 treated as impossible | Fulfilment Operations | 266 missing delivery times and 23 impossible delivery times above 90 minutes were identified. Missing values reduce SLA measurement completeness, while impossible values distort delivery-time statistics and regression analysis. |

## Data-Quality Measurement Convention

- Exact duplicate records were counted before deduplication.
- All remaining defect counts were calculated after deduplication
  and before standardisation, replacement or removal.
- Cluster and category defect counts represent distinct spellings,
  not the number of affected order records.
