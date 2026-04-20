# Cookiecutter MCP Server

A [Cookiecutter](https://cookiecutter.readthedocs.io/) template for scaffolding Model Context Protocol (MCP) servers built with [FastMCP 2.0](https://gofastmcp.com).

Generates a production-ready MCP server project with:
- FastMCP 2.0 server with tool package system
- REST API client with configurable auth (Bearer token or Basic Auth)
- Example tools with Pydantic parameter models
- CLI with stdio/SSE/HTTP transport support
- Tool package YAML config (full, read_only, none)
- Tests for tools and server
- README with usage and MCP client config

## Usage

```bash
pip install cookiecutter
cookiecutter cookiecutter-mcp/
```

You'll be prompted for:

| Variable | Default | Description |
|---|---|---|
| `project_name` | My Service | Human-readable service name |
| `project_slug` | my-service-mcp | Package/directory name |
| `package_name` | my_service_mcp | Python package name |
| `api_base_url` | https://api.example.com/v1 | Target API base URL |
| `api_auth_type` | bearer_token | Auth type: `bearer_token` or `basic_auth` |
| `api_key_env_var` | MY_SERVICE_API_KEY | Env var name for the API key/credentials |

## After Generation

```bash
cd my-service-mcp
uv sync
# Edit .env with your credentials
cp .env.example .env
# Run tests
uv run pytest
# Start the server
uv run my-service-mcp
```
