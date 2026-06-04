import asyncio

from mcp_client.mcp_client import MCPClient
from mcp_client.cli import parse_args
"""
This file will eventually become the client’s entry-point script
run sh command for connect client to server:
uv run python -m mcp_client

"""
# async def main2():
#     async with MCPClient("./mcp_server/mcp_server.py"):
#         print("Connected to the MCP server!")

async def main() -> None:
    """Run the MCP client with the specified options."""
    args = parse_args()
    if not args.server_path.exists():
        print(f"Error: Server script '{args.server_path}' not found")
        return

    try:
        async with MCPClient(str(args.server_path)) as client:
            print("Connected to the MCP server!")
            if args.members:
                await client.list_all_members()
            elif args.chat:
                await client.run_chat()

    except RuntimeError as e:
        print(e)

if __name__ == "__main__":
    asyncio.run(main())

def cli_main():
    """
    Entry point for the mcp-client CLI app.
    Need this function because the setuptools build system can’t handle async functions like main() (that only supports synchronous callables)

    """
    asyncio.run(main())