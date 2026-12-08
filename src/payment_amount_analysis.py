import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

payment_cols = [
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3",
    "PAY_AMT4", "PAY_AMT5", "PAY_AMT6"
]

result = df.groupby("default payment next month")[payment_cols].agg(
    ["mean", "median", "min", "max"]
)

result.index = ["No Default", "Default"]

print("\n===== PAYMENT AMOUNT ANALYSIS =====")
print(result.round(2).to_string())

Path("reports").mkdir(exist_ok=True)

result.to_csv("reports/payment_amount_analysis.csv")

print("\nReport saved: reports/payment_amount_analysis.csv")
print("\n===== PAYMENT AMOUNT ANALYSIS COMPLETED =====")
