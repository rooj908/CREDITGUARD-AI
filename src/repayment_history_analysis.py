import pandas as pd
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

pay_cols = ["PAY_0", "PAY_2", "PAY_3",
            "PAY_4", "PAY_5", "PAY_6"]

Path("reports").mkdir(exist_ok=True)

for col in pay_cols:

    result = df.groupby(col).agg(
        total_customers=("ID", "count"),
        default_customers=("default payment next month", "sum")
    )

    result["default_rate_pct"] = (
        result["default_customers"] /
        result["total_customers"] * 100
    ).round(2)

    print(f"\n===== DEFAULT RATE BY {col} =====")
    print(result.to_string())

    result.to_csv(f"reports/default_by_{col.lower()}.csv")

print("\nAll repayment history reports saved successfully.")
print("\n===== REPAYMENT ANALYSIS COMPLETED =====")
