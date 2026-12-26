# CogniStream: Developer Flow-State & Cognitive Load Analytics

## Project Overview
CogniStream is a data analytics project designed to analyze public GitHub developer activity patterns using data processing, exploratory data analysis, machine learning, and interactive visualizations.

The project uses activity-based indicators to explore developer engagement, activity distribution, consistency, and estimated workload patterns.

## Objectives
- Collect and process public GitHub activity data.
- Clean and transform raw activity records.
- Perform Exploratory Data Analysis (EDA).
- Develop activity-based workload indicators.
- Apply K-Means clustering to identify developer activity profiles.
- Build an interactive Streamlit analytics dashboard.
- Generate reports and actionable analytical observations.

## Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Plotly
- Scikit-learn
- Streamlit
- SciPy
- Git and GitHub
- Pytest

## Project Structure
```text
CogniStream/
├── dashboard/
│   ├── app.py
│   └── pages/
├── data/
│   ├── raw/
│   └── processed/
├── documentation/
├── models/
├── notebooks/
├── reports/
├── src/
├── tests/
├── .gitignore
├── README.md
└── requirements.txt
```

## Dashboard Modules
1. Overview
2. Flow State Analytics
3. Cognitive Workload
4. Developer Insights
5. Reports & Export

## Machine Learning
K-Means clustering is used to group developers according to activity-based features.

The best configuration among the tested cluster counts (K=2 to K=5) was K=4, with a silhouette score of 0.6623 on the current dataset.

## Testing
Automated tests are implemented using Pytest.

Run tests:
```powershell
.\venv\Scripts\python.exe -m pytest tests -v
```

## Run the Dashboard
```powershell
.\venv\Scripts\python.exe -m streamlit run dashboard\app.py
```

## Run the Analytics Pipeline
```powershell
.\venv\Scripts\python.exe -c "from src.pipeline import run_pipeline; run_pipeline('real_github_activities.jsonl')"
```

## Important Limitations
- The analysis is based on a limited sample of public GitHub activity data.
- Activity metrics are proxies and do not directly measure actual developer productivity or psychological cognitive load.
- Clustering results are exploratory and may change with larger or different datasets.
- Workload scores are activity-based estimates, not medical or psychological assessments.

## Project Status
Core data processing, exploratory analysis, machine learning clustering, interactive dashboard development, and initial automated testing have been implemented.

Further validation, documentation, and final presentation work are ongoing.