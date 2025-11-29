def normalize_data(vectors):
    """
    Normalize a list of vectors by subtracting the mean vector.
    
    Args:
        vectors: List of vectors (each vector is a list of numbers)
        
    Returns:
        tuple: (normalized_vectors, mean_vector)
    """
    if not vectors or not vectors[0]:
        return [], []
    
    num_vectors = len(vectors)
    vector_length = len(vectors[0])
    
    # Calculate mean vector
    mean_vector = [0.0] * vector_length
    for v in vectors:
        for i in range(vector_length):
            mean_vector[i] += v[i]
    
    mean_vector = [x / num_vectors for x in mean_vector]
    
    # Subtract mean from each vector
    normalized_vectors = []
    for v in vectors:
        normalized = [v[i] - mean_vector[i] for i in range(vector_length)]
        normalized_vectors.append(normalized)
    
    return normalized_vectors, mean_vector


class ImageSearchEngine:
    """
    Image Search Engine menggunakan PCA untuk mencari gambar yang similar.
    Menggunakan metode:
    - Equation (13): c_q = U_k^T x_q' - project query image ke PCA space
    - Equation (14): d_i = ||c_q - c_i||_2 - Euclidean distance
    """
    
    def __init__(self):
        self.Uk = None  # Principal components matrix (D × k)
        self.mean_vector = None  # Mean vector untuk normalisasi (D,)
        self.coefficient_matrix = None  # Coefficient matrix untuk semua gambar (k × N)
        self.metadata = None  # Metadata untuk setiap gambar
        self.data_dir = None
    
    def load(self, data_dir: str = None):
        """
        Load PCA data dari cache:
        - Uk.npy: principal components matrix
        - mean_vector.npy: mean vector untuk normalisasi
        - coefficient_matrix.npy: coefficient vectors untuk semua gambar
        - image_meta.json: metadata gambar
        """
        import os
        import json
        import numpy as np
        
        if data_dir is None:
            # Cari folder app_cache
            # __file__ = src/backend/app/services/image_processor.py
            # base_dir = src/backend/
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            cache_dir = os.path.join(base_dir, "app_cache")
        else:
            cache_dir = os.path.join(data_dir, "app_cache")
        
        self.data_dir = cache_dir
        
        # Load Uk matrix
        uk_path = os.path.join(cache_dir, "Uk.npy")
        if not os.path.exists(uk_path):
            raise FileNotFoundError(
                f"Uk.npy not found: {uk_path}\n"
                "Please run compute_pca.py first to compute PCA."
            )
        self.Uk = np.load(uk_path)
        
        # Load mean vector
        mean_path = os.path.join(cache_dir, "mean_vector.npy")
        if not os.path.exists(mean_path):
            raise FileNotFoundError(
                f"mean_vector.npy not found: {mean_path}\n"
                "Please run build_image_index.py first."
            )
        mean_vector_loaded = np.load(mean_path)
        mean_vector_original_shape = mean_vector_loaded.shape
        self.mean_vector = mean_vector_loaded.flatten()  # Flatten untuk perhitungan
        
        # Load coefficient matrix
        coeff_path = os.path.join(cache_dir, "coefficient_matrix.npy")
        if not os.path.exists(coeff_path):
            raise FileNotFoundError(
                f"coefficient_matrix.npy not found: {coeff_path}\n"
                "Please run compute_pca.py first."
            )
        self.coefficient_matrix = np.load(coeff_path)
        
        # Load metadata
        meta_path = os.path.join(cache_dir, "image_meta.json")
        if not os.path.exists(meta_path):
            raise FileNotFoundError(
                f"image_meta.json not found: {meta_path}\n"
                "Please run build_image_index.py first."
            )
        with open(meta_path, "r", encoding="utf-8") as f:
            self.metadata = json.load(f)
        
        print(f"[ImageSearchEngine] Loaded PCA data:")
        print(f"  - Uk shape: {self.Uk.shape}")
        print(f"  - Mean vector shape: {mean_vector_original_shape} (saved as column vector, flattened to {self.mean_vector.shape} for computation)")
        print(f"  - Coefficient matrix shape: {self.coefficient_matrix.shape}")
        print(f"  - Metadata: {len(self.metadata)} images")
    
    def search(self, img_bytes: bytes, top_k: int = 10):
        """
        Mencari gambar yang paling similar dengan query image.
        
        Args:
            img_bytes: bytes - image file dalam format bytes
            top_k: int - jumlah hasil teratas yang dikembalikan
        
        Returns:
            list: List of dict dengan format:
                [
                    {
                        "book_id": str,
                        "similarity": float,  # 1 / (1 + distance), semakin besar semakin similar
                        "distance": float,    # Euclidean distance, semakin kecil semakin similar
                        "index": int          # Index gambar di dataset
                    },
                    ...
                ]
        """
        import numpy as np
        from PIL import Image
        import io
        from .image_loader import preprocess_pil_image
        from .svd_utils import compute_image_similarity
        
        if self.Uk is None or self.mean_vector is None or self.coefficient_matrix is None:
            raise RuntimeError("ImageSearchEngine not loaded! Call load() first.")
        
        # Load image dari bytes
        img = Image.open(io.BytesIO(img_bytes))
        
        # Preprocess: grayscale, resize, flatten (column-major)
        x_q = preprocess_pil_image(img, to_gray=True)  # Shape: (D,)
        x_q = np.array(x_q, dtype=np.float32)
        
        # Normalize: x_q' = x_q - μ (Equation 5)
        x_q_prime = x_q - self.mean_vector  # Shape: (D,)
        
        # Compute similarity
        distances, similarities = compute_image_similarity(
            x_q_prime, self.Uk, self.coefficient_matrix
        )
        
        # Get top-k most similar (smallest distance = most similar)
        top_k_indices = np.argsort(distances)[:top_k]
        top_k_distances = distances[top_k_indices]
        top_k_similarities = similarities[top_k_indices]
        
        # Format results
        results = []
        for i, idx in enumerate(top_k_indices):
            meta = self.metadata[idx]
            book_id = meta.get("id", str(idx))
            
            results.append({
                "book_id": book_id,
                "similarity": float(top_k_similarities[i]),
                "distance": float(top_k_distances[i]),
                "index": int(idx),
            })
        
        return results
    
