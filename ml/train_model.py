import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# Load cleaned data
df = pd.read_csv("data/cleaned/cleaned_diabetic_data.csv")

# Keep useful columns
df = df[[
    "time_in_hospital",
    "num_lab_procedures",
    "num_medications",
    "number_diagnoses",
    "gender",
    "age",
    "readmitted"
]]

# Encode categorical columns
le = LabelEncoder()

df["gender"] = le.fit_transform(df["gender"])
df["age"] = le.fit_transform(df["age"])
df["readmitted"] = le.fit_transform(df["readmitted"])

# Features + target
X = df.drop("readmitted", axis=1)
y = df["readmitted"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Results
print(classification_report(y_test, predictions))