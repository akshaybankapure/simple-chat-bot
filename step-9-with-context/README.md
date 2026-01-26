# Step 9: FastAPI with Context Management

## What You'll Learn
- How to integrate multiple services (ETL + MCP)
- How to process files and store results in context
- How to retrieve and manage context data
- Service composition patterns

## What's New
- Integration of ETL service with MCP server
- Endpoint to process Excel and store in context
- Context retrieval and listing endpoints
- Combined service workflows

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
   - Upload Excel: POST http://localhost:8000/api/v1/etl/upload
   - Process and store: POST http://localhost:8000/api/v1/mcp/process-excel/{filename}
   - Get context: GET http://localhost:8000/api/v1/mcp/context/{key}
   - List contexts: GET http://localhost:8000/api/v1/mcp/context
   - Docs: http://localhost:8000/docs

## Key Concepts

### Service Integration
```python
# Process with ETL
result = etl_service.process_file(file_path)

# Store in context
await mcp_server.store_context(key, result)
```

### Combined Workflows
```python
@router.post("/mcp/process-excel/{filename}")
async def process_excel_with_context(filename: str):
    # Use multiple services together
    result = etl_service.process_file(...)
    await mcp_server.store_context(...)
```

## Next Steps
In Step 10, we'll add logging and complete the full system with all features.

