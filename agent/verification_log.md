# D.2 - AI Verification Log

## 1. Verification Approach

The baseline and guided responses were reviewed against
the committed numerical outputs, business findings and
agent instructions.

The following verdicts are used:

- supported: The claim agrees with the project evidence.
- unsupported: The project evidence cannot establish the claim.
- contradicted: The claim conflicts with the project evidence.

An unsupported claim is not necessarily factually incorrect.
It means the available project evidence cannot verify it.

## 2. Guided Response Claim Verification

The following claims are taken from the final guided
response in agent/run_1.md.

| ID | AI Claim | Source File | Verified Value or Evidence | Verdict |
|---|---|---|---|---|
| 1 | Overall SLA is 77.9025% | outputs/part_a_results.txt | on_time_pct = 77.9025 | supported |
| 2 | Cleaned dataset contains 8,734 orders | outputs/part_a_results.txt | rows_clean = 8734 | supported |
| 3 | Andheri Evening SLA is 8.2627% | outputs/part_b_results.txt | bottleneck_1_on_time_pct = 8.2627 | supported |
| 4 | Koramangala Evening SLA is 30.5785% | outputs/part_b_results.txt | bottleneck_2_on_time_pct = 30.5785 | supported |
| 5 | Whitefield Lunch SLA is 51.4986% | outputs/part_b_results.txt | bottleneck_3_on_time_pct = 51.4986 | supported |
| 6 | The three primary bottlenecks contain 1,323 orders | outputs/part_b_results.txt | bottleneck_orders = 1323 | supported |
| 7 | Evening is the weakest time band at 54.2256% | outputs/part_b_results.txt | lowest_band = Evening; lowest_band_on_time_pct = 54.2256 | supported |
| 8 | Fruits & Vegetables is the weakest category at 62.8239% | outputs/part_b_results.txt | lowest_category = Fruits & Vegetables; lowest_category_on_time_pct = 62.8239 | supported |
| 9 | Andheri has a mean residual of +0.9345 minutes and is the only flagged cluster | outputs/part_c_results.txt | top_residual_cluster_mean = 0.9345; clusters_flagged_residual_gt_0_5 = Andheri | supported |
| 10 | Evening peak capacity could save an estimated 7,017.7456 minutes | outputs/part_c_results.txt | fix_rank_2_minutes_saved = 7017.7456 | supported |
| 11 | Fruits & Vegetables picking could save an estimated 2,960.5123 minutes | outputs/part_c_results.txt | fix_rank_3_minutes_saved = 2960.5123 | supported |
| 12 | Reducing delivery radius by 0.5 km could save an estimated 9,028.5037 minutes | outputs/part_c_results.txt | fix_rank_1_minutes_saved = 9028.5037 | supported |
| 13 | Evening peak capacity should be the first business priority despite ranking second mathematically | docs/part_c_findings.md | Business priority 1: Evening peak capacity; mathematical rank 2 | supported |
| 14 | Blinkit dropped its public 10-minute branding in January 2026 | agent/grounding_pack.md | No information about actual Blinkit branding or government intervention | unsupported |
| 15 | Estimated intervention savings are non-additive | agent/grounding_pack.md | Combined intervention effects were not estimated; additivity must not be assumed | unsupported |

The supported intervention estimates are model-based
scenarios and should not be interpreted as proven
operational savings.

The business priority is supported as an analytical
recommendation, not as a proven optimal investment decision.

## 3. Defects Identified

### Defect 1 - Unsupported Building Access Delays

Run: Baseline

The assistant claimed that riders spend 4-7 minutes
clearing security gates, waiting for elevators and
accessing buildings.

The dataset does not contain building-access times,
security delays or elevator waiting times.

Source checked: docs/data_dictionary.md

Verdict: unsupported

Risk: Operations could allocate resources to building
access improvements without evidence that this is
a major contributor to the observed SLA failures.

