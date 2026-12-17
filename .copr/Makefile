outdir ?= $(CURDIR)

.PHONY: srpm

srpm:
	@set -eu; \
	spec_file="$(spec)"; \
	if [ -z "$$spec_file" ] || [ -d "$$spec_file" ]; then \
		dir="$${spec_file:-.}"; \
		set -- "$$dir"/*.spec; \
		if [ "$$#" -ne 1 ] || [ ! -f "$$1" ]; then \
			echo "error: expected one .spec file in $$dir (or pass spec=packages/<name>/<name>.spec)" >&2; \
			exit 1; \
		fi; \
		spec_file="$$1"; \
	fi; \
	if [ ! -f "$$spec_file" ]; then \
		echo "error: spec file not found: $$spec_file" >&2; \
		exit 1; \
	fi; \
	if [ "$$(id -u)" -eq 0 ] && command -v dnf >/dev/null 2>&1; then \
		dnf -y --setopt=install_weak_deps=False install git-core golang rpm-build; \
	fi; \
	name=$$(rpmspec -q --srpm --qf '%{NAME}\n' "$$spec_file"); \
	version=$$(rpmspec -q --srpm --qf '%{VERSION}\n' "$$spec_file"); \
	url=$$(rpmspec -q --srpm --qf '%{URL}\n' "$$spec_file"); \
	tag="v$$(printf '%s' "$$version" | tr '~' '-')"; \
	stage=$$(mktemp -d); \
	trap 'rm -rf "$$stage"' EXIT; \
	mkdir -p "$$stage/SOURCES" "$$stage/SPECS" "$(outdir)"; \
	srcdir="$$stage/$$name-$$version"; \
	git clone --depth 1 --branch "$$tag" "$$url.git" "$$srcdir"; \
	rm -rf "$$srcdir/.git"; \
	(cd "$$srcdir" && GOTOOLCHAIN=auto go mod vendor); \
	tar -C "$$stage" -czf "$$stage/SOURCES/$$name-$$version.tar.gz" "$$name-$$version"; \
	pkgdir="$$(dirname "$$(realpath "$$spec_file")")"; \
	for f in "$$pkgdir"/*; do \
		[ -f "$$f" ] || continue; \
		case "$$f" in *.spec) continue ;; esac; \
		cp -a "$$f" "$$stage/SOURCES/"; \
	done; \
	cp "$$spec_file" "$$stage/SPECS/$$name.spec"; \
	rpmbuild -bs \
		--define "_topdir $$stage" \
		--define "_srcrpmdir $(abspath $(outdir))" \
		"$$stage/SPECS/$$name.spec"
