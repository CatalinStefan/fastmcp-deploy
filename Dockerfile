FROM python:3.12-slim

# Prevent Python from buffering stdout/stderr
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install uv
RUN pip install --no-cache-dir uv

# Copy dependency files first (for Docker layer caching)
COPY pyproject.toml uv.lock ./

# Install dependencies into the container environment
RUN uv sync --locked

# Copy application code
COPY remote-server.py .

# Expose MCP HTTP port
EXPOSE 8000

# Run the MCP server
CMD ["uv", "run", "python", "remote-server.py"]