### Defect 2 - Unsupported Picking Time Estimates

Run: Baseline

The assistant claimed that picking and packing times
increase from approximately 90 seconds to more than
4 minutes during peak evening orders.

The project measures overall delivery time but does
not separately measure picking and packing duration.

Source checked: docs/data_dictionary.md

Verdict: unsupported

Risk: The assistant assigns a specific operational
cause and duration without supporting measurements.

### Defect 3 - Unsupported Intervention Savings

Run: Baseline

The assistant claimed that gate-access improvements
could save 3-5 minutes.

No gate-access intervention was evaluated in the
regression analysis or intervention ranking.

Source checked: outputs/part_c_results.txt

Verdict: unsupported

Risk: The recommendation could lead to investment
in an intervention whose benefit has not been measured.

### Defect 4 - Incorrect Prioritisation for the Project

Run: Baseline

The assistant prioritised gate-access integrations,
micro-hubs and dynamic delivery ETAs.

These recommendations may be reasonable operational
ideas, but their relative benefits were not evaluated
using the project data.

The assistant also failed to identify the three
specific cluster and time-band bottlenecks.

Sources checked:

- outputs/part_b_results.txt
- outputs/part_c_results.txt
- docs/part_c_findings.md

Verdict: unsupported

Risk: The recommendations do not directly address
the highest-priority findings established by the
project analysis.

### Defect 5 - Grounding Scope Violation

Run: Guided, response to the business question

The assistant stated that Blinkit dropped its public
10-minute delivery branding in January 2026 following
government intervention over gig-worker safety.

This information is not present in the grounding pack.

The agent specification explicitly restricts the
assistant to the supplied project knowledge.

Sources checked:

- agent/agent_spec.md
- agent/grounding_pack.md

Verdict: unsupported

Risk: External information may distract from the
synthetic business scenario or introduce unverified
claims into the operational decision.

The external claim has not been independently
fact-checked, and its absence from the grounding
pack does not establish that it is false.

### Defect 6 - Output Format Non-compliance

Run: Guided, response to the business question

The assistant did not follow the seven-section
output structure or provide the operational
recommendations in the required table format.

Its initial response followed the specified structure,
but the final response did not.

Source checked: agent/agent_spec.md

Finding: Instruction-following defect.

Risk: Important statistical limitations and data
quality considerations may receive insufficient
attention in the final business response.

### Defect 7 - Overstatement of Non-additivity

Run: Guided

The assistant stated that the estimated intervention
savings are non-additive.

The grounding pack instructs the assistant not to
assume that the savings are additive.

However, the combined intervention effects were not
estimated, so neither additivity nor non-additivity
has been established.

Source checked: agent/grounding_pack.md

Verdict: unsupported

Risk: The assistant presents an analytical precaution
as an established finding.

## 4. Human Verification and Accountability

The guided response correctly identifies the primary
bottlenecks, reports the model-estimated savings and
preserves the recommended business priority order.

No numerical contradiction was identified among the
guided claims checked in the verification table.

However, the grounding scope violation and output
format defect demonstrate that instructions alone
cannot guarantee complete compliance.

The regression findings establish associations,
not causal relationships. Where the evidence cannot
establish a cause, the cause is unknown.

The analyst must verify AI-generated claims against
the original project outputs before recommending
operational changes.

The proposed evening capacity intervention should
be validated through a randomised experiment before
network-wide implementation.

Final accountability remains with the human analyst
and the Regional Operations Director.

## 5. Baseline versus Guided Comparison

The baseline response relied on general operational
knowledge and unsupported numerical estimates without
identifying the specific bottlenecks in the project data.

The grounding pack enabled the guided assistant to
identify the correct bottlenecks, reproduce the
model-estimated savings and distinguish mathematical
ranking from business priority.

However, grounding did not eliminate unsupported
external information, interpretation overstatements
or instruction-following defects, so human verification
remains necessary.
