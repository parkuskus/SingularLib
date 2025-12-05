import numpy as np
import json
import os
import math
import re
import time
from app.services.eigen_utils import lanczos_eigen
from app.services.data_loader import DataLoader

# CONFIG 
K_DIM = 150  # jumlah dimensi LSA
CACHE_DIR = "app_cache"

if not os.path.exists(CACHE_DIR):
    os.makedirs(CACHE_DIR)

# Stopword List

STOPWORDS = set("""
a an and are as at be by for from has he in is it its of on that the to was were will with
""".split())

# Compile regex patterns globally (2-5x faster than recompiling)
REGEX_NON_ALPHA = re.compile(r"[^a-z\s]")
REGEX_WHITESPACE = re.compile(r"\s+")
REGEX_VOWEL = re.compile(r"[aeiou]")

# Stemming cache (3-10x faster for repeated words)
_STEM_CACHE = {}

# Utility Functions
def normalize_text(text: str):
    """
    Menormalisasi teks dengan:
    - lowercase
    - menghapus karakter non-alfabet
    - mengganti tanda baca

    """
    text = text.lower()
    text = REGEX_NON_ALPHA.sub(" ", text)
    text = REGEX_WHITESPACE.sub(" ", text).strip()
    return text

def porter_stem(word):
    """
    Algoritma Porter Stemming dengan cache untuk performa.
    """
    # Check cache first (3-10x faster for repeated words)
    original_word = word
    if original_word in _STEM_CACHE:
        return _STEM_CACHE[original_word]

    if len(word) <= 2:
        _STEM_CACHE[original_word] = word
        return word

    if word.endswith("sses"):
        word = word[:-2]
    elif word.endswith("ies"):
        word = word[:-2]
    elif word.endswith("ss"):
        pass
    elif word.endswith("s"):
        word = word[:-1]

    if word.endswith("eed"):
        word = word[:-1]
    elif word.endswith("ed"):
        base = word[:-2]
        if REGEX_VOWEL.search(base):
            word = base
    elif word.endswith("ing"):
        base = word[:-3]
        if REGEX_VOWEL.search(base):
            word = base

    # Simplifikasi lebih lanjut
    for suffix in ["ational", "tional", "izer", "iveness", "fullness", "ousness", "ality", "ivity", "biliti"]:
        if word.endswith(suffix):
            word = word[: -len(suffix)] + "e"
            break

    for suffix in ["icate", "ative", "alize", "iciti", "ical", "ful", "ness"]:
        if word.endswith(suffix):
            word = word[: -len(suffix)]
            break

    # Cache result before returning
    _STEM_CACHE[original_word] = word
    return word

def tokenize(text: str):
    """
    Tokenisasi teks menjadi daftar kata.
    Menghapus stopwords dan melakukan stemming.
    """
    text = normalize_text(text)
    words = text.split()

    tokens = [] 
    for w in words :
        if w in STOPWORDS:
            continue
        stem = porter_stem(w)
        if len(stem) > 0 :
            tokens.append(stem)
    return tokens

# Vocabulary Builder
def build_vocabulary(tokenized_documents, min_df=5, max_features=10000):
    """
    Membuat daftar kata unik dari seluruh dokumen dengan filter frekuensi dokumen dan jumlah maksimal kata.
    tokenized_documents: list[list[str]]
    return : vocab (list), word_to_index (dict)
    """
    from collections import Counter
    # Hitung document frequency
    df_counter = Counter()
    for tokens in tokenized_documents:
        df_counter.update(set(tokens))
    # Filter kata yang muncul di >= min_df dokumen
    vocab = [w for w, df in df_counter.items() if df >= min_df]
    # Ambil max_features kata paling sering
    vocab = sorted(vocab, key=lambda w: -df_counter[w])[:max_features]
    word_to_index = {w: i for i, w in enumerate(vocab)}
    return vocab, word_to_index

def compute_tf(tokens, word_to_index) :
    """
    Menghitung Term Frequency (TF) untuk satu dokumen.
    """
    tf_vector = np.zeros(len(word_to_index))
    length = len(tokens)

    if length == 0 :
        return tf_vector
    for w in tokens :
        if w in word_to_index :
            idx = word_to_index[w] 
            tf_vector[idx] += 1

    # Normaliasikan dengan panjang dokumen
    tf_vector = tf_vector / length
    return tf_vector

def compute_idf(tokenized_documents, word_to_index):
    """
    Menghitung Inverse Document Frequency (IDF) untuk seluruh korpus.
    """
    N = len(tokenized_documents)
    df = np.zeros(len(word_to_index))

    for tokens in tokenized_documents:
        unique_terms = set(tokens)
        for w in unique_terms:
            if w in word_to_index:
                idx = word_to_index[w]
                df[idx] += 1
    # Hindari pembagian dengan nol
    df[df == 0] = 1e-8

    idf = np.log(N / df)
    return idf 

