
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI SOC Analyst",
    page_icon="💀",
    layout="wide"
)

st.title("💀 AI-Powered SOC Analyst")
st.caption("Intelligent Cybersecurity Monitoring Platform")

# Load actual SOC results
df = pd.read_csv("soc_report.csv")

# Dashboard metrics
total_alerts = len(df)
critical = (df["risk_level"] == "CRITICAL").sum()
high = (df["risk_level"] == "HIGH").sum()
medium = (df["risk_level"] == "MEDIUM").sum()
low = (df["risk_level"] == "LOW").sum()

st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Alerts", total_alerts)
col2.metric("Critical", critical)
col3.metric("High", high)
col4.metric("Low", low)

st.divider()

st.header("Risk Distribution")

risk_counts = df["risk_level"].value_counts()

st.bar_chart(risk_counts)

st.header("Security Alert Details")

st.dataframe(
    df,
    use_container_width=True
)

st.success("SOC Dashboard Loaded Successfully!")
