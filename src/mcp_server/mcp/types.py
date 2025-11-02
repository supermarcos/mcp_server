from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel
import mcp.types as mcp_types

class ChatMessage(BaseModel):
    """Chat message for streaming responses"""
    role: str
    content: str

class StreamResponse(BaseModel):
    """Streaming response model"""
    chunk: str
    is_final: bool = False

class ToolExecutionRequest(BaseModel):
    """Tool execution request"""
    name: str
    arguments: Dict[str, Any]