# KPI Tree — Blinkit Delivery SLA Diagnostic

## 1. North Star Metric

| Metric | Exact Formula | Current Value | Owning Team |
|---|---|---:|---|
| On-time delivery rate | Count of orders delivered in 10 minutes or less / Total cleaned orders × 100 | 77.9025% | Fulfilment Operations |

The objective is to maximise on-time delivery while maintaining
operational efficiency, data integrity and business throughput.

## 2. Influencing Metrics

| Influencing Metric | Exact Formula | Current Value | How It Influences the North Star | Owning Team |
|---|---|---:|---|---|
| Low rider coverage share | Count of orders with riders_per_open_order < 1 / rows_clean × 100 | 31.6006% | Improving rider scheduling and availability may reduce dispatch delays and improve on-time delivery. | Rider Workforce Planning |
| Fruits & Vegetables order share | fruits_veg_orders / rows_clean × 100 = 1891 / 8734 × 100 | 21.6510% | Aligning specialised picking and packing resources with category demand may reduce fulfilment delays. | Category Operations |
| Peak-to-average hourly demand ratio | Maximum hourly orders per store / Average hourly orders across all active store-hours | 3.9863x | Smoothing demand fluctuations through promotion scheduling and aligning capacity with peak demand may reduce operational congestion. | Demand Planning |

## 3. Guardrail Metrics

| Guardrail Metric | Exact Formula | Current Value | Desired Direction | Risk of Optimising the North Star | Owning Team |
|---|---|---:|---|---|---|
| Strict on-time delivery rate | Count of orders delivered in less than 10 minutes / rows_clean × 100 | 65.0905% | Maintain or increase | Prioritising orders approaching the SLA threshold could delay faster deliveries to exactly 10 minutes, reducing strict SLA performance. | Dispatch Operations |
| Median delivery time | Median of delivery_min | 9.0000 minutes | Maintain or decrease | Redirecting resources towards orders at risk of breaching SLA could increase delivery times for the broader customer population. | Fulfilment Operations |
| Blank delivery time share | blank_delivery_min / rows_after_dedupe × 100 = 266 / 9000 × 100 | 2.9556% | Maintain or decrease | Failure to record late deliveries could artificially improve reported SLA while reducing data completeness. | Data Engineering |
| Daily order volume | rows_clean / distinct_order_dates = 8734 / 28 | 311.9286 orders/day | Maintain or increase | Restricting complex orders or suppressing peak demand could improve SLA at the expense of business throughput. | Commercial Operations |

## 4. Calculation Methodology and Assumptions

### 4.1 Low Rider Coverage Share

An order is classified as having low rider coverage when fewer
than one rider is online per open order at the time of placement.

```python
low_rider_coverage_share = (
    (df_clean["riders_per_open_order"] < 1).mean() * 100
)
```

The threshold of one rider per open order is an exploratory
benchmark for identifying potential capacity constraints.

### 4.2 Fruits & Vegetables Order Share

```python
fruits_veg_share = (
    df_clean["fruits_veg"].mean() * 100
)
```

This metric supports category-specific picking and packing
resource allocation.

### 4.3 Peak-to-Average Hourly Demand Ratio

This metric measures the magnitude of peak demand relative
to average hourly demand across the store network.

The calculation follows three steps.

1. Group cleaned orders by store ID, order date and order hour.
2. Count the number of orders within each unique store-hour.
3. Divide the maximum observed store-hour order count by
   the mean across all active store-hours.

```python
hourly_store_orders = df_clean.groupby(
    ["store_id", "order_date", "order_hour"]
).size()

peak_hourly_orders = hourly_store_orders.max()

mean_hourly_orders = hourly_store_orders.mean()

peak_to_average_ratio = (
    peak_hourly_orders / mean_hourly_orders
)
```

| Calculation Component | Value |
|---|---:|
| Maximum hourly orders per store | 8 |
| Mean orders per active store-hour | 2.0069 |
| Peak-to-average hourly demand ratio | 3.9863x |

The busiest observed store-hour experienced approximately
3.9863 times the average active store-hour demand.

Store-hours with zero recorded orders are excluded.
The ratio measures demand concentration and does not
independently establish a capacity shortage.

### 4.4 SLA and Guardrail Definitions

- Primary SLA includes orders delivered in exactly 10 minutes.
- Strict SLA excludes orders delivered in exactly 10 minutes.
- Blank delivery time share is calculated after deduplication
  and before removing missing delivery records.
- Daily order volume is calculated using cleaned orders across
  the 28-day observation period.

## 5. Analytics Classification

This KPI tree is descriptive because it summarises historical
delivery performance and potential operational influences,
while Part C adds regression-based predictive analysis to
quantify relationships between delivery time and its predictors,
and prescriptive analysis to prioritise operational improvements.
