# CogniStream: Developer Flow-State & Cognitive Load Analytics

## Project Overview

CogniStream is an advanced Data Analytics project that analyzes observable developer activity patterns using public GitHub event data.

The project processes developer events, performs exploratory data analysis, engineers activity-based features, estimates workload indicators, and presents insights through an interactive Streamlit dashboard.

## Project Objectives

- Collect and organize developer activity data.
- Clean, preprocess, and validate datasets.
- Perform exploratory data analysis.
- Engineer meaningful developer activity features.
- Analyze developer contribution patterns.
- Estimate activity-based workload indicators.
- Apply analytical and machine learning techniques.
- Build an interactive dashboard.
- Generate reports and recommendations.

## Dataset Overview

The current dataset contains public GitHub events collected from the pandas-dev/pandas repository.

- Raw GitHub events: 99
- Unique developers: 33
- Event types: 8
- Processed developer-day records: 36
- Total processed activities: 99
- Missing values: 0
- Duplicate records removed: 0

This is a small sample and should not be generalized to all developers or repositories.

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib, Seaborn and Plotly
- Scikit-learn and SciPy
- Streamlit
- VS Code and Jupyter Notebook
- Git and GitHub

## Project Modules

1. Dataset Collection
2. Data Cleaning and Validation
3. Exploratory Data Analysis
4. Feature Engineering
5. Flow Activity Indicators
6. Workload Estimation
7. Developer Insights
8. Interactive Dashboard
9. Reports and Data Export

## Dashboard Pages

- Overview
- Flow State Analytics
- Cognitive Workload
- Developer Insights
- Reports and Data Export

## Project Structure

    CogniStream/
    |-- data/
    |   |-- raw/
    |   |-- processed/
    |-- notebooks/
    |-- src/
    |-- dashboard/
    |   |-- pages/
    |-- models/
    |-- reports/
    |-- documentation/
    |-- tests/
    |-- .gitignore
    |-- requirements.txt
    |-- README.md

## Installation and Execution

Install dependencies:

    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt

Run the analytics pipeline:

    python -c "from src.pipeline import run_pipeline; run_pipeline('real_github_activities.jsonl')"

Launch the dashboard:

    python -m streamlit run dashboard/app.py

## Important Note

Workload scores are activity-based estimates derived from observable developer activity patterns. They are not direct measurements of brain activity, actual mental workload, or medical assessments.

## Project Status

Development in Progress

Developed as part of a Data Analytics Internship at Infotact Solutions.