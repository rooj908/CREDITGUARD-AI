import pandas as pd
from pathlib import Path

FILE = Path("data/default of credit card clients.xls")
OUTPUT = Path("reports")

OUTPUT.mkdir(exist_ok=True)

df = pd.read_excel(FILE, header=1)

print("\n" + "=" * 55)
print("       CREDITGUARD AI - DATA QUALITY AUDIT")
print("=" * 55)

print("\n1. DATASET OVERVIEW")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Memory Usage (MB):", round(df.memory_usage(deep=True).sum() / 1024**2, 2))

print("\n2. CUSTOMER ID VALIDATION")
print("Unique IDs:", df["ID"].nunique())
print("Duplicate IDs:", df["ID"].duplicated().sum())
print("ID Range:", df["ID"].min(), "-", df["ID"].max())

print("\n3. MISSING VALUES")
missing = df.isnull().sum()
print(missing[missing > 0] if missing.any() else "No missing values found.")

print("\n4. DUPLICATE RECORDS")
print("Duplicate Rows:", df.duplicated().sum())

print("\n5. TARGET DISTRIBUTION")
target = "default payment next month"
print(df[target].value_counts().sort_index())
print("\nTarget Percentage:")
print((df[target].value_counts(normalize=True).sort_index() * 100).round(2))

print("\n6. CATEGORICAL VALUE INVESTIGATION")
for col in ["SEX", "EDUCATION", "MARRIAGE"]:
    print(f"\n{col}:")
    print(df[col].value_counts(dropna=False).sort_index())

print("\n7. REPAYMENT STATUS INVESTIGATION")
for col in ["PAY_0", "PAY_2", "PAY_3", "PAY_4", "PAY_5", "PAY_6"]:
    print(f"\n{col}:")
    print(df[col].value_counts(dropna=False).sort_index())

print("\n8. AGE VALIDATION")
print("Minimum Age:", df["AGE"].min())
print("Maximum Age:", df["AGE"].max())
print("Age Below 18:", (df["AGE"] < 18).sum())

print("\n9. CREDIT LIMIT VALIDATION")
print("Minimum:", df["LIMIT_BAL"].min())
print("Maximum:", df["LIMIT_BAL"].max())
print("Zero or Negative Limits:", (df["LIMIT_BAL"] <= 0).sum())

print("\n10. NEGATIVE BILL AMOUNTS")
bill_cols = [f"BILL_AMT{i}" for i in range(1, 7)]
for col in bill_cols:
    print(col, ":", (df[col] < 0).sum())

print("\n11. NEGATIVE PAYMENT AMOUNTS")
payment_cols = [f"PAY_AMT{i}" for i in range(1, 7)]
for col in payment_cols:
    print(col, ":", (df[col] < 0).sum())

print("\n12. DATA TYPES")
print(df.dtypes.to_string())

print("\n13. AUDIT REPORT SAVING")
df.describe().T.to_csv(OUTPUT / "numerical_summary.csv")
missing.rename("missing_count").to_csv(OUTPUT / "missing_values_report.csv")

print("Numerical summary saved.")
print("Missing values report saved.")

print("\n" + "=" * 55)
print("       DATA QUALITY AUDIT COMPLETED")
print("=" * 55)
