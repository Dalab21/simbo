"""Adaptateurs LLM cloud et local avec une interface commune."""
from abc import ABC, abstractmethod
import httpx
from openai import AsyncOpenAI
from app.config import settings

class LLMProvider(ABC):
    @abstractmethod
    async def complete(self, prompt: str) -> str:
        """Retourne une réponse textuelle à partir d'un prompt."""

class OpenAIProvider(LLMProvider):
    def __init__(self):
        if not settings.openai_api_key:
            raise RuntimeError("OPENAI_API_KEY n'est pas configurée dans .env")
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def complete(self, prompt: str) -> str:
        response = await self.client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": "Tu es Simbo, un assistant IA utile, clair et respectueux."},
                {"role": "user", "content": prompt},
            ],
        )
        return response.choices[0].message.content or "Je n'ai pas de réponse pour le moment."

class OllamaProvider(LLMProvider):
    async def complete(self, prompt: str) -> str:
        # Ollama expose une API HTTP locale compatible avec le mode chat.
        async with httpx.AsyncClient(timeout=settings.request_timeout) as client:
            response = await client.post(
                f"{settings.ollama_base_url.rstrip('/')}/api/chat",
                json={
                    "model": settings.ollama_model,
                    "stream": False,
                    "messages": [
                        {"role": "system", "content": "Tu es Simbo, un assistant IA utile, clair et respectueux."},
                        {"role": "user", "content": prompt},
                    ],
                },
            )
            response.raise_for_status()
            return response.json()["message"]["content"]

def build_provider() -> LLMProvider:
    """Sélectionne le moteur à partir de AI_PROVIDER."""
    provider = settings.ai_provider.lower()
    if provider == "openai":
        return OpenAIProvider()
    if provider == "ollama":
        return OllamaProvider()
    raise ValueError("AI_PROVIDER doit être 'openai' ou 'ollama'.")
