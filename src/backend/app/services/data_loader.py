import json
import os

class DataLoader:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.mapper_path = os.path.join(data_dir, "mapper.json")
        self.txt_dir = os.path.join(data_dir, "txt")
        self.covers_dir = os.path.join(data_dir, "covers")

        self.books = {}         # key: id, value: {title, cover, txt_path}
        self.documents = []     # list of raw text (untuk TF-IDF)
        self.book_ids = []      # urutan ID untuk matching ke TF-IDF/PCA

    def load_mapper(self):
        """Load mapper.json dan simpan metadata buku."""
        with open(self.mapper_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        for book_id, info in data["root"].items():
            self.books[book_id] = {
                "title": info["title"],
                "cover": os.path.join(self.covers_dir, info["cover"].replace("covers/", "")),
                "txt": os.path.join(self.txt_dir, info["txt"].replace("txt/", ""))
            }

        print(f"[DataLoader] Loaded {len(self.books)} book metadata.")

    def load_documents(self):
        """Load seluruh teks buku sebagai dokumen untuk TF-IDF / LSA."""
        self.documents = []
        self.book_ids = []

        for book_id, info in self.books.items():
            txt_path = info["txt"]
            try:
                with open(txt_path, "r", encoding="utf-8") as f:
                    content = f.read()
            except FileNotFoundError:
                content = ""

            self.documents.append(content)
            self.book_ids.append(book_id)

        print(f"[DataLoader] Loaded {len(self.documents)} text documents.")

    def get_all_books(self):
        """Untuk endpoint /books."""
        output = []
        for bid, info in self.books.items():
            output.append({
                "id": bid,
                "title": info["title"],
                "cover": info["cover"]
            })
        return output

    def get_book(self, book_id: str):
        return self.books.get(book_id, None)


# Singleton instance (biar load 1x saat startup)
data_loader = None

def init_data_loader():
    global data_loader
    base_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    data_path = os.path.join(base_path, "data")

    data_loader = DataLoader(data_path)
    data_loader.load_mapper()
    data_loader.load_documents()

    return data_loader
