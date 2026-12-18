%global debug_package %{nil}

Name:           piv-vault
# renovate: datasource=github-releases depName=smartcard-go/piv-vault
Version:        0.1.0
Release:        1%{?dist}
Summary:        Hardware-backed Ansible Vault and .env secret unlocker using PIV smartcards
License:        MIT
URL:            https://github.com/smartcard-go/piv-vault
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
piv-vault seals and opens secrets (such as Ansible Vault passwords or .env
files) as RFC 5083 CMS AuthEnvelopedData (AES-256-GCM) encrypted to one or more
PIV key-management certificates (slot 9D or retired slots 82-95). Supports both
ECC (ECDH) and RSA (OAEP).

%prep
%autosetup

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
go build -mod=vendor -trimpath -buildvcs=false -ldflags="-s -w -X main.version=v%{version}" -o %{name} ./cmd/%{name}

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%check
%{buildroot}%{_bindir}/%{name} version
%{buildroot}%{_bindir}/%{name} --help >/dev/null

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

%changelog
* Fri Dec 18 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.1.0-1
- Initial Fedora Copr package
