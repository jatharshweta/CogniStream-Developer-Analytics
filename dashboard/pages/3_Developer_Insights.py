
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ------------------------------------------
# PROJECT CONFIGURATION
# ------------------------------------------

ROOT = Path(__file__).resolve().parents[2]

DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"
CLUSTER_FILE = ROOT / "reports" / "developer_clusters.csv"

st.set_page_config(
    page_title="Developer Insights | CogniStream",
    page_icon="👨‍💻",
    layout="wide"
)


# ------------------------------------------
# PREMIUM LIGHT THEME
# ------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --primary: #635BDB;
    --text: #202943;
    --muted: #78839A;
    --border: #E9ECF4;
    --background: #F6F7FC;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background);
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebarNav"] {
    display: none;
}

.block-container {
    max-width: 1500px;
    padding: 2rem 2.5rem 3rem;
}

h1, h2, h3 {
    color: var(--text) !important;
}

.brand-box {
    padding: 15px 8px 22px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 22px;
}

.brand-name {
    font-size: 24px;
    font-weight: 800;
    color: var(--text);
    letter-spacing: -1px;
}

.brand-caption {
    color: #9099AC;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-top: 6px;
}

.nav-heading {
    color: #A0A7B7;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin: 15px 0 10px;
}

.hero-card {
    background: linear-gradient(115deg, #FFFFFF, #F1EFFF);
    border: 1px solid #E8E4FA;
    border-radius: 22px;
    padding: 30px 34px;
    margin-bottom: 28px;
    box-shadow: 0 7px 24px rgba(65, 58, 130, 0.05);
}

.hero-badge {
    display: inline-block;
    background: #E7E4FF;
    color: #5D52CB;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 14px;
}

.hero-title {
    font-size: 30px;
    font-weight: 800;
    color: #202943;
    letter-spacing: -1px;
}

.hero-description {
    color: #78839A;
    font-size: 14px;
    margin-top: 8px;
}

.section-title {
    color: #242D46;
    font-size: 19px;
    font-weight: 800;
    margin: 22px 0 5px;
}

.section-subtitle {
    color: #8992A6;
    font-size: 12px;
    margin-bottom: 15px;
}

.kpi-card {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 19px;
    min-height: 140px;
    box-shadow: 0 5px 20px rgba(40, 50, 85, 0.035);
}

.kpi-top {
    display: flex;
    align-items: center;
    gap: 9px;
}

.kpi-icon {
    background: #F0EEFF;
    width: 36px;
    height: 36px;
    border-radius: 11px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
}

.kpi-label {
    color: #78839A;
    font-size: 11px;
    font-weight: 700;
}

.kpi-value {
    color: #292D49;
    font-size: 29px;
    font-weight: 800;
    margin-top: 13px;
}

.kpi-note {
    color: #9AA2B3;
    font-size: 10px;
    margin-top: 3px;
}

.chart-panel {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 16px;
    box-shadow: 0 5px 20px rgba(40, 50, 85, 0.035);
}

div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border-radius: 14px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 14px;
    overflow: hidden;
}

.stDownloadButton button {
    background: #635BDB;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background: #5048BE;
    color: white;
}

.footer-text {
    color: #A0A7B7;
    font-size: 11px;
    text-align: center;
    padding: 20px 0 5px;
}
</style>
""", unsafe_allow_html=True)


# ------------------------------------------
# LOAD DATA
# ------------------------------------------

@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


@st.cache_data
def load_cluster_data():
    if CLUSTER_FILE.exists():
        return pd.read_csv(CLUSTER_FILE)
    return pd.DataFrame()


df = load_data()
cluster_df = load_cluster_data()

if df.empty:
    st.warning("No processed data available. Run the pipeline first.")
    st.stop()


# ------------------------------------------
# SIDEBAR NAVIGATION
# ------------------------------------------

with st.sidebar:

    st.markdown("""
    <div class="brand-box">
        <div class="brand-name">🧠 CogniStream</div>
        <div class="brand-caption">DEVELOPER ANALYTICS STUDIO</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="nav-heading">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.page_link("app.py", label="Overview", icon="🏠")
    st.page_link(
        "pages/1_Flow_State_Analytics.py",
        label="Flow State Analytics",
        icon="📈"
    )
    st.page_link(
        "pages/2_Cognitive_Workload.py",
        label="Cognitive Workload",
        icon="🧠"
    )
    st.page_link(
        "pages/3_Developer_Insights.py",
        label="Developer Insights",
        icon="👨‍💻"
    )
    st.page_link(
        "pages/4_Reports.py",
        label="Reports & Export",
        icon="📑"
    )

    st.divider()
    st.caption("COGNISTREAM PLATFORM")
    st.caption("Developer Activity Intelligence")


# ------------------------------------------
# HERO HEADER
# ------------------------------------------

st.markdown("""
<div class="hero-card">
    <div class="hero-badge">✦ DEVELOPER INTELLIGENCE</div>
    <div class="hero-title">Developer Insights</div>
    <div class="hero-description">
        Discover contributor activity patterns, compare developer
        indicators and explore machine-learning-based activity clusters.
    </div>
</div>
""", unsafe_allow_html=True)


