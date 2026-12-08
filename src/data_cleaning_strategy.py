import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

bill_cols = [f"BILL_AMT{i}" for i in range(1, 7)]
pay_cols = [f"PAY_AMT{i}" for i in range(1, 7)]

issues = [
    {
        "issue": "Missing values",
        "records": int(df.isnull().any(axis=1).sum()),
        "decision": "No cleaning required",
        "reason": "No missing values detected"
    },
    {
        "issue": "Duplicate rows",
        "records": int(df.duplicated().sum()),
        "decision": "No cleaning required",
        "reason": "No duplicate rows detected"
    },
    {
        "issue": "Duplicate customer IDs",
        "records": int(df["ID"].duplicated().sum()),
        "decision": "No cleaning required",
        "reason": "Customer IDs are unique"
    },
    {
        "issue": "Unknown education codes",
        "records": int(df["EDUCATION"].isin([0, 5, 6]).sum()),
        "decision": "Preserve and investigate",
        "reason": "Original category meanings are undocumented"
    },
    {
        "issue": "Unknown marriage code",
        "records": int((df["MARRIAGE"] == 0).sum()),
        "decision": "Preserve and investigate",
        "reason": "Original category meaning is undocumented"
    },
    {
        "issue": "Customers with negative bills",
        "records": int((df[bill_cols] < 0).any(axis=1).sum()),
        "decision": "Preserve",
        "reason": "Negative values may represent valid account adjustments"
    },
    {
        "issue": "Negative payment amounts",
        "records": int((df[pay_cols] < 0).any(axis=1).sum()),
        "decision": "No cleaning required",
        "reason": "No negative payment amounts detected"
    },
    {
        "issue": "Numerical outliers",
        "records": "See numerical_outlier_report.csv",
        "decision": "Preserve and investigate",
        "reason": "Statistical outliers are not automatically data errors"
    }
]

report = pd.DataFrame(issues)

Path("reports").mkdir(exist_ok=True)

report.to_csv(
    "reports/data_cleaning_strategy.csv",
    index=False
)

print("\n===== DATA CLEANING STRATEGY =====")
print(report.to_string(index=False))

print("\nReport saved: reports/data_cleaning_strategy.csv")
print("\n===== CLEANING STRATEGY COMPLETED =====")
