# Results

Run on 2026-12-29 with `AILANG v1.8.0` and Python 3.14.5. Written by `run.sh`; the notes are by hand.

**differs** means at least one case gave another answer than the reference; the note says which. Some are limits the package documents.
Largest error is relative, over ordinary inputs, for functions where every case agreed. Awkward inputs (overflow, NaN, singular) are counted but not included in it.

| Package | Version | Compared with | Cases | Differ | Largest error | Verdict | Note |
|---|---|---|---:|---:|---|---|---|
| secretbox | 0.1.2 | Project Wycheproof (AES-GCM, HKDF, PBKDF2); cryptography; hashlib | 2205 | 3 | exact | differs | `openString` returns Ok for text that is not UTF-8. All tampered boxes refused. |
| jwt_sign | 0.2.0 | Project Wycheproof (HMAC, Ed25519, JWS); PyJWT both ways | 1323 | 2 | exact | differs | Stricter than the suite: refuses a stray `?` in base64url (2 vectors). |
| s3_sigv4 | 0.1.2 | AWS signature test suite; botocore | 368 | 12 | exact | differs | Only the suite's path-normalising cases differ, and S3 does not normalise paths. |
| toml | 0.2.0 | toml-test (TOML 1.0 list); tomli | 884 | 6 | exact | differs | Only the 6 documents that are not UTF-8 differ: this suite turns bytes into text before the package sees them, with U+FFFD for bad bytes. |
| markdown | 0.1.1 | CommonMark 0.31.2 examples; hostile-text fuzz | 4093 | 555 | exact | differs | A subset by design; see the section table. No hostile text got through. |
| semver | 0.1.1 | semver.org grammar and order; python-semver; npm semver | 2350 | 20 | exact | differs | Only version numbers above 64 bits differ. |
| csv | 0.1.2 | RFC 4180 cases; Python csv | 620 | 0 | exact | matches |  |
| csv_stream | 0.2.1 | Python csv | 317 | 1 | exact | differs | Refuses files whose lines end in a bare carriage return (1 case). |
| msgpack | 0.1.2 | msgpack-python | 2123 | 4 | exact | differs | Strings that are not UTF-8 are not refused (documented). |
| special_math | 0.2.0 | mpmath; SciPy | 2670 | 0 | 1.3e-11 | matches |  |
| distributions | 0.1.2 | SciPy; mpmath | 10232 | 0 | 5.5e-11 | matches |  |
| hypothesis | 0.3.0 | SciPy; statsmodels | 1867 | 2 | 6.6e-14 | differs | t tests on values near 1e200 or 1e-200 are refused with an error (documented); an answer exists. |
| stats_desc | 0.2.0 | NumPy; SciPy | 1572 | 10 | 1.0e-12 | differs | Standard deviation, skewness and kurtosis overflow at 1e200 and 1e-200. Median with an infinity gives NaN. One histogram value on a bin edge falls in the next bin. |
| timeseries | 0.1.1 | pandas; statsmodels | 790 | 0 | 3.4e-13 | matches |  |
| optimize | 0.2.0 | SciPy | 68 | 0 | 3.8e-07 | matches | `gradientDescent` stops short on Rosenbrock's function and says so. |
| ode | 0.2.0 | SciPy; exact solutions | 65 | 0 | 2.8e-10 | matches |  |
| fft | 0.1.1 | NumPy | 60 | 0 | 8.3e-14 | matches |  |
| dsp | 0.1.2 | NumPy; SciPy | 408 | 0 | 4.7e-14 | matches |  |
| linalg | 0.1.2 | NumPy; SciPy | 593 | 4 | 1.0e-13 | differs | `svd` at scale 1e200 or 1e-200 returns factors that are not orthogonal. `solve` and `det` treat diag(1e-20, 1) as singular. |
| glm | 0.2.0 | statsmodels; scikit-learn | 721 | 0 | 1.1e-07 | matches | AIC and BIC count the variance as a parameter, statsmodels does not (documented); compared with that allowed for. |
| survival | 0.1.1 | lifelines; statsmodels | 305 | 0 | 2.4e-13 | matches |  |
| ml_metrics | 0.1.2 | scikit-learn | 554 | 0 | 7.7e-15 | matches |  |
| ml_cluster | 0.1.2 | scikit-learn | 250 | 1 | 5.3e-16 | differs | One start of k-means ended 14% above the best of 20 scikit-learn starts; expected of a single start. |
| ml_preprocess | 0.1.2 | scikit-learn | 252 | 0 | 5.8e-13 | matches |  |
| ml_split | 0.1.1 | scikit-learn; properties | 200 | 0 | 0.0e+00 | matches |  |
| cron | 0.1.1 | croniter | 618 | 0 | exact | matches |  |
| timezone | 0.1.2 | Python zoneinfo; numpy.busday_* | 11139 | 39 | exact | differs | `startOfDayInTz` and `endOfDayInTz` fail on some days whose midnight or 23:59 is skipped, because `std/datetime` refuses that time (28 cases, documented). `isDst` differs in 11 unusual cases. |
| uri | 0.3.0 | RFC 3986 and 6570 examples; urllib | 429 | 0 | exact | matches |  |
| text_metrics | 0.2.1 | rapidfuzz | 5684 | 36 | below 1e-12 | differs | `jaroWinkler` has no 0.7 threshold; without it, all agree. |
| css_select | 0.1.2 | soupsieve | 1240 | 18 | exact | differs | Only the root as `:first-child` differs (Selectors 3 against 4). |
| diff | 0.2.0 | longest common subsequence; the patch program; difflib | 822 | 0 | exact | matches |  |
| raster | 0.1.2 | Pillow; zlib | 965 | 0 | exact | matches |  |
| graph_algo | 0.1.1 | networkx | 1494 | 0 | exact | matches | Uses graph_core for every graph. |

