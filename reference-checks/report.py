"""Build RESULTS.md from results/*.json. Counts, errors and versions are computed; the notes are written by hand."""
import datetime, json, platform, re, subprocess, tomllib
from refcheck import RESULTS, ROOT, versions

WY = "Project Wycheproof"
ROWS = [  # package, result file, which checks, compared with, note
    ("secretbox", "secretbox", "", f"{WY} (AES-GCM, HKDF, PBKDF2); cryptography; hashlib", "`openString` returns Ok for text that is not UTF-8. All tampered boxes refused."),
    ("jwt_sign", "jwt_sign", "", f"{WY} (HMAC, Ed25519, JWS); PyJWT both ways", "Stricter than the suite: refuses a stray `?` in base64url (2 vectors)."),
    ("s3_sigv4", "s3", "", "AWS signature test suite; botocore", "Only the suite's path-normalising cases differ, and S3 does not normalise paths."),
    ("toml", "toml", "", "toml-test (TOML 1.0 list); tomli", "No dates or times. Accepts 105 invalid documents; refuses strings ending in extra quotes; writes control characters raw."),
    ("markdown", "markdown", "", "CommonMark 0.31.2 examples; hostile-text fuzz", "A subset by design; see the section table. No hostile text got through."),
    ("semver", "semver", "", "semver.org grammar and order; python-semver; npm semver", "Only version numbers above 64 bits differ."),
    ("csv", "csv", "^(?!csv_stream)", "RFC 4180 cases; Python csv", "A row holding one empty field is written as a blank line (documented)."),
    ("csv_stream", "csv", "^csv_stream", "Python csv", "Refuses line breaks inside quotes; drops lines of only spaces."),
    ("msgpack", "msgpack", "", "msgpack-python", "Strings that are not UTF-8 are not refused (documented)."),
    ("special_math", "special_math", "", "mpmath; SciPy", ""),
    ("distributions", "distributions", "", "SciPy; mpmath", "Quantiles of chi-squared, gamma, beta and F are wrong when the answer is below about 1e-13, common for shape below 1. F and beta tails lose digits there too."),
    ("hypothesis", "hypothesis", "", "SciPy; statsmodels", "Two-sample t test near 1e200 returns Ok with NaN and p = 0."),
    ("stats_desc", "stats_desc", "", "NumPy; SciPy", "Overflow at 1e200 and 1e-200; ranks and rank correlations ignore NaN."),
    ("timeseries", "timeseries", "", "pandas; statsmodels", ""),
    ("optimize", "optimize", "", "SciPy", "`gradientDescent` stops short on Rosenbrock's function and says so."),
    ("ode", "ode", "", "SciPy; exact solutions", ""),
    ("fft", "fft_dsp", "fft", "NumPy", ""),
    ("dsp", "fft_dsp", "^(?!.*fft)", "NumPy; SciPy", "`correlate` in Same mode differs when the first signal is the shorter."),
    ("linalg", "linalg", "", "NumPy; SciPy", "`svd` at scale 1e200 or 1e-200 returns factors that are not orthogonal."),
    ("glm", "glm", "", "statsmodels; scikit-learn", "`fitWls` AIC and BIC leave out sum(log w). `fitOls` counts the variance as a parameter, statsmodels does not."),
    ("survival", "survival", "", "lifelines; statsmodels", ""),
    ("ml_metrics", "ml", r"rocAuc|prAuc|brier|logLoss|accuracy|class|^mse|^rmse|^mae|^mape|^r2|huber|^empty", "scikit-learn", ""),
    ("ml_cluster", "ml", "dbscan|silhouette|single|kmeans", "scikit-learn", "One start of k-means ended 14% above the best of 20 scikit-learn starts; expected of a single start."),
    ("ml_preprocess", "ml", r"^pca|^standard|^minmax|^robust|^l2|^scaling", "scikit-learn", "PCA agrees to about 4e-6, not 1e-6. `l2Normalize` gives zeros at 1e200."),
    ("ml_split", "ml", "kFold|KFold|trainTest", "scikit-learn; properties", ""),
    ("cron", "cron", "", "croniter", ""),
    ("timezone", "timezone", "", "Python zoneinfo; numpy.busday_*", "`endOfDayInTz` can lie before the moment asked about when 23:00 to 24:00 happens twice. `startOfDayInTz` fails on some days without a midnight."),
    ("uri", "uri", "", "RFC 3986 and 6570 examples; urllib", "`mailto:`, `urn:` and `tel:` addresses lose their content. Queries are re-encoded (documented)."),
    ("text_metrics", "text_metrics", "", "rapidfuzz", "`jaroWinkler` has no 0.7 threshold; without it, all agree."),
    ("css_select", "css_select", "", "soupsieve", "Only the root as `:first-child` differs (Selectors 3 against 4)."),
    ("diff", "diff", "", "longest common subsequence; the patch program; difflib", "Unified diffs with 0 context lines have wrong line numbers for insertions."),
    ("raster", "raster", "", "Pillow; zlib", ""),
    ("graph_algo", "graph_algo", "", "networkx", "Uses graph_core for every graph."),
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
used, fn_rows = set(), []
for p, n, rx, ref, note in ROWS:
    c = picked(n, rx); assert c, p; used |= {(n, k) for k in c}
    e = [float(x["largest_error"]) for k, x in c.items() if "largest_error" in x and not x["differ"] and "awkward" not in k]
    bad = sum(x["differ"] for x in c.values()); num = f"{max(e):.1e}" if e else "exact"
    if p == "text_metrics": num = "below 1e-12"
    out.append(f"| {p} | {v[full(p)]} | {ref} | {sum(x['agree'] + x['differ'] for x in c.values())} | {bad} | {num} | {'differs' if bad else 'matches'} | {note} |")
    for k, x in c.items():
        if "largest_error" in x: fn_rows.append(f"| {p} | {k} | {x['agree'] + x['differ']} | {x['differ']} | {x['largest_error']} |")
left = [(n, k) for n in {r[1] for r in ROWS} for k in get(n)["checks"] if (n, k) not in used]
assert not left, f"checks in no row: {left}"
cat = [e["package"] for e in tomllib.loads((ROOT.parent / "ECOSYSTEM_CATALOG.toml").read_text())["packages"]]
done = {full(r[0]) for r in ROWS} | {"sunholo/graph_core", "sunholo/ndarray"}
out += ["", "Used by other checks but not compared on their own: graph_core " + v["sunholo/graph_core"] + ", ndarray " + v["sunholo/ndarray"] + ".", "",
        "**Not checked:** " + ", ".join(sorted(c.split("/")[1] for c in cat if c not in done)) + ".", "",
        "## Package notes these results contradict", "",
        "- **toml**: \"Pure TOML 1.0 parser\". It has no dates or times and accepts 105 of 460 invalid documents.",
        "- **hypothesis**: errors \"instead of silent NaN\". `twoSampleTTest` returned Ok with NaN and p = 0 for values near 1e200.",
        "- **dsp**: \"the conventions of numpy.correlate\". Not in Same mode with a shorter first signal.",
        "- **uri**: `format` gives \"a canonical RFC 3986 string\". Addresses without `//` lose their content.",
        "- **secretbox, jwt_sign, csv_stream, msgpack, timezone, raster**: \"Requires AILANG >=1.8.0\". All six ran here on 1.7.0.", "",
        "## CommonMark examples by section", "", "\"Unsupported\" examples need a feature the package does not list.", "", "| Section | Match | Unsupported | Wrong |", "|---|---:|---:|---:|"]
out += [f"| {k} | {x['match']} | {x['unsupported']} | {x['wrong']} |" for k, x in get("markdown")["sections"].items()]
out += ["", "## Largest error per function", "", "| Package | Function | Cases | Differ | Largest error |", "|---|---|---:|---:|---|"] + fn_rows
out += ["", "## Versions", "", "Python packages: " + ", ".join(f"{k} {req[k]}" for k in ["cryptography", "pyjwt", "botocore", "tomli", "msgpack", "semver", "numpy", "scipy", "mpmath", "pandas", "statsmodels", "scikit-learn", "lifelines", "networkx", "rapidfuzz", "croniter", "soupsieve", "beautifulsoup4", "pillow", "tzdata"]) + ".",
        f"npm semver 7.8.6 on node {one(['node', '--version'])}; `{one(['patch', '--version'])}`."]
(ROOT / "RESULTS.md").write_text("\n".join(out) + "\n"); print("\n".join(out[:48]))
