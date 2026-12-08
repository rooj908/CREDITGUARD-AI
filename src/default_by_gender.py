import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

df["gender"] = df["SEX"].map({
    1: "Male",
    2: "Female"
})

result = df.groupby("gender").agg(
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

print("\n===== DEFAULT RATE BY GENDER =====")
print(result)

Path("reports").mkdir(exist_ok=True)

result.to_csv("reports/default_by_gender.csv")

print("\nReport saved: reports/default_by_gender.csv")
print("\n===== GENDER ANALYSIS COMPLETED =====")
