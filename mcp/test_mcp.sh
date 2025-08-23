#!/bin/bash

# Test MCP Server functionality
echo "🧪 Testing MCP Server..."

# Check if server is running
MCP_URL="http://localhost:8003"
echo "🔍 Checking if MCP server is running at $MCP_URL..."

# Test basic connectivity
if curl -s --connect-timeout 5 "$MCP_URL" > /dev/null; then
    echo "✅ MCP Server is responding"
    
    # Test MCP tools endpoint
    echo "🛠 Testing MCP tools..."
    curl -X POST "$MCP_URL/mcp" \
         -H "Content-Type: application/json" \
         -d '{
           "jsonrpc": "2.0",
           "id": 1,
           "method": "tools/list",
           "params": {}
         }' | jq '.' || echo "Tools test completed"
    
    echo ""
    echo "🎯 Testing prompt optimization..."
    curl -X POST "$MCP_URL/mcp" \
         -H "Content-Type: application/json" \
         -d '{
           "jsonrpc": "2.0",
           "id": 2,
           "method": "tools/call",
           "params": {
             "name": "optimize_prompt",
             "arguments": {
               "prompt": "Please can you help me optimize this very long and verbose prompt that contains unnecessary words",
               "method": "spacy",
               "aggressiveness": 0.8
             }
           }
         }' | jq '.' || echo "Optimization test completed"
         
else
    echo "❌ MCP Server is not responding at $MCP_URL"
    echo "💡 Make sure to start the server first:"
    echo "   cd mcp && ./start_mcp.sh"
fi