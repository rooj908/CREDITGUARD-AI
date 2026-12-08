from pathlib import Path
import pandas as pd
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

files = {
    "Default Distribution": "default_distribution.csv",
    "Default by Gender": "default_by_gender.csv",
    "Default by Education": "default_by_education.csv",
    "Default by Age Group": "default_by_age_group.csv",
    "Default by Credit Limit": "default_by_credit_limit.csv",
    "Default by Marriage": "default_by_marriage.csv",
    "Correlation with Default": "correlation_with_default.csv",
    "Negative Bill Analysis": "negative_bill_analysis.txt",
    "Repayment History": "repayment_history_analysis.txt",
    "Bill Amount Analysis": "bill_amount_analysis.txt",
    "Payment Amount Analysis": "payment_amount_analysis.txt",
}

lines = [
    "# CREDITGUARD AI",
    "## Exploratory Data Analysis (EDA) Final Report",
    "",
    f"**Generated:** {datetime.now():%Y-%m-%d %H:%M}",
    "",
    "## 1. Project Overview",
    "",
    "CREDITGUARD AI is a credit risk analytics project using the historical UCI Default of Credit Card Clients dataset.",
    "The dataset contains 30,000 customer records and 25 columns. It represents historical Taiwan data from 2005, not current banking activity.",
    "",
    "## 2. Dataset Quality",
    "",
    "- Total records: 30,000",
    "- Total columns: 25",
    "- Missing values: 0",
    "- Duplicate rows: 0",
    "- Duplicate customer IDs: 0",
    "- Negative bill amounts were investigated and preserved.",
    "- Unusual category codes were retained for further investigation.",
    "- Numerical outliers were identified, not automatically deleted.",
    "",
    "## 3. EDA Findings",
    "",
]

for heading, filename in files.items():
    path = REPORTS / filename
    lines += [f"### {heading}", ""]
    if not path.exists():
        lines += [f"Report file not found: `{filename}`", ""]
        continue

    if path.suffix == ".csv":
        try:
            df = pd.read_csv(path)
            lines += ["```text", df.to_string(index=False), "```", ""]
        except Exception as exc:
            lines += [f"Could not read CSV: {exc}", ""]
    else:
        lines += [path.read_text(encoding="utf-8", errors="replace"), ""]

lines += [
    "## 4. Visualizations",
    "",
    "Charts generated in `reports/figures/` include default distribution, default by age group, credit limit, education, monthly payment comparison, and correlation heatmap.",
    "",
    "## 5. Important Interpretation Notes",
    "",
    "- Findings describe patterns in this historical dataset and should not be treated as current industry statistics.",
    "- Correlation does not establish causation.",
    "- Small category groups can produce unstable default rates.",
    "- Gender, age, and marital status comparisons are descriptive audits, not recommendations for individual credit decisions.",
    "- Further validation and fairness assessment are required before any real-world credit use.",
    "",
    "## 6. Conclusion",
    "",
    "The EDA stage has identified important patterns in repayment history, credit limits, bills, payments, and customer groups. These findings provide a foundation for carefully designed feature engineering and machine learning experiments.",
    "",
    "---",
    "*CREDITGUARD AI | EDA Report*",
]

output = REPORTS / "EDA_FINAL_REPORT.md"
output.write_text("\n".join(lines), encoding="utf-8")
print("Final EDA report generated successfully!")
print(f"Location: {output}")
print(f"Size: {output.stat().st_size:,} bytes")
