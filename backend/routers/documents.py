from fastapi import APIRouter, UploadFile, File
from typing import List

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # In production, save to Cloud Storage
    return {"filename": file.filename, "status": "uploaded"}

@router.get("/")
async def list_documents():
    return [{"id": "1", "name": "Apple 10-K", "type": "10-K"}]
