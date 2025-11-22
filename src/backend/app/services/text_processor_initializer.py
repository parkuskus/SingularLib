# Getter untuk text_processor agar akses selalu konsisten
def get_text_processor():
    global text_processor
    if text_processor is None:
        raise RuntimeError("Text processor not initialized!")
    return text_processor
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

    print("\n====== Initializing DATA LOADER ======")
    init_data_loader()   # load mapper + documents
    data_loader = get_data_loader()

    print("\n====== Initializing TEXT PROCESSOR ======")
    text_processor = TextProcessor(data_loader, k=k_dim)
    text_processor.init_text_processor()

    print("====== Text Processor Ready ======\n")

    return text_processor
