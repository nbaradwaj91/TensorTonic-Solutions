import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    A = np.asarray(A)
    n = A.shape[0]
    tr_A = 0.0
    for i in range(n):
        tr_A += A[i, i]
    return tr_A 
    pass