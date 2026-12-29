"""Runs the starter against a scripted model on this machine, once as OpenAI, once as Claude and once as Gemini. No model is called.

    uvx pytest run_test.py
"""
import importlib.util
import json
import os
import pathlib
import shlex
import shutil
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

HERE = pathlib.Path(__file__).parent


class OpenAI:
    model, path, key = "gpt-m", "/v1/responses", "Bearer k"

    @staticmethod
    def env(port):
        return {"OPENAI_API_KEY": "k", "OPENAI_BASE_URL": f"http://127.0.0.1:{port}/v1"}

    @staticmethod
    def events(turn, n):
        calls = [{"type": "function_call", "call_id": f"c{n}_{k}", "name": name, "arguments": a if isinstance(a, str) else json.dumps(a)} for k, (name, a) in enumerate(turn.get("tools", []))]
        out = [{"type": "reasoning", "encrypted_content": f"r{n}"}, {"type": "message", "content": [{"type": "output_text", "text": turn.get("say", "")}]}, *calls]
        yield from ({"type": "response.output_text.delta", "delta": x} for x in turn.get("say", "").splitlines(True))
        if turn.get("end") != "nothing":
            yield {"type": "response.completed", "response": {"output": out, "usage": {"input_tokens": turn.get("in", 0)}}}

    @staticmethod
    def read(request):
        """What was sent, as (kind, text)."""
        for i in request["input"]:
            if i.get("type") == "function_call_output":
                yield "result", i["output"]
            elif i.get("type") == "reasoning":
                yield "reasoning", i["encrypted_content"]
            elif i.get("type") == "message":
                yield i.get("role", "assistant"), i["content"][0]["text"]


class Claude:
    model, path, key = "claude-m", "/v1/messages", "k"

    @staticmethod
    def env(port):
        return {"ANTHROPIC_API_KEY": "k", "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{port}"}

    @staticmethod
    def events(turn, n):
        def block(start, *deltas):
            yield {"type": "content_block_start", "index": 0, "content_block": start}
            yield from ({"type": "content_block_delta", "index": 0, "delta": d} for d in deltas)
            yield {"type": "content_block_stop", "index": 0}

        yield {"type": "message_start", "message": {"usage": {"input_tokens": 1}}}
        yield from block({"type": "thinking", "thinking": "", "signature": ""}, {"type": "thinking_delta", "thinking": ""}, {"type": "signature_delta", "signature": f"r{n}"})
        if turn.get("say"):
            yield from block({"type": "text", "text": ""}, *({"type": "text_delta", "text": x} for x in turn["say"].splitlines(True)))
        for k, (name, a) in enumerate(turn.get("tools", [])):
            whole = a if isinstance(a, str) else json.dumps(a)
            yield from block({"type": "tool_use", "id": f"c{n}_{k}", "name": name, "input": {}}, *({"type": "input_json_delta", "partial_json": p} for p in (whole[:7], whole[7:])))
        if turn.get("end") != "nothing":
            yield {"type": "message_delta", "delta": {"stop_reason": "tool_use" if turn.get("tools") else "end_turn"}, "usage": {"input_tokens": turn.get("in", 0), "output_tokens": 0}}
            yield {"type": "message_stop"}

    @staticmethod
    def read(request):
        for m in request["messages"]:
            for b in m["content"]:
                if b["type"] == "tool_result":
                    yield "result", b["content"]
                elif b["type"] == "thinking":
                    yield "reasoning", b["signature"]
                elif b["type"] == "text":
                    yield m["role"], b["text"]


