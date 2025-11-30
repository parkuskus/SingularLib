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


def qr_iteration_eigen(A, max_iter=1000, tol=1e-10):
    """
    QR iteration untuk mendapatkan semua eigenvalues dan eigenvectors dari matriks symmetric A.
    Implementasi sendiri tanpa menggunakan numpy.linalg.eigh.

    Input:
        A: numpy array (n x n) - matriks symmetric
        max_iter: int - maksimum iterasi
        tol: float - tolerance untuk konvergensi
    Output:
        eigenvalues: numpy array (n,) - semua eigenvalues
        eigenvectors: numpy array (n, n) - eigenvectors sebagai kolom-kolom
    """
    n = A.shape[0]
    # Mulai dengan A
    Ak = A.copy().astype(float)
    # Akumulator untuk eigenvectors (Q_total = Q1 @ Q2 @ ... @ Qk)
    Q_total = np.eye(n, dtype=float)

    for iteration in range(max_iter):
        # QR decomposition
        Q, R = modified_gram_schmidt(Ak)
        # Update: Ak = R @ Q
        Ak = R @ Q
        # Akumulasi Q untuk eigenvectors
        Q_total = Q_total @ Q

        # Check konvergensi: off-diagonal elements kecil
        # Buat mask untuk off-diagonal
        off_diag = np.abs(Ak - np.diag(np.diag(Ak)))
        max_off_diag = np.max(off_diag)

        if max_off_diag < tol:
            break

    # Eigenvalues adalah diagonal dari Ak (setelah konvergensi)
    eigenvalues = np.diag(Ak).copy()

    # Eigenvectors adalah kolom-kolom dari Q_total
    eigenvectors = Q_total.copy()

    # Sort berdasarkan magnitude eigenvalue (descending)
    idx = np.argsort(np.abs(eigenvalues))[::-1]
    eigenvalues = eigenvalues[idx]
    eigenvectors = eigenvectors[:, idx]

    # Normalisasi eigenvectors
    for i in range(n):
        norm = np.linalg.norm(eigenvectors[:, i])
        if norm > tol:
            eigenvectors[:, i] = eigenvectors[:, i] / norm

    return eigenvalues, eigenvectors


def lanczos_eigen(A, k=10, max_iter=1000, tol=1e-8, verbose=False):
    """
    Lanczos algorithm to approximate k largest eigenvalues and eigenvectors of symmetric matrix A.
    Returns: (eigenvalues (k,), eigenvectors (n, k))
    """
    n = A.shape[0]

    # Jika k >= n, gunakan QR iteration untuk mendapatkan semua eigenvalues
    if k >= n:
        eigvals, eigvecs = qr_iteration_eigen(A, max_iter=max_iter, tol=tol)
        # Sort descending
        idx = np.argsort(eigvals)[::-1]
        eigvals = eigvals[idx]
        eigvecs = eigvecs[:, idx]
        return eigvals, eigvecs

    # Lanczos untuk k < n
    Q = np.zeros((n, k), dtype=float)
    alpha = np.zeros(k)
    beta = np.zeros(k)
    q = np.random.randn(n)
    q = q / np.linalg.norm(q)
    Q[:, 0] = q
    for j in range(k):
        z = A @ Q[:, j]
        if j > 0:
            z = z - beta[j - 1] * Q[:, j - 1]
        alpha[j] = np.dot(Q[:, j], z)
        z = z - alpha[j] * Q[:, j]
        if j + 1 < k:
            beta[j] = np.linalg.norm(z)
            if beta[j] < tol:
                # Converged
                Q = Q[:, : j + 1]
                alpha = alpha[: j + 1]
                beta = beta[: j + 1]
                break
            Q[:, j + 1] = z / beta[j]

    # Tridiagonal matrix T
    T = np.diag(alpha) + np.diag(beta[:-1], 1) + np.diag(beta[:-1], -1)

    # Gunakan QR iteration untuk eigenvalue decomposition dari T
    eigvals, eigvecs_T = qr_iteration_eigen(T, max_iter=max_iter, tol=tol)

    # Ambil k terbesar
    idx = np.argsort(eigvals)[::-1][:k]
    eigvals = eigvals[idx]
    eigvecs_T = eigvecs_T[:, idx]

    # Transform ke ruang asli
    eigvecs = Q @ eigvecs_T

    # Normalisasi eigenvectors
    for i in range(eigvecs.shape[1]):
        norm = np.linalg.norm(eigvecs[:, i])
        if norm > tol:
            eigvecs[:, i] = eigvecs[:, i] / norm

    return eigvals, eigvecs


# Untuk kompatibilitas, alias qr_eigen ke lanczos_eigen
qr_eigen = lanczos_eigen
