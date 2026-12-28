"""Real skill folders. Needs only AILANG: `pytest run_test.py`."""
import json
import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent


def do(what, *folders, arg="", words=""):
    p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS", "--no-print", "--entry", "main", "--args-json",
                        json.dumps({"folders": list(map(str, folders)), "do": what, "name": arg, "words": words}), HERE / "demo.ail"], capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stderr
    return p.stdout.rstrip("\n")


def make(folder, name, about="", text="Do it.", more=""):
    (folder / name).mkdir(parents=True)
    (folder / name / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {about}\n{more}---\n{text}\n")
    return folder / name


def test_the_first_folder_wins_and_what_is_no_skill_is_passed_over(tmp_path):
    mine, theirs = tmp_path / "mine", tmp_path / "theirs"
    make(mine, "b", "my b"), make(theirs, "b", "their b"), make(theirs, "a", "their a"), make(mine, ".hidden", "no")
    (mine / "empty").mkdir(), (mine / "README.md").write_text("x"), (theirs / "x/deep").mkdir(parents=True)
    make(theirs / "x/deep", "far", "no")
    assert do("rows", mine, tmp_path / "missing", mine / "README.md", theirs) == "/b  my b\n/a  their a"


def test_a_linked_skill_is_found(tmp_path):
    real = make(tmp_path / "real", "a", "linked")
    (tmp_path / "s").mkdir()
    (tmp_path / "s/a").symlink_to(real)
    assert do("rows", tmp_path / "s") == "/a  linked"


def test_opening_gives_the_text_the_folder_and_its_files(tmp_path):
    d = make(tmp_path, "a", "x", "# How\nRun scripts/go.sh")
    (d / "scripts").mkdir()
    out = do("open", tmp_path, arg='{"name":"a"}')
    assert out == f"[Skill folder: {d}. It also has: scripts. Paths in the skill start there.]\n\n# How\nRun scripts/go.sh"
    assert do("open", tmp_path, arg='{"name":"../a"}') == "error: there is no skill ../a. There are: a"
    assert "is missing" in do("open", tmp_path, arg="{}") and "not valid JSON" in do("open", tmp_path, arg="{")


def test_a_person_can_call_one_the_model_is_not_told_of(tmp_path):
    make(tmp_path, "a", "x", "Ship $ARGUMENTS", "disable-model-invocation: true\n")
    assert do("catalog", tmp_path) == "" and "Ship it all" in do("asked", tmp_path, arg="a", words="it all") and do("asked", tmp_path, arg="b") == "none"


def test_a_file_that_is_not_text_does_no_harm(tmp_path):
    make(tmp_path, "good", "fine")
    make(tmp_path, "bad")
    (tmp_path / "bad/SKILL.md").write_bytes(b"\xff\xfe\x00---\n\x80")
    assert "/good  fine" in do("rows", tmp_path)
