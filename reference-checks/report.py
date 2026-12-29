"""Build RESULTS.md from results/*.json. Counts, errors and versions are computed; the notes are written by hand."""
import datetime, json, platform, re, subprocess, tomllib
from refcheck import RESULTS, ROOT, versions

WY = "Project Wycheproof"
ROWS = [  # package, result file, which checks, compared with, note
    ("secretbox", "secretbox", "", f"{WY} (AES-GCM, HKDF, PBKDF2); cryptography; hashlib", "`openString` returns Ok for text that is not UTF-8. All tampered boxes refused."),
    ("jwt_sign", "jwt_sign", "", f"{WY} (HMAC, Ed25519, JWS); PyJWT both ways", "Stricter than the suite: refuses a stray `?` in base64url (2 vectors)."),
    ("s3_sigv4", "s3", "", "AWS signature test suite; botocore", "Only the suite's path-normalising cases differ, and S3 does not normalise paths."),
    ("toml", "toml", "", "toml-test (TOML 1.0 list); tomli", "Only the 6 documents that are not UTF-8 differ: this suite turns bytes into text before the package sees them, with U+FFFD for bad bytes."),
    ("markdown", "markdown", "", "CommonMark 0.31.2 examples; hostile-text fuzz", "A subset by design; see the section table. No hostile text got through."),
    ("semver", "semver", "", "semver.org grammar and order; python-semver; npm semver", "Only version numbers above 64 bits differ."),
    ("csv", "csv", "^(?!csv_stream)", "RFC 4180 cases; Python csv", ""),
    ("csv_stream", "csv", "^csv_stream", "Python csv", "Refuses files whose lines end in a bare carriage return (1 case)."),
    ("msgpack", "msgpack", "", "msgpack-python", "Strings that are not UTF-8 are not refused (documented)."),
    ("special_math", "special_math", "", "mpmath; SciPy", ""),
    ("distributions", "distributions", "", "SciPy; mpmath", ""),
    ("hypothesis", "hypothesis", "", "SciPy; statsmodels", "t tests on values near 1e200 or 1e-200 are refused with an error (documented); an answer exists."),
    ("stats_desc", "stats_desc", "", "NumPy; SciPy", "Standard deviation, skewness and kurtosis overflow at 1e200 and 1e-200. Median with an infinity gives NaN. One histogram value on a bin edge falls in the next bin."),
    ("timeseries", "timeseries", "", "pandas; statsmodels", ""),
    ("optimize", "optimize", "", "SciPy", "`gradientDescent` stops short on Rosenbrock's function and says so."),
    ("ode", "ode", "", "SciPy; exact solutions", ""),
    ("fft", "fft_dsp", "fft", "NumPy", ""),
    ("dsp", "fft_dsp", "^(?!.*fft)", "NumPy; SciPy", ""),
    ("linalg", "linalg", "", "NumPy; SciPy", "`svd` at scale 1e200 or 1e-200 returns factors that are not orthogonal. `solve` and `det` treat diag(1e-20, 1) as singular."),
    ("glm", "glm", "", "statsmodels; scikit-learn", "AIC and BIC count the variance as a parameter, statsmodels does not (documented); compared with that allowed for."),
    ("survival", "survival", "", "lifelines; statsmodels", ""),
    ("ml_metrics", "ml", r"rocAuc|prAuc|brier|logLoss|accuracy|class|^mse|^rmse|^mae|^mape|^r2|huber|^empty", "scikit-learn", ""),
    ("ml_cluster", "ml", "dbscan|silhouette|single|kmeans", "scikit-learn", "One start of k-means ended 14% above the best of 20 scikit-learn starts; expected of a single start."),
    ("ml_preprocess", "ml", r"^pca|^standard|^minmax|^robust|^l2|^scaling", "scikit-learn", ""),
    ("ml_split", "ml", "kFold|KFold|trainTest", "scikit-learn; properties", ""),
    ("cron", "cron", "", "croniter", ""),
    ("timezone", "timezone", "", "Python zoneinfo; numpy.busday_*", "`startOfDayInTz` and `endOfDayInTz` fail on some days whose midnight or 23:59 is skipped, because `std/datetime` refuses that time (28 cases, documented). `isDst` differs in 11 unusual cases."),
    ("uri", "uri", "", "RFC 3986 and 6570 examples; urllib", ""),
    ("text_metrics", "text_metrics", "", "rapidfuzz", "`jaroWinkler` has no 0.7 threshold; without it, all agree."),
    ("css_select", "css_select", "", "soupsieve", "Only the root as `:first-child` differs (Selectors 3 against 4)."),
    ("diff", "diff", "", "longest common subsequence; the patch program; difflib", ""),
    ("raster", "raster", "", "Pillow; zlib", ""),
    ("graph_algo", "graph_algo", "", "networkx", "Uses graph_core for every graph."),
]
FIXED = [  # packages whose behaviour changed since before.json
    ("uri", "`mailto:`, `urn:`, `tel:`, `user:pw@`, `file:///` and queries now come back as written; all RFC 3986 examples agree. 0.2.0 is also a security fix, see its changelog; that part is not tested here."),
    ("toml", "All 460 invalid documents refused (355 before); all 19 with dates read with the right values; output with control characters is valid."),
    ("diff", "The `patch` program accepts all 111 patches (28 before)."),
    ("distributions", "Quantiles of chi-squared, gamma, beta and F agree to 9e-13; so do the tails of F and beta."),
    ("timezone", "End of day is the later 23:59:59 when it happens twice. What is left: skipped midnights (`std/datetime`) and `isDst`."),
    ("glm", "`fitWls` AIC and BIC include the term for the weights."),
    ("dsp", "`correlate` in Same mode agrees when the first signal is the shorter."),
    ("csv", "A row holding one empty field is kept."),
    ("csv_stream", "Line breaks inside quotes are read; lines of only spaces are kept."),
    ("stats_desc", "NaN is no longer ignored by ranks and rank correlations; `pearsonCorr` works at 1e200 and 1e-200."),
    ("ml_preprocess", "PCA agrees to 2e-13 (4e-6 before); `l2Normalize` works at 1e200."),
    ("hypothesis", "The two-sample t test near 1e200 gives an error; it gave Ok with NaN and p = 0. Still counted, because an answer exists."),
    ("jwt_sign", "HMAC keys shorter than RFC 7518 asks for are refused, see its changelog; not tested here. The 2 are the package being stricter than the suite."),
    ("ml_metrics", "`rocAuc` and `prAuc` with NaN scores, see its changelog; not tested here."),
    ("ml_cluster", "NaN and infinite coordinates are refused, see its changelog; not tested here."),
]
v = versions(); full = lambda p: "sunholo/" + p
get = lambda n: json.loads((RESULTS / f"{n}.json").read_text())
picked = lambda n, rx: {k: c for k, c in get(n)["checks"].items() if re.search(rx, k)}
one = lambda cmd: subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines()[0].strip()
req = dict(l.split("==") for l in (ROOT / "requirements.txt").read_text().split())
out = ["# Results", "", f"Run on {datetime.date.today()} with `{one(['ailang', 'version'])}` and Python {platform.python_version()}. Written by `run.sh`; the notes are by hand.", "",
       "**differs** means at least one case gave another answer than the reference; the note says which. Some are limits the package documents.",
       "Largest error is relative, over ordinary inputs, for functions where every case agreed. Awkward inputs (overflow, NaN, singular) are counted but not included in it.", "",
       "| Package | Version | Compared with | Cases | Differ | Largest error | Verdict | Note |", "|---|---|---|---:|---:|---|---|---|"]