# ------------------------------------------
# DEVELOPER-LEVEL AGGREGATION
# ------------------------------------------

sum_columns = [
    "total_activities",
    "push_events",
    "pull_request_events",
    "issue_events",
    "review_events",
    "active_hours"
]

available_sum_columns = [
    column for column in sum_columns if column in df.columns
]

developer_summary = (
    df.groupby("developer_id", as_index=False)[available_sum_columns]
    .sum()
)

developer_summary["average_workload"] = (
    df.groupby("developer_id")["estimated_workload_score"].mean().values
)

developer_summary["developer_label"] = (
    "Developer " + developer_summary["developer_id"].astype(str)
)

developer_count = developer_summary["developer_id"].nunique()
total_activities = int(developer_summary["total_activities"].sum())
average_workload = df["estimated_workload_score"].mean()
cluster_count = (
    cluster_df["cluster"].nunique() if not cluster_df.empty else 0
)


# ------------------------------------------
# KPI CARDS
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Key contributor and activity indicators</div>',
    unsafe_allow_html=True
)

columns = st.columns(4)

kpis = [
    ("👥", "DEVELOPERS", f"{developer_count}", "Unique contributors"),
    ("⚡", "TOTAL ACTIVITIES", f"{total_activities}", "Observed public events"),
    ("🧠", "AVERAGE WORKLOAD", f"{average_workload:.2f}", "Activity-based estimate"),
    ("🤖", "ML CLUSTERS", f"{cluster_count}", "K-Means groups")
]

