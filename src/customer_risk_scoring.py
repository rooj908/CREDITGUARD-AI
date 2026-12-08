from pathlib import Path
import pandas as pd
import joblib

DATA = Path("data/processed")
OUTPUT = Path("reports")

model = joblib.load("models/random_forest_final.joblib")
X_test = pd.read_csv(DATA / "X_test.csv")

scores = model.predict_proba(X_test)[:, 1]

risk = pd.DataFrame({
    "Record_ID": [
        f"TEST_RECORD_{i:05d}"
        for i in range(1, len(X_test) + 1)
    ],
    "Model_Score": scores
})

risk["Predicted_Default"] = (
    risk["Model_Score"] >= 0.50
).astype(int)

risk["Risk_Level"] = pd.cut(
    risk["Model_Score"],
    bins=[-0.001, 0.30, 0.50, 1.001],
    labels=["Low", "Medium", "High"],
    right=False
)

OUTPUT.mkdir(exist_ok=True)

risk.to_csv(
    OUTPUT / "customer_risk_scores.csv",
    index=False
)

print("=" * 60)
print("CREDITGUARD AI - CUSTOMER RISK SCORING")
print("=" * 60)

print("\nTOTAL RECORDS:", len(risk))

print("\nRISK CATEGORY DISTRIBUTION")
print(risk["Risk_Level"].value_counts().to_string())

print("\nAVERAGE MODEL SCORE BY RISK LEVEL")
print(
    risk.groupby("Risk_Level", observed=True)["Model_Score"]
    .mean()
    .round(4)
    .to_string()
)

print("\nSAMPLE CUSTOMER RISK SCORES")
print(risk.head(10).to_string(index=False))

print("\nSaved: reports/customer_risk_scores.csv")
print("\nCUSTOMER RISK SCORING COMPLETED")
