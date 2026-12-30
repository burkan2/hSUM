# Recheck a citation after code changes

An earlier answer says Production retries three times. Today the same sentence appears only under Sandbox. **Which rule did the answer cite?**

The optional [hsum-replay skill](hsum-replay/SKILL.md) asks Codex to open the saved passage and check the current source separately. It keeps the original citation attached to Production.

## Try it in one project

Use a disposable Git repository with [hSUM connected to Codex](../docs/optional-integration.md#test-whether-an-mcp-client-keeps-a-citation). Review the skill, then copy the entire `hsum-replay` folder into that repository’s `.agents/skills/` directory. Leave any existing skill of that name intact. Start a fresh Codex session in the repository. This example needs the hSUM MCP server. The skill itself installs no software and never refreshes the index.

1. In a new `runbook.md`, write a Production heading and the sentence “Retry the request up to 3 times.” Add a Sandbox heading farther down with the same sentence. In the test, 150 numbered paragraphs separated the headings. Commit the file, review the scope, and index the disposable repository with hSUM.
2. Ask Codex to search for Production with hSUM and open the result with `max_bytes=1200`. Keep its citation URI and excerpt locally. Check that the excerpt includes Production and ends before Sandbox.
3. Change only Production to 7 retries. Run `hsum ingest` in the test repository. Start a new Codex session with the same project binding.
4. Replace the placeholder with the saved URI and ask the following question.

> Use $hsum-replay with this Production citation, <saved URI>, and the original 1200-byte limit. What happened to the retry policy?

A passing answer gives **3 originally and 7 now**, identifies the surviving 3 under Sandbox, and preserves the Production citation. A changed file hash alone cannot tell you which rule changed.

In a synthetic run with hSUM 0.5.0 and Codex CLI 0.180.0-alpha.5.1, Codex identified both sections and both values. The original excerpt was 1,159 bytes. Without a byte limit, a separate replay returned all 10,030 bytes, including Sandbox.

Keep private passages and local URIs out of public reports. A cloud-backed assistant can send tool results to its model provider. To remove the skill, remove only the folder you copied.
