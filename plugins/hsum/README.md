# Did the code change, or did the citation move?

Production and Sandbox both allow three retries. Production changes to seven. The old sentence now matches only Sandbox.

**Use `$hsum:replay` in Codex or `/hsum:replay` in Claude Code to check the original passage and the current source separately.** The skill needs an existing hSUM MCP connection. It never activates a project or refreshes the index.

## Automatically recheck a finding in both clients

**Did the fix stick?** Mark the code once. After you refresh the index, Codex or Claude Code rechecks it when you open a new session. You can switch between them without copying a citation.

### Set up on an Apple silicon Mac

Use Git, Python 3.9+ and a [verified hSUM 0.5.0 binary](../../README.md#verifying-a-release) on your PATH. The Mac binary lacks Developer ID signing and notarization. The release source archive predates the review scripts. Get them from the main branch. This check works without MCP or the optional skill.

```sh
hsum --version
git clone --depth 1 --branch main https://github.com/burkan2/hSUM.git hsum-review
cd hsum-review
```

Review the [setup](scripts/setup_review.py) and [checker](scripts/review.py). Preview the changes to both user profiles.

```sh
python3 -I plugins/hsum/scripts/setup_review.py install
```

If you agree, install the session hook in Codex hooks.json and Claude Code settings.json. Setup preserves other entries and saves private backups in `~/.local/share/hsum-review`.

```sh
python3 -I plugins/hsum/scripts/setup_review.py install --apply
```

Restart the clients and approve the reviewed hook if prompted. A disabled or untrusted hook cannot report a result.

### Watch one open review comment

Switch to the root of a project you have permission to index. If it's new to hSUM, run `hsum init --dry-run` to review the scope. Only run `hsum init` if you want local copies of those files in your user directory.

Pick a stable, unique heading or function declaration. Replace the file and anchor below with yours. This example watches five lines in hSUM's own checkout.

```sh
python3 -I ~/.local/share/hsum-review/review.py watch plugins/hsum/scripts/review.py 'def api(binary, *args):' --lines 5
```

Know the exact replacement? For a file with `# Production` followed by `Retry 3`, use this **instead** to check for `Retry 7` on the next line.

```sh
python3 -I ~/.local/share/hsum-review/review.py watch rules.md Production --expect 'Retry 7'
```

Setup pins the hSUM executable and its digest. Use a trusted hSUM on PATH or pass `--hsum /absolute/path/to/hsum` to both install commands. Use a binary outside the watched repository. Rerun setup after upgrading hSUM. For a longer block omit `--expect` and set `--lines 5` to compare the anchor and four following lines. Avoid sensitive text in arguments or shell history.

### Check the next revision

After edits, refresh the index with `hsum ingest` using the same binary and project. Start a new session at the original root. The hook sends only a fixed status to the assistant. Ask “What happened to my watched finding?” if it doesn't mention the check. Use `check` during an existing session.

```sh
python3 -I ~/.local/share/hsum-review/review.py check
```

Keep the watch for the next edit. If someone undoes the fix, refresh the index and open another session to check the same lines again.

**Switching to a different finding?** Clear the current watch at that root before choosing another.

```sh
python3 -I ~/.local/share/hsum-review/review.py forget
```

One baseline per root is shared between both clients until you forget it. The private record contains the binding, file, anchor, range, citation and optional expected-line digest. The hook never ingests, edits source, or replaces the baseline. Use a unique anchor within the first 1,200 bytes of a matching passage, with complete newline-terminated lines. A moved anchor, ambiguous results, missing revision or stale index can yield “unconfirmed.” Matching text alone cannot prove correct behavior.

[Tell us how your review went](https://github.com/burkan2/hSUM/issues/25). Include the client, version and first result or blocker. If you tried a second task, did the check change your decision? Leave out code, paths, logs and citations.

### Remove the review hook

To uninstall, forget any unwanted baselines first. From the checkout run `python3 -I plugins/hsum/scripts/setup_review.py remove --apply` with the same profiles and interpreter. Normal plugin removal leaves this separate hook in place. Backups and any remaining review records stay private on disk.

To reproduce the client test on macOS, run `python3 -I scripts/test_review.py /absolute/path/to/hsum --clients` from the checkout. It creates disposable profiles, trusts only test hooks there and allows each client to reach only a local test model endpoint. The test inspects the incoming model request and returns a fixed response. Omit `--clients` for just the local helper checks.

## Install in Codex

Review [the skill](skills/replay/) and [plugin manifest](.codex-plugin/plugin.json) first. From the root of this checkout, run the following commands. They add a local plugin source and enable the skill in your Codex home. Keep the checkout available for updates.

```sh
codex plugin marketplace add "$PWD"
codex plugin add hsum@hsum-local
codex plugin list -m hsum-local
```

Start a new Codex session in a project with hSUM connected. Keep citation URIs and private code out of public reports. A cloud-backed assistant can send tool results to its model provider.

## Install in Claude Code

Review the [Claude Code manifest](.claude-plugin/plugin.json) and [skill](skills/replay/). From the root of this checkout, run these commands.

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
