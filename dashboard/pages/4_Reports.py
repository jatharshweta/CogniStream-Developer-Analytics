
from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"


st.set_page_config(
    page_title="Reports | CogniStream",
    page_icon="ðŸ“‘",
    layout="wide"
)

st.title("ðŸ“‘ Reports & Data Export")
st.caption("Developer analytics reports and downloadable datasets")


@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


df = load_data()

if df.empty:
    st.warning("No processed data available. Run the pipeline first.")
    st.stop()


st.subheader("Dataset Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Developers", df["developer_id"].nunique())
col3.metric(
    "Average Workload",
    round(df["estimated_workload_score"].mean(), 2)
)


st.subheader("Developer Workload Report")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


st.subheader("Download Reports")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="â¬‡ï¸ Download Workload Report (CSV)",
    data=csv_data,
    file_name="cognistream_workload_report.csv",
    mime="text/csv"
)


summary = (
    df.groupby("workload_category", observed=True)
    .agg(
        developer_records=("developer_id", "count"),
        average_workload=("estimated_workload_score", "mean")
    )
    .reset_index()
)

st.subheader("Workload Summary")

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)


summary_csv = summary.to_csv(index=False).encode("utf-8")

st.download_button(
    label="â¬‡ï¸ Download Workload Summary (CSV)",
    data=summary_csv,
    file_name="cognistream_workload_summary.csv",
    mime="text/csv"
)


st.info(
    "Reports are generated from the currently processed dataset. "
    "Current results are based on 99 public GitHub events from pandas-dev/pandas."
)


st.divider()
st.header("Exploratory Data Analysis (EDA)")
st.caption("Visual analysis of 99 public GitHub events from pandas-dev/pandas.")

chart1 = ROOT / "reports" / "event_type_distribution.png"
chart2 = ROOT / "reports" / "daily_activity_trend.png"
chart3 = ROOT / "reports" / "top_developers.png"

st.subheader("1. GitHub Event Type Distribution")
if chart1.exists():
    st.image(str(chart1), use_container_width=True)

st.subheader("2. Daily Developer Activity Trend")
if chart2.exists():
    st.image(str(chart2), use_container_width=True)

st.subheader("3. Top 10 GitHub Contributors")
if chart3.exists():
    st.image(str(chart3), use_container_width=True)



st.divider()
