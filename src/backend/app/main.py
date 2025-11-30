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
    # Ensure image cache exists, if missing, build index and compute PCA automatically
    try:
        from pathlib import Path
        import subprocess
        import sys

        # repo root (up 4 levels from this file: app -> backend -> src -> repo)
        repo_root = Path(__file__).resolve().parents[3]
        backend_cache = Path(repo_root) / "src" / "backend" / "app_cache"

        required_files = [
            backend_cache / "image_matrix.npy",
            backend_cache / "mean_vector.npy",
            backend_cache / "image_meta.json",
            backend_cache / "coefficient_matrix.npy",
            backend_cache / "Uk.npy",
        ]

        missing = [p for p in required_files if not p.exists()]
        if missing:
            print("   Image cache missing, generating image index and PCA:")
            try:
                build_script = repo_root / "scripts" / "build_image_index.py"
                pca_script = repo_root / "scripts" / "compute_pca.py"

                if build_script.exists():
                    print(f"   Running: {build_script}")
                    subprocess.run([sys.executable, str(build_script)], check=True)
                else:
                    print(f"   Warning: {build_script} not found; cannot build image index.")

                if pca_script.exists():
                    print(f"   Running: {pca_script}")
                    subprocess.run([sys.executable, str(pca_script)], check=True)
                else:
                    print(f"   Warning: {pca_script} not found; cannot compute PCA.")
            except subprocess.CalledProcessError as ex:
                print(f"   Error while generating image cache: {ex}")

        # Try to initialize image processor (may still fail if something else is wrong)
        try:
            init_image_processor()
        except Exception as e:
            print(f"⚠️  Warning: Image processor initialization failed: {e}")
            print("   Image search will not be available.")
    except Exception as e:
        # Fallback: if any unexpected error occurs while trying to auto-generate cache
        print(f"⚠️  Warning while preparing image cache: {e}")
        try:
            init_image_processor()
        except Exception as ie:
            print(f"⚠️  Warning: Image processor initialization failed: {ie}")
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