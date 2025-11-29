"""Build image index for search-by-image dengan pixel vectors.

Usage:
    python scripts/build_image_index.py

This script:
1. Memproses semua gambar sampul buku menjadi grayscale (128x128)
2. Flatten setiap gambar dengan column-major order (sesuai Equation 3)
3. Menyusun semua gambar menjadi matrix X (D × N) dimana:
   - D = 128 × 128 = 4096 (jumlah piksel per gambar)
   - N = jumlah gambar
   - Setiap kolom adalah vektor piksel satu gambar

Output files di `src/backend/app_cache/`:
- image_matrix.npy    : (D, N) float32 matrix - setiap kolom adalah satu gambar
- image_hashes.npy     : (N,) uint64 array of dHash values
- image_meta.json      : list of metadata entries

The script is robust to being executed from repo root.
"""
from pathlib import Path
import sys
import json
import numpy as np

# Compute paths
HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE
# if this file is in scripts/ under repo root, parent is repo root
# adjust REPO_ROOT if needed
if (REPO_ROOT / "src").exists() is False:
    REPO_ROOT = HERE.parent

SRC_DIR = REPO_ROOT / "src"
COVERS_DIR = SRC_DIR / "backend" / "data" / "covers"
OUT_DIR = SRC_DIR / "backend" / "app_cache"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ensure package import works
sys.path.insert(0, str(REPO_ROOT))

try:
    from src.backend.app.services.image_loader import (
        preprocess_image_from_path,
        extract_features_from_path,
    )
    from src.backend.app.services.image_processor import normalize_data
except Exception as e:
    print("Failed to import image_loader from src.backend.app.services:", e)
    raise


def iter_image_files(path: Path):
    for p in sorted(path.iterdir()):
        if not p.is_file():
            continue
        if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".bmp", ".webp"}:
            continue
        yield p


def main():
    print("=" * 70)
    print("BUILD IMAGE MATRIX - Pixel Vectors (Column-Major Flattening)")
    print("=" * 70)
    print()

    image_vectors = []  # List untuk menyimpan vektor setiap gambar
    hashes = []  # dHash untuk setiap gambar
    meta = []  # Metadata untuk setiap gambar

    if not COVERS_DIR.exists():
        print(f"ERROR: Covers directory not found: {COVERS_DIR}")
        return

    print(f"STEP 1: Memproses gambar dari {COVERS_DIR}...")
    print("  - Ukuran gambar: 64×64 pixels")
    print("  - Flattening: column-major order (sesuai Equation 3)")
    print()

    for p in iter_image_files(COVERS_DIR):
        try:
            # Preprocess gambar menjadi vektor piksel (grayscale, 64x64, column-major)
            img_vector = preprocess_image_from_path(str(p), to_gray=True)
            
            # Extract dHash untuk identifikasi cepat
            feats = extract_features_from_path(str(p))
            dh = int(feats["dhash"])
            
            # Simpan
            image_vectors.append(img_vector)
            hashes.append(dh)
            meta.append({"filename": p.name, "path": str(p), "id": p.stem})
            
        except Exception as e:
            print(f"Warning: failed to process {p}: {e}")
            continue

    if len(image_vectors) == 0:
        print("ERROR: No images processed.")
        return

    print(f"  ✓ Berhasil memproses {len(image_vectors)} gambar")
    
    # Verifikasi dimensi
    D = len(image_vectors[0])  # Dimensi vektor (harusnya 64×64 = 4096)
    N = len(image_vectors)    # Jumlah gambar
    
    print(f"  ✓ Dimensi vektor per gambar: {D} (harusnya 64×64 = 4096)")
    print(f"  ✓ Jumlah gambar: {N}")
    print()

    # Verifikasi semua gambar punya dimensi yang sama
    for i, vec in enumerate(image_vectors):
        if len(vec) != D:
            print(f"ERROR: Gambar {i} punya dimensi berbeda: {len(vec)} != {D}")
            return

    print("STEP 2: Menyusun semua gambar menjadi matrix X (D × N)...")
    print("  - Setiap kolom adalah vektor piksel satu gambar")
    print("  - X[:, i] = vektor gambar ke-i")
    print("  - Akan dinormalisasi dengan mengurangi mean ")
    print()

    # Convert image_vectors to list of lists (from numpy arrays)
    image_vectors_list = [img.tolist() for img in image_vectors]
    
    # Normalize using our custom function
    print("\nSTEP 2.5: Normalisasi data (mengurangi mean)...")
    normalized_vectors, mean_vector = normalize_data(image_vectors_list)
    
    # Convert back to numpy array for the rest of the processing
    X = np.column_stack(normalized_vectors).astype(np.float32)
    mean_vector = np.array(mean_vector, dtype=np.float32).reshape(-1, 1)  # Convert mean to column vector
    
    print(f"  ✓ Matrix X (setelah normalisasi): shape {X.shape}")
    print(f"  ✓ Mean vector shape: {mean_vector.shape}")
    print(f"  ✓ Mean of normalized data: {np.mean(X):.6f} (harusnya mendekati 0)")
    print()

    # Convert hashes ke numpy array
    image_hashes = np.array(hashes, dtype=np.uint64)

    print("STEP 3: Menyimpan hasil ke disk...")
    
    # Simpan matrix gambar
    np.save(OUT_DIR / "image_matrix.npy", X)
    print(f"  ✓ image_matrix.npy: matrix (D={X.shape[0]}, N={X.shape[1]})")
    
    # Simpan mean vector (diperlukan untuk normalisasi query image)
    np.save(OUT_DIR / "mean_vector.npy", mean_vector)
    print(f"  ✓ mean_vector.npy: mean vector (D={mean_vector.shape[0]}, 1)")
    
    # Simpan hashes
    np.save(OUT_DIR / "image_hashes.npy", image_hashes)
    print(f"  ✓ image_hashes.npy: dHash values ({N} images)")
    
    # Simpan metadata
    with open(OUT_DIR / "image_meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
    print(f"  ✓ image_meta.json: metadata untuk {N} gambar")
    print()

    print("=" * 70)
    print("RINGKASAN")
    print("=" * 70)
    print(f"✓ Total gambar: {N}")
    print(f"✓ Dimensi vektor per gambar: {D} (64×64 pixels)")
    print(f"  ✓ Matrix X: shape ({X.shape[0]}, {X.shape[1]})")
    print("  - Setiap kolom adalah vektor piksel satu gambar")
    print("  - Data sudah dinormalisasi (mean = 0)")
    print("  - Siap untuk SVD/eigen-covers computation")
    print("=" * 70)


if __name__ == '__main__':
    main()
