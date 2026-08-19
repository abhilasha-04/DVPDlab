import pandas as pd
import numpy as np
df = pd.read_csv(r"C:\Users\abhid\Downloads\archive.zip")
print("First 5 records:")
print(df.head())
print("\nLast 5 records:")
print(df.tail())
print("\nNumber of rows and columns:")
print(df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nData types:")
print(df.dtypes)
print("\nStatistical information:")
print(df.describe())
print("\nMissing values in each column:")
print(df.isnull().sum())
print("Number of duplicate records:")
print(df.duplicated().sum())
categorical_columns = [
    "gender",
    "race/ethnicity",
    "parental level of education",
    "lunch",
    "test preparation course"
]

for column in categorical_columns:
    print("\n", column)
    print(df[column].unique())
score_columns = [
    "math score",
    "reading score",
    "writing score"
]

for column in score_columns:
    print("\n", column)
    print("Data type:", df[column].dtype)
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())
    print("Missing values:", df[column].isnull().sum())
for column in score_columns:
    print("\nChecking:", column)

    numeric_values = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    invalid_values = numeric_values.isnull().sum()

    print("Invalid values:", invalid_values)
df = df.drop_duplicates()

print("Number of rows after removing duplicates:")
print(len(df))
score_columns = [
    "math score",
    "reading score",
    "writing score"
]

for column in score_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

    df[column] = df[column].fillna(
        df[column].median()
    )
for column in score_columns:
    if df[column].isnull().sum() > 0:
        df[column] = df[column].fillna(
            df[column].median()
        )
for column in score_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

print(df[score_columns].dtypes)
df["gender"] = (
    df["gender"]
    .astype(str)
    .str.strip()
    .str.lower()
)

print("Gender values after cleaning:")
print(df["gender"].unique())
df["race/ethnicity"] = (
    df["race/ethnicity"]
    .astype(str)
    .str.strip()
    .str.lower()
)

print("Race/ethnicity values:")
print(df["race/ethnicity"].unique())
print("City column exists:", "City" in df.columns)
print("Cleaned dataset:")
print(df)
print("Missing values:")
print(df.isnull().sum())
print("\nDuplicate records:")
print(df.duplicated().sum())
print("\nData types:")
print(df.dtypes)
print("\nCategorical values:")

for column in categorical_columns:
    print("\n" + column)
    print(df[column].unique())
df.to_csv(
    "student_data_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully as 'student_data_cleaned.csv'")