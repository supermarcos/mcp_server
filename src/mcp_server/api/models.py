from pydantic import BaseModel
from typing import List, Optional, Dict

class ChatRequest(BaseModel):
    messages: List[Dict[str, str]]
    stream: bool = False

class ChatResponse(BaseModel):
    message: str
    usage: Optional[Dict[str, int]] = None

class ToolExecutionResponse(BaseModel):
    result: str
    success: bool

class HealthResponse(BaseModel):
    status: str
    version: str