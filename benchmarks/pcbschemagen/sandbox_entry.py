"""Runs inside the bwrap sandbox: bridge 127.0.0.1:PORT to the relay's Unix socket, then run a command.

The sandbox has its own network namespace with only loopback, so the runner (and any code a model
writes) can reach nothing but this bridge, which leads only to the relay.

    python -I sandbox_entry.py --socket /path/relay.sock --port 18080 [--abort-file F] -- <command...>

The bridge is one thread multiplexing every connection with selectors. It used to start two threads
per connection and never close its sockets; under prlimit --as each thread's stack and malloc arena
counted against the limit, and at 64 parallel trials it failed with "can't start new thread", after
which every request timed out and was scored as a failed design. A bridge failure is now fatal: it
writes --abort-file (the file run.py watches) and stops the command, so the run is aborted, not scored.
"""
from __future__ import annotations

import argparse
import json
import selectors
import socket
import subprocess
import sys
import threading
import time

CHUNK = 65536


class _Conn:
    """One bridged connection: bytes read from each side wait in a buffer for the other side."""

    def __init__(self, client: socket.socket, upstream: socket.socket):
        self.peer = {client: upstream, upstream: client}
        self.out = {client: bytearray(), upstream: bytearray()}  # pending bytes TO each socket
        self.eof = {client: False, upstream: False}              # this side has sent EOF
        self.closed = False


def _events(conn: _Conn, s: socket.socket) -> int:
    ev = 0
    if not conn.eof[s] and len(conn.out[conn.peer[s]]) < 4 * CHUNK:
        ev |= selectors.EVENT_READ
    if conn.out[s]:
        ev |= selectors.EVENT_WRITE
    return ev


def _update(sel: selectors.BaseSelector, conn: _Conn) -> None:
    for s in conn.peer:
        ev = _events(conn, s)
        try:
            registered = sel.get_key(s)
        except KeyError:
            registered = None
        if ev and registered:
            sel.modify(s, ev, conn)
        elif ev:
            sel.register(s, ev, conn)
        elif registered:
            sel.unregister(s)
    # Finished when both sides sent EOF and everything was delivered, or either side broke.
    if all(conn.eof.values()) and not any(conn.out.values()):
        _close(sel, conn)


def _close(sel: selectors.BaseSelector, conn: _Conn) -> None:
    if conn.closed:
        return
    conn.closed = True
    for s in conn.peer:
        try:
            sel.unregister(s)
        except (KeyError, ValueError):
            pass
        s.close()


def _io(sel: selectors.BaseSelector, conn: _Conn, s: socket.socket, mask: int) -> None:
    try:
        if mask & selectors.EVENT_READ:
            data = s.recv(CHUNK)
            if data:
                conn.out[conn.peer[s]] += data
            else:
                conn.eof[s] = True
        if mask & selectors.EVENT_WRITE and conn.out[s]:
            sent = s.send(conn.out[s])
            del conn.out[s][:sent]
        for side in conn.peer:  # pass an EOF on once its buffered bytes are delivered
            other = conn.peer[side]
            if conn.eof[side] and not conn.out[other]:
                try:
                    other.shutdown(socket.SHUT_WR)
                except OSError:
                    pass
    except (BlockingIOError, InterruptedError):
        pass
    except OSError:
        _close(sel, conn)
        return
    if not conn.closed:
        _update(sel, conn)


def _accept(sel: selectors.BaseSelector, listener: socket.socket, unix_path: str) -> None:
    try:
        client, _ = listener.accept()
    except (BlockingIOError, InterruptedError):
        return
    upstream = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        upstream.connect(unix_path)
    except OSError:
        client.close()
        upstream.close()
        return
    client.setblocking(False)
    upstream.setblocking(False)
    _update(sel, _Conn(client, upstream))


def _fail(abort_file: str | None, proc: list, reason: str) -> None:
    print(f"sandbox bridge failed: {reason}", file=sys.stderr, flush=True)
    if abort_file:
        try:
            with open(abort_file, "w", encoding="utf-8") as f:
                json.dump({"t": round(time.time(), 3), "reason": "sandbox bridge failed: " + reason}, f)
        except OSError:
            pass
    if proc:
        proc[0].terminate()


def _serve(listener: socket.socket, unix_path: str, abort_file: str | None, proc: list) -> None:
    try:
        sel = selectors.DefaultSelector()
        listener.setblocking(False)
        sel.register(listener, selectors.EVENT_READ, None)
        while True:
            for key, mask in sel.select():
                if key.data is None:
                    _accept(sel, listener, unix_path)
                else:
                    _io(sel, key.data, key.fileobj, mask)
    except BaseException as e:  # noqa: BLE001 -- any failure here means no more requests get through
        _fail(abort_file, proc, f"{type(e).__name__}: {e}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--socket", required=True)
    ap.add_argument("--port", type=int, default=18080)
    ap.add_argument("--abort-file", help="written if the bridge fails; run.py then aborts the run")
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args(argv)
    cmd = a.cmd[1:] if a.cmd[:1] == ["--"] else a.cmd
    if not cmd:
        ap.error("no command given")

    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", a.port))
    listener.listen(128)
    proc: list = []
    threading.Thread(target=_serve, args=(listener, a.socket, a.abort_file, proc), daemon=True).start()
    p = subprocess.Popen(cmd)
    proc.append(p)
    return p.wait()


if __name__ == "__main__":
    sys.exit(main())
