%global debug_package %{nil}

Name:           bitwarden
# renovate: datasource=github-releases depName=smartcard-go/bitwarden
Version:        0.1.0
Release:        2%{?dist}
Summary:        Pure-Go Bitwarden vault daemon and CLI client
License:        MIT
URL:            https://github.com/smartcard-go/bitwarden
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27.5
BuildRequires:  systemd-rpm-macros
Recommends:     pcsc-lite-libs
Recommends:     pcsc-lite

%description
Pure-Go (CGO-free) Bitwarden server daemon (bitwarden-server) and CLI
client (bitwarden-client) using Connect-RPC v2 over hardened Unix domain
sockets, memguard enclave memory protection, Go runtime/secret hardening,
and FIDO2 PRF passwordless authentication.

%prep
%autosetup

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
export GOEXPERIMENT=runtimesecret
ldflags="-s -w -X main.version=v%{version} -X main.commit=copr"
go build -mod=vendor -trimpath -buildvcs=false -ldflags="${ldflags}" -o bitwarden-server ./cmd/bitwarden-server
go build -mod=vendor -trimpath -buildvcs=false -ldflags="${ldflags}" -o bitwarden-client ./cmd/bitwarden-client

%install
install -Dpm 0755 bitwarden-server %{buildroot}%{_bindir}/bitwarden-server
install -Dpm 0755 bitwarden-client %{buildroot}%{_bindir}/bitwarden-client
sed 's|ExecStart=%h/.local/bin/bitwarden-server|ExecStart=%{_bindir}/bitwarden-server|' \
    docs/systemd/bitwarden-server.service > bitwarden-server.service
install -Dpm 0644 bitwarden-server.service %{buildroot}%{_userunitdir}/bitwarden-server.service
install -d %{buildroot}%{_datadir}/bash-completion/completions \
           %{buildroot}%{_datadir}/zsh/site-functions \
           %{buildroot}%{_datadir}/fish/vendor_completions.d
./bitwarden-client completion bash > %{buildroot}%{_datadir}/bash-completion/completions/bitwarden-client
./bitwarden-client completion zsh  > %{buildroot}%{_datadir}/zsh/site-functions/_bitwarden-client
./bitwarden-client completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/bitwarden-client.fish

%check
%{buildroot}%{_bindir}/bitwarden-server version
%{buildroot}%{_bindir}/bitwarden-client version

%post
%systemd_user_post bitwarden-server.service

%preun
%systemd_user_preun bitwarden-server.service

%postun
%systemd_user_postun_with_restart bitwarden-server.service

%files
%license LICENSE
%doc README.md docs/config.example.yaml
%{_bindir}/bitwarden-server
%{_bindir}/bitwarden-client
%{_userunitdir}/bitwarden-server.service
%{_datadir}/bash-completion/completions/bitwarden-client
%{_datadir}/zsh/site-functions/_bitwarden-client
%{_datadir}/fish/vendor_completions.d/bitwarden-client.fish

%changelog
* Thu Dec 17 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.1.0-1
- Initial Fedora Copr package
