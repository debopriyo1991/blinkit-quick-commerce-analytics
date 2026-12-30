# Grounding Pack - Blinkit Operations Insight Assistant

## 1. Business Context

The Regional Operations Director wants to identify where
Blinkit's 10-minute delivery promise is breaking across
Mumbai and Bengaluru and which three operational fixes
should be prioritised.

The dataset contains four weeks of synthetic order data
from 5 October to 1 November 2026, covering 12 dark stores
across six clusters.

The data does not represent Blinkit's actual operations.

An order is considered on time when its delivery time
is less than or equal to 10 minutes.

## 2. Grounding Data

### 2.1 Data Quality and Overall Performance

Source: outputs/part_a_results.txt

| Metric | Value |
|---|---:|
| Raw orders | 9,060 |
| Exact duplicate rows | 60 |
| Rows after deduplication | 9,000 |
| Missing delivery times | 266 |
| Impossible delivery times | 23 |
| Impossible delivery distances | 42 |
| Cleaned orders | 8,734 |
| Distinct order dates | 28 |
| Mumbai orders | 4,349 |
| Bengaluru orders | 4,385 |
| On-time delivery percentage | 77.9025% |
| Strict on-time delivery percentage | 65.0905% |
| Mean delivery time (minutes) | 8.7362 |
| Median delivery time (minutes) | 9.0000 |
| Fruits & Vegetables orders | 1,891 |
| Evening peak orders | 2,757 |

The standard SLA includes orders delivered in exactly
10 minutes, whereas the strict SLA excludes them.

Duplicate rows were removed, inconsistent category and
cluster names were standardised, impossible values were
replaced using valid medians and records with missing
delivery times were excluded.

### 2.2 Operational Bottlenecks

Source: outputs/part_b_results.txt

| Bottleneck Rank | Cluster | Time Band | SLA Compliance |
|---|---|---|---:|
| 1 | Andheri | Evening | 8.2627% |
| 2 | Koramangala | Evening | 30.5785% |
| 3 | Whitefield | Lunch | 51.4986% |
| 4 | Powai | Evening | 70.1717% |

The three lowest-performing cluster and time-band
combinations are the primary bottlenecks.

Only combinations containing at least 150 orders are
eligible for bottleneck ranking.

| Metric | Value |
|---|---:|
| Eligible cluster and time-band combinations | 24 |
| Orders across the three primary bottlenecks | 1,323 |
| Lowest-performing time band | Evening |
| Evening SLA compliance | 54.2256% |
| Lowest-performing category | Fruits & Vegetables |
| Fruits & Vegetables SLA compliance | 62.8239% |
| Lowest-performing cluster | Andheri |
| Andheri SLA compliance | 64.9351% |

Andheri is in Mumbai. Koramangala and Whitefield
are in Bengaluru.

The evening period is the weakest time band, but the
Whitefield lunch bottleneck indicates that the problem
is not limited to evening operations.

### 2.3 Hypothesis Testing

Source: outputs/part_b_results.txt

#### Test 1 - Non-bottleneck vs Bottleneck Orders

| Metric | Value |
|---|---:|
| Non-bottleneck mean delivery time | 8.1374 minutes |
| Bottleneck mean delivery time | 12.0907 minutes |
| Welch t-statistic | -52.8482 |
| Degrees of freedom | 1,676.2445 |
| One-tailed p-value (rounded) | 0.0000 |
| Significance level | 0.05 |
| Reject null hypothesis | Yes |

The bottleneck orders have significantly higher mean
delivery times than the remaining orders.

However, the bottlenecks were selected using the same
dataset. Independent validation is recommended to
reduce the risk of post-selection bias.

#### Test 2 - Thane vs Powai

| Metric | Value |
|---|---:|
| Thane mean delivery time | 8.2602 minutes |
| Powai mean delivery time | 8.3104 minutes |
| Welch t-statistic | -0.6139 |
| Degrees of freedom | 2,882.7790 |
| One-tailed p-value | 0.2697 |
| Significance level | 0.05 |
| Reject null hypothesis | No |

