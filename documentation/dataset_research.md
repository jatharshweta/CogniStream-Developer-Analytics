# CogniStream – Dataset Research and Selection

## 1. Introduction

Dataset selection is an important stage in the development of CogniStream.

The project focuses on analyzing observable software development activities to understand developer activity patterns and derive activity-based workload indicators.

The research considered publicly available GitHub activity datasets. A practical public GitHub activity sample was selected and processed for the current implementation.

## 2. Dataset Selection Criteria

The following criteria were considered:

1. Relevance to software development activities.
2. Availability of timestamps.
3. Availability of activity categories.
4. Data structure and processing compatibility.
5. Data accessibility.
6. Suitability for feature engineering.
7. Data quality and consistency.
8. Privacy and anonymization considerations.

## 3. Dataset Sources Investigated

### 3.1 GH Archive

**Website:** https://www.gharchive.org/

GH Archive provides public GitHub event records in compressed JSON format.

Key characteristics:

- Public GitHub event data.
- Multiple event types.
- Timestamped activity records.
- Events such as pushes, issues, pull requests, and comments.
- Suitable for time-based event analysis.

Potential use in CogniStream:

- Analyze developer activity timelines.
- Study repository interaction patterns.
- Identify event frequency.
- Explore activity sequences.

Limitations:

- Private repository activity is not included.
- Public events do not represent all developer work.
- Event timestamps do not represent complete work-session duration.
- Cognitive workload cannot be directly measured.

**Research status:** Investigated as a potential data source.

### 3.2 GitHub Bot and Human Activities Dataset

**Website:** https://zenodo.org/records/7740521

This research dataset contains high-level activities derived from GitHub events, with human and bot contributor records.

Key characteristics:

- Human and bot activity records.
- Multiple activity categories.
- Timestamped records.
- Structured JSON data.
- Anonymized contributor information.

Potential use in CogniStream:

- Analyze contributor activity sequences.
- Compare different activity types.
- Study time gaps between recorded activities.
- Explore issue and pull request interactions.

Limitations:

- Focus duration is not directly available.
- Actual cognitive workload is not measured.
- Bot and human activities require appropriate separation.

**Research status:** Investigated as a potential data source.

### 3.3 NumFOCUS Contributor Activities Dataset

**Website:** https://zenodo.org/records/14230406

This dataset captures contributor activities across selected open-source projects.

Key characteristics:

- Structured action and activity records.
- Timestamped contributor activities.
- JSON Lines format.
- Data from multiple open-source projects.

Potential use in CogniStream:

- Analyze contributor activity timelines.
- Study software development interactions.
- Explore activity sequences.
- Perform time-based statistical analysis.

Limitations:

- Contributor activities are not equivalent to continuous coding sessions.
- Focus and interruption duration are not directly available.
- Large datasets require additional processing resources.

**Research status:** Investigated as a potential data source.

## 4. Dataset Comparison

| Criteria | GH Archive | Bot and Human Dataset | NumFOCUS Dataset |
|---|---|---|---|
| Data type | Raw GitHub events | High-level activities | Actions and activities |
| Format | JSON.gz | JSON | JSON Lines |
| Timestamps | Available | Available | Available |
| Activity categories | Event types | Multiple types | Action/activity types |
| Focus duration | Not direct | Not direct | Not direct |
| Workload measurement | Not available | Not available | Not available |
| Main use | Event analysis | Contributor analysis | Contributor pattern analysis |

## 5. Actual Dataset Selected for Implementation

For the current CogniStream implementation, a small sample of public GitHub activity events associated with the `pandas-dev/pandas` repository was collected and processed.

The collected records were used to build the data cleaning, preprocessing, exploratory analysis, feature engineering, and clustering workflow.

### Dataset Files

| File | Purpose |
|---|---|
| `data/raw/github_public_events.json` | Original collected public GitHub event records |
| `data/raw/real_github_activities.jsonl` | Standardized activity records |
| `data/processed/developer_workload_analysis.csv` | Processed developer activity analysis data |

