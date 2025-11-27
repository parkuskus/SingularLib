# Singular Value Decomposition (SVD) from scratch
# Mengikuti "Cara 1" dari slide: SVD via A^T @ A
import numpy as np
from app.services.eigen_utils import lanczos_eigen


def right_singular_vectors(A):
    """
    Menghitung right singular vectors dari matriks A.
    Right singular vectors adalah eigenvectors dari A^T @ A yang berkoresponden dengan
    eigenvalues tidak nol, dinormalisasi dan diurutkan descending.

    Input:
        A: numpy array (m x n) - matriks input
    Output:
        V: numpy array (n x n) - matriks dengan kolom-kolom adalah right singular vectors (normalized)
        Vt: numpy array (n x n) - transpose dari V (V^T)
        eigenvalues: numpy array (k,) - eigenvalues tidak nol dari A^T @ A
        k: int - rank dari A (banyaknya eigenvalues tidak nol)
    """
    m, n = A.shape
    tol = 1e-10

    # Hitung A^T @ A (matriks n x n, symmetric)
    At = A.T
    AtA = At @ A

    # Untuk full SVD, gunakan lanczos dengan k=n untuk mendapatkan semua eigenvalues/eigenvectors
    # Lanczos akan otomatis menggunakan QR iteration jika k >= n
    k_max = n
    eigenVal, eigenVec = lanczos_eigen(AtA, k=k_max, max_iter=1000, tol=1e-8)

    # Pastikan kita punya n eigenvalues (jika kurang, tambahkan zeros)
    if len(eigenVal) < n:
        remaining = n - len(eigenVal)
        eigenVal = np.concatenate([eigenVal, np.zeros(remaining)])
        eigenVec_extended = np.zeros((n, remaining))
        eigenVec = np.hstack([eigenVec, eigenVec_extended])

    # Filter eigenvalues yang tidak nol (atau > tolerance)
    nonzero_mask = eigenVal > tol
    k = np.sum(nonzero_mask)

    eigenvalues_nonzero = eigenVal[nonzero_mask]
    eigenvectors_nonzero = eigenVec[:, nonzero_mask]

    # Sort berdasarkan eigenvalues (descending) - eigenvalues terbesar dulu
    idx = np.argsort(eigenvalues_nonzero)[::-1]
    eigenvalues_nonzero = eigenvalues_nonzero[idx]
    eigenvectors_nonzero = eigenvectors_nonzero[:, idx]
    # Normalisasi setiap eigenvector: v_i = v_i / ||v_i||
    # Pastikan tanda konsisten: elemen pertama yang bukan nol harus positif
    for i in range(k):
        v = eigenvectors_nonzero[:, i]
        norm = np.linalg.norm(v)
        if norm > tol:
            v = v / norm
            # Pastikan elemen pertama yang bukan nol positif (untuk konsistensi tanda)
            for j in range(len(v)):
                if abs(v[j]) > tol:
                    if v[j] < 0:
                        v = -v
                    break
            eigenvectors_nonzero[:, i] = v

    # Bentuk matriks V dengan kolom-kolom adalah v₁, v₂, ..., vₖ (normalized)
    # V adalah right singular vectors (eigenvectors dari A^T @ A)
    V = np.zeros((n, n))
    V[:, :k] = eigenvectors_nonzero

    # Jika k < n, perluas basis untuk membentuk basis ortonormal untuk R^n
    # Gunakan modified Gram-Schmidt untuk stabilitas numerik yang lebih baik
    if k < n:
        remaining = n - k
        # Gunakan vektor basis standar sebagai starting point
        for j in range(remaining):
            # Mulai dengan vektor basis standar
            v = np.zeros(n)
            v[k + j] = 1.0
            # Orthogonalize terhadap kolom-kolom V yang sudah ada
            for i in range(k + j):
                v = v - np.dot(V[:, i], v) * V[:, i]
            norm = np.linalg.norm(v)
            if norm > tol:
                V[:, k + j] = v / norm
            else:
                # Jika vektor menjadi terlalu kecil, gunakan vektor random
                v = np.random.randn(n)
                for i in range(k + j):
                    v = v - np.dot(V[:, i], v) * V[:, i]
                norm = np.linalg.norm(v)
                if norm > tol:
                    V[:, k + j] = v / norm

    # Transpose V untuk mendapatkan V^T
    Vt = V.T

    return V, Vt, eigenvalues_nonzero, k


