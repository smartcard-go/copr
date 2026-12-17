%global debug_package %{nil}

Name:           pcsc
# renovate: datasource=github-releases depName=smartcard-go/pcsc
Version:        0.1.0
Release:        1%{?dist}
Summary:        Exercise the PC/SC service against a smart card reader
License:        MIT
URL:            https://github.com/smartcard-go/pcsc
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
pcsc lists readers and the card in each, watches cards and readers
come and go, sends commands to a card, and runs checks of connecting,
commands, protocols, sharing, the reader's own features and card
removal. It needs the PC/SC service (pcscd) running.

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
