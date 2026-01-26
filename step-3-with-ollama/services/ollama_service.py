"""Step 3: Ollama service for LLM interactions.

Learn: How to create a service class to interact with external APIs.
"""

import httpx
from typing import Dict, List, Optional, Any
from config.settings import get_settings


class OllamaService:
    """Service for interacting with Ollama LLM."""

    def __init__(self):
        """Initialize Ollama service."""
        self.settings = get_settings()
        self.base_url = self.settings.ollama_base_url
        self.default_model = self.settings.ollama_default_model
        self.client = httpx.AsyncClient(timeout=60.0)

    async def health_check(self) -> bool:
        """Check if Ollama is available."""
        try:
            response = await self.client.get(f"{self.base_url}/api/tags")
            return response.status_code == 200
        except Exception:
            return False

    async def list_models(self) -> List[Dict[str, Any]]:
        """List available Ollama models."""
        try:
            response = await self.client.get(f"{self.base_url}/api/tags")
            response.raise_for_status()
            data = response.json()
            return data.get("models", [])
        except httpx.HTTPError as e:
            raise Exception(f"Failed to connect to Ollama: {str(e)}")

    async def generate(
        self,
        prompt: str,
        model: Optional[str] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Generate text using Ollama.

        Args:
            prompt: The prompt text
            model: Model name (defaults to configured model)
            **kwargs: Additional parameters

        Returns:
            Response dictionary with generated text
        """
        model = model or self.default_model

        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            **kwargs,
        }

        try:
            response = await self.client.post(
                f"{self.base_url}/api/generate",
                json=payload,
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            raise Exception(f"Failed to generate text: {str(e)}")

    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()

