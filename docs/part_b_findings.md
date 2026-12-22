# Part B — Findings and Business Interpretation

## (a) Three bottleneck patterns

The three lowest-performing Cluster × Time Band combinations are:

| Bottleneck | On-time delivery | Gap from fourth-lowest |
|---|---:|---:|
| Andheri - Evening | 8.3% | 61.9 pp |
| Koramangala - Evening | 30.6% | 39.6 pp |
| Whitefield - Lunch | 51.5% | 18.7 pp |
| Powai - Evening (fourth-lowest) | 70.2% | Reference |

*pp = percentage points. Gaps are calculated by subtracting
each bottleneck's SLA from the fourth-lowest SLA before rounding.*

These three bottlenecks account for 1,323 orders, representing
15.1% of all cleaned orders (1,323 / 8,734 × 100).

The gap of 18.7 percentage points between the third and
fourth-lowest cells supports prioritising these three bottlenecks.

Two of the three bottlenecks occur during the evening.
However, Whitefield's lunch-time performance shows that
delivery challenges are not limited to evening operations.


## (b) Lowest-performing band, category and cluster

| Dimension | Lowest performer | On-time delivery |
|---|---|---:|
| Time band | Evening | 54.2% |
| Product category | Fruits & Vegetables | 62.8% |
| Geographical cluster | Andheri | 64.9% |

Evening operations, Fruits & Vegetables fulfilment and Andheri
are key areas that require further investigation.

Cluster-level averages can hide time-specific problems.
For example, Andheri has an overall SLA of 64.9%, but its
evening SLA drops to just 8.3%.

This shows why analysing clusters and time bands together
provides more actionable insights.

Further analysis of category and time band shows that
Fruits & Vegetables orders during the evening have an
on-time delivery rate of approximately 35%.

This is considerably lower than the category average of
62.8% and the evening average of 54.2%.

Additional picking requirements, quality checks, peak demand
and limited rider availability could contribute to these delays.
These potential causes require further investigation.


## (c) SLA boundary definition

| SLA definition | On-time delivery |
|---|---:|
| Delivery within 10 minutes (<=10) | 77.9% |
| Delivery strictly under 10 minutes (<10) | 65.1% |

Excluding orders delivered in exactly 10 minutes reduces
the reported SLA by 12.8 percentage points (77.9 - 65.1).

This is a significant difference without any actual change
in delivery performance.

The SLA boundary must be clearly defined and consistently
applied across dashboards, reports and operational reviews.
For this analysis, delivery within 10 minutes is considered
on time.


## (d) Test 1 — Bottleneck versus the rest

**Null hypothesis (H0):** The mean delivery time of
non-bottleneck orders is greater than or equal to that
of bottleneck orders.

**Alternative hypothesis (H1):** The mean delivery time of
non-bottleneck orders is lower than that of bottleneck orders.

| Statistical measure | Result |
|---|---:|
| Mean - Non-bottleneck orders | 8.1374 min |
| Mean - Bottleneck orders | 12.0907 min |
| t-statistic | -52.8482 |
| Degrees of freedom | 1676.2445 |
| One-tailed p-value | 0.0000 (rounded) |
| Significance level | 0.05 |
| Decision | Reject H0 |

The one-tailed Welch's t-test shows a statistically
significant difference between the two groups.

Bottleneck orders take approximately 3.95 minutes longer
on average (12.0907 - 8.1374).

This supports prioritising the three bottlenecks for
further operational investigation.

**Type I error:** Incorrectly concluding that bottleneck
orders are genuinely slower could lead to unnecessary
staffing changes and operational investments.

**Post-selection bias:** The three bottlenecks were selected
because of their poor SLA performance. The same dataset
was then used to test their delivery times.

This overstates the statistical evidence. Ideally, the
findings should be validated using an independent dataset.


## (e) Test 2 — Thane versus Powai

**Null hypothesis (H0):** The mean delivery time of Thane
orders is greater than or equal to that of Powai orders.

**Alternative hypothesis (H1):** The mean delivery time of
Thane orders is lower than that of Powai orders.

| Statistical measure | Result |
|---|---:|
| Mean - Thane | 8.2602 min |
| Mean - Powai | 8.3104 min |
| t-statistic | -0.6139 |
| Degrees of freedom | 2882.7790 |
| One-tailed p-value | 0.2697 |
| Significance level | 0.05 |
| Decision | Fail to reject H0 |

Thane has a slightly lower average delivery time than Powai.
However, the difference is not statistically significant,
as the p-value of 0.2697 exceeds 0.05.

There is insufficient evidence to conclude that Thane
is faster than Powai.

Failing to reject the null hypothesis does not prove
that both clusters have equal delivery performance.

**Type II error:** Failing to identify a genuine performance
advantage in Thane could result in missed opportunities
to replicate better operational practices across other clusters.


## (f) Correlation versus causation

The bottleneck analysis identifies where the delivery
promise breaks, but not necessarily why it breaks.

Poor SLA performance during a particular time band does
not mean that the time band itself causes delivery delays.

One potential lurking variable is rider availability
relative to order demand (riders_per_open_order).

For example, Andheri's poor evening performance could be
associated with insufficient rider availability during
peak demand.

Other factors, such as order size, delivery distance and
product category, may also influence delivery performance.

Further multivariate analysis is required to understand
these relationships and identify potential operational
improvements.
