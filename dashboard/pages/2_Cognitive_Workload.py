
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ------------------------------------------
# PROJECT CONFIGURATION
# ------------------------------------------

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"

st.set_page_config(
    page_title="Cognitive Workload | CogniStream",
    page_icon="🧠",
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


df = load_data()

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
    <div class="hero-badge">✦ WORKLOAD INTELLIGENCE</div>
    <div class="hero-title">Cognitive Workload Analytics</div>
    <div class="hero-description">
        Explore activity-based workload indicators, developer
        comparisons and workload category patterns.
    </div>
</div>
""", unsafe_allow_html=True)


# ------------------------------------------
# KPI CARDS
# ------------------------------------------

average_score = df["estimated_workload_score"].mean()
highest_score = df["estimated_workload_score"].max()
developer_count = df["developer_id"].nunique()
record_count = len(df)

st.markdown(
    '<div class="section-title">Workload Overview</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Key indicators from the processed activity dataset</div>',
    unsafe_allow_html=True
)

columns = st.columns(4)

kpis = [
    ("🧠", "AVERAGE WORKLOAD", f"{average_score:.2f}", "Mean activity-based score"),
    ("📊", "HIGHEST WORKLOAD", f"{highest_score:.2f}", "Highest record-level score"),
    ("👥", "DEVELOPERS", f"{developer_count}", "Unique contributors"),
    ("📁", "DATA RECORDS", f"{record_count}", "Developer-day records")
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
# DEVELOPER WORKLOAD AGGREGATION
# ------------------------------------------

developer_summary = (
    df.groupby("developer_id", as_index=False)
    .agg(
        average_workload=("estimated_workload_score", "mean"),
        total_activities=("total_activities", "sum"),
        average_active_hours=("active_hours", "mean")
    )
)

developer_summary["developer_label"] = (
    "Developer " + developer_summary["developer_id"].astype(str)
)

top_developers = (
    developer_summary
    .nlargest(15, "average_workload")
    .sort_values("average_workload", ascending=True)
)


# ------------------------------------------
# WORKLOAD COMPARISON CHART
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Workload Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Average activity-based workload score by developer</div>',
    unsafe_allow_html=True
)

fig1 = px.bar(
    top_developers,
    x="average_workload",
    y="developer_label",
    orientation="h",
    color="average_workload",
    color_continuous_scale=["#DCD7FF", "#A49AF4", "#625BDB"],
    hover_data=["total_activities", "average_active_hours"],
    labels={
        "average_workload": "Average Workload Score",
        "developer_label": "Developer",
        "total_activities": "Total Activities",
        "average_active_hours": "Average Active Hours"
    }
)

fig1.update_layout(
    height=500,
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    coloraxis_showscale=False,
    margin=dict(l=10, r=15, t=15, b=15),
    font=dict(family="Inter", color="#65708A", size=11),
    xaxis=dict(
        showgrid=True,
        gridcolor="#EEF0F6",
        title="Average Activity-Based Workload"
    ),
    yaxis=dict(title=None, showgrid=False)
)

st.plotly_chart(fig1, use_container_width=True)


# ------------------------------------------
# WORKLOAD CATEGORY DISTRIBUTION
# ------------------------------------------

st.markdown(
    '<div class="section-title">Workload Category Distribution</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Distribution across developer-day records</div>',
    unsafe_allow_html=True
)

category_data = (
    df["workload_category"]
    .astype(str)
    .value_counts()
    .reset_index()
)

category_data.columns = ["Category", "Count"]

left, right = st.columns([1, 1.3])

with left:
    st.markdown('<div class="chart-panel">', unsafe_allow_html=True)
    st.markdown("**Workload Category Mix**")

    fig2 = px.pie(
        category_data,
        names="Category",
        values="Count",
        hole=0.68,
        color_discrete_sequence=[
            "#635BDB",
            "#A49AF4",
            "#29B8A4",
            "#F3B75D"
        ]
    )

    fig2.update_layout(
        height=390,
        template="plotly_white",
        paper_bgcolor="white",
        margin=dict(l=10, r=10, t=15, b=10),
        font=dict(family="Inter", color="#65708A"),
        legend=dict(
            orientation="h",
            y=-0.12,
            x=0.5,
            xanchor="center"
        )
    )

    fig2.update_traces(
        textposition="inside",
        textinfo="percent"
    )

    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="chart-panel">', unsafe_allow_html=True)
    st.markdown("**Category Summary**")

    st.dataframe(
        category_data,
        use_container_width=True,
        hide_index=True
    )

    st.markdown(
        "Category counts represent developer-day records, "
        "not unique developers."
    )

    st.markdown('</div>', unsafe_allow_html=True)


# ------------------------------------------
# WORKLOAD DETAILS TABLE
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Workload Details</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Detailed processed activity records</div>',
    unsafe_allow_html=True
)

detail_columns = [
    "developer_id",
    "total_activities",
    "pull_request_events",
    "issue_events",
    "review_events",
    "active_hours",
    "estimated_workload_score",
    "workload_category"
]

available_detail_columns = [
    column for column in detail_columns if column in df.columns
]

workload_details = df[available_detail_columns].sort_values(
    "estimated_workload_score",
    ascending=False
)

st.dataframe(
    workload_details,
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="⬇ Download Workload Analysis",
    data=workload_details.to_csv(index=False).encode("utf-8"),
    file_name="cognistream_workload_analysis.csv",
    mime="text/csv"
)


# ------------------------------------------
# DISCLAIMER
# ------------------------------------------

st.warning(
    "Important: This is a provisional activity-based workload "
    "indicator derived from observable GitHub events. It does not "
    "measure actual mental or medical cognitive load."
)

st.markdown("""
<div class="footer-text">
    CogniStream Analytics Studio · Cognitive Workload Analytics
</div>
""", unsafe_allow_html=True)
