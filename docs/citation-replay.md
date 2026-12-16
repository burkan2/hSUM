# Can you reopen a citation after the file changes?

**50 of 50 saved citations returned the original passage.** All 50 also reported
a changed source hash. This is a controlled check of historical retrieval in
[alpha.4](https://github.com/burkan2/hSUM/releases/tag/v0.1.0-alpha.4) on macOS
arm64. One query, one repository, one edit pattern.

## Before and after

The first result on this run included the declaration of
[`EvidencePassageOutput`](https://github.com/burkan2/hSUM/blob/a0b9da0d45298b1fcb620210fb8e821da6853a9d/src/mcp.rs#L1592).
In the temporary copy, a one-line comment moved it from line 1592 to 1593.
The saved citation still returned bytes 62593 through 63398 of the original
file. With `--verify-source-hash`, hSUM also reported `changed` for the live file.

| Check | Observed |
| --- | ---: |
| Source files indexed | 46 |
| Passages indexed | 1,070 |
| Distinct citations from the first page of `hsum search pub --limit 50` | 50 |
| Distinct files edited and reindexed | 22 |
| Original citation URI and passage bytes matched after ingest | 50/50 |
| Live source hash reported as changed | 50/50 |

## Repeat the check

From a clone of hSUM containing the release commit, use Python 3.9 or newer,
Git and the [verified release binary](../README.md#verifying-a-release).
For a shallow clone missing that commit, fetch the tag first with
`git fetch origin tag v0.1.0-alpha.4`.

```sh
python3 scripts/citation-replay.py /absolute/path/to/hsum
```

The [script](../scripts/citation-replay.py) copies only the tagged `src/` tree
into a temporary Git repository and isolates the index with `HSUM_HOME`.
It saves the first 50 hits, prepends a comment to every distinct matching file,
ingests a second generation and resolves every saved citation. It caps each
read at the original UTF-8 byte length so extra context cannot mask a mismatch.
It removes the temporary repository and index on exit. No Codex setup is needed.

Run on 2026-12-16 with source commit `a0b9da0d45298b1fcb620210fb8e821da6853a9d`.
The extracted macOS arm64 executable had SHA-256
`fd93583ad40130b05f775a93dcad19e9ac19d73e133de30ed9042de5b0c46eb6`.
Development builds can report the same version. Use the release archive to
match this run.

The 50 results share files and are not independent trials. This check says
nothing about ranking quality, agent accuracy, speed, cost or token savings.
A citation needs its original local index and retained revision. For public
reviews, include a commit permalink so others can open the source.
