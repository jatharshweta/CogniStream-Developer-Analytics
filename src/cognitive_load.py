
import pandas as pd
from sklearn.preprocessing import MinMaxScaler


def estimate_cognitive_workload(df: pd.DataFrame) -> pd.DataFrame:
    """
    Estimate an activity-based workload indicator.
    This is not a measurement of actual cognitive load.
    """

    data = df.copy()

    required = [
        "total_activities",
        "pull_request_events",
        "issue_events",
        "review_events",
        "active_hours"
    ]

    missing = [col for col in required if col not in data.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    # Normalize activity indicators
    features = data[[
        "total_activities",
        "pull_request_events",
        "issue_events",
        "review_events",
        "active_hours"
    ]].fillna(0)

    scaler = MinMaxScaler()

    normalized = scaler.fit_transform(features)

    normalized_df = pd.DataFrame(
        normalized,
        columns=features.columns,
        index=data.index
    )

    # Transparent weighted workload proxy
    data["estimated_workload_score"] = (
        normalized_df["total_activities"] * 0.30 +
        normalized_df["pull_request_events"] * 0.25 +
        normalized_df["issue_events"] * 0.15 +
        normalized_df["review_events"] * 0.20 +
        normalized_df["active_hours"] * 0.10
    ) * 100

    data["workload_category"] = pd.cut(
        data["estimated_workload_score"],
        bins=[-1, 33, 66, 100],
        labels=["Low", "Moderate", "High"]
    )

    return data
