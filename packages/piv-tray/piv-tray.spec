%global debug_package %{nil}

Name:           piv-tray
# renovate: datasource=github-releases depName=smartcard-go/piv-tray
Version:        0.1.0
Release:        2%{?dist}
Summary:        Native MyGo system tray companion for PIV smartcards
License:        MIT
URL:            https://github.com/smartcard-go/piv-tray
Source0:        %{name}-%{version}.tar.gz
Source1:        %{name}.service

BuildRequires:  golang >= 1.27
BuildRequires:  systemd-rpm-macros
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
piv-tray is a native system tray companion for PIV smartcards built in pure Go
with MyGo. It watches PC/SC readers without prompting for a PIN, displays cert
expiry status and PIN retries, copies SSH public keys and PEM certificates, and
provides quick actions to reload piv-ssh-agent or lock the screen.

%prep
%autosetup

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
go build -mod=vendor -trimpath -buildvcs=false -ldflags="-s -w -X main.version=v%{version}" -o %{name} ./cmd/%{name}

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}
install -Dpm 0644 %{SOURCE1} %{buildroot}%{_userunitdir}/%{name}.service

%check
%{buildroot}%{_bindir}/%{name} version
%{buildroot}%{_bindir}/%{name} --help >/dev/null

%post
%systemd_user_post %{name}.service

%preun
%systemd_user_preun %{name}.service

%postun
%systemd_user_postun_with_restart %{name}.service

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_userunitdir}/%{name}.service

%changelog
* Fri Dec 18 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.1.0-1
- Initial Fedora Copr package
