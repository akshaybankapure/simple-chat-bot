"""Step 10: Complete System

This is the complete system with all features:
- FastAPI application
- Configuration management
- Logging
- Error handling
- CORS middleware
- Ollama integration
- ETL service
- MCP server
- All API routes

Learn: How all components work together in a production-ready application.
"""

import uvicorn
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from config.settings import get_settings
from utils.logger import setup_logging, get_logger
from utils.exceptions import BaseAPIException
from api.routes import router

# Setup logging
setup_logging()
logger = get_logger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Simple Chat Bot API - Complete System",
    description="Enterprise-grade backend API with Ollama integration, MCP server, and ETL pipeline",
    version="10.0.0",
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


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup."""
    logger.info("Application starting up")
    settings = get_settings()
    logger.info(
        "Configuration loaded",
        api_host=settings.api_host,
        api_port=settings.api_port,
        ollama_url=settings.ollama_base_url,
    )


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    logger.info("Application shutting down")
    # Close Ollama service client
    from api.routes import ollama_service
    await ollama_service.close()


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Simple Chat Bot API - Complete System",
        "version": "10.0.0",
        "docs": "/docs",
        "step": 10,
    }


if __name__ == "__main__":
    settings = get_settings()
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
        log_level=settings.log_level.lower(),
    )

