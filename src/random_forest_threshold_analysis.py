from pathlib import Path
import pandas as pd
import joblib

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

DATA = Path("data/processed")

X_val = pd.read_csv(DATA / "X_validation.csv")
y_val = pd.read_csv(DATA / "y_validation.csv").iloc[:, 0]

model = joblib.load("models/random_forest_baseline.joblib")
probabilities = model.predict_proba(X_val)[:, 1]

thresholds = [0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60]

results = []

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

print("=" * 75)
print("CREDITGUARD AI - RANDOM FOREST THRESHOLD ANALYSIS")
print("=" * 75)

print(results_df.to_string(index=False))

results_df.to_csv(
    "reports/random_forest_threshold_comparison.csv",
    index=False
)

print("\nResults saved successfully.")
print("RANDOM FOREST THRESHOLD ANALYSIS COMPLETED")
