
"""
MCP client addition capability: AI-Powered Chat.

"""



async def run_chat(handler) -> None:
    """
    Run an AI-handled chat session.
    Chat interface where we’ll be able to enter queries and receive the AI-powered backend’s response.
    handler: AI-powered handler as an argument
    """
    print("\nMCP Client's Chat Started!")
    print("Type your queries or 'quit' to exit.")

    while True:
        try:
            if not (query := input("\nYou: ").strip()):
                continue
            if query.lower() == "quit":
                break

            print("\n" + await handler.process_query(query)) # pass the query to an OpenAI model for further processing
        except Exception as e:
            print(f"\nError: {str(e)}")

    print("\nGoodbye!")