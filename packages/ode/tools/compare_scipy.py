"""Compare adaptive.ail with scipy.integrate.quad.

    python compare_scipy.py            run the comparison (exit code 1 if a check fails)
    python compare_scipy.py --deep     integrals with up to about a million tested panels, on all three engines
    python compare_scipy.py --tests    print adaptive_test.ail, expected values from SciPy

Runs from any folder. The AILANG driver is written to a temporary copy of the package.
Function evaluations are counted in the AILANG code itself: every integrand
writes its argument to the Debug log.
"""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from scipy.integrate import quad

PKG = Path(__file__).resolve().parent.parent
PI = math.pi

# name, AILANG integrand, Python integrand, a, b, tolerance, maxDepth, break points for quad, closed form
CASES = [
    ("exponential", "exp(x)", math.exp, 0.0, 1.0, 1e-10, 30, None, math.expm1(1)),
    ("half sine wave", "sin(x)", math.sin, 0.0, PI, 1e-12, 30, None, 2.0),
    ("gaussian", "exp(0.0 - x * x)", lambda x: math.exp(-x * x), -5.0, 5.0, 1e-12, 30, None,
     math.sqrt(PI) * math.erf(5)),
    ("logarithm", "log(x)", math.log, 0.001, 1.0, 1e-10, 30, None, -1 - 0.001 * math.log(0.001) + 0.001),
    ("16 oscillations", "cos(50.0 * x)", lambda x: math.cos(50 * x), 0.0, 2.0, 1e-9, 30, None, math.sin(100) / 50),
    ("growing oscillation", "x * sin(30.0 * x)", lambda x: x * math.sin(30 * x), 0.0, 3.0, 1e-4, 30, None,
     math.sin(90) / 900 - 3 * math.cos(90) / 30),
    ("peak at the centre", "1.0 / (x * x + 0.0001)", lambda x: 1 / (x * x + 0.0001), -1.0, 1.0, 1e-8, 40, [0.0],
     200 * math.atan(100)),
    ("sharp peak at 0.3", "1.0 / ((x - 0.3) * (x - 0.3) + 0.000001)",
     lambda x: 1 / ((x - 0.3) * (x - 0.3) + 0.000001), 0.0, 1.0, 1e-6, 40, [0.3],
     1000 * (math.atan(700) + math.atan(300))),
    ("kink at 0.3", "absFloat(x - 0.3)", lambda x: abs(x - 0.3), 0.0, 1.0, 1e-10, 50, [0.3], 0.29),
    ("square root", "sqrt(x)", math.sqrt, 0.0, 1.0, 1e-8, 50, None, 2 / 3),
    ("reversed interval", "exp(x)", math.exp, 2.0, 0.0, 1e-8, 30, None, -math.expm1(2)),
    ("cubic", "x * x * x - 2.0 * x * x + 3.0", lambda x: x * x * x - 2 * x * x + 3, -1.0, 3.0, 1e-12, 0, None, 40 / 3),
    ("long interval", "1.0 / (1.0 + x * x)", lambda x: 1 / (1 + x * x), -1000.0, 1000.0, 1e-8, 40, [0.0],
     2 * math.atan(1000)),
    ("long decay", "exp(0.0 - x / 10.0)", lambda x: math.exp(-x / 10), 0.0, 1000.0, 1e-6, 40, None,
     -10 * math.expm1(-100)),
    ("rational, 1e-4", "1.0 / (1.0 + x)", lambda x: 1 / (1 + x), 0.0, 4.0, 1e-4, 20, None, math.log(5)),
    ("rational, 1e-12", "1.0 / (1.0 + x)", lambda x: 1 / (1 + x), 0.0, 4.0, 1e-12, 30, None, math.log(5)),
]

