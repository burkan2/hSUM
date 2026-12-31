# Did the code change, or did the citation move?

Production and Sandbox both allow three retries. Production changes to seven. The old sentence now matches only Sandbox.

**Run `$hsum:replay` to check the original passage and the current source separately.** The skill needs an existing hSUM MCP connection. It never activates a project or refreshes the index.

## Install in Codex

Review [the skill](skills/replay/SKILL.md) and [plugin manifest](.codex-plugin/plugin.json) first. From the root of this checkout, run the following commands. They add a local plugin source and enable the skill in your Codex home. Keep the checkout available for updates.

```sh
codex plugin marketplace add "$PWD"
codex plugin add hsum@hsum-local
codex plugin list -m hsum-local
```

Start a new Codex session in a project with hSUM connected. Keep citation URIs and private code out of public reports. A cloud-backed assistant can send tool results to its model provider.

## Try a repeated quote

1. Use a disposable Git repository. Put the sentence “Retry the request up to 3 times.” under both Production and Sandbox in a new file named `runbook.md`. Separate the headings with enough paragraphs to put Sandbox outside the first 1,200 bytes. Commit the file. Review the scope before [indexing the test project](../../docs/optional-integration.md#test-whether-an-mcp-client-keeps-a-citation).
2. Ask Codex to search for Production with hSUM and open the result with `max_bytes=1200`. Save the URI locally and check that the passage includes Production and ends before Sandbox.
3. Change only Production to 7 retries. Run `hsum ingest` in the test repository and start another Codex session with the same binding.
4. Replace the placeholder with the URI you saved.

> $hsum:replay Check this Production citation, <saved URI>, with the original 1200-byte limit. What happened to the retry policy?

Expect **3 originally and 7 now**. The original citation should still open Production. The remaining 3 belongs to Sandbox. A changed file hash alone cannot tell you which rule changed.

If you try it, report the Codex version, whether the skill appeared and the first step that gave an unexpected result. Use synthetic data only.

## Remove

```sh
codex plugin remove hsum@hsum-local
codex plugin marketplace remove hsum-local
```

These commands leave the hSUM server and repository index in place.
