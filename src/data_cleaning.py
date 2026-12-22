
import json
import pandas as pd


def clean_activity_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean nested developer activity records."""

    cleaned = df.copy()

    # Remove duplicates safely, including nested JSON fields
    row_signatures = cleaned.apply(
        lambda row: json.dumps(
            row.to_dict(),
            sort_keys=True,
            default=str
        ),
        axis=1
    )

    cleaned = cleaned.loc[
        ~row_signatures.duplicated()
    ].copy()

    # Standardize column names
    cleaned.columns = (
        cleaned.columns.str.strip().str.lower()
    )

    # Convert available timestamps
    for column in ["date", "start_date", "end_date"]:
        if column in cleaned.columns:
            cleaned[column] = pd.to_datetime(
                cleaned[column],
                errors="coerce",
                utc=True
            )

    # Validate essential fields
    required_fields = [
        col for col in ["action", "activity"]
        if col in cleaned.columns
    ]

    if required_fields:
        cleaned = cleaned.dropna(
            subset=required_fields
        )

    return cleaned.reset_index(drop=True)


def generate_data_quality_report(
    original: pd.DataFrame,
    cleaned: pd.DataFrame
) -> dict:

    return {
        "original_records": len(original),
        "cleaned_records": len(cleaned),
        "removed_records": len(original) - len(cleaned),
        "duplicate_records": int(
            original.apply(
                lambda row: json.dumps(
                    row.to_dict(),
                    sort_keys=True,
                    default=str
                ),
                axis=1
            ).duplicated().sum()
        ),
        "missing_values": int(original.isna().sum().sum()),
        "remaining_missing_values": int(cleaned.isna().sum().sum())
    }
