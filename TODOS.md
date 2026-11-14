# hSUM remaining work

This backlog tracks work after the public `0.1.0-alpha.4` filesystem/lexical
release. It does not treat already implemented
init, trust, ingest, exact/BM25 search, immutable `get`, status, read-only
doctor, client configuration, Codex integration management, workspace-dynamic
MCP, or the no-`sudo` release installer as future work.

Completed launch checkboxes summarize the evidence recorded in
`outputs/IMPLEMENTATION_STATUS.md`; later backlog items are not release claims.

## Plan authority and execution order

The canonical roadmap is `work/local-rust-evidence-bus-design.md`. The
read-only MCP reconciliation is recorded in
`docs/superpowers/specs/2026-07-31-original-plan-reconciliation-design.md`.
Continue in this order:

1. extract shared Search/Get/Status application handlers and close complete
   CLI/MCP evidence-packet parity;
2. establish the frozen 25-query evaluation schema and baseline;
3. preserve the completed original Alpha.2 data-lifecycle guarantees below;
4. evaluate semantic retrieval only after the lexical baseline is frozen.

Optional watch mode and additional integrations are not on the critical path.

## Current release execution queue — 2026-11-05

Follow `eval/STABLE_V0_1_RELEASE_PLAN_2026-10-31.md`. Latest completed candidate
`5ca552c` passes fresh Mac 100k and Linux report-only million-passage stress;
Linux ordinary lexical p95 118/117/116 ms still fails <100 ms. All 4,500 raw
observations and fresh setup metrics were independently reviewed. Previous
failures remain retained.

Candidate `b7086f9` adds bounded lexical frontier selection. Independent source
review, full local contributor checks, 35 optimized search tests and release
smoke pass. Mac diagnostic results match exactly, with control drift preventing
a reliable speed claim. Linux diagnostic 41861893939 independently confirms identical results and
broad-query median 124/97/124 ms. Full Linux 100k/stress runs 41919201638 and
41919206856 and fresh Mac preparation now run on the same candidate; their
results remain pending. Hosted Mac standard checks are retried after capacity
cancellations before execution. The stable draft/publish workflow is implemented and
reviewed, while owner Apple/offline signing authority, protected environments,
final client/release review and signed-artifact qualification remain open.

## Historical release execution queue — 2026-10-24

The feature phases above are implemented. Continue the existing qualification
plan in this order; the canonical denominator remains
`outputs/STABLE_V0_1_COMPLETION_LEDGER.md`.

1. **Q-04: repair measured retrieval bottlenecks.** Raw paging is repaired at
   `95784f0`, and all seven standard CI workflows pass that commit. The next
   identifier join-order repair `b975bcc` passes all seven workflows and changes
   retained-Mac diagnostic timeouts to 190 ms median; see
   `eval/RETRIEVAL_SCALE_Q04_DIAGNOSIS.md`. Covered lexical ranking now passes
   the complete local gate, release smoke, and an actual 100k schema-4-to-5
   migration with backup; all seven standard workflows pass `5e4b4e0`.
   Ordinary diagnostic server time improves to
   184–2331 ms from 8733–9332 ms plus a timeout; it still misses the 100 ms
   target. Warm identifier/raw-quote controls are unchanged, while the mixed
   query sequence remains cache-sensitive. Profile the remaining lexical and
   identifier budget, then vector preflight. Preserve
   project scope, byte verification, ranking, and cursor order. Each repair
   needs a failing regression, complete local gate, and optimized before/after
   evidence before a full native rerun. Completed run `40004812595` at `1ce11d0`
   now contains all 2,250 observations: identifier p95 129–141 ms and ordinary
   lexical 283–286 ms fail; fallback and hybrid pass, and total-p95 CV passes
   at 1.411687427%. Exact recomputation, cold, RSS, storage, and raw failure are
   retained in `eval/results/retrieval-scale-40004812595-1ce11d0/REVIEW.md`.
   The offending ordinary query uses 50 candidates; profile broad ranking and
   the unassigned orchestration budget before another expensive 100k rerun.
   Reduced Mac A/B/A sampling on `b6591b7` identifies about 80 ms of repeated
   WAL attachment/reconstruction cost: keeping a read-only attachment alive
   changes identifier median 121 -> 42 -> 122 ms across normal/keeper/released
   controls, and ordinary lexical 258 -> 177 -> 259 ms. Broad ranking still
   misses 100 ms. This is a diagnostic control, not a production keeper or
   native Linux attribution. Preserve snapshot/replacement and lock safety in
   any repair; see `eval/results/query-open-profile-b6591b7/REVIEW.md`.
