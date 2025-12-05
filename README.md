[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/WQhgEYKW)
# Template Tugas Besar 2 Aljabar Linier dan Geometri

## How to Develop
The template base file structure is as below
```
root
├───data
├───docs
├───src
│   ├───backend
│   └───frontend
├───test
├───.gitignore
├───README.md
└───LICENSE
```

### Purpose of each directory
1. `data`: to store application data, this should include huge datasets that is used in the applicaiton
2. `docs`: to store final report and other documents
3. `src`: to store source code of the application. Includes `frontend` and `backend` to store each respective component of the app
4. `test`: to store test cases

# SingularLib (SingularLib)

## Description
SingularLib is a book search and exploration application that supports text-based search and image-similarity search for book covers. The frontend is built with Next.js / React and the backend uses FastAPI / Python. The backend includes text and image processing pipelines (PCA/SVD, k-NN indexing) designed for experiments in linear algebra and geometry.

## Features
- Title search (text search)
- Cover-image similarity search (image-based)
- Pagination and result display with similarity scores
- Cache for image index (app_cache) to speed up image queries
- Public API endpoints: `/books`, `/search/title`, `/search/image`

## Installation

### Requirements
- Node.js (LTS recommended)
- Python 3.11+
- pip, virtualenv
- Docker & docker-compose (optional)
- WSL2 (recommended on Windows for Docker Desktop)
- Backend Python dependencies: `src/backend/requirements.txt`
- Frontend Node dependencies: `src/frontend/package.json`

### Run locally
1. Backend (virtualenv)
   ```powershell
   cd src/backend
   python -m venv .venv
   .\.venv\Scripts\Activate
   pip install -r requirements.txt
   uvicorn app.main:app --reload
   ```

2. Frontend
   ```powershell
   cd src/frontend
   npm install
   npm run dev
   ```

3. With Docker (optional)
   ```powershell
   # from project root
   docker compose up --build
   ```

Note: If you encounter a 500 error on image search due to vector-dimension mismatch, remove the image cache files in `src/backend/app_cache` and restart the backend so the cache is rebuilt with the current preprocessing configuration (e.g. `IMG_SIZE`).

## Contributors
| Name | Student ID |
|---|---|
| Stevanus Agustaf Wongso | (13524020) |
| Vincent Rionarlie | (13524031) |
| Muhammad Aufar Rizqi Kusuma | (13524061) |

## Directory structure (highlights)
- `data/` — large datasets used by the app (images, metadata)
- `src/backend/` — FastAPI app, image/text processing services, PCA/SVD utilities, `app_cache`
- `src/frontend/` — Next.js / React UI (components like `SearchGrid.tsx`, `BookCard`)
- `test/` — test cases and test scripts
- `docs/` — reports and documentation
- `README.md`, `LICENSE` — project documentation and license

## How to contribute
1. Fork the repository and create a branch `feature/your-feature` or `fix/your-fix`.
2. Run the app locally and add tests for changes when applicable.
3. Commit with clear messages and open a pull request against `main`.
4. Include a description of changes and verification steps in the PR.

Guidelines:
- Keep changes modular and add tests for pipeline changes.
- If changing image preprocessing (`IMG_SIZE`), include cache migration instructions or automation to rebuild `app_cache`.
- Add logging for long-running operations and detailed error messages for numeric pipeline errors.

## License
See the `LICENSE` file in the repository root for license details.