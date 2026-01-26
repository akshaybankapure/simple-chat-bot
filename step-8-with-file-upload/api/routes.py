"""Step 8: API routes with file upload functionality."""

from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from config.settings import get_settings
from utils.exceptions import ValidationError

router = APIRouter()
settings = get_settings()


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "simple-chat-bot-api"}


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    Upload a file with validation.
    
    Learn: How to handle file uploads, validate file types and sizes.
    """
    # Validate file extension
    allowed_extensions = [".txt", ".pdf", ".jpg", ".png"]
    file_ext = Path(file.filename).suffix.lower()
    
    if file_ext not in allowed_extensions:
        raise ValidationError(
            f"File type {file_ext} not allowed. Allowed: {', '.join(allowed_extensions)}"
        )
    
    # Validate file size (max 10MB)
    max_size = 10 * 1024 * 1024  # 10MB
    content = await file.read()
    
    if len(content) > max_size:
        raise ValidationError(f"File too large. Maximum size: 10MB")
    
    # Save file
    upload_dir = Path(settings.upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    
    file_path = upload_dir / file.filename
    with open(file_path, "wb") as f:
        f.write(content)
    
    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "size": len(content),
        "path": str(file_path),
    }

