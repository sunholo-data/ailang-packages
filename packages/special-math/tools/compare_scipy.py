"""Compare sunholo/special_math/incomplete and sunholo/hypothesis/kolmogorov with SciPy.

    python compare_scipy.py grid    evaluate a grid, print the largest relative difference per region
    python compare_scipy.py tests   write incomplete_test.ail and ../hypothesis/kolmogorov_test.ail

Regions repeat the branch conditions of igam.h, incbet.h and kolmogorov.h. Needs scipy.
"""
import math, os, shutil, subprocess, sys, tempfile
import scipy
from scipy import special as sc

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HYP = os.path.join(os.path.dirname(PKG), "hypothesis")
INF, NAN = math.inf, math.nan
FN = {"incGammaP": sc.gammainc, "incGammaQ": sc.gammaincc, "incBeta": sc.betainc, "kolmogorovSf": sc.kolmogorov}


def lit(v):
    if math.isnan(v): return "0.0 / 0.0"
    if math.isinf(v): return "1.0 / 0.0" if v > 0 else "-1.0 / 0.0"
    s = repr(float(v))
    return s if "." in s or "e" not in s else s.replace("e", ".0e")


# ---- regions (as in the sources)
def asym(a, x):
    d = abs(x - a) / a
    return (20 < a < 200 and d < 0.3) or (a > 200 and d < 4.5 / math.sqrt(a))

def region_q(a, x):
    if asym(a, x): return "asymptotic_series"
    if x > 1.1: return "1-igam_series" if x < a else "igamc_continued_fraction"
    if x <= 0.5: return "1-igam_series" if -0.4 / math.log(x) < a else "igamc_series"
    return "1-igam_series" if x * 1.1 < a else "igamc_series"

def region_p(a, x):
    if asym(a, x): return "asymptotic_series"
    if x > 1 and x > a: return "1-igamc"
    return "igam_series"

def region_b(a, b, x):
    if b * x <= 1 and x <= 0.95: return "pseries"
    w, flag, pre = 1 - x, x > a / (a + b), ""
    if flag: a, b, x, pre = b, a, w, "1-"
    if flag and b * x <= 1 and x <= 0.95: return pre + "pseries"
    lg = "" if a + b < 171.624376956302725 else " (logs)"
    return pre + ("incbcf" if x * (a + b - 2) - (a - 1) < 0 else "incbd") + lg

def region_k(x):
    return "x <= 0.0406" if x <= 0.040611972203751713 else "small x" if x <= 0.82 else "large x"

REGION = {"incGammaP": region_p, "incGammaQ": region_q, "incBeta": region_b, "kolmogorovSf": region_k}


# ---- grid
def grid():
    g = []
    for a in [1e-3, 0.01, 0.1, 0.5, 1.0, 1.5, 3.0, 10.0, 19.5, 20.5, 35.0, 60.0, 99.5, 150.0, 199.0, 200.0, 201.0, 500.0, 2000.0, 1e4]:
        xs = {a * r for r in (0.05, 0.3, 0.65, 0.75, 0.95, 0.999, 1.0, 1.001, 1.05, 1.25, 1.35, 2.0, 4.0)}
        xs |= {a + k * math.sqrt(a) for k in (-6, -4.4, -2, 0.5, 2, 4.4, 6, 12, 25)}
        if a <= 20.5: xs |= {1e-10, 1e-3, 0.05, 0.3, 0.5, 0.7, 1.05, 1.2, 5.0, 40.0, 300.0}
        for x in sorted(x for x in xs if x > 0):
            g += [("incGammaP", (a, x)), ("incGammaQ", (a, x))]
    ab = [(0.01, 0.01), (0.5, 0.5), (0.5, 5.0), (1.0, 1.0), (2.0, 3.0), (5.0, 0.5), (10.0, 20.0), (30.0, 0.1), (50.0, 50.0),
          (80.0, 90.0), (100.0, 100.0), (100.0, 5.0), (3.0, 400.0), (1000.0, 1000.0), (2000.0, 0.7), (1e4, 1e4), (1e4, 3.0),
          (0.5, 1e4), (3000.0, 1e4)]
    for a, b in ab:
        m = a / (a + b); s = math.sqrt(a * b / ((a + b) ** 2 * (a + b + 1)))
        xs = {1e-8, 0.01, 0.2, 0.5, 0.8, 0.95, 0.96, 0.999, m}
        xs |= {m + k * s for k in (-20, -8, -4, -2, -0.5, 0.5, 2, 4, 8, 20)}
        g += [("incBeta", (a, b, x)) for x in sorted(xs) if 0 < x < 1]
    # small b and x close to 1, where the 300 iterations of the source are too few
    g += [("incBeta", c) for c in [(33.27246802623847, 3.864480692469579e-06, 0.99993291573115), (4723.288414896084, 1.6948621027197256e-06, 0.9999995309309538),
                                   (1e4, 0.001, 0.99999), (1e4, 0.1, 0.99999), (27.785353548746745, 0.0012057036025541357, 0.9995213677515715)]]
    g += [("kolmogorovSf", (x,)) for x in [0.01, 0.0406, 0.0407, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.82,
                                          0.8200001, 0.9, 1.0, 1.36, 1.5, 2.0, 3.0, 5.0, 8.0, 12.0, 15.0, 18.0, 19.2]]
    return g

