# Step 2: FastAPI with Configuration Management

## What You'll Learn
- How to use Pydantic Settings for configuration
- How to load settings from environment variables
- How to organize configuration in a separate module

## What's New
- `config/` folder with `settings.py`
- Configuration loaded from environment variables
- Settings can be overridden via `.env` file

## How to Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Optional: Create `.env` file:**
   ```bash
   API_HOST=0.0.0.0
   API_PORT=8000
   API_RELOAD=true
   LOG_LEVEL=INFO
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

4. **Test the API:**
   - Root: http://localhost:8000
   - Health: http://localhost:8000/health
   - Config: http://localhost:8000/config
   - Docs: http://localhost:8000/docs

## Key Concepts

### Pydantic Settings
```python
class Settings(BaseSettings):
    api_host: str = "0.0.0.0"
    api_port: int = 8000
```

### Cached Settings
```python
@lru_cache()
def get_settings() -> Settings:
    return Settings()
```

### Using Settings
```python
settings = get_settings()
uvicorn.run("main:app", host=settings.api_host, port=settings.api_port)
```

## Next Steps
In Step 3, we'll add the Ollama service to interact with LLMs.

