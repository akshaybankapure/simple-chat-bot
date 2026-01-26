"""Step 2: FastAPI with Configuration Management

Learn: How to manage configuration using Pydantic Settings.
"""

from fastapi import FastAPI
from config.settings import get_settings

# Get settings
settings = get_settings()

# Create FastAPI app
app = FastAPI(
    title="Simple Chat Bot API - Step 2",
    description="FastAPI with configuration management",
    version="2.0.0",
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Simple Chat Bot API",
        "step": 2,
        "description": "FastAPI with configuration management",
        "config": {
            "host": settings.api_host,
            "port": settings.api_port,
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/config")
async def get_config():
    """Get current configuration (non-sensitive)."""
    return {
        "api_host": settings.api_host,
        "api_port": settings.api_port,
        "log_level": settings.log_level,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
    )

