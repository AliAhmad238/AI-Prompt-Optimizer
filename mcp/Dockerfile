FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set working directory
WORKDIR /app

# Copy local pyproject.toml (in mcp directory)
COPY pyproject.toml ./

# Install dependencies using dynamic resolution
RUN uv sync --no-cache

# Copy MCP server files
COPY *.py ./
COPY start_mcp.sh ./

# Make startup script executable
RUN chmod +x start_mcp.sh

# Expose port 8003 (MCP server port)
EXPOSE 8003

# Use the startup script
CMD ["./start_mcp.sh"]