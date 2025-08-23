FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Set working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies using dynamic resolution
RUN uv sync --no-cache

# Copy application code
COPY . .

# Make startup script executable
RUN chmod +x start.sh

# Expose port 8080 (default, Railway will override with PORT env var)
EXPOSE 8080

# Run the application using startup script
CMD ["./start.sh"]