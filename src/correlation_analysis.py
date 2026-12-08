import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

target = "default payment next month"

numeric_cols = [
    "LIMIT_BAL", "AGE",
    "PAY_0", "PAY_2", "PAY_3",
    "PAY_4", "PAY_5", "PAY_6",
    "BILL_AMT1", "BILL_AMT2", "BILL_AMT3",
    "BILL_AMT4", "BILL_AMT5", "BILL_AMT6",
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3",
    "PAY_AMT4", "PAY_AMT5", "PAY_AMT6",
    target
]

correlation = df[numeric_cols].corr()

target_corr = correlation[target].drop(target)
target_corr = target_corr.sort_values(
    key=abs,
    ascending=False
)

print("\n===== CORRELATION WITH DEFAULT TARGET =====")
print(target_corr.round(4).to_string())

Path("reports").mkdir(exist_ok=True)

correlation.to_csv("reports/correlation_matrix.csv")
target_corr.to_csv("reports/correlation_with_default.csv")

print("\nReports saved successfully.")
print("\n===== CORRELATION ANALYSIS COMPLETED =====")
