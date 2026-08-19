import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv(r"C:\Users\abhid\Downloads\archive (1).zip")
print(df.head())
customers_df=df[['Gender','Age','Annual Income (k$)','Spending Score (1-100)']]
print(customers_df.head())
threshold=50
high_spenders=customers_df[customers_df['Spending Score (1-100)']<threshold]
print(high_spenders.head())
plt.figure(figsize=(8,5))
plt.scatter(customers_df['Annual Income (k$)'],customers_df['Spending Score (1-100)'])
plt.title("ANNUAL INCOME VS SPENDING SCORE")
plt.xlabel("ANNUAL INCOME(k$)")
plt.ylabel("SPENDING SCORE")
plt.show()
high_spenders.to_csv("high_spenders.csv",index=False)