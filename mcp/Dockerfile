# Build timestamp to force cache invalidation: 2025-08-24
ARG CACHE_BUST=2025-08-24
FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set working directory
WORKDIR /app

# Copy local pyproject.toml (in mcp directory)
COPY pyproject.toml ./

# Install dependencies using dynamic resolution
RUN uv sync --no-cache

# Copy MCP server files with explicit verification
COPY *.py ./
COPY start_mcp.sh ./

# DEBUG: List all files and verify start_mcp.sh exists
RUN echo "=== LISTING ALL FILES ===" && ls -la
RUN echo "=== CHECKING FOR start_mcp.sh ===" && test -f start_mcp.sh && echo "start_mcp.sh found!" || echo "start_mcp.sh NOT FOUND!"
RUN echo "=== FILE DETAILS ===" && ls -la start_mcp.sh

# Make startup script executable (FORCED UPDATE 2025-08-24)
RUN chmod +x start_mcp.sh && echo "chmod completed successfully"

# Expose port 8003 (MCP server port)
EXPOSE 8003

# Use the startup script
CMD ["./start_mcp.sh"]