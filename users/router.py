import cloudinary.uploader
from fastapi import APIRouter, UploadFile, File

router = APIRouter(prefix="/users")

@router.patch("/avatar")
def upload_avatar(file: UploadFile = File(...)):
    result = cloudinary.uploader.upload(file.file)
    return {"avatar_url": result["secure_url"]}
