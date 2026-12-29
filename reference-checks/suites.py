"""toml, markdown, semver, csv, csv_stream, msgpack against published suites and maintained libraries."""
import collections, csv, datetime, html, io, itertools, json, math, os, random, re, struct, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import msgpack, semver, tomli
from markdown_it import MarkdownIt
from refcheck import CACHE, Report, run_driver


def same(a, b):
    """Equal values; NaN equals NaN and the order of keys does not matter."""
    if isinstance(a, dict) and isinstance(b, dict): return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list): return len(a) == len(b) and all(map(same, a, b))
    return type(a) is type(b) and (a == b or a != a and b != b)


R = random.Random(20261228)


# Dates are compared as values: "1987-07-05 17:45:00z" and "1987-07-05T17:45:00Z" are the same.
DATES = {"datetime": datetime.datetime.fromisoformat, "datetime-local": datetime.datetime.fromisoformat,
         "date-local": datetime.date.fromisoformat, "time-local": datetime.time.fromisoformat}


def same_tagged(got, want):
    if isinstance(want, dict) and set(want) == {"type", "value"} and isinstance(want["type"], str):
        if not isinstance(got, dict) or got.get("type") != want["type"]: return False
        if want["type"] == "float":
            a, b = float(got["value"].replace("Inf", "inf")), float(want["value"])
            return a == b or (math.isnan(a) and math.isnan(b))
        if want["type"] in DATES: return same(*(DATES[want["type"]](x["value"].upper()) for x in (got, want)))
        return got["value"] == want["value"]
    if isinstance(want, list): return isinstance(got, list) and len(got) == len(want) and all(map(same_tagged, got, want))
    return isinstance(got, dict) and got.keys() == want.keys() and all(same_tagged(got[k], want[k]) for k in want)


def toml(rep):
    base = CACHE / "toml-test/tests"
    names = (base / "files-toml-1.0.0").read_text().split()
    names = [n for n in names if n.endswith(".toml")]
    cases = [dict(op="toml", hex=(base / n).read_bytes().hex()) for n in names]
    out = run_driver("suites", cases)
    rounds = []
    for n, got in zip(names, out):
        kind, group = n.split("/")[:2]
        if kind == "valid":
            text = (base / n).with_suffix(".json").read_text()
            want = json.loads(text)
            dates = re.search(r'"type":\s*"(datetime|date|time)', text)
            rep.add("toml valid documents with dates or times: toml-test 1.0" if dates else "toml valid documents: toml-test 1.0", n, "ok" in got and same_tagged(got["ok"], want), got, json.dumps(want))
            if "ok" in got: rounds.append((n, want))
        elif group == "encoding": rep.add("toml invalid documents: not valid UTF-8", n, "err" in got, got, "refusal")
        else: rep.add("toml invalid documents: toml-test 1.0", n, "err" in got, got, "refusal")
    def plain(v):
        if isinstance(v, dict) and set(v) == {"type", "value"} and isinstance(v["type"], str):
            return {"string": str, "integer": int, "float": float, "bool": lambda x: x == "true", **DATES}[v["type"]](v["value"])
        return [plain(x) for x in v] if isinstance(v, list) else {k: plain(x) for k, x in v.items()}
    out = run_driver("suites", [dict(op="toml_round", hex=(base / n).read_bytes().hex()) for n, _ in rounds])
    for (n, want), got in zip(rounds, out):
        try: ok, back = same(tomli.loads(got["ok"]), plain(want)), got["ok"]
        except Exception as e: ok, back = False, f"{e}: {got}"
        rep.add("toml stringify output read by tomli", n, ok, back, plain(want))


