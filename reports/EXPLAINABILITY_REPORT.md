# CREDITGUARD AI
## Model Explainability and Feature Importance

### Objective
Compare Random Forest impurity-based importance with permutation importance.

### Methodology
- Random Forest importance measures how the model used features in its tree splits.
- Permutation importance measures the decrease in validation ROC-AUC after shuffling a feature.
- Permutation analysis used five repeats and ROC-AUC scoring.

### Top 15 Features by Permutation Importance

| Feature | Random Forest Importance | Permutation Mean | Permutation Std |
|---|---:|---:|---:|
| PAY_0 | 0.13045 | 0.01751 | 0.00177 |
| MAX_REPAYMENT_STATUS | 0.13623 | 0.01210 | 0.00158 |
| LIMIT_BAL | 0.03122 | 0.00968 | 0.00200 |
| CREDIT_UTILIZATION | 0.04165 | 0.00968 | 0.00219 |
| DELAYED_REPAYMENT_COUNT | 0.09741 | 0.00623 | 0.00134 |
| TOTAL_PAYMENT_AMOUNT | 0.03778 | 0.00398 | 0.00063 |
| AVG_REPAYMENT_STATUS | 0.08203 | 0.00367 | 0.00120 |
| PAY_AMT2 | 0.02645 | 0.00285 | 0.00046 |
| PAY_4 | 0.02510 | 0.00182 | 0.00031 |
| BILL_AMT1 | 0.03116 | 0.00154 | 0.00041 |
| PAY_AMT1 | 0.02617 | 0.00122 | 0.00054 |
| BILL_AMT5 | 0.02150 | 0.00107 | 0.00095 |
| PAY_2 | 0.03996 | 0.00103 | 0.00082 |
| BILL_AMT2 | 0.02324 | 0.00094 | 0.00042 |
| PAY_3 | 0.01025 | 0.00093 | 0.00021 |

### Key Findings
- PAY_0 and MAX_REPAYMENT_STATUS rank highly in both analyses.
- LIMIT_BAL and CREDIT_UTILIZATION are prominent in permutation analysis.
- Correlated features can distribute importance across multiple variables.
- Importance scores describe model behavior, not causation.
- These results do not establish why an individual customer may default.

### Dataset Limitation
The analysis uses historical Taiwan credit-card data from 2005. Results should not be treated as current banking evidence.

### Output Files
- reports/random_forest_feature_importance.csv
- reports/random_forest_permutation_importance.csv
- reports/feature_importance_comparison.csv
- reports/figures/random_forest_feature_importance.png