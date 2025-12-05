import os
import time
from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from app.services.image_processor_initializer import get_image_processor
from app.services.data_loader import get_data_loader

router = APIRouter()


@router.post("/image")
def search_image(file: UploadFile = File(...), top_k: int = Query(10, ge=1, le=100)):
    """
    Endpoint pencarian berbasis gambar menggunakan PCA.
    
    Args:
        file: UploadFile - gambar yang akan dicari similaritasnya
        top_k: int - jumlah hasil teratas (default: 10, min: 1, max: 100)
    
    Returns:
        dict: {
            "filename": str,
            "count": int,
            "results": [
                {
                    "book_id": str,
                    "similarity": float,
                    "distance": float,
                    "title": str,
                    "cover": str
                },
                ...
            ]
        }
    """
    # Ambil instance image processor
    try:
        image_processor = get_image_processor()
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Image processor not initialized: {str(e)}"
        )
    
    # Ambil instance data_loader untuk metadata
    try:
        data_loader = get_data_loader()
    except Exception:
        raise HTTPException(
            status_code=500, detail="Data loader not initialized."
        )
    
    # Validasi file
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="File must be an image (jpg, png, etc.)"
        )
    
    # Baca file bytes
    try:
        img_bytes = file.file.read()
        if len(img_bytes) == 0:
            raise HTTPException(status_code=400, detail="Empty file")
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Failed to read file: {str(e)}"
        )
    
    # Jalankan pencarian dan ukur waktu eksekusi
    try:
        start_time = time.perf_counter()
        results = image_processor.search(img_bytes, top_k=top_k)
        duration = time.perf_counter() - start_time
        print(f"[SEARCH_IMAGE] image_processor.search took {duration * 1000:.2f} ms")
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to search images: {str(e)}"
        )
    
    # Format hasil + gabungkan metadata buku
    enriched_results = []
    for item in results:
        book_id = item["book_id"]
        info = data_loader.get_book(book_id)
        
        # Build proper cover URL
        base_url = os.getenv("BASE_URL", "http://localhost:8000")
        cover_url = None
        if info and info.get("cover"):
            cover_filename = os.path.basename(info["cover"])
            cover_url = f"{base_url}/covers/{cover_filename}"
        
        enriched_results.append({
            "book_id": book_id,
            "similarity": item["similarity"],
            "distance": item["distance"],
            "title": info["title"] if info else "Unknown",
            "cover": cover_url,
        })
    
    return {
        "filename": file.filename,
        "count": len(enriched_results),
        "results": enriched_results,
        "elapsed_ms": duration * 1000,
    }
