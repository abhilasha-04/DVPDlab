import numpy as np
x = np.array(list(map(float, input("Enter first point: ").split())))
y = np.array(list(map(float, input("Enter second point: ").split())))
diff = x - y
d = np.sqrt(np.sum(diff ** 2))
print("Euclidean Distance:", d)
