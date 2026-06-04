import json
import os

from mcp import ClientSession
from openai import OpenAI

MODEL = "gpt-4o-mini"
MAX_TOKENS = 1000

class OpenAIQueryHandler:
    """
    Handle OpenAI API interaction and MCP tool execution.
    Interacting with an MCP server requires an AI-powered client
    Use OpenAI’s Python SDK
    """

    def __init__(self, client_session: ClientSession):
        self.client_session = client_session
        if not (api_key := os.getenv("OPENAI_API_KEY")):
            raise RuntimeError(
                "Error: OPENAI_API_KEY environment variable not set",
            )
        self.openai = OpenAI(api_key=api_key)

    async def process_query(self, query: str) -> str:
        """
        Process a query using OpenAI and available MCP tools.
        accepts a user query as a string and performs the following actions:
        - Forwarding the query to OpenAI along with the list of available tools on the MCP server
        - Inspecting the model’s response to determine whether tool calls are needed
        - Triggering any required tool calls
        - Requesting a final answer from the model that integrates any tool outputs

        NOTE:
        The model we use for this project must support tool calling or function calling.
        If we use a model or version of OpenAI’s API that doesn’t support the tools argument, code will fail.

        """
        # Get initial model's response and decision on tool calls
        messages = [{"role": "user", "content": query}]
        initial_response = self.openai.chat.completions.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            messages=messages,
            tools=await self._get_tools(),
        )

        current_message = initial_response.choices[0].message
        result_parts = []

        if current_message.content:
            result_parts.append(current_message.content)

        # Handle tool usage if present
        if tool_calls := current_message.tool_calls:
            messages.append(
                {
                    "role": "assistant",
                    "content": current_message.content or "",
                    "tool_calls": tool_calls,
                }
            )

            # Execute tools
            for tool_call in tool_calls:
                tool_result = await self._execute_tool(tool_call)
                result_parts.append(tool_result["log"])
                messages.append(tool_result["message"])

            # Get final model's response after tool execution
            final_response = self.openai.chat.completions.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                messages=messages,
            )

            if content := final_response.choices[0].message.content:
                result_parts.append(content)

        return "Assistant: " + "\n".join(result_parts)

    async def _get_tools(self) -> list:
        """
        Get MCP tools formatted for OpenAI.
        packages the MCP tools into a schema that OpenAI can process
        """
        response = await self.client_session.list_tools()
        return [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description or "No description",
                    "parameters": getattr(
                        tool,
                        "inputSchema",
                        {"type": "object", "properties": {}},
                    ),
                },
            }
            for tool in response.tools
        ]

    async def _execute_tool(self, tool_call) -> dict:
        """Execute an MCP tool call and return formatted result."""
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments or "{}")

        try:
            result = await self.client_session.call_tool(
                tool_name, tool_args,
            )
            content = result.content[0].text if result.content else ""
            log = f"[Used {tool_name}({tool_args})]"
        except Exception as e:
            content = f"Error: {e}"
            log = f"[{content}]"

        return {
            "log": log,
            "message": {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": content,
            },
        }