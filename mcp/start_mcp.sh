#!/bin/bash

# MCP Server - Production Startup Script
echo "🚀 Starting MCP Prompt Optimizer Server..."
echo "📍 Working directory: $(pwd)"
echo "🐍 Python version: $(python --version)"
echo "📦 UV version: $(uv --version)"

# Set default port if not provided by Railway
export PORT=${PORT:-8003}
echo "🌐 MCP Server will start on port: $PORT"
echo "🔧 PORT variable value: '$PORT'"
echo "🔧 PORT type: $(echo $PORT | wc -c) characters"

# Test critical imports before starting
echo "🔍 Testing critical imports for MCP server..."
uv run python -c "
try:
    import fastmcp
    import spacy
    import langchain_tavily  
    import langgraph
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

# Start the FastMCP server with proper host and port binding
exec uv run python mcp_server_fastmcp.py --host=0.0.0.0 --port="${MCP_PORT}"