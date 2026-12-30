# blinkit-quick-commerce-analytics
Blinkit Delivery SLA Diagnostic – Business Analytics Capstone Project


## Part A.1 - Data Foundation

### Data Fingerprint

```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

### Data Cleaning Rules and Rationale

1. **Exact duplicates:** Removed exact duplicate rows while retaining
   the first occurrence to prevent double-counting of orders.

2. **Defect counting:** Counted missing values, impossible values
   and inconsistent text spellings before correction to maintain
   a transparent data-quality audit trail.

3. **Text standardisation:** Standardised cluster and category
   names to ensure consistent grouping and accurate aggregation.

4. **Impossible values:** Replaced delivery times above 90 minutes
   and distances above 10 km with their respective valid medians
   because the median is less sensitive to extreme values.
   Both medians were calculated on the deduplicated dataset
   before any replacements were made.

5. **Missing delivery times:** Removed records with blank delivery
   times because their SLA performance cannot be determined.

6. **Derived columns:** Created date, hour, time band, SLA and
   category flags to support consistent segmentation, KPI
   calculations and subsequent statistical analysis.

### SLA Definition

An order is classified as on time when delivery_min <= 10.
A strict definition of delivery_min < 10 is retained for
sensitivity analysis.

### Data Cleaning Summary

| Metric | Value |
|---|---:|
| Raw records | 9060 |
| Exact duplicates removed | 60 |
| Records after deduplication | 9000 |
| Missing delivery records removed | 266 |
| Impossible delivery values corrected | 23 |
| Impossible distance values corrected | 42 |
| Final cleaned records | 8734 |
| Standardised clusters | 6 |
| Standardised categories | 5 |

Detailed results: outputs/part_a_results.txt

## Installation and Execution Order

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the following commands from the repository root
in the specified order:

```bash
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

Part D consists of written deliverables and recorded AI
assistant interactions and does not require a separate script.

## AI-Help Disclosure

ChatGPT was used to assist with the following parts of
the project:

- Part A: Data cleaning, KPI calculations, Python code
  and debugging.
- Part B: Data aggregation, hypothesis testing,
  Python code and statistical interpretation.
- Part C: Regression modelling, multicollinearity,
  intervention calculations, residual analysis
  and Python code.
- Part D: Agent specification, grounding pack,
  verification framework, chart specifications
  and executive memo.
- GitHub repository setup, documentation and
  validation scripts.

Gemini Free was used for the baseline and guided
AI assistant runs in Part D.

The code was executed in Google Colab and the analytical
outputs were reviewed and validated before submission.
