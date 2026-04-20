"""Configuration module for the {{ cookiecutter.project_name }} MCP server."""

from typing import Optional

from pydantic import BaseModel, Field


class ServerConfig(BaseModel):
    """Server configuration for {{ cookiecutter.project_name }} MCP."""
{% if cookiecutter.api_auth_type == 'bearer_token' %}
    api_key: str = Field(..., description="{{ cookiecutter.project_name }} API key")
    base_url: str = Field(
        default="{{ cookiecutter.api_base_url }}",
        description="{{ cookiecutter.project_name }} API base URL",
    )
{% else %}
    base_url: str = Field(..., description="{{ cookiecutter.project_name }} API base URL")
    username: str = Field(..., description="API username")
    password: str = Field(..., description="API password")
{% endif %}
    debug: bool = False
    timeout: int = 30