### Dataset Summary

| Metric | Result |
|---|---:|
| Original event records | 99 |
| Cleaned records | 99 |
| Removed records | 0 |
| Duplicate records | 0 |
| Developer-day records | 36 |
| Unique developers | 33 |

The current sample contains a concentration of events on December 23, 2026. Therefore, the results represent this collected sample and should not be generalized to the entire developer population.

Bot activity may also influence public GitHub event analysis, so the results should be interpreted with this limitation in mind.

## 6. Data Quality and Preprocessing

The collected data was processed using Python and Pandas.

The following checks were performed:

- Missing-value validation.
- Duplicate-record validation.
- Timestamp and activity data processing.
- Standardization of activity records.
- Preparation of developer-level activity features.
- Generation of processed analytical data.

The current pipeline reported 99 cleaned records, with no removed or duplicate records.

## 7. Feature Engineering

The implementation uses observable activity-based features.

| Feature | Description |
|---|---|
| Total Activities | Total recorded activities for a developer |
| Push Events | Number of recorded push events |
| Pull Request Events | Number of recorded pull request events |
| Issue Events | Number of recorded issue events |
| Review Events | Number of recorded review events |
| Active Hours | Number of distinct recorded activity hours |
| Activity Intensity | Derived measure of activity level |
| Activity Consistency | Derived measure of activity distribution |
| Estimated Workload Score | Activity-based estimated workload indicator |

These features are used for exploratory analysis, workload estimation, and developer activity clustering.

**Important methodological note:** GitHub event records do not directly measure uninterrupted focus duration, break duration, actual interruptions, task complexity, or a developer's psychological cognitive load. CogniStream therefore uses observable activity patterns as analytical proxies rather than claiming to measure actual mental states.

## 8. Machine Learning Suitability

The processed developer-level features are used for K-Means clustering.

Different cluster counts were evaluated using silhouette scores.

| Number of Clusters (K) | Silhouette Score |
|---|---:|
| 2 | 0.6604 |
| 3 | 0.6547 |
| 4 | 0.6623 |
| 5 | 0.6594 |

Among the tested configurations, K = 4 produced the highest silhouette score of 0.6623.

The model identifies four activity profiles:

- Low Activity
- Moderate Activity
- High Activity
- Very High Activity

The dataset is small and the cluster distribution is imbalanced. These results are exploratory and do not establish generalizable developer behavior patterns.

## 9. Dataset Limitations

The current dataset has the following limitations:

1. It contains only a small sample of public GitHub activity.
2. Private repository activities are not represented.
3. Event timestamps do not reveal complete work-session duration.
4. Actual focus and break durations are unavailable.
5. Psychological cognitive workload is not directly measured.
6. The sample is concentrated within a limited observation period.
7. Bot activity may affect the analysis.
8. Findings should not be generalized to all software developers.

## 10. Conclusion

The dataset research examined GH Archive, the GitHub Bot and Human Activities Dataset, and the NumFOCUS Contributor Activities Dataset as potential sources.

For the current implementation, a public GitHub activity sample associated with `pandas-dev/pandas` was selected because it was practical for developing and testing the CogniStream analytics pipeline.

The selected sample was processed into standardized activity records and used for exploratory data analysis, feature engineering, activity-based workload estimation, and K-Means clustering.

The current implementation provides a foundation for analyzing observable developer activity patterns. Larger and more diverse datasets would be required for broader conclusions.

## 11. References

1. GH Archive – https://www.gharchive.org/
2. GitHub Bot and Human Activities Dataset – https://doi.org/10.5281/zenodo.7740521
3. NumFOCUS Contributor Activities Dataset – https://doi.org/10.5281/zenodo.14230406

---

**Document Status:** Updated – Dataset Research and Selection Completed  
**Implementation Status:** Public GitHub Activity Sample Collected and Processed  
**Next Stage:** Project Requirements Documentation Update