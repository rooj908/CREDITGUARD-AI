from pathlib import Path
import pandas as pd

rf = pd.read_csv("reports/random_forest_feature_importance.csv")
perm = pd.read_csv("reports/random_forest_permutation_importance.csv")

comparison = rf.merge(
    perm,
    on="Feature",
    how="inner"
)

comparison = comparison.sort_values(
    "Importance_Mean",
    ascending=False
)

comparison.to_csv(
    "reports/feature_importance_comparison.csv",
    index=False
)

lines = [
    "# CREDITGUARD AI",
    "## Model Explainability and Feature Importance",
    "",
    "### Objective",
    "Compare Random Forest impurity-based importance with permutation importance.",
    "",
    "### Methodology",
    "- Random Forest importance measures how the model used features in its tree splits.",
    "- Permutation importance measures the decrease in validation ROC-AUC after shuffling a feature.",
    "- Permutation analysis used five repeats and ROC-AUC scoring.",
    "",
    "### Top 15 Features by Permutation Importance",
    "",
    "| Feature | Random Forest Importance | Permutation Mean | Permutation Std |",
    "|---|---:|---:|---:|"
]

for _, row in comparison.head(15).iterrows():
    lines.append(
        f"| {row['Feature']} | {row['Importance']:.5f} "
        f"| {row['Importance_Mean']:.5f} "
        f"| {row['Importance_Std']:.5f} |"
    )

lines += [
    "",
    "### Key Findings",
    "- PAY_0 and MAX_REPAYMENT_STATUS rank highly in both analyses.",
    "- LIMIT_BAL and CREDIT_UTILIZATION are prominent in permutation analysis.",
    "- Correlated features can distribute importance across multiple variables.",
    "- Importance scores describe model behavior, not causation.",
    "- These results do not establish why an individual customer may default.",
    "",
    "### Dataset Limitation",
    "The analysis uses historical Taiwan credit-card data from 2005. "
    "Results should not be treated as current banking evidence.",
    "",
    "### Output Files",
    "- reports/random_forest_feature_importance.csv",
    "- reports/random_forest_permutation_importance.csv",
    "- reports/feature_importance_comparison.csv",
    "- reports/figures/random_forest_feature_importance.png"
]

Path("reports/EXPLAINABILITY_REPORT.md").write_text(
    "\n".join(lines),
    encoding="utf-8"
)

print("EXPLAINABILITY REPORT CREATED")
print("Comparison CSV: reports/feature_importance_comparison.csv")
print("Report: reports/EXPLAINABILITY_REPORT.md")
print("Rows compared:", len(comparison))
