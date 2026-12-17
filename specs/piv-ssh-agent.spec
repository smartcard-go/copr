%global debug_package %{nil}

Name:           piv-ssh-agent
# renovate: datasource=github-releases depName=smartcard-go/piv-ssh-agent
Version:        0.1.0
Release:        1%{?dist}
Summary:        An SSH agent for the keys on PIV cards
License:        MIT
URL:            https://github.com/smartcard-go/piv-ssh-agent
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite
Recommends:     openssh-askpass

%description
piv-ssh-agent offers ssh and git the keys of the PIV cards in the
computer's readers, asks for a card's PIN through SSH_ASKPASS as the
card arrives, and signs on the card. It needs the PC/SC service (pcscd).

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
