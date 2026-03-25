"""CLI tool for metabase-py."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from dotenv import load_dotenv

from metabase_py import MetabaseClient
from metabase_py.pagination import unwrap_paginated_response


def load_config() -> tuple[str, str]:
    """Load configuration from .env file."""
    import os

    env_path = Path.cwd() / ".env"
    if env_path.exists():
        load_dotenv(env_path)

    return os.environ.get("METABASE_HOST", "http://localhost:3000"), os.environ.get(
        "METABASE_API_KEY", ""
    )


def cmd_dashboards(args: argparse.Namespace) -> None:
    """List and manage dashboards."""
    host, api_key = load_config()
    client = MetabaseClient(host=host, api_key=api_key)

    if args.action == "list":
        dashboards = unwrap_paginated_response(client.dashboards.list())
        print(json.dumps(dashboards, indent=2, default=str))
    elif args.action == "get":
        dashboard = client.dashboards.get(args.id)
        print(json.dumps(dashboard, indent=2, default=str))
    elif args.action == "create":
        dashboard = client.dashboards.create(name=args.name, description=args.description)
        print(f"Created dashboard: {dashboard['id']}")
        print(json.dumps(dashboard, indent=2, default=str))
    elif args.action == "delete":
        client.dashboards.delete(args.id)
        print(f"Deleted dashboard {args.id}")


def cmd_cards(args: argparse.Namespace) -> None:
    """List and manage cards (questions)."""
    host, api_key = load_config()
    client = MetabaseClient(host=host, api_key=api_key)

    if args.action == "list":
        cards = unwrap_paginated_response(client.cards.list())
        print(json.dumps(cards, indent=2, default=str))
    elif args.action == "get":
        card = client.cards.get(args.id)
        print(json.dumps(card, indent=2, default=str))
    elif args.action == "search":
        cards = client.cards.search(args.query)
        print(json.dumps(cards, indent=2, default=str))


def cmd_collections(args: argparse.Namespace) -> None:
    """List and manage collections."""
    host, api_key = load_config()
    client = MetabaseClient(host=host, api_key=api_key)

    if args.action == "list":
        collections = unwrap_paginated_response(client.collections.list())
        print(json.dumps(collections, indent=2, default=str))
    elif args.action == "get":
        collection = client.collections.get(args.id)
        print(json.dumps(collection, indent=2, default=str))
    elif args.action == "create":
        collection = client.collections.create(name=args.name, color=args.color)
        print(f"Created collection: {collection['id']}")
        print(json.dumps(collection, indent=2, default=str))


def cmd_databases(args: argparse.Namespace) -> None:
    """List and manage databases."""
    host, api_key = load_config()
    client = MetabaseClient(host=host, api_key=api_key)

    if args.action == "list":
        databases = unwrap_paginated_response(client.databases.list())
        print(json.dumps(databases, indent=2, default=str))
    elif args.action == "get":
        database = client.databases.get(args.id)
        print(json.dumps(database, indent=2, default=str))
    elif args.action == "tables":
        tables = client.databases.get_tables(args.id)
        print(json.dumps(tables, indent=2, default=str))
    elif args.action == "metadata":
        metadata = client.databases.get_metadata(args.id)
        print(json.dumps(metadata, indent=2, default=str))


def cmd_users(args: argparse.Namespace) -> None:
    """List and manage users."""
    host, api_key = load_config()
    client = MetabaseClient(host=host, api_key=api_key)

    if args.action == "list":
        users = unwrap_paginated_response(client.users.list())
        print(json.dumps(users, indent=2, default=str))
    elif args.action == "me":
        user = client.users.me()
        print(json.dumps(user, indent=2, default=str))


def cmd_search(args: argparse.Namespace) -> None:
    """Search for items."""
    host, api_key = load_config()
    client = MetabaseClient(host=host, api_key=api_key)

    results = client.search.search(q=args.query, models=args.models)
    print(json.dumps(results, indent=2, default=str))


def cmd_query(args: argparse.Namespace) -> None:
    """Execute queries."""
    host, api_key = load_config()
    client = MetabaseClient(host=host, api_key=api_key)

    if args.type == "native":
        result = client.queries.run_native(
            database=args.database,
            query=args.query,
        )
    else:
        result = client.queries.run_mbql(
            database=args.database,
            query=args.query,
        )
    print(json.dumps(result, indent=2, default=str))


def main() -> None:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="metabase-py CLI - Python SDK for Metabase API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument("--host", help="Metabase host URL (or set METABASE_HOST env var)")
    parser.add_argument("--api-key", help="Metabase API key (or set METABASE_API_KEY env var)")

    subparsers = parser.add_subparsers(dest="command", help="Commands")

    parser_dashboards = subparsers.add_parser("dashboards", help="Manage dashboards")
    parser_dashboards.add_argument("action", choices=["list", "get", "create", "delete"])
    parser_dashboards.add_argument("--id", type=int, help="Dashboard ID")
    parser_dashboards.add_argument("--name", help="Dashboard name")
    parser_dashboards.add_argument("--description", help="Dashboard description")
    parser_dashboards.set_defaults(func=cmd_dashboards)

    parser_cards = subparsers.add_parser("cards", help="Manage cards")
    parser_cards.add_argument("action", choices=["list", "get", "search"])
    parser_cards.add_argument("--id", type=int, help="Card ID")
    parser_cards.add_argument("--query", help="Search query")
    parser_cards.set_defaults(func=cmd_cards)

    parser_collections = subparsers.add_parser("collections", help="Manage collections")
    parser_collections.add_argument("action", choices=["list", "get", "create"])
    parser_collections.add_argument("--id", type=int, help="Collection ID")
    parser_collections.add_argument("--name", help="Collection name")
    parser_collections.add_argument("--color", help="Collection color (hex)")
    parser_collections.set_defaults(func=cmd_collections)

    parser_databases = subparsers.add_parser("databases", help="Manage databases")
    parser_databases.add_argument("action", choices=["list", "get", "tables", "metadata"])
    parser_databases.add_argument("--id", type=int, help="Database ID")
    parser_databases.set_defaults(func=cmd_databases)

    parser_users = subparsers.add_parser("users", help="Manage users")
    parser_users.add_argument("action", choices=["list", "me"])
    parser_users.set_defaults(func=cmd_users)

    parser_search = subparsers.add_parser("search", help="Search items")
    parser_search.add_argument("query", help="Search query")
    parser_search.add_argument("--models", help="Comma-separated model types")
    parser_search.set_defaults(func=cmd_search)

    parser_query = subparsers.add_parser("query", help="Execute queries")
    parser_query.add_argument("query", help="SQL or MBQL query")
    parser_query.add_argument("--database", type=int, required=True, help="Database ID")
    parser_query.add_argument(
        "--type", choices=["native", "mbql"], default="native", help="Query type"
    )
    parser_query.set_defaults(func=cmd_query)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.host:
        import os

        os.environ["METABASE_HOST"] = args.host
    if args.api_key:
        import os

        os.environ["METABASE_API_KEY"] = args.api_key

    args.func(args)


if __name__ == "__main__":
    main()
