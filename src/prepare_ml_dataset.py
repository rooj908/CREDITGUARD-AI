from pathlib import Path
import pandas as pd

source = Path("data/processed/creditguard_engineered_features.csv")
output = Path("data/processed/creditguard_ml_features.csv")

df = pd.read_csv(source)

remove_columns = [
    "ID",
    "SEX",
    "EDUCATION",
    "MARRIAGE",
    "AGE"
]

ml_df = df.drop(columns=remove_columns)

ml_df.to_csv(output, index=False)

print("=" * 55)
print("ML FEATURE DATASET CREATED")
print("=" * 55)

print("\nDataset shape:", ml_df.shape)
print("\nColumns:")
print(ml_df.columns.tolist())

print("\nMissing values:")
print(ml_df.isnull().sum())

print("\nTarget distribution:")
print(ml_df["default payment next month"].value_counts())

print("\nSaved:", output)
print("\nOriginal datasets remain unchanged.")
