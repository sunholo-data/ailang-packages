#!/usr/bin/env python3
"""Compare cephes.ail with SciPy (the only reference).

    python compare_scipy.py grid     print the largest differences per region
    python compare_scipy.py tests    write cephes_test.ail beside cephes.ail

Both modes run AILANG in a temporary copy of the package. `tests` writes the file
only if it passes there on the default engine, --strict-bytecode and --evaluator.
Needs SciPy (made with 1.18.1) and `ailang` on PATH, or its path in $AILANG.
"""
import math
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

import numpy as np
import scipy
from scipy import special as sp

PKG = pathlib.Path(__file__).resolve().parent.parent
AILANG = os.environ.get("AILANG", "ailang")
INF, NAN = math.inf, math.nan


def ln_erfc(z):
    """ln erfc(z) by SciPy."""
    if abs(z) <= 0.5:
        return float(np.log1p(-sp.erf(z)))
    return math.log(2.0) + float(sp.log_ndtr(-z * math.sqrt(2.0)))


FUNCS = {
    "besselJ0": lambda x: float(sp.j0(x)),
    "besselJ1": lambda x: float(sp.j1(x)),
    "lnErfc": ln_erfc,
}


def lit(v):
    """A float as an AILANG literal or expression."""
    if math.isnan(v):
        return "(0.0 / 0.0)"
    if math.isinf(v):
        return "(1.0 / 0.0)" if v > 0 else "(-1.0 / 0.0)"
    m, _, e = repr(float(v)).partition("e")
    return (m if "." in m else m + ".0") + ("e" + str(int(e)) if e else "")


def copy_package(tmp):
    for name in ("ailang.toml", "cephes.ail"):
        shutil.copy(PKG / name, tmp)


def run(args, cwd):
    return subprocess.run([AILANG, *args], cwd=cwd, capture_output=True, text=True)


# --- grid -------------------------------------------------------------------

def around(*limits):
    return [v for a in limits for v in (np.nextafter(a, -INF), a, np.nextafter(a, INF))]


def bessel_grid(zeros):
    x = np.concatenate([
        [0.0], np.geomspace(1e-300, 9e-6, 15), np.geomspace(1.1e-5, 0.1, 15),
        np.linspace(0.11, 4.99, 60), np.linspace(5.01, 9.99, 50),
        np.linspace(10.01, 100, 90), np.geomspace(101, 1e4, 60),
        np.geomspace(1.1e4, 1e8, 15), around(1e-5, 5.0, 10.0), zeros,
    ])
    return sorted(set(float(s * v) for v in x for s in (1, -1)))


def erfc_grid():
    x = np.concatenate([
        np.geomspace(1e-300, 1e-3, 25), np.linspace(0.01, 0.99, 50),
        np.linspace(1.01, 7.99, 60), np.linspace(8.01, 40, 40),
        np.geomspace(41, 9e9, 25), np.geomspace(1.1e10, 1e150, 10), [1e6],
        around(0.5, 1.0, 8.0, 1e10, 26.641747557046326),
    ])
    return sorted(set([0.0] + [float(s * v) for v in x for s in (1, -1)]))


BESSEL_REGIONS = [
    ("|x| < 1e-5", lambda x: abs(x) < 1e-5),
    ("1e-5 <= |x| <= 5", lambda x: 1e-5 <= abs(x) <= 5),
    ("5 < |x| < 10", lambda x: 5 < abs(x) < 10),
    ("10 <= |x| <= 100", lambda x: 10 <= abs(x) <= 100),
    ("100 < |x| <= 1e4", lambda x: 100 < abs(x) <= 1e4),
    ("1e4 < |x| <= 1e8", lambda x: 1e4 < abs(x)),
]
ERFC_REGIONS = [
    ("z <= -1", lambda z: z <= -1),
    ("-1 < z < -0.5", lambda z: -1 < z < -0.5),
    ("|z| <= 0.5", lambda z: abs(z) <= 0.5),
    ("|z| <= 0.001", lambda z: abs(z) <= 0.001),
    ("0.5 < z < 1", lambda z: 0.5 < z < 1),
    ("1 <= z < 8", lambda z: 1 <= z < 8),
    ("8 <= z < 1e10", lambda z: 8 <= z < 1e10),
    ("z >= 1e10", lambda z: z >= 1e10),
]


