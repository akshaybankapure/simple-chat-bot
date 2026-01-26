"""Step 5: FastAPI with MCP Server

Learn: How to create a context management server.
"""

from fastapi import FastAPI
from config.settings import get_settings
from mcp.server import MCPServer

# Get settings
settings = get_settings()

# Initialize MCP server
mcp_server = MCPServer()

# Create FastAPI app
app = FastAPI(
    title="Simple Chat Bot API - Step 5",
    description="FastAPI with MCP server",
    version="5.0.0",
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Simple Chat Bot API",
        "step": 5,
        "description": "FastAPI with MCP server"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/health/mcp")
async def mcp_health():
    """Check MCP server health."""
    health = await mcp_server.health_check()
    return health


@app.post("/mcp/context")
async def store_context(key: str, data: dict):
    """Store context in MCP server."""
    try:
        success = await mcp_server.store_context(key, data)
        if success:
            return {"message": "Context stored", "key": key}
        return {"error": "Failed to store context"}
    except Exception as e:
        return {"error": str(e)}


@app.get("/mcp/context/{key}")
async def get_context(key: str):
    """Get context from MCP server."""
    try:
        context = await mcp_server.get_context(key)
        if context is None:
            return {"error": "Context not found"}
        return {"key": key, "data": context}
    except Exception as e:
        return {"error": str(e)}


@app.get("/mcp/context")
async def list_contexts():
    """List all context keys."""
    try:
        keys = await mcp_server.list_contexts()
        return {"keys": keys, "count": len(keys)}
    except Exception as e:
        return {"error": str(e)}


@app.delete("/mcp/context/{key}")
async def delete_context(key: str):
    """Delete context from MCP server."""
    try:
        success = await mcp_server.delete_context(key)
        if success:
            return {"message": "Context deleted", "key": key}
        return {"error": "Context not found"}
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
    )

