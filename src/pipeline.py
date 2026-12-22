
from pathlib import Path

from src.data_loader import load_jsonl, save_processed_data
from src.data_cleaning import (
    clean_activity_data,
    generate_data_quality_report
)
from src.feature_engineering import (
    engineer_activity_features,
    calculate_daily_metrics
)
from src.flow_analysis import calculate_flow_indicators
from src.cognitive_load import estimate_cognitive_workload


def run_pipeline(filename="activities.jsonl"):

    print("\n===== COGNISTREAM PIPELINE STARTED =====")

    # 1. Load dataset
    raw_data = load_jsonl(filename)
    print("1. Dataset loaded:", len(raw_data), "records")

    # 2. Clean data
    cleaned_data = clean_activity_data(raw_data)
    quality = generate_data_quality_report(raw_data, cleaned_data)

    print("2. Data cleaning completed")
    print("Data quality:", quality)

    # 3. Feature engineering
    featured_data = engineer_activity_features(cleaned_data)
    print("3. Feature engineering completed")

    # 4. Daily developer metrics
    daily_metrics = calculate_daily_metrics(featured_data)
    print("4. Daily metrics generated")

    # 5. Flow activity indicators
    flow_data = calculate_flow_indicators(daily_metrics)
    print("5. Flow indicators generated")

    # 6. Workload estimation
    workload_data = estimate_cognitive_workload(flow_data)
    print("6. Workload estimation completed")

    # 7. Save outputs
    save_processed_data(
        featured_data, "cleaned_activity_features.csv"
    )

    save_processed_data(
        workload_data, "developer_workload_analysis.csv"
    )

    print("\n===== PIPELINE COMPLETED SUCCESSFULLY =====")

    return workload_data


if __name__ == "__main__":
    run_pipeline()
