#!/bin/bash

# AI Prompt Optimizer - Production Startup Script
echo "🚀 Starting AI Prompt Optimizer..."
echo "📍 Working directory: $(pwd)"
echo "🐍 Python version: $(python --version)"
echo "📦 UV version: $(uv --version)"

# Set default port if not provided by Railway
export PORT=${PORT:-8080}
echo "🌐 Server will start on port: $PORT"
echo "🔧 PORT variable value: '$PORT'"
echo "🔧 PORT type: $(echo $PORT | wc -c) characters"

# Set Streamlit configuration for production
export STREAMLIT_SERVER_HEADLESS=true
export STREAMLIT_SERVER_ENABLE_CORS=false
export STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION=false

# Test critical imports before starting
echo "🔍 Testing critical imports..."
uv run python -c "
try:
    import streamlit
    import langchain_tavily  
    import langgraph
    import spacy
    print('✅ All critical imports successful')
except ImportError as e:
    print(f'❌ Import error: {e}')
    exit(1)
"

if [ $? -ne 0 ]; then
    echo "❌ Import test failed. Exiting..."
    exit 1
fi

echo "🎯 Starting Streamlit application..."
echo "🔧 Final command will use port: $PORT"

# Use explicit port substitution to avoid shell expansion issues
STREAMLIT_PORT="$PORT"
echo "🔧 STREAMLIT_PORT variable: '$STREAMLIT_PORT'"

exec uv run streamlit run app.py \
    --server.port="${STREAMLIT_PORT}" \
    --server.address=0.0.0.0 \
    --server.headless=true \
    --server.enableCORS=false \
    --server.enableXsrfProtection=false