## Before and after the fixes

The packages whose behaviour changed after the first run of 28 December 2026. Before: the versions of that day, run again on 29 December 2026 with AILANG 1.8.0. Their results are the same as on 1.7.0, so the changes come from the packages.

| Package | Before | Differ | After | Differ | What changed |
|---|---|---:|---|---:|---|
| uri | 0.1.0 | 21 of 429 | 0.3.0 | 0 of 429 | `mailto:`, `urn:`, `tel:`, `user:pw@`, `file:///` and queries now come back as written; all RFC 3986 examples agree. 0.2.0 is also a security fix, see its changelog; that part is not tested here. |
| toml | 0.1.1 | 139 of 861 | 0.2.0 | 6 of 884 | All 460 invalid documents refused (355 before); all 19 with dates read with the right values; output with control characters is valid. |
| diff | 0.1.0 | 83 of 822 | 0.2.0 | 0 of 822 | The `patch` program accepts all 111 patches (28 before). |
| distributions | 0.1.1 | 103 of 10232 | 0.1.2 | 0 of 10232 | Quantiles of chi-squared, gamma, beta and F agree to 9e-13; so do the tails of F and beta. |
| timezone | 0.1.0 | 67 of 11139 | 0.1.2 | 39 of 11139 | End of day is the later 23:59:59 when it happens twice. What is left: skipped midnights (`std/datetime`) and `isDst`. |
| glm | 0.1.2 | 25 of 721 | 0.2.0 | 0 of 721 | `fitWls` AIC and BIC include the term for the weights. |
| dsp | 0.1.0 | 2 of 408 | 0.1.2 | 0 of 408 | `correlate` in Same mode agrees when the first signal is the shorter. |
| csv | 0.1.0 | 24 of 620 | 0.1.2 | 0 of 620 | A row holding one empty field is kept. |
| csv_stream | 0.1.0 | 281 of 317 | 0.2.1 | 1 of 317 | Line breaks inside quotes are read; lines of only spaces are kept. |
| stats_desc | 0.1.0 | 15 of 1572 | 0.2.0 | 10 of 1572 | NaN is no longer ignored by ranks and rank correlations; `pearsonCorr` works at 1e200 and 1e-200. |
| ml_preprocess | 0.1.0 | 36 of 252 | 0.1.2 | 0 of 252 | PCA agrees to 2e-13 (4e-6 before); `l2Normalize` works at 1e200. |
| hypothesis | 0.2.0 | 2 of 1867 | 0.3.0 | 2 of 1867 | The two-sample t test near 1e200 gives an error; it gave Ok with NaN and p = 0. Still counted, because an answer exists. |
| jwt_sign | 0.1.0 | 2 of 1323 | 0.2.0 | 2 of 1323 | HMAC keys shorter than RFC 7518 asks for are refused, see its changelog; not tested here. The 2 are the package being stricter than the suite. |
| ml_metrics | 0.1.1 | 0 of 554 | 0.1.2 | 0 of 554 | `rocAuc` and `prAuc` with NaN scores, see its changelog; not tested here. |
| ml_cluster | 0.1.0 | 1 of 250 | 0.1.2 | 1 of 250 | NaN and infinite coordinates are refused, see its changelog; not tested here. |

The other packages give the same counts as before: secretbox, s3_sigv4, markdown, semver, msgpack, special_math, timeseries, optimize, ode, fft, linalg, survival, ml_split, cron, text_metrics, css_select, raster, graph_algo.

Two checks changed with the fixes:

