# Known limitations

- **Lab platform, not a security boundary.**
  - Guests use upstream MVS/CE's published default passwords.
  - Package installation runs as an ADMIN user.
  - MVP runs host shell commands inside the Hercules container (`SHCMDOPT ENABLE DIAG8`).
  - Keep every port on 127.0.0.1 (`GUEST_TN3270_PORT` binds there only).
- **Leases are cooperative.** Every script here takes a lease on each guest volume it changes. A hand-typed `docker run` bypasses that. Leases are per Docker host and account, not across machines.
- **MVP has no uninstall.** Rollback is the snapshot restore. A repeat install of an installed package is refused by MVP (`<NAME> IS ALREADY INSTALLED`).
- **MVP defect.** On every install, MVP prints `MVP999E - ERROR - CANNOT CHECK JOB LOG` (`GET_JOBNUM` does not retry), and may then check a stale `#001JCL`. The harness accepts that exact message only when its own check of every MVP-submitted job passes.
- **Package shape.** One C load module per package, as an MVP XMI package. Several modules, CLISTs, help members and MVP `Depends:` are not handled yet.
- **Evidence directory names** (`artifacts/evidence/ose-003`, `ose-004`, `ose-014`) are kept from the project the platform was extracted from.
- **Licences.** Several components are UNRESOLVED (`THIRD-PARTY.md`). Do not redistribute built guest images.
- **Hosts.** Verified on Windows only (`HOSTS.md`).