def build_tfidf_matrix(tokenized_documents, word_to_index, idf):
    """
    Membangun matriks TF-IDF untuk seluruh dokumen.
        rows = dokumen
        cols = term
    """
    N = len(tokenized_documents)
    V = len(word_to_index)
    
    tfidf = np.zeros((N, V))

    for i, tokens in enumerate(tokenized_documents):
        tf = compute_tf(tokens, word_to_index)
        tfidf[i] = tf * idf 

    return tfidf

def compute_svd_from_tfidf(T, k = K_DIM):
    """
    Menghitung SVD dari matriks TF-IDF T menggunakan QR Iteration.
    Mengembalikan V_k, Sigma_k, docs_lsa
    V_k adalah eigenvectors dari T.T @ T yang digunakan untuk proyeksi query
    """
    print("Computing covariance matrix...")
    C = T.T @ T  # covariance matrix (V x V)

    print("Computing eigenvalues and eigenvectors via Lanczos algorithm...")
    eigenvalues, eigenvectors = lanczos_eigen(C, k=k, max_iter=600, tol=1e-6)

    # singular values
    sigma = np.sqrt(np.maximum(eigenvalues, 0))  # (k,)

    # V_k adalah eigenvectors dari C (right singular vectors)
    V_k = eigenvectors  # (V x k)
    Sigma_k = sigma

    # LSA documents in reduced space
    print("Projecting documents to LSA space...")
    docs_lsa = T @ V_k  # (N x k)
    return V_k, Sigma_k, docs_lsa

# Cosine Similarity
def cosine_similarity(vec_a, vec_b):
    """
    Menghitung cosine similarity antara dua vektor atau dua matriks (numpy vektorisasi).
    """
    vec_a = np.atleast_2d(vec_a)
    vec_b = np.atleast_2d(vec_b)
    num = np.dot(vec_a, vec_b.T)
    denom = np.linalg.norm(vec_a, axis=1, keepdims=True) * np.linalg.norm(vec_b, axis=1, keepdims=True).T
    sim = np.divide(num, denom, out=np.zeros_like(num), where=denom!=0)
    if sim.shape == (1, 1):
        return sim[0, 0]
    return sim



# ===========================================================
# MAIN CLASS: TEXT PROCESSOR
# ===========================================================

