from pathlib import Path
import pandas as pd
import joblib

from sklearn.inspection import permutation_importance

DATA = Path("data/processed")

X_val = pd.read_csv(DATA / "X_validation.csv")
y_val = pd.read_csv(DATA / "y_validation.csv").iloc[:, 0]

model = joblib.load("models/random_forest_baseline.joblib")

print("Calculating permutation importance...")
print("Scoring metric: ROC-AUC")
print("Repeats: 5")

result = permutation_importance(
    model,
    X_val,
    y_val,
    scoring="roc_auc",
    n_repeats=5,
    random_state=42,
    n_jobs=1
)

importance = pd.DataFrame({
    "Feature": X_val.columns,
    "Importance_Mean": result.importances_mean,
    "Importance_Std": result.importances_std
})

importance = importance.sort_values(
    "Importance_Mean",
    ascending=False
).reset_index(drop=True)

Path("reports").mkdir(exist_ok=True)

importance.to_csv(
    "reports/random_forest_permutation_importance.csv",
    index=False
)

print("\nTOP 15 PERMUTATION IMPORTANCE FEATURES")
print(importance.head(15).round(5).to_string(index=False))

print("\nSaved: reports/random_forest_permutation_importance.csv")
print("\nPERMUTATION IMPORTANCE COMPLETED")
