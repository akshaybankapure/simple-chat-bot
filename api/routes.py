"""API route definitions."""

from pathlib import Path
from typing import List, Optional, Dict, Any

from fastapi import APIRouter, UploadFile, File, HTTPException, Query

from services.ollama_service import OllamaService
from services.etl_service import ETLService
from mcp.server import MCPServer
from utils.logger import get_logger
from config.settings import get_settings

router = APIRouter()
logger = get_logger(__name__)
settings = get_settings()

# Initialize services
ollama_service = OllamaService()
etl_service = ETLService()
mcp_server = MCPServer()


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "simple-chat-bot-api"}


@router.get("/health/ollama")
async def ollama_health():
    """Check Ollama connection health."""
    is_healthy = await ollama_service.health_check()
    if is_healthy:
        return {"status": "connected", "ollama_url": settings.ollama_base_url}
    raise HTTPException(status_code=503, detail="Ollama is not available")


@router.get("/health/mcp")
async def mcp_health():
    """Check MCP server health."""
    health = await mcp_server.health_check()
    return health


# Ollama endpoints
@router.get("/ollama/models")
async def list_ollama_models():
    """List available Ollama models."""
    try:
        models = await ollama_service.list_models()
        return {"models": models}
    except Exception as e:
        logger.error("Failed to list models", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ollama/generate")
async def generate_text(
    prompt: str,
    model: Optional[str] = None,
    system: Optional[str] = None,
    temperature: float = 0.7,
    top_p: float = 0.9,
):
    """Generate text using Ollama."""
    try:
        response = await ollama_service.generate(
            prompt=prompt,
            model=model,
            system=system,
            temperature=temperature,
            top_p=top_p,
        )
        return response
    except Exception as e:
        logger.error("Generation failed", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ollama/chat")
async def chat(
    messages: List[Dict[str, str]],
    model: Optional[str] = None,
    temperature: float = 0.7,
):
    """Chat with Ollama using message history."""
    try:
        response = await ollama_service.chat(
            messages=messages,
            model=model,
            temperature=temperature,
        )
        return response
    except Exception as e:
        logger.error("Chat failed", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


# ETL endpoints
@router.post("/etl/upload")
async def upload_excel(file: UploadFile = File(...)):
    """Upload Excel file for processing."""
    try:
        # Save uploaded file
        upload_path = Path(settings.upload_dir) / file.filename
        with open(upload_path, "wb") as f:
            content = await file.read()
            f.write(content)

        logger.info("File uploaded", filename=file.filename, size=len(content))
        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "path": str(upload_path),
        }
    except Exception as e:
        logger.error("Upload failed", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/etl/metadata/{filename}")
async def get_file_metadata(filename: str):
    """Get metadata about an uploaded Excel file."""
    try:
        file_path = Path(settings.upload_dir) / filename
        metadata = etl_service.get_file_metadata(file_path)
        return metadata
    except Exception as e:
        logger.error("Failed to get metadata", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/etl/process/{filename}")
async def process_excel(
    filename: str,
    sheet_name: Optional[str] = None,
    chunked: bool = True,
    transformations: Optional[Dict[str, Any]] = None,
):
    """Process Excel file through ETL pipeline."""
    try:
        file_path = Path(settings.upload_dir) / filename
        result = etl_service.process_file(
            file_path=file_path,
            sheet_name=sheet_name,
            transformations=transformations,
            chunked=chunked,
        )
        return result
    except Exception as e:
        logger.error("Processing failed", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


# MCP endpoints
@router.post("/mcp/context")
async def store_context(
    key: str,
    data: Dict[str, Any],
    metadata: Optional[Dict[str, Any]] = None,
):
    """Store context in MCP server."""
    try:
        success = await mcp_server.store_context(key, data, metadata)
        if success:
            return {"message": "Context stored", "key": key}
        raise HTTPException(status_code=500, detail="Failed to store context")
    except Exception as e:
        logger.error("Failed to store context", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/mcp/context/{key}")
async def get_context(key: str):
    """Get context from MCP server."""
    try:
        context = await mcp_server.get_context(key)
        if context is None:
            raise HTTPException(status_code=404, detail="Context not found")
        return {"key": key, "data": context}
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to get context", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/mcp/context")
async def list_contexts():
    """List all context keys."""
    try:
        keys = await mcp_server.list_contexts()
        return {"keys": keys, "count": len(keys)}
    except Exception as e:
        logger.error("Failed to list contexts", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/mcp/context/{key}")
async def delete_context(key: str):
    """Delete context from MCP server."""
    try:
        success = await mcp_server.delete_context(key)
        if success:
            return {"message": "Context deleted", "key": key}
        raise HTTPException(status_code=404, detail="Context not found")
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Failed to delete context", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/mcp/process-excel/{filename}")
async def process_excel_with_context(
    filename: str,
    context_key: Optional[str] = None,
):
    """Process Excel file and store in MCP context."""
    try:
        file_path = Path(settings.upload_dir) / filename
        result = await mcp_server.process_excel_with_context(file_path, context_key)
        return result
    except Exception as e:
        logger.error("Failed to process Excel with context", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/mcp/query")
async def query_with_context(
    query: str,
    context_keys: List[str] = Query(...),
    model: Optional[str] = None,
):
    """Query Ollama with context from MCP server."""
    try:
        result = await mcp_server.query_with_context(query, context_keys, model)
        return result
    except Exception as e:
        logger.error("Failed to query with context", error=str(e))
        raise HTTPException(status_code=500, detail=str(e))


# Note: Custom exception handlers should be registered on the app in main.py
# For now, we use HTTPException which is handled automatically by FastAPI

