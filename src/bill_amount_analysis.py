import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

bill_cols = [
    "BILL_AMT1", "BILL_AMT2", "BILL_AMT3",
    "BILL_AMT4", "BILL_AMT5", "BILL_AMT6"
]

result = df.groupby("default payment next month")[bill_cols].agg(
    ["mean", "median", "min", "max"]
)

result.index = ["No Default", "Default"]

print("\n===== BILL AMOUNT ANALYSIS =====")
print(result.round(2).to_string())

Path("reports").mkdir(exist_ok=True)

result.to_csv("reports/bill_amount_analysis.csv")

print("\nReport saved: reports/bill_amount_analysis.csv")
print("\n===== BILL AMOUNT ANALYSIS COMPLETED =====")
