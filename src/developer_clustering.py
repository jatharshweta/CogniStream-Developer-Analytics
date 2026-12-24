import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

print("\n===== COGNISTREAM IMPROVED DEVELOPER CLUSTERING =====")

# Load data
df = pd.read_csv(
    "data/processed/developer_workload_analysis.csv"
)

# Aggregate developer-level activity
features = df.groupby("developer_id").agg(
    total_activities=("total_activities", "sum"),
    push_events=("push_events", "sum"),
    pull_request_events=("pull_request_events", "sum"),
    issue_events=("issue_events", "sum"),
    review_events=("review_events", "sum"),
    active_hours=("active_hours", "sum"),
    activity_intensity=("activity_intensity", "mean"),
    activity_consistency=("activity_consistency", "mean"),
    estimated_workload_score=("estimated_workload_score", "mean")
).reset_index()

# Select features
feature_columns = [
    "total_activities",
    "push_events",
    "pull_request_events",
    "issue_events",
    "review_events",
    "active_hours",
    "activity_intensity",
    "activity_consistency"
]

X = features[feature_columns].copy()

# Log transformation to reduce skewness
X = np.log1p(X)

# Standardization
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Compare different cluster counts
print("\nMODEL COMPARISON")

scores = []

for k in range(2, 6):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=20
    )

    labels = model.fit_predict(X_scaled)

    score = silhouette_score(X_scaled, labels)

    scores.append((k, score))

    print(f"K={k} | Silhouette Score={score:.4f}")

# Select best silhouette score
best_k, best_score = max(scores, key=lambda item: item[1])

print("\nBest Cluster Count:", best_k)
print("Best Silhouette Score:", round(best_score, 4))

# Train final model
kmeans = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=20
)

features["cluster"] = kmeans.fit_predict(X_scaled)

# Create descriptive labels based on activity volume
cluster_order = (
    features.groupby("cluster")["total_activities"]
    .mean()
    .sort_values()
)

profile_names = [
    "Low Activity",
    "Moderate Activity",
    "High Activity",
    "Very High Activity",
    "Exceptional Activity"
]

labels_map = {
    cluster_id: profile_names[index]
    for index, cluster_id in enumerate(cluster_order.index)
}

features["activity_profile"] = features["cluster"].map(labels_map)

# Save developer results
features.to_csv(
    "reports/developer_clusters.csv",
    index=False
)

# Cluster summary
summary = features.groupby("activity_profile").agg(
    developer_count=("developer_id", "count"),
    average_activities=("total_activities", "mean"),
    average_active_hours=("active_hours", "mean"),
    average_workload_score=("estimated_workload_score", "mean")
).reset_index()

summary.to_csv(
    "reports/cluster_summary.csv",
    index=False
)

# Visualization
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=features,
    x="total_activities",
    y="estimated_workload_score",
    hue="activity_profile",
    palette="viridis",
    s=120
)

plt.title("CogniStream - Improved Developer Activity Clusters")
plt.xlabel("Total Activities")
plt.ylabel("Average Activity-Based Workload Score")
plt.tight_layout()

plt.savefig(
    "reports/developer_clusters.png",
    dpi=300
)

plt.close()

print("\nFINAL CLUSTER DISTRIBUTION:")
print(features["activity_profile"].value_counts())

print("\nCLUSTER SUMMARY:")
print(summary.to_string(index=False))

print("\nImproved clustering completed successfully!")