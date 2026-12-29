"""Runs real jobs through the tool. Needs only AILANG and sh: `pytest run_test.py`."""
import json
import os
import pathlib
import signal
import subprocess
import time

import pytest

HERE = pathlib.Path(__file__).parent


@pytest.fixture
def owner():
    p = subprocess.Popen(["sleep", "120"])
    yield p
    p.kill()
    p.wait()


@pytest.fixture
def do(tmp_path, owner):
    """Each use is a program of its own, as in a harness that starts one for each message."""
    def go(*calls, clear=False, keep=()):
        place = {"dir": str(tmp_path / "jobs"), "owner": owner.pid, "keep": list(keep)}
        p = subprocess.run(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Process,Clock", "--process-allowlist", "sh", "--no-print", "--entry", "main", "--args-json",
                            json.dumps({"place": place, "calls": [json.dumps(c) for c in calls], "clear": clear}), HERE / "demo.ail"],
                           cwd=tmp_path, capture_output=True, text=True, timeout=60, env={**os.environ, "MY_KEY": "secret", "MY_OWN": "seen"})
        assert p.returncode == 0, p.stderr
        return p.stdout
    yield go
    go(clear=True)


def start(name, command):
    return {"do": "start", "name": name, "command": command}


def alive(tmp_path, name="beat"):
    before = (tmp_path / name).stat().st_size
    time.sleep(0.5)
    return (tmp_path / name).stat().st_size > before


BEAT = "echo ready; while true; do echo x >> beat; sleep 0.1; done"


def until(what, seconds=15):
    end = time.time() + seconds
    while not what():
        assert time.time() < end
        time.sleep(0.05)


def test_a_job_goes_on_and_is_told_once(do, tmp_path):
    out = do(start("slow", "echo hello; sleep 1.5; echo bye >&2; exit 3"))
    assert "Started slow." in out and out.endswith("NEWS \n")
    assert "slow: running for" in do({"do": "check", "name": "slow"})
    until(lambda: (tmp_path / "jobs/slow/ended").exists())
    out = do()
    assert "NEWS Background job slow: ended with code 3 after" in out and out.endswith("hello\nbye\n")
    assert do() == "NEWS \n"


def test_wait_ends_with_the_first_job(do):
    began = time.time()
    out = do(start("quick", "sleep 0.5; echo done"), start("long", "sleep 60"), {"do": "wait", "seconds": 30})
    assert "Background job quick: done after" in out and time.time() - began < 15
    assert "Nothing has ended yet:\nlong: running" in do({"do": "wait", "seconds": 1})


def test_stop_takes_everything_with_it(do, tmp_path):
    do(start("beat", f"({BEAT}) & wait"))
    until((tmp_path / "beat").exists)
    assert alive(tmp_path)
    assert "Stopped beat. The end of its output:\nready" in do({"do": "stop", "name": "beat"})
    assert not alive(tmp_path)
    assert "error: no job called beat is running" in do({"do": "stop", "name": "beat"})


def test_a_job_that_ignores_the_request_is_killed(do, tmp_path):
    do(start("beat", "trap '' TERM; " + BEAT))
    until((tmp_path / "beat").exists)
    do({"do": "stop", "name": "beat"})
    assert not alive(tmp_path)


def test_jobs_stop_when_the_owner_is_gone(do, owner, tmp_path):
    do(start("beat", BEAT))
    until((tmp_path / "beat").exists)
    owner.send_signal(signal.SIGKILL)
    owner.wait()
    until(lambda: (tmp_path / "jobs/beat/ended").exists())
    assert not alive(tmp_path)


def test_clear_stops_all_and_leaves_nothing(do, tmp_path):
    do(start("beat", BEAT), start("other", "sleep 60"))
    until((tmp_path / "beat").exists)
    assert "cleared 2" in do(clear=True)
    assert not alive(tmp_path) and not (tmp_path / "jobs").exists()


def test_names(do):
    out = do(start("a", "sleep 60"), start("a", "echo no"), {"do": "check", "name": "b"})
    assert "error: there is a job called a already" in out and "error: there is no job called b; there is a" in out


def test_a_name_can_be_used_again(do):
    out = do(start("a", "echo first"), {"do": "wait"}, start("a", "sleep 0.5; echo second"), {"do": "check", "name": "a"}, {"do": "wait"})
    assert "a: running" in out and out.count("Background job a: done") == 2 and "first" not in out.split("a: running")[1]


def test_a_helper_and_what_a_job_does_not_get(do):
    out = do({"do": "start", "name": "h", "task": "look; $(echo x)"}, start("k", "echo key:$MY_KEY.$MY_OWN"), {"do": "wait"}, {"do": "wait"}, keep=["MY_OWN"])
    assert "did look; $(echo x) secret" not in out and "did look; $(echo x) with a key" in out and "key:.seen" in out and "secret" not in out


def test_long_output_is_cut_at_a_line(do, tmp_path):
    out = do(start("n", "seq 1 20000"), {"do": "wait"})
    assert len(out) < 9000 and "\n...\n" in out and out.rstrip().endswith("20000\nNEWS")
