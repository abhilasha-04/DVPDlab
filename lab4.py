import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
#1
df=pd.read_csv(r"C:\Users\abhid\Downloads\archive (4).zip")
print(df.head())
rows,columns=df.shape
print("total number of rows:",rows)
print("total number of columns:",columns)
#2
print(df.columns)
print(df.dtypes)
numerical_columns=df.select_dtypes(include=np.number).columns.tolist()
print(numerical_columns)
categorical_columns=df.select_dtypes(include='str').columns.tolist()
print(categorical_columns)
df["Date"]=pd.to_datetime(df["Date"],errors="coerce")
date_columns = df.select_dtypes(include='datetime').columns.tolist()
print(date_columns)
#3
print(df.isnull())
print(df.isnull().sum())
#4
print(df.duplicated())
print(df.duplicated().sum())
df=df.drop_duplicates()
rows,columns=df.shape
print("total number of rows:",rows)
print("total number of columns:",columns)
print(df["Product"].unique())
print(df["Product"].value_counts())
df["Product"]=df["Product"].str.strip()
#5
print(df[numerical_columns].describe())
#6
columns = ["Sales", "Profit", "Cogs"]
for column in columns:
    mean_value = df[column].mean()
    median_value = df[column].median()
    mode_value = df[column].mode().tolist()
    print("\nColumn:", column)
    print("Mean:", mean_value)
    print("Median:", median_value)
    print("Mode:", mode_value)
#7
print(df["Sales"].mean())
print(df["Sales"].median())
print(df["Sales"].mode())
print(df["Sales"].min())
print(df["Sales"].max())
print(df["Sales"].max() - df["Sales"].min())
df["Sales"].var()
df["Sales"].std()
q1=df["Sales"].quantile(0.25)
q3=df["Sales"].quantile(0.75)
print(q1)
print(q3)
iqr=q1-q3
print(iqr)
CV = (df["Sales"].std() / df["Sales"].mean()) * 100
print(CV)
columns = ["Sales", "Profit", "Cogs"]
for column in columns:
    print("Column:", column)
    print("Mean:", df[column].mean())
    print("Median:", df[column].median())
    print("Standard deviation:", df[column].std())
    print("Skewness:", df[column].skew())
for column in columns:
    plt.figure(figsize=(8, 5))
    plt.hist(df[column], bins=20, edgecolor="black")
    plt.title("Distribution of " + column)
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.show()
#9
market_counts = df["Market_size"].value_counts()
plt.figure(figsize=(8, 5))
plt.bar(market_counts.index, market_counts.values, edgecolor="black")
plt.title("Number of Records by Market Size")
plt.xlabel("Market Size")
plt.ylabel("Frequency")
plt.show()
print("Market Size Counts:")
print(market_counts)
#10
type_counts = df["Type"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(
    type_counts.values,
    labels=type_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Proportion of Coffee Types")
plt.show()
print("Coffee Type Counts:")
print(type_counts)
#11
import matplotlib.pyplot as plt
plt.figure(figsize=(8, 5))
plt.hist(df["Sales"], bins=20, edgecolor="black")
plt.title("Distribution of Sales")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()
print("Sales Mean:", df["Sales"].mean())
print("Sales Median:", df["Sales"].median())
print("Sales Minimum:", df["Sales"].min())
print("Sales Maximum:", df["Sales"].max())
print("Sales Standard Deviation:", df["Sales"].std())
#12
product_counts = df["Product_line"].value_counts()
product_counts = product_counts.sort_values(ascending=False)
cumulative_percentage = product_counts.cumsum() / product_counts.sum() * 100
fig, ax1 = plt.subplots(figsize=(10, 6))
ax1.bar(
    product_counts.index,
    product_counts.values,
    edgecolor="black"
)
ax1.set_xlabel("Product Line")
ax1.set_ylabel("Frequency")
ax1.set_title("Pareto Chart of Product Line")
plt.xticks(rotation=45)
ax2 = ax1.twinx()
ax2.plot(
    product_counts.index,
    cumulative_percentage.values,
    marker="o"
)
ax2.set_ylabel("Cumulative Percentage (%)")
ax2.set_ylim(0, 110)
ax2.axhline(
    80,
    linestyle="--"
)
plt.tight_layout()
plt.show()
pareto_table = pd.DataFrame({
    "Frequency": product_counts,
    "Cumulative Percentage": cumulative_percentage.round(2)
})
print("\nPareto Table:")
print(pareto_table)