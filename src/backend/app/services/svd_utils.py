# Singular Value Decomposition (SVD) from scratch
# Mengikuti "Cara 1" dari slide: SVD via A^T @ A
import numpy as np
from .eigen_utils import lanczos_eigen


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


def compute_pca_from_images(X, k, max_iter=1000, tol=1e-8):
    """
    Menghitung PCA dari matriks gambar yang sudah dinormalisasi menggunakan SVD.
    Sesuai dengan instruksi:
    - C = (1/N) * X * X^T (covariance matrix)
    - Eigenvectors dari C adalah columns dari U dari SVD: X = U Σ V^T
    - Uk = [u1 u2 ... uk] - top k eigenvectors
    
    Implementasi efisien untuk D >> N:
    - Hitung X^T @ X (N × N) terlebih dahulu (lebih efisien daripada X @ X^T untuk D >> N)
    - Gunakan Lanczos untuk mendapatkan top k eigenvalues/eigenvectors dari X^T @ X
    - Hitung top k columns dari U menggunakan: u_i = (1/σ_i) * X @ v_i
    
    Input:
        X: numpy array (D × N) - matriks gambar yang sudah dinormalisasi
           - D = jumlah piksel per gambar (misalnya 64×64 = 4096)
           - N = jumlah gambar
           - Setiap kolom adalah vektor piksel satu gambar yang sudah dinormalisasi
        k: int - jumlah principal components yang diinginkan (k <= min(D, N))
        max_iter: int - maksimum iterasi untuk Lanczos/QR
        tol: float - tolerance untuk konvergensi
    Output:
        Uk: numpy array (D × k) - matriks dengan kolom-kolom adalah top k eigenvectors
            (principal components) sesuai Equation (9)
        eigenvalues: numpy array (k,) - eigenvalues dari covariance matrix C
                     (eigenvalues dari X @ X^T, diurutkan descending)
        singular_values: numpy array (k,) - singular values (σ_1, σ_2, ..., σ_k)
    """
    D, N = X.shape
    
    if k > min(D, N):
        k = min(D, N)
        print(f"Warning: k reduced to {k} (max possible)")
    
    if k <= 0:
        raise ValueError("k must be positive")
    
    print(f"Computing PCA for image matrix X: shape ({D}, {N})")
    print(f"  - Requested k = {k} principal components")
    
    # Untuk efisiensi: jika D >> N, hitung X^T @ X (N × N) terlebih dahulu
    # Ini lebih efisien daripada menghitung X @ X^T (D × D) untuk D >> N
    print("  - Computing X^T @ X (N × N) for efficiency...")
    XtX = X.T @ X  # Shape: (N × N)
    
    # Hitung top k eigenvalues dan eigenvectors dari X^T @ X menggunakan Lanczos
    # Eigenvalues dari X^T @ X = eigenvalues dari X @ X^T (sama)
    print(f"  - Computing top {k} eigenvalues/eigenvectors via Lanczos...")
    eigenvals_XtX, eigenvecs_V = lanczos_eigen(XtX, k=k, max_iter=max_iter, tol=tol)
    
    # Eigenvalues sudah diurutkan descending dari lanczos_eigen
    # Eigenvectors V adalah right singular vectors (columns of V)
    
    # Hitung singular values: σ_i = sqrt(λ_i)
    singular_values = np.sqrt(np.maximum(eigenvals_XtX, 0))  # Shape: (k,)
    
    # Hitung top k left singular vectors (columns of U) yang merupakan
    # eigenvectors dari X @ X^T (principal components)
    # Formula: u_i = (1/σ_i) * X @ v_i
    print(f"  - Computing top {k} left singular vectors (principal components)...")
    Uk = np.zeros((D, k), dtype=X.dtype)
    tol_svd = 1e-10
    
    for i in range(k):
        v_i = eigenvecs_V[:, i]  # Right singular vector ke-i (shape: N,)
        sigma_i = singular_values[i]  # Singular value ke-i
        
        if sigma_i > tol_svd:
            # u_i = (1/σ_i) * X @ v_i
            # X shape: (D, N), v_i shape: (N,)
            # Result: (D,)
            Xv_i = X @ v_i  # Shape: (D,)
            u_i = Xv_i / sigma_i
            
            # Normalisasi untuk memastikan ||u_i|| = 1
            norm = np.linalg.norm(u_i)
            if norm > tol_svd:
                u_i = u_i / norm
            else:
                # Fallback: normalisasi langsung dari Xv_i
                norm_Xv = np.linalg.norm(Xv_i)
                if norm_Xv > tol_svd:
                    u_i = Xv_i / norm_Xv
                else:
                    u_i = np.zeros(D)
            
            # Pastikan tanda konsisten: elemen pertama yang bukan nol positif
            for j in range(len(u_i)):
                if abs(u_i[j]) > tol_svd:
                    if u_i[j] < 0:
                        u_i = -u_i
                    break
        else:
            u_i = np.zeros(D)
        
        Uk[:, i] = u_i
    
    # Eigenvalues dari covariance matrix C = (1/N) * X @ X^T
    # Eigenvalues dari X @ X^T = eigenvalues dari X^T @ X (sama)
    # Untuk covariance matrix, eigenvalues = eigenvals_XtX / N
    # Tapi untuk PCA, kita bisa gunakan eigenvals_XtX langsung
    # (scaling 1/N tidak mengubah eigenvectors, hanya eigenvalues)
    eigenvalues_cov = eigenvals_XtX  # Bisa juga dibagi N jika perlu: eigenvals_XtX / N
    
    print(f"  ✓ Uk matrix shape: ({Uk.shape[0]}, {Uk.shape[1]})")
    print(f"  ✓ Top singular value: {singular_values[0]:.6f}")
    print(f"  ✓ Bottom singular value: {singular_values[-1]:.6f}")
    
    return Uk, eigenvalues_cov, singular_values


