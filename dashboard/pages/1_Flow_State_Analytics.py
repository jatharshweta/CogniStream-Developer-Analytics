
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"


st.set_page_config(
    page_title="Flow-State Analytics | CogniStream",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Flow-State Analytics")
st.caption("Observable developer activity pattern analysis")


@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


df = load_data()

if df.empty:
    st.warning("No processed data available. Run the pipeline first.")
    st.stop()


st.subheader("Activity Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("Total Activities", int(df["total_activities"].sum()))
col2.metric("Average Active Hours", round(df["active_hours"].mean(), 2))
col3.metric("Average Activity Intensity", round(df["activity_intensity"].mean(), 2))


st.subheader("Developer Activity Volume")

fig = px.bar(
    df,
    x="developer_id",
    y="activity_volume",
    color="developer_id",
    title="Activity Volume by Developer"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Activity Spread")

fig2 = px.bar(
    df,
    x="developer_id",
    y="activity_spread_hours",
    color="developer_id",
    title="Active Hours by Developer"
)

st.plotly_chart(fig2, use_container_width=True)


st.subheader("Activity Consistency")

fig3 = px.bar(
    df,
    x="developer_id",
    y="activity_consistency",
    title="Rolling Activity Consistency"
)

st.plotly_chart(fig3, use_container_width=True)


st.dataframe(df, use_container_width=True, hide_index=True)

st.info(
    "These metrics describe observable activity patterns. "
    "They do not directly measure a developer's psychological flow state."
)
