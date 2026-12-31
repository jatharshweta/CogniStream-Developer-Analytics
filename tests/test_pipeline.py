import pandas as pd
from pathlib import Path


def test_processed_dataset_exists():
    file_path = Path("data/processed/developer_workload_analysis.csv")
    assert file_path.exists(), "Processed dataset is missing"


def test_processed_dataset_not_empty():
    file_path = Path("data/processed/developer_workload_analysis.csv")
    df = pd.read_csv(file_path)

    assert not df.empty, "Processed dataset is empty"


def test_processed_dataset_has_records():
    file_path = Path("data/processed/developer_workload_analysis.csv")
    df = pd.read_csv(file_path)

    assert len(df) > 0, "No developer activity records found"


def test_processed_dataset_has_no_missing_values():
    file_path = Path("data/processed/developer_workload_analysis.csv")
    df = pd.read_csv(file_path)

    assert not df.isnull().values.any(), "Dataset contains missing values"


def test_processed_dataset_has_required_columns():
    file_path = Path("data/processed/developer_workload_analysis.csv")
    df = pd.read_csv(file_path)

    required_columns = [
        "developer_id",
        "activity_date",
        "total_activities",
        "push_events",
        "pull_request_events",
        "issue_events",
        "review_events",
        "active_hours",
        "activity_volume",
        "activity_spread_hours",
        "activity_intensity",
        "activity_consistency",
        "estimated_workload_score",
        "workload_category"
    ]

    assert all(column in df.columns for column in required_columns), \
        "One or more required columns are missing"

def test_processed_dataset_has_no_negative_values():
    file_path = Path("data/processed/developer_workload_analysis.csv")
    df = pd.read_csv(file_path)

    numeric_columns = df.select_dtypes(include="number")

    assert (numeric_columns >= 0).all().all(), \
        "Dataset contains negative numerical values"