There is insufficient statistical evidence to conclude
that Thane has a lower mean delivery time than Powai.

Failure to reject the null hypothesis does not establish
that the two clusters perform equally.

### 2.4 Regression Analysis

Source: outputs/part_c_results.txt

| Metric | Value |
|---|---:|
| Correlation: riders and evening peak | -0.9607 |
| Correlation: items and distance | -0.0158 |
| Full model R-squared | 0.6792 |
| Final model R-squared | 0.6790 |
| Full model evening peak coefficient | 2.7852 |
| Full model rider availability coefficient | 0.2662 |
| Final model observations | 8,734 |

The strong negative correlation between evening_peak
and riders_per_open_order indicates multicollinearity.

The positive rider availability coefficient is
counterintuitive and should not be interpreted as
evidence that additional riders increase delivery time.

Removing riders_per_open_order simplifies the model
with minimal loss of explanatory power.

#### Final Regression Model

Source: outputs/part_c_regression.csv

| Predictor | Coefficient | Reported P-value |
|---|---:|---:|
| Intercept | 2.4396 | 0.0000 |
| items | 0.3472 | 0.0000 |
| distance_km | 2.0674 | 0.0000 |
| evening_peak | 2.5454 | 0.0000 |
| fruits_veg | 1.5656 | 0.0000 |

Interpretation:

- Each additional item is associated with 0.3472
  additional delivery minutes.
- Each additional kilometre is associated with 2.0674
  additional delivery minutes.
- Evening orders are associated with 2.5454
  additional delivery minutes.
- Fruits & Vegetables orders are associated with
  1.5656 additional delivery minutes.

Each coefficient is interpreted while holding the
other predictors constant.

All four predictors are statistically significant
at alpha = 0.05.

Reported p-values of 0.0000 are rounded values
and are not necessarily exactly zero.

The final model explains 67.9% of delivery time
variation (0.6790 x 100).

### 2.5 Estimated Intervention Savings

Source: outputs/part_c_results.txt

| Mathematical Rank | Operational Fix | Estimated Minutes Saved |
|---|---|---:|
| 1 | Shorter delivery radius by 0.5 km | 9,028.5037 |
| 2 | Evening peak capacity | 7,017.7456 |
| 3 | Fruits & Vegetables picking | 2,960.5123 |

These estimates represent model-based scenarios
across the four-week observation period.

They are not guaranteed causal benefits.

### 2.6 Recommended Business Priority

Source: docs/part_c_findings.md

| Business Priority | Operational Fix | Mathematical Rank |
|---|---|---:|
| 1 | Evening peak capacity | 2 |
| 2 | Fruits & Vegetables picking | 3 |
| 3 | Shorter delivery radius | 1 |

#### Priority 1 - Evening Peak Capacity

Improve rider scheduling, workforce capacity and
dispatch processes, particularly in Andheri and
Koramangala during evening hours.

This addresses two of the three major bottlenecks
without reducing customer coverage.

#### Priority 2 - Fruits & Vegetables Picking

Improve product placement, picking routes, inventory
replenishment, quality checks and picking capacity.

This addresses the lowest-performing category without
restricting customer coverage.

#### Priority 3 - Shorter Delivery Radius

Optimise store-to-customer allocation, delivery
territories and dark-store locations.

Although this intervention has the highest estimated
minutes saved, reducing delivery coverage may affect
customer reach, order volumes and revenue.

The business ranking prioritises operational efficiency
before potentially disruptive network changes.

Intervention costs and revenue impacts are unavailable.
Therefore, the business ranking is a judgement rather
than a calculated ROI ranking.

### 2.7 Residual Analysis

Source: outputs/part_c_residual_by_cluster.csv

| Cluster | Mean Residual (Minutes) |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

