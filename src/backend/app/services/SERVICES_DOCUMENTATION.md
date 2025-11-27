# Services Folder Documentation

This document lists all utility functions and classes in the `services` folder of the backend.

---

## 📁 eigen_utils.py

**Purpose:** Eigenvalue/eigenvector computation utilities using QR decomposition and Lanczos algorithm.

### Functions:

#### `modified_gram_schmidt(A)`
- **Input:** Matrix `A` (m × n numpy array)
- **Output:** `Q` (orthonormal columns), `R` (upper triangular matrix)
- **What it does:** Performs Modified Gram-Schmidt orthonormalization to decompose `A = QR`. Iteratively orthogonalizes columns of A and stores projection coefficients in R. Handles linearly dependent columns by setting them to zero.

#### `lanczos_eigen(A, k=10, max_iter=1000, tol=1e-8, verbose=False)`
- **Input:** 
  - `A`: Symmetric matrix
  - `k`: Number of eigenvalues/eigenvectors to compute (default: 10)
  - `max_iter`: Maximum iterations (currently unused)
  - `tol`: Convergence tolerance (default: 1e-8)
  - `verbose`: Verbose output flag (currently unused)
- **Output:** Tuple `(eigenvalues, eigenvectors)` where eigenvalues is (k,) array and eigenvectors is (n, k) array
- **What it does:** Approximates the k largest eigenvalues and eigenvectors of a symmetric matrix using the Lanczos algorithm. Builds a Krylov subspace, constructs a tridiagonal matrix, solves the smaller eigenvalue problem, then transforms back to original space.

#### `qr_eigen`
- **Type:** Alias
- **What it does:** Alias for `lanczos_eigen` for backward compatibility.

---

## 📁 data_loader.py

**Purpose:** Loads and manages book metadata and text documents from the data directory.

### Class: `DataLoader`

#### `__init__(self, data_dir: str)`
- **What it does:** Initializes DataLoader with paths to mapper.json, txt directory, and covers directory. Sets up empty containers for books metadata, documents, and book_ids.

#### `load_mapper(self)`
- **What it does:** Loads `mapper.json` file and parses book metadata. Handles both formats: with "root" field or direct dictionary. Stores book information (title, cover path, txt path) in `self.books` dictionary keyed by book ID.

#### `load_documents(self)`
- **What it does:** Loads all text documents from the txt directory in sorted order (by book ID). Populates `self.documents` (list of raw text) and `self.book_ids` (list of IDs matching document order).

#### `get_all_books(self)`
- **Output:** List of dictionaries with keys: `id`, `title`, `cover`
- **What it does:** Returns metadata for all books, formatted for API endpoint `/books`.

#### `get_book(self, book_id: str)`
- **Input:** Book ID (string)
- **Output:** Dictionary with book metadata or None if not found
- **What it does:** Retrieves metadata for a specific book by ID.

### Module-level Functions:

#### `init_data_loader()`
- **Output:** DataLoader instance
- **What it does:** Singleton initializer. Creates and initializes a global DataLoader instance, loads mapper and documents. Returns the instance. Can be called multiple times safely (returns existing instance).

#### `get_data_loader()`
- **Output:** DataLoader instance
- **What it does:** Returns the global DataLoader instance. Raises RuntimeError if not initialized yet.

---

## 📁 text_processor.py

**Purpose:** Text processing pipeline for TF-IDF and Latent Semantic Analysis (LSA) using SVD.

### Utility Functions:

#### `normalize_text(text: str)`
- **Input:** Raw text string
- **Output:** Normalized text string
- **What it does:** Normalizes text by converting to lowercase, removing non-alphabetic characters, and collapsing whitespace.

#### `porter_stem(word)`
- **Input:** Word string
- **Output:** Stemmed word string
- **What it does:** Implements simplified Porter stemming algorithm. Removes common suffixes like "ed", "ing", "s", "es", and various other suffixes to reduce words to their root form.

#### `tokenize(text: str)`
- **Input:** Text string
- **Output:** List of token strings
- **What it does:** Tokenizes text by normalizing, splitting into words, removing stopwords, and applying Porter stemming. Returns list of processed tokens.

#### `build_vocabulary(tokenized_documents, min_df=5, max_features=10000)`
- **Input:** 
  - `tokenized_documents`: List of lists of tokens
  - `min_df`: Minimum document frequency threshold (default: 5)
  - `max_features`: Maximum vocabulary size (default: 10000)
