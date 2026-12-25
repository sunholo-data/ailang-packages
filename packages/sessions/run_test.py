"""Real session files, through store. Needs only AILANG: `pytest run_test.py`."""
import json
import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent


def do(what, dir, cwd="/w", id=1):
    p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS", "--no-print", "--entry", "main", "--args-json",
                        json.dumps({"do": what, "dir": str(dir), "cwd": cwd, "id": id}), HERE / "demo.ail"], capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()


def test_the_newest_session_of_this_folder_is_found(tmp_path):
    d = tmp_path / "not/there/yet"
    assert do("latest", d) == "none"
    do("new", d, "/a-b/c", 1), do("new", d, "/a/b-c", 2)
    assert do("latest", d, "/a-b/c") == "m2 high from /a-b/c"
    assert do("latest", d, "/a/b-c") == "m2 high from /a/b-c"
    assert do("latest", d, "/a/b/c") == "none" and len(list(d.glob("*.jsonl"))) == 2


def test_each_line_is_json(tmp_path):
    do("new", tmp_path)
    file, = tmp_path.glob("*.jsonl")
    assert file.name == "1001-1.jsonl"
    first, *rest = map(json.loads, file.read_text().splitlines())
    assert first == {"model": "m", "effort": "", "cwd": "/w"} and [next(iter(r)) for r in rest] == ["role", "model", "mine"]


def test_an_old_session_is_never_overwritten(tmp_path):
    p = tmp_path / "s.jsonl"
    p.write_text("precious\n")
    assert "already a session" in do("at", p) and p.read_text() == "precious\n"


def test_a_folder_that_cannot_be_made_is_an_error(tmp_path):
    (tmp_path / "file").write_text("")
    assert do("at", tmp_path / "file/s.jsonl").startswith("error could not")