2. **Q-05: resolve vector preflight and prove cancellation at scale.** Keep
   missing/extra/NULL/source-partition and vector-payload integrity checks.
   Block-level validation now reads each referenced payload once and rejects
   invalid offsets, including the previously accepted NULL case. Native 100k
   synthetic SQL improves from 911–930 ms to 112–118 ms; physical overflow-page
   corruption is still detected. Native run `39888790398` still fails setup
   with a queued `blocking_admission` deadline. The next source-partition
   optimization formats each distinct UUID once: 64-source synthetic 100k
   validation takes 55–58 ms versus 117–127 ms; four concurrent million-vector
   checks take 2.58–2.62 s versus 5.38–5.84 s in shared in-memory storage.
   See `eval/RETRIEVAL_STRESS_Q05_DIAGNOSIS.md`. These are diagnostics, not
   qualification. Demonstrate two active model workers, cancellation without
   late responses, and successful lexical/hybrid recovery on the native
   million-passage fixture. Prior run `39981593244` at `1ce11d0` reaches
   post-cancellation lexical recovery, then fails its `mcp_tool` deadline.
   Worker setup progressed, but there is no complete stress JSON report.
   The recovery bottleneck is now reproduced: duplicate-heavy paging reran
   the full BM25 ranking ten times. Cursor repair `3827248` preserves the
   500-candidate boundary and passes the focused red/green regression, full
   contributor gate, release smoke, paired result checks, and small real-model
   cancellation. Native rerun `40008791029` now passes the frozen Linux
   report-only stress protocol on that exact candidate: 75 scale probes,
   five final hybrid probes, no deadlines, two paused workers, eight
   cancellations, no late responses, lexical/hybrid recovery and all recorded
   metadata/storage/memory checks. Reviewed raw evidence is retained in
   `eval/results/retrieval-stress-40008791029-3827248/REVIEW.md`. This does not
   close 100k latency, Mac, or final stable-candidate qualification.
3. **Q-04/Q-05: rerun both supported native targets.** Use the corrected frozen
   corpus and one recorded candidate, retain raw failures as well as passes,
   and require every latency/protocol/CV gate. The retained partial Mac index
   remains diagnostic only. Do not spend another full embedding run merely
   to reproduce an already established bottleneck. Fresh Linux 100k run
   `40004812595` and local M2/16 GB preparation started on `1ce11d0` with
   the corrected corpus. Mac cold-cache measurement requires local `sudo`
   authentication. The authenticated launcher correctly refused measurement
   after Mac preparation failed with child SIGBUS/-10 (`prepare.exit = 2`).
   Exact failed DB/WAL/SHM and crash bytes are retained locally. A disposable
   clone passes quick_check and has all 100,000 cached embeddings, but no
   committed vector membership. A native probe reproduces POSIX lock loss
   when validation closes another descriptor for SQLite's SHM inode; repair
   that shared-store invariant before a large rerun. Repair `b6591b7` now passes
   the failing-before/passing-after cross-process lock regression, full local
   gate, optimized smoke, paired correctness and small cancellation checks.
   A separate clone passes full Doctor before/after and commits all 100,000
   memberships in 39.651 s using cached inference. Its query-protocol launcher
   completes all 2,250 observations: identifier p95 522/299/211 ms, ordinary
   lexical 502/400/371 ms and hybrid 655/549/470 ms fail their every-run limits;
   fallback 322/255/225 ms passes. Total-p95 CV 18.928468601% fails, and fresh
   ingest/inference throughput deliberately remains unqualified in that
   recovery setup. The actual cold eviction, raw order/counts, summaries, RSS
   and storage are reviewed in
   `eval/results/retrieval-scale-macos-recovery-b6591b7/REVIEW.md`.
   All seven standard workflows pass `99d51f9`, whose production sources match
   `b6591b7`; both native contributor logs include the passing lock regression.
   The initial ledger failure remains retained; 222/316 (70.3%) is verified.
   See `eval/MACOS_100K_SIGBUS_DIAGNOSIS.md`. All path/owner/no-follow checks and
   candidate boundaries remain enforced. Both available query reports are
   complete failures; the reviewed status comparison spans different
   candidates and cannot establish relative platform speed. Fresh setup and
   a same-candidate two-platform pass remain open. These results stay separate
   from `3827248` stress evidence. No benchmark remains active or awaiting
   authentication; diagnose/repair before another expensive qualification run.
   See `eval/RETRIEVAL_QUALIFICATION_2026-10-23.md` for receipts and remaining
   gates. No retrieval-quality or token-cost superiority follows from this work.