- **diff**: the first version of the patch check left the final newline out of the text given to the package but put it in the file. That hid most of the fault: it counted 24 failures, all without context lines. With the newline in both, 0.1.0 fails 83 of 111 patches, at every context size.
- **glm**: a check that only described the old fault (AIC and BIC agree once the term for the weights is left out) is gone. It is not in either count.

Used by other checks but not compared on their own: graph_core 0.1.1, ndarray 0.1.2.

**Not checked:** bigquery, color, config, decode, deque, dotenv, duckdb, duration, format_num, http_helpers, iter_ext, path, plot_spec, pqueue, prng, retry, scales, sql_builder, sqlite_worker, svg_plot, table_clean, table_core, table_fmt, table_reshape, table_verbs, template, terminal_ui, testing_utils, worker_rpc.

## CommonMark examples by section

"Unsupported" examples need a feature the package does not list.

| Section | Match | Unsupported | Wrong |
|---|---:|---:|---:|
| Tabs | 2 | 7 | 2 |
| Backslash escapes | 6 | 5 | 2 |
| Entity and numeric character references | 4 | 12 | 1 |
| Precedence | 1 | 0 | 0 |
| Thematic breaks | 16 | 2 | 1 |
| ATX headings | 17 | 1 | 0 |
| Setext headings | 11 | 15 | 1 |
| Indented code blocks | 3 | 9 | 0 |
| Fenced code blocks | 9 | 2 | 18 |
| HTML blocks | 0 | 44 | 0 |
| Link reference definitions | 4 | 22 | 1 |
| Paragraphs | 7 | 1 | 0 |
| Blank lines | 1 | 0 | 0 |
| Block quotes | 16 | 4 | 5 |
| List items | 22 | 16 | 10 |
| Lists | 7 | 4 | 15 |
| Inlines | 1 | 0 | 0 |
| Code spans | 17 | 2 | 3 |
| Emphasis and strong emphasis | 64 | 5 | 63 |
| Links | 21 | 49 | 20 |
| Images | 4 | 16 | 2 |
| Autolinks | 8 | 11 | 0 |
| Raw HTML | 7 | 13 | 0 |
| Hard line breaks | 13 | 2 | 0 |
| Soft line breaks | 2 | 0 | 0 |
| Textual content | 3 | 0 | 0 |

## Largest error per function

