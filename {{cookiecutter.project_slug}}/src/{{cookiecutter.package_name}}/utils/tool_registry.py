"""
Tool registry for the {{ cookiecutter.project_name }} MCP server.

Add your tool definitions here. Each entry maps a tool name to:
  (implementation_function, PydanticParamsModel, "description string")
"""

from typing import Any, Callable, Dict, Tuple, Type

from {{ cookiecutter.package_name }}.tools.example_tools import (
    CreateItemParams,
    DeleteItemParams,
    GetItemParams,
    ListItemsParams,
    UpdateItemParams,
    create_item,
    delete_item,
    get_item,
    list_items,
    update_item,
)

ToolDefinition = Tuple[Callable, Type[Any], str]


def get_tool_definitions() -> Dict[str, ToolDefinition]:
    """Return all available tool definitions."""
    return {
        "list_items": (
            list_items, ListItemsParams,
            "List items from {{ cookiecutter.project_name }}",
        ),
        "get_item": (
            get_item, GetItemParams,
            "Get a single item by ID",
        ),
        "create_item": (
            create_item, CreateItemParams,
            "Create a new item",
        ),
        "update_item": (
            update_item, UpdateItemParams,
            "Update an existing item",
        ),
        "delete_item": (
            delete_item, DeleteItemParams,
            "Delete an item",
        ),
    }
