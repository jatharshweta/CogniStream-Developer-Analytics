# CogniStream – Research Analysis

## 1. Introduction

Developer activity patterns are influenced by several factors, including task complexity, interruptions, context switching, workload, and working habits.

CogniStream explores observable software development activities to identify patterns associated with focused work and activity-based workload indicators.

This research provides the theoretical foundation for selecting analytical features, designing the data processing pipeline, and developing the project methodology.

The current implementation uses public GitHub activity records. These records provide evidence of recorded development-related activities but do not directly measure a developer's psychological state.

## 2. Research Areas

### 2.1 Developer Flow-State

Flow-state refers to a condition of deep concentration in which an individual remains highly engaged with a task.

Research commonly discusses factors such as:

- Continuous concentration.
- Clear task goals.
- Immediate feedback.
- Balance between challenge and skill.
- Reduced interruptions.

For CogniStream, flow-related patterns are explored through observable developer activity indicators.

Examples include:

- Distribution of recorded activities over time.
- Activity consistency.
- Time gaps between recorded events.
- Patterns of development-related activities.

**Implementation limitation:** The current GitHub activity dataset does not provide actual uninterrupted focus duration, break duration, or psychological flow-state measurements. Therefore, CogniStream explores flow-related activity patterns rather than directly detecting a person's flow state.

### 2.2 Interruptions

Interruptions occur when an individual temporarily stops or changes an ongoing activity.

Examples may include:

- Notifications and messages.
- Meetings.
- Unexpected requests.
- Switching to unrelated tasks.
- Other external distractions.

Research on software development work fragmentation highlights the importance of studying interruptions and activity switching.

**Project relevance:** CogniStream uses recorded GitHub events to explore activity patterns. The current dataset does not identify actual interruptions or measure their duration.

### 2.3 Context Switching

Context switching refers to moving from one task or activity to another.

Examples include:

- Coding to documentation.
- Debugging to code review.
- Development to communication.
- Switching between different development tasks.

Frequent context switching may fragment working sessions, although not every task switch is necessarily harmful.

**Project relevance:** CogniStream analyzes recorded activity categories such as push events, pull requests, issues, and reviews. These categories help explore activity diversity but cannot independently establish actual task switching between work contexts.

### 2.4 Cognitive Workload

Cognitive workload represents the mental effort required to perform a task.

In software development, workload may be influenced by:

- Task complexity.
- Programming and debugging effort.
- Time pressure.
- Interruptions.
- Continuous working duration.

Direct cognitive workload measurement may require questionnaires, physiological sensors, or other specialized methods.

CogniStream uses observable developer activity features to calculate an estimated workload indicator. This score is an analytical proxy and does not directly measure actual mental effort.

## 3. Research Findings

The following published studies provide the research background for CogniStream.

### Study 1: Work Fragmentation in Software Development

Researchers: Heider Sanchez, Romain Robbes, and Victor M. Gonzalez.

Year: 2015.

The study investigated work fragmentation using developer interaction traces and examined its relationship with software development activities.

**Project relevance:** Provides background for studying activity fragmentation and recorded developer interactions.

### Study 2: The Work Life of Developers

Researchers: André N. Meyer and colleagues.

Year: 2017.

The research examined developer activities, task switches, and perceived productivity.

**Project relevance:** Provides motivation for analyzing different developer activity patterns and activity switching.

### Study 3: Measuring the Cognitive Load of Software Developers

Publication: Information and Software Technology.

Year: 2021.

This systematic mapping study reviewed research approaches used to measure cognitive load in software engineering.

**Project relevance:** Helps explain the challenges and limitations of estimating cognitive workload using activity data alone.

### Study 4: Breaking the Flow

Researchers: Yimeng Ma, Yu Huang, and Kevin Leach.

Year: 2024.

The study investigated interruptions during software engineering activities, including code writing, comprehension, and review.

**Project relevance:** Provides research context for understanding interruption-related challenges in software development.

### Study 5: Examining Software Developers' Cognitive Load During Daily Activities with Wearables

Year: 2025.

This exploratory study examined physiological signals during software development activities and compared findings with NASA-TLX questionnaire responses.

**Project relevance:** Demonstrates the use of multiple measurement approaches in cognitive workload research and highlights the limitations of activity-only estimates.

## 4. Analytical Indicators

The research identified several potential analytical indicators. Their implementation status in CogniStream is shown below.

| Indicator | Description | Current Status |
|---|---|---|
| Total Activities | Total recorded developer activities | Implemented |
| Activity Frequency | Number of activities in a period | Implemented |
| Push Events | Recorded push activity count | Implemented |
| Pull Request Events | Recorded pull request count | Implemented |
| Issue Events | Recorded issue activity count | Implemented |
| Review Events | Recorded review activity count | Implemented |
| Active Hours | Distinct hours containing recorded activity | Implemented |
| Activity Intensity | Derived activity-level feature | Implemented |
| Activity Consistency | Derived activity distribution feature | Implemented |
| Estimated Workload Score | Activity-based estimated indicator | Implemented |
| Focus Duration | Actual uninterrupted work duration | Not available in current dataset |
| Break Duration | Actual break duration | Not available in current dataset |
| Interruption Count | Actual recorded interruptions | Not available in current dataset |
| Task Complexity | Recorded task difficulty | Not available in current dataset |

