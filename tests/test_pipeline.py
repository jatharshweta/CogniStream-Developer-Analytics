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