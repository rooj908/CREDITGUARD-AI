# CREDITGUARD AI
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
- The original test set was previously used for an initial Logistic Regression baseline evaluation. Final reporting must disclose this exposure.
- These models are for historical research and portfolio
  demonstration, not production lending decisions.
