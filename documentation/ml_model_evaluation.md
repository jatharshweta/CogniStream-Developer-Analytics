\# CogniStream – Machine Learning Model Evaluation



\*\*Project:\*\* CogniStream: Developer Flow-State \& Cognitive Load Analytics  

\*\*Date:\*\* 29 December 2026  

\*\*Algorithm:\*\* K-Means Clustering  

\*\*Learning Type:\*\* Unsupervised Machine Learning



\## 1. Introduction



Machine Learning is used in CogniStream to identify patterns in observable GitHub developer activity data.



The project applies K-Means clustering to group developers based on selected activity features. The purpose is to explore similarities and differences in recorded developer activity.



\## 2. Model Input Features



The clustering process uses numerical developer activity features, including:



\- Total Activities

\- Push Events

\- Pull Request Events

\- Issue Events

\- Review Events

\- Active Hours

\- Activity Intensity

\- Activity Consistency



These features represent recorded GitHub activity rather than direct measurements of productivity or mental workload.



\## 3. Data Preparation



Before clustering, the following preparation steps are performed:



1\. Select relevant numerical features.

2\. Apply log transformation where appropriate.

3\. Standardize numerical features using StandardScaler.

4\. Pass the prepared feature matrix to the K-Means algorithm.



Standardization helps bring features with different numerical scales into a comparable range.



\## 4. K-Means Clustering



K-Means is an unsupervised learning algorithm that groups similar data points into clusters.



The model was evaluated using the following cluster counts:



| K Value | Silhouette Score |

|---|---:|

| 2 | 0.6604 |

| 3 | 0.6547 |

| 4 | 0.6623 |

| 5 | 0.6594 |



K=4 achieved the highest Silhouette Score among the tested configurations.



\## 5. Final Cluster Results



The selected K=4 configuration produced the following activity profiles:



| Activity Profile | Developer Count |

|---|---:|

| Low Activity | 28 |

| High Activity | 3 |

| Moderate Activity | 1 |

| Very High Activity | 1 |

| \*\*Total\*\* | \*\*33\*\* |



The clusters describe patterns within the available sample. They are not universal classifications of developers.



\## 6. Model Evaluation



The Silhouette Score was used to compare clustering configurations.



A higher Silhouette Score generally indicates better separation and cohesion of clusters.



The score of 0.6623 for K=4 was the highest among the four tested configurations.



However, this result alone does not prove that the model will perform equally well on other datasets.



\## 7. Model Limitations



\- The dataset contains only 33 unique developers.

\- The activity sample covers a limited observation period.

\- The cluster distribution is highly imbalanced.

\- Automated or bot activity may influence recorded patterns.

\- Clustering results depend on the selected features and preprocessing.

\- The model does not directly measure mental cognitive load, focus, stress, or actual productivity.



\## 8. Possible Improvements



Future improvements may include:



1\. Collecting more GitHub activity data across multiple repositories.

2\. Extending the observation period.

3\. Improving automated-event and bot filtering.

4\. Comparing K-Means with other clustering algorithms.

5\. Testing model stability on additional datasets.

6\. Evaluating different feature combinations.



\## 9. Conclusion



The K-Means clustering implementation provides an exploratory way to identify groups of developers with similar recorded GitHub activity patterns.



Among the tested configurations, K=4 achieved the highest Silhouette Score of 0.6623. The results provide a starting point for further analysis, while the small and imbalanced dataset highlights the need for additional validation.