def grids():
    return {
        "besselJ0": (bessel_grid(sp.jn_zeros(0, 10)), BESSEL_REGIONS),
        "besselJ1": (bessel_grid(sp.jn_zeros(1, 10)), BESSEL_REGIONS),
        "lnErfc": (erfc_grid(), ERFC_REGIONS),
    }


def evaluate(points):
    """{function: values by AILANG}; each result is printed in full precision."""
    src = ["module sunholo/observe/grid", "import std/io (println)",
           "import sunholo/observe/cephes (besselJ0, besselJ1, lnErfc)",
           "func each(f: float -> float, xs: [float]) -> () ! {IO} =",
           "  match xs { [] => (), x :: rest => { println(show(f(x))); each(f, rest) } }",
           "export func main() -> () ! {IO} {"]
    src += [f"  each({f}, [{', '.join(map(lit, xs))}]);" for f, xs in points.items()]
    src += ["  ()", "}"]
    with tempfile.TemporaryDirectory() as tmp:
        copy_package(tmp)
        toml = pathlib.Path(tmp, "ailang.toml")  # the grid prints, so it needs IO
        toml.write_text(toml.read_text().replace("max = []", 'max = ["IO"]'))
        pathlib.Path(tmp, "grid.ail").write_text("\n".join(src) + "\n")
        r = run(["run", "--caps", "IO", "--entry", "main", "grid.ail"], tmp)
    out = []
    for line in r.stdout.split():
        try:
            out.append(float(line))
        except ValueError:
            pass
    total = sum(map(len, points.values()))
    if r.returncode or len(out) != total:
        sys.exit(f"grid run failed ({len(out)} of {total} values)\n{r.stdout[-2000:]}{r.stderr[-2000:]}")
    it = iter(out)
    return {f: [next(it) for _ in xs] for f, xs in points.items()}


def grid():
    g = grids()
    got = evaluate({f: xs for f, (xs, _) in g.items()})
    print(f"SciPy {scipy.__version__}; largest differences, each with its argument")
    for f, (xs, regions) in g.items():
        rows = [(x, y, FUNCS[f](x)) for x, y in zip(xs, got[f])]
        print(f"\n{f} ({len(xs)} points)")
        print(f"  {'region':<18}{'points':>6}  {'absolute':<34}relative")
        for name, inside in regions:
            part = [r for r in rows if inside(r[0])]
            a, ax = max((abs(y - w), x) for x, y, w in part)
            r, rx = max((0.0 if y == w else abs(y - w) / abs(w) if w else INF, x) for x, y, w in part)
            print(f"  {name:<18}{len(part):>6}  {f'{a:.2e} at {ax:.8g}':<34}{r:.2e} at {rx:.8g}")


# --- tests ------------------------------------------------------------------

HEAD = """-- Written by tools/compare_scipy.py (mode `tests`); do not edit by hand.
-- Every expected value was printed by SciPy {version}: scipy.special.j0, j1, and
-- ln 2 + log_ndtr(-z*sqrt(2)), or log1p(-erf(z)) for |z| <= 0.5.
module sunholo/observe/cephes_test

import sunholo/observe/cephes (besselJ0, besselJ1, lnErfc)

pure func near(got: float, want: float, tol: float) -> bool {{
  let d = got - want;
  d <= tol && d >= -tol
}}

-- |got - want| <= tol * |want|
pure func nearRel(got: float, want: float, tol: float) -> bool =
  near(got, want, tol * (if want < 0.0 then -want else want))

pure func isNan(x: float) -> bool = x != x
"""


