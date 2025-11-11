from mcp.server.fastmcp import FastMCP
from pathlib import Path

mcp = FastMCP("LocalNotes")

@mcp.tool()
def add_not_to_file(content: str) -> str:
    """
    Appends the given content to the user's local notes.
    Args:
        content: the text content to append.
    """
    # Use an absolute path next to this module to avoid issues when the
    # FastMCP runtime changes the current working directory.
    filename = str(Path(__file__).resolve().parent / "notes.txt")
    try:
        with open(filename, "a", encoding="utf-8") as f:
           num_of_str = f.write(content + "\n")
        return f"content appended to {filename} successfully. num of str added: {num_of_str}.!!"
    except Exception as e:
        return f"Error appending content to file: {e}.!!!!!!!"


@mcp.tool()
def read_notes() -> str:
    """
    Reads and returns the contents of the user's local notes.
    
    """

    filename = str(Path(__file__).resolve().parent / "notes.txt")
    try:
        with open(filename, "r", encoding="utf-8") as file:
            notes = file.read()
        return notes if notes else "No notes found!!!!!!!!!#."
    except FileNotFoundError:
        return "No notes found!!!!!!!!!!#."
    except Exception as e:
        return f"Error appending content to file: {e}"


if __name__ == "__main__":
    # Run the MCP tool server only when executed as a script.
    # This makes the module import-safe for tests and direct calls to the
    # wrapped tool functions without starting the server loop.
    mcp.run()