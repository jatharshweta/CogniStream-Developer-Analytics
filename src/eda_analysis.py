import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

input_file = ROOT / "data/raw/github_public_events.json"
output_dir = ROOT / "reports"
output_dir.mkdir(exist_ok=True)

df = pd.read_json(input_file)

print("\n===== COGNISTREAM EXPLORATORY DATA ANALYSIS =====")

print("\n1. DATASET OVERVIEW")
print("Total Events:", len(df))
print("Unique Developers:", df["actor"].apply(lambda x: x.get("id")).nunique())
print("Unique Event Types:", df["type"].nunique())

print("\n2. EVENT TYPE DISTRIBUTION")
event_counts = df["type"].value_counts()
print(event_counts)

print("\n3. TOP 10 DEVELOPERS")
developer_counts = df["actor"].apply(
    lambda x: x.get("login")
).value_counts().head(10)
print(developer_counts)

print("\n4. DAILY ACTIVITY")
df["created_at"] = pd.to_datetime(df["created_at"], utc=True)
daily_counts = (
    df.groupby(df["created_at"].dt.date)
    .size()
    .sort_index()
)
print(daily_counts)

event_counts.to_csv(output_dir / "event_type_distribution.csv")
developer_counts.to_csv(output_dir / "top_developers.csv")
daily_counts.to_csv(output_dir / "daily_activity.csv")

print("\nEDA CSV REPORTS SAVED SUCCESSFULLY!")
