# n8n-mcp-server 🚀

An open-source **Model Context Protocol (MCP)** server that allows AI agents (like Claude Desktop, Gemini, or Cursor) to natively trigger **n8n** workflows as tools.

## 🌟 Why this exists?
Connecting AI agents to real-world business logic should be easy. This server bridges the gap between the bleeding-edge MCP protocol and the most powerful open-source automation platform, **n8n**.

## 🛠️ Features
- **Dynamic Workflow Execution**: Trigger any n8n workflow via its Webhook URL.
- **Payload Support**: Pass complex JSON data from the LLM directly into your n8n workflow.
- **FastMCP Powered**: Built on the latest high-performance MCP Python SDK.

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- A running instance of [n8n](https://n8n.io/)

### 2. Installation
```bash
git clone https://github.com/dhanushhhhh01/n8n-mcp-server
cd n8n-mcp-server
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file:
```env
N8N_API_KEY=your_n8n_api_key_here
```

### 4. Running the Server
```bash
python mcp_n8n_server.py
```

### 5. Connecting to Claude Desktop
Add this to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "n8n": {
      "command": "python",
      "args": ["/path/to/n8n-mcp-server/mcp_n8n_server.py"]
    }
  }
}
```

## 🤖 Example Usage
**User:** "Analyze this spreadsheet and send the result to my n8n Slack automation."

**AI Agent:** *Calls `trigger_n8n_workflow` with the analyzed data and your Slack webhook URL.*

---
Built by [Dhanush Ramesh Babu](https://github.com/dhanushhhhh01) as a bridge for the next generation of Agentic AI.
