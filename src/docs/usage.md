# Usage Guide

## MCP Server Usage

### Connecting to MCP Clients

The MCP server communicates via stdio. To use with an MCP client:

# The server is designed to be spawned by MCP clients

## Available Tools
echo: Echo back input text

## calculate: Evaluate mathematical expressions

get_time: Get current server time

## Available Resources
server_info: Information about the MCP server

## FastAPI REST API Usage

```bash
curl http://localhost:8000/health
````

## List Available Tools

```bash
curl http://localhost:8000/tools
```

## Execute a Tool

```bash
curl -X POST http://localhost:8000/tools/echo \
    -H "Content-Type: application/json" \
    -d '{"name": "echo", "arguments": {"text": "Hello, MCP!"}}'
```

## Chat Completions (Non-Streaming)

```bash
curl -X POST http://localhost:8000/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "messages": [
            {"role": "user", "content": "Hello!"}
        ],
        "stream": false
    }'
```

## Chat Completions (Streaming)

```bash
curl -N -X POST http://localhost:8000/chat/completions \
    -H "Content-Type: application/json" \
    -d '{
        "messages": [
            {"role": "user", "content": "Hello!"}
        ],
        "stream": true
    }'
```

### Docker Usage

# Build the Docker image

```bash
docker build -t mcp-server .
```

# Run the Docker container

```bash
docker run -p 8000:8000 mcp-server
```

## Development with hot-reloading

```bash
docker run -p 8000:8000 -v $(pwd)/src:/app/src mcp-server
```

## Testing

```bash
pytest tests/ -v
```

## Run specific test categories:

```bash
pytest tests/test_api.py -v  # API tests
pytest tests/test_mcp.py -v   # MCP server tests
```

## 6. Build and Run Instructions

### Using UV (Recommended)

# Install UV if not already installed

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

# Install dependencies

```bash
uv pip install -e .
```

# Run the server

```bash
python -m mcp_server.main
```

### Using Docker

# Build the image

```bash
docker build -t mcp-server .
```

# Run the container

```bash
docker run -p 8000:8000 mcp-server
```

## Running Tests

```bash
uv pip install -e ".[dev]"
```

# Run tests

```bash
pytest tests/ -v
``

```
