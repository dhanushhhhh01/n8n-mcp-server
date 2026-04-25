import os
import json
import asyncio
from typing import Dict, Any, List
from mcp.server.fastmcp import FastMCP
from n8n_client import N8NClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("n8n Automation Server")

# Initialize n8n client
n8n = N8NClient(
    api_key=os.getenv("N8N_API_KEY")
)

@mcp.tool()
async def trigger_n8n_workflow(webhook_url: str, payload_json: str) -> str:
    """
    Triggers an n8n workflow via its webhook URL.
    
    Args:
        webhook_url: The full n8n webhook URL (production or test).
        payload_json: A stringified JSON object containing the data to send to the workflow.
    """
    try:
        payload = json.loads(payload_json)
        result = await n8n.trigger_webhook(webhook_url, payload)
        return json.dumps(result, indent=2)
    except json.JSONDecodeError:
        return "Error: Invalid JSON provided in payload_json."
    except Exception as e:
        return f"Error: {str(e)}"

@mcp.tool()
async def get_mcp_instructions() -> str:
    """Returns instructions on how to use this n8n MCP server."""
    return (
        "This server allows you to trigger n8n workflows directly. "
        "To use it, ensure you have an n8n workflow with a 'Webhook' node. "
        "Copy the production or test URL and pass it to 'trigger_n8n_workflow' along with any required data."
    )

if __name__ == "__main__":
    mcp.run()
