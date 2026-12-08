from pathlib import Path
from ucimlrepo import fetch_ucirepo

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)

print("Downloading the official UCI dataset...")
dataset = fetch_ucirepo(id=350)

features = dataset.data.features
targets = dataset.data.targets

import pandas as pd

df = pd.concat([features, targets], axis=1)
output = DATA_DIR / "credit_default_clients.csv"
df.to_csv(output, index=False)

print(f"Saved {len(df):,} rows and {len(df.columns)} columns to: {output}")
print("\nColumns:")
print(df.columns.tolist())
print("\nTarget distribution:")
target_col = "default.payment.next.month"
if target_col in df.columns:
    print(df[target_col].value_counts(dropna=False))
else:
    print("Target column name differs; inspect the saved CSV.")
