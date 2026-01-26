"""Step 10: Complete Ollama service."""

import httpx
from typing import Dict, List, Optional, Any
from config.settings import get_settings
from utils.exceptions import OllamaConnectionError, OllamaModelError
from utils.logger import get_logger

logger = get_logger(__name__)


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
        except Exception as e:
            logger.error("Ollama health check failed", error=str(e))
            return False

    async def list_models(self) -> List[Dict[str, Any]]:
        """List available Ollama models."""
        try:
            response = await self.client.get(f"{self.base_url}/api/tags")
            response.raise_for_status()
            data = response.json()
            return data.get("models", [])
        except httpx.HTTPError as e:
            logger.error("Failed to list Ollama models", error=str(e))
            raise OllamaConnectionError(f"Failed to connect to Ollama: {str(e)}")

    async def generate(
        self,
        prompt: str,
        model: Optional[str] = None,
        system: Optional[str] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """Generate text using Ollama."""
        model = model or self.default_model

        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            **kwargs,
        }

        if system:
            payload["system"] = system

        try:
            logger.info("Generating text with Ollama", model=model, prompt_length=len(prompt))
            response = await self.client.post(
                f"{self.base_url}/api/generate",
                json=payload,
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error("Ollama generation failed", error=str(e), model=model)
            raise OllamaModelError(f"Failed to generate text: {str(e)}")

    async def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """Chat with Ollama using message history."""
        model = model or self.default_model

        payload = {
            "model": model,
            "messages": messages,
            "stream": False,
            **kwargs,
        }

        try:
            logger.info("Chatting with Ollama", model=model, message_count=len(messages))
            response = await self.client.post(
                f"{self.base_url}/api/chat",
                json=payload,
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error("Ollama chat failed", error=str(e), model=model)
            raise OllamaModelError(f"Failed to chat: {str(e)}")

    async def close(self):
        """Close the HTTP client."""
        await self.client.aclose()

