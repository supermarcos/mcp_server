import asyncio
from typing import Any, AsyncIterator, Dict, List
from pydantic import AnyUrl
import mcp
import mcp.server as mcp_server
import mcp.types as mcp_types
from mcp.server import NotificationOptions, Server
from mcp.server.models import InitializationOptions

from .types import ChatMessage, StreamResponse

# Create server instance
app = Server("mcp-fastapi-server")

# Make handler both a decorator and a callable method
@app.list_tools()
async def handle_list_tools() -> list[mcp_types.Tool]:
    """List available tools"""
    return [
        mcp_types.Tool(
            name="echo",
            description="Echo back the input text",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "Text to echo back"
                    }
                },
                "required": ["text"]
            }
        ),
        mcp_types.Tool(
            name="calculate",
            description="Perform basic calculations",
            inputSchema={
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression to evaluate"
                    }
                },
                "required": ["expression"]
            }
        ),
        mcp_types.Tool(
            name="get_time",
            description="Get current server time",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        )
    ]

@app.call_tool()
async def handle_call_tool(
    name: str,
    arguments: dict[str, Any] | None
) -> list[mcp_types.TextContent | mcp_types.ImageContent | mcp_types.EmbeddedResource]:
    """Handle tool execution"""
    if name == "echo":
        text = arguments.get("text", "") if arguments else ""
        return [mcp_types.TextContent(type="text", text=f"Echo: {text}")]

    elif name == "calculate":
        if not arguments or "expression" not in arguments:
            raise ValueError("Expression is required")

        expression = arguments["expression"]
        try:
            # Basic safe evaluation - in production, use a proper expression evaluator
            result = eval(expression, {"__builtins__": {}})
            return [mcp_types.TextContent(type="text", text=f"Result: {result}")]
        except Exception as e:
            return [mcp_types.TextContent(type="text", text=f"Error: {str(e)}")]

    elif name == "get_time":
        import datetime
        current_time = datetime.datetime.now().isoformat()
        return [mcp_types.TextContent(type="text", text=f"Current server time: {current_time}")]

    else:
        raise ValueError(f"Unknown tool: {name}")

@app.list_resources()
async def handle_list_resources() -> list[mcp_types.Resource]:
    """List available resources"""
    return [
        mcp_types.Resource(
            uri=AnyUrl.build(scheme="file", host="", path="/server_info"),
            name="Server Information",
            description="Information about this MCP server",
            mimeType="text/plain"
        )
    ]
@app.read_resource()
async def handle_read_resource(uri: AnyUrl) -> str:
    """Read resource content"""
    uri_str = str(uri)
    if uri_str == "file:///server_info":
        return "MCP FastAPI Server v0.1.0\nThis server provides tools for echo, calculation, and time retrieval."
    else:
        raise ValueError(f"Unknown resource: {uri_str}")

# Expose simple awaitable wrappers on the Server instance so callers (and tests)
# can call `mcp_app.list_tools()`, `mcp_app.call_tool(...)`, etc. The Server
# class provides decorator helpers for registering handlers, but tests and the
# FastAPI routes expect awaitable callables with these names on the instance.


# Override the Server instance's methods with our wrappers
# Type checkers will complain but this makes the methods awaitable at runtime
# which is what the FastAPI routes need
setattr(app, 'list_tools', handle_list_tools)  # type: ignore
setattr(app, 'call_tool', handle_call_tool)    # type: ignore
setattr(app, 'list_resources', handle_list_resources)  # type: ignore
setattr(app, 'read_resource', handle_read_resource)    # type: ignore

# Streaming capability for chat-like interactions
async def generate_streaming_response(messages: List[ChatMessage]) -> AsyncIterator[StreamResponse]:
    """Generate streaming response for chat messages"""
    last_message = messages[-1].content if messages else "Hello!"

    # Simulate streaming by breaking the response into chunks
    words = last_message.split()
    response = f"Processed your message: {last_message}"

    for i, word in enumerate(response.split()):
        yield StreamResponse(chunk=word + " ", is_final=(i == len(response.split()) - 1))
        await asyncio.sleep(0.1)

async def run_server(host: str = "0.0.0.0", port: int = 8001):
    """Run the MCP server"""
    from mcp.server.stdio import stdio_server

    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="mcp-fastapi-server",
                server_version="0.1.0",
                capabilities=app.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={}
                )
            ),
        )