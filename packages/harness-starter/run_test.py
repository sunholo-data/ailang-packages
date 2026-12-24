"""Runs the starter against a scripted model on this machine. No model is called.

    uvx pytest run_test.py
"""
import json
import os
import pathlib
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = pathlib.Path(__file__).parent


def run(tmp_path, script, *words, stdin=""):
    """Each entry of `script` is one reply: say, tools as (name, arguments), status, or end="nothing" for one cut short."""
    seen = []

    class Model(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_POST(self):
            seen.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            turn = script[len(seen) - 1]
            if "status" in turn:
                parts = [json.dumps({"error": {"message": turn["say"]}}).encode()]
            else:
                calls = [{"type": "function_call", "call_id": f"c{len(seen)}_{k}", "name": n, "arguments": json.dumps(a)} for k, (n, a) in enumerate(turn.get("tools", []))]
                out = [{"type": "reasoning", "encrypted_content": f"r{len(seen)}"}, {"type": "message", "content": [{"type": "output_text", "text": turn.get("say", "")}]}, *calls]
                events = [{"type": "response.output_text.delta", "delta": x} for x in turn.get("say", "").splitlines(True)]
                if turn.get("end") != "nothing":
                    events.append({"type": "response.completed", "response": {"output": out, "usage": {}}})
                parts = [f"data: {json.dumps(e)}\n\n".encode() for e in events]
            self.send_response(turn.get("status", 200))
            self.send_header("Content-Type", "application/json" if "status" in turn else "text/event-stream")
            self.send_header("Content-Length", str(sum(map(len, parts))))
            self.end_headers()
            for p in parts:
                self.wfile.write(p)
                self.wfile.flush()
                time.sleep(turn.get("pace", 0))

    server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = {"PATH": os.environ["PATH"], "HOME": os.environ["HOME"], "OPENAI_API_KEY": "k", "HARNESS_MODEL": "m", "OPENAI_BASE_URL": f"http://127.0.0.1:{server.server_port}/v1"}
    args = ["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Env,Process,Stream,SharedMem", "--stream-allow-http", "--stream-allow-localhost",
            "--no-print", "--entry", "main", HERE / "main.ail", "--", *words]
    p = subprocess.Popen(args, cwd=tmp_path, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    threading.Thread(target=p.stderr.read, daemon=True).start()
    p.stdin.write(stdin.encode())
    p.stdin.close()
    lines = [(time.time(), line.decode().rstrip("\n")) for line in p.stdout]
    p.wait(20)
    server.shutdown()
    return seen, lines


def text(lines):
    return "\n".join(line for _, line in lines)


def test_a_job_uses_tools_and_keeps_the_reasoning(tmp_path):
    seen, lines = run(tmp_path, [{"tools": [("write", {"path": "a.txt", "content": "new"}), ("bash", {"command": "cat a.txt; exit 3"})]}, {"say": "## Done"}], "go")
    assert (tmp_path / "a.txt").read_text() == "new"
    assert [i["output"] for i in seen[1]["input"] if i.get("type") == "function_call_output"] == ["written", "new[exit 3]"]
    assert {"type": "reasoning", "encrypted_content": "r1"} in seen[1]["input"]
    assert "Done" in text(lines) and "##" not in text(lines)


def test_a_long_job_closes_its_connections(tmp_path):
    seen, lines = run(tmp_path, [{"tools": [("bash", {"command": "true"})]}] * 9 + [{"say": "finished"}], "go")
    assert len(seen) == 10 and "finished" in text(lines)


def test_lines_show_as_they_are_written(tmp_path):
    _, lines = run(tmp_path, [{"say": "one\ntwo\nthree\nfour", "pace": 0.3}], "go")
    when = {line: t for t, line in lines}
    assert [line for _, line in lines if line] == ["one", "two", "three", "four"] and when["three"] - when["one"] > 0.4


def test_errors_say_why(tmp_path):
    assert "bad key" in text(run(tmp_path, [{"status": 401, "say": "bad key"}], "go")[1])
    assert "stopped early" in text(run(tmp_path, [{"say": "x", "end": "nothing"}], "go")[1])


def test_a_chat_remembers(tmp_path):
    seen, _ = run(tmp_path, [{"say": "hi"}, {"say": "again"}], stdin="first\n\nsecond\n")
    assert [i["content"][0]["text"] for i in seen[1]["input"]] == ["first", "hi", "second"]
