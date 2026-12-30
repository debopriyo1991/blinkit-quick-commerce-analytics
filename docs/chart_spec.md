# D.3 - Chart Specifications

## Chart 1 - Cluster and Time-Band SLA Heatmap

### Business Question

Which cluster and time-band combinations have the
lowest 10-minute delivery SLA compliance?

### Chart Type and Selection Rule

Heatmap.

Selection rule: Comparison.

A heatmap allows comparison across two categorical
dimensions simultaneously. It makes poor-performing
cluster and time-band combinations easy to identify.

### Axes and Units

- X-axis: Time band (Morning, Lunch, Afternoon, Evening).
- Y-axis: Cluster.
- Cell value: On-time delivery percentage (%).
- Tooltip: Order count and mean delivery time in minutes.

Clusters are ordered by their worst time-band SLA,
with the lowest-performing cluster displayed first.

### Baseline and Visual Integrity

A zero baseline is not applicable to the categorical
axes because a heatmap does not encode values using
bar lengths.

However, the colour scale must have a fixed domain
from 0% to 100% to ensure consistent interpretation.

All cells must have equal dimensions regardless of
their values or order volumes.

A geometric lie factor is not directly applicable
because magnitude is encoded through colour rather
than length or area.

### Colour Usage

Use a colour-blind-friendly sequential blue palette.

Darker and more saturated blue represents lower
SLA compliance, while lighter blue represents
higher SLA compliance.

Use saturation to represent ordered magnitude
rather than different hues for each value.

Display the numerical percentage inside each cell.
Do not use a rainbow or red-green colour scale.

### Underlying Data

Source: outputs/part_b_cell_table.csv

All values below are on-time delivery percentages.

| Cluster | Morning (%) | Lunch (%) | Afternoon (%) | Evening (%) |
|---|---:|---:|---:|---:|
| Andheri | 91.9192 | 92.0424 | 91.7981 | 8.2627 |
| Koramangala | 92.4290 | 90.9320 | 92.6056 | 30.5785 |
| Whitefield | 91.4956 | 51.4986 | 91.0828 | 75.5294 |
| Powai | 92.0635 | 90.4762 | 90.2878 | 70.1717 |
| HSR Layout | 89.5425 | 91.4439 | 91.8239 | 72.0524 |
| Thane | 89.9408 | 90.2375 | 91.7857 | 73.0088 |

#### Tooltip Data - Order Count

Source: outputs/part_b_cell_table.csv

| Cluster | Morning | Lunch | Afternoon | Evening |
|---|---:|---:|---:|---:|
| Andheri | 297 | 377 | 317 | 472 |
| Koramangala | 317 | 397 | 284 | 484 |
| Whitefield | 341 | 367 | 314 | 425 |
| Powai | 315 | 378 | 278 | 466 |
| HSR Layout | 306 | 374 | 318 | 458 |
| Thane | 338 | 379 | 280 | 452 |

#### Tooltip Data - Mean Delivery Time (Minutes)

Source: outputs/part_b_cell_table.csv

| Cluster | Morning | Lunch | Afternoon | Evening |
|---|---:|---:|---:|---:|
| Andheri | 7.7576 | 7.7772 | 7.6877 | 13.6377 |
| Koramangala | 7.6120 | 7.8942 | 7.6268 | 11.8079 |
| Whitefield | 7.7801 | 10.4741 | 7.7006 | 9.1506 |
| Powai | 7.7968 | 7.7169 | 7.7266 | 9.4871 |
| HSR Layout | 7.7614 | 7.8824 | 7.7327 | 9.3166 |
| Thane | 7.7751 | 7.8971 | 7.6821 | 9.2854 |

### Business Interpretation

Andheri Evening has the lowest SLA compliance at
8.3%, followed by Koramangala Evening at 30.6%
and Whitefield Lunch at 51.5%.

Evening is consistently the weakest time band
within each cluster, except Whitefield, where
Lunch has the lowest SLA compliance.

The heatmap identifies where the SLA is breaking
but does not establish the underlying causes.

---

## Chart 2 - Operational Intervention Ranking

### Business Question

Which operational intervention offers the highest
estimated time savings, and how does this compare
with the recommended business priority?

### Chart Type and Selection Rule

Horizontal bar chart.

Selection rule: Comparison.

A horizontal bar chart allows direct comparison of
estimated savings across the three interventions
and accommodates descriptive intervention names.

Sort bars in descending order of estimated savings.

Display both mathematical rank and business
priority beside each bar.

### Axes and Units

- X-axis: Estimated total delivery minutes saved
  over the four-week observation period (minutes).
