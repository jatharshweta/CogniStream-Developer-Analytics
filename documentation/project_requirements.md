# CogniStream – Project Requirements Document (PRD)

## 1. Project Information

- **Project Name:** CogniStream
- **Project Title:** Developer Flow-State & Cognitive Load Analytics
- **Domain:** Data Analytics
- **Development Level:** Advanced
- **Project Type:** Data Analytics and Machine Learning
- **Development Environment:** Python and VS Code
- **Version:** 1.0

## 2. Problem Statement

Software developers frequently work on complex tasks that require continuous concentration and problem-solving. Interruptions, frequent task switching, long working sessions, and excessive workload may affect their productivity and work efficiency.

However, understanding these patterns using raw developer activity data can be challenging.

CogniStream aims to analyze developer activity patterns and identify indicators associated with focused work sessions, interruptions, context switching, and estimated workload.

## 3. Project Objectives

1. Collect and organize developer activity data.
2. Clean and preprocess raw datasets.
3. Analyze developer focus sessions and working patterns.
4. Identify interruptions and context-switching behaviour.
5. Estimate workload indicators using measurable activity features.
6. Explore patterns associated with productive flow states.
7. Apply machine learning techniques to identify developer activity groups.
8. Develop an interactive dashboard for data visualization.
9. Generate actionable insights and recommendations.

## 4. Project Scope

### In Scope

- Developer activity data analysis.
- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Statistical analysis.
- Feature engineering.
- Flow-state indicator analysis.
- Activity-based workload estimation.
- Machine learning clustering.
- Interactive dashboard development.
- Reports and analytical insights.

### Out of Scope

- Direct measurement of brain activity.
- Medical or psychological diagnosis.
- Employee surveillance.
- Claims of measuring actual mental states.
- Guaranteed productivity predictions.

## 5. Functional Requirements

| ID | Requirement |
|---|---|
| FR01 | Import developer activity datasets. |
| FR02 | Validate and clean collected data. |
| FR03 | Calculate focus and break durations. |
| FR04 | Analyze interruptions and context switches. |
| FR05 | Generate activity-based workload indicators. |
| FR06 | Identify patterns using analytical methods. |
| FR07 | Apply machine learning clustering. |
| FR08 | Display KPIs and visualizations. |
| FR09 | Allow users to filter and explore data. |
| FR10 | Generate analytical reports. |

## 6. Non-Functional Requirements

- **Performance:** Process datasets efficiently.
- **Reliability:** Maintain accurate and consistent calculations.
- **Usability:** Provide a simple and interactive dashboard.
- **Maintainability:** Use modular and reusable Python code.
- **Scalability:** Support additional activity records and features.
- **Data Quality:** Handle missing values, duplicates, and invalid records.
- **Privacy:** Use appropriately sourced or anonymized data.

## 7. Proposed Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn |
| Statistical Analysis | SciPy |
| Dashboard | Streamlit |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git and GitHub |

## 8. Proposed Project Modules

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis
4. Feature Engineering
5. Flow-State Analytics
6. Cognitive Load Estimation
7. Machine Learning Analysis
8. Dashboard Development
9. Testing and Validation
10. Documentation and Reporting

## 9. Expected Outcomes

- A structured and validated developer activity dataset.
- Meaningful exploratory data analysis.
- Measurable focus and interruption indicators.
- Activity-based workload estimates.
- Machine learning-based activity pattern groups.
- An interactive Streamlit analytics dashboard.
- Documented findings and recommendations.

## 10. Methodological Limitation

CogniStream estimates workload using observable activity patterns and explicitly defined analytical features. These estimates are proxies for workload indicators and do not directly measure a developer's actual cognitive state, brain activity, or medical condition.

## 11. Development Status

**Current Stage:** Initial Project Requirements Documentation

Further development will include dataset research, data collection, preprocessing, analysis, model development, dashboard implementation, and testing.