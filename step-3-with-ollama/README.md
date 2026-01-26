# Step 3: FastAPI with Ollama Service

## What You'll Learn
- How to create a service class
- How to make async HTTP requests
- How to integrate with external APIs (Ollama)
- How to handle service lifecycle (startup/shutdown)

## What's New
- `services/ollama_service.py` - Service to interact with Ollama
- Ollama configuration in settings
- Health check endpoint for Ollama
- Endpoints to list models and generate text

## Prerequisites
- Ollama installed and running: https://ollama.ai
- At least one model downloaded: `ollama pull llama2`

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start Ollama (if not running):**
   ```bash
   ollama serve
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

4. **Test the API:**
   - Health: http://localhost:8000/health/ollama
   - List models: http://localhost:8000/ollama/models
   - Generate text: POST http://localhost:8000/ollama/generate?prompt=Hello
   - Docs: http://localhost:8000/docs

## Key Concepts

### Service Class Pattern
```python
class OllamaService:
    def __init__(self):
        self.client = httpx.AsyncClient()
```

### Async HTTP Requests
```python
response = await self.client.post(url, json=payload)
```

### Service Lifecycle
```python
@app.on_event("shutdown")
async def shutdown_event():
    await ollama_service.close()
```

## Next Steps
In Step 4, we'll add ETL service for processing Excel files.

