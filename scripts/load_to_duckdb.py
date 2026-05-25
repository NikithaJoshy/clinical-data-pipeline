import duckdb
import pandas as pd

df = pd.read_csv("data/cleaned/cleaned_diabetic_data.csv")

conn = duckdb.connect("data/clinical_pipeline.duckdb")

conn.execute("CREATE OR REPLACE TABLE diabetic_readmissions AS SELECT * FROM df")

print("Data loaded into DuckDB successfully.")

result = conn.execute("""
    SELECT readmitted, COUNT(*) AS patient_count
    FROM diabetic_readmissions
    GROUP BY readmitted
""").fetchdf()

print(result)

conn.close()