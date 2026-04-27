# RU: Запускать дополнительные (необязательные) тесты.
# EN: Run additional (optional) tests.
%bcond_without perl_Unicode_LineBreak_enables_optional_test

Name:           perl-Unicode-LineBreak
Version:        2019.001
Release:        1%{?dist}
Summary:        Unicode line breaking algorithm (UAX #14)
Summary(ru):    Алгоритм переноса строк Unicode (UAX #14)
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Unicode-LineBreak
Source0:        https://cpan.metacpan.org/authors/id/N/NE/NEZUMI/Unicode-LineBreak-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  libthai-devel
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  perl
BuildRequires:  perl-devel
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  sombok-devel

BuildRequires:  perl(Encode) >= 1.98
BuildRequires:  perl(MIME::Charset) >= 1.006.2
BuildRequires:  perl(Test::More) >= 0.45

%if %{with perl_Unicode_LineBreak_enables_optional_test}
BuildRequires:  perl(Test::Pod) >= 1.00
%endif

Requires:       perl(Encode) >= 1.98
Requires:       perl(MIME::Charset) >= 1.006.2
Requires:       perl(XSLoader)

%{?perl_default_filter}

# RU: Фильтруем лишние автосгенерированные Requires/Provides.
# EN: Filter extra auto-generated Requires/Provides.
%global         __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}perl\\(Unicode::LineBreak::Constants\\)
%global         __requires_exclude %__requires_exclude|^perl\\(constant\\)\\s*$
%global         __requires_exclude %__requires_exclude|^perl\\(Encode\\)\\s*$
%global         __requires_exclude %__requires_exclude|^perl\\(MIME::Charset\\)\\s*$
%global         __provides_exclude %{?__provides_exclude:%{__provides_exclude}|}^perl\\(Unicode::LineBreak\\)$

%description
Unicode::LineBreak implements the Unicode Line Breaking Algorithm described in
Unicode Standard Annex #14 (UAX #14) and considers East Asian Width properties.

%description -l ru
Unicode::LineBreak реализует алгоритм переноса строк Unicode, описанный в
Unicode Standard Annex #14 (UAX #14), с учётом свойств East Asian Width.

%prep
%autosetup -n Unicode-LineBreak-%{version}

# RU: Удаляем бандл sombok — используем системную библиотеку.
# EN: Remove bundled sombok — use the system library.
rm -rf sombok
sed -i -e '/^sombok/d' MANIFEST

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    OPTIMIZE="$RPM_OPT_FLAGS" \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
find %{buildroot} -depth -type d -empty -exec rmdir {} 2>/dev/null ';' || :

# RU: Перенос японских man-страниц в отдельный каталог.
# EN: Move Japanese man pages into a dedicated directory.
install -d %{buildroot}%{_mandir}/ja/man3
for mod in Text::LineFold Unicode::GCString Unicode::LineBreak; do
  if [ -f "%{buildroot}%{_mandir}/man3/POD2::JA::${mod}.3pm" ]; then
    mv "%{buildroot}%{_mandir}/man3/POD2::JA::${mod}.3pm" \
       "%{buildroot}%{_mandir}/ja/man3/${mod}.3pm"
  fi
done

%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%doc Changes Changes.REL1 README Todo.REL1
%license ARTISTIC GPL

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 2019.001-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
