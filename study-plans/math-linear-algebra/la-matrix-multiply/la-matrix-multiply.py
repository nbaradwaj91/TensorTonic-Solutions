import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    """
    Returns the matrix product as a float64 array.
    """
    A = np.asarray(A)
    m, k = A.shape
    B = np.asarray(B)
    k, n = B.shape
    C = np.zeros((m, n))
    for (i, row) in zip(range(m), A):
        for (j, col) in zip(range(n), B.T):
            C[i, j] = np.inner(row, col)
    return C
    pass