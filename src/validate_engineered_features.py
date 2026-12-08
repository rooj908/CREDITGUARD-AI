import numpy as np
import pandas as pd

file_path = "data/processed/creditguard_engineered_features.csv"
df = pd.read_csv(file_path)

features = [
    "TOTAL_BILL_AMOUNT",
    "TOTAL_PAYMENT_AMOUNT",
    "DELAYED_REPAYMENT_COUNT",
    "MAX_REPAYMENT_STATUS",
    "AVG_REPAYMENT_STATUS",
    "PAYMENT_TO_BILL_RATIO",
    "CREDIT_UTILIZATION"
]

print("=" * 55)
print("FEATURE ENGINEERING VALIDATION")
print("=" * 55)

print("\nDataset shape:", df.shape)

print("\nMissing values:")
print(df[features].isnull().sum())

print("\nInfinite values:")
print(
    pd.Series(
        np.isinf(df[features].select_dtypes(include="number")).sum(),
        index=features
    )
)

print("\nFeature statistics:")
print(df[features].describe().round(3).to_string())

print("\nDelayed repayment count validation:")
print(df["DELAYED_REPAYMENT_COUNT"].value_counts().sort_index())

print("\nTarget distribution:")
print(df["default payment next month"].value_counts())

print("\nValidation completed.")
