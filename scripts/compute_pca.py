"""Compute PCA and build Uk matrix from normalized image matrix.

Usage:
    python scripts/compute_pca.py [--k K]

This script:
1. Loads the normalized image matrix X from image_matrix.npy
2. Computes PCA using SVD to get top k eigenvectors
3. Builds Uk matrix (Equation 9): Uk = [u1 u2 ... uk]
4. Saves Uk, eigenvalues, and singular values to disk

Output files di `src/backend/app_cache/`:
- Uk.npy              : (D, k) float32 matrix - top k principal components
- eigenvalues.npy     : (k,) float32 array - eigenvalues from covariance matrix
- singular_values.npy  : (k,) float32 array - singular values

The script is robust to being executed from repo root.
"""
from pathlib import Path
import sys
import argparse
import numpy as np

# Compute paths
HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE
if (REPO_ROOT / "src").exists() is False:
    REPO_ROOT = HERE.parent

SRC_DIR = REPO_ROOT / "src"
OUT_DIR = SRC_DIR / "backend" / "app_cache"

# ensure package import works
sys.path.insert(0, str(REPO_ROOT))

try:
    from src.backend.app.services.svd_utils import (
        compute_pca_from_images,
        compute_dataset_coefficients,
    )
except Exception as e:
    print("Failed to import functions:", e)
    raise


def main():
    parser = argparse.ArgumentParser(description="Compute PCA and build Uk matrix")
    parser.add_argument(
        "--k",
        type=int,
        default=100,
        help="Number of principal components (default: 100)",
    )
    args = parser.parse_args()

    k = args.k

    print("=" * 70)
    print("COMPUTE PCA AND BUILD Uk MATRIX")
    print("=" * 70)
    print()

    # Load normalized image matrix X
    image_matrix_path = OUT_DIR / "image_matrix.npy"
    if not image_matrix_path.exists():
        print(f"ERROR: Image matrix not found: {image_matrix_path}")
        print("Please run build_image_index.py first to create the image matrix.")
        return

    print(f"STEP 1: Loading normalized image matrix X...")
    X = np.load(image_matrix_path)
    D, N = X.shape
    print(f"  ✓ Matrix X shape: ({D}, {N})")
    print(f"  ✓ D = {D} (pixels per image)")
    print(f"  ✓ N = {N} (number of images)")
    print()

    # Verify data is normalized (mean should be close to 0)
    mean_check = np.mean(X)
    print(f"  ✓ Mean of X: {mean_check:.6f} (should be close to 0)")
    if abs(mean_check) > 0.1:
        print(f"  ⚠ Warning: Mean is not close to 0. Data may not be normalized.")
    print()

    # Compute PCA
    print(f"STEP 2: Computing PCA with k = {k} principal components...")
    print("  - Using SVD: X = U Σ V^T")
    print("  - Computing eigenvectors of covariance matrix C = (1/N) * X * X^T")
    print("  - Building Uk = [u1 u2 ... uk] (Equation 9)")
    print()

    try:
        Uk, eigenvalues, singular_values = compute_pca_from_images(
            X, k=k, max_iter=1000, tol=1e-8
        )
        print()
        print("  ✓ PCA computation completed successfully")
        print()
    except Exception as e:
        print(f"ERROR: Failed to compute PCA: {e}")
        raise

    # Verify Uk
    print("STEP 3: Verifying Uk matrix...")
    print(f"  ✓ Uk shape: ({Uk.shape[0]}, {Uk.shape[1]})")
    print(f"  ✓ Eigenvalues shape: {eigenvalues.shape}")
    print(f"  ✓ Singular values shape: {singular_values.shape}")
    
    # Check orthogonality of Uk columns
    UtU = Uk.T @ Uk
    identity_approx = np.eye(k)
    max_off_diag = np.max(np.abs(UtU - identity_approx))
    print(f"  ✓ Max off-diagonal in Uk^T @ Uk: {max_off_diag:.6e} (should be small)")
    if max_off_diag > 1e-5:
        print(f"  ⚠ Warning: Uk columns may not be perfectly orthogonal")
    print()

    # Compute coefficient matrix for all images in dataset
    print("STEP 4: Computing coefficient matrix for all images...")
    print("  - C = U_k^T @ X (Equation 13 for all images)")
    C = compute_dataset_coefficients(X, Uk)
    print(f"  ✓ Coefficient matrix C shape: ({C.shape[0]}, {C.shape[1]})")
    print(f"    - Each column is coefficient vector c_i for image i")
    print()

    # Save results
    print("STEP 5: Saving results to disk...")
    
    np.save(OUT_DIR / "Uk.npy", Uk.astype(np.float32))
    print(f"  ✓ Uk.npy: matrix ({Uk.shape[0]}, {Uk.shape[1]})")
    
    np.save(OUT_DIR / "eigenvalues.npy", eigenvalues.astype(np.float32))
    print(f"  ✓ eigenvalues.npy: array ({len(eigenvalues)},)")
    
    np.save(OUT_DIR / "singular_values.npy", singular_values.astype(np.float32))
    print(f"  ✓ singular_values.npy: array ({len(singular_values)},)")
    
    np.save(OUT_DIR / "coefficient_matrix.npy", C.astype(np.float32))
    print(f"  ✓ coefficient_matrix.npy: matrix ({C.shape[0]}, {C.shape[1]})")
    print()

    # Summary
    print("=" * 70)
    print("RINGKASAN")
    print("=" * 70)
    print(f"✓ Matrix X: shape ({D}, {N})")
    print(f"✓ Uk matrix: shape ({Uk.shape[0]}, {Uk.shape[1]})")
    print(f"  - Top {k} principal components (eigenvectors of covariance matrix)")
    print(f"  - Each column is a principal component vector")
    print(f"✓ Eigenvalues: {len(eigenvalues)} values")
    print(f"  - Largest: {eigenvalues[0]:.6f}")
    print(f"  - Smallest: {eigenvalues[-1]:.6f}")
    print(f"✓ Singular values: {len(singular_values)} values")
    print(f"  - Largest: {singular_values[0]:.6f}")
    print(f"  - Smallest: {singular_values[-1]:.6f}")
    print(f"✓ Coefficient matrix C: shape ({C.shape[0]}, {C.shape[1]})")
    print(f"  - Ready for similarity computation")
    print()
    print("PCA computation completed successfully!")
    print("Uk matrix and coefficient matrix are ready for image similarity search.")
    print("=" * 70)


if __name__ == "__main__":
    main()

