Building an MCP client in Python can be a good option when you’re coding MCP servers and want a quick way to test them. 
This Project: minimal MCP client for the command line.
It’ll be able to connect to an MCP server through the standard input/output (stdio) transport, 
list the server’s capabilities, and use the server’s tools to feed an AI-powered chat.
It will use the OpenAI Python SDK to integrate MCP tool responses into an AI-powered chat session.
working with the asyncio and argparse libraries from the standard library.

will use:
openai: use this library to power the chat functionality of your MCP client.
Model Context Protocol (MCP) Python SDK.
adding libs: 'uv add mcp openai'


MCP server:
need an MCP server to try our mcp client. 
Don’t worry if you don’t have one available—you can use the server provided in step 2.