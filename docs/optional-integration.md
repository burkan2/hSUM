# Propose hSUM as an optional contributor tool

Start with a question a contributor actually asked. For example, a reviewer
wants to revisit the code an agent cited before a refactor. Try one public
repository on your machine and check that the passage helps answer it.
Follow the project's contribution policy. If the fit is unclear, ask first.

## Ask a maintainer

> While working on [issue], I needed to reopen [symbol] after [specific edit].
> I maintain hSUM, a local source search tool that can reopen a saved passage
> after a file changes. Would a short optional note in [existing guide] help
> contributors here? The current release is an alpha. The change would be
> documentation only.

Adapt the disclosure to your actual role. Skip the proposal if you cannot
point to a specific benefit. Respect a decline.

## Try it without changing the project

Review [release limits](../SECURITY.md#alpha4-dependency-review) and
[verify the archive](../README.md#verifying-a-release). With the extracted
binary on your PATH, use a disposable checkout of a public project.
The CLI needs no agent registration. Use a supported source file and replace
`EvidencePassageOutput` with an identifier from the project.

```sh
hsum init --dry-run
hsum init
hsum search EvidencePassageOutput
# Save one returned URI. Edit the file in the disposable checkout.
hsum ingest
hsum get '<saved URI>' --verify-source-hash
```

Expect the earlier passage and a changed source hash. Check the live file
before making a change. The index stores local copies of eligible text.
For a temporary index, set `HSUM_HOME` to a fresh absolute directory for the
whole trial. Keep it outside the checkout. Removing that temporary index
makes its citations unusable.

## Suggested paragraph for a contributor guide

> **Optional local search.** To revisit a passage after editing [file], you
> can try [hSUM alpha.4](https://github.com/burkan2/hSUM#quickstart) on macOS
> arm64 or Linux x86_64. Review the release limits first. Search for [symbol]
> and save the citation. Only the original local index can resolve it.
> Use a commit permalink in shared reviews. The normal workflow is unchanged.

## Pull request draft

**Title** — Document optional local search for [task]

> [Issue link] asks where [behavior] is implemented. In [commit link], I
> searched [symbol], then [edit and observed result]. This adds one example to
> [guide]. Removing the paragraph reverts the change. No build, CI, agent
> configuration, dependencies or contributor requirements change.

Replace every bracketed field with real observations. Keep private paths,
indexes, citations, and source out of public reports. Leave installation,
agent guidance and repository activation to each contributor. The Codex
installer changes user-wide settings. A cloud client may forward passages
to its provider. To remove the user-wide registration, run
`hsum integration uninstall codex --confirm`. Local indexes remain.
