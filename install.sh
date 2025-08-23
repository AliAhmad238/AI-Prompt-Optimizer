#!/bin/bash

# AI Prompt Optimizer Installation Script
echo "🚀 Installing AI Prompt Optimizer dependencies..."
echo "📍 Working directory: $(pwd)"
echo "🐍 Python version: $(python --version)"

# Check if uv is available
if command -v uv &> /dev/null; then
    echo "✅ Using uv for dependency management"
    echo "📦 UV version: $(uv --version)"
    
    # Create virtual environment if it doesn't exist
    if [ ! -d ".venv" ]; then
        echo "🔧 Creating virtual environment..."
        uv venv
    fi
    
    # Install dependencies with dynamic resolution
    echo "📦 Installing dependencies..."
    uv sync --no-cache
    
    # Verify critical packages
    echo "🔍 Verifying installation..."
    uv run python -c "import streamlit; print('✅ Streamlit installed')"
    uv run python -c "import langchain; print('✅ LangChain installed')"
    uv run python -c "import langgraph; print('✅ LangGraph installed')"
else
    echo "⚠️  uv not found, falling back to pip"
    python -m pip install --upgrade pip
    
    # Check if requirements.txt exists
    if [ -f "requirements.txt" ]; then
        python -m pip install -r requirements.txt
    else
        echo "❌ requirements.txt not found, installing from pyproject.toml"
        python -m pip install -e .
    fi
fi

echo "✅ Dependencies installed successfully!"