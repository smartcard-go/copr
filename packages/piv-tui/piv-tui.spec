%global debug_package %{nil}

Name:           piv-tui
# renovate: datasource=github-releases depName=smartcard-go/piv-tui
Version:        0.1.0
Release:        1%{?dist}
Summary:        Interactive Bubble Tea PIV smartcard dashboard
License:        MIT
URL:            https://github.com/smartcard-go/piv-tui
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
piv-tui is an interactive Bubble Tea dashboard for PIV smartcards
(NIST SP 800-73-5). It watches PC/SC readers, prompts for PIN, renders a
physical PIV card mockup with printed details and facial portrait (Kitty,
iTerm2, Sixel, or truecolor half-blocks), and resets when the card is removed.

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
