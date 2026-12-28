"""Real files, through store. Needs only AILANG: `pytest run_test.py`."""
import json
import pathlib
import subprocess

import pytest

HERE = pathlib.Path(__file__).parent


@pytest.fixture
def do(tmp_path):
    (tmp_path / "w").mkdir()

    def run(*acts, by="1", dir=None):
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS", "--no-print", "--entry", "main", "--args-json",
                            json.dumps({"dir": str(tmp_path / "kept/undo") if dir is None else dir, "cwd": str(tmp_path / "w"), "by": by, "acts": "; ".join(acts)}), HERE / "demo.ail"],
                           capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        return p.stdout
    run.w = tmp_path / "w"
    return run


def test_one_message_is_undone_and_redone_as_a_whole(do):
    (do.w / "old").write_text("v0")
    do("say first", "write old v1", "write ./old v2", "write new n1")
    out = do("undo")
    assert (do.w / "old").read_text() == "v0" and not (do.w / "new").exists()
    assert 'took back the changes for "first"\nput back old\nremoved new\n' in out and "since" not in out
    out = do("redo")
    assert (do.w / "old").read_text() == "v2" and (do.w / "new").read_text() == "n1" and "did again" in out
    do("undo")
    assert (do.w / "old").read_text() == "v0" and not (do.w / "new").exists()


def test_each_undo_goes_one_message_further_back(do):
    do("say a", "write f 1", "say b", "write f 2", "say c", "nothing f")
    seen = []
    for act in ["undo", "undo", "undo", "redo", "redo", "redo"]:
        out = do(act)
        seen.append(((do.w / "f").read_text() if (do.w / "f").exists() else None, "error" in out))
    assert seen == [("1", False), (None, False), (None, True), ("1", False), ("2", False), ("2", True)]


def test_work_done_by_hand_since_is_not_lost(do):
    (do.w / "f").write_text("v0")
    do("say a", "write f v1")
    (do.w / "f").write_text("by hand")
    out = do("undo")
    assert "it had changed since, and /redo brings that back" in out and (do.w / "f").read_text() == "v0"
    (do.w / "f").write_text("by hand again")
    out = do("redo")
    assert (do.w / "f").read_text() == "by hand" and "and /undo brings that back" in out
    do("undo")
    assert (do.w / "f").read_text() == "by hand again"


def test_a_removed_file_and_its_folder_come_back_byte_for_byte(do):
    (do.w / "d").mkdir()
    data = bytes(range(256)) * 9
    (do.w / "d/f").write_bytes(data)
    do("say a", "remove d/f")
    (do.w / "d").rmdir()
    do("undo")
    assert (do.w / "d/f").read_bytes() == data


def test_runs_that_share_a_folder_are_undone_together(do):
    from concurrent.futures import ThreadPoolExecutor
    do("say a")
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda n: do(*(f"write f{n}{k} x" for k in range(5)), by=str(n)), range(4)))
    assert len(list(do.w.iterdir())) == 20
    do("undo")
    assert list(do.w.iterdir()) == []


def test_nothing_changes_if_what_is_there_can_not_be_kept(do, tmp_path):
    (do.w / "a").write_text("a0"), (do.w / "b").write_text("b0")
    do("say x", "write a a1", "write b b1")
    (do.w / "b").chmod(0)
    out = do("undo")
    (do.w / "b").chmod(0o600)
    assert "nothing was changed" in out and (do.w / "a").read_text() == "a1" and (do.w / "b").read_text() == "b1"


def test_an_edit_goes_on_when_it_can_not_be_kept(do, tmp_path):
    (tmp_path / "file").write_text("")
    assert "wrote but can't undo changes to f: " in do("write f 1", dir=str(tmp_path / "file/undo")) and (do.w / "f").read_text() == "1"
    assert do("write g 1", dir="") == "wrote\n"


def test_a_run_stopped_in_the_middle_of_a_change_can_be_undone(do, tmp_path):
    (do.w / "f").write_text("v0")
    do("say a", "write f v1")
    j = tmp_path / "kept/undo/journal.jsonl"
    j.write_text("".join(l for l in j.read_text().splitlines(True) if '"mark"' not in l) + '{"kee')
    assert "since" not in do("undo") and (do.w / "f").read_text() == "v0"


def test_going_back_several_messages_at_once(do, tmp_path):
    (do.w / "f").write_text("v0")
    assert do("say a", "write f v1", "say b", "nothing f", "say c", "write f v2", "write g x", "depth").splitlines()[-1] == "2"
    copy = str(tmp_path / "copy")
    assert do("copy " + copy) == "copied\n" and "already there" in do("copy " + copy)
    out = do("back 1", "depth")
    assert (do.w / "f").read_text() == "v1" and not (do.w / "g").exists() and out.endswith("problem: \n1\n") and 'changes for "c"' in out
    assert do("back 1") == "problem: \n"
    do("back 0")
    assert (do.w / "f").read_text() == "v0"
    do("redo", "redo")
    assert (do.w / "f").read_text() == "v2" and (do.w / "g").exists()
    do("undo", dir=copy)
    assert (do.w / "f").read_text() == "v1" and not (do.w / "g").exists()


def test_going_back_stops_where_it_can_not_go_on(do):
    do("say a", "write f 1", "say b", "write g 1", "say c", "write h 1")
    (do.w / "g").chmod(0)
    out = do("back 0", "depth")
    (do.w / "g").chmod(0o600)
    assert "problem: could not keep" in out and out.endswith("\n2\n") and (do.w / "f").exists() and not (do.w / "h").exists()
