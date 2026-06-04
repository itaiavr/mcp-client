Building an MCP client in Python can be a good option when you’re coding MCP servers and want a quick way to test them. 
This Project: minimal MCP client for the command line.
It’ll be able to connect to an MCP server through the standard input/output (stdio) transport, 
list the server’s capabilities, and use the server’s tools to feed an AI-powered chat.
It will use the OpenAI Python SDK to integrate MCP tool responses into an AI-powered chat session.
working with the asyncio and argparse libraries from the standard library.

In this project we will use:
mcp and openai, which are available in the Python Package Index (PyPI). 
openai: use this library to power the chat functionality of your MCP client.
Model Context Protocol (MCP) Python SDK.
adding libs: 'uv add mcp openai'


MCP server:
need an MCP server to try our mcp client - create an mcp_server/ subdirectory in the project’s root folder
Don’t worry if you don’t have one available—you can use the server provided in step 2.


MCP supports two transport mechanisms:
Stdio transport: Uses standard input/output streams for direct communication between local processes on the same machine.
Streamable HTTP transport: Uses HTTP POST requests for client-to-server messages, enabling communication with remote servers.
In this Project, you’ll use the stdio transport mechanism to connect the MCP client to a test server.


commit new code by:
git add .
git commit -m "my comment"
git push -u origin main