import json
import os

class DataLoader:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.mapper_path = os.path.join(data_dir, "mapper.json")
        self.txt_dir = os.path.join(data_dir, "txt")
        self.covers_dir = os.path.join(data_dir, "covers")

        self.books = {}         # key: id, value: {title, cover, txt_path}
        self.documents = []     # list of raw text for TF-IDF/LSA
        self.book_ids = []      # list of ID as ordering for TF-IDF rows
        self.title_lower = {}   # cache: book_id -> title.lower()

    # ------------------------------------------------------------
    # LOAD MAPPER.JSON
    # ------------------------------------------------------------
    def load_mapper(self):
        """Load mapper.json dan simpan metadata buku. Bisa handle field 'root' atau langsung dict id->buku."""
        with open(self.mapper_path, "r", encoding="utf-8") as f:
            raw = json.load(f)

        # Jika ada field 'root', gunakan itu. Jika tidak, asumsikan langsung dict id->buku
        if isinstance(raw, dict) and "root" in raw and isinstance(raw["root"], dict):
            books_dict = raw["root"]
        elif isinstance(raw, dict):
            books_dict = raw
        else:
            raise ValueError("mapper.json: format tidak dikenali")

        for book_id, info in books_dict.items():
            # pastikan id selalu string
            book_id = str(book_id)

            cover_file = info["cover"].replace("covers/", "")
            txt_file   = info["txt"].replace("txt/", "")

            self.books[book_id] = {
                "title": info["title"],
                "cover": os.path.join(self.covers_dir, cover_file),
                "txt": os.path.join(self.txt_dir, txt_file)
            }
            # cache lowercase title for fast substring search
            try:
                self.title_lower[book_id] = (info.get("title") or "").lower()
            except Exception:
                self.title_lower[book_id] = ""

        print(f"[DataLoader] Loaded {len(self.books)} book metadata.")

    # ------------------------------------------------------------
    # LOAD ALL TEXT DOCUMENTS
    # ------------------------------------------------------------
    def load_documents(self):
        """Load seluruh teks buku dalam urutan konsisten."""
        self.documents = []
        self.book_ids = []

        # Urutkan ID agar TF-IDF tidak random setiap run
        sorted_ids = sorted(self.books.keys(), key=lambda x: int(x))

        for book_id in sorted_ids:
            txt_path = self.books[book_id]["txt"]

            try:
                with open(txt_path, "r", encoding="utf-8") as f:
                    content = f.read()
            except FileNotFoundError:
                content = ""

            self.documents.append(content)
            self.book_ids.append(book_id)

        print(f"[DataLoader] Loaded {len(self.documents)} text documents.")

    # ------------------------------------------------------------
    # GETTER UNTUK ENDPOINT
    # ------------------------------------------------------------
    def get_all_books(self):
        """Kembalikan list metadata buku untuk /books."""
        # Get base URL from environment variable
        base_url = os.getenv("BASE_URL", "http://localhost:8000")
        result = []
        for bid, info in self.books.items():
            # Extract just the filename from the cover path
            cover_filename = os.path.basename(info["cover"])
            result.append({
                "id": bid,
                "title": info["title"],
                "cover": f"{base_url}/covers/{cover_filename}"
            })
        return result

    def get_book(self, book_id: str):
        return self.books.get(book_id)


# ============================================================
# SINGLETON INSTANCE (HANYA LOAD SEKALI DI STARTUP)
# ============================================================

_data_loader_instance = None

def init_data_loader():
    """
    Inisialisasi DataLoader sekali (dipanggil saat startup backend).
    """
    global _data_loader_instance
    if _data_loader_instance is not None:
        return

    # Cari folder /data di root project
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    data_dir = os.path.join(base_dir, "data")

    dl = DataLoader(data_dir)
    dl.load_mapper()
    dl.load_documents()

    _data_loader_instance = dl


def get_data_loader():
    """
    Ambil instance DataLoader yang sudah diinisialisasi.
    Raise error jika belum dipanggil.
    """
    if _data_loader_instance is None:
        raise RuntimeError("DataLoader belum diinisialisasi! Panggil init_data_loader() dulu.")

    return _data_loader_instance
