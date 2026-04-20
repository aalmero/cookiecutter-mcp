"""
API client for the {{ cookiecutter.project_name }} API.
"""

import logging
from typing import Any, Dict, Optional

import requests
{% if cookiecutter.api_auth_type == 'basic_auth' %}from requests.auth import HTTPBasicAuth
{% endif %}
from {{ cookiecutter.package_name }}.utils.config import ServerConfig

logger = logging.getLogger(__name__)


class APIClient:
    """HTTP client for {{ cookiecutter.project_name }} API requests."""

    def __init__(self, config: ServerConfig):
        self.config = config
        self.base_url = config.base_url.rstrip("/")
        self.session = requests.Session()
{% if cookiecutter.api_auth_type == 'bearer_token' %}
        self.session.headers.update({
            "Authorization": f"Bearer {config.api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        })
{% else %}
        self.session.auth = HTTPBasicAuth(config.username, config.password)
        self.session.headers.update({
            "Accept": "application/json",
            "Content-Type": "application/json",
        })
{% endif %}
    def get(
        self, path: str, params: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Send a GET request."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.debug(f"GET {url} params={params}")
        resp = self.session.get(url, params=params, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp

    def post(
        self, path: str, json: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Send a POST request."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.debug(f"POST {url}")
        resp = self.session.post(url, json=json, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp

    def put(
        self, path: str, json: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Send a PUT request."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.debug(f"PUT {url}")
        resp = self.session.put(url, json=json, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp

    def patch(
        self, path: str, json: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Send a PATCH request."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.debug(f"PATCH {url}")
        resp = self.session.patch(url, json=json, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp

    def delete(self, path: str) -> requests.Response:
        """Send a DELETE request."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.debug(f"DELETE {url}")
        resp = self.session.delete(url, timeout=self.config.timeout)
        resp.raise_for_status()
        return resp
