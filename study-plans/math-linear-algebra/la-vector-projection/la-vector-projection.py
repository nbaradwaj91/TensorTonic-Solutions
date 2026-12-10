import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 projection of u onto v.
    """
    u = np.asarray(u)
    v = np.asarray(v)
    proj = (np.inner(u, v)/np.linalg.norm(v, ord = 2)**2)*v
    return proj
    pass