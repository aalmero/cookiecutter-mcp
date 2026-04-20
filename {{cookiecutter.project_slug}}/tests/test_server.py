"""Tests for the {{ cookiecutter.project_name }} MCP server."""

import asyncio
import unittest

from {{ cookiecutter.package_name }}.server import {{ cookiecutter.project_name.replace(' ', '') }}MCP


class TestMCPServer(unittest.TestCase):
    def setUp(self):
{% if cookiecutter.api_auth_type == 'bearer_token' %}
        self.config = {
            "api_key": "test_key_123",
            "base_url": "{{ cookiecutter.api_base_url }}",
        }
{% else %}
        self.config = {
            "base_url": "{{ cookiecutter.api_base_url }}",
            "username": "test_user",
            "password": "test_pass",
        }
{% endif %}
        self.server = {{ cookiecutter.project_name.replace(' ', '') }}MCP(self.config)

    def test_server_creates_fastmcp_instance(self):
        self.assertEqual(self.server.mcp.name, "{{ cookiecutter.project_name }}")

    def test_server_registers_tools(self):
        tools = asyncio.run(self.server.mcp.list_tools())
        tool_names = [t.name for t in tools]
        self.assertIn("list_items", tool_names)
        self.assertIn("get_item", tool_names)
        self.assertIn("list_tool_packages", tool_names)

    def test_tool_count_matches_full_package(self):
        tools = asyncio.run(self.server.mcp.list_tools())
        # 5 tools in full package + 1 introspection tool
        self.assertEqual(len(tools), 6)


if __name__ == "__main__":
    unittest.main()
