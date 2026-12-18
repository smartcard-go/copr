%global debug_package %{nil}

Name:           piv-lock
# renovate: datasource=github-releases depName=smartcard-go/piv-lock
Version:        0.1.0
Release:        2%{?dist}
Summary:        Lock your desktop session when a PIV smartcard is removed
License:        MIT
URL:            https://github.com/smartcard-go/piv-lock
Source0:        %{name}-%{version}.tar.gz
Source1:        %{name}.service

BuildRequires:  golang >= 1.27
BuildRequires:  systemd-rpm-macros
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
piv-lock watches PC/SC smartcard readers and automatically locks your desktop
session when the armed PIV card is removed (after an optional grace period).
It never prompts for a PIN or touches PIN retry counters.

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