4. **Q-07 and evaluation: finish client and cost evidence.** Run pinned Linux
   client dogfood and repeat both targets on the selected candidate. Before
   making a superiority claim, freeze reviewed current labels and corrected
   prompts, then run repeated paired trials on multiple repositories with an
   iterative native-tool baseline. The existing 50-call pilot establishes
   neither a cost nor a quality advantage.
5. **Q-06, Q-09, FINAL-01/02: reconcile and review the candidate.** Review
   security, recovery, distribution, documentation, and compatibility against
   the final source; verify production references again. Record independent
   review separately from the author's own checks.
6. **DIST-03/04: finish signing and notarization.** Prepare and test the
   verification/release path without production credentials. Configure the
   owner's dedicated offline signing identity and Apple Developer account
   when available; those external setup steps remain deferred.
7. **DIST-05: qualify and publish the stable artifact.** Run reproducibility,
   signed-archive verification, install/upgrade/rollback smoke, and the final
   ledger audit on the actual candidate. Publication and registry release
   follow the authorized stable-release procedure only after these pass.

## P0 — Public alpha.2 launch gates (completed or remediated)

- [x] Choose and add the software license. Done 2026-07-21: dual
  `MIT OR Apache-2.0` (`LICENSE-MIT`, `LICENSE-APACHE`, Cargo.toml `license`).
- [x] Record the owner's redistribution attestation and residual-risk policy
  for every shipped brand asset. Recorded 2026-07-21 in
  `assets/brand/PROVENANCE.md` for original Photopea composites over heavily
  transformed historical references. This is not blanket clearance of every
  underlying work: they are not individually cataloged, and any asset later
  identified as restrictively sourced must be replaced.
- [x] The public repository, security-reporting policy, versioned documentation
  host, and rollback/compromise procedure exist. Before the tag, the operator
  verified `main` branch protection, required CI checks, private vulnerability
  reporting, and the release GPG variables.
- [x] Run the complete formatting, strict-Clippy, test, doctest, tampered-input,
  targeted rebuild crash/fault, and no-network suites from a clean checkout.
- [x] Prove source and release builds on clean macOS arm64 and Linux x86_64
  machines. Those clean jobs establish the alpha support matrix; other targets
  remain unsupported.
- [x] Run the exact README CLI and MCP paths against the candidate artifact,
  including first-use timing, stdout/stderr separation, generated client
  configuration, cancellation, partial-ingest exits, and recovery of an index
  created by the checksum-pinned published alpha.1 binary.
- [x] Require a byte-for-byte isolated rebuild, then produce checksummed
  archives, per-target Syft SBOMs, GitHub SBOM attestations, and a GPG-signed
  tag. Alpha archives may contain a macOS binary with only a linker-generated
  ad-hoc signature when the Gatekeeper warning is documented; alpha makes no
  Developer ID, installer, or notarization claim and remains unavailable
  through crates.io.
- [x] Generate and validate a deterministic Cargo-declared license snapshot
  against the published alpha.2 `Cargo.toml` and `Cargo.lock` hashes during the
  post-release audit. This snapshot was not attached to the alpha.2 release.
- [x] Freeze release notes and compatibility statements from the artifact actually
  tested. Do not claim benchmark, signing, installer, or support gates before
  their evidence exists.

## P0 — Before the next public release

- [x] Implement the frozen 100,000-chunk retrieval qualification harness.
  `benches/retrieval_scale/` now owns the deterministic corpus/query contract,
  3-process warm/cold protocol, raw and summarized stage telemetry, RSS and
  storage evidence, ingest throughput, class SLOs, and CV gate. Its fast tests
  run in `cargo xtask check` without running the expensive benchmark.
- [ ] Pass that harness on Apple M2/16 GB and the release Linux x86_64 runner,
  publish both immutable raw reports and a reviewed comparison, and investigate
  any class SLO or total-p95 CV failure before release. Exact-source Linux run
  `32655822954` completed the frozen 100,000-passage setup but failed when the
  all-match `ordinary-02` BM25 query exceeded its 10,000 ms request deadline.
  `eval/RETRIEVAL_SCALE_Q04_DIAGNOSIS.md` binds the verified setup artifact and
  records the FTS-first repair that preserves the frozen identity tie boundary.
  Linux rerun `39510576430` progressed past that query, then failed on the
  mislabeled `"x::y"` fallback fixture. The corrected `"x^y"` fixture and
  pre-embedding query-class check pass all 19 lexical paths on a small real
  corpus. Apple M2 preparation was interrupted; its partial index is diagnostic
  only and still exposes slow chunk lookups. Run `39638597258` now completes
  all 2,250 Linux observations but fails every class SLO (identifier 3.42 s,
  lexical 0.58 s, fallback 3.77 s, hybrid 3.99 s); CV passes at 0.149%.
  Profile exact-candidate and vector-preflight work before another full run.
