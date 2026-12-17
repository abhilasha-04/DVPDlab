import numpy as np
p1 = np.array(list(map(float, input("Enter first point: ").split())))
p2 = np.array(list(map(float, input("Enter second point: ").split())))
n = int(input("enter no of data points "))
data = []
for i in range(n):
    point = list(map(float, input("Enter point: ").split()))
    data.append(point)
data = np.array(data)
cov = np.cov(data.T)
inv_cov = np.linalg.pinv(cov)
diff = p1 - p2
distance = np.sqrt(diff.T @ inv_cov @ diff)
print("Mahalanobis Distance:", distance)
