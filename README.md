# smartcard-go Copr packaging

Fedora [Copr](https://copr.fedorainfracloud.org) RPM spec files and shared
`make_srpm` builder for `smartcard-go` CLI tools.

Each package lives in its own directory under `packages/<name>/` (along with
any extra source files such as systemd units) so Copr's GitHub webhook only
rebuilds the package whose directory changed.

## Packages

- [`packages/age-plugin-fido2/`](packages/age-plugin-fido2/) — `age-plugin-fido2`
- [`packages/age-plugin-piv/`](packages/age-plugin-piv/) — `age-plugin-piv`
- [`packages/bitwarden/`](packages/bitwarden/) — `bitwarden` (`bitwarden-server`, `bitwarden-client`, systemd user unit)
- [`packages/emv/`](packages/emv/) — `emv`
- [`packages/epost/`](packages/epost/) — `epost`
- [`packages/fido2/`](packages/fido2/) — `fido2`
- [`packages/icao9303/`](packages/icao9303/) — `icao9303`
- [`packages/openpgp/`](packages/openpgp/) — `openpgp`
- [`packages/pcsc/`](packages/pcsc/) — `pcsc`
- [`packages/pdf/`](packages/pdf/) — `pdf`
- [`packages/piv/`](packages/piv/) — `piv`
- [`packages/piv-gitsign/`](packages/piv-gitsign/) — `piv-gitsign`
- [`packages/piv-lock/`](packages/piv-lock/) — `piv-lock` (includes systemd user `.service` unit)
- [`packages/piv-pki/`](packages/piv-pki/) — `piv-pki`
- [`packages/piv-ssh-agent/`](packages/piv-ssh-agent/) — `piv-ssh-agent` (includes systemd user `.socket` and `.service` units)
- [`packages/piv-tray/`](packages/piv-tray/) — `piv-tray` (native MyGo system tray, includes systemd user `.service` unit)
- [`packages/piv-tui/`](packages/piv-tui/) — `piv-tui`
- [`packages/piv-vault/`](packages/piv-vault/) — `piv-vault`
- [`packages/smartcard-askpass/`](packages/smartcard-askpass/) — `smartcard-askpass` (native MyGo GUI askpass)
- [`packages/vpcd/`](packages/vpcd/) — `vpcd`

## How it works

Each `.spec` pins an upstream release `Version:`. When Copr builds a package,
it runs from `packages/<name>/`:

```sh
make -f <repo>/.copr/Makefile srpm outdir="<outdir>" spec="<repo>/packages/<name>/<name>.spec"
```

The Makefile clones the matching `v<Version>` tag from upstream, runs
`go mod vendor` so the RPM build stays completely offline, copies any sibling
files from `packages/<name>/`, and emits a self-contained `.src.rpm`.

[Renovate](.github/renovate.json) tracks upstream GitHub releases and opens PRs
to bump `Version:` in `packages/<name>/<name>.spec`.

## Copr setup

1. Create a Copr project (e.g. `smartcard-go`) with `fedora-45-x86_64` and
   `fedora-45-aarch64` (and Rawhide if desired). Keep internet access during
   builds **disabled** (Go modules are vendored during SRPM generation).
2. For each package, go to **Packages → New Package → SCM**:
   - **Clone URL:** `https://github.com/smartcard-go/copr`
   - **Committish:** `main`
   - **Subdirectory:** `packages/<name>` *(required so webhooks only rebuild this package)*
   - **Spec File:** `<name>.spec`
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
docker run --rm -v "$PWD:/src:ro" -v /tmp/copr-out:/out -w /src/packages/piv-ssh-agent fedora:45 \
  bash -euo pipefail -c '
    dnf -y --setopt=install_weak_deps=False install make systemd-rpm-macros
    make -f /src/.copr/Makefile srpm outdir=/out spec=/src/packages/piv-ssh-agent/piv-ssh-agent.spec
    GOPROXY=off rpmbuild --rebuild --define "_rpmdir /out/rpms" /out/piv-ssh-agent-*.src.rpm
  '
```
