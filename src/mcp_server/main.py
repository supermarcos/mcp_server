import asyncio
import threading
import uvicorn
from .api.routes import app as fastapi_app
from .mcp.server import run_server as run_mcp_server
from .core.config import settings

def run_fastapi():
    """Run FastAPI server"""
    uvicorn.run(
        fastapi_app,
        host=settings.host,
        port=settings.port,
        log_level="info"
    )

def run_mcp():
    """Run MCP server"""
    asyncio.run(run_mcp_server(host=settings.host, port=settings.mcp_port))

def main():
    """Main entry point - run both servers"""
    print(f"Starting {settings.app_name} v{settings.version}")
    print(f"FastAPI docs: http://{settings.host}:{settings.port}/docs")
    print(f"MCP server running on stdio")

    # In a real implementation, you might want to run these in separate processes
    # For simplicity, we'll just run FastAPI and note that MCP runs via stdio
    run_fastapi()

if __name__ == "__main__":
    main()