# Streamlit UI Guide

## Quick Start

1. **Start the FastAPI backend** (Terminal 1):
   ```bash
   python main.py
   ```
   Wait for: `Application startup complete`

2. **Start the Streamlit UI** (Terminal 2):
   ```bash
   streamlit run streamlit_app.py
   ```
   The browser will automatically open to `http://localhost:8501`

## Interface Overview

### 🏠 Dashboard
- **System Status**: Real-time health checks for API and Ollama
- **Available Models**: List of all Ollama models
- **Active Contexts**: View all stored MCP contexts

### 💬 Ollama Chat
- Interactive chat interface with message history
- Model selection dropdown
- Temperature control
- Clear chat functionality
- Persistent chat history during session

**Usage:**
1. Select a model
2. Adjust temperature (0.0-2.0)
3. Type your message and click "Send"
4. View conversation history

### 📝 Text Generation
- Single-prompt text generation
- Optional system prompt
- Model and temperature selection
- Full response JSON view

**Usage:**
1. Select model
2. (Optional) Add system prompt
3. Enter your prompt
4. Click "Generate"
5. View generated text and full response

### 📊 Excel ETL
Three tabs for complete ETL workflow:

#### Upload Tab
- Drag-and-drop or click to upload Excel files
- Supports `.xlsx` and `.xls` formats
- Automatic file validation

#### Process Tab
- Process uploaded files through ETL pipeline
- Optional sheet name selection
- Chunked processing for large files
- View processed data in tables
- Shows first 100 rows per sheet

#### View Metadata Tab
- Get file structure without processing
- View column names and data types
- Sheet information

**Workflow:**
1. Upload Excel file in "Upload" tab
2. Go to "Process" tab
3. Enter filename (auto-filled from upload)
4. Select options (sheet name, chunked processing)
5. Click "Process File"
6. View results in expandable sections

### 🧠 MCP Context
Manage stored contexts:

#### List Contexts Tab
- View all available contexts
- Expand to see context data
- Refresh button

#### View Context Tab
- Enter context key
- Load and view specific context
- JSON format display

#### Process Excel to Context Tab
- Process Excel file and store in MCP context
- Auto-generate or specify context key
- Ready for querying

**Workflow:**
1. Process Excel file in "Excel ETL" → "Process" tab
2. Or use "Process Excel to Context" tab
3. Context is stored and ready for queries

### 🔍 Query with Context
Ask questions about your processed data:

**Features:**
- Select multiple contexts
- Choose Ollama model
- Adjust temperature
- Natural language queries
- Context-aware responses

**Usage:**
1. Ensure you have processed Excel files (creates contexts)
2. Select contexts to query
3. Choose model
4. Enter your question
5. Click "Query"
6. View response and query details

**Example Queries:**
- "What is the total number of rows?"
- "What are the column names?"
- "Summarize the data structure"
- "What is the average value in column X?"

## Tips

1. **Keep API Running**: The Streamlit UI requires the FastAPI backend to be running
2. **Model Availability**: Make sure Ollama is running and you have pulled at least one model
3. **Large Files**: Use chunked processing for Excel files > 10MB
4. **Context Keys**: Context keys are auto-generated from filenames (e.g., `excel_data` for `data.xlsx`)
5. **Session State**: Chat history and uploaded filenames persist during the session

## Troubleshooting

### "API Unavailable" in Sidebar
- Check if FastAPI is running: `python main.py`
- Verify API is accessible: `curl http://localhost:8000/api/v1/health`

### "Ollama Disconnected"
- Start Ollama: `ollama serve`
- Pull a model: `ollama pull llama2`
- Check Ollama health: `curl http://localhost:11434/api/tags`

### "No Models Available"
- Ensure Ollama is running
- Pull at least one model: `ollama pull llama2`
- Refresh the page

### File Upload Issues
- Check file format (`.xlsx` or `.xls`)
- Verify file size (default max: 100MB, configurable in `.env`)
- Check file isn't corrupted

### Context Not Found
- Process Excel file first to create context
- Check context key spelling
- Use "List Contexts" to see available keys

## Keyboard Shortcuts

- `R` - Rerun the app
- `C` - Clear cache
- `?` - Show keyboard shortcuts

## Best Practices

1. **Start with Dashboard**: Check system status before using features
2. **Process Before Query**: Always process Excel files before querying
3. **Use Chunked Processing**: For files > 10MB, enable chunked processing
4. **Save Context Keys**: Note context keys for later queries
5. **Monitor Status**: Keep an eye on sidebar status indicators


