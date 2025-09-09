import numpy as np

# Math operations
a = np.array([1, 2, 3, 4, 5])
print("Array:", a)
print("Squares:", np.square(a))
print("Square roots:", np.sqrt(a))
print("Log values:", np.log(a))
print()

# Matrix operations
x = np.array([[1, 2], [3, 4]])
y = np.array([[2, 0], [1, 2]])

print("Matrix X:\n", x)
print("Matrix Y:\n", y)
print("X dot Y:\n", np.dot(x, y))
print("Transpose of X:\n", x.T)
print("Inverse of X:\n", np.linalg.inv(x))
print("Determinant of X:", np.linalg.det(x))
print()

# Random values
print("Random floats:\n", np.random.rand(3, 3))
print("Random normal values:\n", np.random.randn(3, 3))
print()

# Statistics
d = np.random.randint(1, 100, 20)
print("Dataset:", d)
print("Mean:", np.mean(d))
print("Median:", np.median(d))
print("Std Dev:", np.std(d))
print("Variance:", np.var(d))
print("Min:", np.min(d))
print("Max:", np.max(d))