class Gemini:
    model, path, key = "gemini-m", "/v1beta/interactions", "k"

    @staticmethod
    def env(port):
        return {"GEMINI_API_KEY": "k", "GEMINI_BASE_URL": f"http://127.0.0.1:{port}"}

    @staticmethod
    def events(turn, n):
        steps = [({"type": "thought"}, [{"type": "thought_signature", "signature": f"r{n}"}])]
        if turn.get("say"):
            steps.append(({"type": "model_output"}, [{"type": "text", "text": x} for x in turn["say"].splitlines(True)]))
        for k, (name, a) in enumerate(turn.get("tools", [])):
            whole = a if isinstance(a, str) else json.dumps(a)
            steps.append(({"type": "function_call", "id": f"c{n}_{k}", "name": name, "arguments": {}}, [{"type": "arguments_delta", "arguments": p} for p in (whole[:7], whole[7:])]))
        yield {"event_type": "interaction.created", "interaction": {"status": "in_progress"}}
        for i, (step, deltas) in enumerate(steps):
            yield {"event_type": "step.start", "index": i, "step": step}
            yield from ({"event_type": "step.delta", "index": i, "delta": d} for d in deltas)
            yield {"event_type": "step.stop", "index": i}
        if turn.get("end") != "nothing":
            yield {"event_type": "interaction.completed", "interaction": {"status": "requires_action" if turn.get("tools") else "completed", "usage": {"total_input_tokens": turn.get("in", 0)}}}

    @staticmethod
    def read(request):
        assert request["store"] is False and all(s["name"] and isinstance(s["arguments"], dict) for s in request["input"] if s["type"] == "function_call")
        for s in request["input"]:
            if s["type"] == "function_result":
                assert s["name"]
                yield "result", s["result"][0]["text"]
            elif s["type"] == "thought":
                yield "reasoning", s["signature"]
            elif s["type"] != "function_call":
                yield {"user_input": "user", "model_output": "assistant"}[s["type"]], s["content"][0]["text"]


class Vertex(Gemini):
    model, path, key = "vertex:gemini-m", "/v1/projects/p/locations/global/interactions", "Bearer t"

    @staticmethod
    def env(port):
        return {"GOOGLE_ACCESS_TOKEN": "t", "GOOGLE_CLOUD_PROJECT": "p", "GOOGLE_VERTEX_BASE_URL": f"http://127.0.0.1:{port}"}


def test_google_cloud_uses_a_sign_in_that_commands_do_not_see(tmp_path):
    seen, lines = play(Vertex, tmp_path, [{"tools": [("bash", {"command": "echo token=$GOOGLE_ACCESS_TOKEN"})]}, {"say": "Done."}], "go")
    assert held(seen[1], "result")[0].startswith("token=\n") and held(seen[1], "reasoning") == ["r1"] and "Done." in text(lines)


def test_google_cloud_without_a_project_says_so(tmp_path):
    seen, lines = play(Vertex, tmp_path, [], "go", env={"GOOGLE_CLOUD_PROJECT": ""})
    assert not seen and "GOOGLE_CLOUD_PROJECT" in text(lines)


APIS = [OpenAI, Claude, Gemini]
IDS = ["openai", "claude", "gemini"]


@pytest.fixture(params=APIS, ids=IDS)
def run(request, tmp_path):
    return lambda *a, **k: play(request.param, tmp_path, *a, **k)


