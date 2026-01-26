"""Step 9: API routes with context management features."""

from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from config.settings import get_settings
from services.etl_service import ETLService
from mcp.server import MCPServer
from utils.exceptions import ValidationError, NotFoundError

router = APIRouter()
settings = get_settings()

# Initialize services
etl_service = ETLService()
mcp_server = MCPServer()


@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "simple-chat-bot-api"}


@router.get("/health/mcp")
async def mcp_health():
    """Check MCP server health."""
    health = await mcp_server.health_check()
    return health


@router.post("/etl/upload")
async def upload_excel(file: UploadFile = File(...)):
    """Upload Excel file for processing."""
    try:
        upload_path = Path(settings.upload_dir) / file.filename
        upload_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(upload_path, "wb") as f:
            content = await file.read()
            f.write(content)

        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "path": str(upload_path),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/mcp/process-excel/{filename}")
async def process_excel_with_context(filename: str, context_key: str = None):
    """
    Process Excel file and store in MCP context.
    
    Learn: How to combine ETL processing with context storage.
    """
    try:
        file_path = Path(settings.upload_dir) / filename
        if not file_path.exists():
            raise NotFoundError(f"File not found: {filename}")
        
        # Process file using ETL service
        result = etl_service.process_file(file_path)
        
        # Store in MCP context
        context_key = context_key or f"excel_{Path(filename).stem}"
        success = await mcp_server.store_context(
            context_key,
            result,
            metadata={
                "type": "excel_etl",
                "file_name": filename,
                "sheets": list(result["sheets"].keys()),
            }
        )
        
        if not success:
            raise HTTPException(status_code=500, detail="Failed to store context")
        
        return {
            "message": "File processed and stored in context",
            "context_key": context_key,
            "result": result
        }
    except NotFoundError:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/mcp/context/{key}")
async def get_context(key: str):
    """Get context from MCP server."""
    try:
        context = await mcp_server.get_context(key)
        if context is None:
            raise NotFoundError(f"Context not found: {key}")
        return {"key": key, "data": context}
    except NotFoundError:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/mcp/context")
async def list_contexts():
    """List all context keys."""
    try:
        keys = await mcp_server.list_contexts()
        return {"keys": keys, "count": len(keys)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

