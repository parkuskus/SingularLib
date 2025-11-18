from fastapi import FastAPI
from .api import books, search_text, search_image

app = FastAPI()

app.include_router(books.router, prefix="/books", tags=["Books"])
app.include_router(search_text.router, prefix="/search/text", tags=["Text Search"])
app.include_router(search_image.router, prefix="/search/image", tags=["Image Search"])


@app.get("/")
def home():
    return {"message": "Backend OK!"}
