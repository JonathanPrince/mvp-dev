# Stable command surface; every target exits nonzero on failure.
PYTHON ?= python3
.PHONY: test-host test-sources doctor fetch toolchain build package hello sysgen smoke install e2e restore lease-status

test-host:
	$(PYTHON) -m unittest discover -s tests/host -v
test-sources:
	sh scripts/host/test-sources.sh
doctor:
	sh scripts/doctor.sh
fetch:
	sh scripts/host/hercules-image.sh
toolchain:
	sh scripts/build.sh toolchain && sh scripts/build.sh libc
build:
	sh scripts/build.sh package $(DIR)
package:
	sh scripts/build.sh package $(DIR)
hello:
	sh scripts/build.sh hello
sysgen:
	sh scripts/sysgen.sh run
smoke:
	sh scripts/smoke.sh all
install:
	sh scripts/pkg-guest.sh install $(NAME)
e2e:
	sh tests/integration/mvp/mvp_e2e.sh
restore:
	$(PYTHON) -I scripts/guest/guest.py restore --volume "$(DASD_VOLUME)" --name "$(SNAPSHOT)" --token "$(OSE_LEASE_TOKEN)"
lease-status:
	$(PYTHON) -I scripts/guest/guest.py lease status
