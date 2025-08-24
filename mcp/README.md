# MCP Prompt Optimizer Server

This directory contains the MCP (Model Control Protocol) server for the AI Prompt Optimizer project.

## 🔐 **Environment Setup**

### **Local Development**:
```bash
cd mcp
chmod +x setup_env.sh
./setup_env.sh
```

This will:
- Create `.env` file from template
- Set secure file permissions (600)
- Guide you through adding API keys

### **Required API Keys**:
- **AIMLAPI_API_KEY**: Get from [aimlapi.com](https://aimlapi.com)
- **TAVILY_API_KEY**: Get from [tavily.com](https://tavily.com)

### **Railway Deployment**:
Set environment variables in Railway dashboard:
```
AIMLAPI_API_KEY=your_actual_key
TAVILY_API_KEY=your_actual_key  
PORT=8003
```

## 🚀 **Railway Deployment** (Recommended)

### **Setup Steps**:

1. **Create New Railway Service**:
   - Go to your Railway dashboard
   - Click "+ New" → "GitHub Repo"
   - Select your repository
   - Choose "Add Service" and set **Root Directory** to `mcp/`

2. **Configure Environment Variables**:
   ```
   AIMLAPI_API_KEY=your_aiml_api_key
   TAVILY_API_KEY=your_tavily_api_key
   PORT=8003
   ```

3. **Networking Configuration**:
   - Railway will auto-assign a domain like: `mcp-server-production.up.railway.app`
   - Port: `8003` (configured in railway.toml)
   - Domain will be publicly accessible

4. **Deploy**: Railway will automatically:
   - Detect the nixpacks.toml configuration
   - Install dependencies using uv
   - Deploy on port 8003

## 🔧 **MCP Server Features**

- **Prompt Optimization Tools**: 
  - `optimize_prompt`: Optimize prompts using simple, agent, or spacy methods
  - `get_available_personas`: List available optimization personas
  - `count_tokens`: Count tokens for different models

- **Resources**:
  - `config://optimization-methods`: Available optimization methods
  - `config://personas`: Available personas
  - `config://persona/{persona_id}`: Specific persona details

- **Prompts**:
  - `optimize_for_persona`: Create persona-specific optimization prompts

## 🌐 **Usage**

Once deployed, your MCP server will be available at:
- Railway URL: `https://your-mcp-service.railway.app`
- Local: `http://localhost:8003`

### **Connect to Claude Desktop**

Add to your Claude Desktop MCP settings:
```json
{
  "mcpServers": {
    "prompt-optimizer": {
      "command": "curl",
      "args": ["-X", "POST", "https://your-mcp-service.railway.app/mcp"]
    }
  }
}
```

## 🛠 **Local Development**

```bash
# Setup environment
cd mcp
chmod +x setup_env.sh
./setup_env.sh

# Install dependencies
uv venv
source .venv/bin/activate
uv sync

# Run locally
chmod +x start_mcp.sh
./start_mcp.sh

# Or directly with uv
uv run python mcp_server_fastmcp.py --host=0.0.0.0 --port=8003
```

## 🚀 **Nixpacks Deployment Details**

The service uses Nixpacks for deployment with:
- Python 3.12 runtime
- UV package manager for fast dependency installation
- Virtual environment management
- Automatic startup script execution

Configuration files:
- `nixpacks.toml`: Build configuration
- `railway.toml`: Railway-specific settings
- `start_mcp.sh`: Startup script with environment validation