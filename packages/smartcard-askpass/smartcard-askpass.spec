%global debug_package %{nil}

Name:           smartcard-askpass
# renovate: datasource=github-releases depName=smartcard-go/askpass
Version:        0.1.1
Release:        1%{?dist}
Summary:        Pure-Go native GUI askpass (SSH_ASKPASS / SUDO_ASKPASS / SMARTCARD_ASKPASS)
License:        MIT
URL:            https://github.com/smartcard-go/askpass
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27

%description
smartcard-askpass is a native GPU-drawn SSH_ASKPASS, SUDO_ASKPASS, and
SMARTCARD_ASKPASS GUI built in pure Go with MyGo. It follows the desktop
light/dark theme, supports secret, confirm, and notice modes, enables OS
content protection against screen capture, and exits cleanly on SIGTERM.

%prep
%autosetup

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
go build -mod=vendor -trimpath -buildvcs=false -ldflags="-s -w -X main.version=v%{version}" -o %{name} ./cmd/%{name}

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%check
%{buildroot}%{_bindir}/%{name} --version

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

%changelog
* Fri Dec 18 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.1.1-1
- Initial Fedora Copr package
