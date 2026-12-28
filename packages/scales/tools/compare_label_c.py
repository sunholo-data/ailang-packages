"""Compare nice.ail with nicenum from Label.c (Graphics Gems), compiled with cc.

Usage: python compare_label_c.py /path/to/Label.c [--count 5000] [--seed 1] [--engine=--evaluator]
Runs in a temporary folder; compares for exact equality. Exits 1 on any
difference other than these two known kinds, which are counted: the last digit of the result
for x just below a power of ten, and subnormal x (below 2.3e-308). See the comment in nice.ail.
"""
import argparse
import math
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent.parent

# Label.c needs only MAX from GraphicsGems.h (in loose_label, which is not used here).
HEADER = "#define MAX(a,b) (((a)>(b))?(a):(b))\n"

HARNESS = """#define main label_main
#include "Label.c"
#undef main
int harness_run(void) {
    double x;
    while (scanf("%lf", &x) == 1) printf("%.17g %.17g\\n", nicenum(x, 0), nicenum(x, 1));
    return 0;
}
int main(void) { return harness_run(); }
"""

DRIVER = """module sunholo/scales/compare_driver
import std/fs (readFile)
import std/list (map)
import std/option (getOrElse)
import std/string (join, stringToFloat, words)
import sunholo/scales/nice (nicenum)

pure func line(word: string) -> string {
  let x = getOrElse(stringToFloat(word), -1.0);
  "${show(nicenum(x, false))} ${show(nicenum(x, true))}"
}

export func main() -> () ! {IO, FS} =
  println(join("\\n", map(line, words(readFile("xs.txt")))))
"""


def make_xs(count, rng):
    xs = [1.5, 3.0, 7.0, 1.0, 2.0, 5.0, 5e-324, 1e-323, 1.5e-323, 2.2250738585072014e-308, 1.7976931348623157e308]
    for n in range(-323, 309):
        for m in ("1", "1.5", "2", "3", "5", "7"):
            x = float(f"{m}e{n}")
            if math.isfinite(x):
                xs += [x, math.nextafter(x, 0.0), math.nextafter(x, math.inf)]
    xs += [10.0 ** rng.uniform(-320, 308) for _ in range(count)]
    xs += [rng.uniform(0.001, 1000.0) for _ in range(count)]
    return [x for x in xs if 0.0 < x < math.inf]


def run(command, cwd, stdin=None):
    done = subprocess.run(command, cwd=cwd, input=stdin, capture_output=True, text=True)
    if done.returncode != 0:
        sys.exit(f"{command[0]} failed:\n{done.stdout}{done.stderr}")
    return done.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label_c", type=Path)
    parser.add_argument("--count", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--engine", default="--strict-bytecode")
    parser.add_argument("--show", type=int, default=15, help="differences to print")
    args = parser.parse_args()

    xs = make_xs(args.count, random.Random(args.seed))
    text = "\n".join(map(repr, xs)) + "\n"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copy(args.label_c, root / "Label.c")
        (root / "GraphicsGems.h").write_text(HEADER)
        (root / "harness.c").write_text(HARNESS)
        run(["cc", "-std=gnu89", "-w", "-o", "harness", "harness.c", "-lm"], root)
        want = run([str(root / "harness")], root, text).split()

        shutil.copy(PACKAGE / "nice.ail", root / "nice.ail")
        # The package allows no effects; the driver in the copy reads a file and prints.
        manifest = (PACKAGE / "ailang.toml").read_text()
        (root / "ailang.toml").write_text(manifest.replace("max = []", 'max = ["IO", "FS"]'))
        (root / "compare_driver.ail").write_text(DRIVER)
        (root / "xs.txt").write_text(text)
        got = run(["ailang", "run", args.engine, "--caps", "IO,FS", "compare_driver.ail"], root).split()
    if not len(want) == len(got) == 2 * len(xs):
        sys.exit(f"expected {2 * len(xs)} results, got C {len(want)}, AILANG {len(got)}: {got[:3]}")

    rounding = subnormal = other = 0
    for index, (w, g) in enumerate(zip(want, got)):
        x, w, g = xs[index // 2], float(w), float(g.replace("+Inf", "inf"))
        if w == g:
            continue
        if x < sys.float_info.min:
            kind = "subnormal"
            subnormal += 1
        elif abs(g - w) <= 2.3e-16 * w:
            kind = "rounding"
            rounding += 1
        else:
            kind = "OTHER"
            other += 1
        if rounding + subnormal + other <= args.show:
            print(f"{kind} x={x!r} round={index % 2} C={w!r} AILANG={g!r}")
    print(f"{len(xs)} values of x, both values of round, engine {args.engine}: differences: "
          f"{rounding} in the last digit, {subnormal} for subnormal x, {other} other")
    sys.exit(1 if other else 0)


main()
