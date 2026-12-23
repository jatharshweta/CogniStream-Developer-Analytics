import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_json(ROOT / "data/raw/github_public_events.json")

output = ROOT / "reports"
output.mkdir(exist_ok=True)

# Chart 1: Event type distribution
event_counts = df["type"].value_counts()

plt.figure(figsize=(11, 6))
event_counts.sort_values().plot(kind="barh")
plt.title("GitHub Event Type Distribution")
plt.xlabel("Number of Events")
plt.ylabel("Event Type")
plt.tight_layout()
plt.savefig(output / "event_type_distribution.png", dpi=300)
plt.close()

# Chart 2: Daily activity trend
df["created_at"] = pd.to_datetime(df["created_at"], utc=True)
daily = df.groupby(df["created_at"].dt.date).size()

plt.figure(figsize=(10, 5))
daily.plot(kind="line", marker="o")
plt.title("Daily GitHub Activity Trend")
plt.xlabel("Date")
plt.ylabel("Number of Events")
plt.xticks(rotation=30)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(output / "daily_activity_trend.png", dpi=300)
plt.close()

# Chart 3: Top developers
top = df["actor"].apply(lambda x: x.get("login")).value_counts().head(10)

plt.figure(figsize=(11, 6))
top.sort_values().plot(kind="barh")
plt.title("Top 10 GitHub Contributors")
plt.xlabel("Number of Events")
plt.ylabel("Developer")
plt.tight_layout()
plt.savefig(output / "top_developers.png", dpi=300)
plt.close()

print("3 EDA charts generated successfully!")
print("Saved in:", output)
