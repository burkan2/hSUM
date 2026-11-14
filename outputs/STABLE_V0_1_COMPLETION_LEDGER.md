# Stable v0.1 canonical completion ledger

**Snapshot:** through 2026-11-05, latest completed candidate `5ca552c` passes
fresh Mac 100k qualification and Linux report-only million-passage stress.
Linux 100k ordinary lexical p95 118/117/116 ms still fails <100 ms; its other
class/CV/protocol checks pass. All 4,500 observations and fresh setup metrics
were independently reviewed. New candidate `b7086f9` passes local contributor
checks, optimized search tests and independent source review. Its Linux A/B/A
diagnostic preserves all 684 results and reduces broad-query median from
124/124 ms controls to 97 ms; this is not qualification. Full Linux runs and
fresh Mac preparation are in progress. Hosted Mac standard checks are retried
after runner-capacity cancellations before execution. Stable signing workflow
implementation is reviewed; production Apple/offline signing authority,
protected environments and final signed-artifact qualification remain open.
Retained
2026-08-23 evidence includes the B1-05 through B1-13 native product gate,
generation crash and multi-process cancellation/replacement qualification,
same-index lexical determinism qualification, source-package qualification,
100k/one-million scale harness groundwork, bounded parser fuzz smoke,
client/clean-machine qualification, immutable release-asset and Cargo publish
policy regressions, the generated local reference/README contract gates, and
two-target `cargo-binstall` release-metadata fallback evidence
**Authority:** `work/local-rust-evidence-bus-design.md`, then the reconciliation
and explicit status contracts named in `TODOS.md`.

This ledger is the denominator for completion claims. Rows are canonical
release requirements, not commits, files, tests, or implementation slices.
A prerelease artifact is valuable evidence, but never substitutes for stable
release qualification of the current candidate.

Status vocabulary:

- `Not started`
- `In implementation`
- `Implemented`
- `Focused tests passing`
- `Complete local gate passing`
- `Native target evidence passing`
- `Documentation complete`
- `Release-qualified`
- `Excluded` only when the canonical plan names a stable-v0.1 non-goal

Evidence columns use `yes`, `no`, or `n/a`. `n/a` is allowed only when a gate
does not apply to that requirement. A row's status is the strongest statement
supported without hiding a missing later gate.

## Canonical in-scope rows

