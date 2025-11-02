from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    app_name: str = "MCP Server"
    version: str = "0.1.0"
    host: str = "0.0.0.0"
    port: int = 8000
    mcp_port: int = 8001
    debug: bool = False  # Enable debug mode for remote debugging

    class ConfigDict:
        env_file = ".env"

settings = Settings()