# Day 22 — Python Baseline Assessment

Status: PASS WITH CORRECTIONS
Score: 90/100

## Scenario

Validate e-commerce order records, detect duplicates, separate
valid and rejected records, record rejection reasons and calculate
valid revenue.

## Recorded execution results

- Total received: 10
- Valid records: 5
- Rejected records: 5
- Valid revenue: ₹4,700

## Valid order revenue

| Order ID | Revenue |
|---|---:|
| ORD001 | ₹1,000 |
| ORD002 | ₹1,500 |
| ORD003 | ₹600 |
| ORD006 | ₹1,000 |
| ORD009 | ₹600 |
| Total | ₹4,700 |

## Strengths recorded

- Functions and modular structure.
- Set-based duplicate detection.
- Multiple validation reasons.
- Correct revenue aggregation.

## Corrections identified

1. Use `.strip()` to validate whitespace-only identifiers.
2. Validate order ID type before set membership.
3. Validate non-finite numeric values.
4. Define an explicit duplicate-resolution policy.
5. Use appropriate exception handling for external input
   and database operations.

## Execution environment

The recorded execution used the Day21 virtual environment.
The assessment used standard-library Python functionality.

## Source integrity

The original conversation contains execution output and assessment
feedback. The exact original `python_baseline.py` source file has
not been recovered into this reconstruction.

Do not replace the missing original code with an invented
implementation and label it as the learner's original submission.
