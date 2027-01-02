# Reopen a code citation in OpenCode V2

A reviewer asks what the retry limit was before your edit. Use a saved
hSUM citation to check the original value and a fresh search to check the
current one.

## Connect one disposable project

Use a verified [hSUM v0.5.0 release](https://github.com/burkan2/hSUM/releases/tag/v0.5.0).
Try this with synthetic data first. Your model provider may receive tool
results. Keep the configuration, binding and citation URI out of Git.

1. In a new disposable Git repository, commit a file named `retry.ts`
   containing `export const retryLimit = 3;`. From the root, run
   `hsum init --dry-run`. Review the files in scope, then run `hsum init`.
2. Run `hsum client config generic`. Copy the executable path from
   `hsum.command` and the three values from `hsum.args` into one array.
   Use the path and binding from your own output in place of the two
   placeholders below.
3. In the project’s private `opencode.jsonc`, add the following entry.
   If you already have a configuration, merge just the `hsum` entry under
   `mcp.servers`. Keep your other servers.

```json
{
  "mcp": {
    "servers": {
      "hsum": {
        "type": "local",
        "command": ["<absolute path to hsum>", "mcp", "--binding", "<binding UUID>"]
      }
    }
  }
}
```

Run `opencode mcp list` from the same root. Check that `hsum` is connected.
If it fails, compare each argument with the generated values and check
that OpenCode runs as the same user with the same hSUM home directory.

## Check both values

Ask OpenCode to call `evidence_search` with `{"query":"retryLimit","limit":1}`.
Save the first result’s `citation_uri` locally. Change the value in the
file to `7`, run `hsum ingest` and restart OpenCode.

Ask for `evidence_get` with the saved `citation_uri` and
`verify_source_hash` set to `true`. Expect the old value **3** and a
`changed` source check. Repeat the search to find **7**.

If the result looks blank, use the [terminal check](optional-integration.md#check-the-same-result-in-a-terminal).
A client may display only text while the answer is in `structuredContent`.
Remove the project’s `hsum` entry when you finish.

This example follows the [OpenCode V2 MCP configuration](https://github.com/anomalyco/opencode/blob/404acf48939156cf39b716e63aee8a9567b1b02b/services/site/src/docs/content/mcp-servers.mdx#config).
The configuration mapping was checked against hSUM’s generic output format.
The OpenCode session still needs a live test.
