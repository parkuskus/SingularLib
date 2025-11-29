# Getter untuk image_search_engine agar akses selalu konsisten
from app.services.image_processor import ImageSearchEngine

# Global instance (biar cuma 1x initialize)
image_search_engine: ImageSearchEngine | None = None


def init_image_processor():
    """
    Menginisialisasi Image Search Engine:
    - Load PCA data (Uk, mean_vector, coefficient_matrix)
    - Load metadata
    """
    global image_search_engine

    if image_search_engine is not None:
        return image_search_engine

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

