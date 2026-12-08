from pathlib import Path
import pandas as pd

DATA_FILE = Path("data/default of credit card clients.xls")
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 55)
print("CREDITGUARD AI - FEATURE ENGINEERING")
print("=" * 55)

if not DATA_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

df = pd.read_excel(DATA_FILE, header=1)

print("\nOriginal dataset shape:", df.shape)

bill_cols = [f"BILL_AMT{i}" for i in range(1, 7)]
payment_cols = [f"PAY_AMT{i}" for i in range(1, 7)]
repayment_cols = ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]

# Total bills across six months
df["TOTAL_BILL_AMOUNT"] = df[bill_cols].sum(axis=1)

# Total payments across six months
df["TOTAL_PAYMENT_AMOUNT"] = df[payment_cols].sum(axis=1)

# Number of months with delayed repayment
df["DELAYED_REPAYMENT_COUNT"] = (
    df[repayment_cols] > 0
).sum(axis=1)

# Maximum recorded repayment status
df["MAX_REPAYMENT_STATUS"] = df[repayment_cols].max(axis=1)

# Average repayment status
df["AVG_REPAYMENT_STATUS"] = df[repayment_cols].mean(axis=1)

# Payment to bill ratio, avoiding division by zero
df["PAYMENT_TO_BILL_RATIO"] = (
    df["TOTAL_PAYMENT_AMOUNT"] /
    df["TOTAL_BILL_AMOUNT"].where(df["TOTAL_BILL_AMOUNT"] > 0)
)

# Credit utilization proxy based on first bill amount
df["CREDIT_UTILIZATION"] = (
    df["BILL_AMT1"] / df["LIMIT_BAL"]
)

print("\nNew features created:")
new_features = [
    "TOTAL_BILL_AMOUNT",
    "TOTAL_PAYMENT_AMOUNT",
    "DELAYED_REPAYMENT_COUNT",
    "MAX_REPAYMENT_STATUS",
    "AVG_REPAYMENT_STATUS",
    "PAYMENT_TO_BILL_RATIO",
    "CREDIT_UTILIZATION"
]

for feature in new_features:
    print("-", feature)

print("\nFinal dataset shape:", df.shape)
print("\nFeature preview:")
print(df[["ID"] + new_features].head(5).to_string(index=False))

output_file = OUTPUT_DIR / "creditguard_engineered_features.csv"
df.to_csv(output_file, index=False)

print("\nSaved:", output_file)
print("Original Excel dataset remains unchanged.")
