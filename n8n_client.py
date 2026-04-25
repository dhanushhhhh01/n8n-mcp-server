import httpx
import logging
from typing import Any, Dict, Optional

logger = logging.getLogger("n8n-mcp-server")

class N8NClient:
    def __init__(self, base_url: Optional[str] = None, api_key: Optional[str] = None):
        self.base_url = base_url
        self.api_key = api_key

    async def trigger_webhook(self, webhook_url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Triggers an n8n webhook with the given payload.
        webhook_url: The full URL of the n8n production or test webhook.
        """
        async with httpx.AsyncClient() as client:
            headers = {}
            if self.api_key:
                headers["X-N8N-API-KEY"] = self.api_key
            
            try:
                logger.info(f"Triggering n8n webhook: {webhook_url}")
                response = await client.post(webhook_url, json=payload, headers=headers)
                response.raise_for_status()
                return {
                    "status": "success",
                    "data": response.json() if response.content else "No content returned"
                }
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error triggering n8n: {e.response.status_code} - {e.response.text}")
                return {"status": "error", "message": str(e), "details": e.response.text}
            except Exception as e:
                logger.error(f"Unexpected error triggering n8n: {str(e)}")
                return {"status": "error", "message": str(e)}