def compute_image_similarity(query_vector, Uk, dataset_coefficients):
    """
    Menghitung similaritas antara query image dan semua gambar di dataset menggunakan PCA.
    Sesuai dengan instruksi:
    - Equation (13): c_q = U_k^T x_q' - project query image ke PCA space
    - Equation (14): d_i = ||c_q - c_i||_2 - Euclidean distance antara coefficient vectors
    
    Input:
        query_vector: numpy array (D,) - vektor query image yang sudah dinormalisasi
                      (x_q' setelah dikurangi mean)
        Uk: numpy array (D × k) - matriks principal components
        dataset_coefficients: numpy array (k × N) - coefficient vectors untuk semua gambar di dataset
                              (C = U_k^T @ X, dimana X adalah normalized image matrix)
    Output:
        distances: numpy array (N,) - Euclidean distances untuk setiap gambar di dataset
                  (semakin kecil, semakin similar)
        similarities: numpy array (N,) - Similarity scores (1 / (1 + distance)) untuk interpretasi
    """
    # Equation (13): c_q = U_k^T x_q'
    # Uk shape: (D, k), query_vector shape: (D,)
    # Result: (k,)
    c_q = Uk.T @ query_vector  # Shape: (k,)
    
    # Equation (14): d_i = ||c_q - c_i||_2 untuk setiap gambar i
    # dataset_coefficients shape: (k, N) - setiap kolom adalah c_i
    # c_q shape: (k,)
    # Compute: ||c_q - c_i||_2 untuk setiap i
    # Broadcasting: (k, 1) - (k, N) = (k, N), lalu compute norm per kolom
    diff = c_q.reshape(-1, 1) - dataset_coefficients  # Shape: (k, N)
    distances = np.linalg.norm(diff, axis=0)  # Shape: (N,)
    
    # Convert distance ke similarity score (optional, untuk interpretasi)
    # Similarity = 1 / (1 + distance), semakin besar semakin similar
    similarities = 1.0 / (1.0 + distances)
    
    return distances, similarities


def compute_dataset_coefficients(X, Uk):
    """
    Menghitung coefficient vectors untuk semua gambar di dataset.
    C = U_k^T @ X, dimana setiap kolom adalah coefficient vector c_i untuk gambar ke-i.
    
    Input:
        X: numpy array (D × N) - normalized image matrix
        Uk: numpy array (D × k) - principal components matrix
    Output:
        C: numpy array (k × N) - coefficient matrix, setiap kolom adalah c_i
    """
    # C = U_k^T @ X
    # Uk^T shape: (k, D), X shape: (D, N)
    # Result: (k, N)
    C = Uk.T @ X
    return C