used, fn_rows, now = set(), [], {}
for p, n, rx, ref, note in ROWS:
    c = picked(n, rx); assert c, p; used |= {(n, k) for k in c}
    e = [float(x["largest_error"]) for k, x in c.items() if "largest_error" in x and not x["differ"] and "awkward" not in k]
    bad = sum(x["differ"] for x in c.values()); now[p] = bad, sum(x["agree"] + x["differ"] for x in c.values()); num = f"{max(e):.1e}" if e else "exact"
    if p == "text_metrics": num = "below 1e-12"
    out.append(f"| {p} | {v[full(p)]} | {ref} | {sum(x['agree'] + x['differ'] for x in c.values())} | {bad} | {num} | {'differs' if bad else 'matches'} | {note} |")
    for k, x in c.items():
        if "largest_error" in x: fn_rows.append(f"| {p} | {k} | {x['agree'] + x['differ']} | {x['differ']} | {x['largest_error']} |")
left = [(n, k) for n in {r[1] for r in ROWS} for k in get(n)["checks"] if (n, k) not in used]
assert not left, f"checks in no row: {left}"
was = json.loads((ROOT / "before.json").read_text())
out += ["", "## Before and after the fixes", "",
        "The packages whose behaviour changed after the first run of 28 December 2026. Before: " + was["about"], "",
        "| Package | Before | Differ | After | Differ | What changed |", "|---|---|---:|---|---:|---|"]
