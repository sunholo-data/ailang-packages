"""Compare jaro.ail with RapidFuzz (the reference it was ported from).

Needs: pip install rapidfuzz==4.0.1, and ailang on PATH.
Usage: python compare_rapidfuzz.py [--pairs 4000] [--seed 1] [--engine=--evaluator]
Runs in a temporary copy of the package; exits 1 on any difference (exact float equality).
"""
import argparse
import json
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import rapidfuzz
from rapidfuzz.distance import Jaro, Jaro_py

PACKAGE = Path(__file__).resolve().parent.parent

DRIVER = """module sunholo/text_metrics/compare_driver
import std/fs (readFile)
import std/json (decode, allStrings, asArray)
import std/list (chunk, map)
import std/option (getOrElse)
import std/result (Ok, Err)
import std/string (join)
import sunholo/text_metrics/jaro (jaro)

pure func score(pair: [string]) -> string =
  match pair { a :: b :: _ => show(jaro(a, b)), _ => "bad pair" }

export func main() -> () ! {IO, FS} =
  match decode(readFile("pairs.json")) {
    Ok(j) => println(join("\\n", map(score, chunk(2, getOrElse(allStrings(getOrElse(asArray(j), [])), []))))),
    Err(e) => println("bad json: ${e}")
  }
"""

KNOWN = [
    ("", ""), ("", "a"), ("a", ""), ("a", "a"), ("a", "b"), ("a", "ab"), ("ab", "ba"),
    ("MARTHA", "MARHTA"), ("DIXON", "DICKSONX"), ("DWAYNE", "DUANE"), ("JELLYFISH", "SMELLYFISH"),
    ("CRATE", "TRACE"), ("ARNAB", "ARANB"), ("kitten", "sitting"), ("abc", "xyz"),
    ("caf\u00e9", "cafe"), ("cafe\u0301", "caf\u00e9"), ("\U0001f600\U0001f601", "\U0001f601\U0001f600"),
    ("\u65e5\u672c\u8a9e", "\u65e5\u8a9e\u672c"), ("a" * 1000, "a" * 999), ("a" * 20000, "ba"), ("ba", "a" * 20000),
    ("b" * 20000, "ab"), ("ab", "c" * 20000),
]


def make_pairs(count, rng):
    pairs = list(KNOWN)
    alphabets = ["ab", "abc", "abcd", "abcdefgh", "a\u00e9\u00df\u4e2d\U0001f600"]
    while len(pairs) < count:
        alphabet = rng.choice(alphabets)
        longest = rng.choice([3, 8, 20, 70, 150])
        a = "".join(rng.choices(alphabet, k=rng.randint(0, longest)))
        if rng.random() < 0.3:  # a shuffled or edited copy, for many transpositions
            b = list(a)
            for _ in range(rng.randint(0, 6)):
                if len(b) > 1:
                    i = rng.randrange(len(b) - 1)
                    b[i], b[i + 1] = b[i + 1], b[i]
            b = "".join(b)
        else:
            b = "".join(rng.choices(alphabet, k=rng.randint(0, longest)))
        pairs.append((a, b))
    return pairs


def run_ailang(pairs, engine):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copy(PACKAGE / "jaro.ail", root / "jaro.ail")
        # The package allows no effects; the driver in the copy reads a file and prints.
        manifest = (PACKAGE / "ailang.toml").read_text()
        (root / "ailang.toml").write_text(manifest.replace("max = []", 'max = ["IO", "FS"]'))
        (root / "compare_driver.ail").write_text(DRIVER)
        (root / "pairs.json").write_text(json.dumps([s for p in pairs for s in p], ensure_ascii=False))
        done = subprocess.run(["ailang", "run", engine, "--caps", "IO,FS", "compare_driver.ail"],
                              cwd=root, capture_output=True, text=True)
    if done.returncode != 0:
        sys.exit(f"ailang failed:\n{done.stdout}{done.stderr}")
    return done.stdout.splitlines()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, default=4000)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--engine", default="--strict-bytecode")
    args = parser.parse_args()

    pairs = make_pairs(args.pairs, random.Random(args.seed))
    lines = run_ailang(pairs, args.engine)
    if len(lines) != len(pairs):
        sys.exit(f"expected {len(pairs)} results, got {len(lines)}: {lines[:3]}")

    compiled = pure = 0
    for (a, b), line in zip(pairs, lines):
        got = float(line)
        for label, want in (("compiled", Jaro.similarity(a, b)), ("python", Jaro_py.similarity(a, b))):
            if got != want:
                compiled += label == "compiled"
                pure += label == "python"
                if compiled + pure <= 10:
                    print(f"DIFF {label}: {a[:40]!r} {b[:40]!r} ailang={got!r} rapidfuzz={want!r}")
    print(f"RapidFuzz {rapidfuzz.__version__}, {len(pairs)} pairs, engine {args.engine}: "
          f"{compiled} differences from the compiled module, {pure} from Jaro_py")
    sys.exit(1 if compiled or pure else 0)


main()
