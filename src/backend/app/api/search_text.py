from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def search_text(query: str):
    return {"message": "text search OK", "query": query}
