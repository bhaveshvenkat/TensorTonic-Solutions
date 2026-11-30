import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    matrix = np.asarray(A, dtype=np.float64)
    gram = matrix.T @ matrix
    coefficients = np.linalg.solve(gram, matrix.T)
    return np.asarray(matrix @ coefficients, dtype=np.float64)