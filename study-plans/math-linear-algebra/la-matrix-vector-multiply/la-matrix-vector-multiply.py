import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    """
    Returns the matrix-vector product as a float64 array.
    """
    A = np.asarray(A)
    x = np.asarray(x)
    A_t=A.T
    m, n = A.shape
    y = np.zeros(m)
    for col, i in zip(A_t, range(n)):
        #print(col*x[i])
        y = y + col*x[i]
        #print(y)
    return y
    #return y
        
    pass