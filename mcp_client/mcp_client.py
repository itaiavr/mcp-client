import sys
from contextlib import AsyncExitStack
from typing import Any, Awaitable, Callable, ClassVar, Self

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

class MCPClient:
    """MCP client to interact with MCP server.
    MCPClient class as an asynchronous context manager
    You’ll handle this communication through .client_session, which is a class attribute that holds an instance of mcp.ClientSession.
    AsyncExitStack is a context manager from Python’s contextlib module that allows you to programmatically manage multiple asynchronous context managers

    Usage:
        to manage the stdio client and its session
        async with MCPClient(server_path) as client:
            # Call client methods here...
    """

    client_session: ClassVar[ClientSession]

    def __init__(self, server_path: str):
        self.server_path = server_path
        self.exit_stack = AsyncExitStack() # The AsyncExitStack instance enables you to maintain the stdio client and its session in context throughout the app’s execution

    # runs when the async with statement enters the target context.
    # The .client_session attribute allows you to create and manage a client session over standard input/output (I/O) using the stdio_client() function.
    async def __aenter__(self) -> Self:
        cls = type(self)
        cls.client_session = await self._connect_to_server()
        return self

    # called automatically when the async with statement exits.
    async def __aexit__(self, *_) -> None:
            await self.exit_stack.aclose() # close the client session - await it asynchronously to release the resources cleanly


    async def _connect_to_server(self) -> ClientSession:
        """
        establish a connection between MCPClient and an MCP server process.

        """
        try:
            read, write = await self.exit_stack.enter_async_context(
                stdio_client(
                    server=StdioServerParameters(
                        command="sh",
                        args=[
                            "-c", # -c option to execute a string as a command
                            f"{sys.executable} {self.server_path} 2>/dev/null", # The 2>/dev/null bit  redirects any error output so the terminal window doesn’t get cluttered.
                        ],
                        env=None,
                    )
                )
            )
            client_session = await self.exit_stack.enter_async_context(
                ClientSession(read, write)
            )
            await client_session.initialize()
            return client_session
        except Exception:
            raise RuntimeError("Error: Failed to connect to server")