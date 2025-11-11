from mcp.server.fastmcp import FastMCP
from openai import OpenAI

YOUR_API_KEY = "your_api_key_here"
mcp = FastMCP("Web Search")

@mcp.tool()
def web_search(query: str) -> str:
    """
    Performs a web search for a query
    Args:
        query: The query to web search.
        
    """
    message = [
        {
            "role": "system",
            "content": (
                "you are an AI assistant that searches the web and responds to question"
            )
        },
        {
            "role": "user",
            "content": (
                query
            )
        }
    ]

    client = OpenAI(api_key=YOUR_API_KEY, base_url="https://api.perplexity.ai")

    # chat completion without streaming
    response = client.chat.completions.create(
        model = "sonar-pro",
        messages = message,
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    # Run the MCP tool server only when executed as a script.
    # This makes the module import-safe for tests and direct calls to the
    # wrapped tool functions without starting the server loop.
    mcp.run()