# name, integrand, a, b, tolerance, maxDepth, expected constructor
ERRORS = [
    ("infinite at the left end", "1.0 / x", 0.0, 1.0, 1e-6, 30, "NotFinite"),
    ("infinite at the right end", "1.0 / (1.0 - x)", 0.0, 1.0, 1e-6, 30, "NotFinite"),
    ("infinite at the centre", "1.0 / absFloat(x)", -1.0, 1.0, 1e-6, 30, "NotFinite"),
    ("infinite at the first new point", "1.0 / absFloat(x - 0.25)", 0.0, 1.0, 1e-6, 30, "NotFinite"),
    ("infinite at a later point", "1.0 / absFloat(x - 0.6875)", 0.0, 1.0, 1e-6, 30, "NotFinite"),
    ("NaN, reversed interval", "sqrt(x)", 1.0, -1.0, 1e-6, 30, "NotFinite"),
    ("one panel overflows", "1.0e308", 0.0, 4.0, 1e-6, 30, "NotFinite"),
    # 0 at the first three points, so that every panel is finite and only the running total overflows
    ("only the total overflows", "if x == 0.0 || x == 4.0 || x == 8.0 then 0.0 else 2.9e307", 0.0, 8.0, 9e306, 60,
     "NotFinite"),
    ("interval width overflows", "1.0", -1.5e308, 1.5e308, 1e-6, 30, "NotFinite"),
    ("maxDepth 0", "exp(x)", 0.0, 1.0, 1e-10, 0, "DepthReached"),
    ("maxDepth too small", "cos(50.0 * x)", 0.0, 2.0, 1e-9, 5, "DepthReached"),
    ("reversed, maxDepth too small", "exp(x)", 1.0, 0.0, 1e-10, 1, "DepthReached"),
    ("jump, limited by maxDepth", "if x < 0.3 then 0.0 else 1.0", 0.0, 1.0, 1e-6, 30, "DepthReached"),
    ("jump, limited by float spacing", "if x < 0.3 then 0.0 else 1.0", 0.0, 1.0, 1e-6, 100000, "DepthReached"),
    ("tolerance below rounding", "1000000000.0 * exp(x)", 0.0, 1.0, 1e-12, 60, "DepthReached"),
    ("neighbouring floats", "1.0", 1.0, 1.0000000000000002, 1e-6, 30, "DepthReached"),
    ("neighbouring floats, infinite", "1.0 / (x - 1.0)", 1.0, 1.0000000000000002, 1e-6, 30, "NotFinite"),
]

# as CASES: many panels, many panels, many halvings on the way to the left end
DEEP = [
    ("deep oscillation", "sin(x)", math.sin, 0.0, 1000.0, 1e-9, 60, list(range(10, 1000, 10)), 2 * math.sin(500) ** 2),
    ("deeper oscillation", "sin(x)", math.sin, 0.0, 1000.0, 1e-12, 60, list(range(10, 1000, 10)),
     2 * math.sin(500) ** 2),
    ("about 1000 halvings", "log(x)", math.log, 1e-300, 1.0, 1e-10, 2000, None, -1.0),
]

# Known limits: Ok although the error is above the tolerance. In the first two the samples show nothing to refine;
# in the last the tolerance is below the rounding error of the sum.
BLIND = [
    ("sin(4 pi x)^2 on [0, 1]", "sin(12.566370614359172 * x) * sin(12.566370614359172 * x)", 0.0, 1.0, 1e-6, 30, 0.5),
    ("narrow gaussian in a long interval", "exp(0.0 - (x - 333.3) * (x - 333.3))", -1000.0, 1000.0, 1e-6, 40, math.sqrt(PI)),
    ("1e6 exp(x) on [0, 1], tolerance 1e-12", "1000000.0 * exp(x)", 0.0, 1.0, 1e-12, 60, 1e6 * math.expm1(1)),
]

IMPORTS = """import std/math (absFloat, cos, exp, log, sin, sqrt)
import std/result (Result, Ok, Err)
"""