- [x] Prepare the crates.io source package without publishing it. Completed
  2026-08-22: `Cargo.toml` has an explicit source allowlist and complete package
  metadata, the internal `xtask` binary is feature-gated out of ordinary
  installs, and `scripts/package-smoke.sh` packages locked/offline, validates
  the exact required/prohibited archive boundary, installs from the extracted
  crate, and verifies the version and native target. Both supported targets
  pass in workflow run `32546275484`. The current manifest also contains
  target-specific `cargo-binstall` release-archive metadata with QuickInstall
  disabled; workflow run `32659795028` resolves the real alpha.4 assets through
  `crate-meta-data` on both targets, installs only hSUM, disables telemetry,
  and proves no compilation fallback occurred. This does not replace the open
  registry-publication gate. The ONNX Runtime build dependency may use the
  documented network path during source compilation.
- [ ] Publish to crates.io only from an authorized stable release after the
  stable candidate, ownership, rollback, and post-publication install gates
  pass. No current hSUM version is published there.
- [ ] Exercise the prepared draft-first immutable-release path in a real
  tag-triggered run: attach the Cargo license inventory, include it and both
  SBOMs in `SHA256SUMS`, and publish only after every draft asset is present.
  - Current-checkout checkpoint: `scripts/verify-release-assets.sh` rejects any
    missing or extra release asset/checksum entry, binds each archive sidecar
    to its exact filename, and verifies every recorded byte. The release
    workflow now assembles the exact set as a draft,
    re-downloads it into an empty runner directory, re-verifies it while the
    release is still private, and only then publishes. This checkbox remains
    open until an authorized signed tag exercises that path end to end.

## P1 — Alpha hardening and operations

- [x] Finish shared Search/Get/Status use-case handlers over narrow store and
  drift-observation APIs. Completed 2026-07-31: CLI and MCP now execute all
  three read-only evidence paths through `src/app/`, including one-snapshot
  Status counts/health, post-transaction storage diagnostics, bounded source
  probing, transport-specific field/page limits, and shared CLI/MCP
  cursor-snapshot validation.
- [x] Move CLI and MCP onto shared protocol DTOs, complete status packet
  parity, and implement the advertised CLI cursor contract. Completed
  2026-08-01: exact Get, both Search and Status compatibility envelopes, and
  the opaque snapshot/query-bound cursor codec now live in `src/protocol/`.
  The shared process fixture compares the complete Get object and the complete
  normalized authoritative Search and Status cores, proves historical-citation
  verification, and pages one frozen ordering across CLI → MCP → CLI. Frozen
  cursor-vector, malformed/query mismatch, ingest-staleness, field-bound, and
  transport-trimming tests lock the protocol and adapter boundaries.
- [x] Add the checked-in 25-query public gold set, graded labels, and frozen
  evaluation manifest before changing retrieval weights or making comparative
  quality claims. Completed 2026-08-01: `hsum-public-gold-25-v1` freezes five
  tasks in each of five query classes, 0/1/2 document judgments, answer
  patterns, a JSON Schema, a SHA-256 pin, an isolated corpus builder, and three
  independent index builds. hSUM has the best mean quality in this internal
  baseline but is much slower than grep and varies materially across fresh
  builds; it is the frozen lexical control for later experiments. See
  `benches/agent_ab/README.md`.
- [x] Preserve the frozen gold labels while diagnosing fresh-index ranking
  variance. Completed 2026-08-22: `eval/LEXICAL_VARIANCE_DIAGNOSIS.md` traces
  the seven affected tasks to the explicit source/document UUID tie-break
  after equal public scoring signals. The portable same-index contract passes
  on both targets; independent rebuilds remain an explicit non-claim and must
  publish ranges until a separately preregistered identity/ranking revision.
  Exact measurements remain in `benches/agent_ab/` outside the evaluated
  corpus.
