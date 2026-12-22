import httpx
from app.core.config import settings

class LLMProvider:
    async def complete(self, messages: list[dict[str, str]]) -> str:
        if not (settings.llm_base_url and settings.llm_api_key and settings.llm_model):
            latest = messages[-1]["content"] if messages else ""
            return f"[NOVA demo] I received: {latest}"
        url = settings.llm_base_url.rstrip("/") + "/chat/completions"
        headers = {"Authorization": f"Bearer {settings.llm_api_key}"}
        payload = {"model": settings.llm_model, "messages": messages, "temperature": 0.4}
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()
        return data["choices"][0]["message"]["content"]
