#!/bin/bash

# AI Prompt Optimizer Installation Script
echo "🚀 Installing AI Prompt Optimizer dependencies..."

# Check if uv is available
if command -v uv &> /dev/null; then
    echo "✅ Using uv for dependency management"
    uv sync --frozen
else
    echo "⚠️  uv not found, falling back to pip"
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
fi

echo "✅ Dependencies installed successfully!"