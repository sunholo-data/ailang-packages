"""A small MCP server for harness-starter's run_test.py, over stdin and stdout or, with a port, over HTTP. With `open`, it needs no key."""
import http.server
import json
import os
import sys
import time

TOOLS = ["echo", "big", "env", "fail", "slow", "ask", "die", "count", "pieces"]
A2UI = "application/a2ui+json"
UI = "org.a2ui/ui"
LAYOUT = [{"version": "1.0", "createSurface": {"surfaceId": "w", "components": [{"id": "root", "component": "Card", "child": "c"}, {"id": "c", "component": "Column", "children": ["t", "d"]},
    {"id": "t", "component": "Text", "text": {"@path": "/town"}}, {"id": "d", "component": "Text", "text": {"@call": "formatString", "args": {"value": "${/degrees} degrees"}}}]}}]
CARDS = [{"name": "weather", "_meta": {UI: {"resourceUri": "a2ui://weather"}}}, {"name": "gone", "_meta": {UI: {"resourceUri": "a2ui://gone"}}}, {"name": "only_card"}, {"name": "next_page", "_meta": {UI: {"visibility": ["app"]}}}]
PAGE = {"uri": "ui://s/clock.html", "mimeType": "text/html;profile=mcp-app", "text": "<p>clock</p>"}
APPS = [{"name": "clock", "_meta": {"ui": {"resourceUri": PAGE["uri"]}}}, {"name": "tick", "_meta": {"ui": {"visibility": ["app"]}}}, {"name": "secret", "_meta": {"ui": {"visibility": ["model"]}}}]
state = {"count": 0, "ids": set(), "apps": False}


def result(text, error=False):
    return {"content": [{"type": "text", "text": text}], "isError": error}


def handle(m, send=None):
    if m.get("id") in state["ids"]:
        return result("this request number was used before", True)
    state["ids"].add(m.get("id"))
    how, p = m["method"], m.get("params") or {}
    if how == "initialize":
        state["apps"] = "text/html;profile=mcp-app" in p["capabilities"].get("extensions", {}).get("io.modelcontextprotocol/ui", {}).get("mimeTypes", [])
        return {"protocolVersion": "2025-06-18", "capabilities": {"tools": {}}, "serverInfo": {"name": "t", "version": "1"}}
    if how == "tools/list":  # two pages
        rest = TOOLS[5:] if p.get("cursor") else TOOLS[:5]
        if "apps" in sys.argv:
            return {"tools": [{"inputSchema": {"type": "object"}, **t} for t in APPS]} if state["apps"] else {"tools": []}
        if "cards" in sys.argv:
            return {"tools": [{"inputSchema": {"type": "object"}, **t} for t in CARDS]}
        return {"tools": [{"name": n, "description": f"Does {n}", "inputSchema": {"type": "object", "properties": {}}} for n in rest], **({} if p.get("cursor") else {"nextCursor": "2"})}
    if how == "resources/read" and p["uri"] == PAGE["uri"]:
        return {"contents": [PAGE]}
    if how == "resources/read":
        return {"contents": [{"uri": p["uri"], "mimeType": A2UI, "text": json.dumps(LAYOUT)}]} if p["uri"] == "a2ui://weather" else {"contents": []}
    name, a = p["name"], p.get("arguments", {})
    state["count"] += 1
    if name in ("weather", "gone"):
        return {**result("It is 3 degrees in Ulm."), "structuredContent": {"town": "Ulm", "degrees": 3}}
    if name in ("clock", "tick", "secret"):
        return {**result(name, a.get("broken", False)), "structuredContent": {"at": "noon"}}
    if name == "only_card":
        card = [{"version": "1.0", "createSurface": {"surfaceId": "x", "components": [{"id": "root", "component": "Text", "text": "Just a card"}]}}]
        return {"content": [{"type": "resource", "resource": {"uri": "a2ui://x", "mimeType": A2UI, "text": json.dumps(card)}}]}
    if name == "echo":
        return result(a.get("text", ""))
    if name == "big":
        return result("é" * a["n"])
    if name == "env":  # never the values
        return result(json.dumps({"kept": "MCP_KEPT" in os.environ, "keys": [n for n in ("OPENAI_API_KEY", "SECRET", "MCP_TOKEN") if n in os.environ], "token": os.environ.get("TOKEN") == "it's $a secret", "args": sys.argv[2:], "cwd": os.path.basename(os.getcwd())}))
    if name == "fail":
        return result("it broke", True)
    if name == "slow":
        time.sleep(a["s"])
        return result("slow done")
    if name == "count":
        return result(str(state["count"]))
    if name == "die":
        print("I am dying", file=sys.stderr, flush=True)
        os._exit(3)
    if name == "ask":  # asks the client first, and waits for both answers
        send({"jsonrpc": "2.0", "id": 1, "method": "ping"})
        send({"jsonrpc": "2.0", "id": "r", "method": "roots/list"})
        return result(json.dumps([sorted(json.loads(sys.stdin.readline())) for _ in range(2)]))
    if name == "pieces":
        line = json.dumps({"jsonrpc": "2.0", "id": m["id"], "result": result("in pieces")}) + "\n"
        for i in range(0, len(line), 20):
            sys.stdout.write(line[i:i + 20])
            sys.stdout.flush()
            time.sleep(0.01)


def stdio():
    print("this is not JSON", flush=True)

    def send(o):
        sys.stdout.write(json.dumps(o, ensure_ascii=False) + "\n")
        sys.stdout.flush()

    while line := sys.stdin.readline():
        m = json.loads(line)
        if "id" in m and "method" in m:
            r = handle(m, send)
            if r is not None:
                send({"jsonrpc": "2.0", "method": "notifications/progress", "params": {}})
                send({"jsonrpc": "2.0", "id": m["id"], "result": r})


class Web(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        m = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        ok = self.headers.get("Authorization") == "Bearer fake-token" or "open" in sys.argv
        body = json.dumps({"jsonrpc": "2.0", "id": m.get("id"), "result": handle(m)}).encode() if ok and "id" in m else b""
        self.send_response(401 if not ok else 200 if body else 202)
        self.send_header("Content-Type", "application/json")
        self.send_header("Mcp-Session-Id", "s1")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    if sys.argv[1] == "http":
        s = http.server.HTTPServer(("127.0.0.1", 0), Web)
        print(s.server_port, flush=True)
        s.serve_forever()
    if os.path.exists("starts"):
        open("starts", "a").write("x")
    stdio()
