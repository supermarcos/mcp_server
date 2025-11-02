import pytest
from fastapi.testclient import TestClient

def test_health_check(client: TestClient):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data

def test_list_tools(client: TestClient):
    """Test tools listing endpoint"""
    response = client.get("/tools")
    assert response.status_code == 200
    data = response.json()
    assert "tools" in data

def test_chat_completion(client: TestClient):
    """Test chat completion endpoint"""
    chat_data = {
        "messages": [
            {"role": "user", "content": "Hello, world!"}
        ],
        "stream": False
    }
    response = client.post("/chat/completions", json=chat_data)
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "usage" in data

def test_chat_completion_streaming(client: TestClient):
    """Test streaming chat completion"""
    chat_data = {
        "messages": [
            {"role": "user", "content": "Hello, world!"}
        ],
        "stream": True
    }
    response = client.post("/chat/completions", json=chat_data)
    assert response.status_code == 200
    assert "text/event-stream" in response.headers["content-type"]

def test_list_resources(client: TestClient):
import time

def test_chat_completion_streaming_long_text(client: TestClient):
    """Test streaming chat completion with long text and simulated delay per word"""
    long_text = "This is a long message to be streamed word by word with a delay."
    chat_data = {
        "messages": [
            {"role": "user", "content": long_text}
        ],
        "stream": True
    }
    start_time = time.time()
    response = client.post("/chat/completions", json=chat_data, stream=True)
    assert response.status_code == 200
    assert "text/event-stream" in response.headers["content-type"]

    # Collect streamed chunks
    def test_chat_completion_streaming_long_text(client: TestClient):
        """Test streaming chat completion with long text and simulated delay per word"""
        long_text = "This is a long message to be streamed word by word with a delay."
        chat_data = {
            "messages": [
                {"role": "user", "content": long_text}
            ],
            "stream": True
        }
        response = client.post("/chat/completions", json=chat_data)
        assert response.status_code == 200
        assert "text/event-stream" in response.headers["content-type"]

        # Collect streamed chunks
        chunks = []
        decoded = response.content.decode()
        for line in decoded.splitlines():
            if line.startswith("data: ") and "[DONE]" not in line:
                chunks.append(line)

        # There should be multiple chunks (one per word)
        assert len(chunks) > 5
        assert "Processed" in chunks[0]
        assert "is_final" in chunks[-1]