EDGE = [(f, c) for f in ("incGammaP", "incGammaQ") for c in
        [(NAN, 1.0), (1.0, NAN), (0.0, 1.0), (0.0, 0.0), (-1.0, 1.0), (1.0, -1.0), (2.0, 0.0), (2.0, INF), (INF, 2.0), (INF, 0.0), (INF, INF), (1.0, -INF)]]
EDGE += [("incBeta", c) for c in [(NAN, 1.0, 0.5), (1.0, NAN, 0.5), (1.0, 1.0, NAN), (INF, 1.0, 0.5), (1.0, INF, 0.5), (0.0, 1.0, 0.5),
        (1.0, 0.0, 0.5), (-1.0, 1.0, 0.5), (2.0, 3.0, -0.1), (2.0, 3.0, 1.1), (2.0, 3.0, 0.0), (2.0, 3.0, 1.0)]]
EDGE += [("kolmogorovSf", (x,)) for x in (NAN, -1.0, 0.0, INF, -INF)]

def expected_edge(f, c):
    """The edge values this package promises (SciPy differs for a = 0 and for infinite beta parameters)."""
    if any(math.isnan(v) for v in c): return NAN
    if f == "kolmogorovSf": return 1.0 if c[0] <= 0 else 0.0
    if f == "incBeta":
        a, b, x = c
        return NAN if not (0 < a < INF and 0 < b < INF and 0 <= x <= 1) else x
    a, x = c
    if a <= 0 or x < 0 or (a == INF and x == INF): return NAN
    p = 0.0 if a == INF or x == 0 else 1.0
    return p if f == "incGammaP" else 1 - p


def ailang(cases):
    """Evaluate all cases in one AILANG program; show() prints the shortest text that reads back exactly."""
    out = ["module sunholo/compare/grid", "import std/io (println)",
           "import pkg/sunholo/special_math/incomplete (incGammaP, incGammaQ, incBeta)",
           "import pkg/sunholo/hypothesis/kolmogorov (kolmogorovSf)", "export func main() -> () ! {IO} {"]
    out += [f"  println(show({f}({', '.join(map(lit, c))})))" for f, c in cases]
    out += ["}"]
    d = tempfile.mkdtemp()   # a package of its own, because the two packages may not print
    open(os.path.join(d, "ailang.toml"), "w").write(
        '[package]\nname = "sunholo/compare"\nversion = "0.0.1"\nedition = "1"\n\n[dependencies]\n'
        f'"sunholo/special_math" = {{ path = "{PKG}" }}\n"sunholo/hypothesis" = {{ path = "{HYP}" }}\n\n[effects]\nmax = ["IO"]\n')
    open(os.path.join(d, "grid.ail"), "w").write("\n".join(out) + "\n")
    subprocess.run(["ailang", "lock"], cwd=d, check=True, capture_output=True)
    r = subprocess.run(["ailang", "run", "--verify-contracts", "--caps", "IO", "grid.ail"], cwd=d, capture_output=True, text=True, timeout=100)
    shutil.rmtree(d)
    v = [float(l.replace("Inf", "inf")) for l in r.stdout.split()]
    assert len(v) == len(cases), (len(v), len(cases), r.stdout[-300:], r.stderr[-2000:])
    return v


