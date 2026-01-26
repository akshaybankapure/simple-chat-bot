"""MCP Server implementation for local context management."""

import time
from typing import Dict, List, Optional, Any
from pathlib import Path

from utils.logger import get_logger
from config.settings import get_settings
from services.etl_service import ETLService
from services.ollama_service import OllamaService

logger = get_logger(__name__)


class MCPServer:
    """Local MCP Server for managing context and data."""

    def __init__(self):
        """Initialize MCP Server."""
        self.settings = get_settings()
        self.etl_service = ETLService()
        self.ollama_service = OllamaService()
        self.context_store: Dict[str, Any] = {}
        logger.info("MCP Server initialized")

    async def store_context(self, key: str, data: Any, metadata: Optional[Dict[str, Any]] = None) -> bool:
        """
        Store context data in the server.

        Args:
            key: Unique key for the context
            data: Data to store
            metadata: Optional metadata about the data

        Returns:
            True if stored successfully
        """
        try:
            self.context_store[key] = {
                "data": data,
                "metadata": metadata or {},
                "timestamp": time.time(),
            }
            logger.info("Context stored", key=key, has_metadata=metadata is not None)
            return True
        except Exception as e:
            logger.error("Failed to store context", key=key, error=str(e))
            return False

    async def get_context(self, key: str) -> Optional[Any]:
        """
        Retrieve context data by key.

        Args:
            key: Context key

        Returns:
            Stored data or None if not found
        """
        context = self.context_store.get(key)
        if context:
            logger.info("Context retrieved", key=key)
            return context["data"]
        logger.warning("Context not found", key=key)
        return None

    async def list_contexts(self) -> List[str]:
        """
        List all available context keys.

        Returns:
            List of context keys
        """
        keys = list(self.context_store.keys())
        logger.info("Listed contexts", count=len(keys))
        return keys

    async def delete_context(self, key: str) -> bool:
        """
        Delete context by key.

        Args:
            key: Context key to delete

        Returns:
            True if deleted, False if not found
        """
        if key in self.context_store:
            del self.context_store[key]
            logger.info("Context deleted", key=key)
            return True
        logger.warning("Context not found for deletion", key=key)
        return False

    async def process_excel_with_context(
        self, file_path: Path, context_key: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Process Excel file and store in context.

        Args:
            file_path: Path to Excel file
            context_key: Optional key for storing processed data

        Returns:
            Processing result with context key
        """
        try:
            result = self.etl_service.process_file(file_path, chunked=True)
            context_key = context_key or f"excel_{Path(file_path).stem}"

            await self.store_context(
                context_key,
                result,
                metadata={
                    "type": "excel_etl",
                    "file_name": file_path.name,
                    "sheets": list(result["sheets"].keys()),
                },
            )

            logger.info("Excel processed and stored in context", context_key=context_key)
            return {"context_key": context_key, "result": result}
        except Exception as e:
            logger.error("Failed to process Excel with context", error=str(e))
            raise

    async def query_with_context(
        self, query: str, context_keys: List[str], model: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Query Ollama with context from stored data.

        Args:
            query: Query string
            context_keys: List of context keys to include
            model: Optional model name

        Returns:
            Query response with context
        """
        try:
            # Retrieve contexts
            contexts = []
            for key in context_keys:
                context_data = await self.get_context(key)
                if context_data:
                    contexts.append({key: context_data})

            if not contexts:
                raise ValueError("No valid contexts found")

            # Build prompt with context
            context_str = "\n\n".join([f"Context {i+1}:\n{str(ctx)}" for i, ctx in enumerate(contexts)])
            prompt = f"""You have access to the following context data:

{context_str}

Please answer the following query based on the context provided:
{query}
"""

            # Query Ollama
            response = await self.ollama_service.generate(prompt, model=model)

            logger.info("Query executed with context", context_keys=context_keys, query_length=len(query))
            return {
                "query": query,
                "context_keys": context_keys,
                "response": response,
            }
        except Exception as e:
            logger.error("Failed to query with context", error=str(e))
            raise

    async def health_check(self) -> Dict[str, Any]:
        """
        Check health of MCP server and dependencies.

        Returns:
            Health status dictionary
        """
        ollama_healthy = await self.ollama_service.health_check()
        context_count = len(self.context_store)

        return {
            "status": "healthy" if ollama_healthy else "degraded",
            "ollama_connected": ollama_healthy,
            "context_count": context_count,
            "etl_service_ready": True,
        }

