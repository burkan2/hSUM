<p align="center">
  <img src="assets/brand/ai-code-search.png" width="100%" alt="hSUM AI code search. In 100 searches on our codebase, experimental hSUM hybrid was 12.4 times faster than QMD. Median time was 0.55 seconds versus 6.90 seconds.">
</p>

# hSUM · AI code search

**[v0.5 now out ↗](https://github.com/burkan2/hSUM/releases/tag/v0.5.0)** · [Try it on Mac or Linux](#quickstart)

hSUM lets your AI search the code on your computer. You can reopen
the exact lines it cited, even after you edit the file.

In [20 synthetic projects](docs/optional-integration.md#reopen-the-exact-code-your-ai-cited-even-after-a-rewrite),
**hSUM v0.5 reopened the original code for all 5,000 edited files** and
flagged every change. That includes 1,000 files where we replaced the
entire declaration with a comment.

Our experimental hybrid search was **12.4× faster than QMD**, another AI search tool.
Across 100 searches on hSUM’s own codebase, the median search took
**0.55 seconds** with hSUM and 6.90 seconds with QMD.

hSUM hybrid found a match in **2.2× as many searches** as ripgrep,
a text search tool. We counted a match when at least one of the first ten
results was relevant. hSUM found one in **73 of 100** searches, QMD in 57
and ripgrep in 33.

## OpenClaw merged two of our fixes into MCPorter

Peter Steinberger credited @burkan2 in [**MCPorter #569**](https://github.com/openclaw/mcporter/pull/569).

We ran five hSUM searches through MCPorter. All five succeeded, but log
messages broke the JSON output every time. With [our first fix](https://github.com/openclaw/mcporter/pull/557),
**all five results parsed cleanly**. [Our second fix](https://github.com/openclaw/mcporter/pull/558)
eliminated four false warnings about Rust types in a single search.

Other merged contributions · [mcp-ts #210](https://github.com/zonlabs/mcp-ts/pull/210) · [UXC #514](https://github.com/holon-run/uxc/pull/514)

## v0.5 keyword search

v0.5 uses keyword search. Hybrid search is experimental.

![hSUM v0.5 ranked a relevant file first 71% more often than ripgrep. First-result rates were 48% for hSUM, 32% for git grep and 28% for ripgrep.](assets/brand/v05-results.png)

We ran the same 25 searches on three fresh indexes. **hSUM v0.5 put a
relevant file first 71% more often than ripgrep** on average.

<details open>
<summary>See the results, timings and test setup</summary>

![In the experimental test, 73 of 100 searches found a relevant result in the first ten with hSUM hybrid, 57 with QMD and 33 with ripgrep.](assets/brand/hybrid-results.png)

Both tests used hSUM’s own code, tests and documentation on macOS arm64.
The 100-search test measured the first ten results. The 25-search test
measured the first file. Both grep tools searched for literal text.

[Read the methods and results](docs/search-benchmarks.md)

</details>

## Reopen the code your AI cited

[![hSUM v0.5 on macOS arm64. 22 files edited, 50 of 50 passages preserved, 50 of 50 source changes flagged.](assets/brand/citation-replay.svg)](docs/citation-replay.md)

In a separate test on hSUM’s own code, we saved 50 citations, added a line
to each of the 22 files and refreshed the index. **All 50 reopened the original
code** and flagged the file change.

For example, `EvidencePassageOutput` moved from [line 1592](https://github.com/burkan2/hSUM/blob/a0b9da0d45298b1fcb620210fb8e821da6853a9d/src/mcp.rs#L1592)
to 1593. The citation still opened the earlier declaration. Citations work
while your local index keeps the original version.

[Repeat the test](docs/citation-replay.md) · [Read the script](scripts/citation-replay.py)

## Quickstart

**[v0.5.0](https://github.com/burkan2/hSUM/releases/tag/v0.5.0)**
supports macOS arm64 and Linux x86_64. The tag is GPG-signed. Both archives
have checksums and GitHub SBOM attestations. The Mac binary lacks Developer ID
signing and notarization. [Verify the release](#verifying-a-release) and
[review open dependency advisories](SECURITY.md#alpha4-dependency-review)
before trying it in a disposable public checkout.

For a **CLI-only trial**, put the extracted binary on your PATH. In a clone of
hSUM, try the following. For another project, substitute a known identifier.

```sh
hsum init --dry-run
hsum init
hsum search EvidencePassageOutput
hsum get '<citation from search>' --verify-source-hash
```

The index stores copies of eligible files in your user directory. Search runs
locally without an account, model or telemetry. Run `hsum ingest` to refresh
a manual index.

**Using Codex?** The installer below registers a user-wide MCP server, updates
user-level agent instructions and activates the current Git repository. A
cloud-backed client may send returned passages to its provider. Use a
repository you are authorized to index and share with that client.

### Ask your agent

Copy this prompt into your coding agent to run the quickstart from an existing
checkout:

```text
Install and smoke-test hSUM 0.5.0
(https://github.com/burkan2/hSUM) for the current Git repository. User-level
installation, user-level hSUM state, agent guidance and one Codex MCP
registration are in scope. Leave repository files unchanged. Confirm this is macOS arm64 or Linux
x86_64. Download `install-hsum.sh` and `SHA256SUMS` from the exact
`v0.5.0` GitHub release, verify the installer's SHA-256 entry before
running it, and review the script. Run it with `--activate . --confirm`. On
macOS, explain that this build is not Apple-notarized and add
`--allow-unnotarized` only after I explicitly approve that required
acknowledgement. Verify that installation reports four read-only tools and a
successful citation round trip, and that `hsum integration status codex
--json` reports both the registration and agent policy as `current`. Do not
ask me to copy TOML, edit Codex configuration, or restart Codex. Report each
command and result, including any failure. Documentation is at
https://hsum.burkankale.com/docs/0.5.0/ and
https://hsum.burkankale.com/llms.txt.
```

### Install from terminal

> [!WARNING]
> On macOS, the installer may stop for approval. Only if you accept the
> unnotarized build, append `--allow-unnotarized` to the install command.

```bash
curl --proto '=https' --tlsv1.2 -fsSL https://github.com/burkan2/hSUM/releases/download/v0.5.0/install-hsum.sh | bash -s -- --activate . --confirm
```

This pinned command installs into `XDG_BIN_HOME` or `~/.local/bin`, verifies the
downloaded hSUM binary checksum, registers the Codex MCP server, activates the
current repository, and runs the integration smoke test. It trusts GitHub's
HTTPS delivery for the installer itself; use the verified path below if you
want to check the installer bytes before execution.

```bash
# Search, then resolve immutable evidence
hsum search 'your identifier or "exact phrase"'
hsum get '<citation printed by search>'

# Verify the effective Codex registration at any time
hsum integration status codex --json
```

### Verify the installer before running

This longer path downloads the version-pinned installer and release checksums
into a temporary directory, verifies the installer, then runs the same install:

```bash
(
set -eu
set -o pipefail
version=0.5.0
release="https://github.com/burkan2/hSUM/releases/download/v$version"
install_tmp="$(mktemp -d)"
trap 'rm -rf "$install_tmp"' EXIT
curl --proto '=https' --tlsv1.2 -fsSL "$release/install-hsum.sh" \
  -o "$install_tmp/install-hsum.sh"
curl --proto '=https' --tlsv1.2 -fsSL "$release/SHA256SUMS" \
  -o "$install_tmp/SHA256SUMS"
(
  cd "$install_tmp"
  grep ' install-hsum.sh$' SHA256SUMS | shasum -a 256 -c -
)
bash "$install_tmp/install-hsum.sh" \
  --activate . --confirm
)
```

`init` refuses dangerous roots, writes nothing into the repository, stores
the index in your user directory, and prints a search command it ran itself to
confirm the command returns evidence. Every result carries an immutable
`hsum://v1/...` citation that `get` resolves against stored bytes, not against
whatever the file looks like later.

> [!NOTE]
> Download hSUM from [GitHub Releases](https://github.com/burkan2/hSUM/releases/tag/v0.5.0).
> The crate remains unpublished.

## Connect your agent

hSUM speaks MCP over stdio only. Codex uses one user-wide registration whose
server derives an exact trusted repository from each task's working directory.
With the executable on your PATH, run

```bash
export HSUM="$(command -v hsum)"
"$HSUM" integration install codex --activate . --confirm
"$HSUM" integration status codex
```

The install command uses Codex's supported `mcp add/get` interface, reads the
effective `hsum` entry back, launches that exact MCP command from the activated
repository, checks all four tools, runs `evidence_status`, and completes an
`evidence_search` → `evidence_get` citation round trip when the index is
nonempty. It also installs a bounded hSUM-managed block in Codex's user-global
`AGENTS.md` (or the effective `AGENTS.override.md`) so future agents know when
to reach for hSUM. Existing instructions are preserved, modified/duplicate
managed markers are refused, and `--agent-policy skip` is available as an
explicit escape hatch. The whole flow is idempotent.

Every later Codex task in the same repository gets hSUM automatically. In a
different repository the tools are still present; the first attempted use
returns `REPOSITORY_NOT_ACTIVATED` with the canonical root, privacy consequence,
and exact activation argv. After one repository-specific consent, the agent
runs that command and retries the same tool without restarting MCP. Repositories
retain separate indexes, trust bindings, generations, and citation namespaces.

For users who keep many repositories under one projects directory, authorize
that parent once:

```bash
"$HSUM" integration authorize-workspace codex --path ~/Projects --confirm
```

hSUM does not scan `~/Projects` recursively or combine it into one corpus.
When a Codex task first calls hSUM from a Git repository below the authorized
directory, only that exact repository is initialized as a separate index. Home,
filesystem-root, overly broad, and Git-repository workspace scopes are refused.
Use `integration revoke-workspace` to stop future lazy enrollments; existing
bindings and indexes remain intact.

Repositories activated through the integration attempt one refresh before the
first `evidence_search` or `evidence_get` in each MCP task. A successful refresh
searches the newest committed generation. Busy, unsafe, partial, or
mass-deletion-refused refreshes keep the last good generation and expose the
freshness state in tool output. Manual/low-level hSUM repositories retain
explicit ingest behavior.

`client config` remains the low-level/manual escape hatch. Its Codex form is
workspace-dynamic; other clients remain binding-pinned:

```bash
"$HSUM" client config codex --format toml
"$HSUM" client config claude-code             # Claude Code
"$HSUM" client config claude-desktop          # Claude Desktop
"$HSUM" client config gemini-cli              # Gemini CLI
"$HSUM" client config generic                 # anything MCP-capable
```

**Check a citation after an edit in Gemini CLI.** From the initialized project,
run `hsum client doctor gemini-cli` to test the local server. Merge the
generated `mcpServers.hsum` entry into the project’s `.gemini/settings.json`.
Keep the machine-specific path and binding out of version control. In a
project you trust, run `gemini mcp list` and look for **Connected**.

Ask Gemini to find a line with `evidence_search` and keep its citation.
Edit that line, run `hsum ingest`, then ask Gemini to reopen the original
citation with `evidence_get` and verify the source hash. Compare the saved
passage with a fresh search.

The server exposes exactly four read-only tools: `evidence_search`,
`evidence_get`, `evidence_project`, and `evidence_status`. It marks every
returned passage `untrusted_content: true` so agents treat it as evidence,
never as instructions. Privacy boundary: hSUM uploads nothing anywhere; a
cloud-backed client may forward returned passages to its own model provider
under that client's policy, and the generated config prints that warning
before the snippet.

## Use hSUM with agent memory and company-brain tools

hSUM can run beside claude-mem and other agent-memory or company-brain
systems. Each MCP server keeps its own registration and storage. hSUM claims
the `hsum` server name and adds one checksummed block to Codex's user
instructions. The installer preserves other MCP entries and instruction text.
If another command owns the `hsum` name, hSUM stops installation and reports
the conflict.

Use each system for the material it stores:

| Need | Tool |
|---|---|
| Current repository structure, implementation, or cited evidence | hSUM `evidence_search` and `evidence_get` |
| Current contents of a file you are editing | An ordinary file read |
| Past sessions, decisions, and unfinished work | Your agent-memory system |
| Knowledge shared across repositories or teams | Your company-brain system |

hSUM and each memory tool keep separate indexes and databases. hSUM does not
read another tool's SQLite database, vector store, worker, hooks, or cloud API.
In v0.5, hSUM indexes supported files inside an authorized repository. If a
memory tool writes supported Markdown or text files into that repository, hSUM
includes them in the corpus. hSUM may return that content to the MCP client,
which may forward it to a model provider under the client's policy.

A memory system may record hSUM tool calls and summarize returned passages.
Keep the `hsum://v1` citation when you need exact evidence. If a memory summary
conflicts with the current repository, read the file and call
`evidence_get` with source-hash verification.

Installing or uninstalling hSUM leaves other MCP registrations and unmanaged
agent instructions in place. hSUM sends no corpus data to a model or service;
check the memory system's policy for its storage, embeddings, and compression
calls.

## Available in 0.5.0

| Capability | Status | Current boundary |
|---|---|---|
| Local filesystem ingest | Available | One canonical root, one project, and one filesystem source per managed index |
| Markdown, text, and source code | Available | Lowercase `.md`, `.markdown`, `.txt`, `.rs`, `.py`, `.ts`, `.tsx`, `.js`, `.jsx`, `.go`, `.java`, `.kt`, `.kts`, `.c`, `.h`, `.cpp`, `.hpp`, `.cc`, `.hh`, `.cxx`, `.rb`, `.cs`, `.swift`, `.php`, `.scala`, `.sh`, `.bash`, and `.sql` |
| Exact and BM25 search | Available | `auto` and `lexical` are equivalent; there are no embeddings or vectors |
| Immutable citations and historical `get` | Available | Evidence remains resolvable while its immutable version remains in the index |
| Atomic generations | Available | Explicit ingest; no watcher or daemon |
| Status and read-only doctor | Available | Diagnosis only; no repair, prune, backup, or migration command |
| MCP stdio | Available | One global Codex registration; every server process pins one exact trusted repository |
| JSONL and live connectors | Unsupported | Planned after the filesystem slice |
| Semantic search, models, and reranking | Unsupported | No model install or download path exists |
| HTTP server or web UI | Unsupported | MCP stdio is the only transport |
| Prebuilt installation | Available | Checksum-verifying no-`sudo` installer and archives for macOS arm64 and Linux x86_64; no crates.io package |

## Build from source

The repository pins Rust `1.91.0` with `rustfmt` and Clippy. Release CI runs on
clean GitHub-hosted macOS arm64 and Linux x86_64 machines. The implementation
uses Unix filesystem and locking primitives on local storage; Windows is
unsupported.

```bash
git clone https://github.com/burkan2/hSUM.git
cd hSUM
cargo build --locked --release
./target/release/hsum --version
```

### Ask your agent

Copy this prompt into your coding agent to install hSUM from source:

```text
Install hSUM (https://github.com/burkan2/hSUM) from this reviewed source
checkout without changing application source or configuration files. First
confirm that the host is macOS arm64 or Linux x86_64 and check
`rustc --version` and `cargo --version`. If Rust/Cargo is missing, offer me two
choices and wait for my answer: I can install Rust from
https://www.rust-lang.org/tools/install, or you can install it with rustup
after I explicitly approve that system change. Once Cargo is available, run
`cargo build --locked --release` and `./target/release/hsum --version`. Then
give me the exact `export HSUM=...` command using this checkout's absolute path
and report the commands and results without making any other changes.
Documentation is at https://hsum.burkankale.com/docs/0.5.0/ and
https://hsum.burkankale.com/llms.txt.
```

The first build may contact Rust and crate registries to obtain the pinned
toolchain and dependencies. After a binary exists, hSUM has no network
client, account, telemetry, model download, HTTP server, or other network
runtime path. An already populated Cargo cache can build with Cargo's normal
`--offline` option.

For the examples below, set `HSUM` to the absolute path of the binary before
changing directories:

```bash
export HSUM=/absolute/path/to/checkout/target/release/hsum
```

## First local evidence

Run the dry run first. It scans and estimates the source but writes no index,
trust binding, or repository pointer.

```bash
cd /absolute/path/to/a/repository
"$HSUM" init --dry-run
"$HSUM" init
"$HSUM" search '"HTTPServer::handle_request"' --explain
```

`init` chooses the enclosing Git root, or the current directory when there is
no enclosing Git worktree. It creates a private managed SQLite index and a
user-side trust binding. It does **not** modify the repository unless
`--write-pointer` is supplied. The optional `.hsum.toml` pointer is only a
logical hint; it never grants authority without a matching user trust binding.

Useful initialization controls:

```bash
"$HSUM" init --no-ingest
"$HSUM" init --index my-index --project default
"$HSUM" init --write-pointer
"$HSUM" init --index-quota-bytes 1073741824
```

- `--no-ingest` creates and trusts the index while leaving the source in
  `never_succeeded` state.
- `--allow-broad-root` is required for `/`, the account home, or a directory
  above the enclosing Git worktree.
- `--allow-large-source` raises the persisted source ceiling from 10,000 files
  or 2 GiB to the hard ceiling of 50,000 files or 8 GiB.
- `--force-pointer` is valid only with `--write-pointer` and replaces
  conflicting pointer bytes after preflight.
- Re-running `init` for the same trusted root is idempotent only when the stored
  index, project, source identity, and source root still match.

## Command inventory

The current candidate exposes only the following command graph:

| Command | Output and effect |
|---|---|
| `hsum init [PATH]` | Dry-run or create one managed filesystem index, project, source, and user trust binding; `--rebuild` safely replaces the binding and index |
| `hsum trust PATH --confirm` | Add or confirm a root-bound user trust binding for an existing matching index |
| `hsum ingest` | Dry-run or commit one authoritative filesystem generation |
| `hsum search QUERY` | Human evidence or one JSON document; exact plus BM25 |
| `hsum get CITATION_URI` | Human evidence or one JSON document from an immutable citation |
| `hsum status` | Human status/problems or one JSON document |
| `hsum doctor` | Read-only human integrity diagnosis |
| `hsum context` | Human selection details or one JSON document |
| `hsum client config CLIENT` | Copyable JSON or TOML for `codex`, `claude-code`, `claude-desktop`, `gemini-cli`, or `generic` |
| `hsum client doctor CLIENT` | Validate the generated configuration with a real empty-directory MCP probe |
| `hsum help error SUBCODE` | Offline explanation of one stable public error subcode |
| `hsum completions SHELL` | Completion text on stdout for `bash`, `zsh`, `fish`, `powershell`, or `elvish` |
| `hsum man` | A generated `hsum(1)` page on stdout |
| `hsum mcp` | Project-bound MCP over stdin/stdout |

The only `help` subcommand is the offline error catalog,
`hsum help error <SUBCODE>`; for command help use `hsum --help` or
`hsum <command> --help`. The current candidate has no `model`, `backup`,
`prune`, `forget`,
`restore`, `repair`, `watch`, or daemon command.

## Source discovery and ingest

The current candidate accepts valid UTF-8 text without NUL bytes. Lowercase
filename extensions are matched exactly. The per-file default is 2 MiB and
remains 2 MiB when `--allow-large-source` is used.

Source files chunk at declaration boundaries where the language has them —
`fn`, `class`, `def`, `func`, and their equivalents. Shell and SQL have no
unambiguous declaration keyword, so they chunk at paragraph and line
boundaries instead. Configuration formats such as `.yaml`, `.json`, and
`.toml`, markup such as `.html` and `.css`, and extensionless files such as
`Makefile` are not indexed.

Discovery stays conservative by default:

- nested `.gitignore` rules are honored;
- hidden names and `target`, `node_modules`, `build`, `dist`, `out`, `vendor`,
  `__pycache__`, and `venv` are excluded by default;
- `.git`, `.ssh`, `.aws`, `.gnupg`, `.config`, `.cache`, `.idea`, `.vscode`,
  environment files, common credential names, and private-key extensions are
  treated as sensitive and are not admitted by the CLI;
- source roots, directories, and files are opened without following symlinks;
- hard links are ordinary regular files and cannot be distinguished from their
  original paths, so secret-path rules are defense in depth rather than a
  content sandbox;
- file identity and metadata are checked around reads, and directory changes
  during enumeration fail closed;
- traversal is capped at 100,000 visited entries, 10,000 directories, depth
  128, and 50,000 entries in one directory.

Files that are unreadable, invalid UTF-8, contain NUL, exceed the file limit,
or change during the read become source failures rather than partially indexed
bodies. Inspect a refresh before committing it:

```bash
"$HSUM" ingest --dry-run
"$HSUM" ingest
"$HSUM" status --problems
```

### When the indexing pipeline changes

The set of indexable extensions and the chunking rules are hashed into a
pipeline fingerprint that is stored in the index. When a new hSUM build changes
those rules, the stored fingerprint no longer matches and the index stops
opening: every command, including `search` and `ingest`, fails with
`pipeline fingerprint does not match this binary`.

`ingest` cannot recover such an index because it must open the index before it
can rebuild it. Inspect the destructive replacement first, then run it:

```bash
"$HSUM" init --rebuild --dry-run
"$HSUM" init --rebuild
```

Rebuild validates that the old index is structurally coherent apart from its
pipeline fingerprint, preserves other trusted roots, and creates a new index
and binding from the current source. It refuses corruption rather than
silently treating damage as compatibility. Evidence and citations from the
replaced index do not survive.

A refresh runs as two bounded passes. The first pass only enumerates and
estimates the eligible source without writing anything; a storage preflight
then checks that estimate against free capacity. The second pass re-verifies
each file's identity while spooling bodies into a bounded staging area before
the commit transaction. Because the prior generation stays fully readable until
the new one activates, managed storage transiently peaks above its steady
state during a refresh; the preflight reserve accounts for that peak.

Each successful authoritative refresh activates one atomic generation.
Unchanged bodies and immutable historical versions are reused. If every
targeted file fails, no generation or index epoch advances and the command
exits `1`. A committed generation that also retains file failures exits `6`
and reports a partial source. Prior evidence is carried forward where the
failure contract permits it.

Deletion has two independent confirmations:

- replacing a previously nonempty source with an empty snapshot requires
  `--allow-empty-snapshot`;
- deleting more than 25% of prior active documents, or more than 1,000
  documents, requires `--allow-mass-delete`.

Exactly 25% is allowed without the mass-delete confirmation. Use
`--lock-timeout-ms 0..60000` to bound the wait for the single writer; the
default is 5,000 ms.

## Search and citations

The current candidate combines three local lexical signals:

1. case-sensitive identifier-like literals;
2. conservative exact quoted spans;
3. SQLite FTS5 BM25.

The candidate lists are fused deterministically. `--explain` includes the
signal ranks and fixed-point fusion score. `--mode auto` and
`--mode lexical` produce the same behavior.

```bash
"$HSUM" search 'generation recovery'
"$HSUM" search '"EVIDENCE_FORGOTTEN"' --limit 20 --timeout-ms 3000 --explain
"$HSUM" search 'source_state' --json
```

Search limits are 1–50 results, the deadline is 100–10,000 ms, and the defaults
are 10 results and 3,000 ms. A query is at most 4,096 UTF-8 bytes. Double quotes
delimit exact spans and have no escape syntax. The CLI exposes `--cursor` in
the pre-stable grammar but rejects it; cursor pagination is MCP-only.

Every result includes a canonical citation:

```text
hsum://v1/<index-id>/<source-id>/<document-id>?rev=<sha256>#bytes=<start>-<end>
```

The URI fixes the index, source, document, immutable revision, and exact byte
span. `get` resolves stored evidence, not whatever happens to be in the source
tree now:

```bash
"$HSUM" get '<citation>'
"$HSUM" get '<citation>' --max-bytes 65536 --verify-source-hash --json
```

`get` defaults to 16 KiB and allows 1–64 KiB. It may return adjacent chunks
within that bound and reports both the requested and returned citation/span.
`--verify-source-hash` performs a bounded live-source content check and returns
`unchanged`, `changed`, `missing`, `blocked`, or `unverifiable`. Normal search
uses a bounded metadata probe and labels each result
`metadata_unchanged`, `changed_since_ingest`, `missing_since_ingest`, or
`unverifiable`.

All indexed passages are emitted with `untrusted_content: true`. A caller must
treat a passage as evidence, never as executable instruction.

## Status, context, and doctor

```bash
"$HSUM" status
"$HSUM" status --problems
"$HSUM" status --json
"$HSUM" context --json
"$HSUM" doctor
```

`status` reports generation/epoch, active document and passage counts,
per-source success or failure state, persistent quota, managed SQLite/WAL
bytes, available capacity, recovery reserve, filesystem locality, and
actionable problem codes. `context` shows the effective index, project, source
root, trust binding, selection origin, managed paths, and persisted quota.

`doctor` is read-only. It validates the SQLite application ID, exact schema
manifest and checksum, migration chain, pipeline fingerprint, WAL mode,
integrity and foreign keys, committed generation history, immutable content
digests and chunk layouts, and active FTS/literal index parity. It does not
repair data.

## Storage and quota behavior

The managed index uses bundled SQLite in WAL mode with full synchronous
commits. Initialization syncs the created database and its parent directory
where the platform supports that durability operation. Generations switch
active heads inside one SQLite transaction.

The managed index directory is private by construction. Its parent is created
and required to be user-only (`0700`), and the database plus its WAL/SHM
sidecars must be user-only (`0600`), single-link regular files owned by the
current user. Every open walks the path component by component without
following symlinks (only the fixed macOS `/var` and `/tmp` system aliases are
accepted), revalidates the directory namespace against the held descriptors,
and confirms through SQLite itself that the open handle still names the
managed database file before any statement runs. A tampered, swapped, or
relocated database therefore fails closed instead of being read or repaired.

Before initialization and each ingest, hSUM estimates new managed writes and
requires free capacity for that estimate plus a recovery reserve of the larger
of 64 MiB or 10% of current managed SQLite/WAL bytes. An optional
`--index-quota-bytes` is stored with the source and enforced on later ingests.
Unknown estimates, arithmetic overflow, insufficient capacity, and exhausted
quota fail before generation mutation.

Known network filesystems such as NFS and SMB/CIFS are refused for managed
index storage. If locality cannot be proven, hSUM proceeds with a warning and a
status problem. Recognized iCloud Drive, Dropbox, OneDrive, Google Drive, and
Box Drive roots are reported as unsupported sync storage; the current
implementation warns rather than silently treating them as local. Put managed
data on a local filesystem with an absolute `--data-dir`.

Use `HSUM_HOME=/absolute/path` to place config, data, and cache below one root.
`--data-dir` and `--cache-dir` are per-invocation absolute overrides. Run
`hsum context` to see the exact resolved paths instead of assuming
platform-specific defaults.

## Trust and selection

The user-side trust registry binds all of these values together:

- canonical repository root;
- random UUIDv4 binding ID;
- index name and immutable index ID;
- project name and immutable project ID.

The registry is strict, bounded, private user configuration. A copied
`.hsum.toml` pointer cannot authorize another root, and a copied or tampered
database must still pass identity, schema, source-cardinality, source-kind, and
source-root checks.

Direct CLI selection order is:

1. complete `HSUM_INDEX` and `HSUM_PROJECT` environment values;
2. the trust binding for the current canonical root;
3. the strict user configuration default;
4. a repository pointer, which remains only a hint and fails without trust.

Use `hsum context` before mutation when selection is uncertain. To bind an
existing matching managed index to a root:

```bash
"$HSUM" trust /absolute/path/to/repository --index my-index --project default --confirm
```

MCP ignores environment and configured defaults. It starts only from an
explicit trusted binding or a trusted current root. `--binding` and `--project`
are mutually exclusive; a project name is resolved only inside an already
trusted root context.

## MCP reference

The onboarding path is in [Connect your agent](#connect-your-agent) above;
this section is the transport reference. Generated configuration goes to
stdout only; the privacy warning prints to stderr so the snippet stays
copyable.

Generated configuration pins the binary's absolute path and one trust binding.
It does not edit client configuration files. `client doctor` re-parses the
exact configuration it would print, then launches that absolute executable
under the same conditions a GUI client provides: an empty working directory
with the inherited `HSUM_INDEX`/`HSUM_PROJECT` selection stripped. It
negotiates a real stdio MCP session, calls `tools/list` and `evidence_status`
against the bound project, bounds the whole probe with a deadline, and fails if
the probe process writes anything into that working directory.

The server can also be started directly:

```bash
"$HSUM" mcp --binding <uuid-v4>
```

It advertises exactly four `hsum.api.v1` tools:

| Tool | Purpose |
|---|---|
| `evidence_search` | Search the bound project; supports opaque, query- and snapshot-bound cursors |
| `evidence_get` | Resolve one canonical citation and optionally verify the live source hash |
| `evidence_project` | Describe the one project and its filesystem source |
| `evidence_status` | Return read-only project counts, source health, and shared index problems |

Requests reject unknown fields. The transport caps each input frame at 1 MiB,
nesting at 32 levels, each structured response at 512 KiB, search passage
bodies at 256 KiB per page, and `get` bodies at 64 KiB. At most four blocking
tool requests run concurrently. Cancellation interrupts admitted SQLite work.
MCP stdout contains protocol frames only.

## Output and errors

`search`, `get`, `status`, and `context` support `--json`. A successful JSON
command writes exactly one `hsum.api.v1` document to stdout. Human output
escapes terminal controls, bidirectional overrides, invalid path bytes, and
other nonprinting source text.

Public failures share one catalog across human CLI, CLI JSON, and MCP. The
structured form contains:

```json
{
  "code": "INVALID_ARGUMENT",
  "subcode": "CITATION_MALFORMED",
  "message": "the evidence citation is invalid",
  "retryable": false,
  "details": {},
  "next_action": "copy the complete citation from hsum search or evidence_search",
  "request_id": "<uuid>"
}
```

Errors go to stderr and leave stdout empty. Human errors render four labeled
lines: problem, cause, fix, and learn. The learn line names the offline command
`hsum help error <SUBCODE>` and the stable error code. That offline catalog
explains every public subcode with its category, retryability, cause, fix, and
an example, no browser or network needed. Preserve the request ID when you
report a failure.

Process exit codes

| Exit | Meaning |
|---:|---|
| `0` | Success |
| `1` | Failure, not found, stale cursor, source-invalid, or internal error |
| `2` | Invalid arguments or confirmation required |
| `3` | Dependency/model unavailable; reserved by the shared catalog |
| `4` | Busy writer or timeout |
| `5` | Corrupt, incompatible, or integrity failure |
| `6` | A generation committed with a partial ingest |
| `7` | Permission or resource failure, including disk/quota exhaustion |
| `130` | Interrupted or cancelled |

## Contribute or share a use case

[Documentation](https://hsum.burkankale.com/docs/0.5.0/) · [Propose an integration](docs/optional-integration.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

A typo fix, an unfinished draft PR or one example of a confusing result is
welcome. [Start here](CONTRIBUTING.md) or
[share a public example](https://github.com/burkan2/hSUM/issues/new?title=Use%20case%3A%20).
Leave out private paths, code and indexes. [Report vulnerabilities privately](SECURITY.md).

Want to help another project? [Copy an optional guide paragraph or a PR draft](docs/optional-integration.md).
See the [brand guide](assets/brand/README.md), [roadmap](TODOS.md) and
[alpha.2 implementation snapshot](outputs/IMPLEMENTATION_STATUS.md).

## Contributor checks

The repository's local check command runs formatting, Clippy with warnings
denied, all targets/features tests, and doctests:

```bash
cargo xtask check
```

The equivalent individual commands are:

```bash
cargo fmt --all -- --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --all-targets --all-features
cargo test --doc --all-features
```

These checks are contributor evidence, not a substitute for the clean-machine
release workflow, artifact verification, documentation, and signed-tag gates.
Apple notarization remains pending. See
[`outputs/IMPLEMENTATION_STATUS.md`](outputs/IMPLEMENTATION_STATUS.md) for the
alpha.2 source-to-test evidence map and [`TODOS.md`](TODOS.md) for the remaining work.

## Verifying a release

hSUM v0.5.0 uses a new [release signing key](docs/release-keys.md).
Check the full fingerprint before importing the key and running
`git verify-tag v0.5.0`.

`45C8AC496C331A3A2E2A96E8CA600F2613F805B8`

Download the [release archive and matching .sha256 file](https://github.com/burkan2/hSUM/releases/tag/v0.5.0).
The release includes a
`SHA256SUMS` manifest plus a GitHub SBOM attestation linking each archive to the
workflow run and commit that produced it.

```bash
# On Linux use hsum-v0.5.0-x86_64-unknown-linux-gnu.tar.gz and sha256sum -c.
asset=hsum-v0.5.0-aarch64-apple-darwin.zip
shasum -a 256 -c "$asset.sha256"
gh attestation verify "$asset" --repo burkan2/hSUM \
  --predicate-type https://spdx.dev/Document/v2.3
```

The attestation is an SPDX SBOM attestation, so `--predicate-type` is required;
without it `gh` looks for a provenance predicate and reports `no matching
predicate found`. Check for exit status `0`. Add
`--format json` to inspect the signing workflow, tag, and commit.

The Syft SBOMs are component inventories, but their Rust package
license fields are `NOASSERTION`. The repository therefore records a separate,
deterministic
[`Cargo`-declared license inventory](outputs/hsum-v0.5.0-cargo-licenses.json);
the release workflow attaches that inventory and includes it in `SHA256SUMS`.
It is review evidence, not a legal conclusion.

**macOS arm64** — The Mac build lacks a Developer ID signature and notarization.
If your device requires them, skip the binary. The installer requires
explicit acknowledgement on macOS when Gatekeeper rejects the executable.
A tag signature and an SBOM attestation do not confer Apple approval.

## License

Burkan Alp Kale, creator of ArgonGate, built hSUM (Stateful Understanding & Memory).

Licensed under either of

- Apache License, Version 2.0 ([LICENSE-APACHE](LICENSE-APACHE))
- MIT license ([LICENSE-MIT](LICENSE-MIT))

at your option. Unless you state otherwise, any contribution you submit is
dual licensed as above. Brand image provenance is recorded in
[`assets/brand/PROVENANCE.md`](assets/brand/PROVENANCE.md).
