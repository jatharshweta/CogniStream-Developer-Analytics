import pandas as pd
from pathlib import Path


def test_cluster_dataset_exists():
    file_path = Path("reports/developer_clusters.csv")
    assert file_path.exists(), "Cluster dataset is missing"


def test_cluster_dataset_not_empty():
    file_path = Path("reports/developer_clusters.csv")
    df = pd.read_csv(file_path)

    assert not df.empty, "Cluster dataset is empty"


def test_cluster_labels_exist():
    file_path = Path("reports/developer_clusters.csv")
    df = pd.read_csv(file_path)

    assert "cluster" in df.columns, "Cluster column is missing"
    assert df["cluster"].notna().all(), "Some cluster labels are missing"


def test_four_clusters_generated():
    file_path = Path("reports/developer_clusters.csv")
    df = pd.read_csv(file_path)

    assert df["cluster"].nunique() == 4, "Expected 4 clusters"