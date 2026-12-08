import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

bins = [0, 50000, 100000, 200000, 300000, 500000, 1000000]

labels = [
    "0-50000",
    "50001-100000",
    "100001-200000",
    "200001-300000",
    "300001-500000",
    "500001-1000000"
]

df["credit_limit_group"] = pd.cut(
    df["LIMIT_BAL"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

result = df.groupby(
    "credit_limit_group",
    observed=False
).agg(
    total_customers=("ID", "count"),
    default_customers=("default payment next month", "sum")
)

result["non_default_customers"] = (
    result["total_customers"] - result["default_customers"]
)

result["default_rate_pct"] = (
    result["default_customers"] /
    result["total_customers"] * 100
).round(2)

print("\n===== DEFAULT RATE BY CREDIT LIMIT =====")
print(result.to_string())

Path("reports").mkdir(exist_ok=True)

result.to_csv("reports/default_by_credit_limit.csv")

print("\nReport saved: reports/default_by_credit_limit.csv")
print("\n===== CREDIT LIMIT ANALYSIS COMPLETED =====")
