import numpy as np

def svd(A: list) -> dict:
    matrix = np.asarray(A, dtype=np.float64)
    U, s, Vt = np.linalg.svd(matrix, full_matrices=False)
    for index in range(s.size):
        pivot = int(np.argmax(np.abs(U[:, index])))
        if U[pivot, index] < 0:
            U[:, index] *= -1
            Vt[index, :] *= -1
    return {"U": U.astype(np.float64), "s": s.astype(np.float64), "Vt": Vt.astype(np.float64)}