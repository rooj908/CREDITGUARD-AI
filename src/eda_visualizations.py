import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

df = pd.read_excel(
    "data/default of credit card clients.xls",
    header=1
)

output = Path("reports/figures")
output.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

target = "default payment next month"

# 1. Default distribution
counts = df[target].value_counts().sort_index()

plt.figure(figsize=(8, 5))
plt.bar(
    ["No Default", "Default"],
    counts.values
)
plt.title("Credit Card Default Distribution")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(output / "default_distribution.png", dpi=300)
plt.close()

# 2. Default rate by credit limit
df["credit_limit_group"] = pd.cut(
    df["LIMIT_BAL"],
    bins=[0, 50000, 100000, 200000, 300000, 500000, 1000000],
    labels=["0-50K", "50K-100K", "100K-200K",
            "200K-300K", "300K-500K", "500K-1M"],
    include_lowest=True
)

credit_result = df.groupby(
    "credit_limit_group",
    observed=False
)[target].mean() * 100

plt.figure(figsize=(9, 5))
sns.barplot(x=credit_result.index, y=credit_result.values)
plt.title("Default Rate by Credit Limit")
plt.xlabel("Credit Limit")
plt.ylabel("Default Rate (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output / "default_by_credit_limit.png", dpi=300)
plt.close()

# 3. Default rate by age group
df["age_group"] = pd.cut(
    df["AGE"],
    bins=[20, 30, 40, 50, 60, 70, 80],
    labels=["21-30", "31-40", "41-50",
            "51-60", "61-70", "71-79"],
    include_lowest=True
)

age_result = df.groupby(
    "age_group",
    observed=False
)[target].mean() * 100

plt.figure(figsize=(9, 5))
sns.barplot(x=age_result.index, y=age_result.values)
plt.title("Default Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Default Rate (%)")
plt.tight_layout()
plt.savefig(output / "default_by_age_group.png", dpi=300)
plt.close()

# 4. Default rate by education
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

education_result = df.groupby(
    "education_category",
    observed=False
)[target].mean() * 100

plt.figure(figsize=(10, 5))
sns.barplot(x=education_result.index, y=education_result.values)
plt.title("Default Rate by Education")
plt.xlabel("Education Category")
plt.ylabel("Default Rate (%)")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(output / "default_by_education.png", dpi=300)
plt.close()

# 5. Average payment comparison
payment_cols = [
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3",
    "PAY_AMT4", "PAY_AMT5", "PAY_AMT6"
]

payment_means = df.groupby(target)[payment_cols].mean().T
payment_means.columns = ["No Default", "Default"]

plt.figure(figsize=(10, 5))
payment_means.plot(kind="line", marker="o", ax=plt.gca())
plt.title("Average Monthly Payments")
plt.xlabel("Payment Month")
plt.ylabel("Average Payment Amount")
plt.tight_layout()
plt.savefig(output / "monthly_payment_comparison.png", dpi=300)
plt.close()

# 6. Correlation heatmap
numeric_cols = [
    "LIMIT_BAL", "AGE",
    "PAY_0", "PAY_2", "PAY_3",
    "PAY_4", "PAY_5", "PAY_6",
    "BILL_AMT1", "BILL_AMT2", "BILL_AMT3",
    "BILL_AMT4", "BILL_AMT5", "BILL_AMT6",
    "PAY_AMT1", "PAY_AMT2", "PAY_AMT3",
    "PAY_AMT4", "PAY_AMT5", "PAY_AMT6",
    target
]

correlation = df[numeric_cols].corr()

plt.figure(figsize=(15, 12))
sns.heatmap(
    correlation,
    cmap="coolwarm",
    center=0,
    linewidths=0.3
)
plt.title("Credit Default Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig(output / "correlation_heatmap.png", dpi=300)
plt.close()

print("\nAll six EDA visualizations generated successfully!")

for file in sorted(output.glob("*.png")):
    print(file)

print("\n===== EDA VISUALIZATION COMPLETED =====")
