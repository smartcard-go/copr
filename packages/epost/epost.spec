%global debug_package %{nil}

Name:           epost
# renovate: datasource=github-releases depName=smartcard-go/epost
Version:        0.1.0
Release:        1%{?dist}
Summary:        SMTP email CLI with S/MIME signing and encryption via PIV smartcards
License:        MIT
URL:            https://github.com/smartcard-go/epost
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  golang >= 1.27
Requires:       pcsc-lite-libs
Recommends:     pcsc-lite

%description
epost signs, encrypts, verifies, and sends email using any NIST
SP 800-73-5 PIV smartcard.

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
