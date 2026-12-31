"""Keep the teaching processes local, including the framework's version check.
Book: Chapter 1, section 1.2
Run: python -m ch01.demo 2
"""
import os
import sys

_active = False


def _local_only(event, args):
    if event in {"socket.connect", "socket.sendto", "socket.getaddrinfo",
                 "socket.gethostbyname", "socket.gethostbyaddr", "socket.sendmsg"}:
        # Windows may build the event loop's socket pair over loopback.
        if event == "socket.connect" and isinstance(args[1], tuple):
            if args[1][0] in ("127.0.0.1", "::1"):
                return
        raise PermissionError("This lab uses local data. Network calls are disabled.")


def activate():
    """Call before importing the agent library. This is a lab guard, not a sandbox."""
    global _active
    if _active:
        return
    os.environ.update(
        PYDANTIC_AI_NO_VERSION_CHECK="1", PYDANTIC_AI_NO_BANNER="1", DO_NOT_TRACK="1",
        OTEL_SDK_DISABLED="true", LOGFIRE_SEND_TO_LOGFIRE="false",
        UV_OFFLINE="1", PIP_DISABLE_PIP_VERSION_CHECK="1",
    )
    sys.addaudithook(_local_only)
    from pydantic_ai import models
    models.ALLOW_MODEL_REQUESTS = False
    _active = True
