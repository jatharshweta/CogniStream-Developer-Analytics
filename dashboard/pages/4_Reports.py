
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]

DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"
CLUSTER_FILE = ROOT / "reports" / "developer_clusters.csv"
SUMMARY_FILE = ROOT / "reports" / "cluster_summary.csv"
CLUSTER_IMAGE = ROOT / "reports" / "developer_clusters.png"


st.set_page_config(
    page_title="Reports | CogniStream",
    page_icon="📑",
    layout="wide"
)

st.title("📑 Reports & Data Export")
st.caption("Developer analytics, ML clustering reports and downloadable datasets")


@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


@st.cache_data
def load_clusters():
    if CLUSTER_FILE.exists():
        return pd.read_csv(CLUSTER_FILE)
    return pd.DataFrame()


df = load_data()
cluster_df = load_clusters()

if df.empty:
    st.warning("No processed data available. Run the pipeline first.")
    st.stop()


st.header("1. Dataset Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Developers", df["developer_id"].nunique())
col3.metric(
    "Average Workload",
    round(df["estimated_workload_score"].mean(), 2)
)


st.header("2. Developer Workload Report")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Workload Report (CSV)",
    data=csv_data,
    file_name="cognistream_workload_report.csv",
    mime="text/csv"
)


st.divider()
st.header("3. Machine Learning Clustering Report")

if not cluster_df.empty:

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Developers Clustered",
        cluster_df["developer_id"].nunique()
    )

    col2.metric(
        "Clusters Generated",
        cluster_df["cluster"].nunique()
    )

    col3.metric(
        "Algorithm",
        "K-Means"
    )

    st.subheader("Cluster Distribution")

    cluster_summary = (
        cluster_df.groupby("activity_profile")
        .agg(
            Developers=("developer_id", "count"),
            Average_Activities=("total_activities", "mean"),
            Average_Active_Hours=("active_hours", "mean"),
            Average_Workload=("estimated_workload_score", "mean")
        )
        .reset_index()
    )

    fig = px.bar(
        cluster_summary,
        x="activity_profile",
        y="Developers",
        color="activity_profile",
        text="Developers",
        title="Developer Activity Cluster Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Cluster Summary")

    st.dataframe(
        cluster_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Developer Cluster Details")

    st.dataframe(
        cluster_df[
            [
                "developer_id",
                "total_activities",
                "active_hours",
                "estimated_workload_score",
                "activity_profile"
            ]
        ].sort_values(
            "total_activities",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    cluster_csv = cluster_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Developer Clusters (CSV)",
        data=cluster_csv,
        file_name="cognistream_developer_clusters.csv",
        mime="text/csv"
    )

    summary_csv = cluster_summary.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Cluster Summary (CSV)",
        data=summary_csv,
        file_name="cognistream_cluster_summary.csv",
        mime="text/csv"
    )

    if CLUSTER_IMAGE.exists():
        st.subheader("Clustering Visualization")
        st.image(
            str(CLUSTER_IMAGE),
            caption="K-Means Developer Activity Clusters",
            use_container_width=True
        )

else:
    st.warning(
        "Clustering results not found. Run src/developer_clustering.py first."
    )


st.divider()

st.caption(
    "Note: These reports represent observable GitHub activity patterns. "
    "They do not measure actual productivity, working hours, or psychological cognitive load."
)