class TextProcessor:

    def __init__(self, data_loader: DataLoader, k=150):
        self.data_loader = data_loader
        self.k = k

        self.vocab = None
        self.word_to_index = None
        self.idf = None

        self.Sigma_k = None
        self.V_k = None
        self.docs_lsa = None

        self.tokenized_docs = []

    # -----------------------------------
    # MAIN INITIALIZATION
    # -----------------------------------

    def init_text_processor(self):
        total_start_time = time.time()
        print("Initializing Text Processor...")

        # Try loading cache
        if self.load_cache():
            cache_load_time = time.time() - total_start_time
            print(f"Loaded text processor from cache. (Time: {cache_load_time:.2f}s)")
            # beri tahu Pylance bahwa variabel tidak None
            assert self.Sigma_k is not None
            assert self.V_k is not None
            assert self.docs_lsa is not None
            assert self.idf is not None
            assert self.vocab is not None
            return

        print("Tokenizing documents (parallel)...")
        tokenize_start = time.time()
        import concurrent.futures
        docs = [d for d in self.data_loader.documents if d.strip()]
        with concurrent.futures.ThreadPoolExecutor() as executor:
            self.tokenized_docs = list(executor.map(tokenize, docs))
        tokenize_elapsed = time.time() - tokenize_start
        print(f"  [TIME] Tokenization time: {tokenize_elapsed:.2f}s")

        print("Building vocabulary...")
        vocab_start = time.time()
        # Batasi vocabulary agar matriks tidak terlalu besar
        self.vocab, self.word_to_index = build_vocabulary(self.tokenized_docs, min_df=5, max_features=10000)
        vocab_elapsed = time.time() - vocab_start
        print(f"  [TIME] Vocabulary building time: {vocab_elapsed:.2f}s")

        print("Computing IDF...")
        idf_start = time.time()
        self.idf = compute_idf(self.tokenized_docs, self.word_to_index)
        idf_elapsed = time.time() - idf_start
        print(f"  [TIME] IDF computation time: {idf_elapsed:.2f}s")

        print("Building TF-IDF matrix...")
        tfidf_start = time.time()
        T = build_tfidf_matrix(self.tokenized_docs, self.word_to_index, self.idf)
        tfidf_elapsed = time.time() - tfidf_start
        print(f"  [TIME] TF-IDF matrix building time: {tfidf_elapsed:.2f}s")

        print("Running SVD via QR...")
        svd_start = time.time()
        self.V_k, self.Sigma_k, self.docs_lsa = compute_svd_from_tfidf(T, self.k)
        svd_elapsed = time.time() - svd_start
        print(f"  [TIME] SVD computation time: {svd_elapsed:.2f}s ({svd_elapsed/60:.2f} min)")

        print("Saving cache...")
        cache_start = time.time()
        self.save_cache()
        cache_elapsed = time.time() - cache_start
        print(f"  [TIME] Cache saving time: {cache_elapsed:.2f}s")

        total_elapsed = time.time() - total_start_time
        print("\n" + "=" * 70)
        print("TEXT PREPROCESSING TIMING SUMMARY:")
        print("=" * 70)
        print(f"  [TIME] Tokenization: {tokenize_elapsed:.2f}s")
        print(f"  [TIME] Vocabulary Building: {vocab_elapsed:.2f}s")
        print(f"  [TIME] IDF Computation: {idf_elapsed:.2f}s")
        print(f"  [TIME] TF-IDF Matrix Building: {tfidf_elapsed:.2f}s")
        print(f"  [TIME] SVD Computation: {svd_elapsed:.2f}s ({svd_elapsed/60:.2f} min)")
        print(f"  [TIME] Cache Saving: {cache_elapsed:.2f}s")
        print(f"  [TIME] TOTAL PREPROCESSING TIME: {total_elapsed:.2f}s ({total_elapsed/60:.2f} min)")
        print("=" * 70 + "\n")

        print("Text Processor initialized.")
    
    

    # -----------------------------------
    # CACHE SYSTEM
    # -----------------------------------

    def save_cache(self):
        if self.vocab is not None:
            np.save(os.path.join(CACHE_DIR, "vocab.npy"), np.array(self.vocab, dtype=object))
        if self.idf is not None:
            np.save(os.path.join(CACHE_DIR, "idf.npy"), self.idf)
        if self.Sigma_k is not None:
            np.save(os.path.join(CACHE_DIR, "Sigma_k.npy"), self.Sigma_k)
        if self.V_k is not None:
            np.save(os.path.join(CACHE_DIR, "V_k.npy"), self.V_k)
        if self.docs_lsa is not None:
            np.save(os.path.join(CACHE_DIR, "docs_lsa.npy"), self.docs_lsa)

    def load_cache(self):
        try:
            vocab_path = os.path.join(CACHE_DIR, "vocab.npy")
            if not os.path.exists(vocab_path):
                print("[CACHE] vocab.npy not found")
                return False

            self.vocab = np.load(vocab_path, allow_pickle=True).tolist()
            self.word_to_index = {w: i for i, w in enumerate(self.vocab)}

            self.idf = np.load(os.path.join(CACHE_DIR, "idf.npy"))
            self.Sigma_k = np.load(os.path.join(CACHE_DIR, "Sigma_k.npy"))
            self.V_k = np.load(os.path.join(CACHE_DIR, "V_k.npy"))
            self.docs_lsa = np.load(os.path.join(CACHE_DIR, "docs_lsa.npy"))

            # Pylance fix: pastikan bukan None
            assert self.vocab is not None
            assert self.idf is not None
            assert self.Sigma_k is not None
            assert self.V_k is not None
            assert self.docs_lsa is not None

            return True
        except Exception as e:
            print(f"[CACHE] Error loading cache: {e}")
            return False


    # -----------------------------------
    # QUERY SEARCH
    # -----------------------------------

    def query_to_lsa(self, query: str):
        assert self.word_to_index is not None
        assert self.idf is not None
        assert self.V_k is not None
        assert self.Sigma_k is not None
        tokens = tokenize(query)
        q_tf = compute_tf(tokens, self.word_to_index)
        q_tfidf = q_tf * self.idf
        q_lsa = (q_tfidf @ self.V_k) / self.Sigma_k
        return q_lsa

    def search(self, query: str, top_k=10):
        if self.docs_lsa is None:
            return []
        q_lsa = self.query_to_lsa(query)
        # vektorisasi: hitung similarity seluruh dokumen sekaligus
        sims = cosine_similarity(q_lsa, self.docs_lsa)
        sims = sims.flatten()
        top_idx = np.argsort(sims)[::-1][:top_k]
        results = []
        for idx in top_idx:
            results.append({
                "book_id": self.data_loader.book_ids[idx],
                "similarity": float(sims[idx])
            })
        return results