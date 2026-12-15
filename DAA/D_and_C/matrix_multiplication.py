import numpy as np

def matrix_brute(A, B):
    return np.dot(A, B)

def split(matrix):
    n = matrix.shape[0]
    mid = n // 2
    return matrix[:mid, :mid], matrix[:mid, mid:], matrix[mid:, :mid], matrix[mid:, mid:]

def add_matrix(A, B):
    return A + B

def strassen(A, B):
    A, B = np.array(A), np.array(B)
    row_A, col_A = A.shape
    row_B, col_B = B.shape

    if row_A == 2 and col_A == 2 and row_B == 2 and col_B == 2:
        return matrix_brute(A, B)

    a, b, c, d = split(A)
    e, f, g, h = split(B)

    ae = strassen(a, e)
    bg = strassen(b, g)
    af = strassen(a, f)
    bh = strassen(b, h)
    ce = strassen(c, e)
    dg = strassen(d, g)
    cf = strassen(c, f)
    dh = strassen(d, h)

    c11 = add_matrix(ae, bg)
    c12 = add_matrix(af, bh)
    c21 = add_matrix(ce, dg)
    c22 = add_matrix(cf, dh)

    top = np.hstack((c11, c12))
    bottom = np.hstack((c21, c22))

    return np.vstack((top, bottom))

A = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12],
              [13, 14, 15, 16]])

B = np.array([[16, 15, 14, 13],
              [12, 11, 10, 9],
              [8, 7, 6, 5],
              [4, 3, 2, 1]])

result = strassen(A, B)
print(result)
