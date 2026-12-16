# Contributing to hSUM

A one-line correction is welcome. Edit a page on GitHub and open a PR
directly. No issue or local Rust setup is needed for a docs fix. For work
in progress, open a draft and say what you want help with.

- **Confusing result?** [Tell us what happened](https://github.com/burkan2/hSUM/issues/new).
  A public example, what you expected and what you saw are enough to start.
  Keep private code, paths, tokens and index files out of reports.
- **Security concern?** [Report it privately](SECURITY.md).
- **Trying hSUM elsewhere?** [Start with an optional docs example](docs/optional-integration.md).

## Licensing of contributions

By opening a pull request you agree that your contribution is licensed under
the same dual `MIT OR Apache-2.0` terms as the rest of the project, unless you
state otherwise. No separate agreement or sign-off is required.

## Checking code changes

Include a focused test where practical. Tell us what you tried and what
remains untested. CI runs the full checks before merge. To run them locally
with the pinned Rust toolchain, use

```bash
cargo xtask check
```

This runs formatting, Clippy with warnings denied, all tests, and doctests.

## Scope

hSUM is an evidence engine, not an answer engine. Contributions must preserve
the project's core invariants: immutable citations, project-bound read-only
MCP, deterministic retrieval, and local-only operation with no network,
account, or telemetry path. Larger changes are best discussed in an issue
before implementation.