Source: outputs/part_c_results.txt

| Metric | Value |
|---|---|
| Residual flagging threshold | Greater than +0.5 minutes |
| Flagged cluster | Andheri |
| Highest residual cluster | Andheri |
| Highest mean residual | 0.9345 minutes |

Andheri is the only cluster exceeding the positive
residual threshold.

Its actual delivery times are higher than predicted,
even after controlling for the four final predictors.

Potential unexplained factors include traffic,
dispatch queues, workforce scheduling and local
operational processes.

These are hypotheses requiring investigation.
The underlying cause is unknown.

### 2.8 Proposed A/B Experiment

Source: docs/part_c_findings.md

| Component | Design |
|---|---|
| Intervention | Additional evening rider capacity |
| Randomisation unit | Store-day evening shift |
| Control group | Existing rider capacity and scheduling |
| Treatment group | Additional evening rider capacity |
| Primary metric | Mean delivery time |
| Secondary metric | 10-minute SLA compliance |
| Guardrail metric 1 | Delivery cost per order |
| Guardrail metric 2 | Order cancellation rate |
| Significance level | 0.05 |
| Test direction | One-tailed |

Let mu_A represent the control group's mean delivery
time and mu_B represent the treatment group's mean
delivery time.

H0: mu_B >= mu_A

H1: mu_B < mu_A

Randomise comparable evening shifts across stores
and weekdays.

Define the required sample size, experiment duration
and additional rider capacity before starting.

Account for shift-level randomisation and repeated
observations within stores during statistical analysis.

Scale the intervention only if the improvement is
statistically significant, operationally meaningful
and commercially feasible without materially worsening
the guardrail metrics.

## 3. Decision Guidelines

1. Use the standard SLA definition of delivery time
   less than or equal to 10 minutes. Do not confuse
   it with the strict SLA definition.

2. Prioritise cluster and time-band combinations
   with low SLA compliance and sufficient order volume.
   Use the minimum threshold of 150 orders.

3. Interpret statistical significance using alpha = 0.05.
   Statistical significance alone does not establish
   practical or commercial significance.

4. Do not interpret failure to reject a null hypothesis
   as evidence that the null hypothesis is true.

5. Interpret regression coefficients while holding
   the other predictors constant. Do not treat
   associations as causal relationships.

6. Distinguish mathematical intervention ranking from
   business priority. Consider customer coverage,
   operational feasibility and potential commercial
   impact before recommending network changes.

7. Treat estimated minutes saved as model-based
   scenarios rather than guaranteed benefits.
   Do not assume that the three savings are additive.

8. Investigate clusters with mean residuals greater
   than +0.5 minutes. Residuals indicate unexplained
   delays, not their underlying causes.

9. Validate the highest-priority intervention through
   a randomised experiment before network-wide rollout.

10. Verify every numerical claim against its source.
    Preserve sufficient statistical precision and
    show arithmetic for derived metrics.

## 4. Guardrails

### Data Privacy

Never request or disclose personally identifiable
information.

Customer names, addresses, phone numbers and rider
identities must be removed before any data is shared
with a cloud assistant.

Use anonymised or aggregated information only.

### Factual Accuracy

Do not invent numbers, sources, business facts or
operational conditions.

If the grounding pack does not contain the required
information, state that there is insufficient evidence.

### Statistical Integrity

Do not claim causation from correlation, regression
or observational comparisons.

Do not interpret rounded p-values as exact zero.

Where causation cannot be established, state
"cause unknown".

### Commercial Integrity

Do not invent intervention costs, revenue impacts,
financial savings or ROI.

Any monetary amounts must be expressed in INR.

### Scope and Access

Use only the supplied grounding pack.

Do not browse external sources, access external
systems, modify files or implement operational changes.

### Human Accountability

All AI-generated claims and recommendations must be
verified by the human analyst against the original
committed outputs.

Final operational decisions remain with the Regional
Operations Director.
