"""Step 4: FastAPI with ETL Service

Learn: How to process Excel files with ETL (Extract, Transform, Load).
"""

from pathlib import Path
from fastapi import FastAPI, UploadFile, File
from config.settings import get_settings
from services.etl_service import ETLService

# Get settings
settings = get_settings()

# Initialize ETL service
etl_service = ETLService()

# Create FastAPI app
app = FastAPI(
    title="Simple Chat Bot API - Step 4",
    description="FastAPI with ETL service",
    version="4.0.0",
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Simple Chat Bot API",
        "step": 4,
        "description": "FastAPI with ETL service"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/etl/upload")
async def upload_excel(file: UploadFile = File(...)):
    """Upload Excel file for processing."""
    try:
        # Save uploaded file
        upload_path = Path(settings.upload_dir) / file.filename
        upload_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(upload_path, "wb") as f:
            content = await file.read()
            f.write(content)

        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "path": str(upload_path),
        }
    except Exception as e:
        return {"error": str(e)}


@app.get("/etl/metadata/{filename}")
async def get_file_metadata(filename: str):
    """Get metadata about an uploaded Excel file."""
    try:
        file_path = Path(settings.upload_dir) / filename
        metadata = etl_service.get_file_metadata(file_path)
        return metadata
    except Exception as e:
        return {"error": str(e)}


@app.post("/etl/process/{filename}")
async def process_excel(filename: str):
    """Process Excel file through ETL pipeline."""
    try:
        file_path = Path(settings.upload_dir) / filename
        result = etl_service.process_file(file_path)
        return result
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
    )

