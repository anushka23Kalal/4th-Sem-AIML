import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)
print(a * b)

# Statistical operation
arr = np.array([10, 20, 30, 40])
print(arr.mean())
print(arr.max())
print(arr.min())
print(arr.sum())

# Matrix mmultiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(np.dot(A, B))