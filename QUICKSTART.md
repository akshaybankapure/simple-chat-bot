# Quick Start Guide

## Prerequisites Check

1. **Python 3.9+**: Check with `python --version`
2. **Ollama**: Install from https://ollama.ai
3. **Virtual Environment**: We'll create one in setup

## Setup (5 minutes)

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create .env file
cp .env.example .env
# Edit .env if needed (defaults should work)

# 4. Start Ollama (in a separate terminal)
ollama serve

# 5. Pull a model (in another terminal or after starting Ollama)
ollama pull llama2
# Or use any other model: ollama pull mistral, ollama pull codellama, etc.

# 6. Start the API server
python main.py

# 7. Start Streamlit UI (in another terminal)
streamlit run streamlit_app.py
```

The API will be available at: **http://localhost:8000**

## Quick Test

### Option 1: Use Streamlit UI (Recommended)
1. Open http://localhost:8501 in your browser
2. Navigate to "Dashboard" to check system status
3. Try "Ollama Chat" to test the LLM
4. Upload an Excel file in "Excel ETL" tab

### Option 2: Use API Directly
1. **Check health**: Open http://localhost:8000/api/v1/health
2. **View docs**: Open http://localhost:8000/docs
3. **Test Ollama**: 
   ```bash
   curl -X POST "http://localhost:8000/api/v1/ollama/generate" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "Hello, how are you?"}'
   ```

## Common Issues

### Ollama Connection Error
- Make sure Ollama is running: `ollama serve`
- Check the URL in `.env`: `OLLAMA_BASE_URL=http://localhost:11434`
- Verify with: `curl http://localhost:11434/api/tags`

### Port Already in Use
- Change `API_PORT` in `.env` to a different port (e.g., 8001)
- Or stop the process using port 8000

### Module Not Found
- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Excel File Processing
- Supported formats: `.xlsx`, `.xls`
- Default max size: 100 MB (configurable in `.env`)
- Large files are processed in chunks automatically

## Next Steps

1. **Use Streamlit UI**: Open http://localhost:8501 for the web interface
2. **Try the example script**: `python example_usage.py`
3. **Upload an Excel file**: Use Streamlit UI or the `/api/v1/etl/upload` endpoint
4. **Process and query**: Use Streamlit "Query with Context" or MCP endpoints
5. **Explore the API**: Visit http://localhost:8000/docs for interactive API docs
6. **Read Streamlit Guide**: See `STREAMLIT_GUIDE.md` for detailed UI instructions

## Interview Preparation Tips

- **Architecture**: Notice the modular structure (services, api, config, utils)
- **Error Handling**: Check how exceptions are handled across layers
- **Async/Await**: See FastAPI async patterns in routes
- **ETL Pipeline**: Review chunked processing for large files
- **Integration**: Understand Ollama service integration
- **Context Management**: Study MCP server implementation

