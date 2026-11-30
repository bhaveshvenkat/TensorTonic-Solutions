import numpy as np

def solve_linear_system(A: list, b: list) -> np.ndarray:
    matrix = np.asarray(A, dtype=np.float64)
    vector = np.asarray(b, dtype=np.float64)
    return np.asarray(np.linalg.solve(matrix, vector), dtype=np.float64)