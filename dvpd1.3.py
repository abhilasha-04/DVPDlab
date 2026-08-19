import zipfile
import pandas as pd
import matplotlib.pyplot as plt

# Correct file path
zip_path = r"C:\Users\abhid\Downloads\archive (2).zip"

# Read CSV from ZIP
with zipfile.ZipFile(zip_path) as z:
    with z.open("student-mat.csv") as f:
        df = pd.read_csv(f)

# Remove any extra spaces from column names
df.columns = df.columns.str.strip()

# Keep required columns
columns = [
    "school",
    "sex",
    "age",
    "address",
    "studytime",
    "Dalc",
    "Walc"
]

df = df[columns]

# Filter at-risk students
at_risk = df[
    (df["Dalc"] >= 4) |
    (df["Walc"] >= 4)
]

# Display results
print("At-risk students:")
print(at_risk)

print("\nNumber of at-risk students:", len(at_risk))

# Group by gender
gender_consumption = at_risk.groupby("sex")[["Dalc", "Walc"]].mean()

print("\nAverage alcohol consumption by gender:")
print(gender_consumption)

# Create bar chart
gender_consumption.plot(kind="bar")

plt.title("Alcohol Consumption by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Consumption Level")
plt.xticks(rotation=0)
plt.legend(["Workday (Dalc)", "Weekend (Walc)"])
plt.tight_layout()
plt.show()

# Save filtered data
at_risk.to_csv("at_risk_students.csv", index=False)

print("\nFiltered data saved as 'at_risk_students.csv'")