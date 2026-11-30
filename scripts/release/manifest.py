#!/usr/bin/env python3
"""Release manifest for mvp-dev (ADR-0008). Standard library only.

  python -I scripts/release/manifest.py write    write MANIFEST.json for the tracked tree
  python -I scripts/release/manifest.py check    verify the tree against MANIFEST.json

MANIFEST.json lists every git-tracked file except itself, with its sha256, and the
version from VERSION. `write` refuses a dirty tree, so the manifest always describes
committed bytes. `check` fails when a listed file is missing or differs, when a tracked
file is not listed (in a git checkout), or when the manifest version is not VERSION.
Consumers such as OSE pin a release by tag, commit and the sha256 of MANIFEST.json.

Exit status: 0 ok; 1 mismatch (each one named on stderr); 2 usage or environment error.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

NAME = "mvp-dev"
SCHEMA = 2
MANIFEST = "MANIFEST.json"


class UsageError(Exception):
    pass


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(root: Path, *args: str) -> str:
    p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if p.returncode:
        raise UsageError(f"git {' '.join(args)}: {p.stderr.strip()}")
    return p.stdout


def tracked(root: Path) -> list[str]:
    out = git(root, "ls-files", "-z")
    return sorted(p for p in out.split("\0") if p and p != MANIFEST)


def version(root: Path) -> str:
    try:
        return (root / "VERSION").read_text(encoding="utf-8").strip()
    except OSError as e:
        raise UsageError(f"cannot read VERSION: {e}") from e


def build(root: Path) -> dict:
    return {"name": NAME, "version": version(root), "manifest_schema": SCHEMA,
            "files": [{"path": p, "sha256": sha256(root / p)} for p in tracked(root)]}


def write(root: Path) -> int:
    dirty = [line for line in git(root, "status", "--porcelain").splitlines() if line[3:] != MANIFEST]
    if dirty:
        print("manifest: commit or remove these first:\n  " + "\n  ".join(dirty), file=sys.stderr)
        return 1
    m = build(root)
    (root / MANIFEST).write_bytes((json.dumps(m, indent=1) + "\n").encode("utf-8"))
    print(f"manifest: {len(m['files'])} files, version {m['version']}")
    return 0


def check(root: Path) -> int:
    try:
        m = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise UsageError(f"cannot read {MANIFEST}: {e}") from e
    errs = []
    if m.get("manifest_schema") != SCHEMA:
        errs.append(f"manifest_schema is {m.get('manifest_schema')!r}, expected {SCHEMA}")
    if m.get("version") != version(root):
        errs.append(f"manifest version {m.get('version')!r} differs from VERSION {version(root)!r}")
    listed = {}
    for f in m.get("files", []):
        listed[f["path"]] = f["sha256"]
        p = root / f["path"]
        if not p.is_file():
            errs.append(f"missing: {f['path']}")
        elif sha256(p) != f["sha256"]:
            errs.append(f"differs: {f['path']}")
    if (root / ".git").exists():
        for p in sorted(set(tracked(root)) - set(listed)):
            errs.append(f"tracked but not in manifest: {p}")
    for e in errs:
        print(f"manifest: {e}", file=sys.stderr)
    if not errs:
        print(f"manifest: OK ({len(listed)} files, version {m.get('version')})")
    return 1 if errs else 0


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    root = Path(__file__).resolve().parents[2]
    if len(argv) != 1 or argv[0] not in ("write", "check"):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        return write(root) if argv[0] == "write" else check(root)
    except UsageError as e:
        print(f"manifest: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
