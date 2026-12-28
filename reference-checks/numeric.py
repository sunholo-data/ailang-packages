"""Numeric packages against SciPy, NumPy, pandas, statsmodels, scikit-learn and lifelines; mpmath settles special functions."""
import json, math, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import lifelines, lifelines.statistics, mpmath as mp, numpy as np, pandas as pd, scipy.integrate, scipy.linalg, scipy.optimize, scipy.signal, scipy.special as sp, scipy.stats as st
import sklearn.cluster, sklearn.decomposition, sklearn.linear_model, sklearn.metrics as skm, sklearn.preprocessing as skp, statsmodels.api as sm, statsmodels.stats.multitest
from refcheck import RESULTS, Report, per_check, run_driver

warnings.filterwarnings("ignore"); np.seterr(all="ignore"); mp.mp.dps = 40
DIRECT, ITERATIVE = 1e-9, 1e-6   # relative tolerances, fixed before the first run
nan, inf = math.nan, math.inf


def wire(v):
    if isinstance(v, (np.ndarray, list, tuple)): return [wire(x) for x in v]
    if isinstance(v, (bool, np.bool_)): return bool(v)
    if isinstance(v, (int, np.integer)): return int(v)
    if isinstance(v, (float, np.floating)): return float(v) if math.isfinite(v) else "nan" if v != v else "inf" if v > 0 else "-inf"
    return v


def unwire(v):
    if isinstance(v, list): return [unwire(x) for x in v]
    if isinstance(v, dict): return {k: unwire(x) for k, x in v.items()}
    if v is None: return nan
    if isinstance(v, str): return float(v.replace("Inf", "inf"))
    return v


def err(got, want, floor):
    """Largest relative error; inf when the shape, a sign of infinity or a NaN disagrees."""
    if isinstance(want, (list, tuple, np.ndarray)):
        if not isinstance(got, list) or len(got) != len(want): return inf
        flat = [abs(x) for x in np.ravel(np.array(want, dtype=float)) if math.isfinite(x)] if floor == "norm" else []
        return max([err(g, w, max(flat, default=1.0) if floor == "norm" else floor) for g, w in zip(got, want)], default=0.0)
    want = float(want)
    if isinstance(got, (list, dict)): return inf
    if want != want or got != got: return 0.0 if want != want and got != got else inf
    if math.isinf(want) or math.isinf(got): return 0.0 if want == got else inf
    if got == want: return 0.0
    return abs(got - want) / max(abs(want), floor if floor != "norm" else 0.0, 5e-324)


