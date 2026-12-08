
# CREDITGUARD AI
## Logistic Regression Baseline Model Report

### 1. Model Overview
- Algorithm: Logistic Regression
- Dataset: UCI Default of Credit Card Clients
- Total historical records: 30,000
- Input features: 26
- Target: Default payment next month
- Personal demographic features excluded from model inputs.

### 2. Data Splitting
- Model training: 19,200 records
- Validation: 4,800 records
- Final test: 6,000 records
- Stratified sampling used.
- Random state: 42.

### 3. Preprocessing
- Missing values handled using median imputation.
- StandardScaler used for feature scaling.
- Imputer and scaler fitted on training data only.
- Validation data transformed using training parameters.

### 4. Initial Baseline Test Results
Default threshold: 0.50

- Accuracy: 80.85%
- Precision: 65.08%
- Recall: 28.94%
- F1 Score: 40.06%
- ROC-AUC: 74.02%

### 5. Validation Threshold Comparison

| Threshold | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| 0.30 | 77.94% | 50.13% | 53.20% | 51.62% |
| 0.35 | 79.19% | 53.20% | 49.34% | 51.20% |
| 0.40 | 80.35% | 57.45% | 43.22% | 49.33% |
| 0.45 | 81.02% | 62.08% | 36.53% | 46.00% |
| 0.50 | 80.75% | 64.44% | 29.00% | 40.00% |
| 0.55 | 80.33% | 65.05% | 24.01% | 35.08% |
| 0.60 | 80.15% | 67.75% | 19.59% | 30.39% |

Validation ROC-AUC: 74.55%

### 6. Selected Validation Threshold
Candidate threshold: 0.30

Confusion matrix:

| Actual / Predicted | Non-default | Default |
|---|---:|---:|
| Non-default | 3,176 | 562 |
| Default | 497 | 565 |

- Accuracy: 78.03%
- Precision: 50.13%
- Recall: 53.20%
- F1 Score: 51.62%

### 7. Interpretation
The default threshold of 0.50 produced relatively high precision but low recall.
A threshold of 0.30 improved default-class recall and F1 score, while increasing false positives.

The 0.30 threshold is a validation-based candidate, not a final operational decision.
Threshold selection should consider the costs of false positives and false negatives.

### 8. Limitations
- The original test set was used for an initial Logistic Regression baseline evaluation. This is a test-set exposure limitation and must be disclosed in final reporting.
- The dataset represents historical Taiwan credit-card data from 2005.
- Results do not establish performance on current banking populations.
- Correlation and predictive performance do not establish causation.
- This is an educational and portfolio research project, not a production lending decision system.
- The original 6,000-record test set was used once for an initial Logistic Regression baseline evaluation before validation-based model selection. It must therefore not be described as completely untouched.

### 9. Next Steps
- Compare Logistic Regression with another classification algorithm.
- Evaluate models on the same validation dataset.
- Select a candidate model and threshold using validation results.
- Perform final evaluation with the test-set usage limitation clearly disclosed.
