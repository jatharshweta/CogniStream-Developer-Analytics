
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

REPORTS_DIR = ROOT / "reports"

st.set_page_config(
    page_title="Reports | CogniStream",
    page_icon="📑",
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
def load_csv(file_path):
    if file_path.exists():
        return pd.read_csv(file_path)
    return pd.DataFrame()


df = load_csv(DATA_FILE)
cluster_df = load_csv(CLUSTER_FILE)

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
    <div class="hero-badge">✦ ANALYTICS & EXPORT CENTER</div>
    <div class="hero-title">Reports & Data Export</div>
    <div class="hero-description">
        Explore processed developer analytics, exploratory data
        analysis and machine-learning clustering reports.
    </div>
</div>
""", unsafe_allow_html=True)


# ------------------------------------------
# DATASET KPI CARDS
# ------------------------------------------

developer_count = df["developer_id"].nunique()
total_records = len(df)
total_activities = int(df["total_activities"].sum())
average_workload = df["estimated_workload_score"].mean()

st.markdown(
    '<div class="section-title">Dataset Summary</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Overview of processed analytics data</div>',
    unsafe_allow_html=True
)

columns = st.columns(4)

kpis = [
    ("📁", "TOTAL RECORDS", f"{total_records}", "Developer-day records"),
    ("👥", "DEVELOPERS", f"{developer_count}", "Unique contributors"),
    ("⚡", "TOTAL ACTIVITIES", f"{total_activities}", "Public GitHub events"),
    ("🧠", "AVERAGE WORKLOAD", f"{average_workload:.2f}", "Activity-based estimate")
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
# WORKLOAD REPORT
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Workload Report</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Detailed processed developer-day records</div>',
    unsafe_allow_html=True
)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="⬇ Download Workload Report",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="cognistream_workload_report.csv",
    mime="text/csv"
)


# ------------------------------------------
# EXPLORATORY DATA ANALYSIS REPORTS
# ------------------------------------------

st.divider()

st.markdown(
    '<div class="section-title">Exploratory Data Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Visual reports generated from public GitHub events</div>',
    unsafe_allow_html=True
)

eda_images = [
    ("Event Type Distribution", "event_type_distribution.png"),
    ("Daily Activity Trend", "daily_activity_trend.png"),
    ("Top Contributors", "top_developers.png")
]

image_columns = st.columns(3)

for column, (title, filename) in zip(image_columns, eda_images):
    image_path = REPORTS_DIR / filename

    with column:
        st.markdown('<div class="chart-panel">', unsafe_allow_html=True)
        st.markdown(f"**{title}**")

        if image_path.exists():
            st.image(str(image_path), use_container_width=True)
        else:
            st.info(f"{filename} not found.")

        st.markdown('</div>', unsafe_allow_html=True)


# ------------------------------------------
# MACHINE LEARNING REPORT
# ------------------------------------------

st.divider()

st.markdown(
    '<div class="section-title">Machine Learning Clustering Report</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">K-Means developer activity profiles</div>',
    unsafe_allow_html=True
)

if not cluster_df.empty:

    cluster_count = cluster_df["cluster"].nunique()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Developers Clustered",
            cluster_df["developer_id"].nunique()
        )

    with c2:
        st.metric(
            "Clusters Generated",
            cluster_count
        )

    with c3:
        st.metric(
            "Algorithm",
            "K-Means"
        )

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

    # Cluster Distribution

    st.markdown("**Developer Activity Cluster Distribution**")

    fig = px.bar(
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

    fig.update_layout(
        height=390,
        template="plotly_white",
        paper_bgcolor="white",
        plot_bgcolor="white",
        showlegend=False,
        margin=dict(l=15, r=15, t=20, b=20),
        font=dict(family="Inter", color="#65708A", size=11),
        xaxis=dict(title=None, showgrid=False),
        yaxis=dict(title="Developers", showgrid=True, gridcolor="#EEF0F6")
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(fig, use_container_width=True)

    # Cluster Summary

    st.markdown("**Cluster Summary**")

    st.dataframe(
        cluster_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Cluster Details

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

    # Downloads

    download1, download2 = st.columns(2)

    with download1:
        st.download_button(
            label="⬇ Download Developer Clusters",
            data=cluster_df.to_csv(index=False).encode("utf-8"),
            file_name="cognistream_developer_clusters.csv",
            mime="text/csv"
        )

    with download2:
        st.download_button(
            label="⬇ Download Cluster Summary",
            data=cluster_summary.to_csv(index=False).encode("utf-8"),
            file_name="cognistream_cluster_summary.csv",
            mime="text/csv"
        )

    cluster_image = REPORTS_DIR / "developer_clusters.png"

    if cluster_image.exists():
        st.markdown("**Clustering Visualization**")
        st.image(
            str(cluster_image),
            caption="K-Means Developer Activity Clusters",
            use_container_width=True
        )

else:
    st.warning(
        "Clustering results not found. Run src/developer_clustering.py first."
    )


# ------------------------------------------
# FINAL DATA DISCLAIMER
# ------------------------------------------

st.info(
    "These reports represent observable public GitHub activity patterns. "
    "Workload scores and cluster profiles are activity-based estimates; "
    "they do not measure actual developer productivity, working hours "
    "or psychological cognitive load."
)


st.markdown("""
<div class="footer-text">
    CogniStream Analytics Studio · Reports & Data Export
</div>
""", unsafe_allow_html=True)
