
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================
# CONFIGURATION
# ==========================================

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "processed" / "developer_workload_analysis.csv"

st.set_page_config(
    page_title="CogniStream | Analytics Studio",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# PREMIUM LIGHT THEME
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F5F7FC;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E8EAF2;
}

[data-testid="stSidebarNav"] {
    display: none;
}

[data-testid="stMainBlockContainer"] {
    width: 100% !important;
    max-width: none !important;
    padding: 2rem 2.5rem 3rem !important;
}

h1, h2, h3 {
    color: #202943;
    font-weight: 700;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E8EAF2;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 18px rgba(40,50,85,0.04);
}

[data-testid="stMetricLabel"] {
    color: #78839A;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #635BDB;
    font-weight: 800;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E8EAF2;
    border-radius: 17px;
    padding: 14px;
    box-shadow: 0 4px 18px rgba(40,50,85,0.035);
}

[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border-radius: 12px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E8EAF2;
    border-radius: 12px;
}

.stDownloadButton button {
    background: #635BDB;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    background: #5048BE;
    color: white;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

hr {
    border-color: #E8EAF2;
}

@media(max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding: 1rem !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame()


df = load_data()

if df.empty:
    st.warning("No processed dataset found. Run the pipeline first.")
    st.stop()


required_columns = [
    "developer_id",
    "total_activities",
    "estimated_workload_score",
    "active_hours"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    st.error(f"Missing required columns: {missing}")
    st.stop()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🧠 CogniStream")
    st.caption("DEVELOPER ANALYTICS STUDIO")

    st.divider()

    st.caption("WORKSPACE")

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


# ==========================================
# HERO SECTION
# ==========================================

with st.container(border=True):

    st.caption("✦ ANALYTICS STUDIO")

    st.title("🧠 Developer Analytics Overview")

    st.write(
        "Explore developer activity patterns, workflow indicators "
        "and estimated workload through interactive analytics."
    )

    st.caption("● PROJECT STATUS: ANALYTICS DATA LOADED")


# ==========================================
# KPI CARDS
# ==========================================

st.subheader("Platform Overview")
st.caption("Key metrics from the processed dataset")

developer_count = df["developer_id"].nunique()
total_activities = int(df["total_activities"].sum())
average_workload = df["estimated_workload_score"].mean()
active_hours = int(df["active_hours"].sum())

c1, c2, c3, c4 = st.columns(4)

with c1:
    with st.container(border=True):
        st.metric("👥 Developers", developer_count)
        st.caption("Unique contributors")

with c2:
    with st.container(border=True):
        st.metric("⚡ Total Activities", total_activities)
        st.caption("Public GitHub events")

with c3:
    with st.container(border=True):
        st.metric("🧠 Average Workload", f"{average_workload:.2f}")
        st.caption("Activity-based estimate")

with c4:
    with st.container(border=True):
        st.metric("⏱️ Active Hours", active_hours)
        st.caption("Aggregated activity indicator")


st.divider()


# ==========================================
# DEVELOPER ANALYTICS
# ==========================================

st.subheader("Developer Analytics")
st.caption("Activity-based workload and contribution patterns")

developer_summary = (
    df.groupby("developer_id", as_index=False)
    .agg(
        average_workload_score=("estimated_workload_score", "mean"),
        total_activities=("total_activities", "sum")
    )
)

developer_summary["developer_label"] = (
    "Developer " + developer_summary["developer_id"].astype(str)
)

top_developers = (
    developer_summary
    .nlargest(12, "total_activities")
    .sort_values("average_workload_score", ascending=True)
)


# Workload bar chart

fig1 = px.bar(
    top_developers,
    x="average_workload_score",
    y="developer_label",
    orientation="h",
    color="average_workload_score",
    color_continuous_scale=[
        "#DCD7FF",
        "#A49AF4",
        "#625BDB"
    ],
    hover_data=["total_activities"],
    labels={
        "average_workload_score": "Average Workload",
        "developer_label": "Developer",
        "total_activities": "Total Activities"
    }
)

fig1.update_layout(
    height=480,
    autosize=True,
    template="plotly_white",
    paper_bgcolor="white",
    plot_bgcolor="white",
    coloraxis_showscale=False,
    margin=dict(l=10, r=15, t=25, b=20),
    font=dict(family="Inter", color="#65708A"),
    xaxis=dict(showgrid=True, gridcolor="#EEF0F6"),
    yaxis=dict(title=None, showgrid=False)
)


# Activity distribution chart

event_columns = [
    "push_events",
    "pull_request_events",
    "issue_events",
    "review_events"
]

available_columns = [
    col for col in event_columns if col in df.columns
]

left, right = st.columns([1.6, 1])

with left:
    with st.container(border=True):
        st.markdown("**📊 Developer Workload Comparison**")
        st.plotly_chart(fig1, use_container_width=True)

with right:
    with st.container(border=True):

        st.markdown("**⚡ Activity Type Distribution**")

        if available_columns:

            activity_totals = (
                df[available_columns]
                .sum()
                .reset_index()
            )

            activity_totals.columns = ["Activity Type", "Count"]

            activity_totals["Activity Type"] = (
                activity_totals["Activity Type"]
                .str.replace("_events", "", regex=False)
                .str.replace("_", " ", regex=False)
                .str.title()
            )

            fig2 = px.pie(
                activity_totals,
                names="Activity Type",
                values="Count",
                hole=0.68,
                color_discrete_sequence=[
                    "#625BDB",
                    "#968CF0",
                    "#29B8A4",
                    "#F3B75D"
                ]
            )

            fig2.update_layout(
                height=480,
                autosize=True,
                template="plotly_white",
                paper_bgcolor="white",
                margin=dict(l=5, r=5, t=20, b=10),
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

        else:
            st.info("Activity columns are unavailable.")


# ==========================================
# DEVELOPER RECORDS
# ==========================================

st.subheader("Developer Activity Records")
st.caption("Processed developer-day dataset")

display_df = (
    df.sort_values("total_activities", ascending=False)
    .head(10)
)

with st.container(border=True):

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="⬇ Download Complete Dataset",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="cognistream_developer_analytics.csv",
        mime="text/csv"
    )


# ==========================================
# DISCLAIMER
# ==========================================

st.info(
    "Workload scores are activity-based estimates derived from "
    "observable public GitHub events. They do not measure actual "
    "mental cognitive load, developer productivity quality "
    "or psychological state."
)

st.divider()

st.caption(
    "CogniStream Analytics Studio · "
    "Developer Flow-State & Cognitive Load Analytics"
)
