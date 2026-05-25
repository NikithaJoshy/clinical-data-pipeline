# Clinical Data Pipeline for Hospital Readmission Analytics

## Overview

This project is an end-to-end healthcare data engineering and analytics pipeline built using Python, DuckDB, SQL, Streamlit, and machine learning.

The system processes hospital readmission data, performs ETL cleaning and validation, stores data in a DuckDB database, generates SQL-based analytics, and visualizes patient outcome trends through an interactive Streamlit dashboard.

A logistic regression model is also included to predict hospital readmission outcomes.

---

## Features

- ETL pipeline for healthcare datasets
- Data cleaning and preprocessing
- DuckDB database integration
- SQL analytics queries
- Interactive Streamlit dashboard
- Machine learning prediction model
- Healthcare readmission analysis

---

## Tech Stack

- Python
- Pandas
- DuckDB
- SQL
- Streamlit
- Scikit-learn
- VS Code

---

## Project Architecture

```text
Raw CSV Dataset
       ↓
Python ETL Cleaning
       ↓
Cleaned Dataset
       ↓
DuckDB Database
       ↓
SQL Analytics
       ↓
Streamlit Dashboard
       ↓
Machine Learning Prediction
```

---

## Folder Structure

```text
clinical-data-pipeline/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   ├── cleaned/
│   └── clinical_pipeline.duckdb
├── ml/
│   └── train_model.py
├── scripts/
│   ├── clean_data.py
│   └── load_to_duckdb.py
├── screenshots/
├── sql/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Dataset

Dataset used:
- Diabetes 130-US Hospitals Dataset (1999–2008)

Source:
- Kaggle Healthcare Dataset

---

## SQL Analytics

Example analyses performed:
- Readmission counts
- Average hospital stay by age
- Top medical specialties
- Patient outcome trends
- Readmission analysis by demographics

---

## Dashboard Features

- Readmission count visualization
- Average hospital stay analysis
- Medical specialty trends
- Interactive healthcare analytics
- Logistic regression model accuracy display

---

## Machine Learning

A logistic regression model was trained to predict patient readmission outcomes using:
- time in hospital
- lab procedures
- medication counts
- diagnosis counts
- demographic features

Model workflow:
1. Data preprocessing
2. Label encoding
3. Train/test split
4. Logistic regression training
5. Accuracy evaluation

---

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run dashboard:

```bash
streamlit run dashboard/app.py
```

---

## Future Improvements

- Add PostgreSQL integration
- Add Apache Airflow orchestration
- Deploy dashboard to cloud platform
- Add advanced ML models
- Expand healthcare analytics

---

## Author

Nikitha Joshy

