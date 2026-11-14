# Linux ranking diagnostic — b7086f9, reviewed November 5

Run [41861893939](https://github.com/burkan2/hSUM/actions/runs/41861893939)
compares retained `5ca552c`, candidate `b7086f9`, then the baseline again on one
fresh lexical-only 100,000-passage fixture. All 684 full-result digests match;
author and independent AI review recomputed all 570 observations and 57 summaries,
frozen order and source/harness/query bindings. Baseline/candidate builds use
separate target directories and distinct binaries. GitHub's artifact ZIP SHA-256
and every extracted file match the retained bytes.

| Ordinary-02 | Baseline before | Candidate | Baseline after |
| --- | ---: | ---: | ---: |
| Median ms | 124 | 97 | 124 |
| p95 / worst ms | 135 | 99 | 128 |

Broad-query median improves about 21.8% within this run. Ordinary-class mean
across all six queries is 42.750 / 37.433 / 42.217 ms, about 11.9% lower than
the surrounding controls. The CPU report records four AMD EPYC 7763 vCPUs.
No cold eviction, hybrid inference or full frozen qualification occurs here;
these data support full native qualification, not an SLO pass or comparison
against different hosted runners. Every result, including outliers, is retained.

Baseline SHA-256: `d220740b8d8e4477749484ec5f0a772b16897fcdc7aa95b260c73e278dcd3787`.
Candidate SHA-256: `536f4f147eac37507a13d2c69eaf3ef80bd4dd31fda167c37a96e0a049f7d09b`.

The initial standard CI attempts pass Linux checks but five hosted Mac jobs
are cancelled before execution, with GitHub annotations stating runner capacity
constraints. `native-ci-first-attempt.json` preserves those receipts. Only the
cancelled jobs were retried; this does not resample a failed performance result.
Full Linux qualification/stress and fresh Mac preparation start on November 5.
