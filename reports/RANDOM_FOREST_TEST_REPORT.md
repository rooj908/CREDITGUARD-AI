# CREDITGUARD AI
## Random Forest Final Test Evaluation

### Model Configuration
- Algorithm: Random Forest Classifier
- Estimators: 100
- Maximum depth: 10
- Minimum samples per leaf: 5
- Class weight: Balanced
- Random state: 42
- Classification threshold: 0.50

### Test Dataset
- Records: 6,000
- Non-default: 4,673
- Default: 1,327

### Evaluation Results

| Metric | Result |
|---|---:|
| Accuracy | 76.95% |
| Precision | 48.32% |
| Recall | 60.81% |
| F1 Score | 53.85% |
| ROC-AUC | 77.77% |

### Confusion Matrix

| Actual / Predicted | Non-default | Default |
|---|---:|---:|
| Non-default | 3,810 | 863 |
| Default | 520 | 807 |

### Interpretation
The model identified 807 of the 1,327 default-class
records at the selected threshold.

It missed 520 default-class records and incorrectly
classified 863 non-default records as default.

### Validation Comparison
- Validation F1: 54.17%
- Test F1: 53.85%
- Validation ROC-AUC: 78.22%
- Test ROC-AUC: 77.77%

### Test-Set Exposure Disclosure
The original test dataset was used previously for an
initial Logistic Regression baseline evaluation.
Therefore, this test set is not described as completely
untouched at the project level.

### Limitations
- Historical Taiwan credit-card dataset from 2005.
- Results may not represent current banking populations.
- Model predictions do not establish causation.
- Educational and portfolio research only.
- Not suitable for autonomous real-world lending decisions.

### Saved Model
models/random_forest_final.joblib
