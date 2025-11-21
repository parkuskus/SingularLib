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

def qr_eigen(A, max_iter=1000, tol=1e-8, verbose=False):
    """
    QR iteration to compute eigenvalues and eigenvectors for a real square matrix A.
    Assumes A is symmetric (for stability & speed), but will work in general.
    Returns: (eigenvalues (n,), eigenvectors (n,n))
    We use modified Gram-Schmidt for QR at each step and accumulate Q.
    """
    assert A.shape[0] == A.shape[1], "A must be square"
    n = A.shape[0]
    Ak = A.astype(float).copy()
    Q_total = np.eye(n, dtype=float)

    for k in range(max_iter):
        # Decompose Ak = Q R
        Qk, Rk = modified_gram_schmidt(Ak)
        # Form next Ak
        Ak1 = Rk @ Qk
        Q_total = Q_total @ Qk  # accumulate eigenvector transforms

        # convergence: check off-diagonal norm
        off_diag = Ak1 - np.diag(np.diag(Ak1))
        err = np.linalg.norm(off_diag, ord='fro')
        if verbose and (k % 10 == 0 or err < tol):
            print(f"[qr_eigen] iter={k}, off-diag-frob={err:.3e}")
        Ak = Ak1
        if err < tol:
            break

    eigenvalues = np.diag(Ak).copy()
    eigenvectors = Q_total.copy()
    # Sort descending by absolute eigenvalue (for symmetric positive-def matrices)
    idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[idx]
    eigenvectors = eigenvectors[:, idx]
    return eigenvalues, eigenvectors
