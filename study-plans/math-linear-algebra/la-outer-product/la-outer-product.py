import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    M = np.zeros((len(u), len(v)))
    for (i, ui) in zip(range(len(u)), u):
        for (j, vj) in zip(range(len(v)), v):
            M[i, j] = ui*vj
    return M
            
    pass