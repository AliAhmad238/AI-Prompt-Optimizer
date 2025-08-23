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

# Expose port 8080 (default, Railway will override with PORT env var)
EXPOSE 8080

# Run the application using PORT environment variable
CMD ["sh", "-c", "uv run streamlit run app.py --server.port=${PORT:-8080} --server.address=0.0.0.0"]