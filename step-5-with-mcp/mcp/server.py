"""Step 5: MCP Server implementation for local context management.

Learn: How to create a simple in-memory context store.
"""

import time
from typing import Dict, List, Optional, Any
from config.settings import get_settings


class MCPServer:
    """Local MCP Server for managing context and data."""

    def __init__(self):
        """Initialize MCP Server."""
        self.settings = get_settings()
        self.context_store: Dict[str, Any] = {}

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
            return True
        except Exception:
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
            return context["data"]
        return None

    async def list_contexts(self) -> List[str]:
        """
        List all available context keys.

        Returns:
            List of context keys
        """
        return list(self.context_store.keys())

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
            return True
        return False

    async def health_check(self) -> Dict[str, Any]:
        """
        Check health of MCP server.

        Returns:
            Health status dictionary
        """
        return {
            "status": "healthy",
            "context_count": len(self.context_store),
        }

