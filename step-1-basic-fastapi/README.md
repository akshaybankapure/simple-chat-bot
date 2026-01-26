# Step 1: Basic FastAPI Application

## What You'll Learn
- How to create a FastAPI application
- How to define basic routes
- How to run a FastAPI server

## What's Included
- `main.py` - Basic FastAPI app with two routes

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
   - Open your browser: http://localhost:8000
   - Health check: http://localhost:8000/health
   - API docs: http://localhost:8000/docs

## Key Concepts

### FastAPI App Creation
```python
app = FastAPI(
    title="Simple Chat Bot API - Step 1",
    description="Basic FastAPI application",
    version="1.0.0",
)
```

### Route Definition
```python
@app.get("/")
async def root():
    return {"message": "Welcome"}
```

### Running with Uvicorn
```python
uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
```

## Next Steps
In Step 2, we'll add configuration management to make the app more flexible.

