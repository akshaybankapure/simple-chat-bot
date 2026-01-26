# Step 5: FastAPI with MCP Server

## What You'll Learn
- How to create a context management system
- How to implement CRUD operations for context storage
- How to design a simple in-memory data store

## What's New
- `mcp/server.py` - MCP server for context management
- Endpoints to store, get, list, and delete contexts
- Health check for MCP server

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```bash
   python main.py
   ```

3. **Test the API:**
   - Store context: POST http://localhost:8000/mcp/context?key=test&data={"name":"value"}
   - Get context: GET http://localhost:8000/mcp/context/test
   - List contexts: GET http://localhost:8000/mcp/context
   - Delete context: DELETE http://localhost:8000/mcp/context/test
   - Health: GET http://localhost:8000/health/mcp
   - Docs: http://localhost:8000/docs

## Key Concepts

### In-Memory Storage
```python
self.context_store: Dict[str, Any] = {}
```

### CRUD Operations
```python
# Create
await store_context(key, data)

# Read
await get_context(key)

# Update (same as create)
await store_context(key, new_data)

# Delete
await delete_context(key)
```

### Context Structure
```python
{
    "data": {...},
    "metadata": {...},
    "timestamp": time.time()
}
```

## Next Steps
In Step 6, we'll organize routes using APIRouter.

