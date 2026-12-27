\# CogniStream – Final Project Validation Summary



\*\*Date:\*\* 27 December 2026  

\*\*Project:\*\* CogniStream: Developer Flow-State \& Cognitive Load Analytics  

\*\*Domain:\*\* Data Analytics



\## 1. Project Overview



CogniStream analyzes public GitHub developer activity data to identify activity patterns and estimate activity-based workload indicators. It includes data preprocessing, exploratory data analysis, developer clustering, and an interactive Streamlit dashboard.



\## 2. Dataset Validation



\- Source: Public GitHub events from `pandas-dev/pandas`.

\- Original events: 99

\- Cleaned events: 99

\- Removed records: 0

\- Duplicate records: 0

\- Unique developers: 33

\- Developer-day records: 36



\*\*Limitation:\*\* This is a small, short-period sample and may not represent developer activity in general.



\## 3. Data Processing Pipeline



The pipeline is implemented in `src/pipeline.py`.



It performs:

1\. Data loading

2\. Data cleaning and validation

3\. Feature extraction

4\. Developer activity aggregation

5\. Workload indicator calculation

6\. Processed dataset generation



The latest pipeline execution completed successfully.



\## 4. Machine Learning – Developer Clustering



K-Means clustering was evaluated for different cluster counts.



| Clusters (K) | Silhouette Score |

|---|---:|

| 2 | 0.6604 |

| 3 | 0.6547 |

| 4 | 0.6623 |

| 5 | 0.6594 |



K=4 achieved the highest score among the tested configurations.



The resulting activity profiles were:



\- Low Activity: 28 developers

\- High Activity: 3 developers

\- Moderate Activity: 1 developer

\- Very High Activity: 1 developer



\*\*Limitation:\*\* The sample is small and the cluster distribution is imbalanced. Results are exploratory and require validation using larger datasets.



\## 5. Dashboard Validation



The Streamlit dashboard is implemented in `dashboard/app.py`.



It includes:

\- Overview

\- Flow State Analytics

\- Cognitive Workload

\- Developer Insights

\- Reports \& Export



Dashboard pages and available data-download features were manually checked.



\## 6. Testing



Automated tests were executed using pytest.



\*\*Latest result: 8 tests passed.\*\*



Command:



```powershell

.\\venv\\Scripts\\python.exe -m pytest tests -v

```



The tests cover selected pipeline and clustering data checks. They do not establish model generalization or psychological validity.



\## 7. Methodological Limitations



\- GitHub activity is an observable activity proxy, not a direct measure of productivity.

\- Actual mental cognitive load is not measured.

\- Focus duration, break duration, and task complexity are not directly available.

\- Activity-based workload indicators should not be interpreted as clinical or psychological measurements.

\- Larger and more diverse datasets are needed for stronger conclusions.



\## 8. Reproducibility



Run the pipeline:



```powershell

.\\venv\\Scripts\\python.exe -c "from src.pipeline import run\_pipeline; run\_pipeline('real\_github\_activities.jsonl')"

```



Run automated tests:



```powershell

.\\venv\\Scripts\\python.exe -m pytest tests -v

```



Launch the dashboard:



```powershell

.\\venv\\Scripts\\python.exe -m streamlit run dashboard\\app.py

```



\## 9. Future Improvements



\- Collect a larger and more diverse GitHub activity dataset.

\- Improve bot and automated-event filtering.

\- Add more comprehensive pipeline and model tests.

\- Validate clustering on additional datasets.

\- Incorporate session-level information where available.



\## 10. Conclusion



CogniStream currently provides a working data analytics pipeline, exploratory visualizations, K-Means developer activity profiles, automated tests, and a multi-page interactive dashboard. The project establishes a reproducible foundation for further investigation of observable developer activity patterns while documenting the limitations of the available data.

