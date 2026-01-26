"""Step 1: Basic FastAPI Application

This is the simplest version - a basic FastAPI app with a single route.
Learn: How to create a FastAPI app and define routes.
"""

from fastapi import FastAPI

# Create FastAPI app instance
app = FastAPI(
    title="Simple Chat Bot API - Step 1",
    description="Basic FastAPI application",
    version="1.0.0",
)


@app.get("/")
async def root():
    """Root endpoint - returns a simple message."""
    return {
        "message": "Welcome to Simple Chat Bot API",
        "step": 1,
        "description": "Basic FastAPI application"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

