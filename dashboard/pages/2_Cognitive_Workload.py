
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"


st.set_page_config(
    page_title="Cognitive Workload | CogniStream",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Cognitive Workload Analytics")
st.caption("Activity-based estimated workload indicators")


@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


df = load_data()

if df.empty:
    st.warning("No processed data available. Run the pipeline first.")
    st.stop()


st.subheader("Workload Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Workload Score",
    round(df["estimated_workload_score"].mean(), 2)
)

col2.metric(
    "Highest Workload Score",
    round(df["estimated_workload_score"].max(), 2)
)

col3.metric(
    "Developers Analysed",
    df["developer_id"].nunique()
)


st.subheader("Workload Score by Developer")

fig = px.bar(
    df,
    x="developer_id",
    y="estimated_workload_score",
    color="workload_category",
    title="Estimated Workload Score Comparison",
    hover_data=["total_activities", "active_hours"]
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Workload Category Distribution")

category_data = (
    df["workload_category"]
    .astype(str)
    .value_counts()
    .reset_index()
)

category_data.columns = ["Category", "Count"]

fig2 = px.pie(
    category_data,
    names="Category",
    values="Count",
    hole=0.4,
    title="Developer Workload Categories"
)

st.plotly_chart(fig2, use_container_width=True)


st.subheader("Workload Details")

st.dataframe(
    df[
        [
            "developer_id",
            "total_activities",
            "pull_request_events",
            "issue_events",
            "review_events",
            "active_hours",
            "estimated_workload_score",
            "workload_category"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


st.warning(
    "Important: This score is a provisional activity-based workload "
    "indicator. It does not measure actual mental or medical cognitive load."
)
