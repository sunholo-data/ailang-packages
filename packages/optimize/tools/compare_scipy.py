"""Compare brent.ail with SciPy.

  python compare_scipy.py generate   write brent_test.ail, expected values computed by SciPy
  python compare_scipy.py compare    run brent.ail on the same cases and print the differences
"""
import json, math, os, subprocess, sys, shutil, tempfile
import scipy
from scipy.optimize import brentq, minimize_scalar

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RTOL = 4 * 2.220446049250313e-16

# name, Python function, AILANG body, a, b, tol, maxIter
ROOT = [
 ("cubic", lambda x: x*x*x - 2.0*x - 5.0, "x * x * x - 2.0 * x - 5.0", 2.0, 3.0, 1e-8, 500),
 ("cubic tight", lambda x: x*x*x - 2.0*x - 5.0, "x * x * x - 2.0 * x - 5.0", 2.0, 3.0, 1e-14, 500),
 ("sqrt 2", lambda x: x*x - 2.0, "x * x - 2.0", 0.0, 2.0, 1e-12, 500),
 ("linear", lambda x: 3.0*x - 1.0, "3.0 * x - 1.0", -10.0, 7.0, 1e-10, 500),
 ("cos x - x", lambda x: math.cos(x) - x, "cos(x) - x", 0.0, 1.0, 1e-12, 500),
 ("exp", lambda x: math.exp(x) - 10.0, "exp(x) - 10.0", -5.0, 20.0, 1e-10, 500),
 ("log", lambda x: math.log(x) + 1.0, "log(x) + 1.0", 0.001, 50.0, 1e-10, 500),
 ("sin falling", lambda x: math.sin(x), "sin(x)", 2.0, 4.0, 1e-9, 500),
 ("steep atan", lambda x: math.atan(1e6*(x - 0.3)), "atan(1000000.0 * (x - 0.3))", -1.0, 2.0, 1e-12, 500),
 ("steep polynomial", lambda x: 1e12*(x*x*x - 0.001), "1000000000000.0 * (x * x * x - 0.001)", -1.0, 4.0, 1e-13, 500),
 ("ninth power, flat", lambda x: pw9(x - 1.0), "pw9(x - 1.0)", 0.0, 3.0, 1e-8, 500),
 ("step", lambda x: -1.0 if x < 0.7 else 2.0, "if x < 0.7 then -1.0 else 2.0", 0.0, 1.0, 1e-9, 500),
 ("pole 1/x", lambda x: 1.0/(x - 0.35), "1.0 / (x - 0.35)", 0.0, 1.0, 1e-9, 500),
 ("large root", lambda x: x*x - 1e12, "x * x - 1000000000000.0", 0.0, 1e7, 1e-3, 500),
 ("tiny values", lambda x: 1e-5*(x*x*x - 0.5), "0.00001 * (x * x * x - 0.5)", -2.0, 2.0, 1e-14, 500),
 ("wide bracket", lambda x: x*x*x + x - 1.0, "x * x * x + x - 1.0", -1000.0, 1500.0, 1e-10, 500),
 ("maxIter 1", lambda x: x*x*x - 2.0*x - 5.0, "x * x * x - 2.0 * x - 5.0", 2.0, 3.0, 1e-8, 1),
 ("maxIter 4", lambda x: x*x*x + x - 1.0, "x * x * x + x - 1.0", -1000.0, 1500.0, 1e-10, 4),
]
MIN = [
 ("parabola", lambda x: (x - 2.0)*(x - 2.0) + 1.0, "(x - 2.0) * (x - 2.0) + 1.0", 0.0, 5.0, 1e-8, 500),
 ("quartic", lambda x: x*x*x*x - 3.0*x*x*x + 2.0, "x * x * x * x - 3.0 * x * x * x + 2.0", 0.0, 4.0, 1e-8, 500),
 ("cos", lambda x: math.cos(x), "cos(x)", 2.0, 5.0, 1e-8, 500),
 ("two minima", lambda x: math.sin(x) + math.sin(10.0*x/3.0), "sin(x) + sin(10.0 * x / 3.0)", 2.7, 7.5, 1e-7, 500),
 ("x log x", lambda x: x*math.log(x), "x * log(x)", 0.01, 3.0, 1e-6, 500),
 ("x log x, tol below noise", lambda x: x*math.log(x), "x * log(x)", 0.01, 3.0, 1e-9, 500),
 ("exp - 2x", lambda x: math.exp(x) - 2.0*x, "exp(x) - 2.0 * x", -3.0, 3.0, 1e-6, 500),
 ("absolute value", lambda x: abs(x - 0.7), "absFloat(x - 0.7)", -2.0, 3.0, 1e-9, 500),
 ("steep valley", lambda x: 1e8*(x - 0.123)*(x - 0.123), "100000000.0 * (x - 0.123) * (x - 0.123)", -4.0, 9.0, 1e-9, 500),
 ("flat quartic", lambda x: (x - 1.0)*(x - 1.0)*(x - 1.0)*(x - 1.0), "(x - 1.0) * (x - 1.0) * (x - 1.0) * (x - 1.0)", -1.0, 4.0, 1e-6, 500),
 ("minimum at left end", lambda x: x, "x", 1.0, 3.0, 1e-8, 500),
 ("minimum at right end", lambda x: -x*x, "0.0 - x * x", 0.0, 2.0, 1e-8, 500),
 ("constant", lambda x: 4.0, "4.0", -1.0, 1.0, 1e-6, 500),
 ("large scale", lambda x: (x - 12345.0)*(x - 12345.0), "(x - 12345.0) * (x - 12345.0)", -1e6, 1e6, 1e-4, 500),
 ("rational", lambda x: x/(1.0 + x*x), "x / (1.0 + x * x)", -5.0, 2.0, 1e-8, 500),
 ("coarse tolerance", lambda x: math.cosh(x - 0.4), "cosh(x - 0.4)", -2.0, 2.0, 1e-2, 500),
 ("maxIter 1", lambda x: (x - 2.0)*(x - 2.0) + 1.0, "(x - 2.0) * (x - 2.0) + 1.0", 0.0, 5.0, 1e-8, 1),
 ("maxIter 5", lambda x: math.sin(x) + math.sin(10.0*x/3.0), "sin(x) + sin(10.0 * x / 3.0)", 2.7, 7.5, 1e-7, 5),
]

