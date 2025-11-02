# MCP Server with FastAPI

A self-contained Model Context Protocol (MCP) server with FastAPI REST endpoints.

## Features

-   MCP server following best practices
-   FastAPI REST API with Swagger documentation
-   Streaming endpoints for LLM connectivity
-   Docker container support
-   Comprehensive testing framework
-   Self-documenting APIs

## Quick Start

### Using Docker

```bash
docker build -t mcp-server .
docker run -p 8000:8000 mcp-server
```

### Using UV

# Install dependencies

uv pip install -e .

# Run the server

python -m mcp_server.main

### Testing

```bash
pytest tests/
```
