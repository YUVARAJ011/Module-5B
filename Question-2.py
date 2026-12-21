import numpy as np

x = np.array([3, 5, 1, 7, 4])
y = np.array([2, 5, 6, 4, 4])
print("Array x:", x)
print("Array y:", y)
print("x > y:", x > y)
print("x == y:", x == y)
indices = np.where(x >= y)
print("Indices where x >= y:", indices[0])
