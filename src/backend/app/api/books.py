from fastapi import APIRouter
from app.services.data_loader import data_loader

router = APIRouter()

@router.get("/")
def get_all_books():
    """
    Mengembalikan daftar seluruh buku:
    - id
    - title
    - cover path
    """
    return {
        "total": len(data_loader.books),
        "books": data_loader.get_all_books()
    }

@router.get("/{book_id}")
def get_book_detail(book_id: str):
    """
    Mengambil detail satu buku berdasarkan ID.
    """
    book = data_loader.get_book(book_id)

    if not book:
        return {"error": "Book not found"}

    try:
        with open(book["txt"], "r", encoding="utf-8") as f:
            content = f.read()
    except:
        content = ""

    return {
        "id": book_id,
        "title": book["title"],
        "cover": book["cover"],
        "content": content[:1000] + "..."  # preview
    }
