from fastapi import APIRouter, HTTPException, Query
from app.services.text_processor_initializer import get_text_processor
from app.services.data_loader import get_data_loader

router = APIRouter()


@router.get("/")
def search_text(query: str = Query(..., min_length=1), top_k: int = 10):
    """
    Endpoint pencarian berbasis teks menggunakan TF-IDF + LSA.
    Contoh:
        /search/text/?query=magic
    """

    # Ambil instance text_processor secara konsisten
    try:
        text_processor = get_text_processor()
    except Exception:
        raise HTTPException(status_code=500, detail="Text processor not initialized.")

    # Ambil instance data_loader
    try:
        data_loader = get_data_loader()
    except Exception:
        raise HTTPException(status_code=500, detail="Data loader not initialized.")

    # Jika query kosong
    if query.strip() == "":
        raise HTTPException(status_code=400, detail="Query cannot be empty.")

    # Jalankan pencarian
    results = text_processor.search(query, top_k=top_k)

    # Format hasil + gabungkan metadata buku
    enriched_results = []
    for item in results:
        book_id = item["book_id"]
        info = data_loader.get_book(book_id)

        enriched_results.append(
            {
                "book_id": book_id,
                "similarity": item["similarity"],
                "title": info["title"] if info else "Unknown",
                "cover": info["cover"] if info else None,
            }
        )

    return {"query": query, "count": len(enriched_results), "results": enriched_results}
