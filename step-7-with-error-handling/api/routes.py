"""Step 7: API routes with error handling."""

from fastapi import APIRouter, HTTPException
from utils.exceptions import ValidationError, NotFoundError

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "simple-chat-bot-api"}


@router.get("/test/error/{error_type}")
async def test_error(error_type: str):
    """Test different error types."""
    if error_type == "validation":
        raise ValidationError("This is a validation error")
    elif error_type == "notfound":
        raise NotFoundError("This resource was not found")
    elif error_type == "http":
        raise HTTPException(status_code=400, detail="This is an HTTP exception")
    else:
        return {"message": "No error", "error_type": error_type}

