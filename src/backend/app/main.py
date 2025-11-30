import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Routers
from app.api import books, search_text, search_image

# Global Services
from app.services.data_loader import init_data_loader,get_data_loader
from app.services.text_processor_initializer import init_text_processor
from app.services.image_processor_initializer import init_image_processor

app = FastAPI(
    title="Digital Library Backend",
    version="1.0"
)

## Tidak perlu instance lokal, gunakan text_processor_initializer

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
    init_data_loader()
    print("🟢 Initializing TextProcessor...")
    init_text_processor()
    print("🟡 Initializing ImageProcessor...")
    try:
        init_image_processor()
    except Exception as e:
        print(f"⚠️  Warning: Image processor initialization failed: {e}")
        print("   Image search will not be available.")
    print("✅ Backend is ready!")


# ========================================
# ROUTERS
# ========================================
app.include_router(books.router, prefix="/books", tags=["Books"])
app.include_router(search_text.router, prefix="/search", tags=["Text Search"])
app.include_router(search_image.router, prefix="/search", tags=["Image Search"])


# ========================================
# STATIC FILES (serve cover images)
# ========================================
base_dir = os.path.dirname(os.path.dirname(__file__))
data_dir = os.path.join(base_dir, "data")
covers_dir = os.path.join(data_dir, "covers")

if os.path.exists(covers_dir):
    app.mount("/covers", StaticFiles(directory=covers_dir), name="covers")


# ========================================
# ROOT ENDPOINT
# ========================================
@app.get("/")
def home():
    return {"message": "Backend OK!"}