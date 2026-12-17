import numpy as np
X = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([2, 4, 6, 8, 10], dtype=float)
w = 0.0
b = 0.0
learning_rate = 0.01
epochs = 100
for epoch in range(epochs):
    indices = np.random.permutation(len(X))
    for i in indices:
        x = X[i]
        y= y[i]
        y_pred = w * x + b
        error = y_pred - y
        dw = 2 * error * x
        db = 2 * error
        w = w - learning_rate * dw
        b = b - learning_rate * db
print("Final weight:", w)
print("Final bias:", b)
x_test = 6
prediction = w * x_test + b
print("Prediction for x = 6:", prediction)