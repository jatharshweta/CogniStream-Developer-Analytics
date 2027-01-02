import pandas as pd
import pytest

from src.cognitive_load import estimate_cognitive_workload
from src.flow_analysis import (
    calculate_flow_indicators,
    classify_activity_patterns,
)


def test_workload_score_is_within_valid_range():
    df = pd.DataFrame({
        "total_activities": [10, 20, 30],
        "pull_request_events": [2, 4, 6],
        "issue_events": [1, 2, 3],
        "review_events": [2, 3, 4],
        "active_hours": [2, 4, 6],
    })

    result = estimate_cognitive_workload(df)

    assert result["estimated_workload_score"].between(0, 100).all()


def test_workload_category_is_generated():
    df = pd.DataFrame({
        "total_activities": [10, 20, 30],
        "pull_request_events": [2, 4, 6],
        "issue_events": [1, 2, 3],
        "review_events": [2, 3, 4],
        "active_hours": [2, 4, 6],
    })

    result = estimate_cognitive_workload(df)

    assert result["workload_category"].notna().all()


def test_workload_raises_error_for_missing_columns():
    df = pd.DataFrame({"total_activities": [10]})

    with pytest.raises(ValueError, match="Missing required columns"):
        estimate_cognitive_workload(df)


def test_flow_indicators_are_calculated():
    df = pd.DataFrame({
        "developer_id": ["DEV1", "DEV1"],
        "activity_date": ["2026-12-21", "2026-12-22"],
        "total_activities": [10, 20],
        "active_hours": [2, 4],
    })

    result = calculate_flow_indicators(df)

    assert "activity_intensity" in result.columns
    assert "activity_consistency" in result.columns
    assert result["activity_intensity"].tolist() == [5, 5]


def test_flow_classification():
    df = pd.DataFrame({
        "activity_volume": [5, 10, 25]
    })

    result = classify_activity_patterns(df)

    assert result["activity_pattern"].tolist() == [
        "Low Activity",
        "Moderate Activity",
        "High Activity",
    ]