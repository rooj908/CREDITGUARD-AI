import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

marriage_map = {
    0: "Unknown (0)",
    1: "Married",
    2: "Single",
    3: "Others"
}

df["marriage_category"] = df["MARRIAGE"].map(marriage_map)

result = df.groupby("marriage_category").agg(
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

print("\n===== DEFAULT RATE BY MARRIAGE STATUS =====")
print(result.to_string())

Path("reports").mkdir(exist_ok=True)

result.to_csv("reports/default_by_marriage.csv")

print("\nReport saved: reports/default_by_marriage.csv")
print("\n===== MARRIAGE ANALYSIS COMPLETED =====")
