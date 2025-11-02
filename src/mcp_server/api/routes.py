from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
import asyncio
import inspect
from typing import Any, Dict

from .models import ChatRequest, ChatResponse, ToolExecutionResponse, HealthResponse
from ..mcp.server import app as mcp_app, generate_streaming_response
from ..mcp.types import ChatMessage
from ..core.config import settings

# Enable remote debugging if requested
if settings.debug:
    try:
        import debugpy
        debugpy.listen(("0.0.0.0", 5678))
        print("⚡ debugpy listening on port 5678")
    except ImportError:
        print("debugpy not available")

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.version,
    description="MCP Server with FastAPI REST endpoints",
    docs_url="/docs",
    redoc_url="/redoc",
    debug=settings.debug
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_model=HealthResponse)
async def root():
    """Root endpoint with health check"""
    return HealthResponse(
        status="healthy",
        version=settings.version
    )

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.version
    )
@app.get("/tools")
async def list_tools() -> Dict[str, Any]:
    """List available MCP tools"""
    try:
        tools = mcp_app.list_tools()
        # support both sync and async implementations of list_tools
        if inspect.isawaitable(tools):
            tools = await tools
        return {"tools": tools}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/tools/execute")
async def execute_tool(tool_request: Dict[str, Any]) -> ToolExecutionResponse:
    """Execute an MCP tool"""
    try:
        name = tool_request.get("name")
        arguments = tool_request.get("arguments", {})

        if not name:
            raise HTTPException(status_code=400, detail="Tool name is required")

        # Try to call `call_tool` in a flexible way — some implementations
        # accept (name, arguments_dict) and some accept (name, **kwargs).
        callable_obj = getattr(mcp_app, "call_tool")
        try:
            maybe = callable_obj(name, arguments)
            if inspect.isawaitable(maybe):
                result = await maybe
            else:
                result = maybe
        except TypeError:
            # Fallback to calling with keyword-expanded args
            maybe = callable_obj(name, **(arguments or {}))
            if inspect.isawaitable(maybe):
                result = await maybe
            else:
                result = maybe
        return ToolExecutionResponse(
            result=str(result),
            success=True
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat/completions")
async def chat_completions(chat_request: ChatRequest):
    """Chat completions endpoint with streaming support"""
    try:
        messages = [ChatMessage(**msg) for msg in chat_request.messages]

        if chat_request.stream:
            async def generate():
                async for chunk in generate_streaming_response(messages):
                    # Pydantic v2: prefer `model_dump_json()` over `json()`
                    try:
                        payload = chunk.model_dump_json()
                    except AttributeError:
                        # fallback for older pydantic versions
                        payload = chunk.json()  # type: ignore
                    yield f"data: {payload}\n\n"
                    await asyncio.sleep(0.1)
                yield "data: [DONE]\n\n"

            return StreamingResponse(
                generate(),
                media_type="text/event-stream",
                headers={
                    "Cache-Control": "no-cache",
                    "Connection": "keep-alive",
                }
            )
        else:
            # Non-streaming response
            response_text = "Processed your message"
            if messages:
                response_text = f"Processed: {messages[-1].content}"

            return ChatResponse(
                message=response_text,
                usage={"prompt_tokens": 10, "completion_tokens": 5}
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/resources")
async def list_resources():
    """List available MCP resources"""
    try:
        maybe = mcp_app.list_resources()
        if inspect.isawaitable(maybe):
            resources = await maybe
        else:
            resources = maybe
        return {"resources": resources}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/resources/{uri:path}")
async def read_resource():
    """Read MCP resource content"""
    try:
        maybe = mcp_app.read_resource()
        if inspect.isawaitable(maybe):
            content = await maybe
        else:
            content = maybe
        return {"content": content}
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))