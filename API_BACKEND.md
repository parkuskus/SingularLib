# Dokumentasi API Backend Digital Library

## Cara Menjalankan Backend

1. Masuk ke folder backend:
   ```bash
   cd src/backend
   ```
2. Jalankan server FastAPI:
   ```bash
   uvicorn app.main:app --reload
   ```
3. Tunggu hingga muncul pesan "✅ Backend is ready!"

---

## Endpoint API

### 1. Search Buku
- **URL:** `/search/?query={query}`
- **Method:** GET
- **Query Params:**
  - `query` (string, wajib): kata kunci pencarian
  - `top_k` (int, opsional, default 10): jumlah hasil teratas
- **Contoh Request:**
  ```
  GET http://localhost:8000/search/?query=magic
  ```
- **Contoh Response:**
  ```json
  {
    "query": "magic",
    "count": 10,
    "results": [
      {
        "book_id": "1",
        "similarity": 0.123,
        "title": "Judul Buku",
        "cover": "path/ke/cover.jpg"
      },
      ...
    ]
  }
  ```

### 2. Daftar Buku
- **URL:** `/books/`
- **Method:** GET
- **Contoh Request:**
  ```
  GET http://localhost:8000/books/
  ```
- **Contoh Response:**
  ```json
  {
    "total": 123,
    "books": [
      {
        "id": "1",
        "title": "Judul Buku",
        "cover": "path/ke/cover.jpg"
      },
      ...
    ]
  }
  ```

### 3. Detail Buku
- **URL:** `/books/{id}`
- **Method:** GET
- **Contoh Request:**
  ```
  GET http://localhost:8000/books/1
  ```
- **Contoh Response:**
  ```json
  {
    "id": "1",
    "title": "Judul Buku",
    "cover": "path/ke/cover.jpg",
    "content": "Isi buku ..."
  }
  ```

---

## Catatan
- Endpoint dapat diakses dari frontend (CORS sudah diaktifkan).
- Startup pertama kali bisa lama karena proses inisialisasi, selanjutnya cepat karena cache.
- Jika ada pertanyaan, silakan hubungi tim backend.