class Norm(HTMLParser):
    """HTML compared as a list of tags and text; whitespace next to block tags does not count."""
    BLOCK = {"p", "pre", "blockquote", "ul", "ol", "li", "hr", "h1", "h2", "h3", "h4", "h5", "h6", "table", "thead", "tbody", "tr", "td", "th", "div"}
    def __init__(self, text):
        super().__init__(convert_charrefs=True); self.out, self.pre = [], False
        self.feed(text); self.close()
        items = []
        for i, x in enumerate(self.out):
            if x[0] == "text" and not x[2]:
                t = re.sub(r"\s+", " ", x[1])
                if i == 0 or self.out[i - 1][1] in self.BLOCK | {"br"}: t = t.lstrip()
                if i + 1 == len(self.out) or self.out[i + 1][1] in self.BLOCK | {"br"}: t = t.rstrip()
                if t: items.append(("text", t))
            else: items.append(x[:3])
        self.items = items
    def handle_starttag(self, t, a): self.out.append(("open", t, tuple(sorted(a)))); self.pre |= t == "pre"
    def handle_startendtag(self, t, a): self.out.append(("open", t, tuple(sorted(a))))
    def handle_endtag(self, t): self.out.append(("close", t, ())); self.pre &= t != "pre"
    def handle_data(self, d):
        if self.out and self.out[-1][0] == "text": self.out[-1] = ("text", self.out[-1][1] + d, self.pre)
        else: self.out.append(("text", d, self.pre))


def markdown(rep):
    spec = json.loads((CACHE / "commonmark-0.31.2.json").read_text())
    # The package lists what it supports. An example needs something else if a reference parser with the
    # unlisted rules switched off no longer gives the expected HTML, or if the HTML has a link title.
    limited = MarkdownIt("commonmark").disable(["code", "html_block", "html_inline", "reference", "lheading", "autolink", "entity"])
    out = run_driver("suites", [dict(op="md", text=x["markdown"]) for x in spec])
    table = collections.OrderedDict()
    for x, got in zip(spec, out):
        row = table.setdefault(x["section"], dict(match=0, unsupported=0, wrong=0))
        ok = Norm(got["ok"]).items == Norm(x["html"]).items
        needs = Norm(limited.render(x["markdown"])).items != Norm(x["html"]).items or " title=" in x["html"]
        kind = "match" if ok else "unsupported" if needs else "wrong"
        row[kind] += 1
        rep.add("markdown: whole CommonMark 0.31.2 spec", x["example"], ok) if ok or needs else None
        if not needs: rep.add("markdown: examples that need only documented features", f"{x['example']} {x['section']} {x['markdown']!r}", ok, got["ok"], x["html"])
        elif not ok: rep.failures.pop()
        if not ok and not needs: rep.checks["markdown: whole CommonMark 0.31.2 spec"][1] += 1
        if not needs and "</code></pre>" in x["html"]:
            rep.add("markdown: the last line of a code block keeps its newline", x["example"], ("\n</code></pre>" in x["html"]) == ("\n</code></pre>" in got["ok"]), got["ok"], x["html"])
    rep.table = table
    # Untrusted text must not produce tags or attributes outside the renderer's own set, nor script URLs.
    bits = ["<script>", "<img src=x onerror=alert(1)>", "javascript:alert(1)", "java\tscript:x", "JaVaScRiPt:x", "&#106;avascript:x", "\x01javascript:x", "data:text/html,x", "vbscript:x", "[a](", "![a](", ")", "](", "<", ">", '"', "'", "`", "```", "\n", " ", "*", "_", "|", "|-|", "x", "\\", " onload=x ", "https://e.org/", "//e.org", "&quot;", "&lt;", "# ", "- ", "> ", "\u2028", "\xa0"]
    docs = ["".join(R.choice(bits) for _ in range(R.randint(1, 14))) for _ in range(3000)]
    allowed = Norm.BLOCK | {"a", "img", "code", "em", "strong", "br"}
    for d, got in zip(docs, run_driver("suites", [dict(op="md", text=d) for d in docs])):
        bad = []
        for x in Norm(got["ok"]).out:
            if x[0] != "open": continue
            if x[1] not in allowed: bad.append(x)
            for k, v in x[2]:
                url = re.sub(r"[\x00-\x20]", "", v or "").lower()
                if k not in {"href", "src", "alt", "class", "start", "align", "style"} or k in {"href", "src"} and re.match(r"(javascript|data|vbscript|file):", url): bad.append((k, v))
        rep.add("markdown: hostile text gives no foreign tags, attributes or script URLs", repr(d), not bad, got["ok"], bad)


