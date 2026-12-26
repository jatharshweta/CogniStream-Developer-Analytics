# \# CogniStream – Project Requirements Document (PRD)

# 

# \## 1. Project Information

# 

# \- \*\*Project Name:\*\* CogniStream

# \- \*\*Project Title:\*\* Developer Flow-State \& Cognitive Load Analytics

# \- \*\*Domain:\*\* Data Analytics

# \- \*\*Development Level:\*\* Advanced

# \- \*\*Project Type:\*\* Data Analytics and Machine Learning

# \- \*\*Development Environment:\*\* Python and VS Code

# \- \*\*Version:\*\* 1.0

# 

# \## 2. Problem Statement

# 

# Software development involves different activities such as code contributions, pull requests, issue discussions, and reviews. Understanding developer activity patterns from raw event data can be challenging.

# 

# CogniStream addresses this challenge by collecting and analyzing publicly available developer activity records. It uses data processing, exploratory analysis, feature engineering, activity-based workload estimation, and machine learning clustering to identify different developer activity patterns.

# 

# The project explores indicators associated with flow-state and cognitive workload while recognizing that public GitHub activity data cannot directly measure actual focus or psychological cognitive load.

# 

# \## 3. Project Objectives

# 

# 1\. Collect and organize public developer activity data.

# 2\. Clean and preprocess raw activity records.

# 3\. Perform exploratory data analysis.

# 4\. Analyze developer activity patterns and event frequency.

# 5\. Generate measurable activity-based features.

# 6\. Estimate workload indicators using defined activity features.

# 7\. Apply machine learning clustering to identify developer activity profiles.

# 8\. Develop an interactive Streamlit dashboard.

# 9\. Generate analytical reports and visualizations.

# 10\. Document findings, limitations, and recommendations.

# 

# \## 4. Project Scope

# 

# \### In Scope

# 

# \- Public GitHub activity data analysis.

# \- Data cleaning and preprocessing.

# \- Exploratory Data Analysis (EDA).

# \- Statistical analysis.

# \- Feature engineering.

# \- Activity-based flow-state indicator exploration.

# \- Activity-based workload estimation.

# \- K-Means clustering.

# \- Model evaluation using silhouette scores.

# \- Interactive Streamlit dashboard development.

# \- Data visualization and report generation.

# \- Automated testing and documentation.

# 

# \### Out of Scope

# 

# \- Direct measurement of brain activity.

# \- Medical or psychological diagnosis.

# \- Employee surveillance.

# \- Claims of measuring actual mental states.

# \- Direct measurement of uninterrupted focus duration without suitable source data.

# \- Guaranteed productivity predictions.

# 

# \## 5. Functional Requirements

# 

# | ID | Requirement | Status |

# |---|---|---|

# | FR01 | Import public developer activity datasets. | Completed |

# | FR02 | Validate and clean collected data. | Completed |

# | FR03 | Generate developer-level activity features. | Completed |

# | FR04 | Analyze recorded activity patterns and event frequency. | Completed |

# | FR05 | Generate activity-based workload indicators. | Completed |

# | FR06 | Identify patterns using exploratory and statistical analysis. | Completed |

# | FR07 | Apply K-Means clustering and evaluate configurations. | Completed |

# | FR08 | Display KPIs and visualizations through a dashboard. | Completed |

# | FR09 | Allow users to explore dashboard analytics. | Implemented |

# | FR10 | Generate downloadable analytical reports. | Implemented |

# 

# \*\*Note:\*\* Direct calculation of focus duration, break duration, actual interruptions, and task complexity is not part of the current implementation because the selected dataset does not provide the necessary information.

# 

# \## 6. Non-Functional Requirements

# 

# \- \*\*Performance:\*\* Process the collected dataset efficiently.

# \- \*\*Reliability:\*\* Maintain consistent data processing and calculations.

# \- \*\*Usability:\*\* Provide a simple and interactive dashboard.

# \- \*\*Maintainability:\*\* Use modular and reusable Python code.

# \- \*\*Scalability:\*\* Allow future integration of larger datasets.