- Make the lower-level prepared-snapshot store mutators crate-private before
  any library or plugin ABI is exposed. `IndexDb::apply_filesystem_snapshot*`,
  the prepared-document types, and the `#[doc(hidden)]` debug helpers
  (including the synthetic snapshot-state writer used by the WAL
  torn-read fixture) are `pub` today only because integration tests link the
  crate as a library; a public ABI needs a dedicated test-support facade
  instead.

- Alpha.2 CI now exercises the checksum-pinned published alpha.1 executable.
  Keep that N-1 fixture and add an explicit diagnosis path for every future
  schema change. Unknown/newer indexes must remain read-only and unmodified.
- Rebuild process-death coverage now exercises trust removal, database
  removal, replacement creation, and replacement registration. Expand fault
  injection across the remaining durable boundaries, including disk-full,
  WAL/checkpoint, pointer rollback, and multi-process reader/writer recovery.
- The verified no-`sudo` installer is part of the alpha.4 release train.
  Before removing the explicit unsigned-alpha acknowledgement on macOS,
  provide Developer ID signing and notarization.
- Add parser fuzz targets for citations, MCP frames and cursors, queries,
  configuration, trust files, and raw connector keys.
- [x] Generate the CLI, MCP schema, error catalog, configuration, JSONL, API,
  and managed-layout reference pages from the implementation. The contributor
  gate now rejects byte drift, unsafe/missing local links, and any public error
  URL that does not map to its generated subcode entry.
- [x] Deploy the 12 missing alpha.4 error pages. Completed 2026-10-21:
  `hsum-site2` PR #6 merged, Vercel deployment passed, and
  `cargo xtask references --check-remote` passed all 77 production pages.
  Repeat the bounded HTTP/content audit before the stable release.
- Add an explicit source-configuration command before exposing include,
  exclude, file-size, or sensitive-path overrides to end users. The current
  CLI intentionally persists conservative defaults.
- Add privacy-safe diagnostic export only after preview/redaction rules and a
  no-automatic-upload guarantee are tested.

## P1 — Optional watch mode

- **What:** Add a long-running local watcher that requests a full authoritative
  rescan when configured filesystem sources change.
- **Why:** Result-level drift is visible today, but freshness still requires
  explicit `hsum ingest`.
- **Constraint:** Filesystem events are hints, never the source of truth.
  Daemon lifecycle, coalescing, missed-event recovery, resource ceilings, and
  lock behavior need their own threat and recovery model.
- **Depends on:** Published generation-recovery evidence and measured demand
  after dogfooding.

## P1 — Alpha.2 data lifecycle

- [x] Add a strict generic JSONL snapshot connector with bounded records,
  canonical source identity, authoritative deletion semantics, and fuzzed
  parsing. Completed 2026-08-01 for the connector core: whole-file UTF-8 JSONL
  validation, duplicate-key/ID rejection, decoded-content citation coordinates,
  stable `(source UUID, id)` identity, explicit and authoritative tombstones,
  deletion confirmations, atomic multi-JSONL-source carry-forward, strict
  pre-mutation abort, one generation/epoch switch per successful batch,
  schema/doctor coverage, immutable Get with `snapshot_only` freshness,
  disk/quota preflight and quota status, and property tests are verified.
- [x] Expose selected-project JSONL source add/list/confirmed-remove and atomic
  mixed filesystem/JSONL ingest. Completed 2026-08-01 with repeatable source
  selectors, strict pre-mutation abort, default partial exit `6`, soft source
  detachment, active-search exclusion, and historical citation reads.
- [x] Support named project create/list/use, project-local JSONL attach/detach,
  and filesystem-root replacement without weakening project filtering or MCP
  binding isolation. Completed 2026-08-01 with stable binding UUID retargeting,
  scope-revision-only membership changes, broad-root refusal, compensating
  trust rollback, orphan-source retirement/reactivation, historical Get, and a
  two-root real-process lifecycle test.
- [x] Add Alpha.2 Doctor integrity, bounded repair, and support-report modes.
  Completed 2026-08-01 by retaining the full read-only scan for bare Doctor and
  `--integrity`, limiting confirmed repair to abandoned generation rows under
  the writer lock with full pre/post validation, and writing private,
  non-overwriting canonical reports that exclude bodies, queries, source
  identities, connector keys, and paths.
- [x] Add explicit `backup`, `prune`, and migration plan/apply ceremonies with
  capacity estimates, immutable plan hashes, confirmation, rollback guidance,
  and released N-1 fixtures. Completed 2026-08-01 with verified sidecar-free
  online backups, schema-2-to-3 fixture coverage, exact live re-planning under
  the writer lock, non-overwriting outputs, and post-apply Doctor validation.
