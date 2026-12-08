from pathlib import Path
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

DATA = Path("data/processed")

X_train = pd.read_csv(DATA / "X_model_train_scaled.csv")
X_val = pd.read_csv(DATA / "X_validation_scaled.csv")

y_train = pd.read_csv(DATA / "y_model_train.csv").iloc[:, 0]
y_val = pd.read_csv(DATA / "y_validation.csv").iloc[:, 0]

model = LogisticRegression(max_iter=1000, random_state=42)
model.fit(X_train, y_train)

probabilities = model.predict_proba(X_val)[:, 1]

thresholds = [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]

results = []

print("=" * 75)
print("CREDITGUARD AI - VALIDATION THRESHOLD COMPARISON")
print("=" * 75)

for threshold in thresholds:
    predictions = (probabilities >= threshold).astype(int)

    results.append({
        "Threshold": threshold,
        "Accuracy": round(accuracy_score(y_val, predictions), 4),
        "Precision": round(precision_score(y_val, predictions, zero_division=0), 4),
        "Recall": round(recall_score(y_val, predictions, zero_division=0), 4),
        "F1_Score": round(f1_score(y_val, predictions, zero_division=0), 4)
    })

results_df = pd.DataFrame(results)

print("\nTHRESHOLD PERFORMANCE")
print(results_df.to_string(index=False))

print("\nROC-AUC:", round(roc_auc_score(y_val, probabilities), 4))

results_df.to_csv(
    "reports/logistic_threshold_comparison.csv",
    index=False
)

print("\nResults saved: reports/logistic_threshold_comparison.csv")
print("\nTHRESHOLD ANALYSIS COMPLETED")
