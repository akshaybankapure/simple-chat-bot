# Step 8: FastAPI with File Upload

## What You'll Learn
- How to handle file uploads in FastAPI
- How to validate file types and sizes
- How to save uploaded files
- How to handle file upload errors

## What's New
- File upload endpoint with validation
- File type and size validation
- File storage in uploads directory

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
   - Upload file: POST http://localhost:8000/api/v1/upload (use /docs for file upload)
   - Health: http://localhost:8000/api/v1/health
   - Docs: http://localhost:8000/docs

## Key Concepts

### File Upload
```python
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
```

### File Validation
```python
# Check extension
if file_ext not in allowed_extensions:
    raise ValidationError("Invalid file type")

# Check size
if len(content) > max_size:
    raise ValidationError("File too large")
```

### Saving Files
```python
with open(file_path, "wb") as f:
    f.write(content)
```

## Next Steps
In Step 9, we'll add context management features.