# f(x) is flat to rounding within about 1e-8 of the minimum, and the last bit of log differs between
# Go and libm, so the two searches part there: the test checks x to 1e-7, f(x), and convergence only.
NOISE = {"x log x, tol below noise"}

def pw9(t):
    c = t*t*t
    return c*c*c

def scipy_root(f, a, b, tol, n):
    """x, f(x), iterations, converged. At the limit: the evaluated point with the smallest |f|, as the port returns."""
    seen = []
    def g(x):
        seen.append((x, f(x)))
        return seen[-1][1]
    x, r = brentq(g, a, b, xtol=tol, rtol=RTOL, maxiter=n, full_output=True, disp=False)
    if not r.converged:
        last = x
        x = min(seen, key=lambda p: abs(p[1]))[0]
        print(f"   limit reached: SciPy's last point {last!r}, best point {x!r}", file=sys.stderr)
    return x, f(x), r.iterations, r.converged

def scipy_min(f, a, b, tol, n):
    """maxiter = n + 1: SciPy counts evaluations, one more than the passes of the loop."""
    r = minimize_scalar(f, bounds=(a, b), method="bounded", options={"xatol": tol, "maxiter": n + 1})
    return float(r.x), float(r.fun), r.nfev - 1, bool(r.success)

def lit(v):
    s = format(v, ".17g") if float(format(v, ".17g")) != float(repr(v)) else repr(v)
    if "e" not in s and "." not in s: s += ".0"
    if "e" in s and "." not in s: s = s.replace("e", ".0e")
    return f"(0.0 - {s[1:]})" if s.startswith("-") else s

def cases():
    for kind, table, ref in (("brentRoot", ROOT, scipy_root), ("brentMin", MIN, scipy_min)):
        for name, f, src, a, b, tol, n in table:
            yield kind, name, f, src, a, b, tol, n, ref(f, a, b, tol, n)

def call(kind, src, a, b, tol, n):
    return f"{kind}(\\x. {src}, {lit(a)}, {lit(b)}, cfg({lit(tol)}, {n}))"

