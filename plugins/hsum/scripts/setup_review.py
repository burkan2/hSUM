"""Install or remove the optional review hook, preserving other client settings."""
import argparse
import hashlib
import shutil
import json
import os
from pathlib import Path
import shlex
import stat
import sys
import tempfile

HOME = Path.home() / ".local/share/hsum-review"
HELPER = HOME / "review.py"


def replace(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        try:
            tmp.write(content)
            tmp.flush()
            os.replace(tmp.name, path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)


def update(path, action):
    if path.is_symlink() or (path.exists() and not path.is_file()):
        sys.exit("Refusing non-regular client settings.")
    original = path.read_bytes() if path.exists() else None
    if original is None and action == "remove":
        return None
    config = json.loads(original) if original is not None else {}
    entries = config.setdefault("hooks", {}).setdefault("SessionStart", [])
    if not isinstance(entries, list):
        sys.exit("Unexpected SessionStart settings.")
    command = shlex.join([sys.executable, "-I", str(HELPER), "hook"])
    entry = dict(hooks=[dict(type="command", command=command, timeout=12)])
    if action == "install":
        if entry in entries:
            return None
        if str(HELPER) in json.dumps(entries):
            sys.exit("Existing custom review hook. Inspect it before installing.")
        entries.append(entry)
    else:
        if entry not in entries:
            if str(HELPER) in json.dumps(entries):
                sys.exit("Use the original Python interpreter or inspect the modified hook.")
            return None
        entries.remove(entry)
    return path, original, (json.dumps(config, indent=2, ensure_ascii=False) + "\n").encode()


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["install", "remove"])
    parser.add_argument("--hsum", default=shutil.which("hsum"))
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    paths = [Path(os.getenv("CODEX_HOME", Path.home() / ".codex")) / "hooks.json",
             Path(os.getenv("CLAUDE_CONFIG_DIR", Path.home() / ".claude")) / "settings.json"]
    changes = [change for path in paths if (change := update(path, args.action))]
    for path, _, _ in changes:
        print(args.action, path)
    if args.action == "install":
        if not args.hsum:
            sys.exit("Choose a trusted hSUM executable with --hsum.")
        binary = Path(args.hsum).resolve(strict=True)
        if not binary.is_file() or not os.access(binary, os.X_OK) or binary.stat().st_mode & 0o022:
            sys.exit("Expected an executable that other users cannot modify.")
        pin = dict(path=str(binary), sha256=hashlib.sha256(binary.read_bytes()).hexdigest())
        print("Pinning", binary, pin["sha256"])
    if not args.apply:
        print("Preview only. Use --apply to update settings and the private helper.")
        return
    HOME.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = HOME.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        sys.exit("Expected a private user-owned helper directory.")
    if args.action == "install":
        replace(HOME / "executable.json", json.dumps(pin).encode())
        replace(HELPER, Path(__file__).with_name("review.py").read_bytes())
    for path, original, content in changes:
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink() or (path.read_bytes() if path.exists() else None) != original:
            sys.exit("Settings changed during setup. Review and rerun.")
        if original is not None:
            with tempfile.NamedTemporaryFile(dir=HOME, prefix=path.stem + "-", suffix=".bak",
                                             delete=False) as backup:
                backup.write(original)
                print("Private backup", backup.name)
        replace(path, content)
    if args.action == "remove":
        (HOME / "executable.json").unlink(missing_ok=True)
        HELPER.unlink(missing_ok=True)
        print("Removed hooks. Saved baselines and private backups remain.")
    else:
        print("Review helper", HELPER)


if __name__ == "__main__":
    main()
