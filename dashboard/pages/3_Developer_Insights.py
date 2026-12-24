
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"


st.set_page_config(
    page_title="Developer Insights | CogniStream",
    page_icon="👨‍💻",
    layout="wide"
)

st.title("👨‍💻 Developer Insights")
st.caption("Contributor activity patterns and comparative insights")


@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


df = load_data()

if df.empty:
    st.warning("No processed data available. Run the pipeline first.")
    st.stop()


st.subheader("Developer Comparison")

comparison = df[
    [
        "developer_id",
        "total_activities",
        "push_events",
        "pull_request_events",
        "issue_events",
        "review_events",
        "active_hours"
    ]
].copy()

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True
)


st.subheader("Activity Type Comparison")

activity_data = comparison.melt(
    id_vars="developer_id",
    value_vars=[
        "push_events",
        "pull_request_events",
        "issue_events",
        "review_events"
    ],
    var_name="Activity Type",
    value_name="Count"
)

fig = px.bar(
    activity_data,
    x="developer_id",
    y="Count",
    color="Activity Type",
    barmode="group",
    title="Developer Contribution Patterns"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Developer Performance Indicators")

fig2 = px.scatter(
    df,
    x="total_activities",
    y="active_hours",
    size="estimated_workload_score",
    color="workload_category",
    hover_name="developer_id",
    title="Activity Volume vs Active Hours"
)

st.plotly_chart(fig2, use_container_width=True)


st.subheader("Key Observations")

highest_activity = df.loc[df["total_activities"].idxmax()]
highest_workload = df.loc[df["estimated_workload_score"].idxmax()]

st.info(
    f"Developer {highest_activity['developer_id']} recorded "
    f"the highest activity volume: "
    f"{int(highest_activity['total_activities'])}."
)

st.info(
    f"Developer {highest_workload['developer_id']} has the highest "
    f"estimated workload score: "
    f"{highest_workload['estimated_workload_score']:.2f}."
)

st.caption(
    "These are activity-based comparisons, not measures of developer "
    "productivity, performance quality, or psychological state."
)
# ==========================================
# ML-BASED DEVELOPER CLUSTERING
# ==========================================

st.divider()

st.header("🤖 ML-Based Developer Clustering")

CLUSTER_FILE = ROOT / "reports" / "developer_clusters.csv"

if CLUSTER_FILE.exists():

    cluster_df = pd.read_csv(CLUSTER_FILE)

    st.caption(
        "K-Means clustering based on aggregated developer activity features."
    )

    # Cluster KPIs
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Developers",
            cluster_df["developer_id"].nunique()
        )

    with col2:
        st.metric(
            "Clusters Generated",
            cluster_df["cluster"].nunique()
        )

    with col3:
        st.metric(
            "Clustering Algorithm",
            "K-Means"
        )

    # Cluster distribution
    st.subheader("Developer Activity Cluster Distribution")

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

    fig3 = px.bar(
        cluster_summary,
        x="activity_profile",
        y="Developers",
        color="activity_profile",
        text="Developers",
        title="Developers Grouped by Activity Profile"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Cluster comparison
    st.subheader("Cluster-wise Activity Analysis")

    fig4 = px.scatter(
        cluster_df,
        x="total_activities",
        y="estimated_workload_score",
        color="activity_profile",
        size="active_hours",
        hover_name="developer_id",
        title="Developer Activity vs Estimated Workload"
    )

    st.plotly_chart(fig4, use_container_width=True)

    # Cluster summary table
    st.subheader("Cluster Summary")

    st.dataframe(
        cluster_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Detailed developer clusters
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

else:
    st.warning(
        "Clustering results not found. Run developer_clustering.py first."
    )

st.caption(
    "Cluster profiles represent observable activity patterns only. "
    "They do not measure actual productivity or psychological cognitive load."
)