| ID | Canonical requirement | Status | Implementation | Focused tests | Complete local gate | Native targets | Documentation | Release gate | Primary evidence or open proof |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| A1-01 | Pinned Rust workspace and one contributor check | Native target evidence passing | yes | yes | yes | yes | yes | no | `rust-toolchain.toml`, `src/bin/xtask.rs`, and alpha release evidence; stable candidate rerun remains required |
| A1-02 | Safe initialization, root identity, trust, and project-bound selection | Native target evidence passing | yes | yes | yes | yes | yes | no | `src/app/init.rs`, `src/config/`, and alpha release evidence; stable candidate rerun remains required |
| A1-03 | Capability-root filesystem ingest and deterministic chunking | Native target evidence passing | yes | yes | yes | yes | yes | no | `src/ingest/`, filesystem/chunking suites, and alpha release evidence; stable candidate rerun remains required |
| A1-04 | Immutable SQLite evidence and atomic generations | Native target evidence passing | yes | yes | yes | yes | yes | no | `src/store/`, generation/recovery suites, and alpha release evidence; stable candidate rerun remains required |
| A1-05 | Exact, quoted, and active-only BM25 retrieval | Native target evidence passing | yes | yes | yes | yes | yes | no | `src/search/`, query/search suites, and alpha release evidence; stable candidate rerun remains required |
| A1-06 | Immutable citations, historical Get, and visible source drift | Native target evidence passing | yes | yes | yes | yes | yes | no | citation/Get/drift suites and alpha release evidence; stable candidate rerun remains required |
| A1-07 | Read-only Doctor foundation and actionable errors | Native target evidence passing | yes | yes | yes | yes | yes | no | Doctor/error suites and published alpha docs; stable candidate rerun remains required |
| A1-08 | Project-bound read-only MCP stdio | Native target evidence passing | yes | yes | yes | yes | no | no | Current read-only reconciliation is unreleased; PR #9 CI is green on both targets |
| A1-09 | CLI/MCP/API Search, Get, Status parity and opaque cursors | Native target evidence passing | yes | yes | yes | yes | no | no | protocol DTOs, cross-transport fixtures, and both PR #9 targets |
| EVAL-01 | Frozen 25-query lexical control | Complete local gate passing | yes | yes | yes | n/a | yes | no | `benches/agent_ab/` and `eval/LEXICAL_VARIANCE_DIAGNOSIS.md`; cross-build variance is diagnosed at the random source/document identity tie boundary, while independent-build ordering remains an explicit non-claim |
| A2-01 | Strict JSONL snapshot connector and authoritative lifecycle | Native target evidence passing | yes | yes | yes | yes | no | no | JSONL unit/process suites on both PR #9 targets |
| A2-02 | Named projects and project-local source management | Native target evidence passing | yes | yes | yes | yes | no | no | project and source process suites on both targets |
| A2-03 | Explicit filesystem-source registration | Native target evidence passing | yes | yes | yes | yes | no | no | `tests/filesystem_source_cli.rs` on both targets |
| A2-04 | Doctor integrity, bounded repair, and body-free reports | Native target evidence passing | yes | yes | yes | yes | no | no | Doctor and process suites on both targets |
| A2-05 | Verified backup and managed-backup inventory | Native target evidence passing | yes | yes | yes | yes | no | no | maintenance and managed-backup suites on both targets |
| A2-06 | Explicit index/config migration plan and apply | Native target evidence passing | yes | yes | yes | yes | no | no | N-1 and process migration suites on both targets |
| A2-07 | Prune, citation invalidation, and history floor | Native target evidence passing | yes | yes | yes | yes | no | no | maintenance suites on both targets |
| A2-08 | Durable forget, reader fencing, and guarded restore | Native target evidence passing | yes | yes | yes | yes | no | no | maintenance and multi-process suites on both targets |
| A2-09 | Confirmed whole-index deletion | Native target evidence passing | yes | yes | yes | yes | no | no | `tests/index_delete_cli.rs` on both targets |
| B1-01 | Pinned model manifest and explicit install/import lifecycle | Native target evidence passing | yes | yes | yes | yes | yes | no | model suites and PR #9 native CI |
| B1-02 | Verified-byte FastEmbed CPU inference portability | Native target evidence passing | yes | yes | yes | yes | yes | no | v2 native reports from run `30731369195` |
| B1-03 | Cross-architecture numerical compatibility and vector provenance | Native target evidence passing | yes | yes | yes | yes | yes | no | 3,456-component comparison, identical ordering, and full CI fan-in from runs `30731369195` and `30731864477` |
| B1-04 | sqlite-vec static packaging and filtered-KNN portability spike | Native target evidence passing | yes | yes | yes | yes | yes | no | Raw failures retained; bounded storage revision passes both targets and fan-in in run `30732989326` |
| B1-05 | Embedding schema, exact vector provenance, and index pins | Native target evidence passing | yes | yes | yes | yes | yes | no | Schema-v4 and tamper suites on both CI targets; real verified-artifact pin and indexed state in run `32542799076` |
| B1-06 | Five-state semantic/model lifecycle | Native target evidence passing | yes | yes | yes | yes | yes | no | State suites on both targets plus real installed/indexed product state in run `32542799076` |
| B1-07 | Atomic re-embed, unchanged-content reuse, capacity, recovery | Native target evidence passing | yes | yes | yes | yes | yes | no | Lifecycle suites on both targets plus real offline product re-embed in run `32542799076` |
| B1-08 | Vector-aware prune, forget, backup, and restore guarantees | Native target evidence passing | yes | yes | yes | yes | yes | no | Exact preservation/reclamation/deletion/restoration suites pass on both targets in run `32542799062` |
| B1-09 | Filtered semantic retrieval with project/source scope before KNN | Native target evidence passing | yes | yes | yes | yes | yes | no | Scoped/tie suites pass on both targets; real CLI and MCP vector retrieval passes in run `32542799076` |
| B1-10 | Semantic cancellation, timeout, memory, offline, typed model states | Native target evidence passing | yes | yes | yes | yes | yes | no | Worker/state suites on both targets, bounded native probe metrics, and real offline CLI/MCP inference in run `32542799076` |
| B1-11 | Weighted RRF across exact/BM25/vector candidates | Native target evidence passing | yes | yes | yes | yes | yes | no | Frozen fusion suites on both targets plus real CLI/MCP hybrid behavior and exact fan-in comparison in run `32542799076` |
| B1-12 | Hybrid overlap dedupe, stable ties, and bounded explanations | Native target evidence passing | yes | yes | yes | yes | yes | no | Dedupe/tie/explanation suites on both targets plus explained real hybrid product calls in run `32542799076` |
| B1-13 | Semantic/hybrid CLI, MCP, API, cursor, and isolation parity | Native target evidence passing | yes | yes | yes | yes | yes | no | CLI/MCP/process suites on both targets plus real model CLI/MCP behavior match in run `32542799076` |
| EVAL-02 | Stable 100-query, three-corpus, four-grade held-out set | Complete local gate passing | yes | yes | yes | n/a | yes | no | `eval/` freezes 100 tasks, three corpus blob sets, accepted byte spans, labels, query order, migrations, model, and retrieval settings |
| EVAL-03 | At least 30 preregistered semantic/paraphrase queries | Complete local gate passing | yes | yes | yes | n/a | yes | no | 35 semantic/paraphrase tasks validate before a run begins |
| EVAL-04 | Frozen external ripgrep, QMD, and lexical hSUM comparisons | Complete local gate passing | yes | yes | yes | n/a | yes | no | Report-only ripgrep 15.1.0 and QMD 2.5.3 setup/commands/models are frozen and recorded in the raw result |
| EVAL-05 | NDCG@10, MRR@10, exact top-three, and paired bootstrap gates | Complete local gate passing | yes | yes | yes | n/a | yes | no | Four-grade metrics and deterministic 10,000-resample paired bootstrap are unit-tested and persisted in the raw result |
| EVAL-06 | Evidence-based hybrid promotion or lexical-first disposition | Documentation complete | yes | yes | yes | n/a | yes | no | `eval/results/heldout-v1-2026-08-02-macos-arm64.{json,md}` requires `stable-lexical-hybrid-beta`: semantic gain/NDCG pass while MRR lower bound and exact-token top-three fail. Omitted CLI, MCP, and library modes therefore default to stable lexical; `auto`, `hybrid`, and `semantic` remain explicit beta opt-ins |
| Q-01 | Generation-boundary fault injection and prior-or-new recovery | Native target evidence passing | yes | yes | yes | yes | yes | no | Six process-death checkpoints prove exact prior-or-next recovery with a fresh Doctor/search process locally and in run `32543715602`; stable-candidate rerun remains open |
| Q-02 | Multi-process reader/writer and cancellation-versus-timeout qualification | Native target evidence passing | yes | yes | yes | yes | yes | no | Exact commit `e415dba` passes the complete local gate and both CI targets in run `32564056058`; real installed-model workers prove queued timeout, explicit cancellation without late responses, and recovery on both targets in run `32564056061`, while a separate-process vector reader proves bounded replacement refusal, retry, and stale-inode citation rejection |
| Q-03 | Same-target and cross-target deterministic ordering | Native target evidence passing | yes | yes | yes | yes | yes | no | Exact-head stable lexical qualification run `32662886698` at `f857d48` reuses one frozen index for five fresh CLI and five fresh MCP processes on each supported target; every ordered citation, duplicate set, degradation flag, and explanation matches; independent-build UUID variance remains diagnosed, and hybrid remains beta under EVAL-06 |
| Q-04 | 100,000-chunk performance and component latency evidence | Focused tests passing | yes | yes | no | no | yes | no | Fresh Mac and Linux each complete 2,250 frozen observations on `5ca552c`. Mac passes every gate with fresh ingest/inference; Linux ordinary lexical p95 118/117/116 ms fails <100 ms, all other class/CV/protocol gates pass. Complete raw observations, cold/RSS/storage, provenance and summaries independently reviewed. Earlier crashes/failures remain retained. No same-candidate cross-platform pass. See `eval/RETRIEVAL_QUALIFICATION_2026-10-23.md` |
| Q-05 | Report-only 1,000,000-chunk stress and cancel storm | Native target evidence passing | yes | yes | yes | no | yes | no | Linux run `41410432393` passes all ten report-only million-passage checks on `5ca552c`: 80 probes return evidence, no deadlines, old snapshots retained, cancellation recovers and metadata/storage/RSS recorded. Raw results and summaries independently reviewed. No million-passage latency SLO or stable-release pass implied. Earlier failures and passes remain retained. See `eval/results/retrieval-stress-41410432393-5ca552c/REVIEW.md` |
| Q-06 | Security, privacy, supply-chain, and recovery reviews | Focused tests passing | yes | yes | no | no | no | no | Commit `67db45d` remediates the six TLS advisories from run `39510521224`; full local contributor/dependency gates and fresh dependency policy run `39535772624` pass. The 1800-second-per-parser campaign passes all six targets (664,006,230 executions) in run `39655481738`; independent semantic/distribution/recovery review remains open |
| Q-07 | Pinned Codex, Claude Code, and generic cross-client dogfooding | Complete local gate passing | yes | yes | yes | no | yes | no | Protocol v2 passes on macOS arm64 with generic MCP, Codex 0.149.0-alpha.4.1, and Claude Code 2.1.296 against the ba527f9 binary. Both agent streams contain successful search/Get calls and verified body/source hashes; final citations match. V1 failure is retained. See `eval/VERIFICATION_2026_10_21.md` and its raw report/receipt. Linux and stable-candidate qualification remain open |
| Q-08 | Clean-machine CLI and MCP DX trials on both targets | Native target evidence passing | yes | yes | yes | yes | yes | no | Source-bound workflow-dispatch run `32659795028` binds checkout, source, and base to `037affd` plus tree `cd999b2`, then passes five fresh offline CLI/full-MCP trials per supported target and independently verifies both reports before cross-target fan-in; exact-head candidate trials also pass in run `32662886697` |
| Q-09 | Generated CLI, MCP, config, and error references plus link checks | Documentation complete | yes | yes | yes | yes | yes | no | Eight implementation-derived pages and native generation/link gates pass. `hsum-site2` PR #6 merged at `d0b3cce`; the production HTTP/content audit passes all 77 pages. Receipt: `eval/results/release-docs-2026-10-21-receipt.json`. Stable candidate rerun remains required |
| Q-10 | Executable stable quickstart and compatibility-policy verification | Native target evidence passing | yes | yes | yes | yes | yes | no | README version/command/privacy, stable lexical omitted-mode default, and 27-row controlled capability policy are executable gates; source-bound run `32659795028` passes five isolated offline artifact trials on each supported target and exact-head candidate trials pass in run `32662886697`, while stable signed-tag qualification remains open |
| DIST-01 | crates.io source distribution and locked install smoke | Native target evidence passing | yes | yes | yes | yes | yes | no | The explicit Cargo allowlist and package smoke prove the locked source archive/install boundary on both targets in run `32546275484`; current `cargo-binstall` metadata disables QuickInstall, maps both supported release archives, and run `32659795028` installs only hSUM from real alpha.4 assets with strategy `crate-meta-data` on both targets, without compile fallback or telemetry. Registry discovery remains unavailable because no crate has been published |
| DIST-02 | Supported prebuilt archives, checksums, and installer verification | Implemented | yes | yes | yes | yes | yes | no | Alpha path exists; the draft verifier rejects extra/missing assets, corrupt payloads, and archive sidecars not bound to their exact filenames, and the 2026-08-23 API audit confirms repository release immutability is enabled; a stable candidate is still required |
| DIST-03 | Detached signatures, SBOM, attestations, license inventory | In implementation | no | no | no | no | yes | no | `1124336` implements and independently reviews stable authority checks, offline detached signatures, exact asset verification, SBOM/license inventory and source-bound attestations. Real disposable-key tests pass locally and in CI. Production key pins, independent key distribution and actual signed artifacts remain open; the complete requirement is not yet credited |
| DIST-04 | macOS Developer ID signing and notarization | In implementation | no | no | no | no | no | no | Protected stable workflow implements mandatory Developer ID signing, notarization acceptance and Gatekeeper verification. Apple credentials and protected environments remain unconfigured; real production signing/notarization has not run. See `docs/stable-release-signing.md` |
| DIST-05 | Stable release smoke, reproducibility, rollback, and publication | In implementation | no | no | no | no | no | no | Draft/publish workflow, binary reproducibility, upgrade, signed installer and offline smoke routing are implemented and reviewed. Actual signed-asset five-trial native qualification, rollback/compromise drill, registry ownership/publish verification and immutable publication remain open |
| FINAL-01 | TODO/status reconciliation and intended-vs-implemented audit | In implementation | no | no | no | n/a | no | no | Current status reconciliation records 5ca completed evidence and b708 pending qualification. Complete intended-versus-implemented audit waits for final dispositions; partial updates do not close this row |
| FINAL-02 | Complete code, security, documentation, and release review | In implementation | no | no | no | n/a | no | no | Independent AI reviews cover connection/cursor/WAL repairs, bounded ranking, stable workflow and signature/installer routing. Complete final-candidate security, recovery, documentation and distribution review remains open; scoped review is not an external security audit |

