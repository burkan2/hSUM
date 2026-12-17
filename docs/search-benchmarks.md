# hSUM search benchmarks

## 12.4× faster than QMD on 100 searches

Our experimental hybrid build took **0.55 seconds per search** at the median.
QMD took **6.90 seconds**. We divided the median times
(6,897.06 ms / 554.46 ms) to get 12.4×.

We also checked how often a search returned a relevant result in the first ten.
**hSUM hybrid succeeded 2.2× as often as ripgrep** (73 searches vs. 33).

| Tool | Relevant result in top 10 | Median search time | Total output |
|---|---:|---:|---:|
| **hSUM hybrid** | **73/100** | 554 ms | 2.37 MB |
| hSUM semantic | 60/100 | 452 ms | 2.34 MB |
| QMD | 57/100 | 6,897 ms | 341 KB |
| ripgrep | 33/100 | 9 ms | 84 KB |
| hSUM lexical | 31/100 | 116 ms | 606 KB |

### What we searched for

| Search type | hSUM hybrid | QMD | ripgrep |
|---|---:|---:|---:|
| Exact terms | 29/35 | 23/35 | **33/35** |
| Same idea in different words | **25/35** | 16/35 | 0/35 |
| Other cases, including moved files and duplicates | **19/30** | 18/30 | 0/30 |

We used hSUM’s own Rust code, tests and documentation on macOS arm64.
The project author labeled each query. The August 2, 2026 run measured
one command-line search per query per tool after setup. The times include
process startup. They exclude indexing and AI answer generation.

Hybrid search combines keyword and meaning-based search. We ran QMD 2.5.3
with reranking off and scored its results by file path. We ran ripgrep
15.1.0 in fixed-string mode with one thread and sorted by path.
The tools returned different amounts of text. The test did not hold output
size constant.

**Hybrid search is experimental.** It missed two requirements for becoming
the default, including the requirement to find a relevant result in the
first three for all 35 exact-term queries. It did so for 23.

[100-query report][study] · [Per-query results][raw] · [Scoring and reproduction][protocol]

## Public alpha.4 ranked a relevant file first 67% more often than ripgrep

We ran a separate test using the [published macOS arm64 executable][release].
We repeated 25 searches on three fresh indexes of the same files.
A first result counted if the file contained a direct answer or supporting
evidence. hSUM ranked files by relevance. The grep tools returned literal
matches in file order.

| Tool | Relevant first files per 25 searches | Mean rate | Lookup time |
|---|---:|---:|---:|
| **hSUM alpha.4** | **12, 12, 11** | **46.7%** | 129.2 ms |
| git grep | 8, 8, 8 | 32% | 18.0 ms |
| ripgrep | 7, 7, 7 | 28% | 7.4 ms |

Across the three builds, hSUM put a relevant file first 35 times and ripgrep
did so 21 times. The relative increase was **67%** (35 / 21 − 1), a difference
of 18.7 percentage points. These were the same 25 searches repeated across builds.

### Reproduce the alpha test

On December 17, 2026, we used the [25-query stability test][method] from
commit [c2786e7][revision] and the public alpha.4 binary. The source
checkout contained unrelated untracked files. All three builds used
the same clean snapshot of 142 indexed documents and 3,230 passages.
We used ripgrep 16.0.0 and git grep 2.50.1 with 20 lines of context.
We timed each search five times. The lookup column averages the three
per-build medians. Duplicate passages from a file counted once.

From that benchmark commit, point the test at the verified release binary.

```sh
python3 benches/agent_ab/benchmark.py stability \
  --hsum /absolute/path/to/hsum \
  --output /tmp/hsum-alpha4-stability.json
```

[Download the 225 measurements and timing samples](alpha4-search-results.csv) · [Check how citations survive edits](citation-replay.md)

[study]: https://github.com/burkan2/hSUM/blob/c2786e7d3ce8ac6354724e6f5c881bc18346daf9/eval/results/heldout-v1-2026-08-02-macos-arm64.md
[raw]: https://github.com/burkan2/hSUM/blob/c2786e7d3ce8ac6354724e6f5c881bc18346daf9/eval/results/heldout-v1-2026-08-02-macos-arm64.json
[protocol]: https://github.com/burkan2/hSUM/blob/c2786e7d3ce8ac6354724e6f5c881bc18346daf9/eval/README.md
[release]: citation-replay.md
[method]: https://github.com/burkan2/hSUM/blob/c2786e7d3ce8ac6354724e6f5c881bc18346daf9/benches/agent_ab/README.md
[revision]: https://github.com/burkan2/hSUM/tree/c2786e7d3ce8ac6354724e6f5c881bc18346daf9