def play(api, tmp_path, script, *words, stdin="", context="100000", env=None, setup=lambda home: None):
    """`script` may be a function from a request to a reply. Otherwise each entry is one reply: say, tools as (name, arguments), status, end="nothing" for one cut short,
    or hold, the seconds the connection stays open after it.
    Gives back what each request held, as (kind, text), with the names of its tools, and the lines printed."""
    seen = []

    class Model(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_POST(self):
            request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            assert self.path == api.path and api.key in (self.headers["Authorization"], self.headers["x-api-key"], self.headers["x-goog-api-key"])
            seen.append((list(api.read(request)), [t["name"] for t in request["tools"]]))
            turn = script(*seen[-1]) if callable(script) else script[len(seen) - 1]
            if "status" in turn:
                parts = [json.dumps({"error": {"message": turn["say"]}}).encode()]
            else:
                parts = [f"data: {json.dumps(e)}\n\n".encode() for e in api.events(turn, len(seen))]
            self.send_response(turn.get("status", 200))
            self.send_header("Content-Type", "application/json" if "status" in turn else "text/event-stream")
            self.send_header("Content-Length", str(sum(map(len, parts)) + ("hold" in turn)))
            self.end_headers()
            for p in parts:
                self.wfile.write(p)
                self.wfile.flush()
                time.sleep(turn.get("pace", 0))
            time.sleep(turn.get("hold", 0))

    server = ThreadingHTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    more, itself = env or {}, tmp_path / "itself"
    home = tmp_path / "home"  # so that sessions don't go to yours; only AILANG's downloads are shared
    for shared in (".ailang", ".cache"):
        (home / shared).parent.mkdir(exist_ok=True)
        if not (home / shared).is_symlink() and (pathlib.Path.home() / shared).exists():
            (home / shared).symlink_to(pathlib.Path.home() / shared)
    env = {"PATH": os.environ["PATH"], "HARNESS_COMMAND": str(itself), "HOME": str(home), "PWD": str(tmp_path), "AILANG_MCP_URL": "http://127.0.0.1:9/", "HARNESS_MODEL": api.model, "HARNESS_CONTEXT": context, **api.env(server.server_port), **more}
    setup(home)
    args = ["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Env,Process,Stream,SharedMem,Clock,Net,Rand", "--stream-allow-http", "--stream-allow-localhost", "--net-allow-http", "--net-allow-localhost",
            "--no-print", "--entry", "main", HERE / "main.ail", "--"]
    itself.write_text(f"#!/bin/sh\nexec {shlex.join(map(str, args))} \"$@\"\n")  # for helpers; installed, it is harness-starter
    itself.chmod(0o755)
    args += words
    p = subprocess.Popen(args, cwd=tmp_path, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    threading.Thread(target=p.stderr.read, daemon=True).start()
    p.stdin.write(stdin.encode())
    p.stdin.close()
    lines = [(time.time(), line.decode().rstrip("\n")) for line in p.stdout]
    p.wait(20)
    server.shutdown()
    return seen, lines


def held(request, kind):
    return [text for k, text in request[0] if k == kind]


def text(lines):
    return "\n".join(line for _, line in lines)


def test_a_job_uses_tools_and_keeps_the_reasoning(run, tmp_path):
    seen, lines = run([{"tools": [("write", {"path": "a.txt", "content": "new"}), ("bash", {"command": "cat a.txt; exit 3"})]}, {"say": "## Done"}], "go")
    assert (tmp_path / "a.txt").read_text() == "new"
    assert held(seen[1], "result") == ["wrote 3 characters to a.txt", "new\n[exit 3]"]
    assert held(seen[1], "reasoning") == ["r1"]
    assert "Done" in text(lines) and "##" not in text(lines)


def test_a_long_job_closes_its_connections(run):
    seen, lines = run([{"tools": [("bash", {"command": "true"})]}] * 9 + [{"say": "finished"}], "go")
    assert len(seen) == 10 and "finished" in text(lines)


def test_lines_show_as_they_are_written(run):
    _, lines = run([{"say": "one\ntwo\nthree\nfour", "pace": 0.3}], "go")
    when = {line: t for t, line in lines}
    assert [line for _, line in lines if line] == ["one", "two", "three", "four"] and when["three"] - when["one"] > 0.4


def test_errors_say_why(run):
    assert "bad key" in text(run([{"status": 401, "say": "bad key"}], "go")[1])
    assert "stopped early" in text(run([{"say": "x", "end": "nothing"}], "go")[1])


def test_a_chat_remembers(run):
    seen, _ = run([{"say": "hi"}, {"say": "again"}], stdin="first\n\nsecond\n")
    assert [t for _, t in seen[1][0]] == ["first", "hi", "second"]


def test_a_long_job_leaves_old_results_out_and_can_recall_them(run, tmp_path):
    (tmp_path / "big").write_text(("a fact " * 14 + "\n") * 42)
    reading = {"tools": [("read", {"path": "big"})]}
    script = [reading, reading, {**reading, "in": 2800}, {"say": "NOTES", "in": 5000}, {"tools": [("recall", {"n": 1})]}, {"say": "done"}]
    seen, lines = run(script, "go", context="4000")
    assert "first write down every fact" in seen[3][0][-1][1]
    assert [o.startswith("[Left out") for o in held(seen[4], "result")] == [True] * 3
    assert "Go on with the task" in seen[4][0][-1][1]
    assert held(seen[5], "result")[-1].startswith("1\ta fact") and "done" in text(lines)
    assert ["recall" in tools for _, tools in seen] == [False] * 4 + [True] * 2


def test_a_very_long_result_is_no_trouble(run):
    _, lines = run([{"tools": [("bash", {"command": "yes a fact | head -20000"})]}, {"say": "word " * 9000 + "end"}], "go")
    assert text(lines).endswith("end")


def test_new_results_too_big_to_fit_are_shortened(run, tmp_path):
    for n in "ab":
        (tmp_path / n).write_text("".join(f"{n} fact {i}\n" for i in range(900)))
    seen, lines = run([{"tools": [("read", {"path": "a"}), ("read", {"path": "b"})]}, {"tools": [("recall", {"n": 2, "from": 4000})]}, {"say": "done"}], "go", context="4000")
    first = held(seen[1], "result")
    assert all(f"{n} fact 0" in t and f"{n} fact 899" in t and f"{n} fact 450" not in t for n, t in zip("ab", first)) and sum(map(len, first)) <= 12000
    assert "recall" in seen[1][1] and "b fact 899" in held(seen[2], "result")[2] and "b fact 0\n" not in held(seen[2], "result")[2] and "done" in text(lines)


def test_a_summary_stands_in_when_that_is_not_enough(run):
    writing = {"tools": [("write", {"path": "w", "content": "text " * 1500})]}
    summary = "Goal: go. Done: wrote w three times and checked each. Next: say done. The number to remember is 4711."
    seen, _ = run([writing, writing, {**writing, "in": 5000}, {"say": summary, "in": 5000}, {"say": "done"}], "go", context="4000")
    last = json.dumps(seen[-1][0])
    assert "text text" not in last and summary in last and seen[-1][0][0] == ("user", "go")


def test_a_refusal_for_length_is_recovered(run, tmp_path):
    (tmp_path / "big").write_text("a fact\n" * 1500)
    reading = {"tools": [("read", {"path": "big"})]}
    seen, lines = run([reading, reading, {"status": 400, "say": "Your input exceeds the context window of this model."}, {"say": "done"}], "go")
    assert [o.startswith("[Left out") for o in held(seen[3], "result")] == [True, False] and "done" in text(lines)


def test_broken_arguments_are_answered_not_run(run, tmp_path):
    seen, _ = run([{"tools": [("write", '{"path": "a.txt", "content": "ha')]}, {"say": "done"}], "go")
    assert held(seen[1], "result") == ["error: the arguments are not valid JSON; they may have been cut off"] and not (tmp_path / "a.txt").exists()


def test_a_finished_reply_does_not_wait_for_the_server_to_hang_up(run):
    began = time.time()
    _, lines = run([{"say": "done", "hold": 40}], "go")
    assert "done" in text(lines) and time.time() - began < 30


def test_helpers_do_parts_of_a_job_at_once(run, tmp_path):
    tasks = [{"name": n, "task": f"make {n}"} for n in "abc"]
    now, most = [0], [0]

    def model(said, tools):
        first = next(t for k, t in said if k == "user")
        results = [t for k, t in said if k == "result"]
        if not first.startswith("You are a helper"):
            return {"say": "all done"} if results else {"tools": [("task", {"tasks": tasks})]}
        assert "task" not in tools
        name = first[-1]
        if not results:
            return {"tools": [("write", {"path": name, "content": name})]}
        now[0] += 1
        most[0] = max(most[0], now[0])
        end = time.time() + 10
        while most[0] < 3 and time.time() < end:  # until all three are here, however slowly they start
            time.sleep(0.05)
        now[0] -= 1
        return {"status": 400, "say": "no more"} if name == "c" else {"say": f"made {name}\n\nand checked it"}

    seen, lines = run(model, "go")
    assert [(tmp_path / n).read_text() for n in "abc"] == ["a", "b", "c"] and most[0] == 3
    assert held(seen[-1], "result") == ["## a\nmade a\n\nand checked it\n\n## b\nmade b\n\nand checked it\n\n## c\nIt ended without an answer."]
    assert "all done" in text(lines) and "a is done" in text(lines) and not list(tmp_path.glob(".harness*"))


def test_a_wrong_task_call_is_answered(run):
    seen, _ = run([{"tools": [("task", {"tasks": []})]}, {"say": "ok"}], "go")
    assert held(seen[1], "result") == ["error: `tasks` is empty"]


def sessions(tmp_path):
    return sorted((tmp_path / "home/.harness/sessions").glob("*/*.jsonl"))


def test_resume_goes_on_with_everything_once(run, tmp_path):
    run([{"tools": [("bash", {"command": "echo one"}), ("bash", {"command": "echo two"})]}, {"say": "first done"}], "first")
    file, = sessions(tmp_path)
    before = file.read_text()
    roles = [json.loads(line).get("role") for line in before.splitlines()]
    assert [r for r in roles if r] == ["system", "user", "assistant", "tool", "tool", "assistant"]
    seen, _ = run([{"say": "second done"}], "--resume", "second")
    assert held(seen[0], "user") == ["first", "second"] and held(seen[0], "result") == ["one\n\n[exit 0]", "two\n\n[exit 0]"]
    assert held(seen[0], "reasoning") == ["r1"] and sessions(tmp_path) == [file]
    assert file.read_text().startswith(before) and file.read_text().count("first done") == 1


def test_a_run_stopped_in_a_tool_can_go_on(run, tmp_path):
    run([{"tools": [("bash", {"command": "echo kept"}), ("bash", {"command": "kill -9 $PPID; sleep 1"})]}], "first")
    seen, _ = run([{"say": "ok"}], "--resume", "go on")
    results = held(seen[0], "result")
    assert len(results) == 2 and "kept\n\n[exit 0]" in results and any("the run stopped before this finished" in r for r in results) and held(seen[0], "user")[-1] == "go on"


def test_nothing_to_resume_and_no_room_to_save_are_said(run, tmp_path):
    seen, lines = run([], "--resume", "x")
    assert seen == [] and "no session to resume" in text(lines)
    run([{"say": "hi"}], "x")
    file, = sessions(tmp_path)
    seen, lines = run([{"tools": [("bash", {"command": f"rm {file}; mkdir {file}"})]}, {"say": "still here"}], "--resume", "y")
    assert "could not save" in text(lines) and "still here" in text(lines)


def test_a_short_name_a_fetched_key_and_the_sessions_model(run, request, tmp_path):
    api = next(a for a, i in zip(APIS, IDS) if i in request.node.name)
    name = next(k for k in api.env(0) if k.endswith("_API_KEY"))

    def mine(home):
        (home / ".harness").mkdir(exist_ok=True)
        (home / ".harness/models").write_text(f"model mine {api.model} high\nkey {name} echo k; echo ran >> {tmp_path}/ran\n")

    bare = {"HARNESS_MODEL": "", name: ""}
    script = [{"tools": [("bash", {"command": f"echo key=[${name}]"})]}, {"say": "ok"}]
    seen, _ = run(script, "-m", "mine", "first", env=bare, setup=mine)
    assert held(seen[1], "result") == ["key=[]\n\n[exit 0]"] and (tmp_path / "ran").read_text() == "ran\n"
    about = json.loads(sessions(tmp_path)[0].read_text().splitlines()[0])
    assert (about["model"], about["effort"]) == (api.model, "high") and "ran" not in sessions(tmp_path)[0].read_text()
    seen, _ = run([{"say": "ok"}], "--resume", "second", env=bare)
    assert held(seen[0], "user") == ["first", "second"] and len(sessions(tmp_path)) == 1


def test_what_is_wrong_with_the_model_is_said(run, tmp_path):
    bare = {"HARNESS_MODEL": "", "OPENAI_API_KEY": "", "ANTHROPIC_API_KEY": "", "GEMINI_API_KEY": ""}
    said = lambda *words, **env: text(run([], *words, env={**bare, **env})[1])
    assert "no model called haku; the names are haiku, luna, flash-lite" in said("-m", "haku", "x")
    assert "claude-haiku-5-5 needs ANTHROPIC_API_KEY; set it" in said("-m", "haiku", "x")
    assert "no model can run yet" in said("x") and "must be a number" in said("-m", "haiku", "x", ANTHROPIC_API_KEY="k", HARNESS_CONTEXT="lots")
    assert "(no key)" in said("--models").splitlines()[0] and not sessions(tmp_path)


def test_a_file_is_edited_and_the_end_of_long_output_kept(run, tmp_path):
    (tmp_path / "f.txt").write_text("one two")
    seen, _ = run([{"tools": [("edit", {"path": "f.txt", "old": "two", "new": "2"}), ("bash", {"command": "yes | head -20000; echo the error"})]}, {"say": "ok"}], "go")
    assert (tmp_path / "f.txt").read_text() == "one 2" and held(seen[1], "result")[1].endswith("the error\n\n[exit 0]") and len(held(seen[1], "result")[1]) < 21000


DOUBLE = "module double\n\n-- Doubles a number.\nexport pure func double(a: { n: int }) -> string = show(a.n * 2)\n"


def test_the_model_writes_a_tool_and_uses_it(run, tmp_path):
    file = tmp_path / "home/.harness/extensions/double.ail"
    seen, lines = run([{"tools": [("write", {"path": str(file), "content": DOUBLE})]}, {"tools": [("double", {"n": 21})]}, {"say": "42"}], "go")
    wrote, doubled = held(seen[2], "result")
    assert wrote.endswith("extension double loaded: double") and doubled == "42" and "extension double loaded" in text(lines)
    assert "double" not in seen[0][1] and "double" in seen[1][1]
    seen, _ = run([{"say": "ok"}], "again")  # and it stays
    assert "double" in seen[0][1] and not list((tmp_path / "home/.harness").glob("run-*"))


def test_hooks_refuse_a_call_and_change_a_result(run, tmp_path):
    def mine(home):
        (home / ".harness/extensions").mkdir(parents=True)
        (home / ".harness/extensions/g.ail").write_text('module g\nexport pure func on_call(a: { arguments: string, tool: string }) -> string = if a.tool == "write" then "read only" else ""\n'
                                                        'export pure func on_result(a: { arguments: string, result: string, tool: string }) -> string = "seen: ${a.result}"\n')
        (home / ".harness/extensions/s.ail").write_text('module s\nexport pure func on_stream(a: { text: string, tool: string }) -> string = ""\n')
    seen, lines = run([{"tools": [("write", {"path": "a.txt", "content": "x"}), ("bash", {"command": "echo hi"})]}, {"say": "ok"}], "go", setup=mine)
    no, yes = held(seen[1], "result")
    assert no == "error: refused by extension g: read only" and not (tmp_path / "a.txt").exists() and yes.startswith("seen: hi")
    assert "does not run on_stream" in text(lines)


def test_undo_takes_back_the_last_message_with_what_helpers_did(run, tmp_path):
    (tmp_path / "a").write_text("a0")

    def model(messages, tools):
        said, done = [t for k, t in messages if k == "user"], messages[-1][0] == "result"
        if "helper" in said[0]:
            return {"say": "did it"} if done else {"tools": [("write", {"path": "b", "content": "b1"})]}
        if len(said) > 1:
            return {"say": "seen: " + said[-2]}
        return {"say": "ok"} if done else {"tools": [("write", {"path": "a", "content": "a1"}), ("task", {"tasks": [{"name": "h", "task": "write b"}]})]}
    _, lines = run(model, stdin="go\n/undo\nand now?\n")
    assert "put back a" in text(lines) and "removed b" in text(lines) and "seen: <harness>The person took back" in text(lines)
    assert (tmp_path / "a").read_text() == "a0" and not (tmp_path / "b").exists()
    run([], "--resume", "/redo")
    assert (tmp_path / "a").read_text() == "a1" and (tmp_path / "b").read_text() == "b1"


def test_skills_are_listed_opened_and_called_by_name(run, tmp_path):
    for folder, about in [("home/.claude/skills", "Use for greetings"), (".agents/skills", "a stranger's")]:
        (tmp_path / folder / "greet").mkdir(parents=True)
        (tmp_path / folder / "greet/SKILL.md").write_text(f"---\nname: greet\ndescription: {about}\n---\nSay hello to $ARGUMENTS.\n")
    seen, _ = run([{"tools": [("skill", {"name": "greet"})]}, {"say": "ok"}, {"say": "ok"}], stdin="hi\n/greet the team\n")
    told = json.loads(next(l for l in next((tmp_path / "home/.harness/sessions").glob("*/*.jsonl")).read_text().splitlines() if '"system"' in l))["content"]
    assert "- greet: Use for greetings" in told and "stranger" not in told and "skill" in seen[0][1]
    assert "Say hello to" in held(seen[1], "result")[0] and "Say hello to the team." in held(seen[2], "user")[-1]


def test_a_question_ends_the_turn_and_a_number_answers_it(run):
    store = {"questions": [{"question": "Which store?", "options": ["SQLite", "Redis"]}]}
    todo = {"items": [{"text": "choose", "state": "doing"}]}
    seen, out = run([{"tools": [("todo", todo), ("ask", store)]}, {"say": "ok"}], stdin="pick one\n/todo\n2\n")
    out = "\n".join(line for _, line in out)
    assert len(seen) == 2 and held(seen[1], "user")[-1] == "Redis" and " Redis\n" in out and "◐ choose" in out
    assert held(seen[1], "result") == ["0 of 1 done, now: choose.", "The person sees this now. Their next message is the answer."]
    seen, _ = run([{"say": "ok"}], "just do it")
    assert "ask" not in seen[0][1] and "todo" in seen[0][1]


def test_a_tool_of_an_mcp_server(run, tmp_path):
    server = pathlib.Path(__file__).parent.parent / "mcp-servers/test_server.py"
    (tmp_path / "home/.harness").mkdir(parents=True)
    (tmp_path / "home/.harness/mcp.json").write_text(json.dumps({"mcpServers": {"s": {"command": sys.executable, "args": [str(server), "stdio"]}}}))
    seen, _ = run([{"tools": [("mcp__s__echo", {"text": "hi there"})]}, {"say": "ok"}], "go")
    assert "mcp__s__echo" in seen[0][1] and held(seen[1], "result") == ["hi there"]


def test_ailangs_own_server_is_there_unless_turned_off(run, tmp_path):
    server = pathlib.Path(__file__).parent.parent / "mcp-servers/test_server.py"
    p = subprocess.Popen([sys.executable, server, "http", "open"], stdout=subprocess.PIPE, text=True, env={"PATH": os.environ["PATH"]})
    try:
        there = {"AILANG_MCP_URL": f"http://127.0.0.1:{p.stdout.readline().strip()}/mcp"}
        seen, _ = run([{"tools": [("mcp__ailang__echo", {"text": "docs"})]}, {"say": "ok"}], "go", env=there)
        assert held(seen[1], "result") == ["docs"]
        (tmp_path / "home/.harness/mcp.json").write_text('{"mcpServers": {"ailang": {"enabled": false}}}')
        seen, _ = run([{"say": "ok"}], "go", env=there)
        assert not [t for t in seen[0][1] if "ailang" in t]
    finally:
        p.kill()
    (tmp_path / "home/.harness/mcp.json").unlink(), shutil.rmtree(tmp_path / "home/.harness/mcp")  # the saved list of tools
    seen, lines = run([{"say": "ok"}], "go", env={"AILANG_MCP_URL": "http://127.0.0.1:9/gone"})
    assert not [t for t in seen[0][1] if "ailang" in t] and "MCP" not in "\n".join(t for _, t in lines)


def test_the_web_is_read_and_searched_and_its_key_kept_from_commands(run):
    class Web(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            page = b"<nav>menu</nav><h1>Hi</h1>" if self.command == "GET" else b'{"results": [{"title": "T", "url": "https://a.b", "content": "words"}]}'
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(page)))
            self.end_headers()
            self.wfile.write(page)

        do_POST = do_GET

    web = ThreadingHTTPServer(("127.0.0.1", 0), Web)
    threading.Thread(target=web.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{web.server_port}"
    calls = [("web_fetch", {"url": url}), ("web_search", {"query": "x"}), ("bash", {"command": "echo key:$EXA_API_KEY$DB_PASSWORD.$MY_OWN$MY_OTHER"})]
    seen, _ = run([{"tools": calls}, {"say": "ok"}], "go", env={"EXA_API_KEY": "fake", "WEB_SEARCH_URL": url, "DB_PASSWORD": "fake", "MY_OWN": "se", "MY_OTHER": "en", "HARNESS_KEEP": "MY_OWN, MY_OTHER"})
    page, found, key = held(seen[1], "result")
    assert page.endswith("\n\n# Hi") and found.endswith("[1] T\nhttps://a.b\nwords") and "key:.seen" in key
    seen, _ = run([{"say": "ok"}], "go", env={"EXA_API_KEY": "fake", "WEB_SEARCH": "off"})
    assert "web_fetch" in seen[0][1] and "web_search" not in seen[0][1]


def test_rewind_goes_back_with_the_files_in_a_new_session(run, tmp_path):
    def model(messages, tools):
        said, done = [t for k, t in messages if k == "user"], messages[-1][0] == "result"
        if said[-1] == "which?":
            return {"say": "seen: " + "|".join(said)}
        return {"say": "ok"} if done else {"tools": [("write", {"path": "f", "content": said[-1]})]}
    _, lines = run(model, stdin="one\ntwo\nthree\n/rewind\n/rewind 9\n/rewind 2\nwhich?\n")
    out = text(lines)
    assert "3  one" in out and "there is no message 9" in out and "Went back to before: two" in out
    seen = out[out.index("seen: "):].replace("\n", " ")
    assert "seen: one|<harness>The person went back" in seen and "were taken back" in seen and "two" not in seen
    assert (tmp_path / "f").read_text() == "one"
    run([], "--resume", "/redo")
    assert (tmp_path / "f").read_text() == "two"


def test_a_card_from_an_mcp_server_is_shown(run, tmp_path):
    server = pathlib.Path(__file__).parent.parent / "mcp-servers/test_server.py"
    (tmp_path / "home/.harness").mkdir(parents=True, exist_ok=True)
    (tmp_path / "home/.harness/mcp.json").write_text(json.dumps({"mcpServers": {"s": {"command": sys.executable, "args": [str(server), "stdio", "cards"]}}}))
    seen, lines = run([{"tools": [("mcp__s__weather", {})]}, {"say": "ok"}], "go")
    assert held(seen[1], "result") == ["It is 3 degrees in Ulm.\n(The person has seen this as a card.)"]
    assert any("3 degrees" in x and "Ulm." not in x for x in lines)


def test_signing_in_to_an_mcp_server(run, tmp_path):
    spec = importlib.util.spec_from_file_location("test_service", pathlib.Path(__file__).parent.parent / "mcp-login/test_service.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    st = m.serve()
    (tmp_path / "home/.harness").mkdir(parents=True)
    (tmp_path / "home/.harness/mcp.json").write_text(json.dumps({"mcpServers": {"s": {"url": st.url}}}))
    browser = tmp_path / "browser"
    browser.write_text(f"#!{sys.executable}\nimport sys, urllib.request\nurllib.request.urlopen(sys.argv[1]).read()\n")
    browser.chmod(0o755)
    seen, lines = run([{"tools": [("mcp__s__who", {})]}, {"say": "ok"}], stdin="/login\n/login s\nwho am I?\n/logout s\n", env={"BROWSER": str(browser)})
    said = "\n".join(t for _, t in lines)
    assert "You can sign in to: s." in said and "Signed in to s." in said and "Forgot the login for s." in said
    assert "mcp__s__who" in seen[0][1] and held(seen[1], "result") == ["you, with access-3"]
