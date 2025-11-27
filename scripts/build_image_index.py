"""Build image index for search-by-image.

Usage:
    python scripts/build_image_index.py

This script scans `src/backend/data/covers/`, extracts dHash and
color histograms using `src.backend.app.services.image_loader`, and
writes the results into `src/backend/app_cache/`:

- image_index.npy    : (N, D) float32 matrix of L2-normalized histograms
- image_hashes.npy   : (N,) uint64 array of dHash values
- image_meta.json    : list of metadata entries for each indexed image

The script is robust to being executed from repo root.
"""
from pathlib import Path
import sys
import json
import numpy as np

# Compute paths
HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE
# if this file is in scripts/ under repo root, parent is repo root
# adjust REPO_ROOT if needed
if (REPO_ROOT / "src").exists() is False:
    REPO_ROOT = HERE.parent

SRC_DIR = REPO_ROOT / "src"
COVERS_DIR = SRC_DIR / "backend" / "data" / "covers"
OUT_DIR = SRC_DIR / "backend" / "app_cache"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ensure package import works
sys.path.insert(0, str(REPO_ROOT))

try:
    from src.backend.app.services.image_loader import extract_features_from_path
except Exception as e:
    print("Failed to import image_loader from src.backend.app.services:", e)
    raise


def iter_image_files(path: Path):
    for p in sorted(path.iterdir()):
        if not p.is_file():
            continue
        if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".bmp", ".webp"}:
            continue
        yield p


def main():
    hashes = []
    hists = []
    meta = []

    if not COVERS_DIR.exists():
        print(f"Covers directory not found: {COVERS_DIR}")
        return

    for p in iter_image_files(COVERS_DIR):
        try:
            feats = extract_features_from_path(str(p))
        except Exception as e:
            print(f"Warning: failed to process {p}: {e}")
            continue
        dh = int(feats["dhash"])
        hist = feats["hist"].astype(np.float32)
        hashes.append(dh)
        hists.append(hist)
        meta.append({"filename": p.name, "path": str(p), "id": p.stem})

    if len(hists) == 0:
        print("No images indexed.")
        return

    image_index = np.vstack(hists)
    image_hashes = np.array(hashes, dtype=np.uint64)

    # save files
    np.save(OUT_DIR / "image_index.npy", image_index)
    np.save(OUT_DIR / "image_hashes.npy", image_hashes)
    with open(OUT_DIR / "image_meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"Indexed {len(hists)} images.")
    print(f"Wrote: {OUT_DIR / 'image_index.npy'}")
    print(f"Wrote: {OUT_DIR / 'image_hashes.npy'}")
    print(f"Wrote: {OUT_DIR / 'image_meta.json'}")


if __name__ == '__main__':
    main()
