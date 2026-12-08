import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

columns = (
    ["LIMIT_BAL", "AGE"]
    + [f"BILL_AMT{i}" for i in range(1, 7)]
    + [f"PAY_AMT{i}" for i in range(1, 7)]
)

results = []

print("\n===== NUMERICAL OUTLIER ANALYSIS =====")

for col in columns:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    outliers = df[(df[col] < lower) | (df[col] > upper)]

    results.append({
        "column": col,
        "minimum": df[col].min(),
        "maximum": df[col].max(),
        "lower_bound": round(lower, 2),
        "upper_bound": round(upper, 2),
        "outlier_count": len(outliers)
    })

    print(f"\n{col}")
    print("Minimum:", df[col].min())
    print("Maximum:", df[col].max())
    print("Outliers:", len(outliers))

report = pd.DataFrame(results)

Path("reports").mkdir(exist_ok=True)

report.to_csv(
    "reports/numerical_outlier_report.csv",
    index=False
)

print("\nReport saved: reports/numerical_outlier_report.csv")
print("\n===== OUTLIER ANALYSIS COMPLETED =====")