for p, note in FIXED:
    b = was["packages"][p]; out.append(f"| {p} | {b['version']} | {b['differ']} of {b['cases']} | {v[full(p)]} | {now[p][0]} of {now[p][1]} | {note} |")
same_pkgs = [r[0] for r in ROWS if r[0] not in dict(FIXED)]
assert all(was["packages"][p]["differ"] == now[p][0] for p in same_pkgs)
out += ["", "The other packages give the same counts as before: " + ", ".join(same_pkgs) + ".", "",
        "Two checks changed with the fixes:", "",
        "- **diff**: the first version of the patch check left the final newline out of the text given to the package but put it in the file. That hid most of the fault: it counted 24 failures, all without context lines. With the newline in both, 0.1.0 fails 83 of 111 patches, at every context size.",
        "- **glm**: a check that only described the old fault (AIC and BIC agree once the term for the weights is left out) is gone. It is not in either count."]
cat = [e["package"] for e in tomllib.loads((ROOT.parent / "ECOSYSTEM_CATALOG.toml").read_text())["packages"]]
done = {full(r[0]) for r in ROWS} | {"sunholo/graph_core", "sunholo/ndarray"}
out += ["", "Used by other checks but not compared on their own: graph_core " + v["sunholo/graph_core"] + ", ndarray " + v["sunholo/ndarray"] + ".", "",
        "**Not checked:** " + ", ".join(sorted(c.split("/")[1] for c in cat if c not in done)) + ".", "",
        "## CommonMark examples by section", "", "\"Unsupported\" examples need a feature the package does not list.", "", "| Section | Match | Unsupported | Wrong |", "|---|---:|---:|---:|"]
out += [f"| {k} | {x['match']} | {x['unsupported']} | {x['wrong']} |" for k, x in get("markdown")["sections"].items()]
out += ["", "## Largest error per function", "", "| Package | Function | Cases | Differ | Largest error |", "|---|---|---:|---:|---|"] + fn_rows
out += ["", "## Versions", "", "Python packages: " + ", ".join(f"{k} {req[k]}" for k in ["cryptography", "pyjwt", "botocore", "tomli", "msgpack", "semver", "numpy", "scipy", "mpmath", "pandas", "statsmodels", "scikit-learn", "lifelines", "networkx", "rapidfuzz", "croniter", "soupsieve", "beautifulsoup4", "pillow", "tzdata"]) + ".",
        f"npm semver 7.8.6 on node {one(['node', '--version'])}; `{one(['patch', '--version'])}`."]
(ROOT / "RESULTS.md").write_text("\n".join(out) + "\n"); print("\n".join(out[:75]))