IMPORTS = """import std/math (absFloat, atan, cos, cosh, exp, log, sin, sqrt)
import ./brent (brentMin, brentRoot)
"""
HELPERS = """
pure func cfg(tol: float, maxIter: int) -> OptConfig = { defaultOptConfig() | tol: tol, maxIter: maxIter }

pure func pw9(t: float) -> float {
  let c = t * t * t
  c * c * c
}
"""
CHECK = """
pure func near(x: float, y: float, tol: float) -> bool = absFloat(x - y) <= tol

-- xtol is the allowed difference in x, ftol the allowed difference in f(x); iterations are exact.
pure func same(r: OptResult[float], x: float, fx: float, iterations: int, converged: bool, xtol: float, ftol: float) -> bool =
  near(r.x, x, xtol) && near(r.fx, fx, ftol) && r.iterations == iterations && r.converged == converged
    && r.reason == (if converged then ConvergedTol else MaxIterations)

pure func isStop(r: OptResult[float], x: float, iterations: int, reason: StopReason) -> bool =
  not r.converged && r.x == x && r.iterations == iterations && r.reason == reason

pure func isRoot(r: OptResult[float], x: float, fx: float, iterations: int) -> bool =
  r.converged && r.x == x && r.fx == fx && r.iterations == iterations && r.reason == ConvergedTol
"""
# Cases that SciPy answers differently or not at all: expected values set by this package.
SPEC = r"""
test "both: invalid config" {
  let bad = { defaultOptConfig() | tol: 0.0 }
  let r = brentRoot(\x. x - 1.0, 0.0, 3.0, bad)
  let m = brentMin(\x. x * x, -1.0, 3.0, bad)
  isStop(r, 0.0, 0, InvalidConfig) && r.fx == 0.0 && isStop(m, -1.0, 0, InvalidConfig) && m.fx == 0.0
}
test "both: maxIter 0 is an invalid config" {
  isStop(brentRoot(\x. x - 1.0, 0.0, 3.0, cfg(1.0e-8, 0)), 0.0, 0, InvalidConfig)
    && isStop(brentMin(\x. x * x, -1.0, 3.0, cfg(1.0e-8, 0)), -1.0, 0, InvalidConfig)
}
test "both: a > b, a == b and NaN are invalid brackets" {
  let c = defaultOptConfig()
  let nan = sqrt(-1.0)
  let r = brentRoot(\x. x - 1.0, 3.0, 0.0, c)
  let m = brentMin(\x. x * x, 3.0, 0.0, c)
  isStop(r, 3.0, 0, InvalidBracket) && r.fx == 0.0 && isStop(m, 3.0, 0, InvalidBracket) && m.fx == 0.0
    && isStop(brentRoot(\x. x - 1.0, 1.0, 1.0, c), 1.0, 0, InvalidBracket)
    && isStop(brentMin(\x. x * x, 1.0, 1.0, c), 1.0, 0, InvalidBracket)
    && isStop(brentRoot(\x. x - 1.0, 1.0, nan, c), 1.0, 0, InvalidBracket)
    && isStop(brentMin(\x. x * x, 1.0, nan, c), 1.0, 0, InvalidBracket)
}
test "brentMin: infinite bound is an invalid bracket (SciPy raises ValueError)" {
  isStop(brentMin(\x. x * x, 1.0, 1.0 / 0.0, defaultOptConfig()), 1.0, 0, InvalidBracket)
}
test "brentRoot: ends without opposite signs (SciPy raises ValueError)" {
  let r = brentRoot(\x. x * x + 1.0, -1.0, 2.0, defaultOptConfig())
  isStop(r, -1.0, 0, InvalidBracket) && r.fx == 2.0
}
test "brentRoot: tiny values of equal sign, where a product would underflow" {
  let r = brentRoot(\x. 1.0e-200 * (x + 2.0), -1.0, 2.0, cfg(1.0e-300, 50))
  isStop(r, -1.0, 0, InvalidBracket)
}
test "brentRoot: tiny values of opposite sign" {
  let r = brentRoot(\x. 1.0e-200 * (x - 0.75), -1.0, 2.0, cfg(1.0e-250, 200))
  r.converged && near(r.x, 0.75, 1.0e-15)
}
test "brentRoot: root at a, root at b" {
  isRoot(brentRoot(\x. x - 1.0, 1.0, 3.0, defaultOptConfig()), 1.0, 0.0, 0)
    && isRoot(brentRoot(\x. x - 3.0, 1.0, 3.0, defaultOptConfig()), 3.0, 0.0, 0)
}
test "brentRoot: |f(a)| <= tol, |f(b)| <= tol" {
  isRoot(brentRoot(\x. x, 0.25, 3.0, cfg(0.25, 9)), 0.25, 0.25, 0)
    && isRoot(brentRoot(\x. x, -3.0, 0.25, cfg(0.25, 9)), 0.25, 0.25, 0)
}
test "brentRoot: exact zero in the last allowed pass converges" {
  isRoot(brentRoot(\x. x, -1.0, 1.0, cfg(1.0e-8, 1)), 0.0, 0.0, 1)
}
test "both: NaN at the start" {
  let r = brentRoot(\x. sqrt(x), -1.0, 2.0, defaultOptConfig())
  let s = brentRoot(\x. sqrt(x) - 0.5, 0.0, 0.0 - (-1.0), defaultOptConfig())
  let m = brentMin(\x. sqrt(x), -3.0, -1.0, defaultOptConfig())
  isStop(r, -1.0, 0, NonFiniteValue) && isNaN(r.fx) && s.converged
    && not m.converged && m.iterations == 0 && m.reason == NonFiniteValue && isNaN(m.fx) && m.x > -3.0 && m.x < -1.0
}
test "brentRoot: infinite value at b" {
  let r = brentRoot(\x. if x < 2.0 then -1.0 else 1.0 / 0.0, 0.0, 2.0, defaultOptConfig())
  isStop(r, 2.0, 0, NonFiniteValue) && isInf(r.fx)
}
test "both: non-finite value in the loop" {
  let r = brentRoot(\x. if x == -1.0 then -1.0 else if x == 1.0 then 1.0 else sqrt(-1.0), -1.0, 1.0, defaultOptConfig())
  let m = brentMin(\x. if x > 1.0 then 1.0 / 0.0 else 1.0 - x, 0.0, 2.0, defaultOptConfig())
  isStop(r, 0.0, 1, NonFiniteValue) && isNaN(r.fx)
    && not m.converged && m.iterations == 1 && m.reason == NonFiniteValue && isInf(m.fx) && m.x > 1.0
}
"""