- [x] Define prune citation impact by immutable document-revision namespace. The
  manifest must enumerate affected version identities and their canonical
  stored-chunk citations; every resolvable composite `get` citation under an
  affected index/source/document/revision tuple is invalidated by that same
  namespace without requiring read-time citation issuance tracking. Completed
  2026-08-01 with canonical JSON manifests stored in the schema-3 audit ledger,
  a monotonic history-floor model, and real-process citation invalidation.
- [x] Add durable `forget` and guarded `restore` only after body-free
  tombstones, copied-database behavior, old-reader fencing, backup interaction,
  and physical-rewrite crash recovery are proven. Completed 2026-08-01 with a
  pruned-baseline requirement, connector-key suppression across every future
  revision, an external body-free hash chain and replacement epoch, shared
  reader/exclusive replacement fencing, atomic compacted replacement,
  recovery/safety backups, a forget-emitted exact-state restore plan,
  idempotent resume, raw-byte/copy/process coverage, and checkpoint crash tests.
- [x] Add hashed user-configuration and trust-registry migration without
  implicit mutation. Completed 2026-08-01 with current-plus-N-1 diagnosis,
  schema/epoch validation, exact source and target hashes, private pre-change
  backups, two-file writer locking, stale/confirmation refusal, structural
  plan validation, atomic per-file replacement, interrupted-apply resume, and
  real-process proof that ordinary context reports `MIGRATION_REQUIRED`
  without rewriting either file.
- [x] Add explicit filesystem-source registration without implicit attachment
  or ingest. Completed 2026-08-01 with canonical-directory and broad-root
  safety checks, conservative persisted discovery policy, exact
  name/root/config idempotency, collision refusal, transactional capacity
  enforcement, orphan reactivation with stable UUID, and process proof that
  registration leaves project scope, trust selection, generations, epochs,
  and evidence unchanged until confirmed `project set-root` activation.
- [x] Add canonical confirmed whole-index deletion. Completed 2026-08-01 with
  exact logical-name targeting, Doctor and UUID/name validation, writer and
  reader fencing, deterministic config/trust locking, configured-default and
  all-binding cleanup, fixed-path quarantine commit/resume, parent-directory
  durability reporting, stale-pointer non-authorization, other-index
  preservation, and real-process lock/failure/recovery proof.
- [x] Finish the remaining canonical Alpha.2 management surface before local
  semantic retrieval. Completed 2026-08-01 with a bounded private registry for
  every CLI-created index backup, lossless path identity, selected/all-index
  inventory, exact receipt revalidation, crash-resumable reservations, and a
  required `--keep-managed-backups` or `--purge-managed-backups` forget choice.
  Purge preflights every entry before evidence mutation, deletes only unchanged
  private single-link sidecar-free files, clears missing records idempotently,
  and leaves user-created copies and forensic storage remnants explicitly out
  of scope. Real-process tests cover missing-choice refusal, keep/purge,
  changed-backup preflight, untracked-copy preservation, and inventory cleanup.

## P2 — Local semantic retrieval

- Evaluate an explicit, pinned local model install/import workflow; alpha.1 has
  no model or network path.
  - Current-checkout checkpoint: the manifest-backed artifact lifecycle is
    implemented for `bge-small-en-v1-5-fp32`. Install is the sole HTTPS path;
    air-gapped import, inventory, full verification, and pin-aware removal use
    the same content-addressed cache. An opt-in FastEmbed `5.17.4` adapter now
    re-hashes those bytes, pins CLS pooling, validates normalized 384-value
    outputs, and records fixed CPU latency/RSS evidence without storing
    vectors. Native Linux x86_64 and macOS arm64 v2 probes pass, record all
    3,456 reference components plus exact model/runtime/input provenance, and
    pass the preregistered cross-architecture component, vector, cosine,
    distance, and deterministic-ordering contract. Production schema-v4 vector
    storage now passes the complete local gate. Workflow run `32542799076`
    additionally installs the real pinned artifact, re-embeds a product index
    offline, exercises CLI and MCP retrieval on both targets, and compares the
    cross-target product contract. Stable release qualification remains open.