# \- \*\*Data Quality:\*\* Validate missing values, duplicates, and invalid records.

# \- \*\*Privacy:\*\* Use publicly available activity data responsibly.

# \- \*\*Reproducibility:\*\* Maintain project files, dependencies, and processing steps.

# 

# \## 7. Technology Stack

# 

# | Component | Technology |

# |---|---|

# | Programming Language | Python |

# | Data Processing | Pandas, NumPy |

# | Visualization | Matplotlib, Seaborn, Plotly |

# | Machine Learning | Scikit-learn |

# | Statistical Analysis | SciPy |

# | Dashboard | Streamlit |

# | Development | VS Code, Jupyter Notebook |

# | Version Control | Git and GitHub |

# | Testing | Pytest |

# | Data Storage | JSON, JSONL, CSV |

# 

# \## 8. Project Modules

# 

# 1\. \*\*Data Collection:\*\* Collect public GitHub activity records.

# 2\. \*\*Data Preprocessing:\*\* Standardize and validate activity data.

# 3\. \*\*Exploratory Data Analysis:\*\* Examine activity distributions and trends.

# 4\. \*\*Feature Engineering:\*\* Generate developer-level activity indicators.

# 5\. \*\*Flow-State Analytics:\*\* Explore observable activity patterns associated with focused work.

# 6\. \*\*Cognitive Workload Estimation:\*\* Calculate activity-based estimated workload scores.

# 7\. \*\*Machine Learning Analysis:\*\* Apply K-Means clustering to identify activity profiles.

# 8\. \*\*Dashboard Development:\*\* Present interactive analytical results using Streamlit.

# 9\. \*\*Testing and Validation:\*\* Validate data outputs and project components using automated tests.

# 10\. \*\*Documentation and Reporting:\*\* Maintain project documentation and analytical reports.

# 

# \## 9. Expected Outcomes

# 

# \- A structured public developer activity dataset.

# \- A reproducible data processing pipeline.

# \- Exploratory data analysis and visualizations.

# \- Developer-level activity indicators.

# \- Activity-based estimated workload scores.

# \- Four exploratory developer activity profiles from K-Means clustering.

# \- An interactive multi-page Streamlit dashboard.

# \- Downloadable analytical reports.

# \- Automated test coverage for key project outputs.

# \- Documented findings and methodological limitations.

# 

# \## 10. Methodological Limitations

# 

# CogniStream uses observable GitHub activity patterns to generate activity-based analytical indicators.

# 

# The estimated workload score is a proxy derived from available activity features. It is not a direct measurement of actual cognitive workload, concentration, or psychological state.

# 

# Public GitHub events do not represent every developer activity. The current dataset is a small sample, and the resulting analytical patterns should not be generalized to the entire developer population.

# 

# Direct focus duration, break duration, interruption count, and task complexity require additional suitable data sources and are not claimed as measured by the current implementation.

# 

# \## 11. Current Development Status

# 

# \*\*Current Stage:\*\* Core Analytics, Machine Learning, Dashboard, Testing, and Documentation Implemented.

# 

# \### Completed Work

# 

# \- Public GitHub activity sample collection.

# \- Data cleaning and preprocessing pipeline.

# \- Developer activity feature engineering.

# \- Exploratory data analysis and visualizations.

# \- Activity-based workload score generation.

# \- K-Means clustering and silhouette score comparison.

# \- Multi-page Streamlit dashboard.

# \- Downloadable reports and analytical outputs.

# \- Automated tests with 8 passing test cases.

# \- Project README and technical documentation.

# 

# \### Future Improvements

# 

# \- Integrate larger and more diverse public developer datasets.

# \- Improve bot and human activity classification.

# \- Add more robust model validation.

# \- Expand automated tests for analytical logic.

# \- Explore suitable session-level data for direct focus and interruption analysis.

# \- Improve dashboard design and analytical reporting.

# 

# \---

# 

# \*\*Document Status:\*\* Updated – Requirements and Implementation Status  

# \*\*Project Version:\*\* 1.0

