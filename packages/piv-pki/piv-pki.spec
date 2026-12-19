%global debug_package %{nil}

Name:           piv-pki
# renovate: datasource=github-releases depName=smartcard-go/piv-pki
Version:        0.10.0
Release:        1%{?dist}
Summary:        A personal/homelab public key infrastructure for PIV cards
License:        MIT
URL:            https://github.com/smartcard-go/piv-pki
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
BuildRequires:  systemd-rpm-macros
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
piv-pki is a personal/homelab PIV Certification Authority implementing NIST
SP 800-73-5 and FIPS 201-3. Includes piv-pki (client CLI for enrolling and
managing PIV cards via PC/SC) and piv-pki-server (CA server with ConnectRPC v2
API, embedded SvelteKit web UI, SQLite storage, and CRL/AIA/OCSP endpoints).

%prep
%autosetup

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
go build -mod=vendor -trimpath -buildvcs=false -ldflags="-s -w" -o piv-pki ./cmd/piv-pki
go build -mod=vendor -trimpath -buildvcs=false -ldflags="-s -w -X main.version=v%{version}" -o piv-pki-server ./cmd/piv-pki-server

%install
install -Dpm 0755 piv-pki %{buildroot}%{_bindir}/piv-pki
install -Dpm 0755 piv-pki-server %{buildroot}%{_bindir}/piv-pki-server
install -Dpm 0644 contrib/piv-pki-server.service %{buildroot}%{_unitdir}/piv-pki-server.service

%check
%{buildroot}%{_bindir}/piv-pki --version
%{buildroot}%{_bindir}/piv-pki-server --version

%post
%systemd_post piv-pki-server.service

%preun
%systemd_preun piv-pki-server.service

%postun
%systemd_postun_with_restart piv-pki-server.service

%files
%license LICENSE
%doc README.md
%{_bindir}/piv-pki
%{_bindir}/piv-pki-server
%{_unitdir}/piv-pki-server.service

%changelog
* Fri Dec 18 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.2.0-1
- Update to 0.2.0: add piv-pki-server daemon with embedded SvelteKit web UI and systemd service

* Thu Dec 17 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.1.0-1
- Initial Fedora Copr package
