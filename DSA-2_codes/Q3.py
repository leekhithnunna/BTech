# Check if a square matrix is banded matrix or not
matrix = [
    [1, 2, 0, 0],
    [3, 4, 5, 0],
    [0, 6, 7, 8],
    [0, 0, 9, 10]
]
bandwidth = 1
n = len(matrix)
is_banded = True

for i in range(n):
    for j in range(n):
        if abs(i - j) > bandwidth:
            if matrix[i][j] != 0:
                is_banded = False
                break
    if not is_banded:
        break
print("Is the matrix banded?:", is_banded)
