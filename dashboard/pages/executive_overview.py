import streamlit as st
import pandas as pd
import altair as alt

from components.data_loader import load_project_data
from components.theme import (
    COLORS,
    apply_theme,
    section_title,
    metric_card,
    chart_theme
)
from components.charts import donut_chart, bar_chart


apply_theme()
data = load_project_data()

st.markdown("""
<div class="hero">
    <div class="hero-label">ENTERPRISE CREDIT RISK INTELLIGENCE</div>
    <div class="hero-title">CREDITGUARD AI</div>
    <div class="hero-subtitle">
        Executive Overview | Historical Credit Card Default Analytics
        | UCI Dataset | 30,000 Records
    </div>
</div>
""", unsafe_allow_html=True)

risk = data["risk_scores"]
risk_summary = data["risk_summary"]
default_data = data["default_distribution"]

total_customers = 30000
default_rate = 22.12
scored_records = len(risk)
high_risk = (
    int(risk_summary.loc[
        risk_summary["Risk_Level"] == "High",
        "Customer_Count"
    ].sum())
    if not risk_summary.empty else 0
)

k1, k2, k3, k4 = st.columns(4)

with k1:
    metric_card("Historical Customers", f"{total_customers:,}", "Original UCI dataset")

with k2:
    metric_card("Observed Default Rate", f"{default_rate:.2f}%", "Historical target distribution")

with k3:
    metric_card("Risk Scored Records", f"{scored_records:,}", "Random Forest test records")

with k4:
    metric_card("High Risk Segment", f"{high_risk:,}", "Custom research risk band")

st.divider()

section_title("PORTFOLIO ANALYTICS", "Credit Portfolio Overview")

left, right = st.columns(2)

with left:
    section_title("DEFAULT DISTRIBUTION", "Default vs Non-Default")

    if not default_data.empty:
        chart = donut_chart(
            default_data,
            "customer_status",
            "customer_count",
            "Historical customer distribution"
        )
        if chart:
            st.altair_chart(chart, use_container_width=True)

with right:
    section_title("REPAYMENT INTELLIGENCE", "Default Rate by Repayment Status")

    repayment = data["default_by_pay_0"]

    if not repayment.empty:
        repayment = repayment.copy()
        repayment["PAY_0"] = repayment["PAY_0"].astype(str)

        chart = alt.Chart(repayment).mark_bar(
            cornerRadiusEnd=5,
            color=COLORS["teal"]
        ).encode(
            x=alt.X("PAY_0:N", title="Repayment Status"),
            y=alt.Y("default_rate_pct:Q", title="Default Rate (%)"),
            tooltip=[
                alt.Tooltip("PAY_0:N", title="Status"),
                alt.Tooltip("total_customers:Q", title="Customers", format=","),
                alt.Tooltip("default_rate_pct:Q", title="Default Rate", format=".2f")
            ]
        ).properties(
            height=300,
            title="Observed default rate by PAY_0"
        )
        st.altair_chart(chart_theme(chart), use_container_width=True)

st.divider()

section_title("CREDIT EXPOSURE", "Credit Limit Risk Analysis")

credit = data["default_by_credit_limit"]

if not credit.empty:
    chart = alt.Chart(credit).mark_bar(
        cornerRadiusEnd=5,
        color=COLORS["blue"]
    ).encode(
        x=alt.X("credit_limit_group:N", sort=None, title="Credit Limit Group"),
        y=alt.Y("default_rate_pct:Q", title="Default Rate (%)"),
        tooltip=[
            alt.Tooltip("credit_limit_group:N", title="Credit Limit"),
            alt.Tooltip("total_customers:Q", title="Customers", format=","),
            alt.Tooltip("default_customers:Q", title="Default Customers", format=","),
            alt.Tooltip("default_rate_pct:Q", title="Default Rate", format=".2f")
        ]
    ).properties(
        height=320,
        title="Historical default rate across credit limit bands"
    )
    st.altair_chart(chart_theme(chart), use_container_width=True)

st.divider()

section_title("MODEL INTELLIGENCE", "Machine Learning Performance")

model = data["model_comparison"]

if not model.empty:
    metrics = model.melt(
        id_vars="Model",
        value_vars=["Accuracy", "Precision", "Recall", "F1_Score", "ROC_AUC"],
        var_name="Metric",
        value_name="Score"
    )

    chart = alt.Chart(metrics).mark_bar(
        cornerRadius=4
    ).encode(
        x=alt.X("Metric:N", title=None),
        y=alt.Y("Score:Q", title="Validation Score", scale=alt.Scale(domain=[0, 1])),
        color=alt.Color(
            "Model:N",
            scale=alt.Scale(
                domain=["Logistic Regression", "Random Forest"],
                range=[COLORS["blue"], COLORS["teal"]]
            )
        ),
        xOffset="Model:N",
        tooltip=["Model", "Metric", alt.Tooltip("Score:Q", format=".3f")]
    ).properties(
        height=330,
        title="Validation performance comparison"
    )

    st.altair_chart(chart_theme(chart), use_container_width=True)

st.divider()

section_title("MODEL EXPLAINABILITY", "Top Risk Predictors")

importance = data["feature_importance"]

if not importance.empty:
    importance = importance.nlargest(12, "Importance").sort_values("Importance")

    chart = alt.Chart(importance).mark_bar(
        cornerRadiusEnd=4,
        color=COLORS["purple"]
    ).encode(
        x=alt.X("Importance:Q", title="Feature Importance"),
        y=alt.Y("Feature:N", sort="-x", title=None),
        tooltip=[
            "Feature",
            alt.Tooltip("Importance:Q", format=".5f")
        ]
    ).properties(
        height=390,
        title="Random Forest feature importance"
    )

    st.altair_chart(chart_theme(chart), use_container_width=True)

st.markdown("""
<div class="info-panel">
<b>Research disclosure:</b> This dashboard uses historical Taiwan credit-card
data from 2005. Risk scores and custom risk bands are research outputs, not
calibrated probabilities or real-world lending decisions. Validation metrics
and final test metrics are reported separately.
</div>
""", unsafe_allow_html=True)