def semver_(rep):
    ids = ["alpha", "beta", "rc", "0", "1", "2", "10", "11", "x-y", "-", "0a", "01", "", "A", "a", "--", "1a", "é", "a_b", "99999999999999999999"]
    order = "1.0.0-alpha 1.0.0-alpha.1 1.0.0-alpha.beta 1.0.0-beta 1.0.0-beta.2 1.0.0-beta.11 1.0.0-rc.1 1.0.0 2.0.0 2.1.0 2.1.1".split()
    texts = ["1.2.3", "1.2.3----RC-SNAPSHOT.12.9.1--.12", "99999999999999999999999.999999999999999999.99999999999999999", "1.0.0-0A.is.legal", "1", "1.2", "1.2.3-", "1.2.3+", "01.1.1", "1.01.1", "1.1.01",
             "1.2.3.4", "v1.2.3", " 1.2.3", "1.2.3 ", "1.2.3\n", "-1.0.3", "+1.2.3", "1.2.3+a+b", "1.2.3-0123", "1.2.3-0123.0123", "", ".", "1..3", "1.2.3-a..b", "1.2.3+a..b", "1.2.3+01", "9223372036854775807.0.0", "9223372036854775808.0.0"]
    for _ in range(400):
        t = ".".join(str(R.choice([0, 1, 2, 9, 10, 123])) for _ in range(3))
        if R.random() < .7: t += "-" + ".".join(R.choice(ids) for _ in range(R.randint(1, 3)))
        if R.random() < .3: t += "+" + ".".join(R.choice(ids) for _ in range(R.randint(1, 2)))
        texts.append(t)
    official = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-((0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*)(\.(0|[1-9][0-9]*|[0-9]*[a-zA-Z-][0-9a-zA-Z-]*))*))?(\+([0-9a-zA-Z-]+(\.[0-9a-zA-Z-]+)*))?")
    valid = [t for t in texts if official.fullmatch(t)]
    for t, got in zip(texts, run_driver("suites", [dict(op="semver", a=t) for t in texts])):
        rep.add("semver parse: grammar of semver.org", t, got.get("ok") == t if t in valid else "err" in got, got, t if t in valid else "refusal")
    pairs = list(itertools.product(order, order)) + [(R.choice(valid), R.choice(valid)) for _ in range(1500)]
    for (a, b), got in zip(pairs, run_driver("suites", [dict(op="semver_cmp", a=a, b=b) for a, b in pairs])):
        rep.add("semver precedence: python-semver", f"{a} vs {b}", got.get("ok") == semver.Version.parse(a).compare(b), got, semver.Version.parse(a).compare(b))
    vs = ["0.0.3", "0.0.4", "0.2.3", "0.2.9", "0.3.0", "1.2.3", "1.2.4", "1.3.0", "2.0.0", "1.2.3-beta.2", "1.2.3-beta.4", "1.2.4-beta.2", "2.0.0-rc.1", "0.0.0", "1.2.3+build"]
    rs = ["^1.2.3", "^0.2.3", "^0.0.3", "~1.2.3", "~0.2.3", ">=1.2.3 <2.0.0", ">=1.2.3, <2.0.0", "1.2.3", "=1.2.3", ">1.2.3", "<=1.2.3", "*", "x", "^1.2.3 || ^0.2.0", "^1.2.3-beta.2", "~1.2.3-beta.2", ">=1.0.0-0", "<2.0.0", "^0.0.0", "~0.0.0"]
    pairs = list(itertools.product(vs, rs))
    js = "const s=require('semver');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([v,r])=>s.satisfies(v,r.replace(',',' ')))))"
    want = json.loads(subprocess.run(["node", "-e", js], cwd=CACHE / "node", input=json.dumps(pairs), capture_output=True, text=True, check=True).stdout)
    for (v, r), w, got in zip(pairs, want, run_driver("suites", [dict(op="semver_range", a=v, b=r) for v, r in pairs])):
        rep.add("semver ranges, release versions: npm semver" if "-" not in v else "semver ranges, prerelease versions: npm semver", f"{v} in {r}", got.get("ok") == w, got, w)


