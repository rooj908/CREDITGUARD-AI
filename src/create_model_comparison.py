from pathlib import Path
import pandas as pd

results = pd.DataFrame([
    {
        "Model": "Logistic Regression",
        "Threshold": 0.30,
        "Accuracy": 0.7794,
        "Precision": 0.5013,
        "Recall": 0.5320,
        "F1_Score": 0.5162,
        "ROC_AUC": 0.7455
    },
    {
        "Model": "Random Forest",
        "Threshold": 0.50,
        "Accuracy": 0.7708,
        "Precision": 0.4858,
        "Recall": 0.6121,
        "F1_Score": 0.5417,
        "ROC_AUC": 0.7822
    }
])

Path("reports").mkdir(exist_ok=True)

results.to_csv(
    "reports/model_comparison.csv",
    index=False
)

report = """# CREDITGUARD AI
## Model Comparison Report

### Models Evaluated
1. Logistic Regression
2. Random Forest Classifier

### Validation Results

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Threshold | 0.30 | 0.50 |
| Accuracy | 77.94% | 77.08% |
| Precision | 50.13% | 48.58% |
| Recall | 53.20% | 61.21% |
| F1 Score | 51.62% | 54.17% |
| ROC-AUC | 74.55% | 78.22% |

### Conclusion
Random Forest achieved a higher validation F1 score,
recall, and ROC-AUC than Logistic Regression at the
selected candidate thresholds.

Logistic Regression achieved slightly higher accuracy
and precision.

Random Forest is the current leading candidate for
further evaluation.

### Important Notes
- Results are based on validation data.
- Thresholds were selected using validation results.
- Final test data remains untouched.
- These models are for historical research and portfolio
  demonstration, not production lending decisions.
"""

Path("reports/MODEL_COMPARISON_REPORT.md").write_text(
    report,
    encoding="utf-8"
)

print("MODEL COMPARISON REPORT CREATED")
print("CSV: reports/model_comparison.csv")
print("Report: reports/MODEL_COMPARISON_REPORT.md")
print("\n")
print(results.to_string(index=False))
