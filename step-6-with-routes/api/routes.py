"""Step 6: API route definitions using APIRouter.

Learn: How to organize routes using APIRouter for modular code structure.
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "simple-chat-bot-api"}


@router.get("/test")
async def test_endpoint():
    """Test endpoint."""
    return {"message": "Routes are working!", "step": 6}

