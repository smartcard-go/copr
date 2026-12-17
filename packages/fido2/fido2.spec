%global debug_package %{nil}

Name:           fido2
# renovate: datasource=github-releases depName=smartcard-go/fido2
Version:        0.1.0
Release:        1%{?dist}
Summary:        Vendor-neutral FIDO2 / CTAP 2.0-2.3 CLI over USB HID and NFC
License:        MIT
URL:            https://github.com/smartcard-go/fido2
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Recommends:     pcsc-lite

%description
fido2 manages passkeys, PINs, biometric enrollments, largeBlobs,
authenticator config, and post-quantum ML-DSA credentials on any FIDO2 key.

%prep
%autosetup

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
go build -mod=vendor -trimpath -buildvcs=false -ldflags="-s -w" -o %{name} .

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}
install -d %{buildroot}%{_datadir}/bash-completion/completions \
           %{buildroot}%{_datadir}/zsh/site-functions \
           %{buildroot}%{_datadir}/fish/vendor_completions.d
./%{name} completion bash > %{buildroot}%{_datadir}/bash-completion/completions/%{name}
./%{name} completion zsh  > %{buildroot}%{_datadir}/zsh/site-functions/_%{name}
./%{name} completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/%{name}.fish

%check
%{buildroot}%{_bindir}/%{name} --help >/dev/null

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_datadir}/bash-completion/completions/%{name}
%{_datadir}/zsh/site-functions/_%{name}
%{_datadir}/fish/vendor_completions.d/%{name}.fish

%changelog
* Thu Dec 17 2026 Christopher Lillthors <2980023+christopherL91@users.noreply.github.com> - 0.1.0-1
- Initial Fedora Copr package