- **Output:** Tuple `(vocab, word_to_index)` where vocab is list of words and word_to_index is dictionary mapping word to index
- **What it does:** Builds vocabulary from tokenized documents. Filters words that appear in fewer than `min_df` documents, then selects top `max_features` most frequent words. Returns vocabulary list and mapping dictionary.

#### `compute_tf(tokens, word_to_index)`
- **Input:** 
  - `tokens`: List of token strings
  - `word_to_index`: Dictionary mapping words to indices
- **Output:** TF vector (numpy array)
- **What it does:** Computes Term Frequency (TF) for a single document. Counts occurrences of each word in vocabulary, then normalizes by document length.

#### `compute_idf(tokenized_documents, word_to_index)`
- **Input:** 
  - `tokenized_documents`: List of lists of tokens
  - `word_to_index`: Dictionary mapping words to indices
- **Output:** IDF vector (numpy array)
- **What it does:** Computes Inverse Document Frequency (IDF) for entire corpus. Calculates log(N/df) for each word where N is total documents and df is document frequency.

#### `build_tfidf_matrix(tokenized_documents, word_to_index, idf)`
- **Input:** 
  - `tokenized_documents`: List of lists of tokens
  - `word_to_index`: Dictionary mapping words to indices
  - `idf`: IDF vector
- **Output:** TF-IDF matrix (numpy array, shape: N × V where N=documents, V=vocabulary size)
- **What it does:** Builds TF-IDF matrix for all documents. Each row is a document, each column is a term. Values are TF × IDF.

#### `compute_svd_from_tfidf(T, k=K_DIM)`
- **Input:** 
  - `T`: TF-IDF matrix
  - `k`: Number of dimensions for LSA (default: 150)
- **Output:** Tuple `(U_k, Sigma_k, V_k, docs_lsa)`
- **What it does:** Computes SVD of TF-IDF matrix using Lanczos algorithm. Computes covariance matrix C = T^T @ T, finds k largest eigenvalues/eigenvectors, extracts singular values, and projects documents to LSA space.

#### `cosine_similarity(vec_a, vec_b)`
- **Input:** Two vectors or matrices (numpy arrays)
- **Output:** Cosine similarity value or matrix
- **What it does:** Computes cosine similarity between vectors/matrices using vectorized operations. Formula: dot(a,b) / (||a|| * ||b||).

### Class: `TextProcessor`

#### `__init__(self, data_loader: DataLoader, k=150)`
- **What it does:** Initializes TextProcessor with data loader and LSA dimension k. Sets up empty containers for vocab, word_to_index, idf, SVD components (U_k, Sigma_k, V_k), and LSA document vectors.

#### `init_text_processor(self)`
- **What it does:** Main initialization method. Tries to load from cache first. If cache fails, tokenizes documents (in parallel), builds vocabulary, computes IDF, builds TF-IDF matrix, runs SVD, and saves cache.

#### `save_cache(self)`
- **What it does:** Saves all computed components (vocab, idf, U_k, Sigma_k, V_k, docs_lsa) to .npy files in `app_cache` directory.

#### `load_cache(self)`
- **Output:** Boolean (True if successful, False otherwise)
- **What it does:** Loads all cached components from .npy files. Returns True if all files exist and load successfully, False otherwise.

#### `query_to_lsa(self, query: str)`
- **Input:** Query text string
- **Output:** LSA vector (numpy array)
- **What it does:** Converts a text query to LSA space. Tokenizes query, computes TF, multiplies by IDF, then projects to LSA space using V_k and Sigma_k.

#### `search(self, query: str, top_k=10)`
- **Input:** 
  - `query`: Search query string
  - `top_k`: Number of results to return (default: 10)
- **Output:** List of dictionaries with keys: `book_id`, `similarity`
- **What it does:** Searches for documents similar to query. Converts query to LSA space, computes cosine similarity with all documents, returns top_k most similar results sorted by similarity.

---

## 📁 text_processor_initializer.py

**Purpose:** Singleton manager for TextProcessor initialization and access.

### Module-level Variables:

#### `text_processor`
- **Type:** `TextProcessor | None`
- **What it does:** Global instance variable to store the single TextProcessor instance.

### Functions:

