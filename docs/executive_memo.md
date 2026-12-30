# D.4 - Executive Memo

**To:** Regional Operations Director, Blinkit

**From:** Operations Analytics Team

**Date:** 30 December 2026

**Subject:** Delivery SLA Improvement Priorities - Mumbai and Bengaluru

## Problem

Across four weeks of synthetic data covering 8,734
cleaned orders, only 77.9% met the 10-minute delivery
SLA. The most critical bottlenecks are Andheri Evening
(8.3%), Koramangala Evening (30.6%) and Whitefield
Lunch (51.5%). Operations should prioritise targeted
improvements rather than uniform network-wide changes.

## Challenge

The raw dataset contained 60 duplicate rows and 266
missing delivery times, alongside invalid values and
inconsistent classifications. These were addressed
through documented cleaning rules.

The final regression explains 67.9% of delivery time
variation, but statistical association does not establish
causation. Andheri records an unexplained average delay
of 0.9 minutes above predicted delivery time; cause unknown.

## Resolution

I recommend three interventions in business priority order:

1. **Evening peak capacity:** Improve rider scheduling
   and dispatch capacity, particularly in Andheri and
   Koramangala. Estimated savings: 7,017.7 minutes.

2. **Fruits & Vegetables picking:** Improve product
   placement, picking routes and replenishment.
   Estimated savings: 2,960.5 minutes.

3. **Shorter delivery radius:** Reduce average delivery
   distance by 0.5 km. Estimated savings: 9,028.5 minutes.

Although radius reduction offers the highest modelled
savings, it ranks third because of potential customer
coverage and revenue risks.

These estimates are four-week model-based scenarios,
not guaranteed causal benefits. If additional rider
capacity fails to improve delivery performance
cost-effectively, the priority ranking should be reconsidered.

**Next step:** The Regional Operations Manager should
finalise a randomised evening-shift A/B experiment by
15 January 2027, supported by the Operations Analytics
Team. Measure average delivery time and SLA compliance,
while monitoring delivery cost per order in INR and
cancellation rates.

**Sources:** outputs/part_a_results.txt,
outputs/part_b_results.txt, outputs/part_c_results.txt,
docs/part_c_findings.md.
