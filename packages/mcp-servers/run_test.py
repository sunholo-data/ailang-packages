"""Real servers, local and remote. Needs only AILANG: `pytest run_test.py`."""
import json
import os
import pathlib
import subprocess
import sys

import pytest

HERE = pathlib.Path(__file__).parent
SERVER = [sys.executable, str(HERE / "test_server.py"), "stdio"]
CAPS = "IO,FS,Env,Process,Stream,SharedMem,Clock,Net"


@pytest.fixture
def do(tmp_path):
    def go(servers, *calls):
        (tmp_path / "mcp.json").write_text(json.dumps({"mcpServers": servers}))
        args = json.dumps({"config": str(tmp_path / "mcp.json"), "dir": str(tmp_path / "state"), "calls": [{"name": f"mcp__{n}", "arguments": json.dumps(a)} for n, a in calls]})
        # A clean environment: a test must never see a real key.
        env = {"PATH": os.environ["PATH"], "HOME": os.environ["HOME"], "OPENAI_API_KEY": "fake", "SECRET": "it's $a secret", "MCP_TOKEN": "fake-token"}
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", CAPS, "--net-allow-http", "--net-allow-localhost", "--no-print", "--entry", "main", "--args-json", args, HERE / "demo.ail"], env=env, capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        first, *rest = map(json.loads, p.stdout.splitlines())
        return first, rest
    return go


def local(tmp_path, *args, **more):
    (tmp_path / "starts").touch()
    return {"command": SERVER[0], "args": [*SERVER[1:], *args], "cwd": str(tmp_path), **more}


def test_a_local_server(do, tmp_path):
    said, out = do({"s": local(tmp_path, "a b", "$HOME", env={"TOKEN": "${SECRET}"})}, ("s__echo", {"text": "hi\n'\"\\"}), ("s__env", {}), ("s__fail", {}), ("s__count", {}))
    assert said == {"tools": [f"mcp__s__{n}" for n in ("echo", "big", "env", "fail", "slow", "ask", "die", "count", "pieces")], "bad": []}
    assert out[0] == "hi\n'\"\\" and out[2] == "error: it broke" and out[3] == "4"  # one server for all calls
    assert json.loads(out[1]) == {"key": False, "token": True, "args": ["a b", "$HOME"], "cwd": tmp_path.name}


def test_large_answers_and_answers_in_pieces(do, tmp_path):
    _, out = do({"s": local(tmp_path)}, ("s__big", {"n": 700_000}), ("s__pieces", {}), ("s__echo", {"text": "x" * 200_000}))
    assert out == ["é" * 700_000, "in pieces", "x" * 200_000]


def test_a_server_that_asks_is_answered(do, tmp_path):
    assert json.loads(do({"s": local(tmp_path)}, ("s__ask", {}))[1][0]) == [["id", "jsonrpc", "result"], ["error", "id", "jsonrpc"]]


def test_a_server_that_dies_or_is_slow_is_started_again(do, tmp_path):
    _, out = do({"s": local(tmp_path, timeout=1000)}, ("s__die", {}), ("s__echo", {"text": "back"}), ("s__slow", {"s": 2}), ("s__echo", {"text": "again"}))
    assert "exit code 3" in out[0] and out[1] == "back" and "no answer in time" in out[2] and out[3] == "again"


def test_nothing_starts_until_it_is_needed(do, tmp_path):
    s = {"s": local(tmp_path)}
    do(s), do(s)
    assert (tmp_path / "starts").read_text() == "x"
    assert do(s, ("s__echo", {"text": "a"}))[1] == ["a"] and (tmp_path / "starts").read_text() == "xx"
    do({"s": local(tmp_path, "other settings")})
    assert (tmp_path / "starts").read_text() == "xxx"
    assert not list((tmp_path / "state").glob("*.pipe"))


def test_one_broken_server_does_not_stop_the_others(do, tmp_path):
    servers = {"gone": {"command": "/no/such/program"}, "unset": {"command": "x", "env": {"A": "${NOT_SET_ANYWHERE}"}}, "loud": {"command": "sh", "args": ["-c", "echo bad config >&2; exit 4"]}, "s": local(tmp_path)}
    said, _ = do(servers)
    assert len(said["tools"]) == 9 and len(said["bad"]) == 3
    assert "gone" in said["bad"][0] and "NOT_SET_ANYWHERE is not set" in said["bad"][1] and "bad config" in said["bad"][2]
    assert do(servers)[0]["bad"] == []  # not tried again at once


def test_no_server_is_left_running(do, tmp_path):
    do({"s": local(tmp_path, "--find-me", str(tmp_path))}, ("s__echo", {"text": "a"}))
    assert subprocess.run(["pgrep", "-f", str(tmp_path)], capture_output=True).stdout == b""


def test_no_secret_is_in_the_saved_files(do, tmp_path):
    do({"s": local(tmp_path, env={"TOKEN": "plain-secret"})}, ("s__env", {}))
    assert not [f for f in (tmp_path / "state").iterdir() if "plain-secret" in f.read_text()]


@pytest.fixture
def web():
    p = subprocess.Popen([sys.executable, HERE / "test_server.py", "http"], stdout=subprocess.PIPE, text=True, env={"PATH": os.environ["PATH"]})
    yield f"http://127.0.0.1:{p.stdout.readline().strip()}/mcp"
    p.kill()


def test_a_remote_server(do, web):
    said, out = do({"w": {"type": "http", "url": web, "headers": {"Authorization": "Bearer ${MCP_TOKEN}"}}}, ("w__echo", {"text": "hi"}), ("w__fail", {}))
    assert len(said["tools"]) == 9 and out == ["hi", "error: it broke"]


def test_a_remote_server_that_wants_a_login(do, web):
    said, _ = do({"w": {"url": web}})
    assert said["tools"] == [] and "wants a login" in said["bad"][0]