## 5. Research Methodology and Implementation

CogniStream follows a structured data analytics methodology.

### Stage 1: Dataset Research and Selection

- Investigated public GitHub activity data sources.
- Compared GH Archive, GitHub Bot and Human Activities Dataset, and NumFOCUS Contributor Activities Dataset.
- Selected a practical public GitHub activity sample associated with `pandas-dev/pandas` for the current implementation.

### Stage 2: Data Collection and Preprocessing

- Collected 99 public GitHub event records.
- Standardized records into a JSONL format.
- Validated missing values and duplicate records.
- Generated processed developer activity data.

### Stage 3: Exploratory Data Analysis

- Examined developer activity distributions.
- Analyzed event categories.
- Generated visualizations and analytical reports.
- Explored activity trends within the collected sample.

### Stage 4: Feature Engineering

Generated developer-level features such as:

- Total activities.
- Push, pull request, issue, and review event counts.
- Active hours.
- Activity intensity.
- Activity consistency.
- Estimated workload score.

### Stage 5: Machine Learning Analysis

- Applied K-Means clustering.
- Compared cluster configurations from K = 2 to K = 5.
- Evaluated configurations using silhouette scores.
- Selected K = 4 as the best configuration among those tested, with a silhouette score of 0.6623.
- Identified four exploratory developer activity profiles.

### Stage 6: Dashboard Development

Developed a multi-page Streamlit dashboard to present:

- Project overview.
- Flow-state-related activity analytics.
- Cognitive workload indicators.
- Developer activity profiles.
- Analytical reports and exports.

### Stage 7: Testing and Documentation

- Created automated tests using Pytest.
- Executed the project test suite.
- Verified eight test cases successfully.
- Prepared project documentation and README.

## 6. Research Gap and Project Opportunity

Research on developer productivity and cognitive workload uses different approaches, including surveys, interaction logs, and physiological measurements.

Public activity logs provide useful information about recorded development-related events, but they do not capture every aspect of a developer's work.

CogniStream addresses this analytical opportunity by combining:

- Public developer activity data processing.
- Exploratory data analysis.
- Activity-based workload estimation.
- Machine learning-based activity grouping.
- Interactive visualization.
- Transparent documentation of methodological limitations.

The project emphasizes explainable activity-based indicators rather than claiming direct measurement of psychological states.

## 7. Limitations

1. Public GitHub activity records do not represent every developer activity.
2. Private repository activities are not included.
3. Event timestamps do not reveal complete work-session duration.
4. Actual focus and break durations are unavailable.
5. Actual interruptions and task complexity are not directly measured.
6. Activity-based workload scores are estimates, not psychological measurements.
7. The current dataset contains only 99 records and 33 unique developers.
8. The sample is concentrated within a limited observation period.
9. The clustering results are exploratory and may change with larger datasets.
10. Findings should not be generalized to the entire developer population.

## 8. Research Conclusion

The reviewed research highlights the importance of developer activity patterns, work fragmentation, context switching, and cognitive workload in software engineering.

CogniStream translates these research areas into a practical data analytics workflow using public GitHub activity records.

The current implementation includes data preprocessing, exploratory analysis, feature engineering, activity-based workload estimation, K-Means clustering, interactive dashboard development, and automated testing.

The project provides an exploratory foundation for understanding observable developer activity patterns. Larger and more diverse datasets, along with suitable session-level or cognitive workload measurements, would be required for more comprehensive research.

## 9. References

1. Sanchez, H., Robbes, R., and Gonzalez, V. M. (2015). *An Empirical Study of Work Fragmentation in Software Evolution Tasks.* IEEE SANER.  
   https://doi.org/10.1109/SANER.2015.7081835

2. Meyer, A. N. et al. (2017). *The Work Life of Developers: Activities, Switches and Perceived Productivity.* IEEE Transactions on Software Engineering.  
   https://doi.org/10.1109/TSE.2017.2698306

3. *Measuring the Cognitive Load of Software Developers: An Extended Systematic Mapping Study.* (2021). Information and Software Technology.  
   https://doi.org/10.1016/j.infsof.2021.106563

4. Ma, Y., Huang, Y., and Leach, K. (2024). *Breaking the Flow: A Study of Interruptions During Software Engineering Activities.* ICSE.  
   https://doi.org/10.1145/3597503.3639079

5. Uhlig, A. et al. (2025). *Examining Software Developers' Cognitive Load During Daily Activities with Wearables.* Student Conference Proceedings.  
   https://doi.org/10.18416/SCP.2025.1936

---

**Document Status:** Updated – Research Analysis and Implementation Mapping  
**Project:** CogniStream – Developer Flow-State & Cognitive Load Analytics