from fastapi import APIRouter, UploadFile, File
from controllers.ingestion_controller import process_image,process_file

router = APIRouter(prefix="/upload")

@router.post("/image")
async def upload_image(file: UploadFile = File(...)):
    return await process_image(file)
@router.post("/file")
async def upload_file(file: UploadFile = File(...)):
    return await process_file(file)