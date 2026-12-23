
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "developer_workload_analysis.csv"
)


st.set_page_config(
    page_title="CogniStream",
        page_icon="\U0001F9E0",
    layout="wide"
)


@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


df = load_data()

st.title("\U0001F9E0 CogniStream")
st.subheader("Developer Flow-State & Cognitive Workload Analytics")

st.write(
    "An interactive analytics platform for exploring "
    "developer activity patterns and estimated workload."
)

if df.empty:
    st.warning("No processed dataset found. Run the pipeline first.")
    st.stop()


st.sidebar.title("Navigation")
st.sidebar.success("Overview")

st.header("Project Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Developers", df["developer_id"].nunique())
col2.metric("Total Activities", int(df["total_activities"].sum()))
col3.metric(
    "Average Workload",
    f"{df['estimated_workload_score'].mean():.2f}"
)
col4.metric("Active Hours", int(df["active_hours"].sum()))


st.header("Developer Workload Comparison")

developer_summary = (
    df.groupby("developer_id", as_index=False)
    .agg(
        average_workload_score=("estimated_workload_score", "mean"),
        total_activities=("total_activities", "sum")
    )
)

developer_summary["developer_id"] = "Developer " + developer_summary["developer_id"].astype(str)

developer_summary = developer_summary.sort_values(
    "average_workload_score", ascending=True
)

fig = px.bar(
    developer_summary,
    x="average_workload_score",
    y="developer_id",
    orientation="h",
    title="Average Activity-Based Workload by Developer",
    labels={
        "average_workload_score": "Average Workload Score",
        "developer_id": "Developer ID"
    },
    hover_data=["total_activities"]
)

fig.update_layout(yaxis_type="category", height=850)
st.plotly_chart(fig, use_container_width=True)


st.header("Developer Activity Summary")

st.dataframe(df, use_container_width=True, hide_index=True)


st.info(
    "Workload scores are activity-based estimates, "
    "not measurements of actual mental cognitive load. "
    "The current dataset contains 99 public GitHub events from pandas-dev/pandas."
)



