"""Makes harnesses, and runs them against a scripted model on this machine. No model is called.

    uvx pytest run_test.py
"""
import importlib.util
import json
import os
import pathlib
import pty
import re
import subprocess
import sys
import tomllib

import pytest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import mark  # noqa: E402

spec = importlib.util.spec_from_file_location("starter_test", HERE.parent / "harness-starter/run_test.py")
starter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(starter)

ENV = {"PATH": os.environ["PATH"], "HOME": os.environ["HOME"], "AILANG_MCP_URL": "http://127.0.0.1:9/"}
CLI = ["ailang", "run", "--package-dir", str(HERE), "--caps", "IO,FS,Env,Process", "--process-allowlist", "sh", "--process-timeout", "3m", "--no-print", "--entry", "main", str(HERE / "cli.ail"), "--"]


# The versions it writes may not be published yet. So before `ailang lock`, this points them at the packages here.
AILANG = r"""#!%s
import os, pathlib, re, shutil, sys
if sys.argv[1] == "lock":
    shutil.copy("ailang.toml", "as_written.toml")
    f = pathlib.Path("ailang.toml")
    here = {re.search('name = "(.*?)"', t)[1]: p.parent for p in pathlib.Path(%r).glob("*/ailang.toml") for t in [p.read_text()]}
    f.write_text(re.sub('^"(sunholo/.*?)" = ".*"', lambda m: f'"{m[1]}" = {{ path = "{here[m[1]]}" }}', f.read_text(), flags=re.M))
os.execvp("ailang", ["ailang", *sys.argv[1:]])
"""


@pytest.fixture(scope="session")
def _ailang(tmp_path_factory):
    f = tmp_path_factory.mktemp("bin") / "ailang-here"
    f.write_text(AILANG % (sys.executable, str(HERE.parent)))
    f.chmod(0o755)
    return str(f)


@pytest.fixture(autouse=True)
def _here(_ailang):
    ENV["AILANG"] = _ailang


