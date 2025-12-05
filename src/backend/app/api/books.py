import os
from fastapi import APIRouter, HTTPException
from app.services.data_loader import DataLoader, get_data_loader
from app.services.text_processor_initializer import get_text_processor
import numpy as np

router = APIRouter()

@router.get("/")
def get_all_books():
    """
    Mengembalikan daftar seluruh buku:
    - id
    - title
    - cover path
    """
    data_loader = get_data_loader()
    return {
        "total": len(data_loader.books),
        "books": data_loader.get_all_books()
    }

@router.get("/{book_id}")
def get_book_detail(book_id: str):
    """
    Mengambil detail satu buku berdasarkan ID.
    """
    data_loader = get_data_loader()
    book = data_loader.get_book(book_id)

    if not book:
        return {"error": "Book not found"}

    try:
        with open(book["txt"], "r", encoding="utf-8") as f:
            content = f.read()
    except:
        content = ""

    # Build proper cover URL
    base_url = os.getenv("BASE_URL", "http://localhost:8000")
    cover_filename = os.path.basename(book["cover"])
    cover_url = f"{base_url}/covers/{cover_filename}"

    return {
        "id": book_id,
        "title": book["title"],
        "cover": cover_url,
        "content": content[:1000] + "..."  # preview
    }


@router.get("/{book_id}/content")
def get_book_content(book_id: str):
    """
    Mengambil full content buku berdasarkan ID.
    """
    data_loader = get_data_loader()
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
        "content": content
    }


@router.get("/{book_id}/recommendations")
def get_recommendations(book_id: str, top_k: int = 5):
    """
    Return top-k recommended books similar to the given `book_id` using LSA cosine similarity.
    """
    # get data loader
    try:
        data_loader = get_data_loader()
    except Exception:
        raise HTTPException(status_code=500, detail="Data loader not initialized.")

    # ensure book exists
    if book_id not in data_loader.book_ids:
        raise HTTPException(status_code=404, detail="Book ID not found")

    # get text processor
    try:
        tp = get_text_processor()
    except Exception:
        raise HTTPException(status_code=500, detail="Text processor not initialized.")

    if tp.docs_lsa is None or getattr(tp.docs_lsa, 'size', 0) == 0:
        raise HTTPException(status_code=500, detail="Document LSA vectors not available. Make sure text processor completed initialization and docs_lsa is populated.")

    # find index of the book in data_loader.book_ids
    try:
        idx = data_loader.book_ids.index(book_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Book ID not indexed for text search")

    docs = tp.docs_lsa  # expected shape (N, k) where N == len(data_loader.book_ids)
    # sanity check: ensure docs length matches number of indexed book ids
    if docs.shape[0] != len(data_loader.book_ids):
        raise HTTPException(status_code=500, detail=f"Inconsistent LSA matrix shape: docs_lsa has {docs.shape[0]} rows but {len(data_loader.book_ids)} book ids are indexed. Recompute text processor cache.")

    # safe access
    if idx < 0 or idx >= docs.shape[0]:
        raise HTTPException(status_code=500, detail="Book index out of range for LSA vectors")

    q = docs[idx]
    # compute cosine similarities vectorized
    doc_norms = np.linalg.norm(docs, axis=1)
    q_norm = np.linalg.norm(q)
    if q_norm == 0 or np.any(doc_norms == 0):
        sims = np.zeros(docs.shape[0])
    else:
        sims = (docs @ q) / (doc_norms * q_norm)

    # exclude self
    sims[idx] = -np.inf

    top_idx = np.argsort(sims)[::-1][:max(1, int(top_k))]

    results = []
    base_url = os.getenv("BASE_URL", "http://localhost:8000")
    for i in top_idx:
        bid = data_loader.book_ids[i]
        info = data_loader.get_book(bid)
        # Build proper cover URL
        cover_url = None
        if info and info.get("cover"):
            cover_filename = os.path.basename(info["cover"])
            cover_url = f"{base_url}/covers/{cover_filename}"
        results.append({
            "book_id": bid,
            "similarity": float(sims[i]),
            "title": info["title"] if info else "Unknown",
            "cover": cover_url,
        })

    return {"book_id": book_id, "count": len(results), "results": results}