- Y-axis: Operational intervention.
- Data label: Estimated minutes saved.
- Additional label: Business priority and
  mathematical rank.

### Baseline and Visual Integrity

Use a zero baseline on the X-axis.

Bar lengths must be directly proportional to the
estimated minutes saved.

A truncated baseline would exaggerate the differences
between interventions and could produce a lie factor
greater than 1.

Use a linear scale, equal bar widths and no
three-dimensional effects.

### Colour Usage

Use a colour-blind-friendly blue hue to highlight
the first business priority, evening peak capacity.

Use neutral grey for the remaining interventions.

Colour represents the recommended priority category,
while bar length represents estimated savings.

Business priority labels must also be displayed so
that the recommendation is not communicated by
colour alone.

No rainbow palette is required.

### Underlying Data

Sources:

- outputs/part_c_results.txt
- docs/part_c_findings.md

| Operational Intervention | Estimated Minutes Saved | Mathematical Rank | Business Priority |
|---|---:|---:|---:|
| Shorter delivery radius by 0.5 km | 9,028.5037 | 1 | 3 |
| Evening peak capacity | 7,017.7456 | 2 | 1 |
| Fruits & Vegetables picking | 2,960.5123 | 3 | 2 |

### Business Interpretation

Reducing delivery radius has the highest estimated
savings at 9,028.5 minutes.

However, evening peak capacity is the first
business priority, with estimated savings of
7,017.7 minutes.

Fruits & Vegetables picking is the second business
priority, with estimated savings of 2,960.5 minutes.

The business ranking considers operational
feasibility and potential customer coverage risks.

The estimated savings are model-based scenarios,
not guaranteed causal benefits.

The combined effect of the interventions is unknown,
so their estimated savings must not be added together.

---

## Chart 3 - Cluster-Level Regression Residuals

### Business Question

Which clusters have delivery times that are higher
than predicted by the final regression model?

### Chart Type and Selection Rule

Diverging horizontal bar chart.

Selection rule: Comparison.

A diverging bar chart allows comparison of positive
and negative mean residuals across clusters.

Sort clusters in descending order of mean residual.

### Axes and Units

- X-axis: Mean regression residual (minutes).
- Y-axis: Cluster.
- Data label: Mean residual in minutes.
- Reference line: +0.5 minutes.

Residual = Actual delivery time - Predicted delivery time.

Positive residuals indicate that actual delivery
times are higher than predicted.

Negative residuals indicate that actual delivery
times are lower than predicted.

### Baseline and Visual Integrity

Use zero as the central baseline.

Positive bars extend to the right and negative
bars extend to the left.

Use a symmetric linear scale around zero so that
positive and negative deviations are comparable.

Bar lengths must be proportional to the absolute
residual values.

Truncating the scale or shifting the baseline
could exaggerate residual differences and create
a lie factor greater than 1.

Add a dashed reference line at +0.5 minutes,
which is the investigation threshold.

### Colour Usage

Use a colour-blind-friendly palette:

- Vermilion: Positive residual above +0.5 minutes.
- Neutral grey: Positive residual not exceeding
  the investigation threshold.
- Blue: Negative residual.

Hue represents residual status, while bar length
represents magnitude.

Use numerical labels and the threshold line to
avoid relying on colour alone.

Do not use a rainbow palette.

### Underlying Data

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

Flagged cluster: Andheri.

Investigation threshold: Mean residual greater
than +0.5 minutes.

### Business Interpretation

Andheri has the highest positive mean residual
and is the only cluster exceeding the investigation
threshold.

Actual delivery times in Andheri are approximately
0.9 minutes higher than predicted by the model.

This suggests that the final regression model does
not capture all factors associated with delivery
delays in Andheri.

Potential explanations require further investigation.
The underlying cause is unknown.

---

## Dashboard Layout and Filter Interactions

Use a tiled dashboard layout with the overall SLA
of 77.9% displayed as a headline KPI, sourced from
outputs/part_a_results.txt. Place the SLA heatmap
across the top, the intervention ranking at the
bottom left and the residual chart at the bottom
right. The heatmap acts as the primary interactive
filter: selecting a cluster or a cluster-time-band
cell filters the residual chart by cluster only,
because the committed residual values are aggregated
at cluster level. Provide the reader with a cluster
filter and a time-band filter; the cluster filter
applies to the heatmap and residual chart, while
the time-band filter applies only to the heatmap.
The intervention ranking remains fixed at the
overall network level because the committed savings
estimates are not available by cluster or time band.
Clearly label the fixed network-level estimates
and the cluster-level residual scope to prevent
misinterpretation. Display the source period and
synthetic-data disclaimer on the dashboard.
