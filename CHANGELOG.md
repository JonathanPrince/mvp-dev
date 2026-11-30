# Changelog

## 1.0.1 — 2026-11-30
No interface changes.
- This repository is now canonical (ADR-0008 phase B). README and ADR-0008 updated; `docs/releasing.md` describes the release process.
- New `scripts/release/manifest.py` (`write`, `check`) produces and verifies `MANIFEST.json`; it replaces the OSE export script. The manifest now lists every tracked file with its sha256 (`manifest_schema` 2); the OSE source fields are gone.
- `dependencies.lock.json`: removed `mbt` and the `ufs370` exclusion, which nothing in the platform uses (they moved to OSE's own lock). Every component the platform's guest or build contains stays pinned here.

## 1.0.0 — 2026-11-28
First release, exported unedited from OSE commit `708ff6ad4a22`.