def literal(value):
    text = repr(float(value))
    mantissa, mark, power = text.partition("e")
    return mantissa + ("" if "." in mantissa else ".0") + mark + power.replace("+", "")


def call(body, a, b, tol, depth):
    return f"integrate(\\x. {body}, {literal(a)}, {literal(b)}, {literal(tol)}, {depth})"


def scipy_value(case):
    _, _, f, a, b, _, _, points, _ = case
    # quad takes break points only as an extra list; the interval is split there instead
    cuts = [a] + [p for p in points or []] + [b]
    parts = [quad(f, p, q, epsabs=1e-13, epsrel=1e-13, limit=2000)[:2] for p, q in zip(cuts, cuts[1:])]
    return math.fsum(v for v, _ in parts), math.fsum(e for _, e in parts)


def run_ailang(rows, count=True, engine=()):
    """rows: (body, a, b, tol, depth). Returns the output (one result a line) and the log of sample points."""
    source = ["module sunholo/ode/driver", "", IMPORTS + "import std/debug as Debug",
              "import sunholo/ode/adaptive (integrate, AdaptiveError, NotFinite, DepthReached)", "",
              "func seen(x: float, y: float) -> float {", "  Debug.log(show(x))", "  y", "}", "",
              "func line(r: Result[float, AdaptiveError]) -> string = match r {",
              "  Ok(v) => show(v),", "  Err(NotFinite) => \"NotFinite\",", "  Err(DepthReached) => \"DepthReached\"", "}", "",
              "export func main() -> () ! {IO} {"]
    for body, a, b, tol, depth in rows:
        source.append("  Debug.log(\"case\")")
        source.append(f"  println(line({call(f'seen(x, {body})' if count else body, a, b, tol, depth)}))")
    source.append("}")
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder) / "pkg"
        shutil.copytree(PKG, work, ignore=shutil.ignore_patterns("*_test.ail", ".*"))
        manifest = work / "ailang.toml"  # the copy may print, the package itself has no effects
        manifest.write_text(manifest.read_text().replace("max = []", 'max = ["IO"]'))
        (work / "driver.ail").write_text("\n".join(source) + "\n")
        done = subprocess.run(["ailang", "run", *engine, "--caps", "IO", "--debug", "--entry", "main", "driver.ail"],
                              cwd=work, capture_output=True, text=True, env={**os.environ, "AILANG_NO_TRACE": "1"})
    if done.returncode:
        sys.exit(done.stdout[-3000:] + done.stderr[-3000:])
    return done.stdout, done.stderr


def panels_needed(f, a, b, tol, depth):
    """How many panels the rule in SPEC.md must test, counted level by level straight from its definition."""
    low, high = min(a, b), max(a, b)
    rule = lambda p, q: (q - p) / 6 * (f(p) + 4 * f(p + (q - p) / 2) + f(q))
    level, tested = [(low, high)], 0
    for halvings in range(depth + 1):
        tested += len(level)
        waiting = []
        for p, q in level:
            m = p + (q - p) / 2
            if abs(rule(p, m) + rule(m, q) - rule(p, q)) > 15 * tol / 2**halvings:
                waiting += [(p, m), (m, q)]
        level = waiting
    return tested


