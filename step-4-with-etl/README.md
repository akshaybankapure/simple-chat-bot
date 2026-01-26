# Step 4: FastAPI with ETL Service

## What You'll Learn
- How to process Excel files with pandas
- How to implement ETL (Extract, Transform, Load) pipeline
- How to handle file uploads in FastAPI
- How to validate files before processing

## What's New
- `services/etl_service.py` - ETL service for Excel processing
- File upload endpoint
- File metadata endpoint
- File processing endpoint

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
   - Upload file: POST http://localhost:8000/etl/upload (use /docs for file upload)
   - Get metadata: GET http://localhost:8000/etl/metadata/{filename}
   - Process file: POST http://localhost:8000/etl/process/{filename}
   - Docs: http://localhost:8000/docs

## Key Concepts

### File Upload
```python
@app.post("/etl/upload")
async def upload_excel(file: UploadFile = File(...)):
    content = await file.read()
```

### ETL Pipeline
```python
# Extract
sheets = extract_sheets(file_path)

# Transform
transformed = transform_data(df)

# Load
records = load_to_dict(transformed)
```

### File Validation
```python
def validate_file(file_path: Path):
    # Check extension, size, format
    pass
```

## Next Steps
In Step 5, we'll add the MCP server for context management.

