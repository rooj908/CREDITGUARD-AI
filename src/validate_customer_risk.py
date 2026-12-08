import pandas as pd
from pathlib import Path

path = Path("reports/customer_risk_scores.csv")
df = pd.read_csv(path)

print("=" * 60)
print("CUSTOMER RISK DATA VALIDATION")
print("=" * 60)

print("\nTotal records:", len(df))
print("Duplicate IDs:", df["Record_ID"].duplicated().sum())
print("Missing values:", df.isnull().sum().sum())

print("\nScore range:")
print("Minimum:", df["Model_Score"].min())
print("Maximum:", df["Model_Score"].max())

print("\nInvalid scores:",
      ((df["Model_Score"] < 0) |
       (df["Model_Score"] > 1)).sum())

print("\nRisk category consistency:")
print("Low:", (df["Model_Score"] < 0.30).sum())
print("Medium:", (
    (df["Model_Score"] >= 0.30) &
    (df["Model_Score"] < 0.50)
).sum())
print("High:", (df["Model_Score"] >= 0.50).sum())

print("\nPredicted default distribution:")
print(df["Predicted_Default"].value_counts().sort_index())

print("\nVALIDATION COMPLETED")
