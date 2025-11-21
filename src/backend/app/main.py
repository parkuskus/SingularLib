from fastapi import FastAPI
from app.api import books, search_text, search_image
from app.services.data_loader import init_data_loader, data_loader

app = FastAPI()

# Load dataset sekali ketika server start
init_data_loader()

# Register endpoint
app.include_router(books.router, prefix="/books", tags=["Books"])
app.include_router(search_text.router, prefix="/search/text", tags=["Text Search"])
app.include_router(search_image.router, prefix="/search/image", tags=["Image Search"])

@app.get("/")
def home():
    return {"message": "Backend OK!"}
