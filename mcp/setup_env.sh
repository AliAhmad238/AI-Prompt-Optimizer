#!/bin/bash

# MCP Server Environment Setup Script
echo "🔐 Setting up MCP Server Environment..."

MCP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ENV_FILE="$MCP_DIR/.env"
TEMPLATE_FILE="$MCP_DIR/.env.template"

# Check if .env already exists
if [ -f "$ENV_FILE" ]; then
    echo "⚠️  .env file already exists at: $ENV_FILE"
    read -p "Do you want to overwrite it? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "❌ Setup cancelled. Existing .env file preserved."
        exit 0
    fi
fi

# Copy template to .env
if [ -f "$TEMPLATE_FILE" ]; then
    cp "$TEMPLATE_FILE" "$ENV_FILE"
    echo "✅ Created .env file from template"
else
    echo "❌ Template file not found: $TEMPLATE_FILE"
    exit 1
fi

# Make the file read/write for owner only (security)
chmod 600 "$ENV_FILE"

echo "🔧 Please edit the .env file and add your API keys:"
echo "   File location: $ENV_FILE"
echo ""
echo "📝 Required API keys:"
echo "   - AIMLAPI_API_KEY: Get from https://aimlapi.com"
echo "   - TAVILY_API_KEY: Get from https://tavily.com"
echo ""
echo "⚠️  SECURITY NOTE: Never commit the .env file to version control!"
echo "   The .env file is already in .gitignore"
echo ""

# Optionally open the file in default editor
if command -v code &> /dev/null; then
    read -p "Open .env file in VS Code? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        code "$ENV_FILE"
    fi
elif [ -n "$EDITOR" ]; then
    read -p "Open .env file in $EDITOR? (y/N): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        $EDITOR "$ENV_FILE"
    fi
fi

echo "✅ MCP Environment setup complete!"