def generate():
    out = [f"-- Generated by ../compare_scipy.py; expected values printed by SciPy {scipy.__version__} (last section: this package's own error cases).\n",
           "module sunholo/optimize/brent_test\n\n",
           IMPORTS.replace("exp, log", "exp, isInf, isNaN, log"),
           "import ./config (\n  ConvergedTol, InvalidBracket, InvalidConfig, MaxIterations, NonFiniteValue,\n"
           "  OptConfig, OptResult, StopReason, defaultOptConfig\n)\n", HELPERS, CHECK, "\n"]
    for kind, name, f, src, a, b, tol, n, (x, fx, it, ok) in cases():
        xt = max(tol, 1e-15 * abs(x))
        ft = 1e-9 * max(1.0, abs(fx))
        if kind == "brentRoot":   # f may be steep: allow the change of f over the allowed change of x
            ft = max(ft, 2 * max(abs(f(x + xt) - fx), abs(f(x - xt) - fx)))
        if name in NOISE:
            out.append(f'-- iterations not compared (SciPy: {it}): log differs in the last bit, see compare_scipy.py\n'
                       f'test "{kind}: {name}" {{\n  let r = {call(kind, src, a, b, tol, n)}\n'
                       f"  r.converged && near(r.x, {lit(x)}, 1.0e-7) && near(r.fx, {lit(fx)}, 1.0e-15)\n}}\n")
            continue
        out.append(f'test "{kind}: {name}" {{\n  same({call(kind, src, a, b, tol, n)},\n'
                   f"    {lit(x)}, {lit(fx)}, {it}, {str(ok).lower()}, {lit(xt)}, {lit(ft)})\n}}\n")
    out.append(SPEC)
    with open(os.path.join(PKG, "brent_test.ail"), "w") as h:
        h.write("".join(out))

def compare():
    rows = list(cases())
    # A copy, because the package itself may not print
    tmp = tempfile.mkdtemp()
    for n in ("brent.ail", "config.ail"):
        shutil.copy(os.path.join(PKG, n), tmp)
    with open(os.path.join(tmp, "ailang.toml"), "w") as h:
        h.write('[package]\nname = "sunholo/optimize"\nversion = "0.0.1"\nedition = "1"\n\n[effects]\nmax = ["IO"]\n')
    path = os.path.join(tmp, "compare_tmp.ail")
    body = "".join(f"  out({call(k, s, a, b, t, n)})\n" for k, _, _, s, a, b, t, n, _ in rows)
    with open(path, "w") as h:
        h.write("module sunholo/optimize/compare_tmp\nimport std/io (println)\n" + IMPORTS +
                "import ./config (OptConfig, OptResult, defaultOptConfig)\n" + HELPERS +
                'func out(r: OptResult[float]) -> () ! {IO} = println("${show(r.x)} ${show(r.fx)} ${show(r.iterations)} ${show(r.converged)}")\n'
                "export func main() -> () ! {IO} {\n" + body + "}\n")
    try:
        p = subprocess.run(["ailang", "run", "--caps", "IO", path], capture_output=True, text=True, timeout=60)
    finally:
        shutil.rmtree(tmp)
    got = [l.split() for l in p.stdout.splitlines() if l.endswith((" true", " false"))]
    if len(got) != len(rows):
        sys.exit(p.stdout + p.stderr)
    print(f"{'case':34}{'x (SciPy)':>24}{'dx':>10}{'dx/tol':>9}{'f (SciPy)':>13}{'df':>10}  iterations SciPy/AILANG  converged")
    for (k, name, f, _, a, b, t, n, (x, fx, it, ok)), g in zip(rows, got):
        gx, gf = float(g[0]), float(g[1])
        flag = "" if it == int(g[2]) and ok == (g[3] == "true") else "   <-- DIFFERENT"
        print(f"{k + ' ' + name:34}{x:24.17g}{gx - x:10.1e}{abs(gx - x)/t:9.1e}{fx:13.4e}{gf - fx:10.1e}  {it:5}/{g[2]:5} {ok}/{g[3]}{flag}")

if __name__ == "__main__":
    {"generate": generate, "compare": compare}[sys.argv[1]]()
