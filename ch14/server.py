"""Serve the local glossary over standard input and output.
Book: Chapter 14, section 14.2
Run: python -m ch14.demo 2
"""
import atexit
import os
import sys
from pathlib import Path

# Direct script execution starts with ch14 on the import path.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from offline_lab import activate

activate()
os.environ["FASTMCP_CHECK_FOR_UPDATES"] = "off"
from mcp.server.mcpserver import MCPServer

server = MCPServer("desk")
WORDS = {"posted": "entered in the ledger", "held": "awaiting review"}


# region: serve
@server.tool()
def term(word: str) -> str:
    """Return the desk glossary entry for an exact word."""
    print("served " + word, file=sys.stderr, flush=True)
    return WORDS.get(word, "no entry")
# endregion


if __name__ == "__main__":
    receipt = Path(sys.argv[1])
    receipt.write_text(str(os.getpid()))
    atexit.register(receipt.with_suffix(".closed").write_text, "closed")
    server.run()
