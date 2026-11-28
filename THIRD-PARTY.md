# Third-party components

Nothing below is copied into this repository. The build scripts fetch each component at the pinned commit or hash shown, from its source, and refuse anything else. Pins, hashes, licence evidence and notes: `dependencies.lock.json` and `upstream/debian/packages.lock.json`; local patches: `upstream/*/patches/` (ADR-0004).

Licence and redistribution status are copied from the lock. **UNRESOLVED means not yet established**; do not redistribute those components or anything built from them (such as guest DASD images) until it is resolved.

## Guest and toolchain components (39)
| Component | Version | Commit | Licence (SPDX) | Redistribution | Source |
|---|---|---|---|---|---|
| sysgen | main@2026-11-17 (no release tag chosen) | `4746195d33d9` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/sysgen |
| ibm-mvs38j-distribution | as bundled in sysgen tape/ (44 MB) | `4746195d33d9` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/sysgen/tree/4746195d33d9810bb9dfb0e8a3064a33efbb0559/tape |
| mvp | main@2026-11-17 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP |
| hercules | 4.9.1 | `ee86c4de066f` | UNRESOLVED | UNRESOLVED | https://github.com/SDL-Hercules-390/hyperion |
| hercules-helper | 0.9.9 | `c2450a8d264d` | MIT | permitted | https://github.com/wrljet/hercules-helper |
| rakf | 2.1.0 | `941b07dc19ad` | UNRESOLVED | UNRESOLVED | https://github.com/mvslovers/RAKF |
| brexx370 | 3.1.0 | `5aabe493bcc6` | UNRESOLVED | UNRESOLVED | https://github.com/mvslovers/brexx370 |
| ufsd | 1.5.2 | `1a63bf52fe51` | MIT | permitted | https://github.com/mvslovers/ufsd |
| ftpd | 1.3.4 | `b079ced67004` | MIT | permitted | https://github.com/mvslovers/ftpd |
| httpd | 4.5.1 | `717d8d9db181` | MIT | permitted | https://github.com/mvslovers/httpd |
| mvsmf | 1.4.1 | `b094629d4478` | MIT | permitted | https://github.com/mvslovers/mvsmf |
| sdsf | 1.2.0 | `cfb1b02b33af` | UNRESOLVED | UNRESOLVED | https://github.com/mvslovers/sdsf |
| ufsd-utils | 1.0.1 | `78a1c8af82a4` | UNRESOLVED | UNRESOLVED | https://github.com/mvslovers/ufsd-utils |
| cc370 | 1.6.3 | `802dde1c4336` | UNRESOLVED | UNRESOLVED | https://github.com/mvslovers/cc370 |
| libc370 | 2.25.1 | `fcde4e88b3be` | BSD-2-Clause | permitted | https://github.com/mvslovers/libc370 |
| maclib370 | 1.0.0 | `e85286a7cb99` | UNRESOLVED | UNRESOLVED | https://github.com/mvslovers/maclib370 |
| mbt | 3.0.1 | `83fdb8769737` | UNRESOLVED | UNRESOLVED | https://github.com/mvslovers/mbt |
| mvp-pkg-nje38 | 2.3.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/NJE38 |
| mvp-pkg-ispf | 2.2.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/ISPF |
| mvp-pkg-isptheme | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/ISPTHEME |
| mvp-pkg-opnterse | 0.1.2 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/OPNTERSE |
| mvp-pkg-review | 52.5 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/REVIEW |
| mvp-pkg-dfspc | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/DFSPC |
| mvp-pkg-dalcds | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/DALCDS |
| mvp-pkg-ducbd | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/DUCBD |
| mvp-pkg-ccompr | 0.9 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/CCOMPR |
| mvp-pkg-findsrch | 0.9.11 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/FINDSRCH |
| mvp-pkg-ispopt5 | 0.9 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/ISPOPT5 |
| mvp-pkg-ulxl01 | 1.1 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/ULXL01 |
| mvp-pkg-wrldwtch | 0.9 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/WRLDWTCH |
| mvp-pkg-maclib | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/MACLIB |
| mvp-pkg-getdte | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/GETDTE |
| mvp-pkg-compare | 1.11 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/COMPARE |
| mvp-pkg-printoff | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/PRINTOFF |
| mvp-pkg-chkdsn | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/CHKDSN |
| mvp-pkg-listdsj | 2.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/LISTDSJ |
| mvp-pkg-cutil00 | 1.1.5 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/CUTIL00 |
| mvp-pkg-vtoc | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/VTOC |
| mvp-pkg-putcard | 1.0 | `4c004a599f6a` | UNRESOLVED | UNRESOLVED | https://github.com/MVS-sysgen/MVP/blob/4c004a599f6a49442fade63cdb3cc3a9e0fdf58a/packages/PUTCARD |

## Build-host Debian packages (snapshot `20261123T000000Z`, pinned by .deb sha256)
| Package | Version | Licence (SPDX) | Image |
|---|---|---|---|
| regina-rexx | 3.6-2.4 | LGPL-2.0-or-later | hercules |
| libregina3 | 3.6-2.4 | LGPL-2.0-or-later | hercules |
| libregina3-dev | 3.6-2.4 | LGPL-2.0-or-later | hercules |
| s3270 | 4.1ga10-1.1+b1 | UNRESOLVED | tools |
| netbase | 6.4 | GPL-2.0 | tools |

The base image is `debian@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e`. All other Debian packages come from the same snapshot (ADR-0006).