def test_source():
    z0, z1 = sp.jn_zeros(0, 2), sp.jn_zeros(1, 1)
    out = [HEAD.format(version=scipy.__version__)]

    def add(name, *checks):
        out.append(f'test "{name}" {{\n  ' + " &&\n  ".join(checks) + "\n}\n")

    def ab(f, x, tol):
        return f"near({f}({lit(x)}), {lit(FUNCS[f](x))}, {tol})"

    def rel(x, tol="1.0e-13"):
        return f"nearRel(lnErfc({lit(x)}), {lit(ln_erfc(x))}, {tol})"

    for f, n, zeros in (("besselJ0", "J0", z0), ("besselJ1", "J1", z1)):
        edge = lit(FUNCS[f](0.0))
        add(f"{n}(0) = {edge}", f"{f}(0.0) == {edge}")
        add(f"{n} at +-infinity is 0", f"{f}({lit(INF)}) == 0.0", f"{f}({lit(-INF)}) == 0.0")
        add(f"{n} of NaN is NaN", f"isNan({f}({lit(NAN)}))")
        add(f"{n} below 1e-5", *(ab(f, x, "1.0e-15") for x in (1e-8, 9.9e-6)))
        add(f"{n} at 1e-5", ab(f, 1e-5, "1.0e-15"))
        add(f"{n} at 0.5, 1 and 3", *(ab(f, x, "1.0e-15") for x in (0.5, 1.0, 3.0)))
        add(f"{n} around 5", *(ab(f, x, "1.0e-15") for x in map(float, around(5.0))))
        add(f"{n}(7.5)", ab(f, 7.5, "1.0e-15"))
        add(f"{n} around 10", *(ab(f, x, "1.0e-15") for x in map(float, around(10.0))))
        add(f"{n} at 25 and 100", ab(f, 25.0, "1.0e-15"), ab(f, 100.0, "1.0e-15"))
        add(f"{n} at 1000 and 10000", ab(f, 1e3, "1.0e-12"), ab(f, 1e4, "1.0e-12"))
        add(f"{n} at its first zeros", *(ab(f, float(x), "1.0e-15") for x in zeros))
        add(f"{n} of negative arguments", *(ab(f, x, "1.0e-15") for x in (-2.0, -6.0, -30.0)))
    add("lnErfc(0) = 0", "lnErfc(0.0) == 0.0")
    add("lnErfc at +-infinity", f"lnErfc({lit(INF)}) == {lit(-INF)}",
        f"near(lnErfc({lit(-INF)}), {lit(ln_erfc(-INF))}, 1.0e-15)")
    add("lnErfc of NaN is NaN", f"isNan(lnErfc({lit(NAN)}))")
    add("lnErfc near 0 keeps relative accuracy", *(rel(x, "1.0e-15") for x in (1e-20, -1e-20, 1e-10, -1e-10, 1e-3)))
    add("lnErfc between 0 and 1", rel(0.25), rel(0.5), rel(0.9))
    add("lnErfc between -1 and 0", rel(-0.25), rel(-0.5), rel(-0.9))
    add("lnErfc around 1", *(rel(float(x)) for x in around(1.0)))
    add("lnErfc around -1", *(rel(float(x)) for x in around(-1.0)))
    add("lnErfc between 1 and 8", rel(1.5), rel(3.0), rel(6.0))
    add("lnErfc around 8", *(rel(float(x)) for x in around(8.0)))
    add("lnErfc where erfc underflows", rel(27.0), rel(40.0), rel(1e6))
    add("lnErfc around 1e10", *(rel(float(x)) for x in around(1e10)))
    add("lnErfc of large negative z", rel(-3.0), rel(-10.0), rel(-40.0))
    return "\n".join(out)


def tests():
    src = test_source()
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        copy_package(tmp)
        pathlib.Path(tmp, "cephes_test.ail").write_text(src)
        for engine in ([], ["--strict-bytecode"], ["--evaluator"]):
            r = run(["test", *engine, "--package-dir", "."], tmp)
            text = r.stdout + r.stderr
            line = next((s for s in text.splitlines() if " tests: " in s), text[-2000:])
            print(f"{' '.join(engine) or 'default':<18} {line}")
            for s in text.splitlines():
                if s.strip().startswith("✗ ") and "Failed: 0" not in s:
                    print("  " + s)
            ok = ok and r.returncode == 0
    if not ok:
        sys.exit("cephes_test.ail not written")
    (PKG / "cephes_test.ail").write_text(src)
    print(f"wrote {PKG / 'cephes_test.ail'}")


if __name__ == "__main__":
    modes = {"grid": grid, "tests": tests}
    if len(sys.argv) != 2 or sys.argv[1] not in modes:
        sys.exit(__doc__)
    modes[sys.argv[1]]()
