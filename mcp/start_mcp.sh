#!/bin/bash

# MCP Server - Production Startup Script
echo "🚀 Starting MCP Prompt Optimizer Server..."
echo "📍 Working directory: $(pwd)"

# Activate virtual environment if it exists (for Nixpacks deployment)
if [ -d ".venv" ]; then
    echo "🐍 Activating virtual environment..."
    source .venv/bin/activate
fi

echo "🐍 Python version: $(python --version)"
echo "📦 UV version: $(uv --version)"

# Load environment variables if .env file exists
if [ -f ".env" ]; then
    echo "🔐 Loading environment variables from .env file..."
    export $(grep -v '^#' .env | xargs)
else
    echo "⚠️  No .env file found. Using environment variables from system."
fi

# Validate required environment variables
echo "🔍 Validating environment variables..."
if [ -z "$AIMLAPI_API_KEY" ] || [ "$AIMLAPI_API_KEY" = "your_aimlapi_key_here" ]; then
    echo "❌ AIMLAPI_API_KEY is not set or is using placeholder value"
    echo "📝 Please set your API key in the .env file or environment variables"
    exit 1
fi

if [ -z "$TAVILY_API_KEY" ] || [ "$TAVILY_API_KEY" = "your_tavily_api_key_here" ]; then
    echo "⚠️  TAVILY_API_KEY is not set. Agent-based optimization will not work."
fi

echo "✅ Environment validation complete"

# Set default port if not provided by Railway (Railway typically assigns dynamic ports)
export PORT=${PORT:-8080}
echo "🌐 MCP Server will start on port: $PORT"
echo "🔧 PORT variable value: '$PORT'"
echo "🔧 PORT type: $(echo $PORT | wc -c) characters"

# Test critical imports before starting
echo "🔍 Testing critical imports for MCP server..."
python -c "
try:
    import fastmcp
    import spacy
    import langchain_tavily  
    import langgraph
    import llm_optimizer
    print('✅ All MCP server imports successful')
except ImportError as e:
    print(f'❌ Import error: {e}')
    exit(1)
"

if [ $? -ne 0 ]; then
    echo "❌ MCP Import test failed. Exiting..."
    exit 1
fi

echo "🎯 Starting MCP Server..."
echo "🔧 Final command will use port: $PORT"

# Use explicit port substitution for MCP server
MCP_PORT="$PORT"
echo "🔧 MCP_PORT variable: '$MCP_PORT'"

# Start the FastMCP server (it will read PORT from environment)
exec python mcp_server_fastmcp.py