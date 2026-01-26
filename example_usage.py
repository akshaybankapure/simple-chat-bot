"""
Example usage script for the Simple Chat Bot API.

This script demonstrates how to use the API programmatically.
Run this after starting the server with: python main.py
"""

import asyncio
import httpx
from pathlib import Path


BASE_URL = "http://localhost:8000/api/v1"


async def example_health_check():
    """Check API health."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/health")
        print("Health Check:", response.json())


async def example_list_models():
    """List available Ollama models."""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/ollama/models")
        print("Available Models:", response.json())


async def example_generate_text():
    """Generate text using Ollama."""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{BASE_URL}/ollama/generate",
            json={
                "prompt": "Explain what ETL means in data engineering",
                "model": "llama2",
                "temperature": 0.7,
            },
        )
        result = response.json()
        print("Generated Text:", result.get("response", "N/A"))


async def example_upload_and_process_excel(file_path: str):
    """Upload and process an Excel file."""
    async with httpx.AsyncClient(timeout=60.0) as client:
        # Upload file
        with open(file_path, "rb") as f:
            files = {"file": (Path(file_path).name, f, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")}
            response = await client.post(f"{BASE_URL}/etl/upload", files=files)
            print("Upload Response:", response.json())
            
            filename = Path(file_path).name
            
            # Get metadata
            response = await client.get(f"{BASE_URL}/etl/metadata/{filename}")
            print("File Metadata:", response.json())
            
            # Process file
            response = await client.post(
                f"{BASE_URL}/etl/process/{filename}",
                params={"chunked": True}
            )
            print("Processing Result:", response.json())


async def example_mcp_workflow(file_path: str):
    """Complete MCP workflow: process Excel and query with context."""
    async with httpx.AsyncClient(timeout=60.0) as client:
        # Upload file
        with open(file_path, "rb") as f:
            files = {"file": (Path(file_path).name, f, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")}
            await client.post(f"{BASE_URL}/etl/upload", files=files)
            
            filename = Path(file_path).name
            
            # Process and store in MCP context
            response = await client.post(f"{BASE_URL}/mcp/process-excel/{filename}")
            result = response.json()
            context_key = result["context_key"]
            print(f"Stored in context: {context_key}")
            
            # Query with context
            response = await client.post(
                f"{BASE_URL}/mcp/query",
                json={
                    "query": "What is the structure of this data?",
                    "context_keys": [context_key],
                    "model": "llama2",
                },
            )
            print("Query Response:", response.json())


async def example_store_and_retrieve_context():
    """Store and retrieve context from MCP server."""
    async with httpx.AsyncClient() as client:
        # Store context
        response = await client.post(
            f"{BASE_URL}/mcp/context",
            params={"key": "test_context"},
            json={
                "data": {"message": "Hello, World!", "count": 42},
                "metadata": {"type": "test"},
            },
        )
        print("Store Context:", response.json())
        
        # Retrieve context
        response = await client.get(f"{BASE_URL}/mcp/context/test_context")
        print("Retrieve Context:", response.json())
        
        # List all contexts
        response = await client.get(f"{BASE_URL}/mcp/context")
        print("All Contexts:", response.json())


async def main():
    """Run all examples."""
    print("=" * 60)
    print("Simple Chat Bot API - Example Usage")
    print("=" * 60)
    
    # Health check
    print("\n1. Health Check")
    print("-" * 60)
    await example_health_check()
    
    # List models
    print("\n2. List Ollama Models")
    print("-" * 60)
    try:
        await example_list_models()
    except Exception as e:
        print(f"Error: {e} (Make sure Ollama is running)")
    
    # Generate text
    print("\n3. Generate Text")
    print("-" * 60)
    try:
        await example_generate_text()
    except Exception as e:
        print(f"Error: {e} (Make sure Ollama is running with a model)")
    
    # Store and retrieve context
    print("\n4. MCP Context Operations")
    print("-" * 60)
    await example_store_and_retrieve_context()
    
    # Excel processing example (uncomment if you have an Excel file)
    # print("\n5. Excel ETL Pipeline")
    # print("-" * 60)
    # excel_file = "path/to/your/file.xlsx"
    # if Path(excel_file).exists():
    #     await example_upload_and_process_excel(excel_file)
    # else:
    #     print(f"Excel file not found: {excel_file}")
    
    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())

