"""Step 7: FastAPI with Error Handling and Middleware

Learn: How to handle errors gracefully and add middleware (CORS, logging).
"""

import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from config.settings import get_settings
from utils.exceptions import BaseAPIException
from api.routes import router

# Setup
settings = get_settings()

# Create FastAPI app
app = FastAPI(
    title="Simple Chat Bot API - Step 7",
    description="FastAPI with error handling and middleware",
    version="7.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router, prefix="/api/v1", tags=["api"])


# Custom exception handler
@app.exception_handler(BaseAPIException)
async def api_exception_handler(request: Request, exc: BaseAPIException):
    """Handle custom API exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.message},
    )


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Simple Chat Bot API",
        "step": 7,
        "description": "FastAPI with error handling and middleware"
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
    )

