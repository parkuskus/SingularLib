import os
from fastapi import APIRouter, HTTPException, Query, File, UploadFile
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
    base_url = os.getenv("BASE_URL", "http://localhost:8000")
    enriched_results = []
    for item in results:
        book_id = item["book_id"]
        info = data_loader.get_book(book_id)

        # Build proper cover URL
        cover_url = None
        if info and info.get("cover"):
            cover_filename = os.path.basename(info["cover"])
            cover_url = f"{base_url}/covers/{cover_filename}"

        enriched_results.append(
            {
                "book_id": book_id,
                "similarity": item["similarity"],
                "title": info["title"] if info else "Unknown",
                "cover": cover_url,
            }
        )

    return {"query": query, "count": len(enriched_results), "results": enriched_results}


@router.get("/title")
def search_title(
    title: str = Query(..., min_length=1, description="Substring search on book title"),
    page: int = Query(1, ge=1, description="Page number (1-based)"),
    per_page: int = Query(20, ge=1, le=100, description="Results per page"),
):
    """
    Substring matching search for book titles (case-insensitive) with pagination.
    Example: /search/title?title=algoritma&page=1&per_page=10
    """
    try:
        data_loader = get_data_loader()
    except Exception:
        raise HTTPException(status_code=500, detail="Data loader not initialized.")

    q = title.strip().lower()
    if q == "":
        raise HTTPException(status_code=400, detail="Title query cannot be empty.")

    # Use cached lowercase titles from DataLoader for performance
    matched = []
    for bid in data_loader.book_ids:
        title_lower = data_loader.title_lower.get(bid, "")
        if q in title_lower:
            pos = title_lower.find(q)
            info = data_loader.get_book(bid)
            # guard against missing metadata
            title_val = info.get("title") if info is not None else ""
            # Build proper cover URL
            base_url = os.getenv("BASE_URL", "http://localhost:8000")
            cover_url = None
            if info and info.get("cover"):
                cover_filename = os.path.basename(info["cover"])
                cover_url = f"{base_url}/covers/{cover_filename}"
            # reuse same shape as get_all_books() entries
            b = {"id": bid, "title": title_val, "cover": cover_url}
            matched.append((pos, len(title_lower), b))

    # sort by occurrence position then shorter title
    matched.sort(key=lambda x: (x[0], x[1]))
    matched_books = [m[2] for m in matched]

    total = len(matched_books)
    start = (page - 1) * per_page
    end = start + per_page
    page_items = matched_books[start:end]

    return {"total": total, "page": page, "per_page": per_page, "books": page_items}


@router.post("/lsa")
async def search_lsa_file(
    file: UploadFile = File(...),
    top_k: int = Query(12, ge=1, le=100, description="Number of top results to return"),
):
    """
    Endpoint pencarian buku berdasarkan dokumen teks yang diunggah pengguna menggunakan LSA.
    Input: file .txt
    Output: buku-buku yang paling relevan berdasarkan algoritma LSA
    
    Contoh:
        POST /search/lsa dengan file .txt
    """
    # Validasi file type
    if not file.filename or not file.filename.endswith(".txt"):
        raise HTTPException(
            status_code=400, 
            detail="Only .txt files are accepted. Please upload a valid text file."
        )
    
    # Ambil instance text_processor
    try:
        text_processor = get_text_processor()
    except Exception:
        raise HTTPException(status_code=500, detail="Text processor not initialized.")
    
    # Ambil instance data_loader
    try:
        data_loader = get_data_loader()
    except Exception:
        raise HTTPException(status_code=500, detail="Data loader not initialized.")
    
    # Baca konten file
    try:
        content = await file.read()
        text_content = content.decode("utf-8")
    except UnicodeDecodeError:
        # Coba dengan encoding lain
        try:
            text_content = content.decode("latin-1")
        except Exception:
            raise HTTPException(
                status_code=400, 
                detail="Unable to decode file. Please ensure it is a valid text file with UTF-8 or Latin-1 encoding."
            )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error reading file: {str(e)}")
    
    # Validasi konten tidak kosong
    if not text_content.strip():
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    
    # Jalankan pencarian LSA menggunakan konten file sebagai query
    results = text_processor.search(text_content, top_k=top_k)
    
    # Format hasil + gabungkan metadata buku
    base_url = os.getenv("BASE_URL", "http://localhost:8000")
    enriched_results = []
    for item in results:
        book_id = item["book_id"]
        info = data_loader.get_book(book_id)
        
        # Build proper cover URL
        cover_url = None
        if info and info.get("cover"):
            cover_filename = os.path.basename(info["cover"])
            cover_url = f"{base_url}/covers/{cover_filename}"
        
        enriched_results.append({
            "book_id": book_id,
            "similarity": item["similarity"],
            "title": info["title"] if info else "Unknown",
            "cover": cover_url,
        })
    
    return {
        "filename": file.filename,
        "count": len(enriched_results),
        "results": enriched_results
    }
