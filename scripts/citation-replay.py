"""Replay the public alpha.4 citation check in a disposable source tree."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

COMMIT = "a0b9da0d45298b1fcb620210fb8e821da6853a9d"
ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def replay(tmp, binary):
    project = tmp / "project"
    project.mkdir()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("HSUM_", "GIT_"))}
    env["HSUM_HOME"] = str(tmp / "state")

    def run(*args):
        return subprocess.check_output([binary, *args], cwd=project, env=env)

    subprocess.run(["git", "init", "-q"], cwd=project, env=env, check=True)
    paths = git("ls-tree", "-r", "--name-only", COMMIT, "src").decode().splitlines()
    for path in paths:
        file = project / path
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_bytes(git("show", f"{COMMIT}:{path}"))

    run("init")
    status = json.loads(run("status", "--json"))
    hits = json.loads(run("search", "pub", "--limit", "50", "--json"))["results"]
    files = {project / hit["source_uri"].removeprefix("repo://") for hit in hits}
    if len(hits) != 50 or len({hit["citation_uri"] for hit in hits}) != 50:
        raise SystemExit("Expected 50 distinct citations")

    for file in files:
        if not file.resolve().is_relative_to(project / "src"):
            raise SystemExit("Unexpected source path")
        file.write_bytes(b"// Inserted after indexing.\n" + file.read_bytes())
    run("ingest")
    if json.loads(run("status", "--json"))["active_generation"] != 2:
        raise SystemExit("Expected a second generation")

    matches = changes = 0
    for hit in hits:
        uri = hit["citation_uri"]
        size = len(hit["content"].encode())
        result = json.loads(run("get", uri, "--max-bytes", str(size),
                                "--verify-source-hash", "--json"))
        matches += result["returned_citation_uri"] == uri and result["content"] == hit["content"]
        changes += result["source_hash_verification"] == "changed"

    print(run("--version").decode().strip())
    print(f'{status["active_documents"]} documents, {status["active_passages"]} passages')
    print(f"{len(files)} files edited, {matches}/50 identical passages, {changes}/50 changes detected")
    if matches != 50 or changes != 50:
        raise SystemExit(1)


if __name__ == "__main__":
    executable = shutil.which(sys.argv[1] if len(sys.argv) > 1 else "hsum")
    if not executable:
        raise SystemExit("Pass the path to the extracted alpha.4 hsum binary")
    with tempfile.TemporaryDirectory() as directory:
        replay(Path(directory).resolve(), str(Path(executable).resolve()))
