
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
    page_title="Flow State Analytics | CogniStream",
    page_icon="📈",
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
# SIDEBAR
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
    st.page_link("pages/1_Flow_State_Analytics.py",
                 label="Flow State Analytics", icon="📈")
    st.page_link("pages/2_Cognitive_Workload.py",
                 label="Cognitive Workload", icon="🧠")
    st.page_link("pages/3_Developer_Insights.py",
                 label="Developer Insights", icon="👨‍💻")
    st.page_link("pages/4_Reports.py",
                 label="Reports & Export", icon="📑")

    st.divider()
    st.caption("COGNISTREAM PLATFORM")
    st.caption("Developer Activity Intelligence")


# ------------------------------------------
# HERO HEADER
# ------------------------------------------

st.markdown("""
<div class="hero-card">
    <div class="hero-badge">✦ WORKFLOW INTELLIGENCE</div>
    <div class="hero-title">Flow State Analytics</div>
    <div class="hero-description">
        Explore observable developer activity volume, activity spread
        and consistency indicators through interactive visualizations.
    </div>
</div>
""", unsafe_allow_html=True)


# ------------------------------------------
# KPI CARDS
# ------------------------------------------

developer_count = df["developer_id"].nunique()
total_activities = int(df["total_activities"].sum())
avg_active_hours = df["active_hours"].mean()
avg_intensity = df["activity_intensity"].mean()

st.markdown(
    '<div class="section-title">Activity Indicators</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Key observable workflow metrics</div>',
    unsafe_allow_html=True
)

columns = st.columns(4)

kpis = [
    ("👥", "DEVELOPERS", f"{developer_count}", "Unique contributors"),
    ("⚡", "TOTAL ACTIVITIES", f"{total_activities}", "Observed GitHub events"),
    ("⏱️", "AVG ACTIVE-HOUR INDICATOR", f"{avg_active_hours:.2f}", "Dataset indicator"),
    ("📊", "AVG ACTIVITY INTENSITY", f"{avg_intensity:.2f}", "Activity-based estimate")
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
# DEVELOPER-LEVEL AGGREGATION
# ------------------------------------------

developer_summary = (
    df.groupby("developer_id", as_index=False)
    .agg(
        activity_volume=("activity_volume", "sum"),
        activity_spread_hours=("activity_spread_hours", "mean"),
        activity_consistency=("activity_consistency", "mean"),
        activity_intensity=("activity_intensity", "mean"),
        total_activities=("total_activities", "sum")
    )
)

developer_summary["developer_label"] = (
    "Developer " + developer_summary["developer_id"].astype(str)
)

top_developers = (
    developer_summary
    .nlargest(12, "activity_volume")
    .sort_values("activity_volume", ascending=True)
)


# ------------------------------------------
# CHART 1: ACTIVITY VOLUME
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Activity Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Comparative workflow indicators by developer</div>',
    unsafe_allow_html=True
)

fig1 = px.bar(
    top_developers,
    x="activity_volume",
    y="developer_label",
    orientation="h",
    color="activity_volume",
    color_continuous_scale=["#DCD7FF", "#A49AF4", "#625BDB"],
    hover_data=["total_activities"],
    labels={
        "activity_volume": "Activity Volume",
        "developer_label": "Developer",
        "total_activities": "Total Activities"
    }
)

fig1.update_layout(
    height=430,
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    coloraxis_showscale=False,
    margin=dict(l=10, r=15, t=15, b=15),
    font=dict(family="Inter", color="#65708A", size=11),
    xaxis=dict(showgrid=True, gridcolor="#EEF0F6", title="Activity Volume"),
    yaxis=dict(title=None, showgrid=False)
)


# ------------------------------------------
# CHART 2: ACTIVITY SPREAD
# ------------------------------------------

spread_data = (
    top_developers
    .sort_values("activity_spread_hours", ascending=True)
)

fig2 = px.bar(
    spread_data,
    x="activity_spread_hours",
    y="developer_label",
    orientation="h",
    color="activity_spread_hours",
    color_continuous_scale=["#C8F0E9", "#65C9B7", "#229E8D"],
    labels={
        "activity_spread_hours": "Activity Spread Indicator",
        "developer_label": "Developer"
    }
)

fig2.update_layout(
    height=430,
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    coloraxis_showscale=False,
    margin=dict(l=10, r=15, t=15, b=15),
    font=dict(family="Inter", color="#65708A", size=11),
    xaxis=dict(showgrid=True, gridcolor="#EEF0F6"),
    yaxis=dict(title=None, showgrid=False)
)


left, right = st.columns(2)

with left:
    st.markdown('<div class="chart-panel">', unsafe_allow_html=True)
    st.markdown("**Activity Volume by Developer**")
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="chart-panel">', unsafe_allow_html=True)
    st.markdown("**Activity Spread by Developer**")
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ------------------------------------------
# CHART 3: ACTIVITY CONSISTENCY
# ------------------------------------------

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    '<div class="section-title">Activity Consistency Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Average consistency indicator for the most active developers</div>',
    unsafe_allow_html=True
)

consistency_data = (
    top_developers
    .sort_values("activity_consistency", ascending=True)
)

fig3 = px.bar(
    consistency_data,
    x="activity_consistency",
    y="developer_label",
    orientation="h",
    color="activity_consistency",
    color_continuous_scale=["#FCE6C7", "#F4C078", "#E89A36"],
    labels={
        "activity_consistency": "Activity Consistency",
        "developer_label": "Developer"
    }
)

fig3.update_layout(
    height=430,
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    coloraxis_showscale=False,
    margin=dict(l=10, r=15, t=15, b=15),
    font=dict(family="Inter", color="#65708A", size=11),
    xaxis=dict(showgrid=True, gridcolor="#EEF0F6"),
    yaxis=dict(title=None, showgrid=False)
)

st.plotly_chart(fig3, use_container_width=True)


# ------------------------------------------
# DEVELOPER SUMMARY TABLE
# ------------------------------------------

st.markdown(
    '<div class="section-title">Developer Workflow Records</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Aggregated observable activity indicators</div>',
    unsafe_allow_html=True
)

st.dataframe(
    developer_summary.sort_values(
        "activity_volume", ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

st.download_button(
    label="⬇ Download Flow State Report",
    data=developer_summary.to_csv(index=False).encode("utf-8"),
    file_name="cognistream_flow_state_report.csv",
    mime="text/csv"
)


# ------------------------------------------
# DISCLAIMER
# ------------------------------------------

st.info(
    "These metrics describe observable GitHub activity patterns. "
    "They are indicators and proxies only; they do not directly "
    "measure psychological flow state, actual working hours, "
    "or mental concentration."
)

st.markdown("""
<div class="footer-text">
    CogniStream Analytics Studio · Flow State Analytics
</div>
""", unsafe_allow_html=True)
