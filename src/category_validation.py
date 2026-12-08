import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

print("\n===== CATEGORY VALIDATION =====")

columns = ["SEX", "EDUCATION", "MARRIAGE"]

for col in columns:
    print(f"\n{col} CATEGORY COUNTS")
    print(df[col].value_counts().sort_index())

print("\n===== REPAYMENT STATUS MEANING =====")

pay_cols = ["PAY_0", "PAY_2", "PAY_3",
            "PAY_4", "PAY_5", "PAY_6"]

for col in pay_cols:
    print(f"\n{col}")
    print(df[col].value_counts().sort_index())

print("\n===== NEGATIVE BILL INVESTIGATION =====")

bill_cols = [f"BILL_AMT{i}" for i in range(1, 7)]

for col in bill_cols:
    count = (df[col] < 0).sum()
    print(f"{col}: {count} negative records")

negative_records = df[
    (df[bill_cols] < 0).any(axis=1)
]

print("\nCustomers with at least one negative bill:",
      len(negative_records))

print("\nSample negative bill records:")
print(
    negative_records[
        ["ID", "LIMIT_BAL", "AGE"] + bill_cols +
        ["default payment next month"]
    ].head(15).to_string(index=False)
)

Path("reports").mkdir(exist_ok=True)

negative_records.to_csv(
    "reports/negative_bill_records.csv",
    index=False
)

print("\nNegative bill records saved successfully.")
print("===== CATEGORY VALIDATION COMPLETED =====")
