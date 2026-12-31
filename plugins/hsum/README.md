# Did the code change, or did the citation move?

Production and Sandbox both allow three retries. Production changes to seven. The old sentence now matches only Sandbox.

**Use `$hsum:replay` in Codex or `/hsum:replay` in Claude Code to check the original passage and the current source separately.** The skill needs an existing hSUM MCP connection. It never activates a project or refreshes the index.

## Install in Codex

Review [the skill](skills/replay/SKILL.md) and [plugin manifest](.codex-plugin/plugin.json) first. From the root of this checkout, run the following commands. They add a local plugin source and enable the skill in your Codex home. Keep the checkout available for updates.

```sh
codex plugin marketplace add "$PWD"
codex plugin add hsum@hsum-local
codex plugin list -m hsum-local
```

Start a new Codex session in a project with hSUM connected. Keep citation URIs and private code out of public reports. A cloud-backed assistant can send tool results to its model provider.

## Install in Claude Code

Review the [Claude Code manifest](.claude-plugin/plugin.json) and [skill](skills/replay/SKILL.md). From the root of this checkout, run these commands.

```sh
claude plugin marketplace add "$PWD"
claude plugin install hsum@hsum-local
claude plugin details hsum@hsum-local
```

The plugin provides one skill, `replay`. It uses your existing hSUM connection. In the test repository, run `claude mcp list` and check that hSUM is connected. If it is missing, see [project setup](../../docs/optional-integration.md#test-whether-an-mcp-client-keeps-a-citation). A cloud-backed assistant can send returned passages to its provider.

Once this checkout is on the default branch, the Claude Code chat command for a GitHub install is `/plugin install hsum --marketplace burkan2/hSUM`.

## Try a repeated quote

1. Use a disposable Git repository. Put the sentence “Retry the request up to 3 times.” under both Production and Sandbox in a new file named `runbook.md`. Separate the headings with enough paragraphs to put Sandbox outside the first 1,200 bytes. Commit the file. Review the scope before [indexing the test project](../../docs/optional-integration.md#test-whether-an-mcp-client-keeps-a-citation).
2. Ask your assistant to search for Production with hSUM and open the result with `max_bytes=1200`. Save the URI locally and check that the passage includes Production and ends before Sandbox.
3. Change only Production to 7 retries. Run `hsum ingest` in the test repository and start another Codex session with the same binding.
4. Replace the placeholder with the URI you saved. In Claude Code, start the prompt with `/hsum:replay` instead of `$hsum:replay`.

> $hsum:replay Check this Production citation, <saved URI>, with the original 1200-byte limit. What happened to the retry policy?

Expect **3 originally and 7 now**. The original citation should still open Production. The remaining 3 belongs to Sandbox. A changed file hash alone cannot tell you which rule changed.

If you try it, report the assistant and version, whether the skill appeared and the first step that gave an unexpected result. Use synthetic data only.

## Remove

Use the commands for the client you installed.

### Codex

```sh
codex plugin remove hsum@hsum-local
codex plugin marketplace remove hsum-local
```

### Claude Code

```sh
claude plugin uninstall hsum@hsum-local
claude plugin marketplace remove hsum-local
```

Both options leave the hSUM server and repository index in place.
