import os
import time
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
    version="1.0",
    redirect_slashes=False  # Disable automatic redirect for trailing slashes
)

## Tidak perlu instance lokal, gunakan text_processor_initializer

# ========================================
# CORS (biar bisa diakses FE Next.js)
# ========================================
# Get allowed origins from environment variable, default to localhost:3000
cors_origins_env = os.getenv("CORS_ORIGINS", "http://localhost:3000")
cors_origins = [origin.strip() for origin in cors_origins_env.split(",")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ========================================
# LOAD DATASET SEKALI KETIKA SERVER START
# ========================================

@app.on_event("startup")
def startup_event():
    total_start = time.time()
    print("\n" + "=" * 80)
    print("BACKEND INITIALIZATION STARTING")
    print("=" * 80)

    # Data Loader
    print("\n[1/3] Initializing Data Loader...")
    data_start = time.time()
    init_data_loader()
    data_elapsed = time.time() - data_start
    print(f"[OK] Data Loader initialized in {data_elapsed:.2f}s")

    # Text Processor
    print("\n[2/3] Initializing Text Processor...")
    text_start = time.time()
    init_text_processor()
    text_elapsed = time.time() - text_start
    print(f"[OK] Text Processor initialized in {text_elapsed:.2f}s ({text_elapsed/60:.2f} min)")

    # Image Processor
    print("\n[3/3] Initializing Image Processor...")
    image_start = time.time()
    init_image_processor()
    image_elapsed = time.time() - image_start
    print(f"[OK] Image Processor initialized in {image_elapsed:.2f}s")

    # Total Summary
    total_elapsed = time.time() - total_start
    print("\n" + "=" * 80)
    print("BACKEND INITIALIZATION SUMMARY")
    print("=" * 80)
    print(f"  Data Loader:      {data_elapsed:>8.2f}s")
    print(f"  Text Processor:   {text_elapsed:>8.2f}s ({text_elapsed/60:>6.2f} min)")
    print(f"  Image Processor:  {image_elapsed:>8.2f}s")
    print("-" * 80)
    print(f"  TOTAL TIME:       {total_elapsed:>8.2f}s ({total_elapsed/60:>6.2f} min)")
    print("=" * 80)
    print("[READY] Backend ready!\n")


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