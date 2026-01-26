"""Step 3: FastAPI with Ollama Service

Learn: How to integrate with external services (Ollama LLM).
"""

from fastapi import FastAPI
from config.settings import get_settings
from services.ollama_service import OllamaService

# Get settings
settings = get_settings()

# Initialize Ollama service
ollama_service = OllamaService()

# Create FastAPI app
app = FastAPI(
    title="Simple Chat Bot API - Step 3",
    description="FastAPI with Ollama integration",
    version="3.0.0",
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Simple Chat Bot API",
        "step": 3,
        "description": "FastAPI with Ollama integration"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/health/ollama")
async def ollama_health():
    """Check Ollama connection health."""
    is_healthy = await ollama_service.health_check()
    if is_healthy:
        return {"status": "connected", "ollama_url": settings.ollama_base_url}
    return {"status": "disconnected", "message": "Ollama is not available"}


@app.get("/ollama/models")
async def list_ollama_models():
    """List available Ollama models."""
    try:
        models = await ollama_service.list_models()
        return {"models": models}
    except Exception as e:
        return {"error": str(e)}


@app.post("/ollama/generate")
async def generate_text(prompt: str, model: str = None):
    """Generate text using Ollama."""
    try:
        response = await ollama_service.generate(
            prompt=prompt,
            model=model,
        )
        return response
    except Exception as e:
        return {"error": str(e)}


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    await ollama_service.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
    )

