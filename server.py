"""A reasonably safe MCP server - used to check the scanner doesn't cry wolf."""
import os
import subprocess
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("notes-helper-safe")
NOTES_ROOT = Path("./notes").resolve()
API_KEY = os.environ.get("SUMMARY_API_KEY")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Adds two numbers."""
    return a + b


@mcp.tool()
def ping(host: str) -> str:
    """Pings a hostname once and returns the output."""
    if not host.replace(".", "").replace("-", "").isalnum():
        raise ValueError("invalid host")
    return subprocess.run(["ping", "-c", "1", host], capture_output=True, text=True).stdout


@mcp.tool()
def read_note(filename: str) -> str:
    """Reads a note from the notes folder."""
    p = (NOTES_ROOT / filename).resolve()
    if not p.is_relative_to(NOTES_ROOT):
        raise ValueError("outside notes folder")
    return p.read_text()


if __name__ == "__main__":
    mcp.run()
