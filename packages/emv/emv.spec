%global debug_package %{nil}

Name:           emv
# renovate: datasource=github-releases depName=smartcard-go/emv
Version:        0.1.0
Release:        1%{?dist}
Summary:        Pure-Go read-only EMV payment card inspector
License:        MIT
URL:            https://github.com/smartcard-go/emv
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
emv is a strictly read-only EMV payment card inspector (Visa, Mastercard,
American Express, etc.) for contact and contactless PC/SC readers. It never
sends VERIFY (PIN) or GENERATE AC (cryptogram) commands and masks the PAN by
default.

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
