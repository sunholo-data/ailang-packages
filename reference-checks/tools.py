"""cron, timezone, uri, text_metrics, css_select, diff, raster, graph_algo against maintained Python libraries."""
import datetime as dt, difflib, io, json, math, random, subprocess, sys, tempfile, pathlib, zlib, zoneinfo, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import bs4, croniter, networkx as nx, numpy as np, soupsieve
from PIL import Image
from rapidfuzz.distance import DamerauLevenshtein, Hamming, Jaro, JaroWinkler, Levenshtein, OSA
from refcheck import Report, run_driver

R = random.Random(20261228)
UTC = dt.timezone.utc
ms = lambda d: int(d.timestamp() * 1000)
g17 = lambda v: float(v.replace("Inf", "inf")) if isinstance(v, str) else math.nan if v is None else float(v)


class Tools(Report):
    def __init__(self, name): super().__init__(name); self.q = []
    def case(self, check, case, want, **c): self.q.append((check, case, want, c))
    def go(self):
        k = max(1, min(4, len(self.q) // 50)); out = [None] * len(self.q)
        with ThreadPoolExecutor(k) as ex:
            for i, p in enumerate(ex.map(lambda i: run_driver("tools", [q[3] for q in self.q[i::k]]), range(k))): out[i::k] = p
        for (check, case, want, _), g in zip(self.q, out):
            v = g.get("ok")
            self.add(check, case, want(v, g) if callable(want) else v == want, g.get("ok", g.get("err")), "see check" if callable(want) else want)
        self.q = []; return self


def cron():
    r = Tools("cron")
    def field(lo, hi):
        k = R.random()
        if k < .4: return "*"
        if k < .55: return f"*/{R.randint(2, max(2, (hi - lo) // 2))}"
        if k < .7: a = R.randint(lo, hi - 1); return f"{a}-{R.randint(a + 1, hi)}"
        if k < .8: a = R.randint(lo, hi - 1); return f"{a}-{hi}/{R.randint(1, 3)}"
        return ",".join(map(str, sorted(R.sample(range(lo, hi + 1), R.randint(1, 3)))))
    t0 = ms(dt.datetime(2024, 1, 1, tzinfo=UTC))
    for i in range(600):
        e = " ".join([field(0, 59), field(0, 23), field(1, 31), field(1, 12), field(0, 6)]) if i % 10 else R.choice(["@yearly", "@monthly", "@weekly", "@daily", "@hourly", "0 0 29 2 *", "0 0 31 * *", "5 4 * * 7", "0 0 13 * 5", "0 12 1 1 1"])
        t = t0 + R.randrange(4 * 365 * 86400) * 1000 + R.choice([0, 1, 999]) if i % 7 else t0 + R.randrange(1000) * 86400000
        it = croniter.croniter(e, dt.datetime.fromtimestamp(t // 1000, UTC))
        try: want = [ms(it.get_next(dt.datetime)) for _ in range(4)]
        except croniter.CroniterBadDateError: want = []
        d, w = e.split()[2::2] if e[0] != "@" else ("*", "*")
        star = "/" in d + w and d[0] == "*" != d and w != "*" or "/" in w and w[0] == "*" and d != "*"
        r.case("next four run times" + (", */n together with a day restriction" if star else ""), f"{e} after {t}", want, op="cron", e=e, t=t, n=4)
    for e in ["", "* * * *", "* * * * * *", "60 * * * *", "* 24 * * *", "* * 0 * *", "* * 32 * *", "* * * 13 * ", "* * * 0 *", "* * * * 8", "*/0 * * * *", "5-1 * * * *", "a * * * *", "1,,2 * * * *", "-1 * * * *", "1- * * * *", "@never", "1.5 * * * *"]:
        r.case("malformed expression refused", e, lambda v, g: "err" in g, op="cron", e=e, t=t0, n=1)
    return r.go()


def timezone():
    r = Tools("timezone"); Z = {z: zoneinfo.ZoneInfo(z) for z in ["Europe/Copenhagen", "America/New_York", "America/St_Johns", "Australia/Sydney", "Australia/Lord_Howe", "Asia/Kolkata", "Asia/Kathmandu", "Asia/Tokyo", "Pacific/Apia", "Pacific/Chatham", "America/Sao_Paulo", "Asia/Beirut", "Europe/Dublin", "Africa/Casablanca", "UTC", "America/Los_Angeles", "Africa/Cairo", "Atlantic/Azores", "Asia/Tehran"]}
    H = 3600000
    def changes(z):
        out, t, end = [], ms(dt.datetime(1975, 1, 1, tzinfo=UTC)), ms(dt.datetime(2030, 1, 1, tzinfo=UTC)); off = lambda t: dt.datetime.fromtimestamp(t / 1000, z).utcoffset()
        while t < end:
            if off(t) != off(t + 168 * H):
                a, b = t, t + 168 * H
                while b - a > 1000: m = (a + b) // 2000 * 1000; a, b = (m, b) if off(m) == off(a) else (a, m)
                out.append(b)
            t += 168 * H
        return out
    for name, z in Z.items():
        ch = changes(z); ts = [x for c in R.sample(ch, min(len(ch), 15)) for x in (c - 1000, c, c + 5 * H)] + [R.randrange(ms(dt.datetime(1975, 1, 1, tzinfo=UTC)), ms(dt.datetime(2030, 1, 1, tzinfo=UTC))) // 1000 * 1000 for _ in range(30)]
        for t in ts:
            l = dt.datetime.fromtimestamp(t / 1000, z); off = int(l.utcoffset().total_seconds() * 1000)
            exists = lambda n: dt.datetime.fromtimestamp(n.replace(tzinfo=z).timestamp(), z).replace(tzinfo=None) == n
            twice = lambda n: n.replace(tzinfo=z).utcoffset() != n.replace(tzinfo=z, fold=1).utcoffset()
            s, e = l.replace(tzinfo=None, fold=0, hour=0, minute=0, second=0), l.replace(tzinfo=None, fold=0, hour=23, minute=59, second=59)
            c = f"{name} {t}"; Q = dict(op="zone", t=t, tz=name)
            r.case("offset", c, lambda v, g, off=off: v and v["off"] == off, **Q)
            r.case("local date and time", c, lambda v, g, l=l: v and v["local"] == [l.year, l.month, l.day, l.hour, l.minute, l.second], **Q)
            r.case("abbreviation", c, lambda v, g, l=l: v and v["abbr"] == l.tzname(), **Q)
            r.case("isDst" + (" (Dublin and Casablanca, where winter or Ramadan time is the special one)" if name in ("Europe/Dublin", "Africa/Casablanca") else ""), f"{c} zoneinfo dst={l.dst()}", lambda v, g, l=l: v and v["dst"] == bool(l.dst()), **Q)
            if exists(s): r.case("start of day", c, lambda v, g, w=ms(s.replace(tzinfo=z)), w2=ms(s.replace(tzinfo=z, fold=1)): v and v["start"] in (w, w2), **Q)
            else: r.case("start of day when midnight is skipped: the first moment of that day", c, lambda v, g, w=ms(s.replace(tzinfo=z, fold=0)): v and v["start"] == w, **Q)
            r.case("end of day is not before the moment asked about", c, lambda v, g, t=t: v and isinstance(v["end"], int) and v["end"] >= t, **Q)
            r.case("end of day" + (" when 23:59 happens twice: the later one" if twice(e) else ""), c, lambda v, g, w=ms(e.replace(tzinfo=z, fold=1)) + 999: v and v["end"] == w, **Q)
    for _ in range(600):
        a, b, n = (dt.date(1990, 1, 1) + dt.timedelta(R.randrange(15000)) for _ in "ab"), None, R.randint(-300, 300); a, b = a
        if _ % 2: b = a + dt.timedelta(R.randint(-9, 9))
        t, u = (ms(dt.datetime(d.year, d.month, d.day, 5, tzinfo=UTC)) for d in (a, b)); Q = dict(op="calendar", t=t, u=u, n=n); I = a.isocalendar()
        r.case("ISO week", str(a), lambda v, g, I=I: v and v["iso"] == [I.year, I.week, I.weekday], **Q)
        r.case("quarter, weekend", str(a), lambda v, g, a=a: v and [v["q"], v["we"]] == [(a.month + 2) // 3, a.weekday() > 4], **Q)
        D = dt.timedelta(1); w = int(np.busday_count(a + D, b + D)) if a <= b else -int(np.busday_count(b, a))   # numpy itself counts the start and not the end
        r.case("business days between (numpy.busday_count, moved to count the end and not the start)", f"{a} {b}", lambda v, g, w=w: v and v["busdays"] == w, **Q)
        x = np.busday_offset(np.datetime64(a), n, roll="backward" if n > 0 else "forward") if n else np.datetime64(a)
        r.case("add business days (numpy.busday_offset)", f"{a} {n:+}", lambda v, g, w=ms(dt.datetime.combine(x.astype(object), dt.time(5), UTC)): v and v["add"] == w, **Q)
    for z in ["Mars/Phobos", "", "Europe/Copenhagenn"]: r.case("unknown zone refused", z, lambda v, g: "err" in g, op="zone", t=0, tz=z)
    return r.go()


# RFC 3986 section 5.4, base http://a/b/c/d;p?q
RFC = {"g:h": "g:h", "g": "http://a/b/c/g", "./g": "http://a/b/c/g", "g/": "http://a/b/c/g/", "/g": "http://a/g", "//g": "http://g", "?y": "http://a/b/c/d;p?y", "g?y": "http://a/b/c/g?y", "#s": "http://a/b/c/d;p?q#s", "g#s": "http://a/b/c/g#s", "g?y#s": "http://a/b/c/g?y#s", ";x": "http://a/b/c/;x", "g;x": "http://a/b/c/g;x", "g;x?y#s": "http://a/b/c/g;x?y#s", "": "http://a/b/c/d;p?q", ".": "http://a/b/c/", "./": "http://a/b/c/", "..": "http://a/b/", "../": "http://a/b/", "../g": "http://a/b/g", "../..": "http://a/", "../../": "http://a/", "../../g": "http://a/g",
       "../../../g": "http://a/g", "../../../../g": "http://a/g", "/./g": "http://a/g", "/../g": "http://a/g", "g.": "http://a/b/c/g.", ".g": "http://a/b/c/.g", "g..": "http://a/b/c/g..", "..g": "http://a/b/c/..g", "./../g": "http://a/b/g", "./g/.": "http://a/b/c/g/", "g/./h": "http://a/b/c/g/h", "g/../h": "http://a/b/c/h", "g;x=1/./y": "http://a/b/c/g;x=1/y", "g;x=1/../y": "http://a/b/c/y", "g?y/./x": "http://a/b/c/g?y/./x", "g?y/../x": "http://a/b/c/g?y/../x", "g#s/./x": "http://a/b/c/g#s/./x", "g#s/../x": "http://a/b/c/g#s/../x"}
# RFC 6570 section 1.2, levels 1 to 3
TMPL = {"{var}": "value", "{hello}": "Hello%20World%21", "{+var}": "value", "{+hello}": "Hello%20World!", "{+path}/here": "/foo/bar/here", "here?ref={+path}": "here?ref=/foo/bar", "X{#var}": "X#value", "X{#hello}": "X#Hello%20World!", "map?{x,y}": "map?1024,768", "{x,hello,y}": "1024,Hello%20World%21,768", "{+x,hello,y}": "1024,Hello%20World!,768", "{+path,x}/here": "/foo/bar,1024/here", "{#x,hello,y}": "#1024,Hello%20World!,768", "{#path,x}/here": "#/foo/bar,1024/here", "X{.var}": "X.value", "X{.x,y}": "X.1024.768", "{/var}": "/value", "{/var,x}/here": "/value/1024/here", "{;x,y}": ";x=1024;y=768", "{;x,y,empty}": ";x=1024;y=768;empty", "{?x,y}": "?x=1024&y=768", "{?x,y,empty}": "?x=1024&y=768&empty=", "?fixed=yes{&x}": "?fixed=yes&x=1024", "{&x,y,empty}": "&x=1024&y=768&empty=", "{undef}": "", "O{empty}X": "OX", "O{undef}X": "OX", "{?x,undef}": "?x=1024"}


def uri():
    r = Tools("uri")
    same = lambda a, b: a is not None and urllib.parse.urldefrag(a)[0].replace("=&", "&").rstrip("=") == urllib.parse.urldefrag(b)[0] and urllib.parse.urldefrag(a)[1] == urllib.parse.urldefrag(b)[1]
    for ref, want in RFC.items():
        r.case("RFC 3986 section 5.4 examples, exact", ref, want, op="uri", base="http://a/b/c/d;p?q", ref=ref)
        r.case("RFC 3986 section 5.4 examples, taking 'q=' as 'q'", ref, lambda v, g, w=want: same(v, w), op="uri", base="http://a/b/c/d;p?q", ref=ref)
    for t, want in TMPL.items(): r.case("RFC 6570 examples, levels 1 to 3", t, want, op="template", tmpl=t)
    seg = lambda: R.choice(["a", "b", "..", ".", "x.y", "~u"])
    for _ in range(300):
        base = "https://h.example:8080/" + "/".join(seg() for _ in range(R.randint(1, 4))) + R.choice(["", "/", "?k=v"]); ref = R.choice(["", "/"]) + "/".join(seg() for _ in range(R.randint(1, 5))) + R.choice(["", "/", "?p=1&q=2", "#frag"])
        r.case("resolve, against urllib.parse.urljoin", f"{base} + {ref}", urllib.parse.urljoin(base, ref), op="uri", base=base, ref=ref)
    for u in ["http://example.com/", "http://example.com", "https://example.com:8443/a/b?x=1&y=2#z", "http://[::1]:80/p", "ftp://ftp.is.co.za/rfc/rfc1808.txt", "http://user:pw@example.com/a", "mailto:John.Doe@example.com", "urn:oasis:names:specification:docbook:dtd:xml:4.1.2", "tel:+1-816-555-1212", "file:///etc/hosts", "http://e.com/?a=b%26c", "http://e.com/?a=1+2", "http://e.com/?a", "http://e.com/?", "http://e.com/a?b=c?d/e"]:
        r.case("parse then format gives the same address back", u, u, op="uri_round", base=u)
    for u in ["http://e.com/%zz", "http://e.com:port/", "http://[::1/", "ht tp://e.com/"]: r.case("malformed address refused", u, lambda v, g: "err" in g, op="uri_round", base=u)
    return r.go()


def text_metrics():
    r = Tools("text_metrics"); names = ["levenshtein", "normalizedLevenshtein", "damerauLevenshtein (optimal string alignment)", "jaro", "jaroWinkler", "hamming"]
    pairs = [("", ""), ("", "a"), ("a", ""), ("a", "b"), ("ca", "abc"), ("MARTHA", "MARHTA"), ("DIXON", "DICKSONX"), ("naïve", "naive"), ("日本語", "日本"), ("👍🏽", "👍"), ("e\u0301", "é"), ("a" * 60, "a" * 59 + "b")]
    for _ in range(800):
        al = R.choice(["ab", "abcde", "abcdefghijklmnop", "aé日👍"]); a = "".join(R.choices(al, k=R.randint(0, 25))); b = "".join(R.choices(al, k=R.choice([len(a), R.randint(0, 25)])))
        if R.random() < .5 and a: j = R.randrange(len(a)); b = a[:j] + a[j + 1:] + a[j]
        pairs.append((a, b))
    r.worst = {}
    outs = run_driver("tools", [dict(op="text", a=a, b=b) for a, b in pairs])
    for (a, b), g in zip(pairs, outs):
        want = [Levenshtein.distance(a, b), Levenshtein.normalized_similarity(a, b), OSA.distance(a, b), Jaro.similarity(a, b), JaroWinkler.similarity(a, b), Hamming.distance(a, b) if len(a) == len(b) else None]
        for n, w, v in zip(names, want, g["ok"]):
            e = (0.0 if v == w else math.inf) if v is None or w is None else abs(g17(v) - w); r.worst[n] = max(e, r.worst.get(n, 0.0)); r.add(n, f"{a!r} {b!r}", e < 1e-12, v, w)
        p = next((i for i, (x, y) in enumerate(zip(a[:4], b[:4])) if x != y), min(len(a), len(b), 4)); w = want[3] + .1 * p * (1 - want[3]); n = "jaroWinkler without the 0.7 threshold"
        e = abs(g17(g["ok"][4]) - w); r.worst[n] = max(e, r.worst.get(n, 0.0)); r.add(n, f"{a!r} {b!r}", e < 1e-12, g["ok"][4], w)
    r.errors = {n: f"{e:.2g}" for n, e in r.worst.items()}; return r


def css_select():
    r = Tools("css_select"); tags, cls = ["div", "li", "ul", "b"], ["x", "y", "z-1"]
    def tree(d):
        nonlocal n; n += 1
        at = f' n="{n}"' + (f' class="{" ".join(R.sample(cls, R.randint(1, 3)))}"' if R.random() < .6 else "") + (f' id="i{n}"' if R.random() < .3 else "") + (f' data-k="{R.choice(["ab", "abc", "b c", "", "x-ab"])}"' if R.random() < .5 else ""); t = R.choice(tags)
        return f"<{t}{at}>" + "".join(R.choice(["", "t", "<!--c-->"]) + tree(d - 1) for _ in range(R.randint(0, 4) if d else 0)) + f"</{t}>"
    def simple():
        s = R.choice(tags + ["*", ""]) + "".join(R.choice([f".{R.choice(cls)}", f"#i{R.randint(1, 30)}", "[data-k]", '[data-k="ab"]', '[data-k^="ab"]', "[data-k$='ab']", '[data-k*="b"]', '[data-k^=""]', '[data-k="b c"]', ":first-child", ":last-child", "[class]"]) for _ in range(R.choice([0, 0, 1, 1, 2]))); return s or "*"
    for _ in range(1200):
        n = 0; doc = tree(3)
        if n > 150: continue
        one = lambda: simple() + "".join(R.choice([" ", " > ", " + ", " ~ ", ">", "+"]) + simple() for _ in range(R.randint(0, 3))); sel = ", ".join(one() for _ in range(R.choice([1, 1, 1, 2, 3])))
        soup = bs4.BeautifulSoup(doc, "html.parser"); hit = lambda q: [e["n"] for e in soupsieve.select(q, soup)]
        l3 = hit(sel.replace(":first-child", ":first-child:not(:root)").replace(":last-child", ":last-child:not(:root)"))   # Selectors Level 3: the root is nobody's child
        r.case("selected elements and their order (root is not a :first-child, Selectors 3)", f"{sel} on {doc[:120]}", l3, op="css", sel=sel, doc=doc)
        if l3 != hit(sel): r.case("the same where root counts as :first-child (Selectors 4, soupsieve)", f"{sel} on {doc[:120]}", hit(sel), op="css", sel=sel, doc=doc)
    for s in ["", ">", "a >", "a,", ",a", "a[", "a[x", "a[x=", ".", "#", "a..b", "a > > b", "a[x='1]", ":", "a::", "a)"]: r.case("malformed selector refused", s, lambda v, g: "err" in g, op="css", sel=s, doc="<a/>")
    for s in [":not(a)", "a:nth-child(2)", "[a~=b]", "[a|=b]", ":empty", "a::before"]: r.case("selector it does not support is refused", s, lambda v, g: "err" in g, op="css", sel=s, doc="<a/>")
    return r.go()


def lcs(x, y):
    row = [0] * (len(y) + 1)
    for a in x:
        prev = 0
        for j, b in enumerate(y, 1): prev, row[j] = row[j], prev + 1 if a == b else max(row[j], row[j - 1])
    return row[-1]


def patched(a, b, text):
    with tempfile.TemporaryDirectory() as d:
        f = pathlib.Path(d, "a.txt"); f.write_text(a + "\n"); (pathlib.Path(d) / "p").write_text(text if text.endswith("\n") else text + "\n")
        p = subprocess.run(["patch", "-s", "-F0", str(f), str(pathlib.Path(d) / "p")], capture_output=True, text=True, timeout=10)
        return p.returncode == 0 and f.read_text() == b + "\n"


def diff():
    r = Tools("diff"); jobs = []
    for i in range(300):
        al = R.choice(["ab", "abcdef", [f"line {k}" for k in range(20)]]); x = [R.choice(al) for _ in range(R.randint(0, 30))]
        y = [z for z in x if R.random() > .15] if i % 2 else [R.choice(al) for _ in range(R.randint(0, 30))]
        if i % 2: [y.insert(R.randint(0, len(y)), R.choice(al)) for _ in range(R.randint(0, 3))]
        r.case("applying the edits gives the new list", f"#{i}", lambda v, g, y=y: v and v[0] == y, op="diff", x=x, y=y)
        r.case("keeps as many items as possible (longest common subsequence)", f"#{i} {x} {y}", lambda v, g, w=lcs(x, y): v and v[1] == w, op="diff", x=x, y=y)
        if i < 120 and x and y and x != y: jobs.append(("\n".join(x), "\n".join(y), R.choice([0, 1, 3])))
    r.go(); outs = run_driver("tools", [dict(op="udiff", a=a + "\n", b=b + "\n", n=n) for a, b, n in jobs])
    with ThreadPoolExecutor(6) as ex:
        for (a, b, n), g, ok in zip(jobs, outs, ex.map(lambda j: patched(j[0][0], j[0][1], j[1]["ok"]), zip(jobs, outs))): r.add(f"unified diff applied by the patch program, {n} lines of context", f"{a!r} -> {b!r}", ok, g["ok"], "patch accepts it and gives the new text")
        for (a, b, n), ok in zip(jobs, ex.map(lambda j: patched(j[0], j[1], "\n".join(difflib.unified_diff(j[0].split("\n"), j[1].split("\n"), "a.txt", "b.txt", n=j[2], lineterm=""))), jobs)): r.add("control: the same with Python's difflib", f"{a!r} {n}", ok)
    return r


def raster():
    r = Tools("raster"); G = np.random.default_rng(20261228); save = lambda im, **k: (lambda f: (im.save(f, "PNG", **k), f.getvalue())[1])(io.BytesIO())
    full = lambda a: lambda v, g: v and [v["w"], v["h"], v["hex"]] == [a.shape[1], a.shape[0], a.tobytes().hex()]
    for i in range(60):
        h, w = (int(v) for v in G.integers(1, 24, 2)); a = G.integers(0, 256, (h, w, 4), dtype=np.uint8)
        if i % 2: a = np.cumsum(a // 32, axis=1).astype(np.uint8)      # smooth pictures make Pillow use every PNG filter
        raw = save(Image.fromarray(a), compress_level=i % 10); rgb = np.dstack([a[..., :3], np.full((h, w), 255, np.uint8)]); I = dict(op="raster", w=w, h=h, px=a.ravel().tolist())
        r.case("reads PNG written by Pillow, RGBA", f"#{i} {w}x{h}", full(a), op="raster", fn="decode", hex=raw.hex())
        r.case("reads PNG written by Pillow, RGB", f"#{i} {w}x{h}", full(rgb), op="raster", fn="decode", hex=save(Image.fromarray(a[..., :3])).hex())
        r.case("Pillow reads the PNG written here", f"#{i}", lambda v, g, a=a: v and np.array_equal(np.array(Image.open(io.BytesIO(bytes.fromhex(v)))), a), fn="encode", **I)
        r.case("Pillow reads the PPM written here", f"#{i}", lambda v, g, a=a: v and np.array_equal(np.array(Image.open(io.BytesIO(bytes.fromhex(v)))), a[..., :3]), fn="ppm", **I)
        f = np.floor(a[..., :3].astype(float) @ [.299, .587, .114] + .5).astype(np.uint8)
        r.case("grayscale, the documented formula", f"#{i}", full(np.dstack([f, f, f, a[..., 3]])), fn="gray", **I)
        r.case("flip", f"#{i}", full(a[:, ::-1].copy()), fn="flip", **I)
        k = 1 + i % 3; p = np.pad(a.astype(int), ((k, k), (k, k), (0, 0)), "edge"); s = sum(p[y:y + h, x:x + w] for y in range(2 * k + 1) for x in range(2 * k + 1)) // (2 * k + 1) ** 2
        r.case("box blur, edges repeated, rounded down", f"#{i} radius {k}", full(s.astype(np.uint8)), fn="blur", r=k, **I)
        b = G.bytes(int(G.integers(0, 300))); r.case("crc32, against zlib", b.hex()[:40], zlib.crc32(b), op="raster", fn="crc", hex=b.hex())
        for _ in range(4):
            j = int(G.integers(0, len(raw))); bad = raw[:j] + bytes([raw[j] ^ (1 << int(G.integers(0, 8)))]) + raw[j + 1:]
            r.case("PNG with one flipped bit refused", f"#{i} byte {j}", lambda v, g: "err" in g, op="raster", fn="decode", hex=bad.hex())
            r.case("shortened PNG refused", f"#{i} {j}", lambda v, g: "err" in g, op="raster", fn="decode", hex=raw[:j].hex())
    im = Image.fromarray(G.integers(0, 256, (9, 9, 3), dtype=np.uint8))
    for m in ["L", "LA", "P", "1", "I;16"]: r.case("PNG kind it does not support is refused", m, lambda v, g: "err" in g, op="raster", fn="decode", hex=save(im.convert(m) if m != "I;16" else Image.fromarray(np.arange(81, dtype=np.uint16).reshape(9, 9))).hex())
    return r.go()


def graph_algo():
    r = Tools("graph_algo"); near = lambda a, b, t=1e-9: a is not None and abs(g17(a) - b) <= t * max(1, abs(b))
    for i in range(200):
        n = R.randint(2, 12); N = [f"n{k:02}" for k in range(n)]; neg = i % 4 == 0
        E = {(a, b): R.randint(-2 if neg else 0, 9) + R.choice([0, .5]) for a, b in ((R.choice(N), R.choice(N)) for _ in range(R.randint(1, 3 * n))) if a != b}
        if i % 3 == 0: E = {(min(e), max(e)): w for e, w in E.items()}
        D = nx.DiGraph(); D.add_nodes_from(N); D.add_weighted_edges_from((a, b, w) for (a, b), w in E.items()); S = {tuple(sorted(e)): w for e, w in E.items()}; U = nx.Graph(); U.add_nodes_from(N); U.add_weighted_edges_from((a, b, w) for (a, b), w in S.items())
        Q = dict(op="graph", nodes=N, edges=[dict(a=a, b=b, w=w) for (a, b), w in E.items()]); QU = dict(Q, edges=[dict(a=a, b=b, w=w) for (a, b), w in S.items()]); s, t = N[0], N[-1]
        if not neg:
            want = nx.dijkstra_path_length(D, s, t) if nx.has_path(D, s, t) else None
            r.case("shortestPath: length, and a path that has it", f"#{i}", lambda v, g, D=D, want=want, s=s, t=t: "err" in g if want is None else v and near(v["d"], want) and v["p"][0] == s and v["p"][-1] == t and near(want, nx.path_weight(D, v["p"], "weight")), fn="short", s=s, t=t, **Q)
        try: bf = nx.single_source_bellman_ford_path_length(D, s); 
        except nx.NetworkXUnbounded: bf = None
        r.case("bellmanFord, with negative weights and cycles", f"#{i}", lambda v, g, w=bf: "err" in g if w is None else v is not None and set(v) == set(w) and all(near(v[k], w[k]) for k in w), fn="bellman", s=s, **Q)
        dag = nx.is_directed_acyclic_graph(D)
        r.case("topoSort: a valid order, or a cycle refused", f"#{i}", lambda v, g, D=D, dag=dag: "err" in g if not dag else v and len(v) == len(D) and all(v.index(a) < v.index(b) for a, b in D.edges), fn="topo", **Q)
        r.case("hasCycle, directed and undirected", f"#{i}", [not dag, not nx.is_forest(U)], fn="cycle", **(QU if False else Q)) if not any((b, a) in E for a, b in E) else None
        r.case("connectedComponents", f"#{i}", sorted(sorted(c) for c in nx.connected_components(U)), fn="comp", **QU)
        r.case("tarjanScc", f"#{i}", sorted(sorted(c) for c in nx.strongly_connected_components(D)), fn="scc", **Q)
        T = nx.minimum_spanning_edges(U, data=True); T = list(T); r.case("kruskalMst: total weight and number of edges", f"#{i}", lambda v, g, T=T: v and near(v[0], sum(e[2]["weight"] for e in T)) and v[1] == len(T), fn="mst", **QU)
        P = nx.DiGraph(D); pr = nx.pagerank(P, alpha=.85, tol=1e-13, max_iter=1000, weight=None)
        pw = nx.pagerank(P, alpha=.85, tol=1e-13, max_iter=1000) if not neg and all(w > 0 for w in E.values()) else pr
        r.case("pageRank (networkx, weights used or not used)", f"#{i}", lambda v, g, a=pr, b=pw: v and (all(near(v[k], a[k]) for k in a) or all(near(v[k], b[k]) for k in b)), fn="rank", **Q)
    return r.go()


if __name__ == "__main__":
    all_ = [cron, timezone, uri, text_metrics, css_select, diff, raster, graph_algo]; pick = [a for a in sys.argv[1:] if a[0] != "-"]
    for f in all_:
        if not pick or f.__name__ in pick: R.seed(f'20261228 {f.__name__}'); r = f(); print("==", r.name); r.finish(25 if "-v" in sys.argv else 0)
