"""A real folder and real commands. Needs only AILANG: `pytest run_test.py`."""
import json
import os
import pathlib
import subprocess

import pytest

HERE = pathlib.Path(__file__).parent


@pytest.fixture
def do(tmp_path):
    def run(what, model="", **env):
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Env,Process", "--no-print", "--entry", "main", "--args-json",
                            json.dumps({"do": what, "dir": str(tmp_path), "model": model}), HERE / "demo.ail"],
                           env={"PATH": os.environ["PATH"], "HOME": os.environ["HOME"], **env}, capture_output=True, text=True, timeout=60)
        assert p.returncode == 0, p.stderr
        return p.stdout.strip()
    return run


def test_a_key_comes_from_the_environment_or_a_command(do, tmp_path):
    (tmp_path / "models").write_text(f"key ANTHROPIC_API_KEY  echo ran >> {tmp_path}/ran; printf 'k %s\\n' \"a  b\"\n")
    assert do("key", "claude-l", ANTHROPIC_API_KEY="own") == "key [own]" and do("key", "ollama:x") == "key []" and not (tmp_path / "ran").exists()
    assert do("key", "claude-l") == "key [k a  b]" and (tmp_path / "ran").read_text() == "ran\n"
    assert "gpt-s needs OPENAI_API_KEY; set it" in do("key", "gpt-s")


def test_a_command_that_fails_says_so_and_not_what_it_printed(do, tmp_path):
    for command in ("echo secret; exit 1", "true"):
        (tmp_path / "models").write_text(f"key ANTHROPIC_API_KEY {command}\n")
        said = do("key", "claude-l")
        assert said.startswith("error") and "gave nothing" in said and "secret" not in said


def test_the_usual_model(do, tmp_path):
    assert do("usual") == "error no model can run yet: set OPENAI_API_KEY or ANTHROPIC_API_KEY"
    assert do("usual", ANTHROPIC_API_KEY="k") == "claude-l"
    assert do("remember", "gpt-9") == "ok" and do("usual") == "gpt-9 · low"


def test_listing_runs_no_command(do, tmp_path):
    (tmp_path / "models").write_text(f"model mine gpt-m high\nkey OPENAI_API_KEY touch {tmp_path}/ran\n")
    mine, small, light, big = do("rows").splitlines()
    assert mine.split() == ["1", "mine", "gpt-m", "·", "high"] and small.endswith("gpt-s") and light.endswith("(no key)") and big.endswith("gpt-b")
    assert not (tmp_path / "ran").exists()
