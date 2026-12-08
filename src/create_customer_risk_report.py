import pandas as pd
from pathlib import Path

df = pd.read_csv("reports/customer_risk_scores.csv")

total = len(df)
risk_summary = (
    df.groupby("Risk_Level")
    .agg(
        Customer_Count=("Record_ID", "count"),
        Average_Model_Score=("Model_Score", "mean"),
        Predicted_Default_Count=("Predicted_Default", "sum")
    )
    .reindex(["Low", "Medium", "High"])
)

risk_summary["Customer_Percentage"] = (
    risk_summary["Customer_Count"] / total * 100
)

risk_summary.to_csv("reports/customer_risk_summary.csv")

lines = [
    "# CREDITGUARD AI",
    "## Customer Risk Intelligence Report",
    "",
    "### 1. Overview",
    f"- Total evaluated records: {total:,}",
    f"- Low risk: {(df['Risk_Level'] == 'Low').sum():,}",
    f"- Medium risk: {(df['Risk_Level'] == 'Medium').sum():,}",
    f"- High risk: {(df['Risk_Level'] == 'High').sum():,}",
    f"- Predicted default records: {df['Predicted_Default'].sum():,}",
    f"- Predicted non-default records: {(df['Predicted_Default'] == 0).sum():,}",
    "",
    "### 2. Risk Category Summary",
    "| Risk Level | Records | Percentage | Average Model Score | Predicted Defaults |",
    "|---|---:|---:|---:|---:|"
]

for level, row in risk_summary.iterrows():
    lines.append(
        f"| {level} | {int(row['Customer_Count']):,} "
        f"| {row['Customer_Percentage']:.2f}% "
        f"| {row['Average_Model_Score']:.4f} "
        f"| {int(row['Predicted_Default_Count']):,} |"
    )

lines += [
    "",
    "### 3. Interpretation",
    "- Risk categories use project-defined score bands.",
    "- Low risk: model score below 0.30.",
    "- Medium risk: model score from 0.30 to below 0.50.",
    "- High risk: model score of 0.50 or above.",
    "- Higher scores indicate a stronger model prediction of default.",
    "",
    "### 4. Important Limitations",
    "- Model scores are not calibrated probabilities.",
    "- Risk categories are analytical groupings for this portfolio project.",
    "- Predictions are based on historical Taiwan credit-card data from 2005.",
    "- This project is for educational and analytical demonstration, not actual lending decisions.",
    "",
    "### 5. Output Files",
    "- `customer_risk_scores.csv`: individual anonymized record scores.",
    "- `customer_risk_summary.csv`: aggregated risk category summary.",
    "",
    "---",
    "CREDITGUARD AI | Customer Risk Intelligence"
]

Path("reports/CUSTOMER_RISK_INTELLIGENCE_REPORT.md").write_text(
    "\n".join(lines), encoding="utf-8"
)

print("CUSTOMER RISK SUMMARY")
print(risk_summary.round(4))
print("\nReport saved: reports/CUSTOMER_RISK_INTELLIGENCE_REPORT.md")
print("Summary saved: reports/customer_risk_summary.csv")
