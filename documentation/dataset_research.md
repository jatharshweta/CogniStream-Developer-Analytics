# CogniStream – Dataset Research and Selection

## 1. Introduction

Dataset selection is an important stage in the development of CogniStream.

The project requires developer activity records that can support analysis of coding-related events, work patterns, interruptions, context switching, and activity-based workload indicators.

The research focuses on publicly available software development datasets and their suitability for analytical use.

## 2. Dataset Selection Criteria

The following criteria are considered:

1. Relevance to software development activities.
2. Availability of timestamps.
3. Availability of activity categories.
4. Data volume and structure.
5. Data accessibility and licensing.
6. Compatibility with Python data processing.
7. Suitability for feature engineering.
8. Privacy and anonymization considerations.

## 3. Dataset Sources Investigated

### 3.1 GH Archive

**Website:** https://www.gharchive.org/

Description:

GH Archive records public GitHub activity and provides hourly event archives in compressed JSON format.

Key characteristics:

- Public GitHub event data.
- More than 15 event types.
- Timestamped activity records.
- Events such as pushes, issues, pull requests, forks, and comments.
- JSON-based data format.
- Data can be analyzed using Python or Google BigQuery.

Potential use in CogniStream:

- Analyze developer activity timelines.
- Study repository interaction patterns.
- Identify event frequency.
- Explore activity sequences.
- Calculate time gaps between recorded events.

Limitations:

- Public GitHub events do not represent every developer activity.
- Private repository activity is not included.
- A GitHub event timestamp does not necessarily represent the complete duration of a work session.
- Focus duration and cognitive workload cannot be directly measured.

Official source: https://www.gharchive.org/

### 3.2 GitHub Bot and Human Activities Dataset

**Website:** https://zenodo.org/records/7740521

Description:

This research dataset contains 834,000 high-level activities generated from more than one million low-level GitHub events.

Dataset characteristics:

- 385 bot contributors.
- 616 human contributors.
- Observation period: 25 November 2022 to 9 March 2023.
- 24 distinct activity types.
- JSON format.
- Human contributor identities are anonymized.

Available files:

- bot_activities.json
- human_activities.json
- JsonSchema.json

Important fields:

- date
- activity
- contributor
- repository
- issue
- pull_request
- conversation
- comment

Potential use in CogniStream:

- Analyze human developer activity sequences.
- Study activity frequency.
- Compare different types of software development activities.
- Identify time gaps between activities.
- Explore patterns in issue and pull request interactions.

Limitations:

- The dataset does not directly provide focus duration.
- It does not contain actual cognitive workload measurements.
- Bot and human activities must be separated during analysis.
- The complete archive is large and may require selective processing.

### 3.3 NumFOCUS Contributor Activities Dataset

**Website:** https://zenodo.org/records/14230406

Description:

This dataset captures contributor activity across 58 NumFOCUS-supported open-source projects.

Dataset characteristics:

- Observation period: January 2022 to December 2024.
- Approximately 2.7 million actions.
- Approximately 2.28 million activities.
- JSON Lines format.
- Structured action and activity records.

Important fields:

- action
- event_id
- date
- actor
- repository
- details
- activity
- start_date
- end_date

Potential use in CogniStream:

- Analyze contributor activity timelines.
- Study software development interactions.
- Explore activity sequences.
- Compare low-level actions and aggregated activities.
- Perform time-based statistical analysis.

Limitations:

- Contributor activities are not equivalent to continuous coding sessions.
- Focus and interruption duration are not directly available.
- The full dataset is large and requires resource planning.
- It represents selected open-source communities rather than all software developers.

## 4. Dataset Comparison

| Criteria | GH Archive | Bot and Human Dataset | NumFOCUS Dataset |
|---|---|---|---|
| Data type | Raw GitHub events | High-level activities | Actions and activities |
| Format | JSON.gz | JSON | JSON Lines |
| Timestamps | Available | Available | Available |
| Human activity | Public events | Separated human records | Contributor records |
| Activity categories | Event types | 24 types | Action/activity types |
| Focus duration | Not direct | Not direct | Not direct |
| Workload measurement | Not available | Not available | Not available |
| Main use | Event analysis | Human activity analysis | Contributor pattern analysis |

## 5. Proposed Dataset Strategy

CogniStream will follow a hybrid data strategy.

### A. Public Developer Activity Data

A suitable public dataset will be used to study observable software development activities.

The NumFOCUS Contributor Activities Dataset and GitHub Bot and Human Activities Dataset are candidate sources.

The final source will be selected after inspecting sample records, file size, data schema, and practical processing requirements.

### B. Structured Activity Session Data

A separate session-level dataset will be used for features that public GitHub event logs do not directly provide.

Potential fields:

- session_id
- developer_id
- task_id
- start_time
- end_time
- focus_duration
- break_duration
- interruption_count
- context_switch_count
- task_complexity
- activity_type

If synthetic records are generated, they will be clearly labelled as synthetic and will not be presented as actual observed developer behaviour.

## 6. Data Quality Considerations

The selected datasets will be examined for:

- Missing values.
- Duplicate records.
- Invalid timestamps.
- Inconsistent activity labels.
- Incorrect data types.
- Outliers.
- Bot activity contamination.
- Time-zone consistency.

Data validation will be performed before analytical processing.

## 7. Planned Feature Engineering

Potential analytical features include:

| Feature | Description |
|---|---|
| Session Duration | Total duration of a recorded session |
| Focus Duration | Recorded uninterrupted work duration |
| Break Duration | Recorded break duration |
| Interruption Count | Number of recorded interruptions |
| Context Switch Count | Number of activity changes |
| Activity Frequency | Number of activities in a time period |
| Task Complexity | Recorded task difficulty category |
| Workload Indicator | Estimated value from defined activity features |

Features will only be calculated when their required source fields are available.

## 8. Dataset Selection Decision

The NumFOCUS dataset is a strong candidate for detailed contributor activity analysis because it contains structured action and activity records over a three-year observation period.

The GitHub Bot and Human Activities Dataset is a useful alternative for analyzing anonymized human contributor activities and distinguishing them from bot behaviour.

GH Archive provides an additional source for raw public GitHub event analysis.

**Final selection status:** Pending sample inspection and resource assessment.

No dataset will be described as downloaded, processed, or analyzed until those operations are actually completed.

## 9. References

1. GH Archive – https://www.gharchive.org/
2. Chidambaram, N., Decan, A., and Mens, T. (2023). A Dataset of Bot and Human Activities in GitHub. Zenodo. https://doi.org/10.5281/zenodo.7740521
3. Hourri, Y., Decan, A., and Mens, T. (2025). A Dataset of Contributor Activities in the NumFOCUS Open-Source Community. Zenodo. https://doi.org/10.5281/zenodo.14230406

---

**Document Status:** Dataset Research Completed  
**Next Stage:** Sample Inspection and Dataset Selection