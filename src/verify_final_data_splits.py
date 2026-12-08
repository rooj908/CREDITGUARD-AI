import pandas as pd
from pathlib import Path

base = Path("data/processed")

files = [
    "X_train.csv",
    "X_test.csv",
    "y_train.csv",
    "y_test.csv",
    "X_model_train.csv",
    "X_validation.csv",
    "y_model_train.csv",
    "y_validation.csv"
]

print("=" * 60)
print("CREDITGUARD AI - DATA SPLIT VERIFICATION")
print("=" * 60)

for name in files:
    path = base / name

    if path.exists():
        df = pd.read_csv(path)
        print(f"{name:<30} Shape: {df.shape}")
    else:
        print(f"{name:<30} MISSING")

print("\nDATA SPLIT VERIFICATION COMPLETED")
