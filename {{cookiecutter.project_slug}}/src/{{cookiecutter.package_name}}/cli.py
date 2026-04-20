"""Command-line interface for the {{ cookiecutter.project_name }} MCP server."""

import argparse
import logging
import os
import sys

from dotenv import load_dotenv

from {{ cookiecutter.package_name }}.server import {{ cookiecutter.project_name.replace(' ', '') }}MCP
from {{ cookiecutter.package_name }}.utils.config import ServerConfig

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="{{ cookiecutter.project_name }} MCP Server")
{% if cookiecutter.api_auth_type == 'bearer_token' %}
    parser.add_argument(
        "--api-key",
        help="{{ cookiecutter.project_name }} API key",
        default=os.environ.get("{{ cookiecutter.api_key_env_var }}"),
    )
    parser.add_argument(
        "--base-url",
        help="API base URL",
        default=os.environ.get(
            "{{ cookiecutter.project_name.upper().replace(' ', '_') }}_BASE_URL",
            "{{ cookiecutter.api_base_url }}",
        ),
    )
{% else %}
    parser.add_argument(
        "--base-url",
        help="API base URL",
        default=os.environ.get("{{ cookiecutter.project_name.upper().replace(' ', '_') }}_BASE_URL"),
    )
    parser.add_argument(
        "--username",
        help="API username",
        default=os.environ.get("{{ cookiecutter.project_name.upper().replace(' ', '_') }}_USERNAME"),
    )
    parser.add_argument(
        "--password",
        help="API password",
        default=os.environ.get("{{ cookiecutter.project_name.upper().replace(' ', '_') }}_PASSWORD"),
    )
{% endif %}
    parser.add_argument(
        "--transport",
        choices=["stdio", "sse", "streamable-http"],
        default=os.environ.get("MCP_TRANSPORT", "stdio"),
    )
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--debug", action="store_true")
    return parser.parse_args()


def main():
    """Main entry point."""
    load_dotenv()

    try:
        args = parse_args()
        if args.debug:
            logging.getLogger().setLevel(logging.DEBUG)
{% if cookiecutter.api_auth_type == 'bearer_token' %}
        if not args.api_key:
            logger.error(
                "API key required (--api-key or {{ cookiecutter.api_key_env_var }} env var)"
            )
            sys.exit(1)

        config = ServerConfig(
            api_key=args.api_key,
            base_url=args.base_url,
            debug=args.debug,
        )
{% else %}
        if not args.base_url or not args.username or not args.password:
            logger.error("Base URL, username, and password are required")
            sys.exit(1)

        config = ServerConfig(
            base_url=args.base_url,
            username=args.username,
            password=args.password,
            debug=args.debug,
        )
{% endif %}
        logger.info(f"Starting {{ cookiecutter.project_name }} MCP server")
        server = {{ cookiecutter.project_name.replace(' ', '') }}MCP(config)
        server.run(transport=args.transport, host=args.host, port=args.port)

    except Exception as e:
        logger.exception(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