def left_singular_vectors(A, V, eigenvalues):
    """
    Menghitung left singular vectors dari matriks A menggunakan right singular vectors.
    Menggunakan formula: u_i = (Av_i) / ||Av_i|| = (1/σ_i) * A @ v_i

    Input:
        A: numpy array (m x n) - matriks input
        V: numpy array (n x n) - right singular vectors (dari right_singular_vectors)
        eigenvalues: numpy array (k,) - eigenvalues tidak nol dari A^T @ A
    Output:
        U: numpy array (m x m) - matriks dengan kolom-kolom adalah left singular vectors (normalized)
        Ut: numpy array (m x m) - transpose dari U (U^T)
        k: int - rank dari A (banyaknya eigenvalues tidak nol)
    """
    m, n = A.shape
    tol = 1e-10

    # Hitung singular values dari eigenvalues: σ_i = sqrt(λ_i)
    Sigma = np.sqrt(np.maximum(eigenvalues, 0))
    k = len(Sigma)

    # Bentuk matriks U dengan kolom-kolom adalah u₁, u₂, ..., uₖ
    U = np.zeros((m, m))

    # Hitung left singular vectors menggunakan formula: u_i = (1/σ_i) * A @ v_i
    # Catatan: ||Av_i|| = σ_i, jadi u_i = Av_i / σ_i sudah normalized
    for i in range(k):
        v_i = V[:, i]  # Right singular vector ke-i
        sigma_i = Sigma[i]  # Singular value ke-i

        if sigma_i > tol:
            # u_i = (1/σ_i) * A @ v_i
            # Karena ||Av_i|| = σ_i, hasilnya sudah normalized
            Av_i = A @ v_i
            u_i = Av_i / sigma_i

            # Normalisasi ulang untuk memastikan (menghindari error numerik)
            norm = np.linalg.norm(u_i)
            if norm > tol:
                u_i = u_i / norm
            else:
                # Fallback: normalisasi langsung dari Av_i
                norm_av = np.linalg.norm(Av_i)
                if norm_av > tol:
                    u_i = Av_i / norm_av
                else:
                    u_i = np.zeros(m)

            # Pastikan tanda konsisten: elemen pertama yang bukan nol positif
            for j in range(len(u_i)):
                if abs(u_i[j]) > tol:
                    if u_i[j] < 0:
                        u_i = -u_i
                        # Jika flip u_i, juga flip v_i untuk menjaga A = U Σ V^T
                        V[:, i] = -V[:, i]
                    break
        else:
            u_i = np.zeros(m)

        U[:, i] = u_i

    # Jika k < m, perluas basis untuk membentuk basis ortonormal untuk R^m
    # Gunakan modified Gram-Schmidt untuk stabilitas numerik yang lebih baik
    if k < m:
        remaining = m - k
        for j in range(remaining):
            # Mulai dengan vektor basis standar
            v = np.zeros(m)
            v[k + j] = 1.0
            # Orthogonalize terhadap kolom-kolom U yang sudah ada
            for i in range(k + j):
                v = v - np.dot(U[:, i], v) * U[:, i]
            norm = np.linalg.norm(v)
            if norm > tol:
                U[:, k + j] = v / norm
            else:
                # Jika vektor menjadi terlalu kecil, gunakan vektor random
                v = np.random.randn(m)
                for i in range(k + j):
                    v = v - np.dot(U[:, i], v) * U[:, i]
                norm = np.linalg.norm(v)
                if norm > tol:
                    U[:, k + j] = v / norm

    # Transpose U untuk mendapatkan U^T
    Ut = U.T

    return U, Ut, k


def sigma_vector(eigenvalues, m, n):
    """
    Menghitung singular values dari eigenvalues.
    Singular values adalah akar pangkat dua dari eigenvalues tidak nol dari A^T @ A,
    diurutkan dari besar ke kecil.

    Input:
        eigenvalues: numpy array (k,) - eigenvalues tidak nol dari A^T @ A
        m: int - jumlah baris matriks asli
        n: int - jumlah kolom matriks asli
    Output:
        Sigma: numpy array (min(m,n),) - singular values (diurutkan descending, termasuk zeros)
        Sigma_matrix: numpy array (m x n) - matriks diagonal dengan singular values (sama dimensi dengan A)
    """
    # Hitung singular values: σ_i = sqrt(λ_i)
    # eigenvalues sudah diurutkan descending dari right_singular_vectors
    Sigma_nonzero = np.sqrt(np.maximum(eigenvalues, 0))
    k = len(Sigma_nonzero)

    # Bentuk matriks diagonal Sigma_matrix (m x n) - sama dimensi dengan matriks awal
    Sigma_matrix = np.zeros((m, n))
    min_dim = min(m, n)

    # Isi singular values pada diagonal
    for i in range(min(k, min_dim)):
        Sigma_matrix[i, i] = Sigma_nonzero[i]

    # Buat array Sigma dengan panjang min(m,n) untuk konsistensi
    Sigma = np.zeros(min_dim)
    for i in range(min(k, min_dim)):
        Sigma[i] = Sigma_nonzero[i]

    return Sigma, Sigma_matrix