def csv_(rep):
    fixed = {"plain": "a,b\r\nc,d\r\n", "no final break": "a,b\r\nc,d", "LF": "a,b\nc,d\n", "quotes": '"a","b ""q"" c"\r\n', "break in quotes": '"a\r\nb",c\r\n', "comma in quotes": '"a,b",c\r\n',
             "empty fields": ",,\r\n", "quoted empty": '"",""\r\n', "spaces kept": " a , b \r\n", "only spaces": "   \r\n", "unicode": "é,日本,😀\r\n", "one quoted empty": '""\r\n', "uneven": "a\r\nb,c\r\n", "empty": "", "CR only": "a,b\rc,d\r", "BOM": "\ufeffa,b\r\n", "NUL": "a\0b,c\r\n"}
    word = lambda: "".join(R.choice(["a", "é", ",", '"', "\n", "\r\n", " ", "\t", "x", "1", "😀", "'", ";"]) for _ in range(R.randint(0, 6)))
    tables = [[[word() for _ in range(R.randint(1, 5))] for _ in range(R.randint(1, 6))] for _ in range(300)]
    def text_of(rows):
        f = io.StringIO(newline=""); csv.writer(f).writerows(rows); return f.getvalue()
    items = [("csv RFC 4180 cases: Python csv", k, t) for k, t in fixed.items()] + [("csv text from Python csv.writer", f"#{i}", text_of(t)) for i, t in enumerate(tables)]
    py = lambda t: list(csv.reader(io.StringIO(t, newline=""), strict=True))
    out = run_driver("suites", [dict(op="csv", text=t) for _, _, t in items])
    for (check, n, t), got in zip(items, out):
        want = [r for r in py(t) if r]
        rep.add(check, f"{n} {t!r}", got.get("ok") == want, got, want)
    out = run_driver("suites", [dict(op="csv_write", rows=t) for t in tables])
    for t, got in zip(tables, out):
        one = "csv stringify, a row holding one empty field" if [""] in t else "csv stringify output read by Python csv"
        rep.add(one, repr(t), py(got["ok"]) == t, got["ok"], t)
    for name, t in {"quote inside field": 'a"b,c\r\n', "text after quote": '"a"b,c\r\n', "open quote": '"a,b\r\n'}.items():
        rep.add("csv refuses malformed quotes", name, "err" in run_driver("suites", [dict(op="csv", text=t)])[0])
    with tempfile.TemporaryDirectory() as d:
        cs = []
        for i, (_, n, t) in enumerate(items):
            p = os.path.join(d, f"{i}.csv"); open(p, "w", newline="").write(t); cs.append(dict(op="csv_stream", path=p))
        out = run_driver("suites", cs)
    for (_, n, t), got in zip(items, out):
        want = [r for r in py(t) if r]
        multi = any("\n" in c or "\r" in c for r in want for c in r)
        rep.add("csv_stream, line breaks inside quotes" if multi else "csv_stream, one record per line", f"{n} {t!r}", got.get("ok") == want, got, want)