## Explicit canonical exclusions

| ID | Requirement | Status | Authority |
|---|---|---|---|
| X-01 | Optional watch mode | Excluded | Canonical optional/post-v0.1 classification |
| X-02 | HTTP transport | Excluded | Stable v0.1 is MCP stdio only |
| X-03 | Web UI or hosted service | Excluded | Canonical non-goal |
| X-04 | Generic live-connector framework | Excluded | Canonical non-goal |
| X-05 | Plugin ABI or executable hooks | Excluded | Canonical non-goal |
| X-06 | Post-v0.1 transports and interfaces | Excluded | Canonical non-goal |
| X-07 | Additional platforms outside macOS arm64/Linux x86_64 | Excluded | Stable support matrix |
| X-08 | Reranking, recency, query expansion, source diversity, implicit context | Excluded | Evaluation-gated post-v0.1 experiments |

## Percentage rules

Percentages are calculated only from the 54 in-scope rows above; exclusions
never increase completion.

- **Implementation coverage:** rows with `Implementation = yes` divided by 54.
- **Focused-test coverage:** rows with `Focused tests = yes` divided by the
  rows where focused tests apply.
- **Full stable-program evidence:** all earned `yes` cells divided by all
  applicable evidence cells across Implementation, Focused tests, Complete
  local gate, Native targets, Documentation, and Release gate. `n/a` cells are
  removed from the denominator.