- Prove filtered vector scope correctness, deterministic equal-distance
  ordering, portable SQLite/vector packaging, memory bounds, cancellation, and
  air-gapped model import before exposing semantic or hybrid modes.
  - Current-checkout checkpoint: raw `sqlite-vec 0.1.7` proves filtered scope,
    WAL reader visibility, shadow-slot flips, bounded memory, and corruption
    refusal, but its cutoff membership depends on insertion order and it masks
    `SQLITE_INTERRUPT` as `chunks iter error`. The canonical storage revision
    uses filtered `K+1` plus a source/slot-scoped exact tie fallback and maps the
    generic error only from owned cancellation/deadline state. The complete
    local gate passes. Native workflow run `30732989326` passes on Linux x86_64
    and macOS arm64 with identical revised tie membership and dependency
    identity, closing the portability prerequisite for production vector
    storage.
  - Current-checkout storage/lifecycle checkpoint: schema v4 pins one immutable
    embedding profile per index, stores canonical 25-field provenance and
    content-addressed vectors, and maintains active membership in sqlite-vec
    A/B shadow slots. `init --embedding-model` is offline and pins without a
    download; `ingest --reembed` verifies the exact installed artifact, skips
    cached inputs before inference, preflights capacity, batches at most eight,
    and atomically flips a complete generation. Doctor validates provenance,
    cache, and slot parity. Backup preserves vectors exactly; prune reclaims
    only historical cache/provenance; physical forget removes affected vector
    evidence; guarded restore recovers it byte-for-byte. Focused suites, the
    serialized complete local test gate, formatting, and strict all-feature
    Clippy pass. The native suites and the real offline product re-embed in run
    `32542799076` now pass on both supported targets.
  - Current-checkout filtered-retrieval checkpoint: semantic core requests now
    accept exactly one validated, finite, normalized 384-value query vector and
    refuse absent or model-incompatible active vector generations. One SQLite
    read snapshot selects the active A/B slot, enumerates at most 64 active
    project sources, and applies each source UUID as the sqlite-vec partition
    predicate before KNN. Each source uses filtered K+1 at K=50 and an exact
    scalar cosine/rowid fallback only for cutoff ties; merged candidates use
    distance, source UUID, document UUID, and start-byte ordering before the
    existing guarded passage decoder and deterministic dedupe path. Adversarial
    source-isolation and reverse-insertion tie tests, semantic lifecycle and
    validation fixtures, all lexical search contracts, the serialized complete
    local suite, formatting, and strict Clippy pass.
  - Current-checkout semantic-worker checkpoint: query inference is isolated in
    exactly two private child processes with at most eight queued leader jobs;
    identical in-flight requests coalesce without weakening that admission
    bound. Requests are limited to 4,096 UTF-8 bytes and bounded JSON-lines
    frames, use only the verified local artifact cache, and return exact typed
    missing, unverified, incompatible, busy, restarting, cancelled, deadline,
    and protocol states. Callers discard cancelled or late results; an overdue
    child is killed after a two-second grace period and replaced before later
    work. Focused tests cover cancellation/deadline discard, hard admission,
    coalescing, replacement, frame/output validation, real child termination,
    a cancel storm that leaves lexical SQLite search responsive, and a real
    offline missing-model process exchange. The serialized complete local
    suite, formatting, and strict all-feature Clippy pass. Native workflow run
    `32564056061` now exercises the installed-model product path on both
    supported targets: both real private workers are paused, a queued request
    returns the retryable `TIMEOUT/REQUEST_DEADLINE` outcome, two explicitly
    cancelled requests produce no late responses, both workers resume, and
    later semantic and hybrid calls succeed. Exact commit `e415dba` also passes
    the complete two-target contributor gate in run `32564056058`, including a
    separate-process vector reader that blocks physical replacement within its
    bounded deadline and cannot serve the replaced database inode after retry.
  - Current-checkout hybrid checkpoint: one bounded loop adaptively combines at
    most three independently ranked exact, BM25, and filtered-vector lists at
    depth increments of 50. The frozen integer weighted reciprocal-rank formula
    gives exact evidence 1.5 times the lexical/vector contribution, then uses
    deterministic source/document/span tie order. Same-content and inclusive
    50%-overlap suppression preserve duplicate citations, rank explanations are
    bounded to the contributing lists, and explicit lexical/semantic modes do
    not acquire unintended retrievers. Frozen-score, equal-rank, overlap, and
    three-list integration fixtures pass without changing the 15-query lexical
    contract suite.
  - Current-checkout public-transport checkpoint: CLI and project-bound
    read-only MCP expose `auto`, `lexical`, `hybrid`, and `semantic` through the
    shared application use case. Exactly one two-worker service is shared per
    process; model inference occurs before SQLite retrieval and a one-statement
    snapshot preflight plus deadline-bounded retry prevents generation mixing.
    Auto reports typed degraded/hint state and falls back only under the
    documented model/queue conditions; explicit vector modes return typed
    failures. CLI/MCP share mode, retriever counts, component timings,
    explanations, degradation, hints, and an effective-retriever cursor
    fingerprint. The 24-case vector suite, CLI/MCP/process parity suites, and
    the repository-owned `cargo xtask check` gate pass. Run `32542799076`
    exercises those public modes with the real pinned model through both the
    CLI and a generic MCP stdio client on Linux x86_64 and macOS arm64, then
    compares the behavior summaries in fan-in. Because the frozen promotion
    result keeps hybrid beta, omitted CLI, MCP, and library search mode now
    selects stable lexical; explicit `auto`, `hybrid`, and `semantic` preserve
    the Beta.1 paths. The local cross-client v2 gate now passes on macOS arm64
    with pinned Codex, Claude Code 2.1.296, and generic MCP; see
    `eval/VERIFICATION_2026_10_21.md`. Linux client and stable release
    qualification remain open.
