"""
{{ cookiecutter.project_name }} MCP Server

{{ cookiecutter.project_description }}.
"""

__version__ = "0.1.0"

from {{ cookiecutter.package_name }}.server import {{ cookiecutter.project_name.replace(' ', '') }}MCP

__all__ = ["{{ cookiecutter.project_name.replace(' ', '') }}MCP"]
