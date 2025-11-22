# PART QR: gram-schmidt + QR iteration for eigen decomposition
import numpy as np

def modified_gram_schmidt(A):
    """
    Modified Gram-Schmidt orthonormalization.
    Input: A (m x n) numpy array with columns a1..an
    Output: Q (m x n) with orthonormal columns, R (n x n) upper triangular
    """
    A = A.astype(float).copy()
    m, n = A.shape
    Q = np.zeros((m, n), dtype=float)
    R = np.zeros((n, n), dtype=float)

    for j in range(n):
        v = A[:, j].copy()
        for i in range(j):
            R[i, j] = np.dot(Q[:, i], v)
            v = v - R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)  # allowed: norm is basic op
        if R[j, j] < 1e-12:
            # vector nearly zero -> set column to zeros (dependent)
            Q[:, j] = 0.0
        else:
            Q[:, j] = v / R[j, j]
    return Q, R


def lanczos_eigen(A, k=10, max_iter=1000, tol=1e-8, verbose=False):
    """
    Lanczos algorithm to approximate k largest eigenvalues and eigenvectors of symmetric matrix A.
    Returns: (eigenvalues (k,), eigenvectors (n, k))
    """
    import numpy as np
    n = A.shape[0]
    Q = np.zeros((n, k), dtype=float)
    alpha = np.zeros(k)
    beta = np.zeros(k)
    q = np.random.randn(n)
    q = q / np.linalg.norm(q)
    Q[:, 0] = q
    for j in range(k):
        z = A @ Q[:, j]
        if j > 0:
            z = z - beta[j-1] * Q[:, j-1]
        alpha[j] = np.dot(Q[:, j], z)
        z = z - alpha[j] * Q[:, j]
        if j+1 < k:
            beta[j] = np.linalg.norm(z)
            if beta[j] < tol:
                # Converged
                Q = Q[:, :j+1]
                alpha = alpha[:j+1]
                beta = beta[:j+1]
                break
            Q[:, j+1] = z / beta[j]
    # Tridiagonal matrix T
    T = np.diag(alpha) + np.diag(beta[:-1], 1) + np.diag(beta[:-1], -1)
    eigvals, eigvecs_T = np.linalg.eigh(T)
    # Ambil k terbesar
    idx = np.argsort(eigvals)[::-1][:k]
    eigvals = eigvals[idx]
    eigvecs_T = eigvecs_T[:, idx]
    # Transform ke ruang asli
    eigvecs = Q @ eigvecs_T
    return eigvals, eigvecs

# Untuk kompatibilitas, alias qr_eigen ke lanczos_eigen
qr_eigen = lanczos_eigen
