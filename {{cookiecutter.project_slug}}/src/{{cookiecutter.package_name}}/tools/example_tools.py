"""
Example tools for the {{ cookiecutter.project_name }} MCP server.

Replace these with your actual API tools. Each tool follows the pattern:
  1. Define a Pydantic BaseModel for parameters
  2. Define a function: fn(client: APIClient, params: YourParams) -> dict
  3. Register it in utils/tool_registry.py
"""

import logging
from typing import Any, Dict, Optional

from pydantic import BaseModel, Field

from {{ cookiecutter.package_name }}.utils.api_client import APIClient

logger = logging.getLogger(__name__)


# --- Parameter Models ---
# Define Pydantic models for each tool's input parameters.
# FastMCP auto-generates the JSON schema from these models.


class ListItemsParams(BaseModel):
    """Parameters for listing items."""
    limit: int = Field(default=50, description="Maximum number of items to return")
    offset: int = Field(default=0, description="Offset for pagination")
    query: Optional[str] = Field(default=None, description="Search query")


class GetItemParams(BaseModel):
    """Parameters for getting a single item."""
    item_id: str = Field(..., description="Item ID")


class CreateItemParams(BaseModel):
    """Parameters for creating an item."""
    name: str = Field(..., description="Item name")
    description: Optional[str] = Field(default=None, description="Item description")


class UpdateItemParams(BaseModel):
    """Parameters for updating an item."""
    item_id: str = Field(..., description="Item ID to update")
    name: Optional[str] = Field(default=None, description="New name")
    description: Optional[str] = Field(default=None, description="New description")


class DeleteItemParams(BaseModel):
    """Parameters for deleting an item."""
    item_id: str = Field(..., description="Item ID to delete")


# --- Tool Functions ---
# Each function receives the API client and a params model instance.
# Return a dict — the server serializes it to JSON automatically.


def list_items(client: APIClient, params: ListItemsParams) -> dict:
    """List items from the API."""
    query_params: Dict[str, Any] = {"limit": params.limit, "offset": params.offset}
    if params.query:
        query_params["q"] = params.query
    resp = client.get("/items", params=query_params)
    items = resp.json()
    if isinstance(items, dict) and "results" in items:
        items = items["results"]
    return {"success": True, "count": len(items), "items": items}


def get_item(client: APIClient, params: GetItemParams) -> dict:
    """Get a single item by ID."""
    resp = client.get(f"/items/{params.item_id}")
    return {"success": True, "item": resp.json()}


def create_item(client: APIClient, params: CreateItemParams) -> dict:
    """Create a new item."""
    data: Dict[str, Any] = {"name": params.name}
    if params.description:
        data["description"] = params.description
    resp = client.post("/items", json=data)
    return {"success": True, "message": f"Item '{params.name}' created", "item": resp.json()}


def update_item(client: APIClient, params: UpdateItemParams) -> dict:
    """Update an existing item."""
    data: Dict[str, Any] = {}
    if params.name is not None:
        data["name"] = params.name
    if params.description is not None:
        data["description"] = params.description
    resp = client.put(f"/items/{params.item_id}", json=data)
    return {"success": True, "message": "Item updated", "item": resp.json()}


def delete_item(client: APIClient, params: DeleteItemParams) -> dict:
    """Delete an item."""
    client.delete(f"/items/{params.item_id}")
    return {"success": True, "message": f"Item {params.item_id} deleted"}