#### `init_text_processor(k_dim: int = 150)`
- **Input:** `k_dim`: LSA dimension (default: 150)
- **Output:** TextProcessor instance
- **What it does:** Initializes the global TextProcessor. First initializes DataLoader, then creates TextProcessor with specified k_dim and calls `init_text_processor()`. Returns the instance.

#### `get_text_processor()`
- **Output:** TextProcessor instance
- **What it does:** Returns the global TextProcessor instance. Raises RuntimeError if not initialized yet.

---

## 📁 image_loader.py

**Purpose:** Image preprocessing utilities for converting images to feature vectors.

### Functions:

#### `preprocess_image_from_path(path: str, to_gray: bool = True)`
- **Input:** 
  - `path`: File path to image
  - `to_gray`: Whether to convert to grayscale (default: True)
- **Output:** 1D numpy array (float)
- **What it does:** Loads image from file path, then calls `preprocess_pil_image()` to process it.

#### `preprocess_pil_image(img: Image.Image, to_gray=True)`
- **Input:** 
  - `img`: PIL Image object
  - `to_gray`: Whether to convert to grayscale (default: True)
- **Output:** 1D numpy array (float, normalized 0-1)
- **What it does:** Preprocesses PIL Image: converts to RGB, resizes to 64×64, and either converts to grayscale using Rec.709 luminance weights (0.2126 R + 0.7152 G + 0.0722 B) or keeps RGB. Normalizes pixel values to 0-1 range and flattens to 1D vector.

#### `image_from_bytes(data: bytes) -> Image.Image`
- **Input:** Raw image bytes
- **Output:** PIL Image object (RGB)
- **What it does:** Loads image from raw bytes and converts to RGB format.

#### `dhash(image: Image.Image, hash_size: int = 8) -> np.uint64`
- **Input:** 
  - `image`: PIL Image object
  - `hash_size`: Hash size (default: 8, produces 64-bit hash)
- **Output:** uint64 hash value
- **What it does:** Computes difference hash (dHash) for image. Converts to RGB, computes Rec.709 luminance, resizes to (hash_size+1) × hash_size, compares adjacent pixels horizontally, and encodes differences as bits in a uint64 value.

#### `color_histogram(image: Image.Image, bins_per_channel: int = 64) -> np.ndarray`
- **Input:** 
  - `image`: PIL Image object
  - `bins_per_channel`: Number of histogram bins per RGB channel (default: 64)
- **Output:** 1D numpy array (float32, length = 3 × bins_per_channel, L2-normalized)
- **What it does:** Computes concatenated RGB color histogram. Creates histogram for each channel (R, G, B) with specified bins, concatenates them, and L2-normalizes the result.

#### `extract_features_from_bytes(data: bytes, bins_per_channel: int = 64)`
- **Input:** 
  - `data`: Raw image bytes
  - `bins_per_channel`: Histogram bins per channel (default: 64)
- **Output:** Dictionary with keys: `dhash` (uint64), `hist` (1D numpy array)
- **What it does:** Extracts both dHash and color histogram features from image bytes. Returns dictionary containing both feature types.

#### `extract_features_from_path(path: str, bins_per_channel: int = 64)`
- **Input:** 
  - `path`: File path to image
  - `bins_per_channel`: Histogram bins per channel (default: 64)
- **Output:** Dictionary with keys: `dhash` (uint64), `hist` (1D numpy array)
- **What it does:** Extracts both dHash and color histogram features from image file. Returns dictionary containing both feature types.

---

## 📁 image_processor.py

**Purpose:** Image search engine (currently placeholder/stub implementation).

### Class: `ImageSearchEngine`

#### `__init__(self)`
- **What it does:** Initializes ImageSearchEngine with empty `image_vectors` attribute.

#### `load(self)`
- **What it does:** Placeholder method (currently does nothing).

#### `search(self, img_bytes)`
- **Input:** Image bytes
- **Output:** Empty list
- **What it does:** Placeholder method (currently returns empty list).

---

## Summary

- **eigen_utils.py**: 2 functions (Gram-Schmidt, Lanczos eigenvalue computation)
- **data_loader.py**: 1 class (6 methods) + 2 module functions
- **text_processor.py**: 9 utility functions + 1 class (6 methods)
- **text_processor_initializer.py**: 2 functions (singleton management)
- **image_loader.py**: 6 functions (image preprocessing and feature extraction)
- **image_processor.py**: 1 class (3 methods, currently stubs)

**Total:** ~30+ functions/methods across 6 files.

