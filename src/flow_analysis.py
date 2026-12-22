
import pandas as pd


def calculate_flow_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate observable developer activity pattern indicators."""

    required = {
        "developer_id",
        "activity_date",
        "total_activities",
        "active_hours"
    }

    if not required.issubset(df.columns):
        raise ValueError(
            f"Missing required columns: {required - set(df.columns)}"
        )

    data = df.copy()
    data["activity_date"] = pd.to_datetime(data["activity_date"])

    data = data.sort_values(
        ["developer_id", "activity_date"]
    )

    data["activity_volume"] = data["total_activities"]
    data["activity_spread_hours"] = data["active_hours"]

    data["activity_intensity"] = (
        data["activity_volume"] /
        data["activity_spread_hours"].clip(lower=1)
    )

    data["activity_consistency"] = (
        data.groupby("developer_id")["activity_volume"]
        .transform(lambda x: x.rolling(3, min_periods=1).mean())
    )

    return data


def classify_activity_patterns(df: pd.DataFrame) -> pd.DataFrame:
    """Classify activity volume using transparent thresholds."""

    data = df.copy()

    data["activity_pattern"] = "Low Activity"

    data.loc[
        data["activity_volume"] >= 8,
        "activity_pattern"
    ] = "Moderate Activity"

    data.loc[
        data["activity_volume"] >= 20,
        "activity_pattern"
    ] = "High Activity"

    return data
