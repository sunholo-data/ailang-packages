"""Real servers, local and remote. Needs only AILANG: `pytest run_test.py`."""
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.request

import pytest

HERE = pathlib.Path(__file__).parent
SERVER = [sys.executable, str(HERE / "test_server.py"), "stdio"]
CAPS = "IO,FS,Env,Process,Stream,SharedMem,Clock,Net,Rand"


do_said = []  # what a login says


@pytest.fixture
def do(tmp_path):
    def go(servers, *calls, login=""):
        (tmp_path / "mcp.json").write_text(json.dumps({"mcpServers": servers}))
        args = json.dumps({"config": str(tmp_path / "mcp.json"), "dir": str(tmp_path / "state"), "login": login, "calls": [{"name": f"mcp__{n}", "arguments": json.dumps(a)} for n, a in calls]})
        # A clean environment: a test must never see a real key.
        env = {"PATH": os.environ["PATH"], "HOME": os.environ["HOME"], "OPENAI_API_KEY": "fake", "SECRET": "it's $a secret", "MCP_TOKEN": "fake-token", "MCP_KEPT": "1"}
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", CAPS, "--net-allow-http", "--net-allow-localhost", "--no-print", "--entry", "main", "--args-json", args, HERE / "demo.ail"], env=env, capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        out = p.stdout.splitlines()
        while out and not out[0].startswith('{'):
            do_said.append(out.pop(0))
        first, *rest = map(json.loads, out)
        return first, rest
    return go


def local(tmp_path, *args, **more):
    (tmp_path / "starts").touch()
    return {"command": SERVER[0], "args": [*SERVER[1:], *args], "cwd": str(tmp_path), **more}


def test_a_local_server(do, tmp_path):
    said, out = do({"s": local(tmp_path, "a b", "$HOME", env={"TOKEN": "${SECRET}"})}, ("s__echo", {"text": "hi\n'\"\\"}), ("s__env", {}), ("s__fail", {}), ("s__count", {}))
    assert said == {"tools": [f"mcp__s__{n}" for n in ("echo", "big", "env", "fail", "slow", "ask", "die", "count", "pieces")], "bad": []}
    assert out[0] == "hi\n'\"\\" and out[2] == "error: it broke" and out[3] == "4"  # one server for all calls
    assert json.loads(out[1]) == {"kept": True, "keys": [], "token": True, "args": ["a b", "$HOME"], "cwd": tmp_path.name}


CARDS = [("s__weather", {}), ("s__gone", {}), ("s__only_card", {}), ("s__weather", {})]


def cards_are_right(said, out):
    assert said["tools"] == ["mcp__s__weather", "mcp__s__gone", "mcp__s__only_card"]  # the one for buttons is left out
    assert out[0] == out[3] == "It is 3 degrees in Ulm.\n=== card\nUlm\n\n3 degrees"
    assert out[1] == "It is 3 degrees in Ulm."  # its layout is missing
    assert out[2] == "Just a card\n=== card\nJust a card"  # with no text, the model gets the card's


def test_cards_from_a_local_server(do, tmp_path):
    s = {"s": local(tmp_path, "cards")}
    cards_are_right(*do(s, *CARDS))
    cards_are_right(*do(s, *CARDS))  # from the saved list
    saved = tmp_path / "state/s.json"
    old = json.loads(saved.read_text())
    del old["appTools"]
    saved.write_text(json.dumps(old))
    cards_are_right(*do(s, *CARDS))  # a list from before apps is read again


APPS = [("s__clock", {"zone": "UTC"}), ("s__clock", {"broken": True}), ("s__secret", {}), ("s__tick", {})]


def apps_are_right(said, out):
    assert said["tools"] == ["mcp__s__clock", "mcp__s__secret"]  # the one for apps only is left out
    text, app = out[0].split("\n=== app\n")
    app = json.loads(app)
    assert text == "clock" and app["page"] == "ui://s/clock.html" and app["arguments"] == {"zone": "UTC"} and app["result"]["structuredContent"] == {"at": "noon"}
    assert app["mayCall"] == ["clock", "tick"] and app["tool"]["name"] == "clock" and app["read"]["contents"][0]["text"] == "<p>clock</p>"
    assert out[1:] == ["error: clock", "secret", "error: there is no tool mcp__s__tick"] or out[1:] == ["error: clock", "secret", "NOT OURS"]


def test_apps_from_a_local_server(do, tmp_path):
    s = {"s": local(tmp_path, "apps")}
    apps_are_right(*do(s, *APPS))
    apps_are_right(*do(s, *APPS))  # from the saved list