| Package | Function | Cases | Differ | Largest error |
|---|---|---:|---:|---|
| special_math | gamma | 364 | 0 | 1.3e-13 |
| special_math | gamma [awkward input] | 8 | 0 | 0 |
| special_math | lbeta | 200 | 0 | 9.4e-12 |
| special_math | beta | 200 | 0 | 1.3e-11 |
| special_math | logFactorial | 8 | 0 | 1.2e-16 |
| special_math | logChoose | 100 | 0 | 2.8e-14 |
| special_math | incGammaP | 200 | 0 | 3e-12 |
| special_math | incGammaQ | 200 | 0 | 2.6e-12 |
| special_math | incBeta | 200 | 0 | 1.3e-11 |
| special_math | incGammaP [awkward input] | 7 | 0 | 0 |
| special_math | incGammaQ [awkward input] | 7 | 0 | 0 |
| special_math | besselJ0 | 302 | 0 | 1.4e-12 |
| special_math | besselJ1 | 302 | 0 | 2.6e-12 |
| special_math | besselJ0 [awkward input] | 4 | 0 | 0 |
| special_math | besselJ1 [awkward input] | 4 | 0 | 0 |
| special_math | normalCdf | 200 | 0 | 1.6e-13 |
| special_math | normalInvCdf | 201 | 0 | 2.6e-15 |
| special_math | erfInv | 153 | 0 | 2.7e-16 |
| special_math | normalInvCdf [awkward input] | 5 | 0 | 0 |
| special_math | erfInv [awkward input] | 5 | 0 | 0 |
| distributions | mean norm | 25 | 0 | 0 |
| distributions | variance norm | 25 | 0 | 0 |
| distributions | pdf norm | 175 | 0 | 1.9e-15 |
| distributions | logPdf norm | 175 | 0 | 2.5e-15 |
| distributions | cdf norm | 175 | 0 | 1.4e-15 |
| distributions | sf norm | 175 | 0 | 1.1e-15 |
| distributions | quantile norm | 175 | 0 | 2e-15 |
| distributions | cdf, bad parameters or NaN [awkward input] | 27 | 0 | 0 |
| distributions | cdf at infinity [awkward input] | 18 | 0 | 0 |
| distributions | sf at infinity [awkward input] | 18 | 0 | 0 |
| distributions | mean t | 25 | 0 | 0 |
| distributions | variance t | 25 | 0 | 0 |
| distributions | pdf t | 175 | 0 | 1.4e-14 |
| distributions | logPdf t | 175 | 0 | 1.4e-14 |
| distributions | cdf t | 175 | 0 | 1.3e-14 |
| distributions | sf t | 175 | 0 | 1.9e-14 |
| distributions | quantile t | 175 | 0 | 8.7e-15 |
| distributions | mean chi2 | 25 | 0 | 0 |
| distributions | variance chi2 | 25 | 0 | 0 |
| distributions | pdf chi2 | 175 | 0 | 1.4e-14 |
| distributions | logPdf chi2 | 175 | 0 | 2.2e-15 |
| distributions | cdf chi2 | 175 | 0 | 7e-15 |
| distributions | sf chi2 | 175 | 0 | 7.4e-15 |
| distributions | quantile chi2 | 175 | 0 | 2.9e-14 |
| distributions | mean f | 25 | 0 | 0 |
| distributions | variance f | 25 | 0 | 3e-16 |
| distributions | pdf f | 175 | 0 | 3.1e-13 |
| distributions | logPdf f | 175 | 0 | 6.7e-14 |
| distributions | cdf f | 175 | 0 | 4.8e-14 |
| distributions | sf f | 175 | 0 | 6.5e-13 |
| distributions | quantile f | 175 | 0 | 8.9e-13 |
| distributions | mean expon | 25 | 0 | 0 |
| distributions | variance expon | 25 | 0 | 2.5e-16 |
| distributions | pdf expon | 175 | 0 | 2.7e-15 |
| distributions | logPdf expon | 175 | 0 | 1.5e-14 |
| distributions | cdf expon | 175 | 0 | 4.1e-16 |
| distributions | sf expon | 175 | 0 | 1.9e-15 |
| distributions | quantile expon | 175 | 0 | 3e-16 |
| distributions | mean gamma | 25 | 0 | 2e-16 |
| distributions | variance gamma | 25 | 0 | 1.9e-16 |
| distributions | pdf gamma | 175 | 0 | 6.5e-14 |
| distributions | logPdf gamma | 175 | 0 | 1.9e-13 |
| distributions | cdf gamma | 175 | 0 | 5.7e-14 |
| distributions | sf gamma | 175 | 0 | 5.7e-14 |
| distributions | quantile gamma | 175 | 0 | 6.1e-15 |
| distributions | mean beta | 25 | 0 | 0 |
| distributions | variance beta | 25 | 0 | 0 |
| distributions | pdf beta | 175 | 0 | 1e-13 |
| distributions | logPdf beta | 175 | 0 | 1.3e-13 |
| distributions | cdf beta | 175 | 0 | 1.9e-14 |
| distributions | sf beta | 175 | 0 | 3.1e-14 |
| distributions | quantile beta | 175 | 0 | 3.5e-14 |
| distributions | mean uniform | 25 | 0 | 1.9e-16 |
| distributions | variance uniform | 25 | 0 | 2.1e-16 |
| distributions | pdf uniform | 175 | 0 | 4.2e-16 |
| distributions | logPdf uniform | 175 | 0 | 1.8e-16 |
| distributions | cdf uniform | 175 | 0 | 0 |
| distributions | sf uniform | 175 | 0 | 5.5e-11 |
| distributions | quantile uniform | 175 | 0 | 0 |
| distributions | mean lognorm | 25 | 0 | 2.2e-16 |
| distributions | variance lognorm | 25 | 0 | 3.5e-12 |
| distributions | pdf lognorm | 175 | 0 | 1.8e-13 |
| distributions | logPdf lognorm | 175 | 0 | 2.7e-14 |
| distributions | cdf lognorm | 175 | 0 | 1.5e-13 |
| distributions | sf lognorm | 175 | 0 | 1.9e-13 |
| distributions | quantile lognorm | 175 | 0 | 9.2e-16 |
| distributions | pmf binom | 272 | 0 | 5.2e-13 |
| distributions | dcdf binom | 272 | 0 | 4.8e-13 |
| distributions | dsf binom | 272 | 0 | 4.8e-13 |
| distributions | dquantile binom | 160 | 0 | 0 |
| distributions | pmf pois | 236 | 0 | 8e-13 |
| distributions | dcdf pois | 236 | 0 | 5.7e-14 |
| distributions | dsf pois | 236 | 0 | 2.8e-14 |
| distributions | dquantile pois | 160 | 0 | 0 |
| hypothesis | oneSampleTTest | 180 | 0 | 6.8e-15 |
| hypothesis | twoSampleTTest | 180 | 0 | 2.9e-14 |
| hypothesis | welchTTest | 180 | 0 | 6.5e-15 |
| hypothesis | pairedTTest | 180 | 0 | 4.4e-15 |
| hypothesis | mannWhitneyU p (ties) | 60 | 0 | 6.2e-16 |
| hypothesis | mannWhitneyU statistic | 180 | 0 | 0 |
| hypothesis | wilcoxonSignedRank p (ties) | 60 | 0 | 3.7e-16 |
| hypothesis | fisherExact2x2 p | 179 | 0 | 6.6e-14 |
| hypothesis | oneWayAnova | 60 | 0 | 6.9e-15 |
| hypothesis | chiSquaredGoodnessOfFit | 60 | 0 | 3.8e-15 |
| hypothesis | chiSquaredIndependence | 60 | 0 | 1.4e-14 |
| hypothesis | ksTestTwoSample D | 60 | 0 | 3.8e-16 |
| hypothesis | ksTestTwoSample p (Stephens) | 60 | 0 | 4.3e-15 |
| hypothesis | bonferroniAdjust | 60 | 0 | 0 |
| hypothesis | benjaminiHochbergFdr | 60 | 0 | 2.2e-16 |
| hypothesis | mannWhitneyU p | 105 | 0 | 5.8e-16 |
| hypothesis | wilcoxonSignedRank p | 120 | 0 | 7.6e-16 |
| hypothesis | mannWhitneyU p exact | 15 | 0 | 3.5e-16 |
| hypothesis | oneSampleTTest [awkward input] | 5 | 1 | inf |
| hypothesis | welchTTest [awkward input] | 1 | 0 | 0 |
| hypothesis | twoSampleTTest [awkward input] | 2 | 1 | inf |
| stats_desc | mean | 80 | 0 | 4.9e-15 |
| stats_desc | variance | 80 | 0 | 1.1e-15 |
| stats_desc | sampleVariance | 80 | 0 | 1.1e-15 |
| stats_desc | stdDev | 80 | 0 | 5.8e-16 |
| stats_desc | sampleStdDev | 80 | 0 | 5.7e-16 |
| stats_desc | skewness | 80 | 0 | 6.8e-14 |
| stats_desc | sampleSkewness | 80 | 0 | 6.8e-14 |
| stats_desc | kurtosis | 80 | 0 | 1e-12 |
| stats_desc | median | 80 | 0 | 0 |
| stats_desc | iqr | 80 | 0 | 3.3e-16 |
| stats_desc | mad | 80 | 0 | 0 |
| stats_desc | covariance | 80 | 0 | 7.3e-15 |
| stats_desc | pearsonCorr | 80 | 0 | 2.4e-14 |
| stats_desc | spearmanCorr | 80 | 0 | 2.9e-15 |
| stats_desc | kendallTau | 80 | 0 | 2.3e-16 |
| stats_desc | quantile | 80 | 0 | 0 |
| stats_desc | weightedMean | 80 | 0 | 1.5e-14 |
| stats_desc | ranks | 80 | 0 | 0 |
| stats_desc | histogramBins, whole numbers | 40 | 1 | 0.94 |
| stats_desc | histogramBins, normal data | 40 | 0 | 0 |
| stats_desc | variance, offset 1e9 [awkward input] | 1 | 0 | 0 |
| stats_desc | sampleVariance, offset 1e9 [awkward input] | 1 | 0 | 0 |
| stats_desc | skewness, offset 1e9 [awkward input] | 1 | 0 | 0 |
| stats_desc | kurtosis, offset 1e9 [awkward input] | 1 | 0 | 0 |
| stats_desc | stdDev, scale 1e200 [awkward input] | 1 | 1 | inf |
| stats_desc | sampleStdDev, scale 1e200 [awkward input] | 1 | 1 | inf |
| stats_desc | mean, scale 1e200 [awkward input] | 1 | 0 | 0 |
| stats_desc | skewness, scale 1e200 [awkward input] | 1 | 1 | inf |
| stats_desc | kurtosis, scale 1e200 [awkward input] | 1 | 1 | inf |
| stats_desc | pearsonCorr, scale 1e200 [awkward input] | 1 | 0 | 2.8e-16 |
| stats_desc | stdDev, scale 1e-200 [awkward input] | 1 | 1 | 1 |
| stats_desc | sampleStdDev, scale 1e-200 [awkward input] | 1 | 1 | 1 |
| stats_desc | mean, scale 1e-200 [awkward input] | 1 | 0 | 0 |
| stats_desc | skewness, scale 1e-200 [awkward input] | 1 | 1 | inf |
| stats_desc | kurtosis, scale 1e-200 [awkward input] | 1 | 1 | inf |
| stats_desc | pearsonCorr, scale 1e-200 [awkward input] | 1 | 0 | 1.4e-16 |
| stats_desc | empty input [awkward input] | 11 | 0 | 0 |
| stats_desc | one element [awkward input] | 4 | 0 | 0 |
| stats_desc | constant input [awkward input] | 4 | 0 | 0 |
| stats_desc | NaN in the data [awkward input] | 13 | 0 | 0 |
| stats_desc | ranks, NaN in the data [awkward input] | 1 | 0 | 0 |
| stats_desc | infinity in the data [awkward input] | 2 | 1 | inf |
| stats_desc | mean of two 1e308 (NumPy: inf) [awkward input] | 1 | 0 | 0 |
| timeseries | lag | 60 | 0 | 0 |
| timeseries | lead | 60 | 0 | 0 |
| timeseries | diff | 60 | 0 | 0 |
| timeseries | pctChange | 60 | 0 | 1.4e-14 |
| timeseries | rollSum | 60 | 0 | 1.8e-13 |
| timeseries | rollMean | 60 | 0 | 1.8e-13 |
| timeseries | rollMin | 60 | 0 | 0 |
| timeseries | rollMax | 60 | 0 | 0 |
| timeseries | rollStd | 60 | 0 | 8e-14 |
| timeseries | cumsum | 60 | 0 | 0 |
| timeseries | expandingMean | 60 | 0 | 4.2e-14 |
| timeseries | ewma | 60 | 0 | 3.4e-13 |
| timeseries | autocorr | 60 | 0 | 2.4e-15 |
| timeseries | empty input [awkward input] | 3 | 0 | 0 |
| timeseries | rollMean, NaN in the window (pandas) [awkward input] | 1 | 0 | 0 |
| timeseries | rollMin, NaN in the window (pandas) [awkward input] | 1 | 0 | 0 |
| timeseries | rollMax, NaN in the window (pandas) [awkward input] | 1 | 0 | 0 |
| timeseries | rollSum, NaN in the window (pandas) [awkward input] | 1 | 0 | 0 |
| timeseries | rollStd, NaN in the window (pandas) [awkward input] | 1 | 0 | 0 |
| timeseries | rollStd, offset 1e9 [awkward input] | 1 | 0 | 1.5e-16 |
| timeseries | constant input [awkward input] | 1 | 0 | 0 |
| optimize | bisect | 8 | 0 | 4e-13 |
| optimize | brentRoot | 8 | 0 | 5.3e-15 |
| optimize | newton1d | 5 | 0 | 1.4e-14 |
| optimize | goldenSection | 6 | 0 | 5.3e-09 |
| optimize | brentMin | 6 | 0 | 2.4e-08 |
| optimize | nelderMead | 9 | 0 | 5.1e-09 |
| optimize | bfgs | 9 | 0 | 5.3e-08 |
| optimize | gradientDescent: right, or reported as not converged | 9 | 0 | 3.8e-07 |
| optimize | bad bracket is not reported as converged [awkward input] | 8 | 0 | 0 |
| ode | trapezoid | 18 | 0 | 1.2e-15 |
| ode | simpson | 18 | 0 | 8.9e-16 |
| ode | gaussLegendre5 | 6 | 0 | 1.8e-15 |
| ode | adaptiveSimpson | 8 | 0 | 3.6e-12 |
| ode | rk45DormandPrince at rtol 1e-10 | 6 | 0 | 2.8e-10 |
| ode | rk4Solve, 20000 steps | 6 | 0 | 1.2e-12 |
| ode | rk45 past a singularity is not reported as success [awkward input] | 1 | 0 | 0 |
| ode | bad interval [awkward input] | 2 | 0 | 0 |
| fft | fft | 15 | 0 | 7.5e-14 |
| fft | ifft | 15 | 0 | 8.3e-14 |
| fft | rfft | 15 | 0 | 5.5e-14 |
| fft | fftFreqs | 15 | 0 | 8.8e-17 |
| dsp | hann | 15 | 0 | 5e-16 |
| dsp | hamming | 15 | 0 | 4.4e-16 |
| dsp | blackman | 15 | 0 | 6.1e-16 |
| dsp | convolve full | 15 | 0 | 1.6e-16 |
| dsp | correlate full | 15 | 0 | 2e-16 |
| dsp | convolve same | 15 | 0 | 1.6e-16 |
| dsp | correlate same | 15 | 0 | 2e-16 |
| dsp | convolve valid | 15 | 0 | 1.7e-16 |
| dsp | correlate valid | 15 | 0 | 2e-16 |
| dsp | filterFir | 15 | 0 | 3.3e-16 |
| dsp | rms | 15 | 0 | 2.2e-16 |
| dsp | resampleLinear | 60 | 0 | 4.7e-14 |
| dsp | low biquad coefficients (RBJ formulas) | 15 | 0 | 1.5e-16 |
| dsp | filterBiquad: scipy lfilter | 60 | 0 | 2.9e-14 |
| dsp | biquadMagnitude: scipy freqz | 60 | 0 | 1.6e-15 |
| dsp | high biquad coefficients (RBJ formulas) | 15 | 0 | 1.1e-16 |
| dsp | band biquad coefficients (RBJ formulas) | 15 | 0 | 1.8e-16 |
| dsp | notch biquad coefficients (RBJ formulas) | 15 | 0 | 1.6e-16 |
| dsp | empty input [awkward input] | 3 | 0 | 0 |
| linalg | det | 48 | 0 | 1.6e-14 |
| linalg | solve | 48 | 0 | 3.8e-14 |
| linalg | inv | 48 | 0 | 3.9e-14 |
| linalg | cholesky | 48 | 0 | 2e-16 |
| linalg | cond | 48 | 0 | 7.5e-14 |
| linalg | rank | 48 | 0 | 0 |
| linalg | leastSquares | 48 | 0 | 3.2e-15 |
| linalg | qr | 48 | 0 | 1.3e-15 |
| linalg | eigenSymmetric | 48 | 0 | 5.8e-15 |
| linalg | svd | 144 | 0 | 1e-13 |
| linalg | singular: solve, inv refuse [awkward input] | 2 | 0 | 0 |
| linalg | singular: det 0, rank 1 [awkward input] | 2 | 0 | 0 |
| linalg | cholesky of an indefinite matrix refused [awkward input] | 1 | 0 | 0 |
| linalg | NaN in the matrix [awkward input] | 1 | 0 | 0 |
| linalg | infinity in the matrix [awkward input] | 1 | 0 | 0 |
| linalg | svd of the 8x8 Hilbert matrix [awkward input] | 1 | 0 | 5.8e-15 |
| linalg | cond of the 8x8 Hilbert matrix [awkward input] | 1 | 0 | 7.6e-08 |
| linalg | solve diag(1e-20, 1), exact answer (1, 1) [awkward input] | 1 | 1 | inf |
| linalg | det of diag(1e-20, 1) [awkward input] | 1 | 1 | 1 |
| linalg | solve, scale 1e-200 [awkward input] | 1 | 0 | 1.9e-16 |
| linalg | svd, scale 1e-200 [awkward input] | 1 | 1 | 0.71 |
| linalg | eigenSymmetric, scale 1e-200 [awkward input] | 1 | 0 | 2.2e-16 |
| linalg | solve, scale 1e+200 [awkward input] | 1 | 0 | 4.6e-17 |
| linalg | svd, scale 1e+200 [awkward input] | 1 | 1 | 0.71 |
| linalg | eigenSymmetric, scale 1e+200 [awkward input] | 1 | 0 | 2.3e-16 |
| glm | fitOls coefs | 25 | 0 | 2.3e-14 |
| glm | fitOls se | 25 | 0 | 4.8e-15 |
| glm | fitOls stat | 25 | 0 | 2.2e-14 |
| glm | fitOls p | 25 | 0 | 1.3e-13 |
| glm | fitOls r2 | 25 | 0 | 5.6e-13 |
| glm | fitOls adjr2 | 25 | 0 | 1.6e-13 |
| glm | fitOls deviance | 25 | 0 | 7.3e-16 |
| glm | fitOls aic, bic: statsmodels plus one parameter for the variance | 25 | 0 | 4.3e-16 |
| glm | fitWls coefs | 25 | 0 | 1.2e-13 |
| glm | fitWls se | 25 | 0 | 1.1e-15 |
| glm | fitWls stat | 25 | 0 | 1.2e-13 |
| glm | fitWls p | 25 | 0 | 4e-14 |
| glm | fitWls r2 | 25 | 0 | 4.4e-13 |
| glm | fitWls aic, bic: statsmodels plus one parameter for the variance | 25 | 0 | 5.2e-16 |
| glm | fitRidge coefs | 25 | 0 | 5.1e-15 |
| glm | fitLasso coefs | 25 | 0 | 7.1e-13 |
| glm | fitLogistic coefs | 20 | 0 | 3.4e-14 |
| glm | fitLogistic se | 20 | 0 | 1.3e-10 |
| glm | fitLogistic stat | 20 | 0 | 1.3e-10 |
| glm | fitLogistic p | 20 | 0 | 1.8e-09 |
| glm | fitLogistic aic | 20 | 0 | 4.4e-16 |
| glm | fitLogistic bic | 20 | 0 | 4e-16 |
| glm | fitLogistic deviance | 20 | 0 | 5.7e-16 |
| glm | fitPoisson coefs | 25 | 0 | 1.6e-13 |
| glm | fitPoisson se | 25 | 0 | 4.9e-09 |
| glm | fitPoisson stat | 25 | 0 | 4.9e-09 |
| glm | fitPoisson p | 25 | 0 | 1.1e-07 |
| glm | fitPoisson aic | 25 | 0 | 8.8e-16 |
| glm | fitPoisson bic | 25 | 0 | 8.6e-16 |
| glm | fitPoisson deviance | 25 | 0 | 4.4e-16 |
| glm | collinear columns refused [awkward input] | 1 | 0 | 0 |
| glm | NaN in y refused [awkward input] | 1 | 0 | 0 |
| glm | length mismatch refused [awkward input] | 1 | 0 | 0 |
| glm | logistic with perfect separation is not reported as converged [awkward input] | 1 | 0 | 0 |
| glm | logistic with y = 2 refused [awkward input] | 1 | 0 | 0 |
| glm | poisson with a negative count refused [awkward input] | 1 | 0 | 0 |
| survival | kaplanMeier curve | 60 | 0 | 2.5e-15 |
| survival | kaplanMeier log-log interval | 60 | 0 | 4.6e-15 |
| survival | median survival | 60 | 0 | 0 |
| survival | logRankTest | 30 | 0 | 1.5e-14 |
| survival | coxPh1d (Breslow): statsmodels | 30 | 0 | 7.8e-14 |
| survival | logRankTest (ties) | 30 | 0 | 4.5e-14 |
| survival | coxPh1d (Breslow): statsmodels (ties) | 30 | 0 | 2.4e-13 |
| survival | empty, negative or NaN times refused [awkward input] | 3 | 0 | 0 |
| survival | cox without events refused [awkward input] | 1 | 0 | 0 |
| survival | cox with a perfectly ordered covariate (no finite answer) is not reported as converged [awkward input] | 1 | 0 | 0 |
| ml_metrics | rocAuc | 50 | 0 | 1.4e-16 |
| ml_metrics | prAuc | 50 | 0 | 4.1e-16 |
| ml_metrics | brierScore | 50 | 0 | 5.2e-16 |
| ml_metrics | logLoss | 50 | 0 | 6.1e-16 |
| ml_metrics | accuracy, precision, recall, F1, F2, MCC | 50 | 0 | 0 |
| ml_metrics | mse | 50 | 0 | 4.5e-16 |
| ml_metrics | rmse | 50 | 0 | 3.1e-16 |
| ml_metrics | mae | 50 | 0 | 6.1e-16 |
| ml_metrics | mape | 50 | 0 | 8.2e-16 |
| ml_metrics | r2 | 50 | 0 | 7.7e-15 |
| ml_metrics | huber | 50 | 0 | 5.7e-16 |
| ml_metrics | one class refused [awkward input] | 1 | 0 | 0 |
| ml_metrics | empty refused [awkward input] | 1 | 0 | 0 |
| ml_metrics | r2 of constant data refused [awkward input] | 1 | 0 | 0 |
| ml_metrics | logLoss, wrong and certain, eps 1e-15 [awkward input] | 1 | 0 | 1.2e-05 |
| ml_cluster | dbscan | 50 | 0 | 0 |
| ml_cluster | silhouette | 50 | 0 | 4.3e-16 |
| ml_cluster | single | 50 | 0 | 0 |
| ml_cluster | kmeans: inertia, centroids and labels agree with each other | 50 | 0 | 5.3e-16 |
| ml_cluster | kmeans: inertia within 10% of best of 20 (scikit-learn) | 50 | 1 | 0.14 |
| ml_preprocess | pca | 50 | 0 | 2.3e-13 |
| ml_preprocess | standard | 50 | 0 | 5.8e-13 |
| ml_preprocess | minmax | 50 | 0 | 6.3e-14 |
| ml_preprocess | robust | 50 | 0 | 0 |
| ml_preprocess | l2 | 50 | 0 | 4.2e-16 |
| ml_preprocess | scaling constant data gives zeros [awkward input] | 1 | 0 | 0 |
| ml_preprocess | l2Normalize, scale 1e200 [awkward input] | 1 | 0 | 0 |
| ml_split | kFoldSplit shuffled: folds partition the rows | 50 | 0 | 0 |
| ml_split | kFoldSplit unshuffled: scikit-learn KFold | 50 | 0 | 0 |
| ml_split | stratifiedKFold: balanced partition | 50 | 0 | 0 |
| ml_split | trainTestSplit: a partition of the right size | 50 | 0 | 0 |

## Versions

Python packages: cryptography 51.0.1, pyjwt 2.15.1, botocore 1.45.8, tomli 2.5.0, msgpack 1.2.4, semver 3.2.2, numpy 2.6.0, scipy 1.18.1, mpmath 1.4.1, pandas 3.1.2, statsmodels 0.15.0, scikit-learn 1.10.0, lifelines 0.30.0, networkx 3.7, rapidfuzz 4.0.1, croniter 8.0.1, soupsieve 4.1.6, beautifulsoup4 4.15.0, pillow 13.0.0, tzdata 2026.6.
npm semver 7.8.6 on node v26.13.0; `patch 2.0-12u11-Apple`.
