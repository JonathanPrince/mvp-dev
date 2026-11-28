# mvp-dev: a reusable MVS/CE MVP package development platform

Version 1.0.0. Extracted from the OSE project at commit `708ff6ad4a22e4b0e68ea928ce1ffc6b0eb996b5`; see `MANIFEST.json` for every file's source. Versioning, ownership and how OSE consumes releases: `docs/adr/0008-platform-version-and-ose-consumption.md` (semantic versioning). Repository: https://github.com/JonathanPrince/mvp-dev. Until the ADR-0008 cut-over is complete on the OSE side, each release here is an unedited export from OSE: fixes are made in OSE and released here under a new version.

Licence: MIT for the platform's own files (`LICENSE`). Third-party components are not included; they are fetched at their pins and keep their own licences (`THIRD-PARTY.md`).

Build a C program with the pinned cc370 toolchain, package it in the pinned MVP format, install it on a disposable MVS/CE guest through MVP's own installation path, check its behaviour, and roll the guest back. Everything package-specific lives in one `package.ini` per package; the scripts are shared. Two independent example packages are included.

## Start here
1. `docs/runbooks/build-host.md`: the host (Docker, non-root, pinned Debian image, Hercules 4.9.1 built from source).
2. `docs/runbooks/sysgen-and-ipl.md`: build the pinned MVS/CE guest, IPL it, native JES2 and TSO smoke tests.
3. `docs/runbooks/guest-lease-snapshot-restore.md`: leases, isolated guests, snapshots and verified restore.
4. `docs/runbooks/mvp-package-development.md`: **your package**: `package.ini`, build, install, test, roll back.

## Commands
| Make target | What it does |
|---|---|
| `make test-host` | host tests (no Docker, no guest) |
| `make test-sources` | fetch the pinned sysgen and MVP clones that 13 pin and MVP-patch host tests need (they skip without them) |
| `make doctor` | check the build host |
| `make fetch` | build the pinned Hercules image |
| `make toolchain` | build cc370 and libc370 at their pins |
| `make sysgen` | build the MVS/CE guest into `DASD_VOLUME` (about 50 minutes) |
| `make smoke` | two cold IPLs, JES2 and TSO smoke |
| `make build DIR=examples/mvp-tally` (or `make package DIR=…`) | build that package project: its load module and MVP package; without `DIR` it stops with usage |
| `make hello` | the original HELLO example recipe only (`src/utils/hello`; the `mvp-hello` package uses the same source) |
| `make install NAME=TALLY DASD_VOLUME=…` | install and test it on a guest |
| `make e2e BASE_SNAPSHOT=…` | both examples end to end, with rollback |
| `make lease-status`, `make restore …` | guest leases and restore |

## Layout
`scripts/` shared tooling; `examples/` the two packages; `upstream/` pins, manifests and patches of fetched components; `tests/` host and integration tests; `docs/` runbooks, the MVP research note and the platform's ADRs (numbering kept from OSE).

See `HOSTS.md` for where it has been run, `LIMITATIONS.md` before relying on it, and `THIRD-PARTY.md` for components and their licence status.