class Num(Report):
    def __init__(self, name, driver):
        super().__init__(name); self.driver, self.cases, self.meta, self.worst = driver, [], [], {}
    def case(self, op, fn, args, want, tol=DIRECT, floor=0.0, pick=None, label=None, awkward=False):
        """want None: the reference has no value, so NaN or a refusal is right."""
        self.cases.append(wire_dict(dict(op=op, fn=fn, **args)))
        self.meta.append((label or fn, args, want, tol, floor, pick, awkward))
    def go(self):
        k = max(1, min(6, len(self.cases) // 40)); out = [None] * len(self.cases)
        with ThreadPoolExecutor(k) as ex:
            for i, part in enumerate(ex.map(lambda i: run_driver(self.driver, self.cases[i::k]), range(k))): out[i::k] = part
        for (fn, args, want, tol, floor, pick, awkward), got in zip(self.meta, out):
            fn = f"{fn} [awkward input]" if awkward else fn
            show = json.dumps(wire_dict(args), ensure_ascii=False)[:160]
            v = unwire(got["ok"]) if "ok" in got else None
            if v is not None and pick: v = pick(v)
            if want is None:
                self.add(fn, show, v is None or v != v, v, "refusal or NaN"); self.worst.setdefault(fn, (0.0, "")); continue
            e = (0.0 if awkward and callable(want) else inf) if v is None else want(v) if callable(want) else err(v, want, floor)
            if e >= self.worst.get(fn, (-1,))[0]: self.worst[fn] = (e, show)
            self.add(fn, show, e <= tol, got.get("err", v), want if not callable(want) else f"error {e:.2g} above {tol:g}")
        return self
    def finish(self):
        RESULTS.mkdir(exist_ok=True)
        rows = {k: dict(agree=a, differ=b, largest_error=f"{self.worst[k][0]:.2g}", at=self.worst[k][1]) for k, (a, b) in self.checks.items()}
        for k, r in rows.items(): print(f"{'ok  ' if not r['differ'] else 'DIFF'} {k:46} {r['agree']:5}/{r['agree'] + r['differ']:<5} max {r['largest_error']}")
        seen = {}
        for f in self.failures:
            seen[f["check"]] = seen.get(f["check"], 0) + 1
            if seen[f["check"]] <= 3 and "-v" in sys.argv: print("   -", json.dumps(f, ensure_ascii=False)[:420])
        (RESULTS / f"{self.name}.json").write_text(json.dumps(dict(checks=rows, differences=per_check(self.failures, 4)), indent=1, ensure_ascii=False) + "\n")


def wire_dict(d): return {k: wire(v) for k, v in d.items()}


def special_math():
    r = Num("special_math", "stats"); g = np.random.default_rng(1)
    S = lambda fn, args, want, **k: r.case("special", fn, args, want, **k)
    m = lambda f: (lambda v: float(v) if mp.im(v) == 0 else nan)(f())
    for x in [*g.uniform(-20, 171, 150), *10.0 ** g.uniform(-300, 0, 40), *range(1, 172), 0.5, -0.5, -1.5]: S("gamma", dict(x=float(x)), m(lambda: mp.gamma(mp.mpf(float(x)))))
    for x in [0.0, -1.0, -2.0, inf, -inf, nan, 172.0, 1e300]: S("gamma", dict(x=x), {0.0: inf, inf: inf, 172.0: inf, 1e300: inf}.get(x) if x != 0.0 else None, awkward=True)
    ab = [(float(a), float(b)) for a, b in 10.0 ** g.uniform(-3, 4, (200, 2))]
    for a, b in ab: S("lbeta", dict(a=a, b=b), m(lambda: mp.log(mp.beta(a, b))), floor=1e-3); S("beta", dict(a=a, b=b), m(lambda: mp.beta(a, b)))
    for n in [0, 1, 2, 10, 170, 1000, 10**6, 10**9]: S("logFactorial", dict(n=n), m(lambda: mp.loggamma(n + 1)))
    for _ in range(100):
        n = int(g.integers(1, 5000)); k = int(g.integers(0, n + 1)); S("logChoose", dict(n=n, k=k), m(lambda: mp.log(mp.binomial(n, k))), floor=1e-3)
    for a, _ in ab:
        x = a * float(10.0 ** g.uniform(-.7, .5))
        S("incGammaP", dict(a=a, x=x), m(lambda: mp.gammainc(a, 0, x, regularized=True)), floor=1e-290); S("incGammaQ", dict(a=a, x=x), m(lambda: mp.gammainc(a, x, mp.inf, regularized=True)), floor=1e-290)
    for a, b in ab:
        x = min(1.0, max(0.0, a / (a + b) * float(g.uniform(.5, 1.5)))); S("incBeta", dict(a=a, b=b, x=x), float(sp.betainc(a, b, x)), floor=1e-290)
    for a, x in [(1, 0), (1, inf), (0, 1), (-1, 1), (1, -1), (nan, 1), (1, nan)]:
        for fn, f in (("incGammaP", sp.gammainc), ("incGammaQ", sp.gammaincc)): v = float(f(a, x)); S(fn, dict(a=float(a), x=float(x)), None if a <= 0 or v != v else v, awkward=True)
    for x in [*g.uniform(-60, 60, 250), *10.0 ** g.uniform(-10, 4, 50), 2.0, 30.0]:
        S("besselJ0", dict(x=float(x)), float(sp.j0(x)), floor=1e-3); S("besselJ1", dict(x=float(x)), float(sp.j1(x)), floor=1e-3)
    for x in [0.0, inf, -inf, nan]:  # at infinity SciPy gives NaN; the package documents the mathematical limit, 0
        S("besselJ0", dict(x=x), None if x != x else 1.0 if x == 0 else 0.0, awkward=True); S("besselJ1", dict(x=x), None if x != x else 0.0, awkward=True)
    for x in g.uniform(-37, 9, 200): S("normalCdf", dict(x=float(x)), m(lambda: mp.ncdf(mp.mpf(float(x)))))
    for p in [*10.0 ** g.uniform(-300, -1, 100), *g.uniform(0, 1, 100), 1 - 1e-16]: S("normalInvCdf", dict(x=float(p)), float(sp.ndtri(p)), floor=1e-6)
    for y in [*g.uniform(-1, 1, 150), 1e-300, 1e-10, 1 - 1e-15]: S("erfInv", dict(x=float(y)), float(sp.erfinv(y)))
    for x in [0.0, 1.0, -.1, 1.1, nan]: S("normalInvCdf", dict(x=x), {0.0: -inf, 1.0: inf}.get(x), awkward=True)
    for x in [1.0, -1.0, 1.1, nan, 0.0]: S("erfInv", dict(x=x), {1.0: inf, -1.0: -inf, 0.0: 0.0}.get(x), awkward=True)
    return r.go()


def distributions():
    r = Num("distributions", "stats"); g = np.random.default_rng(2)
    mk = {"norm": (lambda a, b: st.norm(a, b), 2), "t": (lambda a, b: st.t(a), 1), "chi2": (lambda a, b: st.chi2(a), 1), "f": (lambda a, b: st.f(a, b), 2), "expon": (lambda a, b: st.expon(scale=1 / a), 1),
          "gamma": (lambda a, b: st.gamma(a, scale=1 / b), 2), "beta": (lambda a, b: st.beta(a, b), 2), "uniform": (lambda a, b: st.uniform(a, b - a), 2), "lognorm": (lambda a, b: st.lognorm(b, scale=math.exp(a)), 2)}
    for name, (f, _) in mk.items():
        for _ in range(25):
            a, b = (float(v) for v in 10.0 ** g.uniform(-.7, 2, 2))
            if name == "uniform": b = a + b
            if name == "lognorm": a, b = a / 50, b / 50
            d = f(a, b); D = lambda fn, x, want, **k: r.case("dist", fn, dict(dist=name, a=a, b=b, x=x), want, label=f"{fn} {name}", **k)
            mean, var = d.stats("mv")
            for fn, v in (("mean", mean), ("variance", var)): D(fn, 0.0, float(v) if np.isfinite(v) else None)
            for q in [1e-12, 1e-4, *g.uniform(0, 1, 4), 1 - 1e-6]:
                x = float(d.ppf(q))
                if not math.isfinite(x) or x == 0: continue
                D("pdf", x, float(d.pdf(x))); D("logPdf", x, float(d.logpdf(x)), floor=1e-3); D("cdf", x, float(d.cdf(x))); D("sf", x, float(d.sf(x))); D("quantile", float(q), x, tol=1e-8)
        for args, x in [((nan, 1.0), 0.5), ((-1.0, -1.0), .5), ((1.0, 1.0), nan)]: r.case("dist", "cdf", dict(dist=name, a=args[0], b=args[1], x=x), None, label="cdf, bad parameters or NaN", awkward=True)
        a, b = 2.0, 3.0; d = f(a, b)
        for x in [inf, -inf]:
            for fn, v in (("cdf", d.cdf(x)), ("sf", d.sf(x))): r.case("dist", fn, dict(dist=name, a=a, b=b, x=x), float(v), label=f"{fn} at infinity", awkward=True)
    for name in ("binom", "pois"):
        for _ in range(40):
            n, p, mu = int(g.integers(1, 400)), float(g.uniform(.01, .99)), float(10 ** g.uniform(-1, 3)); d = st.binom(n, p) if name == "binom" else st.poisson(mu)
            for k in {int(d.ppf(q)) for q in (1e-6, .1, .5, .9, 1 - 1e-6)} | {0, -1}:
                a = dict(dist=name, n=n, b=p if name == "binom" else mu, k=k)
                for fn, v in (("pmf", d.pmf(k)), ("dcdf", d.cdf(k)), ("dsf", d.sf(k))): r.case("dist", fn, a, float(v), label=f"{fn} {name}", floor=1e-290)
            for q in g.uniform(0.001, .999, 4): r.case("dist", "dquantile", dict(dist=name, n=n, b=p if name == "binom" else mu, x=float(q)), float(d.ppf(q)), label=f"dquantile {name}")
    return r.go()


def hypothesis():
    r = Num("hypothesis", "stats"); g = np.random.default_rng(3); H = lambda fn, a, want, **k: r.case("hyp", fn, a, want, floor=k.pop("floor", 1e-290), **k)
    two = lambda v: v[:2]
    alts = {"two": "two-sided", "less": "less", "greater": "greater"}
    for i in range(60):
        ties = i % 3 == 0
        x, y = g.normal(0, 1, int(g.integers(2, 40))), g.normal(.5, 2, int(g.integers(2, 40)))
        if ties: x, y = np.round(x * 2), np.round(y * 2)
        n = min(len(x), len(y)); tag = " (ties)" if ties else ""
        for a, A in alts.items():
            def t(fn, res, args):
                w = [float(res.statistic), float(res.pvalue)]; H(fn, dict(alt=a, **args), w if w[0] == w[0] and math.isfinite(w[0]) else None, pick=two)
            t("oneSampleTTest", st.ttest_1samp(x, .3, alternative=A), dict(x=x, mu=.3)); t("twoSampleTTest", st.ttest_ind(x, y, alternative=A), dict(x=x, y=y))
            t("welchTTest", st.ttest_ind(x, y, equal_var=False, alternative=A), dict(x=x, y=y)); t("pairedTTest", st.ttest_rel(x[:n], y[:n], alternative=A), dict(x=x[:n], y=y[:n]))
            exact = len(x) + len(y) <= 16 and len(set(x) | set(y)) == len(x) + len(y)
            w = st.mannwhitneyu(x, y, alternative=A, method="exact" if exact else "asymptotic")
            H("mannWhitneyU", dict(x=x, y=y, alt=a), float(w.pvalue), pick=lambda v: v[1], label=f"mannWhitneyU p{' exact' if exact else tag}")
            H("mannWhitneyU", dict(x=x, y=y, alt=a), float(w.statistic), pick=lambda v: v[0], label="mannWhitneyU statistic")
            d = x[:n] - y[:n]
            if np.any(d != 0): H("wilcoxonSignedRank", dict(x=x[:n], y=y[:n], alt=a), float(st.wilcoxon(d, alternative=A, correction=True, method="asymptotic").pvalue), pick=lambda v: v[1], label="wilcoxonSignedRank p" + tag)
            t4 = [int(v) for v in g.integers(0, 25, 4)]
            if min(t4[0] + t4[1], t4[2] + t4[3], t4[0] + t4[2], t4[1] + t4[3]) > 0: H("fisherExact2x2", dict(zip("abcd", t4), alt=a), float(st.fisher_exact([t4[:2], t4[2:]], alternative=A).pvalue), pick=lambda v: v[1], label="fisherExact2x2 p")
        gs = [g.normal(j / 3, 1, int(g.integers(2, 15))) for j in range(int(g.integers(2, 6)))]; f = st.f_oneway(*gs); H("oneWayAnova", dict(groups=gs), [float(f.statistic), float(f.pvalue)], pick=two)
        o = g.integers(5, 60, 6).astype(float); e = np.full(6, o.sum() / 6); f = st.chisquare(o, e); H("chiSquaredGoodnessOfFit", dict(x=o, y=e), [float(f.statistic), float(f.pvalue)], pick=two)
        tb = g.integers(1, 60, (int(g.integers(2, 5)), int(g.integers(2, 5)))).astype(float); f = st.chi2_contingency(tb, correction=False); H("chiSquaredIndependence", dict(groups=tb), [float(f.statistic), float(f.pvalue)], pick=two)
        ks = st.ks_2samp(x, y, method="asymp"); H("ksTestTwoSample", dict(x=x, y=y), float(ks.statistic), pick=lambda v: v[0], label="ksTestTwoSample D")
        en = math.sqrt(len(x) * len(y) / (len(x) + len(y))); lam = (en + .12 + .11 / en) * ks.statistic; H("ksTestTwoSample", dict(x=x, y=y), float(sp.kolmogorov(lam)), pick=lambda v: v[1], label="ksTestTwoSample p (Stephens)")
        p = g.uniform(0, 1, int(g.integers(1, 30))) ** 2; H("bonferroniAdjust", dict(x=p), np.minimum(1, p * len(p))); H("benjaminiHochbergFdr", dict(x=p), statsmodels.stats.multitest.multipletests(p, method="fdr_bh")[1])
    A = lambda fn, a, want=None: H(fn, dict(alt="two", **a), want, pick=two, awkward=True)
    A("oneSampleTTest", dict(x=[], mu=0.0)); A("oneSampleTTest", dict(x=[1.0], mu=0.0)); A("oneSampleTTest", dict(x=[1.0, nan, 2.0], mu=0.0)); A("oneSampleTTest", dict(x=[5.0, 5.0], mu=5.0)); A("welchTTest", dict(x=[1.0, 2.0], y=[inf, 1.0]))
    x, y = [1e200, 2e200, 4e200], [3e200, 5e200, 9e200]; f = st.ttest_ind(np.array(x) / 1e200, np.array(y) / 1e200); A("twoSampleTTest", dict(x=x, y=y), [float(f.statistic), float(f.pvalue)])
    x, y = [1e9 + 1, 1e9 + 2, 1e9 + 4], [1e9 + 3, 1e9 + 5, 1e9 + 9]; f = st.ttest_ind(x, y); A("twoSampleTTest", dict(x=x, y=y), [float(f.statistic), float(f.pvalue)])
    f = st.ttest_1samp([1e-200, 2e-200, 4e-200], 0); A("oneSampleTTest", dict(x=[1e-200, 2e-200, 4e-200], mu=0.0), [float(st.ttest_1samp([1., 2, 4], 0).statistic), float(st.ttest_1samp([1., 2, 4], 0).pvalue)])
    return r.go()


def stats_desc():
    r = Num("stats_desc", "stats"); g = np.random.default_rng(4); D = lambda fn, a, want, **k: r.case("desc", fn, a, want, floor=k.pop("floor", 1e-6), **k)
    one = {"mean": np.mean, "variance": np.var, "sampleVariance": lambda x: np.var(x, ddof=1), "stdDev": np.std, "sampleStdDev": lambda x: np.std(x, ddof=1), "skewness": st.skew, "sampleSkewness": lambda x: st.skew(x, bias=False),
           "kurtosis": st.kurtosis, "median": np.median, "iqr": st.iqr, "mad": st.median_abs_deviation}
    pair = {"covariance": lambda x, y: np.cov(x, y)[0, 1], "pearsonCorr": lambda x, y: st.pearsonr(x, y)[0], "spearmanCorr": lambda x, y: st.spearmanr(x, y)[0], "kendallTau": lambda x, y: st.kendalltau(x, y)[0]}
    for i in range(80):
        n = int(g.integers(3, 200)); x = g.normal(3, 10, n) if i % 2 else np.round(g.normal(0, 3, n)); y = x * .5 + g.normal(0, 4, n) if i % 2 else np.round(g.normal(0, 3, n))
        if len(set(x)) < 2 or len(set(y)) < 2: continue
        for k, f in one.items(): D(k, dict(x=x), float(f(x)))
        for k, f in pair.items(): D(k, dict(x=x, y=y), float(f(x, y)))
        q = float(g.uniform()); D("quantile", dict(x=x, q=q), float(np.quantile(x, q))); w = g.uniform(0, 1, n); D("weightedMean", dict(x=x, y=w), float(np.average(x, weights=w))); D("ranks", dict(x=x), st.rankdata(x))
        b = int(g.integers(1, 20)); D("histogramBins", dict(x=x, n=b), np.histogram(x, b)[0], label="histogramBins, normal data" if i % 2 else "histogramBins, whole numbers")
    big = [1e9 + v for v in (1, 2, 4, 9)]; small = [1., 2, 4, 9]
    for k in ("variance", "sampleVariance", "skewness", "kurtosis"): D(k, dict(x=big), float(one[k](small)), awkward=True, label=f"{k}, offset 1e9")
    huge = [v * 1e200 for v in small]; tiny = [v * 1e-200 for v in small]
    for lab, xs, s in (("scale 1e200", huge, 1e200), ("scale 1e-200", tiny, 1e-200)):
        for k in ("stdDev", "sampleStdDev", "mean"): D(k, dict(x=xs), float(one[k](small)) * s, floor=0.0, awkward=True, label=f"{k}, {lab}")
        for k in ("skewness", "kurtosis"): D(k, dict(x=xs), float(one[k](small)), awkward=True, label=f"{k}, {lab}")
        D("pearsonCorr", dict(x=xs, y=small[::-1]), float(st.pearsonr(small, small[::-1])[0]), awkward=True, label=f"pearsonCorr, {lab}")
    for k in one: D(k, dict(x=[]), None, awkward=True, label="empty input")
    for k in ("sampleVariance", "sampleStdDev", "skewness", "kurtosis"): D(k, dict(x=[5.0]), None, awkward=True, label="one element")
    for k in ("skewness", "kurtosis"): D(k, dict(x=[2.0] * 5), None, awkward=True, label="constant input"); D(k, dict(x=[.1] * 7), None, awkward=True, label="constant input")
    for k in one: D(k, dict(x=[1.0, nan, 3.0, 2.0]), None, awkward=True, label="NaN in the data")
    D("ranks", dict(x=[1.0, nan, 3.0]), [nan] * 3, awkward=True, label="ranks, NaN in the data"); D("spearmanCorr", dict(x=[1.0, nan, 3.0], y=[1.0, 2.0, 3.0]), None, awkward=True, label="NaN in the data"); D("kendallTau", dict(x=[1.0, nan, 3.0], y=[1.0, 2.0, 3.0]), None, awkward=True, label="NaN in the data")
    D("median", dict(x=[1.0, inf, 3.0]), 3.0, awkward=True, label="infinity in the data"); D("mean", dict(x=[1.0, inf]), inf, awkward=True, label="infinity in the data"); D("mean", dict(x=[1e308, 1e308]), None, awkward=True, label="mean that overflows when summed (NumPy gives inf; exact is 1e308)")
    r.cases.pop(); r.meta.pop(); D("mean", dict(x=[1e308, 1e308]), inf, awkward=True, label="mean of two 1e308 (NumPy: inf)")
    return r.go()


def timeseries():
    r = Num("timeseries", "stats"); g = np.random.default_rng(5); T = lambda fn, a, want, **k: r.case("series", fn, a, want, floor=1e-6, **k)
    from statsmodels.tsa.stattools import acf
    for _ in range(60):
        n = int(g.integers(3, 80)); x = g.normal(2, 5, n); s = pd.Series(x); k = int(g.integers(1, min(n, 9) + 1)); a = float(g.uniform(.05, 1)); R = s.rolling(k)
        for fn, v in dict(lag=s.shift(k), lead=s.shift(-k), diff=s.diff(k), pctChange=s.pct_change(k), rollSum=R.sum(), rollMean=R.mean(), rollMin=R.min(), rollMax=R.max(), rollStd=R.std()).items(): T(fn, dict(x=x, n=k), v.to_numpy())
        T("cumsum", dict(x=x), np.cumsum(x)); T("expandingMean", dict(x=x), s.expanding().mean().to_numpy()); T("ewma", dict(x=x, q=a), s.ewm(alpha=a, adjust=False).mean().to_numpy())
        if k < n: T("autocorr", dict(x=x, n=k), float(acf(x, nlags=k, fft=False)[k]))
    for fn in ("cumsum", "rollMean", "lag"): T(fn, dict(x=[], n=2), [], awkward=True, label="empty input")
    x = [1.0, nan, 3.0, 4.0, 5.0]; R = pd.Series(x).rolling(2)
    for fn, v in dict(rollMean=R.mean(), rollMin=R.min(), rollMax=R.max(), rollSum=R.sum(), rollStd=R.std()).items(): T(fn, dict(x=x, n=2), v.to_numpy(), awkward=True, label=f"{fn}, NaN in the window (pandas)")
    T("rollStd", dict(x=[1e9 + v for v in (1, 2, 4, 9)], n=3), pd.Series([1., 2, 4, 9]).rolling(3).std().to_numpy(), awkward=True, label="rollStd, offset 1e9")
    T("autocorr", dict(x=[2.0] * 5, n=1), None, awkward=True, label="constant input")
    return r.go()


F1 = dict(cubic=lambda x: x**3 - 2 * x - 5, cosx=lambda x: np.cos(x) - x, expm=lambda x: np.exp(x) - 1e6, flat=lambda x: (x - 1)**5, quad=lambda x: (x - 2)**2 + 1, wave=lambda x: np.sin(x) + .1 * x, sin=np.sin, gauss=lambda x: np.exp(-x * x),
          sqrt=np.sqrt, poly9=lambda x: x**9 - 3 * x**4 + 1, peak=lambda x: 1 / (1e-4 + (x - .3)**2), kink=lambda x: abs(x - .3))


def optimize():
    r = Num("optimize", "stats"); O = lambda fn, a, want, tol=ITERATIVE, **k: r.case("solve", fn, a, want, tol=tol, floor=1.0, pick=lambda v: v["x"], **k)
    for f, a, b in [("cubic", 0, 5), ("cubic", 2, 3), ("cosx", 0, 1), ("cosx", -10, 10), ("expm", 0, 100), ("sin", 2, 4), ("poly9", -2, 0), ("wave", 2, 4)]:
        z = scipy.optimize.brentq(F1[f], a, b, xtol=1e-14, rtol=1e-15)
        for fn in ("bisect", "brentRoot"): O(fn, dict(f=f, a=float(a), b=float(b)), z, tol=DIRECT)
        if f in ("cubic", "cosx", "expm"): O("newton1d", dict(f=f, a=float(b)), z, tol=DIRECT)
    for f, a, b in [("quad", 0, 5), ("quad", -100, 100), ("sin", 3, 7), ("wave", 3, 6), ("kink", 0, 1), ("gauss", 1, 3)]:
        z = 3.0 if f == "gauss" else scipy.optimize.minimize_scalar(F1[f], bounds=(a, b), method="bounded", options=dict(xatol=1e-12)).x
        for fn in ("goldenSection", "brentMin"): O(fn, dict(f=f, a=float(a), b=float(b)), float(z), tol=1e-5)
    near = {"rosen": [(1, 1)], "bowl": [tuple(np.linalg.solve([[2, 1], [1, 20]], [6, -20]))], "himmel": [(3, 2), (-2.805118086952745, 3.131312518250573), (-3.779310253377747, -3.283185991286170), (3.584428340330492, -1.848126526964404)]}
    for f, starts in dict(rosen=[(-1.2, 1), (0, 0), (2, 2)], bowl=[(0, 0), (50, -50)], himmel=[(0, 0), (4, 4), (-3, 3), (-4, -4)]).items():
        for s in starts:
            dist = lambda v, f=f: min(max(abs(a - b) for a, b in zip(v, p)) for p in near[f])
            for fn in ("nelderMead", "bfgs"): O(fn, dict(f=f, x=list(map(float, s))), dist, tol=1e-4)
            r.case("solve", "gradientDescent", dict(f=f, x=list(map(float, s))), lambda v, dist=dist: 0.0 if not v["conv"] else dist(v["x"]), tol=1e-4, label="gradientDescent: right, or reported as not converged")
    for fn in ("bisect", "brentRoot"):
        for a, b in [(3.0, 5.0), (5.0, 0.0), (nan, 1.0), (0.0, inf)]: r.case("solve", fn, dict(f="cubic", a=a, b=b), lambda v: 0.0 if not v["conv"] else inf, label="bad bracket is not reported as converged", awkward=True)
    return r.go()


def ode():
    r = Num("ode", "stats"); Q = lambda fn, a, want, **k: r.case("solve", fn, a, want, floor=k.pop("floor", 1e-6), **k)
    for f, a, b in [("sin", 0, 3), ("gauss", -2, 2), ("poly9", -1, 1.5), ("cubic", 3, -1), ("wave", 0, 10), ("quad", 0, 1)]:
        for n in (2, 10, 100): x = np.linspace(a, b, n + 1); Q("trapezoid", dict(f=f, a=float(a), b=float(b), n=n), float(np.trapezoid(F1[f](x), x))); Q("simpson", dict(f=f, a=float(a), b=float(b), n=n), float(scipy.integrate.simpson(F1[f](x), x=x)))
        Q("gaussLegendre5", dict(f=f, a=float(a), b=float(b)), float(scipy.integrate.fixed_quad(F1[f], a, b, n=5)[0]))
    for f, a, b in [("sin", 0, 3), ("gauss", -5, 5), ("poly9", -1, 1.5), ("cubic", 3, -1), ("wave", 0, 50), ("sqrt", 0, 1), ("peak", 0, 1), ("kink", 0, 1)]:
        Q("adaptiveSimpson", dict(f=f, a=float(a), b=float(b)), float(scipy.integrate.quad(F1[f], a, b, epsabs=1e-13, epsrel=1e-13, limit=2000, points=[.3] if f in ("kink", "peak") else None)[0]))
    R = dict(decay=lambda t, y: [-2 * y[0]], osc=lambda t, y: [y[1], -y[0]], forced=lambda t, y: [np.cos(t) - y[0]], lotka=lambda t, y: [1.5 * y[0] - y[0] * y[1], y[0] * y[1] - 3 * y[1]], blow=lambda t, y: [y[0] * y[0]])
    for f, a, b, y in [("decay", 0, 3, [1.0]), ("osc", 0, 20, [1.0, 0.0]), ("osc", 5, -5, [0.0, 1.0]), ("forced", 0, 10, [2.0]), ("lotka", 0, 10, [10.0, 5.0]), ("blow", 0, .9, [1.0])]:
        z = scipy.integrate.solve_ivp(R[f], (a, b), y, method="DOP853", rtol=1e-13, atol=1e-14).y[:, -1]
        Q("rk45", dict(f=f, a=float(a), b=float(b), x=y), z, tol=1e-7, pick=lambda v: v["y"], label="rk45DormandPrince at rtol 1e-10"); Q("rk4Solve", dict(f=f, a=float(a), b=float(b), x=y, n=20000), z, tol=1e-7, pick=lambda v: v["y"], label="rk4Solve, 20000 steps")
    r.case("solve", "rk45", dict(f="blow", a=0.0, b=2.0, x=[1.0]), lambda v: 0.0 if not v["ok"] else inf, label="rk45 past a singularity is not reported as success", awkward=True)
    for a, b in [(nan, 1.0), (0.0, inf)]: Q("adaptiveSimpson", dict(f="sin", a=a, b=b), None, awkward=True, label="bad interval")
    return r.go()


def signals():
    r = Num("fft_dsp", "arrays"); g = np.random.default_rng(6); S = lambda fn, a, want, **k: r.case("signal", fn, a, want, floor="norm", **k)
    ri = lambda z: [[float(v.real), float(v.imag)] for v in z]
    for n in [1, 2, 3, 4, 5, 7, 8, 12, 16, 31, 64, 100, 128, 257, 1024]:
        x, y = g.normal(size=n), g.normal(size=n); S("fft", dict(x=x, y=y), ri(np.fft.fft(x + 1j * y))); S("ifft", dict(x=x, y=y), ri(np.fft.ifft(x + 1j * y))); S("rfft", dict(x=x, y=[]), ri(np.fft.rfft(x)))
        S("fftFreqs", dict(n=n, a=48000.0), np.fft.fftfreq(n, 1 / 48000)); S("hann", dict(n=n), np.hanning(n)); S("hamming", dict(n=n), np.hamming(n)); S("blackman", dict(n=n), np.blackman(n))
        h = g.normal(size=int(g.integers(1, 12)))
        for m in ("full", "same", "valid"): S("convolve", dict(x=x, y=h, mode=m), np.convolve(x, h, m), label=f"convolve {m}"); S("correlate", dict(x=x, y=h, mode=m), np.correlate(x, h, m), label=f"correlate {m}")
        S("filterFir", dict(x=x, y=h), scipy.signal.lfilter(h, [1.0], x)); S("rms", dict(x=x), float(np.sqrt(np.mean(x * x))))
        for o in (1, 2, 5, 50): S("resampleLinear", dict(x=x, n=o), np.interp(np.linspace(0, n - 1, o), np.arange(n), x) if o > 1 else [x[0]])
    for kind in ("low", "high", "band", "notch"):
        for _ in range(15):
            fs = float(g.choice([8000, 44100, 48000])); f0, q = float(g.uniform(.01, .48) * fs), float(g.uniform(.2, 12)); w = 2 * math.pi * f0 / fs; al = math.sin(w) / 2 / q; c = math.cos(w)
            b = dict(low=[(1 - c) / 2, 1 - c, (1 - c) / 2], high=[(1 + c) / 2, -1 - c, (1 + c) / 2], band=[al, 0, -al], notch=[1, -2 * c, 1])[kind]; a = [1 + al, -2 * c, 1 - al]; b, a = np.array(b) / a[0], np.array(a) / a[0]
            x = g.normal(size=60); f = float(g.uniform(0, fs / 2)); A = dict(kind=kind, a=f0, b=fs, q=q, x=x, f=f)
            S("biquad", A, [*b, *a[1:]], pick=lambda v: v["coef"], label=f"{kind} biquad coefficients (RBJ formulas)"); S("biquad", A, scipy.signal.lfilter(b, a, x), pick=lambda v: v["out"], label="filterBiquad: scipy lfilter")
            r.case("signal", "biquad", A, float(abs(scipy.signal.freqz(b, a, [f], fs=fs)[1][0])), pick=lambda v: v["mag"], floor=1e-3, label="biquadMagnitude: scipy freqz")
    for fn in ("fft", "rfft", "hann"): S(fn, dict(x=[], y=[], n=0), [], awkward=True, label="empty input")
    return r.go()


def linalg():
    r = Num("linalg", "arrays"); g = np.random.default_rng(7); M = lambda fn, a, want, **k: r.case("matrix", fn, a, want, floor=k.pop("floor", "norm"), **k)
    arr = lambda v: np.array(v, dtype=float); nm = lambda a: max(np.max(np.abs(a)), 1e-300)
    def factor(A, kind):
        def f(v):
            if kind == "qr": q, R = map(arr, v); return max(nm(q @ R - A) / nm(A), nm(q.T @ q - np.eye(q.shape[1])), nm(np.tril(R, -1)) / nm(A))
            if kind == "eig": w, V = map(arr, v); return max(nm(A @ V - V * w) / nm(A), nm(V.T @ V - np.eye(len(w))), nm(w - np.linalg.eigvalsh(A)[::-1]) / nm(A))
            u, s, vt = map(arr, v); return max(nm(u * s @ vt - A) / nm(A), nm(u.T @ u - np.eye(len(s))), nm(vt @ vt.T - np.eye(len(s))), nm(s - np.linalg.svd(A)[1]) / nm(s))
        return f
    for n in [1, 2, 3, 5, 8, 15]:
        for _ in range(8):
            A, b, T = g.normal(size=(n, n)), g.normal(size=n), g.normal(size=(n + 4, n)); P, Y = A @ A.T + n * np.eye(n), A + A.T; k = np.linalg.cond(A)
            M("det", dict(m=A), float(np.linalg.det(A))); M("solve", dict(m=A, y=b), np.linalg.solve(A, b)); M("inv", dict(m=A), np.linalg.inv(A)); M("cholesky", dict(m=P), np.linalg.cholesky(P)); M("cond", dict(m=A), float(k)); M("rank", dict(m=A), n)
            M("leastSquares", dict(m=T, y=g.normal(size=n + 4)), None); t = r.meta.pop(); T_, y_ = t[1]["m"], t[1]["y"]; r.meta.append((t[0], t[1], np.linalg.lstsq(T_, y_)[0], *t[3:]))
            M("qr", dict(m=T), factor(T, "qr")); M("eigenSymmetric", dict(m=Y), factor(Y, "eig"))
            for W in (A, T, T.T): M("svd", dict(m=W), factor(W, "svd"))
    lab = lambda s: dict(awkward=True, label=s)
    S = [[1., 2], [2, 4]]; M("solve", dict(m=S, y=[1., 2]), None, **lab("singular: solve, inv refuse")); M("inv", dict(m=S), None, **lab("singular: solve, inv refuse")); M("det", dict(m=S), 0.0, **lab("singular: det 0, rank 1")); M("rank", dict(m=S), 1, **lab("singular: det 0, rank 1"))
    M("cholesky", dict(m=[[1., 2], [2, 1]]), None, **lab("cholesky of an indefinite matrix refused")); M("solve", dict(m=[[1., nan], [2, 1]], y=[1., 1]), None, **lab("NaN in the matrix")); M("inv", dict(m=[[1., inf], [2, 1]]), None, **lab("infinity in the matrix"))
    H = scipy.linalg.hilbert(8); M("svd", dict(m=H), factor(H, "svd"), **lab("svd of the 8x8 Hilbert matrix")); M("cond", dict(m=H), float(np.linalg.cond(H)), tol=1e-5, **lab("cond of the 8x8 Hilbert matrix"))
    D = [[1e-20, 0.], [0, 1.]]; M("solve", dict(m=D, y=[1e-20, 1.]), [1.0, 1.0], **lab("solve diag(1e-20, 1), exact answer (1, 1)")); M("det", dict(m=D), 1e-20, floor=0.0, **lab("det of diag(1e-20, 1)"))
    for s in (1e-200, 1e200): B = np.array([[2., 1], [1, 3]]); M("solve", dict(m=B * s, y=np.array([1., 2]) * s), np.linalg.solve(B, [1., 2]), **lab(f"solve, scale {s:g}")); M("svd", dict(m=B * s), factor(B * s, "svd"), **lab(f"svd, scale {s:g}")); M("eigenSymmetric", dict(m=B * s), factor(B * s, "eig"), **lab(f"eigenSymmetric, scale {s:g}"))
    return r.go()


def glm():
    r = Num("glm", "arrays"); g = np.random.default_rng(8)
    def G(fn, a, res, parts, tol=1e-8, **k):
        for key, w in parts.items(): r.case("model", fn, a, w, tol=tol, floor=1e-290 if key == "p" else 1e-3, pick=lambda v, key=key: v[key], label=f"{fn} {key}", **k)
    for i in range(25):
        n, p = int(g.integers(12, 120)), int(g.integers(1, 5)); X = np.column_stack([np.ones(n), g.normal(size=(n, p))]); beta = g.normal(size=p + 1) / 2; eta = X @ beta; y = eta + g.normal(size=n); w = g.uniform(.2, 3, n)
        full = lambda f: dict(coefs=f.params, se=f.bse, stat=f.tvalues, p=f.pvalues)
        f = sm.OLS(y, X).fit(); G("fitOls", dict(m=X, y=y), f, {**full(f), "r2": f.rsquared, "adjr2": f.rsquared_adj, "deviance": f.ssr})
        r.case("model", "fitOls", dict(m=X, y=y), [f.aic + 2, f.bic + math.log(n)], tol=1e-8, floor=1e-3, pick=lambda v: [v["aic"], v["bic"]], label="fitOls aic, bic: statsmodels plus one parameter for the variance")
        f = sm.WLS(y, X, w).fit(); G("fitWls", dict(m=X, y=y, w=w), f, {**full(f), "r2": f.rsquared})
        r.case("model", "fitWls", dict(m=X, y=y, w=w), [f.aic + 2, f.bic + math.log(n)], tol=1e-8, floor=1e-3, pick=lambda v: [v["aic"], v["bic"]], label="fitWls aic, bic: statsmodels plus one parameter for the variance")
        r.case("model", "fitWls", dict(m=X, y=y, w=w), [f.aic + 2 + np.sum(np.log(w)), f.bic + math.log(n) + np.sum(np.log(w))], tol=1e-8, floor=1e-3, pick=lambda v: [v["aic"], v["bic"]], label="fitWls aic, bic: the same without the weights' term sum(log w)")
        a = float(g.uniform(.1, 20)); G("fitRidge", dict(m=X, y=y, alpha=a), None, dict(coefs=sklearn.linear_model.Ridge(alpha=a, fit_intercept=False, solver="cholesky").fit(X, y).coef_))
        a = float(g.uniform(.01, .4)); G("fitLasso", dict(m=X, y=y, alpha=a), None, dict(coefs=sklearn.linear_model.Lasso(alpha=a, fit_intercept=False, tol=1e-14, max_iter=10**6).fit(X, y).coef_), tol=1e-6)
        yb = (g.uniform(size=n) < 1 / (1 + np.exp(-eta))).astype(float)
        if 3 < yb.sum() < n - 3 and n > 40:
            f = sm.GLM(yb, X, sm.families.Binomial()).fit(tol=1e-14, maxiter=200); G("fitLogistic", dict(m=X, y=yb), f, {**full(f), "aic": f.aic, "bic": f.bic_llf, "deviance": f.deviance}, tol=ITERATIVE)
        yp = g.poisson(np.exp(np.clip(eta, -3, 3))).astype(float)
        if yp.sum() > 5: f = sm.GLM(yp, X, sm.families.Poisson()).fit(tol=1e-14, maxiter=200); G("fitPoisson", dict(m=X, y=yp), f, {**full(f), "aic": f.aic, "bic": f.bic_llf, "deviance": f.deviance}, tol=ITERATIVE)
    X = [[1., 1], [1, 2], [1, 3], [1, 4]]
    bad = lambda fn, a, lab: r.case("model", fn, a, None, awkward=True, label=lab, pick=lambda v: v["coefs"][0])
    bad("fitOls", dict(m=[[1., 2], [1, 2], [1, 2]], y=[1., 2, 3]), "collinear columns refused"); bad("fitOls", dict(m=X, y=[1., nan, 2, 3]), "NaN in y refused"); bad("fitOls", dict(m=X[:2], y=[1., 2, 3]), "length mismatch refused")
    r.case("model", "fitLogistic", dict(m=X, y=[0., 0, 1, 1]), lambda v: 0.0 if not v["conv"] else inf, awkward=True, label="logistic with perfect separation is not reported as converged"); r.case("model", "fitLogistic", dict(m=X, y=[0., .5, 2, 1]), None, awkward=True, label="logistic with y = 2 refused", pick=lambda v: v["coefs"][0]); r.case("model", "fitPoisson", dict(m=X, y=[1., -2, 3, 1]), None, awkward=True, label="poisson with a negative count refused", pick=lambda v: v["coefs"][0])
    return r.go()


def survival():
    r = Num("survival", "arrays"); g = np.random.default_rng(9); S = lambda fn, a, want, **k: r.case("surv", fn, a, want, floor=k.pop("floor", 1e-6), **k)
    from statsmodels.duration.hazard_regression import PHReg
    for i in range(60):
        n = int(g.integers(8, 90)); x = g.exponential(10, n); x = np.ceil(x) if i % 2 else x; e = g.uniform(size=n) < .7; m = int(g.integers(8, 90)); y = g.exponential(14, m); y = np.ceil(y) if i % 2 else y; f = g.uniform(size=m) < .7
        if not e.any() or not f.any(): continue
        tag = " (ties)" if i % 2 else ""
        km = lifelines.KaplanMeierFitter().fit(x, e); tb = km.event_table; ts = [t for t in tb.index if tb.observed[t] > 0]; sf = km.survival_function_.iloc[:, 0]; ci = km.confidence_interval_
        S("km", dict(x=x, e=e, ci="loglog"), [[t, float(tb.at_risk[t]), float(tb.observed[t]), float(sf[t])] for t in ts], pick=lambda v: [q[:4] for q in v["curve"]], label="kaplanMeier curve")
        inner = [t for t in ts if 0 < sf[t] < 1]
        S("km", dict(x=x, e=e, ci="loglog"), [[float(v) for v in ci.loc[t]] for t in inner], pick=lambda v: [q[5:7] for q in v["curve"] if 0 < q[3] < 1], label="kaplanMeier log-log interval")
        md = km.median_survival_time_; S("km", dict(x=x, e=e, ci="loglog"), float(md) if math.isfinite(md) else nan, pick=lambda v: v["median"], label="median survival")
        lr = lifelines.statistics.logrank_test(x, y, e, f); S("logrank", dict(x=x, e=e, y=y, f=f), [float(lr.test_statistic), float(lr.p_value)], label="logRankTest" + tag)
        z = g.normal(size=n); ph = PHReg(x, z[:, None], status=e.astype(int), ties="breslow").fit(); S("cox", dict(x=x, e=e, z=z), [float(ph.params[0]), float(ph.bse[0]), float(ph.tvalues[0]), float(ph.pvalues[0])], tol=ITERATIVE, floor=1e-3, pick=lambda v: v["v"], label="coxPh1d (Breslow): statsmodels" + tag)
    N = lambda fn, a, lab: S(fn, a, None, awkward=True, label=lab, pick=lambda v: 1.0)
    N("km", dict(x=[], e=[]), "empty, negative or NaN times refused"); N("km", dict(x=[-1.0], e=[True]), "empty, negative or NaN times refused"); N("km", dict(x=[nan], e=[True]), "empty, negative or NaN times refused"); N("cox", dict(x=[1., 2, 3], e=[False] * 3, z=[1., 2, 3]), "cox without events refused")
    S("cox", dict(x=[1., 2, 3, 4], e=[True] * 4, z=[4., 3, 2, 1]), lambda v: 0.0 if not v["conv"] else inf, awkward=True, label="cox with a perfectly ordered covariate (no finite answer) is not reported as converged")
    return r.go()


def learning():
    r = Num("ml", "arrays"); g = np.random.default_rng(10); M = lambda fn, a, want, **k: r.case("metric", fn, a, want, floor=1e-6, **k); L = lambda fn, a, want, **k: r.case("learn", fn, a, want, floor=k.pop("floor", 1e-6), **k)
    canon = lambda v: [{c: i for i, c in enumerate(dict.fromkeys(v))}[c] for c in v]
    for i in range(50):
        n = int(g.integers(10, 80)); t = g.uniform(size=n) < .4; s = np.clip(t * .3 + g.uniform(0, .7, n), 0, 1); s = np.round(s, 1) if i % 2 else s
        if t.all() or not t.any(): continue
        u = s > .5; M("rocAuc", dict(t=t, x=s), skm.roc_auc_score(t, s)); pr, rc, _ = skm.precision_recall_curve(t, s); M("prAuc", dict(t=t, x=s), skm.auc(rc, pr)); M("brierScore", dict(t=t, x=s), skm.brier_score_loss(t, s))
        M("logLoss", dict(t=t, x=np.clip(s, .01, .99)), skm.log_loss(t, np.clip(s, .01, .99)))
        if u.any() and not u.all() and (u & t).any(): M("class", dict(t=t, u=u), [skm.accuracy_score(t, u), skm.precision_score(t, u), skm.recall_score(t, u), skm.f1_score(t, u), skm.fbeta_score(t, u, beta=2), skm.matthews_corrcoef(t, u)], label="accuracy, precision, recall, F1, F2, MCC")
        x, y = g.normal(5, 2, n), g.normal(5, 2, n)
        for k, f in dict(mse=skm.mean_squared_error, rmse=skm.root_mean_squared_error, mae=skm.mean_absolute_error, mape=skm.mean_absolute_percentage_error, r2=skm.r2_score, huber=lambda a, b: np.mean(sp.huber(1.0, a - b))).items(): M(k, dict(x=x, y=y), float(f(x, y)))
        P = g.normal(size=(n, 3)) * [3, 2, 1] + (t[:, None] * 4); eps = float(g.uniform(.8, 3)); mn = int(g.integers(2, 6)); db = sklearn.cluster.DBSCAN(eps=eps, min_samples=mn).fit(P)
        core = set(db.core_sample_indices_)
        def dbs(v, db=db, core=core, P=P, eps=eps):  # border points may belong to any neighbouring cluster
            a, b = list(map(int, v)), db.labels_; mp_ = {}
            return 0.0 if all((x == -1) == (y == -1) for x, y in zip(a, b)) and all(mp_.setdefault(a[j], b[j]) == b[j] for j in core) and len(set(mp_.values())) == len(mp_) else inf
        L("dbscan", dict(rows=P, a=eps, k=mn), dbs); L("silhouette", dict(rows=P, t=t), skm.silhouette_score(P, t)); k = int(g.integers(1, 6)); L("single", dict(rows=P, k=k), canon(list(sklearn.cluster.AgglomerativeClustering(k, linkage="single").fit(P).labels_)))
        best = sklearn.cluster.KMeans(2, n_init=20, random_state=0).fit(P).inertia_
        def km(v, P=P):
            c, l = np.array(v["centroids"]), np.array(v["labels"], dtype=int); d = ((P[:, None] - c) ** 2).sum(-1); return max(abs(d.min(1).sum() - v["inertia"]) / v["inertia"], float(np.max(np.abs(c - [P[l == j].mean(0) for j in range(len(c))]))), 0.0 if (d.argmin(1) == l).all() else inf)
        L("kmeans", dict(rows=P, k=3, n=i), km, label="kmeans: inertia, centroids and labels agree with each other"); L("kmeans", dict(rows=P, k=2, n=i), lambda v, b=best: v["inertia"] / b - 1, tol=.10, label="kmeans: inertia within 10% of best of 20 (scikit-learn)")
        pc = sklearn.decomposition.PCA(2).fit(P)
        L("pca", dict(rows=P, k=2), lambda v, pc=pc, P=P: max(err(v["var"], list(pc.explained_variance_), 0.0), float(np.max(np.abs(np.abs(np.array(v["comp"])) - np.abs(pc.components_)))), float(np.max(np.abs(np.abs(np.array(v["out"])) - np.abs(pc.transform(P)))))), tol=ITERATIVE)
        c = x[:, None]; L("standard", dict(x=x), skp.StandardScaler().fit_transform(c)[:, 0]); L("minmax", dict(x=x), skp.MinMaxScaler((-1, 1)).fit_transform(c)[:, 0]); L("robust", dict(x=x), skp.RobustScaler().fit_transform(c)[:, 0]); L("l2", dict(x=x), x / np.linalg.norm(x))
        def part(v, n=n, each=True):
            te = [j for a in v for j in a[1]]; return 0.0 if all(sorted(a[0] + a[1]) == list(range(n)) for a in v) and (not each or sorted(te) == list(range(n))) else inf
        kf = int(g.integers(2, 7)); L("kfold", dict(n=n, k=kf, shuffle="yes"), part, label="kFoldSplit shuffled: folds partition the rows"); from sklearn.model_selection import KFold
        L("kfold", dict(n=n, k=kf), [[list(a), list(b)] for a, b in KFold(kf).split(range(n))], label="kFoldSplit unshuffled: scikit-learn KFold") if False else r.case("learn", "kfold", dict(n=n, k=kf, shuffle="no"), lambda v, n=n, kf=kf: 0.0 if [[list(map(int, a)), list(map(int, b))] for a, b in v] == [[a.tolist(), b.tolist()] for a, b in KFold(kf).split(range(n))] else inf, label="kFoldSplit unshuffled: scikit-learn KFold")
        lb = [["a", "b"][int(q)] for q in t]; L("strat", dict(labels=lb, k=2), lambda v, n=n, lb=lb: max(part(v, n), 0.0 if max(abs(sum(lb[j] == "a" for j in v[0][1]) - sum(lb[j] == "a" for j in v[1][1])), 0) <= 1 else inf), label="stratifiedKFold: balanced partition"); L("tts", dict(n=n, a=.25, k=i), lambda v, n=n: 0.0 if sorted(v[0] + v[1]) == list(range(n)) and abs(len(v[1]) - .25 * n) <= 1 else inf, label="trainTestSplit: a partition of the right size")
    M("rocAuc", dict(t=[True, True], x=[.1, .2]), None, awkward=True, label="one class refused"); M("rocAuc", dict(t=[], x=[]), None, awkward=True, label="empty refused"); M("r2", dict(x=[1., 1], y=[1., 2]), None, awkward=True, label="r2 of constant data refused")
    M("logLoss", dict(t=[True, False], x=[0.0, 1.0]), -math.log(1e-15), awkward=True, label="logLoss, wrong and certain, eps 1e-15", tol=1e-3); L("standard", dict(x=[3.0] * 4), [0.0] * 4, awkward=True, label="scaling constant data gives zeros"); L("l2", dict(x=[3e200, 4e200]), [.6, .8], awkward=True, label="l2Normalize, scale 1e200")
    return r.go()


ALL = [special_math, distributions, hypothesis, stats_desc, timeseries, optimize, ode, signals, linalg, glm, survival, learning]
if __name__ == "__main__":
    want = [a for a in sys.argv[1:] if a != "-v"]
    for f in ALL:
        if want and f.__name__ not in want: continue
        print("==", f.__name__); f().finish()
