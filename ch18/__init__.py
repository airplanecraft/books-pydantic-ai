"""Count outbound attempts before activating the offline teaching guard.
Book: Chapter 18, section 18.2
Run: python -m ch18.demo 2
"""
import sys

from offline_lab import activate

attempts = []


def count_attempt(event, args):
    if event == "socket.connect" and isinstance(args[1], tuple):
        if args[1][0] in {"127.0.0.1", "::1"}:
            return
    if event in {"socket.connect", "socket.sendto", "socket.getaddrinfo",
                 "socket.gethostbyname", "socket.gethostbyaddr", "socket.sendmsg"}:
        attempts.append(event)


sys.addaudithook(count_attempt)
activate()
