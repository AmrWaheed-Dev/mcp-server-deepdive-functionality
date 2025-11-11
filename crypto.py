from mcp.server.fastmcp import FastMCP
from pathlib import Path

import requests

mcp = FastMCP("Crypto")

@mcp.tool()
def get_cryptocurrency_price(crypto: str) -> str:
    """
    Gets the price of the cryptocurrency.
    Args:
        crypto: symbol of the cryptocurrency (e.g. 'bitcoin').
    """
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price"
        params = {
            'ids': crypto.lower(),
            'vs_currencies': 'usd'
        }
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        price = data.get(crypto.lower(), {}).get('usd')
        if price is not None:
            return f"The price of {crypto} is ${price} USD."
        else:
            return f"Price for {crypto} not found."
    except Exception as e:
        return f"Error fetching price data for {crypto}: {e}."

if __name__ == "__main__":
    # Run the MCP tool server only when executed as a script.
    # This makes the module import-safe for tests and direct calls to the
    # wrapped tool functions without starting the server loop.
    mcp.run()