def run_grid():
    cases = grid()
    got = ailang(cases + EDGE)
    bad = [(f, c, g, expected_edge(f, c)) for (f, c), g in zip(EDGE, got[len(cases):])
           if not (g == expected_edge(f, c) or (math.isnan(g) and math.isnan(expected_edge(f, c))))]
    print(f"SciPy {scipy.__version__}: {len(cases)} grid points, {len(EDGE)} edge values, edge mismatches: {bad}")
    rows, beyond = {}, []
    for (f, c), g in zip(cases, got):
        s = float(FN[f](*c))
        size = "to 100" if max(c[:-1] or (0,)) <= 100 else "to 1e4"
        if s < 1e-300:
            assert g < 1e-299
            continue
        diff = abs(g - s) / s
        rows.setdefault((f, REGION[f](*c), size), []).append((diff, c))
        if diff > (1e-12 if size == "to 100" else 1e-9): beyond.append((f, c, g, s))
    for k in sorted(rows):
        print(f"{k[0]:13} {k[1]:26} {k[2]:7} {len(rows[k]):4} {max(rows[k])[0]:9.1e}  {max(rows[k])[1]}")
    print(len(beyond), "points beyond 1e-12 (parameters to 100) or 1e-9 (to 1e4)", beyond)


# ---- native tests
def tests():
    G = [(0.01, 1e-3), (0.5, 0.05), (0.5, 0.7), (1.0, 1.0), (3.0, 1.0), (3.0, 20.0), (10.0, 0.5), (19.5, 25.0), (35.0, 30.0), (60.0, 60.0),
         (99.5, 140.0), (100.0, 20.0), (200.0, 210.0), (500.0, 350.0), (1e4, 9900.0), (1e4, 1.05e4)]
    B = [(0.01, 0.01, 0.2), (0.5, 0.5, 0.01), (0.5, 5.0, 0.8), (1.0, 1.0, 0.3), (2.0, 3.0, 0.4), (5.0, 0.5, 0.96), (10.0, 20.0, 0.1), (10.0, 20.0, 0.36),
         (30.0, 0.1, 0.9), (50.0, 50.0, 0.3), (80.0, 90.0, 0.6), (100.0, 100.0, 0.5), (3.0, 400.0, 0.002), (3.0, 400.0, 0.05), (1000.0, 1000.0, 0.45), (1e4, 1e4, 0.49), (1e4, 3.0, 0.9995), (0.5, 1e4, 1e-4), (33.27246802623847, 3.864480692469579e-06, 0.99993291573115)]
    K = [0.0406, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.82, 0.8200001, 0.9, 1.0, 1.2238478702170825, 1.36, 1.5, 1.6276, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 10.0, 12.0, 14.0, 15.0, 16.0, 17.0, 18.0, 19.0, 0.05]
    head = ("-- Written by compare_scipy.py: expected values printed by SciPy " + scipy.__version__ +
            " (scipy.special.{}).\n-- Edge values are those of the documentation of the module.\nmodule {}\n\nimport std/math (absFloat, isNaN)\nimport {} ({})\n\n"
            "pure func close(got: float, want: float, rel: float) -> bool = absFloat(got - want) <= rel * absFloat(want)\n\n")
    def block(f, c):
        name = f"{f}({', '.join('NaN' if math.isnan(v) else 'inf' if v == INF else '-inf' if v == -INF else repr(v) for v in c)})"
        call = f"{f}({', '.join(map(lit, c))})"
        if (f, c) in EDGE_SET:
            e = expected_edge(f, c)
            return f'test "{name} edge" {{ {"isNaN(" + call + ")" if math.isnan(e) else call + " == " + lit(e)} }}\n'
        tol = "1.0e-12" if max(c[:-1] or (0,)) <= 100 else "1.0e-9"
        return f'test "{name}" {{ close({call}, {lit(FN[f](*c))}, {tol}) }}\n'
    global EDGE_SET
    EDGE_SET = {id_ for id_ in EDGE}
    ge = [(f, c) for f, c in EDGE if f != "kolmogorovSf"]
    inc = [(f, c) for c in G for f in ("incGammaP", "incGammaQ")] + [("incBeta", c) for c in B] + ge
    ko = [("kolmogorovSf", (x,)) for x in K] + [e for e in EDGE if e[0] == "kolmogorovSf"]
    open(os.path.join(PKG, "incomplete_test.ail"), "w").write(
        head.format("gammainc, gammaincc, betainc", "sunholo/special_math/incomplete_test", "sunholo/special_math/incomplete", "incBeta, incGammaP, incGammaQ") + "".join(block(*t) for t in inc))
    open(os.path.join(HYP, "kolmogorov_test.ail"), "w").write(
        head.format("kolmogorov", "sunholo/hypothesis/kolmogorov_test", "sunholo/hypothesis/kolmogorov", "kolmogorovSf") + "".join(block(*t) for t in ko))
    print(len(inc), len(ko), "tests written")


if __name__ == "__main__":
    {"grid": run_grid, "tests": tests}[sys.argv[1]]()