- [x] Build and freeze the canonical held-out evaluation: 100 queries over
  three independently structured corpora, accepted byte spans, four-point
  labels, 35 semantic/paraphrase cases, report-only ripgrep/QMD comparisons,
  NDCG@10, MRR@10, exact-token top-three recall, and deterministic
  10,000-resample paired bootstrap intervals. The frozen harness, manifest,
  labels, variance diagnosis, raw result, and rendered projection live in
  `eval/`; the measured macOS arm64 result is
  `eval/results/heldout-v1-2026-08-02-macos-arm64.{json,md}`.
  Hybrid passed the semantic positive-value (+0.4371 NDCG@10; 95% lower
  +0.3124) and NDCG non-inferiority gates, but failed MRR non-inferiority
  (lower -0.0312 versus the required -0.02) and the exact-token top-three
  gate (0.6571 versus lexical 0.7429). The required disposition is therefore
  stable lexical-first with hybrid explicitly beta; no held-out labels or
  retrieval weights were changed. The distinct stable same-index ordering gate
  now passes in exact-head workflow run `32662886698` at `f857d48`: one
  checkpointed lexical index is restored on Linux x86_64 and macOS arm64, five
  fresh CLI and five fresh MCP processes per target return identical ordered
  citations within each target, and fan-in preserves citation order, duplicate
  sets, degradation, and explanations. This does not contradict the documented
  UUID-based variance across independently built indexes and does not promote
  hybrid.

## P2 — External agent-task evaluation

- Run held-out tasks from several external developers and corpora, comparing
  hSUM-assisted agents with native agent search.
- Keep recruitment, labels, source corpora, privacy protocol, and frozen task
  baselines separate from the product test suite.
- Require beta-quality artifacts and an approved privacy-safe study protocol
  before collecting user data.

## P2 — One evidence-driven live connector

- Choose at most one SaaS source from repeated user evidence rather than
  building a generic connector framework.
- Define a separate network and credential threat model covering
  authentication, authorization, rate limits, polling/webhooks, revocation,
  and deletion.
- Preserve the immutable evidence and project-scope contract across remote
  revisions.

## P2 — Backend-neutral evidence adapters

- Revisit adapters for ripgrep, QMD, lore, or other engines only if dogfooding
  shows that the evidence packet is more valuable than one native store.
- Publish a capability matrix for provenance, immutable revision lookup,
  project filtering, ranking explanations, cancellation, and deterministic
  pagination. Do not hide missing guarantees behind a lowest-common-denominator
  adapter.

## P2 — Additional release targets and package managers

- Consider macOS x86_64, Linux arm64, Windows, Homebrew, and other package
  managers only after one signed macOS arm64/Linux x86_64 release train has
  completed.
- Each new target must pass filesystem containment, storage-locality, locking,
  SQLite/WAL durability, terminal escaping, MCP framing, deterministic search,
  signing, installer, and clean-machine smoke tests.
- “Builds with Cargo” is not equivalent to a supported platform.

## P3 — Additional transports and interfaces

- HTTP MCP requires authentication, authorization, origin policy,
  rate-limiting, denial-of-service controls, and a new network threat model.
- A web UI, hosted service, editor extension, executable plugin ABI, and custom
  agent orchestration remain outside the evidence-engine wedge until usage
  justifies their operational and security surface.
