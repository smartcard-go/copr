%global debug_package %{nil}

Name:           icao9303
# renovate: datasource=github-releases depName=smartcard-go/icao9303
Version:        0.1.0
Release:        1%{?dist}
Summary:        Read and verify ICAO Doc 9303 ePassports and EU national ID cards
License:        MIT
URL:            https://github.com/smartcard-go/icao9303
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
icao9303 reads ICAO Doc 9303 eMRTD chips (ePassports and EU national identity
cards, including the Swedish nationellt identitetskort) over a contactless
PC/SC NFC reader using PACE (CAN/MRZ) or BAC. It extracts DG1/DG2/DG11/DG12
(including JPEG and JPEG 2000 portraits) and performs offline Passive
Authentication against CSCA certificates.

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
