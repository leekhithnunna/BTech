# Implement matrix Transposition for sparce Matrix
sparse_matrix = {
    (0, 1): 3,
    (1, 0): 5,
    (2, 3): 7,
    (3, 1): 6
}
transposed_matrix = {}
for (row, col), value in sparse_matrix.items():
    transposed_matrix[(col, row)] = value

print("Original Sparse Matrix:", sparse_matrix)
print("Transposed Sparse Matrix:", transposed_matrix)
