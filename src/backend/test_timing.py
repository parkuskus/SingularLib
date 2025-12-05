import sys
import time
import os

# Add app to path
sys.path.insert(0, os.path.dirname(__file__))

from app.services.data_loader import init_data_loader
from app.services.text_processor_initializer import init_text_processor
from app.services.image_processor_initializer import init_image_processor

# Delete and recreate cache
import shutil
cache_dir = "app_cache"
if os.path.exists(cache_dir):
    shutil.rmtree(cache_dir)
    print(f"Deleted cache directory: {cache_dir}")
os.makedirs(cache_dir, exist_ok=True)
print(f"Created cache directory: {cache_dir}")

print("\n" + "=" * 80)
print("BACKEND PREPROCESSING TIMING TEST")
print("=" * 80)

total_start = time.time()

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
print("BACKEND PREPROCESSING SUMMARY")
print("=" * 80)
print(f"  Data Loader:      {data_elapsed:>8.2f}s")
print(f"  Text Processor:   {text_elapsed:>8.2f}s ({text_elapsed/60:>6.2f} min)")
print(f"  Image Processor:  {image_elapsed:>8.2f}s")
print("-" * 80)
print(f"  TOTAL TIME:       {total_elapsed:>8.2f}s ({total_elapsed/60:>6.2f} min)")
print("=" * 80)
print("\n[COMPLETE] All preprocessing finished successfully!")
