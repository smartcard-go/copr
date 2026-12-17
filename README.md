# smartcard-go Copr packaging

Fedora [Copr](https://copr.fedorainfracloud.org) RPM spec files and shared
`make_srpm` builder for `smartcard-go` CLI tools.

## Packages

- [`specs/age-plugin-piv.spec`](specs/age-plugin-piv.spec) — `age-plugin-piv`
- [`specs/pcsc.spec`](specs/pcsc.spec) — `pcsc`
- [`specs/piv.spec`](specs/piv.spec) — `piv`
- [`specs/piv-pki.spec`](specs/piv-pki.spec) — `piv-pki`
- [`specs/piv-ssh-agent.spec`](specs/piv-ssh-agent.spec) — `piv-ssh-agent`

## How it works

Each `.spec` pins an upstream release `Version:`. When Copr builds a package,
it runs:

```sh
make -f .copr/Makefile srpm outdir="<outdir>" spec="<repo>/specs/<name>.spec"
```

The Makefile clones the matching `v<Version>` tag from upstream, runs
`go mod vendor` so the RPM build stays completely offline, and emits a
self-contained `.src.rpm`.

[Renovate](.github/renovate.json) tracks upstream GitHub releases and opens PRs
to bump `Version:` in `specs/*.spec`.

## Copr setup

1. Create a Copr project (e.g. `smartcard-go`) with `fedora-45-x86_64` and
   `fedora-45-aarch64` (and Rawhide if desired). Keep internet access during
   builds **disabled** (Go modules are vendored during SRPM generation).
2. For each package, go to **Packages → New Package → SCM**:
   - **Clone URL:** `https://github.com/smartcard-go/copr`
   - **Committish:** `main`
   - **Spec File:** `specs/<name>.spec`
   - **SRPM Build Method:** `make_srpm`
   - Enable **Auto-rebuild** for webhook-triggered builds.
3. Under **Settings → Integrations**, copy the GitHub webhook URL into this
   repository's **Settings → Webhooks** (or trigger rebuilds manually).

## Installing on Fedora

```sh
sudo dnf copr enable <owner>/smartcard-go
sudo dnf install piv pcsc piv-pki piv-ssh-agent age-plugin-piv
```

## Local test

```sh
docker run --rm -v "$PWD:/src:ro" -v /tmp/copr-out:/out -w /src fedora:45 \
  bash -euo pipefail -c '
    dnf -y --setopt=install_weak_deps=False install make
    make -f /src/.copr/Makefile srpm outdir=/out spec=/src/specs/piv.spec
    GOPROXY=off rpmbuild --rebuild --define "_rpmdir /out/rpms" /out/piv-*.src.rpm
  '
```
