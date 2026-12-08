import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

education_map = {
    0: "Unknown (0)",
    1: "Graduate School",
    2: "University",
    3: "High School",
    4: "Others",
    5: "Unknown (5)",
    6: "Unknown (6)"
}

df["education_category"] = df["EDUCATION"].map(education_map)

result = df.groupby("education_category").agg(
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

print("\n===== DEFAULT RATE BY EDUCATION =====")
print(result.to_string())

Path("reports").mkdir(exist_ok=True)

result.to_csv("reports/default_by_education.csv")

print("\nReport saved: reports/default_by_education.csv")
print("\n===== EDUCATION ANALYSIS COMPLETED =====")
