import pandas as pd

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

bill_cols = [f"BILL_AMT{i}" for i in range(1, 7)]

df["has_negative_bill"] = (df[bill_cols] < 0).any(axis=1)

print("\n===== NEGATIVE BILL DEFAULT ANALYSIS =====")

summary = df.groupby("has_negative_bill").agg(
    total_customers=("ID", "count"),
    default_customers=("default payment next month", "sum")
)

summary["default_rate_pct"] = (
    summary["default_customers"] /
    summary["total_customers"] * 100
).round(2)

print(summary)

print("\n===== NEGATIVE BILL AMOUNT SUMMARY =====")

for col in bill_cols:
    negative_values = df.loc[df[col] < 0, col]

    print(f"\n{col}")
    print("Count:", len(negative_values))
    print("Minimum:", negative_values.min())
    print("Maximum:", negative_values.max())
    print("Average:", round(negative_values.mean(), 2))

print("\n===== COMPLETED =====")
