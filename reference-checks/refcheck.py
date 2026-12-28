"""Shared plumbing: run an AILANG driver on JSON cases, tally the outcome per check."""
import json, os, pathlib, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent
CACHE = ROOT / ".cache"
RESULTS = ROOT / "results"


def run_driver(name, cases, timeout=90):
    """Send cases to drivers/<name>.ail; return one result per case, in order."""
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = pathlib.Path(tmp, "in.json"), pathlib.Path(tmp, "out.json")
        src.write_text(json.dumps(cases))
        p = subprocess.run(
            ["ailang", "run", "--caps", "IO,FS,Env", "--entry", "main", f"drivers/{name}.ail", "--", str(src), str(dst)],
            cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        if p.returncode or not dst.exists():
            raise RuntimeError(f"{name}: exit {p.returncode}\n{p.stdout[-1500:]}\n{p.stderr[-3000:]}")
        out = json.loads(dst.read_text())
    if not isinstance(out, list) or len(out) != len(cases):
        raise RuntimeError(f"{name}: {len(cases)} cases but answer was {str(out)[:300]}")
    return out


def versions():
    lock = json.loads((ROOT / "ailang.lock").read_text())
    return {p["name"]: p["version"] for p in lock["packages"]}


def per_check(failures, most=12):
    """Keep the first few examples of each check: the counts are complete, the files stay small."""
    seen = {}
    return [f for f in failures if seen.setdefault(f["check"], []).append(1) or len(seen[f["check"]]) <= most]


class Report:
    """Collects (check, case, ok, detail) and writes results/<name>.json."""

    def __init__(self, name):
        self.name, self.checks, self.failures = name, {}, []

    def add(self, check, case, ok, got=None, want=None):
        c = self.checks.setdefault(check, [0, 0])
        c[0 if ok else 1] += 1
        if not ok:
            self.failures.append({"check": check, "case": case, "got": str(got)[:300], "want": str(want)[:300]})

    def finish(self, show=40):
        RESULTS.mkdir(exist_ok=True)
        for k, (a, b) in self.checks.items():
            print(f"{'ok  ' if not b else 'DIFF'} {k}: {a}/{a + b}")
        for f in self.failures[:show]:
            print("   -", json.dumps(f, ensure_ascii=False))
        data = {"checks": {k: {"agree": a, "differ": b} for k, (a, b) in self.checks.items()}, "differences": per_check(self.failures), **{k: v for k, v in getattr(self, "extra", {}).items() if v}}
        (RESULTS / f"{self.name}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
