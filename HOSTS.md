# Supported hosts and toolchain

| Item | Verified | Notes |
|---|---|---|
| Host OS | Windows 11 Pro, Docker Desktop (engine 29.x), Git Bash, Python 3.14 | the only host on which the full workflow has been run |
| Linux host | **unverified** | the scripts are POSIX sh plus Python 3 and the Docker CLI, with a POSIX branch for process liveness; no Linux run has been made |
| macOS host | **unverified** | not attempted |
| Build container | Debian bookworm, image pinned by digest; apt from snapshot `20261123T000000Z` | ADR-0003, ADR-0006 |
| Emulator | SDL Hercules 4.9.1 (`ee86c4de`), built from source, `make check` 293/293 | ADR-0006 |
| Guest | MVS/CE from MVS-sysgen/sysgen `4746195d` + patch P-01; MVP `4c004a59` + patch P-02 | `dependencies.lock.json` |
| C toolchain | cc370/as370/ld370 1.6.3 (`802dde1`), libc370 2.25.1 (`fcde4e88`), maclib370 1.0.0 (`e85286a7`) | |
| Terminal automation | s3270 4.1ga10 (Debian, pinned by .deb hash) | |
