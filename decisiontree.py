import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt
data = {
    'Age': [22, 25, 47, 52, 46, 56, 23, 30],
    'Salary': [20000, 25000, 50000, 60000, 45000, 70000, 22000, 35000],
    'Purchased': [0, 0, 1, 1, 1, 1, 0, 0]
}
df = pd.DataFrame(data)
X = df[['Age', 'Salary']]
y = df['Purchased']
model = DecisionTreeClassifier(criterion='entropy', random_state=0)
model.fit(X, y)
prediction = model.predict([[35, 40000]])
print("Prediction:", prediction)
print("Accuracy:", model.score(X, y))
plt.figure(figsize=(10, 6))
plot_tree(model, feature_names=['Age', 'Salary'],
          class_names=['No', 'Yes'], filled=True)
plt.show()
