import streamlit as st
import duckdb
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


st.set_page_config(
    page_title="Clinical Readmission Analytics",
    layout="wide"
)

st.title("Clinical Readmission Analytics Dashboard")
st.write("Healthcare ETL, SQL analytics, and ML model for hospital readmission analysis.")


# -------------------------
# Connect to DuckDB
# -------------------------
conn = duckdb.connect("data/clinical_pipeline.duckdb", read_only=True)


# -------------------------
# Readmission Counts
# -------------------------
readmissions = conn.execute("""
SELECT readmitted, COUNT(*) AS patient_count
FROM diabetic_readmissions
GROUP BY readmitted
ORDER BY patient_count DESC
""").fetchdf()

st.subheader("Readmission Counts")
st.bar_chart(readmissions.set_index("readmitted"))


# -------------------------
# Average Hospital Stay by Age
# -------------------------
avg_stay = conn.execute("""
SELECT age, AVG(time_in_hospital) AS avg_stay
FROM diabetic_readmissions
GROUP BY age
ORDER BY age
""").fetchdf()

st.subheader("Average Hospital Stay by Age")
st.line_chart(avg_stay.set_index("age"))


# -------------------------
# Top Medical Specialties
# -------------------------
specialties = conn.execute("""
SELECT medical_specialty, COUNT(*) AS total_patients
FROM diabetic_readmissions
GROUP BY medical_specialty
ORDER BY total_patients DESC
LIMIT 10
""").fetchdf()

st.subheader("Top Medical Specialties")
st.dataframe(specialties, width="stretch")

# -------------------------
# ML Model Performance
# -------------------------
st.subheader("ML Model Performance")

try:
    df = pd.read_csv("data/cleaned/cleaned_diabetic_data.csv")

    ml_df = df[[
        "time_in_hospital",
        "num_lab_procedures",
        "num_medications",
        "number_diagnoses",
        "gender",
        "age",
        "readmitted"
    ]].copy()

    label_encoder = LabelEncoder()

    ml_df["gender"] = label_encoder.fit_transform(ml_df["gender"])
    ml_df["age"] = label_encoder.fit_transform(ml_df["age"])
    ml_df["readmitted"] = label_encoder.fit_transform(ml_df["readmitted"])

    X = ml_df.drop("readmitted", axis=1)
    y = ml_df["readmitted"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    st.metric("Logistic Regression Accuracy", f"{accuracy:.2%}")

except Exception as e:
    st.error(f"ML section failed: {e}")


conn.close()