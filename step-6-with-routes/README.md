# Step 6: FastAPI with Organized Routes

## What You'll Learn
- How to use APIRouter to organize routes
- How to separate routes into different modules
- How to include routers in the main app
- Better code organization patterns

## What's New
- `api/` folder with `routes.py`
- Routes organized using APIRouter
- Routes included with prefix and tags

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
   - Root: http://localhost:8000
   - Health: http://localhost:8000/api/v1/health
   - Test: http://localhost:8000/api/v1/test
   - Docs: http://localhost:8000/docs

## Key Concepts

### APIRouter
```python
router = APIRouter()

@router.get("/health")
async def health_check():
    return {"status": "healthy"}
```

### Including Routers
```python
app.include_router(router, prefix="/api/v1", tags=["api"])
```

### Benefits
- Better code organization
- Easier to maintain
- Can split routes into multiple files
- Reusable router components

## Next Steps
In Step 7, we'll add error handling and middleware.

