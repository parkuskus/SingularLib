from app.services.data_loader import init_data_loader, get_data_loader
from app.services.text_processor import TextProcessor

# Global instance (biar cuma 1x initialize)
text_processor: TextProcessor | None = None

def init_text_processor(k_dim: int = 150):
    """
    Menginisialisasi seluruh pipeline NLP:
    - Load dataset
    - Tokenisasi
    - TF-IDF
    - SVD via QR
    - Cache
    """
    global text_processor

    data_loader = get_data_loader()
    text_processor = TextProcessor(data_loader, k=k_dim)
    text_processor.init_text_processor()


def get_text_processor():
    """
    Getter untuk text_processor agar akses selalu konsisten
    """
    global text_processor
    if text_processor is None:
        raise RuntimeError("Text processor not initialized!")
    return text_processor
