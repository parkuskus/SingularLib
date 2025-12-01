# Getter untuk image_search_engine agar akses selalu konsisten
from app.services.image_processor import ImageSearchEngine, normalize_data
from app.services.image_loader import preprocess_image_from_path, extract_features_from_path
from app.services.svd_utils import compute_pca_from_images, compute_dataset_coefficients
import os
import json
import numpy as np

# Global instance (biar cuma 1x initialize)
image_search_engine: ImageSearchEngine | None = None


def _get_base_and_cache_dirs():
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    covers_dir = os.path.join(base_dir, "data", "covers")
    cache_dir = os.path.join(base_dir, "app_cache")
    os.makedirs(cache_dir, exist_ok=True)
    return covers_dir, cache_dir


def _build_image_index_if_needed():
    covers_dir, cache_dir = _get_base_and_cache_dirs()

    image_matrix_path = os.path.join(cache_dir, "image_matrix.npy")
    mean_vector_path = os.path.join(cache_dir, "mean_vector.npy")
    image_hashes_path = os.path.join(cache_dir, "image_hashes.npy")
    meta_path = os.path.join(cache_dir, "image_meta.json")

    if (
        os.path.exists(image_matrix_path)
        and os.path.exists(mean_vector_path)
        and os.path.exists(image_hashes_path)
        and os.path.exists(meta_path)
    ):
        return

    if not os.path.isdir(covers_dir):
        raise FileNotFoundError(f"Covers directory not found: {covers_dir}")

    image_vectors = []
    hashes = []
    meta = []

    for name in sorted(os.listdir(covers_dir)):
        path = os.path.join(covers_dir, name)
        if not os.path.isfile(path):
            continue
        ext = os.path.splitext(name)[1].lower()
        if ext not in {".jpg", ".jpeg", ".png", ".bmp", ".webp"}:
            continue

        img_vector = preprocess_image_from_path(path, to_gray=True)
        feats = extract_features_from_path(path)
        dh = int(feats["dhash"])

        image_vectors.append(img_vector)
        hashes.append(dh)
        meta.append({"filename": name, "path": path, "id": os.path.splitext(name)[0]})

    if not image_vectors:
        raise RuntimeError("No images processed from covers directory")

    D = len(image_vectors[0])
    for vec in image_vectors:
        if len(vec) != D:
            raise RuntimeError("Inconsistent image vector dimensions")

    image_vectors_list = [img.tolist() for img in image_vectors]
    normalized_vectors, mean_vector = normalize_data(image_vectors_list)

    X = np.column_stack(normalized_vectors).astype(np.float32)
    mean_vector_arr = np.array(mean_vector, dtype=np.float32).reshape(-1, 1)

    image_hashes = np.array(hashes, dtype=np.uint64)

    np.save(image_matrix_path, X)
    np.save(mean_vector_path, mean_vector_arr)
    np.save(image_hashes_path, image_hashes)
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)


def _compute_pca_if_needed(k: int = 100):
    _, cache_dir = _get_base_and_cache_dirs()

    uk_path = os.path.join(cache_dir, "Uk.npy")
    coeff_path = os.path.join(cache_dir, "coefficient_matrix.npy")

    if os.path.exists(uk_path) and os.path.exists(coeff_path):
        return

    image_matrix_path = os.path.join(cache_dir, "image_matrix.npy")
    if not os.path.exists(image_matrix_path):
        raise FileNotFoundError(
            f"Image matrix not found: {image_matrix_path}. "
            "Image index must be built before computing PCA."
        )

    X = np.load(image_matrix_path)

    Uk, eigenvalues, singular_values = compute_pca_from_images(X, k=k, max_iter=1000, tol=1e-8)
    C = compute_dataset_coefficients(X, Uk)

    eigenvalues_path = os.path.join(cache_dir, "eigenvalues.npy")
    singular_values_path = os.path.join(cache_dir, "singular_values.npy")

    np.save(uk_path, Uk.astype(np.float32))
    np.save(eigenvalues_path, eigenvalues.astype(np.float32))
    np.save(singular_values_path, singular_values.astype(np.float32))
    np.save(coeff_path, C.astype(np.float32))


def init_image_processor():
    """
    Menginisialisasi Image Search Engine:
    - Load PCA data (Uk, mean_vector, coefficient_matrix)
    - Load metadata
    """
    global image_search_engine

    if image_search_engine is not None:
        return image_search_engine

    _build_image_index_if_needed()
    _compute_pca_if_needed()

    print("\n====== Initializing IMAGE SEARCH ENGINE ======")
    image_search_engine = ImageSearchEngine()
    image_search_engine.load()
    print("====== Image Search Engine Ready ======\n")

    return image_search_engine


def get_image_processor():
    """
    Ambil instance ImageSearchEngine yang sudah diinisialisasi.
    Raise error jika belum dipanggil.
    """
    global image_search_engine
    if image_search_engine is None:
        raise RuntimeError("Image processor not initialized!")
    return image_search_engine

