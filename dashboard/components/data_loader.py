from pathlib import Path

import pandas as pd
import pyodbc
import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "reports"
DATA = ROOT / "data"
PROCESSED = DATA / "processed"

SQL_CONNECTION = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost\\SQLEXPRESS;"
    "DATABASE=CREDITGUARD_AI;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)


@st.cache_data(ttl=300, show_spinner=False)
def load_csv(relative_path):
    path = ROOT / relative_path

    if not path.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()


@st.cache_data(ttl=300, show_spinner=False)
def load_sql_view(view_name):
    allowed_views = {
        "vw_Customer_Default_Summary",
        "vw_Repayment_Default_Analysis",
        "vw_Customer_Analytics",
        "vw_Final_Reporting_Summary",
    }

    if view_name not in allowed_views:
        return pd.DataFrame(), "View not allowed"

    try:
        with pyodbc.connect(SQL_CONNECTION, timeout=5) as conn:
            query = f"SELECT * FROM analytics.[{view_name}]"
            return pd.read_sql_query(query, conn), None

    except Exception as exc:
        return pd.DataFrame(), str(exc)


def load_project_data():
    return {
        "default_distribution": load_csv(
            "reports/default_distribution.csv"
        ),
        "default_by_pay_0": load_csv(
            "reports/default_by_pay_0.csv"
        ),
        "default_by_credit_limit": load_csv(
            "reports/default_by_credit_limit.csv"
        ),
        "correlation": load_csv(
            "reports/correlation_matrix.csv"
        ),
        "model_comparison": load_csv(
            "reports/model_comparison.csv"
        ),
        "risk_scores": load_csv(
            "reports/customer_risk_scores.csv"
        ),
        "risk_summary": load_csv(
            "reports/customer_risk_summary.csv"
        ),
        "test_results": load_csv(
            "reports/random_forest_test_results.csv"
        ),
        "feature_importance": load_csv(
            "reports/feature_importance_comparison.csv"
        ),
        "permutation_importance": load_csv(
            "reports/random_forest_permutation_importance.csv"
        ),
        "missing_values": load_csv(
            "reports/missing_values_report.csv"
        ),
        "outliers": load_csv(
            "reports/numerical_outlier_report.csv"
        ),
        "numerical_summary": load_csv(
            "reports/numerical_summary.csv"
        ),
        "bill_analysis": load_csv(
            "reports/bill_amount_analysis.csv"
        ),
        "payment_analysis": load_csv(
            "reports/payment_amount_analysis.csv"
        ),
        "engineered_features": load_csv(
            "data/processed/creditguard_engineered_features.csv"
        ),
    }


@st.cache_data(ttl=300, show_spinner=False)
def load_sql_overview():
    views = [
        "vw_Customer_Default_Summary",
        "vw_Repayment_Default_Analysis",
        "vw_Customer_Analytics",
        "vw_Final_Reporting_Summary",
    ]

    result = {}

    for view in views:
        result[view], error = load_sql_view(view)
        result[f"{view}_error"] = error

    return result
