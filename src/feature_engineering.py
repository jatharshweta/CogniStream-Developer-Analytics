
import pandas as pd
import numpy as np


def engineer_activity_features(df: pd.DataFrame) -> pd.DataFrame:
    """Generate developer activity and workload proxy features."""

    data = df.copy()

    # Select the available timestamp columns
    if "date" in data.columns:
        data["event_timestamp"] = pd.to_datetime(
            data["date"], errors="coerce", utc=True
        )
    elif "start_date" in data.columns:
        data["event_timestamp"] = pd.to_datetime(
            data["start_date"], errors="coerce", utc=True
        )
    else:
        raise ValueError("No supported timestamp column found.")

    # Extract time-based features
    data["hour"] = data["event_timestamp"].dt.hour
    data["day_of_week"] = data["event_timestamp"].dt.dayofweek
    data["activity_date"] = data["event_timestamp"].dt.date

    # Activity frequency
    data["activity_count"] = 1

    # Identify activity category
    event_column = "action" if "action" in data.columns else "activity"

    data["event_category"] = data[event_column].astype(str)

    # Push/commit indicators
    data["is_push"] = (
        data["event_category"].str.contains(
            "PushCommits", case=False, na=False
        )
    ).astype(int)

    # Pull request indicators
    data["is_pull_request"] = (
        data["event_category"].str.contains(
            "PullRequest", case=False, na=False
        )
    ).astype(int)

    # Issue indicators
    data["is_issue"] = (
        data["event_category"].str.contains(
            "Issue", case=False, na=False
        )
    ).astype(int)

    # Review indicators
    data["is_review"] = (
        data["event_category"].str.contains(
            "Review", case=False, na=False
        )
    ).astype(int)

    return data


def calculate_daily_metrics(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate activity indicators by contributor and date."""

    required = {"actor", "activity_date"}

    if not required.issubset(df.columns):
        raise ValueError("Required contributor/date fields are missing.")

    data = df.copy()

    data["developer_id"] = data["actor"].apply(
        lambda x: x.get("id") if isinstance(x, dict) else None
    )

    daily = data.groupby(
        ["developer_id", "activity_date"],
        dropna=False
    ).agg(
        total_activities=("activity_count", "sum"),
        push_events=("is_push", "sum"),
        pull_request_events=("is_pull_request", "sum"),
        issue_events=("is_issue", "sum"),
        review_events=("is_review", "sum"),
        active_hours=("hour", "nunique")
    ).reset_index()

    return daily
