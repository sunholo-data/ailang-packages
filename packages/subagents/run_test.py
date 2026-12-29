"""Runs real processes through pool.runAll. Needs only AILANG: `pytest run_test.py`."""
import json
import os
import pathlib
import signal
import subprocess
import time

HERE = pathlib.Path(__file__).parent


def start(tmp_path, *commands, keep=(), all=False, **env):
    return subprocess.Popen(["ailang", "run", "--package-dir", HERE, "--caps", "IO,FS,Process,Stream", "--process-allowlist", "sh", "--stream-allow-domains", "none.invalid",
                             "--no-print", "--entry", "main", "--args-json", json.dumps({"commands": commands, "keep": keep, "all": all}), HERE / "demo.ail"], cwd=tmp_path, env={**os.environ, **env}, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def run(tmp_path, *commands, **more):
    p = start(tmp_path, *commands, **more)
    out, err = p.communicate(timeout=60)
    assert p.returncode == 0, err
    return [l for l in out.splitlines() if l.startswith("ended")], [l for l in out.splitlines() if l.startswith("heard")]


def test_answers_come_in_the_order_given(tmp_path):
    ended, heard = run(tmp_path, "sleep 0.6; echo slow", "echo a b; echo; echo 'x 1'", "echo broke; exit 3", "true")
    assert ended == ["ended 0 slow", "ended 0 a b||x 1", "ended 3 broke", "ended 0 "]
    assert heard[-1] == "heard slow" and "heard a b" in heard


def test_only_so_many_at_once(tmp_path):
    one = "echo + >> log; sleep 0.4; echo - >> log"
    run(tmp_path, *[one] * 5)
    now = most = 0
    for l in (tmp_path / "log").read_text().split():
        now += 1 if l == "+" else -1
        most = max(most, now)
    assert most == 2 and now == 0


def test_a_helper_gets_only_the_variables_named_for_it(tmp_path):
    see, env = "echo [$MODEL_KEY][$DB_PASSWORD][${PATH:+path}]", {"MODEL_KEY": "k", "DB_PASSWORD": "secret"}
    assert run(tmp_path, see, keep=["MODEL_KEY"], **env)[0] == ["ended 0 [k][][path]"]
    assert run(tmp_path, see, all=True, **env)[0] == ["ended 0 [k][secret][path]"]


def test_no_line_is_lost(tmp_path):
    ended, heard = run(tmp_path, *["seq 1 3000"] * 3)
    assert ended == ["ended 0 " + "|".join(map(str, range(1, 3001)))] * 3 and len(heard) == 9000


def test_stopping_the_program_stops_them_all(tmp_path):
    p = start(tmp_path, *["while true; do echo x >> $$.log; sleep 0.1; done"] * 2)
    end = time.time() + 20
    while len(list(tmp_path.glob("*.log"))) < 2 and time.time() < end:
        time.sleep(0.05)
    p.send_signal(signal.SIGTERM)
    p.wait()
    time.sleep(1)
    size = lambda: [f.stat().st_size for f in tmp_path.glob("*.log")]
    before = size()
    time.sleep(0.6)
    assert len(before) == 2 and size() == before