for column, (icon, label, value, note) in zip(columns, kpis):
    with column:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-top">
                <div class="kpi-icon">{icon}</div>
                <div class="kpi-label">{label}</div>
            </div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">{note}</div>
        </div>
        """, unsafe_allow_html=True)


st.divider()


# ------------------------------------------
# ACTIVITY TYPE COMPARISON
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Contribution Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Compare observable contribution types across developers</div>',
    unsafe_allow_html=True
)

activity_columns = [
    "push_events",
    "pull_request_events",
    "issue_events",
    "review_events"
]

available_activity_columns = [
    column for column in activity_columns
    if column in developer_summary.columns
]

activity_data = developer_summary.melt(
    id_vars=["developer_id", "developer_label"],
    value_vars=available_activity_columns,
    var_name="Activity Type",
    value_name="Count"
)

activity_data["Activity Type"] = (
    activity_data["Activity Type"]
    .str.replace("_events", "", regex=False)
    .str.replace("_", " ", regex=False)
    .str.title()
)

top_developer_ids = (
    developer_summary
    .nlargest(12, "total_activities")["developer_id"]
)

activity_plot_data = activity_data[
    activity_data["developer_id"].isin(top_developer_ids)
]

fig1 = px.bar(
    activity_plot_data,
    x="developer_label",
    y="Count",
    color="Activity Type",
    barmode="group",
    color_discrete_sequence=[
        "#635BDB",
        "#A49AF4",
        "#29B8A4",
        "#F3B75D"
    ],
    labels={
        "developer_label": "Developer",
        "Count": "Activity Count"
    }
)

fig1.update_layout(
    height=450,
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    margin=dict(l=15, r=15, t=15, b=70),
    font=dict(family="Inter", color="#65708A", size=10),
    xaxis=dict(title=None, tickangle=-35, showgrid=False),
    yaxis=dict(title="Activity Count", showgrid=True, gridcolor="#EEF0F6"),
    legend=dict(orientation="h", y=1.12, x=0)
)

st.plotly_chart(fig1, use_container_width=True)


# ------------------------------------------
# DEVELOPER PERFORMANCE INDICATORS
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Activity Indicators</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Compare activity volume and aggregated active-hour indicators</div>',
    unsafe_allow_html=True
)

if not cluster_df.empty:
    cluster_profiles = (
        cluster_df[
            ["developer_id", "activity_profile"]
        ].drop_duplicates("developer_id")
    )

    performance_data = developer_summary.merge(
        cluster_profiles,
        on="developer_id",
        how="left"
    )
    color_column = "activity_profile"
else:
    performance_data = developer_summary.copy()
    color_column = None

fig2 = px.scatter(
    performance_data,
    x="total_activities",
    y="active_hours",
    size="average_workload",
    color=color_column,
    hover_name="developer_label",
    color_discrete_sequence=[
        "#635BDB",
        "#29B8A4",
        "#F3B75D",
        "#A49AF4"
    ],
    labels={
        "total_activities": "Total Activities",
        "active_hours": "Aggregated Active-Hour Indicator",
        "average_workload": "Average Workload",
        "activity_profile": "Activity Profile"
    }
)

fig2.update_layout(
    height=430,
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    margin=dict(l=15, r=15, t=20, b=20),
    font=dict(family="Inter", color="#65708A", size=11),
    xaxis=dict(showgrid=True, gridcolor="#EEF0F6"),
    yaxis=dict(showgrid=True, gridcolor="#EEF0F6")
)

st.plotly_chart(fig2, use_container_width=True)


# ------------------------------------------
# KEY OBSERVATIONS
# ------------------------------------------

highest_activity = developer_summary.loc[
    developer_summary["total_activities"].idxmax()
]

highest_workload = developer_summary.loc[
    developer_summary["average_workload"].idxmax()
]

st.markdown(
    '<div class="section-title">Key Observations</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Highlights from the current developer activity sample</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:
    st.markdown('<div class="chart-panel">', unsafe_allow_html=True)
    st.markdown("**⚡ Highest Activity Volume**")
    st.markdown(f"### Developer {highest_activity['developer_id']}")
    st.write(
        f"{int(highest_activity['total_activities'])} total activities"
    )
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="chart-panel">', unsafe_allow_html=True)
    st.markdown("**🧠 Highest Average Workload Indicator**")
    st.markdown(f"### Developer {highest_workload['developer_id']}")
    st.write(
        f"{highest_workload['average_workload']:.2f} average score"
    )
    st.markdown('</div>', unsafe_allow_html=True)


# ------------------------------------------
# MACHINE LEARNING CLUSTERING
# ------------------------------------------

st.divider()

st.markdown(
    '<div class="section-title">Machine Learning Clustering</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">K-Means grouping of developers by observable activity profiles</div>',
    unsafe_allow_html=True
)

if not cluster_df.empty:

    cluster_summary = (
        cluster_df.groupby("activity_profile")
        .agg(
            Developers=("developer_id", "nunique"),
            Average_Activities=("total_activities", "mean"),
            Average_Active_Hours=("active_hours", "mean"),
            Average_Workload=("estimated_workload_score", "mean")
        )
        .reset_index()
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Developers Clustered",
            cluster_df["developer_id"].nunique()
        )

    with c2:
        st.metric(
            "Clusters Generated",
            cluster_df["cluster"].nunique()
        )

    with c3:
        st.metric(
            "Algorithm",
            "K-Means"
        )

    # Cluster Distribution

    st.markdown("**Developer Activity Cluster Distribution**")

    fig3 = px.bar(
        cluster_summary,
        x="activity_profile",
        y="Developers",
        color="activity_profile",
        text="Developers",
        color_discrete_sequence=[
            "#635BDB",
            "#29B8A4",
            "#F3B75D",
            "#A49AF4"
        ],
        labels={
            "activity_profile": "Activity Profile",
            "Developers": "Number of Developers"
        }
    )

    fig3.update_layout(
        height=380,
        template="plotly_white",
        paper_bgcolor="white",
        plot_bgcolor="white",
        showlegend=False,
        margin=dict(l=15, r=15, t=20, b=20),
        font=dict(family="Inter", color="#65708A", size=11),
        xaxis=dict(title=None, showgrid=False),
        yaxis=dict(title="Developers", showgrid=True, gridcolor="#EEF0F6")
    )

    fig3.update_traces(textposition="outside")

    st.plotly_chart(fig3, use_container_width=True)

    # Cluster Comparison

    st.markdown("**Cluster-wise Activity Analysis**")

    fig4 = px.scatter(
        cluster_df,
        x="total_activities",
        y="estimated_workload_score",
        color="activity_profile",
        size="active_hours",
        hover_name="developer_id",
        color_discrete_sequence=[
            "#635BDB",
            "#29B8A4",
            "#F3B75D",
            "#A49AF4"
        ],
        labels={
            "total_activities": "Total Activities",
            "estimated_workload_score": "Estimated Workload Score",
            "activity_profile": "Activity Profile"
        }
    )

    fig4.update_layout(
        height=430,
        template="plotly_white",
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=15, r=15, t=20, b=20),
        font=dict(family="Inter", color="#65708A", size=11),
        xaxis=dict(showgrid=True, gridcolor="#EEF0F6"),
        yaxis=dict(showgrid=True, gridcolor="#EEF0F6")
    )

    st.plotly_chart(fig4, use_container_width=True)

    # Cluster Summary

    st.markdown("**Cluster Summary**")

    st.dataframe(
        cluster_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Developer Cluster Details

    st.markdown("**Developer Cluster Details**")

    cluster_details = cluster_df[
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
    )

    st.dataframe(
        cluster_details,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="⬇ Download Developer Clustering Report",
        data=cluster_details.to_csv(index=False).encode("utf-8"),
        file_name="cognistream_developer_clusters.csv",
        mime="text/csv"
    )

else:
    st.warning(
        "Clustering results not found. Run src/developer_clustering.py first."
    )


# ------------------------------------------
# DISCLAIMER
# ------------------------------------------

st.info(
    "These comparisons and cluster profiles represent observable "
    "GitHub activity patterns only. They do not measure actual "
    "developer productivity, performance quality or psychological "
    "cognitive load."
)


st.markdown("""
<div class="footer-text">
    CogniStream Analytics Studio · Developer Insights
</div>
""", unsafe_allow_html=True)
