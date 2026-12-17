outdir ?= $(CURDIR)

.PHONY: srpm

srpm:
	@set -eu; \
	if [ -z "$(spec)" ] || [ ! -f "$(spec)" ]; then \
		echo "error: set spec=specs/<name>.spec (e.g. Spec File in Copr)" >&2; \
		exit 1; \
	fi; \
	if [ "$$(id -u)" -eq 0 ] && command -v dnf >/dev/null 2>&1; then \
		dnf -y --setopt=install_weak_deps=False install git-core golang rpm-build; \
	fi; \
	name=$$(rpmspec -q --srpm --qf '%{NAME}\n' "$(spec)"); \
	version=$$(rpmspec -q --srpm --qf '%{VERSION}\n' "$(spec)"); \
	url=$$(rpmspec -q --srpm --qf '%{URL}\n' "$(spec)"); \
	tag="v$$(printf '%s' "$$version" | tr '~' '-')"; \
	stage=$$(mktemp -d); \
	trap 'rm -rf "$$stage"' EXIT; \
	mkdir -p "$$stage/SOURCES" "$$stage/SPECS" "$(outdir)"; \
	srcdir="$$stage/$$name-$$version"; \
	git clone --depth 1 --branch "$$tag" "$$url.git" "$$srcdir"; \
	rm -rf "$$srcdir/.git"; \
	(cd "$$srcdir" && GOTOOLCHAIN=auto go mod vendor); \
	tar -C "$$stage" -czf "$$stage/SOURCES/$$name-$$version.tar.gz" "$$name-$$version"; \
	repodir="$$(dirname "$$(dirname "$$(realpath "$(spec)")")")"; \
	if [ -d "$$repodir/sources/$$name" ]; then \
		cp -a "$$repodir/sources/$$name/." "$$stage/SOURCES/"; \
	fi; \
	cp "$(spec)" "$$stage/SPECS/$$name.spec"; \
	rpmbuild -bs \
		--define "_topdir $$stage" \
		--define "_srcrpmdir $(abspath $(outdir))" \
		"$$stage/SPECS/$$name.spec"