- **Release-qualified coverage:** rows with `Release gate = yes` divided by 54.

Mechanically checked snapshot at this revision:

- Stable core implementation coverage (A1/A2/B1 rows): **100.0%** (31/31).
- All in-scope implementation coverage: **90.7%** (49/54).
- Full stable-program evidence: **70.3%** (222/316 applicable evidence cells).
- Release-qualified coverage: **0.0%** (0/54); the published alpha is not a
  stable candidate qualification.

The handoff's approximate 80% core-feature and 65% full-program figures remain
historical estimates calculated before this requirement/evidence denominator
existed; they are not mixed with ledger percentages.

## Current blocker register

Latest completed performance qualification fails only Linux ordinary lexical
latency on `5ca552c`; Mac latency, consistency and fresh setup pass that candidate.
Candidate `b7086f9` has independently reviewed code and diagnostic evidence;
full same-candidate Linux runs and fresh Mac preparation are in progress.
Final-candidate native results, client evidence and complete release review
remain open. Retained failure reports are never replaced by resampling.

The owner still needs to supply Apple Developer ID/notarization authority,
offline artifact-signing authority and independent public-key distribution,
protected release environments and registry ownership/publish access. The
actual signed assets require both-target clean-machine and compatibility
verification plus a recorded rollback/compromise exercise before publication.
These authority dependencies do not block remaining engineering work. Hybrid
remains beta and lexical remains the default; no new cost or retrieval-quality
superiority claim is made or needed for that disposition.

Evidence-cell counts are unchanged in this checkpoint: partial stable workflow
implementation and scoped reviews do not automatically complete the whole
DIST/FINAL requirements. The final audit must credit their applicable cells
from retained evidence before making a new completion-percentage claim.
