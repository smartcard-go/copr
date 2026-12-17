%global debug_package %{nil}

Name:           piv-pki
# renovate: datasource=github-releases depName=smartcard-go/piv-pki
Version:        0.1.0
Release:        1%{?dist}
Summary:        A public key infrastructure for PIV cards
License:        MIT
URL:            https://github.com/smartcard-go/piv-pki
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
piv-pki issues the credentials of PIV cards: the certificates for a
card's keys, and the objects its issuer signs.

%prep
%autosetup

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
go build -mod=vendor -trimpath -buildvcs=false -ldflags="-s -w" -o %{name} ./cmd/%{name}

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%check
%{buildroot}%{_bindir}/%{name} --version

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

%changelog
* Thu Dec 17 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.1.0-1
- Initial Fedora Copr package
