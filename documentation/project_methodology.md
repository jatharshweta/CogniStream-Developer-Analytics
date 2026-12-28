\# CogniStream – Project Methodology



\*\*Project Title:\*\* CogniStream: Developer Flow-State \& Cognitive Load Analytics  

\*\*Domain:\*\* Data Analytics  

\*\*Date:\*\* 28 December 2026



\## 1. Introduction



CogniStream is a data analytics project designed to analyze observable developer activity patterns using public GitHub event data. It uses Python, data analysis techniques, machine learning, and interactive visualizations to explore developer activity and activity-based workload indicators.



\## 2. Data Collection



Public GitHub event data was collected for exploratory analysis.



The selected dataset contains:

\- 99 public GitHub events.

\- 33 unique developers.

\- Multiple event categories, including push, pull request, issue, and review activities.



The collected data is stored in JSON format and converted into a standardized JSONL structure for processing.



\## 3. Data Preprocessing



Python and Pandas are used to prepare the dataset.



The preprocessing workflow includes:

1\. Loading raw GitHub event records.

2\. Checking the structure and required fields.

3\. Handling missing and duplicate records.

4\. Converting events into a standardized activity format.

5\. Preparing developer-level activity records.



The latest dataset validation identified 99 records, with no removed or duplicate records.



\## 4. Feature Engineering



Relevant developer activity features are prepared for analysis.



The features include:

\- Total Activities

\- Push Events

\- Pull Request Events

\- Issue Events

\- Review Events

\- Active Hours

\- Activity Intensity

\- Activity Consistency



These features describe observable GitHub activity patterns.



\## 5. Exploratory Data Analysis



Exploratory Data Analysis (EDA) is performed to understand the dataset.



The analysis includes:

\- Distribution of GitHub event types.

\- Daily developer activity trends.

\- Top developers based on recorded activity.

\- Activity-based workload indicators.



Matplotlib, Seaborn, and Plotly are used for visualization.



\## 6. Machine Learning Methodology



The project uses Unsupervised Machine Learning through the K-Means clustering algorithm.



\### Steps



1\. Select relevant numerical activity features.

2\. Apply log transformation where appropriate.

3\. Standardize the features using StandardScaler.

4\. Train K-Means models with different cluster counts.

5\. Compare clustering results using the Silhouette Score.

6\. Select the best-performing configuration among the tested values.



\### Model Evaluation



The tested configurations were K=2, K=3, K=4, and K=5.



K=4 achieved the highest Silhouette Score of 0.6623 among the tested configurations.



The final exploratory clustering produced four activity profiles:

\- Low Activity

\- Moderate Activity

\- High Activity

\- Very High Activity



The resulting clusters are based on the available sample and should not be treated as universal developer categories.



\## 7. Dashboard Development



An interactive dashboard was developed using Streamlit.



The dashboard provides:

\- Overview of developer activity.

\- Flow State Analytics.

\- Cognitive Workload indicators.

\- Developer Insights.

\- Reports and data export.



The dashboard allows users to explore activity information through tables, visualizations, and downloadable reports.



\## 8. Testing and Validation



Pytest is used for automated testing.



The latest test execution completed with eight passing tests.



Pipeline execution and dashboard features were also checked during project validation.



\## 9. Tools and Technologies



| Technology | Purpose |

|---|---|

| Python | Programming |

| Pandas | Data processing |

| NumPy | Numerical operations |

| Matplotlib | Data visualization |

| Seaborn | Statistical visualization |

| Plotly | Interactive charts |

| Scikit-learn | Machine learning |

| Streamlit | Dashboard |

| Pytest | Automated testing |

| Git and GitHub | Version control |



\## 10. Limitations



\- The dataset is a small sample of public GitHub events.

\- Recorded activity does not represent all developer work.

\- Actual mental cognitive load is not directly measured.

\- Focus duration, breaks, and task complexity are not directly available.

\- Clustering results require validation using larger and more diverse datasets.



\## 11. Conclusion



CogniStream combines data collection, preprocessing, exploratory analysis, machine learning, and dashboard development into one analytics workflow. It provides an exploratory view of developer activity patterns and activity-based workload indicators while documenting the limitations of the available data.



\## 12. Future Scope



\- Expand the dataset with more repositories and longer observation periods.

\- Improve bot and automated-event filtering.

\- Add more comprehensive testing.

\- Validate clustering on additional datasets.

\- Explore additional developer activity indicators.