def compare():
    out, log = run_ailang([(c[1], *c[3:7]) for c in CASES] + [e[1:6] for e in ERRORS] + [b[1:6] for b in BLIND])
    results = out.split()
    samples = [block.split() for block in log.split("case\n")[1:]]
    assert len(results) == len(samples) == len(CASES) + len(ERRORS) + len(BLIND)
    failures = 0

    print(f"{'integral':<21}{'tolerance':>10}{'AILANG':>24}{'SciPy quad':>24}{'error':>10}{'/tol':>9}"
          f"{'quad-exact':>11}{'values':>8}{'panels':>8}")
    for case, text, points in zip(CASES, results, samples):
        name, _, f, a, b, tol, depth, _, exact = case
        reference, _ = scipy_value(case)
        value = float(text)
        error = abs(value - reference)
        tested = panels_needed(f, a, b, tol, depth)
        good = error <= tol and len(points) == 3 + 2 * tested and len(set(points)) == len(points)
        failures += not good
        print(f"{name:<21}{tol:>10.0e}{value:>24.16g}{reference:>24.16g}{error:>10.1e}{error / tol:>9.1e}"
              f"{reference - exact:>11.1e}{len(points):>8}{tested:>8}{'' if good else '  FAILED'}")
    print("values = 3 for the interval + 2 for every tested panel, none computed twice\n")

    for (name, *_, expected), text, points in zip(ERRORS, results[len(CASES):], samples[len(CASES):]):
        good = text == expected
        failures += not good
        print(f"{name:<32}{text:<14}{len(points):>7} values{'' if good else '  FAILED, expected ' + expected}")

    print("\nknown limits (accepted, but wrong; not counted as failures)")
    start = len(CASES) + len(ERRORS)
    for (name, *_, exact), text, points in zip(BLIND, results[start:], samples[start:]):
        print(f"{name:<38} {float(text):<24.17g} error {abs(float(text) - exact):.1e}, {len(points)} values")
    print(f"\n{failures} failures")
    return failures


def deep():
    failures = 0
    for case in DEEP:
        name, body, f, a, b, tol, depth, _, exact = case
        tested = panels_needed(f, a, b, tol, depth)
        for engine in ((), ("--strict-bytecode",), ("--evaluator",)):
            began = time.monotonic()
            text = run_ailang([(body, a, b, tol, depth)], count=False, engine=engine)[0].strip()
            seconds = time.monotonic() - began
            error = abs(float(text) - exact) if text[-1].isdigit() else math.inf
            failures += error > tol
            print(f"{name:<20}{tol:>7.0e}{tested:>9} panels  {' '.join(engine) or 'default':<18}{text:<24}"
                  f"error {error:.1e}{seconds:>7.1f} s{'  FAILED' if error > tol else ''}")
    return failures


def print_tests():
    lines = ["module sunholo/ode/adaptive_test", "",
             "-- Expected values printed by compare_scipy.py --tests (scipy.integrate.quad).", "", IMPORTS +
             "import sunholo/ode/adaptive (integrate, AdaptiveError, NotFinite, DepthReached)", "",
             "pure func near(r: Result[float, AdaptiveError], expected: float, tol: float) -> bool = match r {",
             "  Ok(value) => absFloat(value - expected) <= tol,", "  Err(_) => false", "}", "",
             "pure func fails(r: Result[float, AdaptiveError], reason: AdaptiveError) -> bool = match r {",
             "  Ok(_) => false,", "  Err(found) => found == reason", "}"]
    for case in CASES:
        name, body, _, a, b, tol, depth, _, _ = case
        value = literal(scipy_value(case)[0])
        lines += ["", f'test "{name}" {{', f"  near({call(body, a, b, tol, depth)}, {value}, {literal(tol)})", "}"]
    for name, body, a, b, tol, depth, expected in ERRORS:
        lines += ["", f'test "{name}" {{', f"  fails({call(body, a, b, tol, depth)}, {expected})", "}"]
    lines += ["", 'test "reversing the interval only changes the sign" {',
              "  match (integrate(\\x. exp(x), 0.0, 2.0, 0.00000001, 30), integrate(\\x. exp(x), 2.0, 0.0, 0.00000001, 30)) {",
              "    (Ok(there), Ok(back)) => there == 0.0 - back,", "    _ => false", "  }", "}"]
    print("\n".join(lines))


if __name__ == "__main__":
    if sys.argv[1:] == ["--tests"]:
        print_tests()
    elif sys.argv[1:] == ["--deep"]:
        sys.exit(1 if deep() else 0)
    else:
        sys.exit(1 if compare() else 0)
