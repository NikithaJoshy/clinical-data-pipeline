import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/diabetic_data.csv")

# Preview data
print(df.head())

# Show columns and missing values
print(df.info())

# Remove duplicate rows
df = df.drop_duplicates()

# Replace ? with NaN
df = df.replace("?", pd.NA)

# Drop columns with too many missing values
df = df.drop(columns=["weight", "payer_code"])

# Standardize column names
df.columns = df.columns.str.lower()

# Save cleaned dataset
df.to_csv("data/cleaned/cleaned_diabetic_data.csv", index=False)

print("Cleaned dataset saved successfully.")