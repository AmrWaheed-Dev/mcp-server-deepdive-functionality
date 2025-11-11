from mcp.server.fastmcp import FastMCP

from mcp.server.fastmcp.utilities.types import Image

import pyautogui
import io

# create server
mcp = FastMCP("Screenshot Demo")

@mcp.tool()
def take_screenshot() -> Image:
    """
    captures a screenshot of the current screen and returns it. use this tool whenever the user requests a screenshot of their activity.
    """
    
    buffer = io.BytesIO()
    
    # Take screenshot using pyautogui
    screenshot = pyautogui.screenshot()
    # Save the screenshot to a bytes buffer
    screenshot.convert("RGB").save(buffer, format='JPEG',quality=60, optimize=True)
    return Image(data=buffer.getvalue(), format="jpeg")

if __name__ == "__main__":
    # Run the MCP tool server only when executed as a script.
    # This makes the module import-safe for tests and direct calls to the
    # wrapped tool functions without starting the server loop.
    mcp.run()