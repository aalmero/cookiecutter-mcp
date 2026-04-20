"""Tests for example tools."""

import unittest
from unittest.mock import MagicMock

from {{ cookiecutter.package_name }}.tools.example_tools import (
    CreateItemParams,
    GetItemParams,
    ListItemsParams,
    create_item,
    get_item,
    list_items,
)


class TestExampleTools(unittest.TestCase):
    def setUp(self):
        self.client = MagicMock()

    def test_list_items(self):
        self.client.get.return_value.json.return_value = [
            {"id": "1", "name": "Item 1"},
        ]
        result = list_items(self.client, ListItemsParams(limit=10))
        self.assertTrue(result["success"])
        self.assertEqual(result["count"], 1)
        self.client.get.assert_called_once()

    def test_get_item(self):
        self.client.get.return_value.json.return_value = {"id": "1", "name": "Item 1"}
        result = get_item(self.client, GetItemParams(item_id="1"))
        self.assertTrue(result["success"])
        self.assertEqual(result["item"]["id"], "1")

    def test_create_item(self):
        self.client.post.return_value.json.return_value = {"id": "2", "name": "New Item"}
        result = create_item(self.client, CreateItemParams(name="New Item"))
        self.assertTrue(result["success"])
        self.assertIn("New Item", result["message"])


if __name__ == "__main__":
    unittest.main()
