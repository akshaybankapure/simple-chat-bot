# Simple Chat Bot API

Enterprise-grade backend API with Ollama integration, MCP (Model Context Protocol) server, and ETL pipeline for Excel file processing.

## Features

- **Ollama Integration**: Connect to local Ollama LLM server for text generation and chat
- **MCP Server**: Local Model Context Protocol server for managing context and data
- **ETL Pipeline**: Extract, Transform, Load pipeline for processing Excel files (supports large files with chunking)
- **RESTful API**: FastAPI-based API with comprehensive endpoints
- **Streamlit UI**: Beautiful web interface for all features
- **Modular Architecture**: Clean, enterprise-grade code structure
- **Error Handling**: Comprehensive error handling and logging
- **Configuration Management**: Environment-based configuration

## Project Structure

```
simple-chat-bot/
├── api/                 # API routes and endpoints
│   ├── __init__.py
│   └── routes.py
├── config/              # Configuration management
│   ├── __init__.py
│   └── settings.py
├── mcp/                 # MCP server implementation
│   ├── __init__.py
│   └── server.py
├── services/            # Business logic services
│   ├── __init__.py
│   ├── ollama_service.py
│   └── etl_service.py
├── utils/               # Utilities and helpers
│   ├── __init__.py
│   ├── logger.py
│   └── exceptions.py
├── uploads/             # Uploaded files (created automatically)
├── processed/           # Processed files (created automatically)
├── main.py              # Application entry point
├── streamlit_app.py     # Streamlit web interface
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
└── README.md
```

## Prerequisites

- Python 3.9+
- Ollama installed and running (default: http://localhost:11434)
- At least one Ollama model downloaded (e.g., `ollama pull llama2`)

## Installation

1. **Clone the repository** (or navigate to the project directory)

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Start Ollama** (if not already running):
   ```bash
   ollama serve
   # In another terminal, pull a model:
   ollama pull llama2
   ```

6. **Run the application**:
   ```bash
   python main.py
   ```

   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload
   ```

7. **Start the Streamlit UI** (in a separate terminal):
   ```bash
   streamlit run streamlit_app.py
   ```

The API will be available at `http://localhost:8000`  
The Streamlit UI will be available at `http://localhost:8501`

## Access Points

Once the servers are running:
- **Streamlit UI**: http://localhost:8501 (Recommended - Beautiful web interface)
- **Swagger UI**: http://localhost:8000/docs (API documentation)
- **ReDoc**: http://localhost:8000/redoc (Alternative API docs)

## API Endpoints

### Health Checks
- `GET /api/v1/health` - General health check
- `GET /api/v1/health/ollama` - Ollama connection health
- `GET /api/v1/health/mcp` - MCP server health

### Ollama Endpoints
- `GET /api/v1/ollama/models` - List available Ollama models
- `POST /api/v1/ollama/generate` - Generate text
- `POST /api/v1/ollama/chat` - Chat with Ollama

### ETL Endpoints
- `POST /api/v1/etl/upload` - Upload Excel file
- `GET /api/v1/etl/metadata/{filename}` - Get file metadata
- `POST /api/v1/etl/process/{filename}` - Process Excel file

### MCP Endpoints
- `POST /api/v1/mcp/context` - Store context
- `GET /api/v1/mcp/context/{key}` - Get context
- `GET /api/v1/mcp/context` - List all contexts
- `DELETE /api/v1/mcp/context/{key}` - Delete context
- `POST /api/v1/mcp/process-excel/{filename}` - Process Excel and store in context
- `POST /api/v1/mcp/query` - Query Ollama with context

## Usage Examples

### 1. Upload and Process Excel File

```bash
# Upload file
curl -X POST "http://localhost:8000/api/v1/etl/upload" \
  -F "file=@data.xlsx"

# Get metadata
curl "http://localhost:8000/api/v1/etl/metadata/data.xlsx"

# Process file
curl -X POST "http://localhost:8000/api/v1/etl/process/data.xlsx?chunked=true"
```

### 2. Process Excel and Store in MCP Context

```bash
curl -X POST "http://localhost:8000/api/v1/mcp/process-excel/data.xlsx" \
  -H "Content-Type: application/json"
```

### 3. Query with Context

```bash
curl -X POST "http://localhost:8000/api/v1/mcp/query" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the total number of rows in the data?",
    "context_keys": ["excel_data"]
  }'
```

### 4. Generate Text with Ollama

```bash
curl -X POST "http://localhost:8000/api/v1/ollama/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Explain what ETL means",
    "model": "llama2"
  }'
```

## Configuration

Key environment variables (see `.env.example`):

- `API_HOST` - API server host (default: 0.0.0.0)
- `API_PORT` - API server port (default: 8000)
- `OLLAMA_BASE_URL` - Ollama server URL (default: http://localhost:11434)
- `OLLAMA_DEFAULT_MODEL` - Default Ollama model (default: llama2)
- `ETL_CHUNK_SIZE` - Chunk size for large Excel files (default: 10000)
- `ETL_MAX_FILE_SIZE_MB` - Maximum file size in MB (default: 100)

## Architecture

### Services Layer
- **OllamaService**: Handles all interactions with Ollama LLM
- **ETLService**: Manages Excel file processing with chunking support
- **MCPServer**: Manages context storage and retrieval

### API Layer
- RESTful endpoints organized by functionality
- Comprehensive error handling
- Request/response validation

### Configuration
- Environment-based configuration using Pydantic Settings
- Type-safe settings with validation

## Error Handling

The API uses custom exceptions and proper HTTP status codes:
- `400` - Bad Request (validation errors)
- `404` - Not Found
- `500` - Internal Server Error
- `503` - Service Unavailable (Ollama connection issues)

## Logging

Structured logging using `structlog`:
- JSON format in production
- Console format in development
- Configurable log levels

## Development

### Running Tests
```bash
# Add pytest to requirements.txt and run:
pytest
```

### Code Style
The codebase follows PEP 8 style guidelines. Consider using:
- `black` for code formatting
- `flake8` or `pylint` for linting
- `mypy` for type checking

## Streamlit UI

The Streamlit interface provides a user-friendly web interface for all features:

### Features:
- **Dashboard**: System health monitoring and overview
- **Ollama Chat**: Interactive chat interface with message history
- **Text Generation**: Single-prompt text generation with system prompts
- **Excel ETL**: Upload, process, and view Excel files with metadata
- **MCP Context**: Manage and view stored contexts
- **Query with Context**: Ask questions about processed Excel data using Ollama

### Usage:
1. Start the FastAPI backend: `python main.py`
2. In a separate terminal, start Streamlit: `streamlit run streamlit_app.py`
3. Open your browser to `http://localhost:8501`

The UI automatically connects to the API and provides real-time status updates.

## Interview Preparation Notes

This project demonstrates:
- **Modular Architecture**: Clean separation of concerns
- **Enterprise Patterns**: Service layer, configuration management, error handling
- **Async Programming**: FastAPI async/await patterns
- **ETL Pipeline**: Chunked processing for large files
- **API Design**: RESTful endpoints with proper status codes
- **Integration**: External service integration (Ollama)
- **Context Management**: MCP server for data context
- **Frontend Integration**: Streamlit UI connecting to REST API

## License

Apache License 2.0

## Support

For issues or questions, please refer to the API documentation at `/docs` endpoint.

