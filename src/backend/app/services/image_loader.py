import numpy as np
from PIL import Image
import io

# TO USE ORIGINAL IMAGE SIZE: Change the line below to: IMG_SIZE = None
IMG_SIZE = (16, 16)  # Fixed size: 64x64 pixels


def preprocess_image_from_path(path: str, to_gray: bool = True):
    """
    Load gambar dari path, ubah ukuran, dan normalisasi.
    Output: vektor 1D float.
    """
    img = Image.open(path)
    return preprocess_pil_image(img, to_gray)


def preprocess_pil_image(img: Image.Image, to_gray=True):
    """
    Preprocess objek PIL.Image:
    - grayscale/RGB
    - resize (64x64 by default, or original size if IMG_SIZE is None)
    - normalisasi pixel menjadi 0..1
    - flatten dengan column-major order (sesuai Equation 3)
    
    Sesuai dokumentasi:
    - Matrix A (m × n) diubah menjadi vektor kolom x (mn × 1)
    - dengan cara menggabungkan setiap kolom matriks A secara berurutan
    - x = [a_11, a_21, ..., a_m1, a_12, a_22, ..., a_m2, ..., a_1n, a_2n, ..., a_mn]^T
    """

    # Use fixed size (64x64) or original size if IMG_SIZE is None
    target_size = IMG_SIZE if IMG_SIZE is not None else img.size  # (width, height)

    # normalize and resize
    if to_gray:
        # Use Rec.709 luminance: I = 0.2126 R + 0.7152 G + 0.0722 B
        img = img.convert("RGB").resize(target_size, Image.Resampling.LANCZOS)
        arr = np.asarray(img, dtype=np.float32)
        R = arr[..., 0]
        G = arr[..., 1]
        B = arr[..., 2]
        I = 0.2126 * R + 0.7152 * G + 0.0722 * B
        I = I / 255.0
        # Column-major flattening (Fortran-style): concatenate columns
        # I adalah (height, width), kita ingin flatten column-major
        return I.flatten('F')  # 'F' = Fortran-style (column-major)
    else:
        img = img.convert("RGB").resize(target_size, Image.Resampling.LANCZOS)
        arr = np.asarray(img, dtype=np.float32) / 255.0
        # Untuk RGB, flatten dengan column-major per channel
        # Shape: (height, width, channels)
        # Kita flatten menjadi (height*width*channels,) dengan column-major
        h, w, c = arr.shape
        # Reshape untuk flatten column-major: transpose dulu lalu flatten
        arr_reshaped = arr.reshape(h * w, c)
        return arr_reshaped.flatten('F')


# --- Image feature helpers (dHash + color histogram) ---
def image_from_bytes(data: bytes) -> Image.Image:
    """Load image from raw bytes and convert to RGB."""
    return Image.open(io.BytesIO(data)).convert("RGB")


def dhash(image: Image.Image, hash_size: int = 8) -> np.uint64:
    """
    Compute difference hash (dHash) for given PIL image.
    Returns a uint64 value representing the bits (for hash_size=8 => 64 bits).
    """
    # convert to RGB, compute Rec.709 luminance, then resize
    # We compute luminance with Rec.709: I = 0.2126 R + 0.7152 G + 0.0722 B
    img_rgb = image.convert("RGB").resize(
        (hash_size + 1, hash_size), Image.Resampling.LANCZOS
    )
    arr = np.asarray(img_rgb, dtype=np.float32)
    R = arr[..., 0]
    G = arr[..., 1]
    B = arr[..., 2]
    lum = 0.2126 * R + 0.7152 * G + 0.0722 * B
    lum_uint8 = np.clip(np.rint(lum), 0, 255).astype(np.uint8)
    diff = lum_uint8[:, 1:] > lum_uint8[:, :-1]
    bits = diff.flatten()
    # Vectorized bit packing (10-20x faster than Python loop)
    val = np.packbits(bits, bitorder='big')
    return np.uint64(int.from_bytes(val.tobytes(), byteorder='big'))


def color_histogram(image: Image.Image, bins_per_channel: int = 64) -> np.ndarray:
    """
    Compute concatenated RGB histogram, L2-normalized.
    Returns a 1D float32 numpy array of length 3*bins_per_channel.
    """
    img = image.convert("RGB")
    arr = np.asarray(img)
    hists = []
    for c in range(3):
        h, _ = np.histogram(arr[..., c], bins=bins_per_channel, range=(0, 255))
        hists.append(h.astype(np.float32))
    hist = np.concatenate(hists)
    norm = np.linalg.norm(hist)
    if norm > 0:
        hist /= norm
    return hist


def extract_features_from_bytes(data: bytes, bins_per_channel: int = 64):
    """Return dictionary with 'dhash' (uint64) and 'hist' (1D numpy array) from image bytes."""
    img = image_from_bytes(data)
    return {
        "dhash": dhash(img),
        "hist": color_histogram(img, bins_per_channel=bins_per_channel),
    }


def preprocess_and_extract_features(path: str, to_gray: bool = True, bins_per_channel: int = 64):
    """
    Load image once and return both preprocessed vector and features.
    Avoids duplicate Image.open() calls - 2x faster than separate calls.

    Returns:
        tuple: (preprocessed_vector, features_dict)
    """
    img = Image.open(path)
    vec = preprocess_pil_image(img, to_gray)
    img_rgb = img.convert("RGB") if img.mode != "RGB" else img
    feats = {
        "dhash": dhash(img_rgb),
        "hist": color_histogram(img_rgb, bins_per_channel=bins_per_channel),
    }
    return vec, feats


def extract_features_from_path(path: str, bins_per_channel: int = 64):
    """Return features for image located at `path`."""
    img = Image.open(path).convert("RGB")
    return {
        "dhash": dhash(img),
        "hist": color_histogram(img, bins_per_channel=bins_per_channel),
    }
