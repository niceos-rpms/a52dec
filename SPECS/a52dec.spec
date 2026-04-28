%bcond_with     32bit

Name:           a52dec
Version:        0.7.4
Release:        1%{?dist}
Summary:        Small test program for liba52
Summary(ru):    Небольшая тестовая программа для liba52

License:        GPL-2.0-only
URL:            http://liba52.sourceforge.net
Source0:        http://deb.debian.org/debian/pool/main/a/a52dec/a52dec_0.7.4.orig.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/a52dec/raw/rawhide/f/a52dec-configure-optflags.patch
Patch2:         https://src.fedoraproject.org/rpms/a52dec/raw/rawhide/f/liba52-silence.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://git.niceos.ru/niceos/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make

# RU: Для запуска a52dec нужна библиотека liba52.
# EN: liba52 is required to run a52dec.
Requires:       liba52%{?_isa} = %{version}-%{release}

%package        -n liba52
Summary:        Free ATSC A/52 (AC-3) stream decoder library
Summary(ru):    Свободный декодер потоков ATSC A/52 (AC-3/AC3)

Provides:       a52dec-libs = %{version}-%{release}

%description -n liba52
liba52 is a free library for decoding ATSC A/52 streams. The A/52 standard is used in a variety of applications, including digital television and DVD. It is also known as AC-3 or AC3.

%description -l ru -n liba52
liba52 — свободная библиотека для декодирования потоков ATSC A/52. Стандарт A/52 используется в различных приложениях, включая цифровое телевидение и DVD. Также известен как AC-3 или AC3.

%package        -n liba52-devel
Summary:        Development files for liba52
Summary(ru):    Файлы для разработки с liba52
Requires:       liba52%{?_isa} = %{version}-%{release}

Provides:       %{name}-devel = %{version}-%{release}

%description -n liba52-devel
The liba52-devel package contains headers and development files for building applications that use liba52.

%description -l ru -n liba52-devel
Пакет liba52-devel содержит заголовочные файлы и материалы для разработки приложений, использующих liba52.

%description
Small test program for liba52.

%description -l ru
Небольшая тестовая программа для liba52.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

# RU: Исправляем сборку PIC.
# EN: Fix PIC build.
sed -i -e 's/-prefer-non-pic/-prefer-pic/' liba52/configure.incl

# RU: Перегенерация autotools.
# EN: Regenerate autotools.
autoreconf -fiv

# RU: Приведение AUTHORS к UTF-8.
# EN: Re-encode AUTHORS to UTF-8.
iconv -f ISO-8859-1 -t UTF-8 < AUTHORS > AUTHORS.utf8 && mv -f AUTHORS.utf8 AUTHORS

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static --enable-shared
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static --enable-shared
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

%post -n liba52 -p /sbin/ldconfig
%postun -n liba52 -p /sbin/ldconfig

%files
%doc AUTHORS ChangeLog HISTORY NEWS TODO
%{_bindir}/%{name}
%{_bindir}/extract_a52
%{_mandir}/man1/a52dec.1*
%{_mandir}/man1/extract_a52.1*

%files -n liba52
%license COPYING
%{_libdir}/liba52.so.*

%files -n liba52-devel
%doc doc/liba52.txt
%{_includedir}/%{name}
%{_libdir}/liba52.so

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sat Jan 31 2026 NiceOS Team <niceos@ncsgp.ru> - 0.7.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
