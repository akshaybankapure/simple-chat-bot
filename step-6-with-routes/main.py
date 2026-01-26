"""Step 6: FastAPI with Organized Routes

Learn: How to organize routes using APIRouter for better code structure.
"""

import uvicorn
from fastapi import FastAPI
from config.settings import get_settings
from api.routes import router

# Setup
settings = get_settings()

# Create FastAPI app
app = FastAPI(
    title="Simple Chat Bot API - Step 6",
    description="FastAPI with organized routes",
    version="6.0.0",
)

# Include routers
app.include_router(router, prefix="/api/v1", tags=["api"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Simple Chat Bot API",
        "step": 6,
        "description": "FastAPI with organized routes",
        "docs": "/docs"
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
    )

