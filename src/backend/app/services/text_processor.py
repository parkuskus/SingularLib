import numpy as np
import json 
import os
import math 
import re 

# Stopword List

STOPWORDS = set("""
a an and are as at be by for from has he in is it its of on that the to was were will with
""".split())

# Utility Functions
def normalize_text(text: str):
    """
    Menormalisasi teks dengan:
    - lowercase
    - menghapus karakter non-alfabet
    - mengganti tanda baca

    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text= re.sub(r"\s+", " ", text).strip()
    return text

def porter_stem(word):
    """
    Algoritma Porter Stemming.
    """
    if len(word) <= 2 :
        return word 
    
    if word.endswith("sses"):
        return word[:-2]
    elif word.endswith("ies"):
        return word[:-2]
    elif word.endswith("ss"):
        pass 
    elif word.endswith("s"):
        word = word[:-1]

    if word.endswith("eed"):
        word = word[:-1]
    elif word.endswith("ed"):
        base = word[:-2]
        if re.search(r"[aeiou]", base):
            word = base
    elif word.endswith("ing"):
        base = word[:-3] 
        if re.search(r"[aeiou]", base):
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
def build_vocabulary(tokenized_documents):
    """
    Membuat daftar kata unik dari seluruh dokumen.
    tokenized_documents: list[list[str]]
    return : vocab (list), word_to_index (dict)
    """
    vocab_set = set()
    for tokens in tokenized_documents:
        for t in tokens :
            vocab_set.add(t)
    
    vocab = sorted(list(vocab_set))
    word_to_index = {w : i for i, w in enumerate(vocab)}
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