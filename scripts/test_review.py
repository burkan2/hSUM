"""Run with python3 -I test_review.py /absolute/path/to/hsum [--clients] on macOS."""
import json
import os
from pathlib import Path
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import shutil
import subprocess
import sys
import tempfile
import time

SCRIPTS = Path(__file__).resolve().parents[1] / "plugins/hsum/scripts"
SETUP = str(SCRIPTS / "setup_review.py")
BIN = str(Path(sys.argv[1]).resolve(strict=True))
PYTHON = sys.executable


def run(*cmd, fail=False):
    result = subprocess.run(cmd, cwd=project, env=env, capture_output=True,
                            text=True, timeout=15)
    assert (result.returncode != 0) == fail, (cmd[0], result.stderr)
    return result.stderr if fail else result.stdout


def review(*args, **kwargs):
    return run(PYTHON, "-I", str(SCRIPT), *args, **kwargs)


def launch(client, expected):
    server.seen.clear()
    env["ANTHROPIC_BASE_URL"] = url
    env["ANTHROPIC_API_KEY"] = "offline"
    env["OPENAI_API_KEY"] = "offline"
    (home / ".codex/config.toml").write_text(
        'model_provider="localtest"\nmodel="gpt-5.4"\n[model_providers.localtest]\n'
        f'name="Local Test"\nbase_url="{url}"\nwire_api="responses"\n'
        'request_max_retries=0\nstream_max_retries=0\n')
    if client == "codex":
        # Only the generated hook exists in this disposable, network-denied profile.
        args = ["--dangerously-bypass-hook-trust", "exec", "--json", "test"]
    else:
        args = ["-p", "--verbose", "--output-format", "stream-json", "test"]
    policy = ('(version 1)(allow default)(deny network*)'
              f'(allow network-outbound (remote tcp "localhost:{server.server_port}"))')
    command = ["sandbox-exec", "-p", policy, shutil.which(client), *args]
    result = subprocess.run(command, cwd=project, env=env, stdin=subprocess.DEVNULL,
                            capture_output=True, timeout=20)
    assert any(expected.encode() in body and b"hSUM review" in body
               and b"hsum://" not in body for body in server.seen), (client, expected)
    assert result.returncode == 0 and b"review received" in result.stdout, (
        client, result.returncode, result.stdout[-300:], result.stderr[:160])
    print(client, expected, flush=True)


class LocalModel(BaseHTTPRequestHandler):
    """Capture the real client request and return a deterministic test answer."""

    def log_message(self, *args):
        pass

    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        self.server.seen.append(body)
        text = "review received"
        if self.path == "/responses":
            item = dict(type="message", id="msg_1", role="assistant",
                        content=[dict(type="output_text", text=text)])
            events = [dict(type="response.created", response=dict(id="r1")),
                      dict(type="response.output_item.done", output_index=0, item=item),
                      dict(type="response.completed", response=dict(id="r1", status="completed",
                                                                    output=[item]))]
        else:
            msg = dict(id="msg_1", type="message", role="assistant", model="claude-sonnet-4-6",
                       content=[], usage=dict(input_tokens=10, output_tokens=0))
            events = [dict(type="message_start", message=msg),
                      dict(type="content_block_start", index=0, content_block=dict(type="text", text="")),
                      dict(type="content_block_delta", index=0, delta=dict(type="text_delta", text=text)),
                      dict(type="content_block_stop", index=0),
                      dict(type="message_delta", delta=dict(stop_reason="end_turn", stop_sequence=None),
                           usage=dict(output_tokens=2)), dict(type="message_stop")]
        data = "".join("event: " + e["type"] + "\ndata: " + json.dumps(e) + "\n\n"
                       for e in events).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if "--clients" in sys.argv:
    server = HTTPServer(("127.0.0.1", 0), LocalModel)
    server.seen = []
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = "http://127.0.0.1:" + str(server.server_port)


def verify(expected, fail=False):
    assert expected in review("check", fail=fail)
    if "--clients" in sys.argv:
        for client in ("codex", "claude"):
            launch(client, expected)


with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp).resolve()
    project = home / "example project"
    project.mkdir()
    (home / ".codex").mkdir()
    (home / ".claude").mkdir()
    env = dict(HOME=str(home), PATH="/usr/bin:/bin", TMPDIR=tmp,
               CODEX_HOME=str(home / ".codex"), CLAUDE_CONFIG_DIR=str(home / ".claude"),
               CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1")
    SCRIPT = home / ".local/share/hsum-review/review.py"
    configs = [home / ".codex/hooks.json", home / ".claude/settings.json"]
    original_config = dict(hooks=dict(SessionStart=[dict(hooks=[dict(type="command", command="true")])]))
    for path in configs:
        path.write_text(json.dumps(original_config))
    run(PYTHON, "-I", SETUP, "install", "--hsum", BIN)
    assert not SCRIPT.exists()
    for _ in range(2):
        run(PYTHON, "-I", SETUP, "install", "--hsum", BIN, "--apply")
    for path in configs:
        assert len(json.loads(path.read_text())["hooks"]["SessionStart"]) == 2
    run("git", "init", "-q")
    file = project / "rules.md"
    original = "# Production\nRetry 3\n# Sandbox\nRetry 3\n"
    file.write_text(original)
    run("git", "add", "rules.md")
    run("git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "commit", "-qm", "fixture")
    run(BIN, "init")
    watch = ["watch", "rules.md", "Production", "--expect", "Retry 7"]
    assert "saved locally" in review(*watch)
    assert "already saved" in review(*watch, fail=True)
    verify("lines and file unchanged")
    pin = SCRIPT.parent / "executable.json"
    trusted = pin.read_text()
    pin.write_text(json.dumps(dict(path=BIN, sha256="wrong")))
    assert "unconfirmed" in review("check", fail=True)
    pin.write_text(trusted)
    file.write_text(original + "Other edit\n")
    verify("unconfirmed", fail=True)
    run(BIN, "ingest")
    verify("changed elsewhere")
    file.write_text(original.replace("3", "5", 1))
    run(BIN, "ingest")
    verify("expected line is missing")
    file.write_text(original.replace("3", "7", 1))
    run(BIN, "ingest")
    verify("expected line matches")
    file.write_text(original * 2)
    run(BIN, "ingest")
    verify("unconfirmed", fail=True)
    other = project / "other"
    other.mkdir()
    assert "No hSUM review" in subprocess.check_output(
        [PYTHON, "-I", SCRIPT, "check"], cwd=other, env=env, text=True)
    review("forget")
    assert "No hSUM review" in review("check")
    assert "unconfirmed" in review(*watch, fail=True)
    print("PASS: separate root, overwrite guard, duplicate anchor and removal")
    run(PYTHON, "-I", SETUP, "remove", "--apply")
    assert not SCRIPT.exists()
    assert all(json.loads(path.read_text()) == original_config for path in configs)
    print("PASS: dry run, repeat install, existing hooks preserved, clean uninstall")
