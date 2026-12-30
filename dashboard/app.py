import streamlit as st
import pandas as pd
from pathlib import Path

# Page settings
st.set_page_config(
    page_title="Mutual Fund Analytics",
    page_icon="📊",
    layout="wide"
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"

st.title("📊 Mutual Fund Analytics Dashboard")
st.write("Analyze mutual fund performance and explore fund recommendations.")

# Load recommendation data
file_path = REPORTS_DIR / "fund_recommendations.csv"

if file_path.exists():
    df = pd.read_csv(file_path)

    st.subheader("Fund Recommendations")

    if "risk_appetite" in df.columns:
        risk = st.radio(
    "Select your risk appetite",
    options=["Low", "Moderate", "High"],
    horizontal=True
)

        filtered_df = df[
            df["risk_appetite"].str.lower() == risk.lower()
        ]

        st.dataframe(filtered_df, width="stretch")
    else:
        st.warning("Risk appetite column is missing.")

    st.subheader("Dataset Overview")
    st.metric("Funds in Selected Risk Category", len(filtered_df))

else:
    st.error(f"File not found: {file_path}")
    # Top 10 Fund Performance
st.subheader("Top 10 Mutual Funds by 3-Year Returns")

top10_path = REPORTS_DIR / "top_10_funds.csv"

if top10_path.exists():
    top10_df = pd.read_csv(top10_path)

    if {"scheme_name", "return_3yr_pct"}.issubset(top10_df.columns):
        top10_df["return_3yr_pct"] = pd.to_numeric(
            top10_df["return_3yr_pct"], errors="coerce"
        )

        chart_df = top10_df.dropna(
            subset=["return_3yr_pct"]
        ).sort_values("return_3yr_pct", ascending=False)

        st.bar_chart(
            chart_df.set_index("scheme_name")["return_3yr_pct"]
        )
    else:
        st.warning("Required columns are missing.")
else:
    st.warning("Top 10 funds dataset not found.")
    # Mutual Fund Returns Comparison
st.subheader("1-Year vs 3-Year vs 5-Year Returns")

if top10_path.exists():
    returns_df = pd.read_csv(top10_path)

    return_columns = [
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct"
    ]

    if all(col in returns_df.columns for col in return_columns):
        for col in return_columns:
            returns_df[col] = pd.to_numeric(
                returns_df[col], errors="coerce"
            )

        returns_df = returns_df.dropna(subset=return_columns)

        st.bar_chart(
            returns_df.set_index("scheme_name")[return_columns],
            x_label="Mutual Fund",
            y_label="Returns (%)"
        )
    else:
        st.warning("Return columns are missing in the dataset.")
        # Risk Analysis
st.subheader("Risk Analysis")

risk_columns = ["scheme_name", "risk_category"]

if all(col in df.columns for col in risk_columns):
    st.dataframe(df[risk_columns], width="stretch")
else:
    st.info("Risk analysis data is not available.")
    # Risk Category Distribution
st.subheader("Risk Category Distribution")

risk_counts = df["risk_category"].value_counts()

st.bar_chart(risk_counts)
# Fund Performance Summary
st.subheader("Fund Performance Summary")

performance_path = REPORTS_DIR / "top_10_funds.csv"

if performance_path.exists():
    performance_df = pd.read_csv(performance_path)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Recommended Funds", len(df))

    if "return_1yr_pct" in performance_df.columns:
        col2.metric(
            "Average 1-Year Return",
            f"{performance_df['return_1yr_pct'].mean():.2f}%"
        )

    if "return_3yr_pct" in performance_df.columns:
        col3.metric(
            "Average 3-Year Return",
            f"{performance_df['return_3yr_pct'].mean():.2f}%"
        )
else:
    st.warning("Performance dataset not found.")