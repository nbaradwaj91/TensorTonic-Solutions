import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    """
    Returns the float64 projector onto the column space of A.
    """
    A = np.asarray(A)
    m, n = A.shape
    b = np.ones(m)
    A_t = A.T
    P = A @ np.linalg.solve(A_t @ A, A_t*b)
    #print(P, P @ P)
    return P
    pass