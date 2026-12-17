def gradient_descent(x, y, learning_rate, iterations):
    m = 0
    b = 0
    n = len(x)
    for i in range(iterations):
        y_pred = [m * x[j] + b for j in range(n)]
        dm = (-2/n) * sum(x[j] * (y[j] - y_pred[j]) for j in range(n))
        db = (-2/n) * sum(y[j] - y_pred[j] for j in range(n))
        m = m - learning_rate * dm
        b = b - learning_rate * db
    return m, b
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]
learning_rate = 0.01
iterations = 1000
m, b = gradient_descent(x, y, learning_rate, iterations)
print("Slope:", m)
print("Intercept:", b)
x_new = 6
y_new = m * x_new + b
print("Prediction:", y_new)
