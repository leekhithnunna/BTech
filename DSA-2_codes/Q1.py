# Create a matrix 6 x 4. find the no.of zero elements and non-zero elements in sparce matrix
import numpy as np

matrix = np.random.randint(0, 2, size=(6, 4))
print("Original Matrix:")
print(matrix)

num_zeros = np.count_nonzero(matrix == 0)
num_non_zeros = np.count_nonzero(matrix)

print("Number of zero elements in the matrix:", num_zeros)
print("Number of non-zero elements in the matrix:", num_non_zeros)
