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
        risk = st.selectbox(
            "Select your risk appetite",
            ["Low", "Moderate", "High"]
        )

        filtered_df = df[
            df["risk_appetite"].str.lower() == risk.lower()
        ]

        st.dataframe(filtered_df, use_container_width=True)
    else:
        st.warning("Risk appetite column is missing.")

    st.subheader("Dataset Overview")
    st.metric("Total Recommended Funds", len(df))

else:
    st.error(f"File not found: {file_path}")