from pathlib import Path

report = """# CREDITGUARD AI
## Random Forest Feature Importance Report

### Objective
Identify which input features contribute most to the
trained Random Forest model's predictions.

### Top 15 Features

| Feature | Importance |
|---|---:|
| MAX_REPAYMENT_STATUS | 0.136227 |
| PAY_0 | 0.130450 |
| DELAYED_REPAYMENT_COUNT | 0.097407 |
| AVG_REPAYMENT_STATUS | 0.082033 |
| CREDIT_UTILIZATION | 0.041648 |
| PAY_2 | 0.039957 |
| PAYMENT_TO_BILL_RATIO | 0.037950 |
| TOTAL_PAYMENT_AMOUNT | 0.037780 |
| TOTAL_BILL_AMOUNT | 0.035107 |
| LIMIT_BAL | 0.031215 |
| BILL_AMT1 | 0.031158 |
| PAY_AMT2 | 0.026447 |
| PAY_AMT1 | 0.026170 |
| PAY_4 | 0.025097 |
| BILL_AMT2 | 0.023243 |

### Key Observations
- Repayment history features have the highest importance.
- PAY_0 is among the strongest individual original features.
- Engineered repayment features also rank highly.
- Credit utilization contributes useful predictive information.

### Important Limitations
- Feature importance measures model-specific predictive contribution.
- It does not establish causation.
- Correlated features can share or redistribute importance.
- Importance scores do not explain an individual prediction.
- This analysis is based on historical Taiwan credit-card
  data from 2005.

### Output Files
- reports/random_forest_feature_importance.csv
- reports/figures/random_forest_feature_importance.png
"""

Path("reports/FEATURE_IMPORTANCE_REPORT.md").write_text(
    report,
    encoding="utf-8"
)

print("FEATURE IMPORTANCE REPORT CREATED")
print("File: reports/FEATURE_IMPORTANCE_REPORT.md")
print("Size:", Path("reports/FEATURE_IMPORTANCE_REPORT.md").stat().st_size, "bytes")
