from pathlib import Path
import pandas as pd
import joblib
import matplotlib.pyplot as plt

model = joblib.load("models/random_forest_baseline.joblib")

X_train = pd.read_csv("data/processed/X_model_train.csv")

importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
).reset_index(drop=True)

Path("reports/figures").mkdir(parents=True, exist_ok=True)

importance.to_csv(
    "reports/random_forest_feature_importance.csv",
    index=False
)

print("=" * 65)
print("CREDITGUARD AI - RANDOM FOREST FEATURE IMPORTANCE")
print("=" * 65)

print("\nTOP 15 FEATURES")
print(importance.head(15).to_string(index=False))

plt.figure(figsize=(11, 7))
top_features = importance.head(15).sort_values("Importance")

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.title("Random Forest - Top 15 Feature Importance")
plt.xlabel("Importance Score")
plt.ylabel("Features")
plt.tight_layout()

plt.savefig(
    "reports/figures/random_forest_feature_importance.png",
    dpi=150
)

plt.close()

print("\nCSV saved: reports/random_forest_feature_importance.csv")
print("Chart saved: reports/figures/random_forest_feature_importance.png")
print("\nFEATURE IMPORTANCE ANALYSIS COMPLETED")