def make(folder, *words):
    r = subprocess.run([*CLI, *words], cwd=folder, env={**ENV, "PWD": str(folder)}, capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    return r.returncode, r.stdout


def packages(folder):
    return {n.removeprefix("sunholo/"): v for n, v in tomllib.loads(next(f for f in (folder / "as_written.toml", folder / "ailang.toml") if f.exists()).read_text())["dependencies"].items()}


def test_the_template_is_the_starter_as_it_is_now():
    text = mark.STARTER.read_text()
    assert mark.render(mark.marked(text), mark.PARTS) == text
    assert (HERE / "template.ail").read_text() == mark.template(text), "run: python3 mark.py"


@pytest.mark.parametrize("api", starter.APIS, ids=starter.IDS)
@pytest.mark.parametrize("flags, parts", [(["--all"], mark.PARTS), (["--only", ""], []), (["--without", "web, mcp"], mark.PARTS[2:])], ids=["all", "none", "some"])
def test_a_new_harness_works(tmp_path, monkeypatch, api, flags, parts):
    code, said = make(tmp_path, "my-tidy", "--about", 'You tidy "folders".\nCosts ${5}. .harness', *flags)
    assert (code, "it checks" in said) == (0, True), said
    new = tmp_path / "my-tidy"
    code = (new / "main.ail").read_text()
    assert not re.search(r"⟦|⟧|harness-starter|harness_starter|HARNESS_", code)
    of = {"web": ["web_pages"], "mcp": ["mcp_servers"], "helpers": ["subagents", "worker_rpc"]}
    assert set(packages(new)) == set(packages(HERE.parent / "harness-starter")) - {n for p in mark.PARTS if p not in parts for n in of.get(p, [p])}
    assert packages(new) == {n.removeprefix("sunholo/"): v for n, v in mark.versions() if n.removeprefix("sunholo/") in packages(new)}

    monkeypatch.setattr(starter, "HERE", new)
    script = [{"say": "", "tools": [("write", {"path": "a.txt", "content": "hello"})]}, {"say": "Tidied."}]
    seen, lines = starter.play(api, tmp_path, script, "tidy up", env={"MY_TIDY_MODEL": api.model, "MY_TIDY_COMMAND": str(tmp_path / "itself")})
    assert (tmp_path / "a.txt").read_text() == "hello" and any("Tidied." in t for _, t in lines)
    tools = seen[0][1]
    assert ("task" in tools, any(t.startswith("web") for t in tools), "todo" in tools) == ("helpers" in parts, "web" in parts, "todo" in parts), tools
    [session] = (tmp_path / "home/.my-tidy/sessions").rglob("[0-9]*[0-9].jsonl")
    assert not (tmp_path / "home/.harness").exists()
    assert json.dumps('You tidy "folders".\nCosts ${5}. .harness Do what is asked')[1:-1] in session.read_text()


def test_its_program_starts_from_another_folder_through_a_link(tmp_path):
    assert make(tmp_path, "my-tidy", "--only", "undo")[0] == 0
    (tmp_path / "bin").mkdir()
    (tmp_path / "bin/t").symlink_to("../my-tidy/my-tidy")
    (tmp_path / "some where/else").mkdir(parents=True)
    r = subprocess.run([tmp_path / "bin/t", "--models"], cwd=tmp_path / "some where/else", env=ENV | {"OPENAI_API_KEY": "k"}, capture_output=True, text=True, timeout=60)
    assert (r.returncode, r.stderr) == (0, "") and "luna" in r.stdout, r.stdout + r.stderr


@pytest.mark.parametrize("words, why", [((), "give it a name"), (("../x",), "start the name"), (("a/b",), "use only"), (("ssh",), "taken"), (("x", "--without", "wbe"), "no part called wbe"), (("x", "y"), "what to do with y"), (("x", "--about"), "what to do with --about")])
def test_what_it_refuses(tmp_path, words, why):
    code, said = make(tmp_path, *words)
    assert code == 1 and why in said and "usage:" in said, said
    assert list(tmp_path.iterdir()) == []


def test_it_does_not_touch_a_folder_with_something_in_it(tmp_path):
    (tmp_path / "x").mkdir()
    (tmp_path / "x/main.ail").write_text("mine")
    code, said = make(tmp_path, "x")
    assert code == 1 and "already there" in said
    assert [p.name for p in (tmp_path / "x").iterdir()] == ["main.ail"] and (tmp_path / "x/main.ail").read_text() == "mine"


def test_it_says_when_the_result_does_not_check(tmp_path):
    fake = tmp_path / "fake"
    fake.write_text('#!/bin/sh\n[ "$1" = lock ] || { echo "main.ail: something is wrong"; exit 1; }\n')
    fake.chmod(0o755)
    r = subprocess.run([*CLI, "x"], cwd=tmp_path, env=ENV | {"AILANG": str(fake)}, capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    assert r.returncode == 1 and "something is wrong" in r.stdout and "doesn't check yet" in r.stdout and "Done" not in r.stdout


def ask(folder, keys):
    """With a terminal, where it asks."""
    us, it = pty.openpty()
    p = subprocess.Popen([*CLI], cwd=folder, env={**ENV, "PWD": str(folder), "TERM": "xterm"}, stdin=it, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    os.close(it)
    os.write(us, keys.encode())
    out = p.communicate(timeout=120)[0].decode()
    os.close(us)
    return p.returncode, out


def test_it_asks(tmp_path):
    # A bad name, a good one, no words of one's own, then the parts in order: one answer that isn't one, and no to web and undo.
    code, out = ask(tmp_path, "9\ntidy\n\nmaybe\nn\n\ny\nYES\n\n\nno\n")
    assert code == 0 and "start the name with a small letter" in out and "y or n" in out, out
    assert {"web_pages", "undo"}.isdisjoint(packages(tmp_path / "tidy")) and {"mcp_servers", "subagents", "skills", "todo", "questions"} <= set(packages(tmp_path / "tidy"))
    assert "You are a coding agent in a terminal." in (tmp_path / "tidy/main.ail").read_text()


def test_leaving_makes_nothing(tmp_path):
    code, _ = ask(tmp_path, "tidy\n\ny\n\x04")
    assert code == 1 and list(tmp_path.iterdir()) == []
