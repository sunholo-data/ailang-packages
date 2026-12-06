"""Strict stateful MCP Streamable-HTTP stub for tests/stub_check.sh (stdlib only).

Checks what `ailang serve-api` (stateless) cannot: that the client echoes the
Mcp-Session-Id it was issued, sends MCP-Protocol-Version after initialize,
sends the Accept header for both response types, sends the Bearer token, and
follows a tools/list cursor. On a bad credential it answers 401 and ECHOES the
Authorization header it received, so the check can prove the client redacts
the token from the error. Usage: stub_mcp_server.py <port> (token in STUB_TOKEN).
"""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOKEN = os.environ["STUB_TOKEN"]
SESSION = "stub-session-42"
VERSION = "2025-06-18"
TOOLS = [
    {"name": "whoami", "description": "headers seen", "inputSchema": {"type": "object"}},
    {"name": "fail", "inputSchema": {"type": "object"}},
    {"name": "page2tool", "inputSchema": {"type": "object"}},
]
initialized = set()


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def reply(self, status, body, ctype="application/json", headers=None):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        n = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(n).decode()
        auth = self.headers.get("Authorization", "")
        if auth != f"Bearer {TOKEN}":
            return self.reply(401, f"rejected credential: {auth}", "text/plain")
        accept = self.headers.get("Accept", "")
        if "application/json" not in accept or "text/event-stream" not in accept:
            return self.reply(406, "Accept must list application/json and text/event-stream", "text/plain")
        msg = json.loads(raw)
        method = msg.get("method")
        if method == "initialize":
            if "Mcp-Session-Id" in self.headers:
                return self.reply(400, "initialize must not carry a session id", "text/plain")
            res = {"protocolVersion": VERSION, "capabilities": {"tools": {}},
                   "serverInfo": {"name": "stub", "version": "0"}}
            return self.reply(200, json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": res}),
                              headers={"Mcp-Session-Id": SESSION})
        if self.headers.get("Mcp-Session-Id") != SESSION:
            return self.reply(404, "unknown or missing session", "text/plain")
        if self.headers.get("MCP-Protocol-Version") != VERSION:
            return self.reply(400, "missing MCP-Protocol-Version", "text/plain")
        if method == "notifications/initialized":
            initialized.add(SESSION)
            return self.reply(202, "", "text/plain")
        if SESSION not in initialized:
            return self.reply(400, "notifications/initialized not received", "text/plain")
        rid = msg.get("id")
        if method == "tools/list":
            cursor = (msg.get("params") or {}).get("cursor")
            if cursor is None:
                res = {"tools": TOOLS[:2], "nextCursor": "p2"}
            elif cursor == "p2":
                res = {"tools": TOOLS[2:]}
            else:
                return self.reply(200, json.dumps({"jsonrpc": "2.0", "id": rid,
                                                   "error": {"code": -32602, "message": "bad cursor"}}))
            return self.reply(200, json.dumps({"jsonrpc": "2.0", "id": rid, "result": res}))
        if method == "tools/call":
            name = msg["params"]["name"]
            if name == "whoami":
                text = f"session={self.headers.get('Mcp-Session-Id')} version={self.headers.get('MCP-Protocol-Version')}"
                res = {"content": [{"type": "text", "text": text}]}
                # answer this one as an SSE stream, preceded by a notification
                body = ("event: message\ndata: " + json.dumps({"jsonrpc": "2.0", "method": "notifications/message",
                        "params": {"level": "info", "data": "x"}}) + "\n\n"
                        "event: message\ndata: " + json.dumps({"jsonrpc": "2.0", "id": rid, "result": res}) + "\n\n")
                return self.reply(200, body, "text/event-stream")
            if name == "fail":
                res = {"content": [{"type": "text", "text": "tool failed"}], "isError": True}
                return self.reply(200, json.dumps({"jsonrpc": "2.0", "id": rid, "result": res}))
            return self.reply(200, json.dumps({"jsonrpc": "2.0", "id": rid,
                                               "error": {"code": -32602, "message": f"Unknown tool: {name}"}}))
        return self.reply(200, json.dumps({"jsonrpc": "2.0", "id": rid,
                                           "error": {"code": -32601, "message": "Method not found"}}))


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), H).serve_forever()
