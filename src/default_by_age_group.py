import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

bins = [20, 30, 40, 50, 60, 70, 80]

labels = [
    "21-30",
    "31-40",
    "41-50",
    "51-60",
    "61-70",
    "71-79"
]

df["age_group"] = pd.cut(
    df["AGE"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

result = df.groupby(
    "age_group",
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

print("\n===== DEFAULT RATE BY AGE GROUP =====")
print(result.to_string())

Path("reports").mkdir(exist_ok=True)

result.to_csv("reports/default_by_age_group.csv")

print("\nReport saved: reports/default_by_age_group.csv")
print("\n===== AGE ANALYSIS COMPLETED =====")
