"""Real extension files, checked and run by the compiler. Needs only AILANG: `pytest run_test.py`."""
import json
import os
import pathlib
import subprocess

import pytest

HERE = pathlib.Path(__file__).parent
CALL, RESULT, STREAM, COMPACT = ("a: { arguments: string, tool: string }", "a: { arguments: string, result: string, tool: string }",
                                 "a: { text: string, tool: string }", "a: { results: string, target: int, tokens: int }")


def ext(name, *functions):
    return f"module {name}\n" + "\n".join(functions) + "\n"


def fn(name, args, body, effects="", about="-- About."):
    return f"{about}\nexport {'func' if effects else 'pure func'} {name}({args}) -> string{effects} = {body}"


@pytest.fixture
def do(tmp_path):
    folder = tmp_path / "ext"
    folder.mkdir()

    def run(files, *steps, few=False, **env):
        for name, text in files.items():
            (folder / f"{name}.ail").write_text(text)
        given = {"dir": str(folder), "scratch": str(tmp_path / "run"), "few": few, "steps": [dict(zip(("do", "name", "text"), (*s, "", ""))) for s in steps]}
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Process", "--no-print", "--entry", "main", "--args-json", json.dumps(given), HERE / "demo.ail"],
                           env={**os.environ, **env}, capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        assert not list(tmp_path.glob("run*"))  # arguments are not left behind
        return [json.loads(line) for line in p.stdout.splitlines()]
    run.folder = folder
    return run


def test_a_tool_is_written_used_changed_and_removed(do):
    file = str(do.folder / "n.ail")
    first = ext("n", fn("twice", "a: { n: int, xs: [string] }", '"${show(a.n * 2)}"', about="-- Doubles\n-- a number."))
    loaded, wrote, listed, called, again, new = do({}, ("write", file, first), ("list",), ("call", "twice", '{"n": 4, "xs": []}'),
                                                   ("write", file, first.replace("* 2", "* 3")), ("call", "twice", '{"n": 4, "xs": []}'))
    assert loaded == "" and wrote == "wrote\nextension n loaded: twice" and called == "8" and "loaded" in again and new == "12"
    assert listed == "grep:built in twice:Doubles a number."
    pathlib.Path(file).unlink()
    assert do({}, ("call", "twice", "{}"))[1] == "no tool"


def test_a_tool_gets_only_the_effects_in_its_type(do):
    read = "import std/fs (readFile)\n" + fn("peek", "a: { path: string }", "readFile(a.path)")
    env = "import std/env (getEnvOr)\n" + fn("key", "u: ()", '"${getEnvOr("SECRET", "none")}${getEnvOr("DB_PASSWORD", "")}${getEnvOr("OTHER", "")}"', " ! {Env}")
    secret = "import std/ai (call)\n" + fn("think", "a: { q: string }", "call(a.q)", " ! {AI}")
    loaded, key = do({"a": ext("a", read), "b": ext("b", env), "c": ext("c", secret)}, ("call", "key", "{}"), SECRET="hush", DB_PASSWORD="hush", OTHER="seen")
    assert "extension a was not loaded" in loaded and "Missing effects: FS" in loaded
    assert "extension b loaded: key (Env)" in loaded and key == "noneseen"
    assert "think uses AI, which extensions may not" in loaded


def test_what_is_wrong_with_a_file_is_said(do):
    loaded, = do({"a": ext("a", fn("f", "a: { s: string }", "a.s", about="")), "b": ext("b", fn("g", "a: string, b: string", "a")),
                  "c": ext("c", fn("on_call", "a: { tool: string }", '""')), "d": ext("d", fn("on_cal", CALL, '""')), "e": "module e\nlet"})
    a, b, c, d, e = loaded.split("extension ")[1:]
    assert "f needs a comment" in a and "g must take one record" in b and "on_call must have the type" in c and "on_cal is not a hook" in d and "was not loaded" in e


def test_a_hook_the_harness_does_not_run_is_said(do):
    files = {"a": ext("a", fn("on_stream", STREAM, '""')), "b": ext("b", fn("on_call", CALL, '""')), "c": ext("c", fn("cmd_x", "a: { text: string }", "a.text"))}
    loaded, = do(files, few=True)
    assert "this harness does not run on_stream" in loaded and "extension b loaded" in loaded and "does not run commands" in loaded
    assert "not loaded" not in do(files)[0]


def test_hooks_run_in_order_and_a_crash_means_what_it_should(do):
    boom = "show(1 / 0)"
    good = ext("a", fn("on_call", CALL, 'if a.tool == "bash" then "no bash" else ""'), fn("on_result", RESULT, '"<${a.result}>"'), fn("on_stream", STREAM, 'if a.text == "bad" then "stop" else ""'))
    bad = ext("b", fn("on_call", CALL, boom), fn("on_result", RESULT, boom), fn("on_stream", STREAM, boom), fn("on_compact", COMPACT, boom))
    _, no, yes, result, stop, go, none = do({"a": good}, ("ask", "bash", "{}"), ("ask", "read", "{}"), ("rewrite", "read", "x"), ("stop", "", "bad"), ("stop", "", "fine"), ("choose", "", "{}"))
    assert no == "refused by extension a: no bash" and yes == "" and result == "<x>" and stop == "[extension a: stop] " and go == "[] " and none == "none"
    _, no, result, go, chosen = do({"b": bad}, ("ask", "read", "{}"), ("rewrite", "read", "x"), ("stop", "", "fine"), ("choose", "", '{"results":"","target":1,"tokens":2}'))
    assert no.startswith("extension b failed") and result.startswith("<x>\n[extension b failed") and go.startswith("[] extension b failed") and chosen.startswith("error extension b failed")


def test_the_first_extension_with_a_name_wins_and_can_replace_a_built_in(do):
    listed = do({"a": ext("a", fn("grep", "a: { s: string }", '"a"', about="-- A's.")), "b": ext("b", fn("grep", "a: { s: string }", '"b"', about="-- B's."))}, ("list",), ("call", "grep", '{"s": ""}'))
    assert listed[1:] == ["grep:A's.", "a"]


def test_a_tool_that_never_ends_is_stopped(do):
    _, out = do({"a": ext("a", "import std/clock (sleep)", "-- Waits.\nexport func wait(u: ()) -> string ! {Clock} {\n  sleep(60000)\n  \"\"\n}")}, ("call", "wait", "{}"))
    assert out == "error stopped after 5 s"


def test_every_rule_that_crashes_is_named(do):
    boom = fn("on_stream", STREAM, "show(1 / 0)")
    _, out = do({"a": ext("a", boom), "b": ext("b", boom)}, ("stop", "", "x"))
    assert "extension a failed" in out and "extension b failed" in out
