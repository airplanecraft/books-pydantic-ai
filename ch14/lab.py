"""Inspect one local MCP connection at a time.
Book: Chapter 14, section 14.2
Run: python -m ch14.demo 3
"""
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

os.environ["FASTMCP_CHECK_FOR_UPDATES"] = "off"
from fastmcp.client.transports import StdioTransport
from pydantic_ai.mcp import MCPToolset

SERVER = Path(__file__).with_name("server.py").resolve()


# region: local
def local_lookup(word):
    words = {"posted": "entered in the ledger", "held": "awaiting review"}
    return words.get(word, "no entry")
# endregion


async def inspect(server=SERVER, word="posted", *, discover=True, call=True):
    with TemporaryDirectory() as directory:
        root = Path(directory)
        receipt = root / "process"
        log = root / "stderr.txt"
        # region: transport
        transport = StdioTransport(
            sys.executable, [str(server), str(receipt)],
            keep_alive=False, log_file=log,
        )
        # endregion
        entered = False
        try:
            # region: discover
            async with MCPToolset(transport) as tools:
                entered = True
                print("connected: yes")
                child_pid = int(receipt.read_text())
                print("separate process:", child_pid != os.getpid())
                if discover:
                    catalog = await tools.list_tools()
                    names = [tool.name for tool in catalog]
                    print("available:", ", ".join(names))
                # endregion
                # region: invoke
                if call:
                    answer = await tools.direct_call_tool("term", {"word": word})
                    print("answer:", answer)
                # endregion
        except Exception:
            if entered or server.exists() or not log.exists() or server.name not in log.read_text():
                raise
            print("connected: no")
            print("diagnostic: Python could not open the named server file")
            return
        calls = [line for line in log.read_text().splitlines() if line.startswith("served ")]
        print("server calls:", calls)
        print("server shutdown marker:", receipt.with_suffix(".closed").exists())
        if os.name == "posix":
            try:
                os.kill(child_pid, 0)
            except ProcessLookupError:
                pass
            else:
                raise RuntimeError("The glossary process still exists after disconnect.")
