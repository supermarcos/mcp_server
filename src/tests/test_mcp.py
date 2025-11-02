import pytest
import asyncio
from src.mcp_server.mcp.server import app as mcp_app

@pytest.mark.asyncio
async def test_list_tools():
    """Test MCP tool listing"""
    tools = await mcp_app.list_tools()
    assert isinstance(tools, list)
    assert len(tools) > 0

    # Check tool structure
    for tool in tools:
        assert hasattr(tool, 'name')
        assert hasattr(tool, 'description')
        assert hasattr(tool, 'inputSchema')

@pytest.mark.asyncio
async def test_call_tool_echo():
    """Test echo tool execution"""
    result = await mcp_app.call_tool("echo", {"text": "test"})
    assert result is not None
    assert len(result) > 0

@pytest.mark.asyncio
async def test_call_tool_calculate():
    """Test calculate tool execution"""
    result = await mcp_app.call_tool("calculate", {"expression": "2 + 2"})
    assert result is not None
    assert "4" in str(result)

@pytest.mark.asyncio
async def test_list_resources():
    """Test resource listing"""
    resources = await mcp_app.list_resources()
    assert isinstance(resources, list)
    assert len(resources) > 0

@pytest.mark.asyncio
async def test_read_resource():
    """Test resource reading"""
    content = await mcp_app.read_resource("file:///server_info")
    assert content is not None
    assert "MCP FastAPI Server" in content