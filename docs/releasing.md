# Releasing mvp-dev

This repository is canonical for the platform (ADR-0008, phase B, from 1.0.1). Changes are made here on a branch, reviewed independently, and merged by the maintainer. Consumers such as OSE vendor a release and never edit its files.

## Version
Semantic versioning in `VERSION` (ADR-0008 decision 1). The versioned interface is the `Makefile` targets, the command lines and exit codes of the platform scripts, the `package.ini` schema, the lease/snapshot/restore protocol and the evidence layout. A change that can break a package project bumps MAJOR; new backwards-compatible features bump MINOR; fixes bump PATCH. A deprecated interface stays for at least one MINOR release.

## Steps
1. On the release branch, update `VERSION` and add the release to `CHANGELOG.md`, listing interface changes.
2. Run `make test-sources` and `make test-host`; for changes to guest scripts, also the affected guest gates (`make smoke`, `make e2e`). Record commands and results in the review request.
3. Commit, then `python -I scripts/release/manifest.py write` (refuses a dirty tree) and commit `MANIFEST.json`.
4. `python -I scripts/release/manifest.py check` must print `OK`.
5. After independent review and the maintainer's approval: merge to `main`, tag `vX.Y.Z` (annotated) on the merge, push `main` and the tag.

Commits use `core.autocrlf=false` so that the committed bytes are the bytes in `MANIFEST.json`.

## Consumers
A consumer pins the tag, its commit and the sha256 of `MANIFEST.json`, then checks every vendored file against the manifest. Releases are never moved or re-tagged; a fix is a new version.
