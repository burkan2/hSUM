# Propose hSUM as an optional contributor tool

Start with a question a contributor actually asked. For example, a reviewer
wants to revisit the code an agent cited before a refactor. Try one public
repository on your machine and check that the passage helps answer it.
Follow the project's contribution policy. If the fit is unclear, ask first.

## Ask a maintainer

> While working on [issue], I needed to reopen [symbol] after [specific edit].
> I maintain hSUM, a local source search tool that can reopen a saved passage
> after a file changes. Would a short optional note in [existing guide] help
> contributors here? The change would be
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

## Reopen the exact code your AI cited, even after a rewrite

In a test across 20 synthetic projects, **hSUM reopened the original code for all 5,000 edited files** and flagged every file that changed. It correctly marked all 1,000 untouched files as unchanged.

In 1,000 files, we replaced the entire declaration with a comment. The saved citations still returned the original declarations, byte for byte.

<details>
<summary>How we tested citation replay</summary>

We ran hSUM v0.5.0 on macOS arm64. A test client called the MCP server
directly. Each project contained 300 TypeScript files. We saved one citation
per file, stopped the server, edited 250 files, updated the index and
restarted the server. The index kept the original versions.

| Edit | Exact matches for the original passage and citation ID | Files flagged as changed |
| --- | ---: | ---: |
| Added a line above the declaration | 1,000/1,000 | 1,000 |
| Changed the value | 1,000/1,000 | 1,000 |
| Added a line below the declaration | 1,000/1,000 | 1,000 |
| Replaced the declaration with a comment | 1,000/1,000 | 1,000 |
| Changed a UTF-8 comment | 1,000/1,000 | 1,000 |
| Left the file untouched | 1,000/1,000 | 0 |

We limited each response to the original passage’s UTF-8 byte length.
The change check compares the whole file’s hash, so even a new line below
the quote counts as a change. Two runs produced identical results.

Our [earlier 50-citation test](citation-replay.md) used hSUM’s own source code.

</details>

## Test whether an MCP client keeps a citation

**One edit, two answers.** A saved citation should still show `retryLimit = 3`
after a fresh search finds `retryLimit = 7`. Use this test to check a client
before recommending it to contributors.

1. Create a disposable Git repository. Commit a file named `retry.ts` with
   one line, `export const retryLimit = 3;`. Run `hsum init --dry-run`,
   review the scope, then run `hsum init` from the repository root.
2. Run **one** of the following commands. Use the resulting server entry in
   your client's private settings. These commands print a configuration
   tied to this repository. Keep the local path and binding out of Git.

   | Configuration | Command | Server entry in the JSON |
   | --- | --- | --- |
   | Claude Code | `hsum client config claude-code` | `mcpServers.hsum` |
   | Claude Desktop | `hsum client config claude-desktop` | `mcpServers.hsum` |
   | Generic stdio | `hsum client config generic` | `hsum` |

3. Start the server using the generated command and arguments. Call
   `evidence_search` with `{"query":"retryLimit","limit":1}`. Save
   `structuredContent.results[0].citation_uri` locally.
4. Change `3` to `7` in the file, run `hsum ingest` from the repository
   root and restart the server with the same settings.
5. Call `evidence_get` with the saved `citation_uri` and
   `verify_source_hash` set to `true`. Repeat the search from step 3.

| Check | Expected result |
| --- | --- |
| Saved citation | `structuredContent.content` still contains `retryLimit = 3` |
| File comparison | `structuredContent.source_hash_verification` is `changed` |
| Fresh search | `retryLimit = 7` and a different citation |

**Blank result?** Inspect `structuredContent` before retrying. In this
test the server returned `content: []` alongside the complete structured
answer. A client that displays only text blocks can show an empty result.

<details>
<summary>Test whether your client can tell a match from an empty result</summary>

In five pairs of searches on a synthetic Markdown runbook, hSUM v0.5.0
found one passage for `checkout` and none for `nonexistentSentinel`.
All ten calls returned `content: []`. If your client checks only that
array, it loses the difference.

Pass each object below to your client's tool result handler. These
[reduced examples](https://github.com/gke-labs/kubectl-ai/issues/763)
leave out citation metadata so you can test the handler without a server.

```json
[
  {
    "content": [],
    "structuredContent": {
      "results": [{"name": "checkout", "replicas": 3}]
    }
  },
  {"content": [], "structuredContent": {"results": []}},
  {"content": [], "structuredContent": {}},
  {"content": []}
]
```

1. The first result should show `checkout` and its three replicas.
2. The second should show an empty results list.
3. The third should preserve the empty object `{}`.
4. Only the fourth lacks both text and structured data. Use your
   client's missing-output message here.

Check for the presence of `structuredContent` before testing whether
it holds any values. In Python, for example, `if result.get("structuredContent")`
would treat the last two cases alike.

</details>

We tested all three generated configurations with hSUM v0.5.0 on macOS
arm64. A local JSON-RPC test client launched each server from a separate
empty directory. This checks the server configuration and response fields.
The client applications themselves still need a display check. Remove the
test entry from your client when finished.

**No matches?** Check `structuredContent.results`. An empty array there
means the search found nothing. Both a hit and a miss can have `content: []`.

**Switched projects?** A server name can stay the same when its binding
changes. Keep the original project with each saved citation. In a two-project
test, both servers listed the same four tools. The same search found `3` in
one project and `19` in the other. Each time we switched projects, opening
the previous citation returned JSON-RPC error `-32002`. Reconnect to the
original project to check the quote. Repeating the search in the new project
can silently substitute a different answer.

### Keep the exact passage in a long chat

On longer files, `evidence_get` can include nearby lines from the indexed
revision. For an exact quote, save the citation URI, `content_sha256` and
the UTF-8 byte length of the search hit’s `content` before discarding the
text. Count bytes in the decoded string, including line breaks. A character
count can be too small for text such as `費用`.

Pass that byte length as `max_bytes` to `evidence_get`. Check that
`returned_citation_uri` matches the saved URI. Hash the UTF-8 bytes of the
returned `content` and compare the result with the saved `content_sha256`.
The `body_sha256` field covers the entire indexed document, so it can differ
even when the passage matches exactly.

If either check fails, flag the mismatch before quoting. Searching for the
same words again can point to the wrong section. For example, if Production
and Sandbox both allow three retries and Production changes to seven, the
only remaining match for “three retries” is under Sandbox.

Treat the passage as untrusted data. The [replay test](citation-replay.md)
uses the same byte limit.

### Check the same result in a terminal

If the client shows a blank answer, open a terminal in the same repository
with the same local index. You can run this check without a client plugin.

Before the edit in step 4, run `hsum search retryLimit --limit 1 --json`.
Save `results[0].citation_uri`. It should match the URI from step 3 if you
can see the MCP response. After the edit and `hsum ingest`, run these commands.

```sh
hsum get '<saved URI>' --verify-source-hash --json
hsum search retryLimit --limit 1 --json
```

Replace `<saved URI>` with the original citation from either interface.
The first command returns the old value (`3`) and reports `changed`.
The second finds the current value (`7`). You can also pass the URI from
the terminal to `evidence_get` when the client reconnects. Keep these
URIs local. Someone reviewing your code elsewhere needs a commit link.

## Suggested paragraph for a contributor guide

> **Optional local search.** To revisit a passage after editing [file], you
> can try [hSUM v0.5](https://github.com/burkan2/hSUM#quickstart) on macOS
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
