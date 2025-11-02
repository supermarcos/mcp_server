**docs/architecture.md**

```markdown
# Architecture Documentation

## Overview

This application provides a dual-interface server:

1. **MCP Server**: Standard Model Context Protocol server for AI/LLM integration
2. **FastAPI REST API**: Traditional REST endpoints for general use

## Components

### MCP Server

-   Located in `src/mcp_server/mcp/`
-   Implements MCP protocol using the official MCP Python SDK
-   Provides tools, resources, and streaming capabilities
-   Runs on stdio for client communication

### FastAPI REST API

-   Located in `src/mcp_server/api/`
-   Provides RESTful endpoints for tool execution and chat
-   Includes Swagger auto-documentation
-   Supports both streaming and non-streaming responses

### Core Configuration

-   Centralized settings management
-   Environment variable support

## Communication Flow

MCP Client <--> MCP Server (stdio)
HTTP Client <--> FastAPI (HTTP/REST)

Both interfaces share the same core tool implementations.

## Streaming Architecture

The streaming endpoint uses Server-Sent Events (SSE) to provide real-time responses, making it compatible with LLM chat interfaces.

## Testing Strategy

-   Unit tests for individual components
-   Integration tests for API endpoints
-   Async testing support for MCP server
```