def msgpack_(rep):
    def val(d=0):
        k = R.randrange(10 if d < 4 else 7)
        if k == 0: return None
        if k == 1: return R.random() < .5
        if k in (2, 3): return R.choice([1, -1]) * R.choice([0, 1, 31, 32, 33, 127, 128, 129, 255, 256, 32767, 32768, 32769, 65535, 65536, 2**31 - 1, 2**31, 2**31 + 1, 2**32 - 1, 2**32, 2**63 - 1])
        if k == 4: return R.choice([0.0, -0.0, 0.1, 1e300, 5e-324, math.inf, -math.inf, 1.0, 123456789.125])
        if k == 5: return R.choice(["", "é", "a" * 31, "a" * 32, "a" * 255, "a" * 256, "日本" * 9])
        if k == 6: return bytes(R.choice([0, 1, 255, 256, 300]))
        if k in (7, 8): return [val(d + 1) for _ in range(R.choice([0, 1, 3, 15, 16]))]
        return {R.choice(["k", 1, "é", -5, True]) if R.random() < .3 else f"k{i}": val(d + 1) for i in range(R.choice([0, 1, 3, 15, 16]))}
    def bridge(v):
        if v is None: return ["nil"]
        if isinstance(v, bool): return ["bool", v]
        if isinstance(v, int): return ["int", str(v)]
        if isinstance(v, float): return ["float", v]
        if isinstance(v, str): return ["str", v]
        if isinstance(v, bytes): return ["bin", v.hex()]
        if isinstance(v, (list, tuple)): return ["array", [bridge(x) for x in v]]
        return ["map", [[bridge(k), bridge(w)] for k, w in (v if isinstance(v, Pairs) else v.items())]]
    class Pairs(dict):
        def __init__(self, p): self.p = p
        def __iter__(self): return iter(self.p)
    def fix(g):
        if g[0] == "float": return ["float", float(g[1].replace("Inf", "inf"))]
        if g[0] == "array": return ["array", [fix(x) for x in g[1]]]
        if g[0] == "map": return ["map", [[fix(k), fix(v)] for k, v in g[1]]]
        return g
    eq = lambda a, b: repr(a) == repr(b)
    vals = [val() for _ in range(250)] + ["x" * 65535, "x" * 65536, bytes(65535), bytes(65536), [0] * 65535, [0] * 65536, {i: 0 for i in range(65536)}]
    packed = [msgpack.packb(v) for v in vals]
    out = run_driver("suites", [dict(op=o, hex=p.hex()) for o in ("mp_decode", "mp_round") for p in packed])
    for i, (v, p) in enumerate(zip(vals, packed)):
        d, e = out[i], out[i + len(vals)]
        rep.add("msgpack decode: msgpack-python", f"#{i}", "ok" in d and eq(fix(d["ok"]), bridge(v)), str(d)[:200], str(v)[:200])
        rep.add("msgpack encode is byte-identical to msgpack-python", f"#{i}", e.get("ok") == p.hex(), str(e)[:200], p.hex()[:200])
    raws = [struct.pack(">Bf", 0xCA, x) for x in (0.1, 1.5, -0.0, math.inf)] + [bytes([0xDC, 0, 1, 1]), bytes([0xD9, 1, 97]), bytes([0xCD, 0, 1]), bytes([0xD3]) + bytes(8), bytes([0xD0, 5]), bytes([0xCF]) + b"\xff" * 8, b"\xc1", b"", b"\xa1\xff", b"\xd4\x01\x00", b"\x01\x02"]
    raws += [p[:R.randrange(len(p))] for p in packed[:250] if len(p) > 1] + [R.randbytes(R.randint(1, 12)) for _ in range(1500)]
    out = run_driver("suites", [dict(op="mp_decode", hex=p.hex()) for p in raws])
    for p, got in zip(raws, out):
        try: want = bridge(msgpack.unpackb(p, strict_map_key=False, object_pairs_hook=Pairs))
        except UnicodeDecodeError: want = "utf8"
        except Exception: want = None
        if "0x" in got.get("err", "") and "unsupported" in got["err"] or "signed 64-bit" in got.get("err", ""): continue
        if want == "utf8": rep.add("msgpack str that is not UTF-8 refused", p.hex(), "err" in got, got, "refusal"); continue
        rep.add("msgpack random, truncated and non-shortest bytes: msgpack-python", p.hex(), "err" in got if want is None else "ok" in got and (eq(fix(got["ok"]), want) or "nan" in repr(want)), got, want)


if __name__ == "__main__":
    def one(f):
        r = Report(f.__name__.strip("_")); f(r); return r
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(one, (toml, markdown, semver_, csv_, msgpack_)):
            r.extra = dict(sections=getattr(r, "table", {}))
            if r.name == "markdown":   # the spec's examples are CC BY-SA: keep their numbers, not their text
                r.failures = [{"check": f["check"], "case": "example " + str(f["case"]).split(" '")[0].split(' "')[0]} for f in r.failures if "hostile" not in f["check"]]
            print("==", r.name); r.finish(12)
            for k, v in getattr(r, "table", {}).items(): print(f"   {k:45} {v}")
