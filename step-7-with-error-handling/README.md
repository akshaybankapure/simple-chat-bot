# Step 7: FastAPI with Error Handling and Middleware

## What You'll Learn
- How to create custom exceptions
- How to handle exceptions globally
- How to add middleware (CORS)
- How to return proper error responses

## What's New
- `utils/exceptions.py` - Custom exception classes
- Global exception handler
- CORS middleware
- Error handling in routes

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
   - Health: http://localhost:8000/api/v1/health
   - Test validation error: http://localhost:8000/api/v1/test/error/validation
   - Test not found error: http://localhost:8000/api/v1/test/error/notfound
   - Test HTTP error: http://localhost:8000/api/v1/test/error/http
   - Docs: http://localhost:8000/docs

## Key Concepts

### Custom Exceptions
```python
class BaseAPIException(Exception):
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
```

### Exception Handler
```python
@app.exception_handler(BaseAPIException)
async def api_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.message},
    )
```

### CORS Middleware
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
)
```

## Next Steps
In Step 8, we'll add file upload functionality with proper error handling.

