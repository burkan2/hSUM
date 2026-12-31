"""Local, opt-in review checks shared by Codex and Claude Code. Python 3.9+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import time

HOME = Path.home() / ".local/share/hsum-review"
LIMIT = 1200
DEADLINE = time.monotonic() + 8


def require(condition):
    if not condition:
        raise ValueError("unverified")


def private_dir():
    HOME.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = HOME.lstat()
    require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid()
            and not info.st_mode & 0o077)


def state(root):
    return HOME / (hashlib.sha256(os.fsencode(root)).hexdigest() + ".json")


def pinned_binary(root):
    pin = json.loads((HOME / "executable.json").read_text())
    binary = Path(pin["path"]).resolve(strict=True)
    require(str(binary) == pin["path"] and not binary.is_relative_to(root))
    require(hashlib.sha256(binary.read_bytes()).hexdigest() == pin["sha256"])
    return str(binary)


def api(binary, *args):
    require(args[0] in {"context", "get", "search"})
    require(all(isinstance(arg, str) and "\0" not in arg for arg in args))
    if args[0] == "get":
        require(args[1].startswith("hsum://v1/"))
    if args[0] == "search":
        require(not args[1].startswith("-"))
    result = subprocess.run([binary, *args, "--json"], shell=False, stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            check=True, timeout=max(0.1, DEADLINE - time.monotonic()))
    return json.loads(result.stdout)


def binding(binary, root):
    ctx = api(binary, "context")
    require(Path(ctx["canonical_root"]).resolve() == root)
    return [ctx[key] for key in ("index_id", "project_id", "source_id", "binding_id")]


def read(record, uri):
    result = api(record["binary"], "get", uri, "--max-bytes", str(LIMIT),
                 "--verify-source-hash")
    require(result["source_uri"] == record["file"])
    lines = result["content"].splitlines(keepends=True)
    matches = [i for i, line in enumerate(lines) if record["anchor"] in line]
    require(len(matches) == 1)
    start = matches[0]
    selected = lines[start:start + record["lines"]]
    require(len(selected) == record["lines"])
    # A byte cap can cut the final line. Never compare an incomplete line.
    require(selected[-1].endswith(("\n", "\r")))
    position = result["returned_line_span"]["start"] + start
    return selected, position, result["source_hash_verification"]


def current(record):
    data = api(record["binary"], "search", record["anchor"], "--limit", "10")
    require(not data.get("next_cursor") and len(data["results"]) < 10)
    hits = [r for r in data["results"] if r["source_uri"] == record["file"]
            and record["anchor"] in r["content"]]
    require(len(hits) == 1)
    hit = hits[0]
    require(hit["source_id"] == record["binding"][2])
    lines, position, status = read(record, hit["citation_uri"])
    require(status == "unchanged")
    return hit["citation_uri"], lines, position


def watch(args, root, path):
    binary = pinned_binary(root)
    require(args.anchor.strip() and not args.anchor.startswith("-")
            and len(args.anchor.splitlines()) == 1 and len(args.anchor) <= 150)
    file = (root / args.file).resolve(strict=True).relative_to(root)
    record = dict(binary=str(binary), binding=binding(binary, root),
                  file="repo://" + file.as_posix(), anchor=args.anchor, lines=args.lines)
    record["uri"], baseline, record["position"] = current(record)
    if args.expect is not None:
        require(args.lines == 2 and args.expect and len(args.expect.splitlines()) == 1)
        require(baseline[1].rstrip("\r\n") != args.expect)
        record["expected"] = hashlib.sha256(args.expect.encode()).hexdigest()
    # Publish only a complete record. Concurrent watches cannot replace a baseline.
    with tempfile.NamedTemporaryFile(dir=HOME, delete=False) as tmp:
        try:
            del record["binary"]
            tmp.write(json.dumps(record).encode())
            tmp.flush()
            os.link(tmp.name, path)
        finally:
            os.unlink(tmp.name)
    return "hSUM review saved locally at line %d. Session checks keep this baseline." % record["position"]


def check(root, path):
    require(stat.S_ISREG(path.lstat().st_mode))
    record = json.loads(path.read_text())
    record["binary"] = pinned_binary(root)
    require(binding(record["binary"], root) == record["binding"])
    old, pos, status = read(record, record["uri"])
    require(status in ("changed", "unchanged") and pos == record["position"])
    _, new, now = current(record)
    require(now == pos and new[0] == old[0])
    if "expected" in record:
        actual = hashlib.sha256(new[1].rstrip("\r\n").encode()).hexdigest()
        if actual == record["expected"]:
            return "hSUM review: expected line matches. Check behavior before approving."
        if new != old:
            return "hSUM review: watched lines changed but the expected line is missing."
    if new != old:
        return "hSUM review: watched lines changed. Inspect the fix before accepting it."
    if status == "changed":
        return "hSUM review: file changed elsewhere. Watched lines unchanged."
    return "hSUM review: watched lines and file unchanged."


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    add = sub.add_parser("watch")
    add.add_argument("file")
    add.add_argument("anchor", help="Unique heading or symbol on a stable line")
    add.add_argument("--lines", type=int, choices=range(2, 21), default=2)
    add.add_argument("--expect", help="Exact replacement for the line after the anchor")
    for cmd in ("check", "forget", "hook"):
        sub.add_parser(cmd)
    args = parser.parse_args()
    hook = args.action == "hook"
    try:
        root = Path.cwd().resolve()
        path = state(root)
        if hook:
            event = json.load(sys.stdin)
            if event.get("hook_event_name") != "SessionStart" or not path.exists():
                return
            require(Path(event["cwd"]).resolve() == root)
        private_dir()
        if args.action == "watch":
            message = watch(args, root, path)
        elif args.action == "forget":
            path.unlink(missing_ok=True)
            message = "hSUM review cleared for this root."
        elif not path.exists():
            message = "No hSUM review saved at this root."
        else:
            message = check(root, path)
    except FileExistsError:
        sys.exit("Review already saved. Use forget before choosing another finding.")
    except (OSError, ValueError, KeyError, IndexError, TypeError, subprocess.SubprocessError):
        message = ("hSUM review unconfirmed. Check the project binding, index freshness, "
                   "saved revision and unique anchor. No baseline replaced.")
        if not hook:
            sys.exit(message)
    if hook:
        print(json.dumps(dict(hookSpecificOutput=dict(hookEventName="SessionStart",
                                                     additionalContext=message))))
    else:
        print(message)


if __name__ == "__main__":
    main()
