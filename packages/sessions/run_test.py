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


def test_going_back_makes_a_new_session_and_leaves_the_old_one(tmp_path):
    p, new = tmp_path / "s.jsonl", tmp_path / "s.jsonl.new"
    do("talk", p)
    old = p.read_text()
    assert do("back", p, id=1) == f"ok {new}" and p.read_text() == old
    assert new.read_text() == "".join(old.splitlines(True)[:3]) and '"two"' not in new.read_text()
    assert "already a session" in do("back", p, id=2)
    new.unlink()
    do("back", p, id=2)
    assert len(new.read_text().splitlines()) == 1 and "no message 3" in do("back", p, id=3)
    assert do("back", tmp_path / "none").startswith("error could not read")