def test_apps_from_a_remote_server(do):
    p = subprocess.Popen([sys.executable, HERE / "test_server.py", "http", "open", "apps"], stdout=subprocess.PIPE, text=True, env={"PATH": os.environ["PATH"]})
    try:
        apps_are_right(*do({"s": {"type": "http", "url": f"http://127.0.0.1:{p.stdout.readline().strip()}/mcp"}}, *APPS))
    finally:
        p.kill()


def test_large_answers_and_answers_in_pieces(do, tmp_path):
    _, out = do({"s": local(tmp_path)}, ("s__big", {"n": 700_000}), ("s__pieces", {}), ("s__echo", {"text": "x" * 100_000}))
    assert out == ["é" * 700_000, "in pieces", "x" * 100_000]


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


def test_cards_from_a_remote_server(do):
    p = subprocess.Popen([sys.executable, HERE / "test_server.py", "http", "open", "cards"], stdout=subprocess.PIPE, text=True, env={"PATH": os.environ["PATH"]})
    try:
        cards_are_right(*do({"s": {"type": "http", "url": f"http://127.0.0.1:{p.stdout.readline().strip()}/mcp"}}, *CARDS))
    finally:
        p.kill()


def test_a_remote_server_that_wants_a_login(do, web):
    said, _ = do({"w": {"url": web}})
    assert said["tools"] == [] and "wants you to sign in" in said["bad"][0]


# ---- Signing in: how it works is tested in mcp_login, whose fake service this uses ----

def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / f"mcp-login/{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def signed_in(do, st, **more):
    s = {"s": {"url": st.url, **more}}
    do_said.clear()
    do(s, login="in")
    address, done = do_said
    assert done == "False".lower()
    r = urllib.request.build_opener(type("Stop", (urllib.request.HTTPRedirectHandler,), {"redirect_request": lambda *_: None}))
    with pytest.raises(urllib.error.HTTPError) as e:
        r.open(address)
    do_said.clear()
    first, _ = do(s, login=e.value.headers["Location"])
    assert do_said == ["done"]
    return s, first


def test_a_server_that_wants_a_login(do):
    st = _load("test_service").serve()
    first, _ = do({"s": {"url": st.url}})
    assert first == {"tools": [], "bad": ["MCP server s: it wants you to sign in. The person can do that with /login s"]}
    s, first = signed_in(do, st)
    assert first == {"tools": ["mcp__s__who"], "bad": []}  # though it had failed a moment ago
    _, [a, b] = do(s, ("s__who", {}), ("s__who", {}))
    assert a == b == f"you, with {next(iter(st.access))}"
    do_said.clear()
    first, _ = do(s, login="out")
    assert do_said == ["true"] and first["tools"] == []


def test_a_login_is_renewed_in_the_middle(do):
    st = _load("test_service").serve(lasts=2, says=3600)  # it ends sooner than the service says
    s, _ = signed_in(do, st)
    old = next(iter(st.access))
    time.sleep(2)
    st.odd["lasts"] = 3600
    _, [out] = do(s, ("s__who", {}))
    assert out.startswith("you, with access-") and old not in out
    st.access.clear(), st.refresh.clear()
    _, [out] = do(s, ("s__who", {}))
    assert out == "error: the MCP server s can't be used: it wants you to sign in. The person can do that with /login s"


def test_an_id_of_ones_own(do):
    st = _load("test_service").serve()
    st.clients["me"] = {"redirect_uris": ["http://127.0.0.1:47222/callback"], "client_secret": "it's $a secret"}
    _, first = signed_in(do, st, oauth={"clientId": "me", "clientSecret": "${SECRET}", "callbackPort": 47222})
    assert first["tools"] == ["mcp__s__who"] and ("POST", "/register") not in st.log


def test_a_key_in_the_settings_needs_no_login(do, tmp_path):
    st = _load("test_service").serve()
    s = {"s": {"url": st.url, "headers": {"authorization": "Bearer wrong"}}, "l": local(tmp_path)}
    do_said.clear()
    first, _ = do(s, login="in")
    assert "needs no login" in do_said[0] and "program on this machine" in do_said[1]
    assert first["bad"] == ["MCP server s: it doesn't accept the key in its `headers`"]


def test_a_login_that_ends_between_two_calls(do):
    st = _load("test_service").serve()
    s, _ = signed_in(do, st)
    st.uses.clear()
    st.odd["uses"] = 3  # two messages to connect, and one call
    _, out = do(s, ("s__who", {}), ("s__who", {}), ("s__who", {}))
    assert len(set(out)) == 3 and all(o.startswith("you, with access-") for o in out)


def test_a_key_in_the_settings_comes_before_a_login(do):
    st = _load("test_service").serve()
    signed_in(do, st)
    st.access["mine"] = time.time() + 99
    assert do({"s": {"url": st.url, "headers": {"Authorization": "Bearer mine"}}}, ("s__who", {}))[1] == ["you, with mine"]
