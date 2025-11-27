from fastapi import APIRouter, UploadFile, File

router = APIRouter()


@router.post("/")
def search_image(file: UploadFile = File(...)):
    return {"message": "image search OK", "filename": file.filename}
