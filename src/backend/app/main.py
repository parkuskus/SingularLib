from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routers
from app.api import books, search_text, search_image

# Global Services
from app.services.data_loader import init_data_loader,get_data_loader
from app.services.text_processor import TextProcessor

app = FastAPI(
    title="Digital Library Backend",
    version="1.0"
)

# Global instance untuk TextProcessor
text_processor_instance = None

def init_text_processor(data_loader):
    global text_processor_instance
    if text_processor_instance is not None:
        return text_processor_instance
    tp = TextProcessor(data_loader)
    tp.init_text_processor()
    text_processor_instance = tp
    return tp

# ========================================
# CORS (biar bisa diakses FE Next.js)
# ========================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ========================================
# LOAD DATASET SEKALI KETIKA SERVER START
# ========================================
@app.on_event("startup")
def startup_event():
    print("🔵 Initializing DataLoader...")
    dl = init_data_loader()
    
    print("🟢 Initializing TextProcessor...")
    init_text_processor(dl)

    print("✅ Backend is ready!")


# ========================================
# ROUTERS
# ========================================
app.include_router(books.router, prefix="/books", tags=["Books"])
app.include_router(search_text.router, prefix="/search", tags=["Text Search"])
app.include_router(search_image.router, prefix="/search", tags=["Image Search"])


# ========================================
# ROOT ENDPOINT
# ========================================
@app.get("/")
def home():
    return {"message": "Backend OK!"}
