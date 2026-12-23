# Part C.3 - Business Recommendations

## (a) Recommended Operational Fixes

| Business Priority | Operational Fix | Estimated Minutes Saved | Mathematical Rank |
|---|---|---:|---:|
| 1 | Evening peak capacity | 7,017.7 | 2 |
| 2 | Fruits & Vegetables picking | 2,960.5 | 3 |
| 3 | Shorter delivery radius by 0.5 km | 9,028.5 | 1 |

### Priority 1 - Evening Peak Capacity

Evening has the lowest SLA compliance at 54.2%, with Andheri and Koramangala recording only 8.3% and 30.6%, respectively.

Evening orders take an estimated 2.5 additional minutes, after controlling for other predictors. Eliminating this delay could save 7,017.7 minutes across four weeks.

Increase evening rider capacity, optimise workforce scheduling and improve dispatch processes, particularly in Andheri and Koramangala.

This addresses two of the three major bottlenecks without reducing customer coverage. However, additional riders alone may not resolve all unexplained delays.

### Priority 2 - Fruits & Vegetables Picking

Fruits & Vegetables has the lowest category SLA compliance at 62.8%. These orders take an estimated 1.6 additional minutes, with a potential saving of 2,960.5 minutes across four weeks.

Improve product placement, picking routes, inventory replenishment, quality checks and peak-hour picking capacity.

This intervention improves internal efficiency without restricting customer coverage.

### Priority 3 - Shorter Delivery Radius

Each additional kilometre is associated with 2.1 additional minutes. Reducing the average delivery distance by 0.5 km could save 9,028.5 minutes across four weeks.

Optimise store-to-customer allocation, delivery territories and dark-store locations.

Despite offering the highest estimated savings, this fix is ranked third because reducing coverage may affect customer reach, order volumes and revenue. Network expansion may also require additional investment and changes in store workload.

The business ranking prioritises operational efficiency before potentially disruptive network changes. Since intervention costs and revenue impact are unavailable, this is a business judgement rather than an ROI-based ranking.

All estimated savings are model-based scenarios, not guaranteed causal benefits.


## (b) Full vs Final Regression Model

| Metric | Full Model | Final Model |
|---|---:|---:|
| Number of predictors | 5 | 4 |
| R-squared (%) | 67.9% | 67.9% |
| Evening peak coefficient | 2.8 | 2.5 |
| Riders per open order coefficient | 0.3 | Removed |

Evening peak and riders_per_open_order have a strong negative correlation of -96.1%, indicating multicollinearity.

An independent VIF analysis revealed values of approximately 13.0 for both evening_peak and riders_per_open_order, indicating severe multicollinearity. This further supports the decision to remove riders_per_open_order from the final model.

The positive rider coefficient of 0.3 is counterintuitive, as higher rider availability would normally be expected to reduce delivery time. The ratio is influenced by demand and carries information similar to evening_peak, making their individual effects difficult to isolate.

Removing riders_per_open_order reduces multicollinearity with minimal loss of explanatory power.

The reduction in R-squared is approximately 2.0 basis points, calculated before rounding.

### Final Model Interpretation

| Predictor | Coefficient | Interpretation |
|---|---:|---|
| items | 0.3 | Additional minutes per extra item |
| distance_km | 2.1 | Additional minutes per extra kilometre |
| evening_peak | 2.5 | Additional minutes for evening orders |
| fruits_veg | 1.6 | Additional minutes for Fruits & Vegetables orders |

Each coefficient is interpreted while holding the other predictors constant.

All four predictors are statistically significant at the 5.0% significance level. Their reported p-values round to 0.0000, but are not necessarily exactly zero.

The final model explains 67.9% of delivery time variation. It is simpler, easier to interpret and retains almost the same explanatory power as the full model.

The positive rider coefficient should not be interpreted as evidence that increasing rider availability causes delays.


## (c) Residual Analysis and Model Limitations

| Cluster | Mean Residual (Minutes) |
|---|---:|
| Andheri | 0.9 |
| Koramangala | 0.3 |
| Whitefield | 0.2 |
| Powai | -0.5 |
| HSR Layout | -0.5 |
| Thane | -0.5 |

Andheri is the only cluster exceeding the residual threshold of +0.5 minutes. Its deliveries take 0.9 minutes longer than predicted, on average, even after controlling for all four predictors.

This is consistent with Andheri having the lowest overall cluster SLA of 64.9% and the worst evening SLA of 8.3%.

Supplementary exploratory analysis revealed that:

- Andheri's unexplained delays are concentrated during evening hours across both dark stores.
- Similar patterns exist in Koramangala during evenings and Whitefield during lunch.
- Andheri does not have disproportionately low average evening rider availability compared with other clusters.

Potential lurking variables include traffic congestion, dispatch queues, workforce scheduling, short-duration demand-capacity imbalances and cluster-specific operational processes.

The model does not capture cluster and time-band interactions. These could be considered in future model development.

Unexplained variation = 100.0% - 67.9% = 32.1%.

This represents variation not explained by the model, rather than the proportion of delays caused by lurking variables. Residual analysis identifies where to investigate, not the underlying cause.


## (d) Randomised A/B Experiment - Evening Peak Capacity

### Objective

Determine whether increasing evening rider capacity reduces mean delivery time.

### Experiment Design

| Component | Description |
|---|---|
| Randomisation unit | Store-day evening shift |
| Control Group (A) | Existing rider capacity and scheduling |
| Treatment Group (B) | Additional evening rider capacity |
| Primary metric | Mean delivery time |
| Secondary metric | 10-minute SLA compliance |
| Guardrail | Delivery cost per order |
| Guardrail | Order cancellation rate |
| Significance level | 5.0% |
| Test direction | One-tailed |

Randomise comparable shifts across stores and weekdays. Avoid order-level randomisation because shared riders could contaminate the control and treatment groups.

Define the additional rider capacity, required sample size and experiment duration before starting. Keep picking, dispatch and delivery territories unchanged as far as possible.

### Hypothesis Testing

Let mu_A and mu_B represent the mean delivery times of the control and treatment groups, respectively.

- H0: mu_B >= mu_A
- H1: mu_B < mu_A
- Alpha = 5.0%

The null hypothesis assumes that additional rider capacity does not reduce mean delivery time. The alternative hypothesis assumes that it does.

Account for shift-level randomisation and repeated observations within stores when analysing the results.

### Decision Rule

Reject H0 if the one-tailed p-value is below 5.0%.

Scale the intervention only if the improvement is statistically significant, operationally meaningful and commercially feasible, without materially worsening delivery costs or cancellation rates.

If H0 cannot be rejected, investigate other operational factors before increasing rider capacity across the network.

### Causality Caveat

Regression identifies associations, not causation. Evening delays may also be influenced by demand, traffic, dispatch inefficiencies and other unobserved factors.

The estimated saving of 7,017.7 minutes assumes that the additional evening delay can be eliminated. Increasing rider capacity may not achieve the entire saving.

A randomised experiment is required to establish the causal impact.
