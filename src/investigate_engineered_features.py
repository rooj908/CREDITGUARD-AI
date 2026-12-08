import pandas as pd

df = pd.read_csv(
    "data/processed/creditguard_engineered_features.csv"
)

print("=" * 55)
print("ENGINEERED FEATURE INVESTIGATION")
print("=" * 55)

# 1. Investigate missing payment ratios
missing = df[df["PAYMENT_TO_BILL_RATIO"].isna()]

print("\n1. Missing payment ratios")
print("Total:", len(missing))
print("Zero or negative bill:",
      (missing["TOTAL_BILL_AMOUNT"] <= 0).sum())

# 2. Investigate very high payment ratios
high_ratio = df[df["PAYMENT_TO_BILL_RATIO"] > 10]

print("\n2. Payment ratios above 10")
print("Total customers:", len(high_ratio))

print(high_ratio[
    ["ID", "TOTAL_BILL_AMOUNT",
     "TOTAL_PAYMENT_AMOUNT", "PAYMENT_TO_BILL_RATIO"]
].head(10).to_string(index=False))

# 3. Investigate high credit utilization
high_util = df[df["CREDIT_UTILIZATION"] > 1]

print("\n3. Credit utilization above 100%")
print("Total customers:", len(high_util))

print(high_util[
    ["ID", "LIMIT_BAL", "BILL_AMT1", "CREDIT_UTILIZATION"]
].head(10).to_string(index=False))

# 4. Check target distribution
print("\n4. Target distribution")
print(df["default payment next month"].value_counts())

print("\nInvestigation completed.")
