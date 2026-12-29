"""The tools on real files. Needs only AILANG: `pytest run_test.py`."""
import json
import os
import pathlib
import re
import subprocess

import pytest

HERE = pathlib.Path(__file__).parent


@pytest.fixture
def do(tmp_path):
    work = tmp_path / "work"
    work.mkdir()

    def run(*calls, edit="text", **env):
        given = {"edit": edit, "seen": str(tmp_path / "seen"), "calls": [{"name": n, "arguments": json.dumps(a)} for n, a in calls]}
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Process", "--no-print", "--entry", "main", "--args-json", json.dumps(given), HERE / "demo.ail"],
                           cwd=work, env={**os.environ, **env}, capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        return [json.loads(line) for line in p.stdout.splitlines()]
    run.work = work
    return run


def test_files_by_exact_text(do):
    wrote, read, edited, twice, missing = do(
        ("write", {"path": "a/b.txt", "content": "one\ntwo\none"}), ("read", {"path": "a/b.txt", "offset": 2, "limit": 1}),
        ("edit", {"path": "a/b.txt", "old": "two", "new": "2"}), ("edit", {"path": "a/b.txt", "old": "one", "new": "1"}), ("read", {"path": "none"}))
    assert "wrote 11 characters" in wrote and read == "2\ttwo\n[lines 2-2 of 3]" and "edited" in edited
    assert "occurs 2 times" in twice and missing.startswith("error") and (do.work / "a/b.txt").read_text() == "one\n2\none"


def test_files_by_line(do):
    file = do.work / "f.txt"
    file.write_text("a\nb\nc")
    shown, = do(("read", {"path": "f.txt"}), edit="lines")
    tag = re.match(r"\[f.txt#(....)\]\n1\ta", shown)[1]
    file.write_text("new\na\nb\nc")  # the file moves on, but the lines to change are still there
    edit = ("edit", {"path": "f.txt", "tag": tag, "changes": [{"first": 2, "last": 2, "text": "B"}]})
    assert "it now reads" in do(edit, edit="lines")[0] and file.read_text() == "new\na\nB\nc"
    assert do(edit, edit="lines")[0].startswith("error: the file has changed") and file.read_text() == "new\na\nB\nc"


def test_commands(do):
    said, slow, key = do(("bash", {"command": "echo out; echo err >&2; exit 3"}), ("bash", {"command": "echo first; sleep 20", "timeout": 1}),
                         ("bash", {"command": "echo [$OPENAI_API_KEY$DB_PASSWORD$GH_TOKEN][$MY_OWN][$GOPATH]"}),
                         OPENAI_API_KEY="secret", DB_PASSWORD="secret", GH_TOKEN="secret", MY_OWN="seen", GOPATH="/go")
    assert said == "out\nerr\n\n[exit 3]" and "first" in slow and "stopped after 1 s" in slow and key.startswith("[][seen][/go]\n")


def test_finding(do):
    (do.work / "src").mkdir()
    (do.work / "src/a.py").write_text("x = 1\ny -r\n")
    (do.work / ".git").mkdir()
    (do.work / ".git/b.py").write_text("x = 1\n")
    grep, none, glob, odd = do(("grep", {"pattern": "x = [0-9]"}), ("grep", {"pattern": "nothing"}), ("glob", {"pattern": "*.py"}), ("grep", {"pattern": "-r", "path": "src"}))
    assert grep.strip() == "./src/a.py:1:x = 1" and none == "no matches" and odd.strip() == "src/a.py:2:y -r" and glob.strip() == "./src/a.py"


def test_saving_runs_the_check(do):
    good, bad, other = do(("write", {"path": "m.ail", "content": "module m\nexport pure func f() -> int = 1\n"}),
                          ("write", {"path": "n.ail", "content": "module n\nexport pure func f() -> int = \"x\"\n"}), ("write", {"path": "n.txt", "content": "x"}))
    assert good.endswith("ailang check passed") and "ailang check failed" in bad and "check" not in other
