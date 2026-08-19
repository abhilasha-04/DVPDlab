import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv(r"C:\Users\abhid\Downloads\archive.zip")
print(df.head())
score_df=df[['gender','math score','reading score','writing score']]
print(score_df.head())
threshold=50
filtered_student=score_df[score_df['math score']<threshold]
print(filtered_student.head())
plt.figure(figsize=(8,5))
plt.hist(score_df['math score'],bins=10,edgecolor='black')
plt.title("DISTRIBUTION OF MATHS SCORE")
plt.xlabel("MATHS SCORE")
plt.ylabel("NO. OF STUDENTS")
plt.show()