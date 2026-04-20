# {{ cookiecutter.project_name }} MCP Server

{{ cookiecutter.project_description }}, built with [FastMCP 2.0](https://gofastmcp.com).

## Quick Start

```bash
# Install
uv sync

# Set credentials
cp .env.example .env
# Edit .env with your actual credentials

# Run with stdio (for Claude Desktop, Kiro, etc.)
uv run {{ cookiecutter.project_slug }}

# Run with HTTP transport
uv run {{ cookiecutter.project_slug }} --transport streamable-http --port 8080
```

## Configuration

| Env Variable | CLI Flag | Description |
|---|---|---|
{% if cookiecutter.api_auth_type == 'bearer_token' -%}
| `{{ cookiecutter.api_key_env_var }}` | `--api-key` | API key (required) |
| `{{ cookiecutter.project_name.upper().replace(' ', '_') }}_BASE_URL` | `--base-url` | API base URL (default: `{{ cookiecutter.api_base_url }}`) |
{% else -%}
| `{{ cookiecutter.project_name.upper().replace(' ', '_') }}_BASE_URL` | `--base-url` | API base URL (required) |
| `{{ cookiecutter.project_name.upper().replace(' ', '_') }}_USERNAME` | `--username` | API username (required) |
| `{{ cookiecutter.project_name.upper().replace(' ', '_') }}_PASSWORD` | `--password` | API password (required) |
{% endif -%}
| `MCP_TRANSPORT` | `--transport` | Transport: `stdio`, `sse`, `streamable-http` |
| `MCP_TOOL_PACKAGE` | — | Tool package: `full`, `read_only`, `none` |

## Tool Packages

- **full** (default) — All tools (CRUD)
- **read_only** — Read-only tools
- **none** — No tools loaded

## Available Tools

| Tool | Description |
|---|---|
| `list_items` | List items with pagination and search |
| `get_item` | Get a single item by ID |
| `create_item` | Create a new item |
| `update_item` | Update an existing item |
| `delete_item` | Delete an item |

## Adding New Tools

1. Create a new file in `src/{{ cookiecutter.package_name }}/tools/` with your Pydantic param models and tool functions
2. Register them in `src/{{ cookiecutter.package_name }}/utils/tool_registry.py`
3. Add tool names to `config/tool_packages.yaml`

## MCP Client Config

```json
{
  "mcpServers": {
    "{{ cookiecutter.project_slug }}": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/{{ cookiecutter.project_slug }}", "{{ cookiecutter.project_slug }}"],
      "env": {
{% if cookiecutter.api_auth_type == 'bearer_token' %}        "{{ cookiecutter.api_key_env_var }}": "your_key_here"
{% else %}        "{{ cookiecutter.project_name.upper().replace(' ', '_') }}_BASE_URL": "{{ cookiecutter.api_base_url }}",
        "{{ cookiecutter.project_name.upper().replace(' ', '_') }}_USERNAME": "your_user",
        "{{ cookiecutter.project_name.upper().replace(' ', '_') }}_PASSWORD": "your_pass"
{% endif %}      }
    }
  }
}
```

## Development

```bash
uv sync
uv pip install pytest
uv run pytest
```
