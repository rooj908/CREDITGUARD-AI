import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

target = "default payment next month"

summary = df[target].value_counts().sort_index()

total = len(df)
non_default = int(summary.get(0, 0))
default = int(summary.get(1, 0))

print("\n===== CREDITGUARD AI: DEFAULT ANALYSIS =====")

print("Total Customers:", total)
print("Non-Default Customers:", non_default)
print("Default Customers:", default)

print("\nNon-Default Rate:", round(non_default / total * 100, 2), "%")
print("Default Rate:", round(default / total * 100, 2), "%")

result = pd.DataFrame({
    "customer_status": ["Non-Default", "Default"],
    "customer_count": [non_default, default],
    "percentage": [
        round(non_default / total * 100, 2),
        round(default / total * 100, 2)
    ]
})

Path("reports").mkdir(exist_ok=True)

result.to_csv(
    "reports/default_distribution.csv",
    index=False
)

print("\nReport saved: reports/default_distribution.csv")
print("\n===== DEFAULT ANALYSIS COMPLETED =====")
