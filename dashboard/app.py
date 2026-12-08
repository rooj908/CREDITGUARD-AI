import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DASHBOARD = ROOT / "dashboard"

if str(DASHBOARD) not in sys.path:
    sys.path.insert(0, str(DASHBOARD))

import streamlit as st
import pandas as pd
import altair as alt

from components.data_loader import load_project_data, load_sql_overview
from components.theme import COLORS, chart_theme


st.set_page_config(
    page_title="CREDITGUARD AI | Risk Intelligence",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- DESIGN SYSTEM --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #07111F;
    color: #E8F0F8;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stSidebar"] {
    background: #0B1726;
    border-right: 1px solid #26384D;
}
[data-testid="stSidebar"] * { color: #DCE7F2; }
.block-container {
    padding-top: 1.8rem;
    padding-bottom: 3rem;
    max-width: 1550px;
}
h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: #F2F7FC !important;
}
.hero {
    background: linear-gradient(115deg,#10283A,#102338 55%,#123C43);
    border: 1px solid #285064;
    border-radius: 18px;
    padding: 28px 30px;
    margin-bottom: 22px;
}
.hero-label {
    color: #55D8C4;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2.5px;
}
.hero-title {
    font-family: 'Manrope',sans-serif;
    font-size: 32px;
    font-weight: 800;
    color: #F4F8FC;
    margin-top: 7px;
}
.hero-sub {
    color: #A9BDCE;
    font-size: 13px;
    margin-top: 7px;
}
.section-kicker {
    color: #42CDBB;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-top: 10px;
}
.section-heading {
    color: #F0F5FA;
    font-family: 'Manrope',sans-serif;
    font-size: 21px;
    font-weight: 800;
    margin: 3px 0 15px 0;
}
.metric-card {
    background: linear-gradient(145deg,#13243A,#0E1C2D);
    border: 1px solid #263B52;
    border-radius: 14px;
    padding: 18px 19px;
    min-height: 118px;
}
.metric-label {
    color: #9CB0C4;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.metric-value {
    color: #F1F6FB;
    font-family: 'Manrope',sans-serif;
    font-size: 27px;
    font-weight: 800;
    margin-top: 9px;
}
.metric-note { color:#7F96AC; font-size:11px; margin-top:5px; }
.panel {
    background: #101E30;
    border: 1px solid #26384D;
    border-radius: 13px;
    padding: 17px 19px;
    margin: 8px 0;
}
.info-panel {
    background:#101E30;
    border:1px solid #315064;
    border-left:4px solid #28C7B7;
    border-radius:10px;
    padding:15px 18px;
    color:#B9C9D8;
    font-size:13px;
}
div[data-testid="stDataFrame"] {
    border:1px solid #26384D;
    border-radius:10px;
}
.stButton button, .stDownloadButton button {
    border-radius:9px;
    border:1px solid #2A6470;
    background:#123B43;
    color:#E9FFFB;
}
.stButton button:hover, .stDownloadButton button:hover {
    border-color:#28C7B7;
    color:white;
}
[data-testid="stMetric"] {
    background:#101E30;
    border:1px solid #26384D;
    padding:14px;
    border-radius:12px;
}
hr { border-color:#26384D; }
#MainMenu, footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)


def heading(kicker, title):
    st.markdown(
        f'<div class="section-kicker">{kicker}</div>'
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )


def hero(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <div class="hero-label">ENTERPRISE CREDIT RISK INTELLIGENCE</div>
        <div class="hero-title">{title}</div>
        <div class="hero-sub">{subtitle}</div>
    </div>
    """, unsafe_allow_html=True)


def metric(label, value, note=""):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def show_chart(chart):
    if chart is not None:
        st.altair_chart(chart_theme(chart), use_container_width=True)


def safe_chart(df, mark, encodings, title, height=320):
    if df is None or df.empty:
        st.info("No data available for this visualization.")
        return
    chart = alt.Chart(df).mark_bar(
        cornerRadiusEnd=5
    ).encode(**encodings).properties(
        title=title,
        height=height
    )
    show_chart(chart)


def show_table(df, title=None):
    if df is None or df.empty:
        st.info("No records available.")
        return
    if title:
        heading("DATA TABLE", title)
    st.dataframe(df, use_container_width=True, hide_index=True)


def number(value):
    try:
        return f"{int(value):,}"
    except Exception:
        return "N/A"


# -------------------- LOAD PROJECT DATA --------------------

@st.cache_data(ttl=300, show_spinner=False)
def get_data():
    return load_project_data()


data = get_data()

default_df = data["default_distribution"]
repayment_df = data["default_by_pay_0"]
credit_df = data["default_by_credit_limit"]
risk_df = data["risk_scores"]
risk_summary = data["risk_summary"]
models_df = data["model_comparison"]
test_df = data["test_results"]
importance_df = data["feature_importance"]
permutation_df = data["permutation_importance"]


# -------------------- SIDEBAR --------------------

st.sidebar.markdown("""
<div style="padding:12px 0 18px 0;">
 <div style="font-size:10px;color:#42CDBB;letter-spacing:2px;font-weight:800;">
  RISK INTELLIGENCE PLATFORM
 </div>
 <div style="font-size:24px;font-weight:800;color:#F1F6FB;margin-top:6px;">
  CREDITGUARD
 </div>
 <div style="font-size:12px;color:#91A4B8;">AI Analytics Suite</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()
st.sidebar.caption("WORKSPACE NAVIGATION")

pages = [
    "Executive Overview",
    "Data Quality & Validation",
    "Exploratory Analytics",
    "SQL Intelligence",
    "Feature Engineering",
    "Model Performance",
    "Customer Risk Intelligence",
    "Customer Explorer",
    "Explainability",
    "Project Reports"
]

selected = st.sidebar.radio(
    "Navigate",
    pages,
    label_visibility="collapsed"
)

st.sidebar.divider()
st.sidebar.markdown("**PROJECT STATUS**")
st.sidebar.markdown(" <span style='color:#48C78E'>●</span> Historical dataset loaded", unsafe_allow_html=True)
st.sidebar.markdown(" <span style='color:#48C78E'>●</span> Model artifacts available", unsafe_allow_html=True)
st.sidebar.markdown(" <span style='color:#48C78E'>●</span> Risk scoring completed", unsafe_allow_html=True)
st.sidebar.caption("Dataset: UCI Taiwan Credit Card Clients")
st.sidebar.caption("Period: Historical 2005 data")


# -------------------- 1. EXECUTIVE OVERVIEW --------------------

if selected == "Executive Overview":
    hero(
        "Executive Overview",
        "A unified view of historical credit default patterns, model performance and customer risk segmentation."
    )

    total = 30000
    defaults = 6636
    scored = len(risk_df)
    high = int(risk_summary.loc[
        risk_summary["Risk_Level"] == "High", "Customer_Count"
    ].sum()) if not risk_summary.empty else 0

    cols = st.columns(4)
    with cols[0]: metric("Historical Records", number(total), "Original UCI dataset")
    with cols[1]: metric("Observed Default Rate", "22.12%", "6,636 historical defaults")
    with cols[2]: metric("Records Risk Scored", number(scored), "Random Forest test records")
    with cols[3]: metric("High Risk Segment", number(high), "Custom research risk band")

    st.divider()
    heading("PORTFOLIO OVERVIEW", "Historical Customer Distribution")
    left, right = st.columns(2)

    with left:
        if not default_df.empty:
            c = alt.Chart(default_df).mark_arc(
                innerRadius=78, outerRadius=125,
                stroke="#101E30", strokeWidth=3
            ).encode(
                theta=alt.Theta("customer_count:Q"),
                color=alt.Color(
                    "customer_status:N",
                    scale=alt.Scale(
                        domain=["Non-Default", "Default"],
                        range=["#28C7B7", "#F07178"]
                    ),
                    legend=alt.Legend(orient="bottom")
                ),
                tooltip=["customer_status", "customer_count", "percentage"]
            ).properties(title="Default vs Non-Default", height=330)
            show_chart(c)

    with right:
        if not repayment_df.empty:
            c = alt.Chart(repayment_df).mark_bar(
                cornerRadiusEnd=5, color="#28C7B7"
            ).encode(
                x=alt.X("PAY_0:O", title="Repayment Status"),
                y=alt.Y("default_rate_pct:Q", title="Default Rate (%)"),
                tooltip=["PAY_0", "total_customers", "default_rate_pct"]
            ).properties(title="Default rate by most recent repayment status", height=330)
            show_chart(c)

    st.divider()
    heading("CREDIT EXPOSURE", "Default Rate by Credit Limit")
    if not credit_df.empty:
        c = alt.Chart(credit_df).mark_bar(
            cornerRadiusEnd=5, color="#5B9BF5"
        ).encode(
            x=alt.X("credit_limit_group:N", title="Credit Limit Group", sort=None),
            y=alt.Y("default_rate_pct:Q", title="Default Rate (%)"),
            tooltip=["credit_limit_group", "total_customers", "default_customers", "default_rate_pct"]
        ).properties(height=320)
        show_chart(c)

    st.divider()
    heading("MODEL SNAPSHOT", "Validation Performance Comparison")
    if not models_df.empty:
        melt = models_df.melt(
            id_vars="Model",
            value_vars=["Accuracy", "Precision", "Recall", "F1_Score", "ROC_AUC"],
            var_name="Metric",
            value_name="Score"
        )
        c = alt.Chart(melt).mark_bar(cornerRadius=4).encode(
            x=alt.X("Metric:N", title=None),
            y=alt.Y("Score:Q", scale=alt.Scale(domain=[0, 1]), title="Validation score"),
            color=alt.Color("Model:N", scale=alt.Scale(
                range=["#5B9BF5", "#28C7B7"]
            )),
            xOffset="Model:N",
            tooltip=["Model", "Metric", alt.Tooltip("Score:Q", format=".3f")]
        ).properties(height=330)
        show_chart(c)

    st.markdown("""
    <div class="info-panel">
    <b>Research disclosure:</b> This project analyzes historical Taiwan credit-card data from 2005.
    Risk scores and custom risk bands are research outputs, not calibrated probabilities or
    real-world lending decisions. Validation and final test results are shown separately.
    </div>
    """, unsafe_allow_html=True)


# -------------------- 2. DATA QUALITY --------------------

elif selected == "Data Quality & Validation":
    hero("Data Quality & Validation", "Data integrity checks, completeness and numerical outlier review.")

    missing = data["missing_values"]
    outliers = data["outliers"]
    summary = data["numerical_summary"]

    cols = st.columns(3)
    with cols[0]: metric("Source Records", "30,000", "Original dataset")
    with cols[1]: metric("Missing Values", "0", "Dataset inspection")
    with cols[2]: metric("Duplicate Customer IDs", "0", "Unique identifier validation")

    heading("QUALITY CONTROL", "Missing Value Analysis")
    show_table(missing)

    heading("OUTLIER REVIEW", "Numerical Outlier Summary")
    show_table(outliers)

    heading("STATISTICAL PROFILE", "Numerical Summary")
    show_table(summary)

    st.markdown("""
    <div class="info-panel">
    Outliers were retained for investigation rather than automatically removed.
    Negative bill amounts were also preserved because they may represent credits or adjustments.
    Unknown category codes were not assigned invented meanings.
    </div>
    """, unsafe_allow_html=True)


# -------------------- 3. EDA --------------------

elif selected == "Exploratory Analytics":
    hero("Exploratory Data Analytics", "Understand historical default patterns, repayment behavior, bills and payments.")

    left, right = st.columns(2)
    with left:
        heading("REPAYMENT BEHAVIOR", "Default Rate by PAY_0")
        if not repayment_df.empty:
            c = alt.Chart(repayment_df).mark_line(
                point=True, strokeWidth=3, color="#28C7B7"
            ).encode(
                x=alt.X("PAY_0:O", title="PAY_0 status"),
                y=alt.Y("default_rate_pct:Q", title="Default Rate (%)"),
                tooltip=["PAY_0", "total_customers", "default_rate_pct"]
            ).properties(height=300)
            show_chart(c)

    with right:
        heading("CREDIT LIMIT", "Default Rate by Credit Limit")
        if not credit_df.empty:
            c = alt.Chart(credit_df).mark_bar(color="#5B9BF5").encode(
                x=alt.X("credit_limit_group:N", title="Credit limit group", sort=None),
                y=alt.Y("default_rate_pct:Q", title="Default rate (%)"),
                tooltip=["credit_limit_group", "total_customers", "default_rate_pct"]
            ).properties(height=300)
            show_chart(c)

    for key, title in [
        ("bill_analysis", "Bill Amount Analysis"),
        ("payment_analysis", "Payment Amount Analysis")
    ]:
        heading("FINANCIAL BEHAVIOR", title)
        show_table(data[key])

    corr = data["correlation"]
    heading("RELATIONSHIP ANALYSIS", "Correlation Matrix")
    if not corr.empty:
        corr = corr.set_index(corr.columns[0])
        corr = corr.apply(pd.to_numeric, errors="coerce")
        corr_long = corr.copy()
        corr_long.index.name = "Feature X"
        corr_long = corr_long.reset_index().melt(
            id_vars="Feature X",
            var_name="Feature Y",
            value_name="Correlation"
        )
        c = alt.Chart(corr_long).mark_rect().encode(
            x=alt.X("Feature Y:N", title=None),
            y=alt.Y("Feature X:N", title=None),
            color=alt.Color("Correlation:Q", scale=alt.Scale(
                domain=[-1, 0, 1],
                range=["#E87979", "#17283D", "#28C7B7"]
            )),
            tooltip=["Feature X", "Feature Y", alt.Tooltip("Correlation:Q", format=".3f")]
        ).properties(height=520)
        show_chart(c)


# -------------------- 4. SQL INTELLIGENCE --------------------

elif selected == "SQL Intelligence":
    hero("SQL Intelligence", "Insights retrieved from the CREDITGUARD_AI SQL Server database.")

    if st.button("Refresh SQL Server Insights", type="primary"):
        load_sql_overview.clear()

    with st.spinner("Connecting to SQL Server..."):
        sql_data = load_sql_overview()

    for view in [
        "vw_Customer_Default_Summary",
        "vw_Repayment_Default_Analysis",
        "vw_Customer_Analytics",
        "vw_Final_Reporting_Summary"
    ]:
        heading("SQL SERVER VIEW", view)
        frame = sql_data.get(view, pd.DataFrame())
        error = sql_data.get(f"{view}_error")

        if error:
            st.error(f"Could not load {view}: {error}")
        elif frame is not None and not frame.empty:
            show_table(frame)
        else:
            st.info("The view returned no records.")

    st.caption("Database: CREDITGUARD_AI | Schema: analytics | Source table: staging.CreditCardCustomers")


# -------------------- 5. FEATURE ENGINEERING --------------------

elif selected == "Feature Engineering":
    hero("Feature Engineering", "Derived behavioral variables and model-ready feature preparation.")

    engineered = data["engineered_features"]

    cols = st.columns(3)
    with cols[0]: metric("Original Columns", "25", "Source dataset")
    with cols[1]: metric("Engineered Dataset Columns", "32", "After feature creation")
    with cols[2]: metric("ML Input Features", "26", "Sensitive demographics excluded")

    heading("ENGINEERED VARIABLES", "Derived Feature Definitions")
    definitions = pd.DataFrame([
        ["TOTAL_BILL_AMOUNT", "Combined bill amounts across reporting periods"],
        ["TOTAL_PAYMENT_AMOUNT", "Combined payment amounts across reporting periods"],
        ["DELAYED_REPAYMENT_COUNT", "Count of delayed repayment periods"],
        ["MAX_REPAYMENT_STATUS", "Maximum observed repayment status"],
        ["AVG_REPAYMENT_STATUS", "Average repayment status"],
        ["PAYMENT_TO_BILL_RATIO", "Payment amount relative to bill amount"],
        ["CREDIT_UTILIZATION", "Credit usage relative to available limit"]
    ], columns=["Feature", "Description"])
    show_table(definitions)

    heading("FEATURE DATA", "Engineered Dataset Preview")
    if not engineered.empty:
        st.caption(f"Rows: {len(engineered):,} | Columns: {len(engineered.columns)}")
        st.dataframe(engineered.head(100), use_container_width=True, hide_index=True)
        st.download_button(
            "Download Engineered Feature Sample",
            engineered.head(1000).to_csv(index=False).encode("utf-8"),
            "creditguard_engineered_sample.csv",
            "text/csv"
        )
    else:
        st.warning("Engineered feature dataset could not be loaded.")

    st.markdown("""
    <div class="info-panel">
    SEX, EDUCATION, MARRIAGE and AGE were excluded from the model input features.
    The feature dataset is used for research and model development, not individual lending decisions.
    </div>
    """, unsafe_allow_html=True)


# -------------------- 6. MODEL PERFORMANCE --------------------

elif selected == "Model Performance":
    hero("Model Performance", "Compare validation metrics and review final Random Forest test results.")

    heading("VALIDATION RESULTS", "Logistic Regression vs Random Forest")
    if not models_df.empty:
        st.dataframe(models_df, use_container_width=True, hide_index=True)
        melted = models_df.melt(
            id_vars="Model",
            value_vars=["Accuracy", "Precision", "Recall", "F1_Score", "ROC_AUC"],
            var_name="Metric",
            value_name="Score"
        )
        c = alt.Chart(melted).mark_bar(cornerRadius=4).encode(
            x=alt.X("Metric:N", title=None),
            y=alt.Y("Score:Q", scale=alt.Scale(domain=[0, 1])),
            color=alt.Color("Model:N", scale=alt.Scale(
                range=["#5B9BF5", "#28C7B7"]
            )),
            xOffset="Model:N",
            tooltip=["Model", "Metric", alt.Tooltip("Score:Q", format=".4f")]
        ).properties(height=350)
        show_chart(c)

    heading("FINAL TEST RESULTS", "Random Forest")
    show_table(test_df)

    if not test_df.empty:
        row = test_df.iloc[0]
        cols = st.columns(4)
        with cols[0]: metric("Test Accuracy", f"{row['Accuracy']:.2%}")
        with cols[1]: metric("Test Precision", f"{row['Precision']:.2%}")
        with cols[2]: metric("Test Recall", f"{row['Recall']:.2%}")
        with cols[3]: metric("Test ROC-AUC", f"{row['ROC_AUC']:.4f}")

        cm = pd.DataFrame([
            ["True Negative", int(row["True_Negatives"])],
            ["False Positive", int(row["False_Positives"])],
            ["False Negative", int(row["False_Negatives"])],
            ["True Positive", int(row["True_Positives"])]
        ], columns=["Outcome", "Count"])
        c = alt.Chart(cm).mark_bar(cornerRadiusEnd=5, color="#28C7B7").encode(
            x=alt.X("Count:Q"),
            y=alt.Y("Outcome:N", sort="-x"),
            tooltip=["Outcome", "Count"]
        ).properties(title="Final test confusion matrix counts", height=260)
        show_chart(c)

    st.markdown("""
    <div class="info-panel">
    Validation metrics and final test metrics are separate. The original test set was previously
    used for an initial Logistic Regression baseline, so it is not described as completely untouched
    at the project level. Final test metrics shown here are for Random Forest.
    </div>
    """, unsafe_allow_html=True)


# -------------------- 7. RISK INTELLIGENCE --------------------

elif selected == "Customer Risk Intelligence":
    hero("Customer Risk Intelligence", "Research segmentation of 6,000 anonymized test records.")

    if not risk_summary.empty:
        cols = st.columns(3)
        for i, level in enumerate(["Low", "Medium", "High"]):
            row = risk_summary[risk_summary["Risk_Level"] == level]
            count = int(row["Customer_Count"].sum()) if not row.empty else 0
            avg = float(row["Average_Model_Score"].mean()) if not row.empty else 0
            with cols[i]:
                metric(f"{level} Risk Records", number(count), f"Average model score: {avg:.3f}")

        heading("RISK SEGMENTATION", "Distribution by Research Risk Band")
        c = alt.Chart(risk_summary).mark_arc(
            innerRadius=75, outerRadius=125
        ).encode(
            theta=alt.Theta("Customer_Count:Q"),
            color=alt.Color("Risk_Level:N", scale=alt.Scale(
                domain=["Low", "Medium", "High"],
                range=["#28C7B7", "#F5A65B", "#F07178"]
            )),
            tooltip=["Risk_Level", "Customer_Count", "Customer_Percentage", "Average_Model_Score"]
        ).properties(height=330)
        show_chart(c)

        heading("RISK PROFILE", "Average Model Score by Risk Band")
        c = alt.Chart(risk_summary).mark_bar(cornerRadiusEnd=5).encode(
            x=alt.X("Risk_Level:N", sort=["Low", "Medium", "High"]),
            y=alt.Y("Average_Model_Score:Q", title="Average score"),
            color=alt.Color("Risk_Level:N", scale=alt.Scale(
                domain=["Low", "Medium", "High"],
                range=["#28C7B7", "#F5A65B", "#F07178"]
            )),
            tooltip=["Risk_Level", "Average_Model_Score", "Customer_Count"]
        ).properties(height=300)
        show_chart(c)

        show_table(risk_summary, "Risk Segment Summary")

    st.markdown("""
    <div class="info-panel">
    Risk bands are custom research thresholds: Low below 0.30, Medium from 0.30 to below 0.50,
    and High at or above 0.50. Model scores are uncalibrated classifier outputs, not calibrated
    default probabilities. These bands must not be used for real lending decisions.
    </div>
    """, unsafe_allow_html=True)


# -------------------- 8. CUSTOMER EXPLORER --------------------

elif selected == "Customer Explorer":
    hero("Customer Explorer", "Search and filter anonymized model-scored test records.")

    if not risk_df.empty:
        a, b, c = st.columns([1.2, 1, 1])
        with a:
            search = st.text_input("Search record ID", placeholder="TEST_RECORD_00001")
        with b:
            levels = st.multiselect(
                "Risk level",
                ["Low", "Medium", "High"],
                default=["Low", "Medium", "High"]
            )
        with c:
            predicted = st.selectbox(
                "Predicted outcome",
                ["All", "Predicted Default", "Predicted Non-Default"]
            )

        filtered = risk_df.copy()
        if search:
            filtered = filtered[
                filtered["Record_ID"].astype(str).str.contains(search, case=False, na=False)
            ]
        filtered = filtered[filtered["Risk_Level"].isin(levels)]

        if predicted == "Predicted Default":
            filtered = filtered[filtered["Predicted_Default"] == 1]
        elif predicted == "Predicted Non-Default":
            filtered = filtered[filtered["Predicted_Default"] == 0]

        st.caption(f"Matching records: {len(filtered):,}")
        show_table(filtered.head(500))

        st.download_button(
            "Download Filtered Records",
            filtered.to_csv(index=False).encode("utf-8"),
            "creditguard_filtered_risk_records.csv",
            "text/csv"
        )
    else:
        st.warning("Risk score dataset is unavailable.")


# -------------------- 9. EXPLAINABILITY --------------------

elif selected == "Explainability":
    hero("Model Explainability", "Understand which features influenced the Random Forest model.")

    heading("MODEL FEATURE IMPORTANCE", "Top Predictive Features")
    if not importance_df.empty:
        top = importance_df.nlargest(15, "Importance").sort_values("Importance")
        c = alt.Chart(top).mark_bar(
            cornerRadiusEnd=5, color="#A78BFA"
        ).encode(
            x=alt.X("Importance:Q", title="Feature importance"),
            y=alt.Y("Feature:N", sort="-x", title=None),
            tooltip=["Feature", alt.Tooltip("Importance:Q", format=".5f")]
        ).properties(height=430)
        show_chart(c)
        show_table(top.sort_values("Importance", ascending=False), "Feature Importance Values")

    heading("PERMUTATION IMPORTANCE", "Validation-Based Feature Contribution")
    if not permutation_df.empty:
        perm = permutation_df.copy()
        mean_col = "Importance_Mean" if "Importance_Mean" in perm.columns else "Importance"
        if mean_col in perm.columns:
            perm = perm.nlargest(15, mean_col).sort_values(mean_col)
            c = alt.Chart(perm).mark_bar(
                cornerRadiusEnd=5, color="#28C7B7"
            ).encode(
                x=alt.X(f"{mean_col}:Q", title="Mean importance"),
                y=alt.Y("Feature:N", sort="-x"),
                tooltip=["Feature", alt.Tooltip(f"{mean_col}:Q", format=".5f")]
            ).properties(height=420)
            show_chart(c)
        show_table(perm)

    st.markdown("""
    <div class="info-panel">
    Feature importance indicates model reliance, not causation. Correlated variables may share
    predictive information. These outputs should be interpreted as research explainability,
    not as reasons for an individual credit decision.
    </div>
    """, unsafe_allow_html=True)


# -------------------- 10. PROJECT REPORTS --------------------

elif selected == "Project Reports":
    hero("Project Reports & Documentation", "Browse available project reports, validation outputs and downloadable datasets.")

    report_dir = ROOT / "reports"
    files = sorted(report_dir.glob("*")) if report_dir.exists() else []
    files = [f for f in files if f.is_file()]

    heading("PROJECT DOCUMENTATION", "Available Reports")
    if files:
        for f in files:
            if f.suffix.lower() not in [".md", ".csv", ".txt"]:
                continue
            with st.container(border=True):
                col1, col2, col3 = st.columns([3, 1, 1])
                with col1:
                    st.write(f"**{f.name}**")
                    st.caption(f"{f.suffix.upper()} | {f.stat().st_size:,} bytes")
                with col2:
                    if f.suffix.lower() == ".md":
                        if st.button("Preview", key=f"preview_{f.name}"):
                            try:
                                st.session_state["preview_report"] = f.name
                            except Exception:
                                pass
                with col3:
                    st.download_button(
                        "Download",
                        f.read_bytes(),
                        f.name,
                        key=f"download_{f.name}"
                    )

        preview = st.session_state.get("preview_report")
        if preview:
            selected_file = report_dir / preview
            if selected_file.exists() and selected_file.suffix.lower() == ".md":
                heading("REPORT PREVIEW", preview)
                st.markdown(selected_file.read_text(encoding="utf-8", errors="replace"))
    else:
        st.warning("No report files found.")

    st.markdown("""
    <div class="info-panel">
    <b>Project scope:</b> Historical Taiwan credit-card data from 2005.
    This is an educational analytics and machine-learning project, not a live banking platform.
    </div>
    """, unsafe_allow_html=True)


# -------------------- FOOTER --------------------

st.divider()
st.markdown("""
<div style="text-align:center;color:#71869B;font-size:11px;padding:10px;">
CREDITGUARD AI · ENTERPRISE RISK INTELLIGENCE · HISTORICAL RESEARCH PROJECT
</div>
""", unsafe_